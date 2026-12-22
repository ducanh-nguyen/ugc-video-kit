#!/usr/bin/env python3
"""voice_edges: where speech really starts/ends in a talking clip, by the voice's own loudness (owner 2026-12-22: dead space
flagged at review although auto_edit trims silence). Silence detection at a fixed -32 dB misses dead space that holds short
non-speech sounds (a breath, a pan, a click: 2026-12-22 orange-american-2 C06 kept 1.7 s after the last word). Here: voice level
= loud frames of the clip; speech = runs >= 0.25 s within 14 dB of it; runs that start well after the ASR's last word are noise."""
import subprocess, sys
import numpy as np
def env(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768; h = 320   # 20 ms
    n = len(x) // h
    return 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9), 0.02
def runs(db, step, thr, minlen=0.25, gap=0.12):
    on = db > thr; out = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]: j += 1
            if out and i * step - out[-1][1] <= gap: out[-1][1] = j * step
            else: out.append([i * step, j * step])
            i = j
        else: i += 1
    return [r for r in out if r[1] - r[0] >= minlen]
def edges(path, first_word_t, last_word_t):
    """(speech_start, speech_end) in clip time, or None. first/last_word_t = ASR start time of the first/last word."""
    db, st = env(path)
    if len(db) < 10: return None
    loud = np.percentile(db[db > -60], 80) if (db > -60).any() else -20
    r = runs(db, st, max(loud - 14, -42))
    if not r: return None
    head = [x for x in r if x[1] > first_word_t - 0.6]; tail = [x for x in r if x[0] < last_word_t + 0.6]
    if not head or not tail: return None
    # a sound run over 0.4 s outside the speech is probably a word the ASR missed: then that edge is not touched
    late = any(x[1] - x[0] > 0.4 for x in r if x[0] >= tail[-1][1]); early = any(x[1] - x[0] > 0.4 for x in r if x[1] <= head[0][0])
    return (None if early else round(head[0][0], 3)), (None if late else round(tail[-1][1], 3))
def trim(path, s, e, first_word_t, last_word_t, join_in=0.08, join_end=0.12):
    """(new_s, new_e): only ever tighter, only when it saves >= 0.15 s, never before the last word's start + 0.35 s
    or after the first word's start - 0.05 s (2026-12-22 test: without these guards 55 of 274 clips lost part of a word)."""
    r = edges(path, first_word_t, last_word_t)
    if not r: return s, e
    a, b = r
    if b is not None:
        ne = round(b + join_end, 3)
        if e - ne >= 0.15 and ne >= last_word_t + 0.35: e = ne
    if a is not None:
        ns = round(a - join_in, 3)
        if ns - s >= 0.15 and ns <= first_word_t - 0.05: s = ns
    return s, e
if __name__ == "__main__":
    print(edges(sys.argv[1], float(sys.argv[2]), float(sys.argv[3])))

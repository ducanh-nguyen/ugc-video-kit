#!/usr/bin/env python3
"""Transcribe each clip and compare with the script lines from the pack.
Usage: python3 stt_qc.py PACK_JSON CLIPS_DIR [--only C04,C05]
Flags: missing words, especially at the end (cut-off), and speech running into the last 0.25 s.
"""
import json, re, sys, glob, os, subprocess, difflib
import numpy as np, sherpa_onnx
from kitpaths import WHISPER

M = os.environ.get("STT_MODEL", WHISPER)

def rec():
    return sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=f"{M}/base.en-encoder.int8.onnx", decoder=f"{M}/base.en-decoder.int8.onnx",
        tokens=f"{M}/base.en-tokens.txt", language="en", task="transcribe", num_threads=4)

def audio(path, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + ["-i", path] + \
          (["-t", str(t)] if t else []) + ["-ac", "1", "-ar", "16000", "-f", "f32le", "-"]
    return np.frombuffer(subprocess.check_output(cmd), dtype=np.float32)

def text(r, a):
    s = r.create_stream(); s.accept_waveform(16000, a); r.decode_stream(s); return s.result.text.strip()

def norm(s):
    s = s.lower().replace("$1.25", "one twenty five").replace("%", " percent")
    w = re.sub(r"[^a-z0-9' ]+", " ", s).split()
    # 2026-12-22: "five"/"5" and "flavour"/"flavor" are the same word (false CUT_OFF_END flags on every video)
    num = {"zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8",
           "nine": "9", "ten": "10", "eleven": "11", "twelve": "12", "fifteen": "15", "twenty": "20", "thirty": "30", "hundred": "100"}
    us = lambda x: re.sub(r"our(s?)$", r"or\1", x) if x not in ("our", "ours", "four", "your", "yours", "hour", "hours", "pour", "tour") else x
    return [num.get(x, us(x)) for x in w]

def script_lines(prompt):
    return re.findall(r'"([^"]+)"\s*\((?:SAYS|NEED)', prompt)

def wanted(c):
    """The words a clip must say: pack field line/lines (master mode), else the prompt's Line:, else the SAYS quotes."""
    v = c.get("line") or c.get("lines")
    if isinstance(v, list): v = " ".join(map(str, v))
    if v: return str(v)
    m = re.search(r'^Line:\s*"?(.+?)"?\s*$', c.get("prompt", ""), re.M)
    return m.group(1) if m else " ".join(script_lines(c.get("prompt", "")))

def main():
    pack, cdir = sys.argv[1], sys.argv[2]
    only = sys.argv[4].split(",") if len(sys.argv) > 4 and sys.argv[3] == "--only" else None
    p = json.load(open(pack)); r = rec(); out = []
    for c in sorted(p["clips"], key=lambda c: c["n"]):
        cid = "C%02d" % c["n"]
        if only and cid not in only: continue
        takes = sorted(set(glob.glob(os.path.join(cdir, cid + ".mp4")) + glob.glob(os.path.join(cdir, cid + "_*.mp4"))))
        want = wanted(c)
        for f in takes:  # every take of the clip, re-rolls included
            take = os.path.basename(f)[:-4]
            a = audio(f)
            heard = text(r, a)
            hw, ww = norm(heard), norm(want)
            sm = difflib.SequenceMatcher(None, ww, hw)
            matched = sum(b.size for b in sm.get_matching_blocks())
            cover = matched / max(1, len(ww))
            tail_want = ww[-3:]
            tail_ok = all(w in hw[-8:] for w in tail_want)
            end_rms = float(np.sqrt(np.mean(a[-4000:] ** 2)))  # last 0.25 s
            end_db = 20 * np.log10(end_rms + 1e-9)
            verdict = "OK"
            if want.startswith("(none"):   # silent cutaway: only real words in it are a problem (sound/music tags are not speech)
                words = [x for x in norm(re.sub(r"[\[\(][^\]\)]*[\]\)]", " ", heard))]
                v = "SILENT_OK" if len(words) <= 1 else "SPEECH_IN_CUTAWAY"
                out.append(dict(clip=take, verdict=v, coverage=0, end_db=round(end_db, 1), expected=want, heard=heard))
                print(f"{take} {v:14s} cover=0.00 end={end_db:.0f}dB\n  want: {want}\n  heard: {heard}\n"); continue
            if cover < 0.85: verdict = "MISSING_WORDS"
            if not tail_ok: verdict = "CUT_OFF_END"
            # speech still loud in the last 0.25 s = the clip ended mid-word, even if the word was transcribed
            if end_db > -25: verdict = "CUT_OFF_END"
            out.append(dict(clip=take, verdict=verdict, coverage=round(cover, 2), end_db=round(end_db, 1),
                            expected=want, heard=heard))
            print(f"{take} {verdict:14s} cover={cover:.2f} end={end_db:.0f}dB\n  want: {want}\n  heard: {heard}\n")
    json.dump(out, open(os.path.join(cdir, "stt_qc.json"), "w"), indent=1)

if __name__ == "__main__":
    main()

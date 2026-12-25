"""Split a wav at silences into pieces <= MAXLEN s, ASR each with asr.py, merge with offsets.
Usage: python segasr.py <in.wav> <workdir> <out.json> <key>"""
import sys, os, re, json, subprocess, wave
import numpy as np
WAV, WD, OUT, KEY = sys.argv[1:5]
MAXLEN = 16.0
os.makedirs(WD, exist_ok=True)
w = wave.open(WAV); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.
dur = len(x) / sr
hop = int(sr * 0.02)
e = np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + hop] ** 2)) + 1e-9) for i in range(0, len(x) - hop, hop)])
pk = np.percentile(e, 99)
quiet = e < pk - 22
# candidate cut points: centres of quiet runs >= 0.12 s
cands = []; i = 0
while i < len(e):
    if quiet[i]:
        j = i
        while j < len(e) and quiet[j]: j += 1
        if (j - i) * 0.02 >= 0.12: cands.append(((i + j) / 2 * 0.02, (j - i) * 0.02))
        i = j
    else: i += 1
cuts = [0.0]
while dur - cuts[-1] > MAXLEN:
    ok = [c for c in cands if cuts[-1] + 6 < c[0] <= cuts[-1] + MAXLEN]
    if ok: cuts.append(max(ok, key=lambda c: (c[1] >= 0.2, c[0]))[0]); continue
    # tight pacing: no quiet run >= 0.12 s; cut in the quietest 60 ms of the window instead (a word gap)
    lo, hi = int((cuts[-1] + 6) / 0.02), int(min(cuts[-1] + MAXLEN, dur) / 0.02) - 3
    sm = np.convolve(e, np.ones(3) / 3, "same")
    cuts.append((lo + int(np.argmin(sm[lo:hi]))) * 0.02 + 0.01)
cuts.append(dur)
for k in range(len(cuts) - 1):
    seg = x[int(cuts[k] * sr):int(cuts[k + 1] * sr)]
    o = wave.open(os.path.join(WD, f"p{k:03d}.wav"), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes((seg * 32767).astype(np.int16).tobytes()); o.close()
subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "asr.py"), WD, os.path.join(WD, "parts.json")], check=True, capture_output=True)
P = json.load(open(os.path.join(WD, "parts.json"), encoding="utf-8"))
# The recogniser sometimes skips a whole spoken sentence inside a piece ("Blend everything together with a cup of water",
# 2026-12-25). A hole of 1.4 s or more between two words that is full of voice is listened to again on its own.
holes = []
for k in range(len(cuts) - 1):
    t = [0.0] + list(P[f"p{k:03d}.wav"]["timestamps"]) + [cuts[k + 1] - cuts[k]]
    for i in range(len(t) - 1):
        a, b = cuts[k] + t[i] + (0.2 if i else 0.0), cuts[k] + t[i + 1] - 0.04
        if b - a >= 1.05 and np.mean(~quiet[int(a / 0.02):int(b / 0.02)]) > 0.6: holes.append((k, i, a, b))
if holes:
    HD = os.path.join(WD, "holes"); os.makedirs(HD, exist_ok=True)
    for q in os.listdir(HD): os.remove(os.path.join(HD, q))
    for n, (k, i, a, b) in enumerate(holes):
        o = wave.open(os.path.join(HD, f"h{n:03d}.wav"), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
        z = np.zeros(int(0.3 * sr)); o.writeframes((np.concatenate([z, x[int(a * sr):int(b * sr)], z]) * 32767).astype(np.int16).tobytes()); o.close()
    subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "asr.py"), HD, os.path.join(WD, "holes.json")], check=True, capture_output=True)
    H = json.load(open(os.path.join(WD, "holes.json"), encoding="utf-8"))
    for n, (k, i, a, b) in reversed(list(enumerate(holes))):
        h, r = H[f"h{n:03d}.wav"], P[f"p{k:03d}.wav"]
        if not h["tokens"]: continue
        r["tokens"] = list(r["tokens"][:i]) + list(h["tokens"]) + list(r["tokens"][i:])
        r["timestamps"] = list(r["timestamps"][:i]) + [min(b, max(a, v - 0.3 + a)) - cuts[k] for v in h["timestamps"]] + list(r["timestamps"][i:])
        r["text"] = "".join(r["tokens"]).strip(); print("hole", round(a, 2), round(b, 2), "heard again:", h["text"])
# A cut without a real pause can fall inside a word pair: both pieces then hear it and the caption shows it twice
# ("wait for it." + "For it.", 2026-12-25). A phrase repeated over a seam is listened to again with the sound around the
# seam in one piece; the copy goes only if that hears it ONCE. A phrase really said twice stays, so final_check still sees it.
def wd(t):   # [(word, first token, last token + 1)]
    out = []
    for i, a in enumerate(t):
        if a.startswith(" ") or not out: out.append([a, i, i + 1])
        else: out[-1][0] += a; out[-1][2] = i + 1
    return [(re.sub(r"[^a-z0-9']", "", a.lower()), i, j) for a, i, j in out]
seams = {}
for k in range(1, len(cuts) - 1):
    A, B = [wd(P[f"p{q:03d}.wav"]["tokens"]) for q in (k - 1, k)]
    for n in (3, 2, 1):
        if len(A) >= n and len(B) > n and [w[0] for w in A[-n:]] == [w[0] for w in B[:n]]: seams[k] = ([w[0] for w in B[:n]], B[n][1]); break
if seams:
    SD = os.path.join(WD, "seams"); os.makedirs(SD, exist_ok=True)
    for q in os.listdir(SD): os.remove(os.path.join(SD, q))
    for k in seams:
        o = wave.open(os.path.join(SD, f"s{k:03d}.wav"), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
        o.writeframes((x[int(max(0, cuts[k] - 4) * sr):int(min(dur, cuts[k] + 3) * sr)] * 32767).astype(np.int16).tobytes()); o.close()
    subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "asr.py"), SD, os.path.join(WD, "seams.json")], check=True, capture_output=True)
    Q = json.load(open(os.path.join(WD, "seams.json"), encoding="utf-8"))
    for k, (ph, cutto) in seams.items():
        h = [w[0] for w in wd(Q[f"s{k:03d}.wav"]["tokens"])]; n = len(ph)
        once = any(h[i:i + n] == ph for i in range(len(h))) and not any(h[i:i + 2 * n] == ph * 2 for i in range(len(h)))
        print("seam", round(cuts[k], 2), ph, "heard once: copy removed" if once else "really said twice: kept")
        if once:
            r = P[f"p{k:03d}.wav"]; r["tokens"] = r["tokens"][cutto:]; r["timestamps"] = r["timestamps"][cutto:]; r["text"] = "".join(r["tokens"]).strip()
toks, ts, text = [], [], []
for k in range(len(cuts) - 1):
    r = P[f"p{k:03d}.wav"]
    t = list(r["tokens"])
    # "10," + " 000" -> keep the number together
    for n in range(1, len(t)):
        if re.fullmatch(r" \d+", t[n]) and toks + t[:n] and (toks + t[:n])[-1].endswith(","):
            prev = (toks + t[:n])[-1]
            if re.search(r"\d,$", prev): t[n] = t[n].lstrip()
    toks += t; ts += [v + cuts[k] for v in r["timestamps"]]; text.append(r["text"])
json.dump({KEY: {"text": " ".join(text), "tokens": toks, "timestamps": ts, "dur": dur}}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print("pieces", [round(c, 2) for c in cuts]); print(" ".join(text))

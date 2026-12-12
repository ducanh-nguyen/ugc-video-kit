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

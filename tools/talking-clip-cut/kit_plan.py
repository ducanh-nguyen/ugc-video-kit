"""Make a talking-clip-cut plan from a kit job (one finished clip per script line, already in order).
Usage: python -I kit_plan.py <job> <clipdir> <C01,C02,...> <out plan.json>
  clipdir is relative to the job (clips or clips_1080p). Each clip starts whole (s=0, e=end); then run
  cut_audio.py + refine.py --edges-only to trim dead space at the start, the end and every join.
Writes "words" (t = word start, l = last token, seg0 = clip start, all in output time) for refine.py and captions."""
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sherpa_onnx
from kitpaths import PARAKEET as M

JOB, VDIR, NAMES, OUT = sys.argv[1:5]
rec = sherpa_onnx.OfflineRecognizer.from_transducer(
    encoder=f"{M}/encoder.int8.onnx", decoder=f"{M}/decoder.int8.onnx", joiner=f"{M}/joiner.int8.onnx",
    tokens=f"{M}/tokens.txt", model_type="nemo_transducer", num_threads=4)
plan, words, t0 = [], [], 0.0
for c in NAMES.split(","):
    src = os.path.join(JOB, VDIR, c + ".mp4")
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; dur = len(a) / 16000
    s = rec.create_stream(); s.accept_waveform(16000, a); rec.decode_stream(s); r = s.result
    for tok, t in zip(r.tokens, r.timestamps):
        if tok.startswith(" ") or not words or words[-1]["clip"] != c:
            words.append({"w": tok.strip(), "t": round(t0 + t, 3), "l": round(t0 + t, 3), "seg0": round(t0, 3), "clip": c})
        else:
            words[-1]["w"] += tok; words[-1]["l"] = round(t0 + t, 3)
    plan.append({"clip": c, "s": 0.0, "e": round(dur, 3), "spd": 1.0, "jcut": 0.0})
    print(f"{c}: {dur:.2f}s  {r.text}")
    t0 += dur
json.dump({"video": VDIR, "plan": plan, "words": words, "dur": t0}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("plan", OUT, f"{t0:.1f}s")

"""Parakeet word timings for every .wav in a folder (Python replacement for the old asr_batch.cjs; same output).
Usage: python -I asr.py <wavdir> <out.json>
Output: {"<file>.wav": {"text", "tokens", "timestamps", "dur"}}. Uses the kit's Parakeet model (tools\setup_models.py)."""
import json, os, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sherpa_onnx
from kitpaths import PARAKEET as M

rec = sherpa_onnx.OfflineRecognizer.from_transducer(
    encoder=f"{M}/encoder.int8.onnx", decoder=f"{M}/decoder.int8.onnx", joiner=f"{M}/joiner.int8.onnx",
    tokens=f"{M}/tokens.txt", model_type="nemo_transducer", num_threads=4)
d, out = sys.argv[1], {}
for f in sorted(x for x in os.listdir(d) if x.endswith(".wav")):
    with wave.open(os.path.join(d, f)) as w:
        sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        if w.getnchannels() > 1: a = a.reshape(-1, w.getnchannels()).mean(axis=1)
    s = rec.create_stream(); s.accept_waveform(sr, a); rec.decode_stream(s); r = s.result
    out[f] = {"text": r.text, "tokens": list(r.tokens), "timestamps": [float(t) for t in r.timestamps], "dur": len(a) / sr}
    print(f + ": " + r.text, file=sys.stderr)
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)

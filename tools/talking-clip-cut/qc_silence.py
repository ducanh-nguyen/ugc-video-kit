"""QC on final audio: pauses > MAX, lead-in and tail. Usage: python -I qc_silence.py <wavdir>"""
import os, sys, wave
import numpy as np

MAX = 0.40
for f in sorted(os.listdir(sys.argv[1])):
    if not f.endswith(".wav"): continue
    with wave.open(os.path.join(sys.argv[1], f)) as w:
        sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = sr // 100
    n = len(a) // hop
    db = 20 * np.log10(np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    thr = max(np.percentile(db, 10) + 8, np.percentile(db, 99) - 18)   # same gate as refine.py (2026-11-14)
    vo = db > thr
    idx = np.flatnonzero(vo)
    first, last = idx[0] / 100, (idx[-1] + 1) / 100
    pauses, i0 = [], None
    for i in range(idx[0], idx[-1] + 1):
        if not vo[i]: i0 = i if i0 is None else i0
        else:
            if i0 is not None and (i - i0) / 100 > MAX: pauses.append((round(i0 / 100, 2), round((i - i0) / 100, 2)))
            i0 = None
    print(f"{f}: dur {n/100:.1f}s  first word {first:.2f}s  tail {n/100-last:.2f}s  pauses>{MAX}s: {pauses or 'none'}")

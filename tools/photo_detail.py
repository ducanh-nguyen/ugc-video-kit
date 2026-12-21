#!/usr/bin/env python3
"""photo_detail.py <job folder>.. : fine detail in the upper half (the face) of the picked photos F01..Fnn (2026-12-21).
A soft photo 1 makes the whole set soft, and Flow cannot put skin detail back. Compare with the same character's best recent
job: photo 1 under about 70% of it = SOFT, pick a sharper candidate or make photo 1 again before anything is built on it."""
import glob, os, re, sys
import numpy as np
from PIL import Image
def detail(f):
    a = np.asarray(Image.open(f).convert("L").resize((720, 1280), Image.BOX), float)[100:560, 150:570]
    l = a[1:-1, 1:-1] * 4 - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:]
    return float(l.std())
rows = []
for j in sys.argv[1:]:
    fs = sorted(f for f in glob.glob(os.path.join(glob.escape(j), "frames", "F*.png")) if re.search(r"/F\d+\.png$", f))
    if fs: rows.append((os.path.basename(j.rstrip("/")), [detail(f) for f in fs]))
best = max((v[0] for _, v in rows), default=0)
for n, v in rows:
    print(f"{'SOFT' if v[0] < .7 * best else 'ok  '} photo 1 {v[0]:5.1f}  middle of the set {float(np.median(v)):5.1f}  {n}")

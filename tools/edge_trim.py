#!/usr/bin/env python3
"""edge_trim.py JOB [--apply] : dead space at the start/end of each talking clip, measured against the clip's own noise floor
(kitchen noise hides silence from a fixed -32 dB threshold, 2026-12-16 / 2026-12-22). Prints start/end per clip; --apply writes
edit.end_at / edit.start_at into pack.json where the edge silence is over 0.7 s."""
import glob, json, os, re, subprocess, sys
import numpy as np
job = os.path.abspath(sys.argv[1]); apply_ = "--apply" in sys.argv
pk = os.path.join(job, "input", "pack.json"); pack = json.load(open(pk, encoding="utf-8"))
ed = pack.setdefault("edit", {}); ea, sa = ed.setdefault("end_at", {}), ed.setdefault("start_at", {})
def take(c):
    n = int(c["n"]); d = os.path.join(job, "clips")
    if c.get("take"): f = os.path.join(d, c["take"] if c["take"].endswith(".mp4") else c["take"] + ".mp4"); return f
    fs = glob.glob(f"{d}/C{n:02d}.mp4") + glob.glob(f"{d}/C{n:02d}_r*.mp4")
    return max(fs, key=lambda x: int((re.search(r"_r(\d+)", x) or [0, 0])[1]))
def audio(f):
    return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]), dtype=np.float32)
ch = []
for c in sorted(pack["clips"], key=lambda c: int(c["n"])):
    if c.get("kind") != "talking": continue
    n = str(int(c["n"])); f = take(c); a = audio(f); D = len(a) / 16000
    fr = a[: len(a) // 320 * 320].reshape(-1, 320); db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    floor = np.percentile(db, 15); thr = max(floor + 10, -48)
    sp = db > thr; runs = np.convolve(sp.astype(int), np.ones(4, int), "valid") >= 4   # 80 ms of voice, not a click
    idx = np.nonzero(runs)[0]
    if not len(idx): print(f"C{int(n):02d} no speech found"); continue
    first = idx[0] * 0.02; last = (idx[-1] + 4) * 0.02
    tail, head = D - last, first
    e_new = round(min(D - 0.03, last + 0.25), 2); s_new = round(max(0.0, first - 0.1), 2)
    msg = f"C{int(n):02d} {os.path.basename(f)} dur {D:.2f} speech {first:.2f}-{last:.2f} floor {floor:.0f}dB  head {head:.2f} tail {tail:.2f}"
    if tail > 0.7 and n not in ea: ea[n] = e_new; msg += f"  end_at {e_new}"; ch.append(n)
    if head > 0.7 and n not in sa: sa[n] = s_new; msg += f"  start_at {s_new}"; ch.append(n)
    print(msg)
if apply_ and ch:
    json.dump(pack, open(pk + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(pk + ".tmp", pk); print("APPLIED", len(ch))

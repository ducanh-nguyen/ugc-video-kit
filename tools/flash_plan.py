"""flash_plan.py JOBDIR [JOBDIR...] : finds flashes (a shot under 0.4 s between two hard cuts) from the PLAN, before any render (2026-12-25).
Reads the SEG lines of edit/auto_edit.log and the cutaways of edit/auto_report.json, compares the source frames on both sides of every
cut (same size and limit as tools/jumpcheck.py). Advice only: jumpcheck still decides on the finished video. Prints FLASH_PLAN_OK or FLASH_RISK."""
import sys, os, re, json, subprocess, numpy as np
W, H, LIM = 270, 480, 22   # jumpcheck fails at 25 or more: a little lower here, frames are picked from rounded times
def frame(f, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", f, "-frames:v", "1", "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).astype(np.int16) if len(r) == W * H else None
def check(J):
    segs = {}
    for l in open(f"{J}/edit/auto_edit.log", encoding="utf-8", errors="ignore"):
        m = re.match(r"\s+SEG (C\d+) ([\d.]+)-([\d.]+) at ([\d.]+) len", l)
        if m: 
            if float(m[4]) == 0: segs = {}
            segs[float(m[4])] = (m[1], float(m[2]), float(m[3]))
    S = sorted((o, c, a, b) for o, (c, a, b) in segs.items())
    if not S: return ["no plan"]
    try: CUT = json.load(open(f"{J}/edit/auto_report.json")).get("cutaways") or []
    except Exception: CUT = []
    clip = lambda c: next(p for p in (f"{J}/clips_1080p/{c}.mp4", f"{J}/clips/{c}.mp4") if os.path.exists(p))
    def shot(t):
        for c, s0, e0, src in CUT:
            if s0 <= t < e0: return (c if str(c).startswith("C") else f"C{int(c):02d}"), src + t - s0
        o, c, a, b = [x for x in S if x[0] <= t + 1e-6][-1]; return c, min(a + t - o, b - 0.02)
    joins = sorted({round(x[0], 3) for x in S[1:]} | {round(v, 3) for c in CUT for v in c[1:3]})
    near = [(x, y) for x, y in zip(joins, joins[1:]) if 0.06 < y - x < 0.4]; memo = {}
    def change(t):
        if t not in memo:
            (c1, t1), (c2, t2) = shot(t - 0.045), shot(t + 0.01); A, B = frame(clip(c1), t1), frame(clip(c2), t2)
            memo[t] = 0 if A is None or B is None else float(np.abs(A - B).mean())
        return memo[t]
    return [f"{x:.2f}-{y:.2f}s ({shot(x + 0.01)[0]}, change {change(x):.0f}/{change(y):.0f})" for x, y in near if change(x) > LIM and change(y) > LIM]
for J in sys.argv[1:]:
    r = check(J); print(os.path.basename(J.rstrip("/")).split(" - ")[-1], "FLASH_RISK " + "; ".join(r) if r else "FLASH_PLAN_OK")

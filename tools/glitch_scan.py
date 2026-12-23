#!/usr/bin/env python3
"""glitch_scan.py FINAL [--job JOB] [--sheets DIR] [--calib] : glitch scan of a finished video BEFORE it goes on the board
(owner 2026-12-22: "problems you caught that I should have" - "mini jump frame", "Lime glitched").
 1. JUMP: a cut where the picture before and after is the SAME shot moved a little (hands or head snap) (a same-photo join without an overlay,
    a pause cut inside one take). Found by comparing the frame before and after every cut: a real shot change looks different,
    a jump looks almost the same (correlation >= JUMP_CORR) yet snaps.
 2. auto_edit's own "UNCOVERED SAME-PHOTO JOIN" warnings (--job), listed with the scan.
 3. MORPH sheets (--sheets): the whole video at 4 frames a second, 40 tiles per sheet with times. Objects, hands, fingers,
    food or text that change shape, appear or vanish cannot be found by numbers: every sheet is looked at by eye.
Last line: GLITCHSCAN_OK or GLITCHSCAN_FLAGS <n> (sheets still to be looked at either way)."""
import glob, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
JUMP_CORR = float(os.environ.get("JUMP_CORR", "0.80"))
a = sys.argv[1:]; f = a[0]
job = a[a.index("--job") + 1] if "--job" in a else None
sheets = a[a.index("--sheets") + 1] if "--sheets" in a else None
W, H = 135, 240
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps=60,scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
keep = [0]
for i in range(1, len(fr)):   # drop repeated frames (24 fps material in a 60 fps file), as jumpcheck.py does
    if np.abs(fr[i] - fr[keep[-1]]).mean() > 0.8: keep.append(i)
ts = np.array(keep) / 60; fr = fr[keep]
d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2)); base = float(np.median(d))
def small(x):   # 27x48 block average: ignores grain and small motion, keeps the layout of the shot
    return x.reshape(48, 5, 27, 5).mean(axis=(1, 3)).ravel()
def corr(x, y):
    x = small(x); y = small(y); x = x - x.mean(); y = y - y.mean()
    return float((x * y).sum() / (np.sqrt((x * x).sum() * (y * y).sum()) + 1e-6))
flags, cuts = [], []
for i, v in enumerate(d):
    nb = ((d[i - 1] if i else base) + (d[i + 1] if i + 1 < len(d) else base)) / 2
    if v > max(8, base * 2.5) and v > 2.2 * nb:   # an isolated one-frame spike = a cut
        # compare with frames 2 before / 2 after too, so normal motion right at the cut does not hide a jump
        c = max(corr(fr[i], fr[i + 1]), corr(fr[max(0, i - 2)], fr[min(len(fr) - 1, i + 3)]) if i + 3 < len(fr) else 0)
        cuts.append((round(float(ts[i + 1]), 2), round(v, 1), round(c, 3)))
        if c >= JUMP_CORR: flags.append(f"JUMP {ts[i + 1]:.2f}s (same shot before and after the cut: corr {c:.2f}, change {v:.0f})")
# DOUBLE CUT (owner flag 2026-12-22 "mini jump frame", skewers-korean-chef v3 4.83/4.88 s): two big picture changes under
# 0.12 s apart = a frame or two of something else between two shots (the end of an overlay, then a snap in the talking shot)
B2 = max(20.0, base * 4)
# only a lone pair: calm before the first and after the second (a run of big changes is fast motion, not a flash)
big = [i for i, v in enumerate(d) if v > B2]
for x, y in zip(big, big[1:]):
    if ts[y + 1] - ts[x + 1] < 0.12 and (x == 0 or d[x - 1] < B2) and (y + 1 >= len(d) or d[y + 1] < B2) \
       and not any(z in big for z in (x - 1, y + 1)):
        flags.append(f"DOUBLE CUT {ts[x + 1]:.2f}s/{ts[y + 1]:.2f}s (a flash or jump frame between two cuts)")
if "--calib" in a:
    for t, v, c in cuts: print(f"cut {t:6.2f}s change {v:5.1f} corr {c:.3f}")
if job:
    lg = os.path.join(job, "edit", "auto_edit.log")
    if os.path.exists(lg):
        for l in sorted(set(x.strip() for x in open(lg, encoding="utf-8", errors="ignore") if "UNCOVERED SAME-PHOTO JOIN" in x)):
            t = float(re.search(r"at ([\d.]+)s", l).group(1))
            if not any(abs(t - float(re.search(r"JUMP ([\d.]+)s", x).group(1))) < 0.3 for x in flags if x.startswith("JUMP")):
                near = min((abs(t - c[0]), c) for c in cuts)[1] if cuts else None
                # auto_edit warns from the plan; it is a glitch only if the picture really snaps there
                if near and abs(near[0] - t) < 0.3 and near[2] >= JUMP_CORR - 0.15: flags.append(f"JUMP {near[0]:.2f}s (auto_edit: {l.lstrip('! ')}; corr {near[2]:.2f})")
if sheets:
    os.makedirs(sheets, exist_ok=True); nm = os.path.splitext(os.path.basename(f))[0]
    for old in glob.glob(f"{sheets}/{nm}_morph*.jpg"): os.remove(old)
    tiles = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=4,scale=216:384", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    T = np.frombuffer(tiles, np.uint8).reshape(-1, 384, 216, 3); out = []
    for k in range(0, len(T), 40):
        S = Image.new("RGB", (216 * 8, 384 * 5), "white"); dr = ImageDraw.Draw(S)
        for j, t in enumerate(T[k:k + 40]):
            x, y = j % 8 * 216, j // 8 * 384; S.paste(Image.fromarray(t), (x, y))
            dr.rectangle([x, y, x + 58, y + 18], fill="black"); dr.text((x + 3, y + 3), f"{(k + j) / 4:.2f}s", fill="yellow")
        p = f"{sheets}/{nm}_morph{k // 40 + 1}.jpg"; S.save(p, quality=82); out.append(p)
    print("MORPH SHEETS (look at every tile: hands, fingers, food, tools, faces, text changing shape / appearing / vanishing):")
    for p in out: print("  " + p)
for x in flags: print("GLITCH " + x)
print(f"cuts {len(cuts)} | median frame change {base:.2f}")
print("GLITCHSCAN_OK" if not flags else f"GLITCHSCAN_FLAGS {len(flags)}")

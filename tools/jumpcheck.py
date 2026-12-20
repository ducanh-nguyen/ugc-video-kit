"""Frame-by-frame jump detector for a finished video (2026-12-09).
Every frame is compared with the one before it (24 fps, grey, 270x480). A real shot change scores high;
a jump cut (same shot, head/hands snap to a new place) scores in a middle band that normal motion never reaches.
Prints every frame change above JUMP and says whether it is a planned cut. Exit 1 if an unplanned jump is found."""
import sys, json, subprocess, numpy as np
args = sys.argv[1:]; cta = None
if "--cta" in args: k = args.index("--cta"); cta = float(args[k + 1]); del args[k:k + 2]
f = args[0]; planned = json.loads(args[1]) if len(args) > 1 else []
W, H = 270, 480
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps=60,scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
keep, ts = [0], [0.0]
for i in range(1, len(fr)):   # drop repeated frames (24/30 fps material in a 60 fps file) so the cadence does not look like cuts
    if np.abs(fr[i] - fr[keep[-1]]).mean() > 0.8: keep.append(i); ts.append(i / 60)
fr = fr[keep]
d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
base = np.median(d)
bad = []
for i, v in enumerate(d):
    t = ts[i + 1]
    nb = (d[i - 1] if i else base) + (d[i + 1] if i + 1 < len(d) else base)
    if v > max(10, base * 2.5) and v > 2.2 * nb / 2:   # an isolated one-frame spike = a cut (fast motion rises and falls over many frames)
        near = any(abs(t - p) < 0.05 for p in planned)
        print(f"{t:7.2f}s  change {v:5.1f}  {"planned cut" if near else "UNPLANNED JUMP"}")
        if not near: bad.append(t)
print("median frame change", round(float(base), 2), "| unplanned:", [round(x, 2) for x in bad])
# flash check (2026-12-09): a shot that lasts under 0.4 s between two cuts is a flash (e.g. 3 frames of the talking shot)
iso = []
for i, v in enumerate(d):
    nb = (d[i - 1] if i else base) + (d[i + 1] if i + 1 < len(d) else base)
    if v > max(25, base * 4) and v > 2.2 * nb / 2: iso.append(ts[i + 1])
fl = [round(x, 2) for x, y in zip(iso, iso[1:]) if y - x < 0.4]
B = max(25, base * 4)
for k in range(2, len(d) - 2):   # a ONE-frame insert: big change in and out, calm before and after
    if d[k - 1] > B and d[k] > B and d[k - 2] < B / 2.5 and d[k + 1] < B / 2.5: fl.append(round(ts[k], 2))
for k in range(2, len(d) - 3):   # a TWO-frame insert
    if d[k - 1] > B and d[k + 1] > B and d[k] < B / 2.5 and d[k - 2] < B / 2.5 and d[k + 2] < B / 2.5: fl.append(round(ts[k], 2))   # two clean cuts under 0.4 s apart = a flash of a tiny shot
fl = sorted(set(fl))
print("FLASHES (shot shorter than 0.4 s):", fl)
# freeze check (2026-12-09): the picture standing still for 0.3 s or more (a held last frame) = must fix
fz = [round(a, 2) for a, b in zip(ts, ts[1:]) if b - a >= 0.3]
print("FREEZES (picture still >= 0.3 s):", fz)
fl = fl + fz
# long-hold check (user, 2026-12-14, from the 1214 references: one shot per 1-1.5 s while the recipe is shown): any shot
# held over 4 s (2.5 s until the 2026-12-20 shot mix) before the call to action (--cta = its start in seconds; without it the whole video) is reported.
# Report only (it does not fail the video): the fix is more cutaways in the shot plan, made before the clips.
cuts = [0.0] + iso + [ts[-1] + 1 / 60]
end = cta if cta is not None else cuts[-1]
lh = [(round(a, 2), round(min(b, end) - a, 2)) for a, b in zip(cuts, cuts[1:]) if a < end and min(b, end) - a > 4.0]
print("LONG HOLDS (shot over 4 s before the CTA, start/length):", lh)
sys.exit(1 if bad or fl else 0)

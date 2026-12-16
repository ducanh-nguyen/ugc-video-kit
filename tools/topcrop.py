"""topcrop.py <job>: crop away a gap above the head in the finished 1080p clips (user 2026-12-16).
A clip in pack.json with "topcrop": F (0.04-0.15) loses the top F of the picture and F/2 from each side, then is scaled back
to 1080x1920 (a zoom of 1/(1-F); the photo itself is never touched: Flow photos are never downloaded and re-uploaded, rule 2026-12-10).
Runs on clips_1080p/Cnn*.mp4 for that clip; the untouched file is kept in clips_1080p/orig/ and the crop is always
redone from it, so changing F and re-running is safe. Called by bin/finalize before the edit."""
import json, os, sys, glob, shutil, subprocess
job = sys.argv[1]
pack = json.load(open(os.path.join(job, "input", "pack.json"), encoding="utf-8"))
hd = os.path.join(job, "clips_1080p"); orig = os.path.join(hd, "orig")
for c in pack.get("clips", []):
    f = c.get("topcrop")
    if not f: continue
    f = float(f)
    if not 0.02 <= f <= 0.2: print(f"TOPCROP_SKIP clip {c["n"]}: {f} outside 0.02-0.2"); continue
    for src in sorted(glob.glob(os.path.join(hd, f"C{c["n"]:02d}.mp4")) + glob.glob(os.path.join(hd, f"C{c["n"]:02d}_*.mp4"))):
        os.makedirs(orig, exist_ok=True); o = os.path.join(orig, os.path.basename(src))
        if not os.path.exists(o): shutil.copy2(src, o)
        vf = f"crop=iw*{1-f:.4f}:ih*{1-f:.4f}:iw*{f/2:.4f}:ih*{f:.4f},scale=1080:1920:flags=lanczos,setsar=1"
        tmp = src + ".tmp.mp4"
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", o, "-vf", vf, "-c:v", "libx264", "-crf", "14", "-preset", "slow",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", tmp], capture_output=True, text=True)
        if r.returncode: print(f"TOPCROP_FAIL {os.path.basename(src)}: {r.stderr[-300:]}"); continue
        os.replace(tmp, src); print(f"TOPCROP {os.path.basename(src)} top {f:.0%}")

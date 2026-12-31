#!/usr/bin/env python3
"""cam.py : every food and health shot has a camera move that can be SEEN (owner 2026-12-29: "what we're missing is the camera zooms, push-in,
and camera motions. A lot of the scenes are statics"). Measured that day on 238 clips: only the hook and the overhead shots moved; most talking
shots had one weak line in the prompt ("zooms in smoothly ... stays close") that the video model ignored.
Three parts: (1) tools/mkpacks.py ZT writes a strong move, a different one for each scene; (2) tools/auto_edit.py asks this file which used
shots are still static and gives those a smooth move in the edit (no new clip, no credits); (3) pre_render.py stops the old weak line.
  cam.py JOBDIR          the move measured in every newest clip, inside the seconds the edit uses
Pack: edit.cam = "off" (whole video) or {"7": "off"} or {"7": "food" | "face" | "side" | "out" | "zoom"} = this move for clip 7, whatever was measured.
edit.cam = "in" (owner 2026-12-31: "zoom in motions in every scene"): every still shot of this video zooms IN, never out; works for skincare too (toward the face)."""
import json, os, subprocess, sys
import numpy as np
MIN = 1.12       # the picture grows (or shrinks) by 12 percent, or slides by 8 percent of its size: less than that reads as a still shot
SLIDE = 0.08
ORDER = ("food", "face", "side", "out")
SKIN = ("claire", "naomi", "joon")

def wanted(pack, slug):
    if pack.get("edit", {}).get("cam") == "in": return True
    return not pack.get("skincare") and not slug.endswith(SKIN) and pack.get("edit", {}).get("cam") != "off"

def measure(f, s=0.0, e=None):
    """(zoom, slide) of the camera between s and e: zoom 1.0 = still, slide = share of the picture. Points followed 0.25 s at a time."""
    import cv2
    cv2.setNumThreads(1); c = cv2.VideoCapture(f); fps = c.get(5) or 24; k = max(1, round(fps / 4)); i = 0; a = None
    S = hi = lo = 1.0; x = y = 0.0; far = 0.0
    while True:
        ok, g = c.read()
        if not ok: break
        t = i / fps; i += 1
        if (i - 1) % k or t < s or (e is not None and t > e): continue
        b = cv2.cvtColor(cv2.resize(g, (360, 640)), cv2.COLOR_BGR2GRAY)
        if a is not None:
            p = cv2.goodFeaturesToTrack(a, 400, .01, 7)
            if p is not None:
                q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(31, 31), maxLevel=4); ok_ = st.ravel() == 1
                M = cv2.estimateAffinePartial2D(p[ok_], q[ok_], ransacReprojThreshold=2)[0] if ok_.sum() >= 12 else None
                if M is not None:
                    z = float(np.hypot(M[0, 0], M[1, 0])); d = M @ np.array([180, 320, 1.0]) - np.array([180, 320])
                    if .7 < z < 1.45: S *= z; hi = max(hi, S); lo = min(lo, S)
                    x += d[0] / 360; y += d[1] / 640; far = max(far, abs(x), abs(y))
        a = b
    return round(max(hi, 1 / lo), 3), round(far, 3)

def moves(z): return z[0] >= MIN or z[1] >= SLIDE

def plan(use, pack, out):
    """use = {"C03": (file, first second, last second, "talk" | "cut")} in the order of the video. Returns {"C04": move} for the shots that stay still.
    Measurements are kept in out/cam.json (a clip that did not change is not measured again)."""
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(out, exist_ok=True); cf = os.path.join(out, "cam.json"); hand = pack.get("edit", {}).get("cam") or {}
    order = ORDER
    if hand == "in": order = ("face",) if pack.get("skincare") else ("food", "face", "side"); hand = {}
    try: old = json.load(open(cf))
    except Exception: old = {}
    def one(n): f, s, e, _ = use[n]; key = f"{os.path.getsize(f)} {s:.1f} {e:.1f}"; return n, key, (old[n][1] if old.get(n, [0])[0] == key else measure(f, s, e))
    with ThreadPoolExecutor(4) as ex: got = {n: [key, z] for n, key, z in ex.map(one, use)}
    json.dump(got, open(cf, "w")); todo, last = {}, None; k = 0
    for n in use:
        h = hand.get(str(int(n[1:])))
        if h == "off" or (not h and moves(got[n][1])): last = None; continue
        if h: m = h
        elif use[n][3] == "cut": m = "in"          # hands-only and oven shots: straight in, nothing leaves the picture
        else:
            m = order[k % len(order)]; k += 1
            if m == last and len(order) > 1: m = order[k % len(order)]; k += 1
        todo[n] = last = m
    return todo, {n: g[1] for n, g in got.items()}

def path(move, u, dur):
    """u 0..1 through the shot -> (zoom, focus x, focus y). Fast at the start and never quite standing still, like a phone moved by hand."""
    g = min(.26, .08 + .055 * dur); e = 1 - (1 - u) ** 1.8 * (1 - .15 * u)
    if move == "face": return 1 + g * e, .5, .20     # toward the face; the chin stays above the captions
    if move == "side": return 1 + g * .5 + g * .5 * e, .5 + .5 * (2 * e - 1), .55     # slides from left to right while coming closer
    if move == "out": return 1 + g * (1 - e), .5, .66      # starts close on the food, opens up to the face
    if move == "zoom": return 1 + .4 * e, .5, .74          # by hand only (edit.cam): the big push into the food for a hook whose clip did not zoom
    if move == "in": return 1 + g * e, .5, .5
    return 1 + g * e, .5, .70                             # food

def render(src, dst, move, s, e):
    """src with the move laid over seconds s..e (same length, same frames; pictures only, the sound stays with the original)"""
    import cv2
    st = os.stat(src); tag = json.dumps([src, st.st_mtime, move, round(s, 3), round(e, 3), 2]); tf = dst + ".txt"
    if os.path.exists(dst) and os.path.exists(tf) and open(tf).read() == tag: return dst
    cv2.setNumThreads(2); c = cv2.VideoCapture(src); fps = c.get(5) or 24; W, H = int(c.get(3)), int(c.get(4)); i = 0; d = max(.1, e - s)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", f"{fps}", "-i", "-", "-c:v", "libx264",
                          "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
    while True:
        ok, g = c.read()
        if not ok: break
        z, fx, fy = path(move, min(1, max(0, (i / fps - s) / d)), d); fx = min(1, max(0, fx))
        g = cv2.warpAffine(g, np.float32([[z, 0, fx * W * (1 - z)], [0, z, fy * H * (1 - z)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        p.stdin.write(g.tobytes()); i += 1
    p.stdin.close()
    if p.wait() or not i: sys.exit("cam.render failed: " + src)
    open(tf, "w").write(tag); return dst

def main(job):
    import glob, re
    p = json.load(open(os.path.join(job, "input", "pack.json"), encoding="utf-8")); e = p.get("edit", {}); V = os.path.join(job, "clips_1080p"); use = {}
    for c in p["clips"]:
        n = int(c["n"]); f = os.path.join(V, f"C{n:02d}.mp4")
        if not os.path.exists(f):
            fs = sorted(glob.glob(os.path.join(job, "clips", f"C{n:02d}*.mp4")), key=lambda x: int((re.search(r"_r(\d+)", x) or [0, 0])[1]))
            if not fs: continue
            f = fs[-1]
        use[f"C{n:02d}"] = (f, float(e.get("start_at", {}).get(str(n), 0)), float(e.get("end_at", {}).get(str(n), 99)), "talk" if c.get("kind") == "talking" else "cut")
    todo, got = plan(use, p, os.path.join(job, "edit", "cam"))
    for n in use: print(f"{n}  zoom x{got[n][0]:.2f}  slide {got[n][1]*100:.0f}%  " + (f"STILL -> the edit adds: {todo[n]}" if n in todo else "moves"))
    print(f"CAMERA {len(use) - len(todo)} of {len(use)} clips move by themselves, {len(todo)} get the move in the edit")

if __name__ == "__main__": main(sys.argv[1].rstrip("/"))

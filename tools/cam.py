#!/usr/bin/env python3
"""cam.py : every food and health shot has a camera move that can be SEEN (owner 2026-12-29: "what we're missing is the camera zooms, push-in,
and camera motions. A lot of the scenes are statics"). Measured that day on 238 clips: only the hook and the overhead shots moved; most talking
shots had one weak line in the prompt ("zooms in smoothly ... stays close") that the video model ignored.
Three parts: (1) tools/mkpacks.py ZT writes a strong move, a different one for each scene; (2) tools/auto_edit.py asks this file which used
shots are still static and gives those a smooth move in the edit (no new clip, no credits); (3) pre_render.py stops the old weak line.
  cam.py JOBDIR          the move measured in every newest clip, inside the seconds the edit uses
Pack: edit.cam = "off" (whole video) or {"7": "off"} or {"7": "food" | "face" | "side" | "out" | "zoom"} = this move for clip 7, whatever was measured.
edit.cam = "in" (owner 2026-12-31: "zoom in motions in every scene"): every still shot of this video zooms IN, never out; works for skincare too (toward the face).
A clip that itself moves OUT gets "back": a push that follows its own path and is a little stronger, so the shot ends closer than it began."""
import json, os, subprocess, sys
import numpy as np
MIN = 1.12       # the picture grows (or shrinks) by 12 percent, or slides by 8 percent of its size: less than that reads as a still shot
SLIDE = 0.08
ACT = 1.25       # a shot with an action (pack edit.cam_act, written by ZOOMS() in the recipe): the zoom into the action, 25 percent or more
ORDER = ("food", "face", "side", "out")
SKIN = ("claire", "naomi", "joon")

def wanted(pack, slug):
    if pack.get("edit", {}).get("cam") == "in": return True
    return not pack.get("skincare") and not slug.endswith(SKIN) and pack.get("edit", {}).get("cam") != "off"

def measure(f, s=0.0, e=None, curve=None):
    """(zoom, slide, zoom at the end: under 1 = it moved out) of the camera between s and e: zoom 1.0 = still, slide = share of the picture. Points followed 0.25 s at a time."""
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
        if curve is not None: curve.append((t, S))
    return round(max(hi, 1 / lo), 3), round(far, 3), round(S, 3)

def moves(z): return z[0] >= MIN or z[1] >= SLIDE

def plan(use, pack, out):
    """use = {"C03": (file, first second, last second, "talk" | "cut")} in the order of the video. Returns {"C04": move} for the shots that stay still.
    Measurements are kept in out/cam.json (a clip that did not change is not measured again)."""
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(out, exist_ok=True); cf = os.path.join(out, "cam.json"); hand = pack.get("edit", {}).get("cam") or {}
    order = ORDER; inn = hand == "in"
    if hand == "in": order = ("face",) if pack.get("skincare") else ("lean", "face", "side"); hand = pack["edit"].get("cam_hand", {})      # never "food" here: on a clip that already comes closer it pushed the eyes out of the picture
    try: old = json.load(open(cf))
    except Exception: old = {}
    def one(n): f, s, e, _ = use[n]; key = f"{os.path.getsize(f)} {s:.1f} {e:.1f}"; return n, key, (old[n][1] if old.get(n, [0])[0] == key and len(old[n][1]) > 2 else measure(f, s, e))
    with ThreadPoolExecutor(4) as ex: got = {n: [key, z] for n, key, z in ex.map(one, use)}
    json.dump(got, open(cf, "w")); todo, last = {}, None; k = 0
    low = {int(c["start"]["clip"]) for c in pack.get("edit", {}).get("cards", []) if isinstance(c.get("start"), dict) and "clip" in c["start"]} if inn and pack.get("skincare") else set()
    for n in use:
        h = hand.get(str(int(n[1:])))
        if inn and got[n][1][2] < .95: todo[n] = last = "back"; continue      # the clip itself moves out: turned into a push
        act = not h and inn and int(n[1:]) in pack["edit"].get("cam_act", [])      # owner 2027-01-02: these shots zoom INTO the action, so a small move is not enough
        if h == "off" or (not h and (got[n][1][2] >= ACT if act else moves(got[n][1]))): last = None; continue
        if h: m = h
        elif act: m = "act"
        elif int(n[1:]) in low: m = "chin"          # cards under the mouth: the face grows upward, so the mouth never slides behind them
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
    if move == "chin": return 1 + g * e, .5, .80     # toward the face with the chin held in place: for shots with cards below the mouth
    if move == "lean": return 1 + g * e, .5, .32     # straight in on somebody who talks: the eyes stay in the picture
    if move == "side": return 1 + g * .5 + g * .5 * e, .5 + .5 * (2 * e - 1), .30     # slides from left to right while coming closer
    if move == "out": return 1 + g * (1 - e), .5, .66      # starts close on the food, opens up to the face
    if move == "zoom": return 1 + .4 * e, .5, .74          # by hand only (edit.cam): the big push into the food for a hook whose clip did not zoom
    if move == "act": return 1 + .40 * e, .5, .66     # into the action in the lower half of the picture
    if move == "in": return 1 + g * e, .5, .5
    return 1 + g * e, .5, .70                             # food

def follow(src, s, e):
    """time -> zoom that turns the clip's own move out into a move in: 1.0 at the start, at the end 10 percent closer than the first picture (never over 1.5)"""
    cu = []; measure(src, s, e, cu); ts = np.array([a for a, _ in cu]); S = np.array([b for _, b in cu]); d = max(.1, e - s)
    want = np.array([1 + .10 * (1 - (1 - min(1, max(0, (t - s) / d))) ** 1.8) for t in ts]); z = np.maximum.accumulate(np.clip(want / S, 1, 1.5))
    k = np.array([1, 2, 3, 2, 1]) / 9; z = np.convolve(np.pad(z, 2, mode="edge"), k, "valid"); g = np.arange(ts[0], ts[-1] + .01, 1 / 60)
    y = np.interp(g, ts, z); w = np.hanning(33); w /= w.sum(); y = np.convolve(np.pad(y, 16, mode="edge"), w, "valid")
    return lambda t: float(np.interp(t, g, y))

def render(src, dst, move, s, e):
    """src with the move laid over seconds s..e (same length, same frames; pictures only, the sound stays with the original)"""
    import cv2
    st = os.stat(src); tag = json.dumps([src, st.st_mtime, move, round(s, 3), round(e, 3), 3]); tf = dst + ".txt"
    if os.path.exists(dst) and os.path.exists(tf) and open(tf).read() == tag: return dst
    if move == "back": back = follow(src, s, e)
    cv2.setNumThreads(2); c = cv2.VideoCapture(src); fps = c.get(5) or 24; W, H = int(c.get(3)), int(c.get(4)); i = 0; d = max(.1, e - s)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", f"{fps}", "-i", "-", "-c:v", "libx264",
                          "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
    while True:
        ok, g = c.read()
        if not ok: break
        z, fx, fy = (back(i / fps), .5, .45) if move == "back" else path(move, min(1, max(0, (i / fps - s) / d)), d); fx = min(1, max(0, fx))
        g = cv2.warpAffine(g, np.float32([[z, 0, fx * W * (1 - z)], [0, z, fy * H * (1 - z)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        p.stdin.write(g.tobytes()); i += 1
    p.stdin.close()
    if p.wait() or not i: sys.exit("cam.render failed: " + src)
    open(tf, "w").write(tag); return dst

def cap_zones(segs, pics, base=1040, low=1430):
    """captions stay off the mouth when the camera comes close: [(from, to, baseline)] for each shot of the video whose mouth reaches the captions.
    segs = the edit's pieces in order (clip, s, e, o), pics = {"C03": file as it is shown}. One height for a whole clip, so nothing jumps inside a shot."""
    import cv2
    m = os.path.join(os.path.dirname(os.path.abspath(__file__)), "face_yunet.onnx"); det = cv2.FaceDetectorYN.create(m, "", (270, 480), 0.6); out = []
    for n in dict.fromkeys(g["clip"] for g in segs):
        mine = [g for g in segs if g["clip"] == n]; c = cv2.VideoCapture(pics[n]); fps = c.get(5) or 24; k = max(1, round(fps / 4)); i = 0; ys = []
        while True:
            ok, g = c.read()
            if not ok: break
            t = i / fps; i += 1
            if (i - 1) % k or not any(q["s"] <= t <= q["e"] for q in mine): continue
            for z in (1, .6, .4):       # also on a smaller picture: a face that fills the screen (or a beard) is read too high at full size
                w, h, x = int(270 * z), int(480 * z), (270 - int(270 * z)) // 2; im = np.zeros((480, 270, 3), np.uint8)
                im[:h, x:x + w] = cv2.resize(g, (w, h), interpolation=cv2.INTER_AREA); r = det.detect(im)[1]
                if r is None or not len(r): continue
                v = max(r, key=lambda q: q[2] * q[3])
                if v[2] > 50 * z: ys.append((max(v[11], v[13]) * 4 / z, v[2] * 4 / z))       # corners of the mouth, width of the face, in 1080x1920
        if not ys: continue
        need = max(y + .17 * w for y, w in ys) + 52       # lower lip of an open mouth, then the height of the first line
        if need > base: out.append((round(mine[0]["o"], 2), round(mine[-1]["o"] + mine[-1]["e"] - mine[-1]["s"], 2), int(min(low, need))))
    return out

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
    for n in use: print(f"{n}  zoom x{got[n][0]:.2f}  slide {got[n][1]*100:.0f}%  " + (("MOVES OUT -> turned into a push" if todo[n] == "back" else f"STILL -> the edit adds: {todo[n]}") if n in todo else "moves"))
    print(f"CAMERA {len(use) - len(todo)} of {len(use)} clips move by themselves, {len(todo)} get the move in the edit")

if __name__ == "__main__": main(sys.argv[1].rstrip("/"))

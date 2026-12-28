#!/usr/bin/env python3
"""Picture cards and a cut-out speaker, as in the owner's slugging reference (2026-12-25).
diagram(kind, out): draws the skin diagram card ("nomoist" = drop with a red X, "lock" = padlock with a drop).
card(src, out, box): crops a photo to a card. cutout(frames, out): the speaker cut out of the talking shot (GrabCut), RGBA png sequence."""
import json, os, sys, glob, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter

W, H = 1600, 900

def _drop(d, cx, cy, r, fill, hi=True):
    pts = []
    for i in range(121):
        a = -math.pi / 2 + 2 * math.pi * i / 120
        k = 1.0 + 0.95 * max(0, -math.sin(a)) ** 5
        pts.append((cx + r * math.cos(a) * (1 - 0.35 * max(0, -math.sin(a)) ** 3), cy + r * math.sin(a) * k))
    d.polygon(pts, fill=fill)
    if hi: d.ellipse([cx - r * .55, cy - r * .1, cx - r * .2, cy + r * .5], fill=(235, 250, 255))

def diagram(kind, out):
    S = 2; im = Image.new("RGB", (W * S, H * S), (253, 240, 233)); d = ImageDraw.Draw(im)
    s = lambda *v: [x * S for x in v]
    top = lambda x: 560 + 10 * math.sin(x / 95.0) + 6 * math.sin(x / 41.0)
    def band(off, col): d.polygon([(x * S, (top(x) + off) * S) for x in range(0, W + 9, 8)] + [(W * S, H * S), (0, H * S)], fill=col)
    band(0, (250, 205, 188)); band(48, (244, 160, 146)); band(190, (233, 120, 116))
    rows = [(75, 86, (249, 184, 170), (228, 128, 122)), (125, 92, (246, 170, 158), (222, 118, 114)), (170, 84, (243, 158, 148), (214, 108, 106)),
            (222, 98, (240, 146, 138), (205, 98, 98)), (268, 90, (236, 134, 128), (198, 90, 92)), (312, 96, (230, 122, 120), (190, 82, 86))]
    for r, (o, w, c, e) in enumerate(rows):
        x = -w * (0.5 if r % 2 else 0.1)
        while x < W:
            y = top(x + w / 2) + o; d.rounded_rectangle(s(x + 4, y - 19, x + w - 4, y + 19), radius=18 * S, fill=c, outline=e, width=3 * S)
            d.ellipse(s(x + w / 2 - 8, y - 7, x + w / 2 + 8, y + 7), fill=e); x += w
    BLUE, DEEP = (72, 184, 236), (24, 128, 200)
    if kind == "nomoist":
        _drop(d, 800 * S, 215 * S, 105 * S, DEEP); _drop(d, 800 * S, 217 * S, 95 * S, BLUE)
        d.line(s(800, 345, 800, 500), fill=DEEP, width=26 * S); d.polygon(s(745, 480, 855, 480, 800, 550), fill=DEEP)
        for a, b in (((710, 330), (890, 500)), ((890, 330), (710, 500))): d.line(s(*a, *b), fill=(255, 255, 255), width=58 * S)
        for a, b in (((715, 335), (885, 495)), ((885, 335), (715, 495))): d.line(s(*a, *b), fill=(222, 32, 38), width=40 * S)
    else:
        d.polygon([(x * S, (top(x) - 26) * S) for x in range(0, W + 9, 8)] + [(x * S, (top(x) + 4) * S) for x in range(W, -9, -8)], fill=(255, 226, 130))   # the jelly layer on top
        d.arc(s(690, 60, 910, 330), 180, 360, fill=DEEP, width=44 * S); d.line(s(712, 190, 712, 270), fill=DEEP, width=44 * S); d.line(s(888, 190, 888, 270), fill=DEEP, width=44 * S)
        d.rounded_rectangle(s(640, 245, 960, 500), radius=44 * S, fill=DEEP); d.rounded_rectangle(s(654, 259, 946, 486), radius=34 * S, fill=BLUE)
        _drop(d, 800 * S, 385 * S, 52 * S, (240, 251, 255), hi=False)
        for x0 in (330, 560, 1040, 1270):   # moisture turns back down under the layer
            y = top(x0) + 150; _drop(d, x0 * S, y * S, 32 * S, BLUE)
            sg = 1 if x0 < 800 else -1
            d.arc(s(x0 - 75 + sg * 60, y - 108, x0 + 75 + sg * 60, y + 30), 190 if sg > 0 else 230, 310 if sg > 0 else 350, fill=DEEP, width=12 * S)
            ex = x0 + sg * 60 + sg * 62; d.polygon(s(ex - 22, y - 78, ex + 22, y - 78, ex + sg * 6, y - 38), fill=DEEP)
    im.resize((W, H), Image.LANCZOS).save(out)

def card(src, out, box):   # box = x0,y0,x1,y1 as fractions of the photo
    im = Image.open(src).convert("RGB"); w, h = im.size
    im.crop([int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)]).resize((W, H), Image.LANCZOS).save(out)

def cutout(frames, outdir, width=486, hair=0.0, shape=None):
    """frames: list of png paths (24 fps, in order). Writes RGBA pngs named %04d.png."""
    os.makedirs(outdir, exist_ok=True)
    det = None; m = os.path.join(os.path.dirname(os.path.abspath(__file__)), "face_yunet.onnx")
    small = [cv2.resize(cv2.imread(f), (270, 480), interpolation=cv2.INTER_AREA) for f in frames]
    if not os.path.exists(m): sys.exit('cutout: face model missing: ' + m)
    det = cv2.FaceDetectorYN.create(m, "", (270, 480), 0.6)
    box = None; masks = []; bg, fg = np.zeros((1, 65)), np.zeros((1, 65)); prev = None
    for im in small:
        if det is not None:
            r = det.detect(im)[1]
            if r is not None and len(r): box = [float(v) for v in max(r, key=lambda q: q[2] * q[3])[:4]]
        x, y, w, h = box or (85, 100, 100, 130); cx = x + w / 2
        g = np.full(im.shape[:2], cv2.GC_PR_BGD, np.uint8)
        body = np.array([[cx - w * .45, y + h * 1.02], [cx + w * .45, y + h * 1.02], [min(269, cx + w * 1.25), y + h * 1.75], [269, 479], [0, 479], [max(0, cx - w * 1.25), y + h * 1.75]], np.int32)
        cv2.fillPoly(g, [body], cv2.GC_PR_FGD)
        cv2.ellipse(g, (int(cx), int(y + h * .42)), (int(w * .98), int(h * .92)), 0, 0, 360, cv2.GC_PR_FGD, -1)
        if prev is not None:
            g[(cv2.erode(prev, np.ones((9, 9), np.uint8)) > 0)] = cv2.GC_PR_FGD; g[(cv2.dilate(prev, np.ones((15, 15), np.uint8)) == 0)] = cv2.GC_BGD
        if hair:   # long loose hair: a wide band each side of the face down to the shoulders counts as probably hers
            cv2.fillPoly(g, [np.array([[cx - w * .75, y - h * .25], [cx + w * .75, y - h * .25], [cx + w * hair, y + h * .5], [cx + w * (hair + .15), y + h * 1.7], [cx - w * (hair + .15), y + h * 1.7], [cx - w * hair, y + h * .5]], np.int32)], cv2.GC_PR_FGD)
            cv2.fillPoly(g, [np.array([[cx - w * .62, y - h * .1], [cx + w * .62, y - h * .1], [cx + w * hair * .8, y + h * .6], [cx + w * hair * .85, y + h * 1.6], [cx - w * hair * .85, y + h * 1.6], [cx - w * hair * .8, y + h * .6]], np.int32)], cv2.GC_FGD)
        cv2.ellipse(g, (int(cx), int(y + h * .5)), (int(w * .48), int(h * .55)), 0, 0, 360, cv2.GC_FGD, -1)
        cv2.fillPoly(g, [np.array([[cx - w * .3, y + h], [cx + w * .3, y + h], [cx + w * .7, 479], [cx - w * .7, 479]], np.int32)], cv2.GC_FGD)
        g[:max(1, int(y - h * .62))] = cv2.GC_BGD
        if shape:   # outline of head + hair down to the shoulders, in face-box units: outside = background, well inside = her
            P = np.array([[x + u * w, y + v * h] for u, v in shape]); c0 = np.array([x + .5 * w, y + .5 * h])
            env = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(env, [np.vstack([c0 + (P - c0) * 1.03, [[330, P[-1][1]], [330, 480], [-60, 480], [-60, P[0][1]]]]).astype(np.int32)], 1)
            core = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(core, [(c0 + (P - c0) * .92).astype(np.int32)], 1)
            g[(env == 1) & (g == cv2.GC_BGD)] = cv2.GC_PR_FGD; g[core == 1] = cv2.GC_FGD; g[env == 0] = cv2.GC_BGD
        cv2.grabCut(im, g, None, bg, fg, 4 if prev is None else 2, cv2.GC_INIT_WITH_MASK)
        k = ((g == cv2.GC_FGD) | (g == cv2.GC_PR_FGD)).astype(np.uint8)
        k = cv2.morphologyEx(cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(k)
        if n > 1: k = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
        inv = 1 - k; n, lab, st, _ = cv2.connectedComponentsWithStats(inv)
        for i in range(1, n):
            if st[i, cv2.CC_STAT_AREA] < 900: k[lab == i] = 1
        masks.append(k); prev = k
    hh = int(round(width * 16 / 9 / 2) * 2)
    for i, f in enumerate(frames):
        a = np.mean([masks[j] for j in range(max(0, i - 1), min(len(masks), i + 2))], axis=0).astype(np.float32)   # 3 frames together: no flicker at the edge
        a = cv2.GaussianBlur(cv2.resize(a, (width, hh), interpolation=cv2.INTER_CUBIC), (0, 0), 2.2); a = np.clip((a - 0.45) / 0.35, 0, 1)
        r = np.clip((width - 1 - np.arange(width)) / (width * .11), 0, 1); a = a * (r * r * (3 - 2 * r))   # hair and shoulder that leave the clip on the right fade out: no straight cut line (Claire, 2026-12-25)
        rgb = cv2.resize(cv2.imread(f), (width, hh), interpolation=cv2.INTER_AREA)
        cv2.imwrite(os.path.join(outdir, f"{i:04d}.png"), np.dstack([rgb, (a * 255).astype(np.uint8)]))

def key(im):
    """green backdrop -> (colours without green spill, alpha 0-1). The backdrop level is measured around every spot, so soft or shaded green works too."""
    f = im.astype(np.float32); B, G, R = f[..., 0], f[..., 1], f[..., 2]; hi = np.maximum(R, B); d = G - hi; h, w = d.shape
    s = cv2.resize(d, (w // 8, h // 8), interpolation=cv2.INTER_AREA); m = cv2.erode((s > .36 * np.percentile(s, 97)).astype(np.float32), np.ones((5, 5)))
    den = np.maximum(cv2.GaussianBlur(m, (0, 0), 25), 1e-4); c = cv2.resize(f, (w // 8, h // 8), interpolation=cv2.INTER_AREA)
    up = lambda z: cv2.resize((cv2.GaussianBlur(z * m, (0, 0), 25) / den).astype(np.float32), (w, h))
    a = 1 - np.clip((d / np.maximum(up(s), 20) - .06) / .72, 0, 1); bg = np.dstack([up(c[..., q]) for q in range(3)])
    t = np.maximum(a, .25)[..., None]; out = np.clip((f - (1 - t) * bg) / t, 0, 255) * (a > 0)[..., None]   # the backdrop's own colour is taken out of half-clear hair: no dark rim
    near = np.clip(cv2.GaussianBlur(cv2.dilate(cv2.resize((a < .5).astype(np.float32), (w // 8, h // 8), interpolation=cv2.INTER_AREA), np.ones((17, 17))), (0, 0), 6) * 1.3, 0, 1)   # spill only sits near the backdrop
    near = cv2.resize(near, (w, h)); B, G, R = out[..., 0], out[..., 1], out[..., 2]
    out[..., 1] = np.minimum(G, (.46 * R + .54 * B) * near + np.maximum(R, B) * (1 - near)); return out, a

def _fit(im, box=None):
    """picture -> 1080x1920, filled; box = x0,y0,x1,y1 of the part to show, in pixels of a 1080 px wide picture"""
    if box: q = im.shape[1] / 1080; x0, y0, x1, y1 = [int(round(v * q)) for v in box]; im = im[max(0, y0):y1, max(0, x0):x1]
    k = max(1080 / im.shape[1], 1920 / im.shape[0]); im = cv2.resize(im, (max(1080, round(im.shape[1] * k)), max(1920, round(im.shape[0] * k))), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    oy, ox = (im.shape[0] - 1920) // 2, (im.shape[1] - 1080) // 2; return im[oy:oy + 1920, ox:ox + 1080].astype(np.float32)

def hair_top(src, step=6):
    """highest point of the speaker's hair in a green-backdrop clip, in pixels of a 1080x1920 picture"""
    cap = cv2.VideoCapture(src); best = 1920; i = 0
    while True:
        ok, im = cap.read()
        if not ok: break
        if i % step == 0:
            r = np.where((key(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))[1] > .5).sum(1) > 8)[0]
            if len(r): best = min(best, int(r[0]) * 2)
        i += 1
    return best

def keyed_clip(src, bg, out, w=1080, x=0, y=None, bottom=None, box=None, text=None):
    """The speaker of a green-backdrop clip over bg, full frame, same length (pictures only; the sound stays with the original).
    bg = a picture or a clip (a clip shorter than the speaker holds its last frame); box = the part of bg to show; text = see-through 1080x1920 png under the speaker.
    bottom given = SMALL speaker as in UGC videos: cut to head and chest (1000x1364 of the 1080 px picture, hair just inside), w wide, cut edge at y = bottom."""
    st = os.stat(src); tag = json.dumps([src, st.st_mtime, bg, os.stat(bg).st_mtime, w, x, y, bottom, box, text and [text, os.stat(text).st_mtime]]); tf = out + ".txt"
    if os.path.exists(out) and os.path.exists(tf) and open(tf).read() == tag: return out
    T = None
    if text: q = cv2.imread(text, -1).astype(np.float32); T = (q[..., :3], q[..., 3:] / 255)
    lay = lambda f: f if T is None else T[0] * T[1] + f * (1 - T[1])
    vid = bg.lower().endswith((".mp4", ".mov")); bc = cv2.VideoCapture(bg) if vid else None; B = None if vid else lay(_fit(cv2.imread(bg), box))
    cw, ch, cx, cy = 1080, 1920, 0, 0
    if bottom is not None: cw, ch, cx = 1000, 1364, 40; cy = min(max(0, hair_top(src) - 36), 1920 - ch)
    k = w / cw; h = round(ch * k); y = (bottom - h if bottom is not None else 1920 - h) if y is None else y
    x0, x1, y0, y1 = max(0, x), min(1080, x + w), max(0, y), min(1920, y + h)
    cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS) or 24
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", f"{fps}", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    n = 0
    while True:
        ok, im = cap.read()
        if not ok: break
        if vid:
            okb, b = bc.read()
            if okb: B = lay(_fit(b, box))
            elif B is None: sys.exit("keyed_clip: background clip cannot be read: " + bg)
        if bottom is not None: q = im.shape[1] / 1080; im = im[int(cy * q):int((cy + ch) * q), int(cx * q):int((cx + cw) * q)]
        c, a = key(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA if im.shape[1] > w else cv2.INTER_CUBIC)); f = B.copy()
        a = a[y0 - y:y1 - y, x0 - x:x1 - x, None]; f[y0:y1, x0:x1] = c[y0 - y:y1 - y, x0 - x:x1 - x] * a + f[y0:y1, x0:x1] * (1 - a)
        p.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes()); n += 1
    p.stdin.close()
    if p.wait() or not n: sys.exit("keyed_clip failed: " + src)
    open(tf, "w").write(tag); return out

if __name__ == "__main__":
    if sys.argv[1] == "diagram": diagram(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "card": card(sys.argv[2], sys.argv[3], [float(x) for x in sys.argv[4].split(",")])
    elif sys.argv[1] == "cutout": cutout(sorted(glob.glob(os.path.join(sys.argv[2], "*.png"))), sys.argv[3], shape=json.loads(sys.argv[4]) if len(sys.argv) > 4 else None)

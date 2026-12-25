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

if __name__ == "__main__":
    if sys.argv[1] == "diagram": diagram(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "card": card(sys.argv[2], sys.argv[3], [float(x) for x in sys.argv[4].split(",")])
    elif sys.argv[1] == "cutout": cutout(sorted(glob.glob(os.path.join(sys.argv[2], "*.png"))), sys.argv[3], shape=json.loads(sys.argv[4]) if len(sys.argv) > 4 else None)

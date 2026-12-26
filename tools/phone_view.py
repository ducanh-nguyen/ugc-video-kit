#!/usr/bin/env python3
"""phone_view.py JOBDIR : every overlay (edit.cards) on its own clip, with the app's buttons and caption drawn on top, as on a phone.
Writes qc/phone_view.jpg and prints PHONE_OK / PHONE_BAD. Owner 2026-12-26, skincare: "it's always going to be all the way at the bottom, and you won't see it, so move it higher".
SAFE = 1560 of 1920: the lowest pixel of a label or picture must be at or above it. tools/pre_render.py blocks a render on it (OVERLAY)."""
import json, os, sys
from PIL import Image, ImageDraw
SAFE = 1560

def boxes(job, p):
    """[(card, picture scaled as in the video, y of its lowest visible pixel)]"""
    out = []
    for k in p.get("edit", {}).get("cards", []):
        im = Image.open(os.path.join(job, k["img"])).convert("RGBA"); w = k.get("w", 800); im = im.resize((w, max(2, round(im.height * w / im.width))))
        b = im.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox()
        if b: out.append((k, im, k["y"] + b[3]))
    return out

def low(job, p): return [(k["img"], b) for k, im, b in boxes(job, p) if b > SAFE + 10]   # 10 px: Joon's approved cards end at 1564

def main(job):
    import cv2, voice_cut as V
    p = json.load(open(f"{job}/input/pack.json", encoding="utf-8")); B = boxes(job, p); tiles = []
    if not B: print("PHONE_OK no overlay cards in this video"); return 0
    for k, im, b in B:
        n = int(k["start"]["clip"]); c = cv2.VideoCapture(V.take(job, n, p) or ""); c.set(1, int(c.get(7) / 2)); ok, g = c.read()
        bg = Image.fromarray(cv2.cvtColor(cv2.resize(g, (1080, 1920)), cv2.COLOR_BGR2RGB)) if ok else Image.new("RGB", (1080, 1920), "gray")
        bg = bg.convert("RGBA"); bg.alpha_composite(im.crop((0, 0, min(im.width, 1080), im.height)), (max(0, (1080 - im.width) // 2), max(0, k["y"])))
        ui = Image.new("RGBA", bg.size); d = ImageDraw.Draw(ui); d.rectangle((0, SAFE, 1080, 1920), fill=(0, 0, 0, 150))
        for i in range(5): d.ellipse((950, 860 + i * 140, 1050, 960 + i * 140), fill=(255, 255, 255, 170))
        for i, w in enumerate((330, 780, 640)): d.rounded_rectangle((40, SAFE + 50 + i * 60, 40 + w, SAFE + 84 + i * 60), 12, fill=(255, 255, 255, 200))
        d.rectangle((0, 1800, 1080, 1920), fill=(0, 0, 0, 255)); d.line((0, SAFE, 1080, SAFE), fill=(255, 40, 40, 255), width=6)
        bg.alpha_composite(ui); ImageDraw.Draw(bg).text((20, 20), f"C{n:02d} {os.path.basename(k['img'])} ends y {b} {'LOW' if b > SAFE + 10 else 'ok'}", fill="yellow", font_size=44, stroke_width=4, stroke_fill="black")
        tiles.append(bg.convert("RGB").resize((270, 480)))
    W = min(6, len(tiles)); sh = Image.new("RGB", (270 * W, 480 * ((len(tiles) + W - 1) // W)))
    for i, t in enumerate(tiles): sh.paste(t, (270 * (i % W), 480 * (i // W)))
    os.makedirs(f"{job}/qc", exist_ok=True); sh.save(f"{job}/qc/phone_view.jpg", quality=88); bad = low(job, p)
    print(("PHONE_BAD " + ", ".join(f"{os.path.basename(i)} ends at y {b}" for i, b in bad) + f" (limit {SAFE})") if bad else "PHONE_OK", f"{job}/qc/phone_view.jpg"); return 1 if bad else 0

if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.exit(main(sys.argv[1].rstrip("/")))

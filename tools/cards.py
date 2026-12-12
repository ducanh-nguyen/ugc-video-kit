#!/usr/bin/env python3
"""Build competitor price cards (transparent PNG, 1080x1920 canvas) like the reference:
white square card top-left, product photo inside, big red price with white + dark outline.
Usage: python3 cards.py OUT_DIR name=image.png:56$ ...
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageChops

W, H = 1080, 1920
CARD_X, CARD_Y, CARD_W, CARD_H = 76, 120, 528, 530
from kitpaths import FONTS
FONT = os.environ.get("CARD_FONT", os.path.join(FONTS, "LilitaOne.ttf"))

def trim(im):
    bg = Image.new(im.mode, im.size, (255, 255, 255))
    diff = ImageChops.difference(im.convert("RGB"), bg.convert("RGB"))
    box = diff.convert("L").point(lambda p: 255 if p > 12 else 0).getbbox()
    return im.crop(box) if box else im

def card(product_png, price, out):
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    c = Image.new("RGBA", (CARD_W, CARD_H), (255, 255, 255, 255))
    p = trim(Image.open(product_png).convert("RGB"))
    # product fills the upper ~80% of the card, centered
    maxw, maxh = int(CARD_W * 0.86), int(CARD_H * 0.94)
    s = min(maxw / p.width, maxh / p.height)
    p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
    c.paste(p, ((CARD_W - p.width) // 2, 10 + (maxh - p.height) // 2))
    canvas.paste(c, (CARD_X, CARD_Y))
    d = ImageDraw.Draw(canvas)
    f = ImageFont.truetype(FONT, 118)
    tw = d.textlength(price, font=f)
    x = CARD_X + (CARD_W - tw) / 2
    y = CARD_Y + CARD_H - 128
    d.text((x + 7, y + 8), price, font=f, fill=(25, 45, 30, 255), stroke_width=12, stroke_fill=(25, 45, 30, 255))
    d.text((x, y), price, font=f, fill=(30, 20, 20, 255), stroke_width=12, stroke_fill=(30, 20, 20, 255))
    d.text((x, y), price, font=f, fill=(220, 20, 30, 255), stroke_width=7, stroke_fill=(255, 255, 255, 255))
    canvas.save(out)

if __name__ == "__main__":
    out_dir = sys.argv[1]; os.makedirs(out_dir, exist_ok=True)
    for spec in sys.argv[2:]:
        name, rest = spec.split("=", 1)
        img, price = rest.rsplit(":", 1)
        card(img, price, os.path.join(out_dir, name + ".png"))
        print("card", name)

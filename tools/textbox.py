"""TikTok-'classic' title box: per-line white rounded boxes, TikTok Sans text, Apple Color Emoji.
Usage: python3 textbox.py out.png "LINE 1|LINE 2 💸|LINE 3 ✨" [y_frac=0.555] [size=64] [preview_bg.jpg]
Fonts: assets/fonts/Apple Color Emoji.ttc (copied from a Mac) + TikTokSans.ttf (google/fonts).
"""
import sys, re, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
import glob as _glob
CAND_EMOJI = ([os.environ['EMOJI_FONT']] if os.environ.get('EMOJI_FONT') else []) + \
             [os.path.join(HERE, '..', 'assets', 'fonts', 'Apple Color Emoji.ttc')] + \
             _glob.glob('/mnt/user-data/uploads/*/assets/fonts/Apple Color Emoji.ttc')
CAND_TEXT = [os.path.join(HERE, 'TikTokSans.ttf'), os.path.join(HERE, '..', 'assets', 'fonts', 'TikTokSans.ttf')]
pick = lambda c: next(p for p in c if os.path.exists(p))

EMOJI_RE = re.compile(
    "(?:[\U0001F1E6-\U0001F1FF]{2})|"                                   # flags
    "(?:[\U0001F300-\U0001FAFF☀-➿⬀-⯿⌀-⏿]"  # base emoji
    "[️\U0001F3FB-\U0001F3FF]*(?:‍[\U0001F300-\U0001FAFF☀-➿][️\U0001F3FB-\U0001F3FF]*)*)")

def runs(s):
    out, i = [], 0
    for m in EMOJI_RE.finditer(s):
        if m.start() > i: out.append(('t', s[i:m.start()]))
        out.append(('e', m.group())); i = m.end()
    if i < len(s): out.append(('t', s[i:]))
    return out

class Renderer:
    def __init__(self, size=64, weight=520):
        self.size = size
        self.tf = ImageFont.truetype(pick(CAND_TEXT), size)
        try: self.tf.set_variation_by_axes([36, 100, weight, 0])
        except Exception: pass
        self.ef = ImageFont.truetype(pick(CAND_EMOJI), 160)   # sbix strikes are fixed size
        self.esz = int(size * 1.08)
        self._cache = {}

    def emoji(self, e):
        if e not in self._cache:
            im = Image.new('RGBA', (220, 220), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((10, 10), e, font=self.ef, embedded_color=True)
            bb = im.getbbox() or (0, 0, 1, 1)
            g = im.crop(bb); r = self.esz / max(g.size)
            self._cache[e] = g.resize((max(1, int(g.width * r)), max(1, int(g.height * r))), Image.LANCZOS)
        return self._cache[e]

    def width(self, line, d):
        w = 0
        for k, s in runs(line):
            w += d.textlength(s, font=self.tf) if k == 't' else self.emoji(s).width + 4
        return w

    def draw_line(self, im, d, line, cx, cy, fill=(10, 10, 10, 255)):
        x = cx - self.width(line, d) / 2
        for k, s in runs(line):
            if k == 't':
                d.text((x, cy), s, font=self.tf, fill=fill, anchor='lm'); x += d.textlength(s, font=self.tf)
            else:
                g = self.emoji(s); im.alpha_composite(g, (int(x + 2), int(cy - g.height / 2))); x += g.width + 4

def title_png(out, lines, W=1080, H=1920, y_frac=0.555, size=64, lh=None, padx=20, r=18):
    R = Renderer(size); lh = lh or int(size * 1.28)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0 = int(H * y_frac)
    for i, l in enumerate(lines):
        w = R.width(l, d); x = (W - w) / 2; y = y0 + i * lh
        d.rounded_rectangle((x - padx, y - 6, x + w + padx, y + lh + 4), r, fill=(255, 255, 255, 255))
    for i, l in enumerate(lines):
        R.draw_line(im, d, l, W / 2, y0 + i * lh + lh / 2)
    im.save(out); return im

if __name__ == '__main__':
    out, text = sys.argv[1], sys.argv[2]
    y = float(sys.argv[3]) if len(sys.argv) > 3 else 0.555
    sz = int(sys.argv[4]) if len(sys.argv) > 4 else 64
    im = title_png(out, text.split('|'), y_frac=y, size=sz)
    if len(sys.argv) > 5:
        bg = Image.open(sys.argv[5]).convert('RGBA').resize(im.size); bg.alpha_composite(im)
        bg.convert('RGB').resize((540, 960)).save(os.path.splitext(out)[0] + '_preview.jpg')

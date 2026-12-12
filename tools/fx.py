"""fx.py — UGC pop-up graphics + sound effects for the EDITING engine.

Elements (all 1080x1920, rendered with Pillow, composited with ffmpeg):
  price  : white rounded card, small grey label + big red price  ("CELEB JAR" / "$350")
  label  : bold white text with soft dark shadow, optional emojis    ("Costco MULTI PACK ✨")
  box    : TikTok-classic white box line(s) (reuses textbox.py)
Animations: pop (spring scale-in with overshoot), slide (from left/right/top), fade; optional
            wiggle on entry, pop-out at the end.
SFX (synthesized, no licensing): pop, whoosh, ding, click, swoosh_up, cash.

Usage:
  python3 fx.py plan.json in.mp4 out.mp4
plan.json = {"events": [
  {"type":"price","label":"CELEB JAR","value":"$350","t":1.2,"dur":3.0,
   "pos":[60,150],"anim":"pop","sfx":"pop","wiggle":true},
  {"type":"label","text":"Costco MULTI PACK ✨","t":1.6,"dur":2.5,"pos":["center",1180],
   "anim":"slide_left","sfx":"whoosh","size":62},
  {"type":"box","lines":["CHEAP FINDS 🎯","THAT WORK ✨"],"t":0,"dur":4,"y":0.58,"anim":"pop","sfx":"pop"}
]}
Times are seconds in in.mp4. pos = top-left [x,y] in px; "center" centers horizontally.
"""
import sys, os, json, math, subprocess, tempfile, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import textbox

W, H, FPS, SR = 1080, 1920, 30, 48000

# ---------------------------------------------------------------- graphics
def _font(size, weight):
    f = ImageFont.truetype(textbox.pick(textbox.CAND_TEXT), size)
    try: f.set_variation_by_axes([36, 100, weight, 0])
    except Exception: pass
    return f

def shadowed(im, blur=18, off=(0, 8), alpha=90):
    pad = blur * 3
    out = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
    a = im.split()[3].point(lambda v: v * alpha // 255)
    sh.paste((0, 0, 0, 255), (pad + off[0], pad + off[1]), a)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    sh.alpha_composite(im, (pad, pad)); return sh, pad

def price_card(label, value, label_size=42, value_size=150, padx=64, pady=34, r=40,
               label_rgb=(30, 30, 30), value_rgb=(235, 40, 40)):
    lf, vf = _font(label_size, 700), _font(value_size, 900)
    d = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    lw = textbox.Renderer(label_size, 700).width(label, d)
    vb = d.textbbox((0, 0), value, font=vf); vw, vh = vb[2] - vb[0], vb[3] - vb[1]
    w = int(max(lw, vw) + padx * 2); h = int(pady + label_size * 1.2 + 12 + vh + pady * 1.3)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=(255, 255, 255, 255))
    R = textbox.Renderer(label_size, 700)
    R.draw_line(im, d, label, w / 2, pady + label_size * 0.6, fill=tuple(label_rgb) + (255,))
    d.text((w / 2, pady + label_size * 1.2 + 12 + vh / 2 + 6), value, font=vf, fill=tuple(value_rgb) + (255,), anchor='mm')
    return shadowed(im)

def text_label(text, size=62, rgb=(255, 255, 255), stroke=0):
    R = textbox.Renderer(size, 760); R.tf = _font(size, 760)
    d = ImageDraw.Draw(Image.new('RGBA', (8, 8))); w = int(R.width(text, d) + 40); h = int(size * 1.6)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R.draw_line(im, d, text, w / 2, h / 2, fill=rgb + (255,))
    return shadowed(im, blur=10, off=(0, 4), alpha=170)

def box_lines(lines, size=64, y=0.58):
    full = textbox.title_png(os.path.join(tempfile.gettempdir(), '_box.png'), lines, y_frac=y, size=size)
    bb = full.getbbox(); return full.crop(bb), bb[:2]

# ---------------------------------------------------------------- animation
def spring(t, dur=0.38, overshoot=1.14):
    """0..1 scale with one overshoot and settle (TikTok-style pop)."""
    if t <= 0: return 0.0
    w, z = 2 * math.pi / dur * 0.9, 0.42          # damped spring: ~15% overshoot, settles in ~0.45 s
    return 1 - math.exp(-z * w * t) * math.cos(w * math.sqrt(1 - z * z) * t)

def ease_out(x): return 1 - (1 - min(max(x, 0), 1)) ** 3

def frame_state(ev, t):
    """returns (scale, dx, dy, alpha, angle) at time t since appear."""
    a, end = ev.get('anim', 'pop'), ev['dur']
    sc, dx, dy, al, ang = 1.0, 0, 0, 1.0, 0.0
    if a == 'pop': sc = spring(t); al = min(1, t / 0.08)
    elif a.startswith('slide'):
        k = ease_out(t / 0.3); side = a.split('_')[-1]
        dist = {'left': (-W, 0), 'right': (W, 0), 'top': (0, -400), 'bottom': (0, 400)}.get(side, (-W, 0))
        dx, dy = dist[0] * (1 - k), dist[1] * (1 - k)
    elif a == 'fade': al = min(1, t / 0.25)
    if ev.get('wiggle') and 0.38 < t < 0.9: ang = 4 * math.sin((t - 0.38) * 26) * math.exp(-(t - 0.38) * 6)
    out_t = end - t
    if ev.get('out', 'pop') == 'pop' and out_t < 0.18: sc *= max(0, out_t / 0.18); al *= max(0, out_t / 0.18)
    elif ev.get('out') == 'fade' and out_t < 0.25: al *= max(0, out_t / 0.25)
    return sc, dx, dy, al, ang

def render_layer(ev, tmp):
    if ev['type'] == 'price': g, pad = price_card(ev['label'], ev['value'], **{k: v for k, v in ev.get('style', {}).items() if not k.startswith('_')})
    elif ev['type'] == 'label': g, pad = text_label(ev['text'], ev.get('size', 62))
    elif ev['type'] == 'box':
        g0, xy = box_lines(ev['lines'], ev.get('size', 64), ev.get('y', 0.58)); g, pad = shadowed(g0, 10, (0, 4), 60)
        ev.setdefault('pos', [xy[0] - pad + pad, xy[1]])
    else: raise ValueError(ev['type'])
    x, y = ev.get('pos', ['center', 200])
    M = ev.get('margin', 48)                      # safe margin from frame edges
    vis_w, vis_h = g.width - 2 * pad, g.height - 2 * pad   # card without shadow padding
    peak = 1.18 if ev.get('anim', 'pop') == 'pop' else 1.0  # largest scale during the bounce
    grow_x = (vis_w * (peak - 1)) / 2 + (vis_h * 0.08 if ev.get('wiggle') else 0)
    if x == 'center': vx = (W - vis_w) / 2
    elif x == 'left': vx = M + grow_x
    elif x == 'right': vx = W - M - grow_x - vis_w
    else: vx = float(x)
    vx = min(max(vx, M + grow_x), W - M - grow_x - vis_w)   # clamp: never leave the frame
    if vis_w + 2 * (M + grow_x) > W:
        raise ValueError(f"event {ev['_i']}: card {vis_w}px wide does not fit; shorten text or lower size")
    gx = int(vx) - pad
    gy = int(y) - pad
    cx, cy = gx + g.width / 2, gy + g.height / 2
    n = int(round(ev['dur'] * FPS)); d = os.path.join(tmp, f"L{ev['_i']}"); os.makedirs(d)
    for f in range(n):
        sc, dx, dy, al, ang = frame_state(ev, f / FPS)
        fr = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        if sc > 0.01 and al > 0.01:
            gg = g.resize((max(1, int(g.width * sc)), max(1, int(g.height * sc))), Image.BICUBIC)
            if ang: gg = gg.rotate(ang, Image.BICUBIC, expand=True)
            if al < 1: gg.putalpha(gg.split()[3].point(lambda v: int(v * al)))
            fr.alpha_composite(gg, (int(cx - gg.width / 2 + dx), int(cy - gg.height / 2 + dy)))
        fr.save(os.path.join(d, f'{f:04d}.png'), compress_level=1)
    mov = os.path.join(tmp, f"L{ev['_i']}.mov")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', os.path.join(d, '%04d.png'),
                    '-c:v', 'qtrle', mov], check=True)
    shutil.rmtree(d); return mov

# ---------------------------------------------------------------- sound effects
def _env(n, a=0.002, r=0.08):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / r)

def sfx(name):
    rng = np.random.default_rng(7)
    if name == 'pop':          # bubbly pop: fast down-chirp + tiny click
        n = int(0.16 * SR); t = np.arange(n) / SR
        f = 900 * np.exp(-t * 28) + 180; ph = 2 * np.pi * np.cumsum(f) / SR
        y = np.sin(ph) * _env(n, 0.001, 0.035) + 0.25 * rng.standard_normal(n) * _env(n, 0.0005, 0.004)
    elif name in ('whoosh', 'swoosh_up'):
        n = int(0.38 * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
        y = np.zeros(n); lp = 0
        for i in range(n):               # sweeping one-pole low-pass
            k = (i / n) if name == 'swoosh_up' else math.sin(math.pi * i / n)
            a = 0.02 + 0.35 * k; lp += a * (x[i] - lp); y[i] = lp
        y *= np.sin(np.pi * t / t[-1]) ** 2 * 2.2
    elif name == 'ding':
        n = int(0.9 * SR); t = np.arange(n) / SR
        y = sum(w * np.sin(2 * np.pi * f * t) for f, w in [(1568, 1), (3136, .35), (4704, .12)]) * _env(n, 0.002, 0.25)
    elif name == 'thud':       # low punchy hit for stickers/stamps
        n = int(0.22 * SR); t = np.arange(n) / SR; f = 140 * np.exp(-t * 18) + 48
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.001, 0.06) + 0.35 * rng.standard_normal(n) * _env(n, 0.0005, 0.008)
    elif name == 'scratch':    # marker strike
        n = int(0.2 * SR); x = rng.standard_normal(n); y = np.convolve(x, np.ones(6) / 6, 'same') * np.sin(np.pi * np.arange(n) / n) ** 0.5
    elif name == 'tick':       # tag landing on its string
        n = int(0.06 * SR); t = np.arange(n) / SR; y = np.sin(2 * np.pi * 2400 * t) * _env(n, 0.0005, 0.012)
    elif name == 'click':
        n = int(0.03 * SR); y = rng.standard_normal(n) * _env(n, 0.0003, 0.003)
    elif name == 'cash':       # register-style double ding + rattle
        a, b = sfx('ding'), sfx('ding')[: int(0.5 * SR)]
        y = np.zeros(int(1.0 * SR)); y[:len(a)] += a[:len(y)] * 0.7; s = int(0.09 * SR); y[s:s + len(b)] += b * 0.6
        r = rng.standard_normal(int(0.12 * SR)) * _env(int(0.12 * SR), 0.001, 0.03) * 0.3; y[:len(r)] += r
    else: raise ValueError(name)
    return (y / (np.abs(y).max() + 1e-9) * 0.7).astype(np.float32)

def write_wav(path, y):
    import wave
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())

# ---------------------------------------------------------------- compose
def _scaled(style, k):
    s = {kk: v for kk, v in style.items() if not kk.startswith('_')}
    for key, dflt in (('label_size', 42), ('value_size', 150), ('padx', 64), ('pady', 34), ('r', 40)):
        s[key] = int(s.get(key, dflt) * k)
    return s

def fit_rows(ev, gap=28, margin=48, peak=1.18):
    """Price cards on screen at the same time in the same row (y within 150 px) are shrunk together
    until they fit side by side with `gap` px between them even at the bounce peak."""
    prices = [e for e in ev if e['type'] == 'price']
    for e in prices:
        if e.get('_fit'): continue
        row = [o for o in prices if abs(o.get('pos', [0, 200])[1] - e.get('pos', [0, 200])[1]) < 150
               and o['t'] < e['t'] + e['dur'] and e['t'] < o['t'] + o['dur']]
        def total(k):
            w = 0
            for c in row:
                g, p = price_card(c['label'], c['value'], **_scaled(c.get('style', {}), k)); w += (g.width - 2 * p) * peak
            return w + gap * (len(row) - 1) + 2 * margin
        k = 1.0
        while k > 0.5 and total(k) > W: k -= 0.04
        if total(k) > W: raise ValueError('price cards in one row do not fit even at 50%: shorten labels or stack them')
        for c in row:
            if not c.get('_fit'): c['style'] = _scaled(c.get('style', {}), k); c['_fit'] = True

def apply(plan, src, out):
    ev = plan['events']; tmp = tempfile.mkdtemp(); fit_rows(ev)
    inputs, fc, last = ['-i', src], [], '0:v'
    for i, e in enumerate(ev):
        e['_i'] = i; mov = render_layer(e, tmp)
        inputs += ['-itsoffset', str(e['t']), '-i', mov]
        nxt = f'v{i}'; fc.append(f"[{last}][{i + 1}:v]overlay=0:0:eof_action=pass:format=auto[{nxt}]"); last = nxt
    fc.append(f"[{last}]format=yuv420p[vout]")
    amix = ['[0:a]aresample=48000[a0]']; alabels = ['[a0]']; k = len(ev) + 1
    for i, e in enumerate(ev):
        snd = list(e.get('sounds', [])) + ([[e.get('sfx_offset', 0), e['sfx'], e.get('sfx_vol', 0.35)]] if e.get('sfx') else [])
        for j, (off, name, *v) in enumerate(snd):
            wav = os.path.join(tmp, f's{i}_{j}.wav'); write_wav(wav, sfx(name))
            inputs += ['-i', wav]; ms = int((e['t'] + off) * 1000); vol = v[0] if v else 0.35
            amix.append(f"[{k}:a]adelay={ms}|{ms},volume={vol},aresample=48000[s{i}_{j}]"); alabels.append(f'[s{i}_{j}]'); k += 1
    amix.append(f"{''.join(alabels)}amix=inputs={len(alabels)}:normalize=0:duration=first[aout]")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *inputs, '-filter_complex', ';'.join(fc + amix),
                    '-map', '[vout]', '-map', '[aout]', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out + '.tmp.mp4'], check=True)
    os.replace(out + '.tmp.mp4', out); shutil.rmtree(tmp)



# ================================================================ v2 original designs (2026-11-29)
# Rules: overlays live ABOVE (default) or BELOW the product, never in the middle band of the frame;
# no product-name labels (the product is on screen) - only information the picture can't show.
SAFE_TOP, SAFE_BOTTOM = (150, 560), (1330, 1600)   # allowed y ranges (px) in 1080x1920

def _rgba(h, a=255): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)

def _paste_center(fr, g, cx, cy, sc=1.0, ang=0.0, al=1.0):
    if sc <= 0.01 or al <= 0.01: return
    gg = g if sc == 1 else g.resize((max(1, int(g.width * sc)), max(1, int(g.height * sc))), Image.BICUBIC)
    if ang: gg = gg.rotate(ang, Image.BICUBIC, expand=True)
    if al < 1: gg = gg.copy(); gg.putalpha(gg.split()[3].point(lambda v: int(v * al)))
    fr.alpha_composite(gg, (int(cx - gg.width / 2), int(cy - gg.height / 2)))

def _txt(text, size, weight, rgb):
    R = textbox.Renderer(size, weight); R.tf = _font(size, weight); d = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    w = int(R.width(text, d) + 12); h = int(size * 1.35)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); R.draw_line(im, ImageDraw.Draw(im), text, w / 2, h / 2, fill=rgb); return im

# ---- TAG: hanging price tag that drops in and swings on its string
def tag_frames(ev):
    col = _rgba(ev.get('color', '#FFD43B')); ink = _rgba(ev.get('ink', '#141414'))
    lab = _txt(ev.get('label', ''), 32, 760, ink) if ev.get('label') else None
    val = _txt(ev['value'], ev.get('value_size', 120), 900, ink)
    w = max(val.width, lab.width if lab else 0) + 150; h = val.height + (lab.height if lab else 0) + 36
    S = 3                                           # supersample for smooth edges
    big = Image.new('RGBA', ((w + 40) * S, (h + 40) * S), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
    pt = 70 * S; x0, y0, x1, y1 = 20 * S, 20 * S, (w + 20) * S, (h + 20) * S; cy = (y0 + y1) / 2
    d.rounded_rectangle((x0 + pt - 20 * S, y0, x1, y1), 26 * S, fill=col)
    d.polygon([(x0, cy), (x0 + pt, y0), (x0 + pt, y1)], fill=col)
    hx, hy = x0 + pt * 0.62, cy; d.ellipse((hx - 15 * S, hy - 15 * S, hx + 15 * S, hy + 15 * S), fill=(0, 0, 0, 0))
    d.ellipse((hx - 15 * S, hy - 15 * S, hx + 15 * S, hy + 15 * S), outline=_rgba('#B8901A'), width=4 * S)
    tag = big.resize((w + 40, h + 40), Image.LANCZOS)
    tx = 20 + 70 + (w - 70) / 2 - 10
    if lab: tag.alpha_composite(lab, (int(tx - lab.width / 2), 20 + 14)); tag.alpha_composite(val, (int(tx - val.width / 2), 20 + 14 + lab.height - 8))
    else: tag.alpha_composite(val, (int(tx - val.width / 2), int(20 + (h - val.height) / 2)))
    tag, pad = shadowed(tag, 16, (0, 10), 110)
    hole = (pad + 20 + 70 * 0.62, pad + 20 + h / 2)            # pivot inside the shadowed image
    # canvas big enough to rotate around the pivot
    R_ = int(math.hypot(max(hole[0], tag.width - hole[0]), max(hole[1], tag.height - hole[1]))) + 4
    pv = Image.new('RGBA', (2 * R_, 2 * R_), (0, 0, 0, 0)); pv.alpha_composite(tag, (int(R_ - hole[0]), int(R_ - hole[1])))
    px, py = ev.get('pivot', [190, 330])                      # where the hole hangs (px)
    tilt = ev.get('tilt', -24)                                # resting angle: tag hangs down-right
    n = int(round(ev['dur'] * FPS))
    for f in range(n):
        t = f / FPS; fr = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(fr)
        drop = ease_out(t / 0.32); yy = py - 520 * (1 - drop)
        swing = 22 * math.exp(-3.2 * max(0, t - 0.2)) * math.cos(10 * max(0, t - 0.2)) if t > 0.2 else 30 * (1 - drop)
        out = ev['dur'] - t; al = 1.0 if out > 0.2 else max(0, out / 0.2)
        dd.line([(px, 0), (px, yy)], fill=(255, 255, 255, int(235 * al)), width=4)        # string from the top
        _paste_center(fr, pv, px, yy, 1.0, tilt + swing, al)
        yield fr

# ---- COMPARE: glass "vs" panel; expensive price gets a marker strike, cheap price pulses, SAVE sticker slams on
def compare_frames(ev):
    PW, PH = ev.get('w', 960), ev.get('h', 270); x0 = (W - PW) // 2; y0 = ev.get('y', 175)
    S = 2; panel = Image.new('RGBA', (PW * S, PH * S), (0, 0, 0, 0))
    ImageDraw.Draw(panel).rounded_rectangle((0, 0, PW * S - 1, PH * S - 1), 40 * S, fill=(14, 14, 20, 196))
    panel = panel.resize((PW, PH), Image.LANCZOS); panel, ppad = shadowed(panel, 20, (0, 12), 120)
    L, R = ev['left'], ev['right']                              # left = expensive, right = cheap
    l_lab = _txt(L['label'], 34, 700, (255, 255, 255, 190)); l_val = _txt(L['value'], 104, 900, (255, 255, 255, 235))
    r_lab = _txt(R['label'], 34, 700, (255, 255, 255, 230)); r_val = _txt(R['value'], 140, 950, _rgba(ev.get('hi', '#FFD43B')))
    vs = Image.new('RGBA', (74, 74), (0, 0, 0, 0)); dv = ImageDraw.Draw(vs); dv.ellipse((0, 0, 73, 73), fill=(255, 255, 255, 255))
    dv.text((37, 39), 'VS', font=_font(30, 900), fill=(14, 14, 20, 255), anchor='mm')
    save = ev.get('sticker'); st_img = None
    if save:
        si = _txt(save, 44, 900, (255, 255, 255, 255)); sw, sh = si.width + 44, si.height + 14
        st_img = Image.new('RGBA', (sw, sh), (0, 0, 0, 0)); ImageDraw.Draw(st_img).rounded_rectangle((0, 0, sw - 1, sh - 1), sh // 2, fill=_rgba(ev.get('sticker_color', '#FF2D55')))
        st_img.alpha_composite(si, (22, 7)); st_img, _ = shadowed(st_img, 10, (0, 6), 120)
    lcx, rcx, cyl, cyv = x0 + PW * 0.26, x0 + PW * 0.72, y0 + 62, y0 + 160
    t_in, t_l, t_strike, t_win, t_st = 0.0, ev.get('left_at', 0.0), ev.get('strike_at', 0.55), None, None
    t_win = t_strike + 0.24; t_st = t_win + 0.38
    sparks = [(math.cos(a) * 1, math.sin(a) * 1) for a in [i * math.pi / 3 + 0.3 for i in range(6)]]
    n = int(round(ev['dur'] * FPS))
    for f in range(n):
        t = f / FPS; fr = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
        out = ev['dur'] - t; al = 1.0 if out > 0.22 else max(0, out / 0.22)
        k = ease_out(t / 0.3); yoff = -260 * (1 - k)
        fr.alpha_composite(panel.copy() if al == 1 else _fade(panel, al), (x0 - ppad, int(y0 - ppad + yoff)))
        # right (cheap) side is there from the start
        _paste_center(fr, r_lab, rcx, cyl + yoff, 1, 0, al)
        pulse = 1 + 0.28 * math.exp(-9 * (t - t_win)) * math.sin(min(math.pi, (t - t_win) * 14)) if t >= t_win else 1
        _paste_center(fr, r_val, rcx, cyv + yoff, pulse, 0, al)
        # left (expensive) side pops in on its word, then dims after the strike
        if t >= t_l:
            sc = spring(t - t_l); dim = 1 - 0.45 * min(1, max(0, (t - t_strike) / 0.2))
            _paste_center(fr, l_lab, lcx, cyl + yoff, sc, 0, al * dim); _paste_center(fr, l_val, lcx, cyv + yoff, sc, 0, al * dim)
        _paste_center(fr, vs, x0 + PW * 0.49, y0 + PH / 2 + yoff, 1, 0, al)
        if t >= t_strike:                                          # marker strike, drawn left->right, slight angle
            p = min(1, (t - t_strike) / 0.18); xa, xb = lcx - l_val.width / 2 - 14, lcx + l_val.width / 2 + 14
            ya, yb = cyv + 18 + yoff, cyv - 14 + yoff
            d.line([(xa, ya), (xa + (xb - xa) * p, ya + (yb - ya) * p)], fill=(255, 45, 85, int(255 * al)), width=13)
        if t >= t_win and t < t_win + 0.6:                         # sparkle burst around the cheap price
            q = (t - t_win) / 0.6; rr = 60 + 150 * ease_out(q)
            for sx, sy in sparks:
                _paste_center(fr, _txt('✨', 40, 700, (255, 255, 255, 255)), rcx + sx * rr * 1.3, cyv + yoff + sy * rr * 0.7, 1 - 0.5 * q, 0, al * (1 - q))
        if st_img is not None and t >= t_st:                       # sticker slams onto the panel's bottom-right corner
            u = (t - t_st) / 0.14; sc = 1 + 1.3 * (1 - ease_out(u)) if u < 1 else 1.0
            _paste_center(fr, st_img, x0 + PW - 150, y0 + PH - 6 + yoff, sc, -8, al)
        yield fr

def _fade(im, al):
    im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * al))); return im

CUSTOM = {'tag': tag_frames, 'compare': compare_frames}

def _check_zone(ev):
    y = ev.get('y', ev.get('pivot', [0, 330])[1] if ev['type'] == 'tag' else ev.get('pos', [0, 200])[1])
    ok = SAFE_TOP[0] <= y <= SAFE_TOP[1] or SAFE_BOTTOM[0] <= y <= SAFE_BOTTOM[1]
    if not ok: raise ValueError(f"event {ev.get('_i')} at y={y}: overlays go above ({SAFE_TOP}) or below ({SAFE_BOTTOM}) the product, never the middle")

_orig_render = render_layer
def render_layer(ev, tmp):
    _check_zone(ev)
    if ev['type'] not in CUSTOM: return _orig_render(ev, tmp)
    d = os.path.join(tmp, f"L{ev['_i']}"); os.makedirs(d)
    for f, fr in enumerate(CUSTOM[ev['type']](ev)): fr.save(os.path.join(d, f'{f:04d}.png'), compress_level=1)
    mov = os.path.join(tmp, f"L{ev['_i']}.mov")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', os.path.join(d, '%04d.png'), '-c:v', 'qtrle', mov], check=True)
    shutil.rmtree(d); return mov


if __name__ == '__main__':
    apply(json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3])

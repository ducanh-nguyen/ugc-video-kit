#!/usr/bin/env python3
"""One-script pipeline for AI-avatar product videos (Flow + Claude).

    python3 pipeline.py pre   JOB            # products -> cutouts + clean-photo prompts; prompts file + Flow batch JS
    (Claude: inject flow_helpers.js, then JOB/flow/batch.js, run __runNext(4) until left 0, then JOB/flow/download.js)
    python3 pipeline.py post  JOB DOWNLOADS  # collect -> QC -> overlays -> edit  => JOB/final/<id>_vN.mp4

Single steps: products | prompts | collect JOB DOWNLOADS | qc | overlays | edit
JOB is a job folder containing job.json (see JOB_SCHEMA below / tools/job.example.json).

JOB_SCHEMA (job.json):
{
  "id": "copy-smash-or-pass-tj",
  "character": "input/character.jpg",
  "overlay": "smash_pass",                 # overlay style; "none" to skip
  "clips": [
    {"id": "C02", "len": "10s", "ings": ["F02", "retinol.png", "character.jpg"],
     "prompt": "...full Flow video prompt...",
     "say": "Smash. This is the 0.3% retinol for $9.99 ...",   # script words (QC + word budget)
     "product": "retinol",                                     # input/products/retinol.png
     "badges": [[0, "SMASH"], ["pass", "PASS"]],               # at = seconds or first word heard after previous event
     "side": "left",                                           # product cutout side: left|right
     "broll": false}
  ]
}
Badge values: "SMASH", "PASS", "SMASH+PASS", "" (hide).
"""
import json, os, re, sys, glob, shutil, subprocess, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
W, H = 1080, 1920
from kitpaths import FONTS
FONT_CANDIDATES = [os.path.join(FONTS, "Poppins-Bold.ttf"), "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"]
FONT_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-Bold.ttf"
MAX_WPS = 3.3

def load(job): return json.load(open(os.path.join(job, "job.json")))
def p(job, *a): return os.path.join(job, *a)
def sh(cmd): subprocess.run(cmd, check=True)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))

# ---------------------------------------------------------------- products
def products(job):
    """Cut the CLEAN studio photo input/products/clean/<name>.* of every input/products/<name> out of its background (work/cut/<name>.png) and write
    flow/products.txt: the clean studio-photo prompt per product (playbook: never use raw crops in Flow)."""
    from PIL import Image
    import numpy as np
    from rembg import remove, new_session
    from scipy import ndimage
    os.makedirs(p(job, "work", "cut"), exist_ok=True); os.makedirs(p(job, "flow"), exist_ok=True)
    s = new_session("isnet-general-use")
    tmpl = open(os.path.join(HERE, "product_prompt.txt")).read()
    lines = []
    for f in sorted(glob.glob(p(job, "input", "products", "*.*"))):
        name, ext = os.path.splitext(os.path.basename(f))
        if ext.lower() not in (".png", ".jpg", ".jpeg", ".webp"): continue
        out = p(job, "work", "cut", name + ".png")
        manual = p(job, "input", "products", "cut", name + ".png")   # hand-made cutout wins
        if os.path.exists(manual): shutil.copy(manual, out); print("cut (manual)", name); continue
        clean = sorted(glob.glob(p(job, "input", "products", "clean", name + ".*")))
        if not clean:
            print("  NO CLEAN PHOTO for", name, "-> make one in Flow (flow/products.txt), save as input/products/clean/" + name + ".jpg; skipped")
            lines.append(f"### {name}{ext}  (Image, 3:4, Nano Banana Pro, x4, ingredient: {name}{ext}; add the exact label text)\n{tmpl}\n")
            continue
        im = remove(Image.open(clean[0]).convert("RGB"), session=s, alpha_matting=True,
                    alpha_matting_foreground_threshold=240, alpha_matting_background_threshold=15, alpha_matting_erode_size=8)
        a = np.array(im); al = a[..., 3] > 128
        lab, n = ndimage.label(al)
        if n > 1:  # drop small specks / neighbouring products: keep components >= 8% of the largest
            sizes = ndimage.sum(al, lab, range(1, n + 1)); keep = [i + 1 for i, z in enumerate(sizes) if z >= 0.08 * sizes.max()]
            a[..., 3] = np.where(np.isin(lab, keep), a[..., 3], 0)
        im = Image.fromarray(a); im = im.crop(im.getbbox()); im.save(out); print("cut", name, im.size)
    open(p(job, "flow", "products.txt"), "w").write("\n".join(lines))

# ---------------------------------------------------------------- prompts
def words_of(t): return re.findall(r"[A-Za-z0-9$%.']+", t)

def prompts(job):
    """flow/prompts.txt (human-readable, with word-budget warnings) + flow/batch.js (__Q.push for flow_helpers v2)
    + flow/download.js (bulk 720p download, renamed to clip ids)."""
    J = load(job); os.makedirs(p(job, "flow"), exist_ok=True)
    txt, warn, items = [], [], []
    for c in J["clips"]:
        secs = float(str(c.get("len", "8s")).rstrip("s")); n = len(words_of(c.get("say", "")))
        wps = n / secs
        flag = f"  !! {wps:.1f} w/s > {MAX_WPS}: split this clip" if wps > MAX_WPS else ""
        if flag: warn.append(c["id"] + flag)
        txt.append(f"## {c['id']}  {c.get('len','')}  ings={c.get('ings',[])}  {n} words = {wps:.1f} w/s{flag}\n{c.get('prompt','')}\n")
        if c.get("prompt"): items.append({"name": c["id"], "ings": c.get("ings", []), "len": c.get("len"), "prompt": c["prompt"]})
    open(p(job, "flow", "prompts.txt"), "w").write("\n".join(txt))
    js = ("// Paste AFTER flow_helpers.js. Set Video / Ingredients / 9:16 / Omni 1.1 Flash / 720p / x1 first.\n"
          f"window.__Q = {json.dumps(items, indent=1)};\n'queued ' + __Q.length + '  -> now: await __runNext(4) until left 0';\n")
    open(p(job, "flow", "batch.js"), "w").write(js)
    names = [i["name"] for i in items]
    dl = ("// Open ANY generated video (asset view), then run this. Assumes the newest N strip items are this batch's videos,\n"
          "// newest first. It prints the mapping first: check it, then run __dlJob(true) to rename + download 720p.\n"
          f"window.__NAMES = {json.dumps(names)};\n"
          "window.__dlJob = async (go = false) => { const t = __strip().slice(0, __NAMES.length).reverse();\n"
          "  const list = t.map((from, i) => ({ from, to: __NAMES[i] })); if (!go) return JSON.stringify(list);\n"
          "  return await __dlAll(list); };\n__dlJob();\n")
    open(p(job, "flow", "download.js"), "w").write(dl)
    print(f"{len(items)} clips -> flow/batch.js, flow/prompts.txt, flow/download.js"); [print("WARN", w) for w in warn]

# ---------------------------------------------------------------- collect
def collect(job, downloads):
    """Newest DOWNLOADS/<id>_*.mp4 (or <id>.mp4) -> JOB/clips/<id>.mp4. Re-rolls: newest file wins unless
    job.json clip has "file": "<exact name>"."""
    J = load(job); os.makedirs(p(job, "clips"), exist_ok=True); missing = []
    for c in J["clips"]:
        if c.get("file"): hits = [os.path.join(downloads, c["file"])]
        else: hits = glob.glob(os.path.join(downloads, c["id"] + "_*.mp4")) + glob.glob(os.path.join(downloads, c["id"] + ".mp4"))
        hits = [h for h in hits if os.path.exists(h)]
        if not hits: missing.append(c["id"]); continue
        src = max(hits, key=os.path.getmtime); shutil.copy2(src, p(job, "clips", c["id"] + ".mp4"))
        print("clip", c["id"], "<-", os.path.basename(src))
    if missing: print("MISSING", missing)
    return missing

# ---------------------------------------------------------------- qc
def qc(job):
    """Speech QC (Whisper vs "say") + 2 fps contact sheet per clip -> JOB/qc/. Returns list of failing clip ids."""
    import numpy as np
    from stt_qc import rec, audio, text, norm
    J = load(job); os.makedirs(p(job, "qc"), exist_ok=True); r = rec(); out, bad = [], []
    for c in J["clips"]:
        f = p(job, "clips", c["id"] + ".mp4")
        if not os.path.exists(f): continue
        a = audio(f); heard = text(r, a); hw, ww = norm(heard), norm(c.get("say", ""))
        cov = sum(b.size for b in difflib.SequenceMatcher(None, ww, hw).get_matching_blocks()) / max(1, len(ww))
        tail = all(any(difflib.SequenceMatcher(None, w, h).ratio() > 0.75 for h in hw[-8:]) for w in ww[-3:]) if ww else True
        edb = 20 * np.log10(float(np.sqrt(np.mean(a[-4000:] ** 2))) + 1e-9)
        v = "OK"
        if ww and cov < 0.85: v = "MISSING_WORDS"
        if not tail: v = "TAIL?"
        if edb > -25: v = "CUT_OFF_END"
        if v != "OK": bad.append(c["id"])
        sheet = p(job, "qc", c["id"] + "_sheet.jpg")
        sh(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", "fps=2,scale=180:-1,tile=10x2", "-frames:v", "1", sheet])
        out.append(dict(clip=c["id"], verdict=v, cov=round(cov, 2), end_db=round(edb, 1), heard=heard, want=c.get("say", ""), sheet=sheet))
        print(f"{c['id']:5s} {v:13s} cov={cov:.2f} end={edb:.0f}dB | {heard}")
    json.dump(out, open(p(job, "qc", "stt.json"), "w"), indent=1)
    return bad

# ---------------------------------------------------------------- overlays
def font(size):
    from PIL import ImageFont
    f = next((x for x in FONT_CANDIDATES if os.path.exists(x)), None)
    if not f:
        os.makedirs(FONTS, exist_ok=True); f = FONT_CANDIDATES[0]
        sh(["curl", "-sL", "-o", f, FONT_URL])
    return ImageFont.truetype(f, size)

GREEN, RED = (34, 177, 76, 255), (226, 38, 44, 255)
BADGE_X, BADGE_Y, BADGE_H, BADGE_GAP = 70, 520, 96, 16
PROD_X, PROD_W, PROD_H = 50, 400, 660

def badge(label):
    """'SMASH' -> green pill + white check box; 'PASS' -> red pill + white X box (reference look)."""
    from PIL import Image, ImageDraw
    col = GREEN if label == "SMASH" else RED
    f = font(62); d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = int(d0.textlength(label, font=f)); ic = BADGE_H - 30
    w = 28 + tw + 18 + ic + 22
    im = Image.new("RGBA", (w + 8, BADGE_H + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 8, w + 6, BADGE_H + 6), 18, fill=(0, 0, 0, 70))        # soft shadow
    d.rounded_rectangle((0, 0, w, BADGE_H), 18, fill=col)
    d.text((28, BADGE_H // 2), label, font=f, fill="white", anchor="lm")
    x0, y0 = 28 + tw + 18, 15
    if label == "SMASH":
        d.rounded_rectangle((x0, y0, x0 + ic, y0 + ic), 12, fill=(255, 255, 255, 255))
        d.line([(x0 + ic * .22, y0 + ic * .52), (x0 + ic * .43, y0 + ic * .73), (x0 + ic * .80, y0 + ic * .28)], fill=col, width=10, joint="curve")
    else:
        d.rounded_rectangle((x0, y0, x0 + ic, y0 + ic), 12, fill=(255, 255, 255, 255))
        m = ic * .26
        d.line([(x0 + m, y0 + m), (x0 + ic - m, y0 + ic - m)], fill=col, width=10)
        d.line([(x0 + ic - m, y0 + m), (x0 + m, y0 + ic - m)], fill=col, width=10)
    return im

def state_png(job, product, state, out, side="left"):
    """Full-frame transparent PNG: badge(s) top-left, product cutout under them."""
    from PIL import Image, ImageFilter
    cv = Image.new("RGBA", (W, H), (0, 0, 0, 0)); y = BADGE_Y
    labels = [s for s in state.split("+") if s]
    for lb in labels:
        b = badge(lb); cv.alpha_composite(b, (BADGE_X, y)); y += BADGE_H + BADGE_GAP
    if product:
        cut = p(job, "work", "cut", product + ".png")
        if os.path.exists(cut):
            pr = Image.open(cut).convert("RGBA"); k = min(PROD_W / pr.width, PROD_H / pr.height)
            pr = pr.resize((int(pr.width * k), int(pr.height * k)), Image.LANCZOS)
            px = PROD_X if side == "left" else W - PROD_X - PROD_W
            py = max(y + 14, BADGE_Y + BADGE_H + BADGE_GAP + 14)
            sh_ = Image.new("RGBA", pr.size, (0, 0, 0, 0)); sh_.putalpha(pr.getchannel("A").point(lambda v: v * 0.35))
            cv.alpha_composite(sh_.filter(ImageFilter.GaussianBlur(10)), (px + (PROD_W - pr.width) // 2 + 8, py + 10))
            cv.alpha_composite(pr, (px + (PROD_W - pr.width) // 2, py))
        else: print("  no cutout for", product, "(run products)")
    cv.save(out)

def event_times(clip_file, badges):
    """Resolve [[at, state], ...] where at is seconds or a word -> [(t, state)] using Parakeet word timestamps."""
    from words import words
    need_words = any(isinstance(a, str) for a, _ in badges); ws = []
    if need_words:
        _, tok, _ = words(clip_file); cur = None
        for t, ts in tok:           # join sub-word tokens into words
            if t.startswith(" ") or cur is None: cur = [t.strip(), ts]; ws.append(cur)
            else: cur[0] += t
        ws = [(re.sub(r"[^a-z0-9]", "", w.lower()), ts) for w, ts in ws]
    out, last = [], -1.0
    for at, st in badges:
        if isinstance(at, str):
            key = re.sub(r"[^a-z0-9]", "", at.lower())
            hit = next((ts for w, ts in ws if ts > last + 0.05 and (w == key or (len(key) > 3 and difflib.SequenceMatcher(None, w, key).ratio() > .8))), None)
            if hit is None: print(f"  word '{at}' not heard in {os.path.basename(clip_file)}; event skipped"); continue
            at = max(0.0, hit - 0.08)
        out.append((float(at), st)); last = float(at)
    return out

def overlays(job):
    """Burn overlays per clip at 1080x1920 -> JOB/work/ov/<id>.mp4 (audio untouched, so edit's word trim still works).
    Clips without product/badges are just upscaled."""
    J = load(job); style = J.get("overlay", "smash_pass")
    od = p(job, "work", "ov"); os.makedirs(od, exist_ok=True); os.makedirs(p(job, "work", "ovpng"), exist_ok=True)
    for c in J["clips"]:
        f = p(job, "clips", c["id"] + ".mp4")
        if not os.path.exists(f): continue
        D = dur(f); ev = event_times(f, c.get("badges", [])) if style != "none" else []
        prod = c.get("product") if style != "none" else None
        if prod and not ev: ev = [(0.0, "")]
        if ev and ev[0][0] > 0 and prod: ev = [(0.0, "")] + ev
        args = ["ffmpeg", "-v", "error", "-y", "-i", f]
        fc = [f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1[s0]"]; last = "s0"
        for k, (t, st) in enumerate(ev):
            png = p(job, "work", "ovpng", f"{c['id']}_{k}.png"); state_png(job, prod, st, png, c.get("side", "left")); args += ["-loop", "1", "-i", png]
            t1 = ev[k + 1][0] if k + 1 < len(ev) else D + 1
            fc.append(f"[{last}][{k + 1}:v]overlay=0:0:shortest=1:enable='between(t,{t:.3f},{t1:.3f})'[s{k + 1}]"); last = f"s{k + 1}"
        args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "0:a?", "-t", f"{D:.3f}", "-c:v", "libx264",
                 "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "copy", p(od, c["id"] + ".mp4")]
        sh(args); print("overlay", c["id"], [(round(t, 2), s) for t, s in ev], prod or "")

# ---------------------------------------------------------------- edit
def edit(job):
    J = load(job); os.makedirs(p(job, "final"), exist_ok=True)
    src = p(job, "work", "ov") if glob.glob(p(job, "work", "ov", "*.mp4")) else p(job, "clips")
    plan = {"order": [c["id"] for c in J["clips"]], "broll": [c["id"] for c in J["clips"] if c.get("broll")], "cards": J.get("cards", {})}
    pj = p(job, "work", "edit_plan.json"); json.dump(plan, open(pj, "w"), indent=1)
    n = 1
    while os.path.exists(p(job, "final", f"{J['id']}_v{n}.mp4")): n += 1
    out = p(job, "final", f"{J['id']}_v{n}.mp4")
    sh([sys.executable, os.path.join(HERE, "edit2.py"), pj, src, out]); print("FINAL", out); return out

# ---------------------------------------------------------------- main
def main():
    if len(sys.argv) < 3: print(__doc__); sys.exit(1)
    step, job = sys.argv[1], sys.argv[2]
    if step == "pre": products(job); prompts(job)
    elif step == "post":
        if len(sys.argv) > 3: collect(job, sys.argv[3])
        bad = qc(job)
        if bad and "--force" not in sys.argv:
            print("QC FAILED:", bad, "-> re-roll these (or rerun with --force to edit anyway)"); sys.exit(2)
        overlays(job); edit(job)
    elif step == "collect": collect(job, sys.argv[3])
    else: {"products": products, "prompts": prompts, "qc": qc, "overlays": overlays, "edit": edit}[step](job)

if __name__ == "__main__":
    main()

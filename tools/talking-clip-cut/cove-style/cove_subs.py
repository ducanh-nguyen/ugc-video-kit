"""Cove-style captions (captions.ai) as ASS for a 1080x1920 render.
Usage: python -I cove_subs.py <asr.json> <wavkey> <out.ass> <fontsdir> "serif,words,comma,separated" [Script.txt#N]
The optional script gives the punctuation (ASR often drops commas).
Spec: tools/PLAYBOOK.md section 11c (copy: tools/talking-clip-cut/cove-style/COVE-STYLE.md).
The script file may be a plain text file (the whole file is the script) or Script.txt with "Script N" blocks (use file#N)."""
import json, re, sys, os, difflib
from PIL import ImageFont

ASR, KEY, OUT, FD, SERIF = sys.argv[1:6]
W, H = 1080, 1920
SANS_F = os.path.join(FD, "InterTight-SemiBold.ttf"); SANS_N = "Inter Tight SemiBold"
SER_F = os.path.join(FD, "InstrumentSerif-Italic.ttf"); SER_N = "Instrument Serif"
EM1, EM2, EMS = 56, 54, 70           # sans line 1, sans line 2, serif (any line); smaller since 2026-12-20 (user; was 96, 92, 120)
TRACK = -0.045                        # sans tracking, em
MAXW = 560                            # max line width px (was 780)
BASE1, LINEGAP = 1040, 60             # baseline of line 1 = chest height (user 2026-12-20; was 1320, over the food), baseline distance line 1 -> 2 (was 96)
# COVE_BASE="t0-t1:y,..." moves the captions' line-1 baseline to y for pages that start between t0 and t1 (seconds),
# e.g. to keep them off a product title the character holds. Default: BASE1 everywhere.
BASE_RANGES = [(float(r.split(":")[0].split("-")[0]), float(r.split(":")[0].split("-")[1]), float(r.split(":")[1]))
               for r in os.environ.get("COVE_BASE", "").split(",") if r.strip()]
def base_for(t): return next((y for a, b, y in BASE_RANGES if a <= t < b), BASE1)
FADE = 80                            # ms fade-in per new word
# serif keywords: a hand-picked list, or "auto" = lexicon learned from the 12 Cove reference videos
AUTO = set("""peel cut steam mash blend cover chill lift grate mix crack pour add spoon bake drizzle dust roll dip
refrigerate stir whisk sprinkle layer freeze slice chop melt fold squeeze
chocolate fudge potato potatoes cocoa dates peanut butter scoop tin paper squares recipes health gut loss sugar
thanksgiving apple apples pie bowl cup cups eggs honey teaspoon cinnamon muffin muffins oats pears ginger gingerbread
flour cottage coffee maple syrup crackers glass tiramisu cream balls applesauce bites protein fat videos
pancreas remedy lemon turmeric water drink blender endocrinologist
three four five ten fifty thirty minutes overnight creamy happy""".split())
serif_set = AUTO if SERIF.strip() == "auto" else {s.strip().lower() for s in SERIF.split(",") if s.strip()}

def norm(w): return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))

# ---------- words from Parakeet tokens ----------
a = json.load(open(ASR, encoding="utf-8"))[KEY]
words = []
for tok, t in zip(a["tokens"], a["timestamps"]):
    s = tok.strip()
    if s in {".", ",", "?", "!"}:
        if words: words[-1]["w"] += s
        continue
    if tok.startswith(" ") or not words: words.append({"w": s, "t": t, "last": t})
    else: words[-1]["w"] += tok; words[-1]["last"] = t
for i, w in enumerate(words):
    w["end"] = min(w["last"] + 0.3, words[i + 1]["t"] if i + 1 < len(words) else a["dur"])
    w["serif"] = norm(w["w"]) in serif_set
    w["t"] = w["t"] + 0.06             # Cove shows a word ~0.06 s after the ASR token start (measured frame by frame)

# ---------- punctuation from the script ----------
if len(sys.argv) > 6:
    spath, sn = (sys.argv[6].rsplit("#", 1) + [""])[:2] if "#" in sys.argv[6] else (sys.argv[6], "")
    raw = open(spath, encoding="utf-8").read()
    blocks = re.split(r"(?m)^Script\s+(\d+)\s*$", raw)
    txt = dict((int(blocks[i]), blocks[i + 1]) for i in range(1, len(blocks), 2))[int(sn)] if sn else raw
    txt = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", txt).replace("’", "'")
    sw = [x for x in txt.split() if norm(x)]
    sm = difflib.SequenceMatcher(a=[norm(x) for x in sw], b=[norm(w["w"]) for w in words], autojunk=False)
    inserts = []
    RAW3 = set()
    RAWCLIP = set()          # word pairs heard in the raw clips (edit/plan.json next to edit/captions)
    pj = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(OUT))), "plan.json")
    if os.path.exists(pj):
        pw = [norm(x["w"]) for x in json.load(open(pj, encoding="utf-8")).get("words", [])]; RAWCLIP = set(zip([""] + pw, pw + [""])); RAW3 = set(zip(pw, pw[1:], pw[2:]))
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == "delete" and 0 < b1 < len(words):     # script word the ASR missed (e.g. "a" in "a spoon"): show it anyway
            t0, t1 = words[b1 - 1]["t"], words[b1]["t"]
            for k in range(a2 - a1):
                inserts.append((b1, {"w": sw[a1 + k], "t": t0 + (t1 - t0) * (k + 1) / (a2 - a1 + 1),
                                     "last": t0, "end": t1, "serif": norm(sw[a1 + k]) in serif_set}))
        if op == "insert":     # the ASR wrote a word twice ("a thick Thick Mexican crema") that the script has once: show it once (2026-12-20)
            def shown(b, step):          # the nearest word before/after b that is really shown
                x = b + step
                while 0 <= x < len(words):
                    if not words[x].get("dup"): return norm(words[x]["w"])
                    x += step
                return ""
            # first: a word heard only in the joined sound and not in the raw clips was never spoken ("They also give keep"): not shown (2026-12-25)
            for b in range(b1, b2):
                p, c, n = shown(b, -1), norm(words[b]["w"]), shown(b, 1)
                if RAWCLIP and c not in (p, n) and (((p, c) not in RAWCLIP and (c, n) not in RAWCLIP) or ((p, n) in RAWCLIP and (p, c, n) not in RAW3)):   # 2nd case: the clip says "and never", "and it" is only said elsewhere
                    words[b]["dup"] = True; print(f"  caption: '{words[b]['w']}' left out, no raw clip says it")
            # a doubled phrase of two or more words ("then fry [them. Fry] again"): the raw clips say the line without it and never with it (2026-12-25)
            run = [norm(words[b]["w"]) for b in range(b1, b2) if not words[b].get("dup")]; p, n = shown(b1, -1), shown(b2 - 1, 1)
            if RAWCLIP and len(run) > 1 and p and n and (p, n) in RAWCLIP:
                q = [p] + run + [n]
                if not any(g in RAW3 for g in (tuple(q[:3]), tuple(q[-3:]))):
                    for b in range(b1, b2): words[b]["dup"] = True
                    print(f"  caption: '{' '.join(run)}' left out, no raw clip says it there")
            # then repeats, seen past the words just left out: "wait for [them. For] it" showed "for for it" (2026-12-25)
            for b in range(b1, b2):
                if not words[b].get("dup") and norm(words[b]["w"]) in (shown(b, -1), shown(b, 1)): words[b]["dup"] = True
        if op == "replace" and a2 - a1 != b2 - b1:   # misheard as more or fewer words ("the softest" -> "a soft. This"): show the script's words over the same stretch of sound (2026-12-25)
            t0, t1, n = words[b1]["t"], words[b2 - 1]["end"], a2 - a1
            for k in range(n):
                q = t0 + (t1 - t0) * k / n
                inserts.append((b1, {"w": sw[a1 + k], "t": q, "last": q, "end": t0 + (t1 - t0) * (k + 1) / n, "serif": norm(sw[a1 + k]) in serif_set}))
            for b in range(b1, b2): words[b]["dup"] = True
        if op == "equal" or (op == "replace" and a2 - a1 == b2 - b1):
            for k in range(b2 - b1):
                src = sw[a1 + k]      # script spelling wins, also for mis-heard words ("bacon" -> "baking", "Toped" -> "topped")
                core = re.sub(r"[.,?!;:]+$", "", src)
                punct = re.search(r"[.,?!;:]*$", sw[a1 + k]).group()
                asr_p = re.search(r"[.?!]*$", words[b1 + k]["w"]).group()
                if not punct and asr_p and a1 + k + 1 < len(sw) and sw[a1 + k + 1][:1].isupper():
                    punct = asr_p      # script forgot the full stop ("maple syrup Bake until golden")
                words[b1 + k]["w"] = core + punct
    for pos, w in sorted(inserts, key=lambda x: (-x[0], -x[1]["t"])): words.insert(pos, w)
    words[:] = [w for w in words if not w.get("dup")]
    PROPER = {"thanksgiving": "Thanksgiving", "christmas": "Christmas", "halloween": "Halloween", "easter": "Easter"}
    for i, w in enumerate(words):           # sentence case: capitalise after . ? ! even when the script did not
        core = re.sub(r"[.,?!;:]+$", "", w["w"])
        if core.lower() in PROPER: w["w"] = PROPER[core.lower()] + w["w"][len(core):]
        if (i == 0 or re.search(r"[.?!]$", words[i - 1]["w"])) and w["w"][:1].islower():
            w["w"] = w["w"][0].upper() + w["w"][1:]

json.dump([w["w"] for w in words], open(os.path.splitext(OUT)[0] + "_words.json", "w", encoding="utf-8"), ensure_ascii=False)   # what the viewer reads: tools/caption_words.py

# ---------- fonts / measuring ----------
_cache = {}
def font(path, em):
    k = (path, em)
    if k not in _cache: _cache[k] = ImageFont.truetype(path, em)
    return _cache[k]
def ass_fs(path, em):            # libass sizes by ascent+descent
    asc, desc = font(path, em).getmetrics(); return asc + desc
def style(w, line):
    sc = w.get("sc", 1.0)
    if w["serif"]: return SER_F, round(EMS * sc), 0.0
    return SANS_F, round((EM1 if line == 0 else EM2) * sc), TRACK
def wlen(w, line):
    p, em, tr = style(w, line); return font(p, em).getlength(w["w"]) + tr * em * len(w["w"])
def space(line, sc=1.0): return font(SANS_F, round((EM1 if line == 0 else EM2) * sc)).getlength(" ") * 0.85
def line_w(ws, line): return sum(wlen(w, line) for w in ws) + space(line, ws[0].get("sc", 1.0) if ws else 1.0) * max(0, len(ws) - 1)
def chars(ws): return len(" ".join(w["w"] for w in ws))
def fits(ws, line, closes):
    """Cove reference: line 1 = 3 words (4 if <=15 chars), <=19 chars; line 2 = 3 words, <=20 chars.
    The word that closes a phrase may stretch the line to 5 words / 21 chars (e.g. 'Mix it into a dough,')."""
    n, c = len(ws), chars(ws)
    if line_w(ws, line) > MAXW: return False   # pixel width too: two big serif words can pass the character count and run off the frame
    if closes and c <= 21 and (n <= 4 or (n == 5 and (line == 1 or ws[-1]["w"].endswith(",")))): return True
    if line == 0: return c <= 19 and (n <= 3 or (n == 4 and c <= 15))
    return c <= 22 and n <= 4

# ---------- pages: split each sentence into 2-line pages with a small DP ----------
# cost prefers ~5-word pages, line breaks right after commas, and no lonely words
# (a lone word is fine only when it is a serif word that closes the sentence, e.g. "applesauce.")
def closes(w): return bool(re.search(r"[.?!,]$", w["w"]))
def layout(ws):
    best = None
    for k in range(1, len(ws) + 1):
        l1, l2 = ws[:k], ws[k:]
        if not fits(l1, 0, closes(l1[-1])): continue
        if l2 and not fits(l2, 1, closes(l2[-1])): continue
        c = 0.0
        if any(closes(x) for x in l1[:-1]) or any(closes(x) for x in l2[:-1]): c += 6   # comma stuck mid-line
        if l2 and closes(l1[-1]): c -= 1
        if l2 and len(l2) == 1 and not closes(l2[0]): c += 1.6
        if len(l1) == 1 and l2: c += 2
        c -= 0.6 * len(l1)                       # Cove fills line 1 first
        if best is None or c < best[0]: best = (c, [l1, l2] if l2 else [l1])
    return best
sentences, cur = [], []
for i, w in enumerate(words):
    if cur and w["t"] - words[i - 1]["end"] > 0.7: sentences.append(cur); cur = []
    cur.append(w)
    if re.search(r"[.?!]$", w["w"]): sentences.append(cur); cur = []
if cur: sentences.append(cur)
pages = []
for S in sentences:
    n = len(S); dp = [(0.0, [])] + [None] * n     # dp[j] = best for S[:j]
    for j in range(1, n + 1):
        for i in range(max(0, j - 8), j):
            if dp[i] is None: continue
            lay = layout(S[i:j])
            if lay is None: continue
            m = j - i
            lone_serif = m == 1 and closes(S[i])        # Cove often gives a phrase-closing word its own page ("chunks.", "soft.", "applesauce.")
            c = dp[i][0] + 1.2 + lay[0] + ((0.0 if S[i]["serif"] else 1.0) if lone_serif else 0.4 * (m - 5.5) ** 2)   # +1.2 per page: fewer, fuller pages
            if m == 1 and not closes(S[i]): c += 6
            if closes(S[j - 1]) and j < n: c -= 1.5                        # page ends at a comma
            if norm(S[i]["w"]) in ("a", "an", "the"): c += 2                 # don't open a page on an article
            if j < n and S[j - 1]["serif"] and S[j]["serif"]: c += 2         # keep keyword phrases together ("peanut butter")
            if dp[j] is None or c < dp[j][0]: dp[j] = (c, dp[i][1] + [lay[1]])
    pages += dp[n][1]
pages = [[l for l in p if l] for p in pages if any(p)]
for pg in pages:            # Cove fits a long line by shrinking it (never below 72 %)
    for li, l in enumerate(pg):
        nat = line_w(l, li)
        sc = max(0.72, min(1.0, MAXW / nat)) if nat > 0 else 1.0
        for w in l: w["sc"] = sc

# ---------- events ----------
def ts(t):
    t = max(0, t); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

def run(ws, line, newest, white=True):
    out = []
    for w in ws:
        p, em, tr = style(w, line)
        fn = SER_N if w["serif"] else SANS_N
        tag = f"\\fn{fn}\\fs{ass_fs(p, em)}\\fsp{tr * em:.1f}\\i{1 if w['serif'] else 0}\\b0"
        a1 = "00" if white else "30"
        if w is newest: tag += f"\\alpha&HFF&\\t(0,{FADE},\\alpha&H{a1}&)"
        else: tag += f"\\alpha&H{a1}&"
        out.append("{" + tag + "}" + w["w"])
    return (" " if True else "").join(out)

def line_desc(ws, line):
    return max(font(*style(w, line)[:2]).getmetrics()[1] for w in ws)

ev = []
for pi, pg in enumerate(pages):
    flat = [w for l in pg for w in l]
    nxt = pages[pi + 1][0][0]["t"] if pi + 1 < len(pages) else None
    p_end = flat[-1]["end"] + 0.35
    if nxt is not None and nxt - flat[-1]["end"] < 1.0: p_end = nxt
    w1_final = line_w(pg[0], 0); w2_final = line_w(pg[1], 1) if len(pg) > 1 else 0
    for k, w in enumerate(flat):
        st = w["t"]; en = flat[k + 1]["t"] if k + 1 < len(flat) else p_end
        if en - st < 0.02: continue
        shown = flat[:k + 1]
        l1 = [x for x in pg[0] if x in shown]; l2 = [x for x in pg[1] if x in shown] if len(pg) > 1 else []
        # Cove (measured): block is centred on the page's FINAL width and fixed from the first word; lines left-aligned
        x0 = (W - max(w1_final, w2_final)) / 2
        # line 2: Cove centres it when it closes a phrase or is about as wide as line 1, else left-aligns it
        center2 = len(pg) > 1 and (closes(pg[1][-1]) or w2_final >= 0.85 * w1_final)
        for li, lw in enumerate([l1, l2]):
            if not lw: continue
            gap2 = LINEGAP + (13 if len(pg) > 1 and any(x["serif"] for x in pg[1]) else 0)   # serif line 2 is taller
            yb = base_for(flat[0]["t"]) + gap2 * li + line_desc(lw, li)
            xl = x0 + (max(w1_final, w2_final) - w2_final) / 2 if (li == 1 and center2) else x0
            for layer, white in ((0, False), (1, True)):
                txt = run(lw, li, w, white)
                if layer == 0:
                    if os.environ.get("COVE_SHADOW") == "strong":   # white beard or white food behind the captions (pack captions.shadow "strong", 2026-12-27)
                        pos = f"\\an1\\pos({xl + 1:.0f},{yb + 2:.0f})\\1c&H000000&\\blur7\\bord6\\3c&H000000&\\shad0"
                    else:
                        pos = f"\\an1\\pos({xl + 2:.0f},{yb + 4:.0f})\\1c&H000000&\\blur6\\bord2\\3c&H000000&\\shad0"
                else:
                    pos = f"\\an1\\pos({xl:.0f},{yb:.0f})\\1c&HFFFFFF&\\bord0\\shad0"
                ev.append(f"Dialogue: {layer},{ts(st)},{ts(en)},Cove,,0,0,0,,{{{pos}}}{txt}")

hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cove,{SANS_N},{ass_fs(SANS_F, EM1)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,1,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open(OUT, "w", encoding="utf-8").write(hdr + "\n".join(ev) + "\n")
print(len(pages), "pages;", " | ".join(" / ".join(" ".join(w["w"] for w in l) for l in p) for p in pages))

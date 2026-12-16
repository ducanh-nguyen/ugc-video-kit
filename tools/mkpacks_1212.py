# Christmas batch (user 2026-12-11): script 3 frozen rosemary tree drink, script 4 Christmas immunity tea, script 5 overnight baked cinnamon oats,
# for AMERICAN 1 (Seifu), GREEK GRANDMA, MEXICAN GRANDMA, KOREAN CHEF. Scripts word for word.
# Scripts word for word as the AMERICAN 1 versions; own cuisine book; CTA + book shots generated (no library for these presets).
# usage: python mkpacks_chars.py <ref pack.json (AMERICAN 1 sandwich)> <out dir>
import json, re, os, sys, math
ref = json.load(open(sys.argv[1], encoding="utf-8"))
F = {f["n"]: f for f in ref["frames"]}; C = {c["n"]: c for c in ref["clips"]}
def sec(txt, name):
    m = re.search(name + r":\n(.*?)(?=\n\n[A-Z +]+:\n|\Z)", txt, re.S); return m.group(1).strip()
fp = F[2]["prompt"]; IDENT, IQ = sec(fp, "IDENTITY"), sec(fp, "IMAGE QUALITY")
def csec(txt, name):
    m = re.search(r"\n" + name + r": (.*?)(?=\n\n[A-Z][A-Za-z ]+: |\Z)", "\n" + txt, re.S); return m.group(1).strip()
cp = C[2]["prompt"]
VOICE, NEG, BG, REAL = csec(cp, "Voice"), csec(cp, "Negative prompt"), csec(cp, "Background sound"), csec(cp, "Realism Lock")
VOICE0 = csec(C[11]["prompt"], "Voice")
REAL += " Keep skin exactly as in the first frame: every wrinkle, pore, sun spot and age mark stays visible in every frame; no smoothing."
for t in (IDENT, IQ, VOICE, NEG, BG, REAL, VOICE0):
    assert not re.search(r"\b(American|suit|Miami|rolex|watch)\b", t, re.I), t[:80]

CHARS = {
 "american-1": dict(preset="AMERICAN 1", face="assets/cast/american.jpg", g="m", pace=3.0,
   book="99 Healthy Swaps", cuisine="American", lib=True,
   outfit="Black slim fitted suit wrapped around muscle body, black shirt inside with one button down and hint of chest opening. Gold rolex watch. A small American flag pin on his suit lapel.",
   outfit_short="black suit, black shirt, gold watch",
   sleeves="black suit sleeves with black shirt cuffs, a gold Rolex watch on his LEFT wrist only",
   pov_outfit="Only the forearms and hands show: black suit sleeves with black shirt cuffs, a gold Rolex watch on his left wrist only. No rings, no logos.",
   watch=", gold watch on the left wrist",
   env="A Miami penthouse overlooking Miami marina yachts, inspired by Brickell. He is in the penthouse's open kitchen: a white Calacatta marble waterfall island with soft grey veining, warm walnut lower cabinets, white handleless upper cabinets, a black induction cooktop, a matte black tap, and floor-to-ceiling glass doors with sheer white curtains opening onto a balcony that looks over the turquoise marina full of white yachts, palm trees and the Brickell towers under a bright blue sky. A small American flag is naturally placed and clearly noticeable in the background.",
   xmas="Decorated for Christmas: a tall Christmas tree with warm white fairy lights and gold ornaments stands by the glass doors, and a fresh pine garland with small warm lights runs along the upper cabinets.",
   counter="white marble counter", island="marble island", stove="black induction cooktop", oven="stainless steel wall oven", fridge="tall stainless steel fridge",
   bookdish=""),
 "korean-chef": dict(preset="KOREAN CHEF", face="assets/cast/korean-chef.jpg", g="m", pace=3.0,
   book="99 Healthy Korean Recipes", cuisine="Korean",
   outfit="A traditional Korean chef jacket in the style of a hanbok jeogori, deep indigo-blue hand-dyed linen, cross-collar wrap front closing left over right, with a crisp white dongjeong collar band along the neckline, simple and elegant, sleeves rolled up. A dark charcoal linen apron over it. No embroidery, no names, no logos.",
   outfit_short="indigo-blue linen hanbok-style chef jacket with the white collar band, sleeves rolled up, dark charcoal apron",
   sleeves="rolled-up indigo-blue linen sleeves",
   env="A high-end Korean fine-dining restaurant open kitchen, out of focus behind his head but instantly readable as Korean: a dark walnut wood shelf with a row of dark-brown glazed onggi earthenware jars, black stone dolsot bowls and pale celadon green ceramic dishes stacked neatly, a wooden hanok-style lattice screen on the wall, a little steam rising from a cooking station. A real working kitchen, not a showroom.",
   counter="dark stone prep counter", island="dark stone prep counter", stove="black gas range", oven="stainless steel oven",
   xmas="Decorated for Christmas: a small Christmas tree with warm white fairy lights and red ornaments in the corner, and a pine garland with small warm lights along the top shelf.", fridge="stainless steel fridge",
   bookdish="a Korean home-cooked dish (bibimbap in a stone bowl with banchan)"),
 "mexican-grandma": dict(preset="MEXICAN GRANDMA", face="assets/cast/mexican-grandma.jpg", g="f", pace=2.9,
   book="99 Healthy Mexican Recipes", cuisine="Mexican",
   outfit="A white cotton Mexican peasant blouse with bright hand-embroidered flowers in red, pink, yellow and green around the square neckline, and a soft woven rebozo shawl in deep red and orange stripes draped over her shoulders.",
   outfit_short="white embroidered peasant blouse and the red-and-orange striped rebozo shawl",
   sleeves="white cotton blouse sleeves",
   env="A warm, lived-in Mexican home kitchen: a wall of colourful hand-painted talavera plates in blue, yellow and white, strings of colourful papel picado paper banners in pink, orange, green and blue, seen behind her at shoulder height (never above her head), a string of dried red chiles, a black stone molcajete with fresh salsa, a stack of corn tortillas wrapped in an embroidered cloth, a red clay olla pot on the stove, a window with bright pink bougainvillea outside. The counter is covered in blue-and-white talavera tiles.",
   counter="talavera-tiled counter", island="talavera-tiled counter", stove="old white gas stove", oven="old white gas oven",
   xmas="Decorated for Christmas (Navidad): a string of warm fairy lights along the shelves, red poinsettias in clay pots on the counter, a small nativity scene on the shelf and a colourful star pinata hanging in the corner.", fridge="old white fridge",
   bookdish="a Mexican home-cooked dish (enchiladas with salsa and lime)"),
 "greek-grandma": dict(preset="GREEK GRANDMA", face="assets/cast/greek-grandma.jpg", g="f", pace=2.9,
   book="99 Greek Recipes", cuisine="Greek",
   outfit="Traditional Greek village grandmother clothes. A black cotton headscarf (mantili) covering her hair, tied at the back of her neck, edged with a thin band of tiny black crocheted lace, set back a little so the white hairline shows. A plain black long-sleeved cotton dress with a modest round neckline, a soft black knitted wool cardigan over it, and a simple white cotton apron with a thin hand-embroidered hem tied at the waist. Clean, simple and worn-in, a real yiayia's everyday clothes, not a costume.",
   outfit_short="black headscarf, black dress, black knitted cardigan and white apron",
   sleeves="black knitted cardigan sleeves",
   env="An old-school Greek island village kitchen, lived-in and slightly worn: rough whitewashed stone walls, dark weathered wooden ceiling beams, open wooden shelves stacked with blue and white hand-painted ceramic plates, jugs and jars, a worn stone countertop with a bowl of lemons, a plain metal olive oil tin, a braid of garlic hanging, a few pots of basil and rosemary, an open window with a faded blue wooden frame showing the deep blue Aegean sea and a rocky coastline outside.",
   counter="worn stone countertop", island="worn stone countertop", stove="old white gas stove", oven="old white gas oven",
   xmas="Decorated for a Greek village Christmas: a small wooden boat (karavaki) with tiny warm lights on the windowsill, a sprig of pine with red ribbons on the shelf, and a plate of melomakarona honey cookies on the counter.", fridge="old white fridge",
   bookdish="a Greek home-cooked dish (moussaka with a Greek salad)"),
}

def gender(t, g):
    if g == "m": return t
    for a, b in [("himself", "herself"), ("Himself", "Herself"), ("him", "her"), ("his", "her"), ("His", "Her"), ("he", "she"), ("He", "She"), ("man", "woman")]:
        t = re.sub(r"\b" + a + r"\b", b, t)
    return t

def build(key, ch):
    G = lambda t: gender(t, ch["g"])
    props = lambda t: (t.replace("marble island", ch["island"]).replace("marble counter", ch["counter"])
                        .replace("black induction cooktop", ch["stove"]).replace("stainless steel wall oven", ch["oven"]))
    HEAD = G("SELFIE-TOO-CLOSE FRAMING (user 2026-12-16): framed like a phone held a little too close to the face: his forehead is cut off by the top edge of the frame, so the top of his head and anything worn on it is outside the picture; his eyes sit in the top quarter of the frame. Never a gap or any wall above his head. Vertical 9:16.")
    # user 2026-12-10: hand shots = MACRO POV CLOSE-UP; never "camera at his own eyes", "phone at his chest" or the whole kitchen
    HANDS = G(f"TRUE FIRST-PERSON VIEW: he is the one holding the phone, so his face, chest, torso, apron and shoulders are NOT in the picture. "
              f"Only his two hands and sleeve cuffs show ({ch['sleeves']}, skin tone and age exactly as the person in the attached reference), BOTH entering from the BOTTOM edge of the frame. "
              "Exactly two hands, five normal fingers each; no other arm or person. Every object rests on the counter or is held by one of these two hands; nothing floats. "
              "No window, wall, shelves or stove in frame: only a thin blurred sliver of counter around the food. Vertical 9:16.")
    STILL = "The background stays exactly as in the photo: same room, same objects, same light, no cut, nothing new appears. Handheld phone movement only, natural micro-shake, no smooth zoom. Characters eyes must remain the exact color as the referenced photo."
    FACE = f"{ch['preset']} face"
    def photo(n, comp, kind, outfit=None, env=None):
        comp = G(props(comp))
        # user 2026-12-10: every photo = IDENTITY, IMAGE QUALITY, OUTFIT, ENVIRONMENT, CAMERA + COMPOSITION; face photo only
        pov = "TRUE FIRST-PERSON VIEW" in comp
        outfit = outfit or ((ch.get("pov_outfit") or f"Only the forearms and hands show: {ch['sleeves']}. No rings, no watch, no logos.") if pov else ch["outfit"])
        env = env or (f"Only the counter surface shows: {ch['counter']}." if pov else ch["env"] + " " + ch["xmas"])
        body = f"\n\nIMAGE QUALITY:\n{IQ}\n\nOUTFIT:\n{outfit}\n\nENVIRONMENT:\n{env}\n\nCAMERA + COMPOSITION + LIGHTING + SCENE:\n{comp}"
        return {"n": n, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": kind, "prompt": f"Photo {n}:\n\nIDENTITY:\n{IDENT}" + body}
    def talkphoto(n, comp): return photo(n, "Extreme close camera framing. " + comp + " Soft frontal key light hitting face directly. Face is the brightest element in the frame. " + HEAD, "talking")
    FILL = ("FRAMING LOCK: the container and the food fill at least two-thirds of the frame and bleed off the bottom and both side edges; "
            "the food is the biggest thing in the picture, every detail sharp. Only his hands and wrists are at the edges; the kitchen is just a thin soft blur at the top of the frame. "
            "Never a wide or medium shot, never the whole counter, never his torso.")
    def cutphoto(n, comp): return photo(n, "MACRO POV CLOSE-UP (user 2026-12-12: tested 5-10 cm, go closer): the phone is held only 0-5 cm above the rim of the container, pointing straight down into it, so the container's opening fills the whole frame. The container and its contents fill the frame edge to edge. " + comp + " Soft natural window light. " + HANDS, "cutaway")
    def HP(right, left):
        return ("HAND LAYOUT (physically exact): "
                f"His right forearm enters from the BOTTOM-RIGHT edge of the frame and his right hand {right}. "
                f"His left forearm enters from the BOTTOM-LEFT edge{ch.get('watch', '')}, and his left hand {left}. "
                "No arm or hand enters from the top or the far side of the frame; the far side of the counter is empty.")
    def BOOKPHOTO(n):
        return talkphoto(n, f"Close-up frame, phone held close at his eye level: the frame runs from the top of his head (touching the top edge) down to just below the book. "
            "He fills 75%-85% of the frame. He holds a hardcover cookbook up close to the camera at upper-chest height with both hands, steady and natural (not thrust at the lens), "
            f"the front cover facing the lens and upright, filling about a third of the frame, his smiling face just above it. The cover is a realistic, slightly worn printed hardcover with a photo of {ch['bookdish']} "
            f"and the title \"{ch['book']}\" in large clear letters: exact title text, sharp and readable, matching the scene lighting and shadows exactly, no other words on the cover. "
            "He holds only this book. Warm, trustworthy smile, looking straight into the lens.")
    def BOOKCU(n):
        p = photo(n, "Extreme close-up, first-person view, the phone 30 cm from the book: his two hands hold the hardcover cookbook flat and upright, the front cover filling most of the frame, "
            f"a photo of {ch['bookdish']} and the title \"{ch['book']}\" in large clear letters: exact title text, sharp and readable, no other words on the cover. "
            "His thumbs rest on the side edges of the cover, fingers behind the book. " + HANDS + " Soft natural window light.", "cutaway")
        return p

    # ---- clip helpers ----
    def length_for(line, minimum=4):
        need = len(line.split()) / ch["pace"] + 1.2   # 2026-12-12: more headroom, lines over ~20 words were cut off
        for L in (4, 6, 8, 10):
            if L >= minimum and L >= need: return L
        return 10 if need <= 10.7 else None   # CTA2 (26 words) is a reused 10 s clip
    def tail(): return f"\n\nNegative prompt: {NEG}\n\nBackground sound: {BG}\n\nRealism Lock: {REAL}"
    def talkprompt(n, img, line, motion, hands):
        return f"Scene {n} - {img}:\n\nVoice: {VOICE}\n\nLine: {line}\n\nMotion: {G(props(motion))} {G(props(hands))} {STILL}" + tail()
    def cutprompt(n, img, L, motion, locks):
        return (f"Scene {n} - {img}:\n\nVoice: {VOICE0}\n\nLine: (none - silent cutaway, {G('his')} lips are not in the frame, nobody speaks)\n\n"
                f"Motion: [0-{L}s: {G(props(motion))}]. {G(props(locks))} {STILL}" + tail())
    def PUSH(w):
        def f(L):
            a = 2 if L <= 6 else 2.5 if L == 8 else 3
            if L == 4: a = 1.5
            return f"[0-{a}s: quick, short push-in toward his face, about 10-15% closer, landing on \"{w}\"] [{a}-{L}s: slow handheld tilt down toward the counter, then back up to his face]."
        return f
    def SLOW(L): return f"[0-{L}s: slow, gradual handheld push-in toward his face]."
    STILLH = "His hands stay still the whole time; he does not pick up, stir, pour or eat anything."

    # line spec: (key, photo, text, motion(L)->str, hands, split_at or None)
    CTA = ["If you want more healthy recipes like this, my recipe cookbook has 99 recipes for you to try.",
           "You can find it through the link on my profile page, or if you are watching from Facebook the link is down in the captions below.",
           "Comment yes for more recipes like this, and follow me so you don’t miss the next one."]
    BOOKH = "He keeps the book still and upright against his chest the whole time and never lifts it toward the lens."
    def ctaspec(bp, first=None):
        return [("cta1", bp, first or CTA[0], lambda L: f"[0-{L-1.5}s: slow, gradual handheld push-in toward his face] [{L-1.5}-{L}s: quick, short push-in toward his face, about 10-15% closer, landing exactly on \"99\"].", BOOKH, None),
                ("cta2", bp, CTA[1], lambda L: f"[0-2s: quick, short push-in toward his face, about 10-15% closer, landing on \"link\"] [2-{L}s: slow, gradual handheld push-in toward his face].", BOOKH, None),
                ("cta3", bp, CTA[2], lambda L: f"[0-1s: quick, short push-in toward his face, about 10-15% closer, landing exactly on \"Comment yes\"] [1.5-{L}s: slow, gradual handheld push-in toward his face].", BOOKH, None)]

    out = {}
    def assemble(slug, title, frames, lines, cuts_spec, cues_spec, serif, extra=None):
        # 1. talking clips (lines split where one clip can't hold them), CTA last
        clips, partmap = [], {}
        n = 0
        for key, img, text, motion, hands, split in lines:
            parts = [text] if not split else [text[:text.index(split)].strip(), text[text.index(split):].strip()]
            if not split: assert length_for(text), f"{slug}/{key}: line too long for one 10 s clip at pace {ch['pace']}"
            partmap[key] = []
            for i, pt in enumerate(parts):
                n += 1; L = length_for(pt)
                mot = motion(L) if i == 0 else (split_motion.get(key, SLOW))(L)
                clips.append({"n": n, "image": img, "length": f"{L}s", "line": pt, "kind": "talking", "prompt": talkprompt(n, img, pt, mot, hands)})
                partmap[key].append((n, pt))
        cta_clip = partmap["cta1"][0][0]
        # 2. cutaways
        cutn = {}
        for ckey, img, L, motion, locks in cuts_spec:
            n += 1; cutn[ckey] = n
            clips.append({"n": n, "image": img, "length": f"{L}s", "line": "", "kind": "cutaway", "prompt": cutprompt(n, img, L, motion, locks)})
        # 3. cues: ("w", linekey, word) / ("s", linekey[, offset])
        def ref(r):
            if r[0] == "s":
                d = {"clip": partmap[r[1]][0][0], "at": "start"}
                if len(r) > 2: d["offset"] = r[2]
                return d
            for cn, pt in partmap[r[1]]:
                if re.search(r"(?<![\w'])" + re.escape(r[2]) + r"(?![\w'])", pt): return {"clip": cn, "word": r[2]}
            raise SystemExit(f"{slug}: cue word {r[2]!r} not in line {r[1]}")
        cuts = []
        for ckey, s, e, src, *flags in cues_spec:
            d = {"clip": cutn[ckey], "start": ref(s), "end": ref(e), "src": src}
            if d["end"].get("at") == "start" and "offset" not in d["end"]: d["end"]["offset"] = 0.12
            if flags: d["join_fix"] = True
            cuts.append(d)
        # every split join must be under a cutaway
        for key, parts in partmap.items():
            for (a, _), (b, _) in zip(parts, parts[1:]):
                assert any(_spans(c, a, b, partmap) for c in cuts), f"{slug}: split join {a}->{b} ({key}) not covered"
        script = " ".join(t for _, _, t, *_ in lines)
        p = {"v": 2, "name": f"{title} ({ch['preset']})", "slug": slug,
             "settings": {"section": "master", "imodel": "Nano Banana 3", "iresolution": "2k", "vmodel": "Omni 1.2", "framesPerPrompt": 4, "resolution": "720p", "preset": ch["preset"]},
             "files": {f"{ch['preset']} face": ch["face"]},
             "frames": frames, "clips": clips,
             "edit": {"cuts": cuts, "pool": [], "cta_clip": cta_clip, "plain": True},
             "captions": {"serif": serif, "zones": []}, "anchor": "photo 1", "script": script, "book": ch["book"]}
        if extra: p.update(extra)
        out[slug] = p
    def _spans(c, a, b, partmap):
        return c["start"]["clip"] == a and (c["end"]["clip"] == b and c["end"].get("word") or c["end"]["clip"] > b)
    split_motion = {}

    def bookframes(n):
        """(frames, book photo n, book close-up n). AMERICAN 1 has a CTA library: its book shot is copied in by hand
        (assets/cta/AMERICAN 1/book.png -> frames/Fnn.png) and never generated; the others get a book photo + close-up."""
        if ch.get("lib"):
            return ([{"n": n, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": "talking", "manual": "assets/cta/AMERICAN 1/book.png",
                      "prompt": f"Photo {n}: (not generated: the AMERICAN 1 CTA library book shot, copied in by hand to frames/F{n:02d}.png)"}], n, n)
        return [BOOKPHOTO(n), BOOKCU(n + 1)], n, n + 1
    FIX = "the phone stays still, no zoom, no push-in"   # 2026-12-11: no push-in in hands-only cutaways
    def sidephoto(n, comp):   # a glass is shot from the side and a little above, as close as the macro POV rule
        return photo(n, "MACRO CLOSE-UP: the phone is held low, only 15-20 cm from the glass, looking at it from slightly above (about 30 degrees down), so only the counter surface is behind it. "
                     "The glass fills the frame from the top edge to the bottom edge. " + comp + " Soft natural window light. " + HANDS, "cutaway")
    SLEEVE_ONLY = ch.get("pov_outfit") or f"Only the forearms and hands show: {ch['sleeves']}. No rings, no watch, no logos."
    W = lambda k, w: ("w", k, w); S = lambda k, *o: ("s", k) + o
    BOOKCUE = lambda: [("book", W("cta1", "99"), S("cta2", 0.5), 0.3, "jf"), ("book", W("cta2", "captions"), S("cta3", 0.4), 2.0, "jf")]
    BOOKCLIP = lambda img: ("book", img, 4, "very slow handheld push-in toward the title; the book stays still and upright", "Exactly one book; the cover, its photo and the title letters stay exactly as in the photo; nothing else appears.")

    # =============== 2026-12-12 batch: mousse, pea jar salad, bell-pepper burgers ===============
    # Built-in locks (user-approved speed-ups 2026-12-11): LIQUID LOCK on every pour, COUNT locks, REAL-WORLD SCALE LOCK on
    # anything held near the lens, no push-in in hands-only cutaways (FIX), CTA + book clips reused from the QC-passed
    # 2026-12-11 tree-drink job (same three CTA lines word for word), so no book photo or CTA clip is generated.
    TREE = f"jobs/2026-12-11 - xmas-tree-drink-{key}"
    def bookreuse(n):
        fr = [{"n": n, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": "talking", "manual": f"{TREE}/frames/F10.png",
               "prompt": f"Photo {n}: (not generated: the QC-passed book shot from {TREE}, frame F10, copied in by hand)"}]
        if ch.get("lib"):
            return fr, n, n
        fr.append({"n": n + 1, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": "cutaway", "manual": f"{TREE}/frames/F11.png",
                   "prompt": f"Photo {n+1}: (not generated: the book close-up crop from {TREE}, frame F11, copied in by hand)"})
        return fr, n, n + 1
    CTA_FIRST = "If you want more recipes like this, my recipe cookbook has 99 recipes for you to try."
    def LIQ(what, vessel): return (f"LIQUID LOCK: one clear, continuous, clearly visible stream of {what} runs from the {vessel} into the container the whole time; "
                                   f"the {vessel} holds only {what}; nothing else pours, nothing splashes out.")
    def SCALE(obj): return (f"REAL-WORLD SCALE LOCK: the hand and the {obj} keep real-life proportions (an adult hand is about 19 cm long); "
                            "the object is close to the lens but never bigger than real life relative to the hand holding it.")
    HELD = "He holds it still the whole time; he does not lift, tilt, shake, eat from or put it down; nothing in it changes."
    CUT_TAIL = "Exactly two hands at most, five normal fingers each; no third hand; nothing floats; every object keeps its shape and count."

    # ================= SCRIPT 1: TOFU CHOCOLATE MOUSSE =================
    JUG = "a tall clear square blender jug with a black handle"
    BOWL = "a cream-white footed ceramic serving bowl with a scalloped rim"
    MOUSSE = ("THE MOUSSE (exact, the same in every photo that shows it set): thick, glossy, smooth dark-brown chocolate mousse, set firm enough to hold soft swirls and peaks, "
              f"in {BOWL}")
    fr = [talkphoto(1, "He stands very close to the camera behind the marble island and holds out toward the lens, at chest height in the centre of the frame, with both hands, a wide white ceramic bowl "
                       "holding exactly two large rectangular blocks of white silken tofu. " + "CLOSE-UP LOCK (user 2026-12-12: 'closer'): the bowl of tofu is so close to the lens that it looks about to fall out of the screen (user 2026-12-12 round 2): it fills the bottom 55-60% of the frame, is cut off by the bottom edge and both side edges, with a slight wide-angle stretch; his face sits just above it. The two tofu blocks are big, sharp and clearly white; his face is right above the bowl." + " HEADROOM LOCK (user, said twice): the top edge of the frame cuts straight through the top of his hair, so a strip of his hair is outside the picture; no wall and no empty space at all above his head. " + SCALE("bowl") + " Playful, knowing smile, looking straight into the lens. He holds only this bowl."),
          talkphoto(2, f"He stands right behind the marble island, leaning in towards camera, both hands resting flat on the counter, nothing in his hands, looking up into the lens mid-sentence, relaxed and confident. "
                       f"He leans in close, his face big in the upper half. FOREGROUND LOCK: {BOWL} full of glossy chocolate mousse stands on the counter so close to the lens that it looks about to fall out of the screen: big and sharp, filling the bottom half of the frame, cut off by the bottom edge and both side edges; beside it, smaller, a glass bowl of melted dark chocolate, a small espresso cup, a small brown bottle of vanilla extract and a bottle of sugar-free syrup. HEADROOM LOCK (user, said twice): the top edge of the frame cuts straight through the top of his hair, so a strip of his hair is outside the picture; no wall and no empty space at all above his head."),
          talkphoto(3, f"He stands very close to the camera and holds up in his left hand, close to the lens at chest height in the centre of the frame, {BOWL} full of the set chocolate mousse. {MOUSSE}. "
                       "His right hand holds a small gold spoon resting in the mousse. " + "CLOSE-UP LOCK (user 2026-12-12: 'closer'): the bowl of mousse is so close to the lens that it looks about to fall out of the screen (user 2026-12-12 round 2): it fills the bottom 55-60% of the frame, is cut off by the bottom edge and both side edges, with a slight wide-angle stretch; his face sits just above it. His face is right above it." + " HEADROOM LOCK (user, said twice): the top edge of the frame cuts straight through the top of his hair, so a strip of his hair is outside the picture; no wall and no empty space at all above his head. " + SCALE("bowl") + " Big, delighted smile, looking straight into the lens."),
          cutphoto(4, f"Looking down into {JUG}, empty. Two large rectangular blocks of white silken tofu slide down from a white bowl into the jug, one already at the bottom. "
                      + HP("tips the white bowl over the jug so the tofu slides in", "holds the blender jug by its handle") + " " + CUT_TAIL),
          cutphoto(5, f"The phone is only 10-15 cm above the jug opening, so the jug's mouth fills the frame edge to edge. Looking down into {JUG} with two blocks of white tofu at the bottom. A thick, glossy ribbon of melted dark chocolate pours onto the tofu. "
                      + HP("tilts a glass bowl of melted dark chocolate over the jug, pouring", "holds the blender jug by its handle") + " " + LIQ("melted dark chocolate", "glass bowl") + " " + CUT_TAIL),
          cutphoto(6, f"Looking down into {JUG}: white tofu half covered in melted dark chocolate. A thin amber stream of sugar-free syrup drizzles over it. "
                      + HP("tilts a small clear bottle of amber sugar-free syrup over the jug", "holds the blender jug by its handle") + " " + LIQ("amber syrup", "bottle") + " " + CUT_TAIL),
          cutphoto(7, f"Looking down into {JUG}: tofu, melted chocolate and syrup. A thin stream of dark espresso pours in from a small white espresso cup. "
                      + HP("tilts the small white espresso cup over the jug, pouring", "holds the blender jug by its handle") + " " + LIQ("dark espresso", "espresso cup") + " " + CUT_TAIL),
          cutphoto(8, f"Looking down into {JUG}: tofu, melted chocolate, syrup and espresso. A small metal teaspoon of dark vanilla extract tips its drops onto the chocolate. "
                      + HP("tips a teaspoon of vanilla extract over the jug", "holds a small brown vanilla bottle upright, resting on the counter beside the jug") + " " + LIQ("vanilla extract", "teaspoon") + " " + CUT_TAIL),
          sidephoto(9, f"{JUG[0].upper() + JUG[1:]} with its black lid on, standing on a white blender base, full to two-thirds with smooth, light-brown chocolate mousse mixture spinning in a vortex. "
                       "Only his right hand shows, from the top-right edge, pressing flat on the lid; no other hand. Exactly one hand with five normal fingers."),
          cutphoto(10, f"Looking down into {BOWL}, already half full of smooth dark chocolate mousse. A thick, glossy ribbon of the mousse pours in from the tilted {JUG[2:]}, folding over itself. "
                       + HP("tilts the blender jug by its handle, pouring", "holds the rim of the serving bowl") + " " + LIQ("thick chocolate mousse", "blender jug") + " " + CUT_TAIL),
          photo(11, f"SELFIE VIEW FROM INSIDE THE FRIDGE (user 2026-12-12 round 2: 'a selfie view, as if the phone is in selfie mode inside the fridge, and we see the character putting the bowl in'): the phone stands on a glass shelf deep inside the open fridge, facing out toward the kitchen. "
                    f"He leans in through the open fridge door, his face and shoulders big in the upper half of the frame, smiling into the fridge, and with one hand sets {BOWL}, covered with a clear lid (inside, the smooth dark chocolate mousse), down on the glass shelf right in front of the lens, so close it fills the bottom half of the frame. "
                    "The white fridge walls and shelf edges frame the picture, cold white fridge light on his face, his kitchen softly behind him. Exactly one hand. Vertical 9:16.",
                "talking"),
          cutphoto(12, MOUSSE + ", chilled and set. A small gold spoon lifts out one big, glossy, thick scoop of the mousse, which holds its shape on the spoon. "
                       + HP("lifts the gold spoon with the scoop of mousse up from the bowl", "holds the rim of the serving bowl") + " " + CUT_TAIL)]
    bf, BK, BKC = bookreuse(13); fr += bf
    S1 = ["If you add tofu, dark melted chocolate, sugar free syrup, espresso and vanilla extract to a blender,",
          "then chill that for a couple of hours,",
          "you'll have a high-protein, dairy-free chocolate mousse that's easy on your digestion and doesn't spike your blood sugar."]
    lines = [("l1", 1, S1[0], lambda L: f"[0-{L}s: slow handheld push-in toward the bowl of tofu and his face].", "He holds the bowl of tofu still at chest height the whole time; the two tofu blocks stay in the bowl; nothing else moves.", None),
             ("l2", 2, S1[1], PUSH("chill"), STILLH, None),
             ("l3", 3, S1[2], lambda L: f"[0-2.5s: quick, short push-in toward the mousse and his face, about 10-15% closer, landing on \"chocolate mousse\"] [2.5-{L}s: slow handheld tilt down to the mousse, then back up to his face].",
              "He holds the bowl still the whole time; the spoon stays resting in the mousse; he does not eat; the mousse keeps its exact shape.", None)
             ] + ctaspec(BK, CTA_FIRST)
    cs = [("tofu", 4, 4, f"the two tofu blocks slide down into the jug and settle at the bottom; {FIX}", "Exactly two tofu blocks, one jug, one bowl; the tofu stays in two whole blocks."),
          ("choc", 5, 4, f"the melted chocolate keeps pouring in one thick ribbon over the tofu; {FIX}", "One jug, one bowl; only melted chocolate pours."),
          ("syrup", 6, 4, f"the syrup keeps drizzling in one thin amber stream; {FIX}", "One jug, one bottle; only syrup pours."),
          ("esp", 7, 4, f"the espresso keeps pouring in one thin dark stream; {FIX}", "One jug, one espresso cup; only espresso pours."),
          ("van", 8, 4, f"the vanilla drops fall from the teaspoon onto the chocolate; {FIX}", "One jug, one teaspoon, one vanilla bottle; the bottle stays upright on the counter."),
          ("blend", 9, 4, f"the mixture spins smoothly inside the closed jug, turning silky; the hand stays flat on the lid; {FIX}", "One jug, one hand; the lid stays on; nothing spills."),
          ("pour", 10, 4, f"the thick mousse keeps pouring from the jug into the bowl and folds over itself; {FIX}", "One jug, one bowl; only mousse pours; it does not overflow."),
          ("chill", 11, 4, f"his hand slides the covered bowl the last few centimetres onto the shelf toward the lens, lets go and pulls back out of the frame while he smiles into the fridge; {FIX}", "One bowl, one lid, one hand; he does not speak; nothing else in the fridge moves."),
          ("scoop", 12, 4, f"the spoon slowly lifts the thick scoop of mousse up out of the bowl; the scoop holds its shape; {FIX}", "One bowl, one spoon; the mousse stays thick and set; nothing drips."),
          BOOKCLIP(BKC)]
    cues = [("tofu", W("l1", "tofu"), W("l1", "dark"), 0.3), ("choc", W("l1", "dark"), W("l1", "sugar"), 0.3), ("syrup", W("l1", "sugar"), W("l1", "espresso"), 0.3),
            ("esp", W("l1", "espresso"), W("l1", "vanilla"), 0.3), ("van", W("l1", "vanilla"), W("l1", "blender"), 0.3), ("blend", W("l1", "blender"), S("l2", 0.6), 0.3, "jf"),
            ("pour", S("l2", 0.6), W("l2", "couple"), 0.3), ("chill", W("l2", "couple"), W("l3", "high-protein"), 0.3, "jf"), ("scoop", W("l3", "high-protein"), W("l3", "easy"), 0.3)] + BOOKCUE()
    assemble(f"mousse-{key}", "Tofu chocolate mousse", fr, lines, cs, cues,
             "tofu,chocolate,syrup,espresso,vanilla,blender,chill,hours,high-protein,dairy-free,mousse,digestion,blood,sugar,99,link,yes")

    # ================= SCRIPT 2: PEA JAR SPOON SALAD =================
    JAR = "a tall 1-litre clear glass mason jar with a wide mouth"
    PEAS = "bright green peas"
    fr = [talkphoto(1, f"He stands very close to the camera behind the marble island and holds up in his right hand, close to the lens at chest height in the centre of the frame, {JAR}, half full of frosty frozen {PEAS}. "
                       "DISTANCE LOCK: the jar is 25 cm from the lens and looks about as tall as his face; his fingers wrap around the lower half of the jar; his face is right above it. "
                       + SCALE("jar") + " Raised eyebrows, curious, playful look straight into the lens. He holds only the spoon and the jar."),
          talkphoto(2, f"He stands right behind the marble island, leaning in towards camera, both hands resting flat on the counter, nothing in his hands, looking up into the lens mid-sentence, relaxed and confident. "
                       f"In the foreground on the counter, big and close to the lens: {JAR} half full of {PEAS}, a small bowl of diced cooked chicken, a small bowl of grated parmesan, a tub of white Greek yogurt, a bottle of olive oil, a small jar of Dijon mustard, a halved lemon and a jar of garlic powder."),
          talkphoto(3, f"He stands very close to the camera and pushes toward the lens with his right hand a big metal tablespoon heaped with creamy pea salad: "
                       f"{PEAS} and diced chicken coated in a pale creamy yogurt dressing; in his left hand, lower and smaller, {JAR} with the same salad. " + "SPOON LOCK (user round 2: 'a spoon with the food in it, larger and closer'): the heaped spoon is so close to the lens that it looks about to fall out of the screen (user 2026-12-12 round 2): it fills the bottom 55-60% of the frame, is cut off by the bottom edge and both side edges, with a slight wide-angle stretch; his face sits just above it. HEADROOM LOCK (user, said twice): the top edge of the frame cuts straight through the top of his hair, so a strip of his hair is outside the picture; no wall and no empty space at all above his head. " + SCALE("jar") + " Big, confident smile, looking straight into the lens. He holds only the spoon and the jar."),
          talkphoto(4, f"He stands very close to the camera. His left hand holds {JAR}, open, full of creamy pea salad ({PEAS} and diced chicken in a pale creamy yogurt dressing), close to the lens at chest height; "
                       "his right hand holds a metal spoon heaped with the salad just below his chin. " + "CLOSE-UP LOCK (user 2026-12-12: 'closer'): the open jar is so close to the lens that it looks about to fall out of the screen (user 2026-12-12 round 2): it fills the bottom 55-60% of the frame, is cut off by the bottom edge and both side edges, with a slight wide-angle stretch; his face sits just above it. HEADROOM LOCK (user, said twice): the top edge of the frame cuts straight through the top of his hair, so a strip of his hair is outside the picture; no wall and no empty space at all above his head. " + SCALE("jar") + " Delighted, satisfied look straight into the lens."),
          cutphoto(5, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 0-5 cm above the jar, so the round jar opening (its rim cut off by the frame edges) and its contents fill the whole frame edge to edge; no counter and no empty space show above or around the jar. Looking down into {JAR}, standing on the counter. Frozen {PEAS} tumble in from a glass measuring cup, the jar already a quarter full. "
                      + HP("tips the glass measuring cup of frozen peas into the jar", "holds the jar steady around its middle") + " " + CUT_TAIL),
          photo(6, f"VIEW FROM INSIDE THE MICROWAVE: the phone sits at the back of a microwave, looking out through the open door. The glass turntable runs across the bottom of the frame. "
                   f"His right hand and forearm ({ch['sleeves']}) reach in from the bottom-right edge and set {JAR}, half full of frozen {PEAS}, on the turntable close to the lens. "
                   "Only this one hand and forearm are in the picture; his face, chest and other hand are NOT in the frame; exactly one hand with five normal fingers. Beyond the open door the kitchen is a soft warm blur. Warm microwave light. Vertical 9:16.",
              "cutaway", outfit=SLEEVE_ONLY, env=f"Inside a microwave: a glass turntable and plain inner walls. Beyond the open door, {ch['cuisine']} kitchen with Christmas lights, very soft and out of focus."),
          cutphoto(7, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 0-5 cm above the jar, so the round jar opening (its rim cut off by the frame edges) and its contents fill the whole frame edge to edge; no counter and no empty space show above or around the jar. Looking down into {JAR}, half full of warm {PEAS}. A big spoonful of diced cooked white chicken drops in on top of the peas. "
                      + HP("tips a small bowl of diced chicken into the jar", "holds the jar steady around its middle") + " " + CUT_TAIL),
          cutphoto(8, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 0-5 cm above the jar, so the round jar opening (its rim cut off by the frame edges) and its contents fill the whole frame edge to edge; no counter and no empty space show above or around the jar. Looking down into {JAR}: {PEAS} with diced chicken on top. A tablespoon of finely grated parmesan falls onto the chicken. "
                      + HP("tips a metal tablespoon of grated parmesan into the jar", "holds the jar steady around its middle") + " " + CUT_TAIL),
          cutphoto(9, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 0-5 cm above the jar, so the round jar opening (its rim cut off by the frame edges) and its contents fill the whole frame edge to edge; no counter and no empty space show above or around the jar. Looking down into {JAR}: peas, chicken and parmesan. Two thick white dollops of Greek yogurt sit on top; a third dollop slides off a tablespoon. "
                      + HP("tips a tablespoon of thick white Greek yogurt into the jar", "holds the jar steady around its middle") + " " + CUT_TAIL),
          cutphoto(10, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 0-5 cm above the jar, so the round jar opening (its rim cut off by the frame edges) and its contents fill the whole frame edge to edge; no counter and no empty space show above or around the jar. Looking down into {JAR}: peas, chicken, parmesan and yogurt. A thin golden stream of olive oil pours over the yogurt from a tablespoon. "
                       + HP("tilts a tablespoon of olive oil over the jar", "holds the jar steady around its middle") + " " + LIQ("golden olive oil", "tablespoon") + " " + CUT_TAIL),
          cutphoto(11, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 0-5 cm above the jar, so the round jar opening (its rim cut off by the frame edges) and its contents fill the whole frame edge to edge; no counter and no empty space show above or around the jar. Looking down into {JAR}: peas, chicken, parmesan, yogurt and oil. A teaspoon of yellow Dijon mustard slides off onto the yogurt. "
                       + HP("tips a teaspoon of Dijon mustard into the jar", "holds the jar steady around its middle") + " " + CUT_TAIL),
          cutphoto(12, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 0-5 cm above the jar, so the round jar opening (its rim cut off by the frame edges) and its contents fill the whole frame edge to edge; no counter and no empty space show above or around the jar. Looking down into {JAR}: peas, chicken, parmesan, yogurt, oil and Dijon. Lemon juice drips in from half a yellow lemon being squeezed over the jar. "
                       + HP("squeezes half a lemon over the jar, cut side down", "holds the jar steady around its middle") + " " + LIQ("lemon juice", "lemon half") + " " + CUT_TAIL),
          cutphoto(13, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 0-5 cm above the jar, so the round jar opening (its rim cut off by the frame edges) and its contents fill the whole frame edge to edge; no counter and no empty space show above or around the jar. Looking down into {JAR}: peas, chicken, parmesan, yogurt, oil, Dijon and lemon. A light dusting of garlic powder, salt and black pepper falls over the top. "
                       + HP("shakes a small jar of garlic powder over the jar", "holds the jar steady around its middle") + " " + CUT_TAIL),
          sidephoto(14, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 8-10 cm from the jar, so close that the jar is cut off by both the top and the bottom edge and fills the full width; no empty space above the lid or the rim. {JAR[0].upper() + JAR[1:]} standing on the counter, full of peas, chicken and white dressing in layers, a white plastic lid being screwed on. "
                        + HP("twists the white lid on at the top of the jar", "holds the jar around its middle") + " " + SCALE("jar") + " " + CUT_TAIL),
          sidephoto(15, f"JAR LOCK (user 2026-12-12: 'no dead space, pot closer'): the phone is only 8-10 cm from the jar, so close that the jar is cut off by both the top and the bottom edge and fills the full width; no empty space above the lid or the rim. {JAR[0].upper() + JAR[1:]}, closed with its white lid, full of {PEAS} and diced chicken evenly coated in a pale creamy dressing. A metal spoon lifts out a heaped spoonful of the creamy pea salad from the open jar mouth. "
                        + HP("lifts the metal spoon of pea salad up out of the jar", "holds the jar around its middle") + " " + CUT_TAIL)]
    bf, BK, BKC = bookreuse(16); fr += bf
    S2 = ["Did you know if you put 2 cups of frozen peas into a jar and microwave it for 1 minute.",
          "It's the start of a high-protein, high-fiber lunch?",
          "Now add a cup of chicken, a tablespoon of parm, 2 tablespoons of yogurt, a tablespoon of oil,",
          "a teaspoon of Dijon, the juice of half a lemon, and a little bit of seasoning like garlic powder, salt and pepper.",
          "Close it up, shake it up, and eat it up.",
          "It's definitely a spoon salad. This is 65 grams of protein to keep you full and 18 grams of fiber that supports a healthy digestion."]
    JH = "He holds the jar still at chest height the whole time; he does not shake, open, tilt or eat from it; nothing inside changes."
    lines = [("l1", 1, S2[0], lambda L: f"[0-2s: quick, short push-in toward the jar and his face, about 10-15% closer, landing on \"frozen peas\"] [2-{L}s: slow handheld push-in toward his face].", JH, None),
             ("l2", 2, S2[1], PUSH("high-protein"), STILLH, None),
             ("l3", 2, S2[2], SLOW, STILLH, None),
             ("l4", 2, S2[3], SLOW, STILLH, None),
             ("l5", 3, S2[4], lambda L: f"[0-{L}s: slow handheld push-in toward the closed jar and his face].", JH, None),
             ("l6", 4, S2[5], lambda L: f"[0-2.5s: quick, short push-in toward his face, about 10-15% closer, landing on \"spoon salad\"] [2.5-{L}s: slow handheld tilt down to the jar, then back up to his face].",
              "He holds the jar and the heaped spoon still the whole time; he does not eat; the salad stays on the spoon.", None)
             ] + ctaspec(BK, CTA_FIRST)
    cs = [("peas", 5, 4, f"the frozen peas keep tumbling into the jar and pile up; {FIX}", "One jar, one measuring cup; only green peas fall."),
          ("micro", 6, 4, f"the hand sets the jar down on the turntable and slowly pulls back out of the frame; {FIX}", "One jar, one hand; no face appears; the jar stays half full of peas."),
          ("chick", 7, 4, f"the diced chicken drops onto the peas and settles; {FIX}", "One jar, one bowl; only diced chicken falls."),
          ("parm", 8, 4, f"the grated parmesan falls onto the chicken; {FIX}", "One jar, one tablespoon; only parmesan falls."),
          ("yog", 9, 4, f"the yogurt slides off the spoon into the jar; {FIX}", "One jar, one tablespoon; only white yogurt."),
          ("oil", 10, 4, f"the olive oil keeps pouring in one thin golden stream; {FIX}", "One jar, one tablespoon; only oil pours."),
          ("dijon", 11, 4, f"the Dijon slides off the teaspoon into the jar; {FIX}", "One jar, one teaspoon; only yellow mustard."),
          ("lemon", 12, 4, f"the lemon is squeezed and juice drips into the jar; {FIX}", "One jar, one lemon half; no seeds fly out."),
          ("season", 13, 4, f"a light dusting of garlic powder falls over the top; {FIX}", "One jar, one spice jar; only a light dusting falls."),
          ("lid", 14, 4, f"the hand twists the white lid shut on the jar; {FIX}", "One jar, one lid; the jar stays upright on the counter."),
          ("spoon", 15, 4, f"the spoon slowly lifts the heaped spoonful of creamy pea salad up out of the jar; {FIX}", "One jar, one spoon; the salad stays on the spoon; nothing drips."),
          BOOKCLIP(BKC)]
    cues = [("peas", W("l1", "frozen"), W("l1", "microwave"), 0.3), ("micro", W("l1", "microwave"), S("l2", 0.5), 0.3, "jf"),
            ("chick", W("l2", "lunch"), W("l3", "parm"), 0.3, "jf"), ("parm", W("l3", "parm"), W("l3", "yogurt"), 0.3), ("yog", W("l3", "yogurt"), W("l3", "oil"), 0.3),
            ("oil", W("l3", "oil"), W("l4", "Dijon"), 0.3, "jf"), ("dijon", W("l4", "Dijon"), W("l4", "lemon"), 0.3), ("lemon", W("l4", "lemon"), W("l4", "seasoning"), 0.3),
            ("season", W("l4", "seasoning"), S("l5"), 0.3), ("lid", S("l5"), W("l5", "eat"), 0.3),
            ("spoon", W("l6", "65"), W("l6", "18"), 0.3)] + BOOKCUE()
    assemble(f"pea-jar-{key}", "Pea jar spoon salad", fr, lines, cs, cues,
             "frozen,peas,jar,microwave,high-protein,high-fiber,lunch,chicken,parm,yogurt,oil,Dijon,lemon,garlic,salt,pepper,shake,spoon,salad,65,protein,18,fiber,digestion,99,link,yes")

    # ================= SCRIPT 3: BELL-PEPPER CHEESEBURGERS =================
    TRAY = "a dark metal half sheet pan lined with white parchment paper"
    def trayphoto(n, comp):   # user 2026-12-12: every tray shot shows the whole tray with the same eight halves
        return photo(n, "TOP-DOWN, the phone held only 25 cm straight above the tray (user round 2: 'why is the tray so far away?'), so the eight pepper halves fill the frame edge to edge and the tray rim is cut off by the frame edges; all eight halves are still fully in the picture. " + comp + " Soft natural window light. " + HANDS, "cutaway")
    RAW8 = ("COUNT LOCK: exactly eight bell pepper halves (red, yellow and orange), cut lengthwise with the seeds out, lying cut side up in two neat rows of four on " + TRAY +
            "; each half is filled flat to its rim with raw pink lean ground beef pressed in")
    BAKED = ("THE BAKED HALVES (exact, the same in every photo after the oven): the same bell pepper halves, now soft with lightly charred edges, the beef browned, "
             "each topped with ONE melted golden square cheddar slice with crispy browned edges (a slice, never shredded cheese). COLOUR LOCK: red, yellow and orange halves only, never green")
    TOPPED = BAKED + ", then topped with a few green pickle slices, a little shredded lettuce and a drizzle of pink burger sauce"
    BOX = "a rectangular glass meal-prep box"
    fr = [talkphoto(1, f"HOOK ANGLE COPIED FROM THE REFERENCE (user 2026-12-12): the phone sits low and close just above the near edge of {TRAY} on the marble island, almost at tray height, tilted down only about 20 degrees, like the reference: the nearest beef-filled pepper halves are huge, cut off by the bottom edge, practically falling out of the screen. "
                       f"The tray fills the whole lower half of the frame and bleeds off the bottom and both side edges: {RAW8}, except the one in the middle front, which is an empty red pepper half with a ball of raw beef on it. "
                       "He leans in over the far side of the tray toward the lens, his face close and big in the upper half of the frame, excited, mouth open mid-sentence, looking straight into the lens. "
                       "His right hand presses a flat round metal burger press straight down onto the beef ball in that red pepper half; his left hand holds the far edge of the tray. Exactly two hands." + " HEADROOM LOCK (user, said twice): the top edge of the frame cuts straight through the top of his hair, so a strip of his hair is outside the picture; no wall and no empty space at all above his head."),
          talkphoto(2, f"He stands right behind the marble island, leaning in towards camera, both hands resting flat on the counter, nothing in his hands, looking up into the lens mid-sentence, relaxed and confident. "
                       f"He leans in close, his face big in the upper half." + " HEADROOM LOCK (user, said twice): the top edge of the frame cuts straight through the top of his hair, so a strip of his hair is outside the picture; no wall and no empty space at all above his head. " + f"FOREGROUND LOCK (user 2026-12-12: 'fill the tray up, closer, larger\'): {TRAY} is so close to the lens that the peppers look about to fall out of the screen: the nearest pepper halves are huge and cut off by the bottom edge, and the tray fills the bottom 55% of the frame: {RAW8}. A small jar of burger seasoning stands beside it."),
          talkphoto(3, f"VIEW FROM INSIDE THE OVEN: the phone sits at the back of the open {ch['oven']}, looking out through the open oven door. The oven's dark inner walls, the glowing heating element along the top edge and the metal rack frame the picture. "
                       f"On the rack right in front of the lens: {TRAY} with {BAKED}, sizzling. He bends toward the open oven door, his face close and big in the upper half of the frame, looking straight into the lens, mid-sentence, impressed. "
                       "Both his hands rest on his knees, out of the frame. Warm orange oven glow on his face."),
          talkphoto(4, f"He stands very close to the camera and holds out toward the lens on a metal spatula, at chest height, ONE baked bell pepper half: {BAKED}, no toppings yet. "
                       f"Behind it on the counter, low in the frame, {TRAY} with the other baked halves. DISTANCE LOCK: the pepper half is 20-25 cm from the lens. " + SCALE("pepper half") + " Big grin, looking straight into the lens. He holds only this spatula."),
          talkphoto(5, f"He stands right behind the marble island, leaning in close towards camera, his face big in the upper half, both hands resting flat on the counter, looking up into the lens mid-sentence, proud." + " HEADROOM LOCK (user, said twice): the top edge of the frame cuts straight through the top of his hair, so a strip of his hair is outside the picture; no wall and no empty space at all above his head. " + f"FOREGROUND LOCK: so close to the lens that they look about to fall out of the screen, filling the bottom 55% of the frame and cut off by the bottom and both side edges, a neat row of exactly four of {BOX.replace('a rectangular', 'rectangular')}es with the lids off, each holding exactly two topped bell-pepper cheeseburger halves ({TOPPED})."),
          cutphoto(6, f"Looking down at one red bell pepper half lying cut side up on {TRAY}. A ball of raw pink lean ground beef is pressed down flat into the pepper half, filling it to the rim. "
                      + HP("presses the beef down into the pepper with a flat round metal burger press", "holds the pepper half steady at its side") + " " + CUT_TAIL),
          photo(7, f"TRUE TOP-DOWN BIRD'S-EYE SHOT, about 80 degrees down, the phone 45 cm above the tray: {RAW8}. The tray fills the frame edge to edge. No hands. Soft natural window light. Vertical 9:16.",
                "cutaway", outfit="No person in the picture.", env=f"Only the counter surface shows: {ch['counter']}."),
          trayphoto(8, f"COUNT LOCK (user 2026-12-12: 'match the amount of peppers'): the tray holds exactly eight bell pepper halves (red, yellow and orange; no green) in two rows of four, the same as every other tray shot. Looking down at {TRAY}: raw beef-filled bell pepper halves in rows. A dusting of burger seasoning falls from a small shaker jar over them. "
                      + HP("shakes a small jar of burger seasoning over the tray", "rests flat on the counter beside the tray") + " " + CUT_TAIL),
          trayphoto(9, f"COUNT LOCK (user 2026-12-12: 'match the amount of peppers'): the tray holds exactly eight bell pepper halves (red, yellow and orange; no green) in two rows of four, the same as every other tray shot. Looking down at {TRAY}: seasoned raw beef-filled bell pepper halves, most already topped with a square orange cheddar slice. One more cheddar slice is laid on a half. "
                      + HP("lays one square cheddar slice on a pepper half", "holds a small stack of cheddar slices") + " " + CUT_TAIL),
          photo(10, f"VIEW FROM INSIDE THE OVEN: the phone sits at the back of the open {ch['oven']}, looking out. His two hands in grey oven mitts slide {TRAY} with the eight raw pepper halves (red, yellow and orange, never green), each with one flat square cheddar slice (never shredded cheese), onto the rack right in front of the lens. "
                    "Only the two mitts and forearms show; his face is NOT in the frame. The glowing heating element along the top edge. Warm orange glow. Vertical 9:16.",
                "cutaway", outfit=SLEEVE_ONLY, env=f"Inside an oven: dark walls and a metal rack. Beyond the open door, {ch['cuisine']} kitchen with Christmas lights, soft and out of focus."),
          trayphoto(11, f"COUNT LOCK (user 2026-12-12: 'match the amount of peppers'): the tray holds exactly eight bell pepper halves (red, yellow and orange; no green) in two rows of four, the same as every other tray shot. Looking down at {TRAY} with {BAKED}. A few green pickle slices are laid on one half. "
                       + HP("lays two green pickle slices on a pepper half", "rests flat on the counter beside the tray") + " " + CUT_TAIL),
          trayphoto(12, f"COUNT LOCK (user 2026-12-12: 'match the amount of peppers'): the tray holds exactly eight bell pepper halves (red, yellow and orange; no green) in two rows of four, the same as every other tray shot. Looking down at {TRAY} with {BAKED}, a few topped with pickles. A pinch of shredded green lettuce falls on one half. "
                       + HP("sprinkles shredded lettuce on a pepper half", "rests flat on the counter beside the tray") + " " + CUT_TAIL),
          trayphoto(13, f"COUNT LOCK (user 2026-12-12: 'match the amount of peppers'): the tray holds exactly eight bell pepper halves (red, yellow and orange; no green) in two rows of four, the same as every other tray shot. Looking down at {TRAY} with {BAKED}, topped with pickles and lettuce. A thin zig-zag of pink burger sauce squeezes out over one half. "
                       + HP("squeezes a clear squeeze bottle of pink burger sauce over a pepper half", "rests flat on the counter beside the tray") + " " + LIQ("pink burger sauce", "squeeze bottle") + " " + CUT_TAIL),
          cutphoto(14, f"Looking down into {BOX}, lid off, holding one topped bell-pepper cheeseburger half ({TOPPED}). A second topped half is set in beside it. "
                       + HP("sets the second topped pepper half into the box with a metal spatula", "holds the near edge of the box") + " " + CUT_TAIL)]
    bf, BK, BKC = bookreuse(15); fr += bf
    S3 = ["Did you know if you smash lean beef into a bell pepper, you get a healthy cheese burger?",
          "Eight halves on one sheet pan.",
          "Burger seasoning on top. A slice of cheddar on each. And bake at 425.",
          "20 minutes, and the top goes crispy.",
          "Top it with pickles, lettuce and burger sauce.",
          "Two halves a box. 40 grams of protein. Lunch is done all week."]
    SPH = "He holds the spatula and the pepper half still the whole time; he does not eat, tilt or drop it; it stays one piece."
    lines = [("l1", 1, S3[0], lambda L: f"[0-{L}s: the camera stays low at the tray edge, handheld micro-shake only, a slow push-in toward his face].", "His right hand pushes the burger press down once, flattening the beef into the pepper half, and holds it there; his left hand stays on the tray; the other seven pepper halves do not change.", None),
             ("l2", 2, S3[1], PUSH("Eight"), STILLH, None),
             ("l3", 2, S3[2], SLOW, STILLH, None),
             ("l4", 3, S3[3], lambda L: f"[0-{L}s: the camera stays still inside the oven, handheld micro-shake only, no zoom].", "He stays bent at the open door looking in; the tray and the baked halves stay exactly as in the photo; nothing moves except a little rising heat shimmer.", None),
             ("l5", 4, S3[4], lambda L: f"[0-{L}s: slow handheld push-in toward the pepper half and his face].", SPH, None),
             ("l6", 5, S3[5], PUSH("Two halves"), "His hands stay flat on the counter the whole time; the four boxes stay exactly as they are, two halves in each.", None)
             ] + ctaspec(BK, CTA_FIRST)
    cs = [("smash", 6, 4, f"the press pushes the beef down flat into the pepper half and lifts away; {FIX}", "One pepper half, one press; the pepper keeps its shape; the beef stays inside it."),
          ("pan8", 7, 4, f"the tray stays still, a tiny handheld drift only; {FIX}", "Exactly eight pepper halves in two rows of four; nothing is added or removed; no hands appear."),
          ("seas", 8, 4, f"the seasoning dusts down over the beef; {FIX}", "One tray, one shaker; the eight halves stay in place."),
          ("ched", 9, 4, f"the hand lays the cheddar slice flat on the pepper half; {FIX}", "One cheddar slice is laid; the halves stay in their rows."),
          ("oven", 10, 4, f"the mitts slide the tray onto the rack and pull back out of the frame; {FIX}", "One tray, two mitts; no face appears; the halves stay in their rows."),
          ("pick", 11, 4, f"the hand lays the pickle slices on the pepper half; {FIX}", "One tray; only pickle slices are added; the baked halves keep their shape."),
          ("lett", 12, 4, f"the shredded lettuce falls on the pepper half; {FIX}", "One tray; only lettuce is added."),
          ("sauce", 13, 4, f"the sauce keeps squeezing out in one thin zig-zag; {FIX}", "One tray, one bottle; only pink sauce."),
          ("box", 14, 4, f"the spatula sets the second half into the box and slides out; {FIX}", "One box, exactly two pepper halves, one spatula."),
          BOOKCLIP(BKC)]
    cues = [("smash", W("l1", "smash"), W("l1", "get"), 0.3), ("pan8", W("l2", "Eight"), S("l3", 0.5), 0.3, "jf"), ("seas", S("l3", 0.5), W("l3", "slice"), 0.3),
            ("ched", W("l3", "slice"), W("l3", "bake"), 0.3), ("oven", W("l3", "bake"), S("l4"), 0.3),
            ("pick", W("l5", "pickles"), W("l5", "lettuce"), 0.3), ("lett", W("l5", "lettuce"), W("l5", "burger"), 0.3), ("sauce", W("l5", "burger"), S("l6", 0.6), 0.3, "jf"),
            ("box", S("l6", 0.6), W("l6", "40"), 0.3)] + BOOKCUE()
    assemble(f"pepper-burger-{key}", "Bell-pepper cheeseburgers", fr, lines, cs, cues,
             "smash,beef,bell,pepper,healthy,cheese,burger,Eight,sheet,seasoning,cheddar,bake,425,20,crispy,pickles,lettuce,sauce,box,40,protein,week,99,link,yes")
    return out

allp = {}
for key, ch in CHARS.items():
    allp.update(build(key, ch))
for slug, p in allp.items():
    d = os.path.join(sys.argv[2], slug); os.makedirs(d, exist_ok=True)
    json.dump(p, open(os.path.join(d, "pack.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    gen = sum(int(c["length"][:-1]) for c in p["clips"])
    talks = [(c["n"], c["length"], len(c["line"].split())) for c in p["clips"] if c["kind"] == "talking"]
    print(f"{slug}: {len(p['frames'])} photos, {len(p['clips'])} clips, {gen} s; talking {talks}")
    if "american" in slug: continue
    bad = [m for c in p["clips"] + p["frames"] for m in re.findall(r"\b(gold watch|suit|American flag|marble|induction|Miami)\b", c["prompt"])]
    if bad: print("   LEFTOVER:", sorted(set(bad)))

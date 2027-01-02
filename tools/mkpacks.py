#!/usr/bin/env python3
"""mkpacks: build every character's pack.json for one batch (moved into the kit 2026-12-23 from /root/mkpacks_1223.py, output identical).
usage: python tools/mkpacks.py templates/recipes/<batch>.py <out dir> <key,key,...>
  keys = the "key" of each preset in assets/cast/presets.json (e.g. korean-chef,greek-grandma).
  Characters (outfit, kitchen, outdoor place or home bathroom, sleeves, pace, remedy, skincare ...) come from presets.json "pack"; the shared photo/clip sections from templates/pack-base.json.
  The batch's scripts are in the recipe file; everything else (locks, CTA, FRAMING FIRST, NO MUSIC ...) is here.
History of this builder: mkpacks_1212 -> 1214 -> 1215 -> 1219 -> 1221 -> 1222 -> 1223 (all on the owner server in /root)."""
import json, re, os, sys, math
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) < 4: sys.exit(__doc__)
RECIPE = open(sys.argv[1], encoding="utf-8").read()
ref = json.load(open(os.path.join(KIT, "templates", "pack-base.json"), encoding="utf-8"))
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

_P = json.load(open(os.path.join(KIT, "assets", "cast", "presets.json"), encoding="utf-8"))
CHARS = {p["key"]: dict(preset=name, face="assets/cast/" + p["face"], cta=p.get("cta"), cta_words=p.get("cta_words"), caption_shadow=p.get("caption_shadow"), **p["pack"]) for name, p in _P.items() if isinstance(p, dict) and p.get("pack")}
FILES_EXTRA = {"american-2": "assets/brand/book-99-healthy-swaps.jpg", "american-10": "assets/brand/book-99-healthy-swaps.jpg", "japanese-grandma": "assets/brand/cover-japanese-grandma.jpg"}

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
    STILL = "Each hand keeps its own job on its own side of the picture from the first frame to the last; nothing is passed from one hand to the other and the hands never swap sides. The background stays exactly as in the photo: same room, same objects, same light, no cut, nothing new appears. Handheld phone movement only, natural micro-shake, no smooth zoom. Characters eyes must remain the exact color as the referenced photo."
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
             "captions": {"serif": serif, "zones": [], **({"shadow": ch["caption_shadow"]} if ch.get("caption_shadow") else {})}, "anchor": "photo 1", "script": script, "book": ch["book"]}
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


    # =============== 2026-12-14 batch: banana churro bites, cauliflower cheese, beef potato soup ===============
    # Rules carried from the playbook: CLOSE-UP / HEADROOM / SCALE / LIQUID / COUNT locks, macro POV hand shots,
    # step chaining (setup1214.py), CTA + book clips reused from the 2026-12-11 tree-drink jobs (same three lines),
    # AMERICAN 3 (new, no library): book photo generated with the 99 Healthy Swaps cover attached; close-up = crop.
    # User 2026-12-14 (#19): every clip zooms in smoothly toward the props in use (or the speaker); NO MUSIC on every clip.
    TREE = f"jobs/2026-12-11 - xmas-tree-drink-{key}"
    TOP = ch.get("headtop", "hair")
    HEADR = G(f" HEADROOM LOCK: the top edge of the frame cuts straight through the top of his {TOP}, so a strip of it is outside the picture; no wall and no empty space at all above his head.")
    def CLOSE(obj): return G(f" CLOSE-UP LOCK: the {obj} is so close to the lens that it looks about to fall out of the screen: it fills the bottom 55-60% of the frame, is cut off by the bottom edge and both side edges, with a slight wide-angle stretch; his face sits just above it.")
    def LIQ(what, vessel): return (f"LIQUID LOCK: one clear, continuous, clearly visible stream of {what} runs from the {vessel} into the container the whole time; "
                                   f"the {vessel} holds only {what}; nothing else pours, nothing splashes out.")
    def SCALE(obj): return (f" REAL-WORLD SCALE LOCK: the hand and the {obj} keep real-life proportions (an adult hand is about 19 cm long); "
                            "the object is close to the lens but never bigger than real life relative to the hand holding it.")
    HELD = "He holds it still the whole time; he does not lift, tilt, shake, eat from or put it down; nothing in it changes."
    CUT_TAIL = "Exactly two hands at most, five normal fingers each; no third hand; nothing floats; every object keeps its shape and count."
    CTA_FIRST = "If you want more recipes like this, my recipe cookbook has 99 recipes for you to try."
    def ZOOM(obj): return f"the camera zooms in smoothly toward the {obj}"
    def ZT(obj):   # talking clip: smooth zoom toward the prop and the speaker (user 2026-12-14 #19)
        return lambda L: f"[0-{L}s: {ZOOM(obj)} and his face]."
    def bookframes(n):
        if key == "american-3":   # new character: book photo generated (cover attached), close-up = crop after the pick
            p = talkphoto(n, "Close-up frame, phone held close at his eye level: the frame runs from the top of his durag (touching the top edge) down to just below the book. "
                "He fills 75%-85% of the frame. He holds a hardcover cookbook up close to the camera at upper-chest height with both hands, steady and natural (not thrust at the lens), "
                "the front cover facing the lens and upright, filling about half of the frame, his smiling face just above it. The cover is EXACTLY the attached book cover image: "
                "the \"99 Healthy Swaps\" cookbook, same design, colours, photo and title, every letter sharp and readable, matching the scene lighting and shadows exactly. "
                "He holds only this book. Warm, trustworthy smile, looking straight into the lens.")
            p["attach"] = [FACE, "book cover"]; p["kind"] = "talking"
            cu = {"n": n + 1, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": "cutaway", "crop_of": n,
                  "prompt": f"Photo {n+1}: (not generated: crop of the picked book photo {n}, playbook book close-up rule)"}
            return [p, cu], n, n + 1
        fr = [{"n": n, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": "talking", "manual": f"{TREE}/frames/F10.png",
               "prompt": f"Photo {n}: (not generated: the QC-passed book shot from {TREE}, frame F10, copied in by hand)"}]
        if ch.get("lib"): return fr, n, n
        fr.append({"n": n + 1, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": "cutaway", "manual": f"{TREE}/frames/F11.png",
                   "prompt": f"Photo {n+1}: (not generated: the book close-up crop from {TREE}, frame F11, copied in by hand)"})
        return fr, n, n + 1
    def packphoto(n, comp):   # a package / board on the counter, seen from 20 cm
        return photo(n, "MACRO CLOSE-UP: the phone is held only 20 cm from the item, looking down at about 45 degrees, so the item fills most of the frame and is cut off by the frame edges. "
                     + comp + " Soft natural window light. " + HANDS, "cutaway")
    def noperson(n, comp, env):
        return photo(n, comp + " No hands, no person. Vertical 9:16.", "cutaway", outfit="No person in the picture.", env=env)


    # =============== 2026-12-19 batch: xmas (breakfast casserole), milk (chicken in milk) ===============
    if not ch.get("nat"): sys.exit(f"MKPACKS_ERROR {ch['preset']} has no pack.nat [place, word, people] in assets/cast/presets.json")
    NAT = {key: tuple(ch["nat"])}   # from presets.json pack.nat (2026-12-23)
    PLACE, WORD, WHO = NAT[key]
    CTAL = [("cta1", "That is what my cookbook is built around."),
            ("cta2", f"99 simple {WORD} recipes made with real ingredients, gut friendly dishes that boost your health in ways nobody ever taught you."),
            ("cta3", "You can find the link on my profile page with a Christmas discount for the first 99 people."),
            ("cta4", "Comment YES for more recipes like this, and follow me so you don't miss the next one.")]
    IPADH = ("He holds the tablet still and upright with the screen to the lens the whole time; only his right index finger rests on the lower part "
             "of the screen and slides up a little; the cover on the screen stays exactly as it is, every letter unchanged.")
    def ctaspec2(ip): return [(k, ip, t, ZT("tablet screen"), IPADH, None) for k, t in CTAL]
    Y = f"jobs/2026-12-15 - feta-eggs-{key}"
    NEWPAD = key in ("american-2", "american-10", "japanese-grandma")
    PAGEDISH = {"american-2": "a Hawaiian home-cooked dish (kalua pork with rice and macaroni salad)", "american-10": "a Caribbean home-cooked dish (jerk chicken with rice and peas and fried plantain)"}.get(key) or ch["bookdish"]
    def ipadframes(n):
        if NEWPAD and n != 18:   # milk: copied from the xmas job after its picks
            return [{"n": n + i, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": kd, "ipad": i, "manual": f"jobs/2026-12-19 - xmas-{key}/frames/F{18 + i:02d}.png",
                     "prompt": f"Photo {n+i}: (not generated: tablet CTA photo {i+1}, the picked F{18+i:02d} of xmas-{key})"}
                    for i, kd in enumerate(("talking", "cutaway", "cutaway"))], n, n + 1, n + 2
        if NEWPAD:
            p = talkphoto(n, f"Close-up frame, phone held close at his eye level: the frame runs from the top of his {TOP} (touching the top edge) down to just below the tablet. "
                "He fills 75%-85% of the frame. He holds a large silver tablet computer (an iPad without a case, its back and logo turned away from the lens) up close to the camera "
                "at upper-chest height with both hands, steady and natural (not thrust at the lens), the screen facing the lens and upright, filling about half of the frame, "
                "his smiling face just above it. His right index finger rests on the lower part of the screen, as if scrolling. The screen shows a digital cookbook: "
                "EXACTLY the attached book cover image, full screen: same design, colours, photo and title, every letter sharp and readable, with a soft natural screen glow. "
                "He holds only this tablet. Warm, trustworthy smile, looking straight into the lens.")
            p["attach"] = [FACE, "book cover"]
            c1 = photo(n + 1, "Extreme close-up, first-person view, the phone 30 cm from the tablet: his two hands hold a large silver tablet (an iPad without a case) upright, "
                "the screen filling most of the frame. The screen shows a digital cookbook: EXACTLY the attached book cover image, full screen, same design, colours, photo and title, "
                "every letter sharp and readable. His right index finger touches the lower part of the screen, about to swipe up; his left hand holds the left edge of the tablet. "
                + HANDS + " Soft natural window light.", "cutaway")
            c1["attach"] = [FACE, "book cover"]
            c2 = photo(n + 2, "Extreme close-up, first-person view, the phone 30 cm from the tablet: his two hands hold a large silver tablet (an iPad without a case) upright, "
                f"the screen filling most of the frame. The screen shows an open recipe page of the digital cookbook: a large, bright food photo of {PAGEDISH} fills the top "
                "two-thirds of the screen; below it only soft, blurred lines of text (no readable small text, no fake words). His right index finger rests on the page, "
                "scrolling it up; his left hand holds the left edge of the tablet. " + HANDS + " Soft natural window light.", "cutaway")
            for i, f in enumerate((p, c1, c2)): f["ipad"] = i
            return [p, c1, c2], n, n + 1, n + 2
        return [{"n": n + i, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": kd, "ipad": i, "manual": f"{Y}/frames/F{15 + i:02d}.png",
                 "prompt": f"Photo {n+i}: (not generated: tablet CTA photo {i+1}, the picked F{15+i:02d} of {Y[7:]})"}
                for i, kd in enumerate(("talking", "cutaway", "cutaway"))], n, n + 1, n + 2
    def IPADCLIPS(i1, i2):
        if not NEWPAD: return [("ipad1", i1, 4, "(reused take)", "(reused take)"), ("ipad2", i2, 4, "(reused take)", "(reused take)")]
        return [("ipad1", i1, 4, f"the finger slides slowly up the screen; {ZOOM('tablet screen')}", "Exactly one tablet; the cover, its photo and every title letter on the screen stay exactly as in the photo; nothing new appears."),
                ("ipad2", i2, 4, f"the finger scrolls the recipe page slowly upward, the food photo sliding up the screen; {ZOOM('tablet screen')}", "Exactly one tablet; the page scrolls smoothly; no new objects, no extra fingers.")]
    IPADCUE = lambda: [("ipad1", W("cta1", "built"), S("cta2", 0.5), 0.3, "jf"), ("ipad2", W("cta2", "real"), S("cta3", 0.5), 0.3, "jf"),
                       ("ipad1", W("cta3", "Christmas"), S("cta4", 0.4), 2.2, "jf")]
    IPADSERIF = f",cookbook,99,simple,{WORD},real,ingredients,gut,friendly,health,link,Christmas,discount,yes,follow"
    GLOVE = "folded thick oven gloves"
    STILLB = lambda o: f"He holds the {o} still the whole time; nothing on it moves."

    # =============== 2026-12-22 batch: lasagna, orange (sheet-pan orange chicken), skewers (air-fryer chicken skewers) ===============
    # Scripts word for word as approved 2026-12-22 (script-drafts-2026-12-22.md). CTA = playbook rule (long-life line + iPad cookbook).
    # Every line on its own photo where a line is long (no split joins); talking while preparing is the main shot, overlays now and then.
    PLACE, WORD, WHO = NAT[key]
    if not ch.get("cta"): sys.exit(f"MKPACKS_ERROR {ch['preset']} has no cta (4 lines) in assets/cast/presets.json")
    CTA22 = list(ch["cta"])   # the 4 CTA lines, only copy: presets.json cta (2026-12-23)
    CTASERIF = ch.get("cta_words") or f",{WORD},life,expectancy,simple,real,food,cookbook,99,recipes,link,New,Year,discount,yes,follow"
    _len0 = length_for
    def length_for(line, minimum=4): return _len0(line, 6 if len(line.split()) >= 7 else minimum)   # 2026-12-19: 7 words or more never in 4 s
    # owner 2027-01-02 ("every scene needs to have zoom motions"): an action = the camera zooms INTO the action while it happens; no action = a subtle zoom into the face or the dish, in turn.
    # Replaces the four moves of 2026-12-29 (the side arc and the tilt were no zoom). The seconds follow the spoken line: the edit only shows those.
    _zk = [0]
    ZEND = ". It never pulls back and never stands still. One unbroken shot; he stays where he is, the room and every object stay the same."
    def ZT(obj, keep=""):
        face = _zk[0] % 2 == 0; _zk[0] += 1
        who = f"his face, the {obj} stays in the picture" if face else f"the {obj}, his face stays in the picture"
        def m(L):
            p = min(3, L / 2); p = int(p) if p == int(p) else p
            return f"[0-{p}s: one smooth, gentle zoom straight in toward {who}{keep}; it starts on the very first frame, and after {p} seconds everything is about a third bigger than at the start] [{p}-{L}s: the zoom goes on slowly, without a stop]" + ZEND
        m.obj = obj; return m
    def ZA(target, event, line, keep="his eyes may leave the picture at the top, his voice carries on"):   # the zoom into the action
        p = max(1.5, min(3, round(len(line.split()) / 2.6, 1)))
        return lambda L: (f"[0-{p}s: from the very first moment {event}, and at the same time the phone zooms straight into it, one clear, steady push-in: the {target} comes to the middle of the picture and is twice as big as at the start after {p} seconds; {keep}] "
                          f"[{p}-{L}s: the phone keeps creeping closer to the {target}, slowly]") + ZEND
    ZACT = []      # clip numbers with a zoom into the action, for the edit (tools/cam.py)
    def ZOOMS(lines, acts, **kw):   # acts {line key: (what the camera zooms into, what happens)}; the other lines keep their subtle zoom
        assert set(acts) <= {l[0] for l in lines}, "ZOOMS() names a line that does not exist"
        ZACT[:] = [1] + [i + 1 for i, l in enumerate(lines) if l[0] in acts]
        return [(l[0], l[1], l[2], ZA(*acts[l[0]], l[2], **kw), *l[4:]) if l[0] in acts else l for l in lines]
    def SUPER(food, vessel, act, a, b):
        return lambda L: (f"[0-{a}s: the camera holds on his face and the {food} while he starts speaking] [{a}-{b}s: one fast, continuous zoom past his face and into the {vessel}, while {act}] "
                          f"[{b}-{L}s: the food fills the whole frame and the camera holds]. The voice carries on when the face has left the picture. One unbroken shot, no cut.")
    def T(n, comp, obj, food, look="Friendly, confident look straight into the lens."):
        p = talkphoto(n, comp + CLOSE(obj) + HEADR + " " + look)
        p["prompt"] += G(props("\n\nFOOD STATE (most important" + ("" if n == 1 else ", different from photo 1") + "): " + food)); return p
    def X(n, comp, right, left, food): return cutphoto(n, comp + " " + food + " " + HP(right, left) + " " + CUT_TAIL)
    PK = ("photo", "kind", "words", "action", "hands", "container", "before", "after")
    REUSEPAD = key in ("american-2", "american-10", "japanese-grandma")   # same face as 2026-12-19: the picked xmas tablet photos F18-20
    IPADH = ("He holds the tablet still and upright with the screen to the lens the whole time; only his right index finger rests on the lower part "
             "of the screen and slides up a little; the cover on the screen stays exactly as it is, every letter unchanged.")
    def ipad22(n, first):
        if REUSEPAD:
            return [{"n": n + i, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": kd, "ipad": i, "manual": f"jobs/2026-12-19 - xmas-{key}/frames/F{18 + i:02d}.png",
                     "prompt": f"Photo {n+i}: (not generated: tablet CTA photo {i+1}, the picked F{18+i:02d} of xmas-{key})"} for i, kd in enumerate(("talking", "cutaway", "cutaway"))]
        if not first:   # new face (2026-12-22): made once in the orange job, copied here after its pick
            return [{"n": n + i, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": kd, "ipad": i, "manual": f"jobs/2026-12-22 - orange-{key}/frames/F{15 + i:02d}.png",
                     "prompt": f"Photo {n+i}: (not generated: tablet CTA photo {i+1}, the picked F{15+i:02d} of orange-{key})"} for i, kd in enumerate(("talking", "cutaway", "cutaway"))]
        p = talkphoto(n, f"Close-up frame, phone held close at his eye level: the frame runs from the top of his {TOP} (touching the top edge) down to just below the tablet. "
            "He fills 75%-85% of the frame. He holds a large silver tablet computer (an iPad without a case, its back and logo turned away from the lens) up close to the camera "
            "at upper-chest height with both hands, steady and natural (not thrust at the lens), the screen facing the lens and upright, filling about half of the frame, "
            "his smiling face just above it. His right index finger rests on the lower part of the screen, as if scrolling. The screen shows a digital cookbook: "
            "EXACTLY the attached book cover image, full screen: same design, colours, photo and title, every letter sharp and readable, with a soft natural screen glow. "
            "He holds only this tablet. Warm, trustworthy smile, looking straight into the lens.")
        p["attach"] = [FACE, "book cover"]; p["ipad"] = 0
        Y = f"jobs/2026-12-15 - feta-eggs-{key}"   # hands-only tablet close-ups, same sleeves and cover (no face in them)
        return [p] + [{"n": n + i, "aspect": "9:16", "attach": [FACE], "preset": ch["preset"], "kind": "cutaway", "ipad": i, "manual": f"{Y}/frames/F{15 + i:02d}.png",
                       "prompt": f"Photo {n+i}: (not generated: hands-only tablet close-up, the picked F{15+i:02d} of {Y[7:]})"} for i in (1, 2)]
    def IPADCLIPS(i1, i2):
        return [("ipad1", i1, 4, f"the finger slides slowly up the screen; {ZOOM('tablet screen')}", "Exactly one tablet; the cover, its photo and every title letter on the screen stay exactly as in the photo; nothing new appears."),
                ("ipad2", i2, 4, f"the finger scrolls the recipe page slowly upward, the food photo sliding up the screen; {ZOOM('tablet screen')}", "Exactly one tablet; the page scrolls smoothly; no new objects, no extra fingers.")]
    IPADCUE = lambda: [("ipad1", W("cta1", "like"), S("cta2", 0.5), 0.3, "jf"), ("ipad2", W("cta2", "try"), S("cta3", 0.5), 0.3, "jf"),
                       ("ipad1", W("cta3", "Christmas"), S("cta4", 0.4), 2.2, "jf")]
    # =============== 2026-12-23 batch: shrimp (crumb-topped garlic butter shrimp), buns (flourless potato buns), pie (sweet potato pie) ===============
    # Scripts as approved 2026-12-23 (scripts-2026-12-23.md). CTA = finished dish (rule 2026-12-22), FRAMING FIRST added in the tail.
    def finish(slug, title, fr, lines, cs, cues, serif, rows, dishA, dishB):
        n0 = fr[-1]["n"] + 1   # not len(fr): a recipe may leave photo numbers out (azelaic, 2026-12-28)
        objA, holdA, foodA, shortA = dishA; objB, holdB, foodB, shortB = dishB
        A = T(n0, f"He holds {holdA} up at the lens with both hands, tilted toward it. It never rests on the counter. He holds only this dish: no book, no tablet, no phone.",
              objA, "FINISHED DISH: " + foodA + SCALE(shortA), "Warm, trustworthy smile straight into the lens.")
        B = T(n0 + 1, f"He holds {holdB} up at the lens with both hands, tilted toward it, his face closer to the lens than usual. It never rests on the counter. He holds only this dish: no book, no tablet, no phone.",
              objB, "FINISHED DISH: " + foodB + SCALE(shortB), "Big friendly smile straight into the lens.")
        A["cta_dish"] = 0; B["cta_dish"] = 1
        fr = fr + [A, B]
        imgs = (n0, n0 + 1, n0 + 1 - 1, n0 + 1)
        lines = lines + [(f"cta{i+1}", imgs[i], t, ZT(objA if i % 2 == 0 else objB), STILLB(shortA if i % 2 == 0 else shortB), None) for i, t in enumerate(CTA22)]
        rows = rows + [(n0, "talking", "CTA lines 1 + 3", f"holds the {objA} up at the lens", "both hands", shortA, "finished dish", "unchanged"),
                       (n0 + 1, "talking", "CTA lines 2 + 4", f"holds the {objB} up at the lens", "both hands", shortB, "finished dish", "unchanged")]
        assert [r[0] for r in rows] == [f["n"] for f in fr], f"{slug}: shot plan and photos do not match"
        assert {c[1] for c in lines + cs} == {f["n"] for f in fr if not f.get("ref_only")}, f"{slug}: a photo is not used by any clip"
        assemble(slug, title, fr, lines, cs, cues, serif + CTASERIF, {"shotplan": [dict(zip(PK, r)) for r in rows]})
    OVENV = "VIEW FROM INSIDE THE OVEN: the phone sits at the back of the oven, looking out through the closed glass door. "
    ONRACK = " sits on the rack VERY CLOSE to the lens, cut off by the left and right edges and filling the bottom 60 percent of the frame"
    OVENE = "Inside an oven: dark walls and a metal rack. Beyond the glass door, the kitchen with small warm lights, soft and out of focus. No reflection of any person in the glass."
    GLOW = " The glowing heating element along the top edge, warm orange light."
    K = key

    def near(slug, d):   # owner 2026-12-31: these photos get the closer framing (tools/closer.py) after all other framing texts
        for f in out[slug]["frames"]:
            if f["n"] in d: f["near"] = d[f["n"]]; f["near_who"] = ("his" if ch["g"] == "m" else "her", TOP, bool(ch.get("pet")))
        assert set(d) <= {f["n"] for f in out[slug]["frames"]}, f"{slug}: near() names a photo that does not exist"
    KEEP = ("KEEP CLOSE (most important): the phone never moves back; the face and the object never get smaller than in the first frame, and the top of the head stays cut off by the top edge of the picture "
            "until the last frame, no sky, wall or ceiling above it.")
    def sure(slug, photos={}, motions={}, every=""):   # 2027-01-01: what every re-make had to be told again goes first: photos {n: text}, motions {clip: text}, every = first sentence of each talking clip's motion
        o = out[slug]
        for f in o["frames"]:
            if f["n"] in photos: f["prompt"] = "MUST BE RIGHT: " + G(photos[f["n"]]) + "\n\n" + f["prompt"]
        for c in o["clips"]:
            x = " ".join(s for s in (G(motions.get(c["n"], "")), every if c.get("kind") == "talking" else "") if s)
            if x: assert "Motion: " in c["prompt"]; c["prompt"] = c["prompt"].replace("Motion: ", "Motion: " + x + " ", 1)
        assert set(photos) <= {f["n"] for f in o["frames"]} and set(motions) <= {c["n"] for c in o["clips"]}, f"{slug}: sure() names a photo or clip that does not exist"
    def addphoto(slug, f, action, words):   # a photo no clip starts with (end picture) or that takes over from photo 1
        out[slug]["frames"].append(f); out[slug]["shotplan"].append(dict(zip(PK, (f["n"], "talking", words, action, "as in the photo", "as in the photo", "as in the photo", "as in the action"))))
    def startwith(slug, clip, n):   # the clip starts with photo n instead of its own
        c = next(c for c in out[slug]["clips"] if c["n"] == clip); old = f"Scene {clip} - {c['image']}:"; assert old in c["prompt"]
        c["prompt"] = c["prompt"].replace(old, f"Scene {clip} - {n}:"); c["image"] = n

    # ---------------- the batch's scripts (recipe file) ----------------
    _env = dict(globals()); _env.update(locals())
    exec(compile(RECIPE, sys.argv[1], "exec"), _env)
    return out


def NEUTRAL21(s):   # the picked photo decides which hand does what
    for x, y in ((r"\b(His|Her) right (hand|palm|fingers)", r"One \2"), (r"\b(his|her|the) right (hand|palm|fingers)", r"one \2"), (r"\b(His|Her|The) left hand", "The other hand"), (r"\b(his|her|the) left hand", "the other hand")): s = re.sub(x, y, s)
    return s
allp = {}
for key in sys.argv[3].split(","):
    if key not in CHARS: sys.exit(f"MKPACKS_ERROR no preset with key {key!r} and a pack in assets/cast/presets.json (have: {', '.join(sorted(CHARS))})")
    allp.update(build(key, CHARS[key]))
OLD = "Handheld phone movement only, natural micro-shake, no smooth zoom."
NEW = "Natural handheld micro-shake; the only camera move is the one described above."
NEWFACE = ("FACE ONLY (user 2026-12-21: only the face changes): take ONLY the face, hair and skin from the attached face photo. Ignore everything else in it: "
           "its clothes, its kitchen and any necklace or cross. The clothes, jewellery and kitchen are exactly as written in OUTFIT and ENVIRONMENT; no cross necklace.")

import framing
# 2026-12-23: FRAMING FIRST + larger held food on every talking photo (rule 2026-12-22, was /root/stop1_22.py)
FIRST = "DISTANCE (owner 2026-12-25): the phone is 25 cm from {his} face. The face alone, from chin to forehead, is about 45 percent of the picture height and {his} cheeks nearly reach the side edges; only a thin strip of the room shows left and right, no wall or ceiling above. Never a waist-up or chest-up view. FRAMING FIRST (user 2026-12-22): the top edge of the frame crops through the top of {his} head, zero dead space above it; the held food is big and close to the lens. "
def talk_fix(t):
    m = re.search(r"cuts straight through the top of (his|her) ", t); h = m.group(1) if m else "his"
    if "FRAMING FIRST (user 2026-12-22)" not in t:
        t = t.replace("CAMERA + COMPOSITION + LIGHTING + SCENE:\n", "CAMERA + COMPOSITION + LIGHTING + SCENE:\n" + FIRST.replace("{his}", h), 1)
    return (t.replace("HEADROOM LOCK: the top edge", "HEADROOM LOCK (user 2026-12-22, most important: NO dead space above the head): the top edge")
             .replace("it fills the bottom 55-60% of the frame", "it is very large in the frame (user 2026-12-22: larger and closer to the camera) and fills the bottom 60-65% of the frame"))
for p in allp.values():
    for f in p["frames"]:
        if f["kind"] == "talking" and f.get("framing") != "inspo": f["prompt"] = framing.deco(framing.tight(talk_fix(f["prompt"]))) if f["n"] == 1 else framing.tight(talk_fix(f["prompt"]))   # framing.py: one close distance text, decoration in view; framing "inspo": a shot that copies the framing of the inspo video (owner 2026-12-25, five creams)
import closer
for p in allp.values():
    for f in p["frames"]:
        if f.get("near"): closer.apply(f, *f.pop("near_who"))

# 2026-12-23: remedy characters (presets.json pack.remedy = true) are outdoors making herbal remedies, not cooking.
# Only the photo and clip PROMPTS change; spoken lines, script and captions stay word for word. Cooking packs are untouched.
REMEDY_WORDS = [
    ("the kitchen with small warm lights", "the outdoor scene"),
    ("the kitchen is just a thin soft blur", "the outdoor background is just a thin soft blur"),
    ("the whole kitchen", "the whole scene"),
    ("its clothes, its kitchen", "its clothes, its background"),
    ("jewellery and kitchen are", "jewellery and background are"),
    ("the same kitchen as", "the same outdoor place as"),
    ("the kitchen, the counter and the light", "the outdoor place, the table and the light"),
    ("No window, wall, shelves or stove in frame", "No wall, tower, tree or fire in frame"),
    ("chest, torso, apron and shoulders", "chest, torso and shoulders"),
    ("hardcover cookbook", "hardcover book"), ("digital cookbook", "digital book"),
    ("recipe page", "remedy page"), ("FOOD STATE", "REMEDY STATE"), ("FINISHED DISH", "FINISHED REMEDY"),
    ("this dish", "this remedy"), ("cooking state", "preparation state"),
    (r"\bkitchen\b", "outdoor place"), (r"\bKitchen\b", "Outdoor place"), (r"\bcookbook\b", "book"),
    (r"\bcountertop\b", "table top"), (r"\bcounter\b", "table"), (r"\bfood\b", "remedy"), (r"\bFood\b", "Remedy"),
    (r"\bcooking\b", "preparing"), (r"\brecipes\b", "remedies"), (r"\brecipe\b", "remedy"),
]
# 2027-01-01: pack.indoor = true: the remedy is made in a herb shop, not outdoors (TOPKNOT MAN, HERB COUPLE). Applied after the remedy words.
INDOOR_WORDS = [("the outdoor scene", "the herb shop"), ("outdoor background", "herb shop"), ("No wall, tower, tree or fire in frame", "No wall, shelves or window in frame"),
                (r"over an? (?:very )?low open fire", "on a lit black gas ring with small blue flames"), (r"\b(?:very )?low open fire\b", "low gas flame"), (r"away from the fire\b", "away from the gas ring"),
                (r"(?<!dark )\bstone table\b", "counter"), (r"\bOutdoor place\b", "Herb shop"), (r"\boutdoor place\b", "herb shop"), (r"\btable\b", "counter")]
def indoor(t):
    for a, b in INDOOR_WORDS: t = re.sub(a, b, t)
    return t
REMEDY_LEFT = r"\b(kitchen|cookbook|recipes?|food|dish|apron|cabinets?|Brickell|penthouse|marble)\b"
def keepline(fn, x):   # 2026-12-30: the swaps also changed the SPOKEN line inside the clip prompt ("kitchen salt" -> "outdoor place salt"): the line is taken out first
    line = x.get("line")
    if not line or line not in x["prompt"]: return fn(x["prompt"])
    return fn(x["prompt"].replace(line, "\x00")).replace("\x00", line)
def remedy(t):
    for a, b in REMEDY_WORDS: t = re.sub(a, b, t)
    return t
for slug, p in allp.items():
    if not CHARS.get(slug.split("-", 1)[1], {}).get("remedy"): continue
    p["remedy"] = True
    for x in p["frames"] + p["clips"]: x["prompt"] = keepline(remedy, x)
    if CHARS[slug.split("-", 1)[1]].get("indoor"):
        p["indoor"] = True
        for x in p["frames"] + p["clips"]: x["prompt"] = keepline(indoor, x)
        out = sorted({w.lower() for x in p["frames"] + p["clips"] for w in re.findall(r"\b(outdoors?|open fire|campfire|grass|meadow|field|mountains?)\b", x["prompt"].replace(x.get("line") or "\0", ""), re.I)})
        if out: print(f"INDOOR_CHECK {slug}: STILL HAS " + ", ".join(out) + " (this character is in a herb shop: fix the recipe file before photos)")
    left = sorted({w.lower() for x in p["frames"] + p["clips"] for w in re.findall(REMEDY_LEFT, x["prompt"].replace(x.get("line") or "\0", ""), re.I)})
    print(f"REMEDY_CHECK {slug}: " + ("clean" if not left else "STILL HAS " + ", ".join(left) + " (fix the recipe file before photos)"))


# 2026-12-24: skincare characters (presets.json pack.skincare = true: CLAIRE, JOON, NAOMI) are at home in their own lived-in bathroom
# selling a skincare book, not cooking. Same idea as remedy mode: only the photo and clip PROMPTS change; spoken lines, script and captions stay word for word.
SKIN_WORDS = [
    ("the kitchen with small warm lights", "the bathroom"),
    ("the kitchen is just a thin soft blur", "the bathroom is just a thin soft blur"),
    ("the whole kitchen", "the whole bathroom"),
    ("its clothes, its kitchen", "its clothes, its background"),
    ("jewellery and kitchen are", "jewellery and bathroom are"),
    ("the same kitchen as", "the same bathroom as"),
    ("the kitchen, the counter and the light", "the bathroom, the vanity and the light"),
    ("No window, wall, shelves or stove in frame", "No window, wall, shelves or sink in frame"),
    ("chest, torso, apron and shoulders", "chest, torso and shoulders"),
    ("hardcover cookbook", "hardcover book"), ("digital cookbook", "digital book"), ("recipe page", "book page"),
    ("FOOD STATE", "PRODUCT STATE"), ("FINISHED DISH", "PRODUCT"),
    ("holds only this dish", "holds only this"), ("this dish", "this item"), ("cooking state", "state"),
    (r"\bkitchen\b", "bathroom"), (r"\bKitchen\b", "Bathroom"), (r"\bcookbook\b", "book"),
    (r"\bcountertop\b", "vanity top"), (r"\bcounter\b", "vanity"), (r"\bfood\b", "product"), (r"\bFood\b", "Product"),
    (r"\bcooking\b", "routine"), (r"\brecipes\b", "tips"), (r"\brecipe\b", "tip"), (r"\bdish\b", "item"),
]
SKIN_LEFT = r"\b(kitchen|cookbook|recipes?|food|dish|apron|stove|oven|marble|Christmas|Brickell|penthouse)\b"
def skincare(t):
    for a, b in SKIN_WORDS: t = re.sub(a, b, t)
    return t
for slug, p in allp.items():
    if not CHARS.get(slug.split("-", 1)[1], {}).get("skincare"): continue
    p["skincare"] = True
    for x in p["frames"] + p["clips"]:
        x["prompt"] = keepline(skincare, x)
    # the spoken words are never changed: check them against the line, outside the prompt
    left = sorted({w.lower() for x in p["frames"] + p["clips"] for w in re.findall(SKIN_LEFT, x["prompt"].replace(x.get("line") or "\0", ""), re.I)})
    print(f"SKINCARE_CHECK {slug}: " + ("clean" if not left else "STILL HAS " + ", ".join(left) + " (fix the recipe file before photos)"))

# 2026-12-31: pet characters (presets.json pack.pet = {name, short, photo, look}: SHERYL, SHEILA, BEV) with their own dog in every shot (owner: "do the video with the character and dog in each scene").
# The dog photo goes on every photo as the LAST attached image, with a text that keeps it the same dog. Spoken lines are not touched.
for slug, p in allp.items():
    pet = CHARS.get(slug.split("-", 1)[1], {}).get("pet")
    if not pet: continue
    label = p["settings"]["preset"] + " dog"; p["pet"] = True; p["files"][label] = pet["photo"]
    for f in p["frames"]:
        f["attach"].append(label)
        f["prompt"] += (f"\n\nDOG LOCK (most important after the face): the LAST attached image shows the dog of this person. Exactly one dog is in the picture, and it is exactly that dog: {pet['look']}. Same fur colours, markings, ears, face and the same accessory in the same place. "
                        "Copy only the dog from that image, not its chair, pose or background. Four normal legs, one head, one tail, natural dog anatomy and normal size next to the person. The dog wears nothing else and does not smile like a human.")
    for c in p["clips"]:
        c["prompt"] = c["prompt"].replace("\n\nNegative prompt:", f"\n\nDog: exactly one dog, exactly as in the photo: {pet['look']}. It moves like a real, calm dog: it blinks, sniffs, moves its ears. It never speaks, its mouth never moves with the words, it makes no sound, does not jump away, change size or change its accessory. Only the person speaks.\n\nNegative prompt:", 1)
# 2027-01-01: two people on one face photo (presets.json pack.pair: HERB COUPLE). The one who speaks holds and works; the other is beside them, silent. Spoken lines are not touched.
# pair.turns = true (owner 2027-01-01: "one of them speaks one line each in the video"): they take turns line by line, the woman first.
def HIM(t):   # the pack is written for the woman (g = f): on his lines everything about hands and looks is his
    for x, y in (("herself", "himself"), ("Herself", "Himself"), ("her", "his"), ("Her", "His"), ("she", "he"), ("She", "He")): t = re.sub(r"\b" + x + r"\b", y, t)
    return t
for slug, p in allp.items():
    pair = CHARS.get(slug.split("-", 1)[1], {}).get("pair")
    if not pair: continue
    W, M = pair["who"], pair["partner"]; p["pair"] = True
    talk = [c for c in p["clips"] if c.get("kind") == "talking"]; byn = {c["n"]: c for c in p["clips"]}
    man = {c["n"]: bool(pair.get("turns") and i % 2) for i, c in enumerate(talk)}
    for q in p["edit"]["cuts"]:   # a cutaway shows the hands of the one who is speaking there
        man.setdefault(q["clip"], man[q["start"]["clip"]])
    ofphoto = {}
    for c in p["clips"]:
        if ofphoto.setdefault(int(c["image"]), man[c["n"]]) != man[c["n"]]: sys.exit(f"PAIR_ERROR {slug}: photo {c['image']} is used by both speakers; give each speaker their own photo")
        if c.get("end_image"): ofphoto.setdefault(int(c["end_image"]), man[c["n"]])   # the end picture belongs to the same speaker
    for f in p["frames"]:
        if f.get("manual"): continue
        m = ofphoto[f["n"]]; who, mate = (M, W) if m else (W, M)
        if m:
            k = f["prompt"].index("CAMERA + COMPOSITION"); head, t = f["prompt"][:k], HIM(f["prompt"][k:])
            sl, top = CHARS["herb-couple"]["sleeves"], CHARS["herb-couple"]["headtop"]
            t = t.replace(sl, pair["partner_sleeves"]).replace("his " + top, "his shaved head"); head = head.replace(sl, pair["partner_sleeves"]); f["prompt"] = head + t
        if f["kind"] == "talking":
            f["prompt"] += (f"\n\nTWO PEOPLE LOCK (most important, overrides the DISTANCE and face-size texts above): the attached face photo shows two people and BOTH are in this picture: {W} on the left and {M} on the right, side by side, heads almost touching, both faces exactly as in the face photo, both complete and not hidden. "
                            f"Everything written above about the hands, the held objects and the look is {who}. {mate[0].upper() + mate[1:]} stands close beside with closed mouth, calm, looking into the lens; the arms hang down and the hands are out of the picture. Exactly two people and only two hands in the picture. Still no empty space above the heads.")
        else:
            f["prompt"] += f"\n\nHANDS LOCK: the two hands in this picture are both the hands of {who}. Nobody else is in the picture."
    for c in p["clips"]:
        m = man[c["n"]]; who, mate = (M, W) if m else (W, M); own, oth, He = ("his", "her", "she") if m else ("her", "his", "he")
        if m: c["prompt"] = keepline(HIM, c)
        if c.get("kind") == "talking":
            c["speaker"] = "man" if m else "woman"
            c["prompt"] = c["prompt"].replace("\n\nNegative prompt:", f"\n\nWho speaks: ONLY {who} speaks, in {own} own natural {'deep male' if m else 'female'} voice; only {own} mouth moves with the words. {mate[0].upper() + mate[1:]} never speaks: {oth} mouth stays closed the whole clip, {He} blinks, listens and gives one small nod. Both stay side by side in the picture, same faces, same clothes, same places.\n\nNegative prompt:", 1)
for slug, p in allp.items():
    if slug.split("-", 1)[1] in ("topknot-man", "herb-couple"):   # their face photo also shows a jar or bowl and the shop
        for f in p["frames"]:
            if not f.get("manual") and "\n\nIMAGE QUALITY:" in f["prompt"]: f["prompt"] = f["prompt"].replace("\n\nIMAGE QUALITY:", "\n\n" + indoor(remedy(NEWFACE)).replace("Ignore everything else in it: ", "Ignore everything else in it: the jar or bowl, ") + "\n\nIMAGE QUALITY:", 1)
    if slug.split("-", 1)[1] in ("mexican-grandma", "greek-grandma", "korean-chef", "japanese-chef", "silver-beard", "silver-bob", "amber-glasses", "kabuki-chef", "geisha-chef"):
        for f in p["frames"]:
            if not f.get("manual") and "\n\nIMAGE QUALITY:" in f["prompt"]: f["prompt"] = f["prompt"].replace("\n\nIMAGE QUALITY:", "\n\n" + NEWFACE + "\n\nIMAGE QUALITY:", 1)
    for c in p["clips"]:
        c["prompt"] = NEUTRAL21(c["prompt"])
        c["prompt"] = c["prompt"].replace(OLD, NEW).replace("’", "'")
        c["line"] = c["line"].replace("’", "'")
        if "fast, continuous zoom" in c["prompt"]: c["prompt"] = c["prompt"].replace("the only camera move is the one described above", "the only camera move is the one fast zoom described above")
        if "NO MUSIC" not in c["prompt"]: c["prompt"] += "\n\nNO MUSIC. NO SUBTITLES. NO TEXT ON SCREEN."
    p["script"] = p["script"].replace("’", "'")
    d = os.path.join(sys.argv[2], slug); os.makedirs(d, exist_ok=True)
    json.dump(p, open(os.path.join(d, "pack.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    gen = sum(int(c["length"][:-1]) for c in p["clips"])
    talks = [(c["n"], c["length"], len(c["line"].split())) for c in p["clips"] if c["kind"] == "talking"]
    print(f"{slug}: {len(p['frames'])} photos, {len(p['clips'])} clips, {gen} s; talking {talks}")
    if "american" in slug: continue
    bad = [m for c in p["clips"] + p["frames"] for m in re.findall(r"\b(gold watch|suit|American flag|marble|induction|Miami|durag)\b", c["prompt"])]
    if bad: print("   LEFTOVER:", sorted(set(bad)))

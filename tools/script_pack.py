"""Bracket script -> master-mode pack (2026-12-11).

Usage:
  python script_pack.py JOB --preset "NAME" [--products products.json] [--outfit TEXT] [--no-split-pov]

JOB/input/script.txt holds the script: each [ ... ] line is a photo direction; the spoken lines under it run
until the next [ ]. Writes JOB/input/pack.json (kit format, flow_api.py), JOB/input/master_output.md (the
master prompt's MODE 1 output, all Photo X then all Scene X - N) and JOB/input/shotplan.md (one table to review).

Rules applied (skills/master-prompt/MASTER_PROMPT.txt + PLAYBOOK.md):
  * one [ ] = one photo; a "[POV ... picking X off the shelf then turning selfie view]" bracket becomes TWO photos
    only with --split-pov (default is MODE 1: one [ ] = one photo) (A: hands-only POV pick-up = cutaway, B: selfie holding X = talking), because Omni makes a clip from ONE first
    frame and a face that is not in it drifts (PLAYBOOK: one photo -> one continuous shot). --no-split-pov keeps one.
  * scenes split only at full stops into the word bands 10-13 -> 4s, 14-20 -> 6s, 21-26 -> 8s, 27-32 -> 10s,
    aiming at 27-30; a block under 10 words merges; a sentence over 32 words splits at a comma.
  * Motion: scene 1 opens with a move at 0 s; emphasis push-in on numbers/prices/hook; action push-in toward the
    product when it is named; max 2 moves. Hands-only cutaways: phone still, NO push-in (2026-12-11 lesson).
  * a product named in a bracket or a line attaches its photo (products.json: {"Name": "assets/brand/x_pro.jpg"}).
"""
import argparse, json, os, re

ap = argparse.ArgumentParser()
ap.add_argument("job"); ap.add_argument("--preset", required=True); ap.add_argument("--products")
ap.add_argument("--outfit"); ap.add_argument("--gender", default=None); ap.add_argument("--split-pov", action="store_true", help="optional: POV-then-selfie brackets as two photos (default: MODE 1, one [ ] = one photo)")
a = ap.parse_args()
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = a.job if os.path.isabs(a.job) else os.path.join(KIT, a.job)
MP = open(os.path.join(KIT, "skills/master-prompt/MASTER_PROMPT.txt"), encoding="utf-8").read()
presets = json.load(open(os.path.join(KIT, "assets/cast/presets.json"), encoding="utf-8"))
P = presets.get(a.preset, {})
G = a.gender or P.get("gender", "f")
SHE, HER = ("she", "her") if G == "f" else ("he", "his")
products = json.load(open(a.products, encoding="utf-8")) if a.products else {}

def block(name):   # a text block from the master prompt: the paragraph after "NAME:"
    m = re.search(r"^" + re.escape(name) + r":\s*\n(.+?)(?:\n\s*\n|\n--)", MP, re.M | re.S)
    return m.group(1).strip() if m else None
IMAGE_QUALITY = re.search(r"IMAGE QUALITY:\n(.+?)\n", MP).group(1).strip()
NEG = "no new items appear in the video, only items within the image only. do NOT generate anything new, e.g. extra rings, watches, accessories etc."
BG = "add low natural background sound to whatever environment the character is in."
REAL = re.search(r"Realism Lock: (.+?)\n", MP).group(1).strip()
VOICE = "Speaking with energy and emphasis on important words. Voice sounds natural in the environment that they are in, not robotic or monotone. Fast, punchy, continuous delivery with no pause between sentences."
TAILM = "The background stays exactly as in the photo: same room, same objects, same light, no cut, nothing new appears. Handheld phone movement only, natural micro-shake, no smooth zoom. Characters eyes must remain the exact color as the referenced photo."
outfit = a.outfit or P.get("outfit") or block("OUTFIT " + a.preset) or block(a.preset.replace("AMERICAN", "OUTFIT AMERICA")) or "OUTFIT: set --outfit"
face_label = f"{a.preset} face"

# ---------- parse ----------
raw = open(os.path.join(J, "input", "script.txt"), encoding="utf-8").read()
raw = raw.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
blocks, cur = [], None
for line in raw.splitlines():
    s = line.strip()
    if not s: continue
    m = re.match(r"^\[(.*)\]\s*(.*)$", s)
    if m:
        cur = {"bracket": m.group(1).strip(), "text": m.group(2).strip()}; blocks.append(cur)
    elif cur is None:
        cur = {"bracket": "", "text": s}; blocks.append(cur)
    else:
        cur["text"] = (cur["text"] + " " + s).strip()

def words(t): return len(re.findall(r"[A-Za-z0-9$%']+", t))
def sentences(t):
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9$\"'])", t) if x.strip()]
def band(n):
    return 4 if n <= 13 else 6 if n <= 20 else 8 if n <= 26 else 10
def split_scenes(text):
    sents = []
    for s in sentences(text):
        if words(s) <= 32: sents.append(s); continue
        parts, buf = re.split(r"(?<=,)\s+", s), ""
        for p_ in parts:
            if buf and words(buf + " " + p_) > 30: sents.append(buf); buf = p_
            else: buf = (buf + " " + p_).strip()
        if buf: sents.append(buf)
    out, buf = [], ""
    for s in sents:
        if buf and words(buf + " " + s) > 32: out.append(buf); buf = s
        else: buf = (buf + " " + s).strip()
        if words(buf) >= 27: out.append(buf); buf = ""
    if buf: out.append(buf)
    merged = []
    for b in out:   # a block under 10 words merges with a neighbour (if that stays <= 32)
        if merged and (words(b) < 10 or words(merged[-1]) < 10) and words(merged[-1] + " " + b) <= 32: merged[-1] += " " + b
        else: merged.append(b)
    return merged

def product_in(t):
    hits = [(t.lower().find(k.lower()), k) for k in products if k.lower() in t.lower()]
    return [k for _, k in sorted(hits)]
last_product = [None]
def env_for(br, prev_env):
    b = br.lower()
    if "outside" in b:
        place = re.search(r"outside (.+?)(?: with | holding |$)", br, re.I)
        store = place.group(1) if place else "the store"
        return f"Outside the entrance of {store} at dusk in December: the store front and its lit sign, festive Christmas decorations (garlands, warm string lights, red bows, a decorated tree by the doors), shoppers far in the background, a parking lot softly out of focus."
    if any(k in b for k in ("in store", "walking in", "shelf", "selfie", "pov")) or prev_env is None:
        return "Inside a bright off-price department store at Christmas: the beauty and skincare aisle with long white shelves of boxed creams and serums, fluorescent ceiling light mixed with warm string lights, red and gold Christmas decorations along the top of the shelves, a few shoppers far down the aisle, softly out of focus."
    return prev_env

# ---------- build photos + scenes ----------
frames, clips, cuts, plan = [], [], [], []
env = None
for bi, b in enumerate(blocks):
    br, text = b["bracket"], b["text"]
    env = env_for(br, env) if br else env
    prods = product_in(br) or product_in(text)
    if "holding product" in br.lower() and not prods and last_product[0]: prods = [last_product[0]]
    if prods: last_product[0] = prods[-1]
    pov = re.search(r"POV .*?picking (.+?) off the shelf.*selfie", br, re.I)
    attach_p = [p for p in prods[:1]]
    photos = []
    if pov and a.split_pov:
        pname = (product_in(pov.group(1)) or [pov.group(1).strip()])[0]
        spoken_p = (product_in(text) or [pname])[0]
        if spoken_p != pname: pname = spoken_p   # the visual follows what is SAID (bracket/line mismatch is flagged)
        attach_p = [pname]
        n = len(frames) + 1
        frames.append(dict(n=n, aspect="9:16", kind="cutaway", preset=a.preset, bracket=br, attach=[face_label, pname],
            prompt=f"Photo {n}:\n\nIDENTITY:\nThe first attached reference is used only for the skin tone and age of the hand; no face appears. The second attached reference is the exact product: same shape, colours and label text, sharp and readable. Do not inherit lighting, color grading, clothing, text, buttons or background from the references.\n\nIMAGE QUALITY:\n{IMAGE_QUALITY}\n\nOUTFIT:\nOnly {HER} sleeve cuff shows: {outfit.split('.')[0].lower()}.\n\nENVIRONMENT:\n{env}\n\nCAMERA + COMPOSITION + LIGHTING + SCENE:\nFIRST-PERSON POV from {HER} own eyes, the phone held at chest height facing the shelf. {HER.capitalize()} one hand enters from the bottom-right edge and grips the {pname} on the shelf, lifting it toward the lens; the {pname} is the hero, big and sharp in the lower half of the frame, its label facing the camera and readable. Neighbouring boxes on the shelf are plain and out of focus, no readable text on them. Exactly one hand, five normal fingers; no face, no other person close by. The bottle/box looks realistic, matching the store lighting and shadows exactly. Vertical 9:16."))
        photos.append(("pov", n, pname))
        n = len(frames) + 1
        frames.append(dict(n=n, aspect="9:16", kind="talking", preset=a.preset, bracket=br, attach=[face_label, pname],
            prompt=f"Photo {n}:\n\nIDENTITY:\nThe first attached reference is used for facial identity exactly 1:1. The second attached reference is the exact product: same shape, colours and label text. Do not inherit lighting, color grading, clothing, text, buttons or background from the references.\n\nIMAGE QUALITY:\n{IMAGE_QUALITY}\n\nOUTFIT:\n{outfit}\n\nENVIRONMENT:\n{env}\n\nCAMERA + COMPOSITION + LIGHTING + SCENE:\nSelfie view: {SHE} holds the phone at arm's length at eye level with one hand (the filming arm runs out of the frame edge, no phone visible) and with the other hand holds the {pname} up beside {HER} cheek. Extreme close camera framing. The {pname} dominates the extreme foreground, so close to the lens it is big and bleeds off the bottom edge, label facing the camera, sharp and readable. {SHE.capitalize()} is right behind it, leaning in toward the camera, talking mid-sentence. Soft frontal key light hitting face directly. Face is the brightest element in the frame. The product looks realistic, matching the scene lighting and shadows exactly. Vertical 9:16."))
        photos.append(("talk", n, pname))
    elif br:
        n = len(frames) + 1
        prop = attach_p[0] if attach_p else None
        what = br
        hero = (f"The {prop} dominates the extreme foreground, so close to the lens it is big and bleeds off the bottom edge, label facing the camera, sharp and readable. {SHE.capitalize()} stands directly behind it, also extremely close and leaning in toward the camera." if prop else
                f"Close-up frame: {SHE} fills 75-85% of the frame, zero dead space above {HER} head.")
        selfie = "selfie" in br.lower() or "walking" in br.lower()
        cam = (f"Selfie view: {SHE} holds the phone at arm's length at eye level (the filming arm runs out of the frame edge, no phone visible)" if selfie
               else f"The phone is held at {HER} eye level by someone standing in front of {HER}")
        act = re.sub(r"(?i)^character\s*", "", what).strip()
        if pov:   # strict MODE 1: one photo with her face in it (Omni needs the face in the first frame)
            prop = (product_in(text) or product_in(br) or [prop])[0]; attach_p = [prop]; selfie = True
            cam = f"Selfie view: {SHE} holds the phone at arm's length at eye level (the filming arm runs out of the frame edge, no phone visible)"
            act = f"{SHE} stands at the skincare shelf and has just picked the {prop} off it, holding it up toward the lens with {HER} free hand"
            hero = (f"The {prop} dominates the extreme foreground, so close to the lens it is big and bleeds off the bottom edge, label facing the camera, sharp and readable. "
                    f"{SHE.capitalize()} is right behind it, leaning in toward the camera; the shelf of boxed creams and serums is beside {HER}, softly out of focus.")
        frames.append(dict(n=n, aspect="9:16", kind="talking", preset=a.preset, bracket=br, attach=[face_label] + ([prop] if prop else []),
            prompt=f"Photo {n}:\n\nIDENTITY:\nThe first attached reference is used for facial identity exactly 1:1." + (" The second attached reference is the exact product: same shape, colours and label text." if prop else "") + f" Do not inherit lighting, color grading, clothing, text, buttons or background from the references.\n\nIMAGE QUALITY:\n{IMAGE_QUALITY}\n\nOUTFIT:\n{outfit}\n\nENVIRONMENT:\n{env}\n\nCAMERA + COMPOSITION + LIGHTING + SCENE:\n{cam}. Scene: {act}, talking to the camera mid-sentence. Extreme close camera framing. {hero} Soft frontal key light hitting face directly. Face is the brightest element in the frame." + (" The product looks realistic, matching the scene lighting and shadows exactly." if prop else "") + " Vertical 9:16."))
        photos.append(("talk", n, prop))
    else:   # spoken text before any bracket continues the last photo
        photos.append(("talk", frames[-1]["n"], None))
    talk_img = [p for p in photos if p[0] == "talk"][-1]
    first_clip_of_block = None
    for sc in split_scenes(text):
        cn = len(clips) + 1; L = band(words(sc)); first_clip_of_block = first_clip_of_block or cn
        prod = talk_img[2]
        moves = []
        # emphasis on the first number / price, action push-in on the product name; scene 1 opens at 0 s
        wl = sc.split(); t_of = lambda i: round(min(L - 0.5, i / 3.0), 1)
        num = next((i for i, w in enumerate(wl) if re.search(r"[$0-9]", w)), None)
        pi = next((i for i, w in enumerate(wl) if prod and w.lower().strip(",.") == prod.split()[0].lower()), None)
        if cn == 1: moves.append(f"[0-{min(2, L)}s: quick handheld push-in toward {HER} face, about 10-15% closer, landing on \"{' '.join(wl[:3])}\"]")
        if pi is not None and len(moves) < 2:
            s0 = t_of(pi); moves.append(f"[{s0}-{min(L, s0 + 2)}s: handheld push-in toward the {prod} in {HER} hand as {SHE} names it, then ease back up to {HER} face]")
        busy_until = (t_of(pi) + 2) if pi is not None else (2 if cn == 1 else 0)
        if num is not None and len(moves) < 2 and t_of(num) >= busy_until:
            s0 = t_of(num); moves.append(f"[{s0}-{min(L, s0 + 1)}s: quick push-in toward {HER} face, about 10-15% closer, landing on \"{wl[num].strip(',.')}\"]")
        if not moves: moves.append(f"[0-{L}s: slow, gradual handheld push-in toward {HER} face]")
        clips.append(dict(n=cn, image=talk_img[1], length=f"{L}s", line=sc, kind="talking", attach=[face_label] + ([prod] if prod else []),
            prompt=f"Scene {cn} - {talk_img[1]}:\n\nVoice: {VOICE}\n\nLine: {sc}\n\nMotion: {' '.join(moves[:2])}. {TAILM}\n\nNegative prompt: {NEG}\n\nBackground sound: {BG}\n\nRealism Lock: {REAL}"))
        plan.append((cn, talk_img[1], L, words(sc), sc))
    for kind, fn, pname in photos:
        if kind != "pov": continue
        cn = len(clips) + 1
        clips.append(dict(n=cn, image=fn, length="4s", line="", kind="cutaway", attach=[face_label, pname],
            prompt=f"Scene {cn} - {fn}:\n\nVoice: None. Nobody speaks in this clip: silent cutaway, only natural store sounds.\n\nLine: (none - silent cutaway, no face in frame)\n\nMotion: [0-4s: {HER} hand lifts the {pname} off the shelf and brings it toward the lens, label facing the camera; the phone stays still, no zoom, no push-in]. Exactly one hand; nothing else is picked up. {TAILM}\n\nNegative prompt: {NEG}\n\nBackground sound: {BG}\n\nRealism Lock: {REAL}"))
        last_word = pname.split()[-1]
        cuts.append({"clip": cn, "start": {"clip": first_clip_of_block, "at": "start"}, "end": {"clip": first_clip_of_block, "word": last_word}, "src": 0.3})
        plan.append((cn, fn, 4, 0, f"(cutaway: hand picks {pname} off the shelf; plays over the start of scene {first_clip_of_block} until \"{last_word}\")"))

files = {face_label: f"assets/cast/{P.get('face', 'MISSING-face.jpg')}"}
files.update(products)
serif = sorted({w.strip(",.") for c in clips for w in c["line"].split() if re.search(r"[$0-9]", w)} | {k.split()[0] for k in products if len(k.split()[0]) > 3})
pack = dict(v=2, name=os.path.basename(J), slug=os.path.basename(J).split(" - ")[-1],
            settings=dict(section="master", imodel="Nano Banana Pro", iresolution="2k", vmodel="Omni 1.2", framesPerPrompt=4, resolution="720p", preset=a.preset),
            files=files, frames=frames, clips=clips, script=" ".join(b["text"] for b in blocks),
            edit=dict(pool=[], plain=True, cuts=cuts), captions=dict(serif=",".join(serif), zones=[]))
json.dump(pack, open(os.path.join(J, "input", "pack.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

md = ["# Master output\n"] + [f["prompt"] + "\n" for f in frames]
md.append("Use the attached images and create the videos for me. Each referenced photo is a number, starting with number 1 and moving up incrementally. Each scene will have a number, i.e. Scene 1 - 1. The \"- 1\" represents which photo should be used for that scene. Use the correct photos for the prompts.\n")
md += [c["prompt"] + f"\n\n(Duration: {c['length']})\n" for c in clips]
open(os.path.join(J, "input", "master_output.md"), "w", encoding="utf-8").write("\n".join(md))
sp = ["| Scene | Photo | Length | Words | Line / shot |", "|---|---|---|---|---|"] + [f"| {c} | {p} | {L}s | {w} | {t} |" for c, p, L, w, t in sorted(plan)]
ph = ["", "| Photo | Kind | Bracket | Attach |", "|---|---|---|---|"] + [f"| {f['n']} | {f['kind']} | {f['bracket']} | {', '.join(f['attach'])} |" for f in frames]
tot = sum(int(c["length"][:-1]) for c in clips if c["kind"] == "talking")
open(os.path.join(J, "input", "shotplan.md"), "w", encoding="utf-8").write("\n".join(sp + ph) + f"\n\nTalking time {tot}s before trims; {len(frames)} photos, {len(clips)} clips.\n")
print(f"{len(frames)} photos, {len(clips)} clips ({sum(1 for c in clips if c['kind']=='talking')} talking), talking time {tot}s")
for c, p, L, w, t in sorted(plan): print(f"  S{c:02d} P{p:02d} {L:>2}s {w:>2}w  {t[:100]}")

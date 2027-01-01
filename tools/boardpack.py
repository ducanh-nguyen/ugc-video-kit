"""boardpack: build the review board folder for one batch (owner 2026-12-25: one board, Food / Health / Skin / Pet drop-downs,
one page per character, flags that stay until the owner removes them).

  python tools/boardpack.py [batch]  ->  $REVIEW/board<MMDD>/  manifest.json + ph/<slug>_PNN.jpg (picked photos, 720 px)
                                          + vid/<slug>_vN.mp4 (hard links to the 540p previews from bin/previews)
The board page lives in the artifact (index.html; source: templates/board/index.html, change it there and publish it); upload this folder with publish_files (patch mode, <=256 files
a call, manifest.json last). Flags are in the board db, collection `flags`: {job, char, cat, kind photo|video, n | v+t,
note, type, status open|fixed, fix}; type = the owner's drop-down pick (photo: dead-space-head, closer, both, other;
video: dead-space, glitch, zoom, other). Collection `good`: {job, v, at} = the owner marked version v good to go. Claude sets status 'fixed' + fix (what was done) with db_write after fixing; only the owner
removes a flag (the page deletes it). The manifest is rebuilt from the server each time, so nothing needs merging."""
import json, os, re, sys, glob
from PIL import Image
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REVIEW = os.environ.get("KIT_REVIEW_DIR", "/root/review")
batch = sys.argv[1] if len(sys.argv) > 1 else open(f"{KIT}/.batch").read().strip()
CATS = [("food", "Food", ["korean-chef", "japanese-chef", "mexican-grandma", "greek-grandma", "japanese-grandma", "american-2", "american-10", "silver-beard", "silver-bob", "amber-glasses", "kabuki-chef", "geisha-chef"]),
        ("health", "Health", ["georgian-man", "sardinian-man", "japanese-man", "topknot-man", "herb-couple"]),
        ("skin", "Skin", ["claire", "joon", "naomi"]),
        ("pet", "Pet", ["sheryl", "sheila", "bev"])]
NAMES = {"korean-chef": "Korean Chef", "japanese-chef": "Japanese Chef", "mexican-grandma": "Mexican Grandma", "greek-grandma": "Greek Grandma",
         "japanese-grandma": "Japanese Grandma", "silver-beard": "Isao (Silver Beard)", "silver-bob": "Michiko (Silver Bob)", "amber-glasses": "Tetsuo (Amber Glasses)", "kabuki-chef": "Raizo (Kabuki Chef)", "geisha-chef": "Hanae (Geisha Chef)", "american-2": "American 2", "american-10": "American 10",
         "georgian-man": "Georgian Man", "sardinian-man": "Sardinian Man", "japanese-man": "Japanese Man", "topknot-man": "Ryuji (Topknot Man)", "herb-couple": "Fumiko & Goro (Herb Couple)",
         "claire": "Claire", "joon": "Joon", "naomi": "Naomi",
         "sheryl": "Sheryl", "sheila": "Sheila", "bev": "Bev"}
CAPTION = {"food": "Comment your state if you’re from USA #usa #healthyrecipes",
           "health": "Comment your state if you're from USA #usa #healthtips #healthremedy",
           "skin": "Comment your state if you’re from USA #usa #skincaretips",
           "pet": "Comment your state if you’re from USA #usa #doghealth #dogtreats"}
out = f"{REVIEW}/board{batch[5:7]}{batch[8:10]}"
os.makedirs(f"{out}/ph", exist_ok=True); os.makedirs(f"{out}/vid", exist_ok=True)
jobs = sorted(glob.glob(f"{KIT}/jobs/{batch} - *"))
found = {}
for jd in jobs:
    slug = jd.split(" - ", 1)[1]
    key = next((k for _, _, ks in CATS for k in ks if slug.endswith("-" + k)), None)
    if not key: continue
    p = json.load(open(f"{jd}/input/pack.json"))
    title = re.sub(r"\s*\(.*\)\s*$", "", p.get("name", slug)).strip()
    script = [c["line"] for c in p.get("clips", []) if c.get("kind") == "talking" and c.get("line")]
    cat = next(c for c, _, ks in CATS if key in ks)
    cap = CAPTION[cat]; yt = ""
    for pj in (f"{jd}/post.json", f"{jd}/final/post.json"):
        if os.path.exists(pj):
            try: _p = json.load(open(pj)); cap = _p.get("caption") or cap; yt = _p.get("title") or yt
            except Exception: pass
    # owner 2026-12-25: every photo shows the line it is used for in the video
    byn = {c["n"]: c for c in p.get("clips", [])}; says = {}
    for c in p.get("clips", []):
        if c.get("kind") == "talking" and c.get("line"): says.setdefault(int(c["image"]), []).append({"t": c["line"]})
    for q in (p.get("edit") or {}).get("cuts", []):
        c = byn.get(q["clip"]); a = byn.get(q["start"].get("clip"))
        if not c or not a: continue
        w = q["start"].get("word"); it = {"t": a.get("line", ""), "on": w or "start of the line"}
        L = says.setdefault(int(c["image"]), []); L.append(it) if it not in L else None
    for r in p.get("shotplan", []):   # overlay pictures of the skincare videos: the line they appear on
        if r.get("kind") == "overlay" and r.get("words") and r["words"] != "overlay card in the edit" and int(r["photo"]) not in says:
            says.setdefault(int(r["photo"]), []).append({"t": r["words"], "ov": 1})
    doing = {int(r["photo"]): r.get("action", "") for r in p.get("shotplan", []) if str(r.get("photo", "")).isdigit()}
    order = {}; vo = {int(c["image"]) for c in p.get("clips", []) if c.get("voiceover")}
    for i, c in enumerate(p.get("clips", [])):
        if c.get("kind") == "talking": order.setdefault(int(c["image"]), i)
    for q in (p.get("edit") or {}).get("cuts", []):
        if q["clip"] in byn: order.setdefault(int(byn[q["clip"]]["image"]), q["start"].get("clip", 99) - 0.5)
    photos = []
    for f in p["frames"]:
        n = int(f["n"]); src = f"{jd}/frames/F{n:02d}.png"
        if not os.path.exists(src): continue
        dst = f"{out}/ph/{slug}_P{n:02d}.jpg"
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
            im = Image.open(src).convert("RGB"); im.thumbnail((720, 1280)); im.save(dst, quality=80)
        photos.append({"n": n, "kind": "overlay picture" if any(q.get("ov") for q in says.get(n, [])) else "cutaway" if says.get(n) and all("on" in q for q in says[n]) else "voice-over" if n in vo else "talking", "says": says.get(n, []), "what": doing.get(n, ""), "src": f"ph/{slug}_P{n:02d}.jpg?{int(os.path.getmtime(dst))}"})
    photos.sort(key=lambda x: (order.get(x["n"], 99), x["n"]))   # in the order they play
    vids = []
    for v in sorted(glob.glob(f"{REVIEW}/vid/{slug}_v*.mp4"), key=lambda s: int(re.search(r"_v(\d+)", s).group(1))):
        b = os.path.basename(v); d = f"{out}/vid/{b}"
        if not os.path.exists(d): os.link(v, d)
        vids.append({"v": int(re.search(r"_v(\d+)", b).group(1)), "src": f"vid/{b}"})
    vids.reverse()   # newest first
    if not photos and not vids: continue   # nothing to review yet: no empty page on the board
    found.setdefault(key, []).append({"job": slug, "title": title, "script": script, "caption": cap, "yt": yt, "photos": photos, "videos": vids})
M = {"batch": batch, "title": f"Review board · {batch}",
     "cats": [{"id": c, "name": n, "chars": [{"key": k, "name": NAMES[k], "jobs": found[k]} for k in ks if k in found]} for c, n, ks in CATS]}
json.dump(M, open(f"{out}/manifest.json", "w"), ensure_ascii=False, indent=1)
tot = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs)
print(f"BOARDPACK {out}: {sum(len(j['photos']) for v in found.values() for j in v)} photos, "
      f"{sum(len(j['videos']) for v in found.values() for j in v)} videos, {tot/1e6:.0f} MB (board cap 256 MB)")

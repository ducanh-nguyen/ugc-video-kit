# 2026-12-12 review round: one 2x2 sheet per photo (options 1-4), manifest for the "Storyboard review" artifact.
# usage: mkrev_1212.py <round name> <out manifest> <slug> [slug ...]
import json, os, sys, hashlib, re
from PIL import Image, ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True
rnd, outm, slugs = sys.argv[1], sys.argv[2], sys.argv[3:]
J = "/root/ugc-video-kit/jobs/2026-12-12 - "
NAMES = {"american-1": "Seifu", "greek-grandma": "Greek Grandma", "mexican-grandma": "Mexican Grandma", "korean-chef": "Korean Chef"}
TITLES = {"mousse": "Chocolate mousse", "pea-jar": "Pea jar salad", "pepper-burger": "Bell-pepper burgers"}
picks = json.load(open("/root/picks_1212.json")) if os.path.exists("/root/picks_1212.json") else {}
os.makedirs("/root/review/s5", exist_ok=True)
vids = []
for slug in slugs:
    p = json.load(open(J + slug + "/input/pack.json", encoding="utf-8"))
    v, ch = re.match(r"(mousse|pea-jar|pepper-burger)-(.*)", slug).groups()
    photos = []
    for f in p["frames"]:
        if f.get("manual"): continue
        n = f["n"]; fs = [f"{J}{slug}/frames/F{n:02d}_{q}.png" for q in (1, 2, 3, 4)]
        fs = [x for x in fs if os.path.exists(x)]
        if not fs: continue
        S = Image.new("RGB", (1080, 1920)); h = hashlib.md5()
        for q, x in enumerate(fs):
            h.update(open(x, "rb").read())
            S.paste(Image.open(x).convert("RGB").resize((540, 960)), ((q % 2) * 540, (q // 2) * 960))
        name = f"s5/{slug}_P{n:02d}.jpg"; S.save("/root/review/" + name, quality=80)
        what = f["prompt"].split("SCENE:\n", 1)[-1][:220]
        pk = picks.get(f"{slug}_P{n:02d}")
        ph = {"n": n, "src": f"{name}#{(pk[0] if pk else 1) - 1}", "ver": h.hexdigest()[:8], "kind": f["kind"], "isnew": True,
              "what": (f"Helper picked option {pk[0]}: {pk[1]}. " if pk else "") + what,
              "options": [{"k": q + 1, "src": f"{name}#{q}"} for q in range(len(fs))], "picked": pk[0] if pk else None}
        photos.append(ph)
    vids.append({"job": slug, "title": f"{NAMES[ch]} · {TITLES[v]}", "photos": photos})
old = json.load(open("/root/review/manifest_redo3.json"))
m = {"round": rnd, "note": "", "videos": vids, "finals": [], "finalsBatch": "2026-12-12"}
json.dump(m, open(outm, "w"), indent=1)
print(sum(len(v["photos"]) for v in vids), "photos ->", outm)

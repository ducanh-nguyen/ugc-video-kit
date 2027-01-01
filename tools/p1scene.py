#!/usr/bin/env python3
"""p1scene: every talking photo (except photo 1) also attaches THIS video's photo 1, so the room, clothes and light match (user 2026-12-19).
Moved into the kit 2026-12-23 (was /root/p1scene_1223.py). Idempotent: a photo that already attaches photo 1 is left alone.
usage: python tools/p1scene.py [slug ...]   jobs of the current batch (kit batch); no slugs = every job of the batch.
Run it after tools/mkpacks.py and before the first photo request."""
import glob, json, os, sys
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(KIT)
def _batch():   # KIT_BATCH, else KIT_BATCH in the settings file named by KIT_CONFIG (editor), else .batch (owner, kit batch)
    b = os.environ.get("KIT_BATCH", "").strip(); cfg = os.environ.get("KIT_CONFIG", "")
    if not b and cfg and os.path.exists(cfg):
        for l in open(cfg, encoding="utf-8"):
            if l.startswith("KIT_BATCH="): b = l.split("=", 1)[1].strip().strip("'\"")
    if not b and os.path.exists(".batch"): b = open(".batch").read().strip()
    return b
batch = _batch()
if not batch: sys.exit("No batch set: owner runs  kit batch <YYYY-MM-DD>; editor: export KIT_CONFIG=<your settings file> (it has KIT_BATCH)")
TXT = ("SCENE CONTINUITY (user 2026-12-19): the SECOND attached image is photo 1 of this same video. This shot is filmed moments apart in the SAME room. Copy from it only: the kitchen (same windows and view, same cabinets, same counter, the same New Year decorations in the same places), "
       "the same clothes and watch, and the same light and colours. If the same pot or dish appears in this shot, it is the same one (shape, colour, handles). "
       "Do NOT copy its pose, hands, expression, camera framing or the food and its cooking state: those are exactly as described above.")
TXT_REMEDY = ("SCENE CONTINUITY (user 2026-12-19): the SECOND attached image is photo 1 of this same video. This shot is filmed moments apart in the SAME place outdoors. Copy from it only: the place (same landscape and view, same table, same fire, the same New Year touch in the same place, if any), "
       "the same clothes and the same light and colours. If the same pot, jar, bottle or teapot appears in this shot, it is the same one (shape, colour, handles). "
       "Do NOT copy its pose, hands, expression, camera framing or the remedy and its preparation state: those are exactly as described above.")
TXT_SHOP = TXT_REMEDY.replace("in the SAME place outdoors", "in the SAME herb shop").replace("same landscape and view, same table, same fire, the same New Year touch in the same place, if any", "same wall, shelves, jars and window, same counter")  # 2027-01-01 pack.indoor
TXT_SKIN = ("SCENE CONTINUITY (user 2026-12-19): the SECOND attached image is photo 1 of this same video. This shot is filmed moments apart in the SAME bathroom at home. Copy from it only: the bathroom (same tiles, mirror, sink, shelf, towels and the same everyday things in the same places), "
       "the same clothes and jewellery and the same light and colours. If the same bottle, cotton pad or razor appears in this shot, it is the same one (shape, colour, how full). "
       "Do NOT copy its pose, hands, expression, camera framing or the product and its state: those are exactly as described above.")  # 2026-12-24 skincare mode
TXT_PET = ("SCENE CONTINUITY (user 2026-12-19): the SECOND attached image is photo 1 of this same video. This shot is filmed moments apart in the SAME kitchen at home. Copy from it only: the kitchen (same cabinets, wallpaper or tiles, window, counter and the same everyday things in the same places), "
       "the same clothes, hair, glasses and jewellery, and the same light and colours. If the same bowl, mat, tray or treats appear in this shot, they are the same ones (shape, colour, size). "
       "Do NOT copy its pose, hands, expression, camera framing, where the dog is, or the treats and their state: those are exactly as described above.")  # 2026-12-31 pet mode (the dog photo is the third image)
want = sys.argv[1:]
jobs = [f"jobs/{batch} - {s}" for s in want] if want else sorted(glob.glob(f"jobs/{batch} - *"))
for j in jobs:
    pf = j + "/input/pack.json"
    if not os.path.exists(pf):
        print(j, "has no input/pack.json, skipped"); continue
    p = json.load(open(pf, encoding="utf-8")); d = []
    for f in p["frames"]:
        if f.get("manual") or f["kind"] != "talking" or f["n"] == 1: continue
        if "photo 1" in f["attach"]: continue
        i = [k for k, a in enumerate(f["attach"]) if "face" in a.lower()][-1] + 1
        f["attach"].insert(i, "photo 1"); f["master"] = 1; f["prompt"] += "\n\n" + (TXT_PET if p.get("pet") else TXT_SKIN if p.get("skincare") else TXT_SHOP if p.get("indoor") else TXT_REMEDY if p.get("remedy") else TXT); d.append(f["n"])
    json.dump(p, open(pf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(j.split(" - ", 1)[1], "photo 1 attached on", d)

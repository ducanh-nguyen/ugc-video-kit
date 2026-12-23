#!/usr/bin/env python3
"""p1scene: every talking photo (except photo 1) also attaches THIS video's photo 1, so the room, clothes and light match (user 2026-12-19).
Moved into the kit 2026-12-23 (was /root/p1scene_1223.py). Idempotent: a photo that already attaches photo 1 is left alone.
usage: python tools/p1scene.py [slug ...]   jobs of the current batch (kit batch); no slugs = every job of the batch.
Run it after tools/mkpacks.py and before the first photo request."""
import glob, json, os, sys
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(KIT)
batch = os.environ.get("KIT_BATCH") or (open(".batch").read().strip() if os.path.exists(".batch") else "")
if not batch: sys.exit("No batch set: run  kit batch <YYYY-MM-DD>")
TXT = ("SCENE CONTINUITY (user 2026-12-19): the SECOND attached image is photo 1 of this same video. This shot is filmed moments apart in the SAME room. Copy from it only: the kitchen (same windows and view, same cabinets, same counter, the same Christmas tree, garland and decorations in the same places), "
       "the same clothes and watch, and the same light and colours. If the same pot or dish appears in this shot, it is the same one (shape, colour, handles). "
       "Do NOT copy its pose, hands, expression, camera framing or the food and its cooking state: those are exactly as described above.")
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
        f["attach"].insert(i, "photo 1"); f["master"] = 1; f["prompt"] += "\n\n" + TXT; d.append(f["n"])
    json.dump(p, open(pf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(j.split(" - ", 1)[1], "photo 1 attached on", d)

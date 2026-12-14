"""2026-12-14 composition references (from compref_1212.py). Run after setup1214.py (idempotent).
1. Seifu: inspo stills (faces + caption text blurred) for the hooks the user said must match the reference
   (cauli P1, soup P1) and the real Idahoan packaging (soup P3, P12, P14) - user 2026-12-14 round 1 notes.
2. Other characters: talking shots and the hook attach the USER-APPROVED Seifu photo of the same number
   (framing only); soup P3/P14 also get the packaging still."""
import json, os, re, glob
from PIL import Image, ImageFilter
os.chdir("/root/ugc-video-kit")
R = "batches/2026-12-14-refs"; os.makedirs(R, exist_ok=True)
def still(src, out, boxes):
    im = Image.open(src).convert("RGB")
    for b in boxes:
        im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(28)), b[:2])
    im.save(f"{R}/{out}.png")
still("refs/1214/r2_hook.png", "inspo_cauli_hook", [(160, 0, 520, 420), (60, 830, 660, 930)])
still("refs/1214/r3_hook.png", "inspo_soup_hook", [(260, 0, 660, 560), (60, 550, 640, 650)])
still("refs/1214/r3_ingr.png", "inspo_soup_ingr", [(0, 0, 720, 200), (40, 560, 300, 660)])
HOOK = ("COMPOSITION REFERENCE (user 2026-12-14: 'take a look at the inspo video, this framing doesn't match it'): the LAST attached image is a still from the reference video, of a DIFFERENT person whose face is blurred. "
        "Copy ITS framing exactly: the camera height and angle, how close the person leans into the lens, how big the held item is and where it sits in the frame, and the pot rim running across the bottom of the frame. "
        "Do NOT copy that person, their clothes, their kitchen or any caption text. The person is the one in the FIRST attached face photo, in the outfit and kitchen described above.")
PACK = ("PACKAGING REFERENCE (user 2026-12-14: 'it needs to have real packaging'): the LAST attached image is a still from the reference video. "
        "The potato pouch is EXACTLY this real Idahoan Original Mashed Potatoes pouch: same brown pouch, red Idahoan logo, label, photo and '8 servings' badge. "
        "Do NOT copy anything else from it (no hands, no rotisserie chicken, no caption text, no kitchen).")
SEIFU = {"cauli-cheese": {1: ("inspo_cauli_hook", HOOK)},
         "potato-soup": {1: ("inspo_soup_hook", HOOK + " The pouch is the real Idahoan Original Mashed Potatoes pouch, as in the image."),
                         3: ("inspo_soup_ingr", PACK), 12: ("inspo_soup_ingr", PACK.replace("The potato pouch", "The potato pouch on the counter")), 14: ("inspo_soup_ingr", PACK)}}
OTHER_PACK = {"potato-soup": {3, 14}}
def add(job, f, lab, path, txt, files):
    files[lab] = path; f["comp"] = lab; f["attach"] = f["attach"] + [lab]; f["prompt"] += "\n\n" + txt
for job in sorted(glob.glob("jobs/2026-12-14 - *")):
    script, key = re.match(r"jobs/2026-12-14 - (churro|cauli-cheese|potato-soup)-(.*)", job).groups()
    p = json.load(open(job + "/input/pack.json", encoding="utf-8")); files = p.setdefault("files", {}); done = []
    if key == "american-1":
        for f in p["frames"]:
            s = SEIFU.get(script, {}).get(f["n"])
            if s and not f.get("comp"):
                add(job, f, f"comp inspo {s[0][6:]}", f"{R}/{s[0]}.png", s[1], files); done.append(f["n"])
    else:
        sj = f"jobs/2026-12-14 - {script}-american-1"
        chk = (json.load(open(sj + "/flow_api.json")).get("pick_checks") or {})
        for f in p["frames"]:
            n = f["n"]
            if f.get("manual") or f.get("crop_of") or f.get("comp"): continue
            if n in OTHER_PACK.get(script, set()):
                add(job, f, "comp inspo soup_ingr", f"{R}/inspo_soup_ingr.png", PACK, files); done.append(n); continue
            talking = f.get("kind") == "talking" or n == 1
            ok = str((chk.get(str(n)) or {}).get("hands", "")).startswith("user approved")
            if not talking or not ok: continue
            add(job, f, f"comp seifu P{n:02d}", f"{sj}/frames/F{n:02d}.png",
                "COMPOSITION REFERENCE (user 2026-12-12): the LAST attached image is an approved shot of a DIFFERENT person. "
                "Copy only its camera distance, camera angle, framing, headroom and how big and close the food or container is in the frame. "
                "Do NOT copy that person's face, skin, hair, hands, watch, clothes or kitchen: the person is the one in the FIRST attached face photo, "
                "in their own outfit and kitchen as described above.", files); done.append(n)
    json.dump(p, open(job + "/input/pack.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if done: print(job[18:], "comp refs on", done)

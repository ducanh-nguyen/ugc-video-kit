"""2026-12-15 composition references (from compref_1214.py). Idempotent: run again after each Seifu approval.
Greek / Mexican / Korean talking shots (and photo 1) attach the USER-APPROVED Seifu photo of the same number (framing only).
AMERICAN 3 NEVER gets Seifu references (user 2026-12-14 and 2026-12-15: his own kitchen and look)."""
import json, re, glob, os
os.chdir("/root/ugc-video-kit")
APPROVED = ("user approved", "Talking shot approved on the review page")
TXT = ("COMPOSITION REFERENCE (user 2026-12-12): the LAST attached image is an approved shot of a DIFFERENT person. "
       "Copy only its camera distance, camera angle, framing, headroom and how big and close the food or container is in the frame. "
       "Do NOT copy that person's face, skin, hair, hands, watch, clothes or kitchen: the person is the one in the FIRST attached face photo, "
       "in their own outfit and kitchen as described above.")
for job in sorted(glob.glob("jobs/2026-12-15 - *")):
    script, key = re.match(r"jobs/2026-12-15 - (feta-eggs|banana-toast|potpie)-(.*)", job).groups()
    if key in ("american-1", "american-3"): continue
    sj = f"jobs/2026-12-15 - {script}-american-1"
    chk = json.load(open(sj + "/flow_api.json")).get("pick_checks") or {}
    p = json.load(open(job + "/input/pack.json", encoding="utf-8")); files = p.setdefault("files", {}); done = []
    for f in p["frames"]:
        n = f["n"]
        if f.get("manual") or f.get("crop_of") or f.get("comp"): continue
        if not (f.get("kind") == "talking" or n == 1): continue
        if not str((chk.get(str(n)) or {}).get("hands", "")).startswith(APPROVED): continue
        lab = f"comp seifu P{n:02d}"
        files[lab] = f"{sj}/frames/F{n:02d}.png"; f["comp"] = lab; f["attach"] = f["attach"] + [lab]; f["prompt"] += "\n\n" + TXT
        done.append(n)
    json.dump(p, open(job + "/input/pack.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(job[18:], "comp refs on", done)

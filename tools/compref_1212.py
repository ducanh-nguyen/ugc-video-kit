"""User 2026-12-12: the other characters' TALKING shots (and the hook) attach the user-approved Seifu photo of the
same number as a composition reference: copy distance, angle, framing and object size, never the person or kitchen.
Run after setup1212.py (idempotent). Only photos the user approved on the review page qualify."""
import json, os, re, sys, glob
os.chdir("/root/ugc-video-kit")
for job in sorted(glob.glob("jobs/2026-12-12 - *")):
    if job.endswith("american-1"): continue
    script = re.match(r"jobs/2026-12-12 - (mousse|pea-jar|pepper-burger)-", job).group(1)
    sj = f"jobs/2026-12-12 - {script}-american-1"
    chk = (json.load(open(sj + "/flow_api.json")).get("pick_checks") or {})
    p = json.load(open(job + "/input/pack.json")); files = p.setdefault("files", {}); done = []
    for f in p["frames"]:
        n = f["n"]; lab = f"comp seifu P{n:02d}"
        talking = f.get("kind") == "talking" or n == 1
        ok = str((chk.get(str(n)) or {}).get("hands", "")).startswith("user approved")
        if f.get("manual") or not talking or not ok or f.get("comp"): continue
        files[lab] = f"{sj}/frames/F{n:02d}.png"; f["comp"] = lab; f["attach"] = f["attach"] + [lab]
        f["prompt"] += ("\n\nCOMPOSITION REFERENCE (user 2026-12-12): the LAST attached image is an approved shot of a DIFFERENT person. "
                        "Copy only its camera distance, camera angle, framing, headroom and how big and close the food or container is in the frame. "
                        "Do NOT copy that person's face, skin, hair, hands, watch, clothes or kitchen: the person is the one in the FIRST attached face photo, "
                        "in their own outfit and kitchen as described above.")
        done.append(n)
    json.dump(p, open(job + "/input/pack.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(job[18:], "comp refs on", done)

# Seifu's own shots: the approved framing of the same person (or the blurred inspo still) as the composition reference
SEIFU_COMP = {"mousse": {2: "mousse:1", 3: "mousse:1"}, "pea-jar": {3: "pea-jar:4", 4: "mousse:1", 12: "pea-jar:13", 14: "pea-jar:15"},
              "pepper-burger": {1: "inspo:hook", 2: "inspo:hook"}}
for script, m in SEIFU_COMP.items():
    job = f"jobs/2026-12-12 - {script}-american-1"; p = json.load(open(job + "/input/pack.json")); files = p.setdefault("files", {}); done = []
    for f in p["frames"]:
        src = m.get(f["n"])
        if not src or f.get("comp"): continue
        a, b = src.split(":")
        if a == "inspo":
            lab = "comp inspo hook"; files[lab] = "batches/2026-12-12-refs/inspo_hook.png"
            txt = ("COMPOSITION REFERENCE (user 2026-12-12: 'look at the inspo video'): the LAST attached image is a still from the reference video, of a DIFFERENT man whose face is blurred. "
                   "Copy ONLY its camera height and angle (the phone at tray level, right at the near edge of the tray), how big and close the tray and the nearest items are, and the arm pressing down with a round burger press. "
                   "Do NOT copy that man, his cap, his clothes, his kitchen or the caption text. The person is the one in the FIRST attached face photo, as described above; the food is the bell pepper halves described above.")
        else:
            n = int(b); lab = f"comp seifu {a} P{n:02d}"; files[lab] = f"jobs/2026-12-12 - {a}-american-1/frames/F{n:02d}.png"
            txt = ("COMPOSITION REFERENCE (user 2026-12-12: the text 'closer' was ignored three times): the LAST attached image is a shot the user APPROVED. "
                   "Copy its camera distance, framing and headroom exactly: the held or featured object is just as big and as close to the lens as the object in that image (cut off by the frame edges the same way), "
                   "and the top edge cuts his hair the same way. Only the object and action change, as described above.")
        f["comp"] = lab; f["attach"] = f["attach"] + [lab]; f["prompt"] += "\n\n" + txt; done.append(f["n"])
    json.dump(p, open(job + "/input/pack.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(script, "seifu comp refs on", done)

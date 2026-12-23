#!/usr/bin/env python3
"""mkjobs: make the job folders of the current batch from the packs tools/mkpacks.py wrote (moved into the kit 2026-12-23,
replaces the per-batch /root/setup<date>.py scripts), then attach photo 1 to the talking shots (tools/p1scene.py).
usage: python tools/mkjobs.py <packs dir> [slug,slug,...]
  Each <packs dir>/<slug>/pack.json -> jobs/<batch> - <slug>/input/pack.json (batch from kit batch).
  A job that already has a pack.json is left alone (never overwrites picks or fixes); move it aside first to rebuild it.
  Next: fq add <slug> photos all (picks the least busy Flow account and writes input/account + input/kit_config)."""
import json, os, subprocess, sys
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(KIT)
if len(sys.argv) < 2: sys.exit(__doc__)
def _batch():   # KIT_BATCH, else KIT_BATCH in the settings file named by KIT_CONFIG (editor), else .batch (owner, kit batch)
    b = os.environ.get("KIT_BATCH", "").strip(); cfg = os.environ.get("KIT_CONFIG", "")
    if not b and cfg and os.path.exists(cfg):
        for l in open(cfg, encoding="utf-8"):
            if l.startswith("KIT_BATCH="): b = l.split("=", 1)[1].strip().strip("'\"")
    if not b and os.path.exists(".batch"): b = open(".batch").read().strip()
    return b
batch = _batch()
if not batch: sys.exit("No batch set: owner runs  kit batch <YYYY-MM-DD>; editor: export KIT_CONFIG=<your settings file> (it has KIT_BATCH)")
src = sys.argv[1]; only = sys.argv[2].split(",") if len(sys.argv) > 2 else None
made = []
for slug in sorted(os.listdir(src)):
    if only and slug not in only: continue
    pf = os.path.join(src, slug, "pack.json")
    if not os.path.exists(pf): continue
    job = f"jobs/{batch} - {slug}"
    if os.path.exists(f"{job}/input/pack.json"):
        print(f"{slug}: {job}/input/pack.json already there, left alone"); continue
    for d in ("input", "frames", "clips", "clips_1080p", "edit", "logs", "qc"): os.makedirs(f"{job}/{d}", exist_ok=True)
    p = json.load(open(pf, encoding="utf-8"))
    json.dump(p, open(f"{job}/input/pack.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    made.append(slug); print(f"{slug}: {len(p['frames'])} photos, {len(p['clips'])} clips -> {job}")
if made:
    subprocess.run([sys.executable, "tools/p1scene.py"] + made, check=True)
print("MKJOBS_OK", len(made), "job(s) made. Next: fq add <slug> photos all")

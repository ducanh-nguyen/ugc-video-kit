#!/usr/bin/env python3
"""render_log.py JOBDIR check | add OK|BAD <renders> "<why>" : how many times a video was rendered (qc/renders.json) and a brake on needless ones.
Owner 2026-12-26: about 56 renders for 18 videos, only 12 of them failed a check; most of the rest were videos rendered again after they had passed.
check exits 1 when (a) the last render passed and nothing that goes into the video changed since, or (b) this is the 3rd render or later.
RENDER_WHY="what is fixed, all open findings in one go" (30+ letters) lets it through and is kept in the log."""
import glob, hashlib, json, os, sys, time
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def inputs(J):
    """fingerprint of what goes into the video: the edit and captions of the pack, the lines, every clip, every overlay picture, the editor itself"""
    p = json.load(open(f"{J}/input/pack.json", encoding="utf-8")); e = {k: v for k, v in p.get("edit", {}).items() if k not in ("pausefix_try", "pre_ok")}
    fs = [f for g in ("clips/C*.mp4", "input/ovl/*", "input/*.png", "input/*.jpg") for f in sorted(glob.glob(f"{glob.escape(J)}/{g}"))]
    h = hashlib.md5(json.dumps([e, p.get("captions"), [c.get("line") for c in p["clips"]]], sort_keys=True).encode())
    for f in fs: h.update(f"{os.path.basename(f)}:{hashlib.md5(open(f, 'rb').read()).hexdigest()}".encode())
    h.update(open(f"{KIT}/tools/auto_edit.py", "rb").read()); return h.hexdigest()

def main(a):
    J = a[0].rstrip("/"); f = f"{J}/qc/renders.json"
    try: L = json.load(open(f))
    except Exception: L = []
    why = os.environ.get("RENDER_WHY", "").strip()
    if a[1] == "add":
        os.makedirs(f"{J}/qc", exist_ok=True); L.append({"at": time.strftime("%F %T"), "result": a[2], "renders": int(a[3]), "why": a[4] if len(a) > 4 else "", "inputs": inputs(J)})
        json.dump(L, open(f, "w"), indent=1); print(f"RENDER_COUNT {sum(x['renders'] for x in L)}", file=sys.stderr); return 0
    if len(why) >= 30: return 0
    if L and L[-1]["result"] == "OK" and L[-1]["inputs"] == inputs(J): print("this video passed and nothing in it changed since. Change something first, or RENDER_WHY=\"...\" (30+ letters)"); return 1
    if len(L) >= 2: print(f"rendered {len(L)} times already. Collect EVERY open finding (sound, pauses, overlays, moving food, owner notes), fix them together, then RENDER_WHY=\"what is fixed\" (30+ letters)"); return 1
    return 0

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))

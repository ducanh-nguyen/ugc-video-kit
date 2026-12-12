"""Restore clip tails that refine.py cut into the last word (soft sentence-final words such as
"without fail", "happens"): end = min(original plan end, last ASR token + TAIL).
Run after refine.py, before render.py. Needs plans/<v>.json and plans/<v>.json.orig.
Usage: python -I fix_tails.py <asr.json> <video> [<video> ...] [--skip video:clip,video:clip]
       --skip lists clips whose trailing words were cut ON PURPOSE (extra words not in the script)."""
import json, sys
TAIL = 0.28
args = sys.argv[1:]
SKIP = set()
if "--skip" in args:
    k = args.index("--skip"); SKIP = {tuple(x.split(":", 1)) for x in args[k + 1].split(",") if x}; del args[k:k + 2]
A = json.load(open(args[0], encoding="utf-8"))
for v in args[1:]:
    f = f"plans/{v}.json"; P = json.load(open(f, encoding="utf-8")); L = P["plan"]
    O = json.load(open(f + ".orig", encoding="utf-8"))["plan"]
    for c in dict.fromkeys(s["clip"] for s in L):
        if (v, c) in SKIP: continue
        last = max((s for s in L if s["clip"] == c), key=lambda s: s["e"])
        eo = max(s["e"] for s in O if s["clip"] == c)
        r = A[f"{v}_{c}.wav"]
        tok = [t for x, t in zip(r["tokens"], r["timestamps"]) if x.strip() not in ".,?!"][-1]
        want = round(min(eo, tok + TAIL), 3)
        if want > last["e"] + 0.01:
            print(f"{v} clip {c}: end {last['e']} -> {want}"); last["e"] = want
    json.dump(P, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

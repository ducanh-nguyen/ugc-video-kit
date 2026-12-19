"""Talking shots attach THIS video's photo 1 (user 2026-12-19). Idempotent. usage: p1scene.py [slug ...]; for a new batch change the date and script names"""
import json,glob,re,os,sys
os.chdir("/root/ugc-video-kit")
TXT=("SCENE CONTINUITY (user 2026-12-19): the SECOND attached image is photo 1 of this same video. This shot is filmed moments apart in the SAME room. Copy from it only: the kitchen (same windows and view, same cabinets, same counter, the same Christmas tree, garland and decorations in the same places), "
     "the same clothes and watch, and the same light and colours. If the same pot or dish appears in this shot, it is the same one (shape, colour, handles). "
     "Do NOT copy its pose, hands, expression, camera framing or the food and its cooking state: those are exactly as described above.")
for j in sorted(glob.glob("jobs/2026-12-19 - *")):
    m=re.search(r" - ((xmas|milk)-.+)$",j)
    if not m or (sys.argv[1:] and m[1] not in sys.argv[1:]): continue
    p=json.load(open(j+"/input/pack.json",encoding="utf-8")); d=[]
    for f in p["frames"]:
        if f.get("manual") or f["kind"]!="talking" or f["n"]==1: continue
        if "photo 1" in f["attach"]: continue
        i=[k for k,a in enumerate(f["attach"]) if "face" in a.lower()][-1]+1
        f["attach"].insert(i,"photo 1"); f["master"]=1; f["prompt"]+="\n\n"+TXT; d.append(f["n"])
    json.dump(p,open(j+"/input/pack.json","w",encoding="utf-8"),ensure_ascii=False,indent=1); print(m[1],"photo 1 attached on",d)

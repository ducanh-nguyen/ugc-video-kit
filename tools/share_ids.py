"""share_ids.py : photos shared between videos (pack frames with "manual": another job's frame). Gives the second video the SAME
Flow id (never a re-uploaded preview), and re-uses a 2K copy already moved for a sister video. Safe to run any time."""
import json, os, re, glob, shutil, fcntl, sys
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(KIT); day = sys.argv[1]
rd = lambda p: json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
def wr(p, d): json.dump(d, open(p + ".tmp", "w", encoding="utf-8"), indent=1); os.replace(p + ".tmp", p)
jobs = sorted(glob.glob(f"jobs/{day} - *")); known = {}
for j in jobs:
    for a, m in rd(f"{j}/flow_moved.json").items():
        for v in m.values(): known[(a, v["src"])] = dict(v, file="../" + os.path.basename(j) + "/" + v["file"])
for j in jobs:
    for f in rd(f"{j}/input/pack.json").get("frames", []):
        if not f.get("manual"): continue
        n = str(f["n"]); src = f["manual"]; sj = os.path.dirname(os.path.dirname(src)); m = re.search(r"F(\d+)\.png$", src)
        if not m or not os.path.exists(src): continue
        sst = rd(f"{sj}/flow_api.json"); pk = (sst.get("picks") or {}).get(str(int(m[1])))
        if not pk or not pk.get("id"): print("no Flow id:", os.path.basename(j), n); continue
        lock = open(f"{j}/.lane.lock", "w")
        try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError: print("busy, next time:", os.path.basename(j), n); continue
        st = rd(f"{j}/flow_api.json")
        if (st.get("picks") or {}).get(n, {}).get("id") != pk["id"]:
            o = f"frames/F{int(n):02d}_1.png"; shutil.copy2(src, f"{j}/{o}"); shutil.copy2(src, f"{j}/frames/F{int(n):02d}.png")
            st.setdefault("photos", {})[n] = [{"id": pk["id"], "file": o}]; st.setdefault("picks", {})[n] = dict(pk, file=f"frames/F{int(n):02d}.png")
            wr(f"{j}/flow_api.json", st); print("shared:", os.path.basename(j), n)
        mv = rd(f"{j}/flow_moved.json"); ch = False
        for (a, s), v in known.items():
            if s == pk["id"] and n not in mv.get(a, {}): mv.setdefault(a, {})[n] = v; ch = True; print("2K copy re-used:", os.path.basename(j), n)
        if ch: wr(f"{j}/flow_moved.json", mv)
        lock.close()

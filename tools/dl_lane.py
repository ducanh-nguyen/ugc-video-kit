#!/usr/bin/env python3
"""dl_lane.py NAME ACCOUNT_VAR [--gap 10] : the 1080p downloads (U lines) of lane NAME, next to that lane's photos and clips (user, 2026-12-20:
"what else can we do to make it faster"). Start the lane itself with --no-u. Each download runs on a shadow copy of the job (links + its own
flow_api.json), so it never overwrites what the photo/clip run saves; the result is merged in under the job's lock. Starts stay 15 s apart per
Flow account and 4 s apart on the whole server (the gates in flow_api.py, owner 2026-12-27). A refusal = 10 min rest for downloads only. Stop: touch /root/lanes/NAME.dlstop"""
import argparse, fcntl, glob, json, os, re, shutil, subprocess, sys, time
a = argparse.ArgumentParser(); a.add_argument("name"); a.add_argument("var"); a.add_argument("--gap", type=int, default=10); a = a.parse_args()
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B = f"/root/lanes/{a.name}"
def say(*x): print(time.strftime("%m-%d %H:%M:%S"), *x, flush=True)
def rd(f): return [l.strip() for l in open(f) if l.strip()] if os.path.exists(f) else []
def job(s): return sorted(glob.glob(f"{KIT}/jobs/*- {s}"))[-1]
fails, wait = {}, {}
while not os.path.exists(f"{B}.dlstop"):
    d = set(rd(f"{B}.done")); t = rd(f"{B}.txt")
    l = next((x for x in t if x[0] == "U" and x not in d and fails.get(x, 0) < 3 and wait.get(x, 0) < time.time()), None)
    if not l: time.sleep(5); continue
    _, s, n = l.split()[:3]; j = job(s); sh = f"/root/dl/{a.name}/{os.path.basename(j)}"
    shutil.rmtree(sh, ignore_errors=True); os.makedirs(sh); os.makedirs(f"{j}/clips_1080p", exist_ok=True)
    for x in os.listdir(j):
        if not x.startswith("flow_api.json") and x != ".lane.lock": os.symlink(f"{j}/{x}", f"{sh}/{x}")
    shutil.copy(f"{j}/flow_api.json", sh); st0 = json.load(open(f"{sh}/flow_api.json"))
    if (st0["clips"].get(n) or {}).get("state") != "done": wait[l] = time.time() + 60; say("WAIT", l); continue
    say("START", l); env = dict(os.environ, USEAPI_EMAIL=os.environ[a.var], FLOW_STRICT_ACCOUNT="1", FLOW_NO_RETRY="1")
    r = subprocess.run([sys.executable, f"{KIT}/tools/flow_api.py", "upscale", sh, "--res", "1080p", "--only", n, "--parallel", "1"], env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, cwd=KIT)
    o = re.sub(r"[A-Za-z0-9._-]+@[A-Za-z0-9.-]+", "ACCOUNT", r.stdout + r.stderr); U = o.split("uploads ")[0]
    up = ((json.load(open(f"{sh}/flow_api.json"))["clips"].get(n) or {}).get("up") or {}).get("1080p")
    if up and "FAILED" not in U and os.path.exists(os.path.join(j, "clips_1080p", os.path.basename(up["src"]))):
        with open(f"{j}/.lane.lock", "w") as k:
            fcntl.flock(k, fcntl.LOCK_EX); p = f"{j}/flow_api.json"; st = json.load(open(p))
            st["clips"][n].setdefault("up", {})["1080p"] = up
            json.dump(st, open(p + ".dl", "w"), indent=2); os.replace(p + ".dl", p)
        open(f"{B}.done", "a").write(l + "\n"); say("DONE", l)
    elif re.search(r"UNUSUAL_ACTIVITY|CAPTCHA|HTTP 403", U.upper()): say("REFUSED", l, "downloads rest 10 min"); time.sleep(600)
    elif "503, retrying" in U: wait[l] = time.time() + 600; say("WAIT503", l, "service refused before running (captcha money?), again in 10 min")   # 2026-12-25: 3 of these used to drop the 1080p for good
    else: fails[l] = fails.get(l, 0) + 1; say("FAIL", l, fails[l], U[-400:].replace("\n", " / "))
    time.sleep(a.gap)
say("DL_END stop file")

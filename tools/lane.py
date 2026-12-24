#!/usr/bin/env python3
"""lane.py NAME ACCOUNT_VAR [--gap 60] [--rest 10800] : one Flow request at a time on ONE account (user, 2026-12-19/20).
Queue /root/lanes/NAME.txt, one item per line (add lines any time); finished lines go to NAME.done, log NAME.log.
  P slug n  make photo n   |  C slug n  make clip n  |  U slug n  1080p download of clip n  |  M slug n VAR  copy picked photo n (2K) to account VAR
The first line that can run is run; a line whose photo is not here yet (NOT_MOVED / no pick) waits. A refusal (owner 2026-12-24):
wait 2 min and try again; 10 min of refusals in a row => the guard moves the work and writes NAME.rest (lane sleeps until then); --rest N seconds = rest, then go on by itself (user, 2026-12-21 later: "dont wait for me on these things, go ahead": start lanes with --rest 1800).
A clip quota (USER_QUOTA_REACHED) pauses only the clips, 35 min. Two other failures of a line = it goes to NAME.bad and the lane goes on;
3 bad lines in a row end the lane. Stop: touch /root/lanes/NAME.stop"""
import argparse, fcntl, glob, os, re, signal, subprocess, sys, time
LIMIT = {"P": 180, "C": 240}
a = argparse.ArgumentParser(); a.add_argument("name"); a.add_argument("var"); a.add_argument("--gap", type=int, default=60)
a.add_argument("--no-u", action="store_true", help="leave the U lines to tools/dl_lane.py"); a.add_argument("--rest", type=int, default=0); a = a.parse_args()
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.environ.get("LANE_DIR", "/root/lanes"); B = f"{D}/{a.name}"
TOOL = os.environ.get("LANE_TOOL"); PY = sys.executable
def say(*x): print(time.strftime("%m-%d %H:%M:%S"), *x, flush=True)
def rd(f): return [l.strip() for l in open(f) if l.strip()] if os.path.exists(f) else []
def add(f, l): open(f, "a").write(l + "\n")
def job(s): return sorted(glob.glob(f"{KIT}/jobs/*- {s}"))[-1]
def run(l):
    p = l.split(); j = job(p[1]); env = dict(os.environ, USEAPI_EMAIL=os.environ[a.var], FLOW_STRICT_ACCOUNT="1", FLOW_NO_RETRY="1")
    env.pop("FLOW_IMG_START", None)
    if os.path.exists(f"{B}.nb3out.{time.strftime('%Y-%m-%d')}"): env["FLOW_IMG_START"] = "nano-banana-pro"
    fa = [PY, TOOL or f"{KIT}/tools/flow_api.py"]
    cmd = {"P": fa + ["photos", j, "--only", p[2], "--parallel", "1"], "C": fa + ["clips", j, "--only", p[2], "--parallel", "1"],
           "U": fa + ["upscale", j, "--res", "1080p", "--only", p[2], "--parallel", "1"],
           "M": [PY, TOOL or f"{KIT}/tools/move2k.py", j, p[2], "--to", os.environ.get(p[3], "") if len(p) > 3 else ""]}[p[0]]
    lock = open(f"{j}/.lane.lock", "w")
    if p[0] != "M": fcntl.flock(lock, fcntl.LOCK_EX)   # two lanes never write one job's flow_api.json at the same time
    # a photo takes 30-60 s, a clip 43 s (slowest 112 s); a hung request is cancelled after 3 or 4 min and tried again later, clips go on meanwhile (2026-12-20: 7 min lost)
    r = subprocess.Popen(cmd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=KIT, start_new_session=True)
    try: o = r.communicate(timeout=LIMIT.get(p[0], 900))[0]
    except subprocess.TimeoutExpired:
        os.killpg(r.pid, signal.SIGKILL); r.communicate(); lock.close(); return "HUNG", 1
    lock.close()
    # flow_api.py ends with a status list of the WHOLE job (old errors of other items too): only judge what this run did
    o = re.split(r"(?m)^uploads \d+, photos", o)[0]
    if "MODEL SWITCH" in o: open(f"{B}.nb3out.{time.strftime('%Y-%m-%d')}", "w").close()
    if p[0] == "P" and "option(s)" in o and not TOOL: subprocess.run(["bin/sheet", p[1], p[2]], cwd=KIT, capture_output=True)
    return re.sub(r"[A-Za-z0-9._-]+@[A-Za-z0-9.-]+", "ACCOUNT", o), r.returncode
def queue_u(l):
    """A new clip gets its 1080p download next, on the same account (user, 2026-12-20: done by the evening). A re-made clip is downloaded again."""
    u = "U" + l[1:]; d = rd(f"{B}.done"); t = rd(f"{B}.txt")
    if u in d: open(f"{B}.done", "w").write("".join(x + "\n" for x in d if x != u))
    if u not in t:
        t.insert(t.index(l) + 1 if l in t else len(t), u); open(f"{B}.txt", "w").write("".join(x + "\n" for x in t))
checked = {}
def preflight(s):
    """owner 2026-12-22: attachments (reference gate) and pack checked BEFORE anything is sent, not when a line fails mid-run."""
    try: j = job(s)
    except IndexError: return f"no job folder for {s}"
    pk = os.path.join(j, "input", "pack.json"); m = os.path.getmtime(pk) if os.path.exists(pk) else 0
    if s in checked and checked[s][0] == m: return checked[s][1]
    r = subprocess.run([PY, f"{KIT}/tools/flow_api.py", "check", j], cwd=KIT, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    e = "" if r.returncode == 0 else re.sub(r"[A-Za-z0-9._-]+@[A-Za-z0-9.-]+", "ACCOUNT", r.stdout + r.stderr)[-900:]
    checked[s] = (m, e); return e
bad0 = {}
for s0 in sorted({x.split()[1] for x in rd(f"{B}.txt") if x[:1] in ("P", "C") and len(x.split()) > 2}):
    e0 = preflight(s0)
    if e0: bad0[s0] = e0
if bad0:
    say("LANE_END pre-flight failed, nothing was sent. Fix these packs, then start the lane again:")
    for s0, e0 in bad0.items(): say(" ", s0, "|", " / ".join(x for x in e0.splitlines() if x.strip()))
    sys.exit(2)
say("pre-flight ok:", len(checked), "job(s)")
if a.no_u and not TOOL:   # owner 2026-12-22 "why did this happen": lanes ran with --no-u and no download lane, 0 of 291 clips downloaded for an hour
    def dl_running():
        for d in glob.glob("/proc/[0-9]*/cmdline"):
            try: c = open(d, "rb").read().split(b"\0")
            except OSError: continue
            if len(c) > 2 and c[1].endswith(b"dl_lane.py") and c[2] == a.name.encode(): return True
        return False
    if not dl_running():
        subprocess.Popen([PY, f"{KIT}/tools/dl_lane.py", a.name, a.var], cwd=KIT, stdin=subprocess.DEVNULL,
                         stdout=open(f"{B}.dl.log", "a"), stderr=subprocess.STDOUT, start_new_session=True)
        say("download lane started:", a.name)
    else: say("download lane already running:", a.name)
fails, badrow, waiting, noclip = {}, 0, {}, 0
def rest_until():
    """NAME.rest holds an epoch written by tools/guard.py (owner 2026-12-24: rest an account refused 10 min in a row)"""
    try: return float(open(f"{B}.rest").read().split()[0])
    except (OSError, ValueError, IndexError): return 0
rested = False
while not os.path.exists(f"{B}.stop"):
    if rest_until() > time.time():
        if not rested: say("RESTING until", time.strftime("%H:%M", time.localtime(rest_until()))); rested = True
        time.sleep(5); continue
    if rested: say("REST_OVER back to work"); rested = False
    skip = set(rd(f"{B}.done")) | set(rd(f"{B}.bad")); now = time.time()
    l = next((x for x in rd(f"{B}.txt") if x not in skip and waiting.get(x, 0) < now and not (a.no_u and x[0] == "U") and not (x[0] == "C" and noclip > now)), None)
    if not l: time.sleep(5); continue
    if l[0] in ("P", "C"):
        e = preflight(l.split()[1])
        if e: waiting[l] = now + 300; say("PREFLIGHT_FAIL", l, "| not sent |", " / ".join(x for x in e.splitlines() if x.strip())[-400:]); time.sleep(0.2); continue
    say("START", l); o, rc = run(l); U = o.upper()
    if re.search(r"EVERY CAPTCHA KEY|NO CAPTCHA PROVIDER|NO FUNDS|CAPTCHA SERVICE FAILED|ZERO_BALANCE", U): say("LANE_END captcha service has no working key", l, o[-300:]); break
    if o == "HUNG": waiting[l] = time.time() + 300; say("HUNG", l, "tried again in 5 min"); time.sleep(a.gap); continue
    if "NOT_MOVED" in o or "has no pick yet" in o or "has no picked photo yet" in o or "its picked Flow id does not match" in o: waiting[l] = time.time() + 60; say("WAIT", l); time.sleep(0.2); continue
    if "UNUSUAL_ACTIVITY" in U or "CAPTCHA" in U or "HTTP 403" in U:
        if a.rest <= 0:   # owner 2026-12-24: a refusal no longer stops the lane. Wait 2 min and try again on the same account;
            # refused for 10 min in a row => tools/guard.py moves the account's waiting jobs (with 2K photo copies) and rests it
            say("REFUSED", l, "try again in 2 min"); t = time.time() + 120
            while time.time() < t and not os.path.exists(f"{B}.stop"): time.sleep(5)
            continue
        say("REFUSED", l, "rest until", time.strftime("%H:%M", time.localtime(time.time() + a.rest)))
        t = time.time() + a.rest
        while time.time() < t and not os.path.exists(f"{B}.stop"): time.sleep(min(5, a.rest))
        continue
    if l[0] == "C" and "QUOTA_REACHED" in U:   # 2026-12-21: Google's short clip limit (its reply says try again in 30 min): photos go on, clips try again by themselves
        noclip = time.time() + 2100; say("QUOTA", l, "clips on this account try again at", time.strftime("%H:%M", time.localtime(noclip))); time.sleep(a.gap); continue
    if rc or re.search(r"FAILED|NETWORK ERROR|MISSING|hit its limit and there is no model|Traceback|: failed|skipped \(the edit", o):
        fails[l] = fails.get(l, 0) + 1; say("FAIL", l, fails[l], "|", " / ".join(x for x in o.splitlines() if x.strip())[-500:])
        if fails[l] >= 2:
            add(f"{B}.bad", l); badrow += 1
            if badrow >= 3: say("LANE_END 3 bad lines in a row"); break
    else:
        add(f"{B}.done", l); badrow = 0; say("DONE", l, "| model switch" if "MODEL SWITCH" in o else "")
        if l[0] == "C":
            queue_u(l)
            if not TOOL: subprocess.Popen([PY, f"{KIT}/tools/clip_qc_one.py", l.split()[1], l.split()[2], a.name], cwd=KIT, stdin=subprocess.DEVNULL,
                                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)   # 2026-12-22: check each clip as it lands
            if not TOOL and os.environ.get("GEMINI_QC") == "on": subprocess.Popen([PY, f"{KIT}/tools/gemini_qc.py", l.split()[1], l.split()[2], a.name], cwd=KIT, stdin=subprocess.DEVNULL,
                                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)   # off by default: owner 2026-12-24 "forget gemini. do it by eye" (GEMINI_QC=on brings it back)
    time.sleep(a.gap)
else: say("LANE_END stop file")

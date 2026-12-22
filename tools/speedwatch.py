#!/usr/bin/env python3
"""speedwatch.py GROUPS... : owner 2026-12-22 "always monitor speed, stop idling".
Every 60 s: a lane that is resting or has made no progress for 8 min while it still has work gets its waiting
P/C lines moved to an idle lane of the same account (moved by itself, printed). Exits with ALERT when Claude must act:
U lines waiting with no download lane running, downloads idle 8 min, or a whole account stuck. Exits with HEARTBEAT after --max s.
GROUPS: a22,a22b,a22c c22,c22b,c22c d22,d22b,d22c (one group = lanes on one account)."""
import glob, os, re, sys, time
D = "/root/lanes"; STALL = 480
args = [x for x in sys.argv[1:] if not x.startswith("--")]
MAX = int(next((x.split("=")[1] for x in sys.argv if x.startswith("--max=")), 1500))
groups = [g.split(",") for g in args]
def rd(f): return [l.strip() for l in open(f) if l.strip()] if os.path.exists(f) else []
def last(f):
    L = rd(f)
    if not L: return None, ""
    m = re.match(r"(\d\d)-(\d\d) (\d\d):(\d\d):(\d\d)", L[-1])
    if not m: return None, L[-1]
    t = time.mktime(time.strptime(time.strftime("%Y-") + "-".join(m.groups()[:2]) + " " + ":".join(m.groups()[2:]), "%Y-%m-%d %H:%M:%S"))
    return t, L[-1]
def dl_running(n):
    for d in glob.glob("/proc/[0-9]*/cmdline"):
        try: c = open(d, "rb").read().split(b"\0")
        except OSError: continue
        if len(c) > 2 and c[1].endswith(b"dl_lane.py") and c[2] == n.encode(): return True
    return False
def pend(n, kinds):
    skip = set(rd(f"{D}/{n}.done")) | set(rd(f"{D}/{n}.bad"))
    return [x for x in rd(f"{D}/{n}.txt") if x[:1] in kinds and x not in skip]
t0 = time.time()
while time.time() - t0 < MAX:
    now = time.time(); alerts = []
    for g in groups:
        st = {}
        for n in g:
            t, line = last(f"{D}/{n}.out"); w = pend(n, "PC")
            resting = "rest until" in line or "QUOTA" in line
            stalled = bool(w) and (resting or (t and now - t > STALL and not line.split(" ", 2)[-1].startswith("START")) or (t and now - t > 900))
            st[n] = (w, stalled)
            u = pend(n, "U")
            if u and not dl_running(n): alerts.append(f"{n}: {len(u)} downloads waiting, no download lane running")
            dt, dline = last(f"{D}/{n}.dl.log")
            if u and dt and now - dt > STALL: alerts.append(f"{n}: downloads idle {int((now-dt)/60)} min ({dline[:80]})")
        idle = [n for n in g if not st[n][0]]
        for n in g:
            w, stalled = st[n]
            if stalled and idle and len(w) > 0:
                started = set()
                t, line = last(f"{D}/{n}.out")
                if line.split(" ", 2)[-1].startswith("START"): started.add(line.split(" ", 3)[-1].strip())
                mv = [x for x in w if x not in started]
                if not mv: continue
                keep = [x for x in rd(f"{D}/{n}.txt") if x not in mv]
                open(f"{D}/{n}.txt", "w").write("".join(x + "\n" for x in keep))
                for i, x in enumerate(mv): open(f"{D}/{idle[i % len(idle)]}.txt", "a").write(x + "\n")
                print(time.strftime("%H:%M"), f"MOVED {len(mv)} line(s) from {n} (resting/stalled) to {','.join(idle)}", flush=True)
            elif stalled and not idle:
                alerts.append(f"{n}: stalled/resting with {len(w)} lines and no idle lane on this account")
    if alerts:
        print(time.strftime("%H:%M"), "ALERT", *alerts, sep="\n  ", flush=True); sys.exit(1)
    time.sleep(60)
tot = {k: sum(len(pend(n, k)) for g in groups for n in g) for k in "PCU"}
print(time.strftime("%H:%M"), f"HEARTBEAT all lanes moving; waiting photos {tot['P']}, clips {tot['C']}, downloads {tot['U']}", flush=True)

#!/usr/bin/env python3
"""fq: ONE shared Flow queue for everyone on this server (owner 2026-12-22: "load balancing ... as one").
Every Flow account in the settings file has 3 lanes (pool lanes pA1-3, pB1-3 ...; `fq accounts` lists them; lane.py, one request at a time each). Jobs from the owner
and the editor go into the same lanes, so an account never gets more traffic than on a normal one-person day.
  fq add SLUG photos N[,N...]|all     queue photos of a job      fq add SLUG clips N[,N...]|all   queue clips
  fq start                            start every pool lane that is not running (always with the OWNER's settings file)
  fq status                           what is waiting / done per account, owner and editor apart
  fq stop                             stop all pool lanes after their current item
Rules: a job stays on ONE account (its photos are needed there for its clips): the first add picks the least busy account and
writes it to input/account. The owner's lines go before the editor's (slugs starting "ed-") in every lane. All edits of a lane
file happen under the same lock lane.py uses."""
import fcntl, glob, json, os, re, subprocess, sys, time
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.environ.get("LANE_DIR", "/root/lanes")
PER = int(os.environ.get("FQ_LANES", "3")); OWNER_CFG = "/root/ugc-kit.env"
PY = sys.executable
def cfgvals():
    v = {}
    for l in open(OWNER_CFG):
        m = re.match(r"\s*(?:export\s+)?([A-Z_]+)=(.*)", l)
        if m: v[m.group(1)] = m.group(2).strip().strip('"')
    return v
def _accts():
    """every FLOW_ACCOUNT_<letter> in this server's settings file, 3 lanes each; the same email is used once
    (owner 2026-12-24: an editor's install must use all of their accounts, not only the owner's A/C/D/E). D falls back to FLOW_ACCOUNT_OLD."""
    v = cfgvals(); out = {}; seen = set()
    for L in "ABCDEFGHIJ":
        var = f"FLOW_ACCOUNT_{L}"
        if L == "D" and not v.get(var) and v.get("FLOW_ACCOUNT_OLD"): var = "FLOW_ACCOUNT_OLD"
        m = v.get(var, "").strip().lower()
        if m and "@" in m and m not in seen: seen.add(m); out[L] = var
    return out
ACCTS = _accts()
def live_lanes():
    """lane.py processes running now: {name: account var}"""
    out = {}
    for d in glob.glob("/proc/[0-9]*/cmdline"):
        try: c = open(d, "rb").read().split(b"\0")
        except OSError: continue
        if len(c) > 3 and c[1].endswith(b"lane.py") and not c[1].endswith(b"dl_lane.py"): out[c[2].decode()] = c[3].decode()
    return out
def lanes(a):
    """the lanes that feed account a: those already running on it (any name, e.g. a23 a23b a23c), else pool lanes pA1-3"""
    v = cfgvals(); mail = v.get(ACCTS[a], "")
    run = sorted(n for n, var in live_lanes().items() if mail and v.get(var) == mail)
    return run or [f"p{a}{i}" for i in range(1, PER + 1)]
def rd(f): return [l.strip() for l in open(f) if l.strip()] if os.path.exists(f) else []
def job(s):
    j = sorted(glob.glob(f"{KIT}/jobs/*- {s}"))
    if not j: sys.exit(f"FQ_ERROR no job folder ends in '- {s}'")
    return j[-1]
def pending(n):
    d = set(rd(f"{D}/{n}.done")) | set(rd(f"{D}/{n}.bad")); return [x for x in rd(f"{D}/{n}.txt") if x not in d]
def locked(n):
    f = open(f"{D}/{n}.txt.lock", "a"); fcntl.flock(f, fcntl.LOCK_EX); return f
def is_ed(line): return line.split()[1].startswith("ed-") if len(line.split()) > 1 else False
def running(n, tool="lane.py"):
    for d in glob.glob("/proc/[0-9]*/cmdline"):
        try: c = open(d, "rb").read().split(b"\0")
        except OSError: continue
        if len(c) > 2 and c[1].endswith(b"/" + tool.encode()) and c[2] == n.encode(): return True   # "/lane.py": dl_lane.py also ends in "lane.py" (2026-12-23: dead lanes counted as up, fq start skipped them)
    return False
def items(j, kind, which):
    p = json.load(open(f"{j}/input/pack.json")); key = "frames" if kind == "photos" else "clips"
    allN = [int(x.get("n", i + 1)) for i, x in enumerate(p.get(key) or [])] if which == "all" else None
    if which == "all":
        if not allN: sys.exit(f"FQ_ERROR cannot list {key} of {os.path.basename(j)}: give the numbers (1,2,3)")
        return allN
    return [int(x) for x in re.split(r"[,\s]+", which) if x]
def add(slug, kind, which):
    os.makedirs(D, exist_ok=True); j = job(slug); af = f"{j}/input/account"
    if os.path.exists(af) and open(af).read().strip() in ACCTS: acct = open(af).read().strip(); how = "kept (job already on it)"
    else:
        load = {a: sum(len(pending(n)) for n in lanes(a)) for a in ACCTS}
        acct = min(ACCTS, key=lambda a: (load[a], list(ACCTS).index(a))); open(af, "w").write(acct + "\n"); how = f"least busy {load}"
    cfg = os.environ.get("KIT_CONFIG", OWNER_CFG); open(f"{j}/input/kit_config", "w").write(cfg + "\n")
    L = "P" if kind == "photos" else "C"; new = [f"{L} {slug} {n}" for n in items(j, kind, which)]
    n = min(lanes(acct), key=lambda x: len(pending(x))); lk = locked(n)
    t = rd(f"{D}/{n}.txt"); d = set(rd(f"{D}/{n}.done"))
    for l in new:
        if l in t and l not in d: continue
        if l in d:  # read BEFORE open(..., "w"), which empties the file first (2026-12-23: this wiped a whole done list and re-made picked photos)
            keep = [x for x in rd(f"{D}/{n}.done") if x != l]; open(f"{D}/{n}.done", "w").write("".join(x + "\n" for x in keep)); d.discard(l); t = [x for x in t if x != l]
        if is_ed(l): t.append(l)
        else:
            k = next((i for i, x in enumerate(t) if is_ed(x) and x not in d), len(t)); t.insert(k, l)
    open(f"{D}/{n}.txt.new", "w").write("".join(x + "\n" for x in t)); os.replace(f"{D}/{n}.txt.new", f"{D}/{n}.txt"); lk.close()
    print(f"FQ_ADDED {len(new)} {kind} of {slug} -> account {acct} lane {n} ({how})")
    if not any(running(x) for x in lanes(acct)): print("FQ_WARN no pool lane is running on account", acct, "- run: fq start")
def start():
    for a, var in ACCTS.items():
        for n in lanes(a):
            if running(n): print("running", n); continue
            sh = f"set -a; . {OWNER_CFG}; set +a; unset KIT_CONFIG; exec {PY} {KIT}/tools/lane.py {n} {var} --no-u --gap 20 --rest 0 >> {D}/{n}.out 2>&1"
            subprocess.Popen(["bash", "-c", sh], cwd=KIT, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
            print("started", n)
def status():
    for a in ACCTS:
        o = e = dn = 0; up = 0
        for n in lanes(a):
            p = pending(n); o += sum(1 for x in p if not is_ed(x)); e += sum(1 for x in p if is_ed(x)); dn += len(rd(f"{D}/{n}.done")); up += running(n)
        print(f"account {a}: lanes up {up}/{PER} | waiting owner {o} editor {e} | done {dn}")
def stop():
    for a in ACCTS:
        for n in lanes(a): open(f"{D}/{n}.stop", "w").close()
    print("FQ_STOP sent: lanes end after their current item (remove /root/lanes/p*.stop before fq start)")
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["add"] and len(a) == 4 and a[2] in ("photos", "clips"): add(a[1], a[2], a[3])
    elif a[:1] == ["start"]:
        for f in glob.glob(f"{D}/p[A-J][0-9].stop"): os.remove(f)
        start()
    elif a[:1] == ["accounts"]: print(" ".join(ACCTS))
    elif a[:1] == ["status"]: status()
    elif a[:1] == ["stop"]: stop()
    else: print(__doc__); sys.exit(1)

#!/usr/bin/env python3
"""fq: ONE shared Flow queue for everyone on this server (owner 2026-12-22: "load balancing ... as one").
Every Flow account in the settings file has 3 lanes (pool lanes pA1-3, pB1-3 ...; `fq accounts` lists them; lane.py, one request at a time each). Jobs from the owner
and the editor go into the same lanes, so an account never gets more traffic than on a normal one-person day.
  fq add SLUG photos N[,N...]|all     queue photos of a job      fq add SLUG clips N[,N...]|all   queue clips
  fq move SLUG LETTER                 move a job's waiting photos/clips to account LETTER, with 2K copies of its photos first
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
def resting(n):
    """the guard rests an account refused 10 min in a row: NAME.rest holds the epoch the lane sleeps until"""
    try: return float(open(f"{D}/{n}.rest").read().split()[0]) > time.time()
    except (OSError, ValueError, IndexError): return False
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
def photos_of(j, kind, nums):
    """the picked photos the given clips (their start photo) or photos (their attached photos) need: {item: [photo, ...]}"""
    p = json.load(open(f"{j}/input/pack.json")); out = {}
    for n in nums:
        if kind == "clips":
            c = next((x for x in p.get("clips") or [] if str(x.get("n")) == str(n)), None) or {}
            ph = str(c.get("image") or "").upper().replace("P", "").strip(); out[n] = [int(ph)] if ph.isdigit() else []
        else:
            fr = next((x for x in p.get("frames") or [] if str(x.get("n")) == str(n)), None) or {}
            out[n] = [int(m.group(1)) for l in fr.get("attach") or [] for m in [re.fullmatch(r"(?:photo|frame|f)\s*[:#]?\s*(\d+)", str(l).strip(), re.I)] if m]
    return out
def need_copies(j, kind, nums, var):
    """owner 2026-12-24 (approved): a job that runs on another account takes its photos with it. Picked photos that live on
    another account and have no 2K copy on `var`'s account yet; add() queues an M line for each (tools/move2k.py: Google's
    own 2K file of the picked photo, uploaded as it is), ahead of the lines that need it. A photo with no pick yet is left:
    its line waits and the guard alerts NEEDS PICK (and queues the copy once it is picked)."""
    sys.path.insert(0, f"{KIT}/tools"); import flow_api as f
    mail = cfgvals().get(var, "").strip().lower(); st = f.load_state(j); mv = f.load_moved(j).get(mail) or {}; need = set()
    for ph in photos_of(j, kind, nums).values():
        for k in ph:
            pid = ((st.get("picks") or {}).get(str(k)) or {}).get("id")
            if pid and f.id_email(pid).lower() not in ("", mail) and (mv.get(str(k)) or {}).get("src") != pid: need.add(k)
    return sorted(need)
def add(slug, kind, which):
    os.makedirs(D, exist_ok=True); j = job(slug); af = f"{j}/input/account"
    if os.path.exists(af) and open(af).read().strip() in ACCTS: acct = open(af).read().strip(); how = "kept (job already on it)"
    else:
        load = {a: sum(len(pending(n)) for n in lanes(a)) for a in ACCTS}
        free = [a for a in ACCTS if not resting(lanes(a)[0])] or list(ACCTS)   # owner 2026-12-24: never a resting account
        acct = min(free, key=lambda a: (load[a], list(ACCTS).index(a))); open(af, "w").write(acct + "\n"); how = f"least busy {load}"
    cfg = os.environ.get("KIT_CONFIG", OWNER_CFG); open(f"{j}/input/kit_config", "w").write(cfg + "\n")
    L = "P" if kind == "photos" else "C"; nums = items(j, kind, which)
    cp = need_copies(j, kind, nums, ACCTS[acct]); new = [f"M {slug} {k} {ACCTS[acct]}" for k in cp] + [f"{L} {slug} {n}" for n in nums]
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
    print(f"FQ_ADDED {len(nums)} {kind} of {slug} -> account {acct} lane {n} ({how})" + (f" + 2K copies of photo(s) {','.join(map(str, cp))} first" if cp else ""))
    if not any(running(x) for x in lanes(acct)): print("FQ_WARN no pool lane is running on account", acct, "- run: fq start")
def move(slug, L):
    """fq move SLUG ACCOUNT_LETTER (owner 2026-12-24): move a job's waiting photos and clips to another account in one step.
    Takes its waiting P/C lines out of every lane, writes the new account to input/account, then adds them again there,
    so the 2K photo copies (M lines) are queued ahead of them by add(). Downloads (U) stay where their clips were made."""
    if L not in ACCTS: sys.exit(f"FQ_ERROR no account {L} (accounts: {' '.join(ACCTS)})")
    j = job(slug); got = {"P": set(), "C": set()}
    for f in glob.glob(f"{D}/*.txt"):
        n = os.path.basename(f)[:-4]; lk = locked(n); d = set(rd(f"{D}/{n}.done")) | set(rd(f"{D}/{n}.bad")); keep = []
        for x in rd(f):
            p = x.split()
            if len(p) > 2 and p[1] == slug and p[0] in got and x not in d: got[p[0]].add(int(p[2]))
            else: keep.append(x)
        open(f + ".new", "w").write("".join(x + "\n" for x in keep)); os.replace(f + ".new", f); lk.close()
    open(f"{j}/input/account", "w").write(L + "\n")
    print(f"FQ_MOVE {slug} -> account {L}: {len(got['P'])} photo(s), {len(got['C'])} clip(s) waiting")
    if got["P"]: add(slug, "photos", ",".join(map(str, sorted(got["P"]))))
    if got["C"]: add(slug, "clips", ",".join(map(str, sorted(got["C"]))))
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
    elif a[:1] == ["move"] and len(a) == 3: move(a[1], a[2].upper())
    elif a[:1] == ["start"]:
        for f in glob.glob(f"{D}/p[A-J][0-9].stop"): os.remove(f)
        start()
    elif a[:1] == ["accounts"]: print(" ".join(ACCTS))
    elif a[:1] == ["status"]: status()
    elif a[:1] == ["stop"]: stop()
    else: print(__doc__); sys.exit(1)

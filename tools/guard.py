#!/usr/bin/env python3
"""guard.py : run by cron every minute (owner 2026-12-24: "how can we rely less on you").
The server enforces the playbook itself instead of Claude remembering to:
  1. QUOTA MOVE  a lane whose account hit Google's clip quota gets its waiting C lines moved to the least busy
                 lane of another account that has no quota/refusal now (M line copies the 2K photo first, then C).
  2. LANE ALERTS LANE_END / REFUSED / PREFLIGHT_FAIL / a lane quiet 10 min with work left.
  2b. CAPTCHA    every 10 min: captcha providers' money; under $5 = CAPTCHA LOW, nothing left = CAPTCHA EMPTY (hourly).
  2c. ACCOUNTS   every 10 min: a Flow account that is locked, empty, or at 2,000 credits or less.
  3. POSTS       every 15 min: social_post status on every job with a post ledger from the last 2 days;
                 alert on failed, or sending/sent/scheduled that is not live 45 min after it was due.
                 YouTube's shared daily limit ("retry it automatically") is not an alert.
Alerts go to <kit>/logs/alerts.log and, when set in /root/ugc-kit.env, to Telegram (ALERT_TG_TOKEN + ALERT_TG_CHAT)
or ntfy (ALERT_NTFY_TOPIC). Each alert is sent once (<kit>/logs/.guard_seen). Never prints account emails."""
import fcntl, glob, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
KIT = "/root/ugc-video-kit"; D = "/root/lanes"; PY = "/opt/ugc-venv/bin/python"
_KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(_KIT, "logs"), exist_ok=True)
SEEN = os.path.join(_KIT, "logs", ".guard_seen"); LOG = os.path.join(_KIT, "logs", "alerts.log"); QUOTA_S = 2100
ENV = {}
for l in open("/root/ugc-kit.env"):
    if "=" in l and not l.startswith("#"): k, v = l.strip().split("=", 1); ENV[k] = v.strip().strip('"')
def rd(f): return [l.strip() for l in open(f) if l.strip()] if os.path.exists(f) else []
def mask(s): return re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+", "<acct>", s)
def stamp(line):
    m = re.match(r"(\d\d)-(\d\d) (\d\d):(\d\d):(\d\d)", line)
    return time.mktime(time.strptime(time.strftime("%Y-") + f"{m[1]}-{m[2]} {m[3]}:{m[4]}:{m[5]}", "%Y-%m-%d %H:%M:%S")) if m else None
seen = set(rd(SEEN)); out = []
def alert(key, msg):
    if key in seen: return
    seen.add(key); open(SEEN, "a").write(key + "\n"); msg = mask(msg); out.append(msg)
    open(LOG, "a").write(time.strftime("%m-%d %H:%M ") + msg + "\n")
    try:
        if ENV.get("ALERT_TG_TOKEN") and ENV.get("ALERT_TG_CHAT"):
            urllib.request.urlopen(f"https://api.telegram.org/bot{ENV['ALERT_TG_TOKEN']}/sendMessage",
                urllib.parse.urlencode({"chat_id": ENV["ALERT_TG_CHAT"], "text": msg}).encode(), timeout=15)
        if ENV.get("ALERT_NTFY_TOPIC"):
            urllib.request.urlopen(urllib.request.Request(f"https://ntfy.sh/{ENV['ALERT_NTFY_TOPIC']}", msg.encode()), timeout=15)
    except Exception as e: open(LOG, "a").write(f"  (send failed: {type(e).__name__})\n")
def lanes():
    r = {}
    for d in glob.glob("/proc/[0-9]*/cmdline"):
        try: c = [x.decode() for x in open(d, "rb").read().split(b"\0") if x]
        except OSError: continue
        if len(c) > 3 and c[1].endswith("/lane.py"): r[c[2]] = c[3]
    return r
def pend(n, kinds="C"):
    skip = set(rd(f"{D}/{n}.done")) | set(rd(f"{D}/{n}.bad"))
    return [x for x in rd(f"{D}/{n}.txt") if x[:1] in kinds and x not in skip]
def started(n):
    L = rd(f"{D}/{n}.out")
    return L[-1].split(" ", 3)[-1].strip() if L and " START " in L[-1] else None
def state(n, now):
    """quota / refused / quiet minutes for one lane, from its log"""
    L = rd(f"{D}/{n}.out")[-60:]; q = rf = False
    for l in L:
        t = stamp(l) or 0
        if " QUOTA " in l and now - t < QUOTA_S: q = True
        if " REFUSED " in l and now - t < 900: rf = True
    if resting(n): rf = True
    return q, rf, (now - (stamp(L[-1]) or now)) / 60 if L else 0
def resting(n):
    """NAME.rest = epoch until which the lane sleeps (written below when an account is refused 10 min in a row)"""
    try: return float(open(f"{D}/{n}.rest").read().split()[0]) > time.time()
    except (OSError, ValueError, IndexError): return False
def dead(n, now):
    """lane ended, or its account hangs, in the last 3 h: never move clips onto it (12-24: E was dead, 34 clips moved there)"""
    for l in rd(f"{D}/{n}.out")[-80:]:
        if (" LANE_END" in l or " HUNG" in l) and now - (stamp(l) or 0) < 3 * 3600: return True
    return False
def photo_of(slug, n):
    j = sorted(glob.glob(f"{KIT}/jobs/*- {slug}"))[-1]
    c = json.load(open(f"{j}/input/pack.json"))["clips"]
    c = next((x for x in c if str(x.get("n")) == str(n)), None) or c[int(n) - 1]
    return str(c.get("image") or "").replace("P", "").strip() or None
now = time.time(); L = lanes()
# ---- 1 + 2: lanes
acct = {}
for n, v in L.items(): acct.setdefault(v, []).append(n)
st = {n: state(n, now) for n in L}
for n, v in L.items():
    q, rf, quiet = st[n]; L_out = rd(f"{D}/{n}.out")
    for l in L_out[-20:]:
        t = stamp(l) or 0
        if now - t > 1800: continue
        for w in ("LANE_END", "REFUSED", "PREFLIGHT_FAIL"):   # REFUSED: once an hour per lane (lanes retry every 2 min now)
            if f" {w}" in l: alert(f"{n}|refused|{int(now // 3600)}" if w == "REFUSED" else f"{n}|{l[:14]}|{w}", f"LANE {n}: {l[15:200]}")
    if pend(n, "PC") and not q and not rf and quiet > 10:
        alert(f"{n}|quiet|{int(now // 3600)}", f"LANE {n} quiet {int(quiet)} min with {len(pend(n, 'PC'))} line(s) left")
    if not q: continue
    mv = [x for x in pend(n) if x != started(n)]
    if not mv: continue
    ok = [w for w, ns in acct.items() if w != v and not any(st[m][0] or st[m][1] or dead(m, now) for m in ns)]
    if not ok:
        alert(f"{n}|noacct|{int(now // 1800)}", f"QUOTA on {n}: {len(mv)} clip(s) waiting and no other account is free"); continue
    tgt = min((m for w in ok for m in acct[w]), key=lambda m: len(pend(m, "PCM")))
    lines = []
    for x in mv:
        p = x.split(); ph = photo_of(p[1], p[2])
        if ph: lines.append(f"M {p[1]} {ph} {L[tgt]}")
        lines.append(x)
    with open(f"{D}/{n}.txt.lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        keep = [x for x in rd(f"{D}/{n}.txt") if x not in mv]
        open(f"{D}/{n}.txt", "w").write("".join(x + "\n" for x in keep))
    with open(f"{D}/{tgt}.txt.lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        have = set(rd(f"{D}/{tgt}.txt"))
        open(f"{D}/{tgt}.txt", "a").write("".join(x + "\n" for x in dict.fromkeys(lines) if x not in have or x[0] == "C"))
    alert(f"{n}|moved|{now}", f"QUOTA on {n} ({L[n][-1]}): moved {len(mv)} clip(s) to {tgt} ({L[tgt][-1]}) with 2K photo copies")
# ---- 1b: refusal streak (owner 2026-12-24: "Ok for move but only rest the account if continuously error for 10 min").
# An account whose lanes have been REFUSED for 10+ min with no success in between (and still refused in the last 5 min):
# its waiting jobs move to the least busy healthy account (fq move: 2K photo copies first), its first lane rests 30 min
# and its other lanes rest until that first lane has made something again (then they are let go here). Any DONE ends a streak.
import contextlib, io
sys.path.insert(0, os.path.join(_KIT, "tools"))
try: import fq as FQ0
except Exception: FQ0 = None
def evts(ns):
    ev = []
    for m in ns:
        for l in rd(f"{D}/{m}.out")[-400:]:
            t = stamp(l)
            if t and now - t < 7200 and (" REFUSED " in l or " DONE " in l): ev.append((t, "R" if " REFUSED " in l else "D", m))
    return sorted(ev)
def rest_of(m):
    try: return float(open(f"{D}/{m}.rest").read().split()[0])
    except (OSError, ValueError, IndexError): return None
letter = {v: k for k, v in (FQ0.ACCTS.items() if FQ0 else [])}
for v, ns in acct.items():
    ns = sorted(ns); ev = evts(ns); lead = ns[0]
    # staged return: the first lane's rest is over and it has made something since => let the others go
    r0 = rest_of(lead)
    if r0 is not None and r0 <= now and any(k == "D" and m == lead and t > r0 for t, k, m in ev):
        for m in ns:
            try: os.remove(f"{D}/{m}.rest")
            except OSError: pass
        alert(f"{v}|back|{int(r0)}", f"ACCOUNT {letter.get(v, '?')}: first lane worked after its rest, all lanes back")
        continue
    if any(resting(m) for m in ns) or not FQ0 or v not in letter: continue
    lastd = max([t for t, k, m in ev if k == "D"], default=0); st_ = [t for t, k, m in ev if k == "R" and t > lastd]
    if not st_ or now - st_[-1] > 300 or st_[-1] - st_[0] < 600: continue
    ok = [w for w, ms in acct.items() if w != v and w in letter and not any(st[m][1] or dead(m, now) for m in ms)]
    slugs = sorted({x.split()[1] for m in ns for x in pend(m, "PC")})
    moved = []
    if ok:
        for sl in slugs:
            tgt = min(ok, key=lambda w: sum(len(pend(m, "PCM")) for m in acct[w]))
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf): FQ0.move(sl, letter[tgt])
                moved.append(f"{sl}->{letter[tgt]}")
            except (Exception, SystemExit) as e: open(LOG, "a").write(f"  (guard: move {sl}: {type(e).__name__} {str(e)[:120]})\n")
    open(f"{D}/{lead}.rest", "w").write(f"{now + 1800}\n")
    for m in ns[1:]: open(f"{D}/{m}.rest", "w").write(f"{now + 3 * 3600}\n")
    alert(f"{v}|streak|{int(st_[0])}", f"ACCOUNT {letter[v]}: refused for {int((st_[-1] - st_[0]) / 60)} min in a row; "
          + (f"moved {', '.join(moved)} (2K photo copies first); " if moved else ("nothing waiting to move; " if ok or not slugs else "NO healthy account to move to; "))
          + f"resting: lane {lead} until {time.strftime('%H:%M', time.localtime(now + 1800))}, the others until it works again")
# ---- 2b: lines stuck on WAIT (owner 2026-12-24, approved: Skincare's photo lanes waited 1.5 h for picks and nothing fired,
# because a waiting lane logs START/WAIT every minute and never looks quiet). A line that has waited 10+ min:
#   no pick yet for the photo it needs  -> alert "CLAUDE PICKS": Claude's job, so NOT the words "NEEDS PICK", which play the 3-minute sound on the owner's PC (owner 2027-01-02)
#   picked, but on another account      -> its 2K copy (M line) is queued at the front of that lane by itself, and noted
def waits(n):
    first, last = {}, {}
    for l in rd(f"{D}/{n}.out")[-600:]:
        m = re.match(r"(\S+ \S+) (WAIT|DONE) (.+)$", l)
        if not m: continue
        t = stamp(l) or 0; x = m[3].split(" |")[0].strip()
        if m[2] == "DONE": first.pop(x, None); last.pop(x, None)
        else: first.setdefault(x, t); last[x] = t
    return {x: first[x] for x in first if now - last[x] < 300 and now - first[x] >= 600}
sys.path.insert(0, os.path.join(_KIT, "tools"))
try:
    import fq as FQ, flow_api as FA
except Exception as e: FQ = None; open(LOG, "a").write(f"  (guard: needs-pick check off: {type(e).__name__})\n")
for n, v in (L.items() if FQ else []):
    w = {x: t for x, t in waits(n).items() if x not in set(rd(f"{D}/{n}.done"))}
    if not w: continue
    mail = ENV.get(v, "").strip().lower(); nopick, copy = {}, {}
    for x, t0 in w.items():
        p = x.split()
        if len(p) < 3 or p[0] not in ("P", "C"): continue
        try:
            j = FQ.job(p[1]); st = FA.load_state(j); mv = FA.load_moved(j).get(mail) or {}
            for k in FQ.photos_of(j, "clips" if p[0] == "C" else "photos", [int(p[2])]).get(int(p[2]), []):
                pid = ((st.get("picks") or {}).get(str(k)) or {}).get("id")
                if not pid: nopick.setdefault(p[1], {}).setdefault(k, t0)
                elif FA.id_email(pid).lower() not in ("", mail) and (mv.get(str(k)) or {}).get("src") != pid: copy.setdefault(p[1], set()).add(k)
        except (Exception, SystemExit) as e: open(LOG, "a").write(f"  (guard: {x}: {type(e).__name__})\n")
    for sl, ph in nopick.items():
        t0 = min(ph.values())
        alert(f"needpick|{sl}|{','.join(map(str, sorted(ph)))}|{int(now // 3600)}",
              f"CLAUDE PICKS {sl}: photo(s) {', '.join(map(str, sorted(ph)))} have no pick; lane {n} waiting since {time.strftime('%H:%M', time.localtime(t0))} ({int((now - t0) / 60)} min)")
    for sl, ph in copy.items():
        add_ = [f"M {sl} {k} {v}" for k in sorted(ph)]
        with open(f"{D}/{n}.txt.lock", "w") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            t = rd(f"{D}/{n}.txt"); d = set(rd(f"{D}/{n}.done"))
            new = [x for x in add_ if x not in t or x in d]
            if new:
                keep = [x for x in rd(f"{D}/{n}.done") if x not in new]   # read BEFORE open(..., "w"), which empties the file first (2027-01-02: this wiped lane pA2's done list)
                open(f"{D}/{n}.done", "w").write("".join(x + "\n" for x in keep))
                open(f"{D}/{n}.txt", "w").write("".join(x + "\n" for x in new + [y for y in t if y not in new]))
        if new: alert(f"copy|{sl}|{n}|{','.join(map(str, sorted(ph)))}", f"PHOTO COPY {sl}: photo(s) {', '.join(map(str, sorted(ph)))} were on another account; 2K copy queued first in lane {n}")
# ---- 2b: captcha money, every 10 min (2026-12-25: both captcha accounts hit $0, all 12 lanes hung 30 min and no alert named the cause)
if time.localtime().tm_min % 10 == 0 or "--captcha" in sys.argv:
    try:
        rq = urllib.request.Request("https://api.useapi.net/v1/google-flow/accounts/captcha-providers", headers={"Authorization": "Bearer " + ENV.get("USEAPI_TOKEN", "")})
        bal = {k: float(v.get("balance") or 0) for k, v in (json.load(urllib.request.urlopen(rq, timeout=20)).get("balances") or {}).items()}
        tot = sum(max(0, b) for b in bal.values()); txt = ", ".join(f"{k} ${b:.2f}" for k, b in sorted(bal.items()))
        if bal and tot < 0.05: alert("captcha|empty|" + time.strftime("%m-%d %H"), f"CAPTCHA EMPTY ({txt}): no photo, clip or 1080p download can run until the owner tops one up; the lanes go on by themselves after that")
        elif bal and tot < 5: alert("captcha|low|" + time.strftime("%m-%d"), f"CAPTCHA LOW ({txt}): tell the owner to top up now, before the lanes stop")
    except Exception as e: print("captcha check:", type(e).__name__)
# ---- 2c: Flow accounts, every 10 min (owner 2026-12-27, approved: account C sat at 44 credits, then was locked by Google,
# and its 3 lanes did nothing with no alert). LOCKED = Google wants a new sign-in; LOW = 2,000 credits or less; EMPTY = under 100.
if time.localtime().tm_min % 10 == 5 or "--accounts" in sys.argv:
    done_mail = set()
    for v, k in sorted(letter.items(), key=lambda x: x[1]):
        mail = ENV.get(v, "").strip()
        if not mail or mail.lower() in done_mail: continue
        done_mail.add(mail.lower()); day = time.strftime("%m-%d"); hour = time.strftime("%m-%d %H")
        try:
            rq = urllib.request.Request("https://api.useapi.net/v1/google-flow/accounts/" + urllib.parse.quote(mail), headers={"Authorization": "Bearer " + ENV.get("USEAPI_TOKEN", "")})
            d = json.load(urllib.request.urlopen(rq, timeout=20))
        except Exception as e: print("account check:", k, type(e).__name__); continue   # our own network or useapi down: not the account's fault
        c = (d.get("credits") or {}).get("credits"); why = str(d.get("error") or d.get("health") or "no reason given")
        if d.get("error") or c is None: alert(f"acct|{k}|locked|{day}", f"FLOW ACCOUNT {k} NOT WORKING: {why.split(chr(46)+chr(32))[0][:170].rstrip(chr(46))}. Its lanes do nothing until the owner fixes it")
        elif c < 100: alert(f"acct|{k}|empty|{hour}", f"FLOW ACCOUNT {k} EMPTY ({c} credits): its lanes do nothing until the owner refills it")
        elif c <= 2000: alert(f"acct|{k}|low|{day}", f"FLOW ACCOUNT {k} LOW ({c} credits): tell the owner to refill it now")
# ---- 3: posts, every 15 min
if time.localtime().tm_min % 15 == 0 or "--posts" in sys.argv:
    for led in glob.glob(f"{KIT}/jobs/*/final/posted.json"):
        if now - os.path.getmtime(led) > 2 * 86400: continue
        j = os.path.dirname(os.path.dirname(led)); name = os.path.basename(j)
        subprocess.run([PY, "tools/social_post.py", "status", name], cwd=KIT, capture_output=True, timeout=120)
        try: d = json.load(open(led))
        except Exception: continue
        for p, e in d.items():
            s = e.get("state"); err = str(e.get("error") or "")
            due = e.get("at") or (e.get("sent") if s != "scheduled" else "") or ""
            try:
                from zoneinfo import ZoneInfo; import datetime as dt
                t = dt.datetime.strptime(due[:16], "%Y-%m-%dT%H:%M").replace(tzinfo=ZoneInfo(e.get("at_tz") or "Europe/Berlin")).timestamp()
            except ValueError: t = now
            if s == "failed": alert(f"{name}|{p}|failed|{due}", f"POST FAILED {name} {p}: {err[:160]}")
            elif s in ("sending", "sent", "scheduled") and "retry it automatically" not in err and now - t > 2700:
                alert(f"{name}|{p}|stuck|{due}", f"POST STUCK {name} {p}: still '{s}' {int((now - t) / 60)} min after it was due")
for m in out: print(m)

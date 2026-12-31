#!/opt/ugc-venv/bin/python
"""Post finished videos to Instagram, Facebook Pages, Threads, TikTok and YouTube through upload-post.com.

  social_post.py check                     test the key, show each character's connected accounts
  social_post.py connect CHARACTER         make a 48 h link; the user opens it in that character's phone browser
  social_post.py direct CHARACTER PLATFORM  15-minute sign-in link for ONE platform, when the connect page itself fails
  social_post.py page CHARACTER [PAGE_ID]  show the Facebook Pages of that login, or fix the one to post to
  social_post.py plan JOB [JOB...]         show exactly what would be sent. Posts nothing
  social_post.py post JOB [JOB...] --yes   post for real (only after the user's OK in chat)
  social_post.py status JOB                live / failed per platform, the links, and whether it was re-encoded
  social_post.py cancel JOB --yes          cancel a scheduled post that has not gone out

Options for plan/post:
  --platforms instagram,facebook,threads,tiktok,youtube     default: all five
  --at "2026-12-20 18:00" --tz America/New_York    schedule instead of posting now
  --every 2                                        hours between two videos of the SAME character (needs --at)
  --trial manual|auto --platforms instagram        Instagram Trial Reel, shown to non-followers only; needs a public account, 1,000+ followers
  --fb-video                                       Facebook as a normal Page video, not a Reel (for videos over 90 s)

JOB is a job folder name or its slug (potpie-korean-chef). The words come from <job>/final/post.json:
  {"title": "YouTube title, up to 100 characters", "caption": "text + #hashtags", "threads": "optional, up to 500"}

Files: YouTube + TikTok get the 4K final, Instagram, Facebook + Threads the full
1080p60 final (4K is over Instagram's and Threads' limits; for Facebook Upload-Post shrinks 4K to 1080p itself). The title is for YouTube only.
A video that was put in the Topaz queue (tools/topaz.py)
goes out as its *_topaz_1080p60.mp4, and is refused until Topaz is done. Never the ~92 MB *_ml.mp4 copy. The AI-generated label is always on. A platform that was already sent is
never sent again; only one that clearly failed can be.
The key comes only from /root/.uploadpost.env (the user runs tools/uploadpost_key.sh).
"""
import argparse, datetime as dt, glob, json, os, subprocess, sys, uuid
from zoneinfo import ZoneInfo
import requests
import topaz

KIT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
API = os.environ.get("UPLOADPOST_API", "https://api.upload-post.com")
ENV = os.environ.get("UPLOADPOST_ENV", "/root/.uploadpost.env")
CAST = f"{KIT}/assets/cast/social_profiles.json"
ALL = ["instagram", "facebook", "threads", "tiktok", "youtube"]
GROUPS = [("4K", ["youtube", "tiktok"]), ("1080p60", ["instagram", "facebook", "threads"])]
# (profile, platform): an account that belongs to another character. Refused until the right one is connected.
WRONG = {("jiyu-woman", "youtube"): "@sakurarecipes"}   # Japanese Grandma's channel (2026-12-29)
MB = 1e6
# size MB, Mbps, width px, seconds (docs.upload-post.com/api/video-requirements, 2026-12-19)
LIMITS = {"instagram": (300, 25, 1920, 900), "threads": (1000, 100, 1920, 300),
          "facebook": (4000, None, None, 90),   # over 90 s it stops being a Reel and loses the AI label
          "tiktok": (3000, None, 4096, 600), "youtube": (4000, None, None, None)}


def key():
    try:
        for line in open(ENV):
            if line.startswith("UPLOADPOST_KEY="):
                k = line.split("=", 1)[1].strip()
                if k: return k
    except FileNotFoundError: pass
    sys.exit("No Upload-Post key yet: the user runs tools/uploadpost_key.sh and pastes it there.")


def call(method, path, **kw):
    r = requests.request(method, API + path, headers={"Authorization": "Apikey " + key()}, timeout=60, **kw)
    try: return r.status_code, r.json()
    except ValueError: return r.status_code, {"message": r.text[:200]}


def need(res, what):
    code, j = res
    if code >= 400 or j.get("success") is False:
        sys.exit(f"{what} failed: HTTP {code} {j.get('message') or j.get('error') or j}")
    return j


def cast(): return json.load(open(CAST))


def profiles():
    j = need(call("GET", "/api/uploadposts/users"), "list profiles")
    return {p["username"]: p.get("social_accounts") or {} for p in j.get("profiles", [])}


def account(accts, pf):
    """(state, name) of one connected account."""
    a = accts.get(pf)
    if not a: return "missing", ""
    if not isinstance(a, dict): return "ok", str(a)
    return ("reconnect" if a.get("reauth_required") else "ok"), a.get("handle") or a.get("display_name") or "connected"


def fb_page(prof):
    """(page, all pages). page is None when several exist and none is pinned: Upload-Post would silently take the first."""
    j = need(call("GET", "/api/uploadposts/users/facebook-page", params={"profile_username": prof}), "Facebook Pages")
    pages = j.get("pages") or []; pin = j.get("selected_page_id")
    if pin: return next((p for p in pages if p["id"] == pin), {"id": pin, "name": j.get("selected_page_name")}), pages
    return (pages[0] if len(pages) == 1 else None), pages


def page(args):
    c = args[0]
    if c not in cast(): sys.exit(f"unknown character; known: {', '.join(cast())}")
    prof = cast()[c]
    if len(args) > 1:
        r = need(call("POST", "/api/uploadposts/users/facebook-page",
                      json={"profile_username": prof, "facebook_page_id": args[1]}), "set Page")
        print(f"{c} now posts to the Page: {r.get('facebook_page_name')}"); return
    use, pages = fb_page(prof)
    for p in pages: print(f"  {p['id']}  {p['name']}" + ("   <- posts go here" if use and p["id"] == use["id"] else ""))
    if not pages: print("  no Pages on this login")
    elif not use: print(f"Several Pages: ask the user which, then: social_post.py page {c} PAGE_ID")


def find_job(name):
    name = name.rstrip("/")
    if os.path.isdir(name): return os.path.abspath(name)
    hits = [d for d in glob.glob(f"{KIT}/jobs/*") if os.path.isdir(d)
            and (os.path.basename(d) == name or os.path.basename(d).split(" - ", 1)[-1] == name)]
    if len(hits) != 1:
        sys.exit(f"{name}: " + ("no such job" if not hits else "several jobs match, use the full folder name: "
                                + ", ".join(map(os.path.basename, hits))))
    return hits[0]


def character(job):
    slug = os.path.basename(job)
    for c in sorted(cast(), key=len, reverse=True):
        if slug.endswith("-" + c): return c
    sys.exit(f"{slug}: the folder name does not end in a character from {os.path.basename(CAST)} ({', '.join(cast())})")


def one(job, pattern):
    fs = [f for f in glob.glob(glob.escape(job) + "/final/" + pattern) if not f.endswith("_ml.mp4")]
    if len(fs) > 1: sys.exit(f"{os.path.basename(job)}: several files match {pattern}; keep only the approved one")
    return fs[0] if fs else None


def probe(f):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height:format=duration,size,bit_rate", "-of", "json", f]))
    s, m = j["streams"][0], j["format"]
    return dict(w=s["width"], h=s["height"], sec=float(m["duration"]), mb=int(m["size"]) / MB, mbps=int(m["bit_rate"]) / MB)


# Put on top of the caption on EVERY platform (owner 2026-12-31: "all posts, including Instagram")
TOP = {"greek-grandma": "https://greekgrandmarecipes.com/\n☝️GET MY COOKBOOK HERE☝️"}


def words(job):
    p = f"{job}/final/post.json"
    if not os.path.exists(p): sys.exit(f"{os.path.basename(job)}: no final/post.json (title + caption) yet")
    w = json.load(open(p, encoding="utf-8"))
    title, cap = (w.get("title") or "").strip(), (w.get("caption") or "").strip()
    th = (w.get("threads") or cap).strip()
    top = TOP.get(character(job))
    if top and cap: cap, th = [x if top.split("\n")[0] in x else f"{top}\n\n{x}" for x in (cap, th)]
    bad = [m for c, m in [(not title or not cap, "title and caption are both needed"),
        (len(title) > 100, f"title is {len(title)} characters (YouTube max 100)"),
        ("<" in title + cap or ">" in title + cap, "YouTube refuses < and >"),
        (len(cap) > 2200, f"caption is {len(cap)} characters (max 2200)"),
        (cap.count("#") > 30, "more than 30 hashtags (Instagram max)"),
        (len(th) > 500, f"Threads text is {len(th)} characters (max 500): add a shorter \"threads\" text")] if c]
    if bad: sys.exit(f"{os.path.basename(job)}/final/post.json: " + "; ".join(bad))
    return title, cap, th


# Put on top of the YouTube description only, never on the other platforms (owner 2026-12-26)
YT_TOP = {"mexican-grandma": "https://mexicangrandma.com/\n👆GET MY COOKBOOK HERE👆"}


def yt_desc(job, cap):
    top = YT_TOP.get(character(job))
    return f"{top}\n\n{cap}" if top and top.split("\n")[0] not in cap else cap


def ledger_path(job): return f"{job}/final/posted.json"


def ledger(job):
    try: return json.load(open(ledger_path(job)))
    except FileNotFoundError: return {}


def save(job, led):
    tmp = ledger_path(job) + ".tmp"
    with open(tmp, "w") as f: json.dump(led, f, indent=1)
    os.replace(tmp, ledger_path(job))


TRIAL = None   # --trial: Instagram Trial Reel, shown to non-followers only (owner 2026-12-25). docs.upload-post.com "Trial Reels (share_mode)"
FB_VIDEO = False   # --fb-video: Facebook as a normal Page video (no 90 s limit, not a Reel); owner 2026-12-24


def build(job, want, when):
    """The requests for one job, checked against every limit. Sends nothing."""
    title, cap, th = words(job)
    hd, uhd, led, out = one(job, "*_1080p60_captions.mp4"), one(job, "*_2160p60_captions.mp4"), ledger(job), []
    tz = topaz.for_post(job, hd) if hd else None   # owner 2026-12-28: a video sent to Topaz posts from the Topaz file, on every platform
    if tz: hd, uhd = tz, None
    for label, pfs in GROUPS:
        pfs = [p for p in pfs if p in want and led.get(p, {}).get("state") in (None, "failed", "cancelled")]
        if not pfs: continue
        f = (uhd or hd) if label == "4K" else hd
        if not f: sys.exit(f"{os.path.basename(job)}: no 1080p60 final found")
        m = probe(f)
        for p in pfs:
            smb, br, wid, sec = LIMITS[p]
            if p == "facebook" and FB_VIDEO: smb, sec = 10240, 4 * 3600   # Upload-Post: Page video up to 10 GB / 4 h
            over = [t for c, t in [(m["mb"] > smb, f"{m['mb']:.0f} MB (max {smb})"),
                (br and m["mbps"] > br, f"{m['mbps']:.0f} Mbps (max {br})"),
                (wid and m["w"] > wid, f"{m['w']} px wide (max {wid})"),
                (sec and m["sec"] > sec, f"{m['sec']:.0f} s (max {sec})")] if c]
            if over: sys.exit(f"{os.path.basename(f)} is over {p}'s limit: " + ", ".join(over))
        d = [("user", cast()[character(job)])] + [("platform[]", p) for p in pfs]
        d += [("title", title), ("async_upload", "true"), ("is_ai_generated", "true"),
              ("external_id", os.path.basename(job)[:255])]
        if "youtube" in pfs: d += [("youtube_title", title), ("youtube_description", yt_desc(job, cap)), ("privacyStatus", "public")]
        if "tiktok" in pfs: d += [("tiktok_title", cap), ("post_mode", "DIRECT_POST"),
                                  ("privacy_level", "PUBLIC_TO_EVERYONE"), ("disable_inbox_fallback", "true")]
        if "instagram" in pfs: d += [("instagram_description", cap), ("media_type", "REELS")] + ([("share_mode", TRIAL)] if TRIAL else [])
        if "facebook" in pfs: d += [("facebook_title", cap), ("facebook_description", cap),
                                    ("facebook_media_type", "VIDEO" if FB_VIDEO else "REELS"), ("facebook_is_ai_generated", "true")]
        if "threads" in pfs: d += [("threads_title", th)]
        if when: d += [("scheduled_date", when[0]), ("timezone", when[1])]
        out.append((pfs, f, m, d))
    return out


def send(f, data, rid):
    """Stream the file with curl; the key goes in through stdin so it never shows in the process list."""
    cmd = ["curl", "-sS", "--max-time", "1800", "-K", "-", "-w", "\n%{http_code}"]
    for k, v in data + [("request_id", rid)]: cmd += ["--form-string", f"{k}={v}"]
    cmd += ["-F", f'video=@"{f}";type=video/mp4', API + "/api/upload"]
    r = subprocess.run(cmd, input=f'header = "Authorization: Apikey {key()}"\nheader = "Idempotency-Key: {rid}"\n',
                       capture_output=True, text=True)
    if r.returncode: return 0, {"message": r.stderr.strip()[:200]}
    body, _, code = r.stdout.rpartition("\n")
    try: return int(code), json.loads(body)
    except ValueError: return int(code), {"message": body[:200]}


def times(jobs, a):
    if not a.at:
        if a.every is not None: sys.exit("--every needs --at")
        return [None] * len(jobs)
    if not a.tz: sys.exit("--at needs --tz, e.g. --tz America/New_York")
    start, n, out = dt.datetime.strptime(a.at, "%Y-%m-%d %H:%M"), {}, []
    for j in jobs:
        c = character(j); i = n.get(c, 0); n[c] = i + 1
        if i and a.every is None: sys.exit("two videos of one character need --every HOURS")
        t = start + dt.timedelta(hours=i * (a.every or 0))
        if t.replace(tzinfo=ZoneInfo(a.tz)) <= dt.datetime.now(dt.timezone.utc): sys.exit(f"{t} {a.tz} is in the past")
        out.append((t.strftime("%Y-%m-%dT%H:%M:%S"), a.tz))
    return out


FB_IG = f"{KIT}/assets/cast/facebook_from_instagram.json"


def fb_rule(j, want, a):
    """Owner test from 2026-12-22: these characters get Facebook through Instagram's own auto-share
    (Accounts Center), so the kit does not post to Facebook for them unless --platforms names facebook."""
    if "facebook" in want and os.path.exists(f"{j}/final/fb_share.json"):   # shared by phone before 2026-12-25: never twice
        print(f"{os.path.basename(j)}: Facebook skipped, already shared from Instagram (final/fb_share.json)")
        want = [x for x in want if x != "facebook"]
    try: skip = set(json.load(open(FB_IG)).get("characters", []))
    except FileNotFoundError: skip = set()
    try: manual = set(json.load(open(FB_IG)).get("manual_share", []))
    except FileNotFoundError: manual = set()
    if character(j) in manual and "facebook" in want:
        if a.platforms: sys.exit(f"{os.path.basename(j)}: Facebook is shared by hand from Instagram in Multilogin for {character(j)} "
                                 f"(owner rule, {os.path.basename(FB_IG)} manual_share). Remove facebook from --platforms.")
        print(f"{os.path.basename(j)}: Facebook skipped, shared by hand from Instagram in Multilogin")
        return [x for x in want if x != "facebook"]
    if character(j) in skip and "facebook" in want and not a.platforms:
        print(f"{os.path.basename(j)}: Facebook skipped, it comes from Instagram auto-share ({os.path.basename(FB_IG)})")
        return [p for p in want if p != "facebook"]
    return want


GAP_H = 1.75   # owner: 1 reel per account per round, rounds about 2 h apart


def _when(e):
    """the time a ledger entry goes (or went) out, in UTC"""
    try:
        if e.get("at"): return dt.datetime.fromisoformat(e["at"]).replace(tzinfo=ZoneInfo(e.get("at_tz") or "UTC")).astimezone(dt.timezone.utc)
        if e.get("sent"): return dt.datetime.fromisoformat(e["sent"]).astimezone().astimezone(dt.timezone.utc)
    except ValueError: return None


def round_rule(jobs, slots, want, a):
    if a.every is not None and a.every < GAP_H: sys.exit(f"--every {a.every}: rounds are about 2 h apart, at least {GAP_H} h (owner rule)")
    if getattr(a, "force_round", False): return
    now = dt.datetime.now(dt.timezone.utc); mine = set(jobs)
    for j, w in zip(jobs, slots):
        c = character(j)
        t = dt.datetime.fromisoformat(w[0]).replace(tzinfo=ZoneInfo(w[1])).astimezone(dt.timezone.utc) if w else now
        for led in glob.glob(f"{KIT}/jobs/*/final/posted.json"):
            o = os.path.dirname(os.path.dirname(led))
            if o in mine or not o.endswith("-" + c): continue
            try: L = json.load(open(led))
            except ValueError: continue
            for pf, e in L.items():
                if pf not in want or not isinstance(e, dict) or e.get("state") in ("failed", "cancelled"): continue
                u = _when(e)
                if u and abs((u - t).total_seconds()) < GAP_H * 3600:
                    sys.exit(f"Nothing sent. {c} {pf} already has {os.path.basename(o)} at {u:%m-%d %H:%M} UTC; "
                             f"1 reel per account per round (>= {GAP_H} h apart). Pick a later --at.")


def plan_or_post(a):
    want = a.platforms.split(",") if a.platforms else ALL
    if set(want) - set(ALL): sys.exit("unknown platform: " + ", ".join(sorted(set(want) - set(ALL))))
    jobs = [find_job(j) for j in a.jobs]
    if len(set(jobs)) != len(jobs): sys.exit("the same job is listed twice")
    real = a.cmd == "post"
    if real and not a.yes: sys.exit("post needs --yes, and only after the user's OK in chat. Use plan to look first.")
    slots = times(jobs, a); round_rule(jobs, slots, want, a)
    work = [(j, w, build(j, fb_rule(j, want, a), w)) for j, w in zip(jobs, slots)]   # check everything before sending anything
    if real:
        have = profiles(); bad = []; pages = {}
        for j, _, reqs in work:
            c = character(j)
            for pfs, *_ in reqs:
                for p in pfs:
                    s, _n = account(have.get(cast()[c], {}), p)
                    if s != "ok": bad.append(f"{c} {p}: " + ("not connected" if s == "missing" else "must be reconnected"))
                    elif WRONG.get((cast()[c], p)) == _n: bad.append(f"{c} {p}: {_n} is another character's account, connect the right one or leave {p} out with --platforms")
                    elif p == "facebook" and c not in pages:
                        pages[c], every = fb_page(cast()[c])
                        if not pages[c]: bad.append(f"{c} facebook: " + (f"{len(every)} Pages and none chosen, run: page {c}"
                                                                        if every else "this login has no Page"))
        if bad: sys.exit("Nothing sent. " + "; ".join(sorted(set(bad))))
    failed = False
    for j, w, reqs in work:
        print(f"\n{os.path.basename(j)}  ->  {character(j)}  " + (f"at {w[0]} {w[1]}" if w else "now"))
        led = ledger(j)
        for p in want:
            s = led.get(p, {}).get("state")
            if s not in (None, "failed", "cancelled"): print(f"  {p}: skipped, already {s}")
        for pfs, f, m, d in reqs:
            print(f"  {' + '.join(pfs)}: {os.path.basename(f)}  {m['w']}x{m['h']}  {m['mbps']:.0f} Mbps  {m['mb']:.0f} MB  {m['sec']:.0f} s")
            if not real: continue
            if "facebook" in pfs:
                pg = pages[character(j)]; d = d + [("facebook_page_id", pg["id"])]; print(f"    Facebook Page: {pg['name']}")
            rid = str(uuid.uuid4())
            for p in pfs: led[p] = {"state": "sending", "request_id": rid, "file": os.path.basename(f),
                                    "sent": dt.datetime.now().isoformat(timespec="seconds")}
            save(j, led)      # written first: a lost reply must never lead to a double post
            code, r = send(f, d, rid)
            if code in (200, 202) and r.get("success") is not False:
                for p in pfs: led[p].update(state="scheduled" if w else "sent", job_id=r.get("job_id"), **({"at": w[0], "at_tz": w[1]} if w else {}),
                                            request_id=r.get("request_id") or rid)
                print("    accepted; run status in a few minutes")
            elif 400 <= code < 500 and code != 408:
                for p in pfs: led[p].update(state="failed", error=str(r.get("message") or r.get("error")))
                print(f"    REFUSED: HTTP {code} {r.get('message') or r.get('error')}"); failed = True
            else:
                print(f"    NO CLEAR ANSWER (HTTP {code} {r.get('message') or r.get('error')}). It may still go out: run status, do not resend"); failed = True
            save(j, led)
        if not real:
            t, c, th = words(j)
            print(f"  YouTube title: {t}\n  Caption: {c}" + (f"\n  Threads: {th}" if th != c else ""))
            if "youtube" in want and yt_desc(j, c) != c: print("  YouTube description: " + yt_desc(j, c).replace("\n", " / "))
            print("  AI-generated label: on" + (f"\n  TRIAL REEL, non-followers only ({a.trial}: " + ("the owner decides in the Instagram app" if a.trial == "manual" else "Instagram shares it with followers if it does well in 72 h") + ")" if TRIAL else ""))
    if not real: print("\nPLAN ONLY, nothing was posted.")
    if failed: sys.exit(1)


def status(a):
    for name in a.jobs:
        j = find_job(name); led = ledger(j); print(os.path.basename(j))
        if not led: print("  nothing sent yet"); continue
        for p, e in led.items():
            # Upload-Post retries YouTube's shared daily limit by itself: keep it "sent", so it is polled and never sent twice
            if e["state"] == "failed" and "retry it automatically" in str(e.get("error")): e["state"] = "sent"
            if e["state"] not in ("sending", "sent", "scheduled"): continue
            q = {"job_id": e["job_id"]} if e.get("job_id") else {"request_id": e["request_id"]}
            code, r = call("GET", "/api/uploadposts/status", params=q)
            if code == 404:
                e["note"] = "Upload-Post has no record of it yet: check the account itself before sending again"; continue
            if code >= 400: e["note"] = f"status check failed: HTTP {code} {r.get('message') or ''}"; continue
            e.pop("note", None)
            x = next((x for x in r.get("results") or [] if x.get("platform") == p), None)
            done = r.get("status") in ("completed", "failed", "retryable")
            if x is None:
                if done: e["note"] = f"request {r['status']} with no result for this platform: check the account itself"
                continue
            if x.get("skipped") or x.get("status") == "skipped": e.update(state="failed", error="account not connected")
            elif x.get("success") is False and (done or x.get("status") == "failed"):
                err = str(x.get("error") or x.get("error_message") or x.get("message"))
                if "retry it automatically" in err: e.update(state="sent", error=err, note=err)
                else: e.update(state="failed", error=err)
            elif x.get("success") and (done or x.get("post_url") or x.get("url")):
                e.update(state="live", url=x.get("post_url") or x.get("url"), warnings=x.get("warnings") or [])
                if "video_was_transcoded" in x: e["reencoded"] = x["video_was_transcoded"]
        save(j, led)
        for p, e in led.items():
            q = {True: " | RE-ENCODED by Upload-Post", False: " | not re-encoded"}.get(e.get("reencoded"), "")
            print(f"  {p}: {e['state']}  {e.get('url') or (e.get('error') if e['state'] == 'failed' else '') or ''}{q}"
                  + (f"  ({e['note']})" if e.get("note") else "") + "".join(f"\n    warning: {w}" for w in e.get("warnings") or []))


def cancel(a):
    if not a.yes: sys.exit("cancel needs --yes")
    for name in a.jobs:
        j = find_job(name); led = ledger(j)
        for jid in {e["job_id"] for e in led.values() if e["state"] == "scheduled" and e.get("job_id")}:
            need(call("DELETE", f"/api/uploadposts/schedule/{jid}"), "cancel")
            for e in led.values():
                if e.get("job_id") == jid: e["state"] = "cancelled"
            save(j, led); print(f"cancelled {jid}")


def check():
    me = need(call("GET", "/api/uploadposts/me"), "key check"); u = me.get("api_usage") or {}
    print(f"key OK, plan {me.get('plan')}, uploads used {u.get('used', '?')} of {u.get('limit', '?')}")
    have = profiles()
    for c, prof in cast().items():
        print(f"{c}: " + ", ".join(f"{p} " + {"ok": n, "missing": "-", "reconnect": f"{n} RECONNECT"}[s]
                                  for p in ALL for s, n in [account(have.get(prof, {}), p)]))
        if account(have.get(prof, {}), "facebook")[0] == "ok":
            use, every = fb_page(prof)
            print(f"    Facebook Page: {use['name']}" if use else f"    Facebook Page: {len(every)} found, NONE CHOSEN (run: page {c})")


def connect(c):
    if c not in cast(): sys.exit(f"unknown character; known: {', '.join(cast())} (add new ones to {os.path.basename(CAST)})")
    prof = cast()[c]
    if prof not in profiles():
        need(call("POST", "/api/uploadposts/users", json={"username": prof}), "create profile")
    r = need(call("POST", "/api/uploadposts/users/generate-jwt", json={"username": prof, "platforms": ALL}), "connect link")
    print(f"{c}: open this in the browser ON THE {c.upper()} PHONE only (works 48 h, anyone with it can link accounts):\n{r['access_url']}")


def direct(args):
    if len(args) != 2 or args[0] not in cast() or args[1] not in ALL:
        sys.exit(f"use: direct CHARACTER PLATFORM  (characters: {', '.join(cast())}; platforms: {', '.join(ALL)})")
    prof = cast()[args[0]]
    if prof not in profiles(): sys.exit(f"{args[0]} has no profile yet, run: connect {args[0]}")
    r = need(call("POST", f"/api/uploadposts/oauth/{args[1]}/start",
                  json={"profile": prof, "redirect_url": "https://example.com/"}), "direct link")
    print(f"{args[0]} {args[1]}: open ON THAT PHONE within 15 minutes, works once. It ends on example.com with "
          f"connect_status=success:\n{r['authorize_url']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["check", "connect", "direct", "page", "plan", "post", "status", "cancel"])
    ap.add_argument("jobs", nargs="*")
    ap.add_argument("--platforms"); ap.add_argument("--at"); ap.add_argument("--tz")
    ap.add_argument("--every", type=float); ap.add_argument("--yes", action="store_true")
    ap.add_argument("--trial", choices=["manual", "auto"])   # Instagram only. manual = the owner shares it with followers in the app; auto = Instagram does if it does well in 72 h
    ap.add_argument("--fb-video", action="store_true")   # Facebook as a normal Page video instead of a Reel (videos over 90 s)
    ap.add_argument("--force-round", action="store_true")   # only when the owner asks in chat to break the 1-per-round rule
    a = ap.parse_args()
    FB_VIDEO = a.fb_video
    TRIAL = {"manual": "TRIAL_REELS_DONT_SHARE_TO_FOLLOWERS", "auto": "TRIAL_REELS_SHARE_TO_FOLLOWERS_IF_LIKED"}.get(a.trial)
    if TRIAL and a.platforms != "instagram": ap.error("--trial is Instagram only: add --platforms instagram")
    if a.cmd in ("plan", "post") and not TRIAL and any("trial-" in j for j in a.jobs): ap.error("this job was made for a trial reel: add --trial manual --platforms instagram")
    if a.cmd != "check" and not a.jobs: ap.error(a.cmd + " needs a name")
    {"check": lambda: check(), "connect": lambda: [connect(c) for c in a.jobs], "page": lambda: page(a.jobs), "direct": lambda: direct(a.jobs),
     "plan": lambda: plan_or_post(a),
     "post": lambda: plan_or_post(a), "status": lambda: status(a), "cancel": lambda: cancel(a)}[a.cmd]()

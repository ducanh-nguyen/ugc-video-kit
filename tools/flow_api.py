#!/usr/bin/env python3
"""Google Flow through the useapi.net API (optional, instead of clicking Flow in Chrome).

Sends the prompts in JOB/input/pack.json to Flow word for word plus the standing rules of tools/prompt_rules.py, downloads the
results into the job folder, and never needs a browser.

Setup (once):
    set USEAPI_TOKEN=user:1234-xxxx        (Windows; Linux/Mac: export USEAPI_TOKEN=...)
    set USEAPI_EMAIL=you@gmail.com          (optional: the Flow account added on useapi.net)
Never put the token in a file of this kit or in chat.

Commands (JOB = the job folder):
    python flow_api.py check  JOB               # validate pack.json + files, send nothing
    python flow_api.py photos JOB [--only 1,3] [--count 4]
    python flow_api.py pick   JOB PHOTO OPTION  # e.g. pick JOB 2 3  -> frames/F02.png
    python flow_api.py clips  JOB [--only 1,4] [--parallel 4] [--ingredients] [--voice]
    python flow_api.py status JOB
    python flow_api.py upscale JOB [--res 1080p|4K] [--only 1,4]   # clips -> clips_1080p/ (1080p free up to 10 s; 4K needs Ultra)

pack.json fields this script uses:
  settings.imodel   "Nano Banana Pro" | "nano-banana-pro" | ...       (default nano-banana-pro)
  settings.vmodel   "Omni 1.2" | "omni-flash-1.2" | "Veo 3.1 Lite" ... (default omni-flash-1.2)
  settings.framesPerPrompt  1-4 (default 4)
  settings.resolution "720p" (default)
  files   {"label": "relative/path", ...}   maps attach labels to files (paths are relative
          to the job folder first, then the work folder, i.e. the folder above tools/)
  frames[] {n, prompt, aspect ("9:16"), attach:[labels or paths]}
  clips[]  {n, image (photo number), length ("8s"), prompt,
            attach:[labels or paths; the photo is added automatically],
            voice: "built-in voice name" or a useapi voice reference (optional)}
State is kept in JOB/flow_api.json (uploaded ids, jobs, picks).
"""
import argparse, base64, concurrent.futures as cf, hashlib, json, os, re, sys, threading, time
import urllib.error, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prompt_rules   # standing rules added at send time (2026-12-22)

USE_VOICE = False  # set by clips --voice
BASE = os.environ.get("USEAPI_BASE", "https://api.useapi.net/v1/google-flow").rstrip("/")
WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMODELS = {"nano banana 3": "nano-banana-3", "nano banana pro": "nano-banana-pro", "nano banana 2": "nano-banana-2", "nano banana 2 lite": "nano-banana-2-lite"}
VMODELS = {"omni 1.2": "omni-flash-1.2", "omni flash 1.2": "omni-flash-1.2", "omni 1.2 flash": "omni-flash-1.2",
           "veo 3.1 lite": "veo-3.1-lite"}

# User rule 2026-12-10: "If there's a limit, always switch to the model down." On a daily-quota error the kit moves
# to the next model in the chain for the rest of the run and logs MODEL SWITCH (state["model_switches"] keeps it).
IMG_CHAIN = ["nano-banana-3", "nano-banana-pro", "nano-banana-2"]   # user 2026-12-10: never below Nano Banana 2
VID_CHAIN = ["omni-flash-1.2"]   # user 2026-12-10: video always Omni 1.2, never switch down; on its limit the item stops
CUR_MODEL = {}
# Slow mode (user 2026-12-19, "Carry on slower"): FLOW_IMG_START = first photo model to use (skip one whose daily limit is
# already out, so no refused request is sent first); FLOW_NO_RETRY=1 = no automatic retry after a refusal (the caller stops).
if os.environ.get("FLOW_IMG_START") in IMG_CHAIN: CUR_MODEL["image"] = os.environ["FLOW_IMG_START"]
NO_RETRY = os.environ.get("FLOW_NO_RETRY") == "1"

def is_quota(e):
    t = str(e).upper()
    return "QUOTA" in t or "RESOURCE_EXHAUSTED" in t

def model_down(kind, model, chain, job=None, st=None, why=""):
    """Returns the next model down (and remembers it for this run), or None at the bottom of the chain."""
    with LOCK:
        cur = CUR_MODEL.get(kind, model)
        if cur != model:          # another thread already switched
            return cur
        i = chain.index(model) if model in chain else -1
        if i < 0 or i + 1 >= len(chain):
            log(f"!! {kind} model {model} hit its limit and there is no model below it: stopping this item"); return None
        nxt = chain[i + 1]; CUR_MODEL[kind] = nxt
        log(f"!! MODEL SWITCH ({kind}): {model} hit its limit -> using {nxt} for the rest of this run. {str(why)[:160]}")
        if st is not None and job is not None:
            st.setdefault("model_switches", []).append({"kind": kind, "from": model, "to": nxt, "at": time.strftime("%Y-%m-%d %H:%M")})
            save_state(job, st)
        return nxt
IMG_ASPECTS = {"16:9", "4:3", "1:1", "3:4", "9:16", "auto"}
CTYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".mp4": "video/mp4"}


LOCK = threading.RLock()


def log(*a): print(*a, flush=True)


# ------------------------------------------------------------------ http
class ApiError(Exception):
    def __init__(self, code, body, retry_after=None):
        super().__init__(f"HTTP {code}: {str(body)[:400]}")
        self.code, self.body, self.retry_after = code, body, retry_after


def token():
    t = os.environ.get("USEAPI_TOKEN", "").strip()
    if not t: sys.exit("USEAPI_TOKEN is not set. Set it in the environment (never in a file or chat).")
    return t


def call(method, path, body=None, ctype="application/json", timeout=660):
    url = path if path.startswith("http") else BASE + path
    data = None
    if body is not None:
        data = body if isinstance(body, (bytes, bytearray)) else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"Authorization": "Bearer " + token(), "Content-Type": ctype})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        try: b = json.loads(raw)
        except Exception: b = raw
        ra = e.headers.get("Retry-After") or (b.get("retryAfter") if isinstance(b, dict) else None)
        raise ApiError(e.code, b, float(ra) if ra else None)


def call_retry(method, path, body=None, tries=6, **kw):
    """Retries only where the docs say nothing ran: 429 (wait Retry-After), 503 (wait 5-10 s), 596 re-verifying."""
    for i in range(tries):
        try:
            return call(method, path, body, **kw)
        except ApiError as e:
            if e.code == 429:
                wait = e.retry_after or 60
                if wait > 900: raise  # quota for ~30 min or until UTC midnight: stop and report
                log(f"  429 throttled, waiting {wait:.0f}s"); time.sleep(wait)
            elif e.code == 503 or (e.code == 596 and "verif" in str(e.body).lower()):
                log(f"  {e.code}, retrying in {10 if e.code == 503 else 60}s"); time.sleep(10 if e.code == 503 else 60)
            else:
                raise
    raise ApiError(0, "gave up after retries")


def download(url, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    for n in range(3):  # 2026-12-21: a dropped connection used to pass as a finished file (half-grey photos, a clip cut after 2 s)
        with urllib.request.urlopen(urllib.request.Request(url), timeout=300) as r, open(dest + ".part", "wb") as f:
            want, got = int(r.headers.get("Content-Length") or 0), 0
            while True:
                b = r.read(1 << 20)
                if not b: break
                f.write(b); got += len(b)
        if not want or got == want:
            os.replace(dest + ".part", dest)
            return dest
        log(f"  download cut short ({got} of {want} bytes), trying again"); time.sleep(3)
    raise ApiError(0, f"download cut short 3 times ({got} of {want} bytes)")


def download_media(url, mid, dest):
    """2026-12-15: the link in a generate reply can answer 403. Then ask /assets/<id> for a fresh link (or the bytes)."""
    try:
        return download(url, dest)
    except Exception as e:
        if not mid: raise ApiError(0, f"download failed: {e}")
        log(f"  download refused ({str(e)[:60]}), fetching a fresh link")
        r = call_retry("GET", "/assets/" + urllib.parse.quote(mid, safe=""))
        if r.get("encodedImage"):
            open(dest, "wb").write(base64.b64decode(r["encodedImage"])); return dest
        u = r.get("url") or r.get("videoUrl")
        if not u: raise ApiError(0, f"download failed and no fresh link: {e}")
        try: return download(u, dest)
        except Exception as e2: raise ApiError(0, f"download failed twice: {e2}")


# ------------------------------------------------------------------ job state
def load_pack(job):
    p = os.path.join(job, "input", "pack.json")
    if not os.path.exists(p): sys.exit(f"No {p}. Run the prompt engine first.")
    return json.load(open(p, encoding="utf-8"))


_BASE = {}   # job -> photos/picks as this process last read or wrote them


def _parts(st): return json.loads(json.dumps({k: st.get(k) or {} for k in ("photos", "picks")}))


def load_state(job):
    p = os.path.join(job, "flow_api.json")
    st = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {"uploads": {}, "photos": {}, "picks": {}, "clips": {}}
    _BASE[os.path.abspath(job)] = _parts(st)
    return st


def save_state(job, st):
    """2027-01-01: two processes on one job (new photos + a running clip) used to save their own old copy over each other, so 7 clips
    were made from an older photo. Now photos and picks that THIS process did not change are taken from the disk, under a lock."""
    import fcntl
    p = os.path.join(job, "flow_api.json"); key = os.path.abspath(job)
    with LOCK, open(p + ".lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        if os.path.exists(p) and key in _BASE:
            disk, base = json.load(open(p, encoding="utf-8")), _BASE[key]
            for part in ("photos", "picks"):
                mine, was, now = st.setdefault(part, {}), base[part], disk.get(part) or {}
                for n in set(mine) | set(now):
                    if json.dumps(mine.get(n)) == json.dumps(was.get(n)):   # not changed here: the disk is right
                        if n in now: mine[n] = now[n]
                        else: mine.pop(n, None)
        with open(p + ".tmp", "w", encoding="utf-8") as f: json.dump(st, f, indent=2)
        os.replace(p + ".tmp", p)
        _BASE[key] = _parts(st)


def norm_model(v, table, default):
    if not v: return default
    k = str(v).strip().lower()
    return table.get(k, k)


def resolve(job, pack, label):
    """attach label -> absolute file path (None if it is a photo reference)."""
    if re.fullmatch(r"(photo|frame|f)\s*[:#]?\s*\d+", str(label).strip(), re.I): return None
    rel = (pack.get("files") or {}).get(label, label)
    for base in (job, WORK):
        p = os.path.normpath(os.path.join(base, rel))
        if os.path.isfile(p): return p
    raise FileNotFoundError(f'attach "{label}" -> "{rel}" not found in the job or work folder. Add it to pack.json "files".')


def upload(job, st, path):
    with LOCK: return _upload(job, st, path)


def _upload(job, st, path):
    # uploads belong to one Flow account: key the cache by account + file content
    h = os.environ.get("USEAPI_EMAIL", "").strip().lower() + ":" + hashlib.sha1(open(path, "rb").read()).hexdigest()
    hit = st["uploads"].get(h)
    if hit: return hit
    ext = os.path.splitext(path)[1].lower()
    if ext not in CTYPES: raise ValueError(f"{path}: only jpg/png/webp/mp4 can be uploaded")
    if os.path.getsize(path) > (100 if ext == ".mp4" else 20) * 1024 * 1024: raise ValueError(f"{path}: too big for Flow")
    email = os.environ.get("USEAPI_EMAIL", "").strip()
    r = call_retry("POST", "/assets/" + urllib.parse.quote(email, safe="") if email else "/assets", open(path, "rb").read(), ctype=CTYPES[ext])
    mid = r.get("mediaGenerationId")
    mid = mid.get("mediaGenerationId") if isinstance(mid, dict) else mid
    if not mid: raise ApiError(0, f"upload of {path} returned no mediaGenerationId: {r}")
    st["uploads"][h] = mid; save_state(job, st)
    log(f"  uploaded {os.path.relpath(path, WORK)}")
    return mid


def only(arg):
    return {int(x) for x in arg.split(",") if x.strip()} if arg else None


def load_moved(job):
    """Photos copied to another Flow account as Google's own 2K file (tools/move2k.py; user, 2026-12-20). Kept apart from
    flow_api.json, because a running clip job rewrites that file when it ends."""
    p = os.path.join(job, "flow_moved.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def save_moved(job, m):
    p = os.path.join(job, "flow_moved.json"); json.dump(m, open(p + ".tmp", "w", encoding="utf-8"), indent=1); os.replace(p + ".tmp", p)


def on_account(job, n, pid):
    """The id to use for a picked photo on the account in use (USEAPI_EMAIL): its own id, or its 2K copy's id there.
    FLOW_STRICT_ACCOUNT=1: a photo that lives on another account and has no copy here stops the item (NOT_MOVED)."""
    e = os.environ.get("USEAPI_EMAIL", "").strip().lower()
    if not e or id_email(pid).lower() == e: return pid
    m = (load_moved(job).get(e) or {}).get(str(n))
    if m and m.get("src") == pid: return m["id"]
    if os.environ.get("FLOW_STRICT_ACCOUNT") == "1": raise RuntimeError(f"NOT_MOVED photo {n} is not on the account in use (run tools/move2k.py)")
    return pid


def id_email(mid):
    """The Google account a Flow media id belongs to (ids look like user:NNNN-email:<hex of the email>-image:...)."""
    import re
    m = re.search(r"email:([0-9a-f]+)-", mid or "")
    try: return bytes.fromhex(m.group(1)).decode() if m else ""
    except ValueError: return ""


def with_email(body):
    e = os.environ.get("USEAPI_EMAIL", "").strip()
    if e: body["email"] = e
    return body


# ------------------------------------------------------------------ commands
def cmd_check(job, a):
    pack = load_pack(job); bad = []
    frames, clips = pack.get("frames") or [], pack.get("clips") or []
    nums = {int(f["n"]) for f in frames}
    for f in frames:
        if not f.get("prompt"): bad.append(f"photo {f['n']}: empty prompt")
        if (f.get("aspect") or "9:16") not in IMG_ASPECTS: bad.append(f"photo {f['n']}: aspect {f.get('aspect')} not allowed")
        for l in f.get("attach") or []:
            try: resolve(job, pack, l)
            except FileNotFoundError as e: bad.append(f"photo {f['n']}: {e}")
    for c in clips:
        L = int(str(c.get("length", "8")).rstrip("s"))
        if L not in (4, 6, 8, 10) and not (c.get("end_image") and 4 <= L <= 10): bad.append(f"scene {c['n']}: length {L}s not in 4/6/8/10")
        if c.get("end_image") and int(c["end_image"]) not in nums: bad.append(f"scene {c['n']}: end photo {c['end_image']} does not exist")
        if int(c.get("image", 0)) not in nums: bad.append(f"scene {c['n']}: photo {c.get('image')} does not exist")
        for l in c.get("attach") or []:
            try: resolve(job, pack, l)
            except FileNotFoundError as e: bad.append(f"scene {c['n']}: {e}")
    try: ref_gate(pack, job)   # pre-flight (owner 2026-12-22): the attachment rules are checked before any queue starts, not mid-run
    except SystemExit as e: bad.append(str(e))
    s = pack.get("settings") or {}
    log(f"{len(frames)} photos, {len(clips)} scenes; image model {norm_model(s.get('imodel'), IMODELS, 'nano-banana-pro')}, "
        f"video model {norm_model(s.get('vmodel'), VMODELS, 'omni-flash-1.2')}")
    for b in bad: log("  PROBLEM:", b)
    log("OK" if not bad else f"{len(bad)} problem(s)")
    return 0 if not bad else 1


def save_image(item, dest):
    g = (item.get("image") or {}).get("generatedImage") or item
    url = g.get("fifeUrl")
    if not url and g.get("mediaGenerationId"):
        r = call_retry("GET", "/assets/" + urllib.parse.quote(g["mediaGenerationId"], safe=""))
        url = r.get("url")
        if not url and r.get("encodedImage"):
            open(dest, "wb").write(base64.b64decode(r["encodedImage"])); return g.get("mediaGenerationId")
    if not url: raise ApiError(0, "image has no URL yet")
    download_media(url, g.get("mediaGenerationId"), dest)
    return g.get("mediaGenerationId")



def ref_gate(pack, job=None):
    """User rule 2026-12-09/10 (hard, enforced here so no pack can break it):
    every photo attaches the face photo; a talking shot after photo 1 also attaches THIS video's photo 1 (user 2026-12-19);
    the book cover only on a photo that shows the book. Never a library/CTA photo, a photo from another job,
    or any other photo of this job, EXCEPT (user 2026-12-12) an ingredient step's `chain` photo: the previous step. Raises before anything is sent."""
    files = pack.get("files") or {}
    def is_dog(a): return bool(pack.get("pet")) and str(a).endswith(" dog") and bool(re.fullmatch(r"assets/cast/[a-z0-9-]+-dog\.jpg", str(files.get(a) or "")))
    errs = []
    for label, path in files.items():
        pl = str(path).replace("\\", "/").lower()
        if str(label).startswith("comp ") and re.fullmatch(r"(jobs/\d{4}-\d\d-\d\d - [\w-]+-american-1/frames/F\d\d\.png|batches/\d{4}-\d\d-\d\d-refs/inspo_[\w-]+\.png)", str(path).replace("\\", "/")):
            continue   # user 2026-12-12: the user-approved Seifu shot as a COMPOSITION reference for the other characters
        if "assets/cta/" in pl or "/jobs/" in pl or pl.startswith("jobs/"):
            errs.append(f"files[{label!r}] = {path}: library or other-job photos may never be attached")
    for f in pack.get("frames") or []:
        n = int(f["n"]); att = [str(a).strip() for a in f.get("attach") or []]
        txt = (f.get("prompt") or "").lower()
        shows_book = "cookbook" in txt or "99 healthy swaps" in txt or f.get("kind") == "book"
        for a in att:
            al = a.lower()
            if "face" in al: continue
            if "book cover" in al and shows_book: continue
            if al.startswith("product ") and a in files and str(files[a]).replace("\\", "/").startswith("assets/brand/"): continue   # user 2026-12-22 (Jiyu): a _pro product photo from assets/brand (playbook section 7, Ingredients)
            if is_dog(a): continue   # owner 2026-12-30: pet videos, the character's own dog photo from assets/cast
            if al.startswith("comp ") and f.get("comp") == a and a in files: continue   # composition reference (see files check)
            if f.get("master") == 1 and n > 1 and re.fullmatch(r"photo\s*1", al): continue   # user 2026-12-12: the master image (photo 1)
            if f.get("chain") and re.fullmatch(r"photo\s*%d" % int(f["chain"]), al) and int(f["chain"]) < n:
                continue   # user 2026-12-12: an ingredient step attaches the previous step's picked photo (scene continuity)
            if al.startswith(("photo", "frame", "f")) and al[-1:].isdigit():
                errs.append(f"photo {n} attaches {a!r}: no photo is ever attached; the face photo only (user 2026-12-10: no scene references)"); continue
            errs.append(f"photo {n} attaches {a!r}: not allowed (the face photo only; book cover only on a book photo)")
        if n == 1 and [a for a in att if "face" not in a.lower() and a != f.get("comp") and not is_dog(a)]:
            errs.append(f"photo 1 attaches {att}: photo 1 attaches the face photo ONLY")
        if not any("face" in a.lower() for a in att):
            errs.append(f"photo {n} has no face photo attached")
    jb = re.match(r"(\d{4}-\d\d-\d\d) - ([a-z0-9-]+?)-(american-\d+|greek-grandma|mexican-grandma|korean-chef|japanese-chef|japanese-grandma|silver-beard|silver-bob|amber-glasses|kabuki-chef|geisha-chef)$", os.path.basename(str(job or "").rstrip("/\\")))
    if jb and jb[1] >= "2026-12-19":   # user 2026-12-19: talking shots attach THIS video's photo 1; nothing from another video
        for f in pack.get("frames") or []:
            if f.get("kind") == "talking" and int(f["n"]) > 1 and not f.get("manual") and "photo 1" not in (f.get("attach") or []):
                errs.append(f"photo {f['n']} is a talking shot without this video's photo 1 (run tools/p1scene.py)")
        for label, path in files.items():
            if str(label).startswith("comp ") and not str(path).replace("\\", "/").startswith((f"jobs/{jb[1]} - {jb[2]}-american-1/", "batches/")):
                errs.append(f"files[{label!r}] = {path}: the framing reference must come from this batch's same script")
    if errs:
        raise SystemExit("REFERENCE GATE FAILED (PLAYBOOK rule 2026-12-10):\n  " + "\n  ".join(errs))

def cmd_photos(job, a):
    """All photos at once (--parallel, default 4): about the time of one photo instead of one after another.
    Photos that attach another photo (the anchor) wait until that photo has a pick."""
    pack, st = load_pack(job), load_state(job)
    ref_gate(pack, job)
    s = pack.get("settings") or {}
    model = norm_model(s.get("imodel"), IMODELS, "nano-banana-pro")
    count = int(a.count or s.get("framesPerPrompt") or 4)
    sel = only(a.only)
    todo = [f for f in pack.get("frames") or [] if not sel or int(f["n"]) in sel]

    def one(f):
        n = int(f["n"])
        m_ = CUR_MODEL.get("image", model)
        sent = prompt_rules.apply(pack, f, "photo"); prompt_rules.log_sent(job, "photo", n, sent)
        body = with_email({"prompt": sent, "model": m_, "aspectRatio": f.get("aspect") or "9:16", "count": count})
        if m_ == "nano-banana-3": body["resolution"] = s.get("iresolution") or "2k"   # NB3 (2026-12-10): 1k or 2k
        refs = []
        for l in f.get("attach") or []:
            m = re.fullmatch(r"(?:photo|frame|f)\s*[:#]?\s*(\d+)", str(l).strip(), re.I)
            if m:  # another photo of this job (the anchor): its Flow original id, no re-upload
                refs.append(photo_id(job, st, pack, int(m.group(1))))
            else:
                refs.append(upload(job, st, resolve(job, pack, l)))
        for i, r in enumerate([r for r in refs if r][:10], 1): body[f"reference_{i}"] = r
        log(f"photo {n}: generating x{count} ({len(refs)} refs)")
        r = None
        attempt = 0
        while True:   # Google sometimes refuses the captcha ("unusual activity"): one automatic retry; a quota moves a model down
            attempt += 1
            try:
                r = call_retry("POST", "/images", body)
                if not r.get("media") and r.get("jobId"):
                    r = poll(r["jobId"], image=True)
                break
            except ApiError as e:
                if is_quota(e):
                    nxt = model_down("image", body["model"], IMG_CHAIN, job, st, e)
                    if not nxt: return
                    body["model"] = nxt; body.pop("resolution", None)
                    if nxt == "nano-banana-3": body["resolution"] = s.get("iresolution") or "2k"
                    attempt = 0; continue
                log(f"  photo {n} {'FAILED' if attempt >= 2 or NO_RETRY else 'refused, retrying'}: {str(e)[:200]}")
                if attempt >= 2 or NO_RETRY: return
            except (OSError, ValueError) as e:   # 2026-12-16: a read timeout here used to kill the whole run (all later photos lost)
                log(f"  photo {n} NETWORK ERROR, not retried (Flow may still have made it): {type(e).__name__}: {str(e)[:150]}. Re-run --only {n}.")
                return
        opts = []
        for k, item in enumerate(r.get("media") or [], 1):
            dest = os.path.join(job, "frames", f"F{n:02d}_{k}.png")
            try: opts.append({"file": os.path.relpath(dest, job), "id": save_image(item, dest)})
            except (ApiError, OSError, ValueError) as e: log(f"  option {k}: {e}")
        with LOCK:
            st["photos"][str(n)] = opts; save_state(job, st)
        log(f"  photo {n}: {len(opts)} option(s) in frames/")
        if len(opts) == 1:
            with LOCK: pick(job, st, n, 1)

    # a photo that attaches a photo being re-made in this same run must wait: run those first, the rest in parallel
    def needs(f):
        return {int(m.group(1)) for l in f.get("attach") or []
                for m in [re.fullmatch(r"(?:photo|frame|f)\s*[:#]?\s*(\d+)", str(l).strip(), re.I)] if m}
    mine = {int(f["n"]) for f in todo}
    for f in todo:
        for d in needs(f) & mine:
            sys.exit(f"photo {f['n']} attaches photo {d}, which this run re-makes. Make and pick photo {d} first (--only {d}).")
        for d in needs(f):
            if not (st.get("picks") or {}).get(str(d)) and not os.path.exists(os.path.join(job, "frames", f"F{d:02d}.png")):
                sys.exit(f"photo {f['n']}: attach photo {d} has no picked photo yet. Make and pick it first.")
    with cf.ThreadPoolExecutor(max_workers=max(1, int(a.parallel))) as ex:
        list(ex.map(one, todo))
    miss = [int(f["n"]) for f in todo if not (st["photos"].get(str(f["n"])) or [])]
    if miss: log("PHOTOS_MISSING " + ",".join(map(str, miss)) + " (re-run with --only)")


def pick(job, st, n, k):
    opts = st["photos"].get(str(n)) or []
    if not 1 <= k <= len(opts): sys.exit(f"photo {n} has {len(opts)} option(s)")
    o = opts[k - 1]
    src, dst = os.path.join(job, o["file"]), os.path.join(job, "frames", f"F{n:02d}.png")
    with open(src, "rb") as i, open(dst, "wb") as w: w.write(i.read())
    st["picks"][str(n)] = {"file": os.path.relpath(dst, job), "id": o.get("id")}; save_state(job, st)
    log(f"photo {n}: option {k} picked -> frames/F{n:02d}.png")


PICK_RULES = """PICK GATE (PLAYBOOK, user 2026-12-10): look at the option at FULL SIZE, alone, then write both checks.
  --hands: trace EACH arm from the frame edge to the hand. Say where each arm enters (bottom = his POV, top = he faces the camera),
           which hand it is, what it holds. Watch on his LEFT wrist: POV shot -> watch hand on the left; facing camera -> watch hand on camera-right.
           Reject: arms crossing, a hand with no arm or an arm entering from the far side in a POV shot, a hand through glass, 3+ hands, bent fingers.
  --flow:  compare with the photo before and after it: same food shape (tray-shaped bake stays that shape), same pan/bowl/board, same stage of cooking.
           FOOD LOCK (user 2026-12-20): same shape, size, colour and number of pieces as in every other shot from pan to plate (no round toast between square ones).
           Also: no glitch, seam, hard edge, warped object or second image pasted in.
           FRAME (user 2026-12-14): --flow must also contain "FRAME:" and say how close the shot is.
           Talking shot: the top edge cuts the hair/headscarf and the food or prop fills the lower half (no pot shown small).
           Talking while preparing: framed like a talking shot, hands already mid-step, food large at the lens; for a super zoom, face, food and container in one line below each other.
           Hands-only shot: the container fills the frame edge to edge; no counter beyond a thin sliver, no rim with space around it.
           Too wide = reject and re-roll, before any clip is made from it."""


PICK_VIEW_WAIT = 90   # seconds between the full-size view and the pick


def view_path(job, n, k): return os.path.join(job, "qc", "pickview", f"F{n:02d}_{k}.jpg")


def cmd_view(job, a):
    """VIEW GATE (user 2026-12-10, after thumbnail picks let 3-arm and floating-board photos through):
    writes each option of photo N alone at full height (1080x1920) to qc/pickview/. Open every one before picking."""
    from PIL import Image, ImageFile
    ImageFile.LOAD_TRUNCATED_IMAGES = True   # a few preview PNGs arrive cut short by some bytes; the clip uses the Flow id, not this file
    st = load_state(job); n = int(a.photo); opts = st["photos"].get(str(n)) or []
    os.makedirs(os.path.join(job, "qc", "pickview"), exist_ok=True)
    for k, o in enumerate(opts, 1):
        Image.open(os.path.join(job, o["file"])).convert("RGB").resize((1080, 1920)).save(view_path(job, n, k), quality=90)
        print(view_path(job, n, k))


def cmd_pick(job, a):
    n0, k0 = int(a.photo), int(a.option)
    st0 = load_state(job); opts0 = st0["photos"].get(str(n0)) or []
    vp = view_path(job, n0, k0)
    if not opts0 or not os.path.exists(vp) or os.path.getmtime(vp) < os.path.getmtime(os.path.join(job, opts0[k0 - 1]["file"])):
        raise SystemExit(f"pick refused: no full-size view of photo {n0} option {k0}. Run `view JOB {n0}`, open {vp} alone, then pick.")
    age = time.time() - os.path.getmtime(vp)
    if age < PICK_VIEW_WAIT and not getattr(a, "user_approved", None):   # owner 2026-12-22 "seems like you are not learning": view and pick in one breath = nobody looked
        raise SystemExit(f"pick refused: the full-size view of photo {n0} option {k0} was made {int(age)} s ago. "
                         f"Make the views first (`view JOB {n0}`), open the option alone at full size, then pick at least {PICK_VIEW_WAIT} s later.")
    hands, flow = (a.hands or "").strip(), (a.flow or "").strip()
    if getattr(a, "user_approved", None):   # user 2026-12-11: the user picked/approved this option on the review page; that is the check
        hands = flow = "user approved on the review page (" + a.user_approved.strip() + ")"
    if len(hands) < 25 or len(flow) < 20:
        raise SystemExit("pick refused: written --hands and --flow checks are required.\n" + PICK_RULES)
    if not getattr(a, "user_approved", None) and "frame:" not in flow.lower():
        raise SystemExit("pick refused: --flow needs a FRAME: check (how close the shot is).\n" + PICK_RULES)
    if re.search(r"-american-\d+$", os.path.basename(job.rstrip("/"))) and not getattr(a, "user_approved", None):
        hl = hands.lower()   # owner 2026-12-22: 6 + 5 American picks had the watch or a band on the wrong wrist
        if "watch" not in hl or not re.search(r"camera-right|image-left|not visible|hidden|mitt|sleeve|out of frame", hl):
            raise SystemExit("pick refused: American man: --hands must say where the watch is after a full-size look: on his LEFT wrist = "
                             "camera-right facing the camera, image-left in POV (or hidden: mitt, sleeve, out of frame), and no band on the other wrist.")
        if re.search(r"watch[^;]*(camera-left|image-right)", hl):
            raise SystemExit("pick refused: the watch is on the wrong wrist (it belongs on his LEFT wrist). Pick another option or re-make the photo.")
    st = load_state(job)
    pick(job, st, int(a.photo), int(a.option))
    st = load_state(job)
    st.setdefault("pick_checks", {})[str(int(a.photo))] = {"option": int(a.option), "hands": hands, "flow": flow,
                                                          "at": time.strftime("%Y-%m-%d %H:%M")}
    save_state(job, st)


def poll(jobid, image=False, every=5, limit=1800):
    t0 = time.time()
    while time.time() - t0 < limit:
        r = call_retry("GET", "/jobs/" + urllib.parse.quote(jobid, safe=""))
        stt = r.get("status")
        resp = r.get("response") or {}
        if stt == "completed":
            media = resp.get("media") or []
            if image or all(m.get("videoUrl") for m in media if not m.get("error")): return resp
        if stt == "failed":
            raise ApiError(0, resp.get("failureReasons") or resp.get("error") or r)
        time.sleep(every)
    raise ApiError(0, f"job {jobid} still running after {limit}s")


def photo_id(job, st, pack, n):
    """The picked photo. A photo made in Flow is used by its own Flow id (the original image, never the downloaded
    preview, which is a recompressed 768x1376 JPEG). Only a photo dropped in by hand (frames/Fnn.png) is uploaded."""
    f = os.path.join(job, "frames", f"F{n:02d}.png")
    pk = (st.get("picks") or {}).get(str(n)) or {}
    opt = [o for o in (st.get("photos") or {}).get(str(n)) or [] if o.get("id") and o.get("id") == pk.get("id")]
    if opt and os.path.exists(f) and os.path.exists(os.path.join(job, opt[0]["file"])) and             open(f, "rb").read() == open(os.path.join(job, opt[0]["file"]), "rb").read():
        return on_account(job, n, pk["id"])   # Fnn.png is still the Flow option that was picked
    if (st.get("photos") or {}).get(str(n)):   # user rule 2026-12-10: a Flow photo is NEVER downloaded and re-uploaded
        raise RuntimeError(f"photo {n} was made in Flow but its picked Flow id does not match frames/F{n:02d}.png: re-run `pick JOB {n} OPTION`; never re-upload a Flow photo")
    if os.path.exists(f): return upload(job, st, f)   # only a photo dropped in by hand
    raise FileNotFoundError(f"photo {n} has no pick yet (run: pick JOB {n} OPTION, or save it as frames/F{n:02d}.png)")


def run_clip(job, pack, st, c, model, res, start_frame):
    import pre_render; why = pre_render.before_clip(job, pack, c)   # owner 2026-12-25: fewer re-renders
    if why: raise SystemExit(f"CLIP {c['n']} NOT SENT: {why}")
    n, img = int(c["n"]), int(c["image"])
    sent = prompt_rules.apply(pack, c, "clip"); prompt_rules.log_sent(job, "clip", n, sent)
    body = with_email({"prompt": sent, "model": model, "aspectRatio": "portrait",
                       "duration": int(str(c.get("length", "8")).rstrip("s")), "resolution": res, "count": 1,
                       "async": True})
    pid = photo_id(job, st, pack, img)
    acct = id_email(pid)   # a Flow photo id names its account: the clip must run on that same account
    if acct: body["email"] = acct
    if start_frame:
        # DEFAULT (playbook 6B): image-to-video. The picked photo is the FIRST FRAME and the only image sent.
        # No ingredient images: they let Omni invent new shots, backgrounds and objects.
        body["startImage"] = pid; refs = []
        # 2026-12-29: a change that must be SEEN (dirty lung -> clean) never came from the prompt alone (6 of 6 takes): the clip
        # field "end_image": N sends picked photo N (same shot, changed state) as the LAST frame. Any whole length 4-10 s is allowed then.
        if c.get("end_image"): body["endImage"] = photo_id(job, st, pack, int(c["end_image"]))
    else:  # --ingredients (only when the user asks): photo + attach files as reference ingredients
        refs = [pid] + [upload(job, st, p) for p in (resolve(job, pack, l) for l in c.get("attach") or []) if p]
    for i, m in enumerate([x for x in refs if x][:10], 1): body[f"referenceImage_{i}"] = m
    # No voice by default: Omni picks the voice itself. --voice sends the pack's voice (only when the user asks).
    if USE_VOICE and c.get("voice"): body["referenceAudio_1"] = c["voice"]
    r = call_retry("POST", "/videos", body)
    jid = r.get("jobid") or r.get("jobId")
    st["clips"][str(n)] = {"job": jid, "state": "running", "t": time.time(), "takes": st["clips"].get(str(n), {}).get("takes", {})}; save_state(job, st)   # keep earlier takes ids
    log(f"scene {n}: submitted ({body['duration']}s, photo {img}, {len(refs)} refs{', voice' if USE_VOICE and c.get('voice') else ''}{(', start frame' + (f" + end frame (photo {c['end_image']})" if c.get('end_image') else '')) if start_frame else ', ingredients'})")
    resp = poll(jid) if r.get("status") != "completed" else (r.get("response") or r)
    m = [x for x in resp.get("media") or [] if x.get("videoUrl")]
    if not m: raise ApiError(0, f"no video in response: {resp}")
    dest = os.path.join(job, "clips", f"C{n:02d}.mp4")
    if os.path.exists(dest):  # keep the older take; never overwrite
        k = 2
        while os.path.exists(os.path.join(job, "clips", f"C{n:02d}_r{k}.mp4")): k += 1
        dest = os.path.join(job, "clips", f"C{n:02d}_r{k}.mp4")
    download_media(m[0]["videoUrl"], m[0].get("mediaGenerationId"), dest)
    return n, os.path.relpath(dest, job), m[0].get("mediaGenerationId")


def cmd_clips(job, a):
    global USE_VOICE
    USE_VOICE = bool(a.voice)
    pack, st = load_pack(job), load_state(job)
    s = pack.get("settings") or {}
    model = norm_model(s.get("vmodel"), VMODELS, "omni-flash-1.2")
    res = s.get("resolution") or "720p"
    sel = only(a.only)
    todo = [c for c in pack.get("clips") or [] if not sel or int(c["n"]) in sel]
    def run_retry(c):   # captcha refusal: one automatic retry; daily quota: move one model down (user rule 2026-12-10)
        tried_captcha = False
        while True:
            m_ = CUR_MODEL.get("video", model)
            try: return run_clip(job, pack, st, c, m_, res, not a.ingredients)
            except ApiError as e:
                if is_quota(e):
                    if not model_down("video", m_, VID_CHAIN, job, st, e): raise
                    continue
                if NO_RETRY or tried_captcha or ("captcha" not in str(e).lower() and "UNUSUAL_ACTIVITY" not in str(e)): raise
                tried_captcha = True
                log(f"scene {c['n']}: captcha refused, retrying once"); time.sleep(20)
    with cf.ThreadPoolExecutor(max_workers=max(1, int(a.parallel))) as ex:
        futs = {ex.submit(run_retry, c): int(c["n"]) for c in todo}
        for fu in cf.as_completed(futs):
            n = futs[fu]
            try:
                _, f, mid = fu.result()
                st["clips"][str(n)].update({"state": "done", "file": f, "id": mid}); st["clips"][str(n)].setdefault("takes", {})[f] = mid; log(f"scene {n}: done -> {f}")   # every take keeps its Flow id (r3 lost to r4, 2026-12-10)
            except ApiError as e:
                st["clips"].setdefault(str(n), {})["state"] = "failed"
                note = " (502/504/408: it may still have run; check Flow before re-sending)" if e.code in (502, 504, 408) else ""
                st["clips"][str(n)]["error"] = str(e)[:300]; log(f"scene {n}: FAILED {e}{note}")
            except Exception as e:
                st["clips"].setdefault(str(n), {})["state"] = "failed"; st["clips"][str(n)]["error"] = str(e)[:300]
                log(f"scene {n}: FAILED {e}")
            save_state(job, st)
    cmd_status(job, a)


def take_for(job, pack, st, n):
    """(file, Flow id) of the take the edit uses: the pack's pinned "take" if set, else the latest take."""
    c = st["clips"][str(n)]
    pin = next((x.get("take") for x in pack.get("clips") or [] if int(x["n"]) == n), None)
    if not pin: return c.get("file"), c.get("id")
    if pin == "cta": return None, None   # CTA clip copied from the library: no Flow id in this job
    f = f"clips/C{n:02d}.mp4" if pin == "r1" else f"clips/C{n:02d}_{pin}.mp4"
    return f, (c.get("takes") or {}).get(f)


def run_upscale(job, st, n, res, f, mid):
    c = {"file": f, "id": mid}
    body = {"mediaGenerationId": c["id"], "resolution": res, "async": True}  # no email: the id already names the account
    r = call_retry("POST", "/videos/upscale", body)
    jid = r.get("jobid") or r.get("jobId")
    resp = r if r.get("media") else poll(jid)
    m = [x for x in resp.get("media") or [] if x.get("videoUrl")]
    if not m: raise ApiError(0, f"no upscaled video in response: {resp}")
    base = os.path.splitext(os.path.basename(c["file"]))[0]
    dest = os.path.join(job, "clips_" + res.lower(), base + ".mp4")
    download_media(m[0]["videoUrl"], m[0].get("mediaGenerationId"), dest)
    return os.path.relpath(dest, job), m[0].get("mediaGenerationId")


# ---- spaced-out upscales (user, 2026-12-16: "space out the apis"; owner 2026-12-27: a separate gap for each Flow account) ----
# 2026-12-10: 12 upscales started in the same second (3 jobs x 4) got 403 UNUSUAL_ACTIVITY captchas. The cause was the
# burst, not the parallel count. Every start goes through two gates (file locks shared by all jobs and processes):
#   1. its own ACCOUNT's gate: FLOW_UP_GAP seconds (default 15) between starts on one account;
#   2. the SERVER gate: FLOW_UP_FLOOR seconds (default 4) between any two starts, so accounts never burst together.
# A captcha refusal doubles that account's gap (up to 120 s); each success eases it back. Refusals on 2 accounts within
# 10 min = Google is looking at the server, not one account: the server gate goes back to 15 s for 30 min by itself.
GATE = os.environ.get("FLOW_UP_GATE", "/root/flow_upscale_gate.json")
GAP0 = float(os.environ.get("FLOW_UP_GAP", "15")); FLOOR0 = float(os.environ.get("FLOW_UP_FLOOR", "4"))


def _gate(update, acct=""):
    import fcntl
    path = GATE + ("." + hash_acct(acct) if acct else "")   # no email in a file name
    with open(path + ".lock", "a") as lf:
        fcntl.flock(lf, fcntl.LOCK_EX)
        try: g = json.load(open(path))
        except Exception: g = {}
        g.setdefault("gap", GAP0); g.setdefault("last", 0.0)
        r = update(g)
        json.dump(g, open(path, "w"))
        return r


def upscale_gate_wait(acct=""):
    def wait(g, gap):
        w = g["last"] + gap - time.time()
        if w > 0: time.sleep(w)
        g["last"] = time.time(); return gap
    if acct: _gate(lambda g: wait(g, g["gap"]), acct)
    # an upscale whose account is unknown keeps the old 15 s server-wide gap
    return _gate(lambda g: wait(g, FLOOR0 if acct and time.time() >= g.get("slow_until", 0) else GAP0))


def upscale_gate_result(ok, acct=""):
    def u(g):
        g["gap"] = max(GAP0, g["gap"] * 0.8) if ok else min(120.0, g["gap"] * 2); return g["gap"]
    def refused(g):
        now = time.time(); r = {k: t for k, t in (g.get("refused") or {}).items() if now - t < 600}
        r[hash_acct(acct)] = now; g["refused"] = r
        if len(r) >= 2: g["slow_until"] = now + 1800
    if not ok and acct: _gate(refused)
    return _gate(u, acct)


def hash_acct(acct):
    import hashlib
    return hashlib.md5(acct.lower().encode()).hexdigest()[:8]


def run_upscale_spaced(job, st, n, res, f, mid):
    acct = id_email(mid)
    for i in range(3):
        upscale_gate_wait(acct)
        try:
            r = run_upscale(job, st, n, res, f, mid); upscale_gate_result(True, acct); return r
        except ApiError as e:
            if "UNUSUAL_ACTIVITY" not in str(e) and "captcha" not in str(e).lower() and e.code != 403: raise
            gap = upscale_gate_result(False, acct); _gate_log(job, "refused")   # also for the download lanes (NO_RETRY), which used to skip this
            if NO_RETRY or i == 2: raise
            log(f"scene {n}: captcha refused, gap now {gap:.0f}s, retrying")


def _gate_log(job, what):
    with open(os.path.join(job, "logs_upscale_gate.txt"), "a") as f: f.write(f"{time.strftime('%H:%M:%S')} {what}\n")


def cmd_upscale(job, a):
    """Upscale every finished clip (its pinned take, else its latest) to 1080p (or 4K on Ultra) into clips_1080p/."""
    pack, st = load_pack(job), load_state(job); sel = only(a.only); res = a.res
    todo = {}
    for k, c in st["clips"].items():
        if c.get("state") != "done" or (sel and int(k) not in sel): continue
        f, mid = take_for(job, pack, st, int(k))
        if not f or not mid: log(f"scene {k}: no Flow id for its take, skipped (the edit resizes it)"); continue
        up = (c.get("up") or {}).get(res) or {}
        done_f = os.path.join(job, "clips_" + res.lower(), os.path.basename(f))
        if not a.force and up.get("src") == f and os.path.exists(done_f): continue   # already upscaled
        todo[k] = (f, mid)
    log(f"upscaling {len(todo)} clip(s) to {res}")
    with cf.ThreadPoolExecutor(max_workers=max(1, int(a.parallel))) as ex:
        futs = {ex.submit(run_upscale_spaced, job, st, int(k), res, *todo[k]): k for k in todo}
        for fu in cf.as_completed(futs):
            k = futs[fu]
            try:
                f, mid = fu.result()
                st["clips"][k].setdefault("up", {})[res] = {"file": f, "id": mid, "src": todo[k][0]}; log(f"scene {k}: {res} -> {f}")
            except Exception as e:
                log(f"scene {k}: upscale FAILED {e}")
            save_state(job, st)


def cmd_status(job, a):
    st = load_state(job)
    log(f"uploads {len(st['uploads'])}, photos {len(st['photos'])} (picked {len(st['picks'])}), clips:")
    for k in sorted(st["clips"], key=int):
        c = st["clips"][k]; log(f"  scene {k}: {c.get('state')} {c.get('file', '')} {c.get('error', '')}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for name in ("check", "photos", "clips", "status", "pick", "upscale", "view"):
        p = sp.add_parser(name); p.add_argument("job")
        if name == "photos": p.add_argument("--only"); p.add_argument("--count"); p.add_argument("--parallel", default=4)
        if name == "clips":
            p.add_argument("--only"); p.add_argument("--parallel", default=4)
            p.add_argument("--ingredients", action="store_true", help="send the photo as an ingredient instead of the first frame (only when the user asks)")
            p.add_argument("--voice", action="store_true", help="attach the pack's voice (only when the user asks; default: Omni picks)")
        if name == "pick": p.add_argument("photo"); p.add_argument("option"); p.add_argument("--hands"); p.add_argument("--flow")
        if name == "view": p.add_argument("photo")
        if name == "pick": p.add_argument("--user-approved", dest="user_approved", help="review round in which the user picked/approved this option")
        if name == "upscale":
            p.add_argument("--res", default="1080p", choices=["720p", "1080p", "4K"]); p.add_argument("--only")
            p.add_argument("--parallel", default=4); p.add_argument("--force", action="store_true")
    a = ap.parse_args()
    job = os.path.abspath(a.job)
    return {"check": cmd_check, "photos": cmd_photos, "pick": cmd_pick, "view": cmd_view, "clips": cmd_clips, "status": cmd_status, "upscale": cmd_upscale}[a.cmd](job, a)


if __name__ == "__main__":
    sys.exit(main() or 0)

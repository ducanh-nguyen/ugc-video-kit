#!/opt/ugc-venv/bin/python
"""Topaz step (owner 2026-12-28): approved finals go through Topaz on the owner's Shadow PC and come back by themselves.

  topaz.py add JOB [JOB...]    after the owner's OK: put approved videos in the Topaz queue, in posting order
  topaz.py status              the queue, and when the Shadow PC was last seen
  topaz.py wait                run as a BACKGROUND task: ends with TOPAZ_READY, TOPAZ_FAILED or TOPAZ_OFFLINE
  topaz.py skip JOB [JOB...]   take videos out of the queue; they post from the normal final
  topaz.py retry JOB [JOB...]  try failed videos again
  topaz.py trial FILE NAME "FILTER"   compare settings on a short clip: goes first, comes back as /root/topaz/trial/NAME.mp4
  topaz.py gate                only for the Shadow PC's SSH key (forced command), never by hand

The Shadow PC runs tools/topaz_worker.ps1. It connects OUT to this server, so it needs no open port. Its key can run
only `gate`: ask for the next video, fetch it, send the result back.
Result: <job>/final/<slug>_topaz_1080p60.mp4 (1080x1920, 60 fps, 6500 kbps 2-pass, sound copied from the approved final).
social_post.py sends that file, and refuses to post a video that is still in the queue. The approved final is never changed.
"""
import contextlib, fcntl, glob, hashlib, json, os, re, shutil, subprocess, sys, time

KIT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
HOME = os.environ.get("TOPAZ_HOME", "/root/topaz")
QUEUE, SEEN, LOG = f"{HOME}/queue.json", f"{HOME}/seen", f"{HOME}/worker.log"
STALE, OFFLINE, MAXPUT = 600, 900, 4 * 10**9      # s without a sign of life: job goes back / PC counts as off; bytes per upload
OPEN = ("waiting", "working", "encoding")
# The owner's Topaz guide, as recorded in the 2026-12-20 test export: Chronos Fast v3 60 fps replacing duplicate frames,
# Proteus v4 relative to auto with every slider at 0, recover original detail 20
FI = "tvai_fi=model=chf-3:slowmo=1:rdt=0.01:fps=60:device=0:vram=1:instances=1"
UP = ("tvai_up=model=prob-4:scale=1:preblur=0:noise=0:details=0:halo=0:blur=0:compression=0:estimate=8:blend=0.2"
      ":device=0:vram=1:instances=1")


@contextlib.contextmanager
def queue():
    """The queue, locked; saved when the block ends without an error."""
    os.makedirs(HOME, mode=0o700, exist_ok=True)
    with open(f"{HOME}/.lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try: q = json.load(open(QUEUE))
        except FileNotFoundError: q = []
        yield q
        with open(QUEUE + ".tmp", "w") as f: json.dump(q, f, indent=1)
        os.replace(QUEUE + ".tmp", QUEUE)


def peek():
    try: return json.load(open(QUEUE))
    except FileNotFoundError: return []


def slug(job): return os.path.basename(job.rstrip("/")).split(" - ", 1)[-1]
def result(job): return f"{job}/final/{slug(job)}_topaz_1080p60.mp4"


def sha(f):
    h = hashlib.sha256()
    with open(f, "rb") as s:
        for b in iter(lambda: s.read(1 << 20), b""): h.update(b)
    return h.hexdigest()


def find_job(name):
    if os.path.isdir(name): return os.path.abspath(name)
    hits = [d for d in glob.glob(f"{KIT}/jobs/*") if os.path.isdir(d) and name in (os.path.basename(d), slug(d))]
    if len(hits) != 1: sys.exit(f"{name}: " + ("no such job" if not hits else "several jobs match, use the full folder name"))
    return hits[0]


def final(job):
    fs = glob.glob(glob.escape(job) + "/final/*_1080p60_captions.mp4")
    if len(fs) != 1: sys.exit(f"{slug(job)}: {len(fs)} finals (*_1080p60_captions.mp4), exactly 1 is needed")
    return fs[0]


def probe(f):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height,avg_frame_rate,color_space,color_transfer,color_primaries,color_range:format=duration", "-of", "json", f]))
    s = j["streams"][0]; a, b = map(int, s["avg_frame_rate"].split("/"))
    return dict(s, fps=a / b if b else 0, sec=float(j["format"]["duration"]))


def for_post(job, src):
    """social_post.py asks: which file goes out? None = never sent to Topaz. Stops when Topaz is not finished or is out of date."""
    e = next((x for x in peek() if x["job"] == os.path.realpath(job)), None)
    if not e or e["state"] == "skipped": return None
    if e["state"] != "done":
        sys.exit(f"{slug(job)}: Topaz is not finished ({e['state']}). See topaz.py status, or topaz.py skip {slug(job)} to post the normal final.")
    if sha(src) != e["sha"]: sys.exit(f"{slug(job)}: the final changed after Topaz. Run topaz.py add {slug(job)} again.")
    if not os.path.exists(result(job)): sys.exit(f"{slug(job)}: the Topaz file is missing. Run topaz.py add {slug(job)} again.")
    return result(job)


def add(names):
    for job in [os.path.realpath(find_job(n)) for n in names]:
        src = final(job); h = sha(src)
        with queue() as q:
            old = next((x for x in q if x["job"] == job), None)
            if old and old["sha"] == h and (old["state"] in OPEN or old["state"] == "done" and os.path.exists(result(job))):
                print(f"{slug(job)}: already {old['state']}"); continue
            if old: q.remove(old)
            q.append(dict(id=h[:16], job=job, src=src, sha=h, state="waiting", tries=0, added=time.time(), beat=0))
        print(f"TOPAZ_ADDED {slug(job)}")


def trial(src, name, flt):
    if not re.fullmatch(r"[\w-]+", name) or '"' in flt: sys.exit("NAME: letters, digits, - and _ only; FILTER without quotes")
    os.makedirs(f"{HOME}/trial", exist_ok=True); job = f"{HOME}/trial/{name}"
    with queue() as q:
        q[:] = [e for e in q if e["job"] != job]; k = sum(1 for e in q if e.get("trial"))
        q.insert(k, dict(id=hashlib.sha256(job.encode()).hexdigest()[:16], job=job, src=os.path.realpath(src), sha="", trial=True,
                         filter=flt, state="waiting", tries=0, added=time.time(), beat=0))
    print(f"TRIAL_ADDED {name}")


def change(names, frm, to):
    jobs = [os.path.realpath(find_job(n)) for n in names]
    with queue() as q:
        for job in jobs:
            e = next((x for x in q if x["job"] == job), None)
            if not e or e["state"] not in frm: print(f"{slug(job)}: not changed ({e['state'] if e else 'not in the queue'})"); continue
            e.update(state=to, tries=0); print(f"{slug(job)}: {to}")


def seen_ago():
    try: return time.time() - os.path.getmtime(SEEN)
    except FileNotFoundError: return None


def status():
    a = seen_ago()
    print("Shadow PC: " + ("never connected" if a is None else f"last seen {a / 60:.0f} min ago" + (" (OFF or worker not running)" if a > OFFLINE else "")))
    for e in peek():
        if e["state"] in OPEN + ("failed",) or time.time() - e.get("ended", 0) < 86400:
            t = f"  {(e['ended'] - e['began']) / 60:.0f} min" if e.get("ended") and e.get("began") else ""
            print(f"  {e['state']:9} {slug(e['job'])}{t}" + (f"  {e['why']}" if e["state"] == "failed" else ""))


def wait():
    t0 = time.time()
    while True:
        kick(); q = peek(); left = [slug(e["job"]) for e in q if e["state"] in OPEN]; bad = [slug(e["job"]) for e in q if e["state"] == "failed"]
        if not left:
            print("TOPAZ_FAILED " + " ".join(bad) if bad else "TOPAZ_READY"); status(); return
        a = seen_ago()
        if any(e["state"] != "encoding" for e in q if e["state"] in OPEN) and min(time.time() - t0, a if a is not None else 9e9) > OFFLINE:
            print(f"TOPAZ_OFFLINE: {len(left)} video(s) wait, the Shadow PC is not connected. Ask the owner to start it."); status(); return
        time.sleep(30)


# ---- the last encode, on this server ----
def kick():
    """Start the encoder when something waits for it (it ends at once when another one is running)."""
    if any(e["state"] == "encoding" for e in peek()):
        subprocess.Popen([sys.executable, os.path.realpath(__file__), "encode"], stdin=subprocess.DEVNULL,
                         stdout=open(f"{HOME}/encode.log", "a"), stderr=subprocess.STDOUT, start_new_session=True)


def same_picture(a, b):
    """Similarity of the two videos at 5 fps in small size. Catches black frames, a colour shift, a watermark, the wrong video."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a, "-i", b, "-lavfi",
        "[0:v]fps=5,scale=270:480,setsar=1,format=yuv420p[x];[1:v]fps=5,scale=270:480,setsar=1,format=yuv420p[y];[x][y]ssim", "-an", "-f", "null", "-"],
        capture_output=True, text=True)
    m = re.search(r"All:([0-9.]+)", r.stderr)
    return float(m[1]) if m else 0.0


def encode_one(e):
    if e.get("trial"): os.replace(f"{HOME}/in/{e['id']}.mp4", e["job"] + ".mp4"); return   # compared by eye, untouched
    raw, src, out = f"{HOME}/in/{e['id']}.mp4", e["src"], result(e["job"])
    if not os.path.exists(src) or sha(src) != e["sha"]: return "the final changed while Topaz was running: add it again"
    a, b = probe(src), probe(raw)
    if (b["width"], b["height"]) != (1080, 1920) or abs(b["fps"] - 60) > .1 or abs(a["sec"] - b["sec"]) > .25:
        return f"Topaz file is {b['width']}x{b['height']} {b['fps']:.1f} fps {b['sec']:.1f} s, the final is {a['sec']:.1f} s"
    s = same_picture(src, raw)
    if s < .9: return f"the Topaz picture does not match the final (similarity {s:.2f}, 0.90 needed)"
    tags = [x for k, o in (("color_space", "-colorspace"), ("color_transfer", "-color_trc"), ("color_primaries", "-color_primaries"),
                           ("color_range", "-color_range")) if a.get(k) not in (None, "unknown") for x in (o, a[k])]
    tmp, plog = f"{HOME}/in/{e['id']}_out.mp4", f"{HOME}/in/{e['id']}_2p"
    base = ["nice", "-n", "10", "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-nostdin", "-i", raw, "-i", src]
    v = ["-map", "0:v:0", "-c:v", "libx264", "-preset", "medium", "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p", "-r", "60",
         "-b:v", "6500k", "-maxrate", "8000k", "-bufsize", "16000k", "-passlogfile", plog] + tags
    for args in (["-pass", "1", "-an", "-f", "null", "/dev/null"],
                 ["-pass", "2", "-map", "1:a:0", "-c:a", "copy", "-map_metadata", "-1", "-movflags", "+faststart", tmp]):
        r = subprocess.run(base + v + args, capture_output=True, text=True)
        if r.returncode: return "encode failed: " + r.stderr.strip()[-200:]
    if abs(probe(tmp)["sec"] - a["sec"]) > .25: return "the encoded file has the wrong length"
    shutil.move(tmp, out + ".part"); os.replace(out + ".part", out)
    for f in glob.glob(f"{HOME}/in/{e['id']}*"): os.remove(f)


def encode():
    with open(f"{HOME}/.encode", "w") as lk:
        try: fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError: return
        while e := next((x for x in peek() if x["state"] == "encoding"), None):
            try: why = encode_one(e)
            except Exception as x: why = f"{type(x).__name__}: {x}"[:200]
            with queue() as q:
                c = next((x for x in q if x["id"] == e["id"] and x["state"] == "encoding"), None)
                if c: c.update(state="failed" if why else "done", why=why, ended=time.time())
            print(time.strftime("%m-%d %H:%M"), slug(e["job"]), why or "done", flush=True)


# ---- what the Shadow PC may ask for ----
def claim():
    now = time.time()
    with queue() as q:
        for e in q:   # the PC was switched off half way: the video goes back in the line
            if e["state"] == "working" and now - e["beat"] > STALE: e["state"] = "waiting"
        e = next((x for x in q if x["state"] == "waiting"), None)
        if not e: return {}
        e.update(state="working", beat=now, began=now)
        return dict(id=e["id"], name=slug(e["job"]), size=os.path.getsize(e["src"]), filter=e.get("filter") or f"{FI},{UP}")


def gate(words):
    if not re.fullmatch(r"(next|log|(get|put|beat|fail) [0-9a-f]{16})", " ".join(words)): sys.exit("not allowed")
    os.makedirs(f"{HOME}/in", mode=0o700, exist_ok=True); open(SEEN, "w").close()
    cmd, i = words[0], (words[1:] or [None])[0]
    if cmd == "next": kick(); print(json.dumps(claim())); return
    if cmd == "log":
        with open(LOG, "ab") as f: f.write(f"\n== {time.strftime('%m-%d %H:%M')}\n".encode() + sys.stdin.buffer.read(200_000))
        print("OK"); return
    e = next((x for x in peek() if x["id"] == i and x["state"] == "working"), None)
    if not e: sys.exit("that video is not being worked on")
    if cmd == "get":
        with open(e["src"], "rb") as f: shutil.copyfileobj(f, sys.stdout.buffer, 1 << 20)
        return
    if cmd == "put":
        n, part = 0, f"{HOME}/in/{i}.part"
        with open(part, "wb") as f:
            while b := sys.stdin.buffer.read(1 << 20):
                n += len(b); f.write(b)
                if n > MAXPUT: sys.exit("too large")
        try: probe(part)
        except Exception: sys.exit("the upload is not a complete video")
        os.replace(part, f"{HOME}/in/{i}.mp4")
    why = sys.stdin.buffer.read(4000).decode("utf-8", "replace").strip() if cmd == "fail" else ""
    with queue() as q:
        c = next((x for x in q if x["id"] == i and x["state"] == "working"), None)
        if not c: sys.exit("that video is not being worked on")
        c["beat"] = time.time()
        if cmd == "put": c["state"] = "encoding"
        if cmd == "fail":
            c["tries"] += 1; c.update(why=why[-300:], state="failed" if c["tries"] >= 2 else "waiting", ended=time.time())
    if cmd == "put": kick()
    print("OK")


if __name__ == "__main__":
    c, rest = (sys.argv[1:2] or [""])[0], sys.argv[2:]
    if c == "gate": gate(rest or os.environ.get("SSH_ORIGINAL_COMMAND", "").split())
    elif c == "add" and rest: add(rest)
    elif c == "trial" and len(rest) == 3: trial(*rest)
    elif c == "skip" and rest: change(rest, OPEN + ("failed", "done"), "skipped")
    elif c == "retry" and rest: change(rest, ("failed",), "waiting")
    elif c in ("status", "wait", "encode"): {"status": status, "wait": wait, "encode": encode}[c]()
    else: sys.exit(__doc__)

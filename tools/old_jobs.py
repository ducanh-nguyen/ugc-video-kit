#!/usr/bin/env python3
"""old_jobs.py [--days 3] [--out FILE] : LIST of old jobs whose working files could be cleared (owner 2026-12-27). It only lists; it NEVER deletes.
Clearing itself needs the owner's yes, batch by batch.
  READY    posted (every platform live) and the last post is DAYS+ days old
  ASK      older than DAYS, but not posted, cancelled, failed somewhere, or without a post record
  KEEP     a file in another job links into it
Size = working files only (clips, takes, 1080p clips, photos, edit, qc). The finished video, input/, flow_api.json and post records are not counted: they stay."""
import argparse, glob, json, os, re, shutil, time
a = argparse.ArgumentParser(); a.add_argument("--days", type=int, default=3); a.add_argument("--out"); a = a.parse_args()
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); WORK = ("clips", "takes", "clips_1080p", "frames", "edit", "qc"); now = time.time()
def size(d): return sum(os.lstat(os.path.join(r, f)).st_blocks * 512 for r, _, fs in os.walk(d) for f in fs)
linked = {}
for r, ds, fs in os.walk(f"{KIT}/jobs"):
    for x in ds + fs:
        p = os.path.join(r, x)
        if not os.path.islink(p): continue
        m = re.search(r"/jobs/([^/]+)/", os.path.realpath(p) + "/"); me = os.path.relpath(p, f"{KIT}/jobs").split("/")[0]
        if m and m[1] != me: linked.setdefault(m[1], me)
rows = []
for j in sorted(glob.glob(f"{KIT}/jobs/*/")):
    n = os.path.basename(j[:-1]); m = re.match(r"\d{4}-\d\d-\d\d", n)
    if not m or now - time.mktime(time.strptime(m[0], "%Y-%m-%d")) < a.days * 86400: continue
    led = f"{j}final/posted.json"; states = None
    last = ""
    try:
        led_d = json.load(open(led)); states = {str(v.get("state")) for v in led_d.values()}
        last = max([str(v.get("at") or v.get("sent") or "")[:10] for v in led_d.values()], default="")   # the real post day: the guard rewrites the file later
    except (OSError, ValueError, AttributeError): pass
    if n in linked: s, why = "KEEP", f"used by {linked[n]}"
    elif states == {"live"}: s, why = ("READY", "posted") if last and last <= time.strftime("%Y-%m-%d", time.localtime(now - a.days * 86400)) else ("ASK", f"posted {last or 'on an unknown day'}")
    else: s, why = "ASK", "no post record" if not states else "/".join(sorted(states))
    rows.append((s, m[0], n, sum(size(j + w) for w in WORK), why))
free = shutil.disk_usage(KIT).free / 1e9; o = [f"Old jobs on this server, {time.strftime('%F %H:%M')} ({free:.0f} GB free). A list only: nothing was deleted."]
for s in ("READY", "ASK", "KEEP"):
    R = [r for r in rows if r[0] == s]; o.append(f"\n{s}: {len(R)} jobs, {sum(r[3] for r in R) / 1e9:.1f} GB")
    for d in sorted({r[1] for r in R}): D = [r for r in R if r[1] == d]; o.append(f"  {d}: {len(D)} jobs, {sum(r[3] for r in D) / 1e9:.1f} GB")
    o += [f"    {r[3] / 1e9:5.2f} GB  {r[2]}  ({r[4]})" for r in R]
t = "\n".join(o); print(t)
if a.out: open(a.out, "w").write(t + "\n")

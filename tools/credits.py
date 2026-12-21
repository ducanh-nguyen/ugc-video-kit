#!/usr/bin/env python3
"""credits.py [--low 2000] [--loop MIN] : Google Flow credits left on every connected account (read-only, user 2026-12-22).
Prints one line per account, LOW in front when at or under the limit; exit code 3 when any account is low.
--loop MIN = check every MIN minutes and end (code 3) as soon as an account NEWLY drops to the limit: run it in the background during a batch.
The email is printed for the owner's alert only: never write it into the repo."""
import argparse, json, os, sys, time, urllib.parse, urllib.request
a = argparse.ArgumentParser(); a.add_argument("--low", type=int, default=2000); a.add_argument("--loop", type=float, default=0); a = a.parse_args()
API = "https://api.useapi.net/v1/google-flow/accounts"; T = os.environ["USEAPI_TOKEN"]
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(API + u, headers={"Authorization": "Bearer " + T, "User-Agent": "kit"}), timeout=30))
def check():
    low, bad = set(), False
    for e in get(""):
        try: c = get("/" + urllib.parse.quote(e))["credits"]["credits"]
        except Exception as x: print("UNREADABLE", e, type(x).__name__, flush=True); bad = True; continue
        if c <= a.low: low.add(e)
        print("LOW " if c <= a.low else "ok  ", f"{c:>6}", e, flush=True)
    return low, bad
low, bad = check()
while a.loop:
    time.sleep(a.loop * 60)
    try: new, _ = check()
    except Exception as x: print("CHECK_FAILED", type(x).__name__, flush=True); continue
    if new - low: print("NEW_LOW", *sorted(new - low), flush=True); sys.exit(3)
    low = new
sys.exit(3 if low else 1 if bad else 0)

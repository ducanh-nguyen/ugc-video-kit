#!/usr/bin/env python3
"""move2k.py JOB PHOTO[,PHOTO..] --to EMAIL : take a picked Flow photo from its own account as Google's 2K file and upload that
exact file to another Flow account (user, 2026-12-20). Result: frames/2k/Fnn.jpg and flow_moved.json [EMAIL][n] = {id, src}.
One at a time, stops at the first refusal (exit 3)."""
import argparse, base64, io, os, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flow_api as f
from PIL import Image
a = argparse.ArgumentParser(); a.add_argument("job"); a.add_argument("photos"); a.add_argument("--to", required=True); a.add_argument("--gap", type=int, default=30); a = a.parse_args()
job, to = os.path.abspath(a.job), a.to.strip().lower(); os.makedirs(os.path.join(job, "frames", "2k"), exist_ok=True)
for i, n in enumerate(int(x) for x in a.photos.split(",")):
    st = f.load_state(job); src = ((st.get("picks") or {}).get(str(n)) or {}).get("id")
    if not src: print(f"photo {n}: MISSING pick"); continue
    old = (f.load_moved(job).get(to) or {}).get(str(n))
    if old and old.get("src") == src: print(f"photo {n}: already moved"); continue
    dest = os.path.join(job, "frames", "2k", f"F{n:02d}_{src[-8:]}.jpg")
    if not os.path.exists(dest):
        if i: time.sleep(a.gap)
        try: r = f.call("POST", "/images/upscale", {"mediaGenerationId": src, "resolution": "2k"})
        except f.ApiError as e:
            print(f"photo {n}: 2K FAILED {str(e)[:260]}"); sys.exit(3 if any(w in str(e) for w in ("captcha", "UNUSUAL", "403")) else 4)
        raw = base64.b64decode(r["encodedImage"]); im = Image.open(io.BytesIO(raw)); im.load()
        if min(im.size) < 1400: print(f"photo {n}: 2K FAILED, only {im.size}"); sys.exit(4)
        with open(dest + ".tmp", "wb") as h: h.write(raw)
        os.replace(dest + ".tmp", dest)
    raw = open(dest, "rb").read(); size = Image.open(dest).size
    r = f.call_retry("POST", "/assets/" + urllib.parse.quote(to, safe=""), raw, ctype="image/jpeg")
    mid = r.get("mediaGenerationId"); mid = mid.get("mediaGenerationId") if isinstance(mid, dict) else mid
    if not mid or f.id_email(mid).lower() != to: print(f"photo {n}: upload FAILED {str(r)[:200]}"); sys.exit(4)
    mv = f.load_moved(job); mv.setdefault(to, {})[str(n)] = {"id": mid, "src": src, "file": os.path.relpath(dest, job)}; f.save_moved(job, mv)
    print(f"photo {n}: moved {size[0]}x{size[1]} {len(raw)//1024} KB", flush=True)

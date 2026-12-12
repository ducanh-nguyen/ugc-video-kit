#!/opt/ugc-venv/bin/python
"""Send finished videos into the Multilogin cloud-phone Library (shared across phones).

  ml_library.py check                    test the token, list what is in the Library
  ml_library.py upload FILE [FILE...]    upload files (skips names already in the Library)
  ml_library.py finals [DATE]            upload every passed final of a batch, e.g. 2026-12-10

The token comes only from /root/.multilogin.env (MULTILOGIN_TOKEN=...); the user writes it there.
Limits (Multilogin): .mp4/.webm, <=100 MB, name <60 chars, no quotes; Library keeps files 30 days.
This tool only uploads. Posting stays with the user.
"""
import sys, os, glob, json, re, subprocess, requests
API = "https://api.multilogin.com"
ENV = "/root/.multilogin.env"
KIT = "/root/ugc-video-kit"

def token():
    try:
        for line in open(ENV):
            if line.strip().startswith("MULTILOGIN_TOKEN="):
                t = line.split("=", 1)[1].strip().strip('"\'')
                if t: return t
    except FileNotFoundError: pass
    sys.exit(f"No token yet: put MULTILOGIN_TOKEN=... in {ENV} (the user does this).")

def H(): return {"Authorization": "Bearer " + token(), "Accept": "application/json"}

def ok(r, what):
    try: j = r.json()
    except Exception: sys.exit(f"{what}: HTTP {r.status_code}, not JSON: {r.text[:200]}")
    st = j.get("status", {})
    if r.status_code != 200 or st.get("error_code"):
        sys.exit(f"{what} failed: HTTP {r.status_code} {st.get('error_code','')} {st.get('message','')}")
    return j.get("data") or {}

def library():
    names, page = {}, 1
    while True:
        d = ok(requests.post(API + "/mobile_profiles/files/list", headers=H(),
                             json={"page": page, "page_size": 100, "file_name": "", "file_type": [1, 2]}, timeout=60), "list")
        for it in d.get("list") or []: names[it.get("file_name")] = it
        if page * 100 >= int(d.get("total") or 0): return names
        page += 1

def lib_name(path):
    n = os.path.basename(path).replace("_1080p60_captions", "").replace("_ml.mp4", ".mp4")
    n = re.sub(r"[\"'\s]+", "-", n)
    stem, ext = os.path.splitext(n)
    return stem[:59 - len(ext)] + ext

def fit(p, limit_mb=95):
    """Multilogin caps files at 100 MB: re-encode anything bigger to ~92 MB, still 1080p60 (cached as *_ml.mp4)."""
    if os.path.getsize(p) / 1e6 <= limit_mb: return p
    out = os.path.splitext(p)[0] + "_ml.mp4"
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(p): return out
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", p]).decode().strip())
    vk = int(92e6 * 8 / dur / 1000) - 192          # kbit/s for video, 192k audio
    print(f"shrinking {os.path.basename(p)} ({os.path.getsize(p)/1e6:.0f} MB) to ~92 MB at {vk} kbit/s ...", flush=True)
    log = "/tmp/ml_pass"
    base = ["ffmpeg", "-v", "error", "-y", "-i", p, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{vk}k",
            "-pix_fmt", "yuv420p", "-passlogfile", log]
    subprocess.check_call(base + ["-pass", "1", "-an", "-f", "mp4", "/dev/null"])
    subprocess.check_call(base + ["-pass", "2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    return out

PHONES = f"{KIT}/assets/cast/ml_phones.json"
def phones():
    return json.load(open(PHONES))          # {"korean-chef": {"phone": "Korean Chef", "id": "..."}, ...}

def phone_for(path, ph=None):
    n = os.path.basename(path)
    for key, v in (ph or phones()).items():
        if key in n: return v["phone"]
    return None

def upload(paths):
    have = library(); done = 0
    for p in paths:
        name = lib_name(p)
        if not p.lower().endswith((".mp4", ".webm")): print("skip (not mp4/webm):", p); continue
        if name in have: print("already in Library:", name); continue
        p = fit(p)
        mb = os.path.getsize(p) / 1e6
        with open(p, "rb") as f:
            d = ok(requests.post(API + "/mobile_profiles/files/upload", headers=H(),
                                 files={"file": (name, f, "video/mp4")}, timeout=600), "upload " + name)
        print(f"uploaded {name} ({mb:.0f} MB) id={d.get('material_id')}"); done += 1
    print(f"{done} uploaded")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("check", "upload", "finals"): sys.exit(__doc__)
    if a[0] == "check":
        lib = library(); print(f"token OK, {len(lib)} files in Library")
        for n, it in sorted(lib.items()): print(f"  {n}  {int(it.get('file_size') or 0)/1e6:.0f} MB")
    elif a[0] == "upload": upload(a[1:])
    else:
        date = a[1] if len(a) > 1 else ""
        # only characters that have a phone (assets/cast/ml_phones.json); e.g. Seifu has none, so his videos stay out
        ph = phones()
        fs = [p for p in sorted(glob.glob(f"{KIT}/jobs/{date}*/final/*_1080p60_captions.mp4")) if phone_for(p, ph)]
        print(f"{len(fs)} finals belong to a phone:", ", ".join(sorted({phone_for(p, ph) for p in fs})))
        upload(fs)

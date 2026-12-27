#!/opt/ugc-venv/bin/python
"""Open the Multilogin cloud phones and tap on them, side by side (sharing a live Instagram reel to the Facebook Page).

  ml_phone.py list                              every phone, on or off
  ml_phone.py fb CHARACTER [CHARACTER...]       newest videos on that character's Facebook Page (time, length, link). Opens no phone
  ml_phone.py on "Greek Grandma" [NAME...]      start them together, connect, and arm the switch-off timer (--min 20)
  ml_phone.py open NAME URL                     open an Instagram link in the app
  ml_phone.py look [NAME...]                    screenshot + the texts on screen with their x y (default: every phone that is on)
  ml_phone.py tap X Y [NAME...]                 same tap on each phone, wait, then look
  ml_phone.py back [NAME...]                    Android back, then look
  ml_phone.py off [NAME...]                     switch off (default: all this tool started) and check they are off

Names are the phone names in Multilogin; times are Vietnam time. Pictures: /root/review/phones/.
A phone that was already on belongs to the user: `on` refuses it and `off`/the timer never touch it.
Token only from /root/.multilogin.env. Never types a PIN: a locked phone is reported to the user.
"""
import base64, datetime as dt, html, json, os, re, signal, subprocess, sys, time, urllib.parse
from concurrent.futures import ThreadPoolExecutor
import requests
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from ml_library import API, H, ok

STATE, OUT, OFF = "/root/.ml_phones.json", "/root/review/phones", 2      # list status: 2 = off
IG = "com.instagram.android"


def post(path, ids, **kw): return ok(requests.post(f"{API}/mobile_profiles/phone/{path}", headers=H(), json={"ids": ids, **kw}, timeout=60), path)
def phones(): return {p["serial_name"]: p for p in ok(requests.get(f"{API}/mobile_profiles/phone/list", headers=H(), params={"page": 1, "page_size": 100}, timeout=60), "phone list").get("items") or []}


def state():
    try: return json.load(open(STATE))
    except (FileNotFoundError, ValueError): return {}


def save(s):
    with os.fdopen(os.open(STATE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f: json.dump(s, f)


def adb(serial, *a, t=25, raw=False):
    try: r = subprocess.run(["adb", "-s", serial, *a], capture_output=True, timeout=t)
    except subprocess.TimeoutExpired: return b"" if raw else ""
    return r.stdout if raw else (r.stdout + r.stderr).decode(errors="ignore")


def connect(x):
    s = f"{x['ip']}:{x['port']}"
    for _ in range(3):
        subprocess.run(["adb", "connect", s], capture_output=True, timeout=20)
        if "success" in adb(s, "shell", "glogin", x["pwd"]): return s
        time.sleep(3)


def on(names, minutes):
    have = phones()
    for n in names:
        if n not in have: sys.exit(f"no phone called {n}; see: list")
        if have[n]["status"] != OFF: sys.exit(f"{n} is already on, someone may be using it. Nothing started.")
    ids = {have[n]["id"]: n for n in names}; s = state()
    s.update({n: {"id": i} for i, n in ids.items()}); save(s)            # written first, so `off` always knows them
    g = subprocess.Popen([sys.executable, os.path.realpath(__file__), "guard", str(minutes), *names], start_new_session=True,
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for n in names: s[n]["guard"] = g.pid
    save(s); post("start", list(ids)); t0 = time.time(); info = {}
    while time.time() - t0 < 85 and len(info) < len(ids):
        post("adb/set", list(ids), enabled=True)
        info = {x["id"]: x for x in post("adb/info", list(ids)).get("items") or [] if x.get("ip") and x.get("port") and x.get("pwd")}
        time.sleep(3)
    for i, n in ids.items():
        ser = connect(info[i]) if i in info else None
        if not ser and i in info:                                        # seen 2026-12-27: "connection refused" until adb is switched off and on
            post("adb/set", [i], enabled=False); time.sleep(4); post("adb/set", [i], enabled=True); time.sleep(8)
            x = (post("adb/info", [i]).get("items") or [{}])[0]; ser = connect(x) if x.get("ip") else None
        if not ser: print(f"{n}: NOT CONNECTED, switch it off"); continue
        s[n]["serial"] = ser; save(s)
        adb(ser, "shell", "input keyevent KEYCODE_WAKEUP; wm dismiss-keyguard"); time.sleep(2)
        locked = "showing=true" in adb(ser, "shell", "dumpsys window policy | grep -i showing=")
        print(f"{n}: on" + (", LOCKED with a PIN: ask the user, never guess" if locked else ", unlocked"))
    print(f"all of them go off by themselves in {minutes} min")


def off(names, from_guard=False):
    s = state(); names = [n for n in (names or list(s)) if n in s]
    if not names: print("nothing on that this tool started"); return
    for n in names:
        if s[n].get("serial"): subprocess.run(["adb", "disconnect", s[n]["serial"]], capture_output=True)
    left = names
    for _ in range(4):
        post("stop", [s[n]["id"] for n in left]); time.sleep(6)
        have = phones(); left = [n for n in left if have[n]["status"] != OFF]
        if not left: break
    guards = {s[n].get("guard") for n in names if n not in left}
    for n in names:
        if n not in left: s.pop(n)
    save(s)
    for g in guards - {v.get("guard") for v in s.values()} - {None}:
        if from_guard: break
        try:
            if b"ml_phone.py" in open(f"/proc/{g}/cmdline", "rb").read(): os.kill(g, signal.SIGTERM)
        except (FileNotFoundError, ProcessLookupError): pass
    print("OFF: " + ", ".join(n for n in names if n not in left) + (f"   STILL ON: {', '.join(left)}, switch off in Multilogin" if left else ""))


def look(n, s):
    from PIL import Image
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/{n.replace(' ', '-')}.jpg"; ser = s[n]["serial"]
    with ThreadPoolExecutor(2) as ex:
        a = ex.submit(adb, ser, "exec-out", "screencap -j 2>/dev/null || screencap -p", t=45, raw=True)
        b = ex.submit(adb, ser, "shell", "rm -f /sdcard/u.xml; uiautomator dump /sdcard/u.xml >/dev/null 2>&1; cat /sdcard/u.xml 2>/dev/null; rm -f /sdcard/u.xml")
    open(f, "wb").write(a.result()); out = [f"== {n}  {f}"]
    try: im = Image.open(f).convert("RGB"); im.resize((im.width * 2 // 5, im.height * 2 // 5)).save(f, quality=80)
    except OSError: out.append("  no picture, look again")
    for node in re.findall(r"<node [^>]*>", b.result()):
        g = lambda k: html.unescape((re.search(k + r'="([^"]*)"', node) or ["", ""])[1])
        t = g("text") or g("content-desc")
        if t:
            x0, y0, x1, y1 = map(int, re.findall(r"\d+", g("bounds"))[:4]); out.append(f"  {(x0+x1)//2} {(y0+y1)//2}  {t[:80]}")
    return "\n".join(out[:60]) + ("\n  (no texts: a playing video hides them, use the picture)" if len(out) < 2 else "")


def each(names, act=None, wait=5):
    s = state(); names = names or [n for n in s if s[n].get("serial")]
    bad = [n for n in names if not s.get(n, {}).get("serial")]
    if bad or not names: sys.exit("not on: " + (", ".join(bad) or "no phone"))
    def one(n):
        if act: adb(s[n]["serial"], "shell", act); time.sleep(wait)
        return look(n, s)
    with ThreadPoolExecutor(4) as ex: print("\n".join(ex.map(one, names)))


def fb(chars):
    import social_post as sp
    for c in chars:
        prof = sp.cast().get(c) or sys.exit(f"unknown character {c}"); print(f"== {c}")
        code, r = sp.call("GET", "/api/uploadposts/media", params={"platform": "facebook", "user": prof})
        if code != 200 or r.get("success") is False: print(f"  cannot read: {r.get('message') or r.get('error') or code}"); continue
        for v in (r.get("media") or [])[:6]:
            q = urllib.parse.parse_qs(urllib.parse.urlparse(v.get("media_url") or "").query).get("efg", [""])[0]
            try: d = f"{json.loads(base64.b64decode(q + '=='))['duration_s']} s"
            except (ValueError, KeyError): d = "?"
            t = dt.datetime.strptime(v["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(dt.timezone(dt.timedelta(hours=7)))
            print(f"  {t:%m-%d %H:%M}  {d}  {v.get('permalink')}\n     picture: {v.get('thumbnail_url')}")


if __name__ == "__main__":
    a = sys.argv[1:]; mins = 20
    if "--min" in a: i = a.index("--min"); mins = int(a[i + 1]); del a[i:i + 2]
    c, r = (a[0], a[1:]) if a else ("", [])
    if c == "list":
        for n, p in phones().items(): print(f"{'off' if p['status'] == OFF else 'ON '}  {n}")
    elif c == "fb" and r: fb(r)
    elif c == "on" and r: on(r, mins)
    elif c == "off": off(r)
    elif c == "guard": time.sleep(int(r[0]) * 60); off(r[1:], True)
    elif c == "look": each(r)
    elif c == "back": each(r, "input keyevent 4", 3)
    elif c == "tap" and len(r) > 1: each(r[2:], f"input tap {int(r[0])} {int(r[1])}")
    elif c == "open" and len(r) == 2 and re.fullmatch(r"https://www\.instagram\.com/[\w./-]+", r[1]):
        each([r[0]], f"am start -a android.intent.action.VIEW -d {r[1]} -p {IG}", 9)
    else: sys.exit(__doc__)

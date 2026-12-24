#!/usr/bin/env python3
"""gemini_qc.py SLUG N LANE : owner 2026-12-24 - second glitch checker on every clip as it lands (Gemini 4 Neon).
A targeted checklist built from the clip's own prompt and line (owner test 2026-12-23: a general "any glitches?" missed a
doubled spoon and a failed flip; a targeted checklist caught both). Appends one line to /root/lanes/LANE.qc.log:
  GEMINI OK  /  GEMINI FLAG <reasons with seconds>
Every FLAG gets Claude's full-size frame look before the clip is kept or re-made. Needs GEMINI_API_KEY in /root/ugc-kit.env.
Model: GEMINI_QC_MODEL in the env file, default gemini-4-neon (owner's choice 2026-12-24)."""
import base64, glob, json, os, re, sys, time
import requests
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV = {}
for l in open("/root/ugc-kit.env", encoding="utf-8"):
    if "=" in l and not l.startswith("#"): k, v = l.rstrip("\n").split("=", 1); ENV[k.strip()] = v.strip().strip('"').strip("'")
KEY = ENV.get("GEMINI_API_KEY"); MODEL = ENV.get("GEMINI_QC_MODEL", "gemini-4-neon")
slug, n, lane = sys.argv[1], int(sys.argv[2]), sys.argv[3]
out = f"{os.environ.get('LANE_DIR', '/root/lanes')}/{lane}.qc.log"
def put(s): open(out, "a").write(time.strftime("%m-%d %H:%M ") + s + "\n")
job = sorted(glob.glob(f"{KIT}/jobs/*- {slug}"))[-1]
takes = glob.glob(f"{job}/clips/C{n:02d}.mp4") + glob.glob(f"{job}/clips/C{n:02d}_*.mp4")
if not KEY or not takes: put(f"{slug} C{n:02d} GEMINI SKIP " + ("no key" if not KEY else "no clip")); sys.exit()
f = max(takes, key=os.path.getmtime); take = os.path.basename(f)[:-4]
c = next(x for x in json.load(open(f"{job}/input/pack.json", encoding="utf-8"))["clips"] if int(x["n"]) == n)
prompt = re.sub(r"\s+", " ", c.get("prompt", ""))[:1500]; line = c.get("line", "")
ASK = f"""You check one AI-generated video clip for glitches before it goes into a cooking reel. Be strict and specific.
What the clip was meant to show (its generation prompt): {prompt}
Spoken line it must say{' (none: a silent cutaway)' if c.get('kind') != 'talking' else ''}: "{line}"
Watch the whole clip and check EACH item, stepping through about every 0.5 s:
1. Count every tool, utensil and food item in the hands and on the counter at each moment. Does any object appear, vanish, double (two spoons where there was one), merge or change shape?
2. Hands: always exactly two hands per person, five fingers, no extra or melting fingers, hands never pass through objects.
3. Any flip, throw, pour, crack or toss: does it land correctly and physically (food lands in the pan/bowl, liquid falls down, egg cracks cleanly)? Say if it fails or reverses.
4. Face and mouth: does the face stay the same person, mouth movement match speech, no warping, no frozen face while talking?
5. Any written text, labels or captions inside the picture that are not in the prompt (gibberish letters count).
6. Any hidden scene cut or jump, sudden lighting/camera change, or frozen frames.
7. Speech: words said that are not the line, missing words, wrong language, or speech in a silent cutaway.
Reply ONLY with JSON: {{"ok": true|false, "problems": [{{"t": seconds, "what": "short description"}}]}}. ok=false only for a problem a viewer would notice."""
data = open(f, "rb").read()
body = {"contents": [{"parts": [{"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(data).decode()}}, {"text": ASK}]}],
        "generationConfig": {"temperature": 0.1, "responseMimeType": "application/json"}}
url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
for attempt in range(3):
    try:
        r = requests.post(url, params={"key": KEY}, json=body, timeout=240)
        if r.status_code == 200: break
        err = f"http {r.status_code} {r.text[:120]}"
    except Exception as e: err = str(e)[:120]
    time.sleep(20 * (attempt + 1))
else:
    put(f"{slug} {take} GEMINI ERROR {MODEL}: {err}"); sys.exit()
try:
    txt = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    res = json.loads(re.search(r"\{.*\}", txt, re.S).group(0))
except Exception as e:
    put(f"{slug} {take} GEMINI ERROR unreadable answer: {str(e)[:80]}"); sys.exit()
probs = res.get("problems") or []
if res.get("ok", True) and not probs: put(f"{slug} {take} GEMINI OK")
else: put(f"{slug} {take} GEMINI FLAG " + " | ".join(f"{p.get('t', '?')}s {str(p.get('what', ''))[:90]}" for p in probs[:6]))

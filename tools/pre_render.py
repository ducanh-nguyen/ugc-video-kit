#!/usr/bin/env python3
"""pre_render.py JOBDIR [--eye-ok "what I saw"] : problems the owner would flag, found on the CLIPS, before a render is spent on them
(owner 2026-12-25: "for the fewer re-renders, how can we approach that ... tackle this challenge"; that day 18 videos took ~53 renders).
Run by bin/finalize first. Prints PRE_OK, or PRE_BAD lines and exit 1 (= nothing is rendered). Tested on the owner's own notes of 2026-12-25.
  SCRIPT  every spoken line, in order, is word for word input/script_owner.txt (the owner's text as sent or approved, spoken words only, [COUNTRY] blanks left in, no CTA). No file = blocked.
  ZOOM    food videos: the camera pushes into the food in clip 1 or 2 (x1.4 or more). Flagged clips measured 1.00-1.07, fixed ones 1.76+.
  LAUGH   0.45 s or more of voice after the last word: listen, then trim (edit.end_at) or re-make.
  HANDS   a photo prompt that puts a finished salad or dish in bare hands without a bowl, plate or board.
  EYE     every newest take was looked at on tools/eye_strips.sh sheets (16 frames a clip): --eye-ok records it; a new take needs a new look.
A finding that was checked and is fine: pack.json edit.pre_ok = {"ZOOM": "why", "LAUGH C02": "why"}."""
import functools, glob, json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_cut as V
FOOD = ("korean-chef", "mexican-grandma", "greek-grandma", "japanese-grandma", "american-2", "american-10")
ZOOM_MIN, LAUGH_MIN = 1.4, 0.45

def zoom(f, t0=0.0, t1=None, step=0.25):
    """how far the camera pushes in: 1.0 = still, 1.5 = the picture grew by half (feature matching, small steps multiplied)"""
    import cv2, numpy as np
    cv2.setNumThreads(1); c = cv2.VideoCapture(f); fps = c.get(5) or 24; k = max(1, round(fps * step)); i = 0
    orb = cv2.ORB_create(1500); bf = cv2.BFMatcher(cv2.NORM_HAMMING, True); p = None; s = best = 1.0
    while True:
        ok, g = c.read()
        if not ok: break
        t = i / fps
        if i % k == 0 and t >= t0 and (t1 is None or t <= t1):
            q = orb.detectAndCompute(cv2.cvtColor(cv2.resize(g, (270, 480)), cv2.COLOR_BGR2GRAY), None)
            if p and p[1] is not None and q[1] is not None:
                m = bf.match(p[1], q[1])
                if len(m) >= 12:
                    A, _ = cv2.estimateAffinePartial2D(np.float32([p[0][x.queryIdx].pt for x in m]), np.float32([q[0][x.trainIdx].pt for x in m]), ransacReprojThreshold=2)
                    if A is not None:
                        z = float(np.hypot(A[0, 0], A[1, 0])); s *= z if .7 < z < 1.45 else 1
            p = q; best = max(best, s)
        i += 1
    return best

def after_last_word(f, end=None):
    """seconds of voice after the last word began (a normal last word is 0.0-0.3)"""
    import words as W
    _, tok, _ = W.words(f); r = V.level(f)
    if not tok or not r: return 0.0
    if end: r = r[:int(end * 100)]
    top = sorted(r)[int(len(r) * .97)]; loud = [x > top - 22 for x in r]; i = int(tok[-1][1] * 100); n = 0
    while i < len(loud):
        if loud[i]:
            j = i
            while j < len(loud) and any(loud[j:j + 10]): j += 1
            n += j - i; i = j
        i += 1
    return n / 100

def script_diff(job, talk):
    """differences between the owner's text and the pack's spoken lines; [] = the same, None = no owner file.
    Allowed, and nothing else: a [BLANK] the owner left (1-10 words go in) and the CTA after the owner's last line (up to 4 whole lines,
    one of them naming the profile page). input/script_owner.txt = the owner's text as sent or as they approved it, [COUNTRY] blanks left in."""
    import difflib
    so = f"{job}/input/script_owner.txt"
    if not os.path.exists(so): return None
    nz = lambda t: re.sub(r"[^a-z0-9$%]+", " ", t.lower().replace("\u2019", "'").replace("'", "")).split()
    a = []
    for part in re.split(r"(\[[^\]]*\](?:['\u2019]s)?)", open(so, encoding="utf-8").read()): a += ["[]"] if part.startswith("[") else nz(part)
    lines = [nz(c["line"]) for c in talk]
    if not [x for x in a if x != "[]"]: return ["input/script_owner.txt is empty"]
    rx = re.compile("".join(r"(?:\S+ ){1,10}?" if x == "[]" else re.escape(x) + " " for x in a))
    for k in range(len(lines), -1, -1):   # k lines are the script, the rest is the CTA
        tail = lines[k:]
        if len(tail) > 4 or (tail and not any("profile page" in " ".join(l) for l in tail)): continue
        if rx.fullmatch("".join(w + " " for l in lines[:k] for w in l)): return []
    b = [w for l in lines for w in l]
    d = [f"owner '{' '.join(a[p:q])}' / pack '{' '.join(b[r:s])[:120]}'" for o, p, q, r, s in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
         if o != "equal" and a[p:q] != ["[]"] and not (o == "insert" and p == len(a))]
    return d or ["the lines after the owner's text are not a CTA (up to 4 lines, naming the profile page): " + " ".join(b[-25:])]

def before_clip(job, p, c):
    """flow_api.py run_clip: the same mistakes stopped before a clip is paid for. Returns the reason, or None."""
    talk = [x for x in p["clips"] if x.get("kind") == "talking" and x.get("line")]; slug = os.path.basename(os.path.abspath(job)).split(" - ", 1)[-1]; okd = p.get("edit", {}).get("pre_ok", {})
    d = script_diff(job, talk)
    if d is None and "SCRIPT FILE" not in okd: return "input/script_owner.txt is missing: paste the owner's spoken text from the chat message (blanks like [COUNTRY] stay in, no CTA), never from the pack"
    if d: return "the spoken lines are not the owner's script: " + "; ".join(d[:4])
    if slug.endswith(FOOD) and "ZOOM" not in okd and c in talk[:2] and not any(re.search(r"\b(push(es|ing)?|zoom(s|ing)?|mov(es|ing) (in|closer))( \w+){0,3}? (in|into|closer|down into)\b", x.get("prompt", ""), re.I) for x in talk[:2]):
        return "food video without a push into the food in clip 1 or 2: write it in the Motion (owner flagged this on 11 of 12 food videos, 2026-12-25)"

def main(job, eye=None):
    p = json.load(open(f"{job}/input/pack.json", encoding="utf-8")); e = p.get("edit", {}); okd = e.get("pre_ok", {}); bad = []; note = []
    takes = {int(c["n"]): V.take(job, int(c["n"]), p) for c in p["clips"]}
    new = {f"C{n:02d}": [os.path.basename(f), os.path.getsize(f)] for n, f in takes.items() if f}
    eyef = f"{job}/qc/eye_ok.json"
    if eye is not None:
        if len(eye) < 40: sys.exit("EYE NOT SAVED: say what was seen (which clips have moving objects, what was checked), 40+ letters")
        os.makedirs(f"{job}/qc", exist_ok=True); json.dump({"takes": new, "saw": eye, "at": time.strftime("%F %T")}, open(eyef, "w"), indent=1); print("EYE_SAVED", len(new), "clips"); return 0
    talk = [c for c in p["clips"] if c.get("kind") == "talking" and c.get("line")]; slug = os.path.basename(job.rstrip("/")).split(" - ", 1)[-1]
    d = script_diff(job, talk)
    if d: bad.append(("SCRIPT", "; ".join(d[:4])))
    elif d is not None: pass
    else: bad.append(("SCRIPT FILE", "input/script_owner.txt is missing: paste the owner's spoken text from the chat message (blanks like [COUNTRY] stay in, no CTA), never from the pack"))
    if slug.endswith(FOOD):
        z = {c["n"]: zoom(takes[int(c["n"])], e.get("start_at", {}).get(str(c["n"]), 0), e.get("end_at", {}).get(str(c["n"]))) for c in talk[:2] if takes[int(c["n"])]}
        if z and max(z.values()) < ZOOM_MIN: bad.append(("ZOOM", "no push into the food at the start (" + ", ".join(f"C{int(n):02d} x{v:.2f}" for n, v in z.items()) + ")"))
    for c in talk:
        n = int(c["n"]); f = takes[n]
        if not f: bad.append((f"CLIP C{n:02d}", "no clip file")); continue
        s = after_last_word(f, e.get("end_at", {}).get(str(n)))
        if s >= LAUGH_MIN: bad.append((f"LAUGH C{n:02d}", f"{s:.2f} s of voice after the last word"))
    for f in p["frames"]:
        t = f.get("prompt", "")
        m = re.search(r"[^.]*\b(salad|cake|bread|stew|dish|rice)\b[^.]*\b(bare hands|cupped hands|in (both )?(her|his) (two |open |cupped )?(hands|palms))\b[^.]*", t, re.I)
        if m and not re.search(r"\b(bowl|plate|board|pan|tray|never|not)\b", m[0], re.I): bad.append((f"HANDS P{f['n']}", m[0].strip()[:110]))
    try: seen = json.load(open(eyef))["takes"]
    except Exception: seen = {}
    miss = [k for k, v in new.items() if seen.get(k) != v]
    if miss: bad.append(("EYE", f"{len(miss)} clip(s) not looked at: {' '.join(miss)} -> bash tools/eye_strips.sh {slug}, look at every sheet, then pre_render.py JOB --eye-ok \"...\""))
    for k, v in list(bad):
        if k in okd and k not in ("SCRIPT", "EYE"): note.append(f"{k} accepted: {okd[k]}"); bad.remove((k, v))
    for x in note: print("PRE_NOTE", x)
    for k, v in bad: print("PRE_BAD", k, "::", v)
    if not bad: print("PRE_OK")
    return 1 if bad else 0

if __name__ == "__main__":
    a = sys.argv[1:]; sys.exit(main(a[0], a[a.index("--eye-ok") + 1] if "--eye-ok" in a else None))

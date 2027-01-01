#!/usr/bin/env python3
"""pre_render.py JOBDIR [--eye-ok "what I saw"] : problems the owner would flag, found on the CLIPS, before a render is spent on them
(owner 2026-12-25: "for the fewer re-renders, how can we approach that ... tackle this challenge"; that day 18 videos took ~53 renders).
Run by bin/finalize first. Prints PRE_OK, or PRE_BAD lines and exit 1 (= nothing is rendered). Tested on the owner's own notes of 2026-12-25.
  SCRIPT  every spoken line, in order, is word for word input/script_owner.txt (the owner's text as sent or approved, spoken words only, [COUNTRY] blanks left in, no CTA). No file = blocked.
  ZOOM    food videos: the camera pushes into the food in clip 1 or 2 (x1.4 or more). Flagged clips measured 1.00-1.07, fixed ones 1.76+.
  LAUGH   0.45 s or more of voice after the last word: listen, then trim (edit.end_at) or re-make.
  HANDS   a photo prompt that puts a finished salad or dish in bare hands without a bowl, plate or board.
  OVERLAY a picture card or label that ends below y 1560 of 1920: the app's caption and buttons cover it on a phone (tools/phone_view.py).
  MOVING  every new take where food is poured, squeezed, dropped, cut ... was followed on its own sheet (8 frames a second): --eye-ok names each one.
  EYE     every newest take was looked at on tools/eye_strips.sh sheets: --eye-ok records it; a new take needs a new look.
A finding that was checked and is fine: pack.json edit.pre_ok = {"ZOOM": "why", "LAUGH C02": "why"}."""
import functools, glob, json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_cut as V
FOOD = ("korean-chef", "japanese-chef", "mexican-grandma", "greek-grandma", "japanese-grandma", "american-2", "american-10", "silver-beard", "silver-bob", "amber-glasses", "kabuki-chef", "geisha-chef")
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
    import cam   # owner 2026-12-29: "a lot of the scenes are statics" (batches from 2026-12-30 on; hands-only shots may stay still, the edit moves those)
    if os.path.basename(os.path.abspath(job))[:10] > "2026-12-29" and cam.wanted(p, slug) and c in talk and "CAMERA" not in okd:
        t = c.get("prompt", "")
        if re.search(r"camera (stays close|holds still|is locked|stays still)|phone stays still", t, re.I) and "fast, continuous zoom" not in t or not re.search(r"\b(push(es|ing)?[- ]in|zoom|clos(er|e in)|glides?|arc|tilts?|rises)\b", t, re.I):
            return "this talking shot has no clear camera move (or tells the camera to stay still): write a push-in, side glide or tilt in the Motion, see ZMOVES in mkpacks.py"

MOVE = re.compile(r"\b(pour|squeez|drop|fall|slid|slip|scoop|sprinkl|tip|drizzl|crack|break|tear|pull|lift|stir|mix|chop|slic|grat|peel|spread|fold|flip|spoon|scatter|dust|whisk|toss|shak|add|throw|dunk)(p|t)?(s|es|e|ed|ing)\b", re.I)
def moving(p):
    """clips where food or a tool moves (owner 2026-12-26: an onion that fell twice and a spoon that vanished were both missed on 16 frames a clip).
    Read from what the Motion line and shotplan say happens; sentences about what must NOT happen do not count."""
    out = {}
    for c in p["clips"]:
        m = re.search(r"Motion:(.*?)(Each hand keeps|Negative prompt|\n\n|$)", c.get("prompt", ""), re.S); t = re.sub(r"micro-shake\w*", "", m[1]) if m else ""
        t = " ".join(s for s in re.split(r"(?<=[.;\]])\s+", t) if not re.search(r"\b(no|not|never|nothing|without)\b", s, re.I) or re.search(r"\[", s))
        w = sorted({x[0].lower() for x in MOVE.finditer(t)})
        if w: out[int(c["n"])] = w
    return out

def main(job, eye=None):
    p = json.load(open(f"{job}/input/pack.json", encoding="utf-8")); e = p.get("edit", {}); okd = e.get("pre_ok", {}); bad = []; note = []
    takes = {int(c["n"]): V.take(job, int(c["n"]), p) for c in p["clips"]}
    new = {f"C{n:02d}": [os.path.basename(f), os.path.getsize(f)] for n, f in takes.items() if f}
    eyef = f"{job}/qc/eye_ok.json"
    if eye is not None:
        if len(eye) < 40: sys.exit("EYE NOT SAVED: say what was seen (which clips have moving objects, what was checked), 40+ letters")
        try: old = json.load(open(eyef))
        except Exception: old = {}
        said = {int(a): b.strip() for a, b in re.findall(r"\bC0*(\d+)\s*:\s*(.*?)(?=\bC0*\d+\s*:|$)", eye, re.S)}
        need = [n for n in moving(p) if f"C{n:02d}" in new and old.get("takes", {}).get(f"C{n:02d}") != new[f"C{n:02d}"] and len(said.get(n, "")) < 25]
        if need: sys.exit(f"EYE NOT SAVED: food moves in {' '.join(f'C{n:02d}' for n in need)}. Open the moving sheets (bash tools/eye_strips.sh {os.path.basename(job.rstrip('/')).split(' - ', 1)[-1]}), follow every piece from start to end and COUNT them, then write one part for each clip: \"C03: one onion slides out once, skin empty after it, 5 fingers\"")
        os.makedirs(f"{job}/qc", exist_ok=True); json.dump({"takes": new, "saw": eye, "at": time.strftime("%F %T")}, open(eyef, "w"), indent=1); print("EYE_SAVED", len(new), "clips"); return 0
    talk = [c for c in p["clips"] if c.get("kind") == "talking" and c.get("line")]; slug = os.path.basename(job.rstrip("/")).split(" - ", 1)[-1]
    d = script_diff(job, talk)
    if d: bad.append(("SCRIPT", "; ".join(d[:4])))
    elif d is not None: pass
    else: bad.append(("SCRIPT FILE", "input/script_owner.txt is missing: paste the owner's spoken text from the chat message (blanks like [COUNTRY] stay in, no CTA), never from the pack"))
    if slug.endswith(FOOD):
        z = {c["n"]: zoom(takes[int(c["n"])], e.get("start_at", {}).get(str(c["n"]), 0), e.get("end_at", {}).get(str(c["n"]))) for c in talk[:2] if takes[int(c["n"])]}
        if z and max(z.values()) < ZOOM_MIN and not any((e.get("cam") if isinstance(e.get("cam"), dict) else {}).get(str(c["n"])) == "zoom" for c in talk[:2]): bad.append(("ZOOM", "no push into the food at the start (" + ", ".join(f"C{int(n):02d} x{v:.2f}" for n, v in z.items()) + ")"))
    for c in talk:
        n = int(c["n"]); f = takes[n]
        if not f: bad.append((f"CLIP C{n:02d}", "no clip file")); continue
        s = after_last_word(f, e.get("end_at", {}).get(str(n)))
        if s >= LAUGH_MIN: bad.append((f"LAUGH C{n:02d}", f"{s:.2f} s of voice after the last word"))
    for f in p["frames"]:
        t = f.get("prompt", "")
        m = re.search(r"[^.]*\b(salad|cake|bread|stew|dish|rice)\b[^.]*\b(bare hands|cupped hands|in (both )?(her|his) (two |open |cupped )?(hands|palms))\b[^.]*", t, re.I)
        if m and not re.search(r"\b(bowl|plate|board|pan|tray|never|not)\b", m[0], re.I): bad.append((f"HANDS P{f['n']}", m[0].strip()[:110]))
    import phone_view
    for img, b in phone_view.low(job, p): bad.append((f"OVERLAY {os.path.basename(img)}", f"ends at y {b}, below {phone_view.SAFE}: the app's caption covers it on a phone. Move it up (see qc/phone_view.jpg: python3 tools/phone_view.py JOB)"))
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
    a = sys.argv[1:]
    if "--moving" in a: print(" ".join(str(n) for n in moving(json.load(open(f"{a[0]}/input/pack.json", encoding="utf-8"))))); sys.exit(0)
    sys.exit(main(a[0], a[a.index("--eye-ok") + 1] if "--eye-ok" in a else None))

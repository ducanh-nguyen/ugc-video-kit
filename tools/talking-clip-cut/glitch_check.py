"""Pre-render glitch report for a cut plan (no rendering). Run from _work after plan_cuts.py (+ refine.py).
Usage: python -I glitch_check.py <root> [--fix] [--sheets DIR] <plan.json> [more plan.json ...]
  --fix         HEAD morphs that end before (or <= 0.15 s into) the first word: move the clip start past the morph
                and rewrite the plan (run BEFORE cut_audio.py / refine.py; the user's own Ame7-Sc2 fix started at ~0.43 s)
  --sheets DIR  write one contact sheet per kept clip (4 fps over EVERY kept part, labelled src/out times).
                Morphs happen ANYWHERE in an AI clip, also mid-speech (Ame9-Sc3/4: glass grows a handle at src 9.0-9.4 s
                while she talks). Frame diff cannot tell a morph from normal hand motion (26-29 there vs 30-38 for
                normal gestures), so every sheet must be checked by eye: objects/hands/fingers/faces/text changing shape,
                appearing or disappearing. Report each as an INPUT error (clip + src time + out time); if it falls in a
                pause or between sentences, also say it can be cut around, else it needs a regenerated clip.

Flags (user-confirmed 2026-11-14, boss screenshots):
  HEAD   the kept part of a clip starts inside the AI "warm-up" morph of its first ~0.6 s
         (Ame7-Sc2/1: a handful of blueberries turns into a bowl at 0.2-0.3 s)
  JUMP   a pause cut inside one continuous shot makes the picture jump (face/hands/objects shift)
         (Ame9-Sc3/4 7.82->9.00 s: frame diff 19 vs 1.8 normal)
  SCENE  the AI clip switches scene by itself and a cut gap spans that switch
         (Ame7-Sc1/2 6.46 s: tray without cap -> oven with LA cap); kept internal switches are listed as INFO
Times: out = position in the edited video (audio timeline), src = time in the raw clip.
"""
import json, os, subprocess, sys, wave
import numpy as np

W_, H_ = 72, 128
SHEET_FPS = 4          # morphs can last only ~0.5 s (cup handle 9.0->9.4 s), 4 tiles/s catches at least 2 frames of it
ROOT = sys.argv[1]
ARGS = sys.argv[2:]
FIX = "--fix" in ARGS
SHEETS = ARGS[ARGS.index("--sheets") + 1] if "--sheets" in ARGS else None
PLANS = [a for i, a in enumerate(ARGS) if a.endswith(".json") and (i == 0 or ARGS[i - 1] != "--sheets")]

def speech_onset(key, t0):
    """first frame >= t0 where the clip audio (wav/<key>, from the ASR step) is above peak-18 dB"""
    path = os.path.join("wav", key)
    if not os.path.exists(path): return None
    with wave.open(path) as w:
        sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = sr // 100; n = len(a) // hop
    db = 20 * np.log10(np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    thr = max(np.percentile(db, 10) + 8, np.percentile(db, 99) - 18)
    hit = [i for i in range(int(t0 * 100), n) if db[i] > thr]
    return hit[0] / 100 if hit else None

def sheet(src, spans, label, path):
    from PIL import Image, ImageDraw
    tiles = []
    for (s0, s1, o0, spd) in spans:
        t = s0
        while t < s1:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf", "scale=180:320",
                                  "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            if len(raw) == 180 * 320 * 3:
                im = Image.frombytes("RGB", (180, 320), raw); d = ImageDraw.Draw(im)
                d.rectangle((0, 0, 180, 16), fill=(0, 0, 0)); d.text((3, 2), f"src {t:.2f} | out {o0 + (t - s0) / spd:.2f}", fill=(255, 255, 0))
                tiles.append(im)
            t += 1 / SHEET_FPS
    if not tiles: return
    cols = 8; rows = (len(tiles) + cols - 1) // cols
    W = Image.new("RGB", (cols * 180, rows * 320 + 20), (30, 30, 30)); ImageDraw.Draw(W).text((4, 4), label, fill=(255, 255, 255))
    for i, im in enumerate(tiles): W.paste(im, ((i % cols) * 180, 20 + (i // cols) * 320))
    W.save(path, quality=80)

def frames(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                        "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip()
    num, den = (r.split("/") + ["1"])[:2]; fps = float(num) / float(den)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W_}:{H_},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, H_, W_).astype(np.float32)
    return f, fps

def diff(a, b): return float(np.mean(np.abs(a - b)))

for PLAN in PLANS:
    p = json.load(open(PLAN, encoding="utf-8"))
    vdir = os.path.join(ROOT, p["video"])
    print(f"\n=== {p['video']}  ({os.path.basename(PLAN)})")
    segs, t = [], 0.0
    for s in p["plan"]:
        d = (s["e"] - s["s"]) / s["spd"]; segs.append((t, s)); t += d
    cache, found, changed = {}, 0, False
    def get(c):
        if c not in cache:
            src = os.path.join(vdir, c + ".mp4")
            if not os.path.exists(src): src = os.path.join("extra", p["video"], c + ".mp4")
            f, fps = frames(src)
            dd = np.array([diff(f[i], f[i + 1]) for i in range(len(f) - 1)])
            cache[c] = (f, fps, dd, float(np.median(dd)) if len(dd) else 1.0)
        return cache[c]
    seen = set()
    for k, (out, s) in enumerate(segs):
        c = s["clip"]; f, fps, dd, med = get(c)
        fi = lambda tt: min(len(f) - 1, max(0, int(round(tt * fps))))
        # HEAD: the kept part starts inside the first 0.6 s and the picture moves much faster there than in the
        # rest of the clip (AI warm-up morph: objects appear/turn into others)
        if c not in seen:
            seen.add(c)
            st, e6 = fi(s["s"]), fi(0.6)
            ref = float(np.median(dd[e6:])) if len(dd) > e6 + 5 else med
            if st < e6 and len(dd) > e6:
                j = st + int(np.argmax(dd[st:e6])); pk = float(dd[j])
                if pk > max(3 * ref, 8.0):
                    found += 1
                    clear = (j + 1) / fps + 0.08                     # morph is mostly done ~0.1 s after its peak frame (user cut Ame7-Sc2/1 at ~0.43 s)
                    on = speech_onset(f"{p['video'].replace(' ', '')}_{c}.wav", s["s"])
                    ok = on is None or clear <= on + 0.15            # may shave <= 0.15 s of a soft first syllable
                    if FIX and ok:
                        s["s"] = round(clear, 3); changed = True
                        print(f"  HEAD  out {out:6.2f}s  clip {c:>4}  src morph peak {j / fps:.2f}s -> FIXED: clip now starts at {clear:.2f}s "
                              f"(speech starts {on if on is not None else '?'}s)")
                    else:
                        print(f"  HEAD  out {out:6.2f}s  clip {c:>4}  src morph peak {j / fps:.2f}s (motion {pk:.1f} vs {ref:.1f} normal); "
                              + (f"can start at {clear:.2f}s before speech ({on}s) -> run with --fix" if ok else
                                 f"speech already starts at {on}s, inside the morph -> REPORT (input error, regenerate or accept)"))
        # JUMP / SCENE across a gap inside the same clip
        if k + 1 < len(segs) and segs[k + 1][1]["clip"] == c:
            n = segs[k + 1][1]; gap0, gap1 = s["e"], n["s"]
            if gap1 - gap0 > 0.02:
                d = diff(f[fi(gap0 - 1 / fps)], f[fi(gap1)])
                inside = [i for i in range(fi(gap0), fi(gap1)) if i < len(dd) and dd[i] > max(6 * med, 15.0)]
                o = segs[k + 1][0]
                if inside:
                    found += 1
                    print(f"  SCENE out {o:6.2f}s  clip {c:>4}  cut src {gap0:.2f}->{gap1:.2f}s spans an AI scene switch at "
                          f"{(inside[0] + 1) / fps:.2f}s (jump {d:.1f}); check continuity / cut at the switch instead")
                elif d > max(5 * med, 8.0):
                    found += 1
                    print(f"  JUMP  out {o:6.2f}s  clip {c:>4}  cut src {gap0:.2f}->{gap1:.2f}s: picture jumps {d:.1f} "
                          f"(normal {med:.1f}); keep the pause, move the cut, or cover it (punch-in / B-roll)")
        # INFO: AI scene switch inside a kept span = an isolated one-frame spike (fast motion gives runs, not spikes)
        for i in range(max(1, fi(s["s"])), min(fi(s["e"]), len(dd) - 1)):
            if dd[i] > max(6 * med, 15.0) and dd[i] > 2.5 * max(dd[i - 1], dd[i + 1]):
                print(f"  INFO  out {out + ((i + 1) / fps - s['s']) / s['spd']:6.2f}s  clip {c:>4}  src {(i + 1) / fps:.2f}s: "
                      f"AI scene switch inside the kept part (diff {dd[i]:.1f}) - check character/props continuity")
    if not found: print("  no HEAD / JUMP / SCENE flags")
    if changed:
        json.dump(p, open(PLAN, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(f"  plan rewritten: {PLAN}")
    if SHEETS:
        os.makedirs(SHEETS, exist_ok=True)
        for c in dict.fromkeys(x[1]["clip"] for x in segs):
            src = os.path.join(vdir, c + ".mp4")
            if not os.path.exists(src): src = os.path.join("extra", p["video"], c + ".mp4")
            spans = [(x[1]["s"], x[1]["e"], x[0], x[1]["spd"]) for x in segs if x[1]["clip"] == c]
            sheet(src, spans, f"{p['video']} clip {c} (kept parts only)", os.path.join(SHEETS, f"{p['video'].replace(' ', '')}_{c}.jpg"))
        print(f"  contact sheets: {SHEETS}  -> look for objects/hands/faces that morph (INPUT errors, report clip + src time)")

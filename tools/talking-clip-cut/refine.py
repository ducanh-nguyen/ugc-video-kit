"""Second pass: measure pauses on the stage-A cut audio and tighten the plan.
Usage: python -I refine.py <plan.json> <cut.mov> [--edges-only]   (rewrites plan.json, keeps the unrefined plan as plan.json.orig)

Rules (user-confirmed 2026-11-14):
- Speech gate peak - 18 dB (floor + 8 guard): a low reverb/decay tail (~-30 dB under ~-15 dB speech) counts as silence.
- Non-speech blobs (breath, lip smack, click) = short sounds with no pitch, isolated by >= 0.15 s of silence on both sides
  -> treated as silence, so they are cut (clip heads/tails and inside pauses).
- Each ASR word claims the most pitched sound blob near its token; claimed blobs are never noise, and words under
  the gate (whispers) get 0.25 s protected from their first audible frame.
- Pause targets: 0.24 s inside a sentence, 0.30 s after . ? !; shorter natural pauses stay as they are.
- Lead-in 0.08 s, video end 0.18 s after the last word.
"""
import json, os, re, shutil, subprocess, sys
import numpy as np

PLAN, MOV = sys.argv[1:3]
EDGES = "--edges-only" in sys.argv   # kit rule: no jump cuts inside a shot -> only trim pauses that span a clip change
P_IN, P_END, LEAD, TAILK = float(os.environ.get("REFINE_P_IN", 0.24)), float(os.environ.get("REFINE_P_END", 0.30)), 0.08, 0.18
NOISE_MAX = 0.60        # a non-pitched voiced run longer than this is kept
PITCHED = 0.55          # 75th-percentile periodicity above this = voiced speech (vowel / nasal), never noise

cur = json.load(open(PLAN, encoding="utf-8"))
if not cur.get("refined") or not os.path.exists(PLAN + ".orig"):
    shutil.copy(PLAN, PLAN + ".orig")          # fresh plan from plan_cuts.py -> it is the stage-A plan
p = json.load(open(PLAN + ".orig", encoding="utf-8"))

pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", MOV, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
hop = 160; n = len(a) // hop
db = 20 * np.log10(np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
thr = max(np.percentile(db, 10) + 8, np.percentile(db, 99) - 18)   # speech-relative gate: stable before/after cutting
vo = db > thr

# ---- ASR word spans in stage-A time (written by plan_cuts.py) ----
W = p.get("words", [])
thr_len = max(np.percentile(db, 10) + 14, np.percentile(db, 99) - 28)    # old lenient gate, only for soft words
vo_len = db > thr_len

# periodicity per 10 ms frame (normalised autocorrelation peak, 80-400 Hz): vowels ~0.6-0.95,
# breath / lip smack / click ~0.1-0.45
def periodicity(i):
    x = a[i * hop: i * hop + 640]
    if len(x) < 640: return 0.0
    x = x - x.mean(); e = float(np.dot(x, x))
    if e < 1e-9: return 0.0
    return float(max(np.dot(x[:-L], x[L:]) for L in range(40, 201, 2)) / e)

def runs(mask):
    out, i0 = [], None
    for i, v in enumerate(mask):
        if v and i0 is None: i0 = i
        if not v and i0 is not None: out.append((i0, i)); i0 = None
    if i0 is not None: out.append((i0, len(mask)))
    return out

# sound blobs = voiced runs merged across dips < 60 ms
blobs = []
for r0, r1 in runs(vo):
    if blobs and r0 - blobs[-1][1] < 6: blobs[-1] = (blobs[-1][0], r1)
    else: blobs.append((r0, r1))
p75 = [float(np.percentile([periodicity(i) for i in range(b0, b1)], 75)) for b0, b1 in blobs]

# Each ASR word claims ONE blob: the most pitched blob overlapping [t-0.05, t+0.35] (Parakeet onsets are often
# ~0.1-0.3 s early, so the nearest blob can be the breath/smack before the word). Claimed blobs are speech.
word_blob, soft = set(), []
for w in W:
    lo = max(w["t"] - 0.05, w.get("seg0", 0.0)); hi = w["t"] + 0.35          # never reach back into the previous clip
    cand = [k for k, (b0, b1) in enumerate(blobs) if b0 / 100 < hi and b1 / 100 > lo]
    if cand: word_blob.add(max(cand, key=lambda k: p75[k]))
    else: soft.append(lo)                                                    # word under the gate (whisper)

# Non-speech blob: not claimed by a word, short, little pitch, and >= 0.15 s of silence on BOTH sides
# (a fricative tail "...crumb|s" sits right after its word, a weak "A" right before "sweet"; both are kept).
noise = []
for k, (b0, b1) in enumerate(blobs):
    if k in word_blob or (b1 - b0) / 100 > NOISE_MAX: continue
    if k and (b0 - blobs[k - 1][1]) / 100 < 0.15: continue
    if k + 1 < len(blobs) and (blobs[k + 1][0] - b1) / 100 < 0.15: continue   # glued to the next word: a weak "a"/"the"
    if p75[k] < PITCHED:
        vo[b0:b1] = False; noise.append((round(b0 / 100, 2), round((b1 - b0) / 100, 2), round(p75[k], 2)))

# whispered words: protect 0.25 s from the first lenient-gate sound after the token
for lo in soft:
    j0 = int(lo * 100); hit = [j for j in range(j0, min(n, j0 + 40)) if vo_len[j]]
    if hit: vo[hit[0]:min(n, hit[0] + 25)] = True

idx = np.flatnonzero(vo)
first, last = idx[0] / 100, (idx[-1] + 1) / 100

def pause_target(t):
    prev = [w for w in W if w.get("l", w["t"]) < t]
    return P_END if prev and re.search(r"[.?!]$", prev[-1]["w"].strip()) else P_IN

# output-time intervals to REMOVE
rm = []
if first > LEAD: rm.append((0.0, first - LEAD))
_t, JOINS = 0.0, []
for _a, _b in zip(p["plan"], p["plan"][1:]):
    _t += (_a["e"] - _a["s"]) / _a["spd"]
    if _b["clip"] != _a["clip"]: JOINS.append(_t)
for r0, r1 in runs(~vo[idx[0]:idx[-1] + 1]):
    s0, s1 = (r0 + idx[0]) / 100, (r1 + idx[0]) / 100
    tg = pause_target(s0)
    if EDGES:   # trim the tail of the clip before the join and the head of the clip after it; never inside a shot
        for j in [j for j in JOINS if s0 - 0.02 <= j <= s1 + 0.02]:
            if s1 - s0 > tg + 0.03:
                if s0 + tg * 0.5 < j: rm.append((s0 + tg * 0.5, j))
                if s1 - tg * 0.5 > j: rm.append((j, s1 - tg * 0.5))
        continue
    if s1 - s0 > tg + 0.03: rm.append((s0 + tg * 0.5, s1 - tg * 0.5))
total = n / 100
rm.append((last + TAILK, total + 1))

# segment output spans (audio timeline)
segs = []; t = 0.0
for s in p["plan"]:
    d = (s["e"] - s["s"]) / s["spd"]; segs.append((t, t + d, s)); t += d

new = []
for t0, t1, s in segs:
    pieces = [(t0, t1)]
    for r0, r1 in rm:
        nxt = []
        for x0, x1 in pieces:
            if r1 <= x0 or r0 >= x1: nxt.append((x0, x1)); continue
            if r0 > x0: nxt.append((x0, r0))
            if r1 < x1: nxt.append((r1, x1))
        pieces = nxt
    pieces = [x for x in pieces if x[1] - x[0] > 0.04]
    for k, (x0, x1) in enumerate(pieces):
        q = dict(s)
        q["s"] = round(s["s"] + (x0 - t0) * s["spd"], 3); q["e"] = round(s["s"] + (x1 - t0) * s["spd"], 3)
        q["jcut"] = s.get("jcut", 0.0) if (k == len(pieces) - 1 and x1 >= t1 - 1e-6) else 0.0
        new.append(q)
# keep the J-cut flag on the last piece of each clip even if its tail was trimmed
for k, q in enumerate(new):
    if k + 1 < len(new) and new[k + 1]["clip"] != q["clip"]:
        orig = [s for s in p["plan"] if s["clip"] == q["clip"]][-1]
        q["jcut"] = orig.get("jcut", 0.0)
p["plan"] = new
p["refined"] = True
p["dur"] = sum((s["e"] - s["s"]) / s["spd"] for s in new)
json.dump(p, open(PLAN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{os.path.basename(PLAN)}: removed {len(rm)} spans, {total:.1f}s -> {p['dur']:.1f}s; non-speech blobs cut: {noise or 'none'}")

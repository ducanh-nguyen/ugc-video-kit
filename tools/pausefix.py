#!/usr/bin/env python3
"""pausefix.py JOBDIR : owner 2026-12-24 ("the biggest problem is where we have to keep repeatedly re-rendering").
Run by bin/finalize by itself when a render fails ONLY the 0.2 s dead-space check (DEAD_BAD, script OK). It turns the
fix every chat wrote by hand on 2026-12-24 (freeze.py / joinfix.py / dropfix.py in /root) into one kit tool:
  1. FREEZE   every clip's start/end is written into edit.start_at / edit.end_at exactly as the last render used them, and
              edit.auto_trim is emptied, so the voice trim can no longer move them on the next render (it kept undoing
              the join trims: Skincare 2026-12-24, 4 renders lost per video).
  2. JOINS    a pause across a join of two clips: the end of the first and the start of the second are pulled in,
              leaving 0.07 s of air each side (0.14 s in all, under 0.2 s).
  3. INSIDE   a pause inside one clip (or across a split of the same clip): an edit.drop span cut out on camera, 0.07 s of
              air kept each side (owner 2026-12-24: "with pauses you can just trim", "Cut pauses, jumps OK").
  4. MERGE    drop spans of one clip that touch or overlap become one span (Joon 2026-12-24: one cut written 5 times,
              each a bit narrower than the silence, so the pause never went).
Reads edit/auto_report.json (pauses_left, caption_zones) and the last run's SEG lines in edit/auto_edit.log.
Backs up input/pack.json to input/pack.json.pausefix_<try> first. Exit 0 = pack changed (render again),
2 = nothing it can fix (Claude looks)."""
import json, os, re, shutil, sys
J = os.path.abspath(sys.argv[1]); AIR = 0.07; MAXGAP = 0.2
rep = json.load(open(f"{J}/edit/auto_report.json"))
# 2026-12-30: only a zone that runs to the end of the video (999) is the CTA; picture cards (skin videos) make zones too, and every pause after the first card was left in
import cta_zone; cta0 = cta_zone.start(J, rep)
P = [(float(t), float(d)) for t, d in rep.get("pauses_left") or [] if float(d) > MAXGAP and float(t) < cta0]
segs = []
for l in open(f"{J}/edit/auto_edit.log", encoding="utf-8", errors="replace"):
    m = re.match(r"\s*SEG (C\d+) ([\d.]+)-([\d.]+) at ([\d.]+) len ([\d.]+)", l)
    if m:
        c, *v = m.groups(); s, e, o, n = map(float, v)
        if segs and o < segs[-1][3]: segs = []   # a new run in the same log: keep only the last one
        segs.append((c, s, e, o, n))
if not P: print("PAUSEFIX nothing to fix (no pause over 0.2 s before the CTA)"); sys.exit(2)
if not segs: print("PAUSEFIX no SEG lines in edit/auto_edit.log: cannot map the pauses to clips"); sys.exit(2)
# 2027-01-01: crackling oil in a pause was read as soft words, so each try cut a few frames and the same pause (0.63 s) came back for 8 renders:
# the same pauses, no shorter, after the last try = stop, Claude looks at the sound and cuts the pause in one piece
lf = f"{J}/edit/pausefix_last.json"
try: old = json.load(open(lf))
except Exception: old = []
with open(lf, "w") as _f: json.dump(P, _f)
if old and len(old) == len(P) and all(abs(t - u) < 0.15 and d > e - 0.03 for (t, d), (u, e) in zip(P, old)):
    print("PAUSEFIX stuck: same pause(s) as after the last try, no shorter: " + ", ".join(f"{t:.1f}s ({d:.2f})" for t, d in P)); sys.exit(2)
pk = f"{J}/input/pack.json"; p = json.load(open(pk, encoding="utf-8")); ed = p.setdefault("edit", {})
tr = int(ed.get("pausefix_try", 0)) + 1; shutil.copy(pk, f"{pk}.pausefix_{tr}")
EA, SA, DR = ed.setdefault("end_at", {}), ed.setdefault("start_at", {}), ed.setdefault("drop", {})
k = lambda c: str(int(c[1:]))
import copy; EA0, SA0, DR0 = copy.deepcopy(EA), copy.deepcopy(SA), copy.deepcopy(DR); AT0 = copy.deepcopy(ed.get("auto_trim") or {})
first, last = {}, {}
for c, s, e, o, n in segs: first.setdefault(c, s); last[c] = e
for c in first: SA[k(c)] = round(first[c], 2); EA[k(c)] = round(last[c], 2)   # 1. freeze
log, miss = [], []
for t, d in P:
    j = next((i for i in range(len(segs) - 1) if t - 0.05 < segs[i + 1][3] < t + d + 0.05), None)
    if j is not None:
        X, Y = segs[j], segs[j + 1]; B = Y[3]; pre, post = max(0, B - t), max(0, t + d - B)
        cp, cq = max(0, pre - AIR), max(0, post - AIR)
        if X[0] != Y[0]:   # 2. join of two clips
            if cp > 0.005: EA[k(X[0])] = round(EA[k(X[0])] - cp, 2) if X[2] == last[X[0]] else EA[k(X[0])]
            if cq > 0.005: SA[k(Y[0])] = round(SA[k(Y[0])] + cq, 2) if Y[1] == first[Y[0]] else SA[k(Y[0])]
            if X[2] != last[X[0]] and cp > 0.005: DR.setdefault(k(X[0]), []).append([round(X[2] - cp, 2), round(X[2], 2)])
            if Y[1] != first[Y[0]] and cq > 0.005: DR.setdefault(k(Y[0]), []).append([round(Y[1], 2), round(Y[1] + cq, 2)])
            log.append(f"{t:.2f}s join {X[0]}/{Y[0]} -{cp:.2f}/-{cq:.2f}")
        else:              # 3. split inside one clip
            DR.setdefault(k(X[0]), []).append([round(X[2] - cp, 2), round(Y[1] + cq, 2)]); log.append(f"{t:.2f}s split {X[0]}")
        continue
    x = next((x for x in segs if x[3] <= t < x[3] + x[4]), None)
    if not x: miss.append(f"{t:.2f}s"); continue
    c, s, e, o, n = x; a, b = round(s + (t - o) + AIR, 2), round(s + (t + d - o) - AIR, 2)
    if b - a > 0.02: DR.setdefault(k(c), []).append([a, b]); log.append(f"{t:.2f}s in {c} {a}-{b}")
# 2026-12-25: never cut a soft word ("doctor [first]", "for you to [try]"): this try's own trims go round every script word
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import voice_cut as VC
# 2026-12-25: auto_edit rounds every cut to a whole frame; a cut a hair short was rounded back, so the same 0.02 s came back on
# every try. New cuts are widened to the next whole frame here (at most 0.04 s, the words are guarded below).
import math; FPS = 24; dn = lambda x: math.floor(x * FPS + 1e-6) / FPS; up = lambda x: math.ceil(x * FPS - 1e-6) / FPS
for q in EA:
    if EA0.get(q) is not None and EA[q] < float(EA0[q]) - 0.004: EA[q] = round(dn(EA[q]), 3)
for q in SA:
    if SA0.get(q) is not None and SA[q] > float(SA0[q]) + 0.004: SA[q] = round(up(SA[q]), 3)
for q in DR: DR[q] = [z if z in DR0.get(q, []) else [round(dn(float(z[0])), 3), round(up(float(z[1])), 3)] for z in DR[q]]
W = VC.words(J); LN = {int(c["n"]): c.get("line", "") for c in p["clips"]}
for c in first:
    f = VC.take(J, int(c[1:]), p)
    if not f: continue
    bl = VC.word_blobs(f, VC.script_words(W.get(int(c[1:]), []), LN.get(int(c[1:]), ""))); q = k(c)
    ns, ne = VC.guard_edges(SA[q], EA[q], bl, len(VC.level(f)) / 100)
    # 2026-12-26: the freeze rounds a hand-set 1.292 to 1.29; that is still the hand's edge, not a new trim (room hiss pulled it out to 3.1)
    near = lambda x, y: x is not None and abs(float(x) - float(y)) < 0.011
    if not near(SA0.get(q), SA[q]) and (ns != SA[q]): log.append(f"{c} start kept off a word {SA[q]} -> {ns}"); SA[q] = round(ns, 2)
    # 2026-12-31: an end set by hand and measured (edit.pre_ok "VOICE C14") may still be trimmed, but never goes back out: the leftover noise behind the last word came back twice
    if ne > EA[q] and EA0.get(q) is not None and f"VOICE {c}" in p.get("edit", {}).get("pre_ok", {}): ne = EA[q]
    if not near(EA0.get(q), EA[q]) and (ne != EA[q]): log.append(f"{c} end kept off a word {EA[q]} -> {ne}"); EA[q] = round(ne, 2)
    if q in DR:
        DR[q] = [list(z) for sp in DR[q] for z in ([sp] if sp in DR0.get(q, []) else VC.guard_cut(sp[0], sp[1], bl))]
        if not DR[q]: del DR[q]
# 2026-12-25: a word's last "s" that stands alone after a tiny gap ("Grape-s", "thi-s") reads as silence: the gap in front of it is
# closed (the sound itself stays), so it belongs to the word again
for t, d in P:
    for c, s, e, o, n in segs:
        x, y = max(t, o), min(t + d, o + n)
        if y - x < 0.05: continue
        f = VC.take(J, int(c[1:]), p); a, b = s + x - o, s + y - o
        if not f: continue
        for u, v in VC.word_blobs(f, VC.script_words(W.get(int(c[1:]), []), LN.get(int(c[1:]), ""))):
            if a + 0.05 < u < b and a > s + 0.02:
                g0, g1 = round(up(a + 0.01), 3), round(up(u - 0.015), 3)   # a = end of the sound before this gap
                if g1 > g0 and [g0, g1] not in DR.get(k(c), []): DR.setdefault(k(c), []).append([g0, g1]); log.append(f"{t:.2f}s gap before the end of a word closed in {c} {g0}-{g1}")
            if u >= b: break
            a = max(a, v)
# 2026-12-25: a pause a hair over the limit that is all inside a word (the closed lips of "s-kin", "c-alled"): only the quietest
# frames go, as few as needed, and only where the sound is near silence. A pause something above already shortened is left alone.
for t, d in P:
    if d > MAXGAP + 0.13: continue
    parts = [(c, s + max(t, o) - o, s + min(t + d, o + n) - o, s, e) for c, s, e, o, n in segs if min(t + d, o + n) - max(t, o) > 0.03]
    # how much this try already takes out of this pause (a guarded cut often comes back as a sliver that changes nothing)
    cov = lambda D, c, a, b: sum(any(float(z[0]) <= u / 100 < float(z[1]) for z in D.get(k(c), [])) for u in range(round(a * 100), round(b * 100))) / 100
    gone = sum(cov(DR, c, a, b) - cov(DR0, c, a, b) + (max(0, min(b, SA[k(c)]) - a) if s == first[c] else 0) + (max(0, b - max(a, EA[k(c)])) if e == last[c] else 0) for c, a, b, s, e in parts)
    need = d - MAXGAP + 0.015 - gone
    if need <= 0.005: continue
    cand = []
    for c, a, b, s, e in parts:
        f = VC.take(J, int(c[1:]), p)
        if not f: continue
        r = VC.level(f); top = sorted(r)[int(len(r) * .99)]
        ws_ = VC.script_words(W.get(int(c[1:]), []), LN.get(int(c[1:]), "")); soft = VC.edge_hiss(f, ws_, VC.voice_blobs(f, ws_))   # 2026-12-28: a soft "s" is not a pause
        for i in range(math.ceil((max(a, s) - 0.012) * FPS), int((min(b, e) + 0.012) * FPS)):
            x, y = i / FPS, (i + 1) / FPS; v = max(r[int(x * 100):int(y * 100) + 1] or [0]) - top
            if v < -16 and not cov(DR, c, x, y) and not any(min(y, w) - max(x, u) > 0.012 for u, w in soft): cand.append((v, c, x, y, s, e))
    for v, c, x, y, s, e in sorted(cand)[:math.ceil(need * FPS)]:
        # a quiet frame on the very start or end of a clip moves that edge; anywhere else it is cut out
        if s == first[c] and x < s + 0.03: SA[k(c)] = round(max(SA[k(c)], y), 3); log.append(f"{t:.2f}s quiet frame off the start of {c} {y:.3f}"); continue
        if e == last[c] and y > e - 0.03: EA[k(c)] = round(min(EA[k(c)], x), 3); log.append(f"{t:.2f}s quiet frame off the end of {c} {x:.3f}"); continue
        DR.setdefault(k(c), []).append([round(x, 3), round(y, 3)]); log.append(f"{t:.2f}s quiet frame cut in {c} {x:.3f}-{y:.3f}")
if (EA, SA, DR) == (EA0, SA0, DR0): print("PAUSEFIX nothing to fix (what is left is a soft word, not a pause)"); sys.exit(2)
for c, spans in list(DR.items()):   # 4. merge
    out = []
    for a, b in sorted((float(a), float(b)) for a, b in spans):
        if out and a <= out[-1][1] + 0.02: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    DR[c] = [[round(a, 3), round(b, 3)] for a, b in out]
ed["auto_trim"] = {"end": [], "start": []}; ed["pausefix_try"] = tr
json.dump(p, open(pk + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(pk + ".tmp", pk)
print(f"PAUSEFIX try {tr}: {len(log)} pause(s) cut, every clip edge frozen" + (f", NOT FOUND {', '.join(miss)}" if miss else ""))
for l in log: print("  " + l)
sys.exit(0 if log else 2)

"""Shorten given pauses (output time start, length) in a plan to TARGET seconds by removing the
centred interval [mid-cut/2, mid+cut/2] from whatever segments it overlaps (never outside the pause).
Usage: python trim_pauses.py plan.json target t1:d1 t2:d2 ..."""
import json, sys
f, target = sys.argv[1], float(sys.argv[2])
items = [tuple(map(float, a.split(":"))) for a in sys.argv[3:]]
P = json.load(open(f, encoding="utf-8")); L = P["plan"]
def table():
    o, rows = 0.0, []
    for i, s in enumerate(L):
        d = (s["e"] - s["s"]) / s.get("spd", 1.0); rows.append((i, o, o + d)); o += d
    return rows
for t0, d in sorted(items, reverse=True):          # from the end so earlier times stay valid
    cut = d - target
    if cut <= 0.02: continue
    mid = t0 + d / 2; r0, r1 = mid - cut / 2, mid + cut / 2
    ops = []
    for i, a, b in table():
        lo, hi = max(a, r0), min(b, r1)
        if hi - lo <= 0.005: continue
        ops.append((i, a, b, lo, hi))
    for i, a, b, lo, hi in reversed(ops):
        s = L[i]; sp = s.get("spd", 1.0)
        x0 = s["s"] + (lo - a) * sp; x1 = s["s"] + (hi - a) * sp
        if lo <= a + 0.005 and hi >= b - 0.005:
            print(f"{t0}: drop seg {i}"); L.pop(i)
        elif lo <= a + 0.005:
            s["s"] = round(x1, 3); print(f"{t0}: seg {i} clip {s['clip']} start -> {s['s']}")
        elif hi >= b - 0.005:
            s["e"] = round(x0, 3); print(f"{t0}: seg {i} clip {s['clip']} end -> {s['e']}")
        else:
            n = dict(s); n["s"] = round(x1, 3); s["e"] = round(x0, 3); n["jcut"] = s.get("jcut", 0); s["jcut"] = 0.0
            L.insert(i + 1, n); print(f"{t0}: seg {i} clip {s['clip']} split {x0:.2f}-{x1:.2f}")
json.dump(P, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

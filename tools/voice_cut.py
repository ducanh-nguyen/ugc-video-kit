#!/usr/bin/env python3
"""voice_cut.py JOBDIR... : did the edit throw away a spoken word? (2026-12-25: pausefix cut the soft last word of a line,
"check with your doctor [first]", "for you to [try]", "wash your [face]"; the pause meter had heard it as silence and
SCRIPT_OK allows one missing word.)
word_blobs() = the stretches of real sound in a clip that belong to a word the speech recognition heard in the RAW clip.
A breath belongs to no word, so it may still be cut. Used by pausefix.py (never cut into these) and by bin/finalize (check).
Prints VOICE_CUT_OK or VOICE_CUT <clip> lines; exit 1 when a word was cut."""
import array, functools, json, math, os, re, subprocess, sys, glob
LEAST = 0.05   # s of a word's sound that may be lost before it counts (a fading vowel tail)

def take(job, n, pack):
    c = next((c for c in pack["clips"] if int(c["n"]) == n), {}); d = f"{job}/clips"
    if c.get("take") == "r1": return f"{d}/C{n:02d}.mp4"
    if re.match(r"r\d+$", c.get("take") or ""): return f"{d}/C{n:02d}_{c['take']}.mp4"
    if c.get("take"): return f"{d}/{c['take']}" + ("" if c["take"].endswith(".mp4") else ".mp4")
    fs = glob.glob(f"{d}/C{n:02d}.mp4") + glob.glob(f"{d}/C{n:02d}_r*.mp4")
    return max(fs, key=lambda x: int((re.search(r"_r(\d+)", x) or [0, 0])[1])) if fs else None

@functools.lru_cache(None)
def level(f):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-af", "highpass=f=120", "-f", "s16le", "-"], capture_output=True).stdout
    a = array.array("h", b[:len(b) // 2 * 2])
    return [20 * math.log10(max(1, math.sqrt(sum(x * x for x in a[i:i + 160]) / 160)) / 32768) for i in range(0, len(a) - 160, 160)]

def words(job):
    """{clip number: [(word, first s, last s)]} in the raw clip's own time"""
    p = json.load(open(f"{job}/edit/plan.json", encoding="utf-8")); o = f"{job}/edit/plan.json.orig"
    if os.path.exists(o): p = json.load(open(o, encoding="utf-8"))
    off, t0 = {}, 0.0
    for s in p["plan"]: off[s["clip"]] = t0 - s["s"]; t0 += s["e"] - s["s"]
    W = {}
    for w in p["words"]:
        if w["clip"] in off: W.setdefault(int(w["clip"][1:]), []).append((w["w"], w["t"] - off[w["clip"]], w["l"] - off[w["clip"]]))
    return W

def script_words(ws, line):
    """only the heard words that stand for script words: an ad-lib or a repeat is not protected, it may be cut"""
    import difflib
    nz = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
    S = [nz(x) for x in re.split(r"[\s-]+", line) if nz(x)]; H = [nz(w[0]) for w in ws]; ok = set()
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, S, H, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and b1 - b0 <= a1 - a0 + 1): ok.update(range(b0, b1))
    return [w for i, w in enumerate(ws) if i in ok]

def guard_edges(s, e, blobs, dur):
    """clip start/end moved out over a spoken word they would cut"""
    for a, b in blobs:
        if b > e + 0.03 and lost([(e, dur)], [(a, b)]): e = min(dur - 0.03, max(e, b + 0.03))
        if a < s - 0.03 and lost([(0, s)], [(a, b)]): s = max(0.0, min(s, a - 0.04))
    return round(s, 3), round(e, 3)

def guard_cut(a, b, blobs, air=0.02):
    """a cut a-b with every spoken word inside it (and 0.02 s round it) left in: list of what may still go"""
    out = [(a, b)]
    for p, q in blobs:
        if min(b, q) - max(a, p) <= 0.03: continue
        nx = []
        for x, y in out:
            if q + air <= x or p - air >= y: nx.append((x, y)); continue
            if p - air - x > 0.05: nx.append((x, p - air))
            if y - q - air > 0.05: nx.append((q + air, y))
        out = nx
    return [(round(x, 3), round(y, 3)) for x, y in out]

def quiet_runs(r, a, b, top, under=10):
    """stretches inside a sound a-b that are much softer than the clip's voice: [(start, end, loudest)]"""
    out, i, n = [], int(a * 100), min(int(b * 100), len(r))
    env = lambda k: max(r[max(0, k - 2):k + 3])
    while i < n:
        if env(i) < top - under:
            j = i
            while j < n and env(j) < top - under: j += 1
            if j - i >= 5: out.append((i / 100, j / 100, max(r[i:j])))
            i = j
        else: i += 1
    return out

def says(run, ws):
    """a word begins inside this quiet stretch: it is a softly spoken word, not a fading tail or an echo"""
    return any(run[0] - 0.02 <= w[1] <= run[1] - 0.04 for w in ws)

def lift(f, s, e, blobs, ws=()):
    """ffmpeg volume filters that bring a softly spoken word up to a clear level (max 12 dB). Echoes and tails stay as they are."""
    r = level(f); out = ""
    if not r: return out
    top = sorted(r)[int(len(r) * .99)]
    for a, b in blobs:
        if any(b < x < b + 0.12 for x, _ in blobs): continue   # speech goes on: left exactly as recorded
        runs = [q for q in quiet_runs(r, a, b, top, 7) if q[1] >= b - 0.03 and says(q, ws)]   # only at the end of a phrase, never inside running speech
        if not runs: runs = [(a, b, max(r[int(a * 100):int(b * 100) + 1] or [top]))]
        for p, q, m in runs:
            x, y = max(p, s), min(q, e)
            g = min(12.0 if q - p >= 0.1 else 8.0, top - 5 - m)
            if y - x >= 0.04 and g > 1.5: out += f"volume=volume={g:.1f}dB:enable='between(t,{x - s:.3f},{y - s:.3f})',"
    return out

def word_blobs(f, ws):
    r = level(f)
    if not r or not ws: return []
    th = sorted(r)[int(len(r) * .9)] - 20; out, i = [], 0
    while i < len(r):
        if r[i] > th:
            j = i
            while j < len(r) and (r[j] > th or (j + 1 < len(r) and r[j + 1] > th)): j += 1
            if j - i >= 4: out.append([i / 100, j / 100])
            i = j
        else: i += 1
    keep, last = [], None; top = sorted(r)[int(len(r) * .99)]
    for a, b in out:
        # the blob holds a word's time, or it is the rest of a word ("fir-st"): under 0.16 s after a blob that does
        loud = max(r[int(a * 100):int(b * 100) + 1]) > top - 16   # a word's END may be a guess of the speech recognition: room noise is not speech
        hit = any(a - 0.10 <= t <= b + 0.02 or (loud and a - 0.02 <= l <= b + 0.02) for _, t, l in ws)
        if hit or (last is not None and a - last < 0.16 and b - a < 0.22): keep.append((a, b)); last = b
    # a fading tail or breath at the edge of a sound (no word begins in it) is protected for its first 0.07 s only
    top = sorted(r)[int(len(r) * .99)]; out = []; hush = sorted(r)[int(len(r) * .1)] + 12   # under this = the room, not a voice
    for a, b in keep:
        if b - a > 0.07 and max(r[int(a * 100):int(b * 100) + 1]) < top - 16 and not says((a, b), ws): b = a + 0.07   # a hissing "s" that only fades
        q = quiet_runs(r, a, b, top, 14)
        if q and q[-1][1] >= b - 0.02 and q[-1][0] > a + 0.05 and (q[-1][2] < hush or not says(q[-1], ws)): b = min(b, q[-1][0] + 0.07)
        if q and q[0][0] <= a + 0.02 and q[0][1] < b - 0.05 and (q[0][2] < hush or not says(q[0], [w for w in ws if w[2] <= q[0][1]])): a = max(a, q[0][1] - 0.10)
        if 0.071 < b - a < 0.12 and max(r[int(a * 100):int(b * 100) + 1]) < top - 12 and not says((a, b), ws): continue
        out.append((a, b))
    return out

def lost(spans, blobs):
    """[(blob start, blob end, seconds lost)] for removed spans"""
    out = []
    for a, b in blobs:
        x = sum(max(0, min(b, q) - max(a, p)) for p, q in spans)
        if x > LEAST and x > 0.35 * (b - a) or x > 0.12: out.append((a, b, x))
    return out

def merge(spans):
    out = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out

def check(job):
    job = os.path.abspath(job); pack = json.load(open(f"{job}/input/pack.json", encoding="utf-8")); W = words(job)
    kept = {}; lines = {int(c["n"]): c.get("line", "") for c in pack["clips"]}
    for l in open(f"{job}/edit/auto_edit.log", encoding="utf-8", errors="replace"):
        m = re.match(r"\s*SEG C(\d+) ([\d.]+)-([\d.]+) at ([\d.]+)", l)
        if m:
            if float(m[4]) < 0.005: kept = {}
            kept.setdefault(int(m[1]), []).append((float(m[2]), float(m[3])))
    bad = 0; skip = {int(c["n"]) for c in pack["clips"] if c.get("allow_cut_words")}
    for n, ks in sorted(kept.items()):
        f = take(job, n, pack)
        if not f or n in skip: continue
        ks.sort(); end = len(level(f)) / 100
        spans = merge([(0, ks[0][0]), (ks[-1][1], end)] + [(ks[i][1], ks[i + 1][0]) for i in range(len(ks) - 1)])
        for a, b, x in lost(spans, word_blobs(f, script_words(W.get(n, []), lines.get(n, "")))):
            if x < 0.09: continue      # the fading tail of a sound, nobody hears it
            w = [w for w, t, l in W[n] if a - 0.10 <= t <= b + 0.02] or ["(end of a word)"]
            bad += 1; print(f"VOICE_CUT C{n:02d} {a:.2f}-{b:.2f}s: {x:.2f} s of \"{' '.join(w)}\" thrown away")
    if not bad: print("VOICE_CUT_OK")
    return bad

if __name__ == "__main__":
    sys.exit(1 if sum(check(j) for j in sys.argv[1:]) else 0)

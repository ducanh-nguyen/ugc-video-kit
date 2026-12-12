"""Align Parakeet words to the script, decide cuts, write per-video plan + subtitle (.ass).
Usage: python -I plan_cuts.py <root> <asr.json> <outdir>"""
import json, os, re, sys, wave, difflib
import numpy as np

ROOT, ASR, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
asr = json.load(open(ASR, encoding="utf-8"))

# ---------- script ----------
_sp = os.path.join(ROOT, "Script.txt")
if not os.path.exists(_sp): _sp = os.path.join(os.path.dirname(os.path.abspath(ASR)), "Script.txt")   # no user script -> _work/Script.txt written from the clean takes
raw = open(_sp, encoding="utf-8").read()
raw = re.sub(r"(?m)^\s*[—–-]{3,}\s*$", "", raw)          # separator lines "------" between scenes
raw = re.sub(r"([a-z][.?!])([A-Z])", lambda m: m.group(1) + " " + m.group(2), raw)   # "syrup.Then" -> "syrup. Then"
blocks = re.split(r"(?m)^Script\s+(\d+)\s*$", raw)
SCRIPTS = {}
for i in range(1, len(blocks), 2):
    txt = re.sub(r"\[[^\]]*\]", " ", blocks[i + 1]).replace("\t", "")
    SCRIPTS[int(blocks[i])] = " ".join(txt.split())

NUM = {"fibre": "fiber"}
def norm(w):
    w = w.lower().replace("’", "'").replace("‘", "'")
    w = re.sub(r"[^a-z0-9']", "", w)
    return NUM.get(w, w)

def script_words(n):
    out = []
    for w in SCRIPTS[n].split():
        parts = w.split("-") if re.search(r"[a-z]-[a-z]", w, re.I) and not w.lower().startswith("pea-") else [w]
        for k, p in enumerate(parts):
            disp = p if k == len(parts) - 1 else p  # keep display
            out.append((disp if len(parts) == 1 else w if k == 0 else "", norm(p)))
    # rebuild display: hyphenated word shown once on its first part
    res = []
    for disp, nw in out:
        res.append({"disp": disp, "n": nw})
    return res

# ---------- per clip words ----------
def clip_words(key):
    v = asr[key]
    words = []
    for tok, t in zip(v["tokens"], v["timestamps"]):
        if tok.strip() in {".", ",", "?", "!"}:
            if words: words[-1]["txt"] += tok.strip()
            continue
        if tok.startswith((" ", "▁")) or not words:
            words.append({"txt": tok.strip().lstrip("▁"), "s": t, "last": t})
        else:
            words[-1]["txt"] += tok
            words[-1]["last"] = t
    words = [w for w in words if norm(w["txt"])]
    return words, v["dur"]

def envelope(path, strict=False):
    with wave.open(path) as f:
        sr = f.getframerate(); a = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    hop = int(sr * 0.01); win = hop * 2
    n = max(1, (len(a) - win) // hop + 1)
    rms = np.array([np.sqrt(np.mean(a[i*hop:i*hop+win] ** 2) + 1e-12) for i in range(n)])
    db = 20 * np.log10(rms)
    floor, peak = np.percentile(db, 10), np.percentile(db, 99)
    thr = max(floor + 14, peak - 28) if strict else max(floor + 10, peak - 32)
    return db > thr  # voiced per 10 ms frame

def voiced_end(vo, t, limit):
    i = int(t * 100)
    lim = min(int(limit * 100), len(vo) - 1)
    quiet = 0
    while i < lim:
        quiet = quiet + 1 if not vo[i] else 0
        if quiet >= 8: return (i - quiet + 1) / 100
        i += 1
    return lim / 100

def voiced_start(vo, t, limit):
    i = min(int(t * 100), len(vo) - 1); lo = max(0, int(limit * 100)); quiet = 0
    while i > lo:
        quiet = quiet + 1 if not vo[i] else 0
        if quiet >= 6: return (i + quiet) / 100
        i -= 1
    return lo / 100

def silences(vo, a, b, min_len=0.30):
    out, i0 = [], None
    for i in range(int(a * 100), int(b * 100)):
        if i >= len(vo): break
        if not vo[i]:
            i0 = i if i0 is None else i0
        else:
            if i0 is not None and (i - i0) / 100 >= min_len: out.append((i0 / 100, i / 100))
            i0 = None
    return out

# ---------- videos ----------
# Ame7-Sc1 clip 3 repeats the end of clip 2 ("Pour a ladle ... each side") -> user rule: cut the LATER duplicate
VIDEOS = [("Ame7 - Sc1", 1, ["3"]), ("Ame7 - Sc2", 2, []), ("Ame7 - Sc3", 3, []),
          ("Ame9 - Sc1", 1, []), ("Ame9 - Sc2", 2, []), ("Ame9 - Sc3", 3, [])]
HEAD, TAIL, KEEP_SIL = 0.08, 0.25, 0.15
SLOW_WPS = 2.5   # 2026-11-14: 2.8 sped up too many clips (6/10 in Ame7-Sc2); user keeps 1.0x unless clearly slow
END_TAIL = 0.18  # 2026-11-14: video ends 0.1-0.3 s after the last word

report = {}
for item in VIDEOS:
    vdir, sn, skip = item[:3]
    order = item[3] if len(item) > 3 else None      # optional explicit clip order when the numbering != script order
    vid = vdir.replace(" ", "")
    names = [f[:-4] for f in os.listdir(os.path.join(ROOT, vdir)) if f.endswith(".mp4") and re.match(r"\d", f)]
    xdir = os.path.join(os.path.dirname(ASR), "extra", vdir)
    if os.path.isdir(xdir): names += [f[:-4] for f in os.listdir(xdir) if f.endswith(".mp4")]
    files = sorted(names, key=lambda x: (int(re.match(r"\d+", x).group()), x))
    files = [f for f in files if f not in skip]
    if order: files = [f for f in order if f in files] + [f for f in files if f not in order]
    seq = []  # all asr words with clip ref
    for f in files:
        ws, dur = clip_words(f"{vid}_{f}.wav")
        for i, w in enumerate(ws):
            seq.append(dict(w, clip=f, idx=i, n=norm(w["txt"]), keep=False, script=None))
    sw = script_words(sn)
    sm = difflib.SequenceMatcher(a=[w["n"] for w in sw], b=[w["n"] for w in seq], autojunk=False)
    issues = []
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == "equal":
            for k in range(b2 - b1):
                seq[b1 + k]["keep"] = True; seq[b1 + k]["script"] = sw[a1 + k]["disp"]
        elif op == "replace" and (b2 - b1) <= 2 and (a2 - a1) >= 5:
            issues.append(f"Cắt chữ thừa '{' '.join(w['txt'] for w in seq[b1:b2])}' (clip {seq[b1]['clip']})")
            issues.append(f"⚠ THIẾU: '{' '.join(w['disp'] for w in sw[a1:a2])}' (clip {seq[b1]['clip']})")
        elif op == "replace":
            for k in range(b2 - b1):
                seq[b1 + k]["keep"] = True
                seq[b1 + k]["script"] = sw[a1 + k]["disp"] if a1 + k < a2 else ""
            if (a2 - a1) > (b2 - b1):
                for k in range(b2 - b1, a2 - a1): seq[b2 - 1]["script"] += " " + sw[a1 + k]["disp"]
            issues.append(f"KHÁC SCRIPT: nói '{' '.join(w['txt'] for w in seq[b1:b2])}' ↔ script '{' '.join(w['disp'] for w in sw[a1:a2])}' (clip {seq[b1]['clip']})")
        elif op == "insert":
            ins = seq[b1:b2]
            n = b2 - b1
            prev = seq[b1 - n:b1] if b1 - n >= 0 else []
            if prev and [w["n"] for w in prev] == [w["n"] for w in ins] and all(w["clip"] == ins[0]["clip"] for w in prev + ins):
                # user rule (2026-11-13): when a line is said twice, keep the FIRST copy and cut the later one
                issues.append(f"Cắt đoạn nói lặp phía sau '{' '.join(w['txt'] for w in ins)}' (clip {ins[0]['clip']})")
            else:
                issues.append(f"Cắt chữ thừa '{' '.join(w['txt'] for w in ins)}' (clip {ins[0]['clip']})")
        elif op == "delete":
            issues.append(f"⚠ THIẾU: '{' '.join(w['disp'] for w in sw[a1:a2])}' (sau clip {seq[b1-1]['clip'] if b1 else '-'})")
    # hyphen display fix: second part of a hyphenated word shows nothing
    # ---------- segments ----------
    plan, t_out, subs_words, cdata = [], 0.0, [], []
    for f in files:
        key = f"{vid}_{f}.wav"
        vo = envelope(os.path.join(os.path.dirname(ASR), "wav", key)); dur = asr[key]["dur"]
        ws = [w for w in seq if w["clip"] == f]
        kept = [w for w in ws if w["keep"]]
        if not kept: continue
        # word ends
        for i, w in enumerate(ws):
            nxt = ws[i + 1]["s"] if i + 1 < len(ws) else dur
            w["e"] = voiced_end(vo, w["last"] + 0.08, min(nxt, w["last"] + 0.9))
        # groups of consecutive kept words
        groups, cur = [], []
        for w in ws:
            if w["keep"]: cur.append(w)
            elif cur: groups.append(cur); cur = []
        if cur: groups.append(cur)
        segs = []
        cap_end = dur
        tail_cut = [w for w in ws if not w["keep"] and w["s"] > groups[-1][-1]["s"]]
        if tail_cut: cap_end = tail_cut[0]["s"] - 0.03
        v0 = voiced_start(vo, groups[0][0]["s"], groups[0][0]["s"] - 0.35)
        v1 = groups[-1][-1]["e"]
        for gi, g in enumerate(groups):
            a = voiced_start(vo, g[0]["s"], g[0]["s"] - 0.35) - (HEAD if gi == 0 else 0.04)
            prev_cut = [w for w in ws if not w["keep"] and w["s"] < g[0]["s"]]
            if prev_cut: a = max(a, prev_cut[-1]["e"] + 0.02)
            b = g[-1]["e"] + (TAIL if gi == len(groups) - 1 else 0.05)
            nxt_cut = [w for w in ws if not w["keep"] and w["s"] > g[-1]["s"]]
            if nxt_cut: b = min(b, nxt_cut[0]["s"] - 0.03) if gi < len(groups) - 1 else min(b, nxt_cut[0]["s"] - 0.03)
            a, b = max(0.0, a), min(dur, b)
            # compress inner silences
            cuts = []
            for w1, w2 in zip(g, g[1:]):   # only between words, never inside one
                ns = voiced_start(vo, w2["s"], w1["e"])
                if False:
                    cuts.append((w1["e"] + 0.05, ns - 0.05))
            pos = a
            for c0, c1 in cuts:
                if c1 - c0 > 0.05: segs.append((pos, c0)); pos = c1
            segs.append((pos, b))
        spoken = sum(b - a for a, b in segs) - HEAD - TAIL
        rate = len(kept) / max(spoken, 0.3)
        spd = 1.10 if rate < SLOW_WPS else 1.0   # user rule: slow / broken delivery -> 1.1x, otherwise untouched
        vo2 = envelope(os.path.join(os.path.dirname(ASR), "wav", key), strict=True)
        def s_end(w, lim):   # strict speech end, never earlier than 0.2 s after the word's last token
            return max(w["last"] + 0.20, voiced_end(vo2, w["last"] + 0.08, lim))
        zones = []
        for w, n in zip(kept, kept[1:]):
            if n["idx"] != w["idx"] + 1: continue
            z0 = s_end(w, n["s"]); z1 = n["s"] - 0.06
            if z1 - z0 > 0.30: zones.append((z0, z1))
        rate = len(kept) / max(spoken - sum(z1 - z0 - 0.25 for z0, z1 in zones), 0.3)   # judge speed AFTER pauses are trimmed
        spd = 1.10 if rate < SLOW_WPS else 1.0
        v0 = min(groups[0][0]["s"] - 0.03, voiced_start(vo2, groups[0][0]["s"], groups[0][0]["s"] - 0.35))
        v1 = s_end(groups[-1][-1], min(dur, groups[-1][-1]["last"] + 0.9))
        cdata.append({"zones": zones, "jcut": False, "spd": round(spd, 3), "rate": round(rate, 2), "f": f, "segs": [list(x) for x in segs], "kept": kept, "v0": v0, "v1": v1, "cap": cap_end})
    # ---------- scene gap ~0.25 s: tail ~0.17 + head <=0.08; J-cut where the sentence continues ----------
    gaps = []
    for k, (A, B) in enumerate(zip(cdata, cdata[1:])):
        last_disp = [w["script"] for w in A["kept"] if w["script"]][-1].strip()
        A["jcut"] = not re.search(r"[.?!]$", last_disp)
        tail_t, head_t = (0.12, 0.06) if A["jcut"] else (0.17, 0.08)
        B["segs"][0][0] = max(0.0, B["v0"] - head_t)
        head = B["v0"] - B["segs"][0][0]
        A["segs"][-1][1] = min(A["v1"] + tail_t, A["cap"])
        tail = A["segs"][-1][1] - A["v1"]
        gaps.append(round(tail + head, 2))
    if cdata:
        cdata[0]["segs"][0][0] = max(0.0, cdata[0]["v0"] - 0.08)
        cdata[-1]["segs"][-1][1] = min(cdata[-1]["v1"] + END_TAIL, cdata[-1]["cap"])
    # ---------- cap any pause still inside a segment at ~0.3 s (strict envelope) ----------
    for c in cdata:   # pauses between words inside a clip -> 0.25 s
        new = []
        for s0, s1 in c["segs"]:
            pos = s0
            for z0, z1 in c["zones"]:
                if z0 >= pos + 0.05 and z1 <= s1 - 0.05:
                    new.append([pos, z0 + 0.10]); pos = z1 - 0.15
            new.append([pos, s1])
        c["segs"] = [x for x in new if x[1] - x[0] > 0.04]
    report_gaps = gaps
    for ci, c in enumerate(cdata):
        f, kept = c["f"], c["kept"]
        for si, (s0, s1) in enumerate(c["segs"]):
            sp = c["spd"]
            jl = 0.2 if (c["jcut"] and si == len(c["segs"]) - 1) else 0.0
            plan.append({"clip": f, "s": round(s0, 3), "e": round(s1, 3), "out": round(t_out, 3), "spd": sp, "jcut": jl})
            for w in kept:
                if s0 <= w["s"] < s1 and w["script"]:
                    subs_words.append({"t": round(t_out + (w["s"] - s0) / sp, 3), "e": round(t_out + (min(w["e"], s1) - s0) / sp, 3),
                                       "l": round(t_out + (min(w["last"], s1) - s0) / sp, 3), "seg0": round(t_out, 3), "w": w["script"]})
            t_out += (s1 - s0) / sp
    json.dump({"video": vdir, "plan": plan, "words": subs_words, "dur": t_out, "issues": issues},
              open(os.path.join(OUT, vid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    report[vdir] = (round(t_out, 1), issues + [f"khoảng nghỉ giữa scene: {report_gaps}", "J-cut sau: " + " ".join(c["f"] for c in cdata if c["jcut"]), "tăng tốc: " + " ".join(f"{c['f']}:{c['rate']}w/s→x{c['spd']}" for c in cdata if c["spd"] > 1.0)])

for k, (d, iss) in report.items():
    print(f"\n== {k}: {d}s")
    for x in iss: print("   ", x)

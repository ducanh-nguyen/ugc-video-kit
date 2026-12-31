"""Automatic final edit (batch mode): no hand-written edit script per job.

    python tools/auto_edit.py "jobs/<job>" [--captions] [--grain 3] [--name greek-carrot-fries]

Reads the job's input/pack.json. Its "edit" section (copied from the template) says where each cutaway goes, by
script word; its "captions" section says which words are serif and where captions sit over the product.
Steps, all automatic:
  1. takes\\Cnn.mp4 = the latest take of every clip (or the take named in the clip's "take" field)
  2. plan: one whole talking clip per line, word timings (kit_plan.py), dead space trimmed at the edges only
     (refine.py --edges-only): never a cut inside a shot
  3. tight pacing: pauses over 0.25 s inside a talking clip are shortened to 0.18 s (joins: 0.16 s, 0.20 s after . ? !), and a cutaway always starts 3 frames before
     each one (a cue cutaway moved there, or a filler from the pool), so there is no jump cut
  4. every join between two talking clips made from the same photo is covered by a cutaway
  5. render: Flow's 1080p takes with --hd (default in reedit.sh / finalize; 720p take + lanczos for any clip Flow refused), 1080x1920, light grain, 60 fps (repeated frames, no AI frames), ~18 Mbps,
     loudness -14 LUFS, then a separate limiter pass (ceiling 0.66)
  6. QC report: length, loudness, true peak, pauses left, the words heard vs the script
  7. --captions: Cove captions (numbers as digits like the script; moved off the product by the caption zones),
     burned with the Cove fonts (absolute fontsdir, checked) into final\\<name>_1080p60_captions.mp4
Writes edit\\auto_report.json. Run it with the kit's Python; ffmpeg must be on PATH.
"""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys, time, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import enc
TCC = os.path.join(HERE, "talking-clip-cut"); PY = sys.executable
FPS, LEAD = 24, 0.125
# tight pacing (user reference 3.mp4, 2026-12-08: no pause over ~0.3 s, median 0.16 s): every pause over MAXP inside a
# talking clip is shortened to KEEP under a cutaway; pauses at joins are trimmed to JOIN_IN / JOIN_END (after . ? !)
MAXP, KEEP, JOIN_IN, JOIN_END = 0.20, 0.18, 0.16, 0.20
DEADSPACE = 0.20   # owner 2026-12-24: no silence over 0.2 s anywhere (plain mode too, on camera and under overlays)
MIN_BACK = 1.2  # the speaker never shows for less than this between two overlays (no flashes)
MAXP_CTA = 0.6   # CTA: fewer cutaways so viewers stay on the speaker and the book (user, 2026-12-08)


def sh(args, cwd=None):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=cwd)
    if r.returncode: sys.exit(f"FAILED: {' '.join(map(str, args))[:300]}\n{(r.stderr or r.stdout)[-3000:]}")
    return r.stdout + r.stderr


def cached(E, kind, key_parts, out_file, run):
    """Speech-recognition cache (user, 2026-12-08: re-edits were slow): when the inputs are byte-for-byte the same as
    last time, copy the saved result instead of running ASR again. key_parts = strings/paths that decide the result."""
    h = hashlib.sha256()
    for k in key_parts:
        if os.path.isfile(str(k)):
            with open(k, "rb") as fh:
                for b in iter(lambda: fh.read(1 << 20), b""): h.update(b)
        else: h.update(str(k).encode("utf-8"))
        h.update(b"|")
    d = os.path.join(E, "cache"); os.makedirs(d, exist_ok=True)
    hit = os.path.join(d, f"{kind}_{h.hexdigest()[:20]}.json"); note = hit + ".out"
    if os.path.exists(hit):
        shutil.copy(hit, out_file); print(f"  {kind}: inputs unchanged, used the saved speech recognition (skipped)")
        return open(note, encoding="utf-8").read() if os.path.exists(note) else ""
    t = time.time(); r = run(); shutil.copy(out_file, hit)
    open(note, "w", encoding="utf-8").write(r or ""); print(f"  {kind}: speech recognition {time.time() - t:.0f}s (saved for next time)")
    return r


def tool(name, *args, cwd=None):
    os.environ["REFINE_P_IN"], os.environ["REFINE_P_END"] = str(JOIN_IN), str(JOIN_END)
    return sh([PY, "-I", "-X", "utf8", os.path.join(TCC, name), *map(str, args)], cwd=cwd)


def dur(path):
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", subprocess.run(["ffmpeg", "-hide_banner", "-i", path], capture_output=True, text=True).stderr)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0.0


def snap(x): return round(round(x * FPS) / FPS, 4)


def reuse_source(job, pack, c):
    """(source job dir, source clip) for a clip with "reuse_from": a talking clip = the source clip with the same line word for word;
    a silent cutaway = the source's tablet close-up cutaways in order (the k-th reused silent clip here = the k-th there)."""
    jd = job.rstrip("/\\"); batch = os.path.basename(jd).split(" - ")[0]
    sj = os.path.join(os.path.dirname(jd), f"{batch} - {c['reuse_from']}")
    sp = json.load(open(os.path.join(sj, "input", "pack.json")))
    if c.get("line"):
        m = [x for x in sp["clips"] if x.get("line") == c["line"]]
        if len(m) != 1: sys.exit(f"reuse: clip {c['n']}: {len(m)} clips in {sj} with the same line")
        return sj, m[0]
    cta_imgs = {x["image"] for x in sp["clips"] if x.get("line") and any(y.get("reuse_from") and y.get("line") == x["line"] for y in pack["clips"])}
    tab = {f["n"] for f in sp.get("frames", []) if "tablet" in f.get("prompt", "")} - set(cta_imgs)
    src = sorted([x for x in sp["clips"] if not x.get("line") and x["image"] in tab], key=lambda x: x["n"])
    mine = sorted([x for x in pack["clips"] if x.get("reuse_from") and not x.get("line")], key=lambda x: x["n"])
    if len(src) != len(mine): sys.exit(f"reuse: {len(mine)} silent reused clips here, {len(src)} tablet cutaways in {sj}")
    return sj, src[[x["n"] for x in mine].index(c["n"])]


# ---------- 1. takes ----------
def collect_takes(job, pack, hd=False):
    d = os.path.join(job, "takes"); os.makedirs(d, exist_ok=True)
    for c in pack["clips"]:
        n = int(c["n"]); base = os.path.join(job, "clips", f"C{n:02d}"); cj = job
        if c.get("reuse_from"):  # 2026-12-15: CTA/iPad clips made once in another job of the same batch (setup1215 "reuse_from")
            cj, sc = reuse_source(job, pack, c); n_src = int(sc["n"]); base = os.path.join(cj, "clips", f"C{n_src:02d}")
            c = dict(c, take=sc.get("take")); print(f"  reuse: clip {n} = {os.path.basename(cj)} C{n_src:02d}")
        if c.get("take"): src = f"{base}_{c['take']}.mp4" if c["take"] != "r1" else base + ".mp4"
        else:
            cands = [base + ".mp4"] + sorted(glob.glob(base + "_r*.mp4"), key=lambda f: int(re.search(r"_r(\d+)", f).group(1)))
            cands = [f for f in cands if os.path.exists(f)]
            if not cands: sys.exit(f"clip {n} has no take in clips\\")
            src = cands[-1]
        if hd:  # --hd: the same take, upscaled by Flow to 1080p (flow_api.py upscale -> clips_1080p/)
            up = os.path.join(cj, "clips_1080p", os.path.basename(src))
            if os.path.exists(up) and os.path.getmtime(up) >= os.path.getmtime(src): src = up
            else:
                print(f"  --hd: clip {n} has no 1080p upscale of {os.path.basename(src)} (Flow refused it): 720p take, lanczos to 1080x1920")
                dst = os.path.join(d, f"C{n:02d}.mp4")
                if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src) or os.path.getsize(dst) == os.path.getsize(src):
                    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-vf", "scale=1080:1920:flags=lanczos",
                                    "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "copy", dst], check=True)
                continue
        dst = os.path.join(d, f"C{n:02d}.mp4")
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src) or os.path.getmtime(dst) < os.path.getmtime(src):
            shutil.copy2(src, dst)


# ---------- 3. pauses (same gate as refine.py / qc_silence.py) ----------
def pitch(a, i0, i1, hop=160):
    """75th-percentile periodicity of 10 ms frames i0..i1 (vowels 0.6-0.95; breath, smack, click 0.1-0.45), as refine.py"""
    vals = []
    for i in range(i0, i1):
        x = a[i * hop: i * hop + 640]
        if len(x) < 640: continue
        x = x - x.mean(); en = float(np.dot(x, x))
        vals.append(0.0 if en < 1e-9 else float(max(np.dot(x[:-L], x[L:]) for L in range(40, 201, 2)) / en))
    return float(np.percentile(vals, 75)) if vals else 0.0


def voiced(path, s=None, e=None, protect=()):
    args = ["ffmpeg", "-hide_banner", "-loglevel", "error"] + (["-ss", str(s), "-to", str(e)] if s is not None else []) + \
           ["-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]
    raw = subprocess.run(args, capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 160; n = len(a) // hop
    db = 20 * np.log10(np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    p99 = np.percentile(db, 99); thr = max(np.percentile(db, 10) + 8, p99 - 18)
    vo = db > thr
    # breaths / mouth noise between words: a short (<= 0.22 s), weak (peak 7 dB under the voice) sound with silence on
    # both sides is part of the pause, not speech (a breath after "digestion" left 0.44 s of dead air, 2026-12-08)
    i, n = 0, len(vo)
    while i < n:
        if vo[i]:
            j = i
            while j < n and vo[j]: j += 1
            # a breath has no pitch; any word (even a quiet "these") has a vowel with pitch -> never removed
            # ...but unvoiced consonants ("st" in "sticks", "in" of "instead") have no pitch either: a blob where ASR
            # starts a word is speech (Korean "carrot sticks instead" became "carrots since", 2026-12-08)
            word = any(i * 0.01 - 0.08 <= w <= j * 0.01 + 0.03 for w in protect)
            if not word and (j - i) <= 22 and pitch(a, i, j) < 0.55 and db[i:j].max() < p99 - 7 and i >= 6 and j <= n - 6 and not vo[i - 6:i].any() and not vo[j:j + 6].any():
                vo[i:j] = False
            i = j
        else: i += 1
    return vo


def hiss_edges(path, s, e, line, look=0.45):
    """Move a talking clip's edges out over an 's'/'sh'/'f'/'z' sound next to them (high-pass energy). Only when the
    script line really starts/ends with such a sound, so a breath (also noisy) is never pulled back in."""
    ws = re.findall(r"[a-z']+", line.lower())
    if not ws: return s, e
    end_hiss = re.search(r"(s|se|ce|x|z|ze|sh|ch|ge|f|fe|ff|th)$", ws[-1]) is not None
    start_hiss = re.match(r"(s|sh|f|z|c[eiy]|th)", ws[0]) is not None
    if not (end_hiss or start_hiss): return s, e
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-af", "highpass=f=3000", "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; n = len(a) // 160
    if n < 20: return s, e
    db = 20 * np.log10(np.sqrt(np.mean(a[:n * 160].reshape(n, 160) ** 2, axis=1)) + 1e-9)
    hs = db > np.percentile(db, 20) + 15

    def reach(i, step, limit):
        last, run0, k = None, None, i
        while 0 <= k < n and abs(k - i) < limit:
            if hs[k]:
                if last is None or abs(k - last) > 1: run0 = k
                last = k
            elif abs(k - (i if last is None else last)) > (20 if last is None else 15): break
            k += step
        # an 's' is short; a long noisy run is a breath and stays out
        return last if last is not None and abs(last - run0) <= 25 else None

    if end_hiss:
        last = reach(int(round(e * 100)), 1, int(look * 100))
        if last is not None: e = min(n / 100, (last + 1) / 100 + 0.04)
    if start_hiss:
        first = reach(int(round(s * 100)) - 1, -1, 30)
        if first is not None: s = max(0.0, first / 100 - 0.03)
    return round(s, 3), round(e, 3)


def pauses(vo, longer=MAXP):
    idx = np.flatnonzero(vo); out, i0 = [], None
    if not len(idx): return out
    for i in range(idx[0], idx[-1] + 1):
        if not vo[i]: i0 = i if i0 is None else i0
        else:
            if i0 is not None and (i - i0) / 100 > longer: out.append((i0 / 100, i / 100))
            i0 = None
    return out


# ---------- glitch safeguard: every frame of every cutaway exactly as used, big enough to see hands and tools ----------
def qc_sheet(V, CUT, out, fps=6, w=270, h=480):
    from PIL import Image, ImageDraw
    rows = []
    for c, s0, e0, src in CUT:
        d = e0 - s0
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{src}", "-t", f"{d:.3f}", "-i", os.path.join(V, c + ".mp4"),
                              "-vf", f"fps={fps},scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        n = len(raw) // (w * h * 3)
        if not n: continue
        row = Image.new("RGB", (w * n, h + 30), "white")
        for k in range(n):
            row.paste(Image.frombytes("RGB", (w, h), raw[k * w * h * 3:(k + 1) * w * h * 3]), (k * w, 30))
        ImageDraw.Draw(row).text((6, 6), f"{c}  src {src:.1f}-{src + d:.1f}s  ->  video {s0:.2f}-{e0:.2f}s", fill="black")
        rows.append(row)
    if not rows: return
    W = max(r.width for r in rows); sheet = Image.new("RGB", (W, sum(r.height for r in rows)), "white"); y = 0
    for r in rows: sheet.paste(r, (0, y)); y += r.height
    sheet.save(out, quality=85)
    print("  cutaway QC sheet (look at EVERY frame: hands, fingers, knife, food shape):", out)


# ---------- numbers: say them like the script ("twenty five" -> "25") ----------
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def spoken(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " and " + spoken(n % 100))
    return str(n)


def merge_numbers(asr, key, script):
    v = asr[key]; T, S = v["tokens"], v["timestamps"]
    for num in sorted({int(x) for x in re.findall(r"\b\d{1,3}\b", script)}, reverse=True):
        for phrase in {spoken(num), spoken(num).replace(" and ", " ")}:
            if " " not in phrase: continue          # one-word numbers are handled by the script reference already
            while True:
                s = "".join(T).lower(); p = s.find(" " + phrase)
                if p < 0: break
                acc, a, b = 0, None, None
                for i, t in enumerate(T):
                    if a is None and acc + len(t) > p: a = i
                    acc += len(t)
                    if acc >= p + 1 + len(phrase): b = i; break
                T[a:b + 1] = [f" {num}"]; S[a:b + 1] = [S[a]]
    v["text"] = "".join(T).strip()


# ---------- main ----------
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("job"); ap.add_argument("--captions", action="store_true")
    ap.add_argument("--grain", type=float, default=3.0); ap.add_argument("--name")
    ap.add_argument("--clean", action="store_true", help="with --captions: also write the no-caption file (same pass)")
    ap.add_argument("--hd", action="store_true", help="use Flow's 1080p upscales (clips_1080p/) instead of the 720p clips (user, 2026-12-09)")
    a = ap.parse_args()
    job = os.path.abspath(a.job); E = os.path.join(job, "edit"); os.makedirs(E, exist_ok=True)
    pack = json.load(open(os.path.join(job, "input", "pack.json"), encoding="utf-8"))
    spec = pack.get("edit") or {}; capspec = pack.get("captions") or {}
    name = a.name or pack.get("slug") or re.sub(r"[^a-z0-9]+", "-", pack.get("name", "video").lower()).strip("-")
    clips = {int(c["n"]): c for c in pack["clips"]}
    talking = [n for n in sorted(clips) if clips[n].get("kind") == "talking"]
    cutaways = [n for n in sorted(clips) if clips[n].get("kind") != "talking"]
    C = lambda n: f"C{int(n):02d}"
    collect_takes(job, pack, a.hd)
    V = os.path.join(job, "takes")
    with open(os.path.join(E, "script.txt"), "w", encoding="utf-8") as f: f.write(" ".join(clips[n]["line"] for n in talking))

    # 2. plan, word timings, edges-only trim
    planf = os.path.join(E, "plan.json")
    names = ",".join(C(n) for n in talking)
    keys = [names, os.path.join(TCC, "kit_plan.py"), os.path.join(TCC, "asr.py")] + [os.path.join(V, C(n) + ".mp4") for n in talking]
    if os.path.exists(planf + ".orig"): os.remove(planf + ".orig")   # refine.py must take the fresh plan as its stage-A plan
    print(cached(E, "plan", keys, planf, lambda: tool("kit_plan.py", job, "takes", names, planf)).strip().splitlines()[-1])
    tool("cut_audio.py", job, planf, os.path.join(E, "A.wav"))
    print(tool("refine.py", planf, os.path.join(E, "A.wav"), "--edges-only").strip().splitlines()[-1])
    p = json.load(open(planf, encoding="utf-8")); orig = json.load(open(planf + ".orig", encoding="utf-8"))
    # safeguard: refine finds edges by voice energy, which misses a soft "s" (Korean "spices" ended at "spice", 2026-12-08)
    for s in p["plan"]:
        s0, s1 = s["s"], s["e"]; s["s"], s["e"] = hiss_edges(os.path.join(V, s["clip"] + ".mp4"), s0, s1, clips[int(s["clip"][1:])]["line"])
        if (s["s"], s["e"]) != (s0, s1): print(f"  {s['clip']}: kept the hiss of an 's' sound {s0:.2f}-{s1:.2f} -> {s['s']:.2f}-{s['e']:.2f}")
    if spec.get("plain"):   # user 2026-12-09: clips play whole; only dead space at a clip's start and end is trimmed
        offp, t0 = {}, 0.0
        for s in orig["plan"]: offp[s["clip"]] = t0; t0 += s["e"] - s["s"]
        for s in p["plan"]:
            ws = [w for w in p["words"] if w["clip"] == s["clip"]]
            if not ws: continue
            a0 = ws[0]["t"] - offp[s["clip"]]; b0 = ws[-1]["l"] - offp[s["clip"]]
            s0, s1 = s["s"], s["e"]; Dc = dur(os.path.join(V, s["clip"] + ".mp4")) - 0.03
            ea = spec.get("end_at", {}).get(str(int(s["clip"][1:])))
            s["s"] = round(max(s["s"], a0 - 0.08, min(0.3, a0 - 0.03)), 3)   # only ever tighten the head; skip the take's first frames
            sa = spec.get("start_at", {}).get(str(int(s["clip"][1:])))
            if sa is not None: s["s"] = float(sa)   # 0.0 counts too (2026-12-25: "Yours?" lost its first 0.17 s)
            #   # user flag 2026-12-16: cut an extra word the model added before the line ("Do you have")
            s["e"] = round(min(Dc, ea if ea else (b0 + 0.18 if s["e"] < b0 + 0.05 else min(s["e"], b0 + 0.25))), 3)   # never cut into the last word, never add dead air
            if (s["s"], s["e"]) != (s0, s1): print(f"  {s['clip']}: dead space trimmed {s0:.2f}-{s1:.2f} -> {s['s']:.2f}-{s['e']:.2f}")
    # safeguard (queso 2026-12-10, 0.8 s of dead air after "weight."): the ASR stretches a sentence's last word into the
    # silence after it, so the edge keeps that silence. Measure real silence at each talking clip's end and start and trim
    # it to the join gap (JOIN_END after the last word, JOIN_IN before the first).
    def _sil(path, a, b):
        r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", path, "-vn",
                            "-af", "silencedetect=n=-32dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
        ss = [a + float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r)]
        se = [a + float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", r)]
        return ss, se
    for s in p["plan"]:
        path = os.path.join(V, s["clip"] + ".mp4"); s0, s1 = s["s"], s["e"]
        ss, se = _sil(path, max(0.0, s1 - 1.5), s1)
        if ss and (len(se) < len(ss) or se[-1] >= s1 - 0.05):   # the window ends in silence
            t = ss[-1]
            if s1 - t > JOIN_END + 0.08 and t > s["s"] + 0.5: s["e"] = round(t + JOIN_END, 3)
        if str(int(s["clip"][1:])) in spec.get("start_at", {}): continue
        ss, se = _sil(path, s0, min(s0 + 1.0, s["e"]))
        if ss and ss[0] <= s0 + 0.03 and se:   # the window starts in silence
            t = se[0]
            if t - s0 > JOIN_IN + 0.08 and t < s["e"] - 0.5: s["s"] = round(t - JOIN_IN, 3)
        if (s["s"], s["e"]) != (s0, s1): print(f"  {s['clip']}: edge silence trimmed {s0:.2f}-{s1:.2f} -> {s['s']:.2f}-{s['e']:.2f}")
    # owner 2026-12-22 ("Remove this deadspace here", orange-american-2 C06 kept 1.7 s after the last word): silence detection
    # misses dead space that holds breaths/clicks. Trim by the voice's own loudness (tools/voice_edges.py); never into a word,
    # never a clip whose end_at/start_at was set by hand (edge_trim's own are listed in edit.auto_trim). Off for one video: "voice_trim": false in the pack's edit.
    if spec.get("voice_trim", True) and p.get("words"):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from voice_edges import trim as vtrim
        # owner's own fix of the flag (orange-american-2 C06/C07): ~0.06 s of air after the voice ends, ~0.06 s before it starts
        VJOIN_IN, VJOIN_END = float(spec.get("voice_air_in", 0.06)), float(spec.get("voice_air_end", 0.08))
        offv, t0 = {}, 0.0
        for s in orig["plan"]: offv[s["clip"]] = t0; t0 += s["e"] - s["s"]
        for s in p["plan"]:
            ws = [w for w in p["words"] if w["clip"] == s["clip"]]
            if not ws or s["clip"] not in offv: continue
            k = str(int(s["clip"][1:])); s0, s1 = s["s"], s["e"]
            ns, ne = vtrim(os.path.join(V, s["clip"] + ".mp4"), s0, s1, ws[0]["t"] - offv[s["clip"]], ws[-1]["t"] - offv[s["clip"]], VJOIN_IN, VJOIN_END)
            at = spec.get("auto_trim", {})   # edge_trim.py's own end_at/start_at are not hand trims: voice trim may tighten them
            if k not in spec.get("end_at", {}) or k in at.get("end", []): s["e"] = ne
            if k not in spec.get("start_at", {}) or k in at.get("start", []): s["s"] = ns
            if (s["s"], s["e"]) != (s0, s1): print(f"  {s['clip']}: voice edge trimmed {s0:.2f}-{s1:.2f} -> {s['s']:.2f}-{s['e']:.2f}")
    # 2026-12-25: a soft last word ("doctor first", "for you to try", "wash your face") was trimmed off as if it were silence.
    # VB = the sound of every script word per clip (tools/voice_cut.py); no automatic trim or pause cut may go into it.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import voice_cut as VC
    VB, offb, t0 = {}, {}, 0.0; VW = {}
    for s in orig["plan"]: offb[s["clip"]] = t0 - s["s"]; t0 += s["e"] - s["s"]
    for s in p["plan"]:
        c = s["clip"]; k = str(int(c[1:])); path = os.path.join(V, c + ".mp4")
        ws = [(w["w"], w["t"] - offb[c], w["l"] - offb[c]) for w in p["words"] if w["clip"] == c] if c in offb else []
        VW[c] = VC.script_words(ws, clips[int(c[1:])].get("line", "")); VB[c] = VC.word_blobs(path, VW[c])
        s0, s1 = s["s"], s["e"]; ns, ne = VC.guard_edges(s0, s1, VB[c], dur(path)); at = spec.get("auto_trim", {})
        if k not in spec.get("end_at", {}) or k in at.get("end", []): s["e"] = ne
        if k not in spec.get("start_at", {}) or k in at.get("start", []): s["s"] = ns
        if (s["s"], s["e"]) != (s0, s1): print(f"  {c}: soft word kept {s0:.2f}-{s1:.2f} -> {s['s']:.2f}-{s['e']:.2f}")
    json.dump(p, open(planf, "w", encoding="utf-8"), indent=1)

    # 3. pauses over MAXP inside talking clips -> shortened to KEEP
    CUTS = []
    off, t0 = {}, 0.0
    for s in orig["plan"]: off[s["clip"]] = t0; t0 += s["e"] - s["s"]
    # word spans in source time per clip (start .. last token + 0.12): a pause may never swallow a heard word
    wspan = {}
    # a word ending in an s/z/x/ce sound gets 0.28 s of tail protection: its hiss runs past the ASR token end
    # (Costco 2026-12-09: "grandma's" -> "grandma", "fats" -> "fat" after a pause cut)
    tail = lambda w: 0.28 if re.search(r"(s|z|x|ce|se)[^a-z]*$", w.get("w", "").lower()) else 0.12
    for w in p["words"]: wspan.setdefault(w["clip"], []).append((w["t"] - off[w["clip"]], w["l"] - off[w["clip"]] + 0.12))
    sw = {}
    for w in p["words"]: sw.setdefault(w["clip"], []).append((w["t"] - off[w["clip"]], w["l"] - off[w["clip"]] + tail(w), tail(w) > 0.2))
    cta = int(spec.get("cta_clip", 10 ** 6))   # from this clip on (the CTA) the speaker stays on screen: only long pauses are cut
    # the hook overlay (a cue at 0 s) plays at normal speed for as long as its clip lasts, then the speaker shows (user,
    # 2026-12-08: the hook overlay must not be stretched or slowed over the whole first sentence). A pause after that
    # point in the first clip has no overlay to hide its cut: it is still shortened (to JOIN_END), on the speaker, and the
    # small jump is accepted (user, 2026-12-08: "cut it, allow jump"); it gets no filler cutaway
    BARE = []
    ONCAM = []   # on-camera pause trims (user 2026-12-11): a visible cut on purpose, no overlay needed
    USPAN = {}   # clip -> [(a, b)] clip-local time spans covered by a cue overlay (plain mode)
    import re as _re
    def _wt(cl, word, end=False):
        _k = lambda t: _re.sub(r"[^a-z0-9']", "", t.lower())
        for exact in (True, False):   # exact word first, then prefix (same rule as at(), 2026-12-10)
            for _q in [word] + ([word.split("-")[0]] if "-" in word else []):   # hyphen cues (2026-12-12)
                for w in p["words"]:
                    if w["clip"] == cl and (_k(w["w"]) == _k(_q) if exact else _k(w["w"]).startswith(_k(_q))):
                        return w["t"] - off[cl]
        return None
    for k in spec.get("cuts", []):
        st, en = k.get("start"), k.get("end")
        if not isinstance(st, dict) or not isinstance(en, dict): continue
        cs = C(st["clip"]); _a = 0.0 if st.get("at") == "start" else _wt(cs, st.get("word", ""))
        _b = _wt(cs, en["word"]) if (en.get("word") and C(en["clip"]) == cs) else (10 ** 6 if C(en["clip"]) != cs else None)
        if _a is not None and _b is not None: USPAN.setdefault(cs, []).append((_a, _b))
    hook = [k for k in spec.get("cuts", []) if k.get("start") in (0, 0.0)]
    hook_len = dur(os.path.join(V, C(hook[0]["clip"]) + ".mp4")) - 0.05 - float(hook[0].get("src", 0)) if hook else 0.0
    first_clip = p["plan"][0]["clip"]
    for s in p["plan"]:
        vo = voiced(os.path.join(V, s["clip"] + ".mp4"), s["s"], s["e"], [w0 - s["s"] for w0, _ in wspan.get(s["clip"], [])])
        for _a, _b in spec.get("drop", {}).get(str(int(s["clip"][1:])), []):   # owner flags 2026-12-22: exact dead-space spans (source-clip seconds)
            CUTS.append((s["clip"], float(_a), float(_b))); ONCAM.append(CUTS[-1])
        auto_keep = [int(x) for x in os.environ.get("AE_KEEP", "").split(",") if x].count(int(s["clip"][1:]))   # see the re-plan before the render
        if int(s["clip"][1:]) in spec.get("keep_pauses", []) or auto_keep > 1: continue
        if spec.get("plain"):   # plain: a pause is cut ONLY where a matching overlay sits on top of it (invisible cut, tighter pacing)
            ok = [sp for sp in USPAN.get(s["clip"], [])]
            # Filmora-style silence removal (user 2026-12-09): silences over 0.5 s go, 0.1 s of air kept each side of speech.
            # Under an overlay the cut is invisible; on camera it becomes a 0.2 s dissolve (no jump).
            for p0, p1 in pauses(vo, DEADSPACE):
                under = any(u0 + 0.1 <= s["s"] + p0 and s["s"] + p1 <= u1 - 0.1 for u0, u1 in ok)
                a0 = s["s"] + p0 + 0.1; b0 = s["s"] + p1 - 0.1
                if not under and auto_keep: continue
                if not under:
                    # user 2026-12-11: "with the pauses, we just need to trim it": a pause over 0.4 s on camera is cut
                    # down to ~0.24 s of air (0.12 s each side of speech), a plain cut in the middle of the silence
                    if not spec.get("trim_on_camera", True) or p1 - p0 <= DEADSPACE: continue
                    a0 = s["s"] + p0 + 0.09; b0 = s["s"] + p1 - 0.09
                prev = [(w0, e1) for w0, e1, ss in sw.get(s["clip"], []) if ss and w0 < s["s"] + p0 + 0.05 and e1 > s["s"] + p0]
                if prev: a0 = max(a0, min(max(e1 for _, e1 in prev), s["s"] + p0 + 0.22))
                if b0 - a0 > 0.08:
                    CUTS.append((s["clip"], a0, b0))
                    if not under: ONCAM.append(CUTS[-1])
            continue   # pack option (2026-12-09): this clip plays whole, no cut, no filler (banana hook: the throw stays visible)
        for p0, p1 in pauses(vo, MAXP_CTA if int(s["clip"][1:]) >= cta else MAXP):
            if hook and s["clip"] == first_clip and p0 > hook_len - 0.6:
                if spec.get("hook_tail", "cut") == "keep": continue   # pack option: no jump at all, pause stays natural (Greek, 2026-12-08)
                a0 = s["s"] + p0 + JOIN_END / 2; b0 = s["s"] + p1 - JOIN_END / 2
                if b0 - a0 > 0.08: BARE.append((s["clip"], a0, b0))
                continue
            a0 = s["s"] + p0 + KEEP / 2; b0 = s["s"] + p1 - KEEP / 2
            # only the word right before the pause, only if it ends in an s-sound, at most 0.22 s past the voiced end
            prev = [(w0, e1) for w0, e1, ss in sw.get(s["clip"], []) if ss and w0 < s["s"] + p0 + 0.05 and e1 > s["s"] + p0]
            if prev: a0 = max(a0, min(max(e1 for _, e1 in prev), s["s"] + p0 + 0.22))
            if b0 - a0 > 0.08: CUTS.append((s["clip"], a0, b0))
    # automatic pause cuts go round a soft word (2026-12-25); edit.drop spans are used exactly as written
    hand = {(f"C{int(k):02d}", float(a), float(b)) for k, v in spec.get("drop", {}).items() for a, b in v}
    def _round(L): return [(c, x, y) for c, a, b in L for x, y in ([(a, b)] if (c, a, b) in hand else VC.guard_cut(a, b, VB.get(c, [])))]
    CUTS, ONCAM, BARE = _round(CUTS), _round(ONCAM), _round(BARE)
    plan = []
    for s in p["plan"]:
        pieces = [(s["s"], s["e"])]
        for c, x0c, x1c in CUTS + BARE:
            if c == s["clip"]:
                pieces = [x for x0, x1 in pieces for x in ([(x0, x0c), (x1c, x1)] if x0 < x0c < x1 else [(x0, x1)])]
        pieces = [(x0, x1) for x0, x1 in pieces if x1 - x0 > 0.02]   # overlapping drop + auto cut (2026-12-22)
        plan += [dict(s, s=snap(x0), e=snap(x1)) for x0, x1 in pieces]
    segs, t = [], 0.0
    for s in plan: segs.append(dict(s, o=t)); t += s["e"] - s["s"]
    TOTAL = t
    JOINS = [round(_m[0]["o"], 3) for c, a_, b in CUTS if (c, a_, b) not in ONCAM
             for _m in [[g for g in segs if g["clip"] == c and abs(g["s"] - snap(b)) < 1e-3]] if _m]   # a cut swallowed by an edit.drop span has no join (2026-12-22)
    off, t0 = {}, 0.0
    for s in orig["plan"]: off[s["clip"]] = t0; t0 += s["e"] - s["s"]
    first = lambda c: [g for g in segs if g["clip"] == c][0]["o"]
    last = lambda c: [g["o"] + g["e"] - g["s"] for g in segs if g["clip"] == c][-1]

    def at(word, clip, k=0):
        _num = dict(zip("0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20".split(), "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()))   # 2026-12-26: STT writes "3" for a spoken "three"; the cue word was not found and the overlay started at the clip start (honey poured over "cinnamon")
        _raw = lambda w: re.sub(r"[^a-z0-9']", "", w["w"].lower())
        _n = lambda w: _num.get(_raw(w), _raw(w))
        _cw = [re.sub(r"[^a-z0-9']", "", word.lower())] + ([re.sub(r"[^a-z0-9']", "", word.split("-")[0].lower())] if "-" in word else [])   # hyphen cues (2026-12-12): STT writes "high protein"
        if _cw[0] == "half": _cw.append("twelve")   # 2026-12-26: STT writes "1/2" for "half" (raw "12"): honey poured over "one teaspoon of cinnamon"
        ws = []
        for _q in _cw:
            ws = ws or [w for w in p["words"] if w["clip"] == clip and _n(w) == _q]   # exact word first: cue "blend" must not hit "blender" (queso 2026-12-10)
        for _q in _cw:
            ws = ws or [w for w in p["words"] if w["clip"] == clip and _n(w).startswith(_q)]
        if len(ws) <= k: return None
        src = ws[k]["t"] - off[clip]
        sg = [s for s in segs if s["clip"] == clip and s["s"] - 0.3 <= src < s["e"]]
        return round(sg[0]["o"] + max(0.0, src - sg[0]["s"]), 3) if sg else None

    missing = []
    def pos(x):
        if isinstance(x, (int, float)): return float(x)
        if x == "end": return TOTAL
        c = C(x["clip"]); v = None
        if "word" in x:
            v = at(x["word"], c, x.get("k", 0))
            if v is None: missing.append(f'{x["word"]} in {c}')
        if v is None:
            if x.get("at") == "end": v = last(c)
            else: v = first(c) + x.get("frac", 0.0) * (last(c) - first(c))
        return v + x.get("offset", 0.0)

    # cue cutaways from the template
    SCENE = set()   # ends of cutaways that lie on the start of a new step (maskweek-joon 2026-12-31: the label said "eye patches" while the old mask was held 0.8 s longer)
    CUT = []; FIXED = []   # "fix": true in a cut = it starts exactly on its cue, never pulled forward to hide a jump (Naomi: bed shot over "it locks it in", 2026-12-25)
    for k in spec.get("cuts", []):
        if int(k["clip"]) in spec.get("skip", []): continue
        s0 = pos(k["start"]); e0 = pos(k["end"]) if "end" in k else s0 + k.get("dur", 1.0)
        if e0 - s0 < 0.4: e0 = s0 + 0.8
        CUT.append([C(k["clip"]), s0, e0, k.get("src", 0.3), "cue"])
        en = k.get("end") if isinstance(k.get("end"), dict) else {}
        if spec.get("plain") and en.get("at") == "start" and not en.get("offset") and isinstance(k.get("start"), dict) and abs(e0 - pos(k["end"])) < 1e-3 \
           and clips.get(int(en["clip"]), {}).get("image") != clips.get(int(k["start"]["clip"]), {}).get("image"):
            SCENE.add(snap(e0))   # the next step starts here with its own photo: never hold the old step over it
        if k.get("fix"): FIXED.append(CUT[-1])
    pool = [C(n) for n in (spec.get("pool") or cutaways) if int(n) not in spec.get("skip", [])]; used = {}
    def filler(s0, dur=1.0):
        c = pool[len([x for x in CUT if x[4] == "fill"]) % len(pool)]
        before = [x for x in CUT if x[4] == "cue" and x[1] <= s0]
        if spec.get("plain") and not spec.get("pool") and before:   # never go back a step: whole grapes came back after the drink was blended (Japanese Man kidney, 2026-12-25)
            c = max(before, key=lambda x: x[1])[0]
        # early seconds only: AI clips drift away from the photo over time (Korean knife/hand glitches came after ~2 s)
        srcs = [0.3, 1.0, 0.6]; src = srcs[used.get(c, 0) % 3]; used[c] = used.get(c, 0) + 1
        CUT.append([c, s0, s0 + dur, src, "fill"])
    # 3b. a cutaway starts 3 frames before every shortened pause
    for J in JOINS:
        if any(J - 0.3 <= x[1] <= J + 2.5 for x in FIXED): continue
        near = [x for x in CUT if J - 0.3 <= x[1] <= J + 1.0]
        cover = [x for x in CUT if x[1] <= J - LEAD and x[2] >= J + 0.2]
        if cover: continue
        if near:
            x = min(near, key=lambda x: x[1]); x[1] = J - LEAD
            if x[2] - x[1] < 0.6: x[2] = x[1] + 0.9
        else: filler(J - LEAD)
    # 4. joins between two talking clips from the same photo
    for i in range(len(talking) - 1 if not spec.get("plain") else 0):
        n1, n2 = talking[i], talking[i + 1]
        if clips[n1]["image"] != clips[n2]["image"]: continue
        J = first(C(n2))
        if not any(x[1] <= J + 0.01 and x[2] >= J + 0.3 for x in CUT): filler(J)
    fills = {(c, snap(max(0.0, s0))) for c, s0, e0, src, kind in CUT if kind == "fill"}   # fillers, by clip + start
    CUT = sorted([(c, snap(max(0.0, s0)), snap(min(e0, TOTAL)), src) for c, s0, e0, src, _ in CUT], key=lambda x: x[1])
    CUT = [(c, s0, min(e0, CUT[i + 1][1]) if i + 1 < len(CUT) and CUT[i + 1][1] - s0 >= 0.4 else e0, src)
           for i, (c, s0, e0, src) in enumerate(CUT)]          # no hidden overlaps: each cutaway ends where the next starts
    # no flash of the speaker between two overlays (Mexican: 0.08 s and 0.17 s of her between cutaways looked like
    # jumping, 2026-12-08): a gap under MIN_BACK is bridged by holding the earlier cutaway until the next one starts
    for i in range(len(CUT) - 1):
        c, s0, e0, src = CUT[i]; gap = CUT[i + 1][1] - e0
        if 0 < gap < MIN_BACK and e0 not in SCENE:
            room = dur(os.path.join(V, c + ".mp4")) - 0.05 - (src + CUT[i + 1][1] - s0)
            CUT[i] = (c, s0, CUT[i + 1][1], round(max(0.0, src + min(0.0, room)), 3))
    # fewer, longer overlays: a 1 s filler right after a cutaway, or the same clip twice in a row, becomes one shot
    i = 0
    while i < len(CUT) - 1:
        c, s0, e0, src = CUT[i]; n, n0, n1, nsrc = CUT[i + 1]
        filler_next = (n, n0) in fills and n != c   # only a real filler, never a cue (a 1 s oven cue was swallowed)
        if abs(n0 - e0) < 0.01 and (n == c or (filler_next and src + (n1 - s0) <= dur(os.path.join(V, c + ".mp4")) - 0.05)):
            CUT[i] = (c, s0, n1, src); del CUT[i + 1]
        else: i += 1
    # never run a cutaway past the end of its clip: with eof_action=pass the speaker shows through for the rest of the
    # overlay (Mexican hook: 1 s of fries, then 3 s of her = "jumping", 2026-12-08). Start earlier; if the clip is
    # still too short, play it slower to fit (SLOW[j] = factor)
    # (2026-12-09: a one-clip pool gave 5 s slow-motion holds and 0.25 s speaker flashes where a trimmed overlay ended
    # just before the next one.) Overlay longer than its footage allows at 1.12x -> the rest is a different pool clip;
    # an overlay ending < MIN_BACK before the next one -> the gap is filled by a pool clip too.
    rot = [0]
    def nxt(avoid):
        for _ in range(len(pool)):
            c2 = pool[rot[0] % len(pool)]; rot[0] += 1
            if c2 not in avoid: return c2
        return pool[0]
    j = 0 if not spec.get("plain") else len(CUT)   # plain: one overlay = one shot, never split or filled with another clip
    while j < len(CUT):
        c, s0, e0, src = CUT[j]; D = dur(os.path.join(V, c + ".mp4")) - 0.05
        src = min(src, max(0.0, D - 1.0)); room = min(D - src, 2.6)   # early seconds only: AI cutaways drift after ~2.5 s (QC 2026-12-09)
        if e0 - s0 > room * 1.12 + 0.01:
            m = snap(s0 + room * 1.05)
            for J in JOINS:   # never split on a join: the second shot starts 3 frames before it, so one shot covers it
                if J - LEAD - 0.01 < m < J + 0.21: m = snap(J - LEAD)
            if e0 - m >= 0.4:
                CUT[j] = (c, s0, m, src)
                CUT.insert(j + 1, (nxt({c} | ({CUT[j + 1][0]} if j + 1 < len(CUT) else set())), m, e0, 0.3))
        elif j + 1 < len(CUT):
            end = s0 + min(e0 - s0, room); gap = CUT[j + 1][1] - end
            if 0 < gap < MIN_BACK and e0 < CUT[j + 1][1] - 0.01:
                if gap >= 0.4: CUT.insert(j + 1, (nxt({c, CUT[j + 1][0]}), snap(end), CUT[j + 1][1], 0.3))
                else: CUT[j] = (c, s0, CUT[j + 1][1], src)
        j += 1
    if spec.get("plain"):   # user 2026-12-09: never a flash of the talking shot between two shots (manual-edit rule)
        MINVIS = 0.6
        CUT.sort(key=lambda x: x[1])
        cuts_t = sorted({round(g["o"], 3) for g in segs} | {round(TOTAL, 3)})
        # 2026-12-20: a cut between two takes of the same photo shortly before an overlay is hidden by starting that overlay just before the cut
        for j in range(len(CUT)):
            c, s0, e0, src = CUT[j]; prv_e = CUT[j - 1][2] if j else 0.0
            early = [t for t in cuts_t if 0 < t and prv_e < t - 0.6 and t - 0.05 < s0 <= t + 1.2]
            if early: CUT[j] = (c, min(early) - 0.05, e0, src)
        for j in range(len(CUT)):
            c, s0, e0, src = CUT[j]
            nxt_s = CUT[j + 1][1] if j + 1 < len(CUT) else TOTAL
            if 0 < nxt_s - e0 < MINVIS and e0 not in SCENE: e0 = nxt_s                       # tiny gap to the next overlay: hold this shot
            prv_e = CUT[j - 1][2] if j else 0.0
            back = max([t for t in cuts_t if t <= s0 + 1e-3] + [prv_e])  # last cut or overlay end before this overlay
            if 0 < s0 - back < MINVIS: s0 = back                          # talking shot would flash before it: start the overlay there
            fwd = min([t for t in cuts_t if t >= e0 - 1e-3] + [nxt_s])
            if 0 < fwd - e0 < MINVIS: e0 = fwd                            # talking shot would flash after it: end the overlay on the cut
            CUT[j] = (c, snap(s0), snap(e0), src)
    SLOW = []
    for j, (c, s0, e0, src) in enumerate(CUT):
        D = dur(os.path.join(V, c + ".mp4")) - 0.05; L = e0 - s0
        if src + L > D: src = round(max(0.0, D - L), 3)
        if spec.get("plain"): src = max(src, 0.3)   # never show a cutaway's first frames: they are the still photo, then it jumps into motion
        if not spec.get("plain") and L > D - src and not [J for J in JOINS if s0 + (D - src) < J + 0.2 <= e0 + 0.01]:
            e0 = snap(s0 + D - src)            # no cut needs hiding after the footage ends: end the overlay there (no slow-mo)
        sl = max(1.0, (e0 - s0) / max(0.1, D - src))
        if spec.get("plain") and sl > 1.3:   # user 2026-12-09: never freeze a shot. Footage runs out -> back to the talking shot
            cap = 1.3 * (D - src)            # if that leaves at least 0.6 s of him; a shorter remainder is absorbed by a little more slow-down
            if (e0 - s0) - cap >= 0.6:
                # 2026-12-20: the overlay hides a cut near its end: start it later instead of ending it early (that left the cut on camera)
                hide = [t for t in cuts_t if s0 + cap - 0.2 < t < e0 + 1e-3 and t < TOTAL - 0.1]
                if hide and not [t for t in cuts_t if s0 + 1e-3 < t <= e0 - cap + 0.05]: s0 = snap(e0 - cap)
                else: e0 = snap(s0 + cap)
                sl = 1.3
        SLOW.append(round(sl, 3)); CUT[j] = (c, s0, e0, src)
        if SLOW[-1] > 1.005: print(f"  {c} {s0:.2f}-{e0:.2f}s: clip too short, played {SLOW[-1]:.2f}x slower")
    unc = [J for J in JOINS if not any(s0 <= J - LEAD + 0.01 and e0 >= J + 0.2 for _, s0, e0, _ in CUT)]
    if unc: sys.exit(f"jump cut not covered at {unc}")
    for c in CUT: print(f"  {c[0]}: {c[1]:.2f}-{c[2]:.2f}s")
    qc_sheet(V, CUT, os.path.join(E, "qc_cutaways.jpg"))
    if missing: print("  cue word not heard, used the clip position instead:", ", ".join(missing))

    # 2026-12-25: the "pauses kept natural" re-plan is decided HERE, before the sound and the speech recognition (it was done after them,
    # so every run did them 2-3 times). Same rule as in step 8, which stays as the safeguard.
    if spec.get("plain"):
        _cov = lambda t: any(c0 <= t < c1 for _, c0, c1, _ in CUT)
        _seen = [int(g["clip"][1:]) for k, g in enumerate(segs) if k and segs[k - 1]["clip"] == g["clip"] and not (_cov(g["o"] + 0.005) and _cov(g["o"] + 0.1))]
        _seen = [n for n in _seen if os.environ.get("AE_KEEP", "").split(",").count(str(n)) < 2]
        if _seen:
            os.environ["AE_KEEP"] = ",".join([x for x in os.environ.get("AE_KEEP", "").split(",") if x] + [str(n) for n in sorted(set(_seen))])
            print("  RE-PLAN (early): pauses kept natural in clips", os.environ["AE_KEEP"]); sys.stdout.flush()
            os.execv(sys.executable, [sys.executable, "-u", os.path.abspath(__file__)] + sys.argv[1:])
    # 5. audio first (seconds), so QC and captions come from it and the video is encoded only ONCE, captions burned in
    #    the same pass (user, 2026-12-08: renders were slow; before, the video was encoded twice: edit, then captions)
    os.makedirs(os.path.join(job, "final"), exist_ok=True)
    out = os.path.join(job, "final", f"{name}_1080p60.mp4")
    cout = out[:-4] + "_captions.mp4"
    ins = [s["clip"] for s in segs] + [c[0] for c in CUT]
    args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    # green-backdrop speaker over a picture or clip: edit.keyed {"<clip number>": {bg, w, x, y or bottom, box, text}} (azelaic skincare, 2026-12-28); charts go on top as edit.cards
    KEY = {} if os.environ.get("DRYRUN") else {C(int(k)): v for k, v in (spec.get("keyed") or {}).items()}
    if KEY:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cards_pip; os.makedirs(os.path.join(E, "keyed"), exist_ok=True)
        from concurrent.futures import ThreadPoolExecutor
        def _kp(q): return os.path.join(V, C(int(q[5:])) + ".mp4") if q.startswith("clip:") else os.path.join(os.path.dirname(E), q)   # "clip:24" = clip 24 of this job runs behind the speaker
        def _key(n): v = KEY[n]; return n, cards_pip.keyed_clip(os.path.join(V, n + ".mp4"), _kp(v["bg"]), os.path.join(E, "keyed", n + ".mp4"), v.get("w", 1080), v.get("x", 0), v.get("y"), v.get("bottom"), v.get("box"), v.get("text") and _kp(v["text"]))
        with ThreadPoolExecutor(3) as ex: KEYED = dict(ex.map(_key, [n for n in KEY if n in ins]))
        print("  KEYED", ", ".join(sorted(KEYED)))
    # owner 2026-12-29 ("a lot of the scenes are statics"): food and health shots whose clip hardly moves get a smooth camera move here (tools/cam.py)
    CAM = {}
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cam as _cam
    _slug = os.path.basename(os.path.abspath(job)).split(" - ", 1)[-1]
    if not os.environ.get("DRYRUN") and _cam.wanted(pack, _slug):
        use = {}
        for n, s_, e_, k_ in sorted([(g["clip"], g["s"], g["e"], "talk") for g in segs] + [(c, src, src + e0 - s0, "cut") for c, s0, e0, src in CUT], key=lambda q: int(q[0][1:])):
            o = use.get(n); use[n] = (os.path.join(V, n + ".mp4"), min(s_, o[1]) if o else s_, max(e_, o[2]) if o else e_, "talk" if "talk" in (k_, o and o[3]) else k_)
        use = {n: u for n, u in use.items() if n not in KEY}
        todo, got = _cam.plan(use, pack, os.path.join(E, "cam")); os.makedirs(os.path.join(E, "cache", "cam"), exist_ok=True)   # moved clips stay in cache: not copied back from the render server
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(3) as ex: CAM = dict(ex.map(lambda n: (n, _cam.render(use[n][0], os.path.join(E, "cache", "cam", n + ".mp4"), todo[n], use[n][1], use[n][2])), todo))
        print(f"  CAMERA {len(use) - len(todo)} shots move by themselves, {len(todo)} moved in the edit: " + ", ".join(f"{n} {todo[n]} (was x{got[n][0]:.2f})" for n in todo))
    for n in ins: args += ["-i", CAM.get(n) or (KEYED[n] if KEY and n in KEYED else os.path.join(V, n + ".mp4"))]
    afc, al = [], []
    def _soft(s):   # edit.lift {"6": [[7.05, 7.5, 9]]} = raise a softly spoken word of clip 6 by 9 dB (clip's own time), so it is heard and never cut as a pause ("try", 2026-12-26)
        return "".join(f"volume=volume={g}dB:enable='between(t,{a - s['s']:.3f},{b - s['s']:.3f})'," for a, b, g in spec.get("lift", {}).get(str(int(s["clip"][1:])), []) if b > s["s"] and a < s["e"])
    for k, s in enumerate(segs):
        d = s["e"] - s["s"]
        afc.append(f"[{k}:a]atrim=start={s['s']}:end={s['e']},asetpts=PTS-STARTPTS,{_soft(s)}{VC.lift(os.path.join(V, s['clip'] + '.mp4'), s['s'], s['e'], VB.get(s['clip'], []), VW.get(s['clip'], []))}aresample=48000,aformat=channel_layouts=stereo,"
                   f"afade=t=in:d=0.012,afade=t=out:st={max(0, d - 0.012):.3f}:d=0.012[a{k}]")
        al.append(f"[a{k}]")
    afc.append("".join(al) + f"concat=n={len(segs)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    apre, aud = os.path.join(E, "audio_pre.wav"), os.path.join(E, "audio_final.wav")
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + [x for n in segs for x in ("-i", os.path.join(V, n["clip"] + ".mp4"))]
       + ["-filter_complex", ";".join(afc), "-map", "[aout]", "-c:a", "pcm_s16le", apre])
    m = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", apre, "-af", "ebur128", "-f", "null", "-"])
    gain = -14.0 - float(re.search(r"I:\s+(-?[\d.]+) LUFS", m[m.rfind("Summary:"):]).group(1))   # one-pass loudnorm lands short
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", apre,
        "-af", f"aresample=48000,volume={gain:.2f}dB,alimiter=limit=0.66:level=disabled:attack=1:release=50",
        "-c:a", "pcm_s16le", "-ar", "48000", aud])
    os.remove(apre)

    # 6. QC (on the final audio, before any video is encoded)
    rep = {"final": cout if a.captions else out, "length": round(TOTAL, 2), "shortened_pauses_at": JOINS,
           "cutaways": [list(c) for c in CUT], "pauses_shortened": len(CUTS), "jump_cuts_allowed": [round(x, 2) for _, x, _ in BARE],
           "cue_words_missing": missing}
    m = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", aud, "-af", "ebur128=peak=true", "-f", "null", "-"])
    summ = m[m.rfind("Summary:"):]
    rep["lufs"] = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summ).group(1))
    rep["true_peak_db"] = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summ).group(1))
    # 2026-12-28: "cap-" of "the captions" (short, before a closed "p") was taken for a breath, so the pause trimmer ate the "c":
    # the script words' own starts are given to the final check too, exactly as the clip check already does
    said = [g["o"] + w[1] - g["s"] for g in segs for w in VW.get(g["clip"], []) if g["s"] - 0.02 <= w[1] < g["e"]]
    vfin = voiced(aud, protect=said)
    rep["pauses_over_0.3s_left"] = [(round(x, 2), round(y - x, 2)) for x, y in pauses(vfin, 0.3)]
    rep["pauses_left"] = [(round(x, 2), round(y - x, 2)) for x, y in pauses(vfin, DEADSPACE)]
    if os.environ.get("DRYRUN") == "sound":   # tools/predry.sh: only the pauses are needed, no speech recognition or captions (the real run does both)
        rep["caption_zones"] = ",".join(f"{pos(z['start']):.2f}-{pos(z['end']) if z.get('end') != 'end' else 999:.2f}:{z['y']}" for z in capspec.get("zones", []))
        for g in segs: print(f"  SEG {g['clip']} {g['s']:.2f}-{g['e']:.2f} at {g['o']:.2f} len {g['e']-g['s']:.2f}")
        json.dump(rep, open(os.path.join(E, "auto_report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1); sys.exit(0)
    cap = os.path.join(E, "captions"); os.makedirs(cap, exist_ok=True)
    wav = os.path.join(cap, "final.wav")
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", aud, "-ac", "1", "-ar", "16000", wav])
    cached(E, "final_asr", [wav, os.path.join(TCC, "segasr.py"), os.path.join(TCC, "asr.py")], os.path.join(cap, "final_asr.json"),
           lambda: tool("segasr.py", wav, os.path.join(cap, "seg"), os.path.join(cap, "final_asr.json"), "final"))
    asr = json.load(open(os.path.join(cap, "final_asr.json"), encoding="utf-8"))
    heard = asr["final"]["text"]
    norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower()).split()
    want = norm(open(os.path.join(E, "script.txt"), encoding="utf-8").read())
    got = set(norm(heard))
    rep["script_words_not_heard"] = [w for w in want if w not in got and not w.isdigit()]
    rep["heard"] = heard
    ok = abs(rep["lufs"] + 14) <= 0.7 and rep["true_peak_db"] <= -1.5
    print(f"audio {TOTAL:.1f}s  {rep['lufs']} LUFS  peak {rep['true_peak_db']} dB  "
          f"pauses>0.3 left {rep['pauses_over_0.3s_left'] or 'none'}  {'OK' if ok else 'CHECK AUDIO'}")
    if rep["script_words_not_heard"]:
        # safeguard: a word the script has but the final doesn't is a cut-into-speech bug until a listen proves otherwise
        print("  !! CHECK BY EAR - script words not heard (a cut may have clipped them):", rep["script_words_not_heard"])

    # 7. captions (.ass from the final audio) -> burned in the one video encode below
    short, ass_f = None, ""
    if a.captions:
        merge_numbers(asr, "final", " ".join(clips[n]["line"] for n in talking))
        fixed = os.path.join(cap, "final_asr_numbers.json"); json.dump(asr, open(fixed, "w", encoding="utf-8"), ensure_ascii=False)
        zones = ",".join(f"{pos(z['start']):.2f}-{pos(z['end']) if z.get('end') != 'end' else 999:.2f}:{z['y']}"
                         for z in capspec.get("zones", []))
        if spec.get("cam") == "in":   # the zoom brings the mouth down to the captions: those shots get lower captions (cam.cap_zones); zones set by hand go first
            au = _cam.cap_zones([g for g in segs if g["clip"] not in KEY], {n: CAM.get(n) or os.path.join(V, n + ".mp4") for n in ins})
            if au: zones = ",".join([zones] * bool(zones) + [f"{a:.2f}-{b:.2f}:{y}" for a, b, y in au]); print("  CAPTIONS under the mouth: " + ", ".join(f"{a:.1f}-{b:.1f} s y {y}" for a, b, y in au))
        fd = os.path.join(TCC, "cove-style"); ass = os.path.join(cap, "cove.ass")
        env = dict(os.environ, COVE_BASE=zones, COVE_SHADOW=str(capspec.get("shadow", "")))
        r = subprocess.run([PY, "-I", "-X", "utf8", os.path.join(fd, "cove_subs.py"), fixed, "final", ass, fd,
                            capspec.get("serif", "auto"), os.path.join(E, "script.txt")], capture_output=True, text=True, env=env)
        if r.returncode: sys.exit(r.stderr[-2000:])
        if capspec.get("from_clip"):   # word captions only from this clip on: the inspo has its own text overlays and no word captions before the CTA (five creams, 2026-12-25)
            t0c = first(C(capspec["from_clip"])) - 0.15; L = open(ass, encoding="utf-8").read().split("\n")
            def _t(l): h, m_, s_ = l.split(",")[1].split(":"); return int(h) * 3600 + int(m_) * 60 + float(s_)
            keep = [l for l in L if not l.startswith("Dialogue:") or _t(l) >= t0c]; open(ass, "w", encoding="utf-8").write("\n".join(keep))
            print(f"  word captions only from {t0c:.2f}s (clip {capspec['from_clip']}): {len(L) - len(keep)} caption events before it left out")
        # libass opens files with plain fopen: Windows paths over 260 characters fail -> work in a short temp folder
        import tempfile
        short = tempfile.mkdtemp(prefix="cove")
        for x in os.listdir(fd):
            if x.lower().endswith((".ttf", ".otf")): shutil.copy2(os.path.join(fd, x), short)
        shutil.copy2(ass, short)
        fdq = short.replace("\\", "/").replace(":", "\\:")
        m0 = re.search(r"^Dialogue: \d+,(\d+):(\d+):([\d.]+)", open(ass, encoding="utf-8").read(), re.M)
        t_chk = (int(m0.group(1)) * 3600 + int(m0.group(2)) * 60 + float(m0.group(3)) + 0.3) if m0 else 1.0
        log = sh(["ffmpeg", "-hide_banner", "-loglevel", "debug", "-y", "-f", "lavfi", "-i", f"color=c=gray:s=1080x1920:r=60:d={t_chk:.2f}",
                  "-vf", f"ass=cove.ass:fontsdir='{fdq}'", "-f", "null", "-"], cwd=short)
        if "-> InterTight-SemiBold" not in log: sys.exit("captions: libass did not load the Cove fonts (would fall back to Arial)")
        ass_f = f",ass=cove.ass:fontsdir='{fdq}'"
        rep["caption_zones"] = zones

    # 8. render: ONE video encode (captions included); --clean also writes the no-caption file from the same pass
    fc, vl = [], []
    # plain: two takes of the same photo meeting with no overlay on top get a short dissolve instead of a jump cut (user 2026-12-09)
    XF = 0.2
    fade = {}; seen = []
    for k, g in enumerate(segs):
        fade[k] = False
        if k and spec.get("plain"):
            pc = segs[k - 1]["clip"]; same = clips[int(pc[1:])].get("image") == clips[int(g["clip"][1:])].get("image")
            cov = lambda t: any(c0 <= t < c1 for _, c0, c1, _ in CUT)
            hid = cov(g["o"] + 0.005) and cov(g["o"] + 0.1)   # an overlay must lie ON the join and run past it: one that ends at the join is drawn a frame short and flashes the jump (milk-greek-grandma 23.0 s, 2026-12-20)
            if same and not hid and pc == g["clip"]: seen.append(int(pc[1:]))
            if same and not hid: print(f"  !! UNCOVERED SAME-PHOTO JOIN at {g['o']:.2f}s ({pc} -> {g['clip']}): put a matching overlay on it")
            fade[k] = bool(spec.get("dissolve")) and same and not hid and segs[k]["e"] - segs[k]["s"] > XF + 0.1
    # "No jumps, ever" (user): a trimmed pause that ended up visible is planned again with that pause left natural, before any rendering (2026-12-20)
    seen = [n for n in seen if os.environ.get("AE_KEEP", "").split(",").count(str(n)) < 2]
    if seen:
        os.environ["AE_KEEP"] = ",".join([x for x in os.environ.get("AE_KEEP", "").split(",") if x] + [str(n) for n in sorted(set(seen))])
        print("  RE-PLAN: pauses kept natural in clips", os.environ["AE_KEEP"].replace("UNCOVERED", "")); sys.stdout.flush()
        os.execv(sys.executable, [sys.executable, "-u", os.path.abspath(__file__)] + sys.argv[1:])
    if any(fade.values()): print("  dissolve on same-photo joins at:", [round(segs[k]["o"], 2) for k in fade if fade[k]])
    for k, g in enumerate(segs): print(f"  SEG {g['clip']} {g['s']:.2f}-{g['e']:.2f} at {g['o']:.2f} len {g['e']-g['s']:.2f}{' DISSOLVE-IN' if fade[k] else ''}")
    if os.environ.get("DRYRUN"):   # 2026-12-25: the pauses left are written, so tools/predry.sh can fix them on the sound alone, before any picture render
        json.dump(rep, open(os.path.join(E, "auto_report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1); sys.exit(0)
    for k, g in enumerate(segs):
        L = g["e"] - g["s"]; ext = XF if fade.get(k + 1) else 0.0
        # 2026-12-26: every part gets exactly the frames up to the next cut's own time. "duration=0.917" gave 23 frames for 22, so the shots
        # ran later and later and see-through labels changed a frame before the picture (skinmasks-joon)
        nf = max(1, round((g["o"] + L) * 24) - round(g["o"] * 24)); cut_ = f"duration={L + ext:.3f}" if any(fade.values()) else f"end_frame={nf}"
        fc.append(f"[{k}:v]trim=start={g['s']}:end={g['e'] + ext:.3f},setpts=PTS-STARTPTS,fps=24,setsar=1,format=yuv420p,"
                  f"tpad=stop_mode=clone:stop_duration={ext + 0.05:.2f},trim={cut_},setpts=PTS-STARTPTS[v{k}]")
    cur, curlen = "v0", segs[0]["e"] - segs[0]["s"]
    for k in range(1, len(segs)):
        L = segs[k]["e"] - segs[k]["s"]
        if fade[k]:
            fc.append(f"[{cur}][v{k}]xfade=transition=fade:duration={XF}:offset={curlen:.3f}[j{k}]")
        else:
            fc.append(f"[{cur}][v{k}]concat=n=2:v=1:a=0[j{k}]")
        cur, curlen = f"j{k}", curlen + L
    fc.append(f"[{cur}]" + ("null" if any(fade.values()) else "setpts=N/24/TB") + "[base0]")   # frame n is shown at n/24 s, whatever the parts' own lengths add up to
    prev = "base0"
    for j, (c, s0, e0, src) in enumerate(CUT):
        i = len(segs) + j
        # frame-exact joins (2026-12-09): the footage starts 3 frames early and the window opens 1 frame early, so no frame of
        # the talking shot slips through at a join; it closes 1 frame late only when the next overlay takes over right there
        pre = min(0.125, src); nxt_on = any(abs(c2[1] - e0) < 0.05 for c2 in CUT[j + 1:])
        # 2026-12-21: the joined talking footage can run a frame late (each part is rounded up to whole frames), so an overlay that ends
        # on a cut also stays one frame longer; else the old shot shows for a frame before the cut (cod-american-2, 27.33 s)
        nxt_on = nxt_on or any(abs(g["o"] - e0) < 0.05 for g in segs[1:])
        w0, w1 = max(0.0, s0 - 0.042), (e0 + 0.042 if nxt_on and snap(e0) not in SCENE else e0 - (0.02 if snap(e0) in SCENE else 0.001))   # end on a new step: off exactly on the cut, with its label (maskweek-naomi 2026-12-31: label 0.1 s early)
        fc.append(f"[{i}:v]trim=start={src - pre:.3f}:duration={(e0 - s0) / SLOW[j] + pre + 0.2:.3f},setpts=(PTS-STARTPTS)*{SLOW[j]}+{s0 - pre * SLOW[j]:.4f}/TB,fps=24,setsar=1,format=yuv420p[c{j}]")
        fc.append(f"[{prev}][c{j}]overlay=0:0:enable='between(t,{w0:.3f},{w1:.3f})':eof_action=repeat[base{j + 1}]")
        prev = f"base{j + 1}"
    # "over_cuts": true in a card = it stays on screen over the cutaways too (five creams inspo: name, benefit and tube run across several shots, 2026-12-25)
    # 2026-12-25 (owner: "the original videos had overlays in there"): picture cards over the talking shot and the speaker cut out in
    # the corner over a full-screen cutaway, as in the slugging reference. Pack: edit.cards [{img, start, end, y, w}], edit.cutout {clip, w, x, y, hair}
    xin, xi = [], len(ins) + 1   # their inputs come after the audio input
    def _lay(lab, x, y, w0, w1):
        nonlocal prev
        fc.append(f"[{prev}][{lab}]overlay={x}:{y}:enable='between(t,{w0:.3f},{w1:.3f})':eof_action=repeat[{lab}o]"); prev = f"{lab}o"
    co = spec.get("cutout")
    for c, s0, e0, src in [x for x in CUT if co and x[0] == C(co["clip"])]:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cards_pip, glob as _g
        fd_ = os.path.join(E, "cutout_src"); od_ = os.path.join(E, "cutout"); [shutil.rmtree(x, ignore_errors=True) for x in (fd_, od_)]; os.makedirs(fd_)
        for k, g in enumerate(segs):
            a0, b0 = max(s0 - 0.042, g["o"]), min(e0 + 0.05, g["o"] + g["e"] - g["s"])
            if b0 - a0 > 0.02: sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{g['s'] + a0 - g['o']:.3f}", "-t", f"{b0 - a0:.3f}", "-i", os.path.join(V, g["clip"] + ".mp4"), "-r", "24", os.path.join(fd_, f"{k:03d}_%04d.png")])
        cards_pip.cutout(sorted(_g.glob(os.path.join(fd_, "*.png"))), od_, width=co.get("w", 486), hair=co.get("hair", 0.0), shape=co.get("shape"))
        xin += ["-framerate", "24", "-i", os.path.join(od_, "%04d.png")]
        fc.append(f"[{xi}:v]format=rgba,setpts=PTS-STARTPTS+{max(0, s0 - 0.042):.3f}/TB[pip{xi}]"); _lay(f"pip{xi}", co.get("x", 0), co.get("y", 1056), max(0, s0 - 0.042), e0 - 0.001); xi += 1
        print(f"  CUTOUT over {c}: {s0:.2f}-{e0:.2f}s")
    for k in spec.get("cards", []):
        c0, c1 = snap(pos(k["start"])), snap(pos(k["end"]))
        for _, s0, e0, _src in CUT:      # a card never runs into the full-screen shot after it (2026-12-25, lock diagram over the bed shot)
            if not k.get("over_cuts") and c0 < s0 - 0.042 < c1: c1 = s0 - 0.042   # however long the overlap: Claire's acne card lay 0.5 s over the cut-out speaker
        if c1 - c0 < 0.4: sys.exit(f"card {k['img']}: only {c1 - c0:.2f}s on screen")
        xin += ["-loop", "1", "-framerate", "24", "-t", f"{c1 - c0 + 0.2:.3f}", "-i", os.path.join(os.path.dirname(E), k["img"])]
        fc.append(f"[{xi}:v]scale={k.get('w', 800)}:-2,format=rgba" + ("" if k.get("nofade") else ",fade=t=in:st=0:d=0.12:alpha=1") + f",setpts=PTS-STARTPTS+{max(0, c0 - (0.084 if k.get('nofade') else 0)):.3f}/TB[card{xi}]")   # nofade: loaded 2 frames early, shown at c0
        nxt = any(0 <= snap(pos(q["start"])) - c1 < 0.05 for q in spec["cards"] if q is not k) and not k.get("nofade")   # nofade cards switch exactly on the cut (see-through labels lay over each other for 2 frames, skinmasks-joon 2026-12-26); others: the next card lies on top: this one stays 2 frames under it, no empty frame between them
        q = 0.02 if k.get("nofade") else 0   # half a frame early: "5.792" is after the frame at 5.7917
        _lay(f"card{xi}", "(W-w)/2", k["y"], max(0, c0 - q), c1 + (0.084 if nxt else -0.001) - q); xi += 1
        print(f"  CARD {k['img']}: {c0:.2f}-{c1:.2f}s")
    if missing: print("  cue words not heard after cards:", ", ".join(missing))
    # 4K delivery (user, 2026-12-14): a 2160x3840 file from the same pass, upscaled (lanczos) from the 1080p clips BEFORE the
    # grain and captions, so the captions are drawn at 4K (sharp) and the grain is fine. The 1080p file stays the working copy
    # that jumpcheck, the QC sheets and the board previews read. UHD=0 skips the 4K file.
    uhd = os.environ.get("UHD", "0") == "1" and spec.get("allow4k") is True   # 2026-12-24 HARD BLOCK: 4K only when the owner asked and the pack has "allow4k": true   # owner 2026-12-22: 1080p for every platform, 4K only on request (UHD=1)   # owner 2026-12-22: 4K only after the STOP 2 approval
    grain = f",noise=alls={a.grain:g}:allf=t" if a.grain else ""
    if uhd:
        fc.append(f"[{prev}]split=2[pre1k][pre4k]"); prev = "pre1k"
        fc.append(f"[pre4k]scale=2160:3840:flags=lanczos+accurate_rnd+full_chroma_int{grain},fps=60,format=yuv420p[v4k]")
    fc.append(f"[{prev}]scale=1080:1920:flags=lanczos+accurate_rnd+full_chroma_int{grain},fps=60,format=yuv420p[vbase]")
    out4k = out.replace("_1080p60", "_2160p60")
    targets = []
    if a.captions:
        if a.clean:
            fc.append("[vbase]split=2[vclean][vcap]"); fc.append(f"[vcap]null{ass_f},format=yuv420p[vout]")
            targets = [("[vout]", cout, False), ("[vclean]", out, False)]
        else:
            fc.append(f"[vbase]null{ass_f},format=yuv420p[vout]"); targets = [("[vout]", cout, False)]
        if uhd:
            fc.append(f"[v4k]null{ass_f},format=yuv420p[vout4k]"); targets.append(("[vout4k]", out4k[:-4] + "_captions.mp4", True))
    else:
        targets = [("[vbase]", out, False)] + ([("[v4k]", out4k, True)] if uhd else [])
    t0 = time.time()
    cmd = args + ["-i", aud] + xin + ["-filter_complex", ";".join(fc)]
    for lab, path, big in targets:
        cmd += ["-map", lab, "-map", f"{len(ins)}:a", *enc.final_args(audio=False, uhd=big), "-r", "60",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", path]
    sh(cmd, cwd=short)
    if short: shutil.rmtree(short, ignore_errors=True)
    if a.captions: rep["captions"] = cout
    print(f"final {rep['final']}  rendered in {time.time() - t0:.0f}s (one pass, {enc.pick()} {enc.FINAL_PRESET})")
    if a.captions: print("captions", cout)
    for _, path, big in targets:
        if big: print("4K", path); rep["final_4k"] = path
    json.dump(rep, open(os.path.join(E, "auto_report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

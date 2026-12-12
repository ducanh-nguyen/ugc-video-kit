"""Batch mode: the same video for 3-5 characters, each in its own kitchen and outfit, made in parallel.

  1. python tools/batch.py template "jobs/<finished job>" NAME --anchor 4
        turns a finished, approved job into templates/NAME/template.json: outfit, kitchen, hands, cuisine and
        country become placeholders; the edit cues and caption zones come along.
  2. python tools/batch.py new NAME --sheet batch.csv [--date 2026-12-09]
        one job per sheet row -> jobs/<date> - NAME batch/<preset>/ . Sheet columns: preset, book (optional),
        line1..lineN (optional; empty = the template line with the character's country/cuisine filled in).
        Clip lengths grow by themselves when a line is longer (pace from assets/cast/presets.json).
  3. python tools/batch.py run BATCH anchor     anchor photo (book shot) for every character at once
     python tools/batch.py sheet BATCH anchor   one review image of all anchors        -> BATCH/sheets/
     python tools/batch.py pick BATCH [mexican-grandma:4=2,...]   unlisted photos take option 1
     python tools/batch.py run BATCH photos     the other photos, all characters at once
     python tools/batch.py sheet BATCH photos   one storyboard image per character      (THE ONE STOP)
     python tools/batch.py pick BATCH [...]
     python tools/batch.py run BATCH clips      every clip of every character at once
     python tools/batch.py check BATCH          clips cut off / words missing, per character
     python tools/batch.py run BATCH edit       auto_edit.py --captions for every character
     python tools/batch.py status BATCH
  BATCH = the batch folder (jobs/<date> - NAME batch). Logs go to <job>/logs/. Flow runs need USEAPI_TOKEN in the
  environment. Each character is its own job, so they run side by side; inside a job flow_api.py never runs twice.
"""
import argparse, csv, glob, json, os, re, subprocess, sys, time
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(HERE); PY = sys.executable
TPL_DIR = os.path.join(KIT, "templates"); MASTER = os.path.join(KIT, "skills", "master-prompt", "MASTER_PROMPT.txt")
LENGTHS = (4, 6, 8, 10)
# words that tie a prompt to one character; template prints any that are left so you can fix them by hand
CHAR_WORDS = r"\b(yiayia|headscarf|mantili|cardigan|apron|grandmother|grandma|olive skin|whitewashed|Aegean|village)\b"


def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
def jload(f): return json.load(open(f, encoding="utf-8"))
def jsave(o, f): os.makedirs(os.path.dirname(f), exist_ok=True); json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


# ------------------------------------------------------------------ presets
def master_presets():
    """Environment and outfit text per preset, read from the master prompt."""
    txt = open(MASTER, encoding="utf-8").read()
    blocks = re.findall(r"^([A-Z][A-Z0-9 ]+[A-Z0-9]):[ \t]*\n(.+?)(?=\n\s*\n|\n--|\Z)", txt, re.S | re.M)
    env, out, seen_outfits = {}, {}, False
    for name, body in blocks:
        name = name.strip(); body = body.strip()
        if name.startswith("OUTFIT"): seen_outfits = True
        if not seen_outfits and name not in ("IDENTITY", "IMAGE QUALITY"): env.setdefault(name, body)
        elif seen_outfits:
            key = re.sub(r"^OUTFIT AMERICA", "AMERICAN", name)
            out.setdefault(key, body)
    return env, out


def preset(name):
    env, out = master_presets()
    ps = jload(os.path.join(KIT, "assets", "cast", "presets.json"))
    p = dict(ps.get(name) or {})
    if not p: sys.exit(f"preset {name!r} is not in assets/cast/presets.json")
    o = p.get("outfit") or out.get(name) or next((v for k, v in out.items() if k in (name + "A", name + "S")), None)
    e = p.get("environment") or env.get(name)
    if not o or not e: sys.exit(f"preset {name!r}: no {'outfit' if not o else 'environment'} in the master prompt")
    if name.startswith("AMERICAN") and "AMERICAN Signs" in out: e += " " + out["AMERICAN Signs"]
    p.update(outfit=o, environment=e, name=name)
    p.setdefault("pace", 3.0); p.setdefault("gender", "f")
    face = os.path.join(KIT, "assets", "cast", p["face"])
    if not os.path.exists(face): sys.exit(f"preset {name!r}: face photo missing: assets/cast/{p['face']}")
    return p


# ------------------------------------------------------------------ 1. template
def cmd_template(a):
    job = os.path.abspath(a.job); pack = jload(os.path.join(job, "input", "pack.json"))
    who = pack["settings"]["preset"]; ps = jload(os.path.join(KIT, "assets", "cast", "presets.json")).get(who, {})
    cuisine, country = ps.get("cuisine"), ps.get("country")
    face = f"{who} face"

    def generic(s):
        s = re.sub(r"(OUTFIT:\n).*?(\n\n|\Z)", r"\1{{OUTFIT}}\2", s, flags=re.S)
        s = re.sub(r"(ENVIRONMENT:\n).*?(\n\n|\Z)", r"\1{{ENVIRONMENT}}\2", s, flags=re.S)
        s = re.sub(r"outfit \([^)]*\)", "outfit", s)
        s = re.sub(r"Only her hands and forearms are in the picture:[^.]*\.",
                   "Only her hands and forearms are in the picture: skin tone, age and sleeves exactly as the character "
                   "in the second attached image.", s)
        s = re.sub(r"Background: [^.]*kitchen[^.]*\.", "Background: the same kitchen as the second attached image, softly visible.", s)
        s = s.replace("headscarf", "head").replace("village ", "")
        if cuisine: s = s.replace(cuisine, "{{CUISINE}}")
        if country: s = s.replace(country, "{{COUNTRY}}")
        return s

    frames = []
    for f in pack["frames"]:
        f = dict(f, prompt=generic(f["prompt"]))
        f["attach"] = ["{{FACE}}"] + ([] if f["n"] == a.anchor else [f"photo {a.anchor}"])
        frames.append(f)
    clips = []
    for c in pack["clips"]:
        c = dict(c, prompt=generic(c["prompt"]), line=generic(c.get("line", "")), attach=["{{FACE}}"])
        c.pop("voice", None); c.pop("take", None)
        c["words"] = len(c["line"].split())
        clips.append(c)
    t = {"name": a.name, "from_job": os.path.relpath(job, KIT), "anchor": a.anchor, "settings": dict(pack["settings"]),
         "frames": frames, "clips": clips, "edit": pack.get("edit") or {}, "captions": pack.get("captions") or {}}
    t["settings"].pop("preset", None)
    if not t["edit"].get("cuts"): print("WARNING: the job has no 'edit' cues; auto_edit will only add pause/same-photo fillers")
    out = os.path.join(TPL_DIR, a.name, "template.json"); jsave(t, out)
    left = sorted({m.group(0) for x in frames + clips for m in re.finditer(CHAR_WORDS, x["prompt"] + x.get("line", ""), re.I)})
    print(f"template {out}: {len(frames)} photos, {len(clips)} clips, anchor photo {a.anchor}")
    if left: print("  still character-specific (fix by hand in the template if needed):", ", ".join(left))


# ------------------------------------------------------------------ 2. new batch
def fill(s, p, book=None):
    s = s.replace("{{OUTFIT}}", p["outfit"]).replace("{{ENVIRONMENT}}", p["environment"])
    s = s.replace("{{CUISINE}}", p.get("cuisine", "")).replace("{{COUNTRY}}", p.get("country", ""))
    if book: s = re.sub(r'title "[^"]*"', f'title "{book}"', s)
    if p["gender"] == "m":
        for x, y in ((r"\bshe\b", "he"), (r"\bShe\b", "He"), (r"\bherself\b", "himself"), (r"\bhers\b", "his"),
                     (r"\bher(?=[.,;:!?)]|\s+(?:and|to|in|on|at|with|from)\b)", "him"), (r"\bher\b", "his"), (r"\bHer\b", "His")):
            s = re.sub(x, y, s)
    return s


def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower())


def fit_clip(c, line, p):
    """Line + clip length + motion timings for a new line."""
    L = int(str(c["length"]).rstrip("s")); n = len(line.split())
    need = n / p["pace"] + 0.5
    L2 = L if n <= c.get("words", n) else next((x for x in LENGTHS if x >= max(need, L)), 10)
    pr = c["prompt"]
    pr = re.sub(r"(Line: ).*", lambda m: m.group(1) + line, pr, count=1)
    if L2 != L:
        k = L2 / L
        pr = re.sub(r"\[(\d+(?:\.\d+)?)\s*([–-])\s*(\d+(?:\.\d+)?)s",
                    lambda m: f"[{round(float(m.group(1)) * k * 2) / 2:g}{m.group(2)}{round(float(m.group(3)) * k * 2) / 2:g}s", pr)
    warn = []
    for q in re.findall(r'"([^"]+)"', pr.split("Motion:", 1)[-1].split("\n", 1)[0]):
        if norm(q) not in norm(line):
            pr = re.sub(r'(,? (?:landing )?on )?"' + re.escape(q) + '"', "", pr, count=1); warn.append(q)
    if n > c.get("words", n) and n / L2 > p["pace"] + 0.2: warn.append(f"{n} words in {L2}s is fast; split the line")
    return pr, f"{L2}s", warn


def cmd_new(a):
    t = jload(os.path.join(TPL_DIR, a.name, "template.json"))
    d = a.date or date.today().isoformat()
    batch = os.path.join(KIT, "jobs", f"{d} - {a.name} batch"); os.makedirs(batch, exist_ok=True)
    rows = list(csv.DictReader(open(a.sheet, encoding="utf-8-sig")))
    if not 1 <= len(rows) <= 8: sys.exit("the sheet needs 1-8 rows (one per character)")
    talking = [c for c in t["clips"] if c.get("kind") == "talking"]
    jobs = []
    for r in rows:
        r = {k.strip().lower(): (v or "").strip() for k, v in r.items() if k}
        p = preset(r["preset"].upper()); book = r.get("book") or None
        job = os.path.join(batch, slug(p["name"]))
        k = 2
        while job in jobs: job = os.path.join(batch, f"{slug(p['name'])}-{k}"); k += 1
        if os.path.exists(os.path.join(job, "flow_api.json")) and not a.force:
            print(f"{p['name']}: already started, kept (use --force to rebuild its pack)"); jobs.append(job); continue
        face = f"{p['name']} face"
        frames = [dict(f, prompt=fill(f["prompt"], p, book), preset=p["name"],
                       attach=[face if x == "{{FACE}}" else x for x in f["attach"]]) for f in t["frames"]]
        for f in frames:
            if f["n"] == t["anchor"]: f["prompt"] = re.sub(r"SCENE REFERENCE:\n.*?\n\n", "", f["prompt"], flags=re.S)
        clips, notes = [], []
        for c in t["clips"]:
            c = dict(c, attach=[face])
            if c.get("kind") == "talking":
                i = talking.index(next(x for x in talking if x["n"] == c["n"])) + 1
                line = fill(r.get(f"line{i}") or c["line"], p)
                c["prompt"], c["length"], w = fit_clip(c, line, p); c["line"] = line
                c["prompt"] = fill(c["prompt"], p)
                if w: notes.append(f"clip {c['n']}: " + "; ".join(w))
            else: c["prompt"] = fill(c["prompt"], p)
            c.pop("words", None); clips.append(c)
        pack = {"v": 2, "name": f"{a.name} - {p['name']}", "slug": f"{a.name}-{os.path.basename(job)}",
                "settings": dict(t["settings"], preset=p["name"]), "files": {face: f"assets/cast/{p['face']}"},
                "frames": frames, "clips": clips, "edit": t["edit"], "captions": t["captions"], "anchor": t["anchor"]}
        if p.get("serif"): pack["captions"] = dict(pack["captions"], serif=p["serif"])
        jsave(pack, os.path.join(job, "input", "pack.json"))
        for sub in ("frames", "clips", "logs"): os.makedirs(os.path.join(job, sub), exist_ok=True)
        r_ = subprocess.run([PY, os.path.join(HERE, "flow_api.py"), "check", job], capture_output=True, text=True)
        print(f"{p['name']}: {os.path.relpath(job, KIT)}  lengths {[c['length'] for c in clips if c.get('kind') == 'talking']}"
              f"  check: {'OK' if r_.returncode == 0 else (r_.stdout + r_.stderr).strip()[-300:]}")
        for x in notes: print("   ", x)
        jobs.append(job)
    jsave({"template": a.name, "jobs": [os.path.relpath(j, batch) for j in jobs]}, os.path.join(batch, "batch.json"))
    print(f"batch {batch}: {len(jobs)} characters")


# ------------------------------------------------------------------ 3. run / pick / sheet / check / status
def jobs_of(batch):
    b = jload(os.path.join(batch, "batch.json"))
    return [os.path.join(batch, j) for j in b["jobs"]]


def frames_of(job):
    pk = jload(os.path.join(job, "input", "pack.json")); return pk, int(pk.get("anchor", 4))


def cmd_run(a):
    batch = os.path.abspath(a.batch); jobs = jobs_of(batch)
    if a.step != "edit" and not os.environ.get("USEAPI_TOKEN"): sys.exit("USEAPI_TOKEN is not set in this shell")
    par = str(a.parallel or (4 if len(jobs) <= 2 else 2))
    procs = []
    for job in jobs:
        pk, anc = frames_of(job)
        if a.step == "anchor": cmd = [PY, os.path.join(HERE, "flow_api.py"), "photos", job, "--only", str(anc), "--parallel", par]
        elif a.step == "photos":
            rest = ",".join(str(f["n"]) for f in pk["frames"] if f["n"] != anc)
            cmd = [PY, os.path.join(HERE, "flow_api.py"), "photos", job, "--only", a.only or rest, "--parallel", par]
        elif a.step == "clips":
            cmd = [PY, os.path.join(HERE, "flow_api.py"), "clips", job, "--parallel", par] + (["--only", a.only] if a.only else [])
        elif a.step == "edit": cmd = [PY, os.path.join(HERE, "auto_edit.py"), job, "--captions"]
        logf = os.path.join(job, "logs", f"{a.step}_{time.strftime('%H%M%S')}.log"); os.makedirs(os.path.dirname(logf), exist_ok=True)
        procs.append((job, logf, subprocess.Popen(cmd, stdout=open(logf, "w", encoding="utf-8"), stderr=subprocess.STDOUT, cwd=KIT)))
        print(f"started {a.step}: {os.path.basename(job)}")
    t0 = time.time()
    for job, logf, pr in procs:
        rc = pr.wait(); tail = open(logf, encoding="utf-8", errors="replace").read().strip().splitlines()[-3:]
        print(f"{'OK  ' if rc == 0 else 'FAIL'} {os.path.basename(job)} ({time.time() - t0:.0f}s)  " + " | ".join(tail)[-400:])


def cmd_pick(a):
    batch = os.path.abspath(a.batch); want = {}
    for item in filter(None, (a.picks or "").split(",")):
        j, rest = item.split(":"); n, k = rest.split("="); want[(slug(j), int(n))] = int(k)
    for job in jobs_of(batch):
        pk, _ = frames_of(job); name = os.path.basename(job)
        for f in pk["frames"]:
            n = f["n"]; opts = glob.glob(os.path.join(job, "frames", f"F{n:02d}_*.png"))
            if not opts: continue
            k = want.get((name, n))
            if k is None and os.path.exists(os.path.join(job, "frames", f"F{n:02d}.png")): continue
            r = subprocess.run([PY, os.path.join(HERE, "flow_api.py"), "pick", job, str(n), str(k or 1)], capture_output=True, text=True)
            print(f"{name} photo {n}: option {k or 1} {'picked' if r.returncode == 0 else 'FAILED ' + r.stderr[-200:]}")


def cmd_sheet(a):
    from PIL import Image, ImageDraw, ImageFont
    batch = os.path.abspath(a.batch); out = os.path.join(batch, "sheets"); os.makedirs(out, exist_ok=True)
    W, H = 270, 480
    try: font = ImageFont.truetype(os.path.join(HERE, "TikTokSans.ttf"), 26)
    except Exception: font = ImageFont.load_default()

    def tile(path, label):
        im = Image.new("RGB", (W, H + 36), "white")
        if path and os.path.exists(path): im.paste(Image.open(path).convert("RGB").resize((W, H)), (0, 36))
        ImageDraw.Draw(im).text((8, 4), label, fill="black", font=font); return im

    def save(rows, name):
        cols = max(len(r) for r in rows); sheet = Image.new("RGB", (cols * (W + 8), len(rows) * (H + 44)), (230, 230, 230))
        for y, r in enumerate(rows):
            for x, im in enumerate(r): sheet.paste(im, (x * (W + 8), y * (H + 44)))
        f = os.path.join(out, name); sheet.save(f, quality=88); print(f)

    jobs = jobs_of(batch)
    if a.what == "anchor":
        rows = []
        for job in jobs:
            _, anc = frames_of(job)
            opts = sorted(glob.glob(os.path.join(job, "frames", f"F{anc:02d}_*.png")))
            rows.append([tile(o, f"{os.path.basename(job)} {anc}={re.search(r'_(\d+)\.png', o).group(1)}") for o in opts] or [tile(None, os.path.basename(job) + ": none")])
        save(rows, "anchors.jpg")
    else:
        for job in jobs:
            pk, anc = frames_of(job); rows = []
            for f in pk["frames"]:
                if f["n"] == anc: continue
                opts = sorted(glob.glob(os.path.join(job, "frames", f"F{f['n']:02d}_*.png")))
                rows.append([tile(o, f"{f['n']}={re.search(r'_(\d+)\.png', o).group(1)} {f.get('kind', '')}") for o in opts])
            rows = [r for r in rows if r]
            if rows:   # two photos per row keeps the sheet phone-sized
                save([sum(rows[i:i + 2], []) for i in range(0, len(rows), 2)], f"{os.path.basename(job)}_photos.jpg")


def cmd_check(a):
    """Every talking clip: did Omni say the whole line? (cut-off endings are the usual failure)"""
    import tempfile
    batch = os.path.abspath(a.batch); bad_all = []
    for job in jobs_of(batch):
        pk = jload(os.path.join(job, "input", "pack.json")); st = jload(os.path.join(job, "flow_api.json"))
        tmp = tempfile.mkdtemp(); lines = {}
        for c in pk["clips"]:
            if c.get("kind") != "talking": continue
            f = (st.get("clips", {}).get(str(c["n"])) or {}).get("file")
            if not f: print(f"{os.path.basename(job)} clip {c['n']}: not made yet"); continue
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(job, f), "-ac", "1", "-ar", "16000",
                            os.path.join(tmp, f"C{c['n']:02d}.wav")], check=True)
            lines[f"C{c['n']:02d}.wav"] = c
        if not lines: continue
        subprocess.run([PY, "-I", os.path.join(HERE, "talking-clip-cut", "asr.py"), tmp, os.path.join(tmp, "asr.json")],
                       capture_output=True, check=True)
        asr = jload(os.path.join(tmp, "asr.json"))
        for w, c in lines.items():
            want = norm(c["line"]).split(); got = norm(asr[w]["text"]).split()
            miss = [x for x in want if x not in got and not x.isdigit()]
            tail_ok = not want or want[-1] in got[-3:] or want[-1].isdigit()
            end_gap = asr[w]["dur"] - (asr[w]["timestamps"][-1] if asr[w]["timestamps"] else 0)
            flag = (not tail_ok) or len(miss) > max(1, len(want) // 8) or end_gap < 0.12
            if flag: bad_all.append((os.path.basename(job), c["n"]))
            print(f"{'REDO' if flag else 'ok  '} {os.path.basename(job)} clip {c['n']} ({c['length']}): "
                  + (f"missing {miss} " if miss else "") + ("" if tail_ok else "last word cut off ")
                  + (f"ends {end_gap:.2f}s after the last word" if flag else ""))
    if bad_all:
        print("\nTo redo: give the clip the next length (4/6/8/10) in that job's pack.json, then "
              "python tools/flow_api.py clips \"<job>\" --only N  (same prompt, new take; the auto edit uses the latest take)")


def cmd_status(a):
    batch = os.path.abspath(a.batch)
    for job in jobs_of(batch):
        pk, anc = frames_of(job); st = {}
        if os.path.exists(os.path.join(job, "flow_api.json")): st = jload(os.path.join(job, "flow_api.json"))
        made = sum(1 for f in pk["frames"] if glob.glob(os.path.join(job, "frames", f"F{f['n']:02d}_*.png")))
        picked = sum(1 for f in pk["frames"] if os.path.exists(os.path.join(job, "frames", f"F{f['n']:02d}.png")))
        clips = sum(1 for c in (st.get("clips") or {}).values() if c.get("file"))
        fin = glob.glob(os.path.join(job, "final", "*_captions.mp4"))
        print(f"{os.path.basename(job):22} photos {made}/{len(pk['frames'])} made, {picked} picked | clips {clips}/{len(pk['clips'])}"
              f" | final {'yes' if fin else 'no'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("template"); p.add_argument("job"); p.add_argument("name"); p.add_argument("--anchor", type=int, default=4)
    p = sp.add_parser("new"); p.add_argument("name"); p.add_argument("--sheet", required=True); p.add_argument("--date")
    p.add_argument("--force", action="store_true")
    p = sp.add_parser("run"); p.add_argument("batch"); p.add_argument("step", choices=["anchor", "photos", "clips", "edit"])
    p.add_argument("--only"); p.add_argument("--parallel", type=int)
    p = sp.add_parser("pick"); p.add_argument("batch"); p.add_argument("picks", nargs="?")
    p = sp.add_parser("sheet"); p.add_argument("batch"); p.add_argument("what", choices=["anchor", "photos"])
    p = sp.add_parser("check"); p.add_argument("batch")
    p = sp.add_parser("status"); p.add_argument("batch")
    a = ap.parse_args()
    {"template": cmd_template, "new": cmd_new, "run": cmd_run, "pick": cmd_pick, "sheet": cmd_sheet,
     "check": cmd_check, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()

"""Reusable CTA (book) clips per character (user, 2026-12-09: "make it, but it's a variable because it's going to be
different characters"). The CTA lines are the same in every script, so each preset's 3 book clips are made, glitch-checked
and saved ONCE, then reused in every later video with that preset.

    python tools/cta_lib.py save PRESET "jobs/<job>" 8,9,10     # after QC passed: store those clips' chosen takes
    python tools/cta_lib.py use  PRESET "jobs/<job>" 6,7,8      # copy the library into a new job (lines must match)
    python tools/cta_lib.py list

Library: assets/cta/<PRESET>/ = cta.json + C1.mp4.. (720p) + C1_1080p.mp4.. (Flow upscale, when it exists) + book.png.
`use` copies them in as the job's clips/Cnn_cta.mp4 (+ clips_1080p/Cnn_cta.mp4) and sets "take": "cta" on those clips
in pack.json, so auto_edit.py uses them. Then make only the other clips: `flow_api.py clips JOB --only <the list it prints>`.
A line that differs from the library (even one word) is refused: that clip must be generated.
"""
import glob, json, os, re, shutil, sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(KIT, "assets", "cta")


def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower().replace("’", "'").replace("'", "")).split()


def load_pack(job):
    p = os.path.join(job, "input", "pack.json"); return p, json.load(open(p, encoding="utf-8"))


def take_file(job, c, hd=False):
    n = int(c["n"]); base = os.path.join(job, "clips", f"C{n:02d}")
    if c.get("take"): src = f"{base}_{c['take']}.mp4" if c["take"] != "r1" else base + ".mp4"
    else:
        cands = [base + ".mp4"] + sorted(glob.glob(base + "_r*.mp4"), key=lambda f: int(re.search(r"_r(\d+)", f).group(1)))
        src = [f for f in cands if os.path.exists(f)][-1]
    if hd:
        up = os.path.join(job, "clips_1080p", os.path.basename(src))
        return up if os.path.exists(up) else None
    return src


def cmd_save(preset, job, nums):
    _, pk = load_pack(job); clips = {int(c["n"]): c for c in pk["clips"]}
    d = os.path.join(LIB, preset); os.makedirs(d, exist_ok=True); meta = {"preset": preset, "from": os.path.relpath(job, KIT), "clips": []}
    for i, n in enumerate(nums, 1):
        c = clips[n]; src = take_file(job, c); shutil.copy2(src, os.path.join(d, f"C{i}.mp4"))
        hd = take_file(job, c, True)
        if hd: shutil.copy2(hd, os.path.join(d, f"C{i}_1080p.mp4"))
        meta["clips"].append({"line": c["line"], "length": c["length"], "src": os.path.relpath(src, KIT), "hd": bool(hd)})
        print(f"  CTA {i}: {os.path.relpath(src, job)}{' + 1080p' if hd else ' (no 1080p)'} | {c['line']}")
    img = clips[nums[0]].get("image")
    if img:
        f = os.path.join(job, "frames", f"F{int(img):02d}.png")
        if os.path.exists(f): shutil.copy2(f, os.path.join(d, "book.png"))
    json.dump(meta, open(os.path.join(d, "cta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"saved {len(nums)} CTA clips for {preset} -> {os.path.relpath(d, KIT)}")


def cmd_use(preset, job, nums):
    d = os.path.join(LIB, preset); mp = os.path.join(d, "cta.json")
    if not os.path.exists(mp): sys.exit(f"no CTA library for {preset} yet: make this video's CTA clips, QC them, then `save`")
    meta = json.load(open(mp, encoding="utf-8")); p, pk = load_pack(job); clips = {int(c["n"]): c for c in pk["clips"]}
    if len(nums) != len(meta["clips"]): sys.exit(f"library has {len(meta['clips'])} CTA clips, you gave {len(nums)}")
    for i, n in enumerate(nums, 1):
        if norm(clips[n]["line"]) != norm(meta["clips"][i - 1]["line"]):
            sys.exit(f"clip {n}'s line differs from the library's CTA {i}: generate it instead.\n  job: {clips[n]['line']}\n  lib: {meta['clips'][i-1]['line']}")
    os.makedirs(os.path.join(job, "clips"), exist_ok=True)
    for i, n in enumerate(nums, 1):
        shutil.copy2(os.path.join(d, f"C{i}.mp4"), os.path.join(job, "clips", f"C{n:02d}_cta.mp4"))
        hd = os.path.join(d, f"C{i}_1080p.mp4")
        if os.path.exists(hd):
            os.makedirs(os.path.join(job, "clips_1080p"), exist_ok=True)
            shutil.copy2(hd, os.path.join(job, "clips_1080p", f"C{n:02d}_cta.mp4"))
        clips[n]["take"] = "cta"; clips[n]["length"] = meta["clips"][i - 1]["length"]
    json.dump(pk, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rest = [str(c["n"]) for c in pk["clips"] if int(c["n"]) not in nums]
    print(f"{preset}: CTA clips {','.join(map(str, nums))} copied from the library (take \"cta\").")
    print(f"make the rest:  python tools/flow_api.py clips \"{os.path.relpath(job, KIT)}\" --only {','.join(rest)}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("save", "use", "list"): sys.exit(__doc__)
    if a[0] == "list":
        for m in sorted(glob.glob(os.path.join(LIB, "*", "cta.json"))):
            j = json.load(open(m, encoding="utf-8")); print(f"{j['preset']}: {len(j['clips'])} clips from {j['from']}")
    else:
        if len(a) != 4: sys.exit(__doc__)
        nums = [int(x) for x in a[3].split(",")]
        (cmd_save if a[0] == "save" else cmd_use)(a[1], os.path.abspath(a[2]), nums)

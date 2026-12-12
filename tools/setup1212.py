# 2026-12-12 batch setup: copy the reused book frames + CTA/book-close-up clips from the QC-passed 2026-12-11 tree-drink jobs
import subprocess
# into today's jobs, pin them as take "cta", and carry the measured CTA caption zone over.
# usage: /opt/ugc-venv/bin/python setup1212.py <packs dir>   (run from /root/ugc-video-kit)
import json, os, sys, shutil, glob, re
sys.path.insert(0, "tools"); import cta_lib
src = sys.argv[1]
for slug in sorted(os.listdir(src)):
    p = json.load(open(os.path.join(src, slug, "pack.json"), encoding="utf-8"))
    key = re.sub(r"^(mousse|pea-jar|pepper-burger)-", "", slug)
    tree = f"jobs/2026-12-11 - xmas-tree-drink-{key}"
    tp = json.load(open(f"{tree}/input/pack.json", encoding="utf-8"))
    tclips = {c["n"]: c for c in tp["clips"]}
    t_cta = [c for c in tp["clips"] if c["kind"] == "talking" and c["line"].startswith(("If you want", "You can find", "Comment yes"))]
    t_book = [c for c in tp["clips"] if c["kind"] == "cutaway"][-1]
    job = f"jobs/2026-12-12 - {slug}"
    for d in ("input", "frames", "clips", "edit", "logs", "qc"): os.makedirs(f"{job}/{d}", exist_ok=True)
    # manual frames
    for f in p["frames"]:
        if f.get("manual"): shutil.copy2(f["manual"], f"{job}/frames/F{f['n']:02d}.png")
    # CTA talking clips + book close-up: same lines word for word
    cta = [c for c in p["clips"] if c["kind"] == "talking" and c["line"].startswith(("If you want", "You can find", "Comment yes"))]
    assert [cta_lib.norm(c["line"]) for c in cta] == [cta_lib.norm(c["line"]) for c in t_cta], slug
    book = [c for c in p["clips"] if c["kind"] == "cutaway"][-1]
    for new, old in list(zip(cta, t_cta)) + [(book, t_book)]:
        f = cta_lib.take_file(tree, old)
        shutil.copy2(f, f"{job}/clips/C{new['n']:02d}_cta.mp4")
        new["take"] = "cta"; new["length"] = old["length"]; new["reused_from"] = os.path.relpath(f)
    # caption zone measured yesterday for the same book shot
    z = [dict(z) for z in tp["captions"].get("zones", []) if z.get("v2")]
    for zz in z: zz["start"] = {"clip": cta[0]["n"], "offset": -2.5}
    p["captions"]["zones"] = z
    p["settings"]["account"] = None
    # user 2026-12-12: each ingredient step is made from the PREVIOUS step's picked photo (scene continuity), not only the face
    CHAIN = {"mousse": {5: 4, 6: 5, 7: 6, 8: 7}, "pea-jar": {7: 5, 8: 7, 9: 8, 10: 9, 11: 10, 12: 11, 13: 12, 14: 13},
             "pepper-burger": {8: 7, 9: 8, 10: 9, 11: 10, 12: 11, 13: 12}}[re.match(r"(mousse|pea-jar|pepper-burger)", slug).group(1)]
    FIRST = {"mousse": 4, "pea-jar": 5, "pepper-burger": 6}[re.match(r"(mousse|pea-jar|pepper-burger)", slug).group(1)]
    for f in p["frames"]:   # the first step of the sequence: face + master image (user 2026-12-12)
        if f["n"] == FIRST and not f.get("manual"):
            f["master"] = 1; f["attach"] = [a for a in f["attach"] if "face" in a.lower()] + ["photo 1"]
            f["prompt"] += ("\n\nCONTINUITY (user 2026-12-12): the second attached image is photo 1, the MASTER image of this video: "
                            "the same kitchen, counter, containers and food; this is the first step of the recipe.")
    for f in p["frames"]:
        k = CHAIN.get(f["n"])
        if k and not f.get("manual"):
            f["chain"] = k; f["master"] = 1; f["attach"] = [a for a in f["attach"] if "face" in a.lower()] + ["photo 1", f"photo {k}"]
            f["prompt"] += (f"\n\nCONTINUITY (user 2026-12-12): the second attached image is photo 1, the MASTER image of this video: the same kitchen, counter, containers and food. "
                            f"The third attached image is photo {k}, the previous step of this same recipe. "
                            "Copy it exactly: the same container or tray, the same counter and background, the same camera angle, and everything already added "
                            "stays exactly as it is there (the same count, layout and colours). The only change is the new step described above.")
            if f.get("chain"):
                f["prompt"] += ('\n\nHANDS + SURFACE LOCK (clip QC 2026-12-12): the hands are the SAME hands (same age and skin) as in the third attached image: wrinkled, thin skin, visible veins, brown age spots on the backs of the hands, slightly swollen knuckles; never smooth or young. The counter is the SAME surface as in the third attached image.')
            if slug.startswith("pea-jar") and f["n"] >= 7:
                f["prompt"] += ("\n\nCHICKEN LOCK (Opus clip QC 2026-12-12): the chicken in the jar is DICED into neat bite-size cubes, never shredded or pulled, "
                                "exactly as in the previous step; the jar is the same wide-mouth jar and nothing already added changes or disappears; no layers are repeated.")
            if slug.startswith("mousse") and f["n"] <= 8:
                f["prompt"] += ("\n\nTOFU LOCK (Opus clip QC 2026-12-12): inside the jug are exactly TWO whole rectangular white blocks of silken tofu, "
                                "never cubed, crumbled or sliced, exactly as in the master image, until the blending step. The jug is the same clear blender jug every time.")
    # user 2026-12-12: per-clip camera fixes for a photo that cannot be re-made cleanly
    CLIP_FIX = {("pea-jar-greek-grandma", 3): ("[0-6s: slow handheld push-in toward the closed jar and her face]",
                "[0-1s: quick camera zoom-in of about 20% toward her face and the spoon, so the top edge of the frame cuts through her headscarf and the wall above her head disappears] [1-6s: hold that tighter framing with gentle handheld micro-movement]")}
    for c in p["clips"]:
        fx = CLIP_FIX.get((slug, int(c["image"])))
        if fx and fx[0] in c["prompt"]: c["prompt"] = c["prompt"].replace(fx[0], fx[1])
        elif fx: print("CLIP_FIX anchor missing", slug, c["n"])
    json.dump(p, open(f"{job}/input/pack.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    gen = [f["n"] for f in p["frames"] if not f.get("manual")]
    genc = [c["n"] for c in p["clips"] if c.get("take") != "cta"]
    print(f"{slug}: photos to make {gen[0]}-{gen[-1]} ({len(gen)}), clips to make {len(genc)}, reused clips {[c['n'] for c in cta]}+{book['n']}, zone y {[zz['y'] for zz in z]}")
subprocess.run(["/opt/ugc-venv/bin/python", "tools/compref_1212.py"])   # user 2026-12-12: comp refs survive every rebuild

"""cta_zone.start(job, report): the second where the call to action starts for the pause check (10**6 = no caption zone marks it).
Used by final_check.py and pausefix.py. Only a caption zone that runs to the end of the video (999) AND starts at or after the
pack's edit.cta_clip counts. 2026-12-30: captions moved off a face "from clip 4 to the end" counted as the CTA, so 13 pauses
of up to 0.6 s after clip 4 were never checked (milkcauli-greek-grandma)."""
import json, re

def start(job, rep):
    z = [x.split(":")[0].split("-") for x in (rep.get("caption_zones") or "").split(",") if x]
    z = [float(a) for a, b in z if float(b) >= 999]
    if not z: return 10 ** 6
    first = 0.0
    try:
        cta = json.load(open(f"{job}/input/pack.json", encoding="utf-8")).get("edit", {}).get("cta_clip")
        at = {}
        for m in re.finditer(r"^\s*SEG C(\d+) [\d.]+-[\d.]+ at ([\d.]+) len", open(f"{job}/edit/auto_edit.log", encoding="utf-8", errors="replace").read(), re.M):
            c, o = int(m[1]), float(m[2])
            if at and o < max(at.values()): at = {}   # a new run in the same log: keep only the last one
            at.setdefault(c, o)
        if cta and int(cta) in at: first = at[int(cta)] - 0.1
    except (OSError, ValueError): pass
    return min([a for a in z if a >= first] or [10 ** 6])

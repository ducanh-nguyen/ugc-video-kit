#!/usr/bin/env python3
"""clip_qc_one.py SLUG N LANE : checks the newest take of clip N right after it lands (owner, 2026-12-22: catch problems
per clip, not after the batch). Hidden jump-cut (scene change inside the clip) + speech vs the script line (wrong language,
missing words, speech in a silent cutaway). One line per clip in /root/lanes/LANE.qc.log: OK, or FLAG with the reason.
A FLAG is checked by eye and the clip is re-made (C line out of LANE.done)."""
import glob, os, re, subprocess, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug, n, lane = sys.argv[1], int(sys.argv[2]), sys.argv[3]
job = sorted(glob.glob(f"{KIT}/jobs/*- {slug}"))[-1]
takes = glob.glob(f"{job}/clips/C{n:02d}.mp4") + glob.glob(f"{job}/clips/C{n:02d}_*.mp4")
out = f"{os.environ.get('LANE_DIR', '/root/lanes')}/{lane}.qc.log"
def put(s): open(out, "a").write(time.strftime("%m-%d %H:%M ") + s + "\n")
if not takes: put(f"{slug} C{n:02d} FLAG no clip file"); sys.exit()
f = max(takes, key=os.path.getmtime); take = os.path.basename(f)[:-4]; why = []
r = subprocess.run(["nice", "-n", "10", "ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-threads", "1", "-i", f, "-an", "-vf",
                    "scale=270:-2,select=gt(scene\\,0.12),showinfo", "-f", "null", "-"], capture_output=True, text=True)
t = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr) if 0.3 < float(x)]
if t: why.append("jump@" + ",".join(f"{x:.2f}s" for x in t))
try:
    import stt_qc as S
    pack = json.load(open(f"{job}/input/pack.json", encoding="utf-8"))
    c = next(x for x in pack["clips"] if int(x["n"]) == n); want = S.wanted(c); a = S.audio(f); heard = S.text(S.rec(), a)
    if want.startswith("(none"):
        if len(S.norm(re.sub(r"[\[\(][^\]\)]*[\]\)]", " ", heard))) > 1: why.append(f"speech in cutaway: {heard[:80]}")
    else:
        import difflib
        ww, hw = S.norm(want), S.norm(heard); sm = difflib.SequenceMatcher(None, ww, hw)
        cover = sum(b.size for b in sm.get_matching_blocks()) / max(1, len(ww))
        if cover < 0.85: why.append(f"speech {cover:.2f} of the line (wrong language or missing words): heard '{heard[:90]}'")
except Exception as e: why.append(f"speech check failed: {str(e)[:80]}")
put(f"{slug} {take} " + ("FLAG " + " | ".join(why) if why else "OK"))

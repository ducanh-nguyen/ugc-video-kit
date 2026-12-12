"""Audio-only stage A: build the cut audio of a plan (same trims/speeds as render.py) without rendering video.
Lets refine.py and the pre-render checks run before the user approves a render.
Usage: python -I cut_audio.py <root> <plan.json> <out.wav>"""
import json, os, subprocess, sys

ROOT, PLAN, OUTF = sys.argv[1:4]
p = json.load(open(PLAN, encoding="utf-8"))
vdir = os.path.join(ROOT, p["video"])
clips = []
for s in p["plan"]:
    if s["clip"] not in clips: clips.append(s["clip"])
args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
for c in clips:
    src = os.path.join(vdir, c + ".mp4")
    if not os.path.exists(src): src = os.path.join("extra", p["video"], c + ".mp4")
    args += ["-i", src]
fc, al = [], []
for k, s in enumerate(p["plan"]):
    i = clips.index(s["clip"]); sp = s.get("spd", 1.0); d = (s["e"] - s["s"]) / sp
    tempo = f"atempo={sp}," if sp != 1.0 else ""
    fc.append(f"[{i}:a]atrim=start={s['s']}:end={s['e']},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
              f"{tempo}afade=t=in:d=0.012,afade=t=out:st={max(0, d - 0.012):.3f}:d=0.012[a{k}]")
    al.append(f"[a{k}]")
fc.append("".join(al) + f"concat=n={len(al)}:v=0:a=1[a]")
args += ["-filter_complex", ";".join(fc), "-map", "[a]", "-ac", "1", "-ar", "16000", OUTF]
subprocess.run(args, check=True)
print("ok", OUTF)

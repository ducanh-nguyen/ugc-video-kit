"""Cut+concat from plan, burn upscale 4K 60fps. Run from _work.
Usage: python -I render.py <root> <plan.json> <out.mp4>"""
import json, os, re, subprocess, sys

ROOT, PLAN, OUTF = sys.argv[1:4]
p = json.load(open(PLAN, encoding="utf-8"))
vid = os.path.splitext(os.path.basename(PLAN))[0]
vdir = os.path.join(ROOT, p["video"])
os.makedirs("tmp", exist_ok=True); os.makedirs("subs", exist_ok=True)

# ---------- stage A: cut + concat at source resolution ----------
clips = []
for s in p["plan"]:
    if s["clip"] not in clips: clips.append(s["clip"])
args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
for c in clips:
    src = os.path.join(vdir, c + ".mp4")
    if not os.path.exists(src): src = os.path.join("extra", p["video"], c + ".mp4")
    args += ["-i", src]
def probe(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)
srcs = {}
for c in clips:
    src = os.path.join(vdir, c + ".mp4")
    if not os.path.exists(src): src = os.path.join("extra", p["video"], c + ".mp4")
    srcs[c] = probe(src)
fc, vl, al = [], [], []
P = p["plan"]
lead = 0.0   # J-cut: picture of the previous clip runs this much longer, next clip's picture starts later
for k, s in enumerate(P):
    i = clips.index(s["clip"]); sp = s.get("spd", 1.0); d = (s["e"] - s["s"]) / sp
    jl = s.get("jcut", 0.0) if k + 1 < len(P) else 0.0
    jl = min(jl, max(0.0, (srcs[s["clip"]] - 0.05 - s["e"]) / sp))
    vs = s["s"] + lead * P[k]["spd"] if lead else s["s"]
    ve = s["e"] + jl * sp
    fc.append(f"[{i}:v]trim=start={vs:.3f}:end={ve:.3f},setpts=(PTS-STARTPTS)/{sp},scale=720:1280:flags=lanczos,fps=24,setsar=1,format=yuv420p[v{k}]")
    lead = jl
    fo = max(0, d - 0.012)
    tempo = f"atempo={sp}," if sp != 1.0 else ""
    fc.append(f"[{i}:a]atrim=start={s['s']}:end={s['e']},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
              f"{tempo}afade=t=in:d=0.012,afade=t=out:st={fo:.3f}:d=0.012[a{k}]")
    vl.append(f"[v{k}]"); al.append(f"[a{k}]")
fc.append("".join(vl) + f"concat=n={len(P)}:v=1:a=0[v]")
fc.append("".join(al) + f"concat=n={len(P)}:v=0:a=1[a]")
mid = f"tmp/{vid}_cut.mp4"
args += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-c:a", "pcm_s16le", "-f", "mov", mid.replace(".mp4", ".mov")]
subprocess.run(args, check=True)
mid = mid.replace(".mp4", ".mov")

# ---------- stage B: 60 fps, 4K, loudness ----------
vf = f"fps=60,scale=2160:3840:flags=lanczos,unsharp=5:5:0.5:5:5:0.0,format=yuv420p"
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", mid, "-vf", vf,
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000",
                "-c:v", "h264_nvenc", "-preset", "p6", "-profile:v", "high", "-rc", "vbr", "-cq", "18",
                "-b:v", "45M", "-maxrate", "70M", "-bufsize", "140M", "-g", "120",
                "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", OUTF], check=True)
print("done", OUTF, f"{p['dur']:.1f}s")

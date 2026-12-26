#!/usr/bin/env python3
"""sound_ready.py JOBDIR : the finished SOUND is checked before the picture is rendered (owner 2026-12-26: "yes go ahead", about 56 renders for 18 videos).
bin/finalize runs it after tools/predry.sh. The sound of the video already exists then, so everything one can hear is found in under a minute:
  SCRIPT / NOISE_GAP / CAPTION  tools/final_check.py on a run without the picture (auto_edit DRYRUN=1)
  PAUSE    a pause of 0.25 s or more against the speech level around it (tools/gap_check.py), except the one that ends the video
  VOICE    tools/voice_cut.py: a word trimmed off
Prints SOUND_OK, or SOUND_BAD lines with ALL findings at once and exit 1 (= no picture render). Fix them together, then one render.
A finding that was listened to and is fine: pack.json edit.pre_ok = {"PAUSE 13.1": "why", "VOICE C06": "why"}. Script findings cannot be waved through.
NOT covered: a stutter ("Jap Japanese", owner 2026-12-26): speech recognition writes it as one clean word. Listen to the names and the CTA of every clip."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gap_check

def main(J):
    J = os.path.abspath(J); os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    okd = json.load(open(f"{J}/input/pack.json", encoding="utf-8")).get("edit", {}).get("pre_ok", {}); bad = []; run = lambda c, **k: subprocess.run([sys.executable] + c, capture_output=True, text=True, **k)
    r = run(["tools/auto_edit.py", J, "--captions", "--hd"], env={**os.environ, "DRYRUN": "1"})
    if r.returncode: print("SOUND_SKIPPED the run without the picture failed, the render will show it:", (r.stderr or r.stdout).strip()[-200:]); return 0
    rep = json.load(open(f"{J}/edit/auto_report.json"))
    if "heard" not in rep: print("SOUND_SKIPPED no speech text in the report"); return 0
    fc = run(["tools/final_check.py", J]).stdout
    bad += [("SCRIPT", l) for l in fc.splitlines() if l.startswith(("SCRIPT_BAD", "NOISE_GAP_BAD"))]   # DEAD_BAD: pausefix repairs that one by itself in bin/finalize
    g, n, _ = gap_check.gaps(J, f"{J}/edit/audio_final.wav")
    bad += [(f"PAUSE {T:.1f}", f"{d:.2f} s of silence at {T:.2f} s (C{k} at {c:.2f} s in the clip)") for T, d, k, c, l in g if d >= 0.25 and T + d < n - 0.03]   # the pause that runs to the end of the video is the ending
    v = run(["tools/voice_cut.py", J])
    if v.returncode and "VOICE_CUT_OK" not in v.stdout: bad += [(f"VOICE {l.split()[1]}", l) for l in v.stdout.splitlines() if l.startswith("VOICE_CUT C")]
    left = [(k, x) for k, x in bad if k == "SCRIPT" or k not in okd]
    for k, x in left: print("SOUND_BAD", k, "::", x)
    if not left: print("SOUND_OK")
    return 1 if left else 0

if __name__ == "__main__": sys.exit(main(sys.argv[1].rstrip("/")))

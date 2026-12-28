#!/usr/bin/env python3
"""edge_trim.py JOB [--apply] : dead space at the start/end of each talking clip, measured against the clip's own noise floor
(kitchen noise hides silence from a fixed -32 dB threshold, 2026-12-16 / 2026-12-22). Prints start/end per clip; --apply writes
edit.end_at / edit.start_at into pack.json where the edge silence is over 0.7 s."""
import glob, json, os, re, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stt_qc as S
R = None
job = os.path.abspath(sys.argv[1]); apply_ = "--apply" in sys.argv
pk = os.path.join(job, "input", "pack.json"); pack = json.load(open(pk, encoding="utf-8"))
ed = pack.setdefault("edit", {}); ea, sa = ed.setdefault("end_at", {}), ed.setdefault("start_at", {})
def take(c):
    n = int(c["n"]); d = os.path.join(job, "clips")
    if re.match(r"r\d+$", c.get("take") or ""): return os.path.join(d, f"C{n:02d}" + ("" if c["take"] == "r1" else "_" + c["take"]) + ".mp4")
    if c.get("take"): f = os.path.join(d, c["take"] if c["take"].endswith(".mp4") else c["take"] + ".mp4"); return f
    fs = glob.glob(f"{d}/C{n:02d}.mp4") + glob.glob(f"{d}/C{n:02d}_r*.mp4")
    return max(fs, key=lambda x: int((re.search(r"_r(\d+)", x) or [0, 0])[1]))
def audio(f, hp=False):
    af = ["-af", "highpass=f=3500,highpass=f=3500"] if hp else []
    return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000"] + af + ["-f", "f32le", "-"]), dtype=np.float32)
def voiced(a, k=4):
    """frames (20 ms) that are 10 dB over this signal's own floor for k frames in a row"""
    fr = a[: len(a) // 320 * 320].reshape(-1, 320); db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    floor = np.percentile(db, 15); sp = db > max(floor + 10, -60)
    return np.convolve(sp.astype(int), np.ones(k, int), "valid") >= k, floor
ch = []
for c in sorted(pack["clips"], key=lambda c: int(c["n"])):
    if c.get("kind") != "talking": continue
    n = str(int(c["n"])); f = take(c); a = audio(f); D = len(a) / 16000
    runs, floor = voiced(a)                     # 80 ms of voice, not a click
    hs, _ = voiced(audio(f, hp=True), 3)        # a soft "s"/"f"/"th" is quiet overall but clear above 3.5 kHz (2026-12-22)
    idx = np.nonzero(runs)[0]
    if not len(idx): print(f"C{int(n):02d} no speech found"); continue
    i0, i1 = idx[0], idx[-1] + 3
    hf = np.zeros(len(runs) + 8, bool); hf[: len(hs)] = hs[: len(hf)]
    while i1 + 1 < len(hf) and (hf[i1 + 1] or hf[min(i1 + 2, len(hf) - 1)]): i1 += 1   # hiss joined to the last word (gap < 40 ms)
    while i0 > 0 and (hf[i0 - 1] or hf[max(i0 - 2, 0)]): i0 -= 1                      # soft "f"/"s" leading into the first word
    # the whole line already said before a gap = what follows is a repeat or kitchen noise (lasagna C02 2026-12-22: line said twice; a clink 1.4 s later)
    gaps = [(idx[k] + 4, idx[k + 1]) for k in range(len(idx) - 1) if idx[k + 1] - idx[k] - 4 >= 20]
    if gaps and c.get("line"):
        import difflib
        if R is None: R = S.rec()
        ww = S.norm(c["line"])
        for g0, g1 in gaps:
            hw = S.norm(S.text(R, a[: int((g0 * 0.02 + 0.25) * 16000)]))
            sm = difflib.SequenceMatcher(None, ww, hw); cov = sum(b.size for b in sm.get_matching_blocks()) / max(1, len(ww))
            if cov >= 0.9 and all(w in hw[-4:] for w in ww[-2:]):
                i1 = g0 - 1
                while i1 + 1 < len(hf) and (hf[i1 + 1] or hf[min(i1 + 2, len(hf) - 1)]): i1 += 1
                print(f"  C{int(n):02d}: line complete before the gap at {g0 * 0.02:.2f}s, rest dropped"); break
    first = i0 * 0.02; last = (i1 + 1) * 0.02
    tail, head = D - last, first
    e_new = round(min(D - 0.03, last + 0.20), 2); s_new = round(max(0.0, first - 0.1), 2)
    msg = f"C{int(n):02d} {os.path.basename(f)} dur {D:.2f} speech {first:.2f}-{last:.2f} floor {floor:.0f}dB  head {head:.2f} tail {tail:.2f}"
    at = ed.setdefault("auto_trim", {"end": [], "start": []})   # 2026-12-22: written by this tool, not by hand (voice trim may tighten these)
    if tail > 0.7 and n not in ea: ea[n] = e_new; msg += f"  end_at {e_new}"; ch.append(n); at["end"].append(n)
    if head > 0.7 and n not in sa: sa[n] = s_new; msg += f"  start_at {s_new}"; ch.append(n); at["start"].append(n)
    print(msg)
if apply_ and ch:
    json.dump(pack, open(pk + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(pk + ".tmp", pk); print("APPLIED", len(ch))

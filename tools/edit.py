#!/usr/bin/env python3
"""Auto-editor for Prompt Studio packs.

Usage: python3 edit.py PACK_JSON CLIPS_DIR OUT_MP4 [--only C04,C05]

For each clip in pack order (C01, C02, ...):
  1. find speech with silence detection
  2. trim dead air before the first word and after the last word
  3. shorten long pauses inside the clip
  4. B-roll / multi-shot clips: drop the last few frames (per pack watchOut notes)
Then stitch everything into one 9:16 video with tiny audio fades at each cut.
"""
import json, re, subprocess, sys, glob, os

NOISE_DB = -36      # quieter than this counts as silence (store room tone sits ~-40)
MIN_SIL = 0.20      # shortest silence we care about (s)
LEAD = 0.10         # keep this much before first word
TAIL = 0.22         # keep this much after last word
MAX_PAUSE = 0.45    # pauses longer than this get shortened...
KEEP_PAUSE = 0.20   # ...down to this
BROLL_TAIL_CUT = 0.12  # extra trim at end of hard-cut clips
FADE = 0.015
W, H, FPS = 1080, 1920, 24


def dur(path):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", path]).strip())


def silences(path):
    err = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", path, "-af",
         f"silencedetect=n={NOISE_DB}dB:d={MIN_SIL}", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    total = dur(path)
    if len(ends) < len(starts):
        ends.append(total)
    return list(zip(starts, ends)), total


def keep_ranges(path, broll):
    sil, total = silences(path)
    # speech = complement of silence
    speech, t = [], 0.0
    for s, e in sil:
        if s > t:
            speech.append([t, s])
        t = max(t, e)
    if t < total:
        speech.append([t, total])
    speech = [x for x in speech if x[1] - x[0] > 0.08]
    if not speech:
        return [[0, total]], total
    start = max(0.0, speech[0][0] - LEAD)
    end = min(total, speech[-1][1] + TAIL)
    if broll:
        end = max(start + 0.5, end - BROLL_TAIL_CUT)
    # build ranges, shortening long internal pauses
    ranges, cur = [], [start, None]
    for a, b in zip(speech, speech[1:]):
        gap = b[0] - a[1]
        if gap > MAX_PAUSE:
            cur[1] = a[1] + KEEP_PAUSE / 2
            ranges.append(cur)
            cur = [b[0] - KEEP_PAUSE / 2, None]
    cur[1] = end
    ranges.append(cur)
    return [[round(a, 3), round(b, 3)] for a, b in ranges if b - a > 0.1], total


def main():
    pack, clips_dir, out = sys.argv[1], sys.argv[2], sys.argv[3]
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    p = json.load(open(pack))
    inputs, report = [], []
    for c in sorted(p["clips"], key=lambda c: c["n"]):
        cid = f"C{c['n']:02d}"
        if only and cid not in only:
            continue
        hits = sorted(glob.glob(os.path.join(clips_dir, f"{cid}_*.mp4")))
        if not hits:
            report.append({"clip": cid, "status": "MISSING"})
            continue
        broll = bool(c.get("broll")) or c.get("shots") == "multi"
        ranges, total = keep_ranges(hits[0], broll)
        kept = sum(b - a for a, b in ranges)
        inputs.append((hits[0], ranges))
        report.append({"clip": cid, "file": os.path.basename(hits[0]),
                       "orig_s": round(total, 2), "kept_s": round(kept, 2),
                       "cut_s": round(total - kept, 2), "ranges": ranges})
    # filter graph
    args, parts, idx = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"], [], 0
    fc = []
    for i, (path, ranges) in enumerate(inputs):
        args += ["-i", path]
        for a, b in ranges:
            d = b - a
            fc.append(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1[v{idx}]")
            fc.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d={FADE},afade=t=out:st={max(0,d-FADE):.3f}:d={FADE}[a{idx}]")
            parts.append(f"[v{idx}][a{idx}]")
            idx += 1
    fc.append("".join(parts) + f"concat=n={idx}:v=1:a=1[v][a]")
    args += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    final = dur(out)
    json.dump({"output": out, "duration_s": round(final, 2), "clips": report},
              open(os.path.splitext(out)[0] + "_report.json", "w"), indent=2)
    print(json.dumps({"duration_s": round(final, 2), "clips": [
        {k: v for k, v in r.items() if k != "ranges"} for r in report]}, indent=1))


if __name__ == "__main__":
    main()

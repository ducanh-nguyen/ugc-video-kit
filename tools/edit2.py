#!/usr/bin/env python3
"""Editor v2: stitch clips in a given order, trim dead air, overlay competitor price cards.
Usage: python3 edit2.py PLAN_JSON CLIPS_DIR OUT_MP4
PLAN_JSON: {"order": ["C01a", ...], "broll": ["C03", ...], "cards": {"C03": "/path/C03.png", ...}}
Clip files: CLIPS_DIR/<id>.mp4 (or <id>_*.mp4). Cards are full-frame 1080x1920 transparent PNGs,
shown for the whole clip (like the reference video).
"""
import json, subprocess, sys, glob, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edit import keep_ranges, dur, W, H, FPS, FADE
from words import words

def clamp(ranges, s0, e0):
    out = []
    for a, b in ranges:
        a, b = max(a, s0), min(b, e0)
        if b - a > 0.1: out.append([round(a, 3), round(b, 3)])
    return out


def main():
    plan, clips_dir, out = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
    cards = plan.get("cards", {}); broll = set(plan.get("broll", []))
    inputs, report = [], []
    for cid in plan["order"]:
        hits = sorted(glob.glob(os.path.join(clips_dir, cid + ".mp4")) or glob.glob(os.path.join(clips_dir, cid + "_*.mp4")))
        if not hits:
            report.append({"clip": cid, "status": "MISSING"}); continue
        ranges, total = keep_ranges(hits[0], cid in broll)
        _, tok, _ = words(hits[0])
        tok = [t for t in tok if any(ch.isalnum() for ch in t[0])]  # ignore punctuation tokens
        if tok:
            s0 = max(0.0, tok[0][1] - 0.12); e0 = min(total, tok[-1][1] + 0.4)  # last word start + ~0.15 s word + 0.25 s
            ranges = clamp(ranges, s0, e0) or ranges
        inputs.append((cid, hits[0], ranges))
        report.append({"clip": cid, "orig_s": round(total, 2), "kept_s": round(sum(b - a for a, b in ranges), 2), "ranges": ranges})
    args = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    for _, path, _ in inputs:
        args += ["-i", path]
    card_idx = {}
    for cid, png in cards.items():
        card_idx[cid] = len(inputs) + len(card_idx)
        args += ["-i", png]
    fc, parts, idx, t = [], [], 0, 0.0
    for i, (cid, path, ranges) in enumerate(inputs):
        # split the card stream if the clip has several ranges
        csplit = []
        if cid in card_idx and ranges:
            n = len(ranges)
            if n == 1:
                csplit = [f"[{card_idx[cid]}:v]"]
            else:
                fc.append(f"[{card_idx[cid]}:v]split={n}" + "".join(f"[c{cid}_{k}]" for k in range(n)))
                csplit = [f"[c{cid}_{k}]" for k in range(n)]
        for k, (a, b) in enumerate(ranges):
            d = b - a
            base = f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},setsar=1"
            if csplit:
                fc.append(base + f"[b{idx}]")
                fc.append(f"[b{idx}]{csplit[k]}overlay=0:0:eof_action=repeat,format=yuv420p[v{idx}]")
            else:
                fc.append(base + f",format=yuv420p[v{idx}]")
            fc.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d={FADE},afade=t=out:st={max(0, d - FADE):.3f}:d={FADE}[a{idx}]")
            parts.append(f"[v{idx}][a{idx}]"); idx += 1; t += d
    fc.append("".join(parts) + f"concat=n={idx}:v=1:a=1[v][a]")
    args += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    json.dump({"output": out, "duration_s": round(dur(out), 2), "clips": report}, open(os.path.splitext(out)[0] + "_report.json", "w"), indent=1)
    print("duration", round(dur(out), 2)); [print(r["clip"], r.get("orig_s"), "->", r.get("kept_s")) for r in report]

if __name__ == "__main__":
    main()

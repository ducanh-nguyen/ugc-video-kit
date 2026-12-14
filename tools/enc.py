"""enc.py - one place for every ffmpeg encode in the edit engine.

- Picks the fastest working H.264 encoder on this machine:
  macOS: h264_videotoolbox | Windows/Linux: h264_nvenc (NVIDIA) > h264_qsv (Intel) > h264_amf (AMD) > libx264 (CPU fallback).
  Each hardware encoder is test-encoded once (1 s of black) before it is trusted, then cached in enc_cache.json.
- Never runs more than MAX_JOBS (4) encodes at once, across threads in one run.

Use:
    from enc import encode_args, run_many
    cmd = ["ffmpeg", "-y", "-i", "in.mp4", *encode_args(), "out.mp4"]
    run_many([cmd1, cmd2, ...])      # runs them, at most 4 at a time
CLI:
    python enc.py --which            # prints the chosen encoder
    ENC_FORCE=libx264 python ...     # force one encoder
"""
import json, os, platform, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor

MAX_JOBS = 4
_SEM = threading.BoundedSemaphore(MAX_JOBS)
_CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enc_cache.json")

# Quality settings aimed at the same look as libx264 CRF 18 (visually lossless for social video).
ARGS = {
    "h264_videotoolbox": ["-c:v", "h264_videotoolbox", "-q:v", "65", "-allow_sw", "1"],
    "h264_nvenc": ["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "19", "-b:v", "0"],
    "h264_qsv": ["-c:v", "h264_qsv", "-preset", "medium", "-global_quality", "20"],
    "h264_amf": ["-c:v", "h264_amf", "-quality", "quality", "-rc", "cqp", "-qp_i", "19", "-qp_p", "21"],
    "libx264": ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18"],
}
COMMON = ["-pix_fmt", "yuv420p", "-movflags", "+faststart"]


def _candidates():
    if platform.system() == "Darwin":
        return ["h264_videotoolbox", "libx264"]
    return ["h264_nvenc", "h264_qsv", "h264_amf", "libx264"]


def _works(name):
    if name == "libx264":
        return True
    out = os.path.join(tempfile.gettempdir(), "enc_probe.mp4")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
           "color=c=black:s=1080x1920:d=1:r=30", *ARGS[name], "-pix_fmt", "yuv420p", out]
    try:
        return subprocess.run(cmd, capture_output=True, timeout=60).returncode == 0
    except Exception:
        return False


def pick():
    force = os.environ.get("ENC_FORCE")
    if force in ARGS:
        return force
    try:
        c = json.load(open(_CACHE))
        if c.get("platform") == platform.platform() and c.get("encoder") in ARGS:
            return c["encoder"]
    except Exception:
        pass
    for name in _candidates():
        if _works(name):
            try:
                json.dump({"platform": platform.platform(), "encoder": name}, open(_CACHE, "w"))
            except Exception:
                pass
            return name
    return "libx264"


def encode_args(audio=True):
    a = ARGS[pick()] + COMMON
    if audio:
        a += ["-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    return a


# Delivery master (the final 1080x1920 60 fps file): a fixed high bitrate, ~18 Mbps average, so grain and skin
# texture survive the upload re-encode on TikTok / Instagram / Facebook.
FINAL = {
    "h264_videotoolbox": ["-c:v", "h264_videotoolbox", "-b:v", "18M", "-maxrate", "24M", "-allow_sw", "1"],
    "h264_nvenc": ["-c:v", "h264_nvenc", "-preset", "p6", "-rc", "vbr", "-b:v", "18M", "-maxrate", "24M", "-bufsize", "36M"],
    "h264_qsv": ["-c:v", "h264_qsv", "-preset", "slower", "-b:v", "18M", "-maxrate", "24M", "-bufsize", "36M"],
    "h264_amf": ["-c:v", "h264_amf", "-quality", "quality", "-rc", "vbr_peak", "-b:v", "18M", "-maxrate", "24M"],
    "libx264": ["-c:v", "libx264", "-preset", "FINAL_PRESET", "-b:v", "18M", "-maxrate", "24M", "-bufsize", "36M"],
}
# x264 speed setting for the final (ENC_PRESET overrides; see PLAYBOOK revision 14 for the side-by-side test)
FINAL_PRESET = os.environ.get("ENC_PRESET", "fast")   # fast = slow quality at 18 Mbps (SSIM test), 3x quicker



# 4K delivery (user, 2026-12-14): the same encoder settings at 38 Mbps average (peak 50, buffer 76) for the 2160x3840 file,
# upscaled from Flow's 1080p clips. Higher bitrate so the platforms' 4K re-encode keeps grain and skin texture.
UHD_RATES = {"18M": "38M", "24M": "50M", "36M": "76M"}


def final_args(audio=True, uhd=False):
    a = [FINAL_PRESET if x == "FINAL_PRESET" else (UHD_RATES.get(x, x) if uhd else x) for x in FINAL[pick()]] + COMMON
    if audio:
        a += ["-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    return a


def run(cmd, **kw):
    """Run one ffmpeg command, waiting for a free slot (max 4 at once)."""
    with _SEM:
        return subprocess.run(cmd, capture_output=True, text=True, **kw)


def run_many(cmds):
    """Run many commands, never more than MAX_JOBS at once; returns results in order."""
    with ThreadPoolExecutor(max_workers=MAX_JOBS) as ex:
        return list(ex.map(run, cmds))


if __name__ == "__main__":
    if "--which" in sys.argv:
        print(pick())

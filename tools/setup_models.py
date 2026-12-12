#!/usr/bin/env python3
"""Download the two speech models the checks need into WORK/models/stt (or STT_DIR).
Run once:  python tools/setup_models.py      (about 700 MB, works on Windows/Linux/Mac)"""
import os, sys, tarfile, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kitpaths import STT_DIR, WHISPER, PARAKEET
URLS = {WHISPER: "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2",
        PARAKEET: "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2"}
os.makedirs(STT_DIR, exist_ok=True)
for dest, url in URLS.items():
    if os.path.isdir(dest) and os.listdir(dest): print("have", os.path.basename(dest)); continue
    arc = dest + ".tar.bz2"
    print("downloading", os.path.basename(arc), "...", flush=True)
    urllib.request.urlretrieve(url, arc)
    with tarfile.open(arc, "r:bz2") as t:
        root = os.path.realpath(STT_DIR)
        for m in t.getmembers():  # refuse paths that would land outside STT_DIR
            if not os.path.realpath(os.path.join(STT_DIR, m.name)).startswith(root + os.sep): sys.exit("bad archive path: " + m.name)
        t.extractall(STT_DIR)
    os.remove(arc); print("ok", os.path.basename(dest))
print("models in", STT_DIR)

#!/usr/bin/env python3
"""Get the two speech models the checks and captions need into WORK/models/stt (or STT_DIR).
python tools/setup_models.py          download what is missing or different (about 900 MB)
python tools/setup_models.py --check  only compare: prints MODELS_OK or what differs
Every file is locked to the owner's exact version by its SHA-256 (2026-12-26: the public download was replaced on 2026-12-25,
and the new Parakeet encoder moved caption words by 0.08 s on the same video)."""
import hashlib, os, sys, tarfile, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kitpaths import STT_DIR, WHISPER, PARAKEET
HF = "https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/resolve/84b478d541cdbf0c296a7ab5f1e20a6f8f998114/"
WURL = "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2"
WANT = {PARAKEET: {"decoder.int8.onnx": "4d097bae3bac5c96018d5293ba39f1b657296102b142affda40378f38b020f41",
                   "encoder.int8.onnx": "92a10bd9c23936ea0566c29f963bc57c2a5df4261b6a8921c39abea66557ca8b",
                   "joiner.int8.onnx": "77a29f3e5ac7d37074e0af465391b80f314015d5b97f0f90c6c7767f1d56f428",
                   "tokens.txt": "ec182b70dd42113aff6c5372c75cac58c952443eb22322f57bbd7f53977d497d"},
        WHISPER: {"base.en-decoder.int8.onnx": "f7162ad6db2dbef16cfaeaa7f945b9d7dd9c1b8d472f6aca82f2273d185e4d41",
                  "base.en-encoder.int8.onnx": "ef6b936f4c9b1d90a3b68634b60c4ed8576b26172b33c2535ec0e933c9edb823",
                  "base.en-tokens.txt": "306cd27f03c1a714eca7108e03d66b7dc042abe8c258b44c199a7ed9838dd930"}}
def sha(f):
    h = hashlib.sha256()
    with open(f, "rb") as s:
        for b in iter(lambda: s.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def bad(): return [(d, f) for d, w in WANT.items() for f, x in w.items() if not os.path.exists(os.path.join(d, f)) or sha(os.path.join(d, f)) != x]
b = bad()
if "--check" in sys.argv:
    print("MODELS_OK" if not b else "MODELS_DIFFER: " + ", ".join(f for d, f in b)); sys.exit(1 if b else 0)
os.makedirs(STT_DIR, exist_ok=True)
for d, f in b:
    if d != PARAKEET: continue
    os.makedirs(d, exist_ok=True); p = os.path.join(d, f); print("downloading Parakeet", f, "...", flush=True)
    urllib.request.urlretrieve(HF + f, p + ".part")
    if sha(p + ".part") != WANT[d][f]: os.remove(p + ".part"); sys.exit(f"{f}: the download is not the owner's version, stopped")
    os.replace(p + ".part", p)
if any(d == WHISPER for d, f in b):
    arc = WHISPER + ".tar.bz2"; print("downloading Whisper base.en ...", flush=True); urllib.request.urlretrieve(WURL, arc)
    with tarfile.open(arc, "r:bz2") as t:
        root = os.path.realpath(STT_DIR)
        for m in t.getmembers():  # refuse paths that would land outside STT_DIR
            if not os.path.realpath(os.path.join(STT_DIR, m.name)).startswith(root + os.sep): sys.exit("bad archive path: " + m.name)
        t.extractall(STT_DIR)
    os.remove(arc)
b = bad()
if b: sys.exit("MODELS_DIFFER after the download: " + ", ".join(f for d, f in b))
print("MODELS_OK in", STT_DIR)

"""Shared folders for the kit's scripts, the same on Windows, Linux and Mac.

WORK     = the work folder (the folder above tools/)
STT_DIR  = speech models; env STT_DIR, else WORK/models/stt
FONTS    = WORK/assets/fonts
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(HERE)
STT_DIR = os.environ.get("STT_DIR") or os.path.join(WORK, "models", "stt")
FONTS = os.path.join(WORK, "assets", "fonts")
WHISPER = os.path.join(STT_DIR, "sherpa-onnx-whisper-base.en")
PARAKEET = os.path.join(STT_DIR, "sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8")

"""cut_check.py — refuse any cut that throws away spoken words.

Added 2026-11-29 after C05 ("It's 12% lactic acid") was cut to "lact".
STT word timestamps drift 0.2-0.4 s on crammed lines, so a cut placed from
timestamps can land inside a word. This check transcribes the audio that each
cut REMOVES (head before in-point, tail after out-point). If that removed audio
contains a real word, the cut is wrong: re-roll the clip (or move the cut into
a real pause) before rendering.

Usage:  python3 cut_check.py cuts.json
        cuts.json = {"clips/C05.mp4": [0.44, 7.65], ...}   (in, out in seconds)
Exit code 1 if any cut fails. Needs sherpa-onnx + whisper base.en
(run tools/setup_models.py once).
"""
import sys, json, glob, os, re, subprocess
import numpy as np, sherpa_onnx
from kitpaths import WHISPER

M = WHISPER + os.sep
enc = [f for f in glob.glob(M + '*encoder*.onnx') if 'int8' in f][0]
dec = [f for f in glob.glob(M + '*decoder*.onnx') if 'int8' in f][0]
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=enc, decoder=dec, tokens=glob.glob(M + '*tokens.txt')[0])

def audio(f):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, dtype=np.float32)

def words(x):
    if len(x) < 1600:  # < 0.1 s
        return []
    x = np.concatenate([np.zeros(8000, np.float32), x, np.zeros(8000, np.float32)])
    s = rec.create_stream(); s.accept_waveform(16000, x); rec.decode_stream(s)
    t = re.sub(r'\[[^\]]*\]?|\([^)]*\)?', ' ', s.result.text)  # drop [MUSIC], (static), [BLANK_AUDIO ...
    return re.findall(r"[A-Za-z0-9']+", t)

cuts = json.load(open(sys.argv[1])); bad = 0
for clip, (a_in, a_out) in cuts.items():
    a = audio(clip)
    head = words(a[:int(a_in * 16000)]) if a_in > 0.1 else []
    tail = words(a[int(a_out * 16000):])
    ok = not head and not tail
    bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {clip}  in={a_in:.2f} out={a_out:.2f}  removed head: {' '.join(head) or '-'}  removed tail: {' '.join(tail) or '-'}")
print('ALL CUTS SAFE' if not bad else f'{bad} UNSAFE CUT(S): re-roll those clips or move the cut into a real pause')
sys.exit(1 if bad else 0)

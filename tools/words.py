import sys, numpy as np, sherpa_onnx
from stt_qc import audio
from kitpaths import PARAKEET as M
_r=None
def rec():
    global _r
    if _r is None:
        _r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=f'{M}/encoder.int8.onnx',decoder=f'{M}/decoder.int8.onnx',joiner=f'{M}/joiner.int8.onnx',tokens=f'{M}/tokens.txt',model_type='nemo_transducer',num_threads=2)
    return _r
def words(path):
    a=audio(path); r=rec(); s=r.create_stream(); s.accept_waveform(16000,a); r.decode_stream(s)
    res=s.result; return res.text, list(zip(res.tokens,res.timestamps)), len(a)/16000
if __name__=='__main__':
    t,tok,d=words(sys.argv[1]); print(t); print('first',tok[0][1] if tok else None,'last',tok[-1][1] if tok else None,'dur',d)

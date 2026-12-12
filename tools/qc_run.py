# Usage: python qc_run.py JOB   (clips in JOB/clips, one JOB/qc/<clip>.txt script file per clip)
import sys,re,difflib,json,numpy as np,glob,os
J=os.path.abspath(sys.argv[1])
from stt_qc import rec,audio,text,norm,script_lines
r=rec(); out=[]
for f in sorted(glob.glob(os.path.join(J,'clips','*.mp4'))):
    cid=os.path.basename(f)[:-4]; pid=cid if os.path.exists(os.path.join(J,'qc',cid+'.txt')) else cid[:3]
    want=' '.join(script_lines(open(os.path.join(J,'qc',pid+'.txt')).read()))
    a=audio(f); heard=text(r,a); hw,ww=norm(heard),norm(want)
    sm=difflib.SequenceMatcher(None,ww,hw); cov=sum(b.size for b in sm.get_matching_blocks())/max(1,len(ww))
    tail=all(w in hw[-8:] for w in ww[-3:]); edb=20*np.log10(float(np.sqrt(np.mean(a[-4000:]**2)))+1e-9)
    v='OK'
    if cov<0.85: v='MISSING_WORDS'
    if not tail: v='TAIL?'
    if edb>-25: v='CUT_OFF_END'
    print(f'{cid:5s} {v:13s} cov={cov:.2f} end={edb:.0f}dB | {heard}')
    out.append(dict(clip=cid,v=v,cov=round(cov,2),end=round(edb,1),heard=heard,want=want))
json.dump(out,open(os.path.join(J,'qc','stt.json'),'w'),indent=1)

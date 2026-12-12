import json,sys,os,re,difflib,numpy as np
from stt_qc import rec,audio,text,norm
J=sys.argv[1]; only=sys.argv[2].split(',') if len(sys.argv)>2 else None
P=json.load(open(J+'/clips_plan.json'))['prompts']; r=rec(); out=[]
for cid in ['C01a','C01b','C02','C03','C04a','C04b','C05','C06','C07','C08','C09','C10','C11','C12','C13']:
    if only and cid not in only: continue
    f=f'{J}/clips/{cid}.mp4'; a=audio(f); heard=text(r,a)
    want=' '.join(re.findall(r'"([^"]+)"\s*\((?:SAYS|NEED)',P[cid])); hw,ww=norm(heard),norm(want)
    sm=difflib.SequenceMatcher(None,ww,hw); cover=sum(b.size for b in sm.get_matching_blocks())/max(1,len(ww))
    tail_ok=all(w in hw[-8:] for w in ww[-3:]); end_db=20*np.log10(float(np.sqrt(np.mean(a[-4000:]**2)))+1e-9)
    v='OK'
    if cover<0.85: v='MISSING_WORDS'
    if not tail_ok: v='CUT_OFF_END'
    if end_db>-25: v='CUT_OFF_END'
    out.append(dict(clip=cid,verdict=v,cover=round(cover,2),end_db=round(end_db,1),heard=heard))
    print(f'{cid:5s} {v:13s} cover={cover:.2f} end={end_db:.0f}dB | {heard}')
json.dump(out,open(J+'/qc/stt.json','w'),indent=1)

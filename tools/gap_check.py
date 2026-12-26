"""gap_check.py "jobs/<batch> - <slug>" ... : pauses of 0.18 s or more in the newest final, measured against the speech level around them (not a fixed level), with the clip and the second inside the clip. Owner flags 2026-12-26: pauses the fixed-level check missed. Aim: nothing of 0.25 s or more except the video's last 0.3 s."""
import sys,os,json,subprocess,glob
import numpy as np
for s in sys.argv[1:]:
    J=s.rstrip('/')
    F=max(glob.glob(J+'/final/*_captions.mp4') or glob.glob(J+'/final/*.mp4'),key=os.path.getmtime)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-af','highpass=f=150','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
    h=160;n=len(x)//h;l=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)+1)/32768)
    e=json.load(open(J+'/input/pack.json'))['edit'];p=json.load(open(J+'/input/pack.json'))
    seg=[];t=0
    for c in sorted((c for c in p['clips'] if c.get('line')),key=lambda c:c['n']):
        k=str(c['n']);a=e['start_at'].get(k,0);b=e['end_at'].get(k)
        if b is None:continue
        for d in sorted((e.get('drop') or {}).get(k,[]) or []):
            if d[0]>a: seg.append((t,k,a,d[0]));t+=d[0]-a
            a=max(a,d[1])
        seg.append((t,k,a,b));t+=b-a
    print('==',s,'len',round(n/100,2),'map',round(t,2))
    st=None
    for i in range(n+1):
        q=i<n and l[i]<np.percentile(l[max(0,i-150):i+150],85)-22
        if q and st is None:st=i
        if not q and st is not None:
            if i-st>=18:
                T=st/100;g=[z for z in seg if z[0]<=T+.02][-1]
                print(f'  {T:.2f}-{i/100:.2f} ({(i-st)/100:.2f}s) C{g[1]} @{g[2]+T-g[0]:.2f}  lvl {l[st:i].mean():.0f}')
            st=None

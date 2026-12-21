"""hidden_cuts.py <job folder>.. : hard cuts hidden inside the used part of each talking clip (2026-12-21). A cut 1-5 frames from the start or end of a
shot flashes a leftover frame at the shot change: move edit.start_at / end_at past it. Elsewhere: look at it (a splice under a cutaway is fine)."""
import json,glob,re,subprocess,os
import numpy as np
from concurrent.futures import ThreadPoolExecutor as T
import sys
def one(a):
    s,n,x,y=a
    f=max(glob.glob(os.path.join(glob.escape(s),f"clips/C{n:02d}.mp4"))+glob.glob(os.path.join(glob.escape(s),f"clips/C{n:02d}_r*.mp4")),key=os.path.getmtime)
    r=subprocess.run(["ffmpeg","-v","error","-threads","1","-i",f,"-an","-vf","scale=54:96:flags=area,format=gray","-f","rawvideo","-"],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,96,54).astype(np.int16); d=np.abs(a[1:]-a[:-1]).mean((1,2))
    out=[]
    for i in range(len(d)):
        nb=np.r_[d[max(0,i-4):i],d[i+1:i+5]]
        if d[i]>7 and d[i]>3*np.median(nb): 
            t=(i+1)/24
            if x-.02<=t<=y+.02: out.append(f"{t:.3f}(d{d[i]:.0f}, {round((t-x)*24)}f from start, {round((y-t)*24)}f to end)")
    return f"{os.path.basename(s)} C{n:02d} {x}-{y}: {out}" if out else None
jobs=[]
for s in [a.rstrip("/") for a in sys.argv[1:]]:
    L=open(s+"/edit/auto_edit.log").read()
    seg={}
    for m in re.finditer(r"SEG C(\d+) ([\d.]+)-([\d.]+) at",L): seg[int(m[1])]=(float(m[2]),float(m[3]))
    jobs+=[(s,n,x,y) for n,(x,y) in seg.items()]
print(len(jobs),"segments",flush=True)
with T(5) as ex:
    for r in ex.map(one,jobs):
        if r: print(r,flush=True)

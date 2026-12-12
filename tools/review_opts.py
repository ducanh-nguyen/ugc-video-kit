# usage: review_opts.py job:n [job:n ...]  -> adds all generated options of those photos to /root/review/manifest.json
# (user 2026-12-10: the user picks between options on the review page; Claude does not view them)
import json,sys,os,glob,hashlib,re
from PIL import Image
m=json.load(open("/root/review/manifest.json")); out=[]
want={}
for a in sys.argv[1:]:
    j,n=a.rsplit(":",1); want.setdefault(j,set()).add(int(n))
for v in m["videos"]:
    for ph in v["photos"]:
        if ph["n"] not in want.get(v["job"],()): continue
        d=f"/root/ugc-video-kit/jobs/2026-12-10 - {v['job']}/frames"
        pick=open(f"{d}/F{ph['n']:02d}.png","rb").read() if os.path.exists(f"{d}/F{ph['n']:02d}.png") else None
        opts=[];picked=None
        for f in sorted(glob.glob(f"{d}/F{ph['n']:02d}_*.png")):
            k=int(re.search(r"_(\d+)\.png$",f).group(1)); b=open(f,"rb").read(); h=hashlib.md5(b).hexdigest()[:8]
            src=f"img/{v['job']}/P{ph['n']:02d}_o{k}_{h}.jpg"
            if not os.path.exists("/root/review/"+src):
                Image.open(f).convert("RGB").resize((720,1290)).save("/root/review/"+src,quality=84)
            opts.append({"k":k,"src":src}); out.append(src)
            if pick==b: picked=k
        ph["options"]=opts; ph["picked"]=picked
json.dump(m,open("/root/review/manifest.json","w"),indent=1)
print("\n".join(out))

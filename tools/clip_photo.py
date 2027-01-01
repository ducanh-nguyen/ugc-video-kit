"""clip_photo.py (KIT_BATCH set): first frame of every clip against the photo picked for it. A clip listed here was made from another photo: bin/reclip it."""
import glob,json,os,sys,numpy as np,cv2
B=os.environ.get('KIT_BATCH') or sys.exit('set KIT_BATCH')
for j in sorted(glob.glob(f'/root/ugc-video-kit/jobs/{B} - *')):
  a=json.load(open(j+'/input/pack.json')); o=[]
  for c in a['clips']:
    t=sorted(glob.glob(f"{j}/clips/C{c['n']:02d}.mp4")+glob.glob(f"{j}/clips/C{c['n']:02d}_r*.mp4"),key=os.path.getmtime)
    if not t: continue
    ok,g=cv2.VideoCapture(t[-1]).read(); p=cv2.imread(f"{j}/frames/F{int(c['image']):02d}.png")
    f=lambda i:cv2.GaussianBlur(cv2.resize(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(90,160)),(5,5),0).astype(float)
    r=np.corrcoef(f(g).ravel(),f(p).ravel())[0,1]
    if r<.93: o.append(f"C{c['n']:02d}(P{c['image']}) {r:.2f}")
  print(j.split(' - ')[1],o)

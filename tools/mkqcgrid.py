# Usage: mkqcgrid.py JOBDIR  -> JOBDIR/edit/qcgrid/gNN.jpg : every frame of the final at 4 fps, 270x480, 5x3 per sheet, timestamped
import sys,os,glob,subprocess
from PIL import Image,ImageDraw
J=sys.argv[1]; f=sorted(glob.glob(J+"/final/*_captions.mp4"))[0]
o=J+"/edit/qcgrid"; os.makedirs(o,exist_ok=True); [os.remove(x) for x in glob.glob(o+"/*.jpg")]
w,h,fps=270,480,4
raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-vf",f"fps={fps},scale={w}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
n=len(raw)//(w*h*3); per=15
for s in range(0,n,per):
    sh=Image.new("RGB",(w*5,(h+22)*3),"white"); d=ImageDraw.Draw(sh)
    for k in range(s,min(n,s+per)):
        i=k-s; x,y=(i%5)*w,(i//5)*(h+22)
        sh.paste(Image.frombytes("RGB",(w,h),raw[k*w*h*3:(k+1)*w*h*3]),(x,y+22)); d.text((x+4,y+5),f"{k/fps:.2f}s",fill="black")
    sh.save(f"{o}/g{s//per:02d}.jpg",quality=88)
print(n,"frames",(n+per-1)//per,"sheets")

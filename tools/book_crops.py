# Book close-up = crop of the picked book photo (playbook 2026-12-10 rule), replacing the separately generated close-up.
# Usage: edit the B table (job: book photo, close-up photo, centre x, top y, width) first; see PLAYBOOK 2026-12-11 book close-up entry.
import json,os,shutil
from PIL import Image,ImageFilter
B={ # job: (book photo, close-up photo, centre x, TOP edge y (at/below the chin: no mouth in a voiceover shot), crop width) as fractions
"baked-oats-greek-grandma":(13,14,.475,.52,.48),"baked-oats-korean-chef":(13,14,.615,.52,.48),"baked-oats-mexican-grandma":(13,14,.575,.58,.42),
"immunity-tea-greek-grandma":(12,13,.50,.51,.49),"immunity-tea-korean-chef":(12,13,.515,.52,.48),"immunity-tea-mexican-grandma":(12,13,.585,.56,.44),
"tree-drink-greek-grandma":(10,11,.50,.55,.45),"tree-drink-korean-chef":(10,11,.48,.55,.45),"tree-drink-mexican-grandma":(10,11,.53,.555,.445)}
for j,(b,c,cx,ty,cw) in B.items():
    d=f"/root/ugc-video-kit/jobs/2026-12-11 - xmas-{j}"
    im=Image.open(f"{d}/frames/F{b:02d}.png").convert("RGB"); W,H=im.size
    w=round(cw*W); h=round(w*16/9)
    x0=min(max(0,round(cx*W-w/2)),W-w); y0=min(max(0,round(ty*H)),H-h)
    cr=im.crop((x0,y0,x0+w,y0+h)).resize((720,1280),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2))
    f=f"{d}/frames/F{c:02d}.png"
    if not os.path.exists(f+".generated"): shutil.copy(f,f+".generated")
    cr.save(f); cr.save(f"/root/bookcrop_{j}.jpg",quality=90)
    s=json.load(open(f"{d}/flow_api.json"))
    r=s.setdefault("photos_replaced",{}); p=s["photos"].pop(str(c),None)
    if p: r[str(c)]=p
    s["picks"][str(c)]={"file":f"frames/F{c:02d}.png","note":f"crop of F{b:02d} book photo, user rule 2026-12-10"}
    json.dump(s,open(f"{d}/flow_api.json","w"),indent=1)
    print(j,"F%02d <- crop of F%02d"%(c,b),(x0,y0,w,h))

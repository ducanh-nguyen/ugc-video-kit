"""ugc_scenes.py JOB... : UGC "green screen" overlays of the azelaic skincare videos (owner 2026-12-28: "should have a UGC style like the inspiration video";
"for the claires overlay are all good"). Draws the charts, routine card, calendars and TikTok texts into <job>/input/cards and writes edit.keyed:
the speaker is cut out SMALL (head and chest) over a full-screen moving picture or chart. Real clips are joined in auto_edit.py (cards_pip.keyed_clip)."""
import sys,math,os,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=os.path.join(KIT,'assets','skincare','azelaic')+'/'; W,H=1080,1920; S=2
TT=os.path.join(KIT,'tools','TikTokSans.ttf'); SER=os.path.join(KIT,'tools','talking-clip-cut','cove-style','InstrumentSerif-Italic.ttf')
def F(z,w=700):
    f=ImageFont.truetype(TT,int(z)); ax=f.get_variation_axes(); f.set_variation_by_axes([w if 'eight' in str(a['name']) else a['default'] for a in ax]); return f
def emo(ch,z):
    e=Image.new('RGBA',(136,128)); ImageDraw.Draw(e).text((0,0),ch,font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109),embedded_color=True); return e.resize((int(z*1.06),int(z)),Image.LANCZOS)
def text(im,lines,y,z=62,x=540,w=700,stroke=7):   # white TikTok text with black outline
    d=ImageDraw.Draw(im); f=F(z,w)
    for i,l in enumerate(lines): d.text((x,y+i*z*1.22),l,font=f,fill='white',anchor='mm',stroke_width=stroke,stroke_fill='black')
GR=((233,241,226),(62,110,70),(196,219,187)); LI=((240,233,250),(104,72,158),(214,199,238))
def icon(d,k,x,y,r,c,soft):   # simple drawn icons, supersampled
    d.ellipse([x-r,y-r,x+r,y+r],fill=soft); L=int(r*.09); P=lambda *q:[(x+a*r,y+b*r) for a,b in q]
    if k=='spot':
        d.rounded_rectangle([x-.72*r,y+.0*r,x+.72*r,y+.6*r],int(.12*r),fill=(243,190,170)); [d.ellipse([x+a*r-.13*r,y+.16*r,x+a*r+.13*r,y+.38*r],fill=(140,84,62)) for a in(-.4,0,.4)]; d.line(P((-.5,-.55),(.5,-.05)),fill=c,width=L*2); d.line(P((.5,-.55),(-.5,-.05)),fill=c,width=L*2)
    if k=='turn':
        d.rounded_rectangle([x-.72*r,y+.1*r,x+.72*r,y+.62*r],int(.12*r),fill=(243,190,170))
        for a in(-.42,0,.42): d.line(P((a,.45),(a,-.5)),fill=c,width=L*2); d.polygon(P((a-.17,-.4),(a+.17,-.4),(a,-.68)),fill=c)
    if k=='pore':
        d.rounded_rectangle([x-.75*r,y-.18*r,x+.75*r,y+.68*r],int(.12*r),fill=(243,190,170)); d.ellipse([x-.24*r,y-.1*r,x+.24*r,y+.56*r],fill='white',outline=c,width=L); d.rectangle([x-.13*r,y-.2*r,x+.13*r,y+.05*r],fill='white')
        for a in(-.35,0,.35): d.line(P((a*.7,-.34),(a*1.2,-.62)),fill=c,width=L)
    if k=='bact':
        for a,b,q in((-.3,-.25,.17),(.28,-.3,.13),(.05,.12,.2),(-.35,.35,.12),(.4,.3,.14)): d.ellipse([x+(a-q)*r,y+(b-q)*r,x+(a+q)*r,y+(b+q)*r],fill=c)
        d.ellipse([x-.86*r,y-.86*r,x+.86*r,y+.86*r],outline=(200,70,70),width=L*2); d.line(P((-.6,.6),(.6,-.6)),fill=(200,70,70),width=L*2)
    if k=='calm':
        d.polygon(P((0,-.66),(.55,-.42),(.5,.2),(0,.68),(-.5,.2),(-.55,-.42)),fill=c); d.line(P((-.24,.0),(-.04,.22),(.28,-.2)),fill='white',width=L*2,joint='curve')
    if k=='sink':
        d.rounded_rectangle([x-.72*r,y+.0*r,x+.72*r,y+.62*r],int(.12*r),fill=(243,190,170))
        for a in(-.42,0,.42): d.line(P((a,-.62),(a,.25)),fill=c,width=L*2); d.polygon(P((a-.17,.18),(a+.17,.18),(a,.48)),fill=c)
    if k=='coll':
        d.rounded_rectangle([x-.72*r,y-.5*r,x+.72*r,y+.55*r],int(.12*r),fill=(243,190,170))
        for b in(-.28,.02,.32): d.line([(x+(t/10-.6)*r,y+(b+.1*math.sin(t*1.1))*r) for t in range(13)],fill=c,width=L*2,joint='curve')
ROW=[[('spot','Blocks new','dark pigment'),('pore','Keeps pores','from clogging'),('bact','Kills acne','bacteria'),('calm','Calms','redness')],[('turn','Fades spots:','faster turnover'),('pore','Keeps pores','from clogging'),('sink','Helps azelaic','sink in deeper'),('coll','Boosts','collagen')]]
def chart(hot=()):
    im=Image.new('RGB',(W*S,H*S),(250,247,241)); d=ImageDraw.Draw(im)
    for c,(bg,ink,soft) in enumerate((GR,LI)):
        x0=(20+c*525)*S; x1=x0+515*S; d.rounded_rectangle([x0,150*S,x1,1590*S],36*S,fill=bg); m=(x0+x1)//2
        d.text((m,235*S),"what it does",font=ImageFont.truetype(SER,46*S),fill=ink,anchor='mm'); d.text((m,300*S),("azelaic acid","tretinoin")[c],font=F(66*S,800),fill=ink,anchor='mm')
        d.rounded_rectangle([m-70*S,352*S,m+70*S,358*S],3*S,fill=ink)
        for r,(k,a,b) in enumerate(ROW[c]):
            y=(515+r*285)*S; on=(c,r) in hot
            if on: d.rounded_rectangle([x0+12*S,y-128*S,x1-12*S,y+128*S],30*S,fill='white',outline=ink,width=6*S)
            icon(d,k,x0+108*S,y,80*S,ink,soft); 
            for q,t in((-24,a),(24,b)): d.text((x0+204*S,y+q*S),t,font=F(38*S,800 if on else 650),fill=ink if on else (70,70,74),anchor='lm')
    return im.resize((W,H),Image.LANCZOS)
def grad(a,b):
    g=Image.new('RGB',(1,H)); [g.putpixel((0,y),tuple(int(a[k]+(b[k]-a[k])*y/H) for k in range(3))) for y in range(H)]; return g.resize((W,H))
PEACH=((255,205,178),(244,150,140))
def tube(d,x,y,h,body,stripe):
    w=h*.42; d.polygon([(x-w*.5,y-h*.5),(x+w*.5,y-h*.5),(x+w*.36,y+h*.28),(x-w*.36,y+h*.28)],fill=body,outline=(150,140,150),width=3); d.rectangle([x-w*.45,y-h*.28,x+w*.45,y-h*.14],fill=stripe); d.rounded_rectangle([x-w*.3,y+h*.28,x+w*.3,y+h*.5],6,fill=(250,250,250),outline=(150,140,150),width=3)
def item(d,k,x,y):
    if k=='wash': d.rounded_rectangle([x-34,y-30,x+34,y+66],14,fill=(255,255,255),outline=(150,140,150),width=3); d.rectangle([x-9,y-56,x+9,y-30],fill=(150,140,150)); d.line([(x-34,y-58),(x+12,y-58)],fill=(150,140,150),width=12); d.rectangle([x-34,y+0,x+34,y+24],fill=(170,210,230))
    if k=='aze': tube(d,x,y,140,(255,255,255),(62,150,90))
    if k=='tret': tube(d,x,y,140,(255,255,255),(178,150,220))
    if k=='cica': tube(d,x,y,140,(255,255,255),(40,130,215))
    if k=='jar': d.rounded_rectangle([x-56,y-14,x+56,y+56],16,fill=(255,255,255),outline=(150,140,150),width=3); d.ellipse([x-44,y-52,x+44,y+6],fill=(255,248,236),outline=(150,140,150),width=3)
    if k=='spf': tube(d,x,y,140,(255,226,140),(245,160,50))
def ampm(hot=()):
    im=grad(*PEACH).resize((W*S,H*S)); d=ImageDraw.Draw(im); o=Image.new('RGB',(W,H)); im=grad(*PEACH); d=ImageDraw.Draw(im)
    d.rounded_rectangle([90,130,990,1290],34,fill=(255,252,246))
    for c,(t,e,bg,ink,rows) in enumerate((("AM","☀️",(255,240,208),(150,92,20),[('wash','cleanser',''),('aze','azelaic acid','every morning'),('jar','moisturizer',''),('spf','SPF 30+','always')]),("PM","🌙",(230,221,248),(84,60,140),[('wash','cleanser',''),('tret','tretinoin','every 3rd night'),('jar','moisturizer',''),('cica','cicaplast','the other nights')]))):
        x0=110+c*435; d.rounded_rectangle([x0,150,x0+425,290],26,fill=bg); d.text((x0+165,222),t,font=F(84,850),fill=ink,anchor='mm'); e=emo(e,84); im.paste(e,(x0+245,176),e)
        for r,(k,a,b) in enumerate(rows):
            y=415+r*240; on=(c,r) in hot; d.rounded_rectangle([x0,y-110,x0+425,y+110],26,fill=bg if on else (250,245,238),outline=ink if on else None,width=6); item(d,k,x0+82,y) if k not in('aze','tret','cica') else None
            if k in('aze','tret','cica'): q=Image.open(A+f't_{k}.png'); q=q.resize((round(q.width*206/q.height),206),Image.LANCZOS); im.paste(q,(x0+82-q.width//2,y-103),q)
            d.text((x0+162,y-(20 if b else 0)),a,font=F(42,800),fill=ink if on else (70,66,70),anchor='lm'); b and d.text((x0+162,y+28),b,font=F(29,560),fill=(110,104,110),anchor='lm')
    return im
def cal(title,on):
    im=grad((74,64,120),(150,112,170)); d=ImageDraw.Draw(im); d.rounded_rectangle([70,130,1010,1000],34,fill=(255,252,246)); d.text((540,215),title,font=F(58,850),fill=(84,60,140),anchor='mm'); d.text((540,280),"purple = tretinoin night",font=F(36,560),fill=(110,104,110),anchor='mm')
    for i in range(21):
        x=104+(i%7)*126; y=340+(i//7)*210; o=i in on; d.rounded_rectangle([x,y,x+114,y+190],22,fill=(140,104,200) if o else (238,233,226)); d.text((x+57,y+42),str(i+1),font=F(40,800),fill='white' if o else (140,132,136),anchor='mm')
        if o: e=emo("🌙",70); im.paste(e,(x+20,y+88),e)
        else: d.ellipse([x+45,y+112,x+69,y+136],fill=(214,206,198))
    return im
SPOTS,SHELF,GEL,NIGHT,BALM=25,24,26,27,28   # clip numbers of the pictures that run behind the speaker
def plan():   # line -> (background, small speaker w, x, bottom)
    every3=set(range(2,21,3)); T=lambda *a,**k:('text',a,k)
    return {1:(('clip',SHELF,T(["azelaic acid","+ tretinoin","= the combo"],330,72,x=310)),440,640,740),
     2:(('clip',SPOTS,T(["texture + dark spots?","this is the combo"],250,72)),500,0,1560),
     3:(ampm(),560,500,1600), 4:(chart({(0,0)}),560,510,1600), 5:(chart({(1,0)}),560,0,1600), 6:(chart({(0,1),(1,1)}),600,240,1640), 7:(chart({(0,2)}),560,510,1500),
     9:(chart({(1,2)}),560,0,1500), 10:(chart({(1,3)}),560,0,1330), 11:(ampm(),600,240,1640), 12:(ampm({(0,1)}),560,510,1640),
     13:(cal("tretinoin: every 3rd night",every3),640,220,1720), 14:(cal("then build up to nightly",set(range(2,9,3))|set(range(9,14,2))|set(range(14,21))),640,220,1720),
     15:(cal("every other night is ok too",set(range(1,21,2))),640,220,1720), 16:(ampm({(0,2),(1,2)}),560,0,1640),
     17:(('clip',BALM,T(["cicaplast balm B5+"],200,72)),460,0,1560), 18:(('clip',GEL,T(["soothing while your","skin gets used to it"],250,68)),480,0,1560),
     19:(('clip',NIGHT,T(["for non-tretinoin nights"],200,66)),440,0,1580)}
BOX={SPOTS:(110,50,1080,1774),GEL:(130,190,1050,1826),NIGHT:(40,80,1040,1858)}   # part of the clip to show; a job can set its own in edit.scene_box {"27": [x0,y0,x1,y1]}
def hook(job,h):
    """The inspo's hook, own words and pictures (owner flags 2026-12-28: "Double-check the hook matches the inspo video"): line 1 = crowded products on top, the three tubes below, small speaker
    upper left with a quote; line 2 = the woman's selfie, then from h["split"] (seconds in the raw clip 2, the word "your") a gradient with textured skin on top and clear skin below.
    edit.hook = {"shelf": 19, "spots": 14, "clear": 20, "split": 5.76, "top": [x0,y0,x1] and "tubes": [x0,y0,x1] on a 1080-wide picture, "quote": [...], "text": [...], "labels": [...]}"""
    import cv2,subprocess,numpy as np
    D=os.path.join(job,'input','cards'); fr=lambda n:cv2.imread(os.path.join(job,'frames',f'F{n:02d}.png')); cl=lambda n:os.path.join(job,'takes',f'C{n:02d}.mp4')
    def wide(im): return cv2.resize(im,(W,round(im.shape[0]*W/im.shape[1])),interpolation=cv2.INTER_CUBIC)
    def move(im,b,w,hh,t,T,z=.07,ph=0.):   # slow push in with a little hand sway, like a phone held over the products
        k=w/(b[2]-b[0])*(1+.02+z*t/T); cx=(b[0]+b[2])/2+3*math.sin(1.7*t+ph); cy=b[1]+hh*(b[2]-b[0])/w/2+3*math.sin(1.1*t+1+ph)
        return cv2.warpAffine(im,np.float32([[k,0,w/2-k*cx],[0,k,hh/2-k*cy]]),(w,hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    def png(lines,y,z,x,name): im=Image.new('RGBA',(W,H),(0,0,0,0)); text(im,lines,y,z,x=x); q=os.path.join(D,name); im.save(q); return cv2.imread(q,-1).astype(np.float32)
    def lay(f,t): a=t[...,3:]/255; return (t[...,:3]*a+f*(1-a)).astype(np.uint8)
    def run(n,name,draw):
        c=cv2.VideoCapture(cl(n)); fps=c.get(5) or 24; N=int(c.get(7)); out=os.path.join(D,name)
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',f'{fps}','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(N): p.stdin.write(draw(i/fps,N/fps).tobytes())
        p.stdin.close(); p.wait() and sys.exit('hook failed: '+out); return 'input/cards/'+name
    ok,tub=cv2.VideoCapture(cl(SHELF)).read(); shelf=wide(fr(h['shelf'])); TOP=770; tq=png(h['quote'],h.get('quote_y',330),62,730,'text01.png')
    def one(t,T): f=np.vstack([move(shelf,h['top'],W,TOP,t,T),move(tub,h['tubes'],W,H-TOP,t,T,ph=2.)]); return lay(f,tq)
    b1=run(1,'hook01.mp4',one)
    tx=png(h['text'],190,66,540,'text02.png'); g=np.array(grad((255,186,160),(214,120,190)))[...,::-1].copy(); pan=[(wide(fr(h['spots'])),50,h.get('spots_box',[300,380,1080])),(wide(fr(h['clear'])),1000,h.get('clear_box',[300,380,1080]))]; PW,PH=780,840; X=270
    lb=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lb)
    for (im,y,b),s in zip(pan,h['labels']):
        f=F(44,800); w=d.textlength(s,font=f); d.rounded_rectangle([X+PW-w-66,y+24,X+PW-22,y+96],24,fill=(255,255,255,240)); d.text((X+PW-44-w/2,y+60),s,font=f,fill=(120,40,84),anchor='mm')
    q=os.path.join(D,'labels02.png'); lb.save(q); lb=cv2.imread(q,-1).astype(np.float32); sp=cv2.VideoCapture(cl(SPOTS)); bx=(h.get('selfie_box') or BOX[SPOTS]); last=[None]
    m=Image.new('L',(PW,PH),0); ImageDraw.Draw(m).rounded_rectangle([0,0,PW-1,PH-1],30,fill=255); m=np.array(m)[...,None]/255.
    def two(t,T):
        if t<h['split']:
            ok,f=sp.read()
            if ok: last[0]=cv2.resize(f[bx[1]:bx[3],bx[0]:bx[2]],(W,H),interpolation=cv2.INTER_CUBIC)
            return lay(last[0],tx)
        f=g.copy(); u=t-h['split']
        for im,y,b in pan: f[y:y+PH,X:X+PW]=(move(im,b,PW,PH,u,T-h['split'],.05)*m+f[y:y+PH,X:X+PW]*(1-m)).astype(np.uint8)
        return lay(f,lb)
    b2=run(2,'hook02.mp4',two)
    return {'1':dict(w=h.get('w1',400),x=0,bottom=770,bg=b1),'2':dict(w=h.get('w2',440),x=0,bottom=1560,bg=b2)}
def main(job):
    pf=os.path.join(job,'input','pack.json'); p=json.load(open(pf,encoding='utf-8')); e=p['edit']; D=os.path.join(job,'input','cards'); os.makedirs(D,exist_ok=True); K={}
    for n,(bg,w,x,b) in plan().items():
        v={'w':w,'x':x,'bottom':b}
        if isinstance(bg,tuple):
            _,c,(_,a,k)=bg; im=Image.new('RGBA',(W,H),(0,0,0,0)); text(im,*a,**k); im.save(os.path.join(D,f'text{n:02d}.png')); v.update(bg=f'clip:{c}',text=f'input/cards/text{n:02d}.png')
            bx=(e.get('scene_box') or {}).get(str(c)) or BOX.get(c); bx and v.update(box=list(bx))
        else: bg.save(os.path.join(D,f'scene{n:02d}.png')); v['bg']=f'input/cards/scene{n:02d}.png'
        K[str(n)]=v
    if e.get('hook'): K.update(hook(job,e['hook']))
    e['keyed']=K; e['skip']=[SHELF,SPOTS,GEL,NIGHT,BALM]
    # word captions as in the inspo: low, on the small speaker's chest (never the face), strong shadow for the pale charts, until the CTA.
    # final_check.py and pausefix.py read the FIRST zone's start as the CTA start (pauses after it are not checked): the 9000 s entry keeps that check on.
    c=p.setdefault('captions',{}); c['shadow']='strong'; c['zones']=[{'start':9000,'end':9001,'y':1320},{'start':0,'end':{'clip':e.get('cta_clip',20),'at':'start'},'y':1440}]
    if e.get('hook'): c['zones'].insert(1,{'start':{'clip':2,'word':e['hook'].get('word','your'),'offset':-.05},'end':{'clip':3,'at':'start'},'y':935,'tag':'hook'})   # between the two pictures, never over a face
    json.dump(p,open(pf,'w',encoding='utf-8'),ensure_ascii=False,indent=1); print('UGC_SCENES',os.path.basename(job),len(K),'scenes')
def hook_only(job):   # "--hook JOB...": redo only the hook; hand-set speaker places and caption heights of the other scenes stay (Joon lost his in a full redo, 2026-12-28)
    pf=os.path.join(job,'input','pack.json'); p=json.load(open(pf,encoding='utf-8')); e=p['edit']; e['keyed'].update(hook(job,e['hook'])); z=[q for q in p['captions']['zones'] if q.get('tag')!='hook']
    z.insert(1,{'start':{'clip':2,'word':e['hook'].get('word','your'),'offset':-.05},'end':{'clip':3,'at':'start'},'y':935,'tag':'hook'}); p['captions']['zones']=z
    json.dump(p,open(pf,'w',encoding='utf-8'),ensure_ascii=False,indent=1); print('HOOK_ONLY',os.path.basename(job))
if __name__=='__main__': [hook_only(j) for j in sys.argv[2:]] if sys.argv[1:2]==['--hook'] else [main(j) for j in sys.argv[1:]]

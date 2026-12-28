"""Voice check: pitch (Hz) and distance from the character's usual voice, per spoken clip. A clip far from its neighbours
sounds like another person (owner flagged 4 such lines, 2026-12-26).  python tools/voice_check.py "jobs/<batch> - <slug>" ..."""
import subprocess,sys,json,re,glob,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
def feat(f):
    b=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","1","-ar","16000","-af","highpass=f=70","-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(b,np.float32); N=1024; H=256
    if len(x)<N*4: return None
    F=np.lib.stride_tricks.sliding_window_view(x,N)[::H]; e=20*np.log10(np.sqrt((F**2).mean(1))+1e-9)
    F=F[e>np.percentile(e,97)-18]; w=np.hanning(N); S=np.abs(np.fft.rfft(F*w,2*N))**2
    ac=np.fft.irfft(S)[:, :N]; ac/=ac[:,:1]+1e-12; ac/=np.fft.irfft(np.abs(np.fft.rfft(w,2*N))**2)[:N].clip(1e-3)/ (w**2).sum()
    lo,hi=16000//400,16000//70; k=ac[:,lo:hi].argmax(1); v=ac[:,lo:hi].max(1); ok=v>.6; f0=16000/(k[ok]+lo)
    if ok.sum()<8: return None   # no voice in it (silent cutaway): used to crash the whole check (2026-12-27)
    S=S[ok]; fr=np.fft.rfftfreq(2*N,1/16000); m=lambda h:2595*np.log10(1+h/700)
    ed=700*(10**(np.linspace(m(100),m(7500),29)/2595)-1); fb=np.array([np.clip(np.minimum((fr-a)/(b-a),(c-fr)/(c-b)),0,None) for a,b,c in zip(ed,ed[1:],ed[2:])])
    L=np.log(S@fb.T+1e-10); D=np.cos(np.pi*np.outer(np.arange(1,14),np.arange(27)+.5)/27); M=L@D.T
    return [float(np.median(f0)),float(np.percentile(f0,10)),float(np.percentile(f0,90)),int(ok.sum())]+list(map(float,M.mean(0)))
if __name__=="__main__":
    for s in sys.argv[1:]:
        fs=sorted(f for f in glob.glob(f"{s}/clips/C*.mp4") if int(re.search(r"/C(\d+)",f)[1])<20)
        with ProcessPoolExecutor(6) as ex: R=list(ex.map(feat,fs))
        fs=[f for f,r in zip(fs,R) if r]; A=np.array([r for r in R if r]); mu=np.median(A[:,4:],0); sd=A[:,4:].std(0)+1e-6
        print("==",s,"median pitch",round(np.median(A[:,0])))
        for f,r in zip(fs,A):
            print(os.path.basename(f)[:-4].ljust(8),"f0 %3d (%3d-%3d) n%3d  timbre %.2f"%(*r[:4],np.sqrt((((r[4:]-mu)/sd)**2).mean())))

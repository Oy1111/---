# finish_scan.py video... -> pr. video: grain-niveau, stop-motion-andel (2'ere), bevægelse, lysstyrke, mætning, palet
import sys, subprocess, numpy as np, json
from PIL import Image
def frames(v,t0,dur,w=144,h=256):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(dur),'-i',v,'-vf',f'scale={w}:{h},format=rgb24','-f','rawvideo','-'],capture_output=True)
    a=np.frombuffer(p.stdout,np.uint8); n=len(a)//(w*h*3); return a[:n*w*h*3].reshape(n,h,w,3).astype(np.float32)
def dur(v):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
res={}
for v in sys.argv[1:]:
    D=dur(v); ds=[];F=[]
    for k in (.2,.45,.7):
        f=frames(v,D*k,5); F.append(f[::15])
        g=f.mean(3); d=np.abs(np.diff(g,axis=0)).mean((1,2)); ds.append(d)
    d=np.concatenate(ds); gl=np.percentile(d,10)
    mov=d>max(3*gl,1.0)
    # stop-motion: i bevægelige stræk, hvor ofte er hver anden frame en "hold"-frame
    hold=(d<max(1.6*gl,.6)); pairs=0; tw=0
    for i in range(1,len(d)-1):
        if mov[i-1] or mov[i+1]:
            pairs+=1; tw+=hold[i]
    allf=np.concatenate(F); lum=allf.mean(3).mean(); 
    mx=allf.max(3); mn=allf.min(3); sat=((mx-mn)/(mx+1e-3)).mean()
    im=Image.fromarray(allf.reshape(-1,144,3)[:2000].astype(np.uint8)).quantize(6)
    pal=im.getpalette()[:18]; cnt=sorted(im.getcolors(),reverse=True)
    cols=['#%02x%02x%02x'%tuple(pal[i*3:i*3+3]) for _,i in cnt]
    res[v.split('/')[-1]]=dict(grain=round(float(gl),2),moving=round(float(mov.mean()),2),twos=round(tw/max(1,pairs),2),lum=round(float(lum)),sat=round(float(sat),2),pal=cols)
    print(v.split('/')[-1],json.dumps(res[v.split('/')[-1]]),flush=True)

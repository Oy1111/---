"""klargør: publikum -> matter (hvor meget af scenelyset slipper igennem), ild -> lysstyrke, telefonens skærm, crowdsurferen"""
import cv2,numpy as np,sys,subprocess,os
f32=np.float32
def klip(f,w,h,fps=30,t0=0,T=99,vf=''):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(T),'-i',f,'-vf',f'{vf}fps={fps},scale={w}:{h}:flags=lanczos,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,h,w)
def matte(g,lo=.16,hi=.70,s=14,sel=False):
    """g 0-1. Baggrundens lys gættes lokalt (største værdi i nabolaget, glattet), så lysets egen form forsvinder og kun omridset er tilbage"""
    h,w=g.shape;q=cv2.resize(g,(w//8,h//8),interpolation=cv2.INTER_AREA);b=cv2.dilate(q,np.ones((s,s)));b=cv2.GaussianBlur(b,(0,0),s*.8);b=np.maximum(b,np.percentile(b,75)*.55);b=cv2.resize(np.maximum(b,1e-3),(w,h));r=g/b
    if sel: lo=max(.12,float(np.percentile(r[h//3:],4))+.06);hi=lo+(.97-lo)*.62
    x=np.clip((r-lo)/(hi-lo),0,1);return x*x*(3-2*x)
if __name__=='__main__':
    n=sys.argv[1]
    if n[0]=='m':
        A=klip(f'pex/{n}.mp4',1280,720,30,float(sys.argv[2]),float(sys.argv[3]));U=np.lib.format.open_memmap(f'mat/{n}.npy','w+',np.uint8,A.shape)
        for i,a in enumerate(A): U[i]=(matte(a.astype(f32)/255,sel=len(sys.argv)>4)*255).astype(np.uint8)
        print(n,A.shape)
    if n[0]=='i':  # ild
        n=n[1:];A=klip(f'pex/m{n}.mp4',540,960 if n=='52284' else 304,30,float(sys.argv[2]),float(sys.argv[3]));np.save(f'mat/ild{n}.npy',A);print(n,A.shape,A.mean(),A.max())

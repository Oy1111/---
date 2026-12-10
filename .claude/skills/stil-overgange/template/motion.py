# motion.py video t0 dur : per frame -> mean abs diff to previous frame + global shift (phase correlation) 
import sys,subprocess,numpy as np
v,t0,d=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
w,h=int(sys.argv[4]) if len(sys.argv)>4 else 144,0
h=int(w*16/9)
raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(d),'-i',v,'-vf',f'scale={w}:{h},format=gray','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,h,w).astype(np.float32)
def shift(a,b):
    A=np.fft.fft2(a-a.mean());B=np.fft.fft2(b-b.mean());R=A*np.conj(B);R/=np.abs(R)+1e-9;r=np.fft.ifft2(R).real
    y,x=np.unravel_index(np.argmax(r),r.shape);y=y-h if y>h//2 else y;x=x-w if x>w//2 else x;return x,y
out=[]
for i in range(1,len(F)):
    md=np.abs(F[i]-F[i-1]).mean();sx,sy=shift(F[i],F[i-1])
    out.append((i,md,sx,sy))
for i,md,sx,sy in out: print(f"{t0+i/30:6.3f} diff={md:5.2f} shift=({sx:+d},{sy:+d}) {'#'*int(min(md,40))}")

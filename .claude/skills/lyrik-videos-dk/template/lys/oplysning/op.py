import sys,os,cv2,numpy as np,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ['ROD']); os.makedirs('kl',exist_ok=True)
import torch; torch.set_num_threads(1)
from opskaler import op
from klip import KL
i,n=int(sys.argv[1]),int(sys.argv[2]); J=[]; KUN=sys.argv[3:]
if KUN: KL={k:v for k,v in KL.items() if k in KUN}
for p in (0,1):
    for k,(f,t0,d,cx,b) in KL.items():
        J+=[(k,f,t0,cx,b,j) for j in range(int(d*24)+1) if j%2==p and not (k=='tv' and j>4)]
print(len(J)); C={}
for q,(k,f,t0,cx,b,j) in enumerate(J):
    if q%n!=i: continue
    u=f'kl/{k}_{j:03d}.jpg'
    if os.path.exists(u): continue
    c=C.setdefault(f,cv2.VideoCapture(f'film/{f}.mp4')); fps=c.get(5); c.set(cv2.CAP_PROP_POS_FRAMES,round((t0+j/24)*fps)); ok,I=c.read(); h,w=I.shape[:2]
    if w!=640 or h!=480: I=cv2.resize(I,(640,480),interpolation=cv2.INTER_AREA)
    x0=int(np.clip(cx*640-b/2,8,632-b)); I=I[8:472,x0:x0+b]; g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY)
    t=time.time(); O=cv2.cvtColor(op(cv2.merge([g,g,g])),cv2.COLOR_BGR2GRAY); s=1460/464 if b<600 else 2.0
    if b>470 and b<600: s=2.4
    S=(round(b*s),round(464*s)); O=.72*cv2.resize(O,S,interpolation=cv2.INTER_AREA).astype(np.float32)+.28*cv2.resize(g,S,interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(u+'.tmp.jpg',np.clip(O,0,255).astype(np.uint8),[1,94]); os.replace(u+'.tmp.jpg',u)
    if q<8*n: print(k,j,round(time.time()-t,2),flush=True)
print('FAERDIG',flush=True)

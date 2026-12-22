import numpy as np,cv2,sys
from scipy.ndimage import map_coordinates,gaussian_filter
name,W,H,srcw,buoy,cool,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7])
import os;os.makedirs(name,exist_ok=True)
rng=np.random.default_rng(seed)
T=np.zeros((H,W),np.float32);u=np.zeros_like(T);v=np.zeros_like(T)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
kx=np.fft.fftfreq(W)[None]*2*np.pi;ky=np.fft.fftfreq(H)[:,None]*2*np.pi;k2=kx**2+ky**2;k2[0,0]=1
N,LOOP,WARM=80,16,70
F=[];x01=np.linspace(-1,1,W)
for f in range(WARM+N+LOOP):
    for s in range(2):
        bx=xx-u;by=yy-v
        T=map_coordinates(T,[by,bx],order=1,mode='constant');u2=map_coordinates(u,[by,bx],order=1,mode='nearest');v=map_coordinates(v,[by,bx],order=1,mode='nearest');u=u2
        n=gaussian_filter(rng.random(W),W/28)*1.0;n=(n-n.min())/(np.ptp(n)+1e-6)
        src=np.clip((srcw-np.abs(x01))*5,0,1)*(.35+.9*n)
        T[H-10:H-2]=np.maximum(T[H-10:H-2],src[None])
        T=np.clip(T-cool*(.35+T*.9),0,1.3)
        v-=buoy*T
        w=np.roll(v,-1,1)-np.roll(v,1,1)-(np.roll(u,-1,0)-np.roll(u,1,0));a=np.abs(w)
        gx=np.roll(a,-1,1)-np.roll(a,1,1);gy=np.roll(a,-1,0)-np.roll(a,1,0);m=np.hypot(gx,gy)+1e-5
        u+=.38*gy/m*w;v-=.38*gx/m*w
        u+=(rng.random((1,W))-.5)*.02
        U=np.fft.fft2(u);V=np.fft.fft2(v);d=(kx*U+ky*V)/k2;u=np.real(np.fft.ifft2(U-kx*d)).astype(np.float32)*.995;v=np.real(np.fft.ifft2(V-ky*d)).astype(np.float32)*.995
        v[H-3:]=0;u[:, :2]=0;u[:,-2:]=0
    if f>=WARM: F.append(T.copy())
F=np.array(F)
for i in range(LOOP):
    a=(i+1)/(LOOP+1);F[i]=F[i]*a+F[N+i]*(1-a)
F=F[:N]
for i,t in enumerate(F):
    e=np.clip(t*1.15,0,1);rgb=np.stack([np.clip(e*3.0,0,1),np.clip(e*2.6-.62,0,1),np.clip(e*3-1.95,0,1)],-1)
    al=np.clip(e*2.4-.12,0,1)*np.clip((1-np.abs(x01))*7,0,1)*np.clip(yy/H*8,0,1)
    o=np.dstack([(rgb[...,::-1]*255),al*255]).astype(np.uint8);cv2.imwrite(f'{name}/f{i+1:03d}.png',cv2.resize(o,(W*2,H*2),interpolation=cv2.INTER_CUBIC))
cv2.imwrite(name+'_ark.jpg',np.hstack([(cv2.resize((np.stack([np.clip(t*3-1.95,0,1),np.clip(t*2.6-.62,0,1),np.clip(t*3,0,1)],-1)*255).astype(np.uint8),(W,H))) for t in F[::12]]))

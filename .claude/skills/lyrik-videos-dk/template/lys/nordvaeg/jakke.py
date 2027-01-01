"""Hele jakken som kort: højde, normal, skygge i dybden, maske. 600 px pr. dunfelt. Verden: x fra -4 til 4, y fra -.6 til 10.4 (op), lynlåsen i x=0."""
import numpy as np, cv2, numba as nb, sys, os, time
from multiprocessing import Pool
import stof
PU=600;X0,X1,Y0,Y1=-4.,4.,-.6,10.4;W=int((X1-X0)*PU);H=int((Y1-Y0)*PU)
ss=lambda a:(lambda q:q*q*(3-2*q))(np.clip(a,0,1))
KANT=np.interp
def krop(side):
    def f(u,v):
        e=KANT(v,[0,1,2.5,5,6,7,8],[2.42,2.5,2.5,2.62,2.55,2.45,2.38]);x=.11+u*(e-.11);y=v*1.+ss((v-4)/4)*(-1.05*u**1.15)-.06*np.sin(u*2.6)*(1-ss((v-4)/4))+.035*np.sin(u*5+v*1.7)
        return side*x,y
    return f
def aerme(side):
    def f(u,v):
        a=np.deg2rad(6.5);b=KANT(v,[0,1,4,7,8],[1.12,1.3,1.42,1.5,1.3]);xl=(u-.5)*b;yl=v*.92-.1+.55*ss((v-5)/3)*(-(u-.42)**2*1.6)
        cx,cy=3.42,-.1;x=cx+np.cos(a)*xl-np.sin(a)*yl;y=cy+np.sin(a)*xl+np.cos(a)*yl;return side*x,y+.05*np.sin(v*2+u*3)
    return f
def krave(side):
    def f(u,v):
        x=.10+u*(KANT(v,[0,1,2,3],[1.12,1.04,.98,.97])-.10);y=7.62+v*.50-.10*u**2*(3-v)+.16*u*v/3;return side*x,y
    return f
DEL=dict(aL=(aerme(-1),1.42,8,31,-.34),aR=(aerme(1),1.42,8,32,-.34),kL=(krop(-1),2.4,8,21,0.),kR=(krop(1),2.4,8,22,0.),hL=(krave(-1),.95,3,41,.10),hR=(krave(1),.95,3,42,.10))
def lav(n):
    f,b,r,sd,z=DEL[n];f=DEL[n[0]+'R'][0]
    P=stof.sy(f,b,r,sd,gx=1.17 if n[0]!='h' else 1.14,gy=1.19 if n[0]!='h' else 1.22,tryk=.05,niv=(12,24,48,96),skridt=(1000,800,700,420));
    if n[1]=='L':P[...,0]*=-1
    np.save(f'gem/{n}.npy',P);return n
@nb.njit(fastmath=True,cache=True)
def raster(P,N,Z,NX,NY,ID,idn,zo,PU,X0,Y1):
    nj,ni=P.shape[:2];H,W=Z.shape
    for j in range(nj-1):
        for i in range(ni-1):
            for tr in range(2):
                if tr==0:a=(j,i);b=(j,i+1);c=(j+1,i)
                else:a=(j+1,i+1);b=(j+1,i);c=(j,i+1)
                ax=(P[a[0],a[1],0]-X0)*PU;ay=(Y1-P[a[0],a[1],1])*PU;bx=(P[b[0],b[1],0]-X0)*PU;by=(Y1-P[b[0],b[1],1])*PU;cx=(P[c[0],c[1],0]-X0)*PU;cy=(Y1-P[c[0],c[1],1])*PU
                D=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
                if abs(D)<1e-6:continue
                x0=max(0,int(np.floor(min(ax,bx,cx))));x1=min(W-1,int(np.ceil(max(ax,bx,cx))));y0=max(0,int(np.floor(min(ay,by,cy))));y1=min(H-1,int(np.ceil(max(ay,by,cy))))
                for y in range(y0,y1+1):
                    for x in range(x0,x1+1):
                        w1=((x-ax)*(cy-ay)-(cx-ax)*(y-ay))/D;w2=((bx-ax)*(y-ay)-(x-ax)*(by-ay))/D;w0=1-w1-w2
                        if w0<-.001 or w1<-.001 or w2<-.001:continue
                        z=w0*P[a[0],a[1],2]+w1*P[b[0],b[1],2]+w2*P[c[0],c[1],2]+zo
                        if z>Z[y,x]:
                            Z[y,x]=z;NX[y,x]=w0*N[a[0],a[1],0]+w1*N[b[0],b[1],0]+w2*N[c[0],c[1],0];NY[y,x]=w0*N[a[0],a[1],1]+w1*N[b[0],b[1],1]+w2*N[c[0],c[1],1];ID[y,x]=idn
def normaler(P,side):
    a=np.gradient(P,axis=1);b=np.gradient(P,axis=0);n=np.cross(a,b);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    return n*np.sign(n[...,2:].mean())
if __name__=='__main__':
    os.makedirs('gem',exist_ok=True);t=time.time()
    vil=[n for n in DEL if not os.path.exists(f'gem/{n}.npy') or '--ny' in sys.argv]
    if vil:
        with Pool(3) as p:
            for n in p.imap_unordered(lav,vil):print(n,round(time.time()-t,1),flush=True)
    Z=np.full((H,W),-9.,np.float32);NX=np.zeros((H,W),np.float32);NY=np.zeros((H,W),np.float32);ID=np.zeros((H,W),np.uint8)
    for i,n in enumerate(DEL):
        P=np.load(f'gem/{n}.npy').astype(np.float32);N=normaler(P,-1 if n[1]=='L' else 1).astype(np.float32);raster(P,N,Z,NX,NY,ID,i+1,np.float32(DEL[n][4]),PU,X0,Y1)
    M=ID>0;Zf=np.where(M,Z,-.8).astype(np.float32)
    ao=np.ones((H,W),np.float32);z4=cv2.resize(Zf,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
    for s,k in ((6,1.5),(16,1.3),(40,.9)):ao*=cv2.resize(np.clip(1-k*np.clip(cv2.GaussianBlur(z4,(0,0),s)-z4,0,1)*1.6,.15,1),(W,H),interpolation=cv2.INTER_LINEAR)
    NX=cv2.GaussianBlur(NX,(0,0),1.2);NY=cv2.GaussianBlur(NY,(0,0),1.2)
    K=dict(h=Zf.astype(np.float32),nx=NX,ny=NY,ao=ao,m=cv2.GaussianBlur(M.astype(np.float32),(0,0),1.),id=ID.astype(np.float32))
    # y i normalen peger opad (som verden)
    lv=0;A=np.stack([K[k] for k in ('h','nx','ny','ao')],-1).astype(np.float32);B=np.stack([K['m'],K['id']],-1).astype(np.float32)
    while lv<4:
        np.save(f'gem/A{lv}.npy',A.astype(np.float32));np.save(f'gem/B{lv}.npy',B.astype(np.float32));A=cv2.resize(A,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);B=np.dstack([cv2.resize(B[...,0],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),B[::2,::2,1][:A.shape[0],:A.shape[1]]]);lv+=1
    nz=np.sqrt(np.clip(1-NX**2-NY**2,0,1));l=np.array([-.5,.6,.6]);l/=np.linalg.norm(l);s=np.clip(NX*l[0]+NY*l[1]+nz*l[2],0,1);h=l+[0,0,1];h/=np.linalg.norm(h);sp=np.clip(NX*h[0]+NY*h[1]+nz*h[2],0,1)**28
    I=np.clip((75*s*ao+120*sp*ao+8)*M,0,255).astype(np.uint8);cv2.imwrite('jakke.png',cv2.resize(I,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA));cv2.imwrite('naer.png',I[int((Y1-4.3)*PU):int((Y1-2.2)*PU),int((-2.-X0)*PU):int((.3-X0)*PU)]);print('faerdig',round(time.time()-t,1))

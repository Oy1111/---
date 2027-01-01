"""Bager sømsting og det broderede North Face-logo ned i jakkens kort: C0..C3 = (sting, logo, traadhoejde)."""
import numpy as np,cv2,sys,os,skia
sys.path.insert(0,(os.environ.get('SKILL') or '/home/user/---/.claude/skills/lyrik-videos-dk')+'/template/ting')
import jakke as J,maerker
PU=J.PU
def px(x,y):return (np.stack([(np.asarray(x)-J.X0)*PU,(J.Y1-np.asarray(y))*PU],-1)*16).astype(np.int32)
T=np.zeros((J.H,J.W),np.uint8)
def soem(f,v,off):
    u=np.linspace(.012,.988,4000);x,y=f(u,np.full_like(u,v));y=y+off;s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))];L,G=.030,.014;k=0.
    while k<s[-1]-L:
        a,b=np.interp([k,k+L],s,np.arange(4000)).astype(int);cv2.line(T,tuple(px(x[a],y[a])),tuple(px(x[b],y[b])),255,5,cv2.LINE_AA,4);k+=L+G
for n,(f,b,r,sd,z) in J.DEL.items():
    for v in range(1,r):soem(f,v,0.)
# logoet: broderet. 1.05 enhed bredt paa baererens venstre bryst
LX,LY,LB=1.32,5.62,1.10
b=int(LB*PU);h=int(b*maerker.hoejde('the-north-face'))+8;Sf=skia.Surface(b+8,h+8);c=Sf.getCanvas();c.clear(0);c.translate(4,4);c.scale(b/1000,b/1000);maerker._flad(c,'the-north-face',(1,1,1));al=np.array(Sf.makeImageSnapshot().toarray())[...,3].astype(np.float32)/255
LG=np.zeros((J.H,J.W),np.float32);x0=int((LX-LB/2-J.X0)*PU);y0=int((J.Y1-LY)*PU-h/2)
R=cv2.getRotationMatrix2D((b/2,h/2),-7,1.);al=cv2.warpAffine(al,R,(al.shape[1],al.shape[0]));LG[y0:y0+al.shape[0],x0:x0+al.shape[1]]=al
d=cv2.distanceTransform((LG>.5).astype(np.uint8),cv2.DIST_L2,5);Hh=np.minimum(d/9.,1)**.6
yy,xx=np.mgrid[y0:y0+al.shape[0],x0:x0+al.shape[1]].astype(np.float32);tr=.5+.5*np.sin((xx*.35+yy*1.)*2*np.pi/5.2)
TR=np.zeros_like(LG);TR[y0:y0+al.shape[0],x0:x0+al.shape[1]]=Hh[y0:y0+al.shape[0],x0:x0+al.shape[1]]*(.75+.25*tr)
C=np.stack([cv2.GaussianBlur(T.astype(np.float32)/255,(0,0),1.1),LG,TR],-1).astype(np.float32)
for lv in range(4):
    np.save(f'gem/C{lv}.npy',C);C=cv2.resize(C,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
# stoej, der gentager sig: 4 enheder bred, 1024 px
def st(seed,stor):
    r=np.random.default_rng(seed).normal(0,1,(1024,1024)).astype(np.float32);F=np.fft.rfft2(r);ky=np.fft.fftfreq(1024)[:,None];kx=np.fft.rfftfreq(1024)[None];k=np.hypot(kx,ky)*stor
    o=np.fft.irfft2(F*np.exp(-k*k*6)*1.,s=(1024,1024)).astype(np.float32);return o/o.std()
N=np.stack([.6*st(1,60)+.5*st(2,22)+.35*st(3,8)+.2*st(4,3),.7*st(5,12)+.5*st(6,4)+.3*st(7,1.5)],-1).astype(np.float32);np.save('gem/stoej.npy',N);print('bagt')

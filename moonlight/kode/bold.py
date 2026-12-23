"""bold: maanen er karaoke-bolden. Een bane gennem hele videoen: den lander paa hvert ord, naar det synges"""
from grund import *
from collections import namedtuple
B=namedtuple('B','x y R rot sx sy vin gyl fart')
R0=62.
ROT0=np.eye(3)
def _kontakter():
    import skud
    K=[];lg=0.
    for s in skud.SK:
        g=0.
        for j,w in enumerate(s.ord):
            for q in s.saer.get(j,[(w.ti,None,None,None,None)]):
                t,x,y,R,f=q[:5];g=q[5] if len(q)>5 else g;r=R0 if R is None else R
                K.append([t,w.midt if x is None else x,(w.top-r*.92) if y is None else (y-r*.92 if R is None and x is not None else y),r,f,g])
    K.sort(key=lambda k:k[0]);U=[K[0]]
    for k in K[1:]:                                                                          # lange pauser: hop paa stedet paa slaget
        a=U[-1];d=k[0]-a[0]
        if d>.66 and k[4] is None:
            n=math.ceil((a[0]+.26-D0)/SL)
            while D0+n*SL<k[0]-.24: U.append([D0+n*SL,a[1],a[2],a[3],None,a[5]]);n+=1
        U.append(k)
    return U
_K_=None
def K():
    global _K_
    if _K_ is None: _K_=_kontakter()
    return _K_
def _pos(t):
    k=K();t=t%TOT
    i=0
    if t<k[0][0]: a=k[-1][:];a[0]-=TOT;b=k[0]
    else:
        T=_tider();i=int(np.searchsorted(T,t,'right'))-1;a=k[i]
        if i+1<len(k): b=k[i+1]
        else: b=k[0][:];b[0]+=TOT
    d=max(1e-4,b[0]-a[0]);u=kl((t-a[0])/d)
    if b[4]==0: v=u*u*(3-2*u);h=0
    else: v=u if d>.10 else u;h=(kl(640*d**1.2,24,270) if b[4] is None else b[4])
    y=a[2]+(b[2]-a[2])*v-4*h*u*(1-u);x=a[1]+(b[1]-a[1])*v;R=a[3]+(b[3]-a[3])*(u*u*(3-2*u));g=a[5]+(b[5]-a[5])*bl(.35,1,u)
    dt=min(t-a[0] if a[4]!=0 else 9,b[0]-t if b[4]!=0 else 9);return x,y,R,g,dt,h
_T_=None
def _tider():
    global _T_
    if _T_ is None: _T_=np.array([q[0] for q in K()])
    return _T_
FAST=[(11.6,0,0)]
def _roter(v):
    return cv2.Rodrigues(np.array(v,np.float64))[0]
def _mod(R,T,k):
    r=cv2.Rodrigues(T@R.T)[0].ravel();return _roter(r*k)@R
HZ=120;_RT=None
def _rottabel():
    n=int(TOT*HZ)+2;U=np.empty((n,3,3),np.float64);R=np.eye(3);p=_pos(0.)
    for i in range(n):
        t=i/HZ;q=_pos(t)
        if t<.285 or t>=52.60: a=.35*(t if t<1 else t-TOT);R=rotm(0,a,0)
        elif 51.90<t<52.60: R=_mod(R,rotm(0,.35*(52.6-TOT),0),.09)
        elif 16.72<t<17.24 or 24.70<t<25.86: R=_mod(R,np.eye(3),.10)                          # urskive: ansigtet vender ret frem
        elif 27.76<t<28.35: R=_roter((0,0,3.49/HZ))@R if t>27.95 else _mod(R,rotm(0,0,.3),.12) # pladen drejer 33 omdr. i minuttet
        elif 30.73<t<31.08: R=_roter((-11./HZ,0,1./HZ))@R                                      # bowlingkuglen ruller ind i billedet
        else:
            dx,dy=q[0]-p[0],q[1]-p[1];r=max(40,q[2]);dx=kl(dx,-22,22);R=_roter((.0045,.62*dx/r,.42*dx/r))@R
        u,_,vt=np.linalg.svd(R) if i%60==0 else (None,None,None);R=u@vt if u is not None else R
        U[i]=R;p=q
    return U
def sted_bold(t):
    global _RT
    if _RT is None: _RT=_rottabel()
    t=t%TOT;x,y,R,g,dt,h=_pos(t);x2,y2=_pos(t+.012)[:2];x1,y1=_pos(t-.012)[:2];vx,vy=(x2-x1)/.024,(y2-y1)/.024;f=math.hypot(vx,vy)
    kn=.24*math.exp(-dt*24)*(R<130);st=kl(f/9000,0,.20)*(R<200)*(1-math.exp(-dt*30))
    if kn>.03: sx,sy,v=1+kn*.8,1-kn,0.
    else: sx,sy,v=1+st,1-st*.55,math.atan2(vy,vx)
    return B(x,y,R,_RT[min(len(_RT)-1,int(t*HZ))],sx,sy,v,g,f)
def tegn_bold(I,t,b=None,spor=True,al=1.):
    b=b or sted_bold(t)
    if spor and b.R<170:
        for k in range(9,0,-1):
            q=_pos(t-.0145*k);d=math.hypot(q[0]-b.x,q[1]-b.y)
            if d<b.R*.35 or d>900: continue
            r=int(q[2]*(1.30-.085*k));c=(255,232,206) if q[3]<.5 else (90,180,255);plus(I,skaer(max(3,r),1.5),c,q[0]-r,q[1]-r,.34*(1-k/10)*al)
    return maane(I,b.x,b.y,b.R,b.rot,b.gyl,b.sx,b.sy,b.vin,1. if b.R<200 else .75,al)

"""JERNSPAANER (Magneten, Come my Way). Hver spaan er en lille skaev staalsplint med egen retning, haeldning og glans, tegnet i lineaert lys under lampen.
    P = Billede(lys, n, ...)         et foto (0-1, lineaert) -> n spaaner: taethed og glans foelger lyset, retningen foelger formerne i fotoet
    tegn(L, x, y, a, ...)            laegger dem paa bordet
Alle billeder har lige mange spaaner og er sorteret efter en Hilbert-kurve. Derfor kan spaan nr. i flyve fra billede A til billede B, og naboer foelges ad som en svaerm."""
import os,sys,math,functools,numpy as np,cv2,numba as nb
f32=np.float32;W,H=1080,1920
LP=np.array([-.62,-.46,.636],np.float64);LP/=np.linalg.norm(LP)          # lampen: oppe til venstre, lavt (y nedad i billedet)
HV=LP+np.array([0,0,1.]);HV/=np.linalg.norm(HV)
# ------------------------------------------------------------- Hilbert-orden
@nb.njit(cache=True)
def _hil(n,X,Y,O):
    for q in range(len(X)):
        x,y=int(X[q]),int(Y[q]);d=0;s=n//2
        while s>0:
            rx=1 if x&s else 0;ry=1 if y&s else 0;d+=s*s*((3*rx)^ry)
            if ry==0:
                if rx==1: x=n-1-x;y=n-1-y
                x,y=y,x
            s//=2
        O[q]=d
@functools.lru_cache(2)
def _gang(w,h):
    """raekkefoelgen af cellerne i et w x h gitter langs kurven (to kvadrater oven paa hinanden)"""
    n=1
    while n<max(w,h): n*=2
    y,x=np.mgrid[0:h,0:w];O=np.zeros(w*h,np.int64);_hil(n,x.ravel().astype(np.int64),y.ravel().astype(np.int64),O);return np.argsort(O,kind='stable').astype(np.int32)
CEL=2
def saa(D,n,seed=1):
    """n punkter fordelt efter taetheden D (H,W). Stratificeret langs kurven, saa der hverken er klumper eller huller"""
    h,w=D.shape;d=cv2.resize(D.astype(f32),(w//CEL,h//CEL),interpolation=cv2.INTER_AREA);g=_gang(w//CEL,h//CEL);c=np.cumsum(d.ravel()[g].astype(np.float64));r=np.random.default_rng(seed);u=(np.arange(n)+r.random(n))/n*c[-1];k=np.minimum(np.searchsorted(c,u),len(g)-1);p=g[k];ww=w//CEL
    return ((p%ww+r.random(n))*CEL).astype(f32),((p//ww+r.random(n))*CEL).astype(f32)
def retning(L,s1=1.6,s2=5.,g=None):
    """retningen langs formerne (vinkel, 0-pi) og hvor sikker den er (0-1)"""
    q=cv2.GaussianBlur(np.sqrt(np.maximum(L,0)).astype(f32),(0,0),s1);gx=cv2.Sobel(q,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(q,cv2.CV_32F,0,1,ksize=3);a=cv2.GaussianBlur(gx*gx,(0,0),s2);b=cv2.GaussianBlur(gy*gy,(0,0),s2);c=cv2.GaussianBlur(gx*gy,(0,0),s2);th=.5*np.arctan2(2*c,a-b)+np.pi/2;ko=np.sqrt((a-b)**2+4*c*c)/(a+b+1e-6);st=np.clip((a+b)/ (np.percentile(a+b,90)+1e-9),0,1);return th.astype(f32),(ko*np.sqrt(st)).astype(f32)
def felt(x,y,poler,h2=900.):
    """feltets retning i (x,y). poler = [(px,py,styrke)]"""
    bx=np.zeros_like(x);by=np.zeros_like(y)
    for px,py,q in poler: dx=x-px;dy=y-py;r=(dx*dx+dy*dy+h2)**1.5;bx+=q*dx/r;by+=q*dy/r
    return bx,by
def bland_vinkel(a,b,k):
    """glid fra akse a til akse b (180 grader er det samme)"""
    c=(1-k)*np.cos(2*a)+k*np.cos(2*b);s=(1-k)*np.sin(2*a)+k*np.sin(2*b);return .5*np.arctan2(s,c)
@nb.njit(fastmath=True,cache=True)
def _lic(N,T,n,O):
    h,w=N.shape
    for i in range(h):
        for j in range(w):
            s=N[i,j];k=1.
            for sg in(-1.,1.):
                x=j+.5;y=i+.5;c=math.cos(T[i,j])*sg;d=math.sin(T[i,j])*sg
                for q in range(n):
                    x+=c;y+=d;a=int(x);b=int(y)
                    if a<0 or b<0 or a>=w or b>=h: break
                    s+=N[b,a];k+=1.;e=math.cos(T[b,a]);f=math.sin(T[b,a])
                    if e*c+f*d<0: e=-e;f=-f
                    c,d=e,f
            O[i,j]=s/k
def riller(T,n=13,seed=3,korn=1.):
    """T = retningen (halv stoerrelse). Giver 0-1: ryggene, spaanerne laegger sig i langs feltet"""
    r=np.random.default_rng(seed);N=r.standard_normal(T.shape).astype(f32);N=cv2.GaussianBlur(N,(0,0),korn);O=np.empty_like(N);_lic(N,T.astype(f32),n,O);lo,hi=np.percentile(O,(3,97));return np.clip((O-lo)/(hi-lo),0,1).astype(f32)
class Spaan:
    """de faste egenskaber: laengde, bredde, haeldning, krumning. Ens for alle billeder, saa en spaan er den samme spaan hele filmen"""
    def __init__(s,n,seed=7,l=(6.,13.),b=(1.0,1.9),store=.06):
        r=np.random.default_rng(seed);s.n=n;s.l=(r.uniform(*l,n)*np.where(r.random(n)<store,r.uniform(1.3,2.1,n),1)).astype(f32);s.b=(r.uniform(*b,n)*np.where(s.l>l[1],1.25,1)).astype(f32);s.tau=(r.normal(0,.30,n)).astype(f32);s.krum=(r.normal(0,.16,n)).astype(f32);s.til=(r.uniform(-.45,.45,n)).astype(f32);s.g=(r.uniform(.75,1.2,n)).astype(f32);s.va=r.normal(0,1,n).astype(f32);s.u=r.random(n).astype(f32);s.v=r.random(n).astype(f32);s.ord=r.permutation(n).astype(np.int32)
class Billede:
    """L = lys 0-1 (H,W). fri = 0-1-maske, hvor der maa ligge spaaner. gam = kontrast i taetheden, bund = loese spaaner overalt"""
    def __init__(s,L,S,gam=.85,bund=.012,fri=None,seed=1,uro=.30,s1=1.6,s2=5.,base=None,glans=.55,mindst=.10,rille=.85,rn=13,folg=None):
        folg=(0. if s1>=25 else 1.) if folg is None else folg;L=np.clip(L,0,1).astype(f32);D=np.power(L,gam)+bund
        if fri is not None: D=D*fri
        th,ko=retning(L,s1,s2);hh,ww=L.shape;yy,xx=np.mgrid[0:hh//2,0:ww//2].astype(f32)*2+1;th2=cv2.resize(th,(ww//2,hh//2),interpolation=cv2.INTER_NEAREST);k2=np.clip(cv2.resize(ko,(ww//2,hh//2),interpolation=cv2.INTER_AREA)*1.6,0,1)*folg;b2=np.full(th2.shape,.6,f32) if base is None else base(xx,yy).astype(f32);R_=riller(bland_vinkel(b2,th2,k2),rn,seed+5);D=D*cv2.resize(np.clip(1+rille*(R_-.5)*2.,.06,3),(ww,hh),interpolation=cv2.INTER_LINEAR);s.x,s.y=saa(D,S.n,seed);iy=np.clip(s.y.astype(int),0,L.shape[0]-1);ix=np.clip(s.x.astype(int),0,L.shape[1]-1);k=np.clip(ko[iy,ix]*1.6,0,1)*folg;b=np.full(S.n,.6,f32) if base is None else base(s.x,s.y).astype(f32);a=bland_vinkel(b,th[iy,ix],k);s.a=(a+S.va*uro*(1.25-k)).astype(f32);q=cv2.GaussianBlur(L,(0,0),1.2)[iy,ix];s.t=(mindst+(1-mindst)*np.power(q,glans)).astype(f32)
# ------------------------------------------------------------- tegning
@nb.njit(fastmath=True,cache=True)
def _tegn(L,x,y,a,hl,hb,tau,krum,til,ton,vx,vy,alfa,orden,lp,hv,kf,ff,amb,diff,spec,p,x0,y0,x1,y1):
    """L = billedet (lineaert). vx,vy = hvor langt spaanen flytter sig i lukkertiden (bliver til en stribe)"""
    H_,W_=L.shape[0],L.shape[1]
    for o in range(len(orden)):
        i=orden[o];al=alfa[i]
        if al<=.004: continue
        cx,cy=x[i],y[i];h=hl[i];b=hb[i];fart=math.sqrt(vx[i]*vx[i]+vy[i]*vy[i]);ca,sa=math.cos(a[i]),math.sin(a[i]);kr=krum[i];tp=til[i];svag=1.
        if fart>h*.9:
            ca,sa=vx[i]/fart,vy[i]/fart;h0=h;h=h*.55+fart*.5;kr=0.;tp=0.;svag=(h0/h)**.62;b=b*.9
        r=h+b+1.5
        if cx+r<x0 or cx-r>x1 or cy+r<y0 or cy-r>y1: continue
        ct,st=math.cos(tau[i]),math.sin(tau[i]);PL=-sa*lp[0]+ca*lp[1];PH=-sa*hv[0]+ca*hv[1];QL=-ca*st*lp[0]-sa*st*lp[1]+ct*lp[2];QH=-ca*st*hv[0]-sa*st*hv[1]+ct*hv[2]
        ex=abs(ca)*h+abs(sa)*b+abs(sa)*abs(kr)*h+1.2;ey=abs(sa)*h+abs(ca)*b+abs(ca)*abs(kr)*h+1.2;ax=max(x0,int(cx-ex));bx=min(x1-1,int(cx+ex)+1);ay=max(y0,int(cy-ey));by=min(y1-1,int(cy+ey)+1);T=ton[i];ih=1/h
        for yy in range(ay,by+1):
            for xx in range(ax,bx+1):
                dx=xx+.5-cx;dy=yy+.5-cy;u=dx*ca+dy*sa;w=-dx*sa+dy*ca;q=u*ih;w-=kr*h*(q*q-.4);bb=b*(1+tp*q)*(1-.35*q*q*q*q)
                if bb<.35: bb=.35
                da=h+.5-abs(u);db=bb+.5-abs(w)
                if da<=0 or db<=0: continue
                c=(da if da<1 else 1.)*(db if db<1 else 1.)*(bb*2 if bb<.5 else 1.);n=w/bb
                if n>.98: n=.98
                if n<-.98: n=-.98
                m=math.sqrt(1-n*n);nl=n*PL+m*QL;nh=n*PH+m*QH
                if nl<0: nl=0.
                sp=0.
                if nh>0: sp=nh**p
                c*=al*svag;f=T*(diff*nl+spec*sp);k=1-c
                L[yy,xx,0]=L[yy,xx,0]*k+c*(f*kf[0]+amb*T*ff[0]);L[yy,xx,1]=L[yy,xx,1]*k+c*(f*kf[1]+amb*T*ff[1]);L[yy,xx,2]=L[yy,xx,2]*k+c*(f*kf[2]+amb*T*ff[2])
@nb.njit(fastmath=True,cache=True)
def _daek(M,x,y,v):
    h,w=M.shape
    for i in range(len(x)):
        fx=x[i]*.5-.5;fy=y[i]*.5-.5;a=int(math.floor(fx));b=int(math.floor(fy))
        if a<0 or b<0 or a>=w-1 or b>=h-1: continue
        p=fx-a;q=fy-b;M[b,a]+=v[i]*(1-p)*(1-q);M[b,a+1]+=v[i]*p*(1-q);M[b+1,a]+=v[i]*(1-p)*q;M[b+1,a+1]+=v[i]*p*q
@nb.njit(fastmath=True,cache=True)
def slaa_op(M,x,y,sk):
    """bilineaert opslag i M (h,w) i punkterne x,y (ganget med sk)"""
    h,w=M.shape;O=np.empty(len(x),np.float32)
    for i in range(len(x)):
        fx=min(max(x[i]*sk-.5,0.),w-1.001);fy=min(max(y[i]*sk-.5,0.),h-1.001);a=int(fx);b=int(fy);p=fx-a;q=fy-b;O[i]=(M[b,a]*(1-p)+M[b,a+1]*p)*(1-q)+(M[b+1,a]*(1-p)+M[b+1,a+1]*p)*q
    return O
VARM=f32((1.,.93,.84));KOLD=f32((.62,.78,1.))
def daekning(x,y,S,alfa=None,h=H,w=W,z=None):
    """hvor taet spaanerne ligger (halv stoerrelse). Bruges til skyggen og til bunkernes form"""
    M=np.zeros((h//2,w//2),f32);v=(S.l*S.b*2*.25).astype(f32)
    if alfa is not None: v=v*alfa.astype(f32)
    if z is not None: _daek(M,(x-z*float(LP[0]/LP[2])).astype(f32),(y-z*float(LP[1]/LP[2])).astype(f32),v.astype(f32))
    else: _daek(M,x.astype(f32),y.astype(f32),v.astype(f32))
    return M
def skygge(L,M,moerk=.80,dx=2.2,dy=1.7):
    """skyggen paa bordet: en smal helt taet paa og en bred og bloed"""
    a=1-np.exp(-1.5*cv2.GaussianBlur(M,(0,0),1.1));b=1-np.exp(-.9*cv2.GaussianBlur(M,(0,0),6.));A=lambda q,k:cv2.warpAffine(q,f32([[1,0,dx*k],[0,1,dy*k]]),(q.shape[1],q.shape[0]));s=(1-moerk*A(a,1.))*(1-.45*moerk*A(b,3.));L*=cv2.resize(s,(L.shape[1],L.shape[0]),interpolation=cv2.INTER_LINEAR)[...,None];return L
def relief(M,x,y,k=.55):
    """bunkerne er hoeje: siden mod lampen er lysere. Giver et tal pr. spaan"""
    h=np.log1p(cv2.GaussianBlur(M,(0,0),3.5)*1.2);gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8;l=(gx*float(LP[0])+gy*float(LP[1]))*-1;q=slaa_op(l.astype(f32),x.astype(f32),y.astype(f32),.5);return np.clip(1-k*q*14,.45,1.9)
def tegn(L,x,y,a,S,t=1.,alfa=None,vx=None,vy=None,styrke=1.,sk=1.,z=None,amb=.055,diff=.20,spec=1.55,p=26.,varm=VARM,kold=KOLD,skyg=.8,rel=.5,lys=None,klip=None,maske=None):
    """laegger spaanerne paa bordet L. t = lysstyrke pr. spaan, sk = stoerrelse (1 = 1), z = hoejde over bordet, lys = lampens lys pr. spaan"""
    n=len(x);nul=np.zeros(n,f32);A=np.ones(n,f32) if alfa is None else np.broadcast_to(f32(alfa),(n,)).astype(f32);x=x.astype(f32);y=y.astype(f32);T=np.broadcast_to(f32(t),(n,)).astype(f32)*S.g*styrke
    if skyg or rel: M=daekning(x,y,S,A*np.broadcast_to(f32(sk),(n,))**2,L.shape[0],L.shape[1],z)
    if skyg: skygge(L,M,skyg)
    if rel: T=T*relief(M,x,y,rel).astype(f32)
    if lys is not None: T=T*lys.astype(f32)
    x0,y0,x1,y1=klip or (0,0,L.shape[1],L.shape[0]);sk=np.broadcast_to(f32(sk),(n,))
    _tegn(L,x,y,a.astype(f32),(S.l*.5*sk).astype(f32),(S.b*sk).astype(f32),S.tau,S.krum,S.til,T.astype(f32),nul if vx is None else vx.astype(f32),nul if vy is None else vy.astype(f32),A,S.ord,LP,HV,f32(varm),f32(kold),float(amb),float(diff),float(spec),float(p),x0,y0,x1,y1);return L

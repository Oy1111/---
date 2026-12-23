"""is-motoren: en ishockeybane som planer i rigtigt perspektiv. Tryk (fotos, tekst) ligger under isen og ses gennem ridser, krystaller og spejling"""
import os,math,functools,sys
import cv2,numpy as np,numba as nb,skia
cv2.setNumThreads(int(os.environ.get('TR','1')))
K=(os.environ.get('KS') or os.path.dirname(os.path.abspath(__file__))+'/arbejde')+'/';CA=K+'cache/';os.makedirs(CA,exist_ok=True)
W,H,FPS=1080,1920,30
# ---------- tid ----------
def lin(t,a,b): return 0. if t<=a else 1. if t>=b else (t-a)/(b-a)
def eio(k): return k*k*(3-2*k)
def eo(k,p=3): return 1-(1-k)**p
def ei(k,p=3): return k**p
def back(k,s=1.7): k-=1;return k*k*((s+1)*k+s)+1
def mix(a,b,k): return a+(b-a)*k
def key(t,*P):
    """P: (tid,vaerdi[,kurve]) med bloed overgang"""
    if t<=P[0][0]: return P[0][1]
    for p,q in zip(P,P[1:]):
        if t<q[0]:
            k=(t-p[0])/(q[0]-p[0]);k=(q[2] if len(q)>2 else eio)(k);return p[1]+(q[1]-p[1])*k if np.isscalar(p[1]) else tuple(a+(b-a)*k for a,b in zip(p[1],q[1]))
    return P[-1][1]
# ---------- kamera ----------
class Kam:
    """x hoejre, y vaek, z op. pit: grader ned under vandret (90 = lige ned)"""
    def __init__(s,x=0.,y=0.,z=1.4,pit=66.,yaw=0.,rul=0.,f=1500.,cx=W/2,cy=H/2):
        s.C=np.array([x,y,z],float);s.f=f;p,a,r=[math.radians(q) for q in(pit,yaw,rul)]
        R=np.array([math.cos(a),-math.sin(a),0.]);F=np.array([math.sin(a)*math.cos(p),math.cos(a)*math.cos(p),-math.sin(p)]);U=np.cross(R,F);c,q=math.cos(r),math.sin(r);R2=c*R+q*U;U2=-q*R+c*U
        s.R,s.U,s.F=R2,U2,F;s.M=np.array([[f,0,cx],[0,f,cy],[0,0,1.]])@np.stack([R2,-U2,F])
    def plan(s,z=0.): return s.M@np.column_stack([[1,0,0],[0,1,0],np.array([0,0,z])-s.C])
    def lod(s,y0): return s.M@np.column_stack([[1,0,0],[0,0,1],np.array([0,y0,0])-s.C])      # lodret plan, koordinater (x,z)
    def pkt(s,x,y,z=0.): q=s.M@(np.array([x,y,z])-s.C);return q[0]/q[2],q[1]/q[2]
    def maal(s,x,y,z=0.): return s.f/float((np.array([x,y,z])-s.C)@s.F)                      # px pr. meter
    def horisont(s): return s.pkt(*(s.C+np.array([s.F[0],s.F[1],0])*1e5))[1] if abs(s.F[0])+abs(s.F[1])>1e-6 else -1e9
def fod(Hm,A,w=W,h=H,trin=60):
    """teksel pr. pixel (stoerste retning) paa et groft net"""
    M=np.linalg.inv(Hm@A);y,x=np.mgrid[0:h+1:trin,0:w+1:trin].astype(float);d=M[2,0]*x+M[2,1]*y+M[2,2];u=(M[0,0]*x+M[0,1]*y+M[0,2])/d;v=(M[1,0]*x+M[1,1]*y+M[1,2])/d
    ux=(M[0,0]-u*M[2,0])/d;uy=(M[0,1]-u*M[2,1])/d;vx=(M[1,0]-v*M[2,0])/d;vy=(M[1,1]-v*M[2,1])/d;s=np.maximum(np.hypot(ux,vx),np.hypot(uy,vy));s[d*np.sign(d[-1,d.shape[1]//2])<=0]=1e3;return s.astype(np.float32)
class Flise:
    """gentagende tekstur med mip-niveauer; S meter pr. flise"""
    def __init__(s,a,S):
        s.S=S;s.m=[np.ascontiguousarray(a)]
        while s.m[-1].shape[0]>32: s.m.append(cv2.resize(s.m[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    def se(s,Hm,ox=0.,oy=0.,skarp=0.,w=W,h=H):
        n=s.m[0].shape[0];q=s.S/n;A0=np.array([[q,0,ox],[0,-q,oy],[0,0,1.]]);f=fod(Hm,A0,w,h);L=np.clip(np.log2(np.maximum(f,1e-3))-skarp,0,len(s.m)-1);lo,hi=int(L.min()),int(math.ceil(L.max()));hi=min(hi,lo+6);r=None;vg=None
        for l in range(lo,hi+1):
            g=np.clip(1-np.abs(L-l),0,1) if l<hi else np.clip(1-(l-L),0,1);g[L>hi]=1. if l==hi else 0.
            if g.max()<=0: continue
            k=2**l;A=np.array([[q*k,0,ox],[0,-q*k,oy],[0,0,1.]]);im=cv2.warpPerspective(s.m[l],Hm@A,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
            if g.min()>=1: return im
            G=cv2.resize(g,(w+60,h+60),interpolation=cv2.INTER_LINEAR)[30:30+h,30:30+w] if 0 else _op(g,w,h);r=im*(G if im.ndim==2 else G[...,None]) if r is None else r+im*(G if im.ndim==2 else G[...,None])
        return r
def _op(g,w,h):
    gy,gx=g.shape;x=np.arange(w,dtype=np.float32)/60;y=np.arange(h,dtype=np.float32)/60;return cv2.remap(g.astype(np.float32),np.tile(x[None],(h,1)),np.tile(y[:,None],(1,w)),cv2.INTER_LINEAR)
# ---------- stoej ----------
@functools.lru_cache(64)
def stoej(n,s,seed,lag=1):
    """gentagende stoej 0..1"""
    r=np.random.default_rng(seed);o=np.zeros((n,n),np.float32);a=1.;q=s
    for _ in range(lag): m=max(2,int(n/q));g=r.random((m,m)).astype(np.float32);g=np.tile(g,(3,3));o+=a*cv2.resize(g,(3*n,3*n),interpolation=cv2.INTER_CUBIC)[n:2*n,n:2*n];a*=.5;q/=2
    lo,hi=np.percentile(o,(1,99));return np.clip((o-lo)/(hi-lo),0,1).astype(np.float32)
def _t(a,k): return cv2.imread(f'{K}tex/{a}/{a}_2K-JPG_{k}.jpg',cv2.IMREAD_COLOR)
def _g(a,k='Color'): return _t(a,k).astype(np.float32).mean(-1)/255
def _nor(a): x=_t(a,'NormalGL').astype(np.float32)/127.5-1;return np.dstack([x[:,:,2],x[:,:,1]])                 # (x hoejre, y op)
def skoejter(n=2048,antal=84,seed=3):
    """lange buede skoejtespor, gentagende: hvidt pulver og rille-normal"""
    r=np.random.default_rng(seed);k=2;S=np.zeros((n*k,n*k),np.float32)
    for i in range(antal):
        x,y=r.random(2)*n;a=r.random()*2*math.pi;c=r.normal(0,1/900.);L=int(r.uniform(300,1500));b=r.choice([1,1,1,2,2,3])*k*.5;st=r.uniform(.12,1.)**1.6;P=[]
        for j in range(0,L,14): P.append((x,y));x+=math.cos(a)*14;y+=math.sin(a)*14;a+=c*14;c+=r.normal(0,1/60000.)
        for dob in range(2 if r.random()<.35 else 1):                                         # skoejten har to kanter
            Q=np.array(P)+dob*np.array([-math.sin(a),math.cos(a)])*7
            for ox in(-n,0,n):
                for oy in(-n,0,n):
                    q=((Q+(ox,oy))*k*16).astype(np.int32)
                    if q[:,0].max()<0 or q[:,1].max()<0 or q[:,0].min()>n*k*16 or q[:,1].min()>n*k*16: continue
                    m=np.zeros_like(S) if 0 else None;cv2.polylines(S,[q],False,float(st),max(1,int(round(b))),cv2.LINE_AA,4)
    return cv2.resize(S,(n,n),interpolation=cv2.INTER_AREA)
def smuld(n=2048,seed=8):
    """smaa isspaaner, der samler sig langs sporene: lys top, moerk skyggekant"""
    r=np.random.default_rng(seed);S=np.zeros((n,n),np.float32);m=stoej(n,220,19,4);i=0
    while i<3000:
        x,y=r.integers(0,n,2)
        if r.random()>.05+.95*max(0,m[y,x]-.45)**1.5*3: continue
        i+=1;s=abs(r.normal(0,1))**1.7*1.45+.75;k=r.integers(4,8);a=np.sort(r.random(k))*6.28;q=np.stack([x+np.cos(a)*s*r.uniform(.6,1.3,k),y+np.sin(a)*s*r.uniform(.6,1.3,k)],1)
        cv2.fillPoly(S,[(q*16).astype(np.int32)],float(r.uniform(.35,1.)),cv2.LINE_AA,4)
    return S
@functools.lru_cache(None)
def is_tex():
    f=CA+'is_tex.npz'
    if not os.path.exists(f):
        sp=skoejter();s3=_g('Scratches003');s5=_g('Scratches005');hv=lambda a:np.clip((a-np.median(a))/(np.percentile(a,99.7)-np.median(a)+1e-6),0,1)
        rid=np.clip(.80*sp+.34*hv(s3)+.05*hv(np.rot90(s5))+.08*hv(s5),0,1).astype(np.float32)
        b=cv2.GaussianBlur(np.tile(sp,(3,3)),(0,0),1.3)[2048:4096,2048:4096];gx=cv2.Sobel(np.tile(b,(2,2)),cv2.CV_32F,1,0,ksize=3)[:2048,:2048];gy=-cv2.Sobel(np.tile(b,(2,2)),cv2.CV_32F,0,1,ksize=3)[:2048,:2048]
        u=np.tile(stoej(2048,300,5,3)-.5,(2,2)).astype(np.float32);ux=cv2.GaussianBlur(cv2.Sobel(u,cv2.CV_32F,1,0,ksize=5),(0,0),6)[:2048,:2048];uy=-cv2.GaussianBlur(cv2.Sobel(u,cv2.CV_32F,0,1,ksize=5),(0,0),6)[:2048,:2048]
        no=(_nor('Scratches003')*.55+np.rot90(_nor('Scratches005'))*.10+_nor('Ice001')*.8+np.dstack([gx,gy])*.10+np.dstack([ux,uy])*.24).astype(np.float32)
        c=_g('Ice001');c4=_g('Ice004');cel=np.dstack([(c-c.mean())/c.std(),(c4-c4.mean())/c4.std()]).astype(np.float32)
        ch=smuld()
        pud=np.clip(stoej(2048,260,11,5)*1.25-.42,0,1).astype(np.float32)
        np.savez(f,rid=rid,no=no,cel=cel,ch=ch,pud=pud)
    z=np.load(f);return dict(rid=Flise(np.dstack([z['rid'],z['ch'],z['pud'],z['pud']]).astype(np.float32),1.5),no=Flise(z['no'],1.5),cel=Flise(z['cel'],1.9))
@functools.lru_cache(None)
def loft_tex(nr=0):
    """hallens loft: raekker af projektoerer og svagt staalgitter (24 x 24 m)"""
    n=1536;a=np.zeros((n,n),np.float32);m=n/24.
    for ix in range(-6,7):
        for iy in range(-6,7):
            x=12+ix*3.1+(1.55 if iy%2 else 0);y=12+iy*2.6;cv2.rectangle(a,(int((x-.55)*m),int((y-.16)*m)),(int((x+.55)*m),int((y+.16)*m)),1.,-1)
    g=cv2.GaussianBlur(a,(0,0),7)*.8+cv2.GaussianBlur(a,(0,0),22)*.6+cv2.GaussianBlur(a,(0,0),70)*.4;return Flise(g.astype(np.float32),24.)
# ---------- sammensaetning ----------
@nb.njit(fastmath=True,cache=True)
def _saml(P,rcp,cel,rf,F,ly,o,hz,rs,ps,cs,kold):
    """P: tryk (lineaert), rcp: ridser/fnug/pudder, cel: krystaller, rf: spejling, F: fresnel, ly: lys paa isen"""
    h,w,_=P.shape
    for i in range(h):
        for j in range(w):
            c=cel[i,j,0]*.6+cel[i,j,1]*.4;hv=hz+(.085*c+.10*max(0.,c-1.1))*kold[9];hv=min(.75,max(.015,hv));r=rcp[i,j,0]*rs;pu=rcp[i,j,2]*ps*(.35+.65*min(1.,rcp[i,j,0]*2.+.35));fn=rcp[i,j,1]*cs;d=min(1.,r*.62+pu*.55+fn*.85);l=ly[i,j];s=rf[i,j]*F[i,j]
            for k in range(3):
                v=P[i,j,k];v=v*(1-hv)+hv*kold[k]*.62;v=v*(1+.055*c);v=v*(1-d)+d*kold[k+3];o[i,j,k]=v*l+s*kold[k+6]
KOLD=np.array([.55,.78,1., .80,.88,.95, .93,.97,1., .30],np.float32)
def isflade(kam,tryk,lys=None,ox=0.,oy=0.,hz=.10,rid=1.,pud=.55,fnug=.55,spejl=1.,bryd=1.,loft=(0.,0.),dyb=.035,rv=None,kold=KOLD,hvid=None,rvk=0.,rf_=None):
    """tryk(kam) -> billede af det, der ligger under isen (plan z=-dyb). lys: funktion (X,Y)->lys eller tal"""
    T=is_tex();H0=kam.plan(0.);no=T['no'].se(H0,ox,oy,.2).astype(np.float32);P=tryk.astype(np.float32,copy=False)
    no=no*_fjern(H0)[...,None]
    if rv is not None: no=no+rv[1]*.075
    px=kam.f/max(.2,kam.C[2]/max(.2,-kam.F[2]));b=float(bryd*.012*px)
    if bryd>0:
        Y,X=_net();nb_=cv2.blur(no,(5,5));rx,ry=(0.,0.) if rv is None or rvk<=0 else (rv[1][...,0]*rvk,rv[1][...,1]*rvk);P=cv2.remap(P,X+nb_[...,0]*b*1.5+rx,Y-nb_[...,1]*b*1.5+ry,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    rcp=T['rid'].se(H0,ox,oy,.45).astype(np.float32);cel=T['cel'].se(kam.plan(-dyb*.5),ox*1.3+.4,oy*1.3).astype(np.float32)
    if rv is not None: rcp[...,1]=np.maximum(rcp[...,1],rv[0]*1.0/max(fnug,.2))
    if hvid is not None: rcp[...,1]=np.maximum(rcp[...,1],hvid/max(fnug,.2))
    Hc=8.5;rf=loft_tex().se(kam.plan(-Hc),12+loft[0],12+loft[1],-.3).astype(np.float32);qx=float(.42*kam.f*.5)
    Y,X=_net();rf=cv2.remap(rf,X+no[...,0]*qx,Y-no[...,1]*qx,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    ct=_cos(kam);F=(.020+.98*np.clip(1-ct,0,1)**5)*spejl*15.
    F=np.minimum(F,2.2)*_fjern2(H0)
    ly=np.full((H,W),1.,np.float32) if lys is None else np.full((H,W),lys,np.float32) if np.isscalar(lys) else lys.astype(np.float32) if isinstance(lys,np.ndarray) else lys(*_xy(kam)).astype(np.float32)
    if rf_ is not None: rf=rf*0
    o=np.empty((H,W,3),np.float32);_saml(P.astype(np.float32),rcp,cel,rf,F.astype(np.float32),ly,o,hz,rid,pud,fnug,kold)
    if rf_ is not None: qv=float(.10*kam.f*.5);R=cv2.remap(rf_,X+no[...,0]*qv*.5,Y-no[...,1]*qv,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);o+=R*np.clip((.03+.97*np.clip(1-ct,0,1)**4.2)*spejl*1.25,0,1)[...,None]
    return o
@functools.lru_cache(1)
def _net(): Y,X=np.mgrid[0:H,0:W].astype(np.float32);return Y,X
def _fjern(Hm):
    f=fod(Hm,np.array([[1.5/2048,0,0],[0,-1.5/2048,0],[0,0,1.]]));return _op(np.clip(1-(np.log2(np.maximum(f,1e-3))-1.2)/3.2,0,1).astype(np.float32),W,H)
def _fjern2(Hm):
    """loftets lamper forsvinder, hvor isen er langt vaek"""
    f=fod(Hm,np.array([[1.5/2048,0,0],[0,-1.5/2048,0],[0,0,1.]]));return _op(np.clip(1-(np.log2(np.maximum(f,1e-3))-1.0)/1.6,0,1).astype(np.float32),W,H)
def _cos(kam):
    """cosinus mellem blik og lodret, for hver pixel"""
    M=np.linalg.inv(kam.M);y,x=np.mgrid[0:H+1:60,0:W+1:60].astype(float);d=np.stack([M[r,0]*x+M[r,1]*y+M[r,2] for r in range(3)],-1);d/=np.linalg.norm(d,axis=-1,keepdims=True);return _op(np.clip(-d[...,2],0,1).astype(np.float32),W,H)
def _xy(kam,z=0.):
    M=np.linalg.inv(kam.plan(z));y,x=np.mgrid[0:H+1:60,0:W+1:60].astype(float);d=M[2,0]*x+M[2,1]*y+M[2,2];return _op(((M[0,0]*x+M[0,1]*y+M[0,2])/d).astype(np.float32),W,H),_op(((M[1,0]*x+M[1,1]*y+M[1,2])/d).astype(np.float32),W,H)

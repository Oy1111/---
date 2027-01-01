"""Figurer og plader i jakkens verden: skygge paa stoffet, lys fra de to lamper, kantlys og snekappe. Plus snefald, damp, sloer og fremkaldelse."""
from motor import *
import skia
KOLD=f32((.50,.78,1.));VARM=f32((1.,.46,.13));ROED=f32((1.,.20,.07))
@functools.lru_cache(None)
def sp(n):
    s=np.load(G+f's_{n}.npy');L=[s]
    while min(L[-1].shape[:2])>40:
        q=L[-1].copy();q[...,:3]*=q[...,3:];q=cv2.resize(q,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);q[...,:3]/=np.maximum(q[...,3:],1e-4);L.append(q)
    return L
def form(n):s=sp(n)[0].shape;return s[1]/s[0]
class Fig:
    """n = navn, (x,y) = verdenspunkt for ankeret, h = hoejde i enheder. anker i billedets egne 0..1"""
    def __init__(s,n,x,y,h,anker=(.5,1.),rot=0.,flip=False,sx=1.,a=1.,gain=1.,kant=1.,kappe=0.,skygge=.8,loeft=.10,selv=0.,tint=(1,1,1),maske=None,quad=None,skaer=None,sloer=0.,skarp=False):s.__dict__.update({k:v for k,v in locals().items() if k!='s'})
    def matrix(s,kam,lv):
        I=sp(s.n)[lv];hh,ww=I.shape[:2];px=s.h*kam.z/hh;X,Y=(s.x,s.y) if s.skaer else kam.til(s.x,s.y)
        if s.skaer:px=s.h/hh
        a=math.radians(-s.rot+(0 if s.skaer else kam.rot));c,sn=math.cos(a),math.sin(a);sx=px*s.sx*(-1 if s.flip else 1)
        M=np.array([[c*sx,-sn*px,0],[sn*sx,c*px,0]],np.float64);ax,ay=s.anker[0]*ww,s.anker[1]*hh;M[:,2]=(X-M[0,0]*ax-M[0,1]*ay,Y-M[1,0]*ax-M[1,1]*ay);return M
    def tegn(s,kam):
        """-> (x0,y0,C,a) udsnit paa skaermen"""
        P0=sp(s.n);hh=P0[0].shape[0];px=(s.h if s.skaer else s.h*kam.z)/hh if s.quad is None else max(np.ptp(np.array(s.quad)[:,1]),np.ptp(np.array(s.quad)[:,0]))/max(P0[0].shape[:2]);lv=int(kl(math.floor(-math.log2(max(px,1e-3))+.25),0,len(P0)-1));I=P0[lv];hh,ww=I.shape[:2]
        if s.quad is not None:Q=np.array(s.quad,np.float64);M=cv2.getPerspectiveTransform(f32([[0,0],[ww,0],[ww,hh],[0,hh]]),f32(Q))
        else:M=s.matrix(kam,lv);Q=(M[:,:2]@np.array([[0,ww,ww,0],[0,0,hh,hh]])+M[:,2:]).T
        x0,y0=np.floor(Q.min(0)).astype(int)-3;x1,y1=np.ceil(Q.max(0)).astype(int)+4;x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        if x1-x0<2 or y1-y0<2:return None
        J=I.copy();J[...,3]*=s.a if s.maske is None else 1
        if s.maske is not None:J=s.maske(J);J[...,3]*=s.a
        J[...,:3]*=J[...,3:]
        if s.quad is not None:T=np.array([[1,0,-x0],[0,1,-y0],[0,0,1]])@M;R=cv2.warpPerspective(J,T,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        else:T=M.copy();T[:,2]-=(x0,y0);R=cv2.warpAffine(J,T,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        if s.sloer>.5:R=cv2.GaussianBlur(R,(0,0),s.sloer)
        a=np.clip(R[...,3],0,1);return x0,y0,R[...,:3]/np.maximum(a[...,None],1e-4),a
def skygger(F,kam,lx=.7,ly=-.75):
    """skygge paa stoffet: figurens form, skubbet vaek fra lampen og bloed"""
    S=np.zeros((H//4,W//4),f32)
    for f in F:
        if f.skygge<=0 or f.skaer:continue
        r=f._r
        if r is None:continue
        x0,y0,_,a=r
        if min(a.shape)<4:continue
        o=f.loeft*kam.z;q=cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);X=int((x0+lx*o)/4);Y=int((y0-ly*o)/4);b=np.zeros_like(S);h,w=q.shape;xa,ya=max(0,X),max(0,Y);xb,yb=min(W//4,X+w),min(H//4,Y+h)
        if X>=W//4 or Y>=H//4 or X+w<=0 or Y+h<=0 or xb-xa<1 or yb-ya<1:continue
        b[ya:yb,xa:xb]=q[ya-Y:yb-Y,xa-X:xb-X];S=np.maximum(S,cv2.GaussianBlur(b,(0,0),max(.7,o/4*.28))*f.skygge)
    return cv2.resize(S,(W,H),interpolation=cv2.INTER_LINEAR)
def rul(a,dx,dy):M=f32([[1,0,dx],[0,1,dy]]);return cv2.warpAffine(a,M,(a.shape[1],a.shape[0]),borderMode=cv2.BORDER_CONSTANT)
def paa(O,f,kam,v,key=1.,roed=0.,t=0.):
    """laeg figuren paa med lys: kold lampe oppe fra venstre, varm fra hoejre"""
    r=f._r
    if r is None:return
    x0,y0,C,a=r;h,w=a.shape;vf=VARM*(1-roed)+ROED*roed;L=(KOLD*.72+.28)*(2.3*(1-.86*v))*key+vf*(.20+2.9*v)*key+f32((.02,.03,.05));C=C*f32(f.tint)*L*f.gain
    hp=(f.h if f.skaer else f.h*kam.z)
    if f.kant>0 and f.quad is None:
        k=max(1.5,hp*.010);r1=np.clip(a-rul(a,k,k*.9),0,1);r2=np.clip(a-rul(a,-k,-k*.25),0,1);C=C+(r1[...,None]*KOLD*1.5*(1-.8*v)+r2[...,None]*vf*(.8+1.6*v))*f.kant*key
    if f.selv>0:C=C+r[2]*f.selv
    if f.kappe>0:
        k=f.kappe*(kam.z if not f.skaer else 1);n=stoej(*np.meshgrid(np.arange(w,dtype=f32)*.012+f.x*3,np.arange(h,dtype=f32)*.003))[...,0];b=np.clip((a-rul(a,0,k))*1.,0,1);b2=np.clip(a-rul(a,0,k*.45),0,1);sne=np.clip((b*(n>-.15)+b2)*1.3,0,1);sne=np.clip(cv2.GaussianBlur(sne,(0,0),max(.8,k*.10))*1.7-.35,0,1);C=C*(1-sne[...,None])+sne[...,None]*(f32((.80,.85,.93))*L*.62)
    q=a[...,None];O[y0:y0+h,x0:x0+w]=O[y0:y0+h,x0:x0+w]*(1-q)+C*q
def q3(x,y,b,h,rx,ry,rz,f=1400.):
    """plade i rummet -> fire hjoerner i px, og hvor meget den vender mod lyset"""
    P_=np.array([[-b/2,-h/2,0],[b/2,-h/2,0],[b/2,h/2,0],[-b/2,h/2,0]]);a,b_,c=rx,ry,rz;Rx=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Ry=np.array([[math.cos(b_),0,math.sin(b_)],[0,1,0],[-math.sin(b_),0,math.cos(b_)]]);Rz=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);R=Rz@Ry@Rx;Q=P_@R.T;s=f/(f+Q[:,2]);n=R@np.array([0,0,-1.]);return [(x+Q[i,0]*s[i],y+Q[i,1]*s[i]) for i in range(4)],abs(float(n@np.array([-.45,-.55,-.70])))
# ------------------------------------------------ vejr
NF=430;_r=np.random.default_rng(8);FL=dict(x=_r.random(NF),y=_r.random(NF),n=_r.integers(5,12,NF),f=_r.random(NF),l=np.r_[np.full(230,1),np.full(150,2),np.full(50,3)],g=_r.uniform(.6,1.3,NF))
def snefald(O,t,TOT,maengde,Wd,dWd,par,farve):
    """Wd = vindens samlede flyt (0..1 over hele filmen), dWd = px pr. billede, par = kameraets hoejde i px"""
    if maengde<=0:return
    B=[np.zeros((H//2,W//2),f32) for _ in range(3)]
    for i in range(NF):
        if FL['f'][i]>maengde:continue
        l=FL['l'][i];x=(FL['x'][i]*1400+Wd*1400*l+26*math.sin(2*math.pi*(t*round((.2+.1*l)*TOT)/TOT+FL['f'][i])))%1400-160;vy=2200*FL['n'][i]/TOT*(.5+.5*l if False else 1);y=(FL['y'][i]*2200+2200*FL['n'][i]*t/TOT+par*(.35+.3*l))%2200-140
        vx=dWd*l;r=(1.0,1.9,6.5)[l-1]*FL['g'][i];a=(.55,.8,.30)[l-1];p=(int((x-vx*.5)*8),int((y-vy/FPS*.5)*8));q=(int((x+vx*.5)*8),int((y+vy/FPS*.5)*8));cv2.line(B[l-1],p,q,a,max(1,int(round(r))),cv2.LINE_AA,4)
    S=B[0]+cv2.GaussianBlur(B[1],(0,0),.8)+cv2.GaussianBlur(B[2],(0,0),4.);O+=cv2.resize(S,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*f32(farve)
_g=np.meshgrid(np.arange(0,W,4,dtype=f32),np.arange(0,H,4,dtype=f32))
def damp(O,t,styrke,farve,y0=.15):
    if styrke<=0:return
    x,y=_g;a=stoej(x*.0016,-y*.0011,1.,t*.05,-t*.32)[...,0];b=stoej(x*.0034,-y*.0022,1.,-t*.07+5,-t*.55)[...,0];q=np.clip((a*.7+b*.5+.15)*.55,0,1)**1.5*np.clip(y/H-y0+.3,0,1);O+=cv2.resize(q.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*f32(farve)*styrke
def himmel(kam,t,v,sol=0.):
    """nat over jakken: stjerner, koldt skaer, og en varm sol bag kraven"""
    x,y=_g;X=(x-W/2)/kam.z+kam.cx;Y=kam.cy-(y-H/2)/kam.z;d=np.hypot(X*.9,Y-8.9);k=np.exp(-(d/3.2)**2);k2=np.exp(-(d/1.15)**2);B=f32((.0035,.0065,.015))+k[...,None]*(f32((.010,.030,.060))*(1-v)+f32((.20,.072,.016))*v*.8)+k2[...,None]*(f32((.02,.05,.09))*(1-v)+f32((1.7,.74,.21))*v*(.45+.75*sol));B=cv2.resize(B.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR);r=np.random.default_rng(4);s=np.zeros((H,W),f32)
    for i in range(170):
        xs,ys,g=r.uniform(-5,5),r.uniform(4,12),r.random();px,py=kam.til(xs,ys)
        if 0<=px<W-1 and 0<=py<H-1:cv2.circle(s,(int(px*8),int(py*8)),int((.7+1.3*g**4)*8),float((.25+.75*g**3)*(.75+.25*math.sin(i+t*2*math.pi*round((2+g)*20)/55.5))),-1,cv2.LINE_AA,3)
    return B+s[...,None]*f32((.75,.88,1.))*.8*(1-.8*v)
def faldsloer(O,dy,zk=1.):
    """kameraets egen bevaegelse i et billede: op/ned og ind/ud"""
    n=int(abs(dy)*.55)
    if n>=3:O=cv2.blur(O,(1,n|1))
    if abs(zk-1)>.012:
        for i in (2,4,8,16):k=1+(zk-1)*.62/i;O=(O+cv2.warpAffine(O,f32([[k,0,W/2*(1-k)],[0,k,H/2*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))*.5        # 16 trin for fire drejninger: ingen dobbeltbilleder
    return O
_kr=np.random.default_rng(2).normal(0,1,(4,H+64,W+64)).astype(f32);_kr=np.stack([cv2.GaussianBlur(k,(0,0),.75) for k in _kr]);_kr/=_kr.std()
_yy,_xx=np.mgrid[0:H,0:W].astype(f32);VIG=(1-.50*np.clip(np.hypot((_xx-W/2)/W*1.15,(_yy-H*.48)/H)*1.35-.28,0,1)**1.3)[...,None]
def fremkald(O,i,ek=1.):
    q=cv2.resize(O,(W//4,H//4),interpolation=cv2.INTER_AREA);b=np.clip(q-.95,0,4);b=cv2.GaussianBlur(b,(0,0),5)*.30+cv2.GaussianBlur(b,(0,0),18)*.22;O=O+cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)
    I=1-np.exp(-np.clip(O*VIG,0,None)*1.25*ek);I=np.clip(I,0,1)**(1/2.2);l=(I@f32((.3,.59,.11)))[...,None];I=l+(I-l)*.76;I=np.clip(I-.045,0,1)/.955;I=I*(.80+.20*np.clip(l*2.2,0,1));return I*.985+f32((.016,.018,.022))
def korn(I,i):
    r=np.random.default_rng(i);k=_kr[i%4];a,b=r.integers(0,64,2);n=k[a:a+H,b:b+W];l=I.mean(-1);return I+(n*(.007+.022*np.clip(l*(1-l)*4,0,1)))[...,None]

"""grundscenen: jord -> maling -> ting -> liggende blade -> skygger -> flyvende blade -> loevblaeser -> taette blade -> lys"""
from grund import *
from grund import _mk,_korn
from motor import tegn_blade
SK=(-SOLV[0]/SOLV[2],-SOLV[1]/SOLV[2])
@functools.lru_cache(4)
def _gren(seed=0):
    """skygge af et trae: grene og blade, 0..1 (1 = skygge), 700x1100, dækker 1400x2200 verdenspunkter"""
    r=np.random.default_rng(seed);a=np.zeros((1100,700),np.float32)
    def gren(x,y,v,l,b,d):
        if d==0 or b<.6: return
        n=int(l/14)
        for i in range(n):
            x2=x+math.cos(v)*14;y2=y+math.sin(v)*14;cv2.line(a,(int(x*8),int(y*8)),(int(x2*8),int(y2*8)),1.,max(1,int(b)),cv2.LINE_AA,3);x,y=x2,y2;v+=r.normal(0,.10)
            if r.random()<.30: gren(x,y,v+r.choice([-1,1])*r.uniform(.4,1.0),l*r.uniform(.4,.7),b*.55,d-1)
            if b<4 and r.random()<.75:
                k=r.integers(0,79);S=r.uniform(26,46);w=r.uniform(0,6.28);_blad(a[...,None],MIP[3],int(k),x+r.normal(0,14),y+r.normal(0,14),math.cos(w)*S,-math.sin(w)*S*.7,math.sin(w)*S,math.cos(w)*S*.7,-.0,0.,0.,0.,1.,1.,1.,1) if 0 else cv2.ellipse(a,(int((x+r.normal(0,16))*8),int((y+r.normal(0,16))*8)),(int(S*.30*8),int(S*.16*8)),math.degrees(w),0,360,1.,-1,cv2.LINE_AA,3)
    for x,y,v,l,b in ((-20,180,.25,620,13),(720,520,2.75,560,10),(120,1120,-1.15,560,9),(720,60,2.4,300,6)): gren(x,y,v,l,b,4)
    return cv2.GaussianBlur(a,(0,0),3.2)
LYS=dict(gylden=((1.50,1.10,.66),(.30,.36,.50)),dag=((1.16,1.04,.88),(.36,.40,.47)),skum=((.80,.44,.30),(.26,.28,.46)),nat=((0.,0.,0.),(.070,.095,.185)),daggry=((1.05,.70,.55),(.36,.40,.56)),graa=((.42,.42,.42),(.62,.66,.72)))
_YX=np.mgrid[0:H//8,0:W//8].astype(np.float32)*8+4
def pulje(L,X,Y,r,col,p=2.2,fx=1.):
    d=np.hypot((_YX[1]-X)/fx,_YX[0]-Y)/r;L+=(1/(1+(d*1.25)**(2*p)))[...,None]*np.array(col,np.float32)
class Mund:
    """loevblaeseren: spidsen (X,Y) paa skaermen, vinkel (0 = opad), styrke. Foelger maal [(t,x,y,styrke)] i verden"""
    def __init__(s,sc,maal,base=(620,1330),foelg=.22,sk=.74,navn='blaes',ind=None,ud=None,op=1.,vmax=.85):
        F=sc.F;s.sc=sc;s.sk=sk;s.navn=navn;s.S=np.zeros(F);s.X=np.zeros(F);s.Y=np.zeros(F);s.V=np.zeros(F);maal=sorted(maal);ax=None;s.op=op
        for f in range(F):
            t=sc.a+f/30;Mc=sc.kam(t);k=[m for m in maal if m[0]-.10<=t];m=k[-1] if k else maal[0];mx,my=pkt(Mc,m[1],m[2])
            if ax is None: ax,ay=mx,my
            e=1-math.exp(-1/30/.055);ax+=(mx-ax)*e;ay+=(my-ay)*e;bx,by=base(t) if callable(base) else base;tx=bx+foelg*(ax-540);ty=by+foelg*.35*(ay-700)*op
            u=1.
            if ind is not None: u*=f1(ind,ind+.30,t)
            if ud is not None: u*=1-f1(ud,ud+.25,t)
            ty+=(1-u)*900*op;s.X[f]=tx+2.2*math.sin(t*151)+5*math.sin(t*2.1);s.Y[f]=ty+2.*math.cos(t*173)+6*math.sin(t*1.7+1);v=math.atan2(ax-s.X[f],(s.Y[f]-ay)*op);s.V[f]=min(max(v,-vmax),vmax)+.006*math.sin(t*97)
            b=0.
            for q in maal:
                if t>=q[0]-.10: b=max(b,q[3]*(.42+.58*math.exp(-max(0,t-q[0])/.28)))
            s.S[f]=b*u
    def dy(s):
        o=np.zeros((s.sc.F,6))
        for f in range(s.sc.F):
            Mc=s.sc.kam(s.sc.a+f/30);a,b,tx,c,d,ty=Mc;D=a*d-b*c;X,Y=s.X[f]-tx,s.Y[f]-ty;x,y=(d*X-b*Y)/D,(-c*X+a*Y)/D;vx,vy=math.sin(s.V[f]),-math.cos(s.V[f])*s.op;wx,wy=(d*vx-b*vy)/D,(-c*vx+a*vy)/D;n=math.hypot(wx,wy);o[f]=(x,y,wx/n,wy/n,s.S[f],.27)
        return o
    def st(s,t): f=min(max((t-s.sc.a)*30,0),s.sc.F-1.001);i=int(f);k=f-i;return [q[i]*(1-k)+q[i+1]*k for q in (s.X,s.Y,s.V)]
    def tegn(s,o,t,skygge=False,sol=(.87,.87),lys=1.,al=1.):
        X,Y,V=s.st(t);mm,sm,(tx,ty)=_mund(s.navn);k=s.sk;v=V if s.op>0 else math.pi-V;c,q=math.cos(v)*k,math.sin(v)*k;w,h=mm[0].shape[1],mm[0].shape[0];dx,dy=w/2-tx,h/2-ty
        if Y>H+60 or Y<-60: return
        if skygge: X+=sol[0]*120*k;Y+=sol[1]*120*k;v2=v+.05;c,q=math.cos(v2)*k,math.sin(v2)*k;laeg(o,sm,ID,X+c*dx-q*dy,Y+q*dx+c*dy,k,v2,.62*al)
        else: laeg(o,mm,ID,X+c*dx-q*dy,Y+q*dx+c*dy,k,v,al,lys)
@functools.lru_cache(4)
def _mund(navn):
    m=ting(navn)[0];a=m[...,3];y=int(np.argmax((a>.5).any(1)));x=np.nonzero(a[y+12]>.5)[0].mean();b=cv2.GaussianBlur(np.pad(a,((60,60),(60,60))),(0,0),13);s=np.zeros(b.shape+(4,),np.float32);s[...,3]=b
    return ting(navn),_mk(np.pad(s,((0,0),(0,0),(0,0)))),(x,y)

class Sc:
    a,b=0.,1.;hk=1900.;lys='dag';eks=1.;gren=.55;kontakt=.5;blaend=.0;EV=();ORD=();fl=1.
    def __init__(s): s.F=int(round((s.b-s.a)*30))+2;s.bl=None;s.gr=None;s.mu=None;s.ORD=[];s.rng=np.random.default_rng(abs(int(s.a*100))+7);s.byg()
    def kam(s,t): return kam()
    def under(s,o,Mc,t): pass
    def over(s,o,Mc,t): pass
    def oeverst(s,o,Mc,t): pass
    def lyskort(s,L,Mc,t): pass
    def lysm(s,t): return LYS[s.lys]
    def solret(s,Mc): z,v=zv(Mc);c,q=math.cos(v),math.sin(v);return (c*SK[0]-q*SK[1],q*SK[0]+c*SK[1])
    def dæk(s,B,ords,lead=.05,pad=16,ekstra=(),resten=None):
        """blade over et ord bliver liggende, til ordet kommer (det tidligste ord vinder). resten: tid for alle andre blade"""
        R=np.full(B.n,np.inf)
        for w in list(ords)+list(ekstra):
            if isinstance(w,Ord): x,y,bw,bh,t0=w.x,w.y,w.w/2+pad,w.h/2+pad,w.t0
            else: x,y,bw,bh,t0=w
            i=(np.abs(B.P0[:,0]-x)<bw+B.st*.36)&(np.abs(B.P0[:,1]-y)<bh+B.st*.36);R[i]=np.minimum(R[i],t0-lead)
        B.rel=np.where(np.isfinite(R),R,-1e9 if resten is None else resten)
    def ramme(s,B,x0,y0,x1,y1,t=1e9,boelge=60.):
        """bladene uden for feltet bliver liggende (til tiden t)"""
        x,y=B.P0[:,0],B.P0[:,1];q=boelge*np.sin(y*.011+B.n)+boelge*.7*np.sin(x*.013+2.);B.rel=np.where((x<x0+q)|(x>x1+q)|(y<y0+q)|(y>y1+q),np.maximum(B.rel,t),B.rel)
    def stoed(s,ords,st=1.,loeft=1.):
        """et vindstoed pr. ord, staerkere jo stoerre ordet er"""
        return [(w.t0-.05,w.x,w.y+w.h*.25,w.w*.40+90,(1500+w.h*7.5)*st,(260+w.h*2.0)*loeft,.075+w.h*.00008) for w in ords]
    def tegn(s,t):
        Mc=s.kam(t);o=s.pl.tegn(Mc);sr=s.solret(Mc);sol=(*sr,*SOLV)
        for w in s.ORD: w.tegn(o,Mc,t,s.jl if hasattr(s,'jl') else .12)
        s.under(o,Mc,t)
        if s.gr is not None and len(s.gr): _korn(o,s.gr,Mc,t,4.5)
        BL=[] if s.bl is None else (s.bl if isinstance(s.bl,list) else [s.bl]);sk=np.ones((3,H//4,W//4,1),np.float32);na=np.zeros((H//2,W//2,4),np.float32);G=[]
        for B in BL:
            if not B.a0<=t<=B.b0: continue
            P=B.til(t);idx=np.argsort(P[:,2],kind='stable').astype(np.int64);q=(MIP if B.mip is None else B.mip,P,B.kort,B.st,B.kr,B.tint,idx,Mc,s.hk,sol,.40,.86,B.skala);G.append(q);tegn_blade(0,o,sk,na,*q,s.kontakt)
        s.midt(o,Mc,t)
        for q in G: tegn_blade(1,o,sk,na,*q,0.)
        k=np.minimum(np.minimum(cv2.GaussianBlur(sk[0],(0,0),1.1),cv2.GaussianBlur(sk[1],(0,0),3.2)),cv2.GaussianBlur(sk[2],(0,0),8.))
        if s.mu is not None:
            for m in (s.mu if isinstance(s.mu,list) else [s.mu]): m.tegn(o,t,True,sr)
        o*=cv2.resize(k,(W,H),interpolation=cv2.INTER_LINEAR)[...,None];s.over(o,Mc,t)
        for q in G: tegn_blade(2,o,sk,na,*q,0.)
        if s.mu is not None:
            for m in (s.mu if isinstance(s.mu,list) else [s.mu]): m.tegn(o,t)
        s.oeverst(o,Mc,t)
        if na[...,3].any(): n=cv2.resize(cv2.GaussianBlur(na,(0,0),4.5),(W,H),interpolation=cv2.INTER_LINEAR);o*=1-n[...,3:];o+=n[...,:3]
        # lys: sol (med skygge af grene) + himmel + lamper
        sc,am=s.lysm(t);L=np.empty((H//8,W//8,3),np.float32);k=1.
        if s.gren>0:
            a,b,tx,c,d,ty=Mc;D=a*d-b*c;x=(d*(_YX[1]-tx)-b*(_YX[0]-ty))/D;y=(-c*(_YX[1]-tx)+a*(_YX[0]-ty))/D;x=(x+260+16*np.sin(t*1.3+y*.004)+7*math.sin(t*3.1))*.5;y=(y+150+13*np.cos(t*1.1+x*.006))*.5;k=1-s.gren*1.25*cv2.remap(_gren(getattr(s,'grens',0)),x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        L[:]=np.array(am,np.float32);L+=(np.array(sc,np.float32)*(k[...,None] if s.gren>0 else 1.));s.lyskort(L,Mc,t);o*=cv2.resize(L,(W,H),interpolation=cv2.INTER_LINEAR)*s.eks;s.efter(o,Mc,t);return o
    def midt(s,o,Mc,t): pass
    def efter(s,o,Mc,t): pass
# et saet blade kan vaere aktivt i en del af scenen
Blade.a0=-1e9;Blade.b0=1e9;Blade.mip=None
# ---------- efterbehandling
_KORN=[cv2.GaussianBlur(np.random.default_rng(50+i).normal(0,1,(H,W)).astype(np.float32),(0,0),.62)*1.55 for i in range(6)]
_vy,_vx=np.mgrid[0:H,0:W].astype(np.float32);_VIG=(1-.34*np.clip(np.hypot((_vx-540)/760,(_vy-930)/1240),0,1.4)**2.6)[...,None].astype(np.float32);del _vx,_vy
def faerdig(o,n,korn=.016,vig=1.):
    """lineaert lys -> 8 bit: lille glorie, bloed skulder, vignet, filmkorn"""
    q=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA);b=np.maximum(q-.75,0);b=cv2.GaussianBlur(b,(0,0),5.)*.55+cv2.GaussianBlur(b,(0,0),18.)*.45;o=o+cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)*.55
    o*=_VIG if vig==1 else 1-(1-_VIG)*vig;x=np.maximum(o,0)*1.12;y=x*(1+x/9.)/(1+x*.62);y=np.power(np.clip(y,0,1),1/2.2,dtype=np.float32);y=y+(y-.5)*.10*(1-np.abs(2*y-1));g=y.mean(2,keepdims=True)
    k=_KORN[(n*5)%6];k=np.roll(k,((n*131)%H,(n*379)%W),(0,1));k=k[::-1] if n%2 else k;y+=(k*korn)[...,None]*(1.15-.75*g);return (np.clip(y,0,1)*255+.5).astype(np.uint8)

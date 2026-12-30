"""MAGNETEN: filmens motor. Spaanerne flyver fra billede til billede, tingene ligger paa bordet med skygge og pels, kameraet og lampen lever.
    @billede('navn')            et billede af spaaner (Billede), regnet ud foerste gang det skal bruges
    skift('navn', t, d, art, …) billedet staar faerdigt praecis paa t; flyveturen tager d sekunder
    @under(a, b) / @over(a, b)  en ting mellem tiden a og b, under eller over spaanerne
    @liv('navn')                bevaegelse inde i et billede (X = tilstanden: x, y, a, t, z, sk, alfa)"""
from bord import *
import json,time
from lys import _tf as tf
sys.path.insert(0,os.path.join(HER,'..','..','ting'));MFOTO=HER+'/foto/'          # rigtige ting, klippet fri (se foto/KREDITERING.md)
CM=ROD;_f=CM+'/lyd/ordtider.json'
D_=json.load(open(_f)) if os.path.exists(_f) else dict(linjer=[],slag=[.5*i for i in range(17)],takter=[2.*i for i in range(5)],laengde=float(os.environ.get('LYS_LAENGDE',8.)))      # uden lyd: 8 sekunder i 120 BPM
LI={l['k']:l for l in D_['linjer']};SLAG=np.array(D_['slag']);TAKT=np.array(D_['takter']);UD_=D_['laengde']
def O(k,i=0): return LI[k]['ord'][i][1]
N=int(os.environ.get('SPAAN',170000));R1=functools.lru_cache(1)
@R1
def SP(): return Spaan(N,l=(5.,10.),b=(1.3,2.3))
@R1
def RN(): return np.random.default_rng(9).standard_normal((6,N)).astype(f32)
ss=lambda q:q*q*(3-2*q)
# ------------------------------------------------------------------ billederne
_B={};_C={}
def billede(navn):
    def d(f): _B[navn]=f;return f
    return d
def pic(navn):
    if navn not in _C:
        if len(_C)>9: _C.pop(next(iter(_C)))
        _C[navn]=_B[navn]()
    return _C[navn]
@R1
def U2(): return np.random.default_rng(77).random(N).astype(f32)
def B_(L,antal=1.,**k):
    """lys 0-1 -> spaaner med den faste gang i. antal = hvor stor en del af spaanerne der er med (resten er vaek)"""
    k={**dict(gam=.8,bund=.006,rille=.45),**k};k['bund']*=.22;P=Billede(L,SP(),**k);P.al=(U2()<antal).astype(f32);return P
def flad(poler): return lambda x,y:np.arctan2(*felt(x,y,poler)[::-1])
TOP=lambda y0=560,y1=700:np.clip((gitter()[1]-y0)/(y1-y0),0,1)          # tekstens plads oeverst holdes fri
def toner(g,a=None,lo=1,hi=99.3,gam=1.9,clahe=.25,k=2.2,skarp=.55,net=(5,8)):
    """foto (lineaert) -> lys, der virker som spaaner: haard kontrast og klare former"""
    a=np.ones_like(g) if a is None else a;q=np.power(np.clip(g,0,1),1/2.2);v=q[a>.5];l,h=np.percentile(v,(lo,hi));q=np.clip((q-l)/(h-l),0,1);c=cv2.createCLAHE(k,net);q=(1-clahe)*q+clahe*c.apply((q*255).astype('u1')).astype(f32)/255;b=cv2.GaussianBlur(q,(0,0),14);q=np.clip(q+skarp*(q-b),0,1);return np.power(q,gam)*a
def plac(I,cx,cy,b,ux=.5,uy=.5,v=0.,w=W,h=H,flip=False):
    """laegger et billede (hvilken som helst kanal) ind paa laerredet: punktet (ux,uy) i billedet kommer til (cx,cy), bredden bliver b"""
    if flip: I=I[:,::-1].copy()
    hh,ww=I.shape[:2];s=b/ww;r=math.radians(v);c,q=math.cos(r)*s,math.sin(r)*s;px,py=ux*ww,uy*hh
    if s<.7: I=cv2.GaussianBlur(I,(0,0),.4/s)
    return cv2.warpAffine(I,f32([[c,-q,cx-c*px+q*py],[q,c,cy-q*px-c*py]]),(w,h),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_LINEAR)
def tegnet(fn,slor=0.,w=W,h=H):
    """skia-tegning (hvid paa sort) -> lys 0-1"""
    S=skia.Surface(w,h);c=S.getCanvas();c.clear(0xFF000000);fn(c);g=S.toarray()[...,1].astype(f32)/255;return cv2.GaussianBlur(g,(0,0),slor) if slor else g
def kantpels(m,bred=20.,taet=.95,loes=.012,bund_=.0018,seed=1,fri=None,ude=True,antal=.5):
    """spaaner, der staar som en pels om kanten af tingen m (0-1) og peger ud fra den"""
    q=(m>.5).astype(np.uint8);d=cv2.distanceTransform(1-q,cv2.DIST_L2,5);g=cv2.GaussianBlur(d,(0,0),5);gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=5);st=stoej(W,H,46,seed+3,2);L=taet*np.exp(-np.power(d/(bred*(.45+1.3*st)),1.35))*(d>0)+loes*np.exp(-d/150.);L=L+taet*.8*np.exp(-d/9.)*(q>0) if not ude else L;v=np.arctan2(gy,gx);v2=cv2.resize(v,(W//2,H//2),interpolation=cv2.INTER_NEAREST)
    if fri is not None: L=L*fri
    P=Billede(L,SP(),gam=1.,bund=bund_*.40,rille=.8,uro=.22,base=lambda x,y:v2 if x.ndim==2 else v[np.clip(y.astype(int),0,H-1),np.clip(x.astype(int),0,W-1)],seed=seed,glans=.75,mindst=.35,s1=9.);k=np.exp(-slaa_op(d,P.x,P.y,1.)/60.);v=v.astype(f32);w=v[np.clip(P.y.astype(int),0,H-1),np.clip(P.x.astype(int),0,W-1)];P.a=bland_vinkel(P.a,w+.24*SP().va,k).astype(f32);P.al=(U2()<antal).astype(f32);return P
# ------------------------------------------------------------------ tidslinjen
SK=[]
def skift(navn,t,d,art='klip',**p): SK.append(dict(n=navn,t=t,d=d,art=art,p=p))
LIV={}
def liv(*navne):
    def d(f):
        for n in navne: LIV.setdefault(n,[]).append(f)
        return f
    return d
UND,OVR=[],[]
def under(a,b):
    def d(f): UND.append((a,b,f));return f
    return d
def over(a,b,z=0):
    def d(f): OVR.append((a,b,f,z));return f
    return d
STOED=[];LAMPE=[];ZOOM=[]
def stoed(t,k=10.,v=None): STOED.append((t,k,v))               # et lille slag i bordet
def lampe(a,b,fra,til,): LAMPE.append((a,b,fra,til))            # lampens styrke glider
class X_: pass
def _med(X,A,B,q): X.alfa=X.alfa*(A.al+(B.al-A.al)*np.clip(q*1.5-.25,0,1));X.a=bland_vinkel(A.a,B.a,ss(q)).astype(f32);X.t=A.t+(B.t-A.t)*ss(q);return X
def fly(A,B,k,art,p):
    """flyveturen fra billede A til billede B. k = 0-1"""
    S=SP();r=RN();u,v=S.u,S.v;X=X_();X.sk=1.;X.alfa=1.;ax,ay,bx,by=A.x,A.y,B.x,B.y
    if art=='fej':                                            # magneten fejer forbi, og svaermen foelger den
        m0,m1=p['fra'],p['til'];dx,dy=m1[0]-m0[0],m1[1]-m0[1];l2=dx*dx+dy*dy;pa=np.clip(((ax-m0[0])*dx+(ay-m0[1])*dy)/l2,0,1);pb=np.clip(((bx-m0[0])*dx+(by-m0[1])*dy)/l2,0,1);s0=pa*.60+u*.07;s1=np.minimum(np.maximum(pa+.22,pb+.10)*.62+.26+v*.10,1.);q=np.clip((k-s0)/(s1-s0),0,1);km=np.clip((s0+s1)/2,0,1);sp=p.get('spred',75.);bu=p.get('bue',0.);cx=m0[0]+dx*km+r[0]*sp-dy*bu*4*km*(1-km);cy=m0[1]+dy*km+r[1]*sp+dx*bu*4*km*(1-km);e=q;X.x=(1-e)**2*ax+2*e*(1-e)*cx+e*e*bx;X.y=(1-e)**2*ay+2*e*(1-e)*cy+e*e*by;X.z=np.sin(np.pi*q)*p.get('z',95.)*(.35+u)
    elif art=='sug':                                          # alt ind i ét punkt, og ud igen som det naeste billede
        cx,cy=p['c'];ra=p.get('r',62.);d=np.hypot(ax-cx,ay-cy);d=d/1500;q1=np.clip((k/.5-.42*d)/(1-.42),0,1)**2.1;q2=np.clip(((k-.5)/.5-.25*u)/.75,0,1);q2=1-(1-q2)**2.6;gx=cx+r[0]*ra;gy=cy+r[1]*ra;X.x=ax+(gx-ax)*q1;X.y=ay+(gy-ay)*q1;X.x=X.x+(bx-X.x)*q2;X.y=X.y+(by-X.y)*q2;q=q2;X.z=np.maximum(q1*(1-q2)*60*(.3+u),np.sin(np.pi*q2)*80*u)
    elif art=='spraeng':                                      # trykboelge fra et punkt
        cx,cy=p['c'];st=p.get('k',1.);dx,dy=ax-cx,ay-cy;d=np.hypot(dx,dy)+1;s0=np.minimum(d/1700,1)*.34;q=np.clip((k-s0)/(1-s0),0,1);ex=cx+dx/d*(d+st*(420+260*v)*np.exp(-d/900))+r[0]*70*st;ey=cy+dy/d*(d+st*(420+260*v)*np.exp(-d/900))+r[1]*70*st;f=1-(1-q)**3;e=ss(np.clip((q-.18)/.82,0,1));X.x=(ax+(ex-ax)*np.clip(f*1.5,0,1))*(1-e)+bx*e;X.y=(ay+(ey-ay)*np.clip(f*1.5,0,1))*(1-e)+by*e;X.z=np.sin(np.pi*q)*150*st*(.2+u)
    elif art in('fald','stig'):                               # bordet bliver vippet: alt glider ud og det nye kommer ind
        s=1 if art=='fald' else -1;s0=.16*u+.10*(.5+.5*np.sin(ax/90.));q1=np.clip((k/.55-s0)/(1-s0),0,1)**2;q2=np.clip(((k-.42)/.58-.22*v)/.78,0,1);q2=1-(1-q2)**2.4;yy=ay+s*q1*(H+260);y2=by-s*(1-q2)*(H+260);n=q1>=.999;X.x=np.where(n,bx+r[0]*30*(1-q2),ax+r[0]*26*q1);X.y=np.where(n,y2,yy);X.alfa=np.where((q1>=.999)&(q2<=0),0,1).astype(f32);q=np.where(n,1.,0.);X.z=np.full(N,26.,f32)*np.sin(np.pi*np.clip(np.where(n,q2,q1),0,1))
    elif art=='drys':                                         # spaanerne loeber ned til den naeste linje; dem, der bliver i ordet, ligger stille
        fl=(np.abs(bx-ax)+np.abs(by-ay))>.5;s0=.32*u;q=np.clip((k-s0)/(1-.32),0,1);g=q**p.get('tyngde',1.9);X.x=np.where(fl,ax+(bx-ax)*ss(q)+r[0]*16*np.sin(np.pi*q),ax);X.y=np.where(fl,ay+(by-ay)*g,ay);X.z=np.where(fl,np.sin(np.pi*q)*70*(.2+u),0.).astype(f32);q=np.where(fl,q,1.)
    elif art=='ryst':                                         # hele bordet bliver rystet, og billedet staar der
        b=p.get('k',120.);f=int(round(k*p.get('n',9)));z=np.random.default_rng(100+f).standard_normal((2,N)).astype(f32);q=np.clip((k-.12)/.76,0,1);g=np.sin(np.pi*np.clip(k,0,1))**.8;e=ss(np.clip((q-.3*u)/.7,0,1));X.x=ax+(bx-ax)*e+z[0]*b*g;X.y=ay+(by-ay)*e+z[1]*b*g*.8;X.z=np.abs(z[0])*70*g;q=e
    elif art=='hvirvel':                                      # rundt om et punkt
        cx,cy=p['c'];w=p.get('v',2.6);e=ss(np.clip((k-.18*u)/.82,0,1));f=lambda x,y,th,z_:(cx+((x-cx)*np.cos(th)-(y-cy)*np.sin(th))*z_,cy+((x-cx)*np.sin(th)+(y-cy)*np.cos(th))*z_);da=np.hypot(ax-cx,ay-cy);db=np.hypot(bx-cx,by-cy);x1,y1=f(ax,ay,w*e*(1.4-np.minimum(da/900,1)),1-.45*np.sin(np.pi*e));x2,y2=f(bx,by,-w*(1-e)*(1.4-np.minimum(db/900,1)),1-.45*np.sin(np.pi*e));X.x=x1+(x2-x1)*e;X.y=y1+(y2-y1)*e;X.z=np.sin(np.pi*e)*60*(.3+u);q=e
    elif art=='dyk':                                          # kameraet dykker ned gennem billedet
        cx,cy=p['c'];s=p.get('s',4.);n=k<.5
        if n: z=1+(s-1)*ind(k*2)*1.;X.x=cx+(ax-cx)*z;X.y=cy+(ay-cy)*z;X.sk=min(3.2,z);q=np.zeros(N,f32)
        else: z=.30+.70*ud((k-.5)*2);X.x=cx+(bx-cx)*z;X.y=cy+(by-cy)*z;X.sk=max(.6,z);q=np.ones(N,f32)
        X.z=np.zeros(N,f32)
    elif art=='bolge':                                        # en boelge loeber hen over bordet; spaanerne hopper over i det nye
        an=math.radians(p.get('v',0.));c,s=math.cos(an),math.sin(an);g_=lambda x,y:np.clip(((x-540)*c+(y-960)*s)/(540*abs(c)+960*abs(s))*.5+.5,0,1);s0=g_(ax,ay)*.50+.07*u;s1=np.minimum(np.maximum(s0+.22,g_(bx,by)*.56+.34+.10*v),1.);q=np.clip((k-s0)/(s1-s0),0,1);e=ss(q);X.x=ax+(bx-ax)*e;X.y=ay+(by-ay)*e;X.z=np.sin(np.pi*q)*p.get('z',150.)*(.35+.65*u)
    elif art=='ring':                                         # ring i vandet: udefra fra et punkt
        cx,cy=p['c'];s0=np.minimum(np.hypot(ax-cx,ay-cy)/1500,1)*.52+.07*u;s1=np.minimum(np.maximum(s0+.22,np.minimum(np.hypot(bx-cx,by-cy)/1500,1)*.58+.32+.10*v),1.);q=np.clip((k-s0)/(s1-s0),0,1);e=ss(q);X.x=ax+(bx-ax)*e;X.y=ay+(by-ay)*e;X.z=np.sin(np.pi*q)*p.get('z',150.)*(.35+.65*u)
    else:                                                     # klip: det nye billede slaar op paa slaget
        X.x=bx+(ax-bx)*.0;X.y=by*1.;q=np.ones(N,f32);X.z=np.zeros(N,f32)
    return _med(X,A,B,q)
def _find(t):
    """(nuvaerende skift, det foer)"""
    n=len(SK);i=-1
    for j,s in enumerate(SK):
        if t>=s['t']-s['d']: i=j
    return i
def tilstand(t):
    if _find(t)<0: t+=UD_
    i=_find(t);s=SK[i];B=pic(s['n'])
    if t<s['t'] and s['d']>0: X=fly(pic(SK[i-1]['n']),B,(t-(s['t']-s['d']))/s['d'],s['art'],s['p'])
    else: X=X_();X.x,X.y,X.a,X.t,X.alfa=(np.broadcast_to(f32(q),(N,)).copy() for q in(B.x,B.y,B.a,B.t,B.al));X.z=np.zeros(N,f32);X.sk=1.          # altid kopier: aendrer et billedes liv i selve billedet, bliver det lagt oven i hver gang
    dt=t-s['t']
    if 0<=dt<.22: X.z=X.z+np.sin(np.pi*dt/.22)*34*SP().u**2*s['p'].get('hop',1.)          # efterhop, naar billedet lander
    fl=t<s['t'] and s['d']>0
    if fl and SK[i-1]['n']!=s['n'] and LIV.get(SK[i-1]['n']):          # billedet, der forlades: dets egen bevaegelse slipper spaanerne undervejs, saa alle naar frem
        nn=SK[i-1]['n'];tt=t+UD_ if (i==0 and t<2 and nn==SK[-1]['n']) else t;w=1-ss(min(1.,(t-(s['t']-s['d']))/s['d']/.75));x0,y0,z0,a0,t0,l0=X.x.copy(),X.y.copy(),X.z.copy(),X.a,X.t,np.broadcast_to(f32(X.alfa),(N,)).copy()
        for f in LIV[nn]: f(X,tt)
        X.x=(x0+(X.x-x0)*w).astype(f32);X.y=(y0+(X.y-y0)*w).astype(f32);X.z=z0+(X.z-z0)*w;X.a=bland_vinkel(a0,X.a,w).astype(f32);X.t=t0+(X.t-t0)*w;X.alfa=(l0+(X.alfa-l0)*w).astype(f32)
    for f in LIV.get(s['n'],[]): f(X,t+UD_ if (i==0 and t<2 and s['n']==SK[-1]['n']) else t)
    return X
# ------------------------------------------------------------------ kameraet
class Kam:
    def __init__(s,t):
        if _find(t)<0: t+=UD_
        i=_find(t);k=SK[i];a=k['t'];b=SK[i+1]['t'] if i+1<len(SK) else UD_-.26;z=k['p'].get('zoom',(1.02,1.055));s.z=z[0]+(z[1]-z[0])*max(0,min(1,(t-a)/max(.3,b-a))) if t>=a else (lambda g:g[0]+(g[1]-g[0]))(SK[i-1]['p'].get('zoom',(1.02,1.055)) if i else z)+(z[0]-(SK[i-1]['p'].get('zoom',(1.02,1.055))[1] if i else z[0]))*blod((t-(a-k['d']))/max(1e-3,k['d']));s.dx=s.dy=0.;s.r=0.
        for (q,st,v) in STOED:
            if 0<=t-q<.5: e=math.exp(-11*(t-q))*st;w=38*(t-q);vx,vy=(math.cos(math.radians(v)),math.sin(math.radians(v))) if v is not None else (.35,1.);s.dx+=e*math.cos(w)*vx;s.dy+=e*math.cos(w)*vy;s.z+=e*.0016
        s.cx,s.cy=540.,1000.
    def xy(s,x,y): return s.cx+(x-s.cx)*s.z+s.dx,s.cy+(y-s.cy)*s.z+s.dy
    def M(s): return f32([[s.z,0,s.cx*(1-s.z)+s.dx],[0,s.z,s.cy*(1-s.z)+s.dy]])
KAM=[None]
def K(): return KAM[0]
# ------------------------------------------------------------------ tingene
def lamp(t):
    v=1.
    for a,b,f,g in LAMPE:
        if t>=a: v=f+(g-f)*blod((t-a)/max(1e-3,b-a))
    return v
LAMP=[1.]
class Ting:
    """et rigtigt foto klippet fri (BGRA) eller et billede (rgb 0-1 sRGB, alfa). Lineaert og ganget med alfa"""
    def __init__(s,fil=None,I=None,a=None,maet=1.,gam=1.,lys=1.,bund_=0.,skaer=None,mx=1500):
        if fil is not None: q=cv2.imread(fil,-1);q=q if q.ndim==3 and q.shape[2]==4 else np.dstack([q[...,:3],np.full(q.shape[:2],255,np.uint8)]);I=q[...,2::-1].astype(f32)/255;a=q[...,3].astype(f32)/255
        if skaer: x0,y0,x1,y1=skaer;I=I[y0:y1,x0:x1];a=a[y0:y1,x0:x1]
        if max(a.shape)>mx: f=mx/max(a.shape);I=cv2.resize(I,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)
        L=np.power(np.clip(I,0,1),2.2*gam);g=(L@f32((.2126,.7152,.0722)))[...,None];L=(g+(L-g)*maet)*lys+bund_;s.a=np.ascontiguousarray(a.astype(f32));s.I=np.ascontiguousarray((L*a[...,None]).astype(f32));s.h,s.w=a.shape
@functools.lru_cache(48)
def _pyr(T,n):
    I,a=T.I,T.a
    for _ in range(n): I=cv2.resize(I,(max(1,I.shape[1]//2),max(1,I.shape[0]//2)),interpolation=cv2.INTER_AREA);a=cv2.resize(a,(max(1,a.shape[1]//2),max(1,a.shape[0]//2)),interpolation=cv2.INTER_AREA)
    return I,a
def laeg_ting(L,T,x,y,b,v=0.,z=.15,alfa=1.,lys=1.,sx=1.,sy=1.,vel=(0.,0.),ux=.5,uy=.5,skyg=.85,kam=True,blaend=None,skraa=0.):
    """tingen paa bordet. x,y = hvor punktet (ux,uy) ligger, b = bredde i pixels, v = drejning med uret, z = hoejde (0 ligger, 1 haenger hoejt), vel = pixels pr. billede (bevaegelsessloering)"""
    if alfa<=.004 or b<2: return L
    k=K();s=b/T.w*(1+.16*z)
    if kam and k is not None: x,y=k.xy(x,y);s*=k.z
    r=math.radians(v);n=0;q=max(abs(sx),abs(sy))*s
    while q<.5 and n<5: q*=2;n+=1
    I,a=_pyr(T,n);f=T.w/a.shape[1];A=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]])@np.array([[sx*s*f,skraa*s*f],[0,sy*s*f]]);p=np.array([ux*a.shape[1],uy*a.shape[0]]);o=np.array([x,y])-A@p;hj=np.array([A@np.array(c)+o for c in((0,0),(a.shape[1],0),(0,a.shape[0]),(a.shape[1],a.shape[0]))]);f1=b/500.;dx,dy=(9+150*z)*.62*max(.35,min(1.6,f1)),(9+150*z)*.5*max(.35,min(1.6,f1));sl=(3.5+30*z)*max(.5,min(1.5,f1));m=int(sl*3+max(dx,dy)+abs(vel[0])+abs(vel[1])+8);h,w=L.shape[:2];x0,y0=max(0,int(hj[:,0].min())-m),max(0,int(hj[:,1].min())-m);x1,y1=min(w,int(hj[:,0].max())+m),min(h,int(hj[:,1].max())+m)
    if x1<=x0 or y1<=y0: return L
    M=np.c_[A,o-(x0,y0)].astype(f32);sz=(x1-x0,y1-y0);J=cv2.warpAffine(I,M,sz,flags=cv2.INTER_LINEAR);c=cv2.warpAffine(a,M,sz,flags=cv2.INTER_LINEAR);fa=math.hypot(*vel)
    if fa>4:
        nn=int(min(20,fa/4))+2;J2=np.zeros_like(J);c2=np.zeros_like(c)
        for i in range(nn): e=(i/(nn-1)-.5)*.6;TT=f32([[1,0,vel[0]*e],[0,1,vel[1]*e]]);J2+=cv2.warpAffine(J,TT,sz)/nn;c2+=cv2.warpAffine(c,TT,sz)/nn
        J,c=J2,c2
    U=L[y0:y1,x0:x1]
    if skyg: g=cv2.warpAffine(c,f32([[1,0,dx],[0,1,dy]]),sz);e=1-skyg*alfa*np.clip(bloed(g,sl)*1.05,0,1);g=cv2.warpAffine(c,f32([[1,0,dx*.25],[0,1,dy*.25]]),sz);e*=1-.40*alfa*np.clip(bloed(g,sl*3.2+6),0,1);U*=e[...,None]
    li=lampelys(np.float32(x),np.float32(y)) if blaend is None else blaend;c=c[...,None]*alfa;U*=1-c;U+=J*(alfa*lys*LAMP[0]*float(.35+.75*li));return L
def skialag(L,fn,z=.12,lys=1.,skyg=.8,kam=True,maet=1.,alfa=1.):
    """alt, der kan tegnes i skia (sedler, moenter, skilte), som et lag med skygge under lampen"""
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);k=K()
    if kam and k is not None: m=k.M();c.concat(skia.Matrix.MakeAll(*[float(v) for v in m.ravel()],0,0,1))
    fn(c);q=S.toarray(colorType=skia.kRGBA_8888_ColorType);a=q[...,3].astype(f32)/255;ys=np.where(a.max(1)>0)[0]
    if not len(ys): return L
    xs=np.where(a.max(0)>0)[0];m=int(30+140*z);y0,y1,x0,x1=max(0,ys[0]-m),min(H,ys[-1]+m),max(0,xs[0]-m),min(W,xs[-1]+m);a=a[y0:y1,x0:x1]*alfa;I=np.power(q[y0:y1,x0:x1,:3].astype(f32)/255/np.maximum(q[y0:y1,x0:x1,3:].astype(f32)/255,1e-3),2.2);g=(I@f32((.2126,.7152,.0722)))[...,None];I=g+(I-g)*maet;U=L[y0:y1,x0:x1];sz=(x1-x0,y1-y0)
    if skyg: d=9+150*z;h=cv2.warpAffine(a,f32([[1,0,d*.62],[0,1,d*.5]]),sz);e=1-skyg*np.clip(bloed(h,3.5+26*z),0,1);h=cv2.warpAffine(a,f32([[1,0,d*.2],[0,1,d*.2]]),sz);e*=1-.35*np.clip(bloed(h,14+60*z),0,1);U*=e[...,None]
    xx,yy=gitter();li=(.35+.75*lampelys(xx[y0:y1,x0:x1],yy[y0:y1,x0:x1]))*lys*LAMP[0];U*=1-a[...,None];U+=I*(a*li)[...,None];return L
# ------------------------------------------------------------------ magneten: hvor den er, og hvad den goer ved spaanerne
MAG=[]
def magnet(a,b,fn,**k): MAG.append((a,b,fn,k))                # fn(t) -> (x, y, v, sk, z[, vend])
def _mag(fn,t):
    q=fn(t);return Magnet(q[0],q[1],q[2],q[3],q[4],q[5] if len(q)>5 else 0.)
magn=_mag
def traek(X,m,R=150.,k=.55,rej=.8):
    """spaanerne naer polerne bliver trukket ind og rejser sig langs feltet"""
    P=m.poler();x,y=X.x,X.y;sx=np.zeros(N,f32);sy=np.zeros(N,f32);w=np.zeros(N,f32)
    for px,py,q in P: dx=px-x;dy=py-y;g=np.exp(-(dx*dx+dy*dy)/(2*R*R));sx+=dx*g*k;sy+=dy*g*k;w=np.maximum(w,g)
    bx,by=felt(x,y,P);X.a=bland_vinkel(X.a,np.arctan2(by,bx)+.15*SP().va,np.clip(w*rej*1.6,0,1)).astype(f32);X.x=x+sx;X.y=y+sy;X.z=X.z+w*22*SP().u;return X
# ------------------------------------------------------------------ hele billedet
LUK=1/58.                                                      # lukkertid
SIDST={}
def vind(U,t):
    for q in U:
        if q[0]<=t<q[1]: yield q,t
        elif q[0]<=t+UD_<q[1]: yield q,t+UD_
def raa(t):
    if t-UD_>=SK[0]['t']-SK[0]['d']: t-=UD_                     # loopet: praecis naar det foerste skift begynder
    k=KAM[0]=Kam(t);l=LAMP[0]=lamp(t);B=bund();L=cv2.warpAffine(B,k.M(),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*l
    for (a,b,f),tt in vind(UND,t): f(L,tt)
    X=tilstand(t);mm=[(q[2],q[3],tt) for q,tt in vind(MAG,t)]
    for fn,kw,tt in mm:
        if kw.get('traek',1): traek(X,_mag(fn,tt),kw.get('R',150.),kw.get('kraft',.55))
    X0=tilstand(t-LUK);k0=Kam(t-LUK)
    for fn,kw,tt in mm:
        if kw.get('traek',1): traek(X0,_mag(fn,tt-LUK),kw.get('R',150.),kw.get('kraft',.55))
    x,y=k.xy(X.x,X.y);x0,y0=k0.xy(X0.x,X0.y)
    for f in SKRUB: x,y,X.a,X.z,X.t,X.alfa=f(x,y,X.a,X.z,X.t,X.alfa,t);x0,y0=f(x0,y0,X0.a,X0.z,X0.t,X0.alfa,t-LUK)[:2]
    vx,vy=(x-x0)*1.5,(y-y0)*1.5
    f=np.abs(vx)+np.abs(vy)>900;vx=np.where(f,0,vx);vy=np.where(f,0,vy);vx,vy=(vx*X.vm,vy*X.vm) if hasattr(X,'vm') else (vx,vy);sk=X.sk*k.z*(1+X.z/900.)
    tegn(L,x.astype(f32),y.astype(f32),X.a,SP(),X.t*1.3,alfa=X.alfa,vx=vx.astype(f32),vy=vy.astype(f32),z=X.z*.9,sk=sk,lys=lampelys(x,y)*l,spec=1.95,p=20.,diff=.27,amb=.05)
    lag=sorted([(q[3],0,(q[2],None),tt) for q,tt in vind(OVR,t)]+[(kw.get('lag',5),1,(fn,kw),tt) for fn,kw,tt in mm],key=lambda q:q[:2])
    for z,art,(fn,kw),tt in lag:
        if art==0: fn(L,tt);continue
        m=_mag(fn,tt);m0=_mag(fn,tt-LUK);px,py=k.xy(m.x,m.y);qx,qy=k0.xy(m0.x,m0.y);m.x,m.y=px,py;m.sk*=k.z;s=((px-qx)*1.5,(py-qy)*1.5);s=(0,0) if math.hypot(*s)>700 else s;pu=slag(t%UD_,SLAG,7.);magnet_paa(L,m,puls=pu,sving=(-s[0]*.5,-s[1]*.5),pelsk=kw.get('pels',1.)(t) if callable(kw.get('pels',1.)) else kw.get('pels',1.),lys=1.05*l,sloer=s)
    return L
TXT=[]
SKRUB=[]
def vm(I,s='RapFraDK',y=1445): return vandmaerke(I,s,.20,y)
POV='POV: alt kommer din vej'
def film_(t,tekst=True):
    t=t%UD_;L=raa(t);I=fremkald(L,t,eks=1.32,vig=.66,korn=.034,gloed=.07,tone=((.0,.003,.010),(.010,.0,-.010)))
    if tekst:
        for f in TXT: f(I,t)
        maerkat(I,POV,t,til=4.,y=1560)
    return vm(I)
def ark(ud_,tt,kol=6,b=432,tekst=True):
    T0=time.time();U=[]
    for q in tt: I=film_(q,tekst);h=int(b*16/9);U.append(cv2.putText((cv2.resize(I,(b,h),interpolation=cv2.INTER_AREA)[...,::-1]*255).astype(np.uint8).copy(),'%.2f'%q,(8,h-10),0,.6,(0,0,255),2))
    while len(U)%kol: U.append(np.zeros_like(U[0]))
    cv2.imwrite(ud_,np.vstack([np.hstack(U[i:i+kol]) for i in range(0,len(U),kol)]),[1,90]);print(ud_,'%.2f s pr. billede'%((time.time()-T0)/len(tt)),flush=True)

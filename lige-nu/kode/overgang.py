"""alle skift mellem scenerne, noten og vandmaerket"""
from hjaelp import *
from hjaelp import _fbm
from motor import tegn_blade
import scA,scB,scC
from scA import S1,S2,S3,S4,S6,S7,S8
from scB import S9,S10,S11,S12,S13,S14,S15,plakat
from scC import S16,S17,S18,S19,S20,S21
def raa(K): return K.__new__(K)                                          # kun kameraet og klassens egne tal
_R3,_R9,_R6,_R16=raa(S3),raa(S9),raa(S6),raa(S16)
class Sky:
    """blade, der flyver taet paa linsen i et skift"""
    def __init__(s,T,n=170,seed=0,st=(150,250),omr=(-100,-100,1180,2020),styrke=5200.,loeft=5200.,midt=(540,1000),gu=(0,0),r=900,lys=1.,v=None):
        g=np.random.default_rng(seed);s.B=Blade(n,g,omr,st=st,v=v);s.B.P0[:,9]=1.;s.B.P0[:,2]=g.uniform(40,500,n);s.a=T-.12;s.F=22;gu=np.tile(np.array(gu,np.float64),(s.F,1));s.B.koer(s.a,s.F,None,[(s.a+.01,*midt,r,styrke,loeft,.18)],gust=gu,g=900.);s.lys=lys
    def tegn(s,o,t,al=1.,lys=None):
        if not s.a<=t<=s.a+(s.F-1)/30: return
        P=s.B.til(t);idx=np.argsort(P[:,2],kind='stable').astype(np.int64);lag=np.zeros((H,W,4),np.float32);na=np.zeros((H//2,W//2,4),np.float32);sk=np.ones((3,H//4,W//4,1),np.float32);tegn_blade(2,lag,sk,na,MIP,P,s.B.kort,s.B.st,s.B.kr,s.B.tint,idx,ID,1900.,(*SK,*SOLV),.40,.86,1.,0.)
        l=np.array(s.lys if lys is None else lys,np.float32)*np.ones(3,np.float32);a=lag[...,3:]*al;o*=1-a;o+=lag[...,:3]*l*al
        if na[...,3].any(): n=cv2.resize(cv2.GaussianBlur(na,(0,0),4.5),(W,H),interpolation=cv2.INTER_LINEAR)*al;o*=1-n[...,3:];o+=n[...,:3]*l
@functools.lru_cache(8)
def sky(*a): d=dict(a[1:]);return Sky(a[0],**d)
def skaler(im,z,v=0.,cx=540.,cy=960.):
    c,s=math.cos(v)*z,math.sin(v)*z;return cv2.warpAffine(im,np.float32([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
# ---------- de enkelte skift: f(t, A, B) hvor A og B er funktioner, der tegner scenen til tiden t
def pisk_(t0,t1):
    def f(t,A,B):
        e=lambda u: f1(t0,t1,u);k=e(t);a,b=A(t),B(t);n=int(W*k);o=np.empty_like(a);o[:,:W-n]=a[:,n:];o[:,W-n:]=b[:,:n];pisk(o,W*(e(t+.017)-e(t-.017))*.8);return o
    return f
def roeg_vaek(t0,t1,T):
    def f(t,A,B):
        if t<T: return A(t)
        o=B(t);q=(t-T)/(t1-T);xf=-500+2300*q**1.25;roeg(o,t,lambda X,Y:np.clip((X+.35*(Y-900)-xf)/300,0,2.6),vind=(2400,-260),col=(.92,.86,.79),st=1.,sk=.22,taerskel=.36,seed=40+ (0));return o
    return f
def paraply_(T):
    def f(t,A,B):
        if t<T: return A(t)
        o=B(t);q=t-T;_R3.paraply(o,_R3.kam(T+q*.6),T+q*.6,op=17000*q*q+900*q,lys=.98);return o
    return f
def eksplosion(T,mode):
    def f(t,A,B):
        q=(t-T)/.10;S=sky(T-.02,('seed',3),('n',210),('lys',(1.25,.95,.72)));z=lambda u: .42*math.exp(-abs(u)*1.6)
        if t<T: o=skaler(A(t),math.exp(.5*max(0,1+q)**2));drejsloer(o,.06,z=.16*max(0,1+q))
        else: o=skaler(B(t),math.exp(.45*max(0,1-q*.8)**2));drejsloer(o,.05,z=.14*max(0,1-q*.8))
        S.tegn(o,t);return o
    return f
def bil_over(t0,t1):
    def f(t,A,B):
        p=(t-t0)/(t1-t0);e=ind3(p*.55+.45)*1.0;y0=_R6.by(t0);y=y0-(y0+1500)*((p**1.7));k=1+1.55*ud3(p*1.35);x=_R6.BX+(540-_R6.BX)*ud3(p*1.6);a=A(t) if y>-300 else None;b=B(t) if p>.12 else None
        if b is None: o=a
        elif a is None: o=b
        else: Y=int(np.clip(y+60*k,0,H));o=a;o[Y:]=b[Y:]
        Mc=_R6.kam(t0) if p<=0 else kam(540,960,1.,0.);X,Y0=pkt(_R6.kam(t0),_R6.BX,y0);z0=zv(_R6.kam(t0))[0];tg(o,'bil',kam(540,960,1.,0.),X+(540-X)*ud3(p*1.6),Y0-(Y0+1700)*p**1.7,.262*z0*k,-.05*(1-ud3(p*2)),lys=(.52,.44,.38),skyg=20+500*p)
        # baglygterne lyser jorden roed bag bilen
        yb=Y0-(Y0+1700)*p**1.7+610*z0*k
        for sx in (-1,1):
            X2=540+(X-540)*(1-ud3(p*1.6))+sx*165*z0*k
            if yb<H+300: r=int(330*k);y1,y2,x1,x2=int(max(0,yb-r)),int(min(H,yb+r)),int(max(0,X2-r)),int(min(W,X2+r))
            if yb<H+300 and y2>y1 and x2>x1: yy,xx=np.mgrid[y1:y2,x1:x2].astype(np.float32);d=np.hypot(xx-X2,yy-yb);o[y1:y2,x1:x2]+=(np.exp(-(d/(26*k))**2)*2.2+np.exp(-d/(44*k))*.5)[...,None]*np.array((1.6,.10,.05),np.float32)
        return o
    return f
def moerke(T):
    def f(t,A,B):
        if t<T: o=A(t);o*=1-f1(T-.16,T-.02,t);return o
        q=(t-T)/.20;o=skaler(B(t),math.exp(.55*(1-ud3(q))));drejsloer(o,.0,z=.30*(1-min(q,1.))**2);o*=.02+.98*f1(0,.8,q);return o
    return f
def bunke(T):
    def f(t,A,B):
        S=sky(T-.10,('seed',8),('n',260),('midt',(250,900)),('r',1100),('styrke',6500.),('lys',(1.1,.82,.62)))
        if t<T: o=A(t)
        else: o=B(t)
        q=(t-T)/.11
        if abs(q)<1:           # ringen mellem de to billeder er skjult af blade
            a,b=A(t),B(t);k=(q+1)/2;yy,xx=_RK;r=np.hypot(xx-250,yy-900);m=np.clip((k*1750-r)/60,0,1);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)[...,None];o=a*(1-m)+b*m
        S.tegn(o,t);return o
    return f
_RK=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4+2
def pose_vaek(T):
    def f(t,A,B):
        if t<T: return A(t)
        o=B(t);q=t-T;_R9.posen(o,_R9.kam(T),T+q*.5,op=15000*q*q+1200*q,lys=(1.10,.92,.86));return o
    return f
@functools.lru_cache(1)
def _taeppe():
    """et taet loevtaeppe med ujaevn kant til hoejre (760 x 2100)"""
    g=np.random.default_rng(77);B=Blade(900,g,(-80,-60,700,2160),st=(150,235));x=B.P0[:,0];B.P0[:,0]=np.where(x>560,560+(x-560)*g.uniform(.2,1.4,B.n),x);o=np.zeros((2100,840,4),np.float32);sk=np.ones((3,8,8,1),np.float32);na=np.zeros((8,8,4),np.float32);tegn_blade(0,o,sk,na,MIP,B.P0.copy(),B.kort,B.st,B.kr,B.tint,np.arange(B.n),(1.,0.,0.,0.,1.,0.),1900.,(*SK,*SOLV),.40,.86,1.,.5);return _mk_(o)
from grund import _mk as _mk_
def taepper(t0,t1):
    def f(t,A,B):
        p=(t-t0)/(t1-t0);k=1-ud3(p/.42) if p<.42 else (0. if p<.56 else ind3((p-.56)/.44)*1.);o=(A if p<.5 else B)(t);m=_taeppe();d=900*k;l=(.62,.58,.62)
        laeg(o,m,ID,420-130-d,960,1.,0.,1.,l);laeg(o,m,ID,W-420+130+d,960,1.,math.pi,1.,l)
        v=900*((1-ud3((p+.02)/.42))-(1-ud3((p-.02)/.42))) if p<.42 else 0
        if abs(v)>10: pisk(o,abs(v)*.35)
        return o
    return f
def plakat_ind(t0,T):
    def f(t,A,B):
        if t>=T: return B(t)
        o=A(t);p=(t-t0)/(T-t0);e=p**1.6;plakat().tegn(o,ID,-700+1270*e,1900-950*e,.75+1.55*e,-1.5*(1-e)+.125,lys=(1.0,.93,.86),fx=.45+.55*e,z=500);return o
    return f
def papir_over(t0,T):
    A_=lambda: Ark(760,900,lambda c,w,h:(rk(c,0,0,w,h,(.80,.79,.75)),[tx(c,q,w/2,130+i*150,'mono',64,(.03,.03,.035),True) for i,q in enumerate(('1 ØL        45,-','1 ØL        45,-','1 ØL        45,-','I ALT: FOR MEGET'))]),papir=.02,fold=.10,seed=3)
    c={}
    def f(t,A,B):
        if t>=T: return B(t)
        if 0 not in c: c[0]=A_()
        o=A(t);p=(t-t0)/(T-t0);k=1.0+3.4*p**2;c[0].tegn(o,ID,540+30*p,2350-1560*ud3(p*1.05),k,.05+.10*p,lys=1.02,z=600);return o
    return f
def skum_vaek(T,t1):
    def f(t,A,B):
        if t<T: return A(t)
        o=B(t);q=(t-T)/(t1-T);roeg(o,t,lambda X,Y:np.clip(3.*(1-q*1.15)+.5*np.sin(X*.006+Y*.004)*q-(1-np.hypot(X-540,Y-700)/1500)*2.*q,0,2.6),vind=(500,-1500),col=(1.05,1.02,.94),st=1.,sk=.42,taerskel=.20,seed=15);return o
    return f
def popcorn_(T0,T1):
    """proppen springer, og ud af flasken kommer popcorn: fronten af popcorn aabner den naeste scene"""
    g=np.random.default_rng(5);n=210;an=g.permutation(np.linspace(0,2*np.pi,n,endpoint=False))+g.uniform(-.1,.1,n);rel=g.uniform(.60,1.17,n);st=np.sort(g.uniform(6.2,11.,n));sp=g.uniform(-9,9,n);ko=g.integers(0,6,n);fo=g.uniform(0,6.28,n)
    def f(t,A,B):
        p=(t-T0)/(T1-T0);mx,my=pkt(_R16.kam(min(t,T1)),_R16.D+668+math.sin(.56)*334,1405-math.cos(.56)*334);R=1750*max(p,0.)**1.35
        if p<.06: o=A(t)
        elif R>1560: o=B(t)
        else:
            yy,xx=_RK;m=cv2.resize(np.clip((R-np.hypot(xx-mx,yy-my))/70,0,1),(W,H),interpolation=cv2.INTER_LINEAR)[...,None];o=A(t)*(1-m)+B(t)*m
        for i in range(n):
            r=(R+60*min(p*8,1.))*rel[i];x,y=mx+math.cos(an[i])*r,my+math.sin(an[i])*r
            if -260<x<W+260 and -260<y<H+260: tg(o,'popcorn%d'%ko[i],ID,x,y,st[i]*(.34+.80*min(max(p,0.)*1.5,1.)),fo[i]+sp[i]*p,lys=(1.12,1.03,.92),skyg=16+90*min(p,1.))
        if p>.05:                      # kun fronten er sloeret: ordene foer og efter staar skarpt
            yy,xx=_RK;d=np.hypot(xx-mx,yy-my);w=np.exp(-((d-R)/(.30*R+110))**2)*min(1.,p*5);w=cv2.resize(w.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None];q=o.copy();drejsloer(q,0.,cx=mx,cy=my,z=.13);o=o*(1-w)+q*w
        return o
    return f
def boelge(t0,t1):
    def f(t,A,B):
        p=(t-t0)/(t1-t0);a,b=A(t),B(t);yy,xx=_BK;n=_fbm(xx*.16+4,yy*.16-t*40,4,t*2);yf=H+330-(H+760)*(p**.9)+70*np.sin(xx*.0052+1.+p*2)+(n-.45)*230;d=yy-yf             # d>0: bag boelgen
        m=np.clip(d/40,0,1);n2=_fbm(xx*.55+20,yy*.55-t*60,5,t*3);sk=np.clip(np.exp(-(np.maximum(-d,0)/14))*(d<0)+np.exp(-np.maximum(d,0)/120.)*(d>=0)*np.clip(.35+(n2-.36)*4.2,0,1),0,1);v=np.exp(-np.maximum(d,0)/330.)*(d>=0)*np.clip(1-p*.2,0,1)
        R=lambda q: cv2.resize(q.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
        o=a*(1-R(m))+b*R(m);V=R(v)*.86;o=o*(1-V)+V*(np.array([.10,.36,.36],np.float32)*(.65+.9*R(n2)));S=R(sk);o=o*(1-S)+S*np.array([.90,.94,.93],np.float32)*(.80+.35*R(n2));skg=R(np.exp(-np.maximum(-d,0)/60.)*(d<0)*.45*(1-np.exp(-np.maximum(-d,0)/9.)));return o*(1-skg)
    return f
_BK=np.mgrid[0:H//2,0:W//2].astype(np.float32)*2+1
def skygge_forbi(t0,t1):
    def f(t,A,B):
        p=(t-t0)/(t1-t0);k=f1(0.,1.,p);yy,xx=_RK;kant=1500-2700*k+.35*(yy-960)+26*np.sin(yy*.013+t*7);d=xx-kant                 # bred skygge fra hoejre mod venstre
        e=lambda q: 1/(1+np.exp(np.clip(q,-40,40)));s=e(-d/16.)*e((d-1150)/22.);b=e(-(d-575)/60.);R=lambda q: cv2.resize(q.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None];bb=R(b);o=(A(t)*(1-bb) if bb.min()<.995 else 0)+(B(t)*bb if bb.max()>.005 else 0);return o*(1-.93*R(s))
    return f
def hoejdezoom(t0,t1):
    def f(t,A,B):
        p=(t-t0)/(t1-t0);a,b=A(t),B(t);z=math.exp(-1.75*p**1.5);c,s=math.cos(.30*p)*z,math.sin(.30*p)*z;M=np.float32([[c,-s,540-c*540+s*960],[s,c,960-s*540-c*960]]);m=cv2.warpAffine(_FJ,M,(W,H));q=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA);k=(m*(1-f1(.55,1.,p)))[...,None];o=b*(1-k)+q*k;drejsloer(o,.03,z=.16*math.sin(math.pi*min(1,p+.05)));return o
    return f
_q=np.minimum(np.minimum(np.arange(W)[None]/150.,(W-1-np.arange(W))[None]/150.),np.minimum(np.arange(H)[:,None]/150.,(H-1-np.arange(H))[:,None]/150.));_FJ=np.clip(_q,0,1).astype(np.float32);_FJ=_FJ*_FJ*(3-2*_FJ)
def dyk(t0,t1):
    def f(t,A,B):
        k=f1(t0,t1,t);o=A(t)*(1-k);o+=B(t-TOT)*k;drejsloer(o,.04,z=.16);return o
    return f
def klip(T): return lambda t,A,B: A(t) if t<T else B(t)
# (fra, til, start, slut, skift)
SK_=[(S1,S2,1.90,2.07,pisk_(1.90,2.07)),(S2,S3,5.40,5.76,roeg_vaek(5.40,5.76,5.42)),(S3,S4,7.50,7.68,paraply_(7.52)),(S4,S6,10.77,10.95,eksplosion(10.86,0)),(S6,S7,12.74,13.10,bil_over(12.74,13.10)),(S7,S8,15.46,15.88,moerke(15.68)),(S8,S9,18.42,18.72,bunke(18.55)),(S9,S10,21.10,21.32,pose_vaek(21.13)),(S10,S11,23.87,24.07,taepper(23.87,24.07)),(S11,S12,26.47,26.60,plakat_ind(26.47,26.58)),(S12,S13,29.55,29.65,klip(29.60)),(S13,S14,32.52,32.66,papir_over(32.52,32.65)),(S14,S15,35.05,35.15,klip(35.10)),(S15,S16,37.98,38.08,klip(38.03)),(S16,S17,40.54,40.86,popcorn_(40.54,40.78)),(S17,S18,43.62,43.95,boelge(43.62,43.95)),(S18,S19,47.38,47.46,klip(47.42)),(S19,S20,49.27,49.53,skygge_forbi(49.27,49.53)),(S20,S21,52.42,52.68,hoejdezoom(52.42,52.68)),(S21,S1,54.80,54.90,dyk(54.80,54.90))]
def overgang(t,scene,SCL):
    for i,(K,L,t0,t1,f) in enumerate(SK_):
        if t<t0: return scene(K).tegn(t)
        if t<t1: return f(t,lambda u: scene(K).tegn(u),lambda u: scene(L).tegn(u))
    return scene(S1).tegn(t-TOT)
# ---------- note og vandmaerke
@functools.lru_cache(1)
def _note():
    s='POV: du er lidt for blæst lige nu';st=43;w=int(bred(s,'let',st))+76;f=Flade(w,92);rk(f.c,0,0,w,92,(0,0,0),30,.93);skriv(f.c,s,w/2,61,'let',st,pn((1,1,1)));return np.array(f.a).astype(np.float32)/255
@functools.lru_cache(1)
def _vm():
    f=Flade(420,70);p=pn((0,0,0),.34);p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5));skriv(f.c,'RAPFRADK',210,46,'let',30,p,mel=.30);skriv(f.c,'RAPFRADK',210,45,'let',30,pn((1,1,1),.36),mel=.30);return np.array(f.a).astype(np.float32)/255
def _paa(im,a,x,y,al=1.):
    h,w=a.shape[:2];x0,y0=int(round(x-w/2)),int(round(y-h/2));R=im[y0:y0+h,x0:x0+w].astype(np.float32);k=a[...,3:]*al;im[y0:y0+h,x0:x0+w]=np.clip(R*(1-k)+a[...,:3]*255*al+.5,0,255).astype(np.uint8)
def note_maerke(im,t):
    im=np.ascontiguousarray(im);_paa(im,_vm(),540,974)
    if t<4.15: _paa(im,_note(),540,184,1-f1(3.95,4.15,t))
    return im

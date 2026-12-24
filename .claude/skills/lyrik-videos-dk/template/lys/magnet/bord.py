"""BORDET: den sorte gummimaatte under lampen, magneten med pels af spaaner, og tingene, der bliver lagt paa."""
import sys,os;HER=os.path.dirname(os.path.realpath(__file__));sys.path[:0]=[HER,os.path.dirname(HER)]
from lys import *;from spaan import *
ROD=os.environ.get('LYS_ROD','.');LX,LY,LZ=130.,250.,980.            # lampens plads over bordet
def lampelys(x,y,fald=1180.,mindst=.0): r2=(x-LX)**2+(y-LY)**2+LZ*LZ;return np.clip(fald*fald/r2,mindst,3.)*LZ/np.sqrt(r2)*1.05
@functools.lru_cache(4)
def bund(k=.55,gang=1.05,rot=0.,dx=0.,dy=0.):
    M=Mat("Rubber004",gang,farve=(k,k,k*1.02),rot=rot,dx=dx,dy=dy,buk=.26);return flade(M,[Lampe(LX,LY,LZ,(1,.86,.68),1.05,1180.),Lampe(1080,1900,900,(.4,.6,1),.10)],rum=(.012,.012,.015),oeje=2600.)
# ------------------------------------------------------------------ magneten
SPX=960/(36/85*6.5);ANK=(480.,480.-.10*SPX)            # pixels pr. enhed i billederne fra Blender, og hvor drejepunktet ligger
@functools.lru_cache(64)
def _sprite(n):
    I=cv2.imread(f'{HER}/sprite/{n}.webp',-1).astype(f32)/255;return np.power(I[...,2::-1],2.2),I[...,3].copy()
@functools.lru_cache(2)
def _vinkler(): return [int(f[4:7]) for f in sorted(os.listdir(f'{HER}/sprite')) if f.startswith('rot_')]
class Magnet:
    """x,y = drejepunktet paa skaermen, v = drejning (0 = polerne nedad, med uret), s = stoerrelse (pixels pr. enhed; magneten er 1,7 x 2,1), z = hoejde over bordet"""
    POL=((-.62,1.04,1.),(.62,1.04,-1.))
    def __init__(s,x,y,v=0.,sk=200.,z=.3,vend=0.): s.x,s.y,s.v,s.sk,s.z,s.vend=x,y,v,sk,z,vend
    def ud(s,u,w):
        c,q=math.cos(math.radians(s.v)),math.sin(math.radians(s.v));return s.x+(u*c-w*q)*s.sk,s.y+(u*q+w*c)*s.sk
    def poler(s,k=1.):
        c=math.cos(math.radians(s.vend));return [(*s.ud(u*(c if abs(c)>.05 else .05),w),q*k) for u,w,q in s.POL]
    def lag(s,w=W,h=H):
        """(billede, alfa) i skaermens stoerrelse"""
        ve=int(round(s.vend/15))*15%360
        if ve and os.path.exists(f'{HER}/sprite/vend_{ve:03d}.webp'): n='vend_%03d'%ve;v0=0
        else: v=s.v%360;k=min(_vinkler(),key=lambda q:min((q-v)%360,(v-q)%360));n='rot_%03d'%k;v0=k
        I,a=_sprite(n);f=s.sk/SPX;r=math.radians(s.v-v0);c,q=math.cos(r)*f,math.sin(r)*f;M=f32([[c,-q,s.x-c*ANK[0]+q*ANK[1]],[q,c,s.y-q*ANK[0]-c*ANK[1]]])
        if f<.7: I=cv2.GaussianBlur(I,(0,0),.35/f);a=cv2.GaussianBlur(a,(0,0),.35/f)
        return cv2.warpAffine(I,M,(w,h),flags=cv2.INTER_LINEAR),cv2.warpAffine(a,M,(w,h),flags=cv2.INTER_LINEAR)
@functools.lru_cache(4)
def pels(n=1500,seed=3,lang=1.):
    """pelsen: kaeder af spaaner, der foelger feltlinjerne ud fra polerne. Alt i magnetens egne enheder: (x, y, vinkel, z, hvor langt ude 0-1)"""
    r=np.random.default_rng(seed);P=[(-.62,1.02,1.),(.62,1.02,-1.)];X,Y,A,Z,K,F=[],[],[],[],[],[]
    for pi,(px,py,q) in enumerate(P):
        u=np.where(r.random(n)<.72,r.uniform(-.24,.24,n),np.where(r.random(n)<.5,-.235,.235)+r.normal(0,.012,n));w=np.where(np.abs(u)<.232,r.uniform(-.02,.03,n),-r.random(n)**1.6*.34);x=px+u;y=py+w;L=r.gamma(4.,.055,n)*lang*(1-.35*np.abs(u)/.24)+.05;m=(r.integers(9,18,n));dx0=u/.24*.55;dy0=np.where(np.abs(u)<.232,1.,.15)
        for tr in range(17):
            on=tr<m;bx=np.zeros(n);by=np.zeros(n)
            for qx,qy,qq in P: ex=x-qx;ey=y-(qy-.10);rr=(ex*ex+ey*ey+.01)**1.3;bx+=qq*ex/rr;by+=qq*ey/rr
            bx*=q;by*=q;l=np.hypot(bx,by)+1e-6;bx/=l;by/=l;f=tr/np.maximum(m-1,1);g=np.exp(-tr/3.);bx=bx*(1-g)+dx0*g;by=by*(1-g)+dy0*g;l=np.hypot(bx,by)+1e-6;bx/=l;by/=l;st=L/m;sp=np.maximum(.020*(1-f),0)+.004
            X.append((x+r.normal(0,sp,n))[on]);Y.append((y+r.normal(0,sp,n))[on]);A.append((np.arctan2(by,bx)+r.normal(0,.20,n))[on]);Z.append((.10+.22*np.sin(np.pi*np.clip(f,0,1)))[on]);K.append(f[on]);F.append(np.full(on.sum(),tr));x=x+bx*st;y=y+by*st
    q=[np.concatenate(v).astype(f32) for v in(X,Y,A,Z,K)];p=r.permutation(len(q[0]));return [v[p] for v in q]
@functools.lru_cache(4)
def _pspaan(n): return Spaan(n,21,(7.,14.),(1.2,2.2),.10)
def magnet_paa(L,m,puls=0.,sving=(0.,0.),pelsk=1.,moerk=.85,lys=1.,sloer=None):
    """skygge, pels og magnet oven paa bordet. sving = hvor meget pelsen haenger efter (pixels), puls = 0-1 paa slaget"""
    I,a=m.lag();f=m.sk/220.;dx,dy=(34+150*m.z)*f*.62,(34+150*m.z)*f*.5
    if sloer and math.hypot(*sloer)>3:
        n=int(min(24,math.hypot(*sloer)/5))+2;J=np.zeros_like(I);b=np.zeros_like(a)
        for q in range(n): e=q/(n-1)-1;T=f32([[1,0,sloer[0]*e],[0,1,sloer[1]*e]]);J+=cv2.warpAffine(I,T,(W,H))/n;b+=cv2.warpAffine(a,T,(W,H))/n
        I=J;a=b;PM=True
    else: PM=False
    h=cv2.warpAffine(a,f32([[1,0,dx],[0,1,dy]]),(W,H));s1=1-moerk*np.clip(bloed(h,(7+30*m.z)*f),0,1);h=cv2.warpAffine(a,f32([[1,0,dx*.35],[0,1,dy*.35]]),(W,H));s2=1-.45*np.clip(bloed(h,(26+60*m.z)*f),0,1);L*=(s1*s2)[...,None];roed=bloed(a,46*f)[...,None]*f32((.0075,.0004,.0003))*lys;L+=roed
    if pelsk>0:
        u,w,an,z,k=pels();S=_pspaan(len(u));k2=k**1.6;fx=(1+.28*puls*k);uu=np.where(u<0,-.62,.62);x,y=m.ud(uu+(u-uu)*(1+.10*puls*k),1.02+(w-1.02)*fx);x=x+sving[0]*k2;y=y+sving[1]*k2;v=an+math.radians(m.v);n=len(u);al=(np.arange(n)/n<pelsk).astype(f32);sk=min(1.35,max(.62,f*.95));tegn(L,x.astype(f32),y.astype(f32),v,S,.62*(1-.25*k),alfa=al,sk=sk,z=(z+m.z*.4)*m.sk*.8,skyg=.8,rel=.35,lys=lampelys(x,y)*lys,amb=.05,spec=1.3)
    if PM: b=a[...,None];L*=1-b;L+=I*lys*1.0
    else: b=a[...,None];L*=1-b;L+=I*lys*(1. if True else b)
    return L

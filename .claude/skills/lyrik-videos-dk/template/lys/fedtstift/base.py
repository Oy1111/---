"""plader, kamera, film og skrift. ROD = arbejdsmappen med pl/ (pladerne), st/ (strøgene) og filmen selv"""
import os,sys,math,functools,numpy as np,cv2,skia
MOTOR=os.path.dirname(os.path.realpath(__file__)); SK=os.environ.get('LYS_TEMPLATE') or os.path.dirname(os.path.dirname(MOTOR))
sys.path[:0]=[SK+'/lys',SK+'/ting']
import lys as L, pen as p
from pen import f32,W,H,kl,d_,ud_,blod,GUL,Tegning,tegn
cv2.setNumThreads(1); FPS=30; TS=55.2; B=.6; HER=os.path.abspath(os.environ.get('ROD','.')); CREME=(.965,.94,.875); HVID=(.98,.98,.97)
@functools.lru_cache(40)
def pl(n): a=cv2.imread(f'{HER}/pl/{n}.png',0); assert a is not None,n; return a
@functools.lru_cache(40)
def plf(n): return cv2.imread(f'{HER}/pl/{n}.jpg')[...,::-1]
@functools.lru_cache(20)
def ma(n): return cv2.GaussianBlur(cv2.imread(f'{HER}/pl/{n}_m.png',0),(0,0),1.1)
def rys(t,s=0): q=t*12; i=math.floor(q); r=lambda k: np.random.default_rng((k%int(TS*12))*977+s).uniform(-1,1,3); a=blod(q-i); return r(i)*(1-a)+r(i+1)*a
def bump(t): x=(t%B)/B; n=int(t/B+1e-6); return math.exp(-6.5*x)*(.020 if (n-3)%4==0 else .011)
def kam(t,z=1.,x=0.,y=0.,r=0.,puls=1.,ro=1.):
    """pladens punkt (675 + x, 1200 + y) står midt i billedet"""
    w=rys(t)*ro; z=z*(1+puls*bump(t)); a=math.radians(r+.10*w[2]); c,s=math.cos(a)*z,math.sin(a)*z; cx,cy=675+x,1200+y; return f32([[c,-s,540-c*cx+s*cy+1.6*w[0]],[s,c,960-s*cx-c*cy+1.6*w[1]]])
def vp(a,M,kant=cv2.BORDER_REPLICATE): return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR if abs(M[0,0])>.7 else cv2.INTER_AREA,borderMode=kant)
def tre(g): return np.repeat((g.astype(f32)/255)[...,None],3,2) if g.ndim==2 else g.astype(f32)/255
def paa(I,F,m,a=1.):
    """F over I med masken m (0-1 eller uint8)"""
    m=(m.astype(f32)/255 if m.dtype==np.uint8 else m)*a; m=m[...,None]; I*=1-m; I+=F*m; return I
def billede(n,M,Mf=None,bag=None,slor=0.,fg=None):
    """2,5D: baggrunden for sig, det tegnede bag figuren, og figuren foran"""
    if Mf is None: return tre(vp(pl(n),M))
    b=vp(pl(n+'_b'),M); b=cv2.GaussianBlur(b,(0,0),slor) if slor else b; I=tre(b)
    if bag: bag(I)
    return paa(I,tre(vp(pl(n),Mf)),vp(ma(n),Mf,cv2.BORDER_REPLICATE if fg is None else cv2.BORDER_CONSTANT))
def pr(M,x,y): return M@f32([x,y,1])
# ------------------------------------------------------------ film: korn, glød, mørke kanter, lyslæk
@functools.lru_cache(2)
def _vig(k): y,x=np.mgrid[0:H,0:W].astype(f32); r=np.hypot((x-W/2)/(W*.80),(y-H/2)/(H*.64)); return (1-k*np.clip(r-.30,0,1)**1.5)[...,None].astype(f32)
@functools.lru_cache(1)
def _korn(): g=.75*p._rund(.85,11)+.42*p._rund(1.9,12); return np.tile(g/g.std(),(3,3))
@functools.lru_cache(1)
def _laek(): g=p._rund(44,21); g=cv2.resize(np.tile(g,(1,1)),(1024,1024)); return g
def laek(I,t,k,side=1,seed=0):
    """den gule filmstart fra coveret: lyset slår ind fra kanten"""
    if k<=.003: return I
    y,x=np.mgrid[0:H//8,0:W//8].astype(f32); u=x/(W/8); u=u if side<0 else 1-u; v=y/(H/8); g=_laek(); n=cv2.resize(g[(int(t*260)+seed)%500:][:240,100:235],(W//8,H//8)); q=np.clip((k*1.25-u*(1.0+.0*v)+.16*n)/.42,0,1); q=cv2.resize(cv2.GaussianBlur(q,(0,0),2.),(W,H)); C=np.stack([np.clip(q*1.5,0,1),np.clip(q*1.5-.32,0,1)*.86,np.clip(q*1.9-1.15,0,1)*.62],2); I[:]=1-(1-I)*(1-C*.96); return I
def film(I,t,vig=.95,korn=.034,eks=1.):
    if eks!=1: I*=eks
    q=cv2.resize(np.maximum(I-.62,0),(W//4,H//4),interpolation=cv2.INTER_AREA); G=cv2.resize(.6*cv2.GaussianBlur(q,(0,0),6)+.4*cv2.GaussianBlur(q,(0,0),22),(W,H)); I+=G*f32((.62,.52,.42)); I*=_vig(vig)
    n=int(round(t*FPS))%int(round(TS*FPS)); r=np.random.default_rng(n*7919+5); a,b=r.integers(0,1000,2); K=_korn()[a:a+H,b:b+W]; g=I@f32((.299,.587,.114)); I+=(korn*K*(.28+1.5*np.sqrt(np.clip(g,0,1))*(1.1-g)))[...,None]
    if r.random()<.22: x=int(r.integers(60,W-60)); y=int(r.integers(0,H-500)); l=int(r.integers(200,900)); I[y:y+l,x:x+1+int(r.random()<.3)]+=.20*r.uniform(.5,1)
    for _ in range(int(r.random()<.30)*int(r.integers(1,4))): cv2.circle(I,(int(r.integers(0,W)),int(r.integers(0,H))),int(r.integers(1,4)),(.75,.75,.72) if r.random()<.7 else (.02,.02,.02),-1,cv2.LINE_AA)
    I=np.clip(I,0,1,out=I); I=I*f32((.985,.99,.985))+f32((.010,.013,.017)); return I
def pisk(I,k,vandret=True):
    """hurtigt sving: uskarphed i bevægelsens retning"""
    n=int(abs(k))|1
    if n<3: return I
    return cv2.blur(I,(n,1) if vandret else (1,n))
def ryk(I,dx,dy): return cv2.warpAffine(I,f32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REFLECT)
# ------------------------------------------------------------ skrift
Lj=L.Linje; stak=L.stak
def skrift(I,Q,t): return L.skrift(I,Q,t,skygge=.85,papir=.35,falm=.10)
def slam(I,ord_,t,tider,til,st,y,farver=(CREME,),x=540,rot=0.,maks=960,skub=0.):
    """det samme ord slået ned igen og igen"""
    v=[i for i,q in enumerate(tider) if t>=q-.035]
    if not v or t>til+.08: return I
    i=v[-1]; k=ud_(d_(t,tider[i]-.035,tider[i]+.09)); st=min(st,st*maks/L.bredde(ord_,st)); a,b,P_,bund=L._ordlag(ord_,float(st),i,.5,'anton',0.); s=1+.20*(1-k)+.02*(i); al=min(1,.25+k*1.2)*(1-d_(t,til,til+.08)); h,w=a.shape; dx=skub*(1-k)
    M=cv2.getRotationMatrix2D((w/2,bund-st*.38),rot,s); M[:,2]+=(x+dx-w/2,y-st*.38-(bund-st*.38)); A=cv2.warpAffine(a,M,(W,H)); y0,y1=max(0,int(y-st*1.5)),min(H,int(y+st*.7)); A=A[y0:y1]
    if skub and k<.9: b=int(abs(skub)*.3*(1-k))|1; A=cv2.blur(cv2.blur(cv2.blur(A,(b,1)),(b,1)),(b,1))          # tre gange giver en blød smear, én gang giver klodser
    U=I[y0:y1]; g=np.clip(cv2.GaussianBlur(A,(0,0),st*.05)*1.15,0,1); U*=(1-.68*al*g)[...,None]; q=(A*al)[...,None]; U*=1-q; U+=f32(farver[i%len(farver)])*q; return I

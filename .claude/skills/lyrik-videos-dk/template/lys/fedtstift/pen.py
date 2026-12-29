"""DEN GULE STREG: strøg, der bliver tegnet, lever og løber væk. Alt i pladens koordinater (1350 x 2400).
    T = Tegning(strøg, t0, t1, b=10)            tegnes fra t0 til t1 med én pen, der aldrig slipper
    T = Tegning(..., ud=(u0, u1))               løber væk igen, forfra (som en slange)
    tegn(I, [T...], t, M)                       M = kameraet (2x3). Voksen, ru og levende (12 billeder i sekundet)"""
import cv2,numpy as np,math,functools,skia,os
f32=np.float32; W,H=1080,1920
kl=lambda x,a=0.,b=1.: a if x<a else b if x>b else x
d_=lambda t,a,b: kl((t-a)/(b-a)) if b!=a else float(t>=a)
ud_=lambda x: 1-(1-kl(x))**3
blod=lambda x: (lambda q:q*q*(3-2*q))(kl(x))
GUL=(.985,.735,.085)
TTF=os.environ.get('LYS_TTF') or os.path.join(os.path.dirname(os.path.realpath(__file__)),'../../ting/ttf')
# ---------------------------------------------------------------- former
def taet(p,d=6.):
    p=np.asarray(p,f32).reshape(-1,2); L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    if L[-1]<1e-3: return p[:1].repeat(2,0)+[[0,0],[.5,.5]]
    s=np.linspace(0,L[-1],max(2,int(L[-1]/d)+1)); return np.stack([np.interp(s,L,p[:,i]) for i in (0,1)],1).astype(f32)
def kurve(*p,luk=False,n=16):
    """blød kurve gennem punkterne (Catmull-Rom)"""
    p=np.asarray(p,f32); q=np.vstack([p[-1],p,p[0],p[1]]) if luk else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); t=np.linspace(0,1,n,endpoint=False)[:,None]; U=[]
    for a,b,c,d in zip(q,q[1:],q[2:],q[3:]): U.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    return taet(np.vstack(U+[p[:1] if luk else p[-1:]]))
def lin(*p): return taet(p)
def ring(cx,cy,rx,ry=None,rot=0.,om=1.12,start=-2.2,glid=.05,seed=1):
    """håndtegnet ring: går lidt forbi sig selv"""
    ry=ry or rx; r=np.random.default_rng(seed); a=np.linspace(0,2*math.pi*om,90); k=1+glid*(a/a[-1]-.5)*2+.018*np.sin(a*2+r.uniform(0,6)); x,y=rx*k*np.cos(a+start),ry*k*np.sin(a+start); c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot)); return taet(np.stack([cx+c*x-s*y,cy+s*x+c*y],1))
def flueben(x,y,s): return kurve((x-.42*s,y-.02*s),(x-.20*s,y+.20*s),(x-.08*s,y+.34*s),(x+.02*s,y+.14*s),(x+.24*s,y-.24*s),(x+.56*s,y-.60*s))
def kryds(x,y,s,h=None): h=h or s; return [kurve((x-s/2,y-h/2),(x-.05*s,y+.03*h),(x+s/2,y+h/2)),kurve((x+s*.48,y-h*.52),(x+.03*s,y-.02*h),(x-s*.5,y+h*.48))]
def kruse(p0,p1,n,h,seed=1):
    """frem og tilbage: skravering eller overstregning fra p0 til p1"""
    r=np.random.default_rng(seed); p0,p1=np.array(p0,f32),np.array(p1,f32); d=p1-p0; N=np.array([-d[1],d[0]])/(np.linalg.norm(d)+1e-6); P=[p0+d*(i/n)+N*h*(.5 if i%2 else -.5)*r.uniform(.75,1.15) for i in range(n+1)]; return kurve(*P,n=8)
def boks(*p,over=14):
    """fire hjørner, fire hurtige streger, der går lidt over hinanden"""
    p=np.asarray(p,f32); U=[]
    for i in range(4):
        a,b=p[i],p[(i+1)%4]; v=(b-a)/np.linalg.norm(b-a); n=np.array([-v[1],v[0]]); U.append(kurve(a-v*over*.6,(a+b)/2+n*4*(1 if i%2 else -1),b+v*over))
    return U
def gnist(x,y,r,n=4,rot=0.,hul=.25): return [lin((x+math.cos(rot+i*2*math.pi/n)*r*hul,y+math.sin(rot+i*2*math.pi/n)*r*hul),(x+math.cos(rot+i*2*math.pi/n)*r*(1 if i%2==0 or n>4 else .7),y+math.sin(rot+i*2*math.pi/n)*r*(1 if i%2==0 or n>4 else .7))) for i in range(n)]
def stjerne(x,y,r): return kurve(*[(x+math.cos(-math.pi/2+i*math.pi/4)*r*(1 if i%2==0 else .22),y+math.sin(-math.pi/2+i*math.pi/4)*r*(1 if i%2==0 else .22)) for i in range(8)],luk=True,n=3)
def hjerte(x,y,s): return kurve((x,y+.55*s),(x-.55*s,y-.02*s),(x-.42*s,y-.45*s),(x-.08*s,y-.38*s),(x,y-.16*s),(x+.10*s,y-.42*s),(x+.46*s,y-.44*s),(x+.55*s,y),(x,y+.58*s))
def pil(*p,h=46):
    a=kurve(*p); d=a[-1]-a[-6 if len(a)>6 else 0]; v=math.atan2(d[1],d[0]); e=a[-1]; return [a,lin(e-h*np.array([math.cos(v-.55),math.sin(v-.55)]),e,e-h*np.array([math.cos(v+.55),math.sin(v+.55)]))]
def krone(x,y,b,h): return [lin((x-b/2,y),(x-b*.56,y-h*.72),(x-b*.26,y-h*.36),(x,y-h),(x+b*.27,y-h*.36),(x+b*.57,y-h*.74),(x+b/2,y),(x-b/2,y)),lin((x-b*.49,y+h*.14),(x+b*.5,y+h*.13))]
def vinge(x,y,s,sp=1,rot=0.,n=6):
    """vinge af lange fjer, der sidder på en buet knogle. (x, y) er roden, s spændet, sp = -1 vender den"""
    P0,P1,P2=np.array([0,0]),np.array([.16,-.62]),np.array([.80,-.74]); B=lambda u: (1-u)**2*P0+2*u*(1-u)*P1+u*u*P2; F=[]
    for i in range(n):
        u=1-i/(n-.35)*.93; a=B(u); v=math.radians(-32+i*21); l=(.62,.60,.54,.45,.36,.28,.2)[i]; d=np.array([math.cos(v),math.sin(v)]); m=np.array([-d[1],d[0]])*.062; F.append(kurve(*[q*1000 for q in (a-m*.7,a+d*l*.55-m*1.25,a+d*l,a+d*l*.55+m*1.1,a+m*.9+d*.05)]))
    P=[taet(np.array([B(u) for u in np.linspace(0,1,20)])*1000)]+F; c,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot)); ud=[]
    for p in P: u,w=p[:,0]*s*sp/1000,p[:,1]*s/1000; ud.append(np.stack([x+c*u-s_*w,y+s_*u+c*w],1).astype(f32))
    return ud
def fart(x,y,l,n=5,h=200,rot=0.,seed=2):
    r=np.random.default_rng(seed); c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot)); U=[]
    for i in range(n): dy=h*((i+.5)/n-.5)+r.uniform(-8,8); a=r.uniform(0,.35)*l; b=l*r.uniform(.7,1.); U.append(taet([(x+c*u-s*dy,y+s*u+c*dy) for u in (a,b)]))
    return U
def traad(a,b,bue=.25,loekke=0,r=90):
    """den lange tråd mellem to ting: en bue med løkker"""
    a,b=np.array(a,f32),np.array(b,f32); d=b-a; n=np.array([-d[1],d[0]]); t=np.linspace(0,1,120)[:,None]; p=a+d*t+n*bue*np.sin(math.pi*t)
    for k in range(loekke):
        c=(k+1)/(loekke+1); w=np.clip((t-c)/.10+.5,0,1); p=p+r*np.concatenate([np.sin(w*2*math.pi),(1-np.cos(w*2*math.pi))*-1],1)
    return taet(p)
def flyt(S,dx=0,dy=0,k=1.,rot=0.,om=(0,0),sp=1):
    c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot)); o=np.array(om,f32); R=np.array([[c,s],[-s,c]],f32); return [((p-o)*(sp*k,k)@R+o+(dx,dy)).astype(f32) for p in S]
def kasse_om(S): a=np.concatenate(S); return a.min(0),a.max(0)
def saet(S,x,y,b,rot=0.,sp=1):
    """stregtegning fra et foto sat med midten i (x, y) og bredden b"""
    a,c=kasse_om(S); m=(a+c)/2; k=b/(c[0]-a[0]); return flyt([p-m for p in S],x,y,k,rot,(0,0),sp)
def quad(S,h,p):
    """stregerne lagt på en firkant i rum: h = (b, h) for stregernes egen flade, p = fire hjørner (vend med uret fra øverst til venstre)"""
    M=cv2.getPerspectiveTransform(f32([(0,0),(h[0],0),h,(0,h[1])]),f32(p)); return [cv2.perspectiveTransform(s[None].astype(f32),M)[0] for s in S]
def hent(fil): z=np.load(fil); return [s.astype(f32) for s in np.split(z['p'],np.cumsum(z['n'])[:-1])]
# ---------------------------------------------------------------- håndskrift: en skrifttype -> skelet -> pennestrøg
@functools.lru_cache(400)
def _tegnstroeg(ch,font):
    import sys; from skimage.morphology import skeletonize; import traek as T
    f=skia.Font(skia.Typeface.MakeFromFile(f'{TTF}/{font}.ttf'),200); S=skia.Surface(420,420); c=S.getCanvas(); c.clear(0); c.drawString(ch,80,280,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)); a=S.toarray()[...,3]>110; P=T.saml(T.spor(skeletonize(a).astype(np.uint8),5),12); P=[T.glat(p,3) for p in P if len(p)>8 or len(P)==1]; P.sort(key=lambda p:p[:,0].min()); return [(p-(80,280))/200 for p in P],f.measureText(ch)/200
def skriv(s,x,y,st,font='permanent-marker-400',midt=False,rot=0.,skraa=0.,sp=.02):
    U=[]; q=0.
    for ch in s:
        if ch==' ': q+=.32; continue
        P,b=_tegnstroeg(ch,font); U+=[np.stack([p[:,0]+q-skraa*p[:,1],p[:,1]],1)*st for p in P]; q+=b+sp
    dx=-q*st/2 if midt else 0; return flyt([taet(p+(x+dx,y),5) for p in U],rot=rot,om=(x,y))
@functools.lru_cache(1)
def tusind():
    """1000-kr.-sedlen tegnet med få streger (1082 x 460): tallet, Storebæltsbroen, solvognen og striben"""
    U=boks((0,0),(1082,0),(1082,460),(0,460),over=10)+skriv('1000',34,170,175)+[lin((985,8),(985,452)),lin((1010,8),(1010,452)),ring(140,350,58,58,0,1.1)]
    for x,t,b in ((640,70,16),(870,130,12)): U+=[lin((x-b,390),(x-b*.7,t),(x+b*.7,t),(x+b,390)),lin((x-b,200),(x+b,200))]
    return U+[kurve((470,300),(570,190),(640,72),(740,210),(800,215),(870,132),(960,250)),lin((430,392),(970,386)),lin((430,412),(970,402))]+[lin((x,y),(x,388)) for x,y in ((560,215),(600,150),(690,150),(740,212),(800,216),(920,200))]
# ---------------------------------------------------------------- tegning og farve
_r=np.random.default_rng(3); _N=cv2.GaussianBlur(_r.standard_normal((1,8192,2)).astype(f32),(0,0),3.2)[0]; _N/=_N.std()
def _rund(s,seed): q=np.random.default_rng(seed).standard_normal((1024,1024)).astype(f32); g=cv2.GaussianBlur(np.pad(q,48,mode='wrap'),(0,0),s)[48:-48,48:-48]; return g/g.std()
@functools.lru_cache(1)
def _tand():
    a,b=_rund(1.15,1),_rund(11,2); c=_rund(26,5); T=np.clip(.36+.13*a+.10*b+.09*c,.05,.99); T=np.tile(T,(3,3)); return T,np.tile(np.clip(1+.05*a+.05*b,.75,1.15),(3,3))
class Tegning:
    def __init__(s,S,t0,t1=None,b=10.,ud=None,to=0.,kurve=blod,a=1.,skygge=.45,farve=GUL,fast=0,liv=1.):
        S=[taet(p,6.) for p in S if len(p)>1]; s.S=S; s.L=[np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))] for p in S]; s.o=np.r_[0,np.cumsum([l[-1] for l in s.L])]; s.t0,s.t1=t0,t0 if t1 is None else t1; s.b,s.ud,s.to,s.k,s.a,s.sk,s.f,s.fast,s.liv=b,ud,to,kurve,a,skygge,farve,fast,liv
    def synlig(s,t):
        b=s.o[-1]*(s.k(d_(t,s.t0,s.t1)) if s.t1>s.t0 else float(t>=s.t0)); a=s.o[-1]*blod(d_(t,*s.ud)) if s.ud else 0.; return a,b
    def slut(s,t):
        """hvor pennen er lige nu"""
        a,b=s.synlig(t); i=min(len(s.S)-1,max(0,np.searchsorted(s.o,b)-1)); return np.array([np.interp(b-s.o[i],s.L[i],s.S[i][:,k]) for k in (0,1)])
    def mal(s,A,t,M,q):
        a,b=s.synlig(t)
        if b-a<1: return
        z=math.sqrt(abs(M[0,0]*M[1,1]-M[0,1]*M[1,0])); 
        for i,(p,l) in enumerate(zip(s.S,s.L)):
            u,v=a-s.o[i],b-s.o[i]
            if v<=0 or u>=l[-1]: continue
            if u>0 or v<l[-1]:
                n0,n1=np.searchsorted(l,max(u,0)),np.searchsorted(l,min(v,l[-1])); e=lambda x: np.array([[np.interp(x,l,p[:,0]),np.interp(x,l,p[:,1])]]); P=np.vstack([e(max(u,0)),p[n0:n1],e(min(v,l[-1]))]); m=np.r_[max(u,0),l[n0:n1],min(v,l[-1])]
            else: P,m=p,l
            for k in range(2 if s.to else 1):
                j=((m/9+i*97+q*131+k*911)%8000).astype(int); Q=P+_N[j]*1.25*s.liv+_N[(i*37+q*53+k*77)%8000]*.8*s.liv+(k*s.to*np.array([.7,-.5]) if k else 0); Q=Q@M[:,:2].T+M[:,2]; cv2.polylines(A,[np.round(Q*16).astype(np.int32)],False,255,max(1,int(round(s.b*z**.8*(1 if k==0 else .55)))),cv2.LINE_AA,4)
def tegn(I,T,t,M,fps=12):
    q=int(t*fps+1e-6); gr={}
    for x in T: gr.setdefault((x.f,x.a,x.sk),[]).append(x)
    for (f,al,sk),X in gr.items():
        A=np.zeros((H,W),np.uint8)
        for x in X: x.mal(A,t,M if not x.fast else np.eye(2,3,dtype=f32),q)
        if not A.any(): continue
        y,x=np.where(A.any(1))[0],np.where(A.any(0))[0]; y0,y1,x0,x1=max(0,y[0]-14),min(H,y[-1]+20),max(0,x[0]-14),min(W,x[-1]+20); m=cv2.GaussianBlur(A[y0:y1,x0:x1],(0,0),max(.9,min(2.4,.2*max(e.b for e in X)))).astype(f32)/255; N,F=_tand(); r=(q*379)%1000; c=(q*613)%1000; n=N[r:r+y1-y0,c:c+x1-x0]; v=F[r:r+y1-y0,c:c+x1-x0]; a=np.clip((m-n)/.20,0,1)*al*np.clip(1.62-n,.0,1); U=I[y0:y1,x0:x1]
        if sk: g=cv2.GaussianBlur(A[y0:y1,x0:x1],(0,0),7).astype(f32)/255; U*=(1-sk*np.clip(g*1.5,0,1))[...,None]
        a=a[...,None]; U[:]=U*(1-a)+(v[...,None]*f32(f))*a
    return I

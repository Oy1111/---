# motoren: film af vejen + skilte i rigtig afstand + det, der sidder paa ruden + visker + hjelm + skrift + dashcam-tekst
import os,sys,math,functools,numpy as np,cv2,skia
K_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,K_); ROD=os.environ.get('ROD',os.path.dirname(K_)); TPL=os.environ.get('LYRIK','/home/user/---/.claude/skills/lyrik-videos-dk/template')
sys.path[:0]=[TPL+'/ting',TPL+'/lys']
from plan import *
import lys as LY
cv2.setNumThreads(1); W,H=1080,1920; f32=np.float32
VX,VY,F_=540.,1090.,1050.; OEJE=1.35                                                   # forsvindingspunkt, braendvidde (px) og kameraets hoejde (m)
kl=lambda x,a=0.,b=1.: a if x<a else b if x>b else x
A_=lambda t,a,b: kl((t-a)/(b-a))
bl=lambda x:(lambda q:q*q*(3-2*q))(kl(x)); ud=lambda x:1-(1-kl(x))**3; ind=lambda x:kl(x)**3; mix=lambda a,b,k:a+(b-a)*k
def hop(x,o=.12): x=kl(x); return 1-(1-x)**3*(1-o*9*x*(1-x))
LUT=(np.arange(256)/255.)**2.2; LUT=LUT.astype(f32)
ROED=(.90,.035,.05); HVID=(1.,1.,1.)
# ------------------------------------------------------------------ filmen
@functools.lru_cache(6)
def _jpg(s,i): I=cv2.imread(f'{ROD}/film/s_{s}/{i+100:04d}.jpg'); return I
def film(s,t):
    a,b_=ramme_omr(s); i=int(kl(round(t*FPS),a,b_-1)); I=_jpg(s,i)
    while I is None and i>a: i-=1; I=_jpg(s,i)
    return LUT[I[...,::-1]]                                                             # lineaert lys, RGB
# ------------------------------------------------------------------ tegninger som (lineaer farve, alfa)
def tegn(w,h,fn,s=1.):
    S=skia.Surface(int(w*s),int(h*s)); c=S.getCanvas(); c.clear(0); c.scale(s,s); fn(c); a=S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255; al=a[...,3:]; return np.power(np.clip(a[...,:3],0,1),2.2),al[...,0]
def pyr(q):
    U=[q]; 
    while min(U[-1][1].shape)>24 and len(U)<7:
        c,a=U[-1]; h,w=a.shape; n=(max(2,w//2),max(2,h//2)); p=cv2.resize(c*a[...,None],n,interpolation=cv2.INTER_AREA); a2=cv2.resize(a,n,interpolation=cv2.INTER_AREA); U.append((p/np.maximum(a2,1e-4)[...,None],a2))
    return U
def saet(L,P,hj,lys=1.,a=1.,add=False,glans=None):
    """laeg en tegning (pyramide) paa L med hjoernerne hj (4x2: ov, oh, nh, nv)"""
    hj=np.asarray(hj,f32); b=max(np.linalg.norm(hj[1]-hj[0]),np.linalg.norm(hj[2]-hj[3]),1.); 
    n=0
    while n<len(P)-1 and P[n][1].shape[1]/b>1.9: n+=1
    c,al=P[n]; h,w=al.shape; x0,y0=np.floor(hj.min(0)).astype(int)-2; x1,y1=np.ceil(hj.max(0)).astype(int)+2; x0,y0,x1,y1=max(0,x0),max(0,y0),min(L.shape[1],x1),min(L.shape[0],y1)
    if x1-x0<2 or y1-y0<2: return L
    M=cv2.getPerspectiveTransform(f32([[0,0],[w,0],[w,h],[0,h]]),hj-f32([x0,y0])); Q=cv2.warpPerspective(np.dstack([c*al[...,None],al]),M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); q=Q[...,3:]*a; U=L[y0:y1,x0:x1]
    ly=lys[y0:y1,x0:x1,None] if isinstance(lys,np.ndarray) and lys.ndim==2 else f32(lys)
    L[y0:y1,x0:x1]=(U+Q[...,:3]*a*ly) if add else U*(1-q)+Q[...,:3]*a*ly; return L
# ------------------------------------------------------------------ kameraet: meter -> px
class Kam:
    def __init__(s,x=0.,y=OEJE,f=F_,vx=VX,vy=VY): s.x,s.y,s.f,s.vx,s.vy=x,y,f,vx,vy
    def p(s,X,Y,Z): Z=max(Z,.35); return (s.vx+s.f*(X-s.x)/Z, s.vy-s.f*(Y-s.y)/Z)
K0=Kam()
def plade(L,P,X,Y,Z,b,h,K=K0,yaw=0.,lys=1.,a=1.,rul=0.,dz=0.):
    """et skilt i verden: midten i (X, Y, Z) meter, b x h meter, yaw i grader. dz = hvor langt det flytter sig i et billede (bevaegelsessloering)"""
    def hj(Z):
        ca,sa=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); cr,sr=math.cos(math.radians(rul)),math.sin(math.radians(rul)); o=[]
        for u,v in ((-.5,.5),(.5,.5),(.5,-.5),(-.5,-.5)): x,y=u*b,v*h; x,y=x*cr-y*sr,x*sr+y*cr; o.append(K.p(X+x*ca,Y+y,Z+x*sa))
        return o
    if Z<.8: return L
    px=abs(hj(Z)[0][0]-hj(Z+dz)[0][0]) if dz else 0
    n=int(kl(px/7,1,7))
    if n<=1: return saet(L,P,hj(Z),lys,a)
    hs=[hj(max(.8,Z+dz*(j/(n-1)-.5)*.7)) for j in range(n)]; al=np.concatenate(hs); x0,y0=np.floor(al.min(0)).astype(int)-3; x1,y1=np.ceil(al.max(0)).astype(int)+3; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1-x0<2 or y1-y0<2: return L
    U=L[y0:y1,x0:x1].copy(); S=np.zeros_like(U)
    for q in hs: S+=saet(U.copy(),P,np.asarray(q)-(x0,y0),lys,a)
    L[y0:y1,x0:x1]=S/n; return L
def stang(L,X,Y0,Y1,Z,tyk=.12,K=K0,lys=.25,X1=None,Y=None):
    """en stolpe (eller en vandret bjaelke, naar X1 er givet)"""
    if Z<.8: return L
    if X1 is None: a,b_=K.p(X,Y1,Z),K.p(X,Y0,Z); r=tyk*K.f/Z/2; x0,x1,y0,y1=a[0]-r,a[0]+r,a[1],b_[1]
    else: a,b_=K.p(X,Y,Z),K.p(X1,Y,Z); r=tyk*K.f/Z/2; x0,x1,y0,y1=a[0],b_[0],a[1]-r,a[1]+r
    xa,xb,ya,yb=int(max(0,math.floor(x0))),int(min(W,math.ceil(x1))),int(max(0,math.floor(y0))),int(min(H,math.ceil(y1)))
    if xb<=xa or yb<=ya: return L
    if X1 is None: u=np.clip((np.arange(xa,xb)+.5-x0)/(x1-x0),0,1); c=(.25+.75*np.sqrt(np.clip(1-(2*u-1)**2,0,1)))[None,:,None]
    else: u=np.clip((np.arange(ya,yb)+.5-y0)/(y1-y0),0,1); c=(.35+.65*np.sqrt(np.clip(1-(2*u-1)**2,0,1)))[:,None,None]
    L[ya:yb,xa:xb]=c.astype(f32)*f32(lys); return L
@functools.lru_cache(8)
def _glimt(r,n=4,skarp=1.):
    r=int(r); y,x=np.mgrid[-r:r+1,-r:r+1].astype(f32)/r; d=np.hypot(x,y); g=np.exp(-d*d*90)+.16*np.exp(-d*9)+.03*np.exp(-d*3.2)
    if n: th=np.arctan2(y,x); g+=.16*np.exp(-d*5.)*np.maximum(0,np.cos(n/2*(th-.32)))**(140*skarp)*(d>.01)
    return (g*np.clip((1-d)/.25,0,1))[...,None].astype(f32)
def glimt(L,x,y,r,farve=(1,1,1),st=1.,n=4):
    """et lys med skaer og straaler"""
    G=_glimt(max(4,int(r/16)*16),n); R=G.shape[0]//2; x,y=int(round(x)),int(round(y)); x0,y0,x1,y1=max(0,x-R),max(0,y-R),min(W,x+R+1),min(H,y+R+1)
    if x1>x0 and y1>y0: L[y0:y1,x0:x1]+=G[y0-y+R:y1-y+R,x0-x+R:x1-x+R]*f32(farve)*st
    return L
# ------------------------------------------------------------------ rystelser, zoom og vip
def stoed(t,S): return sum(k*math.exp(-9*(t-s))*math.sin(38*(t-s)+i) for i,(s,k) in enumerate(S) if t>=s)
def kam2(I,z=1.,dx=0.,dy=0.,rot=0.,cy=VY):
    if abs(z-1)<1e-4 and abs(dx)<.01 and abs(dy)<.01 and abs(rot)<1e-3: return I
    M=cv2.getRotationMatrix2D((VX,cy),rot,z); M[:,2]+=(dx,dy); return cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
# ------------------------------------------------------------------ viskeren
PIV=(1290.,2230.); _y,_x=np.mgrid[0:H,0:W].astype(f32); TH=np.degrees(np.arctan2(PIV[1]-_y,PIV[0]-_x)).astype(f32); RR=np.hypot(PIV[1]-_y,PIV[0]-_x).astype(f32)      # vinkel: 0 = vandret mod venstre, 90 = lodret op
TMAX,TMIN=100.,8.
def visker_maske(th,op):
    """1, hvor viskeren har vaeret. op = viskeren koerer opad (vinklen vokser)"""
    d=(TH-th)*(np.pi/180)*RR; return np.clip(.5-(d if op else -d)/3.,0,1)
def visker(L,th,v,lys=.05):
    """tegner bladet ved vinklen th. v = grader pr. billede (sloering)"""
    n=int(kl(abs(v)*1.2,1,9)); A=np.zeros((H,W),f32); G=np.zeros((H,W),f32)
    for j in range(n):
        d=(TH-(th+v*(j/max(1,n-1)-.5)*.6))*(np.pi/180)*RR; lang=np.clip((RR-420)/8,0,1)*np.clip((2380-RR)/8,0,1)
        blad=np.clip((13+9*np.clip(1-abs(RR-1400)/1000,0,1)-np.abs(d))/2,0,1)*lang; arm=np.clip((17-np.abs(d-(46-.02*RR)))/2,0,1)*np.clip((1500-RR)/8,0,1); q=np.maximum(blad,arm); A+=q/n; G+=(np.exp(-((d+6)/3.)**2)*blad+.7*np.exp(-((d-(46-.02*RR)+7)/3.)**2)*arm)/n
    return L*(1-.97*A[...,None])+(A*.004+G*lys)[...,None]
def tor(t,t0,hv=.34,op=True):
    """viskerens vinkel under et slag: (vinkel, fart pr. billede)"""
    f=lambda t:(lambda k:TMIN+(TMAX-TMIN)*(k if op else 1-k))(bl((t-t0)/hv)); return f(t),(f(t+1/60)-f(t-1/60))
# ------------------------------------------------------------------ regn paa ruden
class Draaber:
    def __init__(s,n=420,seed=1,st=(3,15)):
        r=np.random.default_rng(seed); s.nx=np.zeros((H,W),f32); s.ny=np.zeros((H,W),f32); s.a=np.zeros((H,W),f32); s.hl=np.zeros((H,W),f32)
        for i in range(n):
            R=st[0]+(st[1]-st[0])*r.random()**2.6; x,y=r.uniform(0,W),r.uniform(0,H); q=int(R*1.6)+3; x0,y0=int(x)-q,int(y)-q; x1,y1=x0+2*q,y0+2*q
            if x0<0 or y0<0 or x1>=W or y1>=H: continue
            Y,X=np.mgrid[y0:y1,x0:x1].astype(f32); X=(X-x)/R; Y=(Y-y)/(R*r.uniform(1.,1.35)); d=np.hypot(X,Y)+.10*np.sin(3*np.arctan2(Y,X)+r.uniform(0,6)); a=np.clip((1-d)*R/1.6,0,1); U=slice(y0,y1),slice(x0,x1); s.a[U]=np.maximum(s.a[U],a); s.nx[U]=np.where(a>0,X*R*3.4,s.nx[U]); s.ny[U]=np.where(a>0,Y*R*3.4,s.ny[U]); s.hl[U]=np.maximum(s.hl[U],a*np.exp(-((X+.35)**2+(Y+.45)**2)*16))
    def paa(s,L,m=None,st=1.):
        a=s.a if m is None else s.a*m; R=cv2.remap(L,_x-s.nx*1.,_y-s.ny*1.,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); R=R*1.15+.006; return L+(R-L)*(a*st)[...,None]+(s.hl*(1 if m is None else m)*.10*st)[...,None]
@functools.lru_cache(4)
def draaber(n,seed): return Draaber(n,seed)
# ------------------------------------------------------------------ hjelmen og stjernen
@functools.lru_cache(1)
def _hjelm():
    x=np.arange(W); top=1664+92*((x-540)/540.)**2+14*np.abs((x-540)/540.)**6; a=np.clip((_y-top[None])/2.2,0,1); d=np.clip((_y-top[None])/260.,0,1); return a.astype(f32),d.astype(f32),top
def hjelm(L,t,lys=1.,dis=0.):
    """motorhjelmen spejler himlen og lygterne over vejen"""
    a,d,top=_hjelm(); y0=1600; q=cv2.resize(L,(270,480),interpolation=cv2.INTER_AREA); my=f32(2*1640-_y[y0:]*1.0-(_y[y0:]-1640)*3.6)/4; mx=(540+(_x[y0:]-540)*(.9+.25*d[y0:]))/4; R=cv2.remap(cv2.GaussianBlur(q,(0,0),1.1),mx,np.clip(my,2,477),cv2.INTER_LINEAR); fr=(.42*np.exp(-d[y0:]*2.6)+.03)[...,None]; kant=(np.exp(-((_y[y0:]-top[None]-3)/3.5)**2)*.22)[...,None]; lk=cv2.GaussianBlur(q,(0,0),14)[400:401].mean(1,keepdims=True)
    F=R*fr+.0016+kant*(R*1.6+lk*.5); L[y0:]=L[y0:]*(1-a[y0:,:,None])+F*a[y0:,:,None]; return L
@functools.lru_cache(1)
def _stjerner():
    U=[]
    for i in range(12):
        f=f'{K_}/stjerne/stjerne_{i:02d}.png'
        if not os.path.exists(f): break
        I=cv2.imread(f,cv2.IMREAD_UNCHANGED).astype(f32); m=65535. if I.max()>300 else 255.; I/=m; a=I[...,3]; c=LUT[(np.clip(I[...,:3],0,1)*255).astype(np.uint8)][...,::-1]; g=c.mean(2,keepdims=True); U.append((np.repeat(g,3,2),a))
    return U
def stjerne(L,t,ry=0.,lys=None):
    U=_stjerner()
    if not U: return L
    k=(t*2.2)%len(U); i=int(k); f=k-i; c=U[i][0]*(1-f)+U[(i+1)%len(U)][0]*f; a=U[i][1]; h,w=a.shape; x=int(540-w/2+ry); y=1742-h; om=L[900:1500].mean() if lys is None else lys; s=.25+3.2*min(.35,om**.6); rod=L[1000:1500].mean((0,1)); rod=rod/max(1e-4,rod.max()); q=a[...,None]; U_=L[y:y+h,x:x+w]; L[y:y+h,x:x+w]=U_*(1-q)+c*s*(.45+.55*rod)*q; return L
# ------------------------------------------------------------------ til billede
def frem(L,t,eks=1.,korn=.05,vig=.62,gloed=.11): return LY.fremkald(L,t,eks=eks,gloed=gloed,graense=.62,korn=korn,vig=vig,sort=.010)
# ------------------------------------------------------------------ skriften
TF=lambda n:LY._tf(n)
@functools.lru_cache(600)
def ordbil(o,st,font='anton'):
    f=skia.Font(TF(font),st); f.setSubpixel(True); b=f.measureText(o); p=int(st*.25)+6; w,h=int(b+2*p),int(st*1.35+2*p); S=skia.Surface(w,h); c=S.getCanvas(); c.clear(0); bund=p+st*1.08; c.drawString(o,p,bund,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)); return S.toarray()[...,3].astype(f32)/255,b,p,bund
KAP=.885
def bredde(o,st,font='anton'): return skia.Font(TF(font),st).measureText(o)
def ordet(I,o,cx,cy,st,a=1.,farve=(.96,.96,.95),z=1.,rot=0.,slor=0.,skygge=.75,sx=1.,skew=0.,font='anton',gl=None,mask=None):
    """et ord med midten af versalerne i (cx, cy)"""
    if a<=.004 or z<=.01: return I
    A,b,p,bund=ordbil(o,float(round(st,1)),font); h,w=A.shape; c_,s_=math.cos(math.radians(rot))*z,math.sin(math.radians(rot))*z; mx,my=w/2,bund-st*KAP/2; M=f32([[c_*sx,-s_+skew*z,0],[s_*sx,c_,0]]); M[:,2]=(cx-M[0,0]*mx-M[0,1]*my,cy-M[1,0]*mx-M[1,1]*my); q=np.array([[0,0],[w,0],[w,h],[0,h]])@M[:,:2].T+M[:,2]; m=int(st*.30*max(1,z))+int(3*slor)+16; x0,y0=np.floor(q.min(0)).astype(int)-m; x1,y1=np.ceil(q.max(0)).astype(int)+m; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1-x0<2 or y1-y0<2: return I
    M[:,2]-=(x0,y0); B=cv2.warpAffine(A,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    if slor>.3: B=cv2.GaussianBlur(B,(0,0),slor)
    if mask is not None: B=B*mask[y0:y1,x0:x1]
    U=I[y0:y1,x0:x1]
    if skygge: g=LY.bloed(B,max(4,st*.07)); U*=(1-skygge*a*np.clip(g*1.2,0,1))[...,None]
    if gl is not None: g=LY.bloed(B,st*.18)*.7+LY.bloed(B,st*.42)*.6; U+=(g*a)[...,None]*f32(gl)
    q=(B*a)[...,None]; I[y0:y1,x0:x1]=U*(1-q)+f32(farve)*q; return I
CR=(.965,.96,.945); RD=(.93,.11,.12)
class Blok:
    """linjer, der kommer ord for ord. L = [(stoerrelse, [(ord, tid, farve|None), ...], maade), ...], y = toppen, til = hvornaar det er vaek"""
    def __init__(s,y,til,*L,maks=900,luft=30,x=540,fra=None,ud_='op'):
        s.til,s.ud,s.R=til,ud_,[]; yy=y
        for st,O,*m in L:
            m=m[0] if m else 'ton'; sp=.24; b=lambda q:sum(bredde(o[0],q) for o in O)+q*sp*(len(O)-1); st=min(st,st*maks/b(st)); ring=.25*st if any(c in 'ÅÁ' for o in O for c in o[0]) else 0; yy+=ring; X=x-b(st)/2; cy=yy+KAP*st/2
            for o in O: bb=bredde(o[0],st); s.R.append((o[0],X+bb/2,cy,st,o[1],(o[2] if len(o)>2 and o[2] else CR),m)); X+=bb+st*sp
            yy+=KAP*st+luft
        s.bund=yy-luft; s.fra=fra
    def tegn(s,I,t,dy=0.,skip=()):
        if t>s.til+.14: return I
        ve=A_(t,s.til,s.til+.12)
        for o,x,y,st,t0,f,m in s.R:
            if o in skip: continue
            k=A_(t,t0-.05,t0+.06)
            if k<=0: continue
            z=1.;sl=0.;yy=y+dy
            if m=='slag': z=1+.42*(1-ud(k))**1.5; sl=7*(1-k)
            elif m=='ton': yy+=(1-ud(k))*st*.10
            elif m=='ned': yy-=(1-hop(A_(t,t0-.10,t0+.12),.2))*260; sl=5*(1-k)
            a=ud(k)*(1-ve); yy-=ve*26 if s.ud=='op' else 0
            ordet(I,o,x,yy,st,a,f,z,slor=sl+5*ve)
        return I
# ------------------------------------------------------------------ dashcam-teksten
def hud(I,t,aar,fart,tid=None,ekstra='',a=1.,puls=0.,dato=None,y=1392):
    """dato, klokkeslaet og fart, som et rigtigt dashcam braender ned i billedet. Aaret er roedt"""
    q=_hud(dato or '17-11-',str(aar),tid or ur(t),f'{int(round(fart)):03d} KM/T',ekstra,round(puls,1),int(t*2)%2); c,al=q; h,w=al.shape; x,y0=64,y-h//2; U=I[y0:y0+h,x:x+w]; xs=np.flatnonzero(al[:,40:].max(0)>.3); g=_bund(h,w,int(xs[-1])+40+22); U*=(1-.74*a*g)[...,None]; k=(al*a)[...,None]; I[y0:y0+h,x:x+w]=U*(1-k)+c*k; return I
def ur(t): s=23*3600+6*60+int(t); return f'{s//3600:02d}:{s//60%60:02d}:{s%60:02d}'
@functools.lru_cache(32)
def _bund(h,w,x1):
    """moerk strimmel bag dato og tid, saa aaret kan laeses i sneen"""
    m=np.zeros((h,w),f32); cv2.rectangle(m,(6,15),(min(w-6,x1),h-21),1.,-1); return cv2.GaussianBlur(m,(0,0),3.)
@functools.lru_cache(64)
def _hud(d,aar,u,f,e,p,blink):
    st=40; S=skia.Surface(980,92); c=S.getCanvas(); c.clear(0); F=skia.Font(TF('share-tech-mono-400'),st); P=lambda q,a=1.:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*q,a)); x=6; y=58
    if blink: c.drawCircle(x+11,y-12,9,P((.95,.1,.1)))
    x+=34
    for s,q,k in ((d,(.93,.94,.95),1.),(aar,(1.,.20,.19),1.28+p),('  '+u,(.93,.94,.95),1.),('  '+f,(.93,.94,.95),1.),('  '+e,(1.,.16,.16) if 'FRA' in e else (.93,.94,.95),1.)):
        G=skia.Font(TF('share-tech-mono-400'),st*k); c.drawString(s,x,y+st*.12*(k-1),G,P(q)); x+=G.measureText(s)
    a=S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255; return a[...,:3],a[...,3]
def note(I,s,t,til=4.,y=1535): return LY.maerkat(I,s,t,til,y)
def faerdig(I): I=LY.vandmaerke(I); return (np.clip(I,0,1)[...,::-1]*255+.5).astype(np.uint8)

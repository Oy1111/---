"""Faelles for alle scener: bordet, papirtingene, sedlerne, bordet paa havet (vid), skumskrift og smaa bevaegelser."""
from hav import *
import sys
sys.path.insert(0,SKI)                                                     # skillets template/ting (logoer, sedler, haender)
import maerker as MK, seddel as SE, udklip as UD
mem=functools.lru_cache
B0=(-40,-50,1120,1970)                                                          # bordets kant i bordets egne maal
def skialin(im):
    a=im.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType).astype(f32)/255; return a
# ---------- bordet
def bordF(ox=0,oy=0,navn='dark_wooden_planks',ton=(.70,.47,.33),lys=.95,kontrast=1.45,kant=False,maal=1500,ru=(.20,.62),nk=1.15,vaad=0.):
    F=trae(Flade(-70,-80,1150,2000),navn,maal,ox,oy,ton,lys,0,nk,ru,kontrast)
    if kant:
        X,Y=F.felt(); d=-sdkasse(X,Y,(B0[0]+B0[2])/2,(B0[1]+B0[3])/2,(B0[2]-B0[0])/2,(B0[3]-B0[1])/2,70); F.maske=np.clip(d*F.k+.5,0,1).astype(f32); k=1-sm(44,50,d); F.alb*=(1-.52*k)[...,None]; r=np.exp(-((d-47)/4.5)**2); F.alb*=(1-.75*r)[...,None]; g=np.exp(-(d/13)**2); gy,gx=np.gradient(d); l=np.hypot(gx,gy)+1e-6; F.n[...,0]-=gx/l*g*.72; F.n[...,1]-=gy/l*g*.72
    if vaad: F.ru*=1-.8*vaad; F.alb*=1-.45*vaad
    return F
def ridse(F,tegn,dyb=5.,bred=1.):
    """skaerer en tegning i traeet: tegn(c) i bordets maal, hvidt = skaaret"""
    a=lav(F.x1-F.x0,F.y1-F.y0,lambda c:(c.translate(-F.x0,-F.y0),tegn(c)),F.k)[...,3]; a=cv2.resize(a,(F.w,F.h)); d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)/F.k; h=cv2.GaussianBlur(-dyb*np.clip(d/dyb,0,1).astype(f32),(0,0),max(.6,F.k)); gy,gx=np.gradient(h*F.k); F.alb*=1-.62*a[...,None]; F.n[...,0]-=gx; F.n[...,1]-=gy; l=np.maximum(1,np.hypot(F.n[...,0],F.n[...,1])*1.05); F.n/=l[...,None]
def plet(F,x,y,r,st=.3,seed=0):
    """glasring i traeet"""
    X,Y=F.felt(); R=np.hypot(X-x,Y-y); q=stoej(512,30+seed,5,4)[(Y*.5).astype(int)%512,(X*.5).astype(int)%512]; F.alb*=(1-st*np.exp(-((R-r)/5)**2)*sm(.25,.6,q))[...,None]
# ---------- ting af papir
def _glid(h,w,s,seed,a): r=np.random.default_rng(seed); q=cv2.GaussianBlur(r.standard_normal((h,w)).astype(f32),(0,0),s); return q/q.std()*a
@mem(8)
def mand(px=900):
    a=cv2.cvtColor(cv2.imread(os.path.join(ROD,'hp','mand.png'),-1),cv2.COLOR_BGRA2RGBA).astype(f32)/255; h=int(px*a.shape[0]/a.shape[1]); a=cv2.resize(a,(px,h),interpolation=cv2.INTER_AREA); X,Y=np.meshgrid(np.linspace(-1,1,px),np.linspace(-1,1,h)); return papir(a,40,(.55*X**2+.35*Y**2+_glid(h,px,60,2,.05)).astype(f32),.06)
@mem(24)
def seddel(v=1000,boej=0,px=620):
    """dansk seddel som buet papir (brugerens egne billeder). boej 0-5 = forskellig form"""
    im=skialin(SE.billede(v)); h=int(px*im.shape[0]/im.shape[1]); a=cv2.resize(im,(px,h),interpolation=cv2.INTER_AREA); X,Y=np.meshgrid(np.linspace(-1,1,px),np.linspace(-1,1,h)); f=[lambda:.9*X*X,lambda:.75*np.sin(X*3.1+.6)*.8+.8,lambda:1.3*np.clip(X-.2,0,1)**1.6+.2*Y*Y,lambda:.7*np.sin(X*4.3-1+.5*Y)+.7,lambda:.8*(1-X*X),lambda:1.1*np.clip(-X-.1,0,1)**1.5+.35*np.sin(X*6)*.3+.2][boej%6](); c=1-.06*np.abs(f/ (f.max()+1e-6)); return papir(a,40,(f+_glid(h,px,26,v+boej,.035)).astype(f32),.02,skygge=1.)
@mem(16)
def moent(v,px=150): 
    S=skia.Surface(px,px); c=S.getCanvas(); c.clear(0); UD.moent(c,v,px/2,px/2,px*.94); a=skialin(S.makeImageSnapshot()); X,Y=np.meshgrid(np.linspace(-1,1,px),np.linspace(-1,1,px)); return papir(a,40,(.10*(X*.0)).astype(f32),.22)
@mem(8)
def haand(navn='ryg',px=420):
    a=cv2.cvtColor(cv2.imread(os.path.join(SKI,'billeder','haand-%s.png'%navn),-1),cv2.COLOR_BGRA2RGBA).astype(f32)/255; h=int(px*a.shape[0]/a.shape[1]); a=cv2.resize(a,(px,h),interpolation=cv2.INTER_AREA); T=papir(a,40,None,.05); d=cv2.distanceTransform((a[...,3]>.5).astype(np.uint8),cv2.DIST_L2,5)/40; T.Z=2.4*np.sqrt(np.clip(1-(1-np.clip(d/1.6,0,1))**2,0,1)); return Ting(T.K,T.A,T.Z.astype(f32),40,1.,alb=T.alb)
def tegnting(w,h,f,sk=1.,ppc=40.,boej=None,tyk=.06):
    a=lav(w,h,f,sk); return papir(a,ppc*sk,boej,tyk)
@mem(8)
def brik(logo='tuborg',d=300,farve=None,bund=(.96,.94,.87),kant=(0,.36,.24)):
    """oelbrik af pap"""
    def f(c): c.drawCircle(d/2,d/2,d/2-2,pn(bund)); c.drawCircle(d/2,d/2,d/2-15,pn(kant,1,5)); MK.logo(c,logo,d/2,d/2,d*.66,farve=farve,skygge=None)
    return tegnting(d,d,f,SK if SK>.7 else .7,40,None,.14)
# ---------- bevaegelse
def rul(t,a=1.): return a*math.sin(2*pi*t/(8*SLAG))                              # skibet krænger i takt: en tur paa otte slag, sammen med lampen
def rulx(t,a=16.): return a*math.sin(2*pi*t/(8*SLAG)-.5),a*.35*math.sin(4*pi*t/(8*SLAG)+.4)
def slagbump(t,a=.014): x=(t/SLAG)%1; return a*math.exp(-x*5.5)
def kam(t,z=1.,x=W/2,y=H/2,r=0.,ryst=0.,bump=.012,rul_=.55): q=t*FPS; return Kam(x+ryst*math.sin(q*2.9),y+ryst*math.cos(q*3.7),z*(1+slagbump(t,bump)),r+rul(t,rul_)+ryst*.02*math.sin(q*2.3))
def glid(t,t0,d,a,b,ease=ud5):
    """fra a til b (x,y,rot) mellem t0 og t0+d"""
    k=ease((t-t0)/d); return tuple(ln(p,q,k) for p,q in zip(a,b))
def fart(f,t,h=.5/FPS,lukker=.55):
    a,b=f(t-h),f(t+h); return ((b[0]-a[0])*lukker*2,(b[1]-a[1])*lukker*2)
def lamp(t,**k):
    d=dict(x=W/2,y=760,ax=260.,ay=70.,per=8); d.update(k); return sving(t,**d)
class Sc(Billede):
    def ind(s,T,f,t=None,sk=1.,**k):
        """f(t) -> (x,y,rot) eller (x,y,rot,sk,z). Bevaegelsesslør regnes ud af farten"""
        t=s.t if t is None else t; q=f(t); z0=k.pop('z',0.); b=fart(f,t); b=(b[0]*s.kam.z,b[1]*s.kam.z); x,y,r=q[:3]; sk2=q[3] if len(q)>3 else 1.; z=q[4] if len(q)>4 else z0; s.saet(T,x,y,sk*sk2,r,z,blur=b if math.hypot(*b)>7 else None,**k)
    def nat(s): return s.lys()
# ---------- bordet paa havet
def homo(cx,cy,ax,ay,dz=0.,D=2700.):
    """drejer bordet i rummet: ax om den vandrette akse, ay om den lodrette (grader)"""
    a,b=math.radians(ax),math.radians(ay); Rx=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Ry=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]); R=Ry@Rx; h=np.array([[R[0,0],R[0,1],R[0,2]*dz],[R[1,0],R[1,1],R[1,2]*dz],[-R[2,0]/D,-R[2,1]/D,1-R[2,2]*dz/D]]); T=np.array([[1,0,cx],[0,1,cy],[0,0,1.]]); return T@h@np.linalg.inv(T)
def _w(M): s=np.diag([SK,SK,1.]); return s@M@np.linalg.inv(s)
def vid(B,ax=0.,ay=0.,hv=None,tyk=34,skum=1.,hav_ting=None,ro=None,varp=None,off=(0,0),fart_=0.,lam=1.,sk=(26,40),hb=None):
    """bordet med alt paa, krænget og lagt paa havet"""
    S=B._skygger(); I=B._bord(S); A=B.maske; I*=A[...,None]; B.AL=A.copy()
    for q in B.ting: B._tegn(I,q)
    cx,cy=B.kam.til((B0[0]+B0[2])/2,(B0[1]+B0[3])/2); f=cv2.INTER_LINEAR; z=B.kam.z; Hm=homo(cx,cy,ax,ay); HH=_w(Hm); sz=(BW,BH); I2=cv2.warpPerspective(I,HH,sz,flags=f); A2=cv2.warpPerspective(B.AL,HH,sz,flags=f); q=4; lo=cv2.resize(A,(BW//q,BH//q),interpolation=cv2.INTER_AREA); sl=np.diag([SK/q,SK/q,1.]); K=np.zeros_like(lo)
    for i in range(1,5): K=np.maximum(K,cv2.warpPerspective(lo,sl@homo(cx,cy,ax,ay,-tyk*z*i/4)@np.linalg.inv(sl),(lo.shape[1],lo.shape[0])))
    Kf=cv2.resize(K,sz,interpolation=cv2.INTER_LINEAR); Kf=np.clip((Kf-.5)*q*.9+.5,0,1)[...,None]                                       # bordkantens side
    g=cv2.GaussianBlur(cv2.warpAffine(K,np.array([[1,0,(sk[0]+ay*1.2)*SK/q],[0,1,(sk[1]+ax)*SK/q]],np.float64),(lo.shape[1],lo.shape[0])),(0,0),13*SK/q*z+.5); S0=cv2.resize(1-.80*g,sz)[...,None].repeat(3,2)
    X,Y=felt(B.kam); w_,h_=X.shape[1],X.shape[0]; k6=cv2.resize(K,(w_,h_),interpolation=cv2.INTER_AREA); d=cv2.distanceTransform((k6<.5).astype(np.uint8),cv2.DIST_L2,5)*RQ/z; T=B.t; n=stoej(512,5,4,6); q1=n[((Y-off[1])*.36).astype(int)%512,((X-off[0])*.36).astype(int)%512]; u=.5+.5*np.sin(2*pi*T/(4*SLAG)+(X+Y)*.004); R=skum*(1.0*np.exp(-d/(12+(56+46*u)*q1))*(.30+.95*q1))
    if fart_:
        bx=(B0[0]+B0[2])/2; hb_=(B0[2]-B0[0])/2; y1=B0[3]; dy=Y-y1+60; c=np.abs(X-bx); st=np.exp(-((c-hb_-dy*.34)/(26+.10*np.maximum(dy,0)))**2)*np.exp(-np.maximum(dy,0)/1500)*(dy>-1500*(c>hb_)); st2=np.exp(-(c/(hb_*.92+.10*np.maximum(dy,0)))**4)*np.exp(-np.maximum(dy,0)/760)*(dy>0); n2=n[((Y-off[1])*.8).astype(int)%512,((X-off[0])*1.6).astype(int)%512]; R=R+fart_*(1.0*st+st2*.95)*(.25+1.0*n2)
        bov=np.exp(-((Y-B0[1]+26+.0011*(X-bx)**2*0)/70)**2)*(c<hb_+90); R=R+fart_*bov*(.55+.7*q1)
    if ro is not None: R=np.maximum(R,ro) if ro.shape==R.shape else np.maximum(cv2.resize(R,ro.shape[::-1]),ro)
    Bh=Billede(T,B.kam,B.l); Bh.ting=hav_ting or []; hv=dict(uro=.95) if hv is None else hv; S0=S0*(Bh._skygger() if Bh.ting else 1.); out=(hb or hav)(Bh,S0.astype(f32),ro=R,varp=varp,off=off,lam=lam,**hv)
    for q in Bh.ting: Bh._tegn(out,q)
    l=B.l; side=np.array([.050,.026,.014],f32)*(np.array(l.f)*l.i*.40+np.array(l.kold)*1.3); out=out*(1-Kf)+Kf*side; out=out*(1-A2[...,None])+I2; B.H=Hm; return out
def paa_bord(B,x,y):
    """hvor et punkt paa det krængede bord er paa skaermen (i enheder)"""
    p=B.H@np.array([*B.kam.til(x,y),1.]); return p[0]/p[2],p[1]/p[2]
# ---------- skrift af skum
class Skum:
    """ord skrevet i skum paa vandet: raekker som i Skrift. Giver taethed (ro) til hav()"""
    def __init__(s,raekker,x=W/2,y=150,b=930,maxs=250,mel=.16,navn='alfa-slab-one',af=4.,q=2,vrid=None,just=0):
        s.q=q; s.w,s.h=W//q,H//q; s.o=[]; cap=-font(navn,100).getPath(font(navn,100).textToGlyphs('H')[0]).getBounds().top()/100; yy=y
        for R in raekker:
            wt=sum(bred(r[0],navn,100,af) for r in R)/100+.30*(len(R)-1); S=min(maxs,b/wt); X=x-wt*S*{-1:0,0:.5,1:1}[just]; yy+=S*cap
            for r in R:
                p,w=sti(r[0],navn,S,af*S/100); m=skia.Matrix(); m.setTranslate(X,yy); p.transform(m); Su=skia.Surface(s.w,s.h); c=Su.getCanvas(); c.clear(0); c.scale(1/q,1/q); c.drawPath(p,pn((1,1,1),1.)); a=Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(f32)/255; bb=p.getBounds(); s.o.append((r[1],a,cv2.GaussianBlur(a,(0,0),16/q),(bb.left(),bb.top(),bb.right(),bb.bottom()),r[0])); X+=w+.30*S
            yy+=S*mel
        s.bund=yy
    def ro(s,t,kam_=None,ud=99.,dur=.16,opl=1.2):
        """taethed til tiden t. ud = hvornaar skummet begynder at gaa i oploesning (ét tal, eller ét pr. ord)"""
        R=np.zeros((s.h,s.w),f32); K=np.zeros((s.h,s.w),f32)
        for j,(t0,a,g,bb,_) in enumerate(s.o):
            k=kl((t-t0+.09)/dur); v=kl((t-max(ud[j] if isinstance(ud,(list,tuple)) else ud,t0+.3))/opl)
            if k<=0 or v>=1: continue
            e=ud3(k); sp=1+.9*puls(t,t0,.12); m=a*(e if v<=0 else 1-v*.75); R=np.maximum(R,m*(1.25-.85*v)); R=np.maximum(R,g*(.20+.50*puls(t,t0,.16))*sp*e*(1-v)); K=np.maximum(K,a*e*(1-v))
        if kam_ is not None: 
            M=kam_.M.copy(); M[:,2]/=s.q; f=lambda q:cv2.warpAffine(q,M,(s.w,s.h),flags=cv2.INTER_LINEAR); R,K=f(R),f(K)
        s.K=K; return R
    def lys(s,I,B,farve=(.70,.80,.90),st=.92,maane=None,moerk=.55,fl=300.):
        """goer bogstaverne taette og lyse med boblet kant, og vandet lige omkring dem moerkere, saa de kan laeses"""
        if s.K.max()<=0: return I
        K=cv2.resize(s.K,(BW,BH),interpolation=cv2.INTER_LINEAR); G=cv2.GaussianBlur(cv2.resize(s.K,(s.w//4,s.h//4),interpolation=cv2.INTER_AREA),(0,0),17/s.q/4+.6); G=np.clip(cv2.resize(G,(BW,BH),interpolation=cv2.INTER_LINEAR)*1.7,0,1); F=skumtex(); n=F.shape[0]; ys,xs=np.where(G>.01); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; X,Y=np.meshgrid((np.arange(x0,x1)+.5)/SK,(np.arange(y0,y1)+.5)/SK); T=cv2.remap(F,np.mod(X/fl*n+s.o[0][0]*999,n).astype(f32),np.mod((Y+B.t*9)/fl*n,n).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); z=(slice(y0,y1),slice(x0,x1)); k=K[z]; k=np.clip((k-(.62-.30*T))/.16,0,1)*st; q=I[z]; q*=(1-moerk*G[z]*(1-k))[...,None]; I[z]=q*(1-k[...,None])+np.array(farve,f32)*(.80+.32*T[...,None])*k[...,None]; return I
# ---------- ild, gnister, roeg, vaesker
def flamme(I,B,x,y,s,rot,t,st=1.,seed=0):
    """flamme tegnet som lys oven paa billedet; x,y = vægens fod i bordets maal, s = laengde i enheder"""
    if s<4 or st<=0: return I
    px,py=B.kam.til(x,y); k=B.kam.z*SK*s; n=int(k*2.2)|1; u,v=np.meshgrid((np.arange(n)-n/2)/k,(np.arange(n)-n/2)/k); r=math.radians(rot+B.kam.r); a=u*math.cos(r)+v*math.sin(r); b=u*math.sin(r)-v*math.cos(r)                                    # b = opad langs flammen
    q=stoej(256,90+seed,4,4); w=q[((b*90-t*300)).astype(int)%256,(a*70+40).astype(int)%256]-.5; a=a+w*.30*np.clip(b,0,1.2)+.05*math.sin(t*23)*np.clip(b,0,1)**2; h=np.clip(b/ (1.+.08*math.sin(t*31)),0,1); bred_=.20*np.sqrt(np.clip(h*5,0,1))*(1-h)**.75*(1+.25*np.sin(h*3)); d=bred_-np.abs(a); m=np.clip(d/.045,0,1)*(b>0)*(b<1.02); ind=np.clip(d/np.maximum(bred_,.02),0,1); K=(m*(.35+.95*ind))[...,None]*(np.array([1.,.46,.10])+np.clip(ind-.25,0,1)[...,None]*np.array([.5,.75,.55]))*3.4+np.exp(-((a/.09)**2+((b-.06)/.08)**2))[...,None]*np.array([.03,.10,.55])*1.1; K+=np.exp(-(a**2+(b-.4)**2)/.16)[...,None]*np.array([1.,.40,.10])*.16
    x0,y0=int(px*SK-n/2),int(py*SK-n/2); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(BW,x0+n),min(BH,y0+n)
    if X1>X0 and Y1>Y0: z=I[Y0:Y1,X0:X1]; j=K[Y0-y0:Y1-y0,X0-x0:X1-x0].astype(f32)*st; z*=1-np.clip(m[Y0-y0:Y1-y0,X0-x0:X1-x0],0,1)[...,None].astype(f32)*.75; z+=j
    return I
def straaler(I,B,L,farve=(1.,.55,.18),st=3.):
    """gnister/dråber: L = [(x0,y0,x1,y1,bredde,styrke)] i bordets maal, lagt til som lys"""
    if not L: return I
    S=skia.Surface(BW,BH); c=S.getCanvas(); c.clear(0); c.scale(SK,SK)
    for x0,y0,x1,y1,b,a in L: p,q=B.kam.til(x0,y0),B.kam.til(x1,y1); c.drawLine(p[0],p[1],q[0],q[1],pn((1,1,1),kl(a),b*B.kam.z))
    return I+S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3:].astype(f32)/255*np.array(farve,f32)*st
def spray(t,t0,x,y,n=26,v=(300,1500),liv=.45,ret=None,spred=180,seed=0,b=(3,7),hale=.030,tyng=0.):
    """partikler ud fra et punkt ved t0 -> streger"""
    d=t-t0
    if d<0 or d>liv: return []
    r=np.random.default_rng(seed); L=[]
    for i in range(n):
        a=math.radians((ret if ret is not None else 0)+r.uniform(-spred,spred)); s=r.uniform(*v); l=liv*r.uniform(.5,1.); w=r.uniform(*b)
        if d>l: continue
        f=lambda q:(x+math.cos(a)*s*(1-math.exp(-q*4))/4,y+math.sin(a)*s*(1-math.exp(-q*4))/4+tyng*q*q); p,q=f(max(0,d-hale)),f(d); L.append((*p,*q,w*(1-d/l*.6),1-(d/l)**2))
    return L
class Roegskrift:
    """ord af roeg, der samler sig og driver"""
    def __init__(s,t_,x,y,st,navn='alfa-slab-one',af=6.,q=4,seed=0):
        s.q=q; p,w=sti(t_,navn,st,af); m=skia.Matrix(); m.setTranslate(x-w/2,y); p.transform(m); S=skia.Surface(W//q,H//q); c=S.getCanvas(); c.clear(0); c.scale(1/q,1/q); c.drawPath(p,pn((1,1,1))); s.m=S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(f32)/255; s.seed=seed; s.bb=p.getBounds()
    def felt(s,t,t0,ind=.22,ud=99.,opl=.5):
        k=kl((t-t0+.05)/ind); v=kl((t-ud)/opl)
        if k<=0 or v>=1: return None
        h,w=s.m.shape; X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); a,b=stoej(256,70+s.seed,4,3),stoej(256,71+s.seed,4,3); g=lambda n,sx,sy,ox,oy:cv2.remap(n,np.mod(X*sx+ox,256).astype(f32),np.mod(Y*sy+oy,256).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)-.5; am=5+46*(1-ud3(k))+70*v; dx,dy=g(a,.9,.9,t*18,t*50)*am,g(b,.9,.9,t*12,t*60)*am+30*v; M=cv2.remap(s.m,X+dx,Y+dy,cv2.INTER_LINEAR); M=cv2.GaussianBlur(M,(0,0),1.1+7*(1-ud3(k))+5*v); d=g(a,1.7,1.7,-t*20,t*70)+.5; return np.clip(M*(.62+.62*d)*ud3(k)*(1-v),0,1)
def slaeng(I,m,farve,B=None,K=None):
    """laegger et groft felt (0-1) som taet roeg oven paa billedet"""
    if m is None: return I
    m=cv2.resize(m.astype(f32),(BW,BH),interpolation=cv2.INTER_LINEAR)[...,None]; return I*(1-m)+np.array(farve,f32)*m
class Roegsoejle:
    """smal roeg, der stiger mod linsen og driver: punkter langs en snoet linje"""
    def __init__(s,seed=0): s.seed=seed
    def felt(s,t,x,y,L=900,ret=-90,b=(8,95),st=.55,q=6):
        w,h=W//q,H//q; M=np.zeros((h,w),f32); n=70; a=math.radians(ret)
        for i in range(n):
            u=i/n; f=u*L; p=t*1.5-u*2.6+s.seed; ox=(math.sin(p*2.1)*.6+math.sin(p*3.7+1)*.4)*150*u**1.3; X=x+math.cos(a)*f-math.sin(a)*ox; Y=y+math.sin(a)*f+math.cos(a)*ox; r=ln(b[0],b[1],u**.9)/q; cv2.circle(M,(int(X/q*8),int(Y/q*8)),int(max(1,r)*8),float(max(M[min(h-1,max(0,int(Y/q))),min(w-1,max(0,int(X/q)))],(1-u)**1.1*(.35+.65*(1-u)))),-1,cv2.LINE_AA,3)
        M=cv2.GaussianBlur(M,(0,0),1.6); X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); n1=stoej(256,81+s.seed,5,4); D=cv2.remap(n1,np.mod(X*1.5,256).astype(f32),np.mod(Y*1.1+t*80,256).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); return np.clip(M*(.35+1.1*D)*st,0,1)
class Pyt:
    """vaeske, der breder sig fra et punkt: faar kanter efter stoej. Bruges som krog paa Billede"""
    def __init__(s,F,x,y,farve=(.36,.006,.016),ru=.05,seed=0,ret=0.,lang=1.5,ujaevn=.55,seje=1.):
        X,Y=F.felt(); a=math.radians(ret); u=(X-x)*math.cos(a)+(Y-y)*math.sin(a); v=-(X-x)*math.sin(a)+(Y-y)*math.cos(a); n=stoej(512,100+seed,4,3); q=cv2.remap(n,np.mod(X*.42+90,512).astype(f32),np.mod(Y*.42,512).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); s.D=np.hypot(np.where(u>0,u/lang,u*1.5),v)*(1+ujaevn*(q-.5)*2); s.c=np.array(farve,f32); s.ru=ru; s.k=F.k; gy,gx=np.gradient(s.D); l=np.hypot(gx,gy)+1e-6; s.gx,s.gy=gx/l,gy/l
    def __call__(s,r):
        def f(alb,n,ru,emi):
            if r<=2: return
            d=r-s.D; m=np.clip(d/3+.5,0,1); a=np.where(m>0); 
            if len(a[0])==0: return
            y0,y1,x0,x1=a[0].min(),a[0].max()+1,a[1].min(),a[1].max()+1; z=(slice(y0,y1),slice(x0,x1)); m=m[z][...,None]; d=d[z]; k=np.exp(-(d/11)**2)*(d>0)*.75; ty=(.60+.40*np.clip(d/60,0,1))[...,None]; alb[z]=alb[z]*(1-m)+(s.c*(1.25-.35*ty)*.8+alb[z]*s.c*1.2*.5)*m; n[z]=n[z]*(1-m)+np.dstack([s.gx[z]*k,s.gy[z]*k])*m; ru[z]=ru[z]*(1-m[...,0])+s.ru*m[...,0]
        return f
def medalb(T,alb,A=None):
    """samme stykke papir med et nyt tryk (lineaer farve, ikke forudganget)"""
    q=Ting.__new__(Ting); q.__dict__.update(T.__dict__); A=T.A if A is None else A; q.A=A; q.alb=(alb*A[...,None]).astype(f32); q.mip=[(T.K,A,q.alb)]; return q
class Blaek:
    """ord skrevet paa papir, ord for ord fra venstre mod hoejre. ord = [(tekst, tid, x, y, st, font, farve, varighed, just, rot)]"""
    def __init__(s,w,h,sk,ordene):
        s.L=[]
        for q in ordene:
            tx,t0,x,y,st,fn,fa,du=q[:8]; just=q[8] if len(q)>8 else -1; rot=q[9] if len(q)>9 else 0.
            def f(c): c.translate(x,y); c.rotate(rot); skriv(c,tx,0,0,fn,st,pn((1,1,1)),just)
            a=lav(w,h,f,sk)[...,3]; ys,xs=np.where(a>.02)
            if len(ys)==0: continue
            b=(ys.min(),ys.max()+1,xs.min(),xs.max()+1); u=(np.arange(b[3]-b[2])/(b[3]-b[2]))[None]; s.L.append((t0,du,a[b[0]:b[1],b[2]:b[3]],b,np.array(fa,f32),u))
    def paa(s,alb,t):
        al=alb.copy()
        for t0,du,a,b,fa,u in s.L:
            k=kl((t-t0+.03)/max(du,1e-3))
            if k<=0: continue
            m=(a*np.clip((k*1.15-u)/.12,0,1))[...,None]; z=al[b[0]:b[1],b[2]:b[3]]; z*=1-m; z+=fa*m
        return al

class Hoejt:
    """ord, der rejser sig op af fladen (sne, hævelser i huden). Bruges som krog: B.krog.append(h.til(t))"""
    def __init__(s,F,raekker,x=W/2,y=150,b=930,maxs=250,mel=.16,navn='alfa-slab-one',af=2.,hoej=11.,skraa=22.,farve=(.90,.93,.99),ru=.85,halo=None,hr=40.,ujaevn=.0,rot=0.,vokse=.2,bloed=False):
        k=F.k; s.F=F; s.o=[]; cap=-font(navn,100).getPath(font(navn,100).textToGlyphs('H')[0]).getBounds().top()/100; yy=y; s.c=np.array(farve,f32); s.ru=ru; s.halo=halo; s.vokse=vokse
        for R in raekker:
            wt=sum(bred(r[0],navn,100,af) for r in R)/100+.30*(len(R)-1); S=min(maxs,b/wt); X=x-wt*S/2; yy+=S*cap
            for r in R:
                p,w=sti(r[0],navn,S,af*S/100); m=skia.Matrix(); m.setTranslate(X,yy); p.transform(m)
                if rot: m=skia.Matrix(); m.setRotate(rot,x,y); p.transform(m)
                b_=p.getBounds(); pad=skraa+hr*2.2 if halo else 14; i0,j0=max(0,int((b_.left()-pad-F.x0)*k)),max(0,int((b_.top()-pad-F.y0)*k)); i1,j1=min(F.w,int((b_.right()+pad-F.x0)*k)),min(F.h,int((b_.bottom()+pad-F.y0)*k)); w_,h_=i1-i0,j1-j0; Su=skia.Surface(w_,h_); c=Su.getCanvas(); c.clear(0); c.translate(-i0,-j0); c.scale(k,k); c.translate(-F.x0,-F.y0); c.drawPath(p,pn((1,1,1))); a=Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(f32)/255
                if ujaevn: q=stoej(256,130,4,6); q=np.tile(q,(h_//256+1,w_//256+1))[:h_,:w_]; a=np.clip((cv2.GaussianBlur(a,(0,0),5*k)-.5+ujaevn*(q-.5))*4*k+.5,0,1)
                d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)/k; u_=np.clip(d/skraa,0,1); h=hoej*(u_*u_*(3-2*u_) if bloed else np.sqrt(np.clip(1-(1-u_)**2,0,1)))
                if ujaevn: h=h+(q-.5)*5*(d>2)
                h=h+(hoej*.9*cv2.GaussianBlur(a,(0,0),hr*.55*k) if bloed else 0); h=cv2.GaussianBlur(h.astype(f32),(0,0),(4.5 if bloed else 2.0)*k); gy,gx=np.gradient(h*k); H_=cv2.GaussianBlur(a,(0,0),hr*k) if halo else None; s.o.append(dict(t=r[1],a=a,gx=gx,gy=gy,h=H_,z=(slice(j0,j1),slice(i0,i1)),bb=(b_.left(),b_.top(),b_.right(),b_.bottom()))); X+=w+.30*S
            yy+=S*mel
        s.bund=yy
    def til(s,t):
        def f(alb,n,ru,emi):
            for q in s.o:
                d=t-q['t']+.03
                if d<=0: continue
                p=kl(d/s.vokse); p=ud3(p)*(1+.35*math.exp(-d*6)*math.sin(min(d,1)*26)*(p>=1)); z=q['z']; a=q['a'][...,None]*min(1,p*1.2)
                if q['h'] is not None: h=np.clip(q['h']*1.25,0,1)[...,None]*min(1,d/.5); alb[z]=alb[z]*(1-h*.8)+np.array(s.halo,f32)*h*.8
                alb[z]=alb[z]*(1-a)+s.c*a; n[z][...,0]-=q['gx']*p; n[z][...,1]-=q['gy']*p; ru[z]=ru[z]*(1-a[...,0])+s.ru*a[...,0]
        return f
def snelag(F,seed=0,fri=(),farve=(.74,.79,.88)):
    """krog: et tyndt lag sne, der vokser (m = 0-1). fri = [(y0,y1), ...] holdes naesten fri, saa teksten kan laeses"""
    X,Y=F.felt(); q=stoej(512,140+seed,6,5); q=cv2.remap(q,np.mod(X*.36,512).astype(f32),np.mod(Y*.36,512).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); r=np.random.default_rng(seed).random(q.shape).astype(f32); q=.72*q+.28*r
    for y0,y1 in fri: d=np.maximum(np.maximum(y0-Y,Y-y1),0); q=q-.42*np.exp(-(d/70)**2)
    def m_(m):
        def f(alb,n,ru,emi):
            if m<=0: return
            a=np.clip((q-(1-m*1.05))/.12,0,1)[...,None]; alb[:]=alb*(1-a)+np.array(farve,f32)*a; ru[:]=ru*(1-a[...,0])+.9*a[...,0]
        return f
    return m_
@mem(1)
def _fnug():
    o_=[]
    for i,s_ in enumerate((26,34,44)):
        n=96; X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); r=np.random.default_rng(i); q=stoej(64,150+i,3,4)[:n,:n] if n<=64 else cv2.resize(stoej(64,150+i,3,4),(n,n)); a=np.clip((.78-np.hypot(X,Y)+.5*(q-.5))/.22,0,1); im=np.dstack([np.full((n,n,3),.95,f32),a]).astype(f32); T=papir(im,40,None,.1); o_.append(T)
    return o_
def snefald(B,t,n=60,fart_=1.,seed=0,t0=-9,t1=99,vind=60.,sk=(.12,.42)):
    """fnug falder fra linsen ned paa bordet"""
    r=np.random.default_rng(200+seed); T=_fnug()
    for i in range(n):
        x,y,p,s,a,b=r.uniform(-60,1140),r.uniform(-40,1960),r.random(),r.uniform(*sk),r.uniform(-1,1),r.uniform(.8,1.3); u=(t*fart_*b*1.1+p)
        ts=(math.floor(u)-p)/(fart_*b*1.1)
        if ts<t0 or ts>t1: continue
        u=u%1; z=ln(2000,0,u); B.saet(T[i%3],x+vind*a+vind*2*(1-u)*a+30*math.sin(u*7+i),y-180*(1-u),s,40*a*u,z,min(1,(1-u)*8+.0) if u>.9 else min(1,u*5),blur=None if u<.0 else (0,26*(1-u*.6)),skygge=.5)

@mem(1)
def cover():
    """et revet stykke af coveret (kun manden, tv'et og vinduet)"""
    a=cv2.imread(os.path.join(ROD,'uk','linkcover-01.jpg'))[...,::-1].astype(f32)/255; k=a.shape[0]/720.; a=a[:,:int(348*k)]; h=1000 if SK>.7 else 620; a=cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=cv2.INTER_CUBIC if h>a.shape[0] else cv2.INTER_AREA); w=a.shape[1]; r=np.random.default_rng(31); e=cv2.GaussianBlur(r.standard_normal((h,1)).astype(f32),(1,0),sigmaX=1,sigmaY=.045*h)[:,0]; e=e/np.abs(e).max()*.034*h; f=cv2.GaussianBlur(r.standard_normal((h,1)).astype(f32),(1,0),sigmaX=1,sigmaY=1.6)[:,0]*.0045*h; X=np.arange(w,dtype=f32)[None]; ka=(w-.046*h+e+f)[:,None]; tr=(w-.066*h+e*.92+f*2.2)[:,None]; al=np.clip(ka-X,0,1); hv=np.clip(X-tr,0,1)[...,None]; a=a*(1-hv)+.93*hv; b=int(.012*h); a[:b]=.95; a[-b:]=.95; a[:,:b]=.95; X_,Y_=np.meshgrid(np.linspace(-1,1,w),np.linspace(-1,1,h)); T=papir(np.dstack([np.clip(a,0,1),al]).astype(f32),40*h/1000,(.8*np.clip(X_+Y_-1.1,0,1)**1.6*1.6+.5*np.clip(-X_-Y_-1.2,0,1)**1.6+_glid(h,w,.05*h,33,.04)).astype(f32),.05); T.s=h/1000; return T
@mem(1)
def stearin():
    """et tykt lys set oppefra: smeltet voks og vaege"""
    s=1. if SK>.7 else .6; w=190
    def f(c):
        g=pn(); g.setShader(skia.GradientShader.MakeRadial(center=(95,95),radius=92,colors=[skia.Color(255,214,140),skia.Color(255,226,176),skia.Color(246,230,204),skia.Color(226,206,176)],positions=[0,.35,.72,1.])); c.drawCircle(95,95,90,g); c.drawCircle(95,95,62,pn((1,.90,.66),.55)); c.drawCircle(95,95,7,pn((.05,.03,.02)))
    H_=int(w*s); X,Y=np.meshgrid(np.linspace(-1,1,H_),np.linspace(-1,1,H_)); R=np.hypot(X,Y); T=tegnting(w,w,f,s,40,(3.4-.35*np.exp(-(R/.55)**4)+.10*np.sin(np.arctan2(Y,X)*5)*(R>.6)).astype(f32),.1); T.s=s; return T

__all__=[n for n in dir() if not n.startswith('__')]

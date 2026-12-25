"""Motoren til "23 kilo", bygget af motoren til "Bordet sejler": et bord set lige oppefra, en lampe der svinger, bogstaver skaaret i traeet, ting fotograferet i studiet, og havet nedenunder.
Alt regnes i lineaert lys. Maal i enheder: billedet er 1080 x 1920. SK=.5 giver hurtige proevebilleder."""
import sys,os,json,math,functools,numpy as np,cv2,skia
from numba import njit
cv2.setNumThreads(1); cv2.ocl.setUseOpenCL(False)
HER=os.path.dirname(os.path.abspath(__file__)); ROD=os.environ.get('ROD',os.path.join(HER,'..','w')); SKI=os.environ.get('SKI',os.path.join(HER,'..','..','..','ting')); W,H=1080,1920; FPS=30; N=1694; TOT=N/FPS; SLAG=TOT/64; TAKT=4*SLAG
SK=float(os.environ.get('SK','1')); BW,BH=int(round(W*SK/2))*2,int(round(H*SK/2))*2
f32=np.float32; pi=math.pi
kl=lambda x,a=0.,b=1.: a if x<a else b if x>b else x
def sm(a,b,x):
    if isinstance(x,np.ndarray): x=np.clip((x-a)/(b-a),0,1)
    else: x=kl((x-a)/(b-a))
    return x*x*(3-2*x)
ln=lambda a,b,t:a+(b-a)*t
ud3=lambda x:1-(1-kl(x))**3
ud5=lambda x:1-(1-kl(x))**5
ind3=lambda x:kl(x)**3
def tilb(x,s=1.9): x=kl(x)-1; return x*x*((s+1)*x+s)+1                      # lander lidt for langt og falder paa plads
def fjed(t,f=3.2,d=5.): return 0. if t<=0 else 1-math.exp(-d*t)*math.cos(2*pi*f*t)
puls=lambda t,t0,d=.18: math.exp(-(t-t0)/d) if t>=t0 else 0.
lin=lambda c:tuple((q/12.92 if q<=.04045 else ((q+.055)/1.055)**2.4) for q in c)
hexf=lambda s:lin(tuple(int(s[i:i+2],16)/255 for i in (1,3,5)))
def til_lin(a): a=np.asarray(a,f32); return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).astype(f32)
def slag(k): return k*SLAG
# ---------- stoej
@functools.lru_cache(None)
def stoej(n=512,seed=1,okt=5,f0=4):
    """soemloes fbm-flise 0-1"""
    r=np.random.default_rng(seed); s=np.zeros((n,n),f32); a=1.
    for i in range(okt):
        k=f0*2**i
        if k>n: break
        g=r.random((k,k)).astype(f32); g=np.pad(g,2,mode='wrap'); q=cv2.resize(g,(int(n*(k+4)/k),)*2,interpolation=cv2.INTER_CUBIC); o_=int(round(2*n/k)); s+=a*q[o_:o_+n,o_:o_+n]; a*=.5
    s-=s.min(); return s/s.max()
# ---------- flader (bord, dug, papir ...)
class Flade:
    """x0,y0,x1,y1 i enheder; alb lineaer farve, nx,ny normal (y nedad), ru ruhed, emi lyser selv"""
    def __init__(s,x0=-70,y0=-70,x1=W+70,y1=H+70,op=1.):
        s.x0,s.y0,s.x1,s.y1=x0,y0,x1,y1; s.k=SK*op; s.w,s.h=int((x1-x0)*s.k),int((y1-y0)*s.k); s.alb=np.zeros((s.h,s.w,3),f32); s.n=np.zeros((s.h,s.w,2),f32); s.ru=np.full((s.h,s.w),.5,f32); s.sk=[]; s.maske=None
    def kopi(s):
        q=Flade.__new__(Flade); q.__dict__.update(s.__dict__); q.alb,q.n,q.ru=s.alb.copy(),s.n.copy(),s.ru.copy(); q.sk=list(s.sk); return q
    def felt(s): return np.meshgrid((np.arange(s.w,dtype=f32)+.5)/s.k+s.x0,(np.arange(s.h,dtype=f32)+.5)/s.k+s.y0)
PHT=os.path.join(ROD,'ph','t') if os.path.isdir(os.path.join(ROD,'ph','t')) else os.path.join(HER,'..','tekstur')
@functools.lru_cache(4)
def _tex(navn):
    import glob
    d=cv2.imread(glob.glob(os.path.join(PHT,navn,'Diffuse.*'))[0])[...,::-1].astype(f32)/255; n=cv2.imread(glob.glob(os.path.join(PHT,navn,'nor_gl.*'))[0])[...,::-1].astype(f32)/127.5-1; r=cv2.imread(glob.glob(os.path.join(PHT,navn,'Rough.*'))[0],0).astype(f32)/255
    return til_lin(d),np.dstack([n[...,0],-n[...,1]]),r
def _flise(a,F,maal,ox,oy,rot=0):
    """laegger en flise paa fladen, maal = enheder pr. flise"""
    n=a.shape[0]; k=n/(maal*F.k)
    b=a
    while k>1.8: b=cv2.resize(b,(b.shape[1]//2,b.shape[0]//2),interpolation=cv2.INTER_AREA); k/=2
    n=b.shape[0]; x=((np.arange(F.w)+.5)/F.k+F.x0-ox)/maal*n; y=((np.arange(F.h)+.5)/F.k+F.y0-oy)/maal*n
    if rot: x,y=y,x                                                             # kvart omgang: planker paa langs
    X,Y=(np.meshgrid(x,y) if not rot else tuple(q.T for q in np.meshgrid(x,y)));  p=b
    p=np.pad(p,((4,4),(4,4))+((0,0),)*(p.ndim-2),mode='wrap'); return cv2.remap(p,(np.mod(X,n)+3.5).astype(f32),(np.mod(Y,n)+3.5).astype(f32),cv2.INTER_LINEAR)
def trae(F,navn='dark_wooden_planks',maal=1500,ox=0,oy=0,ton=(1,1,1),lys=1.,rot=0,nk=1.,ru=(.32,.75),kontrast=1.):
    d,n,r=_tex(navn); a=_flise(d,F,maal,ox,oy,rot)
    if kontrast!=1: m=a.mean((0,1)); a=np.maximum(m*(a/m)**kontrast,0)
    F.alb[:]=a*np.array(ton,f32)*lys; q=_flise(n,F,maal,ox,oy,rot)*nk; F.n[:]=np.dstack([q[...,1],q[...,0]]) if rot else q; F.ru[:]=ln(ru[0],ru[1],_flise(r,F,maal,ox,oy,rot)); return F
# ---------- tegning med skia
TF={}
def skr(navn):
    if navn not in TF:
        for d in (os.path.join(HER,'ttf'),os.path.join(SKI,'ttf')):
            f=os.path.join(d,navn+'.ttf')
            if os.path.exists(f): TF[navn]=skia.Typeface.MakeFromFile(f); break
    return TF[navn]
def font(navn,s): f=skia.Font(skr(navn),s); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def bred(t,navn,s,af=0.): return font(navn,s).measureText(t)+af*max(0,len(t)-1)
def sti(t,navn,s,af=0.):
    f=font(navn,s); g=f.textToGlyphs(t); w=f.getWidths(g); p=skia.Path(); x=0.
    for a,b in zip(g,w):
        q=f.getPath(a)
        if q is not None: p.addPath(q,x,0)
        x+=b+af
    return p,x-af
def lav(w,h,f,sk=1.,bund=None):
    """tegner med skia (f(c), i enheder w x h) -> float RGBA 0-1 sRGB, ikke forudganget"""
    S=skia.Surface(max(1,int(round(w*sk))),max(1,int(round(h*sk)))); c=S.getCanvas(); c.clear(bund if bund is not None else 0); c.scale(sk,sk); f(c); return S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType).astype(f32)/255
def pn(c=(0,0,0),a=1.,b=0.,blur=0.):
    p=skia.Paint(AntiAlias=True); p.setColor4f(skia.Color4f(*[float(q) for q in c[:3]],float(a)))
    if b: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(b); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def skriv(c,t,x,y,navn,s,p,just=0,af=0.):
    q,w=sti(t,navn,s,af); c.save(); c.translate(x-w*(just+1)/2 if just<=0 else x-w,y) if 0 else c.translate(x-w*{-1:0,0:.5,1:1}[just],y); c.drawPath(q,p); c.restore(); return w
# ---------- skaaret tekst
FYLD=dict(emalje=((.80,.70,.50),.30,.05),guld=((.96,.52,.085),.22,.13),oel=((.98,.52,.05),.07,.16),vin=((.62,.008,.02),.05,.10),gin=((.55,.93,.86),.05,.16),juice=((1.,.36,.01),.10,.16),sne=((.92,.95,1.),.85,.10),bio=((.05,.5,.9),.2,.4),skum=((.90,.95,.96),.7,.10),blod=((.80,.02,.012),.10,.10),vand=((.30,.62,.74),.04,.08),kridt=((.86,.86,.82),.9,.10),cola=((.30,.09,.02),.05,.1),blaek=((.02,.03,.09),.3,0.),hvid=((.95,.95,.93),.4,.08))
class Skrift:
    """ord skaaret i en flade. raekker = [[(ord, tid, fyld), ...], ...]; hver raekke fylder bredden, hoejst maxs hoej. y = top.
    dybde 1 = skaaret ned, -1 = rejser sig (sne, buler)"""
    def __init__(s,F,raekker,x=W/2,y=150,b=930,maxs=250,mel=.16,navn='alfa-slab-one',af=2.,dyb=1.,skraa=9.,rot=0.,dur=.17,just=0,ulyst=.46,mins=0,seed=3):
        k=F.k; s.F=F; s.o=[]; yy=y; P=[]; f0=100.; cap=.0
        q=font(navn,100).getPath(font(navn,100).textToGlyphs('H')[0]).getBounds(); cap=-q.top()/100
        for R in raekker:
            tx=[r[0] for r in R]; mr=30/100; wt=sum(bred(a,navn,100,af) for a in tx)/100+mr*(len(tx)-1); S=min(maxs,b/wt); S=max(S,mins); w=wt*S; X=x-w*{-1:0,0:.5,1:1}[just]; yy+=S*cap
            for r in R: P.append((r,X,yy,S)); X+=bred(r[0],navn,S,af*S/100)+mr*S
            yy+=S*mel
        s.bund=yy; L=[]
        for (r,X,Y,S) in P: p,w=sti(r[0],navn,S,af*S/100); m=skia.Matrix(); m.setTranslate(X,Y); p.transform(m); m=skia.Matrix(); m.setRotate(rot,x,y); p.transform(m); L.append((p,r,S))
        bb=[min(q[0].getBounds().left() for q in L)-26,min(q[0].getBounds().top() for q in L)-26,max(q[0].getBounds().right() for q in L)+26,max(q[0].getBounds().bottom() for q in L)+26]
        i0,j0=max(0,int((bb[0]-F.x0)*k)),max(0,int((bb[1]-F.y0)*k)); i1,j1=min(F.w,int((bb[2]-F.x0)*k)+1),min(F.h,int((bb[3]-F.y0)*k)+1); s.i0,s.j0,s.i1,s.j1=i0,j0,i1,j1; w_,h_=i1-i0,j1-j0; M=np.zeros((h_,w_),f32); I=np.zeros((h_,w_),np.int16); FF=np.zeros((h_,w_),f32); st=stoej(512,seed,5,5); st=np.tile(cv2.resize(st,(int(420*k),)*2),(h_//int(420*k)+1,w_//int(420*k)+1))[:h_,:w_]
        for n,(p,r,S) in enumerate(L):
            Su=skia.Surface(w_,h_); c=Su.getCanvas(); c.clear(0); c.translate(-i0,-j0); c.scale(k,k); c.translate(-F.x0,-F.y0); c.drawPath(p,pn((1,1,1))); a=Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(f32)/255; q=a>M; M=np.maximum(M,a); I[q]=n+1; B=p.getBounds(); xx=(np.arange(w_)+i0)/k+F.x0; d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)/k; gx=(xx-B.left())/max(1,B.width()); fv=.62*gx[None]+.30*st+.22*(1-np.clip(d/(S*.10),0,1)); u=fv[a>.4]; lo,hi=(u.min(),u.max()) if len(u) else (0,1); FF[q]=((fv-lo)/(hi-lo+1e-6))[q]; s.o.append(dict(t=r[1],fyld=r[2] if len(r)>2 else 'emalje',ord=r[0],bb=(B.left(),B.top(),B.right(),B.bottom()),S=S,dur=r[3] if len(r)>3 else dur))
        s.M,s.I,s.FF=M,I,FF; d=cv2.distanceTransform((M>.5).astype(np.uint8),cv2.DIST_L2,5)/k; s.dd=(d if dyb>0 else d+9).astype(f32); h=-dyb*skraa*np.clip(d/skraa,0,1)**.85; h=cv2.GaussianBlur(h,(0,0),max(.6,1.1*k)); gy,gx=np.gradient(h*k*1.); s.gx,s.gy=gx,gy
        # fyldets overflade: flad, med en lille rand opad ved kanten
        me=cv2.GaussianBlur(np.exp(-np.clip(d,0,99)/3.2)*3.,(0,0),max(.6,1.*k)); gy,gx=np.gradient(me*k); s.mx,s.my=gx,gy; s.ulyst=ulyst; F.sk.append(s); s.skaer(F)
    def skaer(s,F):
        """skaerer de tomme bogstaver ned i fladen een gang for alle"""
        a=(slice(s.j0,s.j1),slice(s.i0,s.i1)); M=s.M[...,None]; al=F.alb[a]; F.alb[a]=al*(1-M*(1-s.ulyst)); n=F.n[a]; n[...,0]-=s.gx; n[...,1]-=s.gy; l=np.sqrt(1+n[...,0]**2+n[...,1]**2)[...,None]; e=np.abs(np.dstack([s.gx,s.gy])).sum(2,keepdims=True)>1e-3; F.n[a]=np.where(e,n/l,n); s.a=a
    def fyld(s,t,alb,n,ru,emi):
        """fylder bogstaverne til tiden t; alb,n,ru,emi er kopier af fladens udsnit"""
        nn=len(s.o); p=np.zeros(nn+1,f32); C=np.zeros((nn+1,3),f32); R=np.zeros(nn+1,f32); E=np.zeros(nn+1,f32)
        for i,q in enumerate(s.o): p[i+1]=kl((t-q['t']+.035)/q['dur']); c,r,e=FYLD[q['fyld']] if isinstance(q['fyld'],str) else q['fyld']; C[i+1]=c; R[i+1]=r; E[i+1]=e+.55*puls(t,q['t'],.13)*(p[i+1]>0)
        if p.max()<=0: return
        _fyld(s.M,s.I,s.FF,s.mx,s.my,p,C,R,E,alb,n,ru,emi,s.dd)
@njit(cache=True,fastmath=True)
def _fyld(M,I,FF,mx,my,p,C,R,E,alb,n,ru,emi,dd):
    for y in range(M.shape[0]):
        for x in range(M.shape[1]):
            i=I[y,x]
            if i==0 or p[i]<=0: continue
            f=(p[i]*1.16-FF[y,x])/.13; f=0. if f<0 else 1. if f>1 else f; f=f*f*(3-2*f)*M[y,x]; k=(dd[y,x]-1.6)/2.6; k=0. if k<0 else 1. if k>1 else k; f*=k
            if f<=0: continue
            for c in range(3): alb[y,x,c]=alb[y,x,c]*(1-f)+C[i,c]*f; emi[y,x,c]+=C[i,c]*E[i]*f
            n[y,x,0]=n[y,x,0]*(1-f)-mx[y,x]*f*.5; n[y,x,1]=n[y,x,1]*(1-f)-my[y,x]*f*.5; ru[y,x]=ru[y,x]*(1-f)+R[i]*f
# ---------- ting fra studiet
class Ting:
    def __init__(s,K,A,Z,ppc,skygge=1.,ton=None,kau=0.,alb=None):
        s.K,s.A,s.Z,s.ppc=K,A,Z,ppc; s.h,s.w=A.shape; s.skygge,s.ton,s.kau=skygge,ton,kau; s.alb=alb; s.mip=[(K,A,alb)]; s.zm=float(Z.max())
        while min(s.mip[-1][1].shape)>90 and len(s.mip)<4:
            k,a,b=s.mip[-1]; h2,w2=a.shape[0]//2,a.shape[1]//2; rs=lambda q:cv2.resize(np.asarray(q,f32),(w2,h2),interpolation=cv2.INTER_AREA); s.mip.append((np.stack([rs(q) for q in k]).astype(k.dtype),rs(a).astype(a.dtype),None if b is None else rs(b)))
        q=max(1,int(max(s.h,s.w)/260)); a=cv2.resize(np.asarray(A,f32),(s.w//q,s.h//q),interpolation=cv2.INTER_AREA); z=cv2.resize(np.asarray(Z,f32),(s.w//q,s.h//q),interpolation=cv2.INTER_AREA); s.sq=q; s.sl=[(0.,a)] if s.zm<.35 else [(z0*s.zm,a*np.clip((z-z0*s.zm*.92)/(.05*s.zm+1e-3)+.5,0,1).astype(f32)) for z0 in (.10,.32,.55,.78,.96)]
STU=os.path.join(ROD,'ud')
PAK=dict(and_side2='badeand',vaegt='display',faelde='musefaelde',bundt='seddelbundt',rm='richard_mille')                # navnene i skillets template/ting/oppefra
def studie(navn):
    """de raa lag af en ting: studiets egen npz, ellers den pakkede udgave (kuffert/ting eller skillets template/ting/oppefra)"""
    f=os.path.join(STU,navn+'.npz')
    if os.path.exists(f): return np.load(f)
    for mp,n in ((os.path.join(HER,'..','ting'),navn),(os.path.join(SKI,'oppefra'),PAK.get(navn,navn))):
        if os.path.exists(os.path.join(mp,n+'.webp')):
            q=json.load(open(os.path.join(mp,'maal.json')))[n]; a=cv2.imread(os.path.join(mp,n+'-a.webp'),cv2.IMREAD_UNCHANGED).astype(f32)/255; h,w=a.shape[:2]; I=cv2.imread(os.path.join(mp,n+'.webp'))[...,::-1].astype(f32)/255
            K=np.expm1(I*np.log1p(20*q['lys']))/20 if q['kode']=='log' else I*I*q['lys']; return dict(K=K.astype(np.float16).reshape(6,h,w,3),A=a[...,2],Z=a[...,1]*q['hoej'],ppc=q['ppc'])
    raise FileNotFoundError(navn+': fotografer den i st/ (ROD/ud), eller se listen i template/ting/oppefra/maal.json')
OPT=dict(krus=dict(skygge=.80,ton=(1.,.62,.18),kau=.5),tumbler=dict(skygge=.62,ton=(.9,.45,.12),kau=.5),gin=dict(skygge=.75,ton=(.15,.62,.30),kau=.45),sjus=dict(skygge=.66,ton=(.80,.30,.08),kau=.45),ginglas=dict(skygge=.55,ton=(.62,.80,.78),kau=.5),juiceglas=dict(skygge=.62,ton=(1.,.48,.06),kau=.5),jd=dict(skygge=.75,ton=(.95,.42,.08),kau=.5),pilleglas=dict(skygge=.72,ton=(1.,.38,.06),kau=.5),**{'vinglas%s'%q:dict(skygge=.66,ton=(.80,.05,.07),kau=.4) for q in ('',0,34,66,90)})
@functools.lru_cache(60)
def ting(navn):
    """en ting fra studiet: st/ud/<navn>.npz, ellers den pakkede udgave i skillets template/ting/oppefra"""
    d=studie(navn); A=d['A'].astype(f32); return Ting(d['K'],A,d['Z'].astype(f32),float(d['ppc']),**OPT.get(navn,{}))
def papir(img,ppc=40.,boej=None,tyk=.05,glans=0.,ru=.4,skygge=1.):
    """et fladt stykke papir (sRGB rgba) som ting. boej = hoejdekort i cm (krummet, foldet)"""
    a=np.asarray(img,f32); h,w=a.shape[:2]
    if boej is not None and boej.shape!=(h,w): boej=cv2.resize(np.asarray(boej,f32),(w,h))
    A=a[...,3] if a.shape[2]>3 else np.ones((h,w),f32); alb=til_lin(a[...,:3])*A[...,None]; Z=np.full((h,w),tyk,f32) if boej is None else (np.asarray(boej,f32)+tyk); gy,gx=np.gradient(Z*ppc); l=1/np.sqrt(1+gx*gx+gy*gy); nx,ny,nz=-gx*l,-gy*l,l; r=.7071; K=np.stack([nz,np.maximum(0,(nx+nz)*r),np.maximum(0,(-ny+nz)*r),np.maximum(0,(-nx+nz)*r),np.maximum(0,(ny+nz)*r),.55+.45*nz]).astype(f32); return Ting(K,A,Z,ppc,skygge,alb=alb)
# ---------- en scene i eet billede
@njit(cache=True,fastmath=True)
def _lys(alb,n,ru,emi,S,lx,ly,lh,LC,KC,kx,ky,fald,ml,x0,y0,dx,dyy,out,spk):
    h,w=ru.shape
    for y in range(h):
        for x in range(w):
            X=x0+(x+.5)*dx; Y=y0+(y+.5)*dyy; ax=lx-X; ay=ly-Y; r2=ax*ax+ay*ay+lh*lh; ir=1/math.sqrt(r2); a=(lh*lh/r2)**fald; nx=n[y,x,0]; ny=n[y,x,1]; q=1-nx*nx-ny*ny; nz=math.sqrt(q) if q>0 else 0.; nd=(nx*ax+ny*ay+nz*lh)*ir
            if nd<0: nd=0.
            hx=ax*ir; hy=ay*ir; hz=lh*ir+1; hl=1/math.sqrt(hx*hx+hy*hy+hz*hz); nh=(nx*hx+ny*hy+nz*hz)*hl; r=ru[y,x]; r=r*r; r=r*r+.0012; d=nh*nh*(r-1)+1; sp=r/(d*d)*.0127*(1 if nh>0 else 0)*spk; hh=hz*hl; fr=1-hh; sp*=1+20*fr*fr*fr
            kd=.62*nz+.55*max(0.,nx*kx+ny*ky+nz*.55)
            sk=.5*ml*max(0.,1-r*1.6)
            for c in range(3):
                l=LC[c]*a*S[y,x,c]; out[y,x,c]=alb[y,x,c]*(l*nd+KC[c]*kd*(.45+.55*S[y,x,c]))+l*sp+emi[y,x,c]+KC[c]*sk*.02
class Lampe:
    def __init__(s,x=W/2,y=H*.42,h=1150.,styrke=2.7,farve=(1.,.61,.30),kold=(.15,.31,.60),fald=2.15,kr=(-.5,-.62),glans=1.): s.x,s.y,s.h,s.i,s.f,s.kold,s.fald,s.kr,s.glans=x,y,h,styrke,farve,kold,fald,kr,glans
def sving(t,x=W/2,y=H*.42,ax=300.,ay=90.,per=8,fase=0.,**k):
    """lampen svinger i takt: een tur frem og tilbage paa per slag"""
    a=2*pi*(t/(per*SLAG))+fase; return Lampe(x+ax*math.sin(a),y+ay*math.sin(2*a+.6),**k)
class Kam:
    """altid lige oppefra. x,y = det punkt, der staar midt i billedet, z = forstoerrelse, r = drejning i grader"""
    def __init__(s,x=W/2,y=H/2,z=1.,r=0.): s.x,s.y,s.z,s.r=x,y,z,r; a=math.radians(r); c,q=math.cos(a)*z,math.sin(a)*z; s.M=np.array([[c,-q,W/2-c*x+q*y],[q,c,H/2-q*x-c*y]],np.float64)
    def til(s,x,y): return s.M[0,0]*x+s.M[0,1]*y+s.M[0,2],s.M[1,0]*x+s.M[1,1]*y+s.M[1,2]
class Billede:
    """bygger eet billede: bund (flade eller hav), skygger, ting i raekkefoelge"""
    def __init__(s,t,kam=None,lampe=None): s.t=t; s.kam=kam or Kam(); s.l=lampe or sving(t); s.ting=[]; s.bund=None; s.AL=None; s.krog=[]
    def flade(s,F): s.F=F
    def saet(s,T,x,y,sk=1.,rot=0.,z=0.,a=1.,ton=None,skygge=1.,blur=None,lys=1.,flip=False,emi=0.):
        """T = navn eller Ting; x,y i bordets maal; sk = enheder pr. studie-pixel; z = svaever i enheder over bordet"""
        if a>.003: s.ting.append((ting(T) if isinstance(T,str) else T,x,y,sk,rot,z,a,ton,skygge,blur,lys,flip,emi))
    # skyggerne: hver ting er fem skiver, skubbet vaek fra lampen
    def _skygger(s):
        q=.25; w,h=int(BW*q),int(BH*q); S=np.ones((h,w,3),f32); lx,ly=s.kam.til(s.l.x,s.l.y); kz=s.kam.z; lh=s.l.h*kz; e=SK*q
        for T,x,y,sk,rot,z,a,ton,sg,blur,_,fl,_ in s.ting:
            dn=T.skygge*sg*a
            if dn<=.01: continue
            sx,sy=s.kam.til(x,y); k=sk*kz*T.sq*e; r=math.radians(rot+s.kam.r); c,d=math.cos(r)*k,math.sin(r)*k; m=np.zeros((h,w),f32); core=None; hh,ww=T.sl[0][1].shape
            for zc,ma in T.sl:
                zz=min((zc*T.ppc*sk+z)*kz,lh*.6); u=lh/(lh-zz); px=(lx+(sx-lx)*u)*e; py=(ly+(sy-ly)*u)*e; cc,dd=c*u,d*u; f=-1 if fl else 1; A=np.array([[cc*f,-dd,px-(cc*f*ww/2-dd*hh/2)],[dd*f,cc,py-(dd*f*ww/2+cc*hh/2)]],np.float64); g=cv2.warpAffine(ma,A,(w,h),flags=cv2.INTER_LINEAR); sg_=(1.6+zz*.055)*e
                if sg_>.55: g=cv2.GaussianBlur(g,(0,0),sg_)
                np.maximum(m,g,out=m)
            kt=dn*m
            if T.ton is not None:
                for i in range(3): S[...,i]*=1-kt*(1-T.ton[i]*.55)
                if T.kau: g=cv2.GaussianBlur(m,(0,0),14*e*4); g=np.clip(g*1.7-.8,0,1); 
                if T.kau:
                    for i in range(3): S[...,i]+=T.kau*T.ton[i]*g*a
            else: S*=(1-kt)[...,None]
            # taet skygge lige ved kanten
            if z<30: A=np.array([[c*(-1 if fl else 1),-d,sx*e-(c*(-1 if fl else 1)*ww/2-d*hh/2)],[d*(-1 if fl else 1),c,sy*e-(d*(-1 if fl else 1)*ww/2+c*hh/2)]]); g=cv2.GaussianBlur(cv2.warpAffine(T.sl[0][1],A,(w,h)),(0,0),7*kz*e+.4); S*=(1-.38*dn*g*(1-z/30))[...,None]
        return cv2.resize(S,(BW,BH),interpolation=cv2.INTER_LINEAR)
    def _bord(s,S):
        F=s.F; alb,n,ru=F.alb,F.n,F.ru; emi=None
        if F.sk or s.krog:
            alb,n,ru=alb.copy(),n.copy(),ru.copy(); emi=np.zeros_like(alb)
            for q in s.krog: q(alb,n,ru,emi)
            for q in F.sk: q.fyld(s.t,alb[q.a],n[q.a],ru[q.a],emi[q.a])
        M=s.kam.M; A=np.array([[M[0,0]*SK/F.k,M[0,1]*SK/F.k,(M[0,0]*F.x0+M[0,1]*F.y0+M[0,2])*SK],[M[1,0]*SK/F.k,M[1,1]*SK/F.k,(M[1,0]*F.x0+M[1,1]*F.y0+M[1,2])*SK]]); wa=lambda q,b=cv2.BORDER_REFLECT:cv2.warpAffine(q,A,(BW,BH),flags=cv2.INTER_LINEAR,borderMode=b); al=wa(alb); nn=wa(np.dstack([n,ru])); em=wa(emi) if emi is not None else np.zeros((BH,BW,3),f32); ru=nn[...,2]; nn=nn[...,:2]
        if s.kam.r: a=math.radians(s.kam.r); c,d=math.cos(a),math.sin(a); nn=np.dstack([nn[...,0]*c-nn[...,1]*d,nn[...,0]*d+nn[...,1]*c])
        out=np.empty((BH,BW,3),f32); l=s.l; lx,ly=s.kam.til(l.x,l.y); _lys(al,np.ascontiguousarray(nn),np.ascontiguousarray(ru),em,S,lx,ly,l.h*s.kam.z,np.array(l.f,f32)*l.i,np.array(l.kold,f32),l.kr[0],l.kr[1],l.fald,1.,0.,0.,1/SK,1/SK,out,l.glans); s.maske=None if F.maske is None else wa(F.maske,cv2.BORDER_CONSTANT); return out
    def _tegn(s,I,q):
        T,x,y,sk,rot,z,a,ton,sg,blur,ly_,fl,emi=q; kam=s.kam; sx,sy=kam.til(x,y); lx,ly=kam.til(s.l.x,s.l.y); lh=max(200.,s.l.h*kam.z-z*kam.z); k=sk*kam.z*SK*(1+z/2600.); m=0
        while k*2**m<.62 and m<len(T.mip)-1: m+=1
        K,A,alb=T.mip[m]; h,w=A.shape; k_=k*T.h/h; r=math.radians(rot+kam.r); f=-1 if fl else 1; c,d=math.cos(r)*k_,math.sin(r)*k_; M=np.array([[c*f,-d,sx*SK-(c*f*w/2-d*h/2)],[d*f,c,sy*SK-(d*f*w/2+c*h/2)]]); P=np.array([[0,0],[w,0],[w,h],[0,h]])@M[:,:2].T+M[:,2]; rb=0 if not blur else int(max(abs(blur[0]),abs(blur[1]))*SK/2)+2; x0,y0=max(0,int(P[:,0].min())-2-rb),max(0,int(P[:,1].min())-2-rb); x1,y1=min(BW,int(P[:,0].max())+3+rb),min(BH,int(P[:,1].max())+3+rb)
        if x1<=x0 or y1<=y0: return
        vx,vy=(lx-sx)/lh,-(ly-sy)/lh; cr,dr=math.cos(r),math.sin(r); ux,uy=(vx*cr-vy*dr)*f,vx*dr+vy*cr                                                       # lampens retning set fra tingen (y opad)
        L=1/math.sqrt(1+ux*ux+uy*uy); bx,by=abs(ux)*L*1.414,abs(uy)*L*1.414; tp=max(.12,L-(bx+by)*.7071); g=(tp,bx if ux>0 else 0,by if uy>0 else 0,bx if ux<=0 else 0,by if uy<=0 else 0); at=(1/(1+vx*vx+vy*vy))**(s.l.fald-.5)*s.l.i*ly_; LC=np.array(s.l.f,f32)*at; KC=np.array(s.l.kold,f32)*1.05*ly_
        if alb is None:
            P_=np.zeros((h,w,3),f32)
            for i in range(5):
                if g[i]>.004: P_+=K[i].astype(f32)*(LC*g[i])
            P_+=K[5].astype(f32)*KC
        else:
            q_=np.zeros((h,w),f32)
            for i in range(5):
                if g[i]>.004: q_+=K[i]*g[i]
            P_=alb*(q_[...,None]*LC+K[5][...,None]*KC)
        if ton is not None: P_=P_*np.array(ton,f32)
        if emi: P_=P_+(alb if alb is not None else K[0].astype(f32))*emi
        P_=np.dstack([P_,A]); M[:,2]-=(x0,y0); V=cv2.warpAffine(P_.astype(f32),M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        if blur and rb>3: V=ryst_blur(V,blur[0]*SK,blur[1]*SK)
        if a<1: V=V*a
        u=I[y0:y1,x0:x1]; u*=1-V[...,3:]; u+=V[...,:3]
        if s.AL is not None: w_=s.AL[y0:y1,x0:x1]; w_*=1-V[...,3]; w_+=V[...,3]
    def lys(s):
        S=s._skygger(); I=s._bord(S) if s.bund is None else s.bund(s,S)
        for q in s.ting: s._tegn(I,q)
        return I
def ryst_blur(V,dx,dy):
    """bevaegelsesslør langs (dx,dy) pixel"""
    L=math.hypot(dx,dy); n=int(L)|1
    if n<3: return V
    k=np.zeros((n+2,n+2),f32); c=(n+1)/2; cv2.line(k,(int(round(c-dx/2)),int(round(c-dy/2))),(int(round(c+dx/2)),int(round(c+dy/2))),1.,1,cv2.LINE_AA); k/=k.sum(); return cv2.filter2D(V,-1,k,borderType=cv2.BORDER_CONSTANT if V.shape[2]>3 else cv2.BORDER_REFLECT)
# ---------- faerdiggoerelse
@functools.lru_cache(2)
def _korn(n=0):
    r=np.random.default_rng(9); g=r.standard_normal((BH+64,BW+64)).astype(f32); return cv2.GaussianBlur(g,(0,0),.75*max(SK,.6))*1.5
@functools.lru_cache(2)
def _vig():
    X,Y=np.meshgrid(np.linspace(-1,1,BW),np.linspace(-1,1,BH)); return (1-.34*sm(.55,1.5,np.sqrt(X*X*.8+Y*Y*.75)).astype(f32))[...,None]
@njit(cache=True,fastmath=True)
def _ton(I,B,V,G,oy,ox,out,eks):
    h,w,_=I.shape
    for y in range(h):
        for x in range(w):
            v=V[y,x,0]*eks; r=(I[y,x,0]+B[y,x,0])*v; g=(I[y,x,1]+B[y,x,1])*v; b=(I[y,x,2]+B[y,x,2])*v; l=.3*r+.59*g+.11*b; r=r*1.02+l*(-.02); b=b*1.0+.0012
            for c,q in ((0,r),(1,g),(2,b)):
                q=0. if q<0 else q; q=q*(2.51*q+.03)/(q*(2.43*q+.59)+.14); q=1. if q>1 else q; q=12.92*q if q<.0031308 else 1.055*q**(1/2.4)-.055; q+=G[y+oy,x+ox]*(.011+.016*q*(1-q)); out[y,x,c]=0 if q<0 else 255 if q>1 else int(q*255+.5)
def ton(I,t,eks=1.,glod=.10):
    """bloedt skaer om det lyse, filmkurve, vignet og korn -> uint8 rgb"""
    q=cv2.resize(I,(BW//4,BH//4),interpolation=cv2.INTER_AREA); q=np.maximum(q-.55,0); q=np.minimum(q,6.); B=cv2.GaussianBlur(q,(0,0),7*SK)*.6+cv2.GaussianBlur(q,(0,0),26*SK)*.5; B=cv2.resize(B,(BW,BH),interpolation=cv2.INTER_LINEAR)*glod*2.2; f=int(round(t*FPS)); r=np.random.default_rng(f+5); out=np.empty((BH,BW,3),np.uint8); _ton(I.astype(f32),B.astype(f32),_vig().astype(f32),_korn(),int(r.integers(0,64)),int(r.integers(0,64)),out,eks); return out
def gem(f,L,kol=6,br=270):
    R=[cv2.resize(q,(br,int(br*16/9)),interpolation=cv2.INTER_AREA) for q in L]
    while len(R)%kol: R.append(np.zeros_like(R[0]))
    cv2.imwrite(f,np.vstack([np.hstack(R[i:i+kol]) for i in range(0,len(R),kol)])[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,90])
__all__=[n for n in dir() if not n.startswith('__')]

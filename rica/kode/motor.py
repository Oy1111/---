"""Motoren til "Piñataen": faelles vaerktoej. Alt regnes i lineaert lys. Maal i enheder: billedet er 1080 x 1920. SK=.5 giver hurtige proevebilleder."""
import sys,os,json,math,functools,numpy as np,cv2,skia
from numba import njit
cv2.setNumThreads(1); cv2.ocl.setUseOpenCL(False)
HER=os.path.dirname(os.path.abspath(__file__)); ROD=os.environ.get('RICA',os.path.join(HER,'..')); SKI=os.environ.get('SKI',os.path.join(HER,'..','..','.claude','skills','lyrik-videos-dk','template','ting')); W,H=1080,1920; FPS=30; N=1650; TOT=55.0; SLAG=.625; TAKT=2.5; D0=.300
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
ind2=lambda x:kl(x)**2
def eio(p): p=kl(p); return p*p*(3-2*p)
def eq(p): p=kl(p); return 16*p**5 if p<.5 else 1-(-2*p+2)**5/2
def tilb(x,s=1.9): x=kl(x)-1; return x*x*((s+1)*x+s)+1
def fjed(t,f=3.2,d=5.): return 0. if t<=0 else 1-math.exp(-d*t)*math.cos(2*pi*f*t)
def daemp(t,f=2.,d=2.5): return 0. if t<=0 else math.exp(-d*t)*math.sin(2*pi*f*t)
puls=lambda t,t0,d=.18: math.exp(-(t-t0)/d) if t>=t0 else 0.
lin=lambda c:tuple((q/12.92 if q<=.04045 else ((q+.055)/1.055)**2.4) for q in c)
hexf=lambda s:lin(tuple(int(s[i:i+2],16)/255 for i in (1,3,5)))
def til_lin(a): a=np.asarray(a,f32); return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).astype(f32)
ORD={q['k']:q for q in json.load(open(os.path.join(ROD,'lyd','ordtider.json')))} if os.path.exists(os.path.join(ROD,'lyd','ordtider.json')) else {}
def o(linje,i=0): return ORD[linje]['ord'][i][1]
def takt(k,s=0.): return D0+TAKT*k+SLAG*s                                          # et-slaget i takt k (0-21) + s slag
def slagpuls(t,d=.16,del_=1.): x=((t-D0)/(SLAG*del_))%1; return math.exp(-x*SLAG*del_/d)
def mem(n=8):
    def f(g): return functools.lru_cache(n)(g)
    return f
# ---------- stoej
@functools.lru_cache(None)
def stoej(n=512,seed=1,okt=5,f0=4):
    r=np.random.default_rng(seed); s=np.zeros((n,n),f32); a=1.
    for i in range(okt):
        k=f0*2**i
        if k>n: break
        g=r.random((k,k)).astype(f32); g=np.pad(g,2,mode='wrap'); q=cv2.resize(g,(int(n*(k+4)/k),)*2,interpolation=cv2.INTER_CUBIC); o_=int(round(2*n/k)); s+=a*q[o_:o_+n,o_:o_+n]; a*=.5
    s-=s.min(); return s/s.max()
def vifte(t,seed=0,f=1.): return .55*math.sin(t*f*2.1+seed*1.7)+.30*math.sin(t*f*3.7+seed*4.1+1.)+.15*math.sin(t*f*6.3+seed*2.3)   # rolig vind, -1..1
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
    if isinstance(c,str): c=tuple(int(c[i:i+2],16)/255 for i in (1,3,5))
    p=skia.Paint(AntiAlias=True); p.setColor4f(skia.Color4f(*[float(q) for q in c[:3]],float(a)))
    if b: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(b); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def skriv(c,t,x,y,navn,s,p,just=0,af=0.):
    q,w=sti(t,navn,s,af); c.save(); c.translate(x-w*{-1:0,0:.5,1:1}[just],y); c.drawPath(q,p); c.restore(); return w
# ---------- ikoner (frie silhuetter, se ikoner.json) og logoer
@functools.lru_cache(None)
def _iks(): return json.load(open(os.path.join(HER,'ikoner.json')))
def ikon(c,navn,x,y,b,saml='fluent-emoji-flat',skift=None):
    """tegner en ikon midt i (x,y), b bred. skift = {'#gammel':'#ny'}"""
    q=_iks()[saml+':'+navn]; w,h=q['w'],q['h']; k=q['body'].replace('currentColor','#000000')
    for a,z in (skift or {}).items(): k=k.replace(a,z)
    raa=('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 %g %g" width="1000" height="%g">%s</svg>'%(w,h,1000*h/w,k)).encode(); st=skia.MemoryStream(raa); dom=skia.SVGDOM.MakeFromStream(st); dom.setContainerSize(skia.Size(1000,1000*h/w)); c.save(); c.translate(x-b/2,y-b/2*h/w); c.scale(b/1000,b/1000); dom.render(c); c.restore()
sys.path.insert(0,SKI)
def logo(c,navn,x,y,b,**k):
    import maerker; return maerker.logo(c,navn,x,y,b,**k)
# ---------- lag oven paa hinanden
def over(I,L,x=0,y=0,al=1.):
    """laegger et forudganget RGBA-lag L oven paa I (lineaert) ved pixel (x,y)"""
    h,w=L.shape[:2]; x,y=int(round(x)),int(round(y)); x0,y0,x1,y1=max(0,x),max(0,y),min(I.shape[1],x+w),min(I.shape[0],y+h)
    if x0>=x1 or y0>=y1: return I
    _over(I[y0:y1,x0:x1],L[y0-y:y1-y,x0-x:x1-x],np.float32(al)); return I
@njit(fastmath=True,cache=True)
def _over(I,L,al):
    for y in range(I.shape[0]):
        for x in range(I.shape[1]):
            a=L[y,x,3]*al
            if a>0:
                q=1-a
                for k in range(3): I[y,x,k]=I[y,x,k]*q+L[y,x,k]*al
def slor(I,s): return cv2.GaussianBlur(I,(0,0),s) if s>.3 else I
def hslor(I,s):
    """hurtigt stort sloer: ned, sloer, op"""
    if s<3: return slor(I,s)
    q=int(min(16,max(2,s//2))); h,w=I.shape[:2]; J=cv2.resize(I,(max(1,w//q),max(1,h//q)),interpolation=cv2.INTER_AREA); J=cv2.GaussianBlur(J,(0,0),s/q); return cv2.resize(J,(w,h),interpolation=cv2.INTER_LINEAR)
def skygge(I,A,dx,dy,s,styrke=.5,farve=(0,0,0)):
    """skygge af masken A (h,w) paa I"""
    M=np.float32([[1,0,dx*SK],[0,1,dy*SK]]); a=cv2.warpAffine(A,M,(I.shape[1],I.shape[0])); a=hslor(a,s*SK)[...,None]*styrke; I*=1-a; return I
# ---------- faerdiggoerelse
def bloom(I,styrke=.10,graense=.9):
    q=cv2.resize(I,(BW//4,BH//4),interpolation=cv2.INTER_AREA); q=np.maximum(q-graense,0); q=np.minimum(q,6.); b=cv2.GaussianBlur(q,(0,0),7*SK)+.6*cv2.GaussianBlur(q,(0,0),22*SK); return I+cv2.resize(b,(BW,BH),interpolation=cv2.INTER_LINEAR)*styrke
@functools.lru_cache(2)
def _vig(): X,Y=np.meshgrid(np.linspace(-1,1,BW),np.linspace(-1,1,BH)); r=np.sqrt((X*.92)**2+(Y*.86)**2); return (1-.26*np.clip(r-.45,0,1)**1.6)[...,None].astype(f32)
@functools.lru_cache(1)
def _korn(): r=np.random.default_rng(4); g=r.standard_normal((BH+64,BW+64)).astype(f32); g=cv2.GaussianBlur(g,(0,0),.62); return g/g.std()
_LUT=None
@njit(fastmath=True,cache=True)
def _ton(I,V,G,ox,oy,ek,UD,sat):
    for y in range(I.shape[0]):
        for x in range(I.shape[1]):
            v=V[y,x,0]*ek; r=max(0.,I[y,x,0]*v); g=max(0.,I[y,x,1]*v); b=max(0.,I[y,x,2]*v); m=.2126*r+.7152*g+.0722*b; r=max(0.,m+(r-m)*sat); g=max(0.,m+(g-m)*sat); b=max(0.,m+(b-m)*sat); n=G[y+oy,x+ox]*.0085
            for k,c in enumerate((r,g,b)):
                c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14)
                c=12.92*c if c<=.0031308 else 1.055*c**(1/2.4)-.055
                c=c+n*(1-abs(2*c-1)*.6); UD[y,x,k]=0 if c<=0 else 255 if c>=1 else int(c*255+.5)
def ton(I,t,ek=1.,sat=1.06,bl=.10):
    I=bloom(I.astype(f32),bl); UD=np.empty((BH,BW,3),np.uint8); r=np.random.default_rng(int(round(t*FPS))+7); ox,oy=r.integers(0,60,2); _ton(np.ascontiguousarray(I),_vig(),_korn(),int(ox),int(oy),float(ek)*.80,UD,float(sat)); return UD
def gem(f,R,k=6,b=300):
    """kontaktark"""
    R=[cv2.resize(r,(b,int(b*r.shape[0]/r.shape[1])),interpolation=cv2.INTER_AREA) for r in R]
    while len(R)%k: R.append(np.zeros_like(R[0]))
    a=np.vstack([np.hstack(R[i:i+k]) for i in range(0,len(R),k)]); cv2.imwrite(f,a[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,90])
__all__=[n for n in dir() if not n.startswith('__')]

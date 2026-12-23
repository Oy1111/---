"""Traesnit-motor: C = flade farver, K = sort stregblok (sumi). press() trykker dem paa washi-papir."""
import skia,numpy as np,cv2,math,os,functools
from numba import njit
W,H=1080,1920;FPS=30;N=1657;TOT=N/FPS
HERE=os.path.dirname(os.path.abspath(__file__));FT=os.environ.get('FONTS',HERE+'/../fonts/ttf/')
# ---------- farver: varme, stoevede ----------
P=dict(paper=(236,222,194),cream=(244,232,206),sand=(224,196,150),ochre=(208,154,74),gold=(226,176,92),pers=(216,118,62),beng=(172,66,46),blod=(142,44,36),rose=(218,166,142),
 plum=(106,68,76),aub=(66,46,56),nat=(48,34,42),umber=(96,68,52),brun=(134,92,64),olive=(134,126,80),moss=(94,98,68),ind=(72,84,96),indm=(50,58,70),teal=(116,140,132),mist=(196,190,166),sumi=(36,28,27),hvid=(248,241,224),hud=(230,188,146),hudm=(196,142,102))
def col(c,a=1.):
    if isinstance(c,str): c=P[c]
    return skia.Color4f(c[0]/255,c[1]/255,c[2]/255,a)
def mixc(a,b,k):
    a=P[a] if isinstance(a,str) else a;b=P[b] if isinstance(b,str) else b;return tuple(a[i]+(b[i]-a[i])*k for i in range(3))
# ---------- tid ----------
def lin(t,a,b): return 0. if t<=a else 1. if t>=b else (t-a)/(b-a)
def cl(x,a=0.,b=1.): return a if x<a else b if x>b else x
def lerp(a,b,k): return a+(b-a)*k
def eio(k): return k*k*(3-2*k)
def eo(k,p=3): return 1-(1-k)**p
def ei(k,p=3): return k**p
def back(k,s=1.9): k-=1;return k*k*((s+1)*k+s)+1
def spring(x,f=2.6,d=5.): return 0. if x<=0 else 1-math.exp(-d*x)*math.cos(2*math.pi*f*x)
def on2(t,f=12.): return math.floor(t*f+1e-6)/f
def key(t,ks,e=eio):
    if t<=ks[0][0]: return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<=b:
            k=e((t-a)/(b-a));return x+(y-x)*k if not isinstance(x,(tuple,list)) else tuple(p+(q-p)*k for p,q in zip(x,y))
    return ks[-1][1]
def h1(i,s=0): x=math.sin(i*127.1+s*311.7)*43758.5453;return x-math.floor(x)
def vn(t,s=0):
    i=math.floor(t);f=t-i;f=f*f*(3-2*f);return (h1(i,s)*(1-f)+h1(i+1,s)*f)*2-1
def hand(t,s=0,a=1.):      # haandholdt kamera: x,y,rot,zoom
    return (a*(9*vn(t*1.1,s)+4*vn(t*2.7,s+1)),a*(8*vn(t*1.0,s+2)+4*vn(t*2.9,s+3)),a*(.007*vn(t*.9,s+4)+.003*vn(t*2.3,s+5)),1+a*.006*vn(t*.7,s+6))
# ---------- geometri ----------
def cr(pts,closed=False,n=10):
    p=np.asarray(pts,float);m=len(p)
    if m<3 and not closed: return p
    q=np.vstack([p[-1],p,p[0],p[1]]) if closed else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]])
    out=[];t=np.linspace(0,1,n,endpoint=False)[:,None];k=m if closed else m-1
    for i in range(k):
        a,b,c,d=q[i],q[i+1],q[i+2],q[i+3];out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o=np.vstack(out);return o if closed else np.vstack([o,p[-1]])
def resamp(p,step,closed=False):
    if closed: p=np.vstack([p,p[0]])
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L=d[-1];n=max(3,int(L/step)+1);s=np.linspace(0,L,n)
    return np.c_[np.interp(s,d,p[:,0]),np.interp(s,d,p[:,1])],L
def path(pts,closed=True):
    q=skia.Path();pts=np.asarray(pts,float)
    q.addPoly([skia.Point(float(x),float(y)) for x,y in pts],closed);return q
def smooth(pts,closed=True,n=10): return path(cr(pts,closed,n),closed)
def _nz(n,seed,sc):
    r=np.random.default_rng(seed).random(int(n/sc)+4)*2-1;x=np.arange(n)/sc;i=x.astype(int);f=x-i;f=f*f*(3-2*f);return r[i]*(1-f)+r[i+1]*f
def band(pts,w,ta=.25,tb=.25,seed=0,closed=False,var=.28,sm=True,n=8,mn=.12,ds=0.):
    """penselstreg skaaret i trae: varierende bredde, spidse ender"""
    p=np.asarray(pts,float);p=cr(p,closed,n) if sm and len(p)>2 else p;p,L=resamp(p,max(2.,w*.7),closed);m=len(p)
    if closed: d=np.roll(p,-1,0)-np.roll(p,1,0);d[0]=p[1]-p[-2];d[-1]=d[0]
    else: d=np.gradient(p,axis=0)
    nn=np.c_[-d[:,1],d[:,0]]/(np.hypot(*d.T)[:,None]+1e-9);s=np.linspace(0,1,m);wv=np.ones(m)
    if not closed:
        if ta>0: wv*=mn+(1-mn)*np.sin(np.clip(s/ta,0,1)*np.pi/2)
        if tb>0: wv*=mn+(1-mn)*np.sin(np.clip((1-s)/tb,0,1)*np.pi/2)
    z=1+var*_nz(m,seed,9)+var*.5*_nz(m,seed+1,3)
    if closed: z[-1]=z[0]
    if ds: wv=wv*(1+ds*(nn[:,0]*.5+nn[:,1]*.8))      # tykkere i bunden/hoejre
    hw=(w*.5*wv*z)[:,None];a=p+nn*hw;b=p-nn*hw
    if closed: q=path(a);q.addPath(path(b[::-1]));q.setFillType(skia.PathFillType.kEvenOdd);return q
    return path(np.vstack([a,b[::-1]]))
# ---------- lagene ----------
class G:
    def __init__(s,w=W,h=H,pic=False):
        s.w,s.h=w,h
        if pic:
            s.rc,s.rk=skia.PictureRecorder(),skia.PictureRecorder();R=skia.Rect.MakeLTRB(-20000,-20000,20000,20000);s.c=s.rc.beginRecording(R);s.k=s.rk.beginRecording(R)
        else:
            s.sc=skia.Surface.MakeRaster(skia.ImageInfo.Make(w,h,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType));s.sk=skia.Surface.MakeRaster(skia.ImageInfo.Make(w,h,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType));s.c=s.sc.getCanvas();s.k=s.sk.getCanvas()
    def done(s): return s.rc.finishRecordingAsPicture(),s.rk.finishRecordingAsPicture()
    def clear(s,c=None): s.c.clear(col(c) if c else skia.Color4f(0,0,0,0));s.k.clear(skia.Color4f(0,0,0,0))
    def save(s): s.c.save();s.k.save();return s
    def restore(s): s.c.restore();s.k.restore()
    def __enter__(s): return s.save()
    def __exit__(s,*a): s.restore()
    def tr(s,x,y): s.c.translate(x,y);s.k.translate(x,y);return s
    def sc_(s,x,y=None): y=x if y is None else y;s.c.scale(x,y);s.k.scale(x,y);return s
    def rot(s,a,x=0,y=0): d=math.degrees(a);s.c.rotate(d,x,y);s.k.rotate(d,x,y);return s
    def mat(s,m): s.c.concat(m);s.k.concat(m);return s
    def clip(s,p,diff=False,aa=True):
        op=skia.ClipOp.kDifference if diff else skia.ClipOp.kIntersect;s.c.clipPath(p,op,aa);s.k.clipPath(p,op,aa);return s
    def layer(s,a): 
        q=skia.Paint(Alphaf=a);s.c.saveLayer(None,q);s.k.saveLayer(None,q);return s
    def cam(s,cx,cy,z=1.,r=0.,d=1.,ox=W/2,oy=H/2):
        """d = parallakse (1 = midten, <1 laengere vaek, >1 taettere paa)"""
        zz=1+(z-1)*d if d<1 else z**d;s.tr(ox,oy)
        if r: s.rot(r)
        s.sc_(zz);return s.tr(-cx*d,-cy*d)
    # udfyldning
    def _p(s,c,a=1.,sh=None,bm=None):
        q=skia.Paint(AntiAlias=True,Color4f=col(c,a) if c is not None else skia.Color4f(0,0,0,a))
        if sh is not None: q.setShader(sh)
        if bm is not None: q.setBlendMode(bm)
        return q
    def fill(s,p,c=None,sh=None,a=1.,erase=True,bm=None):
        s.c.drawPath(p,s._p(c,a,sh,bm))
        if erase: s.k.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,0,a),BlendMode=skia.BlendMode.kDstOut))
    def ink(s,p,a=1.): s.k.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,0,a)))
    def ln(s,pts,w=4,ta=.3,tb=.3,seed=0,a=1.,c=None,**k):
        q=band(pts,w,ta,tb,seed,**k)
        if c is None: s.ink(q,a)
        else: s.fill(q,c,a=a)
    def shape(s,pts,c=None,w=5,seed=0,sm=True,sh=None,closed=True,a=1.,var=.25,ds=.35,n=8):
        q=cr(pts,True,n) if sm else np.asarray(pts,float);s.fill(path(q),c,sh,a)
        if w: s.ink(band(q,w,seed=seed,closed=True,sm=False,var=var,ds=ds) if sm else s._edges(q,w,seed,var))
        return q
    def _edges(s,q,w,seed,var):
        o=skia.Path();m=len(q)
        for i in range(m):
            a,b=q[i],q[(i+1)%m];L=math.hypot(*(b-a))
            if L<1: continue
            e=(b-a)/L*w*.35;o.addPath(band([a-e,(a+b)/2,b+e],w,.06,.06,seed+i,var=var,mn=.7,n=3))
        return o
    def rect(s,x,y,w,h,c=None,lw=4,seed=0,sh=None,a=1.): return s.shape([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c,lw,seed,False,sh,a=a)
    def pic(s,p,a=1.):
        if a<1: s.layer(a)
        s.c.drawPicture(p[0]);s.k.drawPicture(p[1])
        if a<1: s.restore()
    def spr(s,sp,x=0,y=0,sx=1.,sy=None,r=0.,a=1.,tint=None):
        """sprite: (farvebillede, stregbillede, maske), centrum = anker"""
        sy=sx if sy is None else sy;s.save();s.tr(x,y)
        if r: s.rot(r)
        s.sc_(sx,sy);C,K,M,ax,ay=sp[:5];so=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear);q=skia.Paint(Alphaf=a)
        if tint is not None: q.setColorFilter(tint)
        s.c.drawImage(C,-ax,-ay,so,q);s.k.drawImage(M,-ax,-ay,so,skia.Paint(Alphaf=a,BlendMode=skia.BlendMode.kDstOut));s.k.drawImage(K,-ax,-ay,so,skia.Paint(Alphaf=a));s.restore()
    def arr(s): return s.sc.toarray(colorType=skia.kRGBA_8888_ColorType),s.sk.toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]
def rec(fn,*a):
    g=G(pic=True);fn(g,*a);return g.done()
# ---------- bokashi ----------
def grad(x0,y0,x1,y1,stops):
    return skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[col(c).toColor() if not isinstance(c,tuple) or len(c)==3 else skia.Color4f(c[0]/255,c[1]/255,c[2]/255,c[3]).toColor() for _,c in stops],[p for p,_ in stops])
def radial(x,y,r,stops): return skia.GradientShader.MakeRadial(skia.Point(x,y),r,[(skia.Color4f(c[0]/255,c[1]/255,c[2]/255,c[3]) if isinstance(c,tuple) and len(c)==4 else col(c)).toColor() for _,c in stops],[p for p,_ in stops])
# ---------- moenstre ----------
def _tile(w,h,fn,bg):
    s=skia.Surface(int(w*2),int(h*2));c=s.getCanvas();c.clear(col(bg));c.scale(2,2);fn(c);return s.makeImageSnapshot(),w,h
def _pt(c,w=None): q=skia.Paint(AntiAlias=True,Color4f=col(c)); (q.setStyle(skia.Paint.kStroke_Style),q.setStrokeWidth(w)) if w else None;return q
@functools.lru_cache(200)
def _pat(name,a,b,u):
    if name=='seigaiha':   # boelger
        def f(c):
            for y in (-1,0,1,2,3):
                for x in (-1,0,1,2):
                    X=x*u+(u/2 if y%2 else 0);Y=y*u/4+u/2
                    for r,cc in((.5,a),(.42,b),(.34,a),(.26,b),(.18,a),(.10,b)): c.drawCircle(X,Y,r*u,_pt(cc))
        return _tile(u,u/2,f,b)
    if name=='asanoha':
        h=u*math.sqrt(3)
        def f(c):
            q=_pt(a,u*.045)
            for ox,oy in((0,0),(u/2,h/2),(-u/2,h/2),(u,0),(0,h),(u,h),(u/2,-h/2),(u*1.5,h/2)):
                for k in range(6):
                    t=k*math.pi/3+math.pi/6;R=u/math.sqrt(3);p1=(ox+R*math.cos(t),oy+R*math.sin(t));t2=t+math.pi/3;p2=(ox+R*math.cos(t2),oy+R*math.sin(t2));m=((ox+p1[0]+p2[0])/3,(oy+p1[1]+p2[1])/3)
                    for e in((ox,oy),p1,p2): c.drawLine(*m,*e,q)
                    c.drawLine(ox,oy,*p1,q);c.drawLine(*p1,*p2,q)
        return _tile(u,h,f,b)
    if name=='ichimatsu': return _tile(u,u,lambda c:(c.drawRect(skia.Rect(0,0,u/2,u/2),_pt(a)),c.drawRect(skia.Rect(u/2,u/2,u,u),_pt(a))),b)
    if name=='uroko': 
        def f(c):
            for x,y in((0,0),(u/2,u/2),(-u/2,u/2)): c.drawPath(path([(x,y+u/2),(x+u/2,y),(x+u,y+u/2)]),_pt(a))
        return _tile(u,u,f,b)
    if name=='yagasuri':
        def f(c):
            for i in range(2):
                x=i*u/2;o=0 if i==0 else u*.5
                for k in(-1,0,1): y=k*u+o;c.drawPath(path([(x,y),(x+u/4,y+u*.18),(x+u/2,y),(x+u/2,y+u*.5),(x+u/4,y+u*.68),(x,y+u*.5)]),_pt(a))
        return _tile(u,u,f,b)
    if name=='kanoko':
        def f(c):
            for x,y in((0,0),(u,0),(0,u),(u,u),(u/2,u/2)): c.drawCircle(x,y,u*.24,_pt(a));c.drawCircle(x,y,u*.07,_pt(b))
        return _tile(u,u,f,b)
    if name=='shippo':
        def f(c):
            for x,y in((0,0),(u,0),(0,u),(u,u),(u/2,u/2)): c.drawCircle(x,y,u*.5,_pt(a,u*.055))
        return _tile(u,u,f,b)
    if name=='shima': return _tile(u,u,lambda c:(c.drawRect(skia.Rect(0,0,u*.42,u),_pt(a)),c.drawRect(skia.Rect(u*.6,0,u*.7,u),_pt(a))),b)
    if name=='kikko':
        h=u*math.sqrt(3)
        def f(c):
            for ox,oy in((0,0),(u,0),(0,h),(u,h),(u/2,h/2)):
                R=u/math.sqrt(3);
                for rr,w in((R,.07),(R*.55,.05)): c.drawPath(path([(ox+rr*math.cos(k*math.pi/3+math.pi/6),oy+rr*math.sin(k*math.pi/3+math.pi/6)) for k in range(6)]),_pt(a,u*w))
        return _tile(u,h,f,b)
def pat(name,a,b,u=60,x=0,y=0,r=0.):
    a=P[a] if isinstance(a,str) else a;b=P[b] if isinstance(b,str) else b
    im,w,h=_pat(name,a,b,u);m=skia.Matrix();m.setScale(.5,.5);m.postRotate(math.degrees(r));m.postTranslate(x,y)
    return im.makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),m)
# ---------- tekst ----------
@functools.lru_cache(20)
def face(n): return skia.Typeface.MakeFromFile(FT+n+'.ttf')
@functools.lru_cache(400)
def font(n,s): f=skia.Font(face(n),s);f.setSubpixel(True);return f
@functools.lru_cache(4000)
def glyphs(txt,n='potta',size=100,ls=0.):
    """[(sti,x,bredde)] pr. bogstav + samlet bredde. Grundlinje y=0"""
    f=font(n,size);x=0.;o=[]
    for ch in txt:
        g=f.textToGlyphs(ch);w=f.getWidths(g)[0];p=f.getPath(g[0]) or skia.Path();o.append((p,x,w));x+=w+ls*size
    return o,x-ls*size
@functools.lru_cache(4000)
def tpath(txt,n='potta',size=100,ls=0.,al=.5):
    g,w=glyphs(txt,n,size,ls);q=skia.Path()
    for p,x,_ in g: q.addPath(p,x-w*al,0)
    return q,w
def outl(p,w,join=skia.Paint.kRound_Join):
    q=skia.Paint(Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=w,StrokeJoin=join,StrokeCap=skia.Paint.kRound_Cap);d=skia.Path();q.getFillPath(p,d);d.setFillType(skia.PathFillType.kWinding);return d
# ---------- papir og traeaarer ----------
def _fn(h,w,sy,sx,seed):
    r=np.random.default_rng(seed).random((int(h/sy)+3,int(w/sx)+3)).astype(np.float32);return cv2.resize(r,(w,h),interpolation=cv2.INTER_CUBIC)*2-1
def _build():
    fn=HERE+'/tex.npz'
    if os.path.exists(fn): z=np.load(fn);return z['paper'],z['grain'],z['warp']
    h,w=H,W;rng=np.random.default_rng(7)
    p=np.ones((h,w,3),np.float32)*np.array(P['paper'],np.float32);n=2.2*_fn(h,w,3,3,1)+2.0*_fn(h,w,17,17,2)+3.2*_fn(h,w,160,160,3)+rng.normal(0,1.5,(h,w)).astype(np.float32)
    fib=np.zeros((h,w),np.float32)
    for i in range(1500):
        x,y=rng.random(2)*(w,h);a=rng.random()*np.pi;L=rng.random()*90+20;c=(rng.random()-.5)*.03;pts=[]
        for k in range(12): pts.append((x,y));x+=math.cos(a)*L/12;y+=math.sin(a)*L/12;a+=c*L/12+(rng.random()-.5)*.16
        cv2.polylines(fib,[np.int32(np.array(pts)*8)],False,float(rng.choice([-1,-.6,.8,.5])),1,cv2.LINE_AA,3)
    n+=cv2.GaussianBlur(fib,(0,0),.7)*7
    for i in range(130): cv2.circle(p,tuple(int(q) for q in rng.random(2)*(w,h)),1,tuple(float(q) for q in np.array((176,146,104))+rng.random()*30),-1,cv2.LINE_AA)
    p=p+n[...,None]*np.array((1,1,1.12),np.float32);yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    lig=1.012-.05*((xx/w-.4)**2+(yy/h-.42)**2)*1.6;p*=lig[...,None]
    # traeaarer: vandrette ringe med boelger og knaster
    gh,gw=h+400,w+600;yy,xx=np.mgrid[0:gh,0:gw].astype(np.float32);u=yy/30.+3.4*_fn(gh,gw,520,900,11)+.8*_fn(gh,gw,130,420,12)+.10*_fn(gh,gw,24,160,13)
    for i in range(7):
        kx,ky=rng.random()*gw,rng.random()*gh;d2=((xx-kx)/190)**2+((yy-ky)/46)**2;u+=(1.6+rng.random())*np.exp(-d2)*np.sign(yy-ky)*(1-np.exp(-((yy-ky)/9)**2))
    f=u-np.floor(u);ring=np.where(f<.72,(f/.72)**2.6,(1-f)/.28)*(.62+.38*_fn(gh,gw,90,500,15));fi=_fn(gh,gw,1.6,70,16)*.5+.5
    g=np.clip(.70*ring+.30*fi,0,1).astype(np.float32)
    wx=np.stack([.95*_fn(h,w,7,7,31+i)+1.1*_fn(h,w,34,34,41+i) for i in range(8)]).astype(np.float32)
    np.savez(fn,paper=p.astype(np.float32),grain=(g*255).astype(np.uint8),warp=(wx*32).astype(np.int8));return p.astype(np.float32),(g*255).astype(np.uint8),(wx*32).astype(np.int8)
PAPER,GRAIN,WARP=_build()
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32)
_MAP=[((_xx+WARP[2*i]/32.).astype(np.float32),(_yy+WARP[2*i+1]/32.).astype(np.float32)) for i in range(4)]
_MAPS=[cv2.convertMaps(a,b,cv2.CV_16SC2) for a,b in _MAP]
@njit(cache=True,fastmath=True)
def _press(C,K,Pp,Gr,gx,gy,dx,dy,gm,ink,seed,out):
    h,w=K.shape;gh,gw=Gr.shape
    for y in range(h):
        yc=min(h-1,max(0,y-dy));yk=min(h-1,max(0,y));ygr=(y+gy)%gh;yu=max(0,yk-2);yd=min(h-1,yk+2)
        for x in range(w):
            xc=min(w-1,max(0,x-dx));g=Gr[ygr,(x+gx)%gw]/255.
            a=C[yc,xc,3]/255.;pr,pg,pb=Pp[y,x,0],Pp[y,x,1],Pp[y,x,2];tx=(pr+pg+pb)/652.   # papirets struktur
            sp=((x*73856093)^(y*19349663)^(seed*83492791))&1023;sg=sp/1023.
            d=(1.-gm*g*g-.05*(sg if sg>.86 else 0.));dens=a*(.985 if d>.985 else d)
            r=pr+(C[yc,xc,0]*tx+(1-a)*pr-pr)*(dens/a if a>.004 else 0.)
            gg=pg+(C[yc,xc,1]*tx+(1-a)*pg-pg)*(dens/a if a>.004 else 0.)
            b=pb+(C[yc,xc,2]*tx+(1-a)*pb-pb)*(dens/a if a>.004 else 0.)
            k=K[yk,x]/255.
            if k>.003:
                kk=k*(.965-.10*g*g*ink)*(1. if tx<1.03 else .93);r=r+(37.-r)*kk;gg=gg+(29.-gg)*kk;b=b+(28.-b)*kk
            e=(float(K[yd,min(w-1,x+2)])-float(K[yu,max(0,x-2)]))*.018     # praeg
            r+=e;gg+=e;b+=e
            out[y,x,0]=0 if r<0 else 255 if r>255 else int(r+.5);out[y,x,1]=0 if gg<0 else 255 if gg>255 else int(gg+.5);out[y,x,2]=0 if b<0 else 255 if b>255 else int(b+.5)
def press(g,t=0.,gx=0,gy=0,reg=(3,2),gm=.17,ink=1.,boil=8.):
    C,K=g.arr();i=int(t*boil)%4 if boil else 0;m=_MAPS[i];C=cv2.remap(C,m[0],m[1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m2=_MAPS[(i+1)%4];K=cv2.remap(np.ascontiguousarray(K),m2[0],m2[1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    out=np.empty((H,W,3),np.uint8);j=(0,1,-1,0)[i],(0,-1,0,1)[i];_press(C,K,PAPER,GRAIN,int(gx)%GRAIN.shape[1],int(gy)%GRAIN.shape[0],int(reg[0]+j[0]),int(reg[1]+j[1]),gm,ink,i,out);return out

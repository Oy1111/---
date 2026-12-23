"""ting paa og i isen: tryk, faldende bogstaver, puck, plader, rekvisitter, revner, sne"""
from ism import *
from ism import _op,_net,_xy,_cos
import copy
HVID=(.80,.86,.92);BLAA=(.0,.075,1.0);ROED=(.86,.012,.012);SORT=(.010,.011,.013);GRAA=(.22,.24,.27)
@nb.njit(fastmath=True,cache=True)
def _o1(I,a,r,g,b,al):
    for i in range(a.shape[0]):
        for j in range(a.shape[1]):
            q=a[i,j]*al
            if q>.0015: I[i,j,0]+=(r-I[i,j,0])*q;I[i,j,1]+=(g-I[i,j,1])*q;I[i,j,2]+=(b-I[i,j,2])*q
@nb.njit(fastmath=True,cache=True)
def _o4(I,a,al,r,g,b):
    for i in range(a.shape[0]):
        for j in range(a.shape[1]):
            q=a[i,j,3]*al
            if q>.0015: I[i,j,0]=I[i,j,0]*(1-q)+a[i,j,0]*al*r;I[i,j,1]=I[i,j,1]*(1-q)+a[i,j,1]*al*g;I[i,j,2]=I[i,j,2]*(1-q)+a[i,j,2]*al*b
@nb.njit(fastmath=True,cache=True)
def _plus(I,a,r,g,b):
    for i in range(a.shape[0]):
        for j in range(a.shape[1]):
            q=a[i,j]
            if q>.0008: I[i,j,0]+=r*q;I[i,j,1]+=g*q;I[i,j,2]+=b*q
@nb.njit(fastmath=True,cache=True)
def _skyg(I,a,al):
    for i in range(a.shape[0]):
        for j in range(a.shape[1]):
            q=1-a[i,j]*al
            I[i,j,0]*=q;I[i,j,1]*=q;I[i,j,2]*=q
class Tx:
    """tekstur med mip-niveauer. a: (h,w) alpha eller (h,w,4) lineaer farve ganget med alpha"""
    def __init__(s,a,**k):
        s.m=[np.ascontiguousarray(a.astype(np.float32))];s.h,s.w=a.shape[:2];s.__dict__.update(k)
        while min(s.m[-1].shape[:2])>20 and len(s.m)<7: s.m.append(cv2.resize(s.m[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    def paa(s,img,M,farve=None,al=1.,mode='over'):
        """M: teksturpixel -> skaerm (3x3)"""
        if al<=.002: return
        q=np.array([[0,0,1],[s.w,0,1],[s.w,s.h,1],[0,s.h,1.]]).T;q=M@q
        if not np.isfinite(q).all() or (q[2]<=1e-4).any(): return
        q=(q[:2]/q[2]).T;x0,y0=np.floor(q.min(0)).astype(int)-1;x1,y1=np.ceil(q.max(0)).astype(int)+1;x0,y0,x1,y1=max(0,x0),max(0,y0),min(img.shape[1],x1),min(img.shape[0],y1)
        if x1-x0<1 or y1-y0<1: return
        ar=abs(cv2.contourArea(q.astype(np.float32)))/(s.w*s.h);l=int(np.clip(round(-.5*math.log2(max(ar,1e-9))-.15),0,len(s.m)-1));k=2.**l;T=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@M@np.array([[k,0,(k-1)/2],[0,k,(k-1)/2],[0,0,1.]])
        a=cv2.warpPerspective(s.m[l],T,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR);I=img[y0:y1,x0:x1]
        if mode=='skygge': _skyg(I,a if a.ndim==2 else a[...,3],float(al))
        elif mode=='plus': _plus(I,a,*[float(c*al) for c in farve])
        elif a.ndim==2: _o1(I,a,*[float(c) for c in farve],float(al))
        else: _o4(I,a,float(al),*[float(c) for c in (farve or (1,1,1))])
def pl(tx,x,y,h,rot=0.,just=0,cap=None,flip=False):
    """teksturpixel -> plan (meter). h: hoejde i meter af 'cap' pixels (ellers hele teksturen); (x,y) er midten"""
    c=cap or tx.h;k=h/c;a=math.radians(rot);cx=getattr(tx,'cx',tx.w/2);cy=getattr(tx,'cy',tx.h/2)
    if just: cx=tx.x0 if just<0 else tx.x1
    u=-1. if flip else 1.;R=np.array([[math.cos(a),-math.sin(a),x],[math.sin(a),math.cos(a),y],[0,0,1.]]);return R@np.array([[k*u,0,-k*u*cx],[0,-k,k*cy],[0,0,1.]])
# ---------- skrift ----------
FT=dict(sofia='sofia-sans-extra-condensed-900',saira='saira-extra-condensed-900',shoulders='big-shoulders-display-900',barlow='barlow-condensed-800',barlow6='barlow-condensed-600',archivo='archivo-900',arch7='archivo-700',grad='graduate-400',teko='teko-700',stencil='saira-stencil-one-400',oswald='oswald-700')
@functools.lru_cache(None)
def face(n): return skia.Typeface.MakeFromFile(K+'ttf/'+FT[n]+'.ttf')
@functools.lru_cache(4096)
def fnt(n,s): f=skia.Font(face(n),s);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);f.setHinting(skia.FontHinting.kNone);return f
@functools.lru_cache(4096)
def bred(t,n,s,sp=0.): return fnt(n,s).measureText(t)+sp*s*max(0,len(t)-1)
@functools.lru_cache(64)
def cap(n): r=skia.Rect();fnt(n,1000).measureText('H',bounds=r);return -r.top()/1000
def alfa(S): return S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:,:,3].astype(np.float32)/255
def rgba(S):
    a=S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)/255;al=a[:,:,3:];return np.dstack([np.power(a[:,:,:3],2.2)*al,al]).astype(np.float32)
def skriv(c,t,x,y,n,s,p,sp=0.,just=0):
    f=fnt(n,s);w=bred(t,n,s,sp);x-=w/2 if just==0 else 0 if just<0 else w
    if not sp: c.drawString(t,x,y,f,p);return
    for ch in t: c.drawString(ch,x,y,f,p);x+=f.measureText(ch)+sp*s
@functools.lru_cache(400)
def ordtx(t,n='sofia',px=460,sp=0.):
    m=int(px*.16);w=int(bred(t,n,px,sp))+2*m;ch=cap(n)*px;h=int(ch*1.62)+2*m;S=skia.Surface(w,h);c=S.getCanvas();c.clear(0);b=m+ch*1.26;skriv(c,t,m,b,n,px,skia.Paint(AntiAlias=True,Color=skia.ColorBLACK),sp,-1);return Tx(alfa(S),cap=ch,cx=w/2,cy=b-ch/2,x0=m,x1=w-m,br=(w-2*m)/ch)
@functools.lru_cache(200)
def slor(tx,s): return Tx(cv2.GaussianBlur(tx.m[2],(0,0),max(.6,s/4)),cap=tx.cap/4 if hasattr(tx,'cap') else None,cx=getattr(tx,'cx',tx.w/2)/4,cy=getattr(tx,'cy',tx.h/2)/4)
# ---------- former ----------
@functools.lru_cache(None)
def skive(n=512,bl=0.):
    Y,X=np.mgrid[0:n,0:n].astype(np.float32);R=np.hypot(X-n/2+.5,Y-n/2+.5);m=n*.02+bl*2.4;r=n/2-m
    a=np.clip(r-R+.5,0,1);return Tx(cv2.GaussianBlur(a,(0,0),bl) if bl else a,r=r)
@functools.lru_cache(None)
def firkant(w,h,bl=0.,rund=0.):
    m=int(4+bl*3);S=skia.Surface(int(w+2*m),int(h+2*m));c=S.getCanvas();c.clear(0);c.drawRoundRect(skia.Rect.MakeXYWH(m,m,w,h),rund,rund,skia.Paint(AntiAlias=True,Color=skia.ColorBLACK));a=alfa(S);return Tx(cv2.GaussianBlur(a,(0,0),bl) if bl else a,cap=h)
def tegn(w,h,f):
    """egen tegning med skia: f(canvas) -> Tx i farver"""
    S=skia.Surface(int(w),int(h));c=S.getCanvas();c.clear(0);f(c);return Tx(rgba(S))
def P_(farve,a=1.,st=0.,**k):
    p=skia.Paint(AntiAlias=True,**k);p.setColor4f(skia.Color4f(*farve[:3],a))
    if st: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st)
    return p
# ---------- foto ----------
@functools.lru_cache(None)
def foto(n,gam=.92,lo=.0,hi=1.,rim=.0):
    """sort-hvidt udklip. rim: tynd frostkant, saa haar og toej skiller sig fra moerk is"""
    a=cv2.imread(f'{K}cut/{n}.png',-1);g=np.power(cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)/255,2.2);al=a[:,:,3].astype(np.float32)/255;al=np.clip((al-.06)/.88,0,1);g=np.power(np.clip((g-lo)/(hi-lo),0,1),gam)
    if rim: b=cv2.GaussianBlur(al,(0,0),a.shape[0]*.004);g=g+rim*np.clip(al-b,0,1)*al
    ys,xs=np.where(al>.05);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;g,al=g[y0:y1,x0:x1],al[y0:y1,x0:x1];return Tx(np.dstack([g*al*.97,g*al*.99,g*al*1.02,al]),kant=(x0,y0,x1,y1,a.shape[0]))
# ---------- lys ----------
def lysplet(kam,P,grund=.10):
    """P: [(x,y,radius,styrke[,haard])]"""
    X,Y=_xy60(kam);o=np.full(X.shape,grund,np.float32)
    for p in P: d=np.hypot(X-p[0],Y-p[1])/p[2];h=p[4] if len(p)>4 else 2.;o+=p[3]*np.exp(-d**h)
    return _op(o.astype(np.float32),W,H)
def _xy60(kam):
    M=np.linalg.inv(kam.plan(0));y,x=np.mgrid[0:H+1:60,0:W+1:60].astype(float);d=M[2,0]*x+M[2,1]*y+M[2,2];return (M[0,0]*x+M[0,1]*y+M[0,2])/d,(M[1,0]*x+M[1,1]*y+M[1,2])/d
# ---------- plader og bogstaver med tykkelse ----------
LR=(.30,-.42)                                                                                    # skyggens retning pr. meter hoejde
def plade(img,kam,tx,x,y,h,rot=0.,z=0.,tyk=.012,farve=None,side=(.02,.022,.026),ly=1.,skyg=.62,al=1.,capx=None,n=None,just=0):
    """flad ting med tykkelse: skygge, sider i skiver, top"""
    c=capx or getattr(tx,'cap',None);px=kam.maal(x,y,z);n=n or int(np.clip(tyk*px*abs(kam.F[2])*.9+tyk*px*.35,2,16))
    if skyg>0:
        s=slor2(tx,max(2.,(z+tyk)*px*.16*tx.h/max(20.,h*px*tx.h/(c or tx.h))));A=pl(s,x+LR[0]*(z+tyk*.6),y+LR[1]*(z+tyk*.6),h,rot,just,(c or tx.h)/4);s.paa(img,kam.plan(0)@A,None,skyg*al/(1+1.6*z),'skygge')
    for i in range(n): A=pl(tx,x,y,h,rot,just,c);tx.paa(img,kam.plan(z+tyk*i/n)@A,[q*ly for q in side] if tx.m[0].ndim==2 else None,al) if tx.m[0].ndim==2 else _mono(tx).paa(img,kam.plan(z+tyk*i/n)@A,[q*ly for q in side],al)
    A=pl(tx,x,y,h,rot,just,c);tx.paa(img,kam.plan(z+tyk)@A,[q*ly for q in (farve or (1,1,1))],al)
@functools.lru_cache(200)
def _mono(tx): return Tx(tx.m[0][...,3],cx=getattr(tx,'cx',tx.w/2),cy=getattr(tx,'cy',tx.h/2))
@functools.lru_cache(300)
def _sl(tx,s):
    a=tx.m[min(2,len(tx.m)-1)];a=a if a.ndim==2 else a[...,3];p=int(s*2.2)+2;a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT);t=Tx(cv2.GaussianBlur(a,(0,0),s));t.cx=getattr(tx,'cx',tx.w/2)/4+p;t.cy=getattr(tx,'cy',tx.h/2)/4+p;t.x0=getattr(tx,'x0',0)/4+p;t.x1=getattr(tx,'x1',tx.w)/4+p;return t
def slor2(tx,s): return _sl(tx,round(max(.7,min(40.,s/4))*2)/2)
def tryk(P,kam,tx,x,y,h,rot=0.,farve=None,al=1.,just=0,dyb=.035,capx=None,mode='over'):
    """noget, der ligger nede i isen"""
    tx.paa(P,kam.plan(-dyb)@pl(tx,x,y,h,rot,just,capx or getattr(tx,'cap',None)),farve if farve or tx.m[0].ndim==3 else HVID,al,mode)
# ---------- puck ----------
@functools.lru_cache(None)
def puck_top(maerke='BOC'):
    n=512
    def f(c):
        c.drawCircle(n/2,n/2,n*.48,P_((.12,.125,.13)));c.drawCircle(n/2,n/2,n*.455,P_((.17,.175,.18),st=5));c.drawCircle(n/2,n/2,n*.36,P_((.75,.78,.80),.9,st=7));skriv(c,maerke,n/2,n/2+n*.105,'archivo',n*.30,P_((.80,.83,.86),.95))
        r=np.random.default_rng(4)
        for _ in range(70): a=r.random()*6.28;q=r.random()*n*.45;x,y=n/2+math.cos(a)*q,n/2+math.sin(a)*q;b=r.random()*6.28;L=r.uniform(6,50);c.drawLine(x,y,x+math.cos(b)*L,y+math.sin(b)*L,P_((.42,.43,.45),float(r.uniform(.1,.45)),st=float(r.uniform(.7,2))))
    return tegn(n,n,f)
def udsnit(kam,x0,y0):
    k=copy.copy(kam);k.M=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@kam.M;return k
def bevaeg(img,kam,f,boks,n=7):
    """bevaegelsesslor: f(udsnit,kam,q) tegnes n gange med q fra -.5 til .5 og lægges sammen. boks: skaermens x0,y0,x1,y1"""
    x0,y0,x1,y1=[int(v) for v in boks];x0,y0,x1,y1=max(0,x0),max(0,y0),min(img.shape[1],x1),min(img.shape[0],y1)
    if x1-x0<2 or y1-y0<2: return
    C=img[y0:y1,x0:x1];k=udsnit(kam,x0,y0)
    if n<2: f(C,k,0.);return
    S=np.zeros_like(C)
    for q in range(n): T=C.copy();f(T,k,(q+.5)/n-.5);S+=T
    img[y0:y1,x0:x1]=S/n
def boks(kam,P,m=40):
    q=np.array([kam.pkt(*p) for p in P]);return q[:,0].min()-m,q[:,1].min()-m,q[:,0].max()+m,q[:,1].max()+m
def puck(img,kam,x,y,r=.05,rot=0.,z=0.,ly=1.,maerke='BOC',fart=(0.,0.),drej=0.):
    """puck i rigtigt perspektiv. fart: meter i lukkertiden"""
    tp=puck_top(maerke);sk=skive();h=r*.66;p=kam.maal(x,y,z)
    def f(I,k,q):
        xx,yy=x+fart[0]*q,y+fart[1]*q;s=slor2(sk,max(3.,(z+h)*p*.3*512/(2*r*p)));s.paa(I,k.plan(0)@pl(s,xx+LR[0]*(z+h*.5),yy+LR[1]*(z+h*.5),2*r*1.02,0,0,512/4),None,.75/(1+2*z),'skygge')
        for i in range(12): u=i/11;v=.030+.05*u+.05*(i==11);sk.paa(I,k.plan(z+h*u)@pl(sk,xx,yy,2*r*(1 if 0<i<11 else .985)),[v*ly,v*ly*1.02,v*ly*1.06])
        tp.paa(I,k.plan(z+h)@pl(tp,xx,yy,2*r*.985,rot+drej*q),[1.05*ly]*3)
    L=math.hypot(*fart)*p;R=r*1.5;B=boks(kam,[(x+sx*(R+abs(fart[0])),y+sy*(R+abs(fart[1])),zz) for sx in(-1,1) for sy in(-1,1) for zz in(0,z+h)]+[(x+LR[0]*(z+h)*1.6,y+LR[1]*(z+h)*1.6-R,0)],60);bevaeg(img,kam,f,B,1 if L<3 and abs(drej)<3 else int(min(15,5+L/14)));return img
# ---------- isstoev ----------
@nb.njit(fastmath=True,cache=True)
def _korn(I,X,Y,R,A,r,g,b):
    h,w,_=I.shape
    for q in range(len(X)):
        s=R[q];x0=int(X[q]-s*2-1);x1=int(X[q]+s*2+2);y0=int(Y[q]-s*2-1);y1=int(Y[q]+s*2+2)
        if x1<0 or y1<0 or x0>=w or y0>=h or s>90: continue
        k=1/(s*s)
        for i in range(max(0,y0),min(h,y1)):
            for j in range(max(0,x0),min(w,x1)):
                d=((j+.5-X[q])**2+(i+.5-Y[q])**2)*k
                if d<4.:
                    a=A[q]*math.exp(-d*d*1.4);I[i,j,0]+=(r-I[i,j,0])*a;I[i,j,1]+=(g-I[i,j,1])*a;I[i,j,2]+=(b-I[i,j,2])*a
def stoev(img,kam,t,T,x,y,n=160,seed=1,fart=1.,br=.25,hoej=1.,retn=None,st=.0032,ly=1.,liv=.75):
    """iskrystaller, der springer op fra (x,y) paa tiden T"""
    d=t-T
    if d<0 or d>liv: return
    r=np.random.default_rng(seed);a=r.random(n)*2*math.pi;v=np.abs(r.normal(0,1,n))*fart*.9+.15*fart;vx,vy=np.cos(a)*v,np.sin(a)*v
    if retn: vx=vx*.45+retn[0]*np.abs(r.normal(1,.5,n));vy=vy*.45+retn[1]*np.abs(r.normal(1,.5,n))
    vz=np.abs(r.normal(0,1,n))*hoej*1.15+.2;px=x+r.normal(0,br,n);py=y+r.normal(0,.03,n);dr=.55
    def pos(d): q=(1-math.exp(-d/dr))*dr;return px+vx*q,py+vy*q,np.maximum(.002,vz*d-4.6*d*d)
    s=np.exp(r.normal(-.35,.55,n))*st;m=max(0.,1-d/liv)
    def sk_(d): X,Y,Z=pos(d);c=kam.M@np.stack([X-kam.C[0],Y-kam.C[1],Z-kam.C[2]]);w=np.maximum(c[2],1e-3);return c[0]/w,c[1]/w,c[2]
    u0,v0,w0=sk_(d);u1,v1,w1=sk_(max(0.,d-.016));ok=(w0>.05)&(w1>.05);u0,v0,w0,u1,v1=[q[ok] for q in(u0,v0,w0,u1,v1)]
    if len(u0)==0: return
    R=np.maximum(.75,s[ok]*kam.f/w0);L=np.hypot(u0-u1,v0-v1);k=np.clip(np.ceil(L/(.8*R)),1,24).astype(int)+1             # nok proever til, at et hurtigt korn bliver en stribe og ikke prikker
    i=np.repeat(np.arange(len(k)),k);j=np.arange(len(i))-np.repeat(np.cumsum(k)-k,k);f=j/(k[i]-1);tot=.80*np.minimum(1.,2.6*R/(L+1.6*R));lag=np.maximum(1.,k*1.7*R/(L+1.7*R));A=(1-(1-tot)**(1/lag))*min(1.,m*1.8)
    _korn(img,u0[i]+(u1-u0)[i]*f,v0[i]+(v1-v0)[i]*f,R[i],A[i],.84*ly,.90*ly,.97*ly)

# ---------- faldende ord ----------
def ord_(I,P,kam,t,T,tx,x,y,h,farve=HVID,rot=0.,ly=1.,fra=.17,z0=.85,just=0,svag=.12,vis=None,dyb=.035,side=(.03,.034,.04)):
    """et ord: staar svagt nede i isen, falder ned paa slaget T og fryser fast. Kald foerst med P (tryk), saa med I (oven paa isen)"""
    c=tx.cap
    if P is not None:
        a=0.
        if t>=T: a=min(1.,.55+(t-T)/.12)
        elif vis is not None and t>=vis: a=svag*min(1.,(t-vis)/.2)
        if a>0: tryk(P,kam,tx,x,y,h,rot,farve,a,just,dyb)
        if t>=T-.001:                                                                             # frostring lige efter slaget
            d=t-T;g=math.exp(-d/.16)
            if g>.04: s=slor2(tx,10+130*min(1,d/.3));A=pl(s,x,y,h,rot,just,c/4);s.paa(P,kam.plan(-.004)@A,(.62,.70,.80),.75*g)
    if I is not None and T-fra<t<T+.10:
        if t<T:
            k=(t-T+fra)/fra;z=z0*(1-k*k);v=2*z0*k/fra*.42/FPS
            def f(J,q_,u): plade(J,q_,tx,x,y,h,rot,max(0.,z-v*u),.022*h/.12,farve,side,ly*(.75+.25*k),.5*k,min(1.,k*3),n=5,just=just)
            hw=h*tx.br/2+.03;xm=x if just==0 else x+hw if just<0 else x-hw;B=boks(kam,[(xm+sx*hw,y+sy*h*.8,zz) for sx in(-1,1) for sy in(-1,1) for zz in(0,z+v)],50);bevaeg(I,kam,f,B,int(np.clip(kam.maal(x,y,z)*v*.09+3,3,11)))
        else: k=(t-T)/.10;plade(I,kam,tx,x,y,h,rot,-.004,.022*h/.12*(1-k),farve,side,ly,.5*(1-k),1-k*k,n=4,just=just)
# ---------- revner ----------
@functools.lru_cache(12)
def revne(seed=1,n=1536,ringe=7,eger=15,lang=1.0):
    """slag mod is: skaar (Voronoi om nedslaget) med haeldning, kantlinjer og afstand. Kvadrat med side 2, midte (0,0)"""
    from scipy.spatial import cKDTree
    r=np.random.default_rng(seed);P=[(0,0)];R=np.geomspace(.045,1.35,ringe)
    for i,q in enumerate(R):
        m=int(eger*(.55+.75*i/ringe));a0=r.random()*6.28
        for j in range(m): a=a0+(j+r.normal(0,.22))/m*2*math.pi;d=q*math.exp(r.normal(0,.13));P.append((math.cos(a)*d,math.sin(a)*d))
    P=np.array(P);Y,X=np.mgrid[0:n,0:n];X=(X+.5)/n*2-1;Y=1-(Y+.5)/n*2;w=stoej(n,n/9,seed+5,4)-.5;w2=stoej(n,n/9,seed+9,4)-.5;D,I=cKDTree(P).query(np.stack([X+w*.022,Y+w2*.022],-1).reshape(-1,2),2);d=(D[:,1]-D[:,0]).reshape(n,n)*n/4;I=I[:,0].reshape(n,n)
    ro=np.hypot(X,Y);L=np.exp(-(d/.62)**2)*(.35+.75*stoej(n,n/14,seed+3,3))+.16*np.exp(-(d/4.5)**2)*stoej(n,n/50,seed+3,3);ud=np.clip((1.02*lang-ro-.35*stoej(n,n/5,seed+7,3)*ro)/.10,0,1);L=L*ud
    tx,ty=r.normal(0,1,len(P))[I],r.normal(0,1,len(P))[I];o=np.dstack([np.clip(L,0,1),ro,tx*ud,ty*ud]).astype(np.float32);return Tx(o)
def rev(kam,x,y,R,p,seed=1,rot=0.,hel=0.):
    """-> (hvide linjer, haeldning) i skaermen. p: hvor langt revnen er naaet (0..1), hel: 0 = revnet, 1 = frosset sammen"""
    if p<=0 or hel>=1: return None
    tx=revne(seed);A=pl(tx,x,y,2*R,rot);M=kam.plan(0)@A;l=int(np.clip(round(math.log2(max(1e-6,tx.h/(2*R*kam.maal(x,y))))-.1),0,3));k=2.**l;a=cv2.warpPerspective(tx.m[l],M@np.array([[k,0,(k-1)/2],[0,k,(k-1)/2],[0,0,1.]]),(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,9,0,0));on=np.clip((p*1.15-a[...,1])/.05,0,1)*(1-hel);return (a[...,0]*on).astype(np.float32),(a[...,2:]*on[...,None]).astype(np.float32)
# ---------- skaermbilleder i stykker ----------
@functools.lru_cache(8)
def skaar(seed=1,n=70,cx=.5,cy=.45):
    """Voronoi-skaar af skaermen: [(polygon i px, afstand fra nedslaget)]"""
    from scipy.spatial import Voronoi
    r=np.random.default_rng(seed);C=np.array([cx*W,cy*H]);P=[]
    for i in range(n): a=r.random()*6.28;d=(r.random()**.62)*1500;P.append(C+np.array([math.cos(a),math.sin(a)])*d)
    P=np.array(P);m=4000;P2=np.concatenate([P,[[-m,-m],[W+m,-m],[-m,H+m],[W+m,H+m],[W/2,-m],[W/2,H+m],[-m,H/2],[W+m,H/2]]]);V=Voronoi(P2);o=[]
    for i in range(n):
        g=V.regions[V.point_region[i]]
        if -1 in g or not g: continue
        q=V.vertices[g].astype(np.float32);k,q2=cv2.intersectConvexConvex(cv2.convexHull(q),np.float32([[0,0],[W,0],[W,H],[0,H]]))
        if k>400: q2=q2.reshape(-1,2);o.append((q2,float(np.hypot(*(q2.mean(0)-C)))))
    return sorted(o,key=lambda q:-q[1])
def splint(A,B,p,seed=1,cx=.5,cy=.45,kraft=1.):
    """A splintrer og flyver ud mod os; B ligger bagved. p 0..1"""
    if p<=0: return A
    if p>=1: return B
    o=B.copy();r=np.random.default_rng(seed+50);C=np.array([cx*W,cy*H])
    for q,d in skaar(seed,70,cx,cy):
        e=r.random(5);k=np.clip((p-.18*d/1300)/(1-.18*d/1300),0,1)
        m=q.mean(0);v=(m-C)/(np.hypot(*(m-C))+80);T=k*k*.55+k*.45;f=1+kraft*(1.6+1.3*e[0])*T**1.6;dx,dy=v*(520+500*e[1])*T*kraft;dy+=900*k*k*kraft;ax,ay,az=(e[2]-.5)*3.4*T,(e[3]-.5)*3.4*T,(e[4]-.5)*1.4*T
        cxx,sx,cyy,sy,cz,sz=math.cos(ax),math.sin(ax),math.cos(ay),math.sin(ay),math.cos(az),math.sin(az);R=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cyy,0,sy],[0,1,0],[-sy,0,cyy]])@np.array([[1,0,0],[0,cxx,-sx],[0,sx,cxx]])
        L=np.column_stack([q-m,np.zeros(len(q))])@R.T;w=1-L[:,2]*f/2600;Q=(L[:,:2]*f/np.maximum(.25,w)[:,None]+m+[dx,dy]).astype(np.float32)
        x0,y0=np.floor(Q.min(0)).astype(int)-3;x1,y1=np.ceil(Q.max(0)).astype(int)+3;x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        if x1-x0<3 or y1-y0<3: continue
        n4=q[[0,len(q)//4,len(q)//2,3*len(q)//4]] if len(q)>4 else None;ii=[0,len(q)//4,len(q)//2,3*len(q)//4] if len(q)>=4 else None
        if ii is None: M=np.vstack([cv2.getAffineTransform(q[:3],Q[:3]),[0,0,1]])
        else: M=cv2.getPerspectiveTransform(q[ii].astype(np.float32),Q[ii])
        M=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@M;im=cv2.warpPerspective(A,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);ms=np.zeros((y1-y0,x1-x0),np.uint8);pq=((Q-[x0,y0])*16).astype(np.int32);cv2.fillPoly(ms,[pq],255,cv2.LINE_AA,4);kn=np.zeros_like(ms);cv2.polylines(kn,[pq],True,255,max(2,int(3+3*T)),cv2.LINE_AA,4)
        a=(ms.astype(np.float32)/255)[...,None];b=(kn.astype(np.float32)/255)[...,None]*a;ls=1+.9*(R[2,0]*.6-R[2,1]*.8);I=o[y0:y1,x0:x1];sh=min(1.,T*3)
        I[:]=I*(1-a)+(im*max(.25,ls)*(1-.0*sh)+np.float32([.72,.84,1.])*b*.75*min(1,k*8+.4)+np.float32([.5,.62,.8])*.10*T)*a
    return o
# ---------- sne ----------
@functools.lru_cache(4)
def snetex(seed=2):
    a=.55*stoej(1024,190,seed,5)+.45*stoej(1024,60,seed+3,4);g=cv2.Sobel(np.tile(a,(2,2)),cv2.CV_32F,1,1,ksize=5)[:1024,:1024];l=np.clip(.80+.9*(a-.5)+g*.5,.35,1.15);return a.astype(np.float32),l.astype(np.float32)
def sneskyl(img,p,vink=0.,seed=2,t=0.,lys=1.):
    """et skub is-sne dækker skaermen. p: 0 intet, 1 helt daekket. vink: retning i grader (0 = fra venstre)"""
    if p<=0: return img
    a,l=snetex(seed);h,w=H//2,W//2;Y,X=np.mgrid[0:h,0:w].astype(np.float32);c,s=math.cos(math.radians(vink)),math.sin(math.radians(vink));u=((X/w-.5)*c+(Y/h-.5)*s*1.5);sx,sy=int(t*900*c),int(t*900*s);n=a[(Y.astype(int)-sy)%1024,(X.astype(int)-sx)%1024];n2=a[(Y*2.3).astype(int)%1024,((X*2.3).astype(int)-2*sx)%1024]
    f=(p*2.5-1.25)-u+(n-.5)*1.15+(n2-.5)*.35;m=np.clip(f*2.6,0,1);m=m*m*(3-2*m);L=l[(Y.astype(int)-sy)%1024,(X.astype(int)-sx)%1024]*(.86+.14*np.clip(f,0,1));m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR);L=cv2.resize(L,(W,H),interpolation=cv2.INTER_LINEAR);return img*(1-m[...,None])+(L*m*lys*.92)[...,None]*np.float32([.92,.965,1.02])
@functools.lru_cache(4)
def frosttex(seed=5):
    """isblomster: grenede naale, som vokser fra kanten. -> (voksetid 0..1, lysstyrke)"""
    h,w=H//2,W//2;r=np.random.default_rng(seed);S=np.zeros((h,w),np.float32);T=np.full((h,w),9.,np.float32)
    def gren(x,y,a,L,t0,dyb):
        n=int(L/5);tt=t0
        for i in range(n):
            x2,y2=x+math.cos(a)*5,y+math.sin(a)*5
            if not(-30<x2<w+30 and -30<y2<h+30): return
            b=max(1,int(round((3 if dyb==0 else 1.6)*(1-i/n)+.4)));m=np.float32([[x,y],[x2,y2]]);cv2.line(S,(int(x),int(y)),(int(x2),int(y2)),float(.55+.45*(dyb==0)),b,cv2.LINE_AA);xi,yi=int(np.clip(x2,3,w-4)),int(np.clip(y2,3,h-4));T[yi-3:yi+4,xi-3:xi+4]=np.minimum(T[yi-3:yi+4,xi-3:xi+4],tt)
            if dyb<2 and i%2==1 and L>26:
                for s_ in(-1,1): gren(x2,y2,a+s_*(1.05+r.normal(0,.08)),L*(.42 if dyb==0 else .36)*(1-i/n)*r.uniform(.6,1.1),tt,dyb+1)
            x,y=x2,y2;a+=r.normal(0,.035);tt+=5/900
    for i in range(46):
        k=r.random()*(2*w+2*h)
        if k<w: p=(k,-4,math.pi/2)
        elif k<2*w: p=(k-w,h+4,-math.pi/2)
        elif k<2*w+h: p=(-4,k-2*w,0)
        else: p=(w+4,k-2*w-h,math.pi)
        gren(p[0],p[1],p[2]+r.normal(0,.45),r.uniform(160,430),r.random()*.12,0)
    T=cv2.erode(T,np.ones((9,9)));T=np.where(T>5,.95,T);T=cv2.GaussianBlur(T,(0,0),6);return T/max(1e-6,np.percentile(T,97)),np.clip(cv2.GaussianBlur(S,(0,0),.7)*1.1,0,1)
def frost(img,p,seed=5,lys=1.,hul=None):
    """frost paa linsen. p 0..1. hul: (x,y,r) viskes rent"""
    if p<=0: return img
    T,S=frosttex(seed);m=np.clip((p*1.25-T)/.12,0,1);bl=m*(.30+.22*stoej(1024,40,3,3)[:H//2,:W//2])+m*S*.62
    if hul is not None:
        Y,X=np.mgrid[0:H//2,0:W//2].astype(np.float32);d=np.zeros_like(X)
        for x,y,r in hul: d=np.maximum(d,np.clip((r/2-np.hypot(X-x/2,Y-y/2)+(stoej(1024,30,9,3)[:H//2,:W//2]-.5)*26)/14,0,1))
        bl*=1-d
    b=cv2.resize(np.clip(bl,0,.96),(W,H),interpolation=cv2.INTER_LINEAR)[...,None];im=cv2.GaussianBlur(cv2.resize(img,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),5);im=cv2.resize(im,(W,H));k=np.clip(b*1.6,0,1);return (img*(1-k)+im*k)*(1-b)+b*np.float32([.80,.90,1.])*lys
# ---------- efterbehandling ----------
@nb.njit(fastmath=True,cache=True)
def _slut(I,G,V,gr,o,ev,maet):
    h,w,_=I.shape
    for i in range(h):
        for j in range(w):
            r=(I[i,j,0]+G[i,j,0])*V[i,j]*ev;g=(I[i,j,1]+G[i,j,1])*V[i,j]*ev;b=(I[i,j,2]+G[i,j,2])*V[i,j]*ev;l=.25*r+.65*g+.10*b;r=max(0.,l+(r-l)*maet);g=max(0.,l+(g-l)*maet);b=max(0.,l+(b-l)*maet);n=gr[i,j]
            for k in range(3):
                x=r if k==0 else g if k==1 else b;x=max(0.,x-.0045);x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=max(0.,min(1.,x));y=x**(1/2.2);y+=n*(.030+.030*(1-abs(2*y-1)));o[i,j,k]=int(max(0.,min(1.,y))*255+.5)
@functools.lru_cache(1)
def _vig(): Y,X=np.mgrid[0:H,0:W].astype(np.float32);d=np.hypot((X/W-.5)*.95,(Y/H-.5)*1.02);return (1-.62*np.clip((d-.30)/.55,0,1)**1.6).astype(np.float32)
@functools.lru_cache(1)
def _kornb(): r=np.random.default_rng(1);return [cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),.75)*1.55 for _ in range(6)]
def slut(img,i=0,ev=1.,maet=1.45,gloed=.16):
    s=cv2.resize(img,(W//4,H//4),interpolation=cv2.INTER_AREA);s=np.clip(s-.55,0,4.);b=(cv2.GaussianBlur(s,(0,0),4)+cv2.GaussianBlur(s,(0,0),16)*.9+cv2.GaussianBlur(s,(0,0),46)*.7)*gloed;b=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR);k=_kornb()[(i*5)%6]
    if i%2: k=k[:,::-1]
    if i%3==1: k=k[::-1]
    o=np.empty((H,W,3),np.uint8);_slut(img.astype(np.float32),b,_vig(),np.ascontiguousarray(k),o,ev,maet);return o

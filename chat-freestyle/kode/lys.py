"""lyspennen, aenderne, teksten og filmen. Alle lysflader er F16 i lineaert lys, tegnet /8 (plus-blanding klipper ved 1)."""
from verden import *
import skia,functools
Q8=8.;VARM=(1.,.66,.30);GUL=(1.,.42,.035);ORA=(1.,.20,.02);HVID=(1.,.86,.66);ROED=(1.,.016,.006);BLAA=(.10,.30,1.);LEDL=(1.,.62,.30)
_inf=lambda w,h:skia.ImageInfo.Make(w,h,skia.kRGBA_F16_ColorType,skia.kPremul_AlphaType,None);PLUS=skia.BlendMode.kPlus;SM=skia.SamplingOptions(skia.FilterMode.kLinear)
def billed(a):
    """float-array (h,w,4), formultipliceret -> skia-billede. Kopieres: MakeRasterData holder ikke selv fast i data"""
    b=np.ascontiguousarray(a.astype(np.float16));h,w=b.shape[:2];return skia.Image.MakeRasterCopy(skia.Pixmap(_inf(w,h),b,w*8))
class Flade:
    def __init__(s,w=W,h=H,sk=1.): s.w,s.h,s.sk=w,h,sk;s.S=skia.Surface.MakeRaster(_inf(w,h));s.c=s.S.getCanvas();s.n=0;s.c.save();s.ryd()
    def ryd(s): s.c.restoreToCount(1);s.c.save();s.c.clear(skia.Color4f(0,0,0,0));s.c.scale(s.sk,s.sk);s.n=0
    def arr(s): s.n=0;return s.S.makeImageSnapshot().toarray(colorType=skia.kRGBA_F16_ColorType,alphaType=skia.kPremul_AlphaType).astype(np.float32)
def pn(col,a=1.,w=0.,plus=True,blur=0.,al=None):
    q=skia.Paint(AntiAlias=True);q.setColor4f(skia.Color4f(max(0.,col[0]*a/Q8),max(0.,col[1]*a/Q8),max(0.,col[2]*a/Q8),1. if al is None else al))
    if w>0: q.setStyle(skia.Paint.kStroke_Style);q.setStrokeWidth(w);q.setStrokeCap(skia.Paint.kRound_Cap);q.setStrokeJoin(skia.Paint.kRound_Join)
    if plus: q.setBlendMode(PLUS)
    if blur>0: q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return q
def hvidt(c,k=.55):
    if c[1]<.18: k*=.05          # roedt lys maa ikke blive lyseroedt
    return tuple(ln(x,y,k) for x,y in zip(c,(1.,.95,.86)))
def sti(P,luk=False):
    p=skia.Path()
    if len(P)<2: return p
    p.addPoly([skia.Point(float(x),float(y)) for x,y in P],luk);return p
# ---------- tegninger: streger i enheder, y opad ----------
def _glat(P,n=14,luk=False):
    """Catmull-Rom gennem punkterne"""
    P=np.asarray(P,float)
    if len(P)<3: return _lige(P)
    Q=np.vstack([P[-1],P,P[0],P[1]]) if luk else np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1],Q[i],Q[i+1],Q[i+2];t=np.linspace(0,1,n,endpoint=False)[:,None];o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(Q[-2][None]);return np.vstack(o)
def _lige(P,luk=False,d=.012):
    P=np.asarray(P,float);P=np.vstack([P,P[:1]]) if luk else P;o=[P[:1]]
    for a,b in zip(P[:-1],P[1:]): n=max(2,int(np.hypot(*(b-a)[:2])/d));o.append(a+(b-a)*np.linspace(0,1,n+1)[1:,None])
    return np.vstack(o)
def bue(cx,cy,rx,ry=None,a0=0,a1=360,n=None):
    ry=rx if ry is None else ry;n=n or max(10,int(abs(a1-a0)/5));a=np.radians(np.linspace(a0,a1,n));return np.stack([cx+rx*np.cos(a),cy+ry*np.sin(a)],-1)
G_=lambda *p,**k:_glat(p,**k);L_=lambda *p,**k:_lige(p,**k)
def rkt(x,y,w,h,r=0.):
    if r<=0: return _lige([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],True)
    return np.vstack([bue(x+w-r,y+r,r,None,-90,0,8),bue(x+w-r,y+h-r,r,None,0,90,8),bue(x+r,y+h-r,r,None,90,180,8),bue(x+r,y+r,r,None,180,270,8),[(x+w-r,y)]])
class Tegn:
    """en lystegning: streger tegnet i raekkefoelge af en lampe. ryst = haandens uro"""
    def __init__(s,*st,ryst=.0035,seed=1,rum=False):
        r=np.random.default_rng(seed);s.st=[];s.s2=[]
        for q in st:
            q=np.asarray(q,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];n=max(6,int(d[-1]/.012));u=np.linspace(0,d[-1],n);p=np.stack([np.interp(u,d,q[:,i]) for i in range(q.shape[1])],-1)
            if ryst>0:
                f=np.arange(n)*.012;w=sum(np.sin(f*k*2*np.pi+r.random(q.shape[1])[:,None]*6.28)*a for k,a in((1.3,1.),(2.9,.6),(6.1,.28)))*ryst;p=p+w.T
            s.st.append(p)
            e=np.zeros_like(p)
            if ryst>0: f=np.arange(n)*.012;e=(sum(np.sin(f*k*2*np.pi+r.random(q.shape[1])[:,None]*6.28)*a for k,a in((.9,1.),(2.3,.5)))*ryst*1.25).T
            s.s2.append(p+e)
        s.L=np.array([len(p) for p in s.st],float);s.tot=s.L.sum()+.25*20*(len(s.st)-1);s.rum=rum
    def dele(s,p,u=0.):
        """de dele, der er tegnet, naar lampen er naaet p (0-1), og starten er forsvundet til u"""
        x=p*s.tot;y=u*s.tot;o=[];s.to=[];hov=None;a=0.
        for q,q2 in zip(s.st,s.s2):
            n=len(q);e=x-a
            if e>0:
                j=int(min(n,math.ceil(e)));i=int(max(0,min(n,y-a)))
                if j-i>=2: o.append(q[i:j]);s.to.append(q2[i:j])
                if 0<e<n: hov=q[min(n-1,int(e))]
            a+=n+5
        return o,hov
# ---------- ænder ----------
AND=os.environ.get('AND',os.path.join(HER,'../and/pak'))
@functools.lru_cache(220)
def _spr(navn,st):
    """udklip -> (alfa sort, D, G, K); st = antal halveringer (skias egne mipmaps gav skaeve pixels ved ulige stoerrelser)"""
    a=np.load(os.path.join(AND,navn+'.npy')).astype(np.float32)/255.;al=a[...,9:10];D=a[...,0:3]**2*2.;G=a[...,3:6]**2*4.;K=a[...,6:9]**2*2.;G=G*(np.clip(G.max(-1,keepdims=True),.02,.8)/.72)**.45*np.where(G.max(-1,keepdims=True)>1.2,1.6,1.)
    m=max(8,int(round(a.shape[0]/2**st)));al,D,G,K=[(cv2.resize(q,(m,m),interpolation=cv2.INTER_AREA) if st else q).reshape(m,m,-1) for q in(al,D,G,K)]
    z=np.zeros_like(al);o=np.zeros_like(D);return billed(np.dstack([o,al])),billed(np.dstack([D*2/Q8,z])),billed(np.dstack([G*2/Q8,z])),billed(np.dstack([K*2/Q8,z]))
HAR=lambda n:n in _HAR
_HAR={f[:-4] for f in os.listdir(AND)}
VINK=dict(hero={10:10,30:30},**{'and':{10:15,34:30,84:30}})
class Lag:
    """et billede under opbygning: lamper, streger og ænder samles, og byg() laver filmbilledet"""
    F=None
    def __init__(s,k):
        if Lag.F is None: Lag.F=dict(bag=Flade(),fr=Flade(),an=Flade(),sp=Flade(W//2,H//2,.5),va=Flade(W//2,H//2,.5))
        s.k=k;s.lys=[];s.F=Lag.F;s.ting=[];s.tm=tid('nat');s.kw={};s.expo=1.;s.slor=0.;s.efter=[];s.tekst=None;s.blm=1.
        for f in s.F.values(): f.ryd()
    def lampe(s,x,y,z,col,st=1.,r=.35): s.lys.append((x,y,z,tuple(c*st for c in col),r))
    def _streg(s,f,p,w,col,a,fin=1.):
        c=f.c;f.n+=1;w=max(w,1.);c.drawPath(p,pn(col,.42*a,w));c.drawPath(p,pn(hvidt(col,.35),1.05*a*fin,w*.40))
        # haanden er ujaevn: nogle steder staar lampen laengere
        q=pn(hvidt(col,.45),1.5*a*fin,w*.62);q.setPathEffect(skia.DashPathEffect.Make([w*7,w*19,w*13,w*31,w*4,w*23],w*11));c.drawPath(p,q)
    def rum(s,P,w=.012,col=VARM,a=1.,bag=True,spejl=True,vand=False,luk=False):
        """en streg gennem rummet, P = (n,3)"""
        P=np.asarray(P,float)
        if not vand and (P[:,1]<-.004).any():      # under vandet kan lyset ikke ses
            o=P[:,1]>=-.004;i=0
            while i<len(P):
                if o[i]:
                    j=i
                    while j<len(P) and o[j]: j+=1
                    if j-i>=2: s.rum(P[i:j],w,col,a,bag,spejl)
                    i=j
                else: i+=1
            return
        q,k=s.k.prn(P);m=k>0
        if m.sum()<2: return
        if not m.all(): q=q[m];k=k[m];luk=False
        b=float(np.median(k))*w
        if vand: s._streg(s.F['va'],sti(q,luk),b,col,a*.8);return
        s._streg(s.F['bag' if bag else 'fr'],sti(q,luk),b,col,a)
        if spejl:
            R=P[m]*np.array([1,-1,1.]);q,k=s.k.prn(R);p=sti(q,luk);f=s.F['sp'];f.n+=1;f.c.drawPath(p,pn(col,1.25*a,max(b*1.5,2.2)))
    def tynd(s,P,w,col,a=.5,bag=True):
        P=np.asarray(P,float);P=P[P[:,1]>=0]
        if len(P)<2: return
        q,k=s.k.prn(P)
        if (k<=0).any(): return
        f=s.F['bag' if bag else 'fr'];f.n+=1;f.c.drawPath(sti(q),pn(hvidt(col,.25),.8*a,max(1.,float(np.median(k))*w)))
    def tegn(s,T,x,y,z,st=1.,p=1.,w=.016,col=VARM,a=1.,u=0.,bag=True,spejl=True,lys=1.,rot=0.,sx=1.,hoved=True,drej=0.,dobbelt=True,flad=False):
        """lystegning T staaende i (x,y,z), 1 tegneenhed = st meter. p = hvor langt lampen er naaet"""
        if p<=0 or a<=0: return
        d,hov=T.dele(min(p,1.),u);c_,s_=math.cos(rot),math.sin(rot);cd,sd=math.cos(drej),math.sin(drej)
        def w3(q):
            q=np.asarray(q,float).reshape(-1,q.shape[-1] if hasattr(q,'shape') else 2);X=q[:,0]*sx;Y=q[:,1];Zz=q[:,2] if q.shape[1]>2 else 0*X;X,Y=X*c_-Y*s_,X*s_+Y*c_
            if flad: return np.stack([x+st*X,0*X+y,z+st*Y],-1)
            return np.stack([x+st*(X*cd+Zz*sd),y+st*Y,z+st*(-X*sd+Zz*cd)],-1)
        for q in d: s.rum(w3(q),w*st,col,a,bag,spejl)
        if dobbelt:
            for q in T.to: s.tynd(w3(q),w*st*.55,col,a*.55,bag)
        if d and lys>0: m=np.vstack([w3(q) for q in d]);b=m.mean(0);s.lampe(b[0],max(b[1],.05),b[2],col,lys*a*min(1.,sum(len(q) for q in d)/T.tot)*st*1.1,.45)
        if hov is not None and hoved: h=w3(hov[None])[0];s.gnist(h[0],h[1],h[2],w*st*3.2,col,a,bag);s.lampe(h[0],h[1],h[2],col,.35*a,.3)
    def gnist(s,x,y,z,r,col=HVID,a=1.,bag=False,spejl=True):
        """selve lampen: et lyspunkt med straaler som i et kamera med lille blaende"""
        px,py,k=s.k.pr(x,y,z)
        if k<=0: return
        r=max(r*k,2.);f=s.F['bag' if bag else 'fr'];f.n+=1;c=f.c;c.drawCircle(px,py,r*.40,pn(hvidt(col,.7),6.*a));c.drawCircle(px,py,r*.75,pn(col,1.1*a,blur=r*.35))
        for i in range(7):
            v=i*math.pi/7+.21;q=r*(4.2 if i%2 else 2.7);p=skia.Path();n=(-math.sin(v)*r*.07,math.cos(v)*r*.07);p.moveTo(px+q*math.cos(v),py+q*math.sin(v));p.lineTo(px+n[0],py+n[1]);p.lineTo(px-q*math.cos(v),py-q*math.sin(v));p.lineTo(px-n[0],py-n[1]);p.close();c.drawPath(p,pn(hvidt(col,.3),1.1*a))
        if spejl:
            px,py,k=s.k.pr(x,-y,z)
            if k>0: s.F['sp'].c.drawCircle(px,py,r*1.3,pn(col,3.*a));s.F['sp'].n+=1
    def anden(s,x,z,st=.42,ret=180.,y=0.,hero=False,g=1.,d=None,kl=.0,dyk=.12,rot=0.,spejl=True,glod=1.,lys=None,a=1.,sq=1.,dybde=0.,navn=None):
        """en badeand. ret = retning i grader (0 = vaek ned ad aaen, 90 = mod hoejre, 180 = mod os). y = hoejde over vandet"""
        k=s.k;q=np.array([x,y+.3*st,z])-k.C;D=math.hypot(q[0],q[2])
        if q@k.w<.12: return
        az=math.degrees(math.atan2(q[0],q[2]));e=math.degrees(math.atan2(-q[1],D));n='hero' if hero else 'and';pt=min(VINK[n],key=lambda v:abs(v-e) if v!=84 else abs(80-e)+8);dv=VINK[n][pt];yw=(180-(ret-az))%360;yi=int(round(yw/dv)*dv)%360
        if f'{n}_{pt:02d}_{yi:03d}' not in _HAR: pt=10;dv=VINK[n][10];yi=int(round(yw/dv)*dv)%360;yi=yi if f'{n}_10_{yi:03d}' in _HAR else (yi+10)%360
        px,py,sc=k.pr(x,y-dyk*st,z);S=1.38*st*sc
        if S<2 or px<-S or px>W+S or py<-S*.4 or py>H+S*1.3: return
        nv=f'{n}_{pt:02d}_{yi:03d}';BS=dict(hero=720).get(n,420 if pt==34 else 300 if pt==84 else 460);sv=int(max(0,min(4,math.floor(math.log2(BS/S)+.15))));im=_spr(nv,sv);im2=_spr(nv,min(4,sv+1)) if spejl else im;cp=math.cos(math.radians(pt));by=.5+.40*cp/1.38;wy=py-dyk*st*sc*cp;d_=max(s.tm[5][0]*2.6,.052 if hero else 0.) if d is None else d;kl=max(kl,.16) if hero else kl
        im1=im
        def m(c,sp=False):
            c.save()
            if sp: vx,vy,_=k.pr(x,0,z);c.translate(px,vy);c.scale(1,-1);c.translate(-px,-vy)
            if k.roll: c.rotate(math.degrees(0)-k.roll,px,wy)
            if y<dyk*st+.02:
                R=S*.5;p=skia.Path();p.addRect(skia.Rect.MakeLTRB(px-R*1.3,py-S*1.4,px+R*1.3,wy+(y*sc)));rx=S*(.30+.10*abs(math.sin(math.radians(yw))));p.addOval(skia.Rect.MakeLTRB(px-rx*1.02,wy+y*sc-rx*math.sin(math.radians(max(pt,6)))*.95,px+rx*1.02,wy+y*sc+rx*math.sin(math.radians(max(pt,6)))*.95));c.clipPath(p,skia.ClipOp.kIntersect,True)
            if rot or sq!=1.: c.translate(px,wy);c.rotate(rot);c.scale(1/math.sqrt(sq),sq);c.translate(-px,-wy)
            im=im2 if sp else im1;r=skia.Rect.MakeXYWH(px-S/2,py-by*S,S,S);qa=skia.Paint();qa.setAlphaf(a)
            if not sp: c.drawImageRect(im[0],r,SM,qa)
            for i,v in((1,d_),(3,kl),(2,g*.60)):
                v=v*a*(.85 if sp else 1.)/2.
                while v>.002: qq=skia.Paint();qq.setBlendMode(PLUS);qq.setAlphaf(min(1.,v));c.drawImageRect(im[i],r,SM,qq);v-=1.
            c.restore()
        if spejl: m(s.F['sp'].c,True);s.F['sp'].n+=1
        s.ting.append((D+dybde,lambda:m(s.F['an'].c)));s.F['an'].n+=1
        if glod>0 and y<.1 and g>.02:
            vx,vy,vk=k.pr(x,0,z);c=s.F['va'].c;s.F['va'].n+=1;fl=max(.10,min(1.,k.y/max(D,.1)))
            for rr,aa in((.60,.30),(1.05,.075),(1.9,.016)):
                R=rr*st*sc;c.save();c.translate(vx,vy+R*fl*.12);c.scale(1,fl);c.drawCircle(0,0,R,pn(LEDL,aa*glod*g*a,blur=R*.42));c.restore()
        s.lampe(x,y+.18*st,z,LEDL,(lys if lys is not None else 1.)*g*a*.16*(st/.42)**2,.22)
    def fyld(s,P,a=.74,dybde=0.):
        q,k=s.k.prn(np.asarray(P,float))
        if (k<=0).any(): return
        D=math.hypot(P[0][0]-s.k.x,P[0][2]-s.k.z);p=sti(q,True);s.F['an'].n+=1;pa=skia.Paint(AntiAlias=True);pa.setColor4f(skia.Color4f(.0006,.0005,.0004,a));s.ting.append((D+dybde,lambda:s.F['an'].c.drawPath(p,pa)))
    def spor(s,P,w,col=GUL,a=1.,n=7):
        """lysspor paa vandet efter noget, der har flyttet sig: P = (m,3) fra nu og bagud i tid, bliver svagere"""
        P=np.asarray(P,float);q,k=s.k.prn(P);m=len(P)
        if (k>0).sum()<3: return
        c=s.F['va'].c;s.F['va'].n+=1;e=np.linspace(0,m-1,n+1).astype(int)
        for i in range(n):
            j=slice(e[i],e[i+1]+1)
            if e[i+1]-e[i]<1 or (k[j]<=0).any(): continue
            f=(1-i/n)**1.5;b=float(k[j].mean())*w;p=sti(q[j]);c.drawPath(p,pn(col,.20*a*f,b*2.6,blur=b*.5));c.drawPath(p,pn(col,.75*a*f,b*.8));c.drawPath(p,pn(hvidt(col,.4),.8*a*f,b*.30))
    def byg(s,t,i,tx=None):
        """alt samles til ét billede i lineaert lys -> 8 bit"""
        for _,f in sorted(s.ting,key=lambda q:-q[0]): f()
        lt=s.lys[:];ly=sorted(lt,key=lambda l:-sum(l[3]))
        if len(ly)>22:   # mange smaa lamper slaas sammen
            r=ly[21:];v=np.array([sum(l[3]) for l in r]);m=np.array([l[:3] for l in r]);b=(m*v[:,None]).sum(0)/max(v.sum(),1e-9);ly=ly[:21]+[(b[0],b[1],b[2],tuple(np.array([l[3] for l in r]).sum(0)*.8),.9)]
        I,wm,rx,ry,fr,y0=sted(s.k,t,ly,s.tm,**s.kw);Fl=s.F;B=np.zeros((H,W,3),np.float32)
        if tx is not None:
            T_,ty=tx;h=T_.shape[0]
        if y0<H:
            if Fl['va'].n:
                v=cv2.resize(Fl['va'].arr()[...,:3],(W,H),interpolation=cv2.INTER_LINEAR)*Q8;I+=v*wm[...,None]
            sp=Fl['sp'].arr()[...,:3]*Q8 if Fl['sp'].n else np.zeros((H//2,W//2,3),np.float32)
            if tx is not None:
                hz=s.k.horisont()/2;t2=cv2.resize(T_[...,:3],(W//2,h//2),interpolation=cv2.INTER_AREA)[::-1];a=int(2*hz-(ty+h)/2);b=a+h//2;a0=max(a,0);b0=min(b,H//2)
                if b0>a0: sp[a0:b0]+=t2[a0-a:b0-a]*(.85*getattr(s,'txsp',1.))
            if sp.max()>1e-4:
                g=cv2.GaussianBlur(sp,(3,0) if 0 else (0,0),sigmaX=1.3,sigmaY=5.);g2=cv2.blur(cv2.blur(sp,(5,75)),(5,75));g=g*.62+g2*.85;Y,X=np.mgrid[y0:H,0:W].astype(np.float32);g=cv2.remap(g,(X+rx[y0:]*1.)*.5,(Y+ry[y0:]*1.)*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);I[y0:]+=g*(fr[y0:]*1.55+.05)[...,None]*wm[y0:,:,None]
        al=None
        if Fl['an'].n: q=Fl['an'].arr();al=q[...,3:];I=I*(1-al)+q[...,:3]*Q8;B+=q[...,:3]*(Q8*.42)
        if Fl['bag'].n:
            q=Fl['bag'].arr()[...,:3]*Q8
            if al is not None: q=q*(1-al)
            I+=q;B+=q
        if Fl['fr'].n: q=Fl['fr'].arr()[...,:3]*Q8;I+=q;B+=q
        for f in s.efter: I,B=f(I,B)
        # skaer (linse) + slor
        b=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);b1=cv2.GaussianBlur(b,(0,0),2.);b2=cv2.GaussianBlur(cv2.resize(b,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),4.);b3=cv2.GaussianBlur(cv2.resize(b,(W//16,H//16),interpolation=cv2.INTER_AREA),(0,0),8.)
        b=cv2.resize(b1,(W//2,H//2))*.20+cv2.resize(b2,(W//2,H//2))*.12*np.array([1.,.84,.64],np.float32)+cv2.resize(b3,(W//2,H//2))*.13*np.array([1.,.72,.44],np.float32);I+=cv2.resize(b,(W,H))*s.blm
        return I*s.expo
def lagtekst(I,tx):
    if tx is None: return I
    T_,ty=tx;h=T_.shape[0];y1=ty+h;m=cv2.GaussianBlur(cv2.resize(T_[...,3],(W//8,h//8),interpolation=cv2.INTER_AREA),(0,0),5.5);I[ty:y1]*=(1-.62*cv2.resize(np.clip(m*1.6,0,1),(W,h)))[...,None];I[ty:y1]=I[ty:y1]*(1-q_(T_))+T_[...,:3];b=cv2.GaussianBlur(cv2.resize(T_[...,:3],(W//4,h//4),interpolation=cv2.INTER_AREA),(0,0),7.,borderType=cv2.BORDER_CONSTANT);I[ty:y1]+=cv2.resize(b,(W,h))*.12;return I
def q_(T_): return np.clip(T_[...,3:],0,1)*.86
# ---------- film ----------
def _korn():
    p=os.path.join(HER,'korn.npy')
    if not os.path.exists(p):
        r=np.random.default_rng(9);a=[]
        for i in range(6): n=r.standard_normal((H+64,W+64)).astype(np.float32);b=cv2.GaussianBlur(n,(0,0),.75);b/=b.std();c=cv2.GaussianBlur(n[::-1],(0,0),1.7);c/=c.std();q=b*.78+c*.62;a.append((q/q.std()*30+128).clip(0,255).astype(np.uint8))
        np.save(p,np.stack(a))
    return np.load(p,mmap_mode='r')
KORN=_korn();_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);VIG=(1-.34*np.clip(((_xx/W-.5)**2*1.5+(_yy/H-.5)**2*1.25)*2.0,0,1)**1.15)[...,None].astype(np.float32)
@nb.njit(cache=True,fastmath=True)
def _film(I,V,K,o,oy,ox,ks,LUT):
    H,W,_=I.shape
    for j in range(H):
        for i in range(W):
            v=V[j,i,0]*1023/2.2*.5;n=(float(K[j+oy,i+ox])-128.)/30.;q0=0.
            for c in range(3):
                x=I[j,i,c]*v;x=LUT[int(min(max(x,0.),1023.))]+(LUT[int(min(max(x,0.)+1,1023.))]-LUT[int(min(max(x,0.),1023.))])*(x-math.floor(x) if x<1023 else 0.);o[j,i,c]=x;q0+=x*(.30 if c==0 else .55 if c==1 else .15)
            g=n*ks*(.30+2.4*q0*(1-q0)+.10*(1-q0))
            for c in range(3): x=o[j,i,c]+g*(1. if c<2 else .9);o[j,i,c]=min(1.,max(0.,x))
_e=np.arange(1024)/1023*2.2*2;_f=1-np.exp(-_e*3.1);_f=np.clip(_f,0,1)**(1/2.2);_f=_f*.68+.32*(_f*_f*(3-2*_f));LUTF=(.012+.988*_f).astype(np.float32)
_o=np.empty((H,W,3),np.float32)
def film(I,i,ks=.028):
    """filmkurve, korn (nyt hvert billede) og moerke hjoerner -> uint8 RGB"""
    r=np.random.default_rng(i*7+3);_film(I,VIG,KORN[i%6],_o,int(r.integers(0,64)),int(r.integers(0,64)),ks,LUTF);return (_o*255+.5).astype(np.uint8)

"""LYSET PAA MUREN. Vaeggen er et aegte materiale. S = det, solen giver, A = det, himlen giver i skyggen. V = hvor meget sol der naar frem (vindue x palme x haender x tings skygger).
Et billede er L = A*himmel + S*sol*V, teksten er sort maling paa muren, og fremkald() er kameraet."""
import os,sys,functools
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from lys import *
from stil import *
from profil import hoved,profil
R_=functools.lru_cache
ACC=f32(hxl('#e03559'));SORT=f32((.007,.0065,.008))
SOL=(-.62,-.52,.60)
# ------------------------------------------------ vaegge
@R_(16)
def vaeg(navn,gang,sol=SOL,lys=.66,maet=.35,buk=1.,dx=0.,dy=0.,rot=0.,tone=(1,1,1),kant=.0):
    M=Mat(navn,gang,dx=dx,dy=dy,rot=rot,buk=buk);f=M.farve;g=f.mean(2,keepdims=True);f=g+(f-g)*maet;f=f/np.median(f,axis=(0,1))*lys*f32(tone);f=np.clip(f,0,.92).astype(f32)
    l=np.array(sol,float);l/=np.linalg.norm(l);nl=np.clip((M.n@f32(l))/l[2],0,2.4);return (f*nl[...,None]*(.45+.55*M.ao[...,None])).astype(f32),(f*(.25+.75*M.ao[...,None])).astype(f32)
def himmel(v=1.,h=.78,op=1.05,ned=.86):
    """lyset i skyggen: lidt staerkere ved vinduet"""
    x,y=gitter();return ((v+(h-v)*x/W)*(op+(ned-op)*y/H))[...,None].astype(f32)
HIM=himmel()
# ------------------------------------------------ hvor solen naar frem
def gobo(tegn_,s=8.,sk=4,bund=0.,farve=False):
    """tegn_(c, hvid) tegner i fuld stoerrelse; giver et sloeret 0-1-billede"""
    S=skia.Surface(W//sk,H//sk);c=S.getCanvas();c.clear(skia.Color4f(bund,bund,bund,1).toColor());c.scale(1/sk,1/sk);tegn_(c);a=S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3 if farve else 1].astype(f32)/255;a=a if farve else a[...,0];a=cv2.GaussianBlur(a,(0,0),max(.45,s/sk));return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
def P(k=1.,**kw): v=int(round(255*k));return skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(v,v,v),**kw)
def rude_sti(M,u0,v0,u1,v1):
    p=skia.Path();q=[M@np.array([u,v,1.]) for u,v in((u0,v0),(u1,v0),(u1,v1),(u0,v1))];p.moveTo(*q[0][:2]);[p.lineTo(*z[:2]) for z in q[1:]];p.close();return p
def skraa(x,y,b,h,vip=-9.,sk=.16):
    """vinduets lys paa muren: et skraat parallelogram. (x,y) = midten"""
    a=np.radians(vip);return np.array([[b*np.cos(a),h*sk,x-b*np.cos(a)/2-h*sk/2],[b*np.sin(a),h,y-b*np.sin(a)/2-h/2]])
def vindue(x=540,y=960,b=960,h=1750,kol=2,rk=3,spr=.035,vip=-9.,sk=.14,s=8.):
    M=skraa(x,y,b,h,vip,sk)
    def f(c):
        for i in range(kol):
            for j in range(rk): c.drawPath(rude_sti(M,i/kol+spr/2,j/rk+spr*b/h/2,(i+1)/kol-spr/2,(j+1)/rk-spr*b/h/2),P())
    return gobo(f,s)
vindue_=R_(24)(vindue)
def palmeblad(c,x,y,L,v,boej,seed=0,tyk=1.,t=0.,k=0.):
    """et palmeblad: ribbe og smalle flige. v = retning i grader, boej = hvor meget det haenger"""
    r=np.random.default_rng(seed);n=30;u=np.linspace(0,1,n+1);a=np.radians(v)+np.radians(boej)*u**1.4+.05*np.sin(1.7*t+seed)*u+.02*np.sin(4.1*t+2*seed)*u;xs=x+np.concatenate([[0],np.cumsum(np.cos(a[:-1])*L/n)]);ys=y+np.concatenate([[0],np.cumsum(np.sin(a[:-1])*L/n)]);p=skia.Path();p.moveTo(xs[0],ys[0]);[p.lineTo(a_,b_) for a_,b_ in zip(xs[1:],ys[1:])];c.drawPath(p,P(k,Style=skia.Paint.kStroke_Style,StrokeWidth=.020*L*tyk))
    p=skia.Path()
    for i in range(3,n+1):
        for sd in(-1,1):
            l=L*.36*np.sin(np.pi*(.10+.86*u[i])**.85)**.8*(1+r.normal(0,.07));w=.030*L*tyk*(1-.45*u[i]);q=a[i]+sd*np.radians(58-26*u[i]+r.normal(0,4))+.05*np.sin(2.3*t+i*.6+seed)*(.5+u[i]);dx,dy=np.cos(q),np.sin(q);hx,hy=-dy,dx;x0,y0=xs[i],ys[i];mx,my=x0+dx*l*.45,y0+dy*l*.45;ex,ey=x0+dx*l,y0+dy*l+l*.10;p.moveTo(x0,y0);p.quadTo(mx+hx*w,my+hy*w,ex,ey);p.quadTo(mx-hx*w,my-hy*w,x0,y0)
    c.drawPath(p,P(k))
def palme(t,blade,s=13.,sk=4):
    def f(c):
        for b in blade: palmeblad(c,*b,t=t)
    return gobo(f,s,sk,1.)
def persienne(t,aaben=1.,n=17,vip=-5.,s=6.,y0=0.,b=1.):
    """aaben 0-1"""
    d=2300/n
    def f(c):
        c.translate(540,960);c.rotate(vip)
        for i in range(n+1): h=d*(.04+.62*aaben)*b;c.drawRect(skia.Rect.MakeXYWH(-900,-1150+i*d+y0%d-h/2,1800,h),P())
    return gobo(f,s)
def loevlys(t,seed=3,n=150,s=9.,fart=1.,tae=1.):
    """solen gennem et trae: runde pletter, der vugger"""
    r=np.random.default_rng(seed);X,Y=r.uniform(-60,1140,n),r.uniform(-60,1980,n);R=r.gamma(4.,14,n)+16;f1,f2=r.uniform(.5,1.4,n),r.uniform(0,6.28,n);A=r.uniform(.35,1.,n)
    S=skia.Surface(W//4,H//4);c=S.getCanvas();c.clear(0xFF000000);c.scale(.25,.25)
    for i in range(n): p=P(A[i]*.75*tae);p.setBlendMode(skia.BlendMode.kPlus);c.drawOval(skia.Rect.MakeXYWH(X[i]+26*fart*np.sin(f1[i]*t+f2[i])-R[i],Y[i]+13*fart*np.sin(1.3*f1[i]*t+2*f2[i])-R[i]*1.15,2*R[i],2.3*R[i]),p)
    a=S.toarray()[...,0].astype(f32)/255;return cv2.resize(cv2.GaussianBlur(a,(0,0),s/4),(W,H),interpolation=cv2.INTER_CUBIC)
def vandlys(t,skala=1.,skarp=1.):
    """solens net gennem vand"""
    w,h=270,480;y,x=np.mgrid[0:h,0:w].astype(f32);p=np.stack([x,y])/w*6.283*skala-250.;i=p.copy();c=np.ones((h,w),f32);q=.0055
    for n in range(5): tt=t*(1-3.5/(n+1));i=p+np.stack([np.cos(tt-i[0])+np.sin(tt+i[1]),np.sin(tt-i[1])+np.cos(tt+i[0])]);c+=1/np.sqrt((p[0]/(np.sin(i[0]+tt)/q))**2+(p[1]/(np.cos(i[1]+tt)/q))**2+1e-12)
    c/=5;c=1.17-c**1.4;c=np.abs(c)**(8*skarp);return cv2.resize(cv2.GaussianBlur(np.clip(c,0,1.6),(0,0),.8),(W,H),interpolation=cv2.INTER_CUBIC)
def flyt(V,dx=0.,dy=0.,rot=0.,sk=1.,kant=0.):
    if abs(dx)<.01 and abs(dy)<.01 and abs(rot)<1e-4 and abs(sk-1)<1e-4: return V
    M=cv2.getRotationMatrix2D((540,960),rot,sk);M[:,2]+=(dx,dy);return cv2.warpAffine(V,M.astype(f32),(W,H),flags=cv2.INTER_LINEAR,borderValue=kant)
# ------------------------------------------------ haendernes skygger
def skygge(L,s0=2.6,s1=15.,sk=.5,langt=1.25,kun=False,tilbage=False,styrke=1.):
    """L = liste af haender fra stil.py. Fingrene er taet paa muren og skarpe (s0), armen er laengere ude og bloed (s1). Giver lyset, der er tilbage"""
    w,h=int(W*sk),int(H*sk);X,Y=gitter(w,h);V=np.ones((h,w),f32)
    for a,s,x,y,st,rx,ry,rz,sp_ in L:
        Q=a.stil(s)
        T_=a.T
        if kun: T_=a.T[((Q[:,1]>-.01)|(np.hypot(Q[:,0],Q[:,1])<.17))[a.T].all(1)]
        q=paa(Q,x*sk,y*sk,st*sk,rx,ry,rz,sp_)
        if q[:,0].max()<-20 or q[:,0].min()>w+20 or q[:,1].max()<-20 or q[:,1].min()>h+20: continue
        m,_,_=omrids(q,T_,w,h,2);fd=paa(np.array([[0,1.,0]]),0,0,1,rx,0,rz,sp_)[0,:2];g=np.clip(.10-((X-x*sk)*fd[0]+(Y-y*sk)*fd[1])/(st*sk*langt),0,1);A=cv2.GaussianBlur(m,(0,0),max(.4,s0*sk))
        if s1>s0: B=cv2.GaussianBlur(m,(0,0),s1*sk);A=A*(1-g)+B*g
        V*=1-A*styrke
    return cv2.resize(V,(W,H),interpolation=cv2.INTER_LINEAR)
def flade_skygge(q,T,s=3.,sk=.5):
    w,h=int(W*sk),int(H*sk);q=q*sk;m,_,_=omrids(q,T,w,h,2);return cv2.resize(1-cv2.GaussianBlur(m,(0,0),max(.4,s*sk)),(W,H),interpolation=cv2.INTER_LINEAR)
def frem(a,b,k):
    """glid mellem to haandopstillinger (samme arm)"""
    return (a[0],bland(a[1],b[1],k))+tuple(mix(p_,q_,k) for p_,q_ in zip(a[2:8],b[2:8]))+(a[8],)
def nogle(t,K):
    """K = [(tid, vaerdi eller haand, blod)] -> glat bevaegelse"""
    if t<=K[0][0]: return K[0][1]
    for (a,x,*_),(b,y,*e) in zip(K,K[1:]):
        if t<b:
            k=d_(t,a,b);k=(e[0] if e else blod)(k);return frem(x,y,k) if isinstance(x,tuple) and len(x)==9 else (np.array(x,float)*(1-k)+np.array(y,float)*k if np.ndim(x) else x*(1-k)+y*k)
    return K[-1][1]
# ------------------------------------------------ hvide glaserede fliser og andre flader ud fra en hoejde
def af_hoejde(Hj,al,sol=SOL,ao=None,s=1.2,glans=0.):
    """hoejdekort -> (S,A) som vaeg()"""
    Hj=cv2.GaussianBlur(Hj.astype(f32),(0,0),s);nx,ny=-cv2.Sobel(Hj,cv2.CV_32F,1,0,ksize=3)/8,-cv2.Sobel(Hj,cv2.CV_32F,0,1,ksize=3)/8;nz=1/np.sqrt(nx*nx+ny*ny+1);l=np.array(sol,float);l=l/np.linalg.norm(l);nl=np.clip((nx*l[0]+ny*l[1]+l[2])*nz/l[2],0,2.4);S=al*nl[...,None]
    if glans: x,y=gitter(Hj.shape[1],Hj.shape[0]);h=l+[0,0,1];h=h/np.linalg.norm(h);sp=np.clip((nx*h[0]+ny*h[1]+h[2])*nz,0,1)**70;S=S+(glans*sp)[...,None]
    o=np.ones(Hj.shape,f32) if ao is None else ao;return (S*(.5+.5*o)[...,None]).astype(f32),(al*(.2+.8*o)[...,None]*(.84+.16*np.clip(.5-2.*ny,0,1))[...,None]).astype(f32)
@R_(4)
def fliser(n=5,lys=.68,seed=2,forskudt=False):
    b=W/n;x,y=gitter();r=np.random.default_rng(seed);j=np.floor(y/b).astype(int);xx=x+(b/2 if forskudt else 0)*(j%2);i=np.floor(xx/b).astype(int);u,v=xx-(i+.5)*b,y-(j+.5)*b;q=b/2-4.;R=9.;dx,dy=np.abs(u)-q+R,np.abs(v)-q+R;d=np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-R;T=r.normal(0,1,(int(H/b)+3,n+3,3));t=T[j,i];k=np.clip(-d/9.,0,1);k=k*(2-k);Hj=9*k+(t[...,0]*u+t[...,1]*v)*.006*k+1.2*(stoej(W,H,260,seed,2)-.5);al=np.where(d<0,lys*(1+.022*t[...,2]),.40);al=cv2.GaussianBlur(al.astype(f32),(0,0),.8);ao=1-.55*np.exp(-(np.maximum(d,-20)/5.)**2);return af_hoejde(Hj,al[...,None]*f32((1,.992,.975)),ao=ao.astype(f32),s=1.,glans=.10)
# ------------------------------------------------ rigtige ting paa muren
class Bil:
    """en ting paa muren som lag: farve (lineaer), alfa og hoejde over muren"""
def paa_mur(S,A,V,F,a,x,y,hoejde=10.,skarp=None,sol=SOL,moerk=1.,glans=None):
    """laegger en ting paa muren. F = farve (h,w,3) lineaert, a = alfa. Tingen faar murens lys og kaster sin egen skygge"""
    h,w=a.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));dx,dy=-sol[0]/sol[2]*hoejde,-sol[1]/sol[2]*hoejde;s=skarp or max(1.5,hoejde*.16);m=int(3*s+max(abs(dx),abs(dy))+4);xa,ya,xb,yb=max(0,x0-m),max(0,y0-m),min(W,x0+w+m),min(H,y0+h+m)
    if xb<=xa or yb<=ya: return
    M=np.zeros((yb-ya,xb-xa),f32);u0,v0,u1,v1=max(x0,xa),max(y0,ya),min(x0+w,xb),min(y0+h,yb)
    if u1>u0 and v1>v0: M[v0-ya:v1-ya,u0-xa:u1-xa]=a[v0-y0:v1-y0,u0-x0:u1-x0]
    q=cv2.warpAffine(M,f32([[1,0,dx],[0,1,dy]]),(M.shape[1],M.shape[0]));q=bloed(q,s);V[ya:yb,xa:xb]*=(1-moerk*q*(1-M)) if V.ndim==2 else (1-moerk*q*(1-M))[...,None]
    A[ya:yb,xa:xb]*=(1-.45*bloed(M,max(4,hoejde*.8))*(1-M))[...,None]
    if u1>u0 and v1>v0:
        k=a[v0-y0:v1-y0,u0-x0:u1-x0,None];f=F[v0-y0:v1-y0,u0-x0:u1-x0];S[v0:v1,u0:u1]=S[v0:v1,u0:u1]*(1-k)+f*k;A[v0:v1,u0:u1]=A[v0:v1,u0:u1]*(1-k)+f*k
# ------------------------------------------------ teksten: sort maling paa muren. Hvert ord kommer som en uskarp skygge og bliver skarpt
def tekst(L,linjer,t,falm=.16,lysfarve=None,venter=.085,dx=0,dy=0,styrke=1.):
    h,w=L.shape[:2]
    for q in linjer:
        falm=getattr(q,'falm',falm);hj=getattr(q,'hoej',1.)
        if t<q.fra-.02 or t>q.til+falm: continue
        ve=1-blod(d_(t,q.til,q.til+falm));x=q.x-q.b/2 if q.venstre is None else q.venstre
        for i,(o,t0) in enumerate(q.ord):
            b=bredde(o,q.st,q.font,q.sp);k=ud(d_(t,t0-.045,t0+.105));fr=venter*d_(t,q.fra,q.fra+.18)*(q.venter>0);al=mix(fr,1.,k)*ve*styrke;fv=f32(q.f.get(o,SORT));fv=SORT if k<=0 else fv;sl=(1-k)*q.st*.17*(k>0)+(1-ve)*q.st*.13;ox,oy=((1-k)*q.st*.20,(1-k)*q.st*.16) if k>0 else (0,0);sk=1+(.07*(1-k) if k>0 else 0)+.05*(1-ve)
            if al>.004:
                a,_,P_,bund=_ordlag(o,float(round(q.st,2)),i,q.skaev,q.font,q.sp);hh,ww=a.shape;cx,cy=x+b/2+ox+dx,q.y-q.st*.38*hj+oy+dy;M=f32([[sk,0,cx-sk*ww/2],[0,sk*hj,cy-sk*hj*(bund-q.st*.38)]]);m=int(q.st*.7*hj)+16;x0,y0,x1,y1=max(0,int(cx-sk*ww/2)-m),max(0,int(cy-sk*hh/2)-m),min(w,int(cx+sk*ww/2)+m),min(h,int(cy+sk*hh/2)+m)
                if x1>x0 and y1>y0:
                    M[:,2]-=(x0,y0);Q=cv2.warpAffine(a,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);Q=bloed(Q,sl) if sl>.35 else Q;Q=Q*(1-.05*_papir()[(y0+7)%200:(y0+7)%200+(y1-y0),40:40+(x1-x0)]);U=L[y0:y1,x0:x1];z=(Q*al)[...,None]
                    if lysfarve is None: U*=1-z*(1-fv)
                    else: U+=z*f32(lysfarve if fv is SORT or np.allclose(fv,SORT) else fv*3.2)*.9
            x+=b+q.mellem
    return L
from lys import _ordlag,_papir
def L_(*rk,y=150,til=9.,**kw): return stak(y,*[dict(dict(til=til),**r) for r in rk],**kw)

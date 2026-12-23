"""faelles for scenerne: kamera, fald, tekstblokke, overlaeg paa kort og overgange"""
from art2 import *
from art2 import _til
from kort import _saet,_varp,_strimler,_o1,_o4,_plus,_skyg,_korn
O=[[(q.upper(),round(v,3)) for q,v in zip(l['ord'],l['t'])] for l in json.load(open(K+'ord.json'))['linjer']]
LUK=.5/FPS
def w_(l,a,b=None): return O[l][a:b] if b is not None else [O[l][a]]
def cam(t,x=0.,y=0.,z=1.4,pit=87.,rul=0.,S=(),dr=.030,t0=0.,uro=1.,slag=1.,f=1500.): return kam_(t,x+dr*(t-t0),y,z,pit,0.,rul,f,S,uro,slag)
def isen(k,t,lys=None,grund=.12,ox=0.,oy=0.,bob=26,f=None,slor=0,**q):
    I=is_(k,t,lys or [(k.C[0],k.C[1]+.05,.90,1.35)],grund,ox,oy,bob,f,**{**dict(spejl=.16),**q});return cv2.blur(I,(int(slor)|1,1)) if slor>2 else I
def ud_(d,tau): return 1-math.exp(-d/tau)
def fald(t,T,x,y,rot=0.,fra=.20,z0=1.0,dx=0.,dy=0.,dr=22.,vip=16.,z=0.,hop=.018):
    """et kort smaekker ned i isen paa tiden T -> (Pose, sl) eller None"""
    d=t-T
    if d<-fra: return None
    if d<0:
        q=(d+fra)/fra;u=1-q*q;v=-2*q/fra*LUK;return Pose(x+dx*u,y+dy*u,z+z0*u,rot+dr*u,vip*u,vip*.6*u),(dx*v,dy*v,z0*v,dr*v,vip*v,vip*.6*v)
    e=math.exp(-d/.075);return Pose(x,y,z+hop*abs(math.sin(d*26))*e,rot-dr*.10*e*math.sin(d*38),vip*.10*e*math.sin(d*30)),None
def smaek(I,kam,tx,t,T,x,y,h,rot=0.,ly=1.,bag=None,al=1.,stoev_=1.,**k):
    lk={q:k.pop(q) for q in('glans','holo','skyg') if q in k};p=fald(t,T,x,y,rot,**k)
    if p is None: return False
    if stoev_ and 0<=t-T<.7: w=h*tx.kw/tx.kh;[stoev(I,kam,t,T,x+sx*w*.5,y+sy*h*.5,int(46*stoev_),int(T*97+sx*3+sy)%997,.7,w*.25 if sx==0 else .04,.55,None,.0024) for sx,sy in((0,1),(0,-1),(-1,0),(1,0))]
    laeg(I,kam,tx,p[0],h,ly,al,bag=bag,sl=p[1],**lk);return True
def kM(kam,po,h,k):
    """kortpixel (0..kw, 0..kh) -> skaerm, for et fladt kort"""
    w=h*k.kw/k.kh;e=np.array([-.5,.5]);P=po.pkt(h,w,e,e)[0];Q=skaerm(kam,P);Q=Q if po.akse=='v' else np.swapaxes(Q,0,1);return cv2.getPerspectiveTransform(np.float32([[0,0],[k.kw,0],[k.kw,k.kh],[0,k.kh]]),np.float32([Q[1,0],Q[1,1],Q[0,1],Q[0,0]])).astype(float)
def paa(I,M,tx,x,y,h,rot=0.,farve=None,al=1.,mode='over',cap_=None,sx=1.):
    """laeg tx paa kortet: midte (x,y) i kortpixel, hoejde h"""
    k=h/(cap_ or getattr(tx,'cap',None) or tx.h);a=math.radians(rot);c,s=math.cos(a)*k,math.sin(a)*k;cx,cy=getattr(tx,'cx',tx.w/2),getattr(tx,'cy',tx.h/2);tx.paa(I,M@np.array([[c*sx,-s,x-c*sx*cx+s*cy],[s*sx,c,y-s*sx*cx-c*cy],[0,0,1.]]),farve,al,mode)
class Sk:
    """skia-lag i skaermpixel (eller en plan) oven paa det lineaere billede"""
    def __init__(s): s.S=skia.Surface(W,H);s.c=s.S.getCanvas();s.c.clear(0)
    def plan(s,M): s.c.setMatrix(skia.Matrix.MakeAll(*[float(v) for v in M.ravel()]))
    def ud(s,I,ly=1.,al=1.,skyg=0.,dx=6,dy=10,bl=7.):
        a=rgba(s.S)
        if skyg>0: m=cv2.GaussianBlur(cv2.resize(a[...,3],(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),bl/2);m=cv2.resize(m,(W,H));m=cv2.warpAffine(m,np.float32([[1,0,dx],[0,1,dy]]),(W,H));_skyg(I,m,skyg*al)
        _o4(I,a,float(al),ly,ly,ly);return I
# ---------- tekst ----------
def tb(I,t,fra,til,R,ind=.07,**k):
    """en tekstblok: staar fra 'fra' til 'til'. ord foer deres tid staar svagt"""
    if t<fra-.02 or t>til+ind: return
    u=lin(t,til,til+ind);R=[tuple(r)+(None,)*(5-len(r))+((fra+.05,) if len(r)<6 else ()) for r in R];tekst(I,t,R,dy=k.pop('dy',0.)-70*u*u,al=(1-u)*k.pop('al',1.),**k)
# ---------- slor ----------
def kblur(im,dx,dy):
    n=int(max(abs(dx),abs(dy)))
    return im if n<3 else cv2.blur(im,((n|1),1) if abs(dx)>=abs(dy) else (1,(n|1)),borderType=cv2.BORDER_REFLECT)
def zblur(img,st,n=9,cx=.5,cy=.5):
    if st<.004: return img
    h,w=img.shape[:2];s=cv2.resize(img,(w//2,h//2),interpolation=cv2.INTER_AREA)
    def om(s,st,n):
        o=np.zeros_like(s)
        for i in range(n): k=1+st*i/n;M=np.float32([[k,0,(1-k)*cx*w/2],[0,k,(1-k)*cy*h/2]]);o+=cv2.warpAffine(s,M,(w//2,h//2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        return o/n
    s=om(s,st,n);m=min(10,int(round(st*h/4/n/1.8)))
    if m>1: s=om(s,st/n,m)
    return cv2.resize(s,(w,h),interpolation=cv2.INTER_LINEAR)
def zoom(im,z,cx=.5,cy=.5,rot=0.,dx=0.,dy=0.,kant=cv2.BORDER_REFLECT): M=cv2.getRotationMatrix2D((cx*W,cy*H),rot,z);M[:,2]+=(dx,dy);return cv2.warpAffine(im,M.astype(np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=kant)
@functools.lru_cache(1)
def _g(): Y,X=np.mgrid[0:H,0:W].astype(np.float32);return X,Y
# ---------- overgange: f(A,B,p) ----------
def ov_rotor(A,B,p):
    """rotorblade fejer det nye billede frem"""
    X,Y=_g();a=np.degrees(np.arctan2(Y-H*.50,X-W*.5));q=(a-p*340)%90;br=np.clip(p*1.15-.02,0,1)*92;m=np.clip((br-q)/7,0,1);k=np.exp(-((q-br)/6.)**2)*(.0 if p>=.98 else 1)+np.exp(-(q/4.5)**2)*(1 if .02<p<.98 else 0);r=np.hypot(X-W*.5,Y-H*.5);z=1+.05*(1-p);B=zoom(B,z,rot=-8*(1-p)**2) if p<.95 else B;o=A*(1-m[...,None])+B*m[...,None];return o*(1-.86*np.clip(k,0,1)[...,None])
def ov_hul(A,B,p,cx=.5,cy=.55,s=1.):
    """et klip gennem billedet: hullet vokser med hvid papirkant"""
    X,Y=_g();r=eio(p)**1.15*1750*s;n=_til(stoej(1024,60,33,3),H,W);R=np.hypot(X-cx*W,Y-cy*H)+(n-.5)*10;m=np.clip(r-R,0,1);k=np.clip(1-np.abs(R-r-9)/9,0,1)*min(1,p*12);sk=np.exp(-np.clip(r-R,0,None)/42)*m;B=zoom(B,1+.12*(1-p),cx,cy);o=A*(1-m[...,None])+B*(m*(1-.75*sk))[...,None];return o*(1-k[...,None])+k[...,None]*np.float32([.62,.66,.70])
@nb.njit(fastmath=True,cache=True)
def _git(A,B,o,p,nx,ny,D):
    h,w,_=A.shape;cw=w/nx;ch=h/ny
    for i in range(h):
        gy=min(ny-1,int(i/ch));v=(i/ch-gy)
        for j in range(w):
            gx=min(nx-1,int(j/cw));u=j/cw-gx;q=min(1.,max(0.,(p-D[gy,gx]*.55)/.45));q=q*q*(3-2*q);th=q*math.pi;c=math.cos(th);ac=max(1e-3,abs(c));pe=1+.22*math.sin(th)*(u-.5)*2;s=(u-.5)/ac;t=(v-.5)*pe
            if 0<q<1:
                e=.985
                if abs(s)>.5 or abs(t)>.5: o[i,j,0]=.004;o[i,j,1]=.006;o[i,j,2]=.009;continue
            x=(gx+.5+s)*cw;y=(gy+.5+t)*ch;x=min(w-1.,max(0.,x));y=min(h-1.,max(0.,y));xi=min(w-2,int(x));yi=min(h-2,int(y));fx=x-xi;fy=y-yi;l=.45+.55*ac+(.55*math.sin(th) if c<0 else 0.)*ac
            if q<=0 or q>=1: l=1.
            for k in range(3):
                if c>0: z=(A[yi,xi,k]*(1-fx)+A[yi,xi+1,k]*fx)*(1-fy)+(A[yi+1,xi,k]*(1-fx)+A[yi+1,xi+1,k]*fx)*fy
                else: z=(B[yi,xi,k]*(1-fx)+B[yi,xi+1,k]*fx)*(1-fy)+(B[yi+1,xi,k]*(1-fx)+B[yi+1,xi+1,k]*fx)*fy
                o[i,j,k]=z*l
def ov_gitter(A,B,p,nx=5,ny=8,vej=1):
    """skaermen er et gitter af smaa kort, der vendes i en boelge"""
    D=np.array([[((x if vej>0 else nx-1-x)/(nx-1)*.62+y/(ny-1)*.38) for x in range(nx)] for y in range(ny)]);o=np.empty_like(A);_git(np.ascontiguousarray(A),np.ascontiguousarray(B),o,float(p),nx,ny,D);return o
def ov_zoom(A,B,p,cx=.5,cy=.4,z=5.):
    """ind gennem billedet"""
    if p<.5: q=(p/.5)**2;return zblur(zoom(A,1+(z-1)*q,cx,cy),.55*q,9,cx,cy)
    q=1-(p-.5)/.5;q=q*q;a=zblur(zoom(B,1+.9*q),.45*q);return a
def ov_flip(A,B,p,vej=1):
    """hele billedet er et kort, der vendes om den lodrette akse"""
    q=eio(p);th=q*math.pi;c,s=math.cos(th),math.sin(th);S=A if c>0 else B;hw,hh=W/2,H/2;f=2600.;o=np.zeros_like(A)+np.float32([.004,.006,.009]);P=[]
    for x,y in((-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh)): X=x*abs(c)*(1);Z=x*s*vej*(1 if c>0 else -1);k=f/(f+Z+300*s);P.append((hw+X*k,hh+y*k))
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32(P));a=cv2.warpPerspective(S,M,(W,H),flags=cv2.INTER_LINEAR);m=cv2.warpPerspective(np.ones((H,W),np.float32),M,(W,H));l=.40+.60*abs(c);return o*(1-m[...,None])+a*l
def ov_ring(A,B,p,cx=.5,cy=.62):
    """lydboelge: en ring, der loeber ud og skubber billedet"""
    X,Y=_g();r=p**1.3*1900;R=np.hypot(X-cx*W,Y-cy*H);e=np.exp(-((R-r)/70)**2);d=e*46;ux,uy=(X-cx*W)/(R+1),(Y-cy*H)/(R+1);a=cv2.remap(A,X-ux*d,Y-uy*d,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);b=cv2.remap(B,X-ux*d,Y-uy*d,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);m=np.clip((r-R)/16+.5,0,1)[...,None];return a*(1-m)+b*m+(np.exp(-((R-r)/11)**2)*.8*(1-p))[...,None]*np.float32([.6,.8,1.])
@functools.lru_cache(4)
def _rivlin(seed=3): r=np.random.default_rng(seed);y=np.arange(H);n=cv2.GaussianBlur(r.normal(0,1,(1,H)).astype(np.float32),(0,0),60)[0]*160+cv2.GaussianBlur(r.normal(0,1,(1,H)).astype(np.float32),(0,0),9)[0]*22+cv2.GaussianBlur(r.normal(0,1,(1,H)).astype(np.float32),(0,0),1.5)[0]*4;return (n-n.mean()+W*.5+(y-H/2)*.10).astype(np.float32),np.abs(cv2.GaussianBlur(r.normal(0,1,(1,H)).astype(np.float32),(0,0),7)[0]*60+18).astype(np.float32)
def ov_riv(A,B,p,seed=3):
    """billedet rives midt over, og de to halvdele falder fra hinanden"""
    X,Y=_g();L,fb=_rivlin(seed);q=eio(lin(p,0,1));top=lin(p,0,.35);rv=np.clip((top*1.12-Y/H)/.06,0,1);o=B*(.45+.55*q)
    for s in(-1,1):
        g=s*(X-L[:,None]);m=np.clip(g+.5,0,1);u=np.clip((fb[:,None]*(1. if s>0 else .3)-g)/2,0,1)*rv;a=A*(1-u[...,None])+u[...,None]*np.float32([.58,.62,.66]);M=cv2.getRotationMatrix2D((W/2+s*W*.4,H*1.15),-s*(2*top+20*q*q),1.);M[:,2]+=(s*(10*top+920*q*q),260*q*q);M=M.astype(np.float32);sk=cv2.warpAffine(cv2.resize(m,(W//4,H//4)),(M*np.float32([[1,1,.25],[1,1,.25]])),(W//4,H//4));sk=cv2.resize(cv2.GaussianBlur(sk,(0,0),7),(W,H));o=o*(1-.55*sk*lin(p,0,.2))[...,None];o=cv2.warpAffine(a*m[...,None],M,(W,H),flags=cv2.INTER_LINEAR)+o*(1-cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR))[...,None]
    return o
def ov_bland(A,B,p,n=13):
    """kortblanding: baandene glider ud til hver sin side"""
    o=B*(.35+.65*eio(p));bh=H/n;S=np.zeros((H,W),np.float32)
    for i in range(n):
        q=lin(p,.30*i/n,.62+.38*i/n);q=q*q*(3-2*q);d=int(round((1 if i%2 else -1)*q*(W+60)));y0,y1=int(i*bh),int((i+1)*bh);v=abs(6*(lin(p,.30*i/n,.62+.38*i/n))*(1-lin(p,.30*i/n,.62+.38*i/n)))*70
        if abs(d)>=W: continue
        r=A[y0:y1];r=cv2.blur(r,(int(v)|1,1)) if v>3 else r;x0,x1=max(0,d),min(W,W+d)
        if q>0: o[y1:min(H,y1+16),x0:x1]*=.45;e=x1 if d<0 else x0;a,b=max(0,e-26),min(W,e+26);o[y0:y1,a:b]*=.55
        o[y0:y1,x0:x1]=r[:,x0-d:x1-d]
        if q>0: o[y0:y0+3,x0:x1]=o[y0:y0+3,x0:x1]*.5+.35
    return o
def ov_strim(A,B,p,n=18):
    """makulator: billedet skaeres i lodrette strimler, der falder"""
    o=B*(.40+.60*eio(p));bw=W/n;r=np.random.default_rng(9);D=r.random(n)
    for i in range(n):
        u=lin(p,.42*D[i],.60+.40*D[i]);q=u*u;x0,x1=int(i*bw),int((i+1)*bw);dy=int(q*(H+120));g=int(6*math.sin(i*2.1)*u*3);v=int(u*150)
        if dy>=H: continue
        s=A[:H-dy,x0:x1];s=cv2.blur(s,(1,v|1)) if v>3 else s;a,b=max(0,x0+g),min(W,x1+g);s=s[:,a-x0-g:b-x0-g]
        o[dy:H,a:b]=s*(1-.25*u);o[dy:H,max(0,b-1):min(W,b+7)]*=.55;o[dy:H,a:a+2]=o[dy:H,a:a+2]*.6+.20
        if dy>0: o[max(0,dy-4):dy,a:b]=.55
    return o
def ov_op(A,B,p,vej=1):
    """kameraet hopper lodret (vej 1: opad)"""
    k=4*p**3 if p<.5 else 1-4*(1-p)**3;v=12*p*p if p<.5 else 12*(1-p)**2;d=int(round(vej*k*H));o=np.empty_like(A)
    if d>=0: o[d:]=A[:H-d];o[:d]=B[H-d:]
    else: o[:H+d]=A[-d:];o[H+d:]=B[:-d]
    return kblur(o,0,v*H*.05)
def ov_skub(A,B,p):
    """tackling: det nye billede hamrer ind fra hoejre og skubber det gamle ud"""
    q=lin(p,0,.62);x=int(W*(1-q*q));u=lin(p,.62,1);o=np.empty_like(A);v=int(q*W*.06) if q<1 else 0
    if x>=W: return A
    a=A[:,W-x:] if x>0 else A[:,:0];a=cv2.resize(A,(max(1,x),H),interpolation=cv2.INTER_LINEAR) if x>8 else a
    if x>8: o[:,:x]=a
    elif x>0: o[:,:x]=B[:,:x]
    o[:,x:]=B[:,:W-x];o=kblur(o,v,0)
    if u>0: s=math.exp(-u*3.2)*math.cos(u*17);o=zoom(o,1.03,dx=-34*s,rot=.8*s)
    return o
def ov_blad(A,B,p,n=5):
    """siderne bladres hen over skaermen fra hoejre mod venstre"""
    o=B if p>.2 else B.copy();o=B.copy();X=np.arange(W,dtype=np.float32)
    for i in range(n-1,-1,-1):
        q=lin(p,i*.13,.44+i*.13);q=q*q*(3-2*q)
        if q>=1: continue
        S=A if i==0 else np.ones_like(A)*np.float32([.012,.030,.095])*(.8+.5*(i%2)) if i<n else B;x=W*(1-q);bl=W*.42*math.sin(q*math.pi)+1      # folden staar i x; bag folden ses arkets bagside
        f=S if i==0 else S;l=np.clip(1-np.exp(-np.abs(X-x)/90)*.55,0,1);m=(X<x)[None,:,None];o=np.where(m,f*l[None,:,None],o*np.clip(1-np.exp(-np.clip(X-x-bl,0,None)/60)*.6*(X>x),0,1)[None,:,None]);b=(X>=x)&(X<x+bl)
        if q>0: g=(.55+.45*np.sin((X-x)/bl*math.pi))[None,:,None]*np.float32([.10,.17,.34]);o=np.where(b[None,:,None],g,o)
    return o
def ov_fold(A,B,p,n=4):
    """B er et landkort, der foldes ud oven paa A"""
    q=eio(p)*.97+.03;sx=.62+.38*eo(lin(p,0,.55));o=A*(1-.55*lin(p,0,.8));bh=H/n;y=H/2-q*H/2;e=(1-q)*110;f=lambda x:W/2+(x-W/2)*sx;sk=np.zeros((H,W),np.float32);y0,y1=int(max(0,y+30)),int(min(H,y+q*H+70));sk[y0:y1,int(max(0,f(0)-10)):int(min(W,f(W)+46))]=1.;o*=(1-.75*cv2.GaussianBlur(cv2.resize(sk,(W//4,H//4)),(0,0),7).repeat(4,0).repeat(4,1)[...,None])
    for i in range(n):
        y1=y+bh*q;a,b=(0,e) if i%2 else (e,0);M=cv2.getPerspectiveTransform(np.float32([[0,i*bh],[W,i*bh],[W,(i+1)*bh],[0,(i+1)*bh]]),np.float32([[f(a),y],[f(W-a),y],[f(W-b),y1],[f(b),y1]]));m=cv2.warpPerspective(np.pad(np.ones((int(bh),W),np.float32),((int(i*bh),H-int(i*bh)-int(bh)),(0,0))),M,(W,H));o=o*(1-m[...,None])+cv2.warpPerspective(B*(1-(.60 if i%2 else .10)*(1-q)),M,(W,H))*m[...,None];y=y1
    return o

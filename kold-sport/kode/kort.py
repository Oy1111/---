"""kort-motoren: kort i papir, plast og folie, der ligger, falder, vendes, boejes og rives i stykker paa isen (set oppefra)"""
import json
from sted import *
from sted import _o1,_o4,_plus,_skyg,_korn,_xy60,_op,_net,_xy,_cos
import sted
N=1657;TOT=N/FPS;T4=TOT/26;SL=T4/4;NED=.644                                                      # takt, slag, foerste 1-slag i videoen
sted.BEAT=SL
def fase(t,b=SL): return (t-NED)%b
sted.puls=lambda t,b=SL,d=.13: math.exp(-fase(t,b)/d)
puls=sted.puls
FT.update(caveat='caveat-700',marker='permanent-marker-400',cour='courier-prime-700',bask='libre-baskerville-700',bask4='libre-baskerville-400',tech='share-tech-mono-400',fred='fredoka-700',dafoe='mr-dafoe-400',elite='special-elite-400',inter='inter-900',inter6='inter-600',mono='space-mono-700')
KW,KH,MG=1000,1400,20
HV=(.955,.965,.975);SO=(.055,.06,.07);BL=(.0,.33,1.);IS=(.62,.84,1.);GR=(.50,.53,.57);RD=(.90,.03,.05)          # sRGB til skia
# ---------- skia-hjaelp ----------
def rekt(c,x,y,w,h,f,a=1.,r=0.,st=0.):
    p=P_(f,a,st);R=skia.Rect.MakeXYWH(x,y,w,h)
    c.drawRoundRect(R,r,r,p) if r else c.drawRect(R,p)
def cirk(c,x,y,r,f,a=1.,st=0.): c.drawCircle(x,y,r,P_(f,a,st))
def lin_(c,x,y,x2,y2,f,st=4.,a=1.,rund=False,streg=None):
    p=P_(f,a,st)
    if rund: p.setStrokeCap(skia.Paint.kRound_Cap)
    if streg: p.setPathEffect(skia.DashPathEffect.Make(list(streg),0))
    c.drawLine(x,y,x2,y2,p)
def sti(P,luk=True):
    q=skia.Path();q.moveTo(*P[0])
    for p in P[1:]:
        if len(p)==2: q.lineTo(*p)
        elif len(p)==4: q.quadTo(*p)
        else: q.cubicTo(*p)
    if luk: q.close()
    return q
def form(c,P,f,a=1.,st=0.,luk=True,rund=False,skyg=None):
    p=P_(f,a,st)
    if rund: p.setStrokeJoin(skia.Paint.kRound_Join);p.setStrokeCap(skia.Paint.kRound_Cap)
    q=sti(P,luk) if isinstance(P,list) else P
    if skyg: s=P_((0,0,0),skyg[3]);s.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,skyg[2]));c.save();c.translate(skyg[0],skyg[1]);c.drawPath(q,s);c.restore()
    c.drawPath(q,p)
def tk(c,t,x,y,n,s,f=SO,a=1.,just=0,sp=0.,maxw=None):
    """tekst; y er bundlinjen"""
    if maxw:
        b=bred(t,n,s,sp)
        if b>maxw: s=s*maxw/b
    skriv(c,t,x,y,n,s,P_(f,a),sp,just);return s
def grad(x0,y0,x1,y1,F,P=None): return skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[skia.Color4f(*f[:3],f[3] if len(f)>3 else 1.).toColor() for f in F],P)
def rgrad(x,y,r,F,P=None): return skia.GradientShader.MakeRadial(skia.Point(x,y),r,[skia.Color4f(*f[:3],f[3] if len(f)>3 else 1.).toColor() for f in F],P)
def fyld(c,x,y,w,h,sh,r=0.):
    p=skia.Paint(AntiAlias=True);p.setShader(sh);R=skia.Rect.MakeXYWH(x,y,w,h);c.drawRoundRect(R,r,r,p)
@functools.lru_cache(40)
def bil(n,gam=1.,lo=0.,hi=.9,farve=None,spejl=False,rim=0.):
    """sort-hvidt udklip som skia-billede. farve: duoton (sRGB) for de lyse toner"""
    a=cv2.imread(f'{K}cut/{n}.png',-1);al=np.clip((a[:,:,3].astype(np.float32)/255-.06)/.88,0,1);g=cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)/255;g=np.power(np.clip((g-lo)/(hi-lo),0,1),gam)
    if rim: b=cv2.GaussianBlur(al,(0,0),a.shape[0]*.004);g=np.clip(g+rim*np.clip(al-b,0,1),0,1)
    ys,xs=np.where(al>.05);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;g,al=g[y0:y1,x0:x1],al[y0:y1,x0:x1];f=np.float32(farve or (.985,.99,1.));o=np.dstack([g[...,None]*f,al]);o=np.clip(o*255,0,255).astype(np.uint8)
    if spejl: o=o[:,::-1]
    return skia.Image.fromarray(np.ascontiguousarray(o),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType)
def sbil(c,im,x,y,w=None,h=None,a=1.,mode=None):
    """tegn billede med midten i x,y"""
    k=(w/im.width()) if w else h/im.height();p=skia.Paint(AntiAlias=True,Alphaf=a)
    if mode: p.setBlendMode(mode)
    c.drawImageRect(im,skia.Rect.MakeXYWH(x-im.width()*k/2,y-im.height()*k/2,im.width()*k,im.height()*k),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),p)
def _til(n,h,w): return np.tile(n,(h//n.shape[0]+1,w//n.shape[1]+1))[:h,:w]
# ---------- kortet som ting ----------
def kort(f,w=KW,h=KH,r=44,slid=.5,seed=1,holo=None,papir=.5,klip=None,kant=True,mg=MG):
    """f(canvas) tegner forsiden i pixel (0,0)-(w,h). holo: f(canvas), hvor folien er (alpha). klip: egen omridsform (skia.Path)"""
    S=skia.Surface(int(w+2*mg),int(h+2*mg));c=S.getCanvas();c.clear(0);c.translate(mg,mg);c.save()
    if klip is not None: c.clipPath(klip,skia.ClipOp.kIntersect,True)
    else: c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(w,h),r,r),skia.ClipOp.kIntersect,True)
    f(c);c.restore();a=rgba(S);al=a[...,3];hh,ww=al.shape;g=_til(stoej(1024,2.6,seed%5+40,2),hh,ww);b=_til(stoej(1024,300,seed%7+50,4),hh,ww);m=1+papir*(.10*(g-.5)+.10*(b-.5));a[...,:3]*=m[...,None]
    if slid>0:
        d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,3);n=_til(stoej(1024,16,seed%9+60,3),hh,ww);n2=_til(stoej(1024,150,seed%9+70,2),hh,ww);e=np.clip(slid*(13*n**3*(.35+n2)+1.4)-d,0,1)*al;a[...,:3]=a[...,:3]*(1-e[...,None])+np.float32([.72,.75,.78])*e[...,None]
    if kant:
        b=cv2.GaussianBlur(al,(0,0),1.5);gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3);q=(gx+gy)*.42;a[...,:3]=a[...,:3]*(1-np.clip(-q,0,.7)[...,None])+np.clip(q,0,1)[...,None]*al[...,None]*.30
    t=Tx(a);t.kh,t.kw,t.mg=h,w,mg
    if holo is not None:
        S=skia.Surface(int(w+2*mg)//2,int(h+2*mg)//2);c=S.getCanvas();c.clear(0);c.scale(.5,.5);c.translate(mg,mg);holo(c);x=alfa(S);x=x*cv2.resize(al,(x.shape[1],x.shape[0]),interpolation=cv2.INTER_AREA);t.holo=x.astype(np.float32)
    return t
@functools.lru_cache(4)
def foliekort(h=740,w=540,seed=4,n=420):
    """'cracked ice'-folie: skarpe felter med hver sin vinkel"""
    from scipy.spatial import cKDTree
    r=np.random.default_rng(seed);P=r.random((n,2))*(w+80,h+80)-40;Y,X=np.mgrid[0:h,0:w].astype(np.float32);A=r.random(n)*np.pi;q=np.stack([X,Y],-1).reshape(-1,2);D,I=cKDTree(P).query(q,2);d=(D[:,1]-D[:,0]).reshape(h,w);I=I[:,0].reshape(h,w);return r.random(n).astype(np.float32)[I],r.normal(0,1,n).astype(np.float32)[I],r.normal(0,1,n).astype(np.float32)[I],np.exp(-(d/1.6)**2).astype(np.float32)
@nb.njit(fastmath=True,cache=True)
def _holo(m,f,a,b,k,U,V,s,o):
    h,w=m.shape;H1,W1=f.shape;g0,g1=U.shape
    for i in range(h):
        y=i*(g0-1)/max(1,h-1);yi=min(g0-2,int(y));fy=y-yi;ii=min(H1-1,int(i*H1/h))
        for j in range(w):
            q=m[i,j]
            if q<=.003: o[i,j,0]=0;o[i,j,1]=0;o[i,j,2]=0;continue
            x=j*(g1-1)/max(1,w-1);xi=min(g1-2,int(x));fx=x-xi;u=(U[yi,xi]*(1-fx)+U[yi,xi+1]*fx)*(1-fy)+(U[yi+1,xi]*(1-fx)+U[yi+1,xi+1]*fx)*fy;v=(V[yi,xi]*(1-fx)+V[yi,xi+1]*fx)*(1-fy)+(V[yi+1,xi]*(1-fx)+V[yi+1,xi+1]*fx)*fy;jj=min(W1-1,int(j*W1/w))
            p=u*(1.7+.55*a[ii,jj])+v*(1.1+.55*b[ii,jj])+f[ii,jj]*1.0;c=math.cos(6.2832*p);c=max(0.,c)**5;h_=.5+.5*math.cos(6.2832*(u*.9+v*.6+f[ii,jj]*.45+.2));e=k[ii,jj]
            z=q*s*(c*.95+.05+e*.22);o[i,j,0]=z*(.10+.62*h_*h_);o[i,j,1]=z*(.34+.52*h_);o[i,j,2]=z*1.05
# ---------- stilling i rummet ----------
Lr=np.array([-.40,.60,1.]);Lr=Lr/np.linalg.norm(Lr)
def _R(rot,vx,vy):
    a,b,g=[math.radians(q) for q in(rot,vx,vy)];return np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1.]])@np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])@np.array([[math.cos(g),0,math.sin(g)],[0,1,0],[-math.sin(g),0,math.cos(g)]])
def _kurve(L,boej,s):
    if abs(boej)<1e-4: return s,np.zeros_like(s),np.zeros_like(s)
    k=boej/L;th=s*k;return np.sin(th)/k,(1-np.cos(th))/k,th
@functools.lru_cache(8)
def _hårrids(): a=.45*_til(_g_('Scratches003'),672,480)+.75;return a.astype(np.float32)
def _g_(n):
    from ism import _g
    a=_g(n);a=np.clip((a-np.median(a))/(np.percentile(a,99.6)-np.median(a)+1e-6),0,1);return cv2.resize(a.astype(np.float32),(1024,1024),interpolation=cv2.INTER_AREA)
class Pose:
    """stilling: midte (x,y,z), drejning rot, vip vx (om vandret akse) og vy (om lodret), boejning; (px,py) er drejepunktet som andel af kortet (-.5...5)"""
    def __init__(s,x=0.,y=0.,z=0.,rot=0.,vx=0.,vy=0.,boej=0.,akse='v',px=0.,py=0.): s.v=np.array([x,y,z,rot,vx,vy,boej],float);s.akse=akse;s.p=(px,py)
    def plus(s,d,q): o=Pose(akse=s.akse,px=s.p[0],py=s.p[1]);o.v=s.v+np.array(d,float)*q;return o
    def pkt(s,h,w,S,U):
        """S: langs boejeaksen (-.5...5), U: paa tvaers -> verdenspunkter og normaler"""
        x,y,z,rot,vx,vy,bo=s.v;L,B=(h,w) if s.akse=='v' else (w,h);a,q,th=_kurve(L,bo,np.asarray(S)*L);A,Uu=np.meshgrid(a,np.asarray(U)*B,indexing='ij');Q=np.broadcast_to(q[:,None],A.shape);T=np.broadcast_to(th[:,None],A.shape)
        P=np.stack([Uu,A,Q],-1) if s.akse=='v' else np.stack([A,Uu,Q],-1);Nn=np.stack([0*T,-np.sin(T),np.cos(T)],-1) if s.akse=='v' else np.stack([-np.sin(T),0*T,np.cos(T)],-1);R=_R(rot,vx,vy);P=P-np.array([s.p[0]*w,s.p[1]*h,0]);return P@R.T+np.array([x,y,z]),Nn@R.T
def skaerm(kam,P): q=(P-kam.C)@kam.M.T;return q[...,:2]/np.maximum(1e-3,q[...,2:])
def _strimler(kam,tx,po,h,n):
    """-> [(teksturhjoerner, skaermhjoerner, verdenspkt, normal)]"""
    k=h/tx.kh;w=tx.kw*k;g=tx.mg*k;hh,ww=h+2*g,w+2*g;S=np.linspace(-.5,.5,n+1);v=po.akse=='v';sc=(hh/h if v else ww/w,ww/w if v else hh/h);P,Nn=po.pkt(h,w,S*sc[0],np.array([-.5,.5])*sc[1]);Q=skaerm(kam,P);o=[]
    for i in range(n):
        if v: y0,y1=tx.h*(.5-S[i]),tx.h*(.5-S[i+1]);T=[[0,y1],[tx.w,y1],[tx.w,y0],[0,y0]];I=[(i+1,0),(i+1,1),(i,1),(i,0)]
        else: x0,x1=tx.w*(.5+S[i]),tx.w*(.5+S[i+1]);T=[[x0,0],[x1,0],[x1,tx.h],[x0,tx.h]];I=[(i,1),(i+1,1),(i+1,0),(i,0)]
        o.append((np.float32(T),np.float32([Q[a] for a in I]),np.array([P[a] for a in I]),(Nn[I[0]]+Nn[I[2]])/2))
    return o
def _varp(tx,T,Q,x0,y0,w,h):
    ar=abs(cv2.contourArea(Q))/max(1.,abs(cv2.contourArea(T)));l=int(np.clip(round(-.5*math.log2(max(ar,1e-9))-.15),0,len(tx.m)-1));k=2.**l;M=cv2.getPerspectiveTransform((T+.5)/k-.5,Q-np.float32([x0,y0]));return cv2.warpPerspective(tx.m[l],M,(w,h),flags=cv2.INTER_LINEAR)
def _glans(kam,tx,po,h,styrke,holo,t=0.):
    """bevaegeligt genskin: to lange lamper spejler sig i lakken, og folien glimter"""
    k=h/tx.kh;w=tx.kw*k;v=po.akse=='v';S=np.linspace(-.5,.5,17);U=np.linspace(-.5,.5,13)
    P,Nn=po.pkt(h,w,S,U) if v else po.pkt(h,w,U,S)
    if v: P,Nn=P[::-1],Nn[::-1]
    else: P,Nn=np.swapaxes(P,0,1)[::-1],np.swapaxes(Nn,0,1)[::-1]
    d=P-kam.C;d/=np.linalg.norm(d,axis=-1,keepdims=True);r=d-2*(d*Nn).sum(-1,keepdims=True)*Nn;z=np.maximum(.12,np.abs(r[...,2]));a=r[...,0]/z;b=r[...,1]/z;u=(a*.90+b*.43).astype(np.float32);vv=(b*.90-a*.43).astype(np.float32);o=None;hh,ww=tx.h//2,tx.w//2
    if styrke>0:
        U2=cv2.resize(u,(240,336),interpolation=cv2.INTER_LINEAR);V2=cv2.resize(vv,(240,336),interpolation=cv2.INTER_LINEAR);G=np.exp(-((U2-.30)/.050)**2)*.9+np.exp(-((U2-.42)/.016)**2)*.5+np.exp(-((U2+.62)/.12)**2)*.8+.055*np.exp(-((U2-.25)/.32)**2);G*=np.exp(-(V2/1.1)**2);R=_hårrids();R=cv2.resize(R,(240,336)) if R.shape!=(336,240) else R;o=(G*R*styrke).astype(np.float32)
    H_=None
    if holo>0 and hasattr(tx,'holo'):
        f=foliekort();m=tx.holo;H_=np.empty(m.shape+(3,),np.float32);_holo(m,*f,u.astype(np.float32),vv.astype(np.float32),float(holo),H_)
    return o,H_
@functools.lru_cache(400)
def _linje(L,a):
    """kerne: et streg-slør paa L px i retning a"""
    r=int(math.ceil(L/2))+1;K_=np.zeros((2*r+1,2*r+1),np.float32);n=int(max(4,L*3))
    for u in np.linspace(-L/2,L/2,n):
        x,y=r+u*math.cos(a),r+u*math.sin(a);i,j=int(x),int(y);fx,fy=x-i,y-j;K_[j,i]+=(1-fx)*(1-fy);K_[j,i+1]+=fx*(1-fy);K_[j+1,i]+=(1-fx)*fy;K_[j+1,i+1]+=fx*fy
    return K_/K_.sum()
def laeg(img,kam,tx,po,h,ly=1.,al=1.,bag=None,skyg=.74,glans=.30,holo=1.,sl=None,ns=None,n=None,spejl=0.,tyk=1.):
    """laeg kortet i billedet. h: kortets hoejde i meter. sl: bevaegelse i lukkertiden (dx,dy,dz,drot,dvx,dvy,dboej)"""
    if al<=.004: return
    bo=abs(po.v[6])>.02 or (sl is not None and abs(sl[6] if len(sl)>6 else 0)>.02);n=n or (14 if bo else 1);D=None
    if sl is not None: D=tuple(sl)+(0,)*(7-len(sl));px=kam.maal(*po.v[:3]);m=math.sqrt(D[0]**2+D[1]**2+(D[2]*.4)**2)*px+(abs(D[3])+abs(D[4])+abs(D[5]))*.0175*h*px*.45;ns=ns or int(np.clip(m/6.5+1,1,22))
    ns=(ns or 1) if D is not None else 1;PO=[po.plus(D,(q+.5)/ns-.5) for q in range(ns)] if ns>1 else [po];LA=[_strimler(kam,tx,p,h,n) for p in PO];Qa=np.concatenate([q[1] for l in LA for q in l]);x0,y0=np.floor(Qa.min(0)).astype(int)-2;x1,y1=np.ceil(Qa.max(0)).astype(int)+3
    # skygge
    if skyg>0:
        for p in(PO if ns<4 else PO[::max(2,ns//6)]):
            C=p.pkt(h,h*tx.kw/tx.kh,np.array([-.5,.5]) ,np.array([-.5,.5]))[0].reshape(-1,3);zz=max(0.,float(C[:,2].mean()));f=1/(len(PO) if ns<4 else len(PO[::2]));k=h/tx.kh;g=1+2*tx.mg/tx.kh
            for blr,st,of in((max(3.,7+zz*170),skyg/(1+1.7*zz),1.),)+(((2.6,.55,.0),) if zz<.02 else ()):
                s=slor2(tx,max(.9,blr*tx.h/4/(h*g*kam.maal(*p.v[:3]))));pad=(s.h-tx.h/4)/2;e=np.array([-.5,.5]);fx,fy=s.w/(tx.w/4)*(1+2*tx.mg/tx.kw),s.h/(tx.h/4)*g;w=h*tx.kw/tx.kh
                c3=p.pkt(h,w,e*(fy if p.akse=='v' else fx),e*(fx if p.akse=='v' else fy))[0];c3=np.array([c3[1,0],c3[1,1],c3[0,1],c3[0,0]]) if p.akse=='v' else np.array([c3[0,1],c3[1,1],c3[1,0],c3[0,0]]);zc=np.maximum(0,c3[:,2])+(.010 if of else .002);S3=np.stack([c3[:,0]-Lr[0]/Lr[2]*zc,c3[:,1]-Lr[1]/Lr[2]*zc,0*zc],1);Q=skaerm(kam,S3).astype(np.float32);M=cv2.getPerspectiveTransform(np.float32([[0,0],[s.w,0],[s.w,s.h],[0,s.h]]),Q);s.paa(img,M,None,st*al*f,'skygge')
    x0,y0,x1,y1=max(0,x0),max(0,y0),min(img.shape[1],x1),min(img.shape[0],y1)
    if x1-x0<2 or y1-y0<2: return
    w_,h_=int(x1-x0),int(y1-y0);LY=np.zeros((h_,w_,4),np.float32);gl=_glans(kam,tx,po,h,glans,holo if al>.3 else 0.)
    for l in LA:
        T_=LY if n==1 and ns==1 else np.zeros_like(LY)
        for T,Q,P3,nn in l:
            e=(Q[1]-Q[0])[0]*(Q[3]-Q[0])[1]-(Q[1]-Q[0])[1]*(Q[3]-Q[0])[0];fr=e>0;tt=tx if fr or bag is None else bag;TT=T
            if tt is bag and not fr: TT=T*np.float32([bag.w/tx.w,bag.h/tx.h]);TT=np.float32([[bag.w-a,b] for a,b in TT])
            N_=nn if nn@(kam.C-P3.mean(0))>0 else -nn;li=max(0.,float(N_@Lr))/Lr[2];li=ly*(.36+.64*min(1.45,li))
            if n==1: X0,Y0,wb,hb=0,0,w_,h_
            else: X0,Y0=np.maximum(0,np.floor(Q.min(0)-(x0,y0)).astype(int)-1);X1,Y1=np.minimum((w_,h_),np.ceil(Q.max(0)-(x0,y0)).astype(int)+2);wb,hb=int(X1-X0),int(Y1-Y0)
            if wb<1 or hb<1: continue
            a=_varp(tt,TT,Q,x0+X0,y0+Y0,wb,hb);a[...,:3]*=li
            if fr and gl[0] is not None: g=cv2.warpPerspective(gl[0],cv2.getPerspectiveTransform(T*np.float32([240/tx.w,336/tx.h]),Q-np.float32([x0+X0,y0+Y0])),(wb,hb),flags=cv2.INTER_LINEAR);a[...,:3]+=(g*a[...,3])[...,None]*np.float32([.92,.97,1.05])*ly
            if fr and gl[1] is not None: g=cv2.warpPerspective(gl[1],cv2.getPerspectiveTransform(T*np.float32([gl[1].shape[1]/tx.w,gl[1].shape[0]/tx.h]),Q-np.float32([x0+X0,y0+Y0])),(wb,hb),flags=cv2.INTER_LINEAR);a[...,:3]+=g*a[...,3:]*ly
            if n==1: T_+=a if ns==1 else a
            else: m=np.zeros((hb,wb),np.uint8);c_=Q.mean(0);q=(Q-c_);q=c_+q*(1+1.2/np.maximum(1.,np.linalg.norm(q,axis=1,keepdims=True)));cv2.fillConvexPoly(m,np.round((q-(x0+X0,y0+Y0))*16).astype(np.int32),1,8,4);R=T_[Y0:Y0+hb,X0:X0+wb];np.copyto(R,a,where=m[...,None]>0)
        if T_ is not LY: LY+=T_/ns
    if ns>1:                                                                                       # udfyld mellemrummet mellem proeverne langs bevaegelsen, saa bogstaver ikke staar dobbelt
        v=(np.concatenate([q[1] for q in LA[-1]]).mean(0)-np.concatenate([q[1] for q in LA[0]]).mean(0))/(ns-1);L_=float(np.hypot(*v))
        if L_>1.6: LY=cv2.filter2D(LY,-1,_linje(round(L_,1),round(math.atan2(v[1],v[0]),2)),borderType=cv2.BORDER_CONSTANT)
    _o4(img[y0:y1,x0:x1],LY,float(al),1.,1.,1.)
# ---------- revne kort ----------
def riv(tx,p0,p1,seed=1,grov=14.,fib=11.):
    """riv kortet langs p0->p1 (andele af kortet, y nedad). -> to stykker med hvid fiberkant"""
    h,w=tx.h,tx.w;Y,X=np.mgrid[0:h,0:w].astype(np.float32);a=np.array(p0)*(tx.kw,tx.kh)+tx.mg;b=np.array(p1)*(tx.kw,tx.kh)+tx.mg;d=(b-a)/np.hypot(*(b-a));s=(X-a[0])*d[1]-(Y-a[1])*d[0];r=np.random.default_rng(seed);n=_til(stoej(1024,90,seed+3,5),h,w)-.5;n2=_til(stoej(1024,26,seed+9,4),h,w)-.5;s=s+n*grov*3.2+n2*grov;fk=(fib*(.35+1.3*_til(stoej(1024,40,seed+5,3),h,w)));o=[]
    for g in(1,-1):
        q=s*g;m=np.clip(q+.5,0,1);u=np.clip((fk*(1. if g>0 else .35)-q)/2.,0,1);c=tx.m[0].copy();gr=.62+.30*_til(stoej(1024,5,seed+7,2),h,w);c[...,:3]=c[...,:3]*(1-u[...,None])+(gr*u*c[...,3])[...,None]*np.float32([.93,.96,1.]);c*=m[...,None];t=Tx(c);t.kh,t.kw,t.mg=tx.kh,tx.kw,tx.mg
        if hasattr(tx,'holo'): t.holo=tx.holo*cv2.resize(m*(1-u),(tx.holo.shape[1],tx.holo.shape[0]),interpolation=cv2.INTER_AREA)
        o.append(t)
    return o
def knus(tx,seed=1,n=16,cx=.5,cy=.45):
    """skaar af et kort som selvstaendige teksturer med eget drejepunkt -> [(tx, px, py, afstand)]"""
    from scipy.spatial import Voronoi
    r=np.random.default_rng(seed);C=np.array([cx*tx.kw,cy*tx.kh])+tx.mg;P=[]
    for i in range(n): a=r.random()*6.28;d=(r.random()**.7)*tx.kh*.75;P.append(C+np.array([math.cos(a),math.sin(a)])*d)
    P=np.array(P);m=9000;V=Voronoi(np.concatenate([P,[[-m,-m],[m,-m],[-m,m],[m,m]]]));o=[]
    for i in range(n):
        g=V.regions[V.point_region[i]]
        if -1 in g or not g: continue
        q=cv2.convexHull(V.vertices[g].astype(np.float32));k,q=cv2.intersectConvexConvex(q,np.float32([[0,0],[tx.w,0],[tx.w,tx.h],[0,tx.h]]))
        if k<500: continue
        q=q.reshape(-1,2);x0,y0=np.maximum(0,np.floor(q.min(0)).astype(int)-2);x1,y1=np.minimum((tx.w,tx.h),np.ceil(q.max(0)).astype(int)+3);ms=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(ms,[((q-(x0,y0))*16).astype(np.int32)],255,cv2.LINE_AA,4);ms=ms.astype(np.float32)/255;d=cv2.distanceTransform((ms>.5).astype(np.uint8),cv2.DIST_L2,3);u=np.clip((4.5-d)/2.5,0,1)*.8;c=tx.m[0][y0:y1,x0:x1]*ms[...,None];c[...,:3]=c[...,:3]*(1-u[...,None])+(u*c[...,3])[...,None]*np.float32([.75,.83,.92]);t=Tx(c);t.kh,t.kw,t.mg=int(y1-y0),int(x1-x0),0;m_=np.array([(x0+x1)/2,(y0+y1)/2]);o.append((t,(m_[0]-tx.w/2)/tx.kh,(tx.h/2-m_[1])/tx.kh,float(np.hypot(*(m_-C))/tx.kh)))
    return o
# ---------- tekst: tykke, udstansede bogstaver ----------
@functools.lru_cache(400)
def bogstav(t,n='sofia'):
    """ordtx + let kantlys, saa bogstaverne ligner udstanset karton"""
    x=ordtx(t,n);a=x.m[0];b=cv2.GaussianBlur(a,(0,0),2.2);gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3);g=_til(stoej(1024,3,44,2),*a.shape);l=(.93+.07*g+np.clip((gx+gy)*.20,-.38,.30))*a;y=Tx(np.dstack([l,l,l,a]));y.__dict__.update({k:v for k,v in x.__dict__.items() if k not in('m','h','w')});return y
def _saet(I,tx,X,Y,k,f,al,rot=0.):
    c,s=math.cos(rot)*k,math.sin(rot)*k;tx.paa(I,np.array([[c,-s,X-c*tx.cx+s*tx.cy],[s,c,Y-s*tx.cx-c*tx.cy],[0,0,1.]]),f,al)
def tekst(img,t,R,dx=0.,dy=0.,mork=False,al=1.):
    """R: [([(ord,tid[,farve])],y,hoejde i px[,maks bredde[,x[,vis fra]]])]. ordene falder paa plads paa deres tid"""
    for r in R:
        W_,y,h=r[:3];mb=r[3] if len(r)>3 and r[3] else 960;xm=r[4] if len(r)>4 and r[4] is not None else 540;vis=r[5] if len(r)>5 else None;T=[bogstav(q[0]) for q in W_];g=.30*h;b=sum(q.br*h for q in T)+g*(len(T)-1)
        if b>mb: f=mb/b;h*=f;g*=f;b=mb
        x=xm-b/2
        for i,(q,tx) in enumerate(zip(W_,T)):
            w=tx.br*h;X,Y=x+w/2+dx,y+dy;x+=w+g;T0=q[1];f=q[2] if len(q)>2 and q[2] else ((.016,.018,.022) if mork else (.86,.90,.94));k=h/tx.cap;F=.14
            if t<T0-F:
                if vis is not None and t>vis: _saet(img,ordtx(q[0]),X,Y,k,(.02,.022,.026) if mork else (.80,.88,.96),.13*al*min(1,(t-vis)/.15))
                continue
            d=t-T0
            if d<0: p=(d+F)/F;z=(1-p*p)*.62;dz=.62*2*p/F/FPS*.5;a=min(1,p*2.6)
            else: z=0.;dz=0.;a=1.
            sq=1-.045*math.exp(-d/.05)*math.cos(d*38) if d>=0 else 1.;kk=k*(1+z)*sq;ro=((i*37%7)-3)*.004*(1+z*10);hh=(z*110+4.5)*min(1.4,h/150+.3)
            s=slor2(tx,max(1.,(5+z*26)/4/k));u=al*a*(.52 if mork else .80);c,q_=math.cos(ro)*kk*4,math.sin(ro)*kk*4;s.paa(img,np.array([[c,-q_,X+hh*.9+3-c*s.cx+q_*s.cy],[q_,c,Y+hh*1.3+5-q_*s.cx-c*s.cy],[0,0,1.]]),None,u/(1+z*1.5),'skygge')
            nn=int(np.clip(dz*max(h*1.1,w*.42)/6+1,1,13));ty=max(2,int(h*.030))
            if nn>1:
                x0,x1,y0,y1=int(max(0,X-w*.95-40)),int(min(W,X+w*.95+40)),int(max(0,Y-h*1.3-40)),int(min(H,Y+h*1.3+40))
                if x1-x0>4 and y1-y0>4:
                    C=img[y0:y1,x0:x1];S=np.zeros_like(C)
                    for m in range(nn): Q=C.copy();_saet(Q,tx,X-x0,Y-y0,kk*(1+dz*((m+.5)/nn-.5)),f,al*a,ro);S+=Q
                    img[y0:y1,x0:x1]=S/nn
            else:
                sd=[v*(.30 if not mork else 1.)+(.10 if mork else 0) for v in f]
                for j in range(ty,0,-1): _saet(img,tx,X+j*.55,Y+j*.95,kk,sd,al*a,ro)
                _saet(img,tx,X,Y,kk,f,al*a,ro)
def T_rystelser(R,st=.8):
    """rystelser til kameraet, hver gang et stort ord lander"""
    return [(q[1],st*(r[2]/210)) for r in R for q in r[0] if r[2]>=120]
# ---------- isen ----------
def is_(kam,t,lys=None,grund=.10,ox=0.,oy=0.,bob=0,f=None,sort=True,**k):
    """is-bund som lineaert billede. f(sted): ekstra tryk i isen"""
    s=Sted(kam,t,sort,ox,oy,bob=bob);s.lys(lys or [(0,.05,.78,1.25)],grund)
    if f: f(s)
    return s.ud(**k)

"""Verdenen i "23 kilo": baandet, kufferten, laagets foer med teksten, vaegtens display, lamperne og sma papirting. Maal i billedets pixel (1080 x 1920)."""
from motor import *
LYS=os.path.join(HER,'..','..'); sys.path[:0]=[LYS,SKI,os.path.join(HER,'..','lyd')]
import lys as LY, tekst
FO=os.path.join(ROD,'foto') if os.path.isdir(os.path.join(ROD,'foto')) else os.path.join(HER,'..','foto')
CREME=lin((.97,.93,.84)); GUL=lin((1.,.76,.10)); HVID=(.93,.93,.92); ROED=(.62,.015,.012)
# ---------- kufferten: store stakke i billedets maal
def _mat(K,navn,y0):
    """daemper blanke kanter, saa aluminium ligner aluminium, og farver foeret som coveret (moerk petroleum)"""
    g=.34 if navn!='vaegt' else .22; l=K.max(-1,keepdims=True); k=np.where(l>g,(g+(1-np.exp(-(l-g)/.55))*.30)/np.maximum(l,1e-4),1.); K=K*k
    if navn.startswith('laag') and int(navn[4:])<95: l=K.max(0).max(-1); m=(1-sm(.20,.34,l))[None,...,None]; K=K*(1-m+m*np.array((.17,.265,.32),f32))
    f=dict(kuf_laag=((.17,.265,.32),398,870),kuf_bund=((.30,.42,.48),1052,1522)).get(navn)
    if f:
        h,w=K.shape[1:3]; Y,X=np.mgrid[0:h,0:w].astype(f32); X=(X+.5)/SK; Y=(Y+.5)/SK+y0; cy=(f[1]+f[2])/2; hy=(f[2]-f[1])/2+(47 if navn=='kuf_laag' else 47); hx=459; d=np.hypot(np.maximum(np.abs(X-540)-(hx-50),0),np.maximum(np.abs(Y-cy)-(hy-50),0))-50; m=(1-sm(-3,1,d))[...,None]; K=K*(1-m+m*np.array(f[0],f32))
    return K.astype(f32)
@functools.lru_cache(None)
def stak(navn,y0,ppc0=36.):
    """(K 6xhxwx3, A, y0) skaleret til SK. y0 = oeverste kant i billedets pixel"""
    d=studie(navn); k=36./float(d['ppc'])*SK; A=d['A'].astype(f32); h,w=A.shape; w2,h2=int(round(w*k)),int(round(h*k)); rs=lambda q:cv2.resize(q.astype(f32),(w2,h2),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR); K=np.stack([rs(q) for q in d['K']]); K=_mat(K,navn,y0); return K,rs(A),int(round(y0*SK))
STAKKE=dict(bund=lambda:stak('kuf_bund',960-36*(-10.6)-23.6*18),laag=lambda:stak('kuf_laag',960-36*9.0-18.8*18),luk=lambda:stak('kuf_luk',960-36*(-10.6)-23.6*18),vaegt=lambda:stak('vaegt',0))
VINK=[18,38,58,76,90,104,122,142,162]
def vinkel(g): return stak('laag%03d'%g,960-19*36)
@njit(cache=True,fastmath=True)
def _stor(K,A,I,S,x0,y0,sk,lx,ly,lh,LC,KC,fald,alfa,tomme):
    n,h,w,_=K.shape; H_,W_=I.shape[:2]
    for y in range(h):
        Y=y+y0
        if Y<0 or Y>=H_: continue
        for x in range(w):
            X=x+x0
            if X<0 or X>=W_: continue
            a=A[y,x]*alfa
            if a<.003: continue
            vx=(lx-(X+.5)/sk)/lh; vy=-(ly-(Y+.5)/sk)/lh; q=1/(1+vx*vx+vy*vy); L=math.sqrt(q); bx=abs(vx)*L*1.414; by=abs(vy)*L*1.414; tp=L-(bx+by)*.7071; tp=tp if tp>.12 else .12; at=q**(fald-.5); ix=1 if vx>0 else 3; iy=2 if vy>0 else 4
            if tomme: ix=3; iy=2
            for c in range(3):
                s=S[Y,X,c]; I[Y,X,c]=I[Y,X,c]*(1-a)+alfa*((K[0,y,x,c]*tp+K[ix,y,x,c]*bx+K[iy,y,x,c]*by)*LC[c]*at*s+K[5,y,x,c]*KC[c]*(.45+.55*s))
def stor(I,q,S,l,dx=0.,dy=0.,a=1.,tomme=False,lys=1.):
    K,A,y0=q; _stor(K,A,I,S,int(round(dx*SK)),y0+int(round(dy*SK)),SK,l.x,l.y,l.h,np.array(l.f,f32)*l.i*lys,np.array(l.kold,f32)*1.05*lys,l.fald,a,tomme)
@functools.lru_cache(None)
def foer():
    """foerets middelfarve midt i laaget: L / foer = lyset paa en hvid flade"""
    K,A,_=STAKKE['laag'](); h,w=A.shape; q=K[5,h//3:h//2,w//3:w*2//3].mean((0,1)); return (q/.92).astype(f32)
# ---------- baandet
@functools.lru_cache(None)
def baand_flade():
    F=Flade(0,0,W,H*1.25,1.); d,n,r=_tex('rubberized_track'); a=_flise(d,F,600,0,0).mean(2,keepdims=True); X,Y=F.felt(); u=np.mod(Y,240.)/240.; rib=1-np.exp(-((u-.5)/.022)**2); a=a/a.mean(); F.alb[:]=(.0125*np.array([.92,1.,1.08],f32))*(.6+.4*a)*(.35+.65*rib[...,None]); q=_flise(n,F,600,0,0)*.35; F.n[:]=q; F.n[...,1]+=.45*np.exp(-((u-.485)/.012)**2)-.45*np.exp(-((u-.515)/.012)**2); F.ru[:]=.62; return F
from motor import _tex,_flise,_lys
def baand(dy,l,S):
    F=baand_flade(); o_=int(round((-dy%(F.h/F.k//240*240))*F.k)); h=int(F.h/F.k//240*240*F.k); ix=(np.arange(BH)+o_)%h; al,n,ru=F.alb[ix],F.n[ix],F.ru[ix]; out=np.empty((BH,BW,3),f32); _lys(al,n,ru,np.zeros_like(al),S,l.x,l.y,l.h,np.array(l.f,f32)*l.i,np.array(l.kold,f32),l.kr[0],l.kr[1],l.fald,1.,0.,0.,1/SK,1/SK,out,l.glans*.6); return out
# ---------- skrift
@functools.lru_cache(None)
def _hoej(navn): q=font(navn,100).getPath(font(navn,100).textToGlyphs('H')[0]).getBounds(); return -q.top()/100
class Ord:
    """en blok tekst: raekker [(l/S, [(ord, tid), ...])] sat paa plads i et felt. masker regnes een gang"""
    def __init__(s,R,x=540,y=636,b=800,h=452,navn='anton',lille=92,stor=330,luft=.20,mel=.23,just=0,skraa=0.):
        L=[]; c=_hoej(navn)
        for k,o_ in R: w1=sum(bred(a,navn,100) for a,_ in o_)/100+mel*(len(o_)-1); L.append([k,o_,min(lille/c if k=='l' else stor/c,b/w1),w1])
        for _ in range(3):
            lf=lambda:sum(max(16,min(L[i][2],L[i+1][2])*c*luft) for i in range(len(L)-1)); tot=sum(q[2]*c for q in L)+lf()
            if tot>h:
                f=h/tot
                for q in L: q[2]*=f if q[0]=='S' or f<.8 else max(f,.94)
        tot=sum(q[2]*c for q in L)+lf(); yy=y-tot/2; s.o=[]; s.t0=min(t for _,o_ in R for _,t in o_)
        for i,(k,o_,S,w1) in enumerate(L):
            yy+=S*c; X=x-w1*S/2
            for a,t in o_: w=bred(a,navn,S); s.o.append((a,t,X,yy,S,w,k)); X+=w+mel*S
            if i<len(L)-1: yy+=max(16,min(S,L[i+1][2])*c*luft)
        s.navn=navn; s.m={}
    def maske(s,i,puf=0.):
        """udsnit (x0,y0,maske) i SK-pixel"""
        k=(i,round(puf,2))
        if k in s.m: return s.m[k]
        a,t,X,Y,S,w,_=s.o[i]; c=_hoej(s.navn); r=int(S*.14+6); x0,y0=int((X-r)*SK),int((Y-S*c-r)*SK); bw,bh=int((w+2*r)*SK)+2,int((S*c+2*r+S*.2)*SK)+2; Su=skia.Surface(bw,bh); q=Su.getCanvas(); q.clear(0); q.translate(-x0,-y0); q.scale(SK,SK); q.translate(X+w/2,Y-S*c/2); q.scale(1+puf,1+puf); q.translate(-(X+w/2),-(Y-S*c/2)); p,_w=sti(a,s.navn,S); p.offset(X,Y); q.drawPath(p,pn((1,1,1))); m=Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(f32)/255
        if len(s.m)>400: s.m.clear()
        s.m[k]=(x0,y0,m); return s.m[k]
def _udsnit(I,x0,y0,m):
    h,w=m.shape; a,b=max(0,-y0),max(0,-x0); c,d=min(h,I.shape[0]-y0),min(w,I.shape[1]-x0)
    if c<=a or d<=b: return None,None
    return I[y0+a:y0+c,x0+b:x0+d],m[a:c,b:d]
def tryk(I,B,t,ud=1e9,farve=CREME,dx=0.,dy=0.,a=1.,vaev=.80,noegle=None,bund=None,emi=0.):
    """trykker blokken B paa det, der er i billedet: farven faar samme lys og samme vaev som stoffet nedenunder"""
    fr=foer() if bund is None else np.array(bund,f32)
    for i,(o_,t0,*_,k) in enumerate(B.o):
        u=sm(-.045,.05,t-t0)*(1-sm(ud-.05,ud,t))*a
        if u<=.004: continue
        x0,y0,m=B.maske(i,.10*(1-ud3((t-t0+.045)/.13)) if t-t0<.09 else 0.); U,m=_udsnit(I,x0+int(round(dx*SK)),y0+int(round(dy*SK)),m)
        if U is None: continue
        f=noegle if (noegle is not None and k=='S') else farve; lys_=U/fr; mid=lys_.mean(2,keepdims=True)*(1-vaev)+vaev*lys_; m=(m*u)[...,None]; gl=.66+.20*puls(t,t0,.10); U[:]=U*(1-m)+m*np.array(f,f32)*(mid*gl+emi)
# ---------- vaegtens display
@functools.lru_cache(64)
def _seg(s,navn,st,sk): f=font(navn,st*sk); w=f.measureText(s); b=int(st*sk*.35)+4; Su=skia.Surface(int(w)+2*b,int(st*sk*1.3)+2*b); c=Su.getCanvas(); c.clear(0); c.drawString(s,b,int(st*sk)+b,f,pn((1,1,1))); return Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(f32)/255,b,w
def lysskrift(I,s,x,y,st,farve,styrke=1.,navn='dseg7',just=0,spoeg=None):
    """selvlysende tal. y = grundlinjen, just -1 venstre 0 midt 1 hoejre"""
    m,b,w=_seg(s,navn,st,SK); x0=int(x*SK-w*{-1:0,0:.5,1:1}[just])-b; y0=int(y*SK)-int(st*SK)-b
    if spoeg:
        g,_,_=_seg(spoeg,navn,st,SK); U,g=_udsnit(I,x0+m.shape[1]-g.shape[1],y0,g)
        if U is not None: U+=g[...,None]*np.array(farve,f32)*.018
    U,q=_udsnit(I,x0,y0,m)
    if U is not None: U+=q[...,None]*np.array(farve,f32)*styrke
AMB=(1.,.42,.035); GROEN=(.10,1.,.22); ROEDL=(1.,.05,.03)
def display(I,l,S,kg=None,tekst_=None,farve=AMB,graense=True,a=1.,hoejre='KG'):
    stor(I,STAKKE['vaegt'](),S,l,lys=.62); q=I[int(140*SK):int(272*SK),int(84*SK):int(996*SK)]; q[:]=q*.10+.0012
    if tekst_ is not None: lysskrift(I,tekst_,540,250,104,farve,1.25*a,'share-tech-mono-400',0)
    elif kg is not None:
        lysskrift(I,'%.1f'%max(0,kg),846,254,92,farve,1.3*a,'dseg7',1,spoeg='88.8'); lysskrift(I,hoejre,862,254,52,farve,.9*a,'inter-900',-1)
        if graense: lysskrift(I,'LIMIT',118,196,33,farve,.75*a,'inter-900',-1); lysskrift(I,'23.0 KG',118,250,46,farve,.95*a,'inter-900',-1)
# ---------- et billede
class Ramme(Billede):
    """kuffert: 'aaben', 'lukket', ('laag', vinkel) eller None. dy = hvor langt den er koert paa baandet"""
    def __init__(s,t,lampe,kuffert='aaben',dy=0.,baand=0.,ryst=(0,0)): super().__init__(t,Kam(W/2-ryst[0],H/2-ryst[1]),lampe); s.kuf,s.dy,s.bd,s.ry=kuffert,dy,baand,ryst; s.tk=[]; s.paa=[]; s.under=[]; s.SM=None; s.mel=[]
    def tekst(s,B,**k): s.tk.append((B,k))
    def byg(s,disp=None):
        l=s.l; S=s._skygger()
        if s.SM is not None: S=S*s.SM
        dx,dy=s.ry[0],s.dy+s.ry[1]
        if s.kuf:                                                                                    # kuffertens egen skygge paa baandet
            q=.125; w,h=int(BW*q),int(BH*q); m=np.zeros((h,w),f32); e=SK*q; y0,y1=((306 if s.kuf!='lukket' else 960)+dy,1606+dy); cv2.rectangle(m,(int((62+dx)*e),int((y0+24)*e)),(int((1032+dx)*e),int((y1+30)*e)),1.,-1); m=cv2.GaussianBlur(m,(0,0),max(.6,26*e)); Sb=S*(1-.86*cv2.resize(m,(BW,BH)))[...,None]
        else: Sb=S
        I=baand(s.bd,l,Sb)
        for f in s.under: f(I,S)
        if s.kuf=='aaben': stor(I,STAKKE['bund'](),S,l,dx,dy); stor(I,STAKKE['laag'](),S,l,dx,dy)
        elif s.kuf=='lukket': stor(I,STAKKE['luk'](),S,l,dx,dy)
        elif s.kuf: g=s.kuf[1]; stor(I,STAKKE['bund'](),S*(1-.75*sm(70,150,g)),l,dx,dy)
        for B,k in s.tk: tryk(I,B,s.t,dx=dx,dy=dy,**k)
        for f in s.paa: f(I,S)
        for i,q in enumerate(s.ting+[None]):
            for j,f in s.mel:
                if j==i: f(I,S)
            if q is not None: s._tegn(I,q)
        if isinstance(s.kuf,tuple): stor(I,vinkel(s.kuf[1]),np.ones_like(S),l,dx,dy,tomme=True)
        if disp is not None: display(I,l,S,**disp)
        return I
    def her(s,f): s.mel.append((len(s.ting),f))                                                       # tegnes mellem to ting: f(I,S)
    # ting der bliver kastet ned i kufferten: rammer praecis paa t0
    def kast(s,T,x,y,sk,rot,t0,ud=None,udv=(1500,0),fra=(0,-160),dz=620,sp=10.,fald=.17,a=1.,**k):
        t=s.t
        if t<t0-fald or (ud is not None and t>ud+.30): return
        z=0.;bl=None;xx,yy,r=x,y,rot;kk=sk
        if t<t0: u=(t-t0+fald)/fald; w=1-u*u; z=dz*w; xx+=fra[0]*w; yy+=fra[1]*w; r+=sp*w; bl=(fra[0]/fald/FPS*.5*u,(fra[1]/fald/FPS*.5)*u-14*u)
        else: q=t-t0; e=math.exp(-q*13); z=26*e*abs(math.sin(q*24)); r+=sp*.22*e*math.cos(q*30); kk=sk*(1+.035*e*math.cos(q*34))
        if ud is not None and t>ud: u=ind3((t-ud)/.30); xx+=udv[0]*u; yy+=udv[1]*u; bl=(udv[0]*u*.18,udv[1]*u*.18); r+=20*u
        s.saet(T,xx+s.ry[0]*0,yy+s.dy,kk,r,z,a,blur=bl,**k)
def lampe(t,x=470,y=560,h=1500,i=1.95,f=(1.,.90,.76),k=(.17,.24,.32),**q): return Lampe(x+46*math.sin(2*pi*t/(8*SLAG)),y+30*math.cos(2*pi*t/(8*SLAG)),h,i,f,k,**q)
def ryst(t,*T,st=16.,d=.09):
    x=y=0.
    for i,t0 in enumerate(T):
        if t>=t0: e=st*math.exp(-(t-t0)/d); x+=e*math.sin((t-t0)*95+i); y+=e*math.cos((t-t0)*81+2*i)
    return x,y
def vaegt(t,Q):
    """Q = [(tid, kg), ...]: tallet springer med et lille udsving"""
    v=Q[0][1]
    for (t0,k) in Q[1:]:
        if t>=t0: v=v+(k-v)*fjed(t-t0+.02,2.6,7.)
    return v
__all__=[n for n in dir() if not n.startswith('__')]

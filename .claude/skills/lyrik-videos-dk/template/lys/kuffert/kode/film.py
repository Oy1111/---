"""23 KILO - D-Block Europe, Central Cee: Overseas. Alt, der bliver sagt, bliver pakket ned i een kuffert paa check-in-vaegten.
python3 film.py ark ud.jpg t t t ...  |  python3 film.py del a b fil.mp4   (SK=.5 giver hurtige proever)"""
from smaa import *
import subprocess
S0=tekst.S0; o=lambda x:x-S0
BL=[Ord(R) for R in tekst.blokke()]; T0=[b.t0 for b in BL]
def _plads(maal=.32):
    """naar naeste linje begynder med det samme, skal det sidste ord stadig kunne ses: det kommer op til .06 s foer, og den naeste linje venter op til .15 s"""
    for i in range(len(BL)-1):
        A,B=BL[i].o,BL[i+1].o; k=max(range(len(A)),key=lambda j:A[j][1]); g=T0[i+1]-A[k][1]
        if g>=maal: continue
        f=[q[1] for q in A if q is not A[k]]; t=max(A[k][1]-min(.06,maal-g),max(f)+.05 if f else 0.); v=min(.15,max(0.,maal-(T0[i+1]-t))); A[k]=(A[k][0],t,*A[k][2:]); T0[i+1]+=v
        BL[i+1].o=[(q[0],max(q[1],T0[i+1]),*q[2:]) for q in B]
_plads()
def bix(t): return max([i for i,x in enumerate(T0) if t>=x-.06] or [0])
# ---------- hjaelpere
@functools.lru_cache(None)
def klem(T,f):
    """tingen set fra siden, mens den vender sig: smallere i x"""
    n=max(4,int(T.w*f)); rs=lambda q:cv2.resize(np.asarray(q,f32),(n,T.h),interpolation=cv2.INTER_AREA); return Ting(np.stack([rs(q) for q in T.K]),rs(T.A),rs(T.Z),T.ppc,T.skygge,alb=None if T.alb is None else rs(T.alb))
@functools.lru_cache(None)
def halvt(T,side):
    h,w=T.A.shape; X,Y=np.meshgrid(np.linspace(-1,1,w),np.linspace(0,9,h)); z=.16*(2*np.abs(np.mod(Y,2)-1)-1); d=(X-z)*w/2; m=np.clip((-d if side==0 else d)+.5,0,1).astype(f32); K=T.K.astype(f32)*(m[None,...,None] if T.K.ndim==4 else m[None]); return Ting(K,T.A*m,T.Z*m,T.ppc,alb=None if T.alb is None else T.alb*m[...,None])
@functools.lru_cache(None)
def malet(T,farve,g=1.):
    """samme ting i en anden farve"""
    K=T.K.astype(f32); l=K.max(-1,keepdims=True)*np.array(farve,f32)*g; return Ting(l,T.A,T.Z,T.ppc)
@functools.lru_cache(1)
def HUS():
    """et lille middelhavshus: hvidkalkede mure, tegltag og blaa vinduer (skillets groenne Monopoly-hus malet om)"""
    T=ting('hus'); K=T.K.astype(f32); h,w=T.A.shape; g=K[0]; vin=cv2.GaussianBlur(((g[...,0]>.55*g[...,1])&(g[...,1]>.25)&(np.mgrid[0:h,0:w][0]>555)).astype(f32),(0,0),1.); m=np.zeros((h*2,w*2),np.uint8)
    cv2.fillPoly(m,[np.array([(353,72),(616,186),(548,632),(284,520),(84,630),(153,186)])*2],255); tag=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(f32)/255; m[:]=0; cv2.fillPoly(m,[np.array([(408,154),(482,156),(506,238),(492,296),(424,266),(400,212)])*2],255); tag=tag*(1-cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(f32)/255)
    Y,X=np.mgrid[0:h,0:w].astype(f32); u=(Y+.30*X)*(X>353-(Y-78)*.16)+(Y-.52*X+300)*(X<=353-(Y-78)*.16); rk=.80+.20*np.abs(np.sin(u*np.pi/26))**.5                                     # raekker af tegl
    F=np.array((.78,.74,.66),f32)*(1-tag[...,None])+np.array((.62,.17,.075),f32)*(tag*rk)[...,None]; F=F*(1-vin[...,None])+np.array((.035,.13,.24),f32)*vin[...,None]
    l=K.max(-1,keepdims=True); l=l*(1-.55*vin[...,None]); return Ting(l*F*1.75,T.A,T.Z,T.ppc)
def tg(T): return ting(T) if isinstance(T,str) else T
class R(Ramme):
    def ned(s,T,x,y,b,rot,t0,**k): T=tg(T); s.kast(T,x,y,b/T.w,rot,t0,**k)
    def lig(s,T,x,y,b,rot=0.,z=0.,**k): T=tg(T); s.saet(T,x,y+s.dy,b/T.w,rot,z,**k)
    def ord(s,i0=None,**k):
        i=bix(s.t)
        ud=T0[i+1]-.05 if i+1<len(BL) else 1e9
        s.tekst(BL[i],ud=min(ud,BL[i].o[-1][1]+1.7),**k)
def felt(): 
    if not hasattr(felt,'q'): felt.q=np.meshgrid((np.arange(BW,dtype=f32)+.5)/SK,(np.arange(BH,dtype=f32)+.5)/SK)
    return felt.q
def plet(x,y,r,bl=.5):
    X,Y=felt(); return 1-sm(r*(1-bl),r*(1+bl),np.hypot(X-x,(Y-y)))
def zoom(I,z,cx=540,cy=1100,rot=0.,dx=0,dy=0):
    M=cv2.getRotationMatrix2D((cx*SK,cy*SK),rot,z); M[:,2]+=(dx*SK,dy*SK); return cv2.warpAffine(I,M,(BW,BH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def hvirvel(I,s,cx=540,cy=1350,ind_=0.):
    """hele billedet suges rundt og ned i afloebet"""
    X,Y=felt(); dx,dy=X-cx,Y-cy; r=np.hypot(dx,dy)+1e-3; a=np.arctan2(dy,dx)+s*7.*np.exp(-r/620); k=1+ind_*2.6*np.exp(-r/700); return cv2.remap(I,((cx+np.cos(a)*r*k)*SK).astype(f32),((cy+np.sin(a)*r*k)*SK).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
KG=[(-9,0.)]+[(o(a),b) for a,b in ((128.,.2),(129.28,1.5),(129.5,1.8),(131.52,2.),(131.96,2.6),(132.88,2.7),(133.34,3.1),(134.31,3.2),(134.6,3.3),(135.07,3.4),(136.43,3.6),(139.05,3.8),(139.93,5.2),(141.23,6.6),(141.55,8.),(143.45,8.6),(143.70,4.1),(143.93,0.),(145.43,.4),(146.05,2.2),(146.51,13.4),(147.3,13.5),(153.,14.2),(153.1,14.8),(153.19,15.4),(154.51,16.2),(154.98,16.4),(155.34,16.6),(157.34,17.),(157.52,17.6),(158.36,18.4),(159.46,18.7),(160.52,17.4),(161.51,17.6),(162.03,17.7),(162.93,18.6),(163.25,19.6),(165.19,20.1),(167.31,20.2),(168.63,20.4),(173.41,21.),(174.35,21.2),(175.55,21.7),(176.16,21.8),(176.42,21.7),(180.5,21.8),(180.82,21.9),(181.24,22.),(181.86,22.4),(182.3,22.8),(182.74,23.))]
kg=lambda t:vaegt(t,KG)
def bag(t): return dict(kg=kg(t))
PG=(.70,.67,.63)                                                                                    # sedlerne er lyse: lidt mindre lys paa dem
# ---------- 1: check-in
def koer(t):
    """hvor langt baandet har koert, naar kufferten bliver skiftet ud over loopet (t fra -.42 til .10): 0 -> 1920"""
    return 1920*sm(-.42,.10,t)
def loopskilt(t): return dict(kg=23.,farve=GROEN) if t<-.16 else dict(kg=0.)
def s1(t,ny=False):
    dy=1920-koer(t); r=R(t,lampe(t),dy=dy,baand=dy)
    if t>.2: r.ord()
    if not ny:
        u=o(130.66); r.ned(kalender(),540,1270,330,-6,o(128.),ud=o(128.98),udv=(-1300,120)); r.ned(HUS(),300,1150,215,-14,o(129.16),ud=u,udv=(1500,0)); r.ned(HUS(),790,1130,250,11,o(129.28),ud=u,udv=(1500,0)); r.ned(pas(),390,1240,285,-9,o(129.50),ud=u,udv=(1500,0)); r.ned(boarding(),620,1400,600,5,o(129.62),ud=u+.03,udv=(1500,0))
    return r.byg(loopskilt(t) if ny else bag(t))
def s2(t):
    r=R(t,lampe(t,x=620),ryst=ryst(t,o(133.34),st=9)); r.ord(noegle=None); u=o(134.10); r.ned('hjerte',560,1270,300,-6,o(131.52),ud=o(131.90),udv=(-1300,0)); r.ned(lskilt(),345,1240,410,-7,o(131.96),ud=u,udv=(0,-1500)); r.ned(prisskilt(),560,1470,560,-3,o(132.88),ud=u+.02,udv=(0,-1500)); r.ned('n_jeep',770,1230,222,15,o(133.34),ud=u,udv=(0,-1500)); return r.byg(bag(t))
def s3(t):
    bl=1.9*puls(t,o(134.60),.07)+2.2*puls(t,o(135.07),.08); r=R(t,lampe(t,i=2.1+bl*1.6,x=540),ryst=ryst(t,o(136.43),st=8)); r.ord()
    for k,x,y,rot,t0,tv in (('a',258,1200,-9,134.31,135.33),('c',822,1190,8,134.60,135.41),('b',540,1330,-2,134.89,135.49)):
        q=kl((t-o(tv)+.10)/.20); f=abs(math.cos(q*pi)); T=polaroid(k) if q<.5 else polbag(); T=klem(T,round(max(.06,f),2)) if 0<q<1 else T; r.ned(T,x,y,352*(max(.06,f) if 0<q<1 else 1),rot,o(t0))
        if 0<q<1 and r.ting: w=list(r.ting[-1]); w[5]=150*math.sin(q*pi); r.ting[-1]=tuple(w)
    r.ned(doerskilt(),540,1290,296,-5,o(136.43),fald=.2); return r.byg(bag(t))
def s4(t):
    u=sm(o(137.5),o(137.8),t); a=lampe(t); r=R(t,Lampe(a.x,a.y,ln(1500,1250,u),ln(2.15,2.0,u),(1.,ln(.90,.66,u),ln(.76,.42,u)),(ln(.17,.17,u),ln(.24,.13,u),ln(.32,.27,u))),ryst=ryst(t,o(140.52),st=9)); r.ord(); v=o(138.85)
    for k,x,y,rot in (('a',258,1200,-9),('c',822,1190,8),('b',540,1330,-2)): r.ned(polbag(),x,y,352,rot,0.,ud=v+.02,udv=(0,1100))
    r.ned(doerskilt(),540,1290,296,-5,0.,ud=v,udv=(0,1200)); r.ned('sovemaske',540,1270,720,-5,o(139.05),ud=o(139.80),udv=(1400,-100)); q=max(0,t-o(140.40)); f=1-math.exp(-7*q)*math.cos(q*15) if q>0 else 0.
    r.ned(hael(0),330+30*f,1290+30*f,360,-72*f,o(139.93)); r.ned(hael(1),745-10*f,1290+20*f,360,64*f,o(140.09)); return r.byg(bag(t))
# ---------- 5: blaa blink og toilettet
@functools.lru_cache(None)
def _skum(): return stoej(512,11,6,4)
def vand(I,S,cx,cy,rx,ry,t,om,l,hul=.0,a=1.):
    x0,x1,y0,y1=int((cx-rx)*SK),int((cx+rx)*SK),int((cy-ry)*SK),int((cy+ry)*SK); X,Y=np.meshgrid(np.linspace(-1,1,x1-x0),np.linspace(-1,1,y1-y0)); r=np.hypot(X,Y).astype(f32); th=np.arctan2(Y,X); n=_skum(); u=np.mod((th/(2*pi)*2+np.log(r+.04)*.55-om)*512,512).astype(f32); v=np.mod((np.log(r+.04)*.9+t*.35)*512,512).astype(f32); q=cv2.remap(np.pad(n,((0,1),(0,1)),mode='wrap'),u,v,cv2.INTER_LINEAR); sp=.5+.5*np.sin(th*3+np.log(r+.05)*7.5-om*2*pi*1.5+q*3.); skum=sm(.55,.82,q*.62+sp*.42)*sm(.06,.3,r); m=(1-sm(.90,1.,r))[...,None]*a; U=I[y0:y1,x0:x1]; s=S[y0:y1,x0:x1]; L=np.array(l.f,f32)*l.i*s*.55+np.array(l.kold,f32)*1.3; f=(np.array([.16,.40,.48],f32)*(1-skum[...,None])+np.array([.86,.92,.93],f32)*skum[...,None])*(.40+.75*sm(.02,.75,r))[...,None]; f=f*(1-(1-sm(hul*.6,hul+.02,r))[...,None]*.985) if hul>0 else f; gl=np.clip(np.gradient(q*.7+sp*.5,axis=0)*46*SK,0,1)**3; U[:]=U*(1-m)+m*(f*L+gl[...,None]*L*.35)
def s5(t):
    B=o(141.23); fl=t>=o(142.95); k=(t-B)/(SLAG); n=int(max(0,k*1.)) ; v=k-n; e=(sm(0,.05,v)*(1-sm(.30,.95,v)) if t>=B else 0.); si=n%2
    if t<o(143.02): lp=Lampe(110 if si==0 else 970,560,900,.95+2.7*e,(.13,.34,1.),(.055,.085,.17),fald=1.6)
    else: w=.5+.5*math.cos((t-o(143.02))*2*pi/(2*SLAG)); lp=Lampe(470,620,1500,2.0,(.86-.28*w,.93-.12*w,1.),(.15,.24,.36))
    lp.kold=tuple(q*1.6 for q in lp.kold); r=R(t,lp,ryst=ryst(t,o(141.23),o(141.55),o(143.05),st=13)); r.ord(); u=o(142.93)
    r.ned('pose',335,1260,380,-8,o(141.23),ud=u,udv=(-1300,0)); r.ned('pose',735,1300,390,7,o(141.55),ud=u,udv=(1300,0))
    if t>o(142.8):
        r.ned('kumme',540,1262,498,0,o(143.05),dz=700,fra=(0,300),sp=0); q=t-o(143.05); om=1.9*q+.9*q*q; d=kl((t-o(143.45))/(o(143.98)-o(143.45)))
        if q>-.02: r.her(lambda I,S: vand(I,S,540,1326,150,184,t,om,lp,hul=.10+.20*sm(.0,.6,q)))
        if t>=o(143.27) and d<1:
            a=-om*2*pi*.55; ra=118*(1-d)**.8; r.ned('pose',540+ra*math.cos(a),1326+ra*1.2*math.sin(a),250*(1-.80*d),math.degrees(a)*1.2,o(143.45),fald=.2,a=1-sm(.86,1.,d),skygge=1-d)
    I=r.byg(bag(t)); s=sm(o(144.25),o(144.62),t); return hvirvel(I,s*1.15,540,1326,s)*(1-.9*s) if s>0 else I
def s6_ting(r,t):
    r.ned('rm',300,1285,302,-7,o(145.43),dz=800); r.ned(HUS(),610,1120,240,-10,o(146.05)); r.ned('container',655,1385,640,4,o(146.51),dz=900,fald=.2); T=_st(); r.ned(T,650,1385,560,-9,o(147.30),fald=.10,dz=420,skygge=.0)
@functools.lru_cache(None)
def _st(): return papir(stempel_(),50,None,.01,skygge=0.)
def s6(t):
    s=1-sm(o(144.62),o(144.86),t); r=R(t,lampe(t,x=600),ryst=ryst(t,o(144.77),o(145.09),o(146.51),o(147.30),st=11)); r.ord(); s6_ting(r,t); I=r.byg(bag(t)); return hvirvel(I,-s*.9,540,1326,s*.8)*(1-.9*s) if s>0 else I
# ---------- 7: laaget smaekker, og kufferten koerer gennem roentgen
def s7a(t):
    c0,c1=o(148.42),o(148.66); g=(t-c0)/(c1-c0); dy=-1500*ind3((t-o(148.84))/.20)
    if g<0: k='aaben'
    elif g<1: k=('laag',VINK[min(8,int(ind3(g)*4.5+g*4.5))])
    else: k='lukket'
    r=R(t,lampe(t,x=300,y=380),k,dy=dy,baand=dy,ryst=ryst(t,c1,st=16))
    if k!='lukket': s6_ting(r,t)
    if t<c1: r.tekst(BL[16],a=1-sm(.15,.5,g))
    else: r.tekst(BL[17],bund=(.10,.10,.10),farve=lin((.97,.93,.84)),vaev=.35)
    return r.byg(bag(t))
# stoffer: hvor meget roed, groen og blaa bliver holdt tilbage
METAL=np.array([2.3,1.25,.42],f32); ORG=np.array([.10,.55,2.0],f32); PLAST=np.array([1.5,.42,1.15],f32); BLY=np.array([4.2,3.3,2.2],f32)
class Xray:
    def __init__(s): s.D=np.zeros((BH,BW,3),f32)
    def felt(s,m,mu,k=1.): s.D+=(m*k)[...,None]*mu
    def ting(s,T,x,y,b,rot,mu,k=1.,a=1.,kant=1.1,flad=.45):
        T=tg(T); A=np.asarray(T.A,f32); Z=np.asarray(T.Z,f32); q=A*(flad+(1-flad)*np.clip(Z/max(T.zm,.1),0,1)); g=cv2.GaussianBlur(A,(0,0),2.2); gx=cv2.Sobel(np.clip(Z/max(T.zm,.1),0,1)+A*.6,cv2.CV_32F,1,0); gy=cv2.Sobel(np.clip(Z/max(T.zm,.1),0,1)+A*.6,cv2.CV_32F,0,1); q=q+np.clip(np.hypot(gx,gy)*.55,0,kant)*g; f=b/T.w*SK; c,d=math.cos(math.radians(rot))*f,math.sin(math.radians(rot))*f; M=np.array([[c,-d,x*SK-(c*T.w/2-d*T.h/2)],[d,c,y*SK-(d*T.w/2+c*T.h/2)]])
        if f<.7: q=cv2.GaussianBlur(q,(0,0),.42/f)
        s.D+=(cv2.warpAffine(q,M,(BW,BH),flags=cv2.INTER_LINEAR)*k*a)[...,None]*mu
    def kuffert(s,dx=0.,dy=0.,a=1.): s.D+=_xkuf(int(dx*SK),int(dy*SK))*a
    def ord(s,B,t,ud,mu=BLY):
        for i,(w,t0,*_) in enumerate(B.o):
            u=sm(-.045,.05,t-t0)*(1-sm(ud-.05,ud,t))
            if u<=0: continue
            x0,y0,m=B.maske(i,.0); g=cv2.GaussianBlur(m,(0,0),7*SK); q=m*(.80+.45*(1-g)); U,q=_udsnit(s.D,x0,y0,q)
            if U is not None: U+=(q*u*1.25)[...,None]*mu
    def ud(s,t,t0=0.,stoej_=.012,flik=1.):
        I=np.array([.955,.97,.955],f32)*np.exp(-s.D); I=np.clip(I,0,1)**(1/1.55); b=np.linspace(0,1,BH,dtype=f32)[:,None,None]; I=I*(1-.05*np.sin(b*BH/SK/3.2*2*pi*.5)); y=(t*.55)%1.2; I=I+.05*np.exp(-np.abs(b-y)/.02); r=np.random.default_rng(int(t*FPS)+3); g=cv2.resize(r.standard_normal((BH//2,BW//2)).astype(f32),(BW,BH),interpolation=cv2.INTER_NEAREST); return np.clip((I+g[...,None]*stoej_)*flik,0,1)
from verden import _udsnit
@functools.lru_cache(2)
def _xkuf(dx,dy):
    X,Y=felt(); X,Y=X-dx/SK,Y-dy/SK; D=np.zeros((BH,BW,3),f32); hx,hy,r=495,317,72; q=lambda e:(lambda a,b:np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0)-r)(np.abs(X-540)-(hx-e-r),np.abs(Y-1286)-(hy-e-r)); d=q(0); ins=np.clip(.5-d*SK,0,1); D+=(ins*.10)[...,None]*METAL; D+=(np.exp(-((d+9)/7)**2)*.85+np.exp(-((d+30)/3)**2)*.35)[...,None]*METAL; u=np.abs(np.mod(X-540+31,62)-31); D+=(np.exp(-(u/9)**4)*ins*(d<-40)*.13)[...,None]*METAL
    for x in (230,850): D+=((np.abs(X-x)<54)*(np.abs(Y-1614)<20)*.55+(np.abs(X-x)<30)*(np.abs(Y-1614)<9)*.7)[...,None]*METAL
    h=np.abs(np.hypot(np.maximum(np.abs(X-540)-92,0),np.minimum(Y-1652,0)*0+np.maximum(Y-1640,0))-32); D+=(np.exp(-(h/11)**2)*((Y>1600)&(Y<1690))*.6)[...,None]*PLAST; return D
def hud(I,s1_,s2_,t,farve=(.10,.13,.14)):
    """maskinens egne linjer foroven og forneden"""
    Su=skia.Surface(BW,BH); c=Su.getCanvas(); c.clear(0); c.scale(SK,SK); p=pn(farve); c.drawRect(skia.Rect.MakeXYWH(0,118,1080,96),pn((.06,.085,.10))); w=pn((.86,.93,.92)); skriv(c,s1_,60,184,'share-tech-mono-400',46,w,-1); skriv(c,s2_,1020,184,'share-tech-mono-400',46,pn((1.,.66,.12)),1)
    for i,(f,n) in enumerate((((.96,.62,.16),'ORGANIC'),((.36,.74,.36),'PLASTIC'),((.16,.36,.80),'METAL'))): c.drawRect(skia.Rect.MakeXYWH(60+i*250,236,34,34),pn(f)); skriv(c,n,106+i*250,264,'share-tech-mono-400',32,p,-1)
    q=Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255; a=q[...,3:]; I[:]=I*(1-a)+q[...,:3]; return I
def ramme_(I,x,y,b,h,t,s,far=(.86,.07,.05)):
    """roed ramme om et fund, med hjoerner og et lille maerke"""
    Su=skia.Surface(BW,BH); c=Su.getCanvas(); c.clear(0); c.scale(SK,SK); p=pn(far,1,9); L=54
    for sx in (-1,1):
        for sy in (-1,1): q=skia.Path(); q.moveTo(x+sx*b/2,y+sy*(h/2-L)); q.lineTo(x+sx*b/2,y+sy*h/2); q.lineTo(x+sx*(b/2-L),y+sy*h/2); c.drawPath(q,p)
    if s: w=bred(s,'share-tech-mono-400',38); c.drawRect(skia.Rect.MakeXYWH(x-b/2,y-h/2-58,w+32,46),pn(far)); skriv(c,s,x-b/2+16,y-h/2-22,'share-tech-mono-400',38,pn((1,1,1)),-1)
    q=Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255; I[:]=I*(1-q[...,3:])+q[...,:3]; return I
def flapper(I,u):
    """gummilapperne i maskinens aabning: u 0 -> 1 daekker nedefra, 1 -> 2 letter opad. Lapperne har runde hjoerner, en blank kant og kaster skygge foran sig"""
    n=7; X=np.arange(BW,dtype=f32)+.5; b=BW/n; i=np.minimum((X/b).astype(int),n-1); d=np.abs(X-(i+.5)*b)/(b/2); of=np.array([.05,.0,.075,.02,.06,.01,.045],f32)[i]; hj=34*SK*(1-np.sqrt(np.clip(1-np.clip((d-.72)/.28,0,1)**2,0,1)))
    q=u if u<1 else u-1; f=np.clip(q*1.10-of,0,1); f=f*f*(3-2*f); f=f if u<1 else f; Y=np.arange(BH,dtype=f32)[:,None]+.5; e=(BH*1.04*(1-f)+hj-BH*.02) if u<1 else (BH*1.04*(1-f)-hj-BH*.0)
    s=(Y-e) if u<1 else (e-Y); m=np.clip(s+.5,0,1); sk=np.exp(-np.clip(-s,0,None)/(70*SK))*.75*(1-m)
    g=(X/b-i)*2-1; c=(1.05-.75*g**2+.55*np.exp(-((g+.55)/.12)**2))[None]*(1+1.6*np.exp(-np.clip(s,0,None)/(5*SK))); return (I*(1-sk[...,None]))*(1-m[...,None])+c[...,None]*np.array([.035,.040,.045],f32)*m[...,None]
_vip=lambda t: 11*math.sin((t-o(151.04))*8)*math.exp(-1.3*(t-o(151.04))) if t>=o(151.04) else 0.
def s7b(t):
    x=Xray(); u=o(149.0); dy=900*(1-ud5((t-u+.05)/.35)); x.kuffert(0,dy); x.ting('rm',300,1285+dy,302,-7,METAL,.95); x.ting('hus',610,1120+dy,240,-10,PLAST,.5); x.ting('container',655,1385+dy,640,4,PLAST,.34)
    tr=o(149.60); w=sm(-.05,.10,t-tr); aw=o(151.04); k=sm(-.10,.03,t-aw)
    if w>0: x.ting('bundt',760,1405,330,4,ORG,.85*w); x.ting('and_side2',ln(520,540,k),ln(1375,1290,k),ln(215,650,k)*(1+.05*math.exp(-9*max(0,t-aw))*math.cos((t-aw)*30)),-90+_vip(t),PLAST*.45+ORG*.85,ln(.8,1.5,k)*w)
    i=bix(t)
    if i in (18,19): x.ord(BL[i],t,T0[i+1]-.05)
    I=x.ud(t); hud(I,'X-RAY 02','BAG 001  13.5 KG',t)
    if tr-.03<t<aw-.05: p=1+.12*math.exp(-12*max(0,t-tr)); ramme_(I,655,1385,690*p,380*p,t,'NOT DECLARED')
    if t>=aw: p=1+.12*math.exp(-12*(t-aw)); ramme_(I,540,1290,610*p,640*p,t,'RUBBER DUCK ???')
    return I
def s8(t):
    r=R(t,lampe(t),ryst=ryst(t,o(154.51),st=12)); r.ord(); u=o(152.94)
    r.ned('rm',300,1285,302,-7,0,ud=u,udv=(-900,0)); r.ned(HUS(),610,1120,240,-10,0,ud=u,udv=(1300,0)); r.ned('container',655,1385,640,4,0,ud=u,udv=(1300,0)); r.ned(_st(),650,1385,560,-9,0,ud=u,udv=(1300,0),skygge=0.); r.ned('and_side2',540,1290,650,-90+_vip(t),0,ud=u,udv=(1300,200))
    r.ned('bundt',500,1100,590,-5,o(153.),ton=PG); r.ned('bundt',590,1290,590,4,o(153.10),ton=PG); r.ned('bundt',510,1480,590,-3,o(153.19),ton=PG); r.ned(bog(),540,1285,470,-4,o(154.51),dz=900,fald=.2)
    I=r.byg(bag(t)); return I
def s9(t):
    a,b=o(155.34),o(155.80); u=o(154.90); L=lampe(t,h=1050,i=2.5,f=(1.,.84,.62),k=(.07,.085,.11)); r=R(t,L,ryst=ryst(t,a,b,st=24)); r.ord(noegle=None); r.SM=(.22+.78*np.maximum(plet(540,1290,430,.5),plet(540,640,460,.6)))[...,None]
    j=26*abs(math.sin((t-a)*26))*math.exp(-9*max(0,t-a))*(t>=a)+30*abs(math.sin((t-b)*26))*math.exp(-9*max(0,t-b))*(t>=b); r.ned('faelde',540,1290,640,180,u,fald=.14,sp=4); d=math.exp(-10*max(0,t-a)) if t>=a else 0.
    if t<b: r.ned('hjerte',540,1440,250*(1+.22*d),-4+12*d*math.sin((t-a)*50),o(154.98),fald=.12)
    else:
        q=ud3((t-b)/.30)
        for s,g in ((0,-1),(1,1)): r.lig(halvt(ting('hjerte'),s),540+g*(10+74*q),1440+34*q,250,g*(4+24*q),6)
    if j and r.ting: w=list(r.ting[0]); w[5]+=j; r.ting[0]=tuple(w)
    I=r.byg(bag(t)); z=1+.05*math.exp(-8*max(0,t-a))*(t>=a)+.07*math.exp(-8*max(0,t-b))*(t>=b); return zoom(I,z,540,1200) if z>1.001 else I
NOEG=[('n_lambo',250,1190,-24),('n_ferrari',470,1260,12),('n_porsche',700,1180,-9),('n_bmw',860,1330,26),('n_bentley',330,1430,-52),('n_jeep',600,1450,8),('n_lambo',800,1480,-38),('n_ferrari',210,1330,40),('n_porsche',430,1130,72),('n_bmw',560,1320,-16),('n_bentley',730,1300,54),('n_jeep',360,1300,20)]
def s10(t):
    r=R(t,lampe(t,i=2.35,x=640),ryst=ryst(t,o(157.52),st=7)); r.ord(); L=[157.34,157.40,157.46,157.52,157.63,157.74,157.85,158.12,158.20,158.28,158.36,158.42]; u=o(159.28)
    for (n,x,y,ro),t0 in zip(NOEG,L): r.ned(n,x,y,196,ro,o(t0),ud=u,udv=(-1500,0),sp=60,dz=900)
    if t<o(157.30): r.ned(prisskilt('£250,000'),540,1290,700,-5,o(156.98),ud=None)
    elif t<o(157.70): r.ned(prisskilt('£250,000'),540,1290,700,-5,o(156.98),ud=o(157.30),udv=(0,1100))
    d=dict(tekst_='£250,000',a=1.) if o(156.98)<=t<o(157.52) else bag(t); return r.byg(d)
# ---------- 11: solen
@functools.lru_cache(None)
def _palme():
    def f(c):
        def blad(x,y,v,L,n=26):
            c.save(); c.translate(x,y); c.rotate(v); p=skia.Path(); p.moveTo(0,0); p.quadTo(L*.5,-L*.16,L,L*.12); c.drawPath(p,pn((0,0,0),1,9))
            for i in range(n):
                u=.08+.92*i/n; px,py=L*u,-L*.16*2*u*(1-u)+L*.12*u*u; l=L*.36*math.sin(pi*min(1,u*.86+.12))
                for s in (-1,1): c.save(); c.translate(px,py); c.rotate(s*(62-30*u)+8); q=skia.Path(); q.moveTo(0,-5); q.quadTo(l*.5,-9,l,0); q.quadTo(l*.5,8,0,5); q.close(); c.drawPath(q,pn((0,0,0))); c.restore()
            c.restore()
        for v,L in ((150,820),(118,900),(188,760),(92,720),(214,640)): blad(1180,330,v,L)
        for v,L in ((-38,620),(-8,700),(24,560)): blad(-120,1500,v,L)
    a=lav(1400,1920,f,.5)[...,3]; return cv2.GaussianBlur(a,(0,0),6.5)
def sol(t,u):
    P=_palme(); v=1.6*math.sin(t*1.5); M=cv2.getRotationMatrix2D((600,160),v,1.); M[:,2]+=(-80+10*math.sin(t*1.1),0); M=M@np.eye(3) ; M[:,:]*=1; a=cv2.warpAffine(P,M,(P.shape[1],P.shape[0]),borderMode=cv2.BORDER_REPLICATE)[:,:540]; a=cv2.resize(a,(BW,BH)); return (1-.80*a*u)[...,None]*np.array([1,1,1],f32)
def s11(t):
    q=sm(o(160.95),o(161.35),t)*(1-sm(o(162.36),o(162.56),t)); a=lampe(t); L=Lampe(ln(a.x,900,q),ln(a.y,200,q),ln(1500,2300,q),ln(2.15,3.3,q),(1.,ln(.90,.80,q),ln(.76,.50,q)),(ln(.17,.17,q),ln(.24,.26,q),ln(.32,.42,q))); r=R(t,L,ryst=ryst(t,o(161.51),st=8)); r.ord(); u=o(160.52)
    for i,(x,y) in enumerate(((330,1090),(750,1100),(320,1285),(760,1290),(330,1480),(750,1485))): r.ned('bundt',x,y,400,(-3,2,1,-2,3,-1)[i],o(159.46+.085*i),ton=PG,ud=u-.12+.012*i,udv=(1500,0))
    r.ned(postkort('8512A55AD8','',.5,.5),540,1270,840,-3,o(161.51),dz=900,fald=.2); r.ned(postkort('grassy-beach-umbrellas','MARBELLA',.5,.95,820,560),690,1500,480,7,o(162.03)); 
    if q>.01: r.SM=sol(t,q)
    return r.byg(bag(t))
def s12(t):
    r=R(t,lampe(t),ryst=ryst(t,o(165.19),st=12)); r.ord(); u=o(162.62); r.ned(postkort('8512A55AD8','',.5,.5),540,1270,840,-3,0,ud=u,udv=(-1500,0)); r.ned(postkort('grassy-beach-umbrellas','MARBELLA',.5,.95,820,560),690,1500,480,7,0,ud=u,udv=(-1500,0)); n=0; h=o(165.02)
    for i in range(10):
        t0=162.72+.066*i; n+=t>=o(t0); r.ned('bundt',330 if i%2==0 else 750,1060+(i//2)*105,410,(-3,3,2,-2,1,-3,3,1,-2,2)[i],o(t0),fald=.12,ud=h+.008*i,udv=(1400*(1 if i%2 else -1),0),ton=PG)
    r.ned('hundetegn',540,1270,430,-6,o(165.19),dz=900,fald=.2,ton=(.62,.62,.64)); d=dict(kg=n,hoejre='x',graense=False) if False else bag(t)
    if o(162.72)<=t<o(163.9): d=dict(tekst_='%d x 100.000'%n)
    return r.byg(d)
def s13(t):
    k=1-sm(o(166.0),o(166.12),t); L=lampe(t,h=1300,i=2.6,f=(.96,.95,.90),k=(.045,.065,.095)); r=R(t,L,ryst=ryst(t,o(166.37),st=8)); r.ord(); q=t-o(166.83); s=kl(q/(o(167.31)-o(166.83))); sx=540+(1-s)*820*math.cos(s*5.2) if q<.48 else 540; sy=1290-(1-s)*250*math.sin(s*7); fx,fy=(sx,sy) if o(166.83)<t<o(167.31) else (540+90*math.sin(t*2.1)*(t<o(166.83)),1290); r.SM=(.075+.95*np.maximum(plet(fx,fy,360,.35),plet(540,640,450,.45)*.92))[...,None]
    if t>o(166.86): r.lig('mundbind',sx,sy,660,(1-s)*40*math.cos(s*9),0,blur=(60*(1-s),0) if s<1 else None)
    r.ned('skimaske',540,1275,455,-4,o(168.63),dz=800,fald=.2)
    I=r.byg(bag(t)); return I
def s14(t):
    x=Xray(); a=o(170.83); b=o(171.21); hus,ix,D=tromle_xray(); n=46; f=kl((t-o(169.87))/(o(170.42)-o(169.87)))*n; w=0.
    if t>=o(171.67): u=kl((t-o(171.67))/(o(172.25)-o(171.67))); w=-900*(u*u*(3-2*u)); f=n*(1-.35*u)
    kx=26*math.sin((t-a)*70)*math.exp(-6*max(0,t-a))*(t>=a)+34*math.sin((t-b)*70)*math.exp(-6*max(0,t-b))*(t>=b); x.kuffert(kx*.5,abs(kx)*.4); h=hus.shape[0]; m=hus+1.35*D*(ix<=f)*(ix>0); M=cv2.getRotationMatrix2D((h/2,h/2),w,1.); M[:,2]+=(540*SK-h/2+kx*SK,1286*SK-h/2); x.D+=cv2.warpAffine(m,M,(BW,BH))[...,None]*METAL*1.15; i=bix(t)
    if 31<=i<=34: x.ord(BL[i],t,T0[i+1]-.05)
    fl=.25+.75*sm(o(169.60),o(169.78),t); I=x.ud(t,flik=fl); hud(I,'X-RAY 02','%d / 50'%int(round(f*50/46)),t); z=1.; tg_=o(172.61)
    if t>o(172.30):
        q=ud3((t-o(172.30))/.31); R0=ln(900,330,q); Su=skia.Surface(BW,BH); c=Su.getCanvas(); c.clear(0); c.scale(SK,SK); p=pn((.86,.05,.04),1,14); c.drawCircle(540,1286,R0,p); c.drawCircle(540,1286,R0*.42,pn((.86,.05,.04),1,7)); [c.drawLine(540+R0*1.22*math.cos(v),1286+R0*1.22*math.sin(v),540+R0*.22*math.cos(v),1286+R0*.22*math.sin(v),p) for v in np.arange(4)*pi/2+(1-q)*1.2]; c.drawCircle(540,1286,12,pn((.86,.05,.04))); g=Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255; I=I*(1-g[...,3:])+g[...,:3]
    return I
def s15(t):
    r=R(t,lampe(t,f=(1.,.88,.70)),ryst=ryst(t,o(176.16),st=8)); r.ord(); u=o(175.50); sp=o(174.35); q=max(0,t-sp); om=(q*620+60*(1-math.exp(-q*6))) if t>sp else 14*math.sin((t-sp)*4); r.ned('skaal',540,1290,640,om*.55,0,ud=u,udv=(0,1300),ton=(.60,.60,.60))
    v=math.radians(-90+om); r.ned('piskeris',540+105*math.cos(v)+70,1290+95*math.sin(v)-40,166,205+10*math.sin(v),o(173.89),ud=u-.02,udv=(900,-900),fald=.2)
    r.ned('troeje',540,1300,650,-3,o(175.55),dz=900,fald=.2,ton=(.68,.67,.65))
    r.ned('hvidloeg',540,1330,330,0,o(175.98),ud=o(176.40),udv=(1300,-500),fald=.16)
    if o(176.12)<=t<o(176.72): r.ned(_nej(),540,1330,430,0,o(176.16),fald=.06,dz=300,ud=o(176.40),udv=(1300,-500),skygge=.3)
    return r.byg(bag(t))
@functools.lru_cache(None)
def _nej(): return papir(lav(400,400,lambda c:(c.drawCircle(200,200,168,pn(G('#d4141c'),1,40)),c.drawLine(82,82,318,318,pn(G('#d4141c'),1,40))),1.2),60,None,.05)
# ---------- 16: bagagebaandet
@functools.lru_cache(None)
def _plader():
    """de overlappende gummiplader i ringen, set oppefra, i polaere lag -> farve og normal"""
    n=int(1500*SK); X,Y=np.meshgrid((np.arange(n)+.5)/SK-750,(np.arange(n)+.5)/SK-750); r=np.hypot(X,Y); a=np.arctan2(Y,X); N_=30; u=np.mod(a/(2*pi)*N_+.0011*(r-430)+.10*np.sin((r-250)/370*pi),1.); m=((r>236)&(r<640)).astype(f32); st=stoej(512,4,5,8); g=cv2.resize(np.tile(st,(3,3)),(n,n)); alb=np.dstack([.030*(.75+.6*g)*(1-.75*np.exp(-u/.035))*(.82+.36*u)]*3).astype(f32); h=.10*u; na=-(.32*np.exp(-u/.03))+.05; nx=(-np.sin(a)*na).astype(f32); ny=(np.cos(a)*na).astype(f32); ka=np.exp(-((r-238)/9)**2)+np.exp(-((r-638)/11)**2); alb+=(ka*.30)[...,None]; nr=(np.exp(-((r-632)/8)**2)-np.exp(-((r-646)/8)**2)+np.exp(-((r-232)/7)**2)-np.exp(-((r-245)/7)**2))*.5; nx=nx*m+np.cos(a)*nr; ny=ny*m+np.sin(a)*nr; m=np.maximum(m,np.clip(ka*2,0,1)); mi=(r<=232); alb[mi]=np.array([.055,.065,.075],f32); nx=np.where(mi,np.cos(a)*(r/232)**3*.45,nx); ny=np.where(mi,np.sin(a)*(r/232)**3*.45,ny); m=np.where(mi,1.,m).astype(f32); ru=np.where(mi,.34,np.where(ka>.3,.3,.55)); return alb.astype(f32),np.dstack([nx,ny]).astype(f32),ru.astype(f32),m
@functools.lru_cache(None)
def _kuf():
    T=ting('kuf_luk'); K=T.K.astype(f32); l=K.max(-1,keepdims=True); g=.30; K=K*np.where(l>g,(g+(1-np.exp(-(l-g)/.6))*.26)/np.maximum(l,1e-4),1.); return Ting(K,T.A,T.Z,T.ppc)
def s16(t):
    cx,cy=540,1290; sp=o(177.84); dl=o(179.50); f=lambda q:46*q+(150*(q-sp)+0 if q>sp else 0)-0
    q=min(t,dl); v=46*(q-o(176.4))+(max(0,q-sp)**1.0*170)+(0 if t<dl else 60*(1-math.exp(-(t-dl)*4))); L=lampe(t,y=700,i=2.5,h=1500); al,n,ru,m=_plader(); r=R(t,L,None); 
    for i,(ton,ex) in enumerate(((None,0),((.95,.30,.22),0),((.38,.52,.62),0),((1.,.72,.25),0))): a=math.radians(v+i*90); r.saet(_kuf(),cx+438*math.cos(a),cy+438*math.sin(a),470/_kuf().w,math.degrees(a)+90,0,ton=ton)
    S=r._skygger(); g=np.zeros((BH,BW,3),f32); X,Y=felt(); gulv=np.full((BH,BW,3),.10,f32)*np.array([.86,.95,1.05],f32); fu=((np.abs(np.mod(X-60,240)-120)>117.5)|(np.abs(np.mod(Y-90,240)-120)>117.5))[...,None]; gulv=gulv*(1-.5*fu); h=al.shape[0]; ro=math.radians(v); M=cv2.getRotationMatrix2D((h/2,h/2),-v,1.); M[:,2]+=(cx*SK-h/2,cy*SK-h/2); wa=lambda q:cv2.warpAffine(q,M,(BW,BH),flags=cv2.INTER_LINEAR); A=wa(m)[...,None]; nn=wa(n); c,d=math.cos(ro),math.sin(ro); nn=np.dstack([nn[...,0]*c-nn[...,1]*d,nn[...,0]*d+nn[...,1]*c]); alb=gulv*(1-A)+wa(al)*A; ru_=.42*(1-A[...,0])+wa(ru)*A[...,0]; rr=np.hypot(X-cx,Y-cy); S=S*(1-.6*np.exp(-np.maximum(0,rr-646)/50)*(rr>640))[...,None]; I=np.empty((BH,BW,3),f32); _lys(alb.astype(f32),np.ascontiguousarray(nn.astype(f32)),np.ascontiguousarray(ru_.astype(f32)),np.zeros_like(alb,dtype=f32),S.astype(f32),L.x,L.y,L.h,np.array(L.f,f32)*L.i,np.array(L.kold,f32),L.kr[0],L.kr[1],L.fald,1.,0.,0.,1/SK,1/SK,I,1.)
    for q in r.ting: r._tegn(I,q)
    # tavlen over baandet
    fy=0; y0,y1=300,960; tv=_tavle(); a=tv[...,3:]; sk_=_tavsk(); I*=sk_; I[:]=I*(1-a)+tv[...,:3]*a; i=bix(t); dt=t>=dl-.05
    if not dt and 39<=i<=41: tryk(I,_flyt(i),t,ud=T0[i+1]-.05 if i<41 else dl-.03,bund=(.030,.032,.036),farve=tuple(1.75*q for q in lin((1.,.93,.74))),vaev=0.)
    if dt: b=.62+.38*(math.cos((t-dl)*2*pi/SLAG)>-.3); tryk(I,DEL,t,ud=1e9,bund=(.030,.032,.036),farve=(1.,.035,.02),vaev=0.,emi=1.7*b)
    display(I,L,np.ones((BH,BW,3),f32),**(dict(tekst_='FLIGHT DBE 23') if not dt else dict(tekst_='NEW TIME --:--',farve=ROEDL))); return I
DEL=Ord([('S',[('DELAYED',o(179.50))])],b=860,h=330)
@functools.lru_cache(None)
def _flyt(i): return Ord(tekst.blokke()[i],b=840,h=470)
@functools.lru_cache(None)
def _tavle():
    a=lav(W,H,lambda c:(c.drawRoundRect(skia.Rect.MakeXYWH(34,322,1012,630),26,26,pn((.42,.44,.46))),c.drawRoundRect(skia.Rect.MakeXYWH(48,336,984,602),18,18,pn((.17,.18,.19)))),SK); a[...,:3]=til_lin(a[...,:3])*1.2; X,Y=felt(); q=(np.abs(np.mod(Y-336,100)-50)>48.6)&(a[...,0]<.2); a[...,:3]*=(1-.45*q)[...,None]; a[...,:3]*=(1.25-.5*(Y-336)/600)[...,None]; return a
@functools.lru_cache(None)
def _tavsk(): X,Y=felt(); m=((np.abs(X-570)<506)&(np.abs(Y-690)<320)).astype(f32); return 1-.72*cv2.GaussianBlur(m,(0,0),34*SK)[...,None]
# ---------- 17: 23 kilo
def s17(t):
    a=o(180.20); g=(t-a)/.26; dy=-koer(t-TOT)
    k=('laag',VINK[max(0,min(8,int(8.99*(1-ud3(g)))))]) if 0<=g<1 else ('lukket' if g<0 else 'aaben'); w=o(182.74); p=puls(t,w,.14); gr=sm(-.02,.05,t-w)*(1-sm(TOT-.50,TOT-.42,t)); L=lampe(t,x=300 if g<1 else 470,y=380 if g<1 else 560); gr=sm(-.02,.05,t-w); L.f=(1-.10*gr-.42*p,.90+.10*p,.76-.05*gr-.34*p); r=R(t,L,k,dy=dy,baand=dy,ryst=ryst(t,w,st=10))
    if bix(t)>=42: r.ord()
    if g>.8:
        for s,x,t0,ro in (('LIKE',246,180.50,-5),('FOLLOW',540,180.82,2),('COMMENT',834,181.24,5)): r.ned(maerke(s),x,1385,226,ro+2.2*math.sin((t-o(t0))*7)*math.exp(-1.6*max(0,t-o(t0))),o(t0))
        r.ned(rolex(),540,1092,232,-90,o(181.86),dz=800,fald=.2)
        for i in range(7):
            t0=o(182.14+.05*i); u=(t-t0)/.62; 
            if 0<u<1.35: x=(-150+1330*u if i%2 else 1230-1330*u); y=1150+((i*173)%430)-120*math.sin(pi*kl(u)); r.lig(seddel_(i%3),x,y,330,(i*53)%360+(220*u if i%2 else -220*u),90+60*math.sin(u*9+i),a=1,ton=(.8,.78,.75))
    c=GROEN if t>=w-.02 else AMB; d=dict(kg=kg(t) if t<w else 23.,farve=c,a=1+1.2*p); return r.byg(d if t<TOT-.42 else loopskilt(t-TOT))
# ---------- klippet
SC=[(o(130.70),s1),(o(134.14),s2),(o(137.50),s3),(o(141.12),s4),(o(144.62),s5),(o(148.20),s6),(o(149.02),s7a),(o(152.06),s7b),(o(154.88),s8),(o(156.48),s9),(o(159.40),s10),(o(162.56),s11),(o(166.08),s12),(o(169.62),s13),(o(173.12),s14),(o(176.44),s15),(o(180.14),s16),(TOT+1,s17)]
SRGB={s7b,s14}
def ton2(I,t): return ton(I,t,1.0,.05).astype(f32)/255
def til_srgb(f,t): I=f(t); return I if f in SRGB else ton2(I,t)
def iris(A,B,r,cx=540,cy=1288): X,Y=felt(); m=sm(r-2,r+2,np.hypot(X-cx,Y-cy))[...,None]; return A*m+B*(1-m)
def whip(I,k): return ryst_blur(I,k*SK,0.) if abs(k*SK)>3 else I
SKUB={s2:(540,1250),s3:(540,1200),s4:(540,1150),s5:(540,1326),s6:(420,1200),s7b:(540,1290),s8:(540,1200),s9:(540,1250),s10:(540,1300),s11:(620,1200),s12:(540,1100),s13:(540,1150),s14:(540,1286),s15:(540,1290)}
def kamera(I,f,t):
    """kameraet staar stille, men aander: et lille hop paa hvert slag og et langsomt skub ind i hver scene"""
    i=[q for _,q in SC].index(f); a=SC[i-1][0] if i else 0.; b=min(SC[i][0],TOT); k=math.floor(t/SLAG+1e-6); z=1+.0085*math.exp(-(t-k*SLAG)/.11)*(1. if f not in (s1,s17) or (.5<t<TOT-.5) else 0.); c=SKUB.get(f,(540,1100)); z+=.040*sm(a,b,t) if f in SKUB else 0.
    return zoom(I,z,*c) if z>1.0008 else I
@functools.lru_cache(1)
def _vm():
    q=lav(560,90,lambda c:skriv(c,'MusicFrames',280,62,'inter-600',38,pn((1,1,1)),0,0))[...,3].astype(f32); q=q/max(q.max(),1e-6); return q[...,None],cv2.GaussianBlur(np.minimum(1,cv2.GaussianBlur(q,(0,0),7)*2.4),(0,0),3)[...,None]
def vandm(I,y=1397):
    """vandmaerket: hvidt med en bloed skygge paa moerkt, moerkt uden skygge paa lyst, saa det kan laeses overalt"""
    q,s=_vm(); h,w=q.shape[:2]; x=(I.shape[1]-w)//2; U=I[y:y+h,x:x+w]; l=cv2.GaussianBlur(U.mean(2),(0,0),15)[...,None]; b=np.clip((l-.46)/.16,0,1); U[:]=U*(1-.34*s*(1-b)); k=q*(.40+.06*b); U[:]=U*(1-k)+k*(1-.92*b)
def billede(t,ren=False):
    t=t%TOT; f=next(q for e,q in SC if t<e)
    if t>TOT-.42:                                                                                   # den gamle kuffert koerer ud foroven, og den tomme foelger efter paa samme baand
        A=s17(t); D=koer(t-TOT); y=int(round((1960-D)*SK))
        if y<BH: A[max(0,y):]=s1(t-TOT,True)[max(0,y):]
        I=ton2(A,t)
    else: I=til_srgb(f,t)
    I=kamera(I,f,t); e=o(130.70); d=t-e
    if -.10<d<.10: I=whip(I,150*(1-abs(d)/.10))
    d=t-o(159.40)
    if -.10<d<.10: I=whip(I,150*(1-abs(d)/.10))
    d=t-o(134.14)
    if 0<=d<.12: I=I*(1+1.3*(1-d/.12))+.12*(1-d/.12)
    a=o(141.12)
    if a-.10<t<a: I=I*(1-.9*sm(a-.10,a-.03,t))
    a=o(149.02)
    if a-.16<t<a: I=flapper(I,(t-a+.16)/.16)
    if a<=t<a+.20: I=flapper(I,1+(t-a)/.20)
    a=o(152.06)
    if a<=t<a+.26:
        y=int(BH*(t-a)/.26); X_=s7b(t); I[y:]=X_[y:]; I[max(0,y-int(9*SK)):y+int(3*SK)]=(.75,1.,.92)
    a=o(156.48)
    if a-.10<t<a+.12:
        q=int(BH*.5*(ind3((t-a+.10)/.10) if t<a else 1-ud3((t-a)/.12))); I[:q]=(.03,.03,.032); I[BH-q:]=(.03,.03,.032)
    a=o(166.08)
    if a-.03<t<a+.05: I=I*.06
    a=o(169.62)
    if a-.13<t<a: I=I*(1-.95*sm(a-.13,a-.04,t))
    a=o(173.12)
    if a<=t<a+.22: I=iris(np.full_like(I,.02) if False else s14(min(t,a+.2)),I,ln(330,1500,ind3((t-a)/.22)*.8+.2*(t-a)/.22))
    a=o(176.44)
    if a-.14<t<a+.18: q=(t-a+.14)/.14 if t<a else 1-(t-a)/.18; q=kl(q)**2; I=zoom(I,1+.55*q,540,1290,(-70 if t<a else 60)*q)
    a=o(180.14)
    if a-.10<t<a+.12: q=(t-a+.10)/.10 if t<a else 1-(t-a)/.12; q=kl(q)**2; I=np.clip(ryst_blur(I,0.,140*q*SK),0,1) if q*140*SK>3 else I
    I=np.clip(I,0,1)
    if I.shape[1]!=W: I=cv2.resize(I.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)
    I=np.ascontiguousarray(I.astype(f32))
    if not ren: vandm(I); LY.maerkat(I,"POV: you're moving overseas with 23 kg",t,til=3.6,y=1520)
    return I
if __name__=='__main__':
    m=sys.argv[1]
    if m=='ark':
        L=[(billede(float(t))*255+.5).astype(np.uint8) for t in sys.argv[3:]]; br=int(os.environ.get('BR','300')); gem(sys.argv[2],L,int(os.environ.get('KOL','6')),br)
    elif m=='et': cv2.imwrite(sys.argv[2],(billede(float(sys.argv[3]))*255+.5).astype(np.uint8)[...,::-1])
    elif m=='del':
        a,b=int(sys.argv[2]),int(sys.argv[3]); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write((billede(i/FPS)*255+.5).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait(); print('faerdig',a,b)

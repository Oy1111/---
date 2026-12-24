from stier import HA,TING,MOTOR
from mur import *
from tekster import O,SLAG,LI,UD_
import udklip,skaerme,maerker
# sol og himmel gennem dagen
MORGEN=((1.52,1.43,1.27),(.41,.455,.53));DAG=((1.52,1.38,1.14),(.37,.41,.49));VARM=((1.58,1.25,.93),(.40,.40,.47));GYLDEN=((1.62,1.12,.76),(.43,.385,.45));SOLNED=((1.62,.80,.68),(.44,.32,.43));NAT=((.20,.29,.50),(.034,.047,.083))
def bl(a,b,k): return tuple(tuple(np.array(x)*(1-k)+np.array(y)*k) for x,y in zip(a,b))
def lyset(S,A,V,ls,eks=1.,E=None,bounce=.38,op=1.):
    v=V if V.ndim==3 else V[...,None];m=float(v[::8,::8].mean());L=A*HIM*(f32(ls[1])*op*(1+bounce*m))+S*v*(f32(ls[0])*eks)
    if E is not None: L+=E
    return L
def puls(t,fald=7.): return slag(t,SLAG,fald)
def rgba(b,h,g,px=1.):
    """tegn med skia -> (farve lineaert, alfa)"""
    S_=skia.Surface(int(b*px),int(h*px));c=S_.getCanvas();c.clear(0);c.scale(px,px);g(c);a=S_.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255;al=a[...,3];return np.power(np.clip(a[...,:3]/np.maximum(al[...,None],1e-3),0,1),2.2),al
def drejet(F,a,rot,sk=1.):
    h,w=a.shape;r=np.radians(rot);b,g=int(abs(w*np.cos(r))+abs(h*np.sin(r)))+4,int(abs(w*np.sin(r))+abs(h*np.cos(r)))+4;b,g=int(b*sk),int(g*sk);M=cv2.getRotationMatrix2D((w/2,h/2),-rot,sk);M[:,2]+=(b/2-w/2,g/2-h/2);return cv2.warpAffine(F,M,(b,g),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),cv2.warpAffine(a,M,(b,g),flags=cv2.INTER_LINEAR)
def bølge(t,a,b): return blod(d_(t,a,b))
# ============================================================ 1 TAG MIN HÅND: to haender finder hinanden og bliver til en fugl
PALM1=((-70,300,980,20,46,1),(1140,1760,900,-150,-30,4),(-90,1520,760,-28,30,7))
gA=p((3,20,34,22),(0,24,36,24),(-3,28,38,24),(-6,30,40,26),(58,26,0,16,20))
vF=p((9,6,8,6),(3,2,8,6),(-3,4,8,6),(-10,8,8,6),(30,26,0,14,16))
def fugl(f,x,y,st,hvem=('hun','ham')):
    """f=0 vingerne oppe, 1 nede"""
    K=((-24,50,-34),(0,70,-46),(34,98,-60));a,b,k=(K[0],K[1],f*2) if f<.5 else (K[1],K[2],f*2-1);rx,rz,l=[mix(q,r,k) for q,r in zip(a,b)];dx=.037*st;return [hun(ved(vF,led=(0,l)),x+dx,y,st,rx,0,-rz),han(ved(vF,led=(0,l)),x-dx,y,st,rx,0,rz,True)]
def flaks(t,T,op=.17):
    K=[(T[0]-.16,.25)]
    for i,a in enumerate(T): K.append((a+.02,1.));K.append((min(a+op,(T[i+1]-.05) if i+1<len(T) else a+op),0.))
    return nogle(t,K)
def moedes(t):
    """hans og hendes haand paa vej mod hinanden (ogsaa brugt i loopets sidste billeder)"""
    h=O('haand',2);gab=p((5,10,14,9),(0,12,16,10),(-6,15,18,11),(-13,18,20,12),(52,18,0,10,12));return nogle(t,[(-.42,han(gab,-640,1220,470,0,0,90,True)),(.30,han(gab,210,1196,470,0,0,84,True)),(h-.04,han(gab,322,1170,470,0,0,81,True)),(h+.10,han(gA,352,1158,470,0,0,80,True)),(.94,han(gA,352,1150,470,0,0,79,True)),(1.16,fugl(.6,540,1210,452)[1])]),nogle(t,[(-.42,hun(gab,1700,980,470,0,0,-100)),(.36,hun(gab,900,1080,470,0,0,-96)),(h-.04,hun(gab,790,1104,470,0,0,-94)),(h+.10,hun(gA,748,1112,470,0,0,-94)),(.94,hun(gA,748,1106,470,0,0,-93)),(1.16,fugl(.6,540,1210,452)[0])])
def s01(t):
    S,A=vaeg('white_stucco',1.6);V=vindue_()*palme(t,PALM1,16);h,l=O('haand',2),O('haand',3)
    if t<1.16:
        a,b=moedes(t);V=V*skygge([a,b])
    else:
        f=flaks(t,(O('haand',5),O('haand',6),O('haand',7),O('haand',8)));td=1.90;y=1210-70*bølge(t,1.2,1.8);u=d_(t,td,2.74);U=ind(u*.9)*.35+.65*blod(u)
        if t<td: V=V*skygge(fugl(f,540,y,452))
        else:
            V=V*skygge(fugl(f,540+330*U,y-1010*U-26*(1-f)*u,452*(1-.30*U)),s1=6.,kun=True);k=ind(d_(t,td-.02,td+.62));V=V*skygge([frem(q,(q[0],AABEN)+q[2:],bølge(t,td,td+.3)) for q in fugl(mix(f,.5,.7),540,y+1500*k+30*bølge(t,td,td+.2),452)])
    return lyset(S,A,V,MORGEN)
# ============================================================ 2 JAY SEAN: rigtig telefon i solen, skyggefingeren trykker play. RIDE IT: haanden rider paa boelgen
@R_(2)
def cover_(): return udklip.fra_np(cv2.cvtColor(cv2.resize(cv2.imread(HA+'/foto/ride-it.jpg'),(700,700)),cv2.COLOR_BGR2RGBA))
@R_(6)
def telefon(sek):
    g=lambda c:udklip.iphone(c,330,560,1020,skaerm=lambda q,w,h:skaerme.spotify(q,w,h,cover=cover_(),titel='Ride It',kunstner='Jay Sean',t=sek,T=193.,farve='#6b2434',start=1.),skygge=None)
    F,a=rgba(660,1120,g,1.);k=1020/1244;m=np.zeros_like(a);X,Y,w,h_,r=udklip.SK;x0,y0=330-301*k,560-622*k;S_=skia.Surface(660,1120);c=S_.getCanvas();c.clear(0);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0+X*k,y0+Y*k,w*k,h_*k),r*k,r*k),P());m=S_.toarray()[...,0].astype(f32)/255;return F,a,m
def ride_y(x,t): return 1330+64*np.sin(6.283*(x/760-.86*(t-3.62)))+20*np.sin(6.283*(x/330-1.5*t))
def s02(t):
    kb=bølge(t,3.10,3.30)
    if kb<1:
        S,A=vaeg('white_planks_clean',1.15,rot=90,maet=.25);S,A=S.copy(),A.copy();V=persienne(t,1.,13,-24.,9.)*.92+.05
        tryk=O('jay');F,a,m=telefon(int(max(0,t-tryk)*4)/4);rot=-6.;F2,a2=drejet(F,a,rot);_,m2=drejet(F,m,rot);x,y=540,1140+1300*kb**2;V=V.copy();paa_mur(S,A,V,np.where(m2[...,None]>.5,.085+0*F2,F2*.8),a2,x,y,26.)
        E=np.zeros((H,W,3),f32);laeg(E,F2*(1.15+.25*math.exp(-6*max(0,t-tryk))*(t>tryk)),m2,x-a2.shape[1]/2,y-a2.shape[0]/2)
        r=np.radians(rot);px,py=540-np.sin(r)*285,1140+np.cos(r)*285;k=nogle(t,[(2.30,260.),(tryk-.03,0.),(tryk+.10,0.),(tryk+.34,190.)]);st=600;q=np.radians(-34);tx,ty=np.sin(q),-np.cos(q);Hv=skygge([hun(ved(PEG,led=(0,10)),px-tx*st*.90-tx*k,py-ty*st*.90-ty*k*.9,st,0,0,-34)],s0=2.6+k*.035,s1=16+k*.05);V*=Hv;E*=(.20+.80*Hv)[...,None];LA=lyset(S,A,V,DAG,E=E)
        if kb<=0: return LA
    S,A=vaeg('white_stucco',1.6,dx=.4);x,y=gitter();yb=ride_y(x,t);vand_=vandlys(t*1.4,1.5);und=blod_(( y-yb)/11);und2=blod_((y-(ride_y(x*1.12+300,t*1.1)+190))/16);V=(1-und)+und*(.05+.62*vand_)*(1-.45*und2);V=V*vindue_(540,880,1500,2300,1,1,0.,-6.,.1,20.)
    xh=nogle(t,[(3.0,-260.),(3.56,170.),(4.40,330.),(4.98,560.)]);i=lambda q:float(1330+64*np.sin(6.283*(q/760-.86*(t-3.62)))+20*np.sin(6.283*(q/330-1.5*t)));g=np.degrees(np.arctan2(i(xh+300)-i(xh+40),260));fl=p((2,6,8,5),(0,6,8,5),(-2,7,9,5),(-4,9,10,6),(24,26,0,6,6));V=V*skygge([hun(ved(fl,led=(16-.5*g,0)),xh,min(i(xh+150),i(xh+330))-128,560,0,-90,90+1.1*g,True)],s0=3.,s1=9.);LB=lyset(S,A,V,DAG)
    return LB if kb>=1 else LA*(1-kb)+LB*kb
def blod_(q): q=np.clip(q*.5+.5,0,1);return q*q*(3-2*q)
# ============================================================ 3 KÆRLIGHED: haenderne danner et hjerte, solen skinner lyseroed igennem. NEJ TIL: fingeren siger nej
hj=p((0,48,40,14),(0,54,45,18),(0,52,45,18),(0,40,36,16),(8,70,0,-12,-8),led=(-22,0))
def hul(V):
    """det lukkede hul mellem haenderne som maske"""
    q=cv2.resize(V,(270,480),interpolation=cv2.INTER_AREA);m=(cv2.erode(q,np.ones((5,5),np.uint8))<.62).astype(np.uint8);n,lab=cv2.connectedComponents((1-m).astype(np.uint8),connectivity=4);k=lab[300:352,128:142];k=k[k>0]
    if not len(k): return None
    l=np.bincount(k).argmax();M=lab==l
    if M[0].any() or M[-1].any() or M[:,0].any() or M[:,-1].any(): return None
    return cv2.resize(cv2.GaussianBlur(cv2.dilate(M.astype(f32),np.ones((9,9),f32)),(0,0),1.6),(W,H),interpolation=cv2.INTER_CUBIC)
def s03(t):
    S,A=vaeg('painted_plaster_wall',1.3);V=np.clip(loevlys(t,5,130)*.55+.80*vindue_(540,1060,980,1500,1,1,0.,-5.,.08,26.),0,1);n=[O('nej',i) for i in(4,5,6,7)];b=.55*slag(t,SLAG,9)
    kn=bølge(t,n[0]-.26,n[0]-.02);ti=bølge(t,4.78,5.03);st=700;dx=300*(1-ti)-6*b
    A1=han(hj,HJX[0]-dx,1500,st,0,90,HJX[1]);B1=hun(hj,1080-HJX[0]+dx+HJX[2],1500,st*1.03,0,90,-HJX[1],True)
    w=nogle(t,[(n[0]-.16,0),(n[0],-17),(n[1],17),(n[2]-.26,2),(n[2],-17),(n[3],17),(n[3]+.3,0)])
    if kn>0: A1=(A1[0],)+frem(A1,han(ved(PEG,led=(0,w*.8)),540,1560,600,0,0,w),kn)[1:];B1=(B1[0],bland(hj,SLAP,kn),B1[2]+620*kn,1500+80*kn)+B1[4:]
    s_=skygge([A1,B1],s0=3.);V=V*s_;c=bølge(t,4.96,5.14)*(1-bølge(t,n[0]-.30,n[0]-.18));h=hul(s_) if c>0 else None
    if h is not None: V=(V+.35*h*(1-V))[...,None]*(1-(h*c)[...,None]*(1-f32((1.12+.22*b,.24+.05*b,.36))))
    return lyset(S,A,V,DAG)
HJX=(113.,36.,0.)
# ============================================================ 4 IND I FLYET: skodden skubbes op, og solen fra tre flyvinduer vugger paa vaeggen, mens haanden siger kom
@R_(1)
def kabine():
    x,y=gitter();cx,cy=540.,1235.
    def rr(b,h,r): qx=np.abs(x-cx)-b+r;qy=np.abs(y-cy)-h+r;return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
    d=rr(235,318,175);sm=lambda q,a,b:blod_np((q-a)/(b-a));Hj=30*(1-sm(d,74,132))-84*(1-sm(d,-20,46))+5*np.exp(-((d-150)/3)**2)*-1+6*sm(np.abs(x-540),505,513);Hj=cv2.GaussianBlur(Hj.astype(f32),(0,0),2.);nx,ny=-cv2.Sobel(Hj,cv2.CV_32F,1,0,ksize=3)/8,-cv2.Sobel(Hj,cv2.CV_32F,0,1,ksize=3)/8;nz=1/np.sqrt(nx*nx+ny*ny+1);l=np.array(SOL);l=l/np.linalg.norm(l);nl=np.clip((nx*l[0]+ny*l[1]+l[2])*nz/l[2],0,2);al=.62*(1+.025*(stoej(W,H,7,8,2)-.5));ao=1-.50*np.exp(-((d-4)/34)**2)*(d>-40);f=np.stack([al*1.0,al*.985,al*.955],2);S=f*nl[...,None]*(.6+.4*ao)[...,None];A=f*ao[...,None]*(.86+.14*np.clip(ny*2+.5,0,1))[...,None];return S.astype(f32),A.astype(f32),d.astype(f32)
def blod_np(q): q=np.clip(q,0,1);return q*q*(3-2*q)
@R_(1)
def udsigt():
    I=cv2.imread(HA+'/hent/h/kloofendal_48d_partly_cloudy_puresky.hdr',cv2.IMREAD_UNCHANGED);h,w=I.shape[:2];q=I[int(h*.335):int(h*.505),int(w*.05):int(w*.40)][...,::-1];q=cv2.resize(q,(1500,900),interpolation=cv2.INTER_CUBIC);q=q/np.percentile(q,92)*1.15;g=q.mean(2,keepdims=True);return np.clip(g+(q-g)*.8,0,4).astype(f32)
@R_(1)
def vinge():
    """flyvingen med Turkish Airlines paa vingespidsen"""
    def g(c):
        sh=lambda p0,p1,f:skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(*p0),skia.Point(*p1)],[skia.ColorSetRGB(*q) for q in f]));sti=lambda *q:(lambda P_:(P_.moveTo(*q[0]),[P_.lineTo(*z) for z in q[1:]],P_.close(),P_)[-1])(skia.Path())
        c.drawPath(sti((700,560),(212,322),(176,318),(182,334),(700,760)),sh((300,300),(420,640),[(226,230,236),(176,184,196),(120,130,146)]))
        for a,b in(((640,588),(236,350)),((676,640),(260,384))): c.drawLine(*a,*b,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(150,92,100,116),StrokeWidth=2.2,Style=skia.Paint.kStroke_Style))
        for i in range(5): c.drawLine(330+66*i,402+44*i,318+66*i,424+50*i,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(130,92,100,116),StrokeWidth=2.,Style=skia.Paint.kStroke_Style))
        P_=skia.Path();P_.moveTo(178,330);P_.cubicTo(150,300,120,180,104,92);P_.lineTo(158,100);P_.cubicTo(180,190,200,280,250,342);P_.close();c.drawPath(P_,sh((100,90),(240,330),[(214,24,40),(196,16,34),(150,10,26)]));c.save();c.translate(116,138);c.rotate(9);c.scale(.058,.058);maerker._flad(c,'turkish-airlines','#ffffff');c.restore()
    F,a=rgba(700,800,g,1.);return F*1.25,a
def kom(k):
    """fingrene ruller ind en ad gangen, lillefingeren foerst"""
    q=[float(np.clip(k*1.75-.25*i,0,1)) for i in(3,2,1,0)];f=lambda z,sp_:(sp_,8+60*z,10+78*z,8+44*z);return p(f(q[0],0),f(q[1],0),f(q[2],0),f(q[3],-2),(66,-4,0,0,2))
def s04(t):
    f=O('fly',2);kb=bølge(t,8.02,8.20)
    if kb<1:
        S,A,d=kabine();k=ud(d_(t,f-.10,f+.24));yb,yt=1235+318+20,1235-318-40;ys=mix(yb,yt+70,k);x,y=gitter();inde=np.clip(.5-d/2.2,0,1);E=np.zeros((H,W,3),f32);U=udsigt();x0,y0=int(300-235),0;rx=int(120+60*(t-7.3));sky=U[60:60+680,rx:rx+500];M=np.zeros((H,W,3),f32);M[900:1580,290:790]=sky;Fv,av=vinge();fv=cv2.resize(Fv,None,fx=.80,fy=.80,interpolation=cv2.INTER_AREA);va=cv2.resize(av,None,fx=.80,fy=.80,interpolation=cv2.INTER_AREA);laeg(M,fv,va,292,1030+5*np.sin(5*t));fri=inde*np.clip((y-ys)/2+.5,0,1);E+=M*fri[...,None]*1.05
        # skodden
        sk=inde*(1-np.clip((y-ys)/2+.5,0,1));al=.50*np.ones((H,W),f32);r_=(y-(ys-46))/13.;ny=np.exp(-r_*r_)*r_*1.5;nl=np.clip(1-ny*.8,.2,1.8);S=S*(1-inde[...,None])+(al*nl*sk)[...,None]*f32((1,.98,.94));A=A*(1-(inde)[...,None])+(al*sk*(.75+.25*nl))[...,None]*f32((1,.98,.94))+E*0
        V=np.ones((H,W),f32)*.55*himmel(1.,.6,1.1,.8)[...,0];ph=p((2,24,34,18),(0,24,34,18),(-2,26,36,18),(-4,28,38,20),(30,34,0,20,26));V=V*skygge([han(ph,430,ys+330+30*(t<f-.1),520,0,0,8+6*k)],s0=5.,s1=17.);skaer=1+1.0*k;LA=lyset(S,A,V,((1.35,1.24,1.06),(.42,.45,.52)),eks=.62*skaer,E=E,op=.62*skaer)
        if kb<=0: return LA
    S,A=vaeg('white_stucco',1.6,dx=.7);T=[O('fly',4),O('fly',5),10.06]
    vug=46*np.sin(1.9*(t-8.0))+sum(-34*math.exp(-3.2*(t-a))*math.sin(7*(t-a)) for a in T if t>a);tip=2.2*np.sin(1.3*(t-8.3))
    def g(c):
        c.translate(560,1190+vug);c.rotate(-7+tip)
        for i in(-1,0,1): c.save();c.translate(640*i+26*(t-9),-62*i*0);c.skew(-.12,0);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-262,-390,524,780),215,215),P());c.restore()
    V=np.clip(gobo(g,9.),0,1);op_=.16*vindue_(540,300,1500,900,1,1,0,-7,.1,60.)
    K=[(8.0,0.)]
    for a in T: K+=[(a-.10,0.),(a+.09,1.),(a+.30,.1)]
    K+=[(10.55,0.)] if K[-1][0]<10.55 else [];k=nogle(t,K);x=nogle(t,[(8.0,-200.),(8.2,236.),(10.3,246.),(10.75,-420.)])
    V=V*skygge([han(ved(kom(k),led=(-12-10*k,0)),x+16*k,1330-22*k,600,0,90,60-10*k,True)],s0=3.)+op_*(1-V);sv=blod(d_(t,10.50,10.95));LB=lyset(S,A,V,bl(DAG,VARM,sv))
    return LB if kb>=1 else LA*(1-kb)+LB*kb

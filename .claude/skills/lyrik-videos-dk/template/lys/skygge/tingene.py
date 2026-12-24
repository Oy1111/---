"""TINGENE: alt det, haandens skygge kan roere ved, og overgangene i lyset. Lavet til Hajde, og klar til den naeste video. Se README.md for et eksempel paa hver.
En ting er (farve lineaert, alfa) og laegges paa muren med paa_mur(S,A,V,F,a,x,y,hoejde): saa faar den murens sol og kaster selv skygge."""
from mur import *
TING=os.environ.get('LYS_TING',os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'ting'));sys.path.insert(0,TING)
import udklip,skaerme,maerker
from lys import _ordlag
# ------------------------------------------------ lys og smaating, som alle scener bruger
MORGEN=((1.52,1.43,1.27),(.41,.455,.53));DAG=((1.52,1.38,1.14),(.37,.41,.49));VARM=((1.58,1.25,.93),(.40,.40,.47));GYLDEN=((1.62,1.12,.76),(.43,.385,.45));SOLNED=((1.62,.80,.68),(.44,.32,.43));NAT=((.20,.29,.50),(.034,.047,.083))
def bl(a,b,k): return tuple(tuple(np.array(x)*(1-k)+np.array(y)*k) for x,y in zip(a,b))
def lyset(S,A,V,ls,eks=1.,E=None,bounce=.38,op=1.):
    v=V if V.ndim==3 else V[...,None];m=float(v[::8,::8].mean());L=A*HIM*(f32(ls[1])*op*(1+bounce*m))+S*v*(f32(ls[0])*eks)
    if E is not None: L+=E
    return L
def rgba(b,h,g,px=1.):
    """tegn med skia -> (farve lineaert, alfa)"""
    S_=skia.Surface(int(b*px),int(h*px));c=S_.getCanvas();c.clear(0);c.scale(px,px);g(c);a=S_.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255;al=a[...,3];return np.power(np.clip(a[...,:3]/np.maximum(al[...,None],1e-3),0,1),2.2),al
def drejet(F,a,rot,sk=1.):
    h,w=a.shape;r=np.radians(rot);b,g=int(abs(w*np.cos(r))+abs(h*np.sin(r)))+4,int(abs(w*np.sin(r))+abs(h*np.cos(r)))+4;b,g=int(b*sk),int(g*sk);M=cv2.getRotationMatrix2D((w/2,h/2),-rot,sk);M[:,2]+=(b/2-w/2,g/2-h/2);return cv2.warpAffine(F,M,(b,g),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),cv2.warpAffine(a,M,(b,g),flags=cv2.INTER_LINEAR)
def blod_(q): q=np.clip(q*.5+.5,0,1);return q*q*(3-2*q)
def blod_np(q): q=np.clip(q,0,1);return q*q*(3-2*q)
# ------------------------------------------------ haender og hoveder
vF=p((9,6,8,6),(3,2,8,6),(-3,4,8,6),(-10,8,8,6),(30,26,0,14,16))
def fugl(f,x,y,st,hvem=('hun','ham')):
    """f=0 vingerne oppe, 1 nede"""
    K=((-24,50,-34),(0,70,-46),(34,98,-60));a,b,k=(K[0],K[1],f*2) if f<.5 else (K[1],K[2],f*2-1);rx,rz,l=[mix(q,r,k) for q,r in zip(a,b)];dx=.037*st;return [hun(ved(vF,led=(0,l)),x+dx,y,st,rx,0,-rz),han(ved(vF,led=(0,l)),x-dx,y,st,rx,0,rz,True)]
hd=p((9,30,96,60),(-4,2,5,4),(4,3,5,4),(-20,4,8,6),(76,6,0,6,14),led=(0,-20))
def hund(mund,x,y,st,rul=0.,oere=0.):
    f=(mix(3,-26,mund),mix(4,2,mund),8,6);return [hun(ved(hd,Pinky=f,Thumb=(76+oere,6,0,6,14)),x,y,st,0,0,-92+rul),han(ved(hd,Pinky=f,Thumb=(62+oere,6,0,2,8)),x+.035*st,y+.014*st,st,0,0,-92+rul)]
def hul(V):
    """det lukkede hul mellem haenderne som maske"""
    q=cv2.resize(V,(270,480),interpolation=cv2.INTER_AREA);m=(cv2.erode(q,np.ones((5,5),np.uint8))<.62).astype(np.uint8);n,lab=cv2.connectedComponents((1-m).astype(np.uint8),connectivity=4);k=lab[300:352,128:142];k=k[k>0]
    if not len(k): return None
    l=np.bincount(k).argmax();M=lab==l
    if M[0].any() or M[-1].any() or M[:,0].any() or M[:,-1].any(): return None
    return cv2.resize(cv2.GaussianBlur(cv2.dilate(M.astype(f32),np.ones((9,9),f32)),(0,0),1.6),(W,H),interpolation=cv2.INTER_CUBIC)
def haar_vind(q,x,st,t,k=1.):
    u=np.clip((x-.36*st-q[:,0])/st,0,2);q=q.copy();q[:,1]+=k*st*(.10*np.sin(2.4*t-3.2*u)*u+.04*np.sin(5.1*t-6*u)*u-.10*u*(1+math.sin(1.3*t))*.5);q[:,0]-=k*st*.05*u*(1+np.sin(1.9*t-2*u));return q
# ------------------------------------------------ lys gennem noget
@R_(1)
def kabine():
    x,y=gitter();cx,cy=540.,1235.
    def rr(b,h,r): qx=np.abs(x-cx)-b+r;qy=np.abs(y-cy)-h+r;return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
    d=rr(235,318,175);sm=lambda q,a,b:blod_np((q-a)/(b-a));Hj=30*(1-sm(d,74,132))-84*(1-sm(d,-20,46))+5*np.exp(-((d-150)/3)**2)*-1+6*sm(np.abs(x-540),505,513);Hj=cv2.GaussianBlur(Hj.astype(f32),(0,0),2.);nx,ny=-cv2.Sobel(Hj,cv2.CV_32F,1,0,ksize=3)/8,-cv2.Sobel(Hj,cv2.CV_32F,0,1,ksize=3)/8;nz=1/np.sqrt(nx*nx+ny*ny+1);l=np.array(SOL);l=l/np.linalg.norm(l);nl=np.clip((nx*l[0]+ny*l[1]+l[2])*nz/l[2],0,2);al=.62*(1+.025*(stoej(W,H,7,8,2)-.5));ao=1-.50*np.exp(-((d-4)/34)**2)*(d>-40);f=np.stack([al*1.0,al*.985,al*.955],2);S=f*nl[...,None]*(.6+.4*ao)[...,None];A=f*ao[...,None]*(.86+.14*np.clip(ny*2+.5,0,1))[...,None];return S.astype(f32),A.astype(f32),d.astype(f32)
@R_(1)
def udsigt():
    I=cv2.imread(HENT+'/h/kloofendal_48d_partly_cloudy_puresky.hdr',cv2.IMREAD_UNCHANGED);h,w=I.shape[:2];q=I[int(h*.335):int(h*.505),int(w*.05):int(w*.40)][...,::-1];q=cv2.resize(q,(1500,900),interpolation=cv2.INTER_CUBIC);q=q/np.percentile(q,92)*1.15;g=q.mean(2,keepdims=True);return np.clip(g+(q-g)*.8,0,4).astype(f32)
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
@R_(1)
def kirkerude():
    """farvet lys: én stor spidsbue, et kors af bly og store ruder i hvidt og rosa"""
    def g(c):
        c.translate(540,960);c.rotate(-6);c.skew(-.08,0);c.translate(-540,-960);b,x,y,h=900,540,300,1500;q=skia.Path();q.moveTo(x-b/2,y+h);q.lineTo(x-b/2,y+b*.70);q.cubicTo(x-b/2,y+b*.30,x-b*.22,y+b*.04,x,y-b*.16);q.cubicTo(x+b*.22,y+b*.04,x+b/2,y+b*.30,x+b/2,y+b*.70);q.lineTo(x+b/2,y+h);q.close();c.save();c.clipPath(q,True);f=[(255,238,232),(255,176,190),(255,226,220),(250,120,150),(255,205,208),(255,150,172)]
        for i,(x0,x1) in enumerate(((x-b/2,x-b*.25),(x-b*.25,x),(x,x+b*.25),(x+b*.25,x+b/2))):
            for j,(y0,y1) in enumerate(((y-200,y+380),(y+380,y+760),(y+760,y+1130),(y+1130,y+h))): c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(*f[(i*2+j*3+(i==1)+(i==2))%6 if i in(0,3) else (0,4,2,0)[j]])))
        s_=lambda w:skia.Paint(AntiAlias=True,Color=0xFF000000,StrokeWidth=w,Style=skia.Paint.kStroke_Style)
        for u in(-.25,.25): c.drawLine(x+u*b,y-200,x+u*b,y+h,s_(13))
        for v in(760,1130): c.drawLine(x-b/2,y+v,x+b/2,y+v,s_(13))
        c.drawLine(x,y-200,x,y+h,s_(38));c.drawLine(x-b/2,y+380,x+b/2,y+380,s_(38));c.restore()
    q=gobo(g,8.,2,farve=True);return np.power(np.clip(q,0,1),2.0)*1.12
def tremmer(k,s=6.):
    def g(c):
        c.clear(0xFFFFFFFF);z=P(0.,Style=skia.Paint.kStroke_Style,StrokeWidth=46,StrokeCap=skia.Paint.kRound_Cap)
        for i in range(-1,8):
            x0=64+i*158.7;sd=1 if x0>540 else -1;am=sd*k*300*math.exp(-max(0,abs(x0-540)-60)/230);q=skia.Path()
            for j in range(61): y=-40+j*2000/60;x=x0+(y-960)*.045+am*math.exp(-((y-1240)/400)**2);q.lineTo(x,y) if j else q.moveTo(x,y)
            c.drawPath(q,z)
        for y in(70,1845): c.drawLine(-20,y,1100,y+16,P(0.,Style=skia.Paint.kStroke_Style,StrokeWidth=52))
    return gobo(g,s)
def disko(t,s=5.):
    n=0;S_=skia.Surface(W//3,H//3);c=S_.getCanvas();c.clear(0xFF000000);c.scale(1/3,1/3);r=np.random.default_rng(6)
    for j in range(-7,8):
        for i in range(26):
            th=j*.155;ph=(i/26+(.5/26)*(j%2))*6.283+t*.62;X=math.tan(max(-1.35,min(1.35,((ph+math.pi)%6.283)-math.pi))) if abs(((ph+math.pi)%6.283)-math.pi)<1.35 else None
            if X is None: continue
            d=math.sqrt(1+X*X);x=540+X*620;y=560+math.tan(th)*d*900
            if not(-120<x<1200 and -120<y<2040): continue
            w=30*(1+.35*X*X);h=36*d;vv=math.degrees(math.atan2(y-560,x-540+1e-6))*.0;c.save();c.translate(x,y);c.rotate(math.degrees(math.atan(math.tan(th)*X/d))*1.0);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w,-h/2,2*w,h),9,9),P(.55+.45*((i*7+j*3)%5)/4));c.restore()
    a=S_.toarray()[...,0].astype(f32)/255;return cv2.resize(cv2.GaussianBlur(a,(0,0),s/3),(W,H),interpolation=cv2.INTER_CUBIC)
def rudeM(i,j,kol=2,rk=3,spr=.035,x=540,y=960,b=960,h=1750,vip=-9.,sk=.14): return skraa(x,y,b,h,vip,sk),i/kol+spr/2,j/rk+spr*b/h/2,(i+1)/kol-spr/2,(j+1)/rk-spr*b/h/2
@R_(8)
def lysbillede(navn,x0,y0,b,h,i,j):
    """et billede, der skinner gennem én rude og ligger paa muren: (farve 0-1, maske)"""
    I=cv2.imread(navn)[y0:y0+h,x0:x0+b];I=lin(I)[...,::-1].copy();M,u0,v0,u1,v1=rudeM(i,j);q=f32([(M@np.array([u,v,1.]))[:2] for u,v in((u0,v0),(u1,v0),(u0,v1))]);T=cv2.getAffineTransform(f32([[0,0],[b,0],[0,h]]),q);k=max(1.,b/ (480*1.1));I=cv2.GaussianBlur(I,(0,0),.5*k) if k>1.2 else I
    F=cv2.warpAffine(I,T,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(np.ones((h,b),f32),T,(W,H),flags=cv2.INTER_LINEAR);return cv2.GaussianBlur(F,(0,0),1.5).astype(f32),cv2.GaussianBlur(m,(0,0),2.4)
# ------------------------------------------------ rigtige ting paa muren: (farve lineaert, alfa) til paa_mur() eller over()
def over(L,V,ls,F,a,x,y,hoejde=8.,moerk=.9,eks=1.):
    h,w=a.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));m=int(hoejde*2+30);S=np.zeros((H,W,3),f32);A=S.copy();M=np.zeros((H,W),f32);u0,v0,u1,v1=max(x0,0),max(y0,0),min(x0+w,W),min(y0+h,H)
    if u1<=u0 or v1<=v0: return L
    M[v0:v1,u0:u1]=a[v0-y0:v1-y0,u0-x0:u1-x0];q=F[v0-y0:v1-y0,u0-x0:u1-x0];S[v0:v1,u0:u1]=q;A[v0:v1,u0:u1]=q;ya,yb,xa,xb=max(0,v0-m),min(H,v1+m),max(0,u0-m),min(W,u1+m);dx,dy=-SOL[0]/SOL[2]*hoejde,-SOL[1]/SOL[2]*hoejde
    k=skygge_af(M[ya:yb,xa:xb],dx,dy,max(1.6,hoejde*.17),moerk);mv=float(np.mean(V[::16,::16]));bund=(f32(ls[1])*(1+.38*mv));top=bund+f32(ls[0])*.9;L[ya:yb,xa:xb]*=1-(1-k)[...,None]*(1-M[ya:yb,xa:xb,None])*(1-bund/top);P_=lyset(S,A,V,ls,eks=eks);L*=1-M[...,None];L+=P_*M[...,None];return L
@R_(3)
def ur_(gl):
    g=lambda c:udklip.ur(c,130,240,214,tid=(10,9),sek=None,glans=gl if gl>=0 else None,skygge=None);return rgba(260,480,g,2.)
@R_(1)
def plade_():
    def g(c):
        r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(6,6,268,888),30,30);c.drawRRect(r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(280,900)],[skia.ColorSetRGB(247,244,236),skia.ColorSetRGB(226,221,210)])));c.drawRRect(r,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(120,116,110),StrokeWidth=4,Style=skia.Paint.kStroke_Style))
        for y in(36,864): c.drawCircle(140,y,11,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(150,147,142)));c.drawLine(132,y-4,148,y+4,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(70,68,66),StrokeWidth=3,Style=skia.Paint.kStroke_Style))
        f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/inter-600.ttf'),34);s=skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(24,22,22))
        for i in range(26):
            y=744-i*24.8;l=46 if i%5==0 else 24;c.drawLine(168,y,168+l,y,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(24,22,22),StrokeWidth=4 if i%5==0 else 2.4,Style=skia.Paint.kStroke_Style));c.drawLine(112,y,112-l*.6,y,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(24,22,22),StrokeWidth=3 if i%5==0 else 2,Style=skia.Paint.kStroke_Style))
            if i%5==0: q=str(i*10);c.drawString(q,78-f.measureText(q),y+12,f,s)
        c.drawString('°C',206,94,f,s)
        c.save();c.translate(140-62,820);c.scale(.124,.124);maerker._flad(c,'ikea') if 'ikea' in maerker.BIB else None;c.restore()
    return rgba(280,900,g,1.)
def termo(k,gloed=0.):
    F,a=plade_();F=F.copy();S_=skia.Surface(280,900);c=S_.getCanvas();c.clear(0);L=lambda q,x0=118,x1=162:skia.GradientShader.MakeLinear([skia.Point(x0,0),skia.Point(x1,0)],[skia.ColorSetARGB(*z) for z in q]);rr=lambda x,y,b,h,r:skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,b,h),r,r)
    c.drawRRect(rr(122,92,36,700,18),skia.Paint(AntiAlias=True,Shader=L([(255,150,152,158),(255,232,235,238),(255,196,200,204),(255,120,122,128)])));top=mix(744,112,k)
    c.drawRRect(rr(130,top,20,776-top,9),skia.Paint(AntiAlias=True,Shader=L([(255,120,6,18),(255,226,24,46),(255,190,12,34),(255,90,2,12)],130,150)));c.drawCircle(140,780,34,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(128,768),44,[skia.ColorSetRGB(255,70,86),skia.ColorSetRGB(196,10,32),skia.ColorSetRGB(92,2,14)])))
    c.drawRRect(rr(127,96,6,680,3),skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(170,255,255,255)));c.drawCircle(127,766,7,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(200,255,255,255)))
    q=S_.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255;al=q[...,3:];F=F*(1-al)+np.power(q[...,:3]/np.maximum(al,1e-3),2.2)*al;return F,a
@R_(4)
def kontakt(tr):
    n=460;y,x=np.mgrid[0:n,0:n].astype(f32);x-=n/2;y-=n/2
    def rr(b,r): qx=np.abs(x)-b+r;qy=np.abs(y)-b+r;return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
    d=rr(212,16);i=rr(160,9);sm=lambda q,a,b:blod_np((q-a)/(b-a));hj_=14*(1-sm(d,-7,1))-13*np.exp(-(i/3.2)**2)+7*(1-sm(i,-9,-1));tilt=(1 if tr else -1)*.085*(i<-2);nx,ny=-cv2.Sobel(hj_.astype(f32),cv2.CV_32F,1,0,ksize=3)/8,-cv2.Sobel(hj_.astype(f32),cv2.CV_32F,0,1,ksize=3)/8+tilt*np.where(np.abs(y)<400,1,1);l=np.array(SOL);l=l/np.linalg.norm(l);nz=1/np.sqrt(nx*nx+ny*ny+1);nl=np.clip((nx*l[0]+ny*l[1]+l[2])*nz/l[2],0,2.2);gap=1-.80*np.exp(-(i/2.6)**2);f=.80*nl*gap
    F=np.repeat(f[...,None],3,2)*f32((1,.992,.97));F+=.10*np.clip(1-np.abs(y+(150 if tr else -150))/12,0,1)[...,None]*(i<-6)[...,None];return F.astype(f32),np.clip(.5-d,0,1).astype(f32)
@R_(8)
def aarside(aar,ny=False):
    b,h=640,700
    def g(c):
        c.drawRect(skia.Rect.MakeWH(b,h),skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(250,248,243)));f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/anton.ttf'),300);f2=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/inter-600.ttf'),25);s=str(aar);w=f.measureText(s);c.save();c.translate(b/2,345);c.scale(min(1.,560/w),1.);c.drawString(s,-w/2,0,f,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(*( (214,38,78) if ny else (24,22,24)))));c.restore();m=['JAN','FEB','MAR','APR','MAJ','JUN','JUL','AUG','SEP','OKT','NOV','DEC']
        for i,q in enumerate(m): x,y=74+(i%6)*98.5,436+(i//6)*122;c.drawString(q,x-f2.measureText(q)/2+0,y,f2,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(60,58,60)));[c.drawRect(skia.Rect.MakeXYWH(x-33+10*(k%7),y+14+13*(k//7),6,6),skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(*( (214,38,78) if k%7==6 else (150,147,146))))) for k in range(30)]
        c.drawLine(0,74,b,74,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(110,120,116,112),StrokeWidth=2,Style=skia.Paint.kStroke_Style,PathEffect=skia.DashPathEffect.Make([7,6],0)))
    F,a=rgba(b,h,g);F=F*(1-.05*stoej(b,h,240,aar,2)[...,None])*(.985+.03*stoej(b,h,5,aar+1,2)[...,None]);return F.astype(f32),a
@R_(1)
def ryg_():
    def g(c):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(4,4,680,84),8,8),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,88)],[skia.ColorSetRGB(236,60,96),skia.ColorSetRGB(206,34,72),skia.ColorSetRGB(150,20,48)])))
        for x in(120,344,568): c.drawCircle(x,46,15,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x-5,40),18,[skia.ColorSetRGB(250,250,250),skia.ColorSetRGB(170,172,178),skia.ColorSetRGB(84,86,92)])))
    return rgba(688,92,g)
def guldring(b,h,band,for_=True,px=2,v=0.):
    """ringen set lidt ovenfra: forreste og bageste bue. (farve, alfa)"""
    w=int((b+8)*px);hh=int((h+band+8)*px);y,x=np.mgrid[0:hh,0:w].astype(f32);x=(x/px-4-b/2)/(b/2);y=y/px-4;e=np.sqrt(np.clip(1-x*x,0,1));f=h/2+(1 if for_ else -1)*e*h/2;m=np.clip((y-f)*px+.5,0,1)*np.clip((f+band-y)*px+.5,0,1)*(np.abs(x)<1);th=np.arcsin(np.clip(x,-1,1))+v;s=(y-f)/band;rund_=1-.55*(2*s-1)**4
    g=.34+.95*np.exp(-((th+.62)/.17)**2)+.60*np.exp(-((th-.50)/.13)**2)+.35*np.exp(-((th+.05)/.42)**2)-.20*np.exp(-((th-.95)/.25)**2)+.45*np.exp(-((th-1.32)/.10)**2);g=np.clip(g*rund_,.03,2.)*(1 if for_ else .42);F=np.stack([g*1.02,g*.70,g*.26],2)+np.clip(g-.95,0,1)[...,None]*f32((.4,.55,.7));return F.astype(f32),(m*np.clip((1-np.abs(x))*30,0,1)).astype(f32)
@R_(1)
def hylde():
    h=150;y,x=np.mgrid[0:h,0:W].astype(f32);al=.66*(1+.10*(stoej(W,h,220,3,3)-.5)+.05*(stoej(W,h,9,4,2)-.5));lys_=np.where(y<20,1.25,np.where(y<104,.80-.0012*(y-20),.32));F=(al*lys_)[...,None]*f32((1,.985,.95));a=np.clip((y+.5),0,1)*np.clip(106-y,0,1);return F.astype(f32),a.astype(f32)
@R_(6)
def print_(fil,x0,y0,b,h,B=640):
    """et fotografi paa papir med hvid kant og tape"""
    I=cv2.imread(fil)[y0:y0+h,x0:x0+b];g=int(B*h/b);I=cv2.resize(I,(B,g),interpolation=cv2.INTER_CUBIC);k=20;F=np.ones((g+2*k,B+2*k,3),f32)*.86;F[k:-k,k:-k]=lin(I)[...,::-1]*.86+.012;F*=(1-.05*(stoej(B+2*k,g+2*k,300,4,2)[...,None]));return F,np.ones(F.shape[:2],f32)
def tape(F,a,rot):
    """to stykker malertape i hjoernerne"""
    h,w=a.shape;m=70;F2=np.ones((h+2*m,w+2*m,3),f32)*.5;a2=np.zeros((h+2*m,w+2*m),f32);F2[m:-m,m:-m]=F;a2[m:-m,m:-m]=a
    for cx,cy,v in((m+30,m+16,-42),(w+m-30,m+16,40)):
        t_,al=rgba(190,62,lambda c:c.drawRect(skia.Rect.MakeXYWH(4,6,180,50),skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(222,236,221,186))));t_,al=drejet(t_,al,v);laeg(F2,t_*(1-.10*stoej(al.shape[1],al.shape[0],9,3,2)[...,None]),al,cx-al.shape[1]/2,cy-al.shape[0]/2);y0,x0=int(cy-al.shape[0]/2),int(cx-al.shape[1]/2);U=a2[y0:y0+al.shape[0],x0:x0+al.shape[1]];U[:]=np.maximum(U,al[:U.shape[0],:U.shape[1]])
    return drejet(F2,a2,rot)
@R_(1)
def plaster():
    """et rigtigt plaster: vaevet stof, huller og en pude i midten"""
    b,h=470,150;y,x=np.mgrid[0:h+20,0:b+20].astype(f32);x-=b/2+10;y-=h/2+10;R=h/2;d=np.hypot(np.maximum(np.abs(x)-b/2+R,0),y)-R;pude=np.maximum(np.abs(x)-88,np.abs(y)-60);Hj=7*blod_np(-d/9)+7*blod_np(-pude/20)+.55*np.sin(x*1.25)*np.sin(y*1.25)+1.3*(stoej(b+20,h+20,60,4,2)-.5);hul=np.zeros_like(x)
    for i in range(-9,10):
        for j in(-1.5,-.5,.5,1.5):
            X=i*23.+(11.5 if int(j+1.5)%2 else 0);Y=j*30
            if abs(X)>104: hul=np.maximum(hul,np.clip(3.2-np.hypot(x-X,y-Y)+.5,0,1)*(d<-10))
    nx,ny=-cv2.Sobel(Hj.astype(f32),cv2.CV_32F,1,0,ksize=3)/8,-cv2.Sobel(Hj.astype(f32),cv2.CV_32F,0,1,ksize=3)/8;l=np.array(SOL);l=l/np.linalg.norm(l);nl=np.clip((nx*l[0]+ny*l[1]+l[2])/np.sqrt(nx*nx+ny*ny+1)/l[2],0,2);F=f32((.80,.46,.27))*nl[...,None]*(1-.62*hul)[...,None]*(1-.10*np.clip(1-np.abs(pude)/3,0,1))[...,None];return F.astype(f32),np.clip(.5-d,0,1).astype(f32)
@R_(2)
def krone_(b):
    I=np.load(D+'/krone.npz')['I'].astype(f32);a=I[...,3];F=I[...,2::-1]/np.maximum(a[...,None],1e-3);ys,xs=np.where(a>.02);q=slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1);F,a=F[q],a[q];k=b/a.shape[1];z=(b,int(a.shape[0]*k));return cv2.resize(F*a[...,None],z,interpolation=cv2.INTER_AREA)/np.maximum(cv2.resize(a,z,interpolation=cv2.INTER_AREA)[...,None],1e-3),cv2.resize(a,z,interpolation=cv2.INTER_AREA)
@R_(1)
def blyant_():
    """en rigtig blyant: sekskantet, gul og sort, med spids"""
    L_b,b=620,34;px=2.
    def g(c):
        gr=lambda q:skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(b,0)],[skia.ColorSetRGB(*z) for z in q],[0,.30,.31,.68,.69,1.]);c.translate(4,4)
        c.drawRect(skia.Rect.MakeXYWH(0,0,b,26),skia.Paint(AntiAlias=True,Shader=gr([(232,150,160),(226,140,152),(206,112,126),(196,100,116),(150,68,84),(136,58,74)])))
        c.drawRect(skia.Rect.MakeXYWH(-1,26,b+2,34),skia.Paint(AntiAlias=True,Shader=gr([(250,250,250),(226,228,232),(196,200,206),(160,164,172),(110,114,122),(92,96,104)])));[c.drawLine(-1,y,b+1,y,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(120,60,62,68),StrokeWidth=2,Style=skia.Paint.kStroke_Style)) for y in(33,40,47,54)]
        c.drawRect(skia.Rect.MakeXYWH(0,60,b,L_b-60),skia.Paint(AntiAlias=True,Shader=gr([(252,206,66),(250,196,46),(238,170,22),(230,160,16),(178,116,8),(160,102,6)])))
        for a,z in((60,.31),(60,.69)): c.drawLine(b*z,60,b*z,L_b+8,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(90,120,78,4),StrokeWidth=1.4,Style=skia.Paint.kStroke_Style))
        p_=skia.Path();p_.moveTo(0,L_b);p_.quadTo(b*.16,L_b+12,b*.31,L_b);p_.quadTo(b*.5,L_b+14,b*.69,L_b);p_.quadTo(b*.84,L_b+12,b,L_b);p_.lineTo(b/2+4,L_b+70);p_.lineTo(b/2-4,L_b+70);p_.close();c.drawPath(p_,skia.Paint(AntiAlias=True,Shader=gr([(236,196,146),(230,186,132),(222,174,118),(208,158,102),(176,126,76),(158,110,64)])));z=skia.Path();z.moveTo(b/2-5.5,L_b+62);z.lineTo(b/2+5.5,L_b+62);z.lineTo(b/2,L_b+86);z.close();c.drawPath(z,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(46,44,48)))
        c.save();c.translate(b*.40,380);c.rotate(90);f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/inter-600.ttf'),15);c.drawString('HB 2',0,0,f,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(60,40,6)));c.restore()
    return rgba(b+8,L_b+100,g,1.)
@R_(4)
def foelgknap(ned,ok):
    """den roede foelg-knap som en rigtig knap af emalje paa muren"""
    n=250;y,x=np.mgrid[0:n,0:n].astype(f32);x-=n/2-.5;y-=n/2-.5;r=np.hypot(x,y);Hj=(20-10*ned)*blod_np((112-r)/22)+3*np.exp(-((r-84)/3.)**2)*-1;c_=lambda a:a
    def g(c):
        c.translate(n/2,n/2);z=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,StrokeWidth=19,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
        if ok: p_=skia.Path();p_.moveTo(-40,2);p_.lineTo(-12,31);p_.lineTo(43,-31);c.drawPath(p_,z)
        else: c.drawLine(-42,0,42,0,z);c.drawLine(0,-42,0,42,z)
    q,m=rgba(n,n,g,1.);Hj=Hj+2.2*m;Hj=cv2.GaussianBlur(Hj.astype(f32),(0,0),1.1);nx,ny=-cv2.Sobel(Hj,cv2.CV_32F,1,0,ksize=3)/8,-cv2.Sobel(Hj,cv2.CV_32F,0,1,ksize=3)/8;l=np.array(SOL);l=l/np.linalg.norm(l);nz=1/np.sqrt(nx*nx+ny*ny+1);nl=np.clip((nx*l[0]+ny*l[1]+l[2])*nz/l[2],0,2);h=l+[0,0,1];h=h/np.linalg.norm(h);sp=np.clip((nx*h[0]+ny*h[1]+h[2])*nz,0,1)**60;al=f32((.78,.022,.075))*(1-m[...,None])+f32((.88,.88,.88))*m[...,None];return (al*nl[...,None]+.16*sp[...,None]).astype(f32),np.clip(112.5-r,0,1).astype(f32)
SKRIFT='caveat-700.ttf'
@R_(1)
def ord_():
    """det skrevne ord som streger (skelettet af en haandskrift)"""
    f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/'+SKRIFT),196);o='hajde!';b=f.measureText(o);S_=skia.Surface(560,560);c=S_.getCanvas();c.clear(0);c.drawString(o,280-b/2,338,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));return S_.toarray()[...,3].astype(f32)/255,b
def seddel_(u):
    """en gul seddel paa muren med ordet skrevet saa langt, som blyanten er naaet"""
    n=560;y,x=np.mgrid[0:n,0:n].astype(f32);v=y/n;F=f32((.94,.70,.13))*(.97-.10*v+.18*np.clip(v-.72,0,1)**1.1)[...,None]*(1-.03*stoej(n,n,4,7,2))[...,None];F*=(1-.10*np.exp(-((v-.13)/.05)**2))[...,None];a,b=ord_();m=a*np.clip(((-b/2+b*u+280)-x)/6+.5,0,1)*(.80+.20*stoej(n,n,3,9,2));F=F*(1-m[...,None]*.90)+f32((.035,.034,.042))*(m*.90)[...,None];return F.astype(f32),np.ones((n,n),f32)
# ------------------------------------------------ ordene som ting
@R_(8)
def bogst(o,st,hoej=1.):
    """bogstaver som loese ting: [(maske, midt x, bredde)] og ordets samlede bredde"""
    U=[];x=0
    for i,ch in enumerate(o): a,b,P_,bund=_ordlag(ch,float(st),i,.0,'anton',0.);U.append((a,x+b/2,b,P_,bund));x+=b+st*.012
    return U,x
def haengt(L,V,o,st,cx,y,t,snor=None,vink=None,dxy=None,farve=SORT,hoej=1.,hoejde=26.,sol=SOL,maks=940):
    """tegner loese bogstaver paa L og deres skygge i V. snor(i,x) -> (x,y) for oejet ovenfor, eller None"""
    U,b=bogst(o,st);k=min(1.,maks/b);M_=np.zeros((H,W),f32);top=[]
    for i,(a,x,bb,P_,bund) in enumerate(U):
        X=cx+(x-b/2)*k;Y=y;v=vink(i) if vink else 0.;d=dxy(i) if dxy else (0.,0.);r=np.radians(v);h=st*KAP*k*hoej;px,py=X+d[0],Y-h+d[1];cs,sn=np.cos(r),np.sin(r);Mx=np.array([[cs*k,-sn*k*hoej],[sn*k,cs*k*hoej]]);p0=np.array([P_+bb/2,bund-st*KAP]);T=np.array([px,py])-Mx@p0;hh,ww=a.shape;q=[Mx@np.array(z)+T for z in((0,0),(ww,0),(0,hh),(ww,hh))];xs,ys=[z[0] for z in q],[z[1] for z in q];x0,y0,x1,y1=max(0,int(min(xs))-2),max(0,int(min(ys))-2),min(W,int(max(xs))+3),min(H,int(max(ys))+3);top.append((px,py))
        if x1<=x0 or y1<=y0: continue
        MM=np.concatenate([Mx,(T-[x0,y0])[:,None]],1).astype(f32);A=cv2.warpAffine(a,MM,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);M_[y0:y1,x0:x1]=np.maximum(M_[y0:y1,x0:x1],A)
    return M_,top
def paa_L(L,M_,farve): L*=1-M_[...,None]*(1-f32(farve));return L
def snore(V,Q,s=1.5,styrke=.92,b=6.):
    def g(c):
        for a,z in Q: c.drawLine(*a,*z,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,StrokeWidth=b,StrokeCap=skia.Paint.kRound_Cap))
    return V*(1-styrke*gobo(g,s,2))
@R_(1)
def mursten():
    """hvidkalket mur, store sten og blød kontrast, så hånden og ordene er det, man ser"""
    S,A=vaeg('whitewashed_brick',.74,maet=.10,lys=.66);S,A=S.copy(),A.copy()
    for B in (S,A): B[:]=B*.40+cv2.GaussianBlur(B,(0,0),70)*.60
    return S,A
@R_(1)
def revne_x():
    """revnens plads for hver raekke"""
    r=np.random.default_rng(12);y=np.arange(H);x=np.interp(y,np.linspace(0,H,13),[610,560,640,585,520,596,540,470,560,500,452,520,470]);x=x+np.interp(y,np.linspace(0,H,60),r.normal(0,13,60))+np.interp(y,np.linspace(0,H,260),r.normal(0,3.4,260));return x.astype(f32)
@R_(1)
def smaa_revner():
    r=np.random.default_rng(5);xc=revne_x();U=[]
    for y0,sd,l in((250,1,190),(430,-1,240),(640,1,260),(820,-1,160),(1010,1,210),(1330,-1,250),(1480,1,200),(1650,-1,170)):
        q=[(xc[y0],y0)];v=(25 if sd>0 else 155)+r.normal(0,14)
        for i in range(9): v+=r.normal(0,17);q.append((q[-1][0]+l/9*math.cos(math.radians(v)),q[-1][1]+l/9*math.sin(math.radians(v))))
        U.append((y0,q))
    return U
# ------------------------------------------------ overgange, der sker i selve lyset
def bl_(q): q=np.clip(q,0,1);return q*q*(3-2*q)
_arb={}
def papirark(k):
    """et stort kalenderblad, der bliver revet af og flyver hen over linsen"""
    b,h=1500,2300;F,a=_arb.get('p') or _arb.setdefault('p',(cv2.resize(aarside(2020,True)[0],(b,h),interpolation=cv2.INTER_CUBIC),np.ones((h,b),f32)));q=blod(k)*.4+.6*k;cx,cy=mix(-1100,2250,q),mix(2500,-560,q);v=math.radians(mix(34,-10,q));c0,s0_=math.cos(v),math.sin(v);boej=.72+.28*math.cos(3.*k);P_=np.array([[-b/2*boej,-h/2],[b/2*boej,-h/2],[b/2,h/2],[-b/2,h/2]]);Q=np.stack([P_[:,0]*c0-P_[:,1]*s0_+cx,P_[:,0]*s0_+P_[:,1]*c0+cy],1).astype(f32);M=cv2.getPerspectiveTransform(f32([[0,0],[b,0],[b,h],[0,h]]),Q);n=9;G=cv2.warpPerspective(F,M,(W,H),flags=cv2.INTER_AREA);al=cv2.warpPerspective(a,M,(W,H));x,y=gitter();u=((x-cx)*c0+(y-cy)*s0_)/b;sh=(.80+.30*np.sin(5*u+4*k))[...,None];return G*sh,al,(x-cx)*c0+(y-cy)*s0_
def gaa(navn,A,B,k,t):
    x,y=gitter();e=blod(k)
    if navn=='persienne':
        q=np.radians(-24);u=((y-960)*np.cos(q)-(x-540)*np.sin(q))/177.+50.;f=np.abs(u-np.floor(u)-.5)*2;m=bl_((e*1.16-f)/.14);d=1-.5*np.exp(-((f-e*1.1)/.12)**2);return (A*(1-m)[...,None]*(1-.55*e)+B*m[...,None])*d[...,None]
    if navn=='vand':
        yb=mix(1330,-260,e)+46*np.sin(x/118.+9*k)+20*np.sin(x/47.-14*k);m=bl_((y-yb)/34+.5);r=np.exp(-((y-yb-8)/15)**2)+.35*np.exp(-((y-yb-74)/28)**2);return A*(1-m)[...,None]+B*(m*(1+.55*r))[...,None]
    if navn in('haand','haand2'):
        sd=-1;foerste=navn=='haand';xc=mix(540+sd*1330,540-sd*1330,mix(k,e,.35));Vh=skygge([(hun if foerste else han)(ved(SLAP,led=(0,8*sd)),xc,1800,2050,0,0,-13*sd,not foerste)],s0=15.,s1=40.,sk=.25);m=bl_((x-xc-(y-1800)*.231*sd)*sd/70+.5);return (A*(1-m)[...,None]+B*m[...,None])*(.13+.87*Vh)[...,None]
    if navn in('sky','sky2'):
        u=(x*.75+y*.5) if navn=='sky' else (1080-x)*.6+y*.62;u=u/u.max();m=bl_((e*1.7-u)/.62);d=1-.62*np.exp(-((m-.5)/.30)**2);return (A*(1-m)[...,None]+B*m[...,None])*d[...,None]
    if navn=='nedefra':
        m=bl_((y-mix(2500,-560,e))/620+.5);return A*(1-m)[...,None]*(1-.75*e)+B*(m*(1+.5*math.exp(-((k-.6)/.2)**2)))[...,None]
    if navn=='taend':
        sl=1-bl_(k/.5);on=0. if k<.56 else .45 if k<.66 else .18 if k<.74 else bl_(np.float32(.55+(k-.74)*2.2));return A*float(sl)+B*float(on)
    if navn=='iris':
        m=bl_((mix(-60,1250,e)-np.hypot(x-540,y-960))/80+.5);return A*(1-m)[...,None]*(1-.5*e)+B*m[...,None]
    if navn=='moerkt':
        m=bl_((mix(-700,2500,e)-y)/640+.5);d=1-.5*np.exp(-((m-.5)/.3)**2);return (A*(1-m)[...,None]+B*m[...,None])*d[...,None]
    if navn=='doer':
        w=mix(0,700,e);d=np.abs(x-540-(y-960)*-.10);m=bl_((w-d)/26+.5);r=np.exp(-((d-w)/34)**2)*(k>.02);return (A*(1-m)[...,None]*(1-.35*e)+B*m[...,None])*(1-.55*r)[...,None]
    if navn=='blade':
        n=.75*stoej(W,H,420,31,2)+.25*x/W;m=bl_((e*1.62-n)/.62);d=1-.16*np.exp(-((m-.5)/.28)**2);return (A*(1-m)[...,None]+B*m[...,None])*d[...,None]
    if navn=='papir':
        G,al,u=papirark(k);m=bl_(-u/40+.5);L=A*(1-m)[...,None]+B*m[...,None];sk=cv2.GaussianBlur(cv2.warpAffine(al,f32([[1,0,60],[0,1,54]]),(W,H)),(0,0),26);L=L*(1-.62*sk)[...,None];ls=DAG;return L*(1-al[...,None])+G*(f32(ls[1])*1.25+f32(ls[0])*.80)*al[...,None]
    if navn=='buer':
        w=mix(-40,900,e)*(1-.42*((y-1240)/1240.)**2*(1-e));d=np.abs(x-540);m=bl_((w-d)/40+.5);r=np.exp(-((d-w-26)/22)**2);return (A*(1-m)[...,None]+B*m[...,None])*(1-.45*r*(1-e))[...,None]
    if navn=='voks':
        d=np.hypot(x-560,(y-1330)*.9);a=bl_((mix(120,2300,ud(k*1.45))-d)/300+.5);b=bl_((mix(-420,2300,ind(max(0,(k-.36)/.64))**.62)-d)/360+.5);return A*(1-a)[...,None]+(A*.24)*(a*(1-b))[...,None]+B*b[...,None]
    if navn=='blink':
        m=float(blod(d_(k,.42,.72)));bl__=1+1.5*math.exp(-((k-.57)/.20)**2);return (A*(1-m)+B*m)*bl__
    if navn=='ramme':
        x0,x1,y0,y1=mix(-60,150,e),mix(1140,930,e),mix(-60,1075,e),mix(1980,1592,e);d=np.maximum(np.maximum(x0-x,x-x1),np.maximum(y0-y,y-y1));m=bl_(.5+d/46);m=np.maximum(m,bl_(d_(k,.62,1.)));return A*(1-m)[...,None]+B*m[...,None]
    if navn=='fej':
        m=bl_((x-mix(1500,-420,e)-(y-960)*.12)/330+.5);return A*(1-m)[...,None]+B*m[...,None]
    if navn=='palme':
        xc=mix(-760,1840,mix(k,e,.35));g=lambda c:(palmeblad(c,xc-420,2150,2700,-78,-10,61,1.5,t),palmeblad(c,xc-620,1500,1900,-62,18,62,1.6,t),palmeblad(c,xc-250,2200,2300,-92,14,63,1.5,t));Vp=np.clip(gobo(g,20.,4,1.),0,1);m=bl_((xc-60-(y-960)*.10-x)/150+.5);return (A*(1-m)[...,None]+B*m[...,None])*(.24+.76*Vp)[...,None]
    return A*(1-e)+B*e

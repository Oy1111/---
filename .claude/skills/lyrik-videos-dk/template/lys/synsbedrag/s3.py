"""S12 kopierne · S13 sporene · S14 baren · S15 farveproeven · S16 klodsen · S17 domino · S18 110"""
from syn import *
import s1,s2
from s2 import ai,varmt,blodt,strek
# ---------- S12: hvert mellemrum er ogsaa ham
@functools.lru_cache(1)
def kontur():
    k=KANT[236:1086].copy();n=len(k);f=np.linspace(0,1,n);k=k-(k[-1]-k[0])*f**6;return k
def s_imit(s):
    k=haard(s,41.45,42.30);z=1.16*(.285/1.16)**k*(1-.05*d_(s,42.2,42.9));CX,CY=800.,690.;bx,by=540,mix(1210,1090,k);u=(X-bx)/z+CX;v=(Y-by)/z+CY;T=850.;B=640.;ro=np.floor((v-236)/T);yy=(v-236)-ro*T;kx=np.interp(yy.ravel(),np.arange(850),kontur()).reshape(u.shape).astype(f32);e=(kx-u)+ro*0;c=np.floor(e/B);px=kx-(e-c*B)
    C,a=s1.hoved();m=((c.astype(int)+ro.astype(int))%2==0);I=cv2.remap(C,px.astype(f32),(yy+236).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if z>.5 else cv2.remap(pyr(),(px/2).astype(f32),((yy+236)/2).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);al=cv2.remap(a,px.astype(f32),(yy+236).astype(f32),cv2.INTER_LINEAR)
    hvid=.60;d=np.minimum(e-c*B,B-(e-c*B))*z;kant=np.clip(d/1.4,0,1);egen=(c==0)&(ro==0);g=graa(I)[...,0]*2.3+.004;S_=np.where(m,np.where(al>.02,g*al+hvid*.0*(1-al),.004),hvid);S_=S_*(.5+.7*spot(540,1060,900));L=S_[...,None]*KOLD
    var=blod(d_(s,40.94,41.25));W_=(graa(I)*.55+I*.45)*al[...,None]*2.6+.004;L=np.where(egen[...,None],W_*VARM**.35,L);return (L*(.25+.75*kant)[...,None]).astype(f32)*top(440,660,.97)
@functools.lru_cache(1)
def pyr():return cv2.resize(s1.hoved()[0],(700,700),interpolation=cv2.INTER_AREA)
tx(170,dict(ord=[("NU'",41.02),('JEG',41.19),('BLEVET',41.33),('HAM,',41.68)],st=150,til=42.80),dict(ord=[('DE',41.84),('IMITERER',42.02)],st=250,til=42.80,ind='slag',fra=41.0))
# ---------- S13: to ens skinner
@functools.lru_cache(1)
def skinne():
    """et buet stykke togbane i boegetrae. Returnerer farve og alfa, 1100 x 620"""
    w,h=1100,620;x,y=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5);cx,cy=550,930;RM=700.;B=100.;A=math.radians(36);dx,dy=x-cx,cy-y;r=np.hypot(dx,dy);v=np.arctan2(dx,dy);e=B-np.abs(r-RM);en=(A-np.abs(v))*r;sd=np.minimum(e,en)
    # han- og hun-samling som paa rigtige traeskinner
    def rund(vc,rr,dr=0.):px,py=cx+(RM+dr)*math.sin(vc),cy-(RM+dr)*math.cos(vc);return rr-np.hypot(x-px,y-py)
    hul=np.maximum(rund(-A+.050,21),np.minimum(10-np.abs(r-RM),np.minimum((v+A)*r+3,40-(v+A)*r)));tap=np.maximum(rund(A+.050,18),np.minimum(8-np.abs(r-RM),np.minimum((A-v)*r*-1+6,40-(v-A)*r)));sd=np.maximum(np.minimum(sd,-hul),tap);a=np.clip(sd+.5,0,1).astype(f32)
    T=laes('hent/t/fine_grained_wood_diff.jpg');T=cv2.remap(T,f32((v*RM*1.1+900)%2047),f32((r*1.1)%2047),cv2.INTER_LINEAR);T=T/T.mean((0,1))*f32((.60,.42,.25))*(.5+.5*T/T.mean())
    H_=np.clip(sd/14,0,1);H_=1-(1-H_)**2;H_=H_*14
    for q in (-47,47):H_-=20*np.clip((15-np.abs(r-RM-q))/5,0,1)*(np.abs(v)<A+.02)
    H_=cv2.GaussianBlur(H_.astype(f32),(0,0),1.6);gx,gy=cv2.Sobel(H_,cv2.CV_32F,1,0)/8,cv2.Sobel(H_,cv2.CV_32F,0,1)/8;n=1/np.sqrt(1+gx*gx+gy*gy);li=np.clip((.5*gx+.62*gy+.62)*n/.95,0,2);ri=np.clip((15-np.abs(r-RM-47))/5,0,1)+np.clip((15-np.abs(r-RM+47))/5,0,1);C=T*(.12+1.0*li)[...,None]*(1-.35*ri*(np.abs(v)<A+.02))[...,None];return C.astype(f32),a
def laeg_sk(L,x,y,rot=0.,z=1.,hoej=0.,varm=0.,lys_=1.):
    C,a=skinne();M=sted(x,y,z,1100,620,math.radians(rot));o=18+hoej;sh=bloed(warp(a,M+f32([[0,0,o*.6],[0,0,o]])),9+hoej*.5);L=L*(1-.78*sh[...,None]);p=warp(C,M);m=warp(a,M);return over(L,p*lys_[...,None]*(KOLD*(1-varm)*.95+varm*f32((1.25,.92,.62))),m)
def s_laenge(s):
    L=s2.bord()*.9*(.45+1.5*spot(540,1080,800))[...,None];li=(.50+.95*spot(420,900,900));yA,yB=900,1250;k=haard(s,43.70,44.02);j=haard(s,44.40,44.62);sl=1.03;kom=ud(d_(s,42.86,43.1));v=blod(d_(s,44.3,44.6))
    a=dict(x=540+(1-kom)*-900+150*math.sin(math.pi*k),y=mix(yA,yB,k),hoej=34*math.sin(math.pi*k));b=dict(x=540+(1-kom)*900-150*math.sin(math.pi*k),y=mix(mix(yB,yA,k),yB-7,j),hoej=18*math.sin(math.pi*j)+ (14*j))
    L=laeg_sk(L,a['x'],a['y'],0,sl,a['hoej'] if k<1 else 0,v,li);L=laeg_sk(L,b['x'],b['y'],0,sl,b['hoej'],v,li);return L*top(440,620,.93)
tx(160,dict(ord=[('ÆRLIGHED',42.93),("KA'",43.30),("TA'",43.46),('DIG',43.66)],st=128,til=45.15,fra=42.75),dict(ord=[('LÆNGERE',43.82)],st=270,til=45.15,ind='slag',fra=42.9,venter=0),dict(ord=[('END',44.11),('DIT',44.24),("HJERT'",44.42),('BEGÆRER',44.60)],st=120,til=45.15,fra=43.9))
# ---------- S14
def s_bar(s):
    I=ai('minibar');k=ud(d_(s,45.92,46.36));L=skaer(I,mix(BX[0],540,k),mix(BX[1],945,k),mix(BX[2],1.03,k));L=kold(L,np.maximum(.25,varmt(L)))*1.1
    if 0<k<.9:L=bloed(L.astype(f32),14*math.sin(math.pi*k))
    return L*top(430,690,.95)*(1-ind(d_(s,46.50,46.62)))
BX=(318,1120,2.55)
tx(176,dict(ord=[('BAREN,',45.35),('DEN',45.65),('ER',45.83)],st=170,til=46.57),dict(ord=[('SAT',45.95),('LAVT',46.24)],st=330,til=46.57,ind='slag',fra=45.3,venter=0))
# ---------- S15: farveproeven
@functools.lru_cache(1)
def prikker():
    r=np.random.default_rng(3);S=skia.Surface(1080,1080);c=S.getCanvas();c.clear(0);F=skia.Font(lys._tf('inter-800'),100)
    for o,bb,y0 in (('SAND',700,505),('HED',560,875)):q=bb/(F.measureText(o)+6*(len(o)-1))*100;f=skia.Font(lys._tf('inter-800'),q);x=540-bb/2;k=300/(.727*q);[(c.save(),c.translate(x+sum(f.measureText(z)+.06*q for z in o[:i]),y0),c.scale(1,k),c.drawString(ch,0,0,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)),c.restore()) for i,ch in enumerate(o)]
    m=S.toarray()[...,3]>127
    g=np.full((1080,1080),0,np.uint8);yy,xx=np.mgrid[0:1080,0:1080];ud_=np.hypot(xx-540,yy-540)>492;kt=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3)))>0;U=[]
    frit=~ud_
    for R_,n in ((13,400),(10.5,1800),(8.5,5000),(6.5,11000),(4.6,18000)):
        D=cv2.distanceTransform(frit.astype(np.uint8),cv2.DIST_L2,5)
        for _ in range(n):
            x,y=int(r.integers(50,1030)),int(r.integers(50,1030));R0=R_*r.uniform(.88,1.1)
            if D[y,x]<R0+1.8:continue
            x0,x1,y0,y1=max(0,x-60),min(1080,x+60),max(0,y-60),min(1080,y+60);d=np.hypot(xx[y0:y1,x0:x1]-x,yy[y0:y1,x0:x1]-y)-R0;D[y0:y1,x0:x1]=np.minimum(D[y0:y1,x0:x1],np.maximum(d,0));cv2.circle(g,(x,y),int(round(R0)),1,-1);U.append((x,y,R0,bool(m[y,x]),r.uniform(.72,1.25),int(r.integers(3))))
        frit&=(g==0)
    # samme lysstyrke i begge farver: uden farve er ordet vaek
    A=np.zeros((1080,1080,3),f32);G=np.zeros((1080,1080,3),f32);M_=np.zeros((1080,1080),f32);FA=[(1.0,.27,.04),(1.,.34,.07),(.95,.22,.04)];FB=[(.20,.46,.50),(.24,.50,.44),(.17,.42,.52)]
    for x,y,R0,i,l,q in U:
        f=f32((FA if i else FB)[q]);f=f/(f@f32((.2126,.7152,.0722)))*.36*l;x0,x1,y0,y1=max(0,x-24),min(1080,x+24),max(0,y-24),min(1080,y+24);a=np.clip(R0-np.hypot(xx[y0:y1,x0:x1]-x,yy[y0:y1,x0:x1]-y)+.5,0,1).astype(f32)[...,None];A[y0:y1,x0:x1]=A[y0:y1,x0:x1]*(1-a)+f*a;G[y0:y1,x0:x1]=G[y0:y1,x0:x1]*(1-a)+.36*l*KOLD*a;M_[y0:y1,x0:x1]=np.maximum(M_[y0:y1,x0:x1],a[...,0])
    pl=np.clip(520-np.hypot(xx-540,yy-540)+.5,0,1).astype(f32);return A,G,M_,pl
@functools.lru_cache(1)
def bamse():C,a=laes('p/bamse.png',True);return cv2.resize(C,None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA),cv2.resize(a,None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA)
def s_sand(s):
    A,G,m,pl=prikker();k=blod(d_(s,47.55,47.85))*(1-blod(d_(s,48.40,48.66)));b=d_(s,49.02,49.20);gaa=ind(d_(s,49.36,49.93));bob=10*abs(math.sin((s-49.2)*16))*b;kom=ud(d_(s,46.56,46.84));P=.055*KOLD*(1-m[...,None])*1.0+(A*k+G*(1-k))*m[...,None]
    L=np.zeros((H,W,3),f32)+(.030*(.3+1.4*spot(540,1000,800)))[...,None]*KOLD;rot=math.radians(-3*gaa*6+1.6*math.sin((s-49.2)*16)*b);z=.93*mix(.86,1,kom)*(1+.012*pu(s)*(1-b));cx=540+1300*gaa;cy=985-46*ud(b)-bob;M=sted(cx,cy,z,1080,1080,rot);sh=bloed(warp(pl,M+f32([[0,0,18],[0,0,30]])),24);L=L*(1-.75*sh[...,None]);q=warp(pl,M);p=warp(P.astype(f32),M);li=(.62+.62*spot(430,800,760))[...,None];kv=KOLD*(1-.35*k)+f32((1.1,1.,.9))*.35*k;L=over(L,p*li*kv*kom*1.1,q)
    if b>0:
        C,a=bamse()
        for i in range(5):
            x=cx+(i-2)*172;f=abs(i-2);t=ud(d_(s,49.0+.03*i,49.2+.03*i));y=1615-bob*.6+(1-t)*520-[0,-34,-96][f]*1.-8*abs(math.sin((s-49.2)*16+i));M=sted(x,y,1.,C.shape[1],C.shape[0],math.radians(7*math.sin((s-49.2)*16+i*1.3)));L=over(L,warp(C,M)*1.25,warp(a,M))
    return L*top(420,560,.9)*kom
tx(150,dict(ord=[("AL'",46.66),('HAR',46.90),('IDÉER',47.11),('OM,',47.54),('AT',47.67)],st=150,til=49.0,fra=46.6),dict(ord=[('SANDHED',47.83),('ER',48.32),("IKK'",48.45),('NOGET.',48.65)],st=190,til=49.0,fra=46.6))
tx(170,dict(ord=[("AL',",49.06),('DE',49.33),('VIL',49.47)],st=170,til=50.02,fra=49.03),dict(ord=[('BÆRE',49.65)],st=330,til=50.02,ind='slag',fra=49.05,venter=0))
# ---------- S16 og S17: Blender
def blender(d,s):
    n=round((s-S0)*30);f=f'{ROD}/r/{d}/{n:04d}.png'
    if not os.path.exists(f):
        v=sorted(int(x[:4]) for x in os.listdir(f'{ROD}/r/{d}')) if os.path.isdir(f'{ROD}/r/{d}') else []
        if not v:return np.full((H,W,3),.1,f32)
        f=f'{ROD}/r/{d}/{min(v,key=lambda q:abs(q-n)):04d}.png'
    return lin(cv2.resize(cv2.imread(f),(W,H),interpolation=cv2.INTER_CUBIC)[...,::-1])
def s_why(s):return blender('klods',s)*.82*top(360,620,.85)*(1+.12*pu(s))
tx(178,dict(ord=[('WHY,',50.28),('WHY,',50.54),('WHY?',50.84)],st=260,til=51.36,ind='slag',fra=50.08,venter=0))
def s_domino(s):return blender('domino',s)*top(430,700,.8)
tx(170,dict(ord=[('ER',51.48),('DER',51.60)],st=150,til=52.34,fra=51.44),dict(ord=[('KONSEKVENSER,',51.76)],st=230,til=52.34,ind='slag',fra=51.46,venter=0))
tx(170,dict(ord=[('NÅR',52.37),('DET',52.51),('BARE',52.70),('ER',53.05)],st=150,til=53.62,fra=52.36),dict(ord=[('MIG?',53.28)],st=330,til=53.62,ind='slag',fra=52.5,venter=0))
# ---------- S18: 1-1-0 i taagen
@functools.lru_cache(1)
def taage():return stoej(W*2,H,420,21,6)
@functools.lru_cache(1)
def figurer():
    """lygtepael, mand og stationsur som skygger, og tallene 110 paa samme pladser"""
    def t(c):
        p=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF);c.drawRect(skia.Rect.MakeXYWH(236,812,26,760),p);c.drawRect(skia.Rect.MakeXYWH(222,1480,54,92),p);q=skia.Path();q.moveTo(262,812);q.cubicTo(262,770,220,764,190,786);q.lineTo(112,826);q.lineTo(106,852);q.lineTo(190,846);q.cubicTo(216,826,236,836,236,860);q.close();c.drawPath(q,p)
        c.drawCircle(800,1000,196,p);c.drawRect(skia.Rect.MakeXYWH(786,1180,28,392),p);c.drawRect(skia.Rect.MakeXYWH(768,1500,64,72),p)
    _,a=sk(t);C,m=s2.mand();h=700.;q=h/C.shape[0];a=np.maximum(a,warp(m,f32([[q,0,505-C.shape[1]*q/2],[0,q,1572-h]])))
    F=skia.Font(lys._tf('anton'),100)
    def u(c):
        p=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)
        for o,x in (('1',200),('1',468),('0',800)):
            f=skia.Font(lys._tf('anton'),760);b=f.measureText(o);c.drawString(o,x-b/2,1572,f,p)
    return a,sk(u)[1]
def s_110(s):
    a,b=figurer();o=(s-53.7)*60;T=warp(taage(),f32([[1,0,-o-100],[0,1,0]]),bm=cv2.BORDER_REFLECT);T2=warp(taage()[:,::-1].copy(),f32([[1,0,-500+o*1.7],[0,1,0]]),bm=cv2.BORDER_REFLECT);z=1+.05*d_(s,53.7,56.16);k=haard(s,54.92,55.24);M=f32([[z,0,540-540*z],[0,z,1150-1150*z]]);A=warp(a,M);Bm=warp(b,M);sl=26*math.sin(math.pi*k);fo=A*(1-k)+Bm*k
    if sl>.5:fo=np.clip((bloed(fo,sl)-.16*math.sin(math.pi*k))*1.1,0,1)
    fo=bloed(fo,1.6);tg=(.16+.95*spot(540,1060,640)+.0)*(.45+1.1*T);L=(tg*.55)[...,None]*KOLD;gl=np.clip((Y-1560)/360,0,1);L=L*(1-.6*gl)[...,None];sk_=.016+.10*T2*np.clip((Y-900)/900,0,1)**1.2
    ur=ure(s,M)*(1-k);L=L*(1-fo[...,None])+(sk_*fo)[...,None]*KOLD+ur[...,None]*KOLD
    if k>0:g=bloed(Bm,60);L=L*(1-.55*k*(1-Bm))[...,None];L=L+(Bm*(.60+.16*pu(s))*k)[...,None]*VARM+(g*.20*k)[...,None]*VARM
    la=np.exp(-(((X-150)/60)**2+((Y-862)/26)**2))*(1-k)*.9;L=L+la[...,None]*VARM*.8;return (L*(.75+.5*T2)[...,None]).astype(f32)*top(440,700,.95)
def ure(s,M):
    def t(c):
        c.drawCircle(800,1000,176,skia.Paint(AntiAlias=True,Color=0xFFF2F4F6));K=skia.Paint(AntiAlias=True,Color=0xFF0A0A0A,StrokeWidth=10,Style=skia.Paint.kStroke_Style)
        for i in range(60):
            v=i*math.pi/30;r=126 if i%5==0 else 154;K.setStrokeWidth(13 if i%5==0 else 4.5);c.drawLine(800+r*math.sin(v),1000-r*math.cos(v),800+164*math.sin(v),1000-164*math.cos(v),K)
        u=(s-53.7)*2.6
        for v,l,b in ((u*.5+5.2,92,17),(u*6.28*.5+1.,146,11)):K.setStrokeWidth(b);c.drawLine(800-24*math.sin(v),1000+24*math.cos(v),800+l*math.sin(v),1000-l*math.cos(v),K)
    C,a=sk(t);return warp(C[...,0]*a*.62,M)
tx(170,dict(ord=[('DU',53.73),('VED,',53.88),('JEG',54.05),('STÅR',54.18)],st=170,til=56.02,fra=53.7),dict(ord=[('OG',54.40),('VENTER',54.54),('PÅ',54.80),('DEM',54.94)],st=170,til=56.02,fra=53.75))

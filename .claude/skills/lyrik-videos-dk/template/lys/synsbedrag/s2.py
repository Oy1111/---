"""S2 slik/broccoli · S6 sige det (kun laeseligt fra én vinkel) · S7 det hele (haand og jord) · S8 bedrag (ordet findes kun i bevaegelse) · S9 soejlerne er mennesker · S10 korridoren · S11 pizzaerne"""
from syn import *
B=lambda k:.006+k*P_
# ---------- S2
@functools.lru_cache(4)
def ai(n,z=1.):
    I=cv2.imread(f'{ROD}/ai/{n}.png')
    if I is None:return np.full((1344,768,3),.2,f32)
    I=cv2.resize(I,None,fx=1080/768,fy=1080/768,interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(I,(0,0),1.4);return lin(np.clip(I.astype(f32)*1.5-b.astype(f32)*.5,0,255)[...,::-1])
def varmt(I,lo=.10):
    """maske: kun det, der er varmt (orange), beholder farven"""
    r,g,b=I[...,0],I[...,1],I[...,2];return np.clip((r-b*1.25-.02)/lo,0,1)*np.clip((r-g*1.02)/.03,0,1)
def s_slik(s):
    k=ud(d_(s,19.42,19.84));q=d_(s,19.42,19.84)
    if k<.55:
        I=ai('skov');z=mix(1.0,1.10,blod(d_(s,18.0,19.5)))*(1-.62*k/.55*.9);L=skaer(I,550,mix(1010,1180,0),max(z,1.0) if q==0 else max(.72,z));L=kold(L,np.maximum(.42,varmt(L)))*1.05;L=L*(1+.10*pu(s))
        if q>0:L=bloed(L.astype(f32),26*q/.3)
    else:
        I=ai('tallerken');z=mix(2.3,1.16,ud(d_(s,19.56,20.0)))*(1-.02*d_(s,20,20.7));L=skaer(I,550,mix(1290,1130,ud(d_(s,19.56,20.0))),z);L=kold(L,np.maximum(.42,varmt(L)))*1.05
        if s<19.72:L=bloed(L.astype(f32),22*(1-d_(s,19.56,19.72)))
    return L*top(150,760,.80)
tx(178,dict(ord=[('OG',18.23),('SLIK',18.37),('FØR',18.69)],st=150,til=20.5),dict(ord=[('BROCCOLI',18.98)],st=320,til=20.5,ind='slag',venter=0))
# ---------- S6
def kam(el,R=9000.,f=9300.,cy=1130.):
    """kamera paa en bue om arket: el = 90 grader er lige oppefra. Giver arkets plan -> skaerm"""
    e=math.radians(el);C=np.array([0,-R*math.cos(e),R*math.sin(e)]);z=-C/R;x=np.array([1.,0,0]);y=np.cross(z,x)
    Rm=np.stack([x,y,z]);t=-Rm@C;K=np.array([[f,0,540],[0,f,cy],[0,0,1.]]);return K@np.stack([Rm[:,0],Rm[:,1],t],1)
@functools.lru_cache(1)
def sigeord():
    """ordene set fra den rigtige vinkel, i dobbelt stoerrelse"""
    S=skia.Surface(2160,1400);c=S.getCanvas();c.clear(0);F=skia.Font(lys._tf('anton'),900);b=F.measureText('SIGE DET');F=skia.Font(lys._tf('anton'),900*1960/b);c.drawString('SIGE DET',100,700+F.getSize()*.44,F,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));return S.toarray()[...,3].astype(f32)/255
EL0=5.2
def s_sige(s):
    k=haard(s,26.86,27.70);el=mix(89,EL0,k)+.5*math.sin(s*1.4)*(1-k)+.35*math.sin((s-27.7)*2)*k;Hc=kam(el);Hf=kam(EL0);A=np.array([[.5,0,0],[0,.5,1130-350.],[0,0,1.]])
    M=Hc@np.linalg.inv(Hf)@A;w=cv2.warpPerspective(sigeord(),M,(W,H),flags=cv2.INTER_AREA)
    # bordet og papiret
    Hi=np.linalg.inv(Hc);q=np.stack([X,Y,np.ones_like(X)],-1)@Hi.T.astype(f32);px,py=q[...,0]/q[...,2],q[...,1]/q[...,2];fa=(q[...,2]*math.copysign(1,Hi[2]@[540,1130,1])>0)
    pa=np.clip((690-np.abs(px))*.6*(1 if k<.5 else 1),0,1)*np.clip((3600-np.abs(py))*.25,0,1)*fa;ty=cv2.remap(stoej(1400,1400,26,4,4),f32((px*.5)%1399),f32((py*.5)%1399),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    li=1/(1+((px+250)**2+(py*.55+150)**2)/1500**2);bo=.022*(.6+.8*ty)*li;sk_=np.clip(1-np.maximum(np.abs(px-40)-690,(np.abs(py+60)-3600)*.5)/160,0,1)*fa
    L=bo*(1-.8*sk_)*(1-pa)+pa*(.60*(.93+.10*ty)*li*1.25);L=L*(1-w*pa*.975*(.94+.06*ty));L=np.where(np.isfinite(L),L,0)
    return (L[...,None]*KOLD).astype(f32)*(1-(1-top(470,800,.97))*(.86+.14*k))
tx(178,dict(ord=[("IKK'",26.69),('ENGANG',26.81)],st=190,til=28.62,f={}),dict(ord=[('BANGE',27.03),('FOR',27.30),('AT',27.46)],st=250,til=28.62,fra=26.62))
# ---------- S7
@functools.lru_cache(1)
def jord():I=laes('f/jord.jpg');I=cv2.resize(I,(1200,1200),interpolation=cv2.INTER_AREA);return I
JX,JY,JR=593,600,549
def klode(R,cx,cy,v):
    """kloden drejet v radianer. Fotoets skive er (600,600) med radius ca. 560"""
    x,y=(X-cx)/R,(Y-cy)/R;rr=x*x+y*y;a=np.clip((1-np.sqrt(rr))*R+.5,0,1);z=np.sqrt(np.clip(1-rr,0,1));c,s_=math.cos(v),math.sin(v);x2,z2=x*c+z*s_,-x*s_+z*c;x2=np.where(z2<0,np.sign(x2)*np.sqrt(np.clip(1-y*y,0,1)),x2)
    C=cv2.remap(jord(),f32(JX+x2*JR*.985),f32(JY+y*JR*.985),cv2.INTER_LINEAR);li=np.clip(-.62*x-.42*y+.66*z,0,1)**.8;rim=np.clip(1-z,0,1)**3*.5*np.clip(-.6*x-.4*y+.5,0,1)
    return (C*(.06+1.6*li)[...,None]+rim[...,None]*f32((.35,.6,1.))).astype(f32),a.astype(f32)
@functools.lru_cache(1)
def haand():
    C,a=laes('p/haand.png',True);return C,a
def s_hele(s):
    ind_=ud(d_(s,28.72,29.22));gr=d_(s,29.2,29.35);v=ind(d_(s,30.02,30.42));stor=ind(d_(s,29.98,30.74));R=mix(262,2300,stor)*(1+.022*math.sin(26*(s-29.22))*math.exp(-7*max(0,s-29.22))*(s>29.22));cx=500+10*math.sin(s*1.3)*gr;cy=1110+12*math.sin(s*1.7)*gr
    st=stj();L=(st[...,None]*KOLD*.8).astype(f32)+(.018*spot(300,800,800))[...,None]*KOLD;C,a=haand();z=262/146.*1.0;dx=(1-ind_)*900+v*1300;M=f32([[z,0,cx-421*z+dx],[0,z,cy-315*z+dx*.12]]);h=warp(C,M);ha=warp(a,M)
    h=kold(h,.0)*.80*(.25+1.1*spot(430,980,760))[...,None];L=over(L,h,ha);E,ea=klode(R,cx,cy,.35-.20*(s-29));L=over(L,E,ea);return L*top(150,720,.75)
@functools.lru_cache(1)
def stj():
    r=np.random.default_rng(2);I=np.zeros((H,W),f32);n=420;I[r.integers(0,H,n),r.integers(0,W,n)]=r.random(n)**4*6;return cv2.GaussianBlur(I,(0,0),.9)
tx(170,dict(ord=[('JEG',28.80),("TA'R",28.96),('ANSVAR',29.22),('FOR',29.72)],st=128,til=30.66),dict(ord=[('DET',29.92),('HELE',30.10)],st=330,til=30.66,ind='slag',venter=0))
blodt=lambda a:(lambda q:q*q*(3-2*q))(np.clip(a,0,1))
# ---------- S8: proev at saette paa pause
CE=10
@functools.lru_cache(1)
def bed():
    r=np.random.default_rng(12);return [np.kron((r.random((H//CE*2,W//CE))<.5).astype(np.uint8),np.ones((CE,CE),np.uint8)).astype(f32) for _ in range(2)]
@functools.lru_cache(4)
def maske(o,br=102):
    """ordet i grove prikker, altid lige hoejt"""
    S=skia.Surface(W//CE,H//CE);c=S.getCanvas();c.clear(0);F=skia.Font(lys._tf('anton'),100);q=br/F.measureText(o)*100;hoej=102/F.measureText('BEDRAG')*100*1.75;F=skia.Font(lys._tf('anton'),q);c.translate(W/CE/2-br/2,0);c.scale(1,hoej/q);c.drawString(o,0,(1040/CE)/(hoej/q)+q*.44,F,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));return np.kron((S.toarray()[...,3]>110).astype(np.uint8),np.ones((CE,CE),np.uint8)).astype(f32)
def beord(s):return maske('ALDRIG') if s<31.84 else maske('LYVE',88) if s<32.70 else maske('BEDRAG')
FRYS=((31.36,31.60),(32.34,32.60))
def s_bedrag(s):
    fr=0.
    u=round((s-30.74)*30);tab=sum(max(0,min(u,round((b-30.74)*30))-round((a-30.74)*30)) for a,b in FRYS);n=u-tab;stille=any(round((a-30.74)*30)<=u<round((b-30.74)*30) for a,b in FRYS)
    pass
    A,C=bed();m=beord(s);o=(n*CE//2)%H;m=np.roll(m,o%CE,0);bg=np.roll(A,o,0)[:H];wo=np.roll(C,-o,0)[:H];I=bg*(1-m)+wo*m;k=d_(s,33.30,33.36)
    li=(.35+.75*spot(540,1040,980));L=(.02+.60*I)*li;L=(L[...,None]*KOLD).astype(f32)
    L=L*((1-.985*(1-blodt((Y-410)/230)))*(1-.95*blodt((Y-1300)/130)))[...,None]
    if k>0:L=L*(1-.86*k*(1-m[...,None]))*(1)+(m*k*li)[...,None]*VARM*.62
    return L
tx(176,dict(ord=[('ALDRIG',30.80),('SIG',31.40),('OG',31.76),('LYVE,',31.90)],st=150,til=33.58,skaev=0.),dict(ord=[('OG',32.17),("DET'",32.32),('ET',32.61)],st=150,til=33.58,skaev=0.,fra=30.8))
def strimler(I,s):
    if 30.74<=s<33.66:
        I2=maerkat(I,'Tryk pause: så er ordet væk',s-30.74,til=2.85,fra=.15);return I2
    return I
import syn;syn.EFTER.append(strimler)
def sorte(s):
    """sort lak bag ordene, for de skal kunne laeses oven paa prikkerne"""
    return
# ---------- S9
@functools.lru_cache(8)
def person(k=1.):
    y=np.arange(H)+.5;p=[(640,0),(690,0),(701,20),(722,42),(760,54),(800,53),(838,40),(862,29),(884,29),(905,52),(935,96),(975,114),(1040,119),(1120,117),(1210,110),(1290,106),(1400,100),(1520,88),(1640,74),(1730,64),(1775,66),(1800,78),(1812,80),(1822,0),(1920,0)]
    from scipy.interpolate import PchipInterpolator as Pc
    g=Pc([a for a,_ in p],[b for _,b in p],extrapolate=False)(np.clip(y,640,1920));return gaussian_filter1d(np.nan_to_num(g),1.6)*k
@functools.lru_cache(1)
def marmor():q=stoej(W,H,300,31,6);a=np.exp(-((stoej(W,H,420,32,6)-.5)/.018)**2)+.6*np.exp(-((stoej(W,H,260,33,6)-.52)/.014)**2);return (.94+.10*(q-.5)-.20*np.clip(cv2.GaussianBlur(a,(0,0),1.),0,1)).astype(f32)
def s_oejne(s):
    PP=360;g=person();vo=mix(.0,1,ud(d_(s,33.70,34.10)));gg=6+(g-6)*vo;gg=np.where(g<6,g,np.maximum(gg,4));L=np.zeros((H,W,3),f32)+f32((.006,.008,.012));A=np.zeros((H,W),f32)
    for c in (0,360,720,1080):
        V,a=drejet(PP/2-gg,c,lamper=((-.72,-.28,.55,1.05),(.9,.1,.1,.10)),rum=.05,F=.0);L=over(L,V*KOLD,a)
    L=L*marmor()[...,None]
    # oejnene
    for i,cx in enumerate((180,540,900)):
        k=ud(d_(s,35.10+.07*i,35.22+.07*i))
        if k<=0:continue
        for sg in (-1,1):
            ex,ey=cx+sg*23,784;q=np.clip(1-((X-ex)/19)**2-((Y-ey)/(9.5*k))**2,0,1);m=np.clip(q*9,0,1);pup=np.clip((6.4-np.hypot(X-ex,Y-ey))/1.5,0,1);L=L*(1-m[...,None])+(m*(1-pup))[...,None]*f32((.95,1.,1.05))
    z=mix(1.06,1.34,blod(d_(s,33.66,35.46)));L=skaer(L,540,mix(1120,1010,blod(d_(s,33.66,35.46))),z);return L*(.35+.95*spot(460,1060,900))[...,None]*1.35*top(470,690,.97)
tx(150,dict(ord=[('ANDRE',33.72),('STÅR',34.0),('OG',34.20),('LYTTER,',34.31)],st=128,til=35.48),dict(ord=[("OG DE GI'",34.66),("ØJN'",35.22)],st=270,til=35.48,ind='slag',venter=0,fra=34.5))
# ---------- S10: de er lige store
@functools.lru_cache(1)
def mand():return laes('p/mand.png',True)
def strek(L,x0,x1,y,k,b=5.):
    if k<=0:return L
    x1=x0+(x1-x0)*k;m=np.clip(b/2-np.abs(Y-y)+.5,0,1)*np.clip(np.minimum(X-x0,x1-X)+.5,0,1)*(((X-x0)%44)<30);g=np.exp(-np.abs(Y-y)/26.)*np.clip(np.minimum(X-x0,x1-X)/20+.5,0,1)*.22;return L*(1-m[...,None])+(m*1.5+g)[...,None]*VARM
def s_barn(s):
    I=ai('korridor');z=1.03+.05*d_(s,35.46,38.5);L=kold(skaer(I,552,950,z))*1.25;C,a=mand();h=470.;g=haard(s,37.46,37.98);F=[(590,1185,36.24,0),(mix(770,890,g),mix(1420,1185,g),35.9,0),(mix(255,290,g),mix(1745,1185,g),35.5,1)]
    for x,fod,t0,v in F:
        k=ud(d_(s,t0-.06,t0+.16))
        if k<=0:continue
        x=(x-540)*z/1.03+540;q=h/C.shape[0];b=C.shape[1]*q;sq=1+.04*(1-k);M=f32([[q,0,x-b/2],[0,q*sq,fod-h*sq]]);m=warp(a,M)*k;p=warp(C,M);sk_=cv2.GaussianBlur(warp(a,f32([[q*1.05,0,x-b*.52],[0,-q*.10,fod+h*.098]])),(0,0),7);L=L*(1-.72*k*sk_[...,None]*(Y>fod-12)[...,None]);L=L*(1-.5*np.exp(-((X-x)/(b*.42))**2-((Y-fod+4)/12)**2)*k)[...,None]
        va=v*blod(d_(s,37.15,37.45));ly=kold(p)*1.5*(1-va)+(graa(p)*5.5+.012)*VARM*va;L=over(L,ly,m)
    L=strek(L,120,1010,1185-h,ud(d_(s,37.98,38.2)));L=strek(L,120,1010,1185,ud(d_(s,38.02,38.24)));return L*top(440,700,.93)
tx(176,dict(ord=[("TA'R",35.53),("IKK',",36.0),("HVA'",36.28),('DE',36.58)],st=150,til=37.14,fra=35.46),dict(ord=[('BYDER,',36.75)],st=270,til=37.14,fra=35.5))
tx(176,dict(ord=[("JEG'",37.22),("IKK'",37.44),('ET',37.79)],st=170,til=38.42,fra=37.2),dict(ord=[('BARN',38.03)],st=290,til=38.42,ind='slag',venter=0,fra=37.3))
# ---------- S11: kortet, der ikke findes
@functools.lru_cache(1)
def pizza():
    C,a=laes('p/pizza.png',True);y,x=np.mgrid[0:896,0:896].astype(f32);x-=451;y-=451;v=np.minimum(np.clip(x+.5,0,1),np.clip(y+.5,0,1));return C,a*(1-v)
@functools.lru_cache(1)
def bord():
    I=laes('hent/t/oak_veneer_01_diff.jpg');I=cv2.resize(I,(1920,1920));I=I[:,420:1500];g=graa(I);return (g/g.mean()*.030*KOLD).astype(f32)
def s_invit(s):
    L=bord()*(.45+1.5*spot(540,1040,760))[...,None];C,a=pizza();R=206.;q=R/399.;z=1+.05*d_(s,38.52,40.94)+.012*pu(s)
    for i,(x,y,v) in enumerate(((245,735,0),(835,735,90),(835,1325,180),(245,1325,270))):
        t0=39.34+.055*i;k=haard(s,t0,t0+.34);u=haard(s,40.58+.03*i,40.92+.03*i);rot=v+(1-k)*(-130-60*i)+u*170+(1-k)*16*(s-38.5);x,y=540+(x-540)*z,1030+(y-1030)*z;kom=ud(d_(s,38.50+.05*i,38.72+.05*i));x+= (1-kom)*(x-540)*1.6;y+=(1-kom)*(y-1030)*1.6;t=math.radians(rot);c,sn=q*z*math.cos(t),q*z*math.sin(t);M=f32([[c,-sn,x-c*451+sn*451],[sn,c,y-sn*451-c*451]])
        m=warp(a,M);p=warp(C,M);sh=bloed(warp(a,f32([[c,-sn,x+16-c*451+sn*451],[sn,c,y+24-sn*451-c*451]])),15);L=L*(1-.8*sh[...,None]);li=(.55+.8*spot(430,900,900))[...,None];L=over(L,kold(p,.62)*li*1.05,m)
    return L*top(420,560,.9)
tx(170,dict(ord=[('ALDRIG',38.60),('VÆRET',38.92),('HAM,',39.20)],st=150,til=40.80),dict(ord=[('DE',39.40),('INVITERER',39.58)],st=230,til=40.80,ind='slag',fra=38.6))
@functools.lru_cache(1)
def NOTER():return ((37.95,38.46,'De er lige store'),(39.80,40.72,'Kortet findes ikke'),(43.95,45.20,'De er lige lange'),(61.62,63.5,'Det er cirkler, ikke en spiral'),(65.2,66.05,'Ansigtet er hult'))
def forklar(I,s):
    for a,b,t in NOTER():
        if a<=s<b:I=maerkat(I,t,s-a,til=b-a)
    return I
syn.EFTER.append(forklar)

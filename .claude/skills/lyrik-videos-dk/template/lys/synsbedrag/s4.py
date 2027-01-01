"""S19 stikkontakten · S20 tre lamper, tre skygger · S21 cirklerne · S22 det hule ansigt · S23 mareridtet · S24 hjertet af ham, der falder fra hinanden til penge igen"""
from syn import *
import s1,s2,s3
from s2 import blodt
# ---------- S19
def rbox(x,y,bx,by,r):qx,qy=np.abs(x)-bx+r,np.abs(y)-by+r;return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
@functools.lru_cache(4)
def stik(n=620):
    """en dansk stikkontakt som hoejdekort med lys fra oppe til venstre. Uden mund, for den bevaeger sig"""
    y,x=np.mgrid[0:n,0:n].astype(f32);x=(x-n/2)*600/n;y=(y-n/2)*600/n;R_=rbox(x,y,272,272,34);r=np.hypot(x,y);h=np.clip(-R_/16,0,1);h=1-(1-h)**2;h=h*18+3*np.clip(-rbox(x,y,232,232,18)/4,0,1);b=np.clip((206-r)/7,0,1);h=h-26*b;h=cv2.GaussianBlur(h,(0,0),1.5*n/600)
    gx,gy=cv2.Sobel(h,cv2.CV_32F,1,0)/8*600/n*1.2,cv2.Sobel(h,cv2.CV_32F,0,1)/8*600/n*1.2;nn=1/np.sqrt(1+gx*gx+gy*gy);li=np.clip((.50*gx+.58*gy+.64)*nn/1.0,0,1.6);a=np.clip(-R_*n/600+.5,0,1)
    inde=(r<204).astype(f32);sk_=1-.55*inde*np.clip(1-cv2.warpAffine(cv2.GaussianBlur(inde,(0,0),12*n/600),f32([[1,0,18*n/600],[0,1,26*n/600]]),(n,n)),0,1)*1.6;C=.86*(.18+1.15*li)*np.clip(sk_,.2,1);return C.astype(f32),a.astype(f32)
TALE=[56.21,56.43,56.60,56.85,56.95,57.14,57.29,57.42,57.55,57.87,58.19,58.36]
def mundaab(s):return max([.12]+[math.exp(-((s-t-.07)/.065)**2) for t in TALE])
def s_stik(s):
    L=np.zeros((H,W,3),f32)+(.42*(.30+1.05*spot(420,860,900)))[...,None]*KOLD;C,a=stik();k=ud(d_(s,58.16,58.30));va=blod(d_(s,57.25,57.5))
    o=mundaab(s) if s<58.24 else .12
    for i,(cx,cy,z) in enumerate(((540,1010,1.),(-85,1010,1.),(1165,1010,1.),(540,1635,1.),(-85,1635,1.),(1165,1635,1.))):
        ryst=5*math.sin(60*s)*math.exp(-9*max(0,s-58.24))*(s>58.24)*(i==0);M=f32([[z,0,cx-310*z+ryst],[0,z,cy-310*z]]);m=warp(a,M);p=warp(C,M);sh=bloed(warp(a,f32([[z,0,cx-310*z+9],[0,z,cy-310*z+14]])),12);L=L*(1-.45*sh[...,None]);li=(.35+1.0*spot(420,860,900));V=p*li*1.0;oi=mundaab(s-.10*i) if i else o
        x,y=(X-cx-ryst)/z,(Y-cy)/z;ho=np.zeros_like(x)
        for sg in (-1,1):ho=np.maximum(ho,np.clip((27-np.hypot(x-sg*92,y))*z+.5,0,1))
        md=np.minimum(108-np.hypot(x/1.0,(y-22)/(.70+.52*oi)),y-(62-8*oi));ho=np.maximum(ho,np.clip(md*.75*z+.5,0,1));kl_=np.clip((cv2.GaussianBlur(ho,(0,0),3)-.5)*2,0,1)*0;V=V*(1-ho)+ho*(.006+.03*np.clip((y-40)/80,0,1));kant=np.clip(cv2.warpAffine(ho,f32([[1,0,-2],[0,1,-4]]),(W,H))-ho,0,1);V=V+kant*.35*li
        f=(KOLD*(1-va)+f32((1.16,.92,.66))*va) if i==0 else KOLD;L=over(L,(V[...,None]*f).astype(f32),m)
    if s>=58.1:
        # stikket bliver sat i, og saa er der stille
        cy=mix(2300,1022,k);cx=540;y0=cy;rr=np.hypot(X-cx,Y-cy);ka=np.clip(58-np.abs(X-cx-22*np.sin((Y-cy)/210.)*np.clip((Y-cy-150)/200,0,1)),0,1)*(Y>cy);sh=bloed(np.maximum(np.clip(186-np.hypot(X-cx-16,Y-cy-34),0,1),0),24);L=L*(1-.7*sh)[...,None]
        u=(X-cx-22*np.sin((Y-cy)/210.)*np.clip((Y-cy-150)/200,0,1))/30.;km=np.clip((1-np.abs(u))*30+.5,0,1)*(Y>cy);L=over(L,((.03+.16*np.clip(.5-.9*u-.6*u*u,0,1))[...,None]*KOLD).astype(f32),km.astype(f32))
        m=np.clip(178-rr+.5,0,1);nz=np.sqrt(np.clip(1-(rr/178)**2,0,1));flad=np.clip((150-rr)/12,0,1);li=.022+.19*np.clip(-.5*(X-cx)/178*(1-flad)-.6*(Y-cy)/178*(1-flad)+.5,0,1)+.05*np.exp(-((X-cx+60)**2+(Y-cy+70)**2)/70**2);rib=np.clip(1-np.abs(rr-128)/3,0,1)*.05;L=over(L,((li+rib)[...,None]*KOLD).astype(f32),m.astype(f32))
    return L*top(430,690,.97)
tx(170,dict(ord=[("DET'",56.20),('UNDERLIGT,',56.42),('DU',56.84),("SI'R",56.95)],st=150,til=58.58,fra=56.17),dict(ord=[('TIL',57.13),('MIG,',57.28),('JEG',57.41),("SNAK'",57.54)],st=150,til=58.58,fra=56.2),dict(ord=[('FOR',57.86),('MEGET',58.18)],st=250,til=58.58,ind='slag',fra=56.4,venter=.13))
# ---------- S20: tre lamper, tre skygger
def s_mig(s):
    C,a=laes_hoved();z=1.28*(1+.035*d_(s,58.72,61.2));cx,cy=mix(560,540,0),0;y0=690-232*z+40;x0=545-705*z;M=f32([[z,0,x0],[0,z,y0]]);tt=(60.06,60.34,60.64);K=[ud(d_(s,t-.03,t+.10)) for t in tt];t0=blod(d_(s,58.70,59.1))
    q=stoej(W,H,26,7,4);vg=.52*(.94+.10*q);L=vg[...,None]*(.10+.30*t0*spot(540,1180,640))[...,None]*KOLD
    m=warp(a,M);p=warp(C,M)
    for (dx,dy,zz,f,lx),k in zip(((215,30,1.10,f32((1.15,.72,.38)),820),(-235,10,1.13,f32((1.10,.78,.46)),260),(-10,-190,1.16,f32((1.22,.86,.52)),540)),K):
        if k<=0:continue
        Ms=f32([[z*zz,0,x0*1+dx-705*z*(zz-1)],[0,z*zz,y0+dy-900*z*(zz-1)]]);sh=bloed(warp(a,Ms),9);L=L+(vg*k*.42*(1-.93*sh)*(.30+1.0*spot(lx,1100,900)))[...,None]*f
    lk=.55*t0+.28*sum(K);kk=min(1,sum(K)/1.6);H_=np.maximum(kold(p,.35+.20*kk)*mix(f32((1,1,1)),f32((1.12,.95,.74)),kk)-.0035,0)*(1.1+1.2*kk)*(.35+.65*lk)*1.35;L=over(L,H_.astype(f32),m);L=L*(1-.93*blodt((Y-1560)/330))[...,None];return L*top(480,720,.80 if sum(K)<.1 else .62)
@functools.lru_cache(1)
def laes_hoved():C,a=laes('p/kundo.png',True);return C,a
tx(170,dict(ord=[('INGEN',58.82),('HAR',59.0),('VÆRET',59.12),('SÅ',59.30)],st=150,til=61.1,fra=58.78),dict(ord=[('ÆGTE',59.44),('LIGESOM',59.72)],st=190,til=61.1,fra=58.9),dict(ord=[('MIG',60.06),('MIG',60.34),('MIG',60.64)],st=250,til=61.1,ind='slag',fra=59.1,venter=.0))
# ---------- S21: det er cirkler
def s_start(s):
    cx,cy=540,1180;z=mix(.35,1,ud(d_(s,61.18,61.5)))*(1+2.6*ind(d_(s,63.40,63.68)));dr=.05*(s-61.2)+1.3*(1-ud(d_(s,61.18,61.55)));x,y=(X-cx)/z,(Y-cy)/z;r=np.hypot(x,y)+1e-3;v=np.arctan2(y,x)+dr;L=np.zeros((H,W),f32)+.205;li=.45+.95*spot(540,1180,820)
    for i,R in enumerate((92,160,236,320,412,512,622,742,872,1012,1160)):
        n=max(8,int(round(2*math.pi*R/(38+R*.085)/2))*2);st=(11.5+R*.030);f=(v/(2*math.pi)*n)%n;k=np.floor(f);aa=(f-k-.5)*2*math.pi/n*R;rr=r-R;t=math.radians(19);u1=aa*math.cos(t)-rr*math.sin(t);u2=aa*math.sin(t)+rr*math.cos(t);d=st-np.maximum(np.abs(u1),np.abs(u2));d2=st-5-st*.10-np.maximum(np.abs(u1),np.abs(u2));m=np.clip(d*z+.5,0,1)*(1-np.clip(d2*z+.5,0,1));L=L*(1-m)+m*np.where(k%2==0,.70,.008)
    L=(L*li)[...,None]*KOLD;R=412.;k=(s-61.42)/(62.50-61.42);k=kl(blod(k)*.35+kl(k)*.65)
    if k>0 and s<63.5:
        va=np.arctan2(x,-y)%(2*math.pi);d=np.abs(r-R)*z;paa=(va<=2*math.pi*k)|(k>=1);hx_=cx+R*z*math.sin(2*math.pi*k);hy=cy-R*z*math.cos(2*math.pi*k);p=np.hypot(X-hx_,Y-hy);bl_=pu(s,5)*.25 if k>=1 else 0;li2=np.clip(8-d+.5,0,1)*paa;L=L*(1-li2[...,None])+(li2*(1.35+bl_))[...,None]*VARM;L=L+(np.exp(-d/22)*paa*.20+np.exp(-p/34)*1.3*(k<1)+np.clip(20-p,0,1)*1.4)[...,None]*VARM
    L=L*(1-.985*(1-blodt((Y-420)/260)))[...,None]
    return L.astype(f32)*(1-ind(d_(s,63.52,63.68)))
tx(170,dict(ord=[('JEG',61.28),('HAR',61.38),('SAGT',61.52),('MIN',61.74),('MENING',61.90)],st=150,til=63.5,fra=61.22),dict(ord=[('LIGE',62.20),('FRA',62.33)],st=150,til=63.5,fra=61.4),dict(ord=[('STARTEN',62.48)],st=290,til=63.5,ind='slag',fra=61.5,venter=0) )
# ---------- S22
def s_maske(s):
    L=s3.blender('maske',s);g=graa(L);L=L*(.62*np.clip(g/.42,.02,3)**.75)          # mere forskel paa lys og skygge i gipsen
    return cv2.warpAffine(L.astype(f32),f32([[.92,0,43],[0,.92,262]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*top(600,760,.9)
tx(170,dict(ord=[('ÆRLIG',63.75),('OM,',64.04),('HVORDAN',64.14),('JEG',64.49)],st=150,til=66.0,fra=63.70),dict(ord=[('VIRKELIG',64.65)],st=270,til=66.0,ind='slag',fra=63.8,venter=0),dict(ord=[('HAR',64.97),('DET',65.25)],st=150,til=66.0,fra=64.2))
# ---------- S23: "All Is Vanity" (C. Allan Gilbert, 1892)
@functools.lru_cache(1)
def vanity():
    I=laes('f/vanity.jpg');g=graa(I);I=(np.clip(g-.004,0,1)*KOLD).astype(f32);y,x=np.mgrid[0:1219,0:800].astype(f32);e=np.minimum(np.minimum(x,799-x)/40,np.minimum(y,1120-y)/60);I*=np.clip(e,0,1)[...,None];return cv2.resize(I,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
def s_mare(s):
    I=vanity();k=haard(s,66.70,67.46);q=1+.03*d_(s,67.4,67.9);z=mix(1.62,.735,k)*q;cx,cy=mix(720,812,k),mix(820,905,k);fl=.9+.12*math.sin(s*23)*math.sin(s*7.3);L=cv2.warpAffine(I,f32([[z,0,540-z*cx],[0,z,1120-z*cy]]),(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)*mix(.72,1.10,k)
    lx,ly=540+z*(1238-cx),1120+z*(1050-cy);p=np.hypot((X-lx),(Y-ly)*.75);L=L+(np.exp(-(p/(34*z))**2)*1.1+np.exp(-p/(170*z))*.16)[...,None]*VARM*fl;L=L*(1+.55*np.exp(-p/(330*z))[...,None]*(VARM-.6)*.9);return L.astype(f32)*top(360,640,.96)*(1-blod(d_(s,67.77,67.92)))
tx(170,dict(ord=[('LIGE',66.15),('MEGET,',66.35),('OM',66.51),('DET',66.64)],st=150,til=67.80,fra=66.14),dict(ord=[('ENDER',66.81),('I',67.19),('ET',67.25)],st=150,til=67.80,fra=66.2),dict(ord=[('MARERIDT',67.42)],st=290,til=67.80,ind='slag',fra=66.4,venter=0))
# ---------- S24: hjertet er ham. Saa vender stykkerne sig, og der er kun penge tilbage
@functools.lru_cache(1)
def stykker():
    C,a=laes('p/kundo.png',True);bg=f32((.80,.70,.58));C=graa(C)*.55+C*.45;I=C*1.9*a[...,None]*f32((1.10,.97,.80))+bg*.62*(1-a[...,None]);z=.74;M=f32([[z,0,540-735*z+20],[0,z,1000-690*z]]);B=warp(I.astype(f32),M);B=(srgb(np.clip(B,0,1))*255).astype(np.uint8);U=[]
    for x,y,zz,rot,n,st in s1.punkter():
        b=.285*st;t=math.radians(rot);q=f32([[b*math.cos(t),-b*math.sin(t)],[b*math.sin(t),b*math.cos(t)]]);o=f32([x,y])-q@f32([220,93.5]);P_2=cv2.warpAffine(B,np.hstack([q,o[:,None]]),(440,187),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);J=np.zeros((300,520,4),np.uint8);J[56:243,40:480,:3]=P_2;J[56:243,40:480,3]=255;J[56:59,40:480,:3]=235;J=J[:,::-1].copy();U.append(skia.Image.fromarray(J,colorType=skia.kRGBA_8888_ColorType))
    return U
def s_slut(s):
    ank=ud(d_(s,67.90,68.34));th=mix(-.62,0,ank)+.02*math.sin(3*(s-68.3));e=blod(d_(s,69.10,S0+SEK))
    th=mix(th,1.02-.10,e)
    def vend(i):return math.pi*(1-haard(s,69.02+.0035*(i*37%92),69.34+.0035*(i*37%92)))
    lille=mix(900,0,ank)
    C,a,h=s1.mobil(s,th,lille,vend=vend,bagpaa=stykker());varm=blod(d_(s,68.0,68.35))*(1-blod(d_(s,69.1,69.6)));L=(s1.vaeg()*.62)[...,None]*KOLD*(.35+1.9*spot(540,900,760)[...,None]);L=L*(1-.72*h[...,None]);L=L+(spot(540,980,430)*varm*.085)[...,None]*VARM
    ens=blod(d_(s,69.05,69.5));C=kold(C,mix(1.,.72,ens))*(mix(1.35,1.45,ens)+.25*pu(s));L=over(L,C,a);return skilte(L,s)
def skilte(L,s):
    """LIKE, FOELG og SKRIV haenger i hver sin snor"""
    for i,(o,x,t0) in enumerate((('LIKE',215,68.02),('FØLG',540,68.14),('SKRIV',865,68.26))):
        k=ud(d_(s,t0,t0+.26));u=ind(d_(s,69.46+.03*i,69.70+.03*i));y=mix(-260,1648,k)-(1950*u);v=math.radians(3.2*math.sin(7*(s-t0))*math.exp(-1.6*max(0,s-t0)))
        if k<=0 or y<-200:continue
        c,a=skilt(o);M=sted(x+math.tan(v)*60,y,1.,300,170,v);sn=np.clip(1.6-np.abs(X-x),0,1)*(Y<y-66);L=L*(1-.55*sn[...,None])+(sn*.24)[...,None]*KOLD;sh=bloed(warp(a,M+f32([[0,0,16],[0,0,24]])),13);L=L*(1-.6*sh[...,None]);L=over(L,warp(c,M),warp(a,M))
    return L
@functools.lru_cache(4)
def skilt(o):
    def t(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(8,12,284,146),12,12,skia.Paint(AntiAlias=True,Color=0xFFE9DFC9));F=skia.Font(lys._tf('anton'),100);b=F.measureText(o);F=skia.Font(lys._tf('anton'),min(112,100*236/b));b=F.measureText(o);c.drawString(o,150-b/2,86+F.getSize()*.38,F,skia.Paint(AntiAlias=True,Color=0xFF101114))
    C,a=sk(t,300,170);return C*.85,a
tx(178,dict(ord=[('ER',67.94),('JEG',68.06),('BARE',68.31)],st=170,til=69.62,fra=67.94),dict(ord=[('MIG',68.66),('MIG',68.97),('MIG',69.17),('MIG',69.35)],st=270,til=69.68,ind='slag',fra=68.0,venter=0))

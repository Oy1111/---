"""Kundo, Lamin – North Face: NORDVÆGGEN. python3 start.py stil MAPPE/ n1 n2 …  |  python3 start.py del a b ud.mp4"""
import sys,json,glob,subprocess,skia
from klods import *
from klods import _g
T_=1.63264;N=1665;TOT=N/30;ORD=json.load(open(HER+'/ord.json'))
w=lambda i,j:ORD[i][j][1]
TT=SKILL+'/template/ting/ttf/'
@functools.lru_cache(None)
def tf(n):return skia.Typeface.MakeFromFile(TT+n+'.ttf')
def font(n,s):f=skia.Font(tf(n),s);f.setEdging(skia.Font.Edging.kAntiAlias);f.setSubpixel(True);return f
def noegle(t,K,f=blod):
    """K = [(tid, vaerdi)], vaerdi tal eller tuple. Bloed mellem noeglerne"""
    if t<=K[0][0]:return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b:
            k=f((t-a)/(b-a)) if b>a else 1.
            return tuple(mix(p,q,k) for p,q in zip(x,y)) if isinstance(x,tuple) else mix(x,y,k)
    return K[-1][1]
kick=lambda t:math.exp(-7*((t-.0)%T_));snare=lambda t:math.exp(-7*((t-1.22)%T_))
# ================================================================ liften (lynlaasen)
YS=[(0,.34),(.35,.34),(1.2,.55),(2.8,.66),(3.3,1.12),(5.9,1.42),(8.3,1.70),(9.95,1.86),(10.25,2.0),(11.0,2.85),(13.45,4.45),(13.9,4.52),(15.6,4.55),(18.8,4.62),(22.2,4.72),(26.9,4.80),(28.7,4.92),(30.4,5.05),(33.4,5.30),(36.9,6.75),(37.3,6.82),(41.8,7.0),(43.4,7.05),(44.9,7.10),(46.9,7.22),(47.5,7.30),(49.4,8.72),(50.4,8.84),(51.55,8.86),(51.75,9.0),(54.55,9.0),(55.35,.34),(55.5,.34)]
def ys_(t):
    y=noegle(t,YS);hak=.018*math.exp(-9*((t-.0)%(T_/4)))*(1 if 1.2<t<54 else 0);return y+hak*(0 if 10.2<t<13.4 or 47.5<t<49.4 else 1)
# ================================================================ kamera: (cx, cy, log z)
Lz=math.log
def KA(t):
    y=ys_(t);V=(0.,4.62,Lz(186));
    K=[(0,V),(.30,V),(1.12,(0.,1.20,Lz(1060))),(1.75,(.0,1.22,Lz(1120))),(2.75,(.02,1.30,Lz(1080))),(3.25,(.27,1.70,Lz(790))),(5.8,(.28,1.90,Lz(750))),(6.35,(.0,.93,Lz(880))),(8.1,(.0,1.03,Lz(950))),(8.5,(.05,2.34,Lz(880))),(9.9,(.05,2.48,Lz(840))),(10.3,(.0,2.64,Lz(740))),(11.0,(.0,3.44,Lz(690))),(13.45,(.0,4.92,Lz(730))),(13.95,(-.30,4.96,Lz(600))),(15.55,(-.36,4.94,Lz(570))),(16.05,(1.74,5.70,Lz(790))),(17.5,(1.76,5.72,Lz(820))),(18.7,(1.78,5.72,Lz(840))),(19.15,(.18,5.13,Lz(900))),(20.5,(.16,5.17,Lz(860))),(20.95,(-.42,5.20,Lz(700))),(21.95,(-.42,5.16,Lz(660))),(22.55,(0.,4.78,Lz(200))),(24.0,(0.,4.72,Lz(190))),(26.7,(0.,4.75,Lz(206))),(27.38,(-.62,5.53,Lz(820))),(28.6,(-.60,5.56,Lz(880))),(29.0,(-.20,5.30,Lz(620))),(30.3,(.10,5.34,Lz(660))),(30.62,(-1.05,5.72,Lz(560))),(32.1,(-1.05,5.74,Lz(600))),(32.9,(-.55,5.75,Lz(480))),(33.55,(.0,5.7,Lz(360))),(33.95,(.30,6.02,Lz(700))),(35.4,(.26,6.52,Lz(680))),(36.9,(.10,7.20,Lz(640))),(37.35,(-.9,7.02,Lz(430))),(39.9,(-.9,7.02,Lz(455))),(40.3,(-.9,7.04,Lz(430))),(41.65,(-.9,7.06,Lz(470))),(42.1,(.66,7.53,Lz(780))),(43.35,(.66,7.53,Lz(830))),(43.75,(-.60,7.44,Lz(760))),(44.75,(-.60,7.40,Lz(780))),(45.15,(0.,7.48,Lz(470))),(45.9,(0.,7.46,Lz(480))),(46.25,(.20,7.68,Lz(900))),(47.1,(.20,7.70,Lz(920))),(47.55,(.34,7.98,Lz(690))),(49.4,(.34,9.24,Lz(640))),(49.95,(.10,9.38,Lz(630))),(50.6,(.03,9.44,Lz(640))),(52.06,(.02,9.44,Lz(670))),(52.62,V),(55.0,V),(55.5,V)]
    cx,cy,lz=noegle(t,K);z=math.exp(lz)
    a=.0
    for t0,s in RYST:
        if t>=t0:a+=s*math.exp(-9*(t-t0))
    cx+=a*math.sin(t*71)/z;cy+=a*math.sin(t*89+1)/z
    st=noegle(t,[(0,0),(8.4,0),(8.7,1),(9.7,1),(10.1,.25),(13.2,.35),(13.6,0)])
    rot=.35*math.sin(2*math.pi*t/TOT*5)+st*(1.1*math.sin(t*23)+.7*math.sin(t*37));return Kam(cx,cy,z*(1+.006*kick(t)),rot)
RYST=[(w(2,3),9),(w(2,5),10),(w(4,1),16),(w(5,4)+.05,12),(w(14,0)+.06,26),(w(14,2),8),(w(18,1),7),(w(19,0),12),(w(19,3)+.02,9),(w(22,6),22),(w(17,1),8)]
VAR=[(0,0.),(17.52,0.),(17.75,1.),(18.9,1.),(19.4,.45),(20.6,.15),(21.9,0.),(24.06,0.),(24.45,1.),(26.9,.95),(27.5,.25),(28.7,.3),(28.95,1.),(30.3,1.),(30.6,0.),(33.1,.1),(33.5,.35),(34.,.12),(37.,0.),(41.7,0.),(42.1,.62),(43.4,.6),(43.65,0.),(44.9,0.),(45.3,.3),(47.2,.35),(47.6,.6),(49.7,.75),(50.1,1.),(52.2,.95),(53.2,.55),(54.8,0.),(55.5,0.)]
SNE=[(0,.42),(3,.40),(8.3,.38),(9.8,.52),(13.,.36),(15.8,.33),(16.8,.34),(17.55,.56),(18.5,.0),(19.5,.06),(21.9,.30),(22.2,.42),(23.2,.93),(24.95,.93),(25.95,-.05),(27.2,.0),(27.6,.26),(28.8,.26),(30.3,.22),(30.6,.66),(32.9,.62),(33.5,.40),(36.9,.44),(37.4,.78),(41.7,.78),(42.2,.48),(43.5,.55),(44.9,.46),(46.9,.40),(49.,.32),(50.,.26),(52.2,.16),(54.,.30),(55.2,.42),(55.5,.42)]
VAAD=[(0,0),(17.7,0),(18.4,1),(19.8,.5),(21.5,0),(24.3,0),(25.3,1),(27.2,.3),(28.,.0),(49.9,0),(51.,.4),(53.,.2),(54.,0),(55.5,0)]
VIND=[(0,1.),(8.35,1.),(8.65,20.),(9.7,18.),(10.3,3.),(16.,2.),(17.6,1.),(27.,1.),(44.9,1.),(45.3,3.),(47.,1.5),(55.5,1.)]
_vt=np.array([noegle(i/30,VIND) for i in range(N+1)]);_vs=np.r_[0,np.cumsum(_vt[:-1])];_k=max(1,round(_vs[-1]*8/1400));_vs=_vs/_vs[-1]*_k;_dv=np.diff(_vs)*1400
# ================================================================ sneskrift og sne, der er trykket vaek
@functools.lru_cache(None)
def bogst(s,f='anton',st=300):
    ft=font(f,st);b=ft.measureText(s);m=ft.getMetrics();h=m.fCapHeight;S=skia.Surface(int(b+40),int(h+40));c=S.getCanvas();c.clear(0);c.drawString(s,20,20+h,ft,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));return np.array(S.makeImageSnapshot().toarray())[...,3].astype(f32)/255,b,h
def skriv(kam,s,x,y,bredde,bloed=2.,f='anton',rot=0.):
    """ordet som maske paa stoffet, midt i (x,y), bredde i enheder"""
    a,b,h=bogst(s,f);z=bredde*kam.z/b;X,Y=kam.til(x,y);r=math.radians(-rot+kam.rot);c,sn=math.cos(r)*z,math.sin(r)*z;mx,my=a.shape[1]/2,a.shape[0]/2;M=f32([[c,-sn,X-c*mx+sn*my],[sn,c,Y-sn*mx-c*my]]);q=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if z<.6 else cv2.INTER_LINEAR);return cv2.GaussianBlur(q,(0,0),bloed)
# ================================================================ musikvideoen kastet op paa stoffet
@functools.lru_cache(40)
def _mvb(d,i):F=sorted(glob.glob(f'{HER}/mv/{d}/*.jpg'));return lin_(cv2.imread(F[max(0,min(len(F)-1,i))])[...,::-1])
def lin_(I):return (I.astype(f32)/255)**2.2
def projekt(kam,d,i,midt,bredde,ud,gain,tint=(1,1,1),kant=.12,a=1.):
    """udsnit 'ud' (x0,y0,x1,y1 i 960x720) af billede i paa et felt med midten 'midt' og 'bredde' enheder bredt"""
    if a<=0:return np.zeros((H,W,3),f32)
    B=_mvb(d,i);x0,y0,x1,y1=ud;X,Y=kam.fra();h=bredde*(y1-y0)/(x1-x0);u=(X-midt[0])/bredde+.5;v=(midt[1]-Y)/h+.5;J=cv2.remap(B,(x0+u*(x1-x0)).astype(f32),(y0+v*(y1-y0)).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);m=np.clip(np.minimum(np.minimum(u,1-u),np.minimum(v,1-v)*h/bredde)/kant,0,1);m=m*m*(3-2*m);J=J/(1+1.3*J.max(-1,keepdims=True));return (J*gain*(m*a)[...,None]*f32(tint)).astype(f32)
# ================================================================ scenerne: figurer og ting
def paa_vej(t,t0,d=.22,op=.0):
    """kommer op af sneen med et lille hop"""
    x=(t-t0)/d
    return -9. if x<=0 else 1+.18*math.exp(-5*x)*math.sin(x*6)-math.exp(-6*x)
def figurer(t,y,kam):
    F=[];A=F.append;G_=[]
    st=blod((t-8.38)/.16)*(1-blod((t-9.85)/.2));duo=1-st
    lift=Fig('lift',0,y+.02,.50/299*596,anker=(.5,150/596),kappe=0,skygge=.9,loeft=.07,gain=.60-.30*blod((t-5.95)/.3)*(1-blod((t-8.25)/.2)),kant=.35)
    hop=.012*kick(t)+.012*snare(t);top=y+.255
    F2=[]
    if duo>.5:F2.append(Fig('duo2',0,top+hop*.6,.455,kappe=0,loeft=.10,gain=2.3,kant=1.2))
    else:F2.append(Fig('blaest2',.03+.012*math.sin(t*31),top,.43,loeft=.10,gain=2.3,kant=1.2,rot=-3+2.5*math.sin(t*27)))
    # --- skiltet med kataloget
    if 2.7<t<7.2:
        k=paa_vej(t,w(1,0));A(Fig('pael',.60,1.10+(k-1)*.9,1.02,skygge=.7));k2=paa_vej(t,w(1,3));
        if t>w(1,0):A(Fig('k_katalog',.625,1.92+(k-1)*.9,.155,anker=(.5,.5),kappe=.022,rot=-1.5+3*math.exp(-4*max(0,t-w(1,2)))*math.sin(14*(t-w(1,2))),loeft=.14,tint=(1,.86,.9)))
        if t>w(1,3):A(Fig('k_mil',.635,1.72,.158*min(1.,k2),anker=(.5,.5),kappe=.022,rot=2+7*math.exp(-4*(t-w(1,3)))*math.sin(15*(t-w(1,3))),loeft=.14,tint=(1,.86,.9)))
    # --- uret haenger i lynlaasens tap
    if 5.9<t<8.9:
        k=ud((t-5.95)/.35);sv=9*math.exp(-1.6*max(0,t-6.1))*math.sin(5.2*(t-6.1))+1.2*math.sin(t*3.1);gl=math.exp(-((t-w(2,5)-.12)/.16)**2)
        A(Fig('ur',0.,y-.52+(1-k)*-.9,1.02,anker=(.5,.03),rot=sv,loeft=.13,gain=.72+1.5*gl,kant=0.,skygge=.9))
    # --- farten: telt og pauseskilt suser forbi
    if 10.3<t<14:
        A(Fig('k_pause',-.52,3.02,.34,anker=(.5,.0),loeft=.12,kappe=.02));A(Fig('pael',-.52,2.16,.80,skygge=.6))
        A(Fig('telt',.60,3.84,.40,kappe=.02,loeft=.12,gain=.85,selv=.25))
    # --- Krak: naalen leder
    if 13.9<t<16:
        q=(t-13.97);P=[(13.97,(-1.02,5.05)),(14.5,(.28,5.12)),(14.95,(-.95,4.74)),(15.15,(-.66,4.77))];x,yy=noegle(t,P);fald=blod((t-w(5,4)-.12)/.22);A(Fig('naal',x,yy+.05*abs(math.sin(q*11))*(1-fald),.50,anker=(.5,1.),rot=-78*fald,loeft=.16*(1-.5*fald),tint=mix(f32((1,1,1)),f32((.5,.5,.52)),fald*.7)))
    # --- hun saetter sig, og sedlerne falder
    if 18.7<t<22.3:
        k=ud((t-w(8,2)+.10)/.30);A(Fig('kvinde2',.47,4.60+.5*(1-k)-.03*math.exp(-8*max(0,t-w(8,2)-.15))*math.sin(25*(t-w(8,2))),.66,anker=(.5,.60),a=min(1,k*3),gain=2.1,loeft=.10))
    # --- kontrakten ruller ned over folderne
    if 20.6<t<22.7:
        k=blod((t-w(9,1))/.62);L=.08+1.34*k;im='kontrakt';
        def mk(J,k=k,L=L):
            n=J.shape[0];c=int(n*(L/1.43));J=J.copy();v=np.linspace(0,1,n)[:,None];J[...,3]*=(v<L/1.43);J[...,:3]*=(.80+.20*np.cos(v*2*np.pi*1.45*1.43))[...,None];return J
        A(Fig(im,-.80,5.52,1.43,a=1-blod((t-22.2)/.2),anker=(.5,0.),maske=mk,loeft=.06,kant=0,gain=.62,rot=1.2*math.sin(t*5)*(1-k)))
    # --- isen
    if 27.1<t<29.2:
        b=t>w(12,3);k=paa_vej(t,w(12,0)-.05,.18);A(Fig('is2' if b else 'is1',-.60,4.80+(k-1)*.9,1.08,rot=7+6*math.exp(-6*max(0,t-w(12,3)))*math.sin(22*(t-w(12,3)))*(1 if b else 0),loeft=.10,gain=.92,kant=.3))
    # --- stemplet
    if 30.3<t<32.2:
        t0=w(14,0)+.06;yy=5.06+noegle(t,[(30.3,1.9),(t0-.10,.75),(t0,0.),(31.15,0.),(31.5,.9),(31.8,2.4)],lambda x:kl(x)**1.4);A(Fig('stempel',-1.05,yy,1.02,anker=(.5,1.),sx=1.25,loeft=.05+.25*min(1,max(0,yy-5.06)),gain=1.1,kappe=.0))
    # --- 7100 og ensrettet
    if 33.5<t<37.4:
        k=paa_vej(t,w(15,0)-.04);A(Fig('pael',.70,5.28+(k-1)*.9,.95,skygge=.6));
        A(Fig('k_top',.70,6.10+(k-1)*.9,.44,anker=(.5,.5),kappe=.03,rot=1.5,loeft=.14,tint=(1,.86,.9)))
        k=paa_vej(t,w(15,3)-.03)
        if t>w(15,3)-.03:A(Fig('pael',-.62,5.80+(k-1)*.9,.85));A(Fig('k_ens',-.62,6.88+(k-1)*.9,.56,anker=(.5,.5),kappe=.03,rot=-1.5+6*math.exp(-5*(t-w(15,3)))*math.sin(16*(t-w(15,3))),loeft=.14))
        for i,(x,v) in enumerate(((.34,.50),(-.34,.62),(.98,.44))):A(Fig('klatrer1',x,6.05-.45*i+v*(t-34.)*.8,.40,loeft=.06,gain=1.3,rot=3*math.sin(t*8+i),skygge=.7))
    # --- butikken
    if 41.7<t<43.9:
        k=paa_vej(t,w(18,0)-.02,.2);A(Fig('butik2',.70,6.72+(k-1)*.9,.92,loeft=.10,selv=.9*blod((t-w(18,1))/.12)*(1 if t>w(18,1)+.10 or int(t*30)%3 else .3),gain=.85,kappe=.0))
        k=(t-w(18,2)+.35)/.8;A(Fig('klatrer22',mix(.10,.62,kl(k)),6.72,.36*mix(1,.86,kl(k)),loeft=.05,gain=1.4,a=1-blod((k-.86)/.14),rot=3*math.sin(t*14)*(k<1)))
    # --- kontant, ikke kredit
    if 43.4<t<45.5:
        k=kl((t-w(19,0)+.16)/.16);A(Fig('bundt',-1.04,6.93+(1-k*k)*1.2,.16,rot=-4,loeft=.06+.2*(1-k),gain=.9));k=kl((t-w(19,0)+.02)/.16);A(Fig('bundt',-1.0,7.083+(1-k*k)*1.2,.16,rot=3,loeft=.06+.2*(1-k),gain=.9))
        br=max(0,t-w(19,3));o=.5
        for s in (-1,1):
            def mk(J,s=s):
                J=J.copy();h,b=J.shape[:2];yy=np.linspace(0,1,h)[:,None];xx=np.linspace(0,1,b)[None];rv=.5+.05*np.sign(np.sin(yy*23))*np.abs(np.sin(yy*23))**.5+.03*np.sin(yy*61);J[...,3]*=((xx<rv) if s<0 else (xx>=rv))
                n=cv2.resize(stoejkort()[:200,:320,1],(b,h));ka=np.maximum(np.abs(yy-.5),np.abs(xx-.5))*2;g=kl((t-w(19,0))/.6);fr=np.clip((ka-1.06+.36*g)*2.2+n*.16,0,.85)[...,None];J[...,:3]=J[...,:3]*(1-fr)+f32((.70,.83,.95))*fr;return J
            k=ud((t-43.5)/.25);A(Fig('kort',-.40+s*(.02*(br>0)+.5*br),7.24+(1-k)*.8-(3.2*br*br),.40,anker=(.5,.5),rot=-9+s*-95*br,maske=mk,loeft=.10,gain=1.05,kant=0))
    # --- lavinen af sedler
    # --- tik
    if 45.75<t<47.5:
        j=(1 if t>w(20,5) else 0)*math.exp(-3*max(0,t-w(20,5)));r=np.random.default_rng(int(t*15));A(Fig('kvinde2',.47+j*r.uniform(-.03,.03),7.10+j*r.uniform(-.015,.015),.66,anker=(.5,.60),gain=2.1,rot=j*r.uniform(-7,7),loeft=.10))
    # --- stakken op til etagen
    if 47.3<t<52.5:
        y0=6.62;n=17
        for i in range(n):
            ti=w(21,2)-.10+i*(w(21,6)+.35-w(21,2))/n;k=(t-ti)/.15
            if k<=0:continue
            yy=y0+i*.118+(1-min(1,k)**2)*.9;A(Fig('bundt',.62+.022*math.sin(i*2.4),yy,.124,rot=1.6*math.sin(i*1.7),loeft=.08,gain=.9,skygge=.7,kant=.3))
        for e,i in ((1,5),(2,10),(3,15)):
            ti=w(21,2)-.10+i*(w(21,6)+.35-w(21,2))/n+.06
            if t>ti:A(Fig(f'sal{e}',.90,y0+(i-.5)*.118,.11*paa_vej(t,ti,.15),anker=(0.,.5),loeft=.06,kant=0))
    # --- familien
    if w(22,0)-.02<t<54.75:
        k=paa_vej(t,w(22,0)-.02,.22)*(1-ind((t-54.45)/.3));A(Fig('hytte',.50,9.02+(k-1)*1.1,.72*min(1,.2+k),loeft=.10,selv=.55+.1*math.sin(t*9),gain=.75))
    if t>49.3:
        if w(22,2)-.1<t<52.55:
            k=ud((t-w(22,2)+.1)/.35);G_.append(Fig('giro',-.50,8.93-(1-k)*.7,.285,anker=(.5,.5),rot=-7+10*(1-k),loeft=.10,gain=.60,kant=0))
        if w(22,6)-.08<t<52.55:
            k=kl((t-w(22,6)+.08)/.10);G_.append(Fig('betalt',-.50,8.93,.18*mix(2.2,1,k),anker=(.5,.5),rot=9,a=min(1,k*1.5),loeft=.0,skygge=0,gain=.62,kant=0))
    return F,[lift]+F2+G_
def sedler(t,kam):
    """sedler i luften: dryp ved 'sedler', lavine ved 'money flow'"""
    Q=[]
    def en(i,x,yy,b,ph,z):
        r=np.random.default_rng(i);rx,ry,rz=ph*r.uniform(1.5,3.5)+r.uniform(0,6),ph*r.uniform(1,3)+r.uniform(0,6),r.uniform(0,6)+ph*r.uniform(-1,1);q,l=q3(x,yy,b,b*.45,rx*.55,ry*.55,rz);v=['sd1000','sd1000b','sd500','sd1000'][i%4];Q.append((z,Fig(v,0,0,1,quad=q,gain=.35+.75*l,kant=0,skygge=.5 if z<2 else 0,loeft=.16,sloer=0 if z<2 else 5.)))
    if 19.6<t<22.4:
        for i in range(26):
            r=np.random.default_rng(100+i);t0=w(8,6)-.28+r.uniform(0,.9);q=t-t0
            if q>0:x=r.uniform(-60,1140);en(i,x+60*math.sin(q*3+i),-160+q*r.uniform(900,1300)-(kam.cy-5.)*0,r.uniform(190,300),q*2.2,1 if i%6 else 3)
    if 44.5<t<47.4:
        for i in range(120):
            r=np.random.default_rng(300+i);t0=w(20,0)-.42+r.uniform(0,1.8);q=t-t0
            if q>0:x=r.uniform(-120,1200);yy=-240+q*900+q*q*1100*r.uniform(.6,1.3);z=1 if i%9 else 3;en(i,x+(x-540)*q*.35,yy,r.uniform(150,290)*(1 if z<2 else 2.2),q*3.1,z)
    return Q
# ================================================================ tekst
CREME=(.965,.955,.93);HOT=(1.,.47,.12);COLD=(.56,.84,1.)
def R(i,a,b=None):return [(ORD[i][j][0].upper().rstrip(','),ORD[i][j][1]) for j in range(a,(b if b is not None else a)+1)]
#  (ud, [(slags, ord, farve, stil)])   slags: l = lille linje, s = stort ord, m = liste
TX=[(2.82,[('l',R(0,0,2),CREME,''),('m',R(0,3,4),CREME,'h0'),('m',R(0,5),CREME,'h1'),('m',R(0,6,7),CREME,'h2')]),
 (6.02,[('l',R(1,0,2),CREME,''),('s',R(1,3,4),CREME,''),('l',R(1,5,7),CREME,'')]),
 (7.56,[('l',R(2,0,2),CREME,''),('s',R(2,3),CREME,'streg krom')]),(8.30,[('l',R(2,4),CREME,''),('s',R(2,5),COLD,'staal')]),
 (9.96,[('l',R(3,0),CREME,''),('s',R(3,1),CREME,'vind'),('l',R(3,2,5),CREME,'vind2')]),
 (11.46,[('l',R(4,0),CREME,''),('s',R(4,1),CREME,'taeller'),('l',R(4,2,3),CREME,'')]),
 (12.22,[('l',R(4,4,5),CREME,''),('s',R(4,6),CREME,'streg')]),(13.85,[('l',R(4,7,8),CREME,''),('s',R(4,9),CREME,'streg')]),
 (15.84,[('l',R(5,0),CREME,''),('s',R(5,1),CREME,''),('l',R(5,2,4),CREME,'')]),
 (17.52,[('l',R(6,2,3),CREME,'')]),(18.72,[('l',R(7,2,3),CREME,''),('s',R(7,4),HOT,'varm')]),
 (20.62,[('l',R(8,0,5),CREME,''),('s',R(8,6),CREME,'')]),(22.34,[('l',R(9,0,3),CREME,''),('s',R(9,4),CREME,'')]),
 (24.02,[('l',R(10,0,3),CREME,''),('s',R(10,4),COLD,'sne')]),(25.76,[('l',R(11,0,3),CREME,''),('s',R(11,4),HOT,'varm')]),(26.9,[('s',R(11,5),HOT,'varm')]),
 (28.72,[('s',R(12,0),CREME,''),('l',R(12,1,4),CREME,'')]),(30.50,[('l',R(13,0,3),CREME,''),('s',R(13,4),HOT,'')]),
 (32.18,[('l',R(14,0,1),CREME,''),]),(33.84,[('l',R(14,3,5),CREME,''),('s',R(14,6),COLD,'')]),
 (35.58,[('s',R(15,0),CREME,'taeller'),('l',R(15,1,2),CREME,'')]),(37.12,[('s',R(15,3,4),CREME,''),('l',R(15,5,7),CREME,'')]),
 (39.10,[('s',R(16,0),CREME,''),('l',R(16,1,4),CREME,'')]),(40.0,[('l',R(16,5,6),CREME,''),('s',R(16,7),CREME,'')]),
 (41.80,[('l',R(17,0),CREME,''),('s',R(17,1),CREME,''),('l',R(17,2,4),CREME,'streg')]),(43.42,[('l',R(18,0),CREME,''),('s',R(18,1),CREME,''),('l',R(18,2,4),CREME,'')]),
 (44.88,[('s',R(19,0),CREME,''),('l',R(19,1,3),CREME,'streg')]),(45.93,[('l',R(20,0),CREME,''),('s',R(20,1,2),CREME,'')]),(47.1,[('l',R(20,3,4),CREME,''),('s',R(20,5),CREME,'tik')]),
 (49.68,[('l',R(21,0,2),CREME,''),('s',R(21,3),CREME,''),('l',R(21,4,6),CREME,'')]),(50.6,[('l',R(22,0),CREME,''),('s',R(22,1),CREME,'')]),(52.20,[('l',R(22,2,5),CREME,''),('s',R(22,6),HOT,'')]),
 (54.75,[('l',[('KUNDO,',52.42),('LAMIN',52.52)],CREME,''),('s',[('NORTH',52.66),('FACE',52.74)],CREME,'')])]
# rækken i linje 0 har ni ord: 0 Vi' 1 to 2 brancher 3 med 4 hætte 5 handsker 6 med 7 hue
IND=[0.]+[b[0]+.0 for b in TX]
def maal(s,f,st):return font(f,st).measureText(s)
def P4(f,a,sl=0,st=0):
    p=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*f,kl(a)))
    if sl:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,sl))
    if st:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st);p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def ordraekke(c,ord_,y,st,farve,t,a0,stil,y_id):
    f=font('anton',st);ls=st*.012;mel=f.measureText(' ')*1.05;br=[f.measureText(o)+ls*(len(o)-1) for o,_ in ord_];tot=sum(br)+mel*(len(br)-1);x=540-tot/2;cap=f.getMetrics().fCapHeight
    for k,((o,t0),b) in enumerate(zip(ord_,br)):
        d=t-t0;start=ord_[0][1];vis=blod((d+.03)/.09);a=a0*max(vis,.17*blod((t-start+.05)/.1) if len(ord_)>1 else 0);dy=(1-ud((d+.03)/.16))*st*.12 if d<.2 else 0;z=1.
        if y_id=='s':z=1+.10*math.exp(-16*max(0,d))*(d>-.03)
        if a>.004:
            c.save();c.translate(x+b/2,y+dy-cap/2)
            ox=o
            if stil=='taeller':
                m=int(o.replace('.',''));q=ud((d+.08)/.34);ox=str(int(round(m*q/10)*10)) if q<1 else o;ox=ox.rjust(len(o),'0')
            if stil in('vind','vind2'):
                q=max(0,t-(8.95 if stil=='vind' else 9.62));c.translate(-1500*q*q-14*math.sin(t*40)*(d>0),10*math.sin(t*33+k)*(d>0));c.skew(.22+.9*min(1,q*2),0);c.rotate(-4*math.sin(t*29+k)*(d>0))
            if stil=='tik' and d>0:r=np.random.default_rng(int(t*15));e=math.exp(-2.2*d);c.translate(r.uniform(-46,46)*e,r.uniform(-16,16)*e);c.rotate(r.uniform(-7,7)*e);c.scale(1+r.uniform(-.1,.1)*e,1)
            if stil=='staal':z*=1+.02*math.exp(-3*max(0,d))
            c.scale(z,z);bb=f.measureText(ox)+ls*(len(ox)-1);xx=-bb/2
            for sl,al,dd in ((st*.10+6,.55,4),(5,.45,3)):
                q=xx
                for ch in ox:c.drawString(ch,q+dd*.5,cap/2+dd,f,P4((0,.01,.02),a*al,sl));q+=f.measureText(ch)+ls
            if stil=='varm' and d>-.03:
                q=xx
                for ch in ox:c.drawString(ch,q,cap/2,f,P4((1,.35,.05),a*.55*(1+.3*math.sin(t*13)),st*.09));q+=f.measureText(ch)+ls
            q=xx;p=P4(farve,a)
            if stil=='varm':p.setShader(skia.GradientShader.MakeLinear([(0,-cap/2),(0,cap/2)],[0xFFFFB04A,0xFFFF7A1E,0xFFF0480C],[0,.45,1.]));p.setAlphaf(kl(a))
            if stil=='streg krom':p.setShader(skia.GradientShader.MakeLinear([(0,-cap/2),(0,cap/2)],[0xFFFFFFFF,0xFFC4CFDB,0xFF5D6B7B,0xFFF4F8FC,0xFFAEB9C6],[0,.42,.52,.60,1.]));p.setAlphaf(kl(a))
            if stil=='staal':
                g=kl((d-.02)/.55)*2.2-.6;p.setShader(skia.GradientShader.MakeLinear([(-bb*.6,-cap),(bb*.6,cap)],[skia.Color4f(*v,1).toColor() for v in ((.74,.79,.85),(.93,.96,1.),(.70,.75,.82),(1,1,1),(.70,.75,.82),(.95,.97,1.),(.72,.77,.84))],[0,.2,kl(g-.10,.21,.97),kl(g,.22,.98),kl(g+.10,.23,.99),.995,1.]));p.setAlphaf(kl(a))
            for ch in ox:c.drawString(ch,q,cap/2,f,p);q+=f.measureText(ch)+ls
            c.restore()
        x+=b+mel
    if stil.startswith('streg'):
        t1=ord_[-1][1]+(.30 if y_id=='s' else .22);q=ud((t-t1)/.16)
        if q>0:
            X0,X1=(540-tot/2-22,540+tot/2+22) if y_id=='s' else (540+tot/2-br[-1]-12,540+tot/2+12);yy=y-cap*.48;c.drawLine(X0,yy+st*.05,X0+(X1-X0)*q,yy+st*.05-st*.10*q,P4(HOT,a0,0,max(9,st*.06)))
def tekstlag(t):
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);sne=None;bi=next((i for i,b in enumerate(TX) if t<b[0]),None)
    if bi is not None and t>=IND[bi]-.02:
        ud_,RK=TX[bi];a0=1-blod((t-ud_+.10)/.10);y=262.
        for sl,o,f,stil in RK:
            tot=' '.join(x[0] for x in o)
            if sl=='l':
                st=min(84,84*930/max(1,maal(tot,'anton',84)*1.03));cap=font('anton',st).getMetrics().fCapHeight;y+=cap;ordraekke(c,o,y,st,f,t,a0,stil,'l');y+=34
            elif sl=='s':
                st=min(372,372*950/(maal(tot,'anton',372)*1.03));cap=font('anton',st).getMetrics().fCapHeight;y+=cap+4+(st*.10 if 'Å' in tot else 0);ordraekke(c,o,y,st,f,t,a0,stil,'s');y+=40
                if stil=='sne':sne=(y-40,cap,o[0][1])
            else:
                st=124;cap=font('anton',st).getMetrics().fCapHeight;y+=cap+(0 if stil=='h0' else -4);ff=font('anton',st);d=t-o[-1][1];a=a0*blod((d+.03)/.09);X=92.;b=0.
                for m_,(wo,t0) in enumerate(o):
                    sm=ff if m_==len(o)-1 else font('anton',66);dd=t-t0;aa=a0*blod((dd+.03)/.09);xx=X+b+(1-ud((dd+.03)/.16))*-40
                    if aa>0:
                        for ss_,al in ((20,.55),(6,.4)):c.drawString(wo,xx+2,y+4,sm,P4((0,.01,.02),aa*al,ss_))
                        c.drawString(wo,xx,y,sm,P4(f,aa))
                    b+=sm.measureText(wo)+(18 if m_<len(o)-1 else 0)
                if a>0:
                    kam=KA(t);y_=ys_(t);px,py={'h0':(-.105,.64),'h1':(.106,.452),'h2':(.066,.685)}[stil];px,py=kam.til(px,y_+py+.012*kick(t)*.6);q=ud((d-.02)/.22);x1,y1=X+b+20,y-cap*.5;xk={'h0':590,'h1':662,'h2':626}[stil]
                    if q>0:
                        L=skia.Path();L.moveTo(x1,y1);L.lineTo(xk,y1);L.lineTo(xk,735);L.lineTo(px,py);m=skia.PathMeasure(L,False);D=skia.Path();m.getSegment(0,m.getLength()*q,D,True);pp=P4(HOT,a,0,5);c.drawPath(D,pp)
                        if q>.98:c.drawCircle(px,py,11,P4(HOT,a));c.drawCircle(px,py,20,P4(HOT,a*.6,0,3))
                y+=26
    if 13.9<t<15.95:krakfelt(c,t)
    if t>52.3:slutskilte_tekst(c,t)
    if t<4.1:
        k=ud((t-.06)/.22)*(1-blod((t-3.8)/.25))
        if k>0:
            s='POV: du bestiger North Face';f=font('inter-600',38);b=f.measureText(s);c.save();c.translate(540,172);c.scale(.9+.1*k,.9+.1*k);c.drawRoundRect(skia.Rect.MakeXYWH(-b/2-30,-36,b+60,72),24,24,P4((.02,.02,.025),.93*k));c.drawString(s,-b/2,13,f,P4((1,1,1),k));c.restore()
    A=np.array(S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(f32)/255                      # ikke ganget med alfa
    if sne:                                                                                     # sne oven paa bogstaverne
        y1,cap,t0=sne;g=blod((t-t0+.02)/.35)
        if g>0:
            a=int(y1-cap-50);b=int(y1+60);Q=A[a:b];al=np.clip((Q[...,3]-.75)*4,0,1)*(Q[...,:3].mean(-1)>.5);h,ww=al.shape;n=np.interp(np.arange(ww),np.arange(0,ww+40,24),np.random.default_rng(3).uniform(10,44,len(np.arange(0,ww+40,24))))*g;s=np.zeros_like(al)
            for k in (4,8,12,17,22,28,34,40):s=np.maximum(s,np.clip(al-rul(al,0,k),0,1)*(n[None]>k))
            s=np.maximum(s,np.clip(rul(al,0,-10*g)-al,0,1));s=np.clip(cv2.GaussianBlur(s,(0,0),3.2)*2.2-.45,0,1)*blod((t-t0+.02)/.1);sk=np.clip(.86+.16*(rul(s,3,4)-.3),0,1);Q[...,:3]=Q[...,:3]*(1-s[...,None])+np.stack([sk*.95,sk*.98,sk*1.02],-1)*s[...,None];Q[...,3]=np.maximum(Q[...,3],s);A[a:b]=Q
    return A
KR=skia.Image.open(HER+'/figurer/krak.png')
def krakfelt(c,t):
    k=ud((t-13.9)/.22)*(1-blod((t-15.78)/.14));
    if k<=0:return
    c.save();c.translate(540,1186+(1-k)*60);c.drawRoundRect(skia.Rect.MakeXYWH(-430,-62,860,124),62,62,P4((0,0,0),.5*k,26));nej=blod((t-w(5,4)+.02)/.14)
    c.drawRoundRect(skia.Rect.MakeXYWH(-430,-62,860,124+96*nej),58,58,P4((.97,.97,.965),k));c.save();q=skia.Path();q.addRoundRect(skia.Rect.MakeXYWH(-414,-46,92,92),26,26);c.clipPath(q,True);p=skia.Paint(AntiAlias=True);p.setAlphaf(k);c.drawImageRect(KR,skia.Rect.MakeXYWH(-414,-46,92,92),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),p);c.restore()
    s='Kundo, 7100 Vejle';n=int(kl((t-13.97)/.62)*len(s));f=font('inter-600',50);c.drawString(s[:n],-292,18,f,P4((.1,.1,.11),k))
    if int(t*3)%2==0:x=-292+f.measureText(s[:n])+5;c.drawLine(x,-26,x,26,P4((.95,.33,0),k,0,4))
    if nej>0:c.drawCircle(-368,104,27,P4((.95,.33,0),k*nej));c.drawLine(-378,94,-358,114,P4((1,1,1),k*nej,0,6));c.drawLine(-358,94,-378,114,P4((1,1,1),k*nej,0,6));c.drawString('0 adresser fundet',-292,121,font('inter-600',44),P4((.95,.33,0),k*nej))
    c.restore()
def slutskilte_tekst(c,t):pass
def slutfig(t):
    """LIKE, FØLG, SKRIV som vandreskilte paa en pael foran kameraet"""
    F=[]
    if t<52.3:return F
    ned=ind((t-54.45)/.45)*1500;k=ud((t-52.32)/.35)
    F.append(Fig('pael',540,2010+(1-k)*1300+ned,1180,skaer=True,skygge=0,gain=.9,kant=0))
    for i,(n,t0,y,r) in enumerate((('k_like',52.62,930,-1.6),('k_foelg',53.03,1110,1.4),('k_skriv',53.44,1282,-1.0))):
        d=t-t0
        if d>0:k=paa_vej(t,t0,.16);F.append(Fig(n,560,y+ned,176*min(1.12,k),anker=(.5,.5),skaer=True,skygge=0,rot=r+8*math.exp(-4.5*d)*math.sin(15*d),kappe=15,gain=1.0,kant=0,tint=(1,.86,.9)))
    return F
# ================================================================ et billede
def soem5(x):u=np.clip((np.abs(x)-.11)/2.5,0,1);q=.15625;return 5-1.05*q*u**1.15-.06*np.sin(u*2.6)*(1-q)+.035*np.sin(u*5+8.5)
def scene(n,ek=1.):
    t=n/FPS;y=ys_(t);kam=KA(t);k2=KA(t+1/FPS/2);k1=KA(t-1/FPS/2);v=noegle(t,VAR);sne=noegle(t,SNE);vaad=noegle(t,VAAD);vind=noegle(t,VIND);s=(880/kam.z)**.7
    lamp=[Lampe(kam.cx-2.05*s,kam.cy+2.15*s,2.1*s,tuple(KOLD),3.1*(1-.88*v)*(1+.10*snare(t)),3.*s),Lampe(kam.cx+mix(3.05,2.25,v)*s,kam.cy+mix(-.95,1.55,v)*s,mix(1.0,1.6,v)*s,tuple(VARM if not 28.75<t<30.55 else VARM*.3+ROED*.7),mix(.85,4.4,v)*(1+.12*kick(t)),mix(2.6,3.,v)*s)]
    F,T2=figurer(t,y,kam);Q=sedler(t,kam);Qb=[q for z,q in Q if z<2];Qf=[q for z,q in Q if z>=2];alle=F+T2+Qb+Qf+slutfig(t)
    for f in alle:f._r=f.tegn(kam)
    sk=skygger(F+T2+Qb,kam,.7,-.75) if alle else None
    plet=None;X=None
    if 16.7<t<18.8:g=ud((t-w(6,4)+.03)/.30);sm=blod((t-17.72)/.85);plet=skriv(kam,'KOLDT',kam.cx,kam.cy+(960-500)/kam.z,900/kam.z,2.2)*(1.35*g*(1-sm)-1.0*sm*0)-.10*(1-sm)*g
    if 15.7<t<18.9:Xq,Yq=kam.fra();b=np.clip(np.minimum(.66-np.abs(Xq-1.75),.40-np.abs(Yq-5.60))/.16,0,1);plet=(0 if plet is None else plet)-.40*b*b*(3-2*b)                # logoet er foent frit
    if 30.55<t<34.2:
        X,Yv=kam.fra();b=np.clip(np.minimum(.72-np.abs(X+1.05),.33-np.abs(Yv-5.27))/.10,0,1);b=b*b*(3-2*b);h=float(t>w(14,0)+.05);plet=(b*.55-skriv(kam,'AFTALE',-1.05,5.27,1.06,max(1.2,kam.z*.0028))*2.2*h)
    r=noegle(t,[(33.12,-.6),(33.85,11.),(54.5,11.),(55.25,-.6)],lambda x:kl(x));f2=(.008,.040,.165) if r>-.5 else None
    P=None
    if 22.2<t<25.9:P=projekt(kam,'bord',int(14+(t-22.25)*25),(.0,3.35),6.3,(150,40,830,720),9.5,mix(f32((.80,.93,1.06)),f32((1.,.66,.36)),blod((t-24.05)/.3)),a=blod((t-22.25)/.2)*(1-blod((t-25.1)/.75)),kant=.16)
    if 37.1<t<40.15:P=projekt(kam,'baenk',int(20+(t-37.1)*25),(-.9,6.86),2.25,(520,170,950,600),13,(1,1,1),a=blod((t-37.14)/.15)*(1-blod((t-40.02)/.10)))
    if 40.05<t<41.95:P=(0 if P is None else P)+projekt(kam,'sko',int(5.5+(t-40.05)*25*.19),(-.9,6.66),2.3,(40,70,760,560),11.,(1,1,1),a=blod((t-40.06)/.10)*(1-blod((t-41.72)/.14)))
    if P is not None:plet=(0 if plet is None else plet)+.45*blod(min(t-22.2,25.5-t)/.5 if t<30 else min(t-37.1,41.9-t)/.3)
    lk=1. if P is None or 24.<t<27. else .30                                                      # skru ned for lampen, naar der bliver vist film
    if P is not None:
        q=noegle(t,[(22.1,1.),(22.4,.12),(24.5,.12),(25.0,.22),(25.5,1.),(37.,1.),(37.25,.10),(41.65,.10),(41.95,1.)])
        for L in lamp:L.s*=q
    bl=noegle(t,[(8.38,0.),(8.62,1.),(9.6,1.),(10.0,0.)])+.25*noegle(t,[(10.2,0),(10.5,1),(13.2,1),(13.6,0)])
    O,D=jakke(kam,lamp,y,sne=sne,plet=plet,vaad=vaad,farve=(.0125,.0145,.019),farve2=f2,bryd=r,skaerm=P,skyggelag=sk,t=t,blaes=bl,rum=(.020+.05*v,.030+.02*v,.055-.02*v))
    # logoet lyser paa ordene
    if 15.9<t<18.8:
        g=max([math.exp(-5*(t-w(i,j)))*(t>=w(i,j)-.02) for i in (6,7) for j in (0,1)]);lg=hent('C',0 if kam.z>430 else 1,D['Xs'],D['Ys'])[...,1];O+=lg[...,None]*(f32((.55,.62,.70))*(1-v)+f32((.75,.50,.30))*v)*(.35+1.9*g)*(1-.6*D['sf'][...,None])
    if kam.z<430:lg=hent('C',1,D['Xs'],D['Ys'])[...,1];O+=lg[...,None]*(1-.7*D['sf'][...,None])*mix(f32((.42,.48,.56)),f32((.60,.40,.22)),v)*(.15 if P is not None else 1.)
    if 13.9<t<15.95:                                                                            # hoejdekurver: stoffet er et kort
        g=blod((t-13.92)/.35)*(1-blod((t-15.7)/.22));Z=cv2.GaussianBlur(D['Z'],(0,0),3.);fz=Z*30;gy,gx=np.gradient(fz);dd=np.abs(fz-np.round(fz))/np.maximum(np.hypot(gx,gy),.004);st=(np.round(fz)%5==0);li=np.clip((1.5+1.1*st)-dd,0,1)*(~D['inde'])*(~D['tand']);O=O*(1-.45*g)+li[...,None]*g*(f32((.25,.62,.95))*.85+st[...,None]*f32((.25,.25,.2)))
    if 28.75<t<30.6:                                                                            # soemmen er hjertekurven
        X,Yv=D['X'],D['Y'];h0=-1.25+((t-28.8)/1.70)*2.9;yk=soem5(X)
        for xb,st in ((-.72,.30),(-.18,.36),(.36,.40),(.80,.10)):
            u=(X-xb)/.085;yk=yk+st*(np.exp(-(u*1.5)**2)*1.-.42*np.exp(-((u-1.1)*1.9)**2)-.22*np.exp(-((u+1.1)*2.1)**2))
        gy,gx=np.gradient(yk);dd=np.abs(Yv-yk)*kam.z/np.sqrt(1+(gx*kam.z)**2);a=np.clip((h0-X)/.02,0,1)*np.exp(-np.clip(h0-X,0,None)*.55);hoved=np.exp(-(((X-h0)*kam.z/16)**2+(dd/16)**2)) if h0<1.3 else 0;O+=((np.exp(-(dd/5.)**2)*2.6+np.exp(-(dd/26.)**2)*.40)*a+hoved*3)[...,None]*ROED*1.15
    # himlen, og kameraets fart
    m=D['m'];
    if (m<.98).any():O=O+himmel(kam,t,v,sol=kl(v-.5)*2)*(1-np.clip(m,0,1))[...,None]
    O=faldsloer(O,(k2.cy-k1.cy)*kam.z,k2.z/k1.z)
    roed=1. if 28.75<t<30.55 else 0.
    for f in F+T2+Qb:paa(O,f,kam,v,key=(1. if P is None else .55),roed=roed,t=t)
    if 33.5<t<37.4:                                                                             # tallet paa topskiltet
        q=ud((t-w(15,0)+.08)/.34);m=skriv(kam,'%04d'%(int(round(7100*q/10))*10),.70,6.062+(paa_vej(t,w(15,0)-.04)-1)*.9,.40,.6,'barlow-condensed-800',rot=1.5)*(t>w(15,0)-.04);O*=(1-m*.97)[...,None]
    damp(O,t,(.10+.10*vaad)*max(0,v-.35)*1.5,(1.,.50,.20));snefald(O,t,TOT,(1-.82*v)*kl(.55+.45*(vind-3)/10),_vs[n%(N)],_dv[n%N],kam.cy*kam.z*.0+ (kam.cy-4.62)*520,(KOLD*.55+.45)*(.95-.5*v))
    for f in Qf+slutfig_r(alle):paa(O,f,kam,v*.4,key=1.,t=t)
    return O,t
def slutfig_r(A):return [f for f in A if f.skaer]
def billede(n):
    O,t=scene(n);I=fremkald(O,n);v=noegle(t,VAR)
    if v>.6 and not 28.7<t<30.6:                                                                # varmen faar luften til at dirre
        x,y=_g;k=(v-.6)*2.2;d=stoej(x*.004,y*.006,1.,0,-t*.9);dx=cv2.resize(d[...,0]*k,(W,H));yy,xx=np.mgrid[0:H,0:W].astype(f32);I=cv2.remap(I.astype(f32),xx+dx,yy+dx*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    A=tekstlag(t);I=I*(1-A[...,3:])+A[...,:3]*A[...,3:];I=korn(I,n)
    return vandmaerke(I)
@functools.lru_cache(None)
def _vm():
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);f=font('inter-600',40);b=f.measureText('RapFraDK');c.drawString('RapFraDK',540-b/2,1459,f,P4((0,0,0),.30,3));c.drawString('RapFraDK',540-b/2,1459,f,P4((1,1,1),.36));A=np.array(S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(f32)/255;return A[1400:1480]
def vandmaerke(I):A=_vm();I[1400:1480]=I[1400:1480]*(1-A[...,3:])+A[...,:3]*A[...,3:];return I
def u8(I):return (np.clip(I,0,1)*255+.5).astype(np.uint8)[...,::-1]
if __name__=='__main__':
    a=sys.argv
    if a[1]=='stil':
        for n in map(int,a[3:]):J=u8(billede(n));cv2.imwrite(f'{a[2]}{n:04d}.png',J if 'STOR' in os.environ else cv2.resize(J,(270,480),interpolation=cv2.INTER_AREA))
    if a[1]=='del':
        x,y=int(a[2]),int(a[3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',a[4]],stdin=subprocess.PIPE)
        for n in range(x,y):p.stdin.write(u8(billede(n)).tobytes())
        p.stdin.close();p.wait()

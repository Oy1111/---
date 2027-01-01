"""S1 penge -> hjerte (sedler paa snore) · S3 vasen af to profiler · S4 lige fliser · S5 hullet/oejet"""
from syn import *
import seddel,faelles
# ---------- S1
@functools.lru_cache(1)
def sedler():
    """otte boejede tusindlapper, graanede lidt, som smaa billeder"""
    U=[];B=seddel.billede(1000)
    for i in range(8):
        S=skia.Surface(520,300);c=S.getCanvas();c.clear(0);r=np.random.default_rng(i);faelles.buet(c,B,260,150,440,bag=seddel.bagside(1000) if i%4==3 else None,rx=float(r.uniform(-14,14)),ry=float(r.uniform(-16,16)),rz=0.,boej=float(r.uniform(.03,.07)),fase=float(r.uniform(0,6)),boelger=1.)
        U.append(S.makeImageSnapshot())
    return U
@functools.lru_cache(1)
def punkter():
    """pladser i et hjerte, taet pakket, hver med sin egen dybde"""
    r=np.random.default_rng(4);t=np.linspace(0,2*math.pi,400);hx_=16*np.sin(t)**3;hy=-(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t));K=np.stack([540+hx_*29.5,1030+hy*28.],1).astype(f32);U=[]
    # foerst langs kanten, saa formen staar skarpt, og saa fyldet indenfor
    k=cv2.arcLength(K[:,None],True);d=np.r_[0,np.cumsum(np.hypot(*np.diff(K,axis=0).T))];n=int(k/50)
    for q in np.linspace(0,d[-1],n,endpoint=False):x,y=np.interp(q,d,K[:,0]),np.interp(q,d,K[:,1]);U.append((540+(x-540)*.90,1000+(y-1000)*.92))
    for j,y in enumerate(np.arange(640,1480,42)):
        for x in np.arange(60+(j%2)*44,1060,88):
            if cv2.pointPolygonTest(K[:,None],(float(x),float(y)),True)>62:U.append((x,y))
    U=[(x+r.normal(0,4),y+r.normal(0,3),r.uniform(-1,1)*820,r.normal(0,8),int(r.integers(8)),r.uniform(.92,1.08)) for x,y in U]
    return U
def sw(s,n,f=0.):return math.sin(2*math.pi*n*(s-S0)/SEK+f)
def mobil(s,th,ekstra=0.,vis=1.,vend=lambda i:0.,bagpaa=None,zoom=1.):
    """snoren med sedler set fra vinklen th (radianer). Kun fra th=0 er det et hjerte"""
    D=2600.;c_,s_=math.cos(th),math.sin(th);Q=[]
    for i,(x,y,z,rot,n,st) in enumerate(punkter()):
        f=(D+z)/D;wx,wy=(x-540)*f,(y-960)*f;X_=wx*c_+z*s_;Z_=-wx*s_+z*c_;g=D/(D+Z_+ekstra);v=th+math.radians(7)*sw(s,11,i*1.7)+vend(i)
        Q.append((Z_,540+X_*g,960+wy*g,st*f*g*.285,math.cos(v),rot+2.2*sw(s,16,i),n,i))
    Q.sort(reverse=True);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);SH=skia.Surface(W//4,H//4);d=SH.getCanvas();d.clear(0);d.scale(.25,.25)
    for Z_,x,y,b,cs,rot,n,i in Q:
        if abs(cs)<.03:cs=.03
        im=sedler()[n]
        if bagpaa is not None and cs<0:im=bagpaa[i]
        dyb=kl(.5-Z_/2600,0,1);lysn=(.34+.66*dyb)*(.55+.45*abs(cs));pa=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.62*lysn,.64*lysn,.68*lysn,.8),StrokeWidth=1.3+1.2*dyb,Style=skia.Paint.kStroke_Style)
        c.drawLine(x,-10,x,y-70*b*1.5,pa)
        for q,m in ((c,0),(d,1)):
            q.save();q.translate(x+(70 if m else 0),y+(90 if m else 0));q.rotate(rot);q.scale(b*cs,b)
            p=skia.Paint(AntiAlias=True)
            if m:p.setColorFilter(skia.ColorFilters.Blend(0xFF000000,skia.BlendMode.kSrcIn))
            else:p.setColorFilter(skia.ColorFilters.Matrix([lysn,0,0,0,0, 0,lysn,0,0,0, 0,0,lysn,0,0, 0,0,0,1,0]))
            q.drawImage(im,-260,-150,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),p);q.restore()
    a=S.toarray(colorType=skia.kRGBA_8888_ColorType);h=SH.toarray()[...,3].astype(f32)/255;h=cv2.resize(cv2.GaussianBlur(h,(0,0),11),(W,H))
    return lin(a[...,:3]).astype(f32),(a[...,3]/255).astype(f32),h
@functools.lru_cache(1)
def vaeg():
    q=stoej(W,H,340,8,5)*.5+.5*stoej(W,H,14,9,3);return (.10+.035*(q-.5)).astype(f32)
def s_penge(s):
    k=haard(s,15.2,16.60);th=mix(1.02,0,k)+.035*math.sin((s-16.6)*1.4)*d_(s,16.6,17)-1.0*ind(d_(s,17.55,18.12))+.10*(d_(s,S0,15.9)-1);C,a,h=mobil(s,th)
    varm=haard(s,16.35,16.75)*(1-d_(s,17.6,18.0));L=(vaeg()*1.1+.0)[...,None]*KOLD*(.35+1.9*spot(540,900,760)[...,None]);L=L*(1-.72*h[...,None]);L=L+(spot(540,980,430)*varm*.085)[...,None]*VARM
    C=kold(C,.38+.55*varm)*(1.35+.25*pu(s));return over(L,C,a)
tx(178,dict(ord=[('PENGE',15.94),('FØR',16.245)],st=150,til=18.0),dict(ord=[('KÆRLIGHED',16.56)],st=300,til=18.0,ind='slag',venter=0))
# ---------- S3
@functools.lru_cache(1)
def moenster():
    """blaamalet porcelaen: blomster, ranker og blondekant, malet med pensel paa hvid glasur"""
    w,h=2400,1400;S=skia.Surface(w,h);c=S.getCanvas();c.clear(0xFFF2F5F7);r=np.random.default_rng(6)
    def pen(b,a=.9,f=(.07,.16,.47)):return skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*f,a),StrokeWidth=b,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
    def fyld(a,f=(.16,.30,.66)):return skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*f,a))
    def blad(x,y,v,l,b):
        c.save();c.translate(x,y);c.rotate(v);q=skia.Path();q.moveTo(0,0);q.cubicTo(l*.3,-b,l*.8,-b*.8,l,0);q.cubicTo(l*.8,b*.8,l*.3,b,0,0);c.drawPath(q,fyld(.38));c.drawPath(q,pen(3.2));c.drawLine(0,0,l*.9,0,pen(2.2));[c.drawLine(l*k,0,l*(k+.14),s_*b*.52,pen(1.8)) for k in (.2,.36,.52,.68) for s_ in (-1,1)];c.restore()
    def blomst(x,y,R):
        for n,(a,ri,ro,br) in enumerate(((15,.55,1.,.24),(11,.3,.72,.2))):
            for i in range(a):
                c.save();c.translate(x,y);c.rotate(360/a*(i+.5*n));q=skia.Path();q.moveTo(R*ri,0);q.cubicTo(R*(ri+.1),-R*br*.55,R*ro,-R*br*.6,R*ro,0);q.cubicTo(R*ro,R*br*.6,R*(ri+.1),R*br*.55,R*ri,0);c.drawPath(q,fyld(.30+.25*n));c.drawPath(q,pen(3.));c.restore()
        c.drawCircle(x,y,R*.28,fyld(.85));[c.drawCircle(x+R*.17*math.cos(v),y+R*.17*math.sin(v),R*.035,fyld(1,(.95,.96,.98))) for v in np.arange(0,6.28,.785)]
    for k in range(5):
        x0=k*480+240
        for y0,R in ((330,112),(820,150)):
            xx=x0+(0 if y0<500 else 240);xx%=w
            for dx in (-w,0,w):blomst(xx+dx,y0,R)
            for v,l in ((20,150),(70,120),(160,150),(110,120),(-25,140),(-155,140),(-70,105),(-110,105)):
                for dx in (-w,0,w):blad(xx+dx+R*1.02*math.cos(math.radians(v)),y0+R*1.02*math.sin(math.radians(v)),v+18*math.sin(v),l,34)
        q=skia.Path();q.moveTo(x0-240,600);[q.cubicTo(x0-240+80*j+20,560 if j%2 else 640,x0-240+80*j+60,560 if j%2 else 640,x0-240+80*j+80,600) for j in range(6)];c.drawPath(q,pen(5))
    for y0,sg in ((40,1),(1130,-1),(1180,1)):
        for i in range(40):
            x=i*60+30;c.drawCircle(x,y0,34,pen(4));c.drawCircle(x,y0,20,fyld(.5));c.drawCircle(x,y0+sg*52,8,fyld(.9));c.drawLine(x-30,y0+sg*36,x+30,y0+sg*36,pen(2.5))
        c.drawRect(skia.Rect.MakeXYWH(0,y0-46,w,9),fyld(.95,(.07,.16,.47)))
    L=lin(S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]).astype(f32);q=stoej(w,h,60,3,3)[...,None];hv=f32((.86,.90,.93));L=hv+(L-hv)*(.72+.5*q);return cv2.GaussianBlur(L,(0,0),1.3)
def rude(u,v,dx=0.,st=3.4):
    """et vindue med seks ruder, der spejler sig i glasuren"""
    k=lambda x,a,b,e=.03:1/(1+np.exp(-(x-a)/e))/(1+np.exp((x-b)/e))
    o=0
    for i in range(2):
        for j in range(3):o=o+k(u,-.98+dx+i*.36,-.98+dx+i*.36+.32,.012)*k(v,-.28+j*.40,-.28+j*.40+.355,.012)
    return st*o+.35*k(u,1.0+dx*.3,1.25+dx*.3,.03)*k(v,-.5,.9,.1)
def s_vase(s,slut=False):
    sk_=1.22;y0=520-232*sk_+150;r=profil(y0,sk_)+62;cx=540;yy=np.arange(H);top_=y0+236*sk_;bund=y0+1236*sk_
    k=haard(s,21.30,21.52) if not slut else haard(s,69.10,69.35);lb=blod(d_(s,20.66,20.95)) if not slut else 1.
    # to hoveder mod lyset: coveret er moerkt, saa kun en anelse af ham kan ses
    L=np.zeros((H,W,3),f32)+(.012);felt=(np.abs(X-cx)<r[:,None]);ly=(1.15*spot(cx,1130,560,0,.75)+.03)*lb
    bag=ly[...,None]*KOLD*1.2;L=bag*(1-.90*k);M=f32([[sk_,0,cx-62-KANT[700:820].max()*sk_],[0,sk_,y0]]);C,a=hoved()
    for side in (0,1):
        q=warp(C,M);m=warp(a,M)
        if side:q,m=q[:,::-1],m[:,::-1]
        v=(1.-.55*k) if not slut else 1.;L=L*(1-m[...,None])+q*m[...,None]*(1.5*v*lb)
    if k>0:
        rr=r.copy();ok=(yy>top_)&(yy<bund);rr=np.where(ok,np.minimum(rr,505),0.);laebe=np.clip((yy-top_)/16,0,1);rr=np.where(ok,rr-14*(1-np.sqrt(np.clip(laebe*(2-laebe),0,1))),0)
        T=cv2.resize(moenster(),(2400,1400));dx=mix(.9,.0,blod(d_(s,22.0,22.62))) if not slut else .3
        rot=.10*(s-21.4)+(.5*haard(s,22.05,22.9));V,am=drejet(rr,cx,rot=rot,tekst=T,lamper=((-.62,-.45,.64,.95),(.85,.1,.25,.16)),rum=.07,vindue=lambda u,v:rude(u,v,dx,4.6*(.45+1.1*glid(s,21.95,22.3)))*3.2)
        L=over(L,V*1.05,am*k)
    return L
@functools.lru_cache(1)
def hoved():
    C,a=laes('p/kundo.png',True);C=graa(C)*f32((1.25,.92,.72))*.55+C*.45;a=a*np.clip((1290-np.arange(1400))/60,0,1)[:,None].astype(f32);return C,a
tx(176,dict(ord=[('SKRØBELIG',20.75),('SOM',21.31)],st=128,til=21.98),dict(ord=[('PORCELÆN',21.45)],st=300,til=21.98,ind='slag',venter=0))
tx(176,dict(ord=[('BLANK',22.07),('SOM',22.39),('ET',22.57)],st=128,til=23.07,fra=22.05),dict(ord=[('VINDUE',22.72)],st=330,til=23.07,ind='slag',venter=0,fra=22.05))
# ---------- S4: fliserne er lige
def s_lige(s):
    zi=mix(1.28,1.0,ud(d_(s,23.05,23.45)));x=(X-540)/zi+540;y=(Y-1230)/zi+1230;h=150.;b=206.;r=np.floor((y-30)/h);f=(y-30)/h-r;off=np.array([0,.27,.5,.27])[r.astype(int)%4];q=(x/b+off);c=np.floor(q);g=q-c
    m=7./h;sort=(c.astype(int)%2==0);dx=np.minimum(g,1-g)*b;dy=np.minimum(f,1-f)*h;fuge=np.clip((dy-3.6)/1.2,0,1);kant=np.clip(np.minimum(dx/5,(dy-4)/5),0,1)
    gl=.5+.5*stoej(W,H,420,5,3);li=(.34+1.25*spot(330,820,820));L=np.where(sort,.018,.62)*(1+.10*(g-.5)*(-1)+.10*(.5-f));L=L*li*(.82+.18*kant)+.06*gl*li*np.clip(1-np.abs((x*.5+y)-1500)/420,0,1)*kant
    L=L*fuge+(1-fuge)*.16*li;O=(L[...,None]*KOLD).astype(f32)*top(520,640,.985)
    # vaterpasset glider ind langs en fuge og stiller sig praecist
    k=ud(d_(s,23.16,23.42));V,a=vater(s);yv=30+h*8-3;dxv=mix(1250,0,k)+4*math.sin(40*(s-23.42))*math.exp(-14*max(0,s-23.42))*(s>23.42);M=f32([[1,0,dxv],[0,1,yv-190]]);V=warp(V,M);a=warp(a,M);O*=(1-.75*bloed(warp(a,f32([[1,0,14],[0,1,26]])),13))[...,None]
    return over(O,V*(1.1*li[...,None]),a)
def vater(s):
    bo=math.sin(7*(s-23.3))*math.exp(-3.2*max(0,s-23.3))*.9+mix(1,0,glid(s,23.3,23.7))
    def t(c):
        g=lambda f0,f1,y0,y1:skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[f0,f1]))
        c.drawRoundRect(skia.Rect.MakeXYWH(-40,20,1180,170),10,10,g(0xFFF6B53A,0xFFB86F12,20,190));c.drawRect(skia.Rect.MakeXYWH(-40,20,1180,12),skia.Paint(Color=0x88FFF3D0));c.drawRect(skia.Rect.MakeXYWH(-40,176,1180,14),skia.Paint(Color=0x66402000))
        c.drawRect(skia.Rect.MakeXYWH(-40,52,1180,3),skia.Paint(Color=0x55402000));c.drawRect(skia.Rect.MakeXYWH(-40,154,1180,3),skia.Paint(Color=0x55402000))
        c.drawRoundRect(skia.Rect.MakeXYWH(355,42,370,126),22,22,skia.Paint(AntiAlias=True,Color=0xFF141310));c.drawRoundRect(skia.Rect.MakeXYWH(375,62,330,86),43,43,g(0xFFE9FF6A,0xFF8DBB12,62,148))
        x=540+bo*95;c.drawOval(skia.Rect.MakeXYWH(x-62,70,124,58),skia.Paint(AntiAlias=True,Color=0xCCFBFFE0));c.drawOval(skia.Rect.MakeXYWH(x-44,76,70,16),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));[c.drawRect(skia.Rect.MakeXYWH(q,60,5,90),skia.Paint(Color=0xE0101008)) for q in (466,609)];c.drawRoundRect(skia.Rect.MakeXYWH(385,66,310,16),8,8,skia.Paint(AntiAlias=True,Color=0x66FFFFFF))
        for x_ in (110,970):c.drawCircle(x_,105,34,skia.Paint(AntiAlias=True,Color=0xFF2A1A05));c.drawCircle(x_,105,26,skia.Paint(AntiAlias=True,Color=0xFF0B0B0C))
    return sk(t,W,210)
tx(150,dict(ord=[("JEG'",23.17),('LIGE,',23.35)],st=250,til=24.19,ind='slag',fra=23.09),dict(ord=[("HVA'",23.60),('JEG',23.77),('ER',23.97)],st=150,til=24.19,fra=23.09))
# ---------- S5: hullet og oejet
@functools.lru_cache(1)
def oeje():
    I=laes('f/oeje.jpg');I=cv2.resize(I,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(I,(0,0),1.6);return np.clip(I+.9*(I-b),0,1.2)
OX,OY=580*2,301*2
def s_se(s):
    if s<25.13:
        g=54.;k=d_(s,24.18,25.13);x,y=X-540,Y-1130;fx,fy=(x+27)%g-27,(y+27)%g-27;pr=np.clip(13.5-np.hypot(fx,fy)+.5,0,1);li=.35+1.1*spot(540,1130,760)
        L=(.60*(1-pr)+.03)*li;R=120+150*k+2300*ind(d_(s,24.86,25.13))+10*pu(s);d=np.hypot(x,y*.86);hul=1/(1+np.exp(-(d-R)/(38+R*.17)));L=L*hul;return (L[...,None]*KOLD).astype(f32)*top(440,820,.97)
    z=mix(15.,1.55,ud(d_(s,25.13,25.52))**.8)*(1+.03*d_(s,25.5,26.6));kx=22*math.sin(3*(s-25.3))*0;I=skaer(oeje(),OX-60*glid(s,25.3,25.8)+0,OY-70*glid(s,25.15,25.6)*1.,z);d=np.hypot((X-540)/z+(OX-60*glid(s,25.3,25.8))-OX,(Y-960)/z+(OY-70*glid(s,25.15,25.6))-OY);iris=np.clip((186-d)/16,0,1)
    L=kold(I,iris)*(1.0+.9*iris[...,None]);L=L*.62*(.16+1.15*spot(560,1060,620)[...,None]);L=L*top(430,820,.95)
    # blinket lukker scenen
    b=ind(d_(s,26.44,26.60));y0=960+(70*z)
    if b>0:
        e=900*(1-b);q=np.clip(1-((X-540)/1100)**2,0,1);L=L*np.clip((e*q-np.abs(Y-y0)+30)/60,0,1)[...,None]
    return L.astype(f32)
tx(176,dict(ord=[("DET'",24.20),("JEG",24.37),("IKK'",24.45),('BANGE',24.61),('FOR',24.85),('AT',25.01)],st=128,til=26.45,fra=24.17),dict(ord=[('SE',25.15),('NU',25.47)],st=390,til=26.45,ind='slag',venter=0))

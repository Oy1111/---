"""De flade ting i "23 kilo": papir, plast og fotos, tegnet med skia og gjort til ting med lys, boejning og skygge."""
from verden import *
import maerker as MA
def bil(f):
    """et foto fra foto/. v1, v2 og v3 er billeder fra musikvideoen og ligger ikke i repoet: hent dem med stile/link.py. Mangler et, bliver det en graa flade"""
    I=cv2.imread(os.path.join(FO,f+'.jpg')); return np.full((720,1280,3),70,np.uint8) if I is None else I[...,::-1]
def ski(a): a=np.ascontiguousarray(a); return skia.Image.fromarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]) if a.shape[2]==3 else a,colorType=skia.kRGBA_8888_ColorType)
def ind(c,im,x,y,w,h,rx=.5,ry=.5,zoom=1.):
    """fotoet fylder firkanten, beskaaret om (rx,ry)"""
    b,g=im.width(),im.height(); k=max(w/b,h/g)*zoom; sw,sh=w/k,h/k; sx=kl(b*rx-sw/2,0,b-sw); sy=kl(g*ry-sh/2,0,g-sh); c.drawImageRect(im,skia.Rect.MakeXYWH(sx,sy,sw,sh),skia.Rect.MakeXYWH(x,y,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
def boej(w,h,seed=1,st=.35,krum=.5,fold=None):
    r=np.random.default_rng(seed); g=cv2.GaussianBlur(r.standard_normal((h,w)).astype(f32),(0,0),w/7); g/=abs(g).max()+1e-6; X,Y=np.meshgrid(np.linspace(-1,1,w),np.linspace(-1,1,h)); Z=st*g+krum*(X*.7+Y*.5)**2*.6
    if fold is not None: Z=Z+.10*np.exp(-np.abs((Y if fold[0]=='y' else X)-fold[1])/.05)
    return (Z-Z.min()).astype(f32)
def slid(a,seed=2,st=.07):
    r=np.random.default_rng(seed); h,w=a.shape[:2]; g=cv2.GaussianBlur(r.standard_normal((h,w)).astype(f32),(0,0),1.1); g2=cv2.GaussianBlur(r.standard_normal((h,w)).astype(f32),(0,0),w/16); a=a.copy(); a[...,:3]*=(1-st*np.abs(g/g.std())*.35-st*.6*np.abs(g2/g2.std()))[...,None]; a[...,:3]=np.clip(a[...,:3],0,1); return a
RR=lambda x,y,w,h,r=0:skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r)
def kort(w,h,f,sk=1.,r=10,ppc=40,seed=1,st=.3,krum=.4,tyk=.06,glans=0.,**k):
    a=lav(w,h,lambda c:(c.save(),c.clipRRect(RR(1,1,w-2,h-2,r),True),f(c),c.restore()),sk); return papir(slid(a,seed),ppc*sk,boej(int(w*sk),int(h*sk),seed,st,krum),tyk)
G=lambda s:tuple(int(s[i:i+2],16)/255 for i in (1,3,5))
def ic(c,navn,x,y,b,farve=None): MA.logo(c,navn,x,y,b,farve=farve,skygge=None)
@functools.lru_cache(None)
def pas():
    def f(c):
        c.drawPaint(pn(G('#16243f'))); g=G('#d9b45a'); skriv(c,'UNITED KINGDOM OF',210,92,'courier-prime-700',30,pn(g)); skriv(c,'GREAT BRITAIN AND',210,126,'courier-prime-700',30,pn(g)); skriv(c,'NORTHERN IRELAND',210,160,'courier-prime-700',30,pn(g))
        c.save(); c.translate(210,320); [ (c.save(),c.rotate(i*30),c.drawOval(skia.Rect.MakeXYWH(-9,-104,18,60),pn(g,1,4)),c.restore()) for i in range(12)]; c.drawCircle(0,0,42,pn(g,1,6)); c.drawCircle(0,0,112,pn(g,1,5))
        p=skia.Path(); [ (p.moveTo if i==0 else p.lineTo)(x,y) for i,(x,y) in enumerate(((-26,16),(-30,-14),(-14,0),(0,-24),(14,0),(30,-14),(26,16)))]; p.close(); c.drawPath(p,pn(g)); c.restore(); skriv(c,'PASSPORT',210,520,'anton',62,pn(g),0,5); c.drawRoundRect(skia.Rect.MakeXYWH(180,546,60,34),6,6,pn(g,1,5)); c.drawCircle(210,563,9,pn(g,1,5)); c.drawLine(180,563,240,563,pn(g,1,3))
    return kort(420,600,f,1.4,22,46,3,.10,.18,.22)
@functools.lru_cache(None)
def boarding():
    def f(c):
        c.drawPaint(pn((.965,.955,.93))); c.drawRect(skia.Rect.MakeWH(900,92),pn(G('#ffc31f'))); skriv(c,'BOARDING PASS',34,66,'anton',52,pn((.07,.07,.08)),-1,1.5); skriv(c,'ONE WAY',866,66,'anton',52,pn((.07,.07,.08)),1,1.5); k=pn((.08,.08,.10)); s=pn((.42,.42,.44))
        skriv(c,'LHR',40,226,'anton',130,k,-1); skriv(c,'AGP',596,226,'anton',130,k,1); c.drawLine(268,178,340,178,pn((.08,.08,.10),1,6)); p=skia.Path(); [(p.moveTo if i==0 else p.lineTo)(x,y) for i,(x,y) in enumerate(((336,154),(372,178),(336,202)))]; p.close(); c.drawPath(p,k)
        for x,a,b in ((40,'PASSENGER','D-BLOCK EUROPE'),(330,'GATE','23'),(440,'SEAT','1A')): skriv(c,a,x,288,'inter-600',20,s,-1); skriv(c,b,x,328,'inter-900',32,k,-1)
        for i in range(9): c.drawCircle(626,110+i*32,6,pn((.6,.59,.57)))
        r=np.random.default_rng(3); x=664.
        while x<858: b=float(r.choice([3,5,8])); c.drawRect(skia.Rect.MakeXYWH(x,124,b,170),k); x+=b+float(r.choice([3,5,7]))
        skriv(c,'1 JAN  07:05',664,334,'inter-900',28,k,-1)
    return kort(900,364,f,1.2,16,46,5,.14,.5,.05)
@functools.lru_cache(None)
def kalender():
    def f(c):
        c.drawPaint(pn((.96,.95,.92))); c.drawRect(skia.Rect.MakeWH(560,150),pn(G('#c8201a'))); skriv(c,'JANUARY',280,112,'anton',96,pn((.97,.95,.9)),0,4); skriv(c,'1',280,520,'anton',420,pn((.07,.07,.08))); [c.drawCircle(x,22,11,pn((.10,.10,.11))) for x in (34,526)]
        c.drawLine(40,556,520,556,pn((.7,.69,.66),1,3)); skriv(c,'NEW YEAR\'S DAY',280,606,'inter-900',34,pn((.35,.35,.36)))
    return kort(560,640,f,1.2,8,46,7,.22,.7,.20)
@functools.lru_cache(None)
def postkort(navn='8512A55AD8',tit='MARBELLA',rx=.5,ry=.5,w=900,h=620,und='COSTA DEL SOL'):
    im=ski((255*(bil(navn)/255.)**(1.7 if tit else 1.)).astype(np.uint8))
    def f(c):
        c.drawPaint(pn((.97,.96,.93))); ind(c,im,26,26,w-52,h-52,rx,ry)
        if tit: skriv(c,tit,w/2,206,'anton',150,pn(G('#0f3a4a')),0,4)
    return kort(w,h,f,1.2,14,46,9,.12,.45,.06)
@functools.lru_cache(None)
def lskilt():
    def f(c): c.drawPaint(pn((.96,.96,.95))); p=skia.Path(); [(p.moveTo if i==0 else p.lineTo)(x,y) for i,(x,y) in enumerate(((150,90),(262,90),(262,398),(460,398),(460,510),(150,510)))]; p.close(); c.drawPath(p,pn(G('#d4141c'))); c.drawCircle(46,46,11,pn((.25,.25,.26))); c.drawCircle(554,46,11,pn((.25,.25,.26)))
    return kort(600,600,f,1.1,34,46,4,.05,.22,.12)
def _snor(c,x,y): p=skia.Path(); p.moveTo(x,y); p.cubicTo(x-10,y-60,x+30,y-90,x+10,y-150); c.drawPath(p,pn((.80,.74,.60),1,5))
@functools.lru_cache(None)
def prisskilt(s='£100,000',b=560):
    w,h=b+150,420
    def f(c):
        p=skia.Path(); [(p.moveTo if i==0 else p.lineTo)(x,y) for i,(x,y) in enumerate(((10,240),(110,150),(w-10,150),(w-10,h-90),(110,h-90)))]; p.close(); c.drawPath(p,pn((.93,.86,.70))); c.drawCircle(92,240,17,pn((.20,.18,.15))); c.drawCircle(92,240,22,pn((.62,.50,.28),1,7)); skriv(c,s,(w+110)/2,302,'anton',130,pn((.08,.07,.06)),0,1); q=skia.Path(); q.moveTo(92,240); q.cubicTo(40,200,30,80,120,20); c.drawPath(q,pn((.80,.74,.60),1,6))
    a=lav(w,h,f,1.3); return papir(slid(a,6),46*1.3,boej(int(w*1.3),int(h*1.3),6,.12,.35),.07)
POL=dict(a=('v1',.47,.44,1.0),b=('v2',.44,.47,1.12),c=('v3',.55,.36,1.12))
@functools.lru_cache(None)
def polaroid(k):
    n,rx,ry,z=POL[k]; im=ski(bil(n))
    def f(c): c.drawPaint(pn((.955,.95,.93))); c.save(); c.clipRect(skia.Rect.MakeXYWH(28,30,444,452),True); ind(c,im,28,30,444,452,rx,ry,z); c.restore(); c.drawRect(skia.Rect.MakeXYWH(28,30,444,452),pn((0,0,0),.35,2))
    return kort(500,600,f,1.3,8,46,dict(a=1,b=2,c=3)[k],.10,.35,.06)
@functools.lru_cache(None)
def polbag():
    def f(c):
        c.drawPaint(pn((.035,.035,.038))); g=pn((.92,.91,.88),1,15); c.drawRoundRect(skia.Rect.MakeXYWH(120,190,260,180),26,26,g); c.drawCircle(250,282,54,g); c.drawRoundRect(skia.Rect.MakeXYWH(205,160,90,34),10,10,pn((.92,.91,.88))); c.drawCircle(250,275,188,pn(G('#d4141c'),1,26)); c.drawLine(117,142,383,408,pn(G('#d4141c'),1,26)); skriv(c,'NO PHOTOS',250,560,'anton',76,pn((.94,.92,.88)),0,3)
    return kort(500,600,f,1.3,8,46,5,.10,.35,.06)
@functools.lru_cache(None)
def doerskilt():
    w,h=420,980
    def f(c):
        p=skia.Path(); p.addRoundRect(skia.Rect.MakeWH(w,h),40,40); q=skia.Path(); q.addCircle(210,170,112); r=skia.Path(); [(r.moveTo if i==0 else r.lineTo)(x,y) for i,(x,y) in enumerate(((150,80),(-20,-10),(40,-40),(215,70)))]; r.close(); p=skia.Op(p,q,skia.PathOp.kDifference_PathOp); p=skia.Op(p,r,skia.PathOp.kDifference_PathOp); c.drawPath(p,pn(G('#b3161b'))); k=(.97,.94,.87)
        skriv(c,'PRIVACY',210,520,'anton',118,pn(k),0,1); skriv(c,'PLEASE',210,660,'anton',134,pn(k),0,1); c.drawLine(60,710,360,710,pn(k,1,5)); skriv(c,'DO NOT DISTURB',210,764,'inter-900',36,pn(k)); c.drawRoundRect(skia.Rect.MakeXYWH(168,812,84,70),12,12,pn(k)); q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(180,776,60,70),180,180); c.drawPath(q,pn(k,1,13))
    a=lav(w,h,f,1.1); return papir(slid(a,8),46*1.1,boej(int(w*1.1),int(h*1.1),8,.08,.3),.09)
@functools.lru_cache(None)
def hael(side):
    """en stilet klippet ud af fotoet. side 0 = venstre, 1 = hoejre"""
    a=bil('OYB0IZTBTV'); x0,x1=((55,325),(355,650))[side]; q=a[205:490,x0:x1].astype(f32)/255; q=cv2.resize(q,None,fx=2.6,fy=2.6,interpolation=cv2.INTER_CUBIC); l=q.mean(2); m=1-sm(.50,.70,l); n,lab,st,_=cv2.connectedComponentsWithStats((m>.4).astype(np.uint8)); b=1+int(np.argmax(st[1:,4])); m=m*(cv2.dilate((lab==b).astype(np.uint8),np.ones((5,5)))>0); ys,xs=np.where(m>.5); q=np.dstack([np.clip(q,0,1),m])[max(0,ys.min()-4):ys.max()+5,max(0,xs.min()-4):xs.max()+5]; d=cv2.distanceTransform((q[...,3]>.5).astype(np.uint8),cv2.DIST_L2,5); return papir(np.clip(q,0,1),60,cv2.GaussianBlur(np.minimum(d/60,.9),(0,0),4),.3)
@functools.lru_cache(None)
def stempel_():
    def f(c): k=G('#c4161a'); c.drawRoundRect(skia.Rect.MakeXYWH(14,14,772,252),22,22,pn(k,1,16)); c.drawRoundRect(skia.Rect.MakeXYWH(38,38,724,204),12,12,pn(k,1,5)); skriv(c,'IMPORTED',400,214,'anton',180,pn(k),0,4)
    a=lav(800,280,f,1.2); r=np.random.default_rng(3); g=cv2.GaussianBlur(r.random(a.shape[:2]).astype(f32),(0,0),1.6); g=(g-g.min())/(g.max()-g.min()); a[...,3]*=np.clip((g-.28)*7,0,1); return a
@functools.lru_cache(None)
def bog():
    def f(c):
        c.drawPaint(pn(G('#10253a'))); c.drawRect(skia.Rect.MakeWH(38,820),pn(G('#0a1826'))); g=G('#f2c24a'); skriv(c,'HOW TO',330,170,'anton',120,pn((.96,.94,.88)),0,3); skriv(c,'GET',330,330,'anton',150,pn((.96,.94,.88)),0,3); skriv(c,'MONEY',330,520,'anton',190,pn(g),0,2); c.drawLine(80,570,580,570,pn(g,1,6)); skriv(c,'LESSON ONE',330,640,'inter-900',44,pn((.96,.94,.88)),0,3); skriv(c,'DBE  ·  CENCH',330,756,'anton',50,pn(g),0,3)
    w,h=620,820; a=lav(w,h,lambda c:(c.save(),c.clipRRect(RR(1,1,w-2,h-2,10),True),f(c),c.restore()),1.2); Z=np.full((int(h*1.2),int(w*1.2)),.0,f32); X=np.linspace(0,w,Z.shape[1]); Z-=.22*np.exp(-((X-46)/7)**2)[None]; return papir(slid(a,4,.05),46*1.2,cv2.GaussianBlur(Z-Z.min(),(0,0),2),1.6)
@functools.lru_cache(None)
def maerke(s,far='#ffc31f',ink='#111214'):
    """bagagemaerke i en rem"""
    def f(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(6,120,308,460),40,40,pn(G(far))); c.drawRoundRect(skia.Rect.MakeXYWH(20,134,280,432),30,30,pn(G(ink),1,5)); p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(108,160,104,30),15,15); c.drawPath(p,pn((.12,.12,.13)))
        q=skia.Path(); q.moveTo(134,176); q.cubicTo(120,90,120,60,160,14); q.cubicTo(200,60,200,90,186,176); c.drawPath(q,pn((.20,.11,.06),1,22)); c.drawPath(q,pn((.33,.19,.10),1,14)); i=pn(G(ink)); x,y=160,330
        if s=='LIKE': p=skia.Path(); p.moveTo(x,y+78); p.cubicTo(x-130,y-6,x-84,y-104,x,y-44); p.cubicTo(x+84,y-104,x+130,y-6,x,y+78); c.drawPath(p,pn(G('#d4141c')))
        elif s=='FOLLOW': c.drawCircle(x-14,y-40,38,i); p=skia.Path(); p.addArc(skia.Rect.MakeXYWH(x-88,y+8,148,140),180,180); p.close(); c.drawPath(p,i); [c.drawLine(x+72-24*(1-j),y-2-24*j,x+72+24*(1-j),y-2+24*j,pn(G('#d4141c'),1,15)) for j in (0,1)]
        else: p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(x-86,y-74,172,122),34,34); p.moveTo(x-44,y+30); p.lineTo(x-52,y+84); p.lineTo(x+8,y+40); c.drawPath(p,i); [c.drawCircle(x+j*42,y-13,12,pn(G(far))) for j in (-1,0,1)]
        w=bred(s,'anton',100); st=min(96,250/w*100); skriv(c,s,160,528,'anton',st,i,0)
    a=lav(320,590,f,1.3); d=cv2.distanceTransform((a[...,3]>.5).astype(np.uint8),cv2.DIST_L2,5); return papir(slid(a,3,.04),60,cv2.GaussianBlur(np.minimum(d/40,.22),(0,0),3),.12)
@functools.lru_cache(None)
def rolex():
    a=cv2.imread(os.path.join(SKI,'maerker','foto','rolex.webp'),cv2.IMREAD_UNCHANGED); a=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA).astype(f32)/255; d=cv2.distanceTransform((a[...,3]>.5).astype(np.uint8),cv2.DIST_L2,5); T=papir(a,120,None,.9); T.K=np.stack([np.ones(a.shape[:2],f32)*q for q in (1.,.72,.72,.72,.72,1.)])*1.05; T.mip=[(T.K,T.A,T.alb)]; return Ting(T.K,T.A,T.Z,120,1.,alb=T.alb)
@functools.lru_cache(None)
def seddel_(i=0):
    import seddel; q=seddel.billede(); q=q if isinstance(q,np.ndarray) else q.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType); q=np.asarray(q,f32); q=q/255 if q.max()>1.5 else q; q=cv2.resize(q,(760,int(760*q.shape[0]/q.shape[1])),interpolation=cv2.INTER_AREA); h,w=q.shape[:2]; X,Y=np.meshgrid(np.linspace(-1,1,w),np.linspace(-1,1,h)); u=X*(.9 if i<2 else -.8)+Y*.35; return papir(q,46,(1.5*np.cos(u*pi*.95+i)+1.6).astype(f32),.02)
@functools.lru_cache(None)
def tromle_xray():
    """tromlemagasin i roentgen: (hus, spiral med patroner i raekkefoelge)"""
    n=int(620*SK); X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); R=np.hypot(X,Y); e=2/n*2; bl=lambda r,b:np.clip(1-np.abs(R-r)/b,0,1)**.5
    hus=.30*(R<.95)+1.3*bl(.93,.035)+.8*bl(.30,.03)+.7*(R<.12)+.5*bl(.62,.012); P=[]; v=0.; r=.80
    while len(P)<46: P.append((v,r)); v+=.150/r; r=.80-.27*v/(2*pi)
    I=np.zeros((n,n),np.int16); D=np.zeros((n,n),f32)
    for i,(v,r) in enumerate(P): u=(X-r*math.cos(v)); w=(Y-r*math.sin(v)); a=u*math.cos(v)+w*math.sin(v); b=-u*math.sin(v)+w*math.cos(v); d=np.sqrt(np.clip(1-(b/.056)**2,0,1))*(np.abs(a+.02)<.085)+np.sqrt(np.clip(1-(b/.040)**2,0,1))*np.sqrt(np.clip(1-((a-.065)/.075)**2,0,1))*(a>.065); q=d>D; D=np.where(q,d,D); I=np.where(q,i+1,I)
    return hus.astype(f32),I,D
__all__=[n for n in dir() if not n.startswith('__')]
if __name__=='__main__':
    import time; Ls=[('pas',pas),('boarding',boarding),('kalender',kalender),('postkort',postkort),('lskilt',lskilt),('prisskilt',prisskilt),('pol a',lambda:polaroid('a')),('pol b',lambda:polaroid('b')),('pol c',lambda:polaroid('c')),('polbag',polbag),('doerskilt',doerskilt),('hael0',lambda:hael(0)),('hael1',lambda:hael(1)),('bog',bog),('LIKE',lambda:maerke('LIKE')),('FOLLOW',lambda:maerke('FOLLOW')),('COMMENT',lambda:maerke('COMMENT')),('rolex',rolex),('seddel',seddel_),('seddel1',lambda:seddel_(1))]; A=[]
    for n,f in Ls:
        T=f(); I=np.full((300,300,3),.06,f32); P=T.alb*(T.K[0]*.8+T.K[3]*.5)[...,None] if T.alb is not None else T.K[0]; k=290/max(T.h,T.w); q=cv2.resize(P.astype(f32),None,fx=k,fy=k,interpolation=cv2.INTER_AREA); a=cv2.resize(T.A,(q.shape[1],q.shape[0]),interpolation=cv2.INTER_AREA)[...,None]; I[:q.shape[0],:q.shape[1]]=I[:q.shape[0],:q.shape[1]]*(1-a)+q; I=(np.clip(I,0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1].copy(); cv2.putText(I,n,(150,292),0,.5,(80,255,255),1); A.append(I)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(A[i:i+7]+[np.zeros_like(A[0])]*(7-len(A[i:i+7]))) for i in range(0,len(A),7)]))

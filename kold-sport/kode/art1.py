"""kortenes tryk, del 1: samlekort, pakke, kvartet, taletid, klippekort, synstavle, holdkort, rating, ligatabel"""
from kort import *
from kort import _til,_saet,_varp,_strimler,_o1,_o4,_plus,_skyg,_korn
C=functools.lru_cache(None)
def raster(c,x,y,w,h,f,a=.10,d=9):
    """fint linjemoenster"""
    p=P_(f,a,1.2)
    for i in range(int(-h/d),int(w/d)+1): c.drawLine(x+i*d,y,x+i*d+h,y+h,p)
def guil(c,x,y,w,h,f,a=.25,n=26,seed=1,st=1.6):
    """guilloche: boelgelinjer som paa billetter og sedler"""
    r=np.random.default_rng(seed);k=r.uniform(2,5,3);fa=r.random(3)*6;X=np.linspace(0,w,90)
    for i in range(n):
        q=skia.Path();v=i/n
        for j,u in enumerate(X): yy=y+h*(v+.06*math.sin(u/w*k[0]*6.28+fa[0]+v*5)+.035*math.sin(u/w*k[1]*6.28+fa[1]-v*7));(q.moveTo if j==0 else q.lineTo)(x+u,yy)
        c.drawPath(q,P_(f,a,st))
def streg(c,x,y,w,h,f=SO,seed=1):
    r=np.random.default_rng(seed);X=x
    while X<x+w-3: b=r.choice([3,3,5,8,11]);rekt(c,X,y,min(b,x+w-X),h,f);X+=b+r.choice([3,4,7])
def boc(c,x,y,r,f=HV,a=1.):
    cirk(c,x,y,r,f,a,r*.10);cirk(c,x,y,r*.80,f,a,r*.05);tk(c,'BOC',x,y+r*.24,'archivo',r*.62,f,a)
def stjerne(c,x,y,r,f,a=1.,n=5,i=.42,rot=0.):
    form(c,[(x+math.sin(rot+k*math.pi/n)*(r if k%2==0 else r*i),y-math.cos(rot+k*math.pi/n)*(r if k%2==0 else r*i)) for k in range(2*n)],f,a)
def fnug(c,x,y,r,f=HV,a=1.,st=None):
    st=st or r*.13
    for k in range(6):
        q=k*math.pi/3;u,v=math.cos(q),math.sin(q);lin_(c,x,y,x+u*r,y+v*r,f,st,a,True)
        for m,l in((.52,.30),(.78,.20)):
            for s in(-1,1): w_=q+s*.95;lin_(c,x+u*r*m,y+v*r*m,x+u*r*m+math.cos(w_)*r*l,y+v*r*m+math.sin(w_)*r*l,f,st*.8,a,True)
def helt_f(foto='1010',navn='BENNY JAMZ',under='KOLD SPORT',nr='1/1',fw=940,fy=705,**k):
    def f(c):
        fyld(c,0,0,KW,KH,grad(0,0,KW,KH,[(.90,.93,.96),(.55,.60,.68),(.93,.95,.98),(.46,.52,.60)],[0,.35,.6,1]));rekt(c,34,34,KW-68,KH-68,(.02,.03,.05),1,26);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(46,46,KW-92,KH-92),18,18),skia.ClipOp.kIntersect,True)
        fyld(c,46,46,KW-92,KH-92,rgrad(500,560,900,[(.10,.24,.52),(.03,.08,.20),(.01,.02,.05)],[0,.55,1]));sbil(c,bil(foto,**k),500,fy,w=fw);fyld(c,46,900,KW-92,460,grad(0,900,0,1360,[(0,0,0,0),(0,.01,.03,.92)],[0,.45]));c.restore()
        form(c,[(34,1130),(966,1080),(966,1246),(34,1296)],BL);form(c,[(34,1130),(966,1080)],IS,.9,6,False);form(c,[(34,1296),(966,1246)],IS,.9,6,False);c.save();c.rotate(-3.07,500,1190);tk(c,navn,500,1246,'sofia',196,HV,maxw=860);c.restore()
        tk(c,under,500,1346,'barlow',46,HV,.95,sp=.30);form(c,[(790,34),(966,34),(966,200),(900,200)],BL);tk(c,nr,905,128,'archivo',62,HV,maxw=120);boc(c,116,126,50,HV)
    return f
@C
def helt(foto='1010',navn='BENNY JAMZ',under='KOLD SPORT',nr='1/1',fw=940,fy=705,**k):
    def h_(c):
        rekt(c,46,46,KW-92,KH-92,SO,1.,18);p=skia.Paint(AntiAlias=True,Alphaf=.93);p.setBlendMode(skia.BlendMode.kDstOut);im=bil(foto,**k);s=fw/im.width();c.drawImageRect(im,skia.Rect.MakeXYWH(500-fw/2,fy-im.height()*s/2,fw,im.height()*s),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),p);p=P_(SO,.72);p.setBlendMode(skia.BlendMode.kDstOut);c.drawRect(skia.Rect.MakeXYWH(46,1085,KW-92,300),p)
        rekt(c,0,0,KW,KH,SO,.35,44,34)
    return kort(helt_f(foto,navn,under,nr,fw,fy,**k),seed=2,slid=.15,holo=h_)
@C
def bagside(s=1.):
    def f(c):
        rekt(c,0,0,KW,KH,(.07,.09,.13));rekt(c,40,40,KW-80,KH-80,(.02,.03,.05),1,24)
        for i in range(9): c.save();c.translate(500,700);c.rotate(i*20);rekt(c,-330,-330,660,660,IS,.16,30,3);c.restore()
        rekt(c,40,40,KW-80,KH-80,IS,.8,24,5);cirk(c,500,700,250,(.02,.03,.05));boc(c,500,700,236,HV,.95);tk(c,'KOLD SPORT',500,190,'sofia',120,HV,.95);c.save();c.rotate(180,500,700);tk(c,'KOLD SPORT',500,190,'sofia',120,HV,.95);c.restore()
    return kort(f,seed=5,slid=.5)
def silhuet(c,x,y,s,f=(.30,.32,.35),a=1.,hat=0):
    """en almindelig spiller uden ansigt"""
    form(c,[(x-.62*s,y+1.05*s),(x-.60*s,y+.62*s,x-.50*s,y+.42*s,x-.18*s,y+.34*s),(x-.17*s,y+.10*s),(x+.17*s,y+.10*s),(x+.18*s,y+.34*s),(x+.50*s,y+.42*s,x+.60*s,y+.62*s,x+.62*s,y+1.05*s)],f,a);c.save();c.scale(1,1.22);cirk(c,x,(y-.12*s)/1.22,.30*s,f,a);c.restore()
    if hat==1: form(c,[(x-.33*s,y-.18*s),(x-.31*s,y-.62*s,x+.31*s,y-.62*s,x+.33*s,y-.18*s)],[q*.7 for q in f],a);rekt(c,x-.36*s,y-.24*s,.72*s,.07*s,[q*.55 for q in f],a)
    if hat==2: form(c,[(x-.31*s,y-.22*s),(x-.29*s,y-.60*s,x+.27*s,y-.62*s,x+.31*s,y-.24*s),(x+.60*s,y-.18*s),(x+.58*s,y-.13*s)],[q*.7 for q in f],a)
    if hat==3: form(c,[(x-.46*s,y+.52*s),(x-.52*s,y-.62*s,x+.52*s,y-.62*s,x+.46*s,y+.52*s),(x+.26*s,y+.26*s),(x+.34*s,y-.40*s,x-.34*s,y-.40*s,x-.26*s,y+.26*s)],[q*.75 for q in f],a)
@C
def alm(i=0,kopi=False):
    """de andre: ens, graa og uden ansigt. kopi: solbriller og guldkaede tegnet paa med tusch"""
    nr=[7,14,22,3,31,9,18,27,5,11,40,16][i%12]
    def f(c):
        rekt(c,0,0,KW,KH,(.62,.635,.655));rekt(c,44,44,KW-88,KH-88,(.40,.415,.44),1,18);raster(c,44,44,KW-88,1010,(.30,.31,.33),.5,22);silhuet(c,500,560,520,(.255,.265,.285),1,i%4);rekt(c,44,1075,KW-88,281,(.50,.515,.54));tk(c,f'SPILLER {nr:02d}',500,1200,'sofia',150,(.22,.23,.25));tk(c,'ALMINDELIG',500,1290,'barlow',54,(.28,.29,.31),sp=.3);tk(c,str(nr),884,170,'archivo',90,(.26,.27,.29))
        if kopi:
            m=(.03,.035,.045);p=[(250,430),(486,430),(470,560),(280,560)];q=[(520,430),(752,430),(722,560),(540,560)];form(c,p,m,.96);form(c,q,m,.96);form(c,[(240,428),(760,424)],m,1,20,False,True);lin_(c,300,455,350,535,(.6,.62,.65),9,.8,True);lin_(c,570,455,620,535,(.6,.62,.65),9,.8,True);form(c,[(300,800),(400,1010),(500,1040),(600,1010),(705,800)],m,1,22,False,True);cirk(c,500,1050,56,m,1,18);tk(c,'BOC',500,1070,'marker',52,m);c.save();c.rotate(-7,500,1200);tk(c,'Benny Jams',500,1235,'marker',150,(.02,.02,.03),maxw=880);c.restore();tk(c,'1/1',850,300,'marker',110,m)
    return kort(f,seed=10+i,slid=1.1)
# ---------- folieposen ----------
PW,PH=960,1400
@C
def pakke():
    z=[];n=40
    for i in range(n+1): z.append((PW*i/n,0 if i%2 else 16))
    for i in range(n+1): z.append((PW*(1-i/n),PH if i%2 else PH-16))
    def f(c):
        fyld(c,0,0,PW,PH,grad(0,0,0,PH,[(.02,.05,.13),(.03,.12,.34),(.01,.03,.08)],[0,.45,1]))
        for i in range(24): a=i*15;c.save();c.translate(480,760);c.rotate(a);form(c,[(0,0),(-46,-1200),(46,-1200)],(.10,.36,.95),.20);c.restore()
        sbil(c,bil('1010',.82,.0,.86,rim=.25),480,830,w=1010);fyld(c,0,940,PW,460,grad(0,940,0,1400,[(0,0,0,0),(0,.015,.05,.96)],[0,.55]))
        c.save();c.rotate(-4,480,300);form(c,[(-20,150),(980,150),(980,392),(-20,392)],HV);tk(c,'KOLD SPORT',480,358,'sofia',252,(.0,.12,.42),maxw=850);c.restore()
        tk(c,'BENNY JAMZ',480,1212,'sofia',150,HV);tk(c,'24 KORT',150,1300,'archivo',44,HV,maxw=200);tk(c,'ISHOCKEYKORT',480,1300,'barlow',52,IS,sp=.22);tk(c,'ÅBNES KOLD',812,1300,'archivo',44,HV,maxw=230)
        for y in(0,PH-92):
            fyld(c,0,y,PW,92,grad(0,y,0,y+92,[(.55,.62,.72),(.16,.20,.27),(.62,.70,.80)]))
            for i in range(0,PW,12): lin_(c,i,y,i,y+92,(0,0,0),3,.35);lin_(c,i+4,y,i+4,y+92,(1,1,1),2,.25)
    t=kort(f,PW,PH,0,slid=0,seed=6,klip=sti(z),papir=.1);a=t.m[0];h,w=a.shape[:2]
    Y,X=np.mgrid[0:h,0:w].astype(np.float32);r=np.random.default_rng(12);n=.9*_til(cv2.GaussianBlur(np.tile(stoej(1024,520,81,2),(2,2)),(0,0),14)[:1024,:1024],h,w)
    for i in range(46):                                                                           # knaek i folien: lange, skarpe folder
        x0,y0=r.random()*w,r.random()*h;v=r.normal(1.25,.55) if i%3 else r.random()*3.14;L=r.uniform(120,620);nx,ny=-math.sin(v),math.cos(v);tx_,ty_=math.cos(v),math.sin(v);d=(X-x0)*nx+(Y-y0)*ny+14*np.sin(((X-x0)*tx_+(Y-y0)*ty_)/L*3+i);s_=((X-x0)*tx_+(Y-y0)*ty_)/L;b=r.uniform(14,60);n+=r.uniform(.03,.10)*r.choice([-1,1])*np.exp(-np.abs(d)/b)*np.exp(-(s_*1.6)**4)
    n+=.012*np.sin(X/11.)*np.exp(-np.minimum(np.abs(Y-100),np.abs(Y-(h-108)))/90)*2.2;n=cv2.GaussianBlur(n,(0,0),1.6);gx=cv2.Sobel(n,cv2.CV_32F,1,0,ksize=3)*12;gy=cv2.Sobel(n,cv2.CV_32F,0,1,ksize=3)*12;l=gx*.8+gy;sp=np.clip(l-.34,0,1.)**1.5*2.0;a[...,:3]=a[...,:3]*np.clip(1+l*.85,.42,1.7)[...,None]+(sp*a[...,3])[...,None]*np.float32([.70,.86,1.05]);u=Tx(a);u.kh,u.kw,u.mg=t.kh,t.kw,t.mg;return u
@C
def pakke_revet(): return riv(pakke(),(-.05,.115),(1.05,.075),5,10,9)
# ---------- kvartet ----------
def kvartet_f(kode,titel,rk,billede):
    def f(c):
        rekt(c,0,0,KW,KH,HV);rekt(c,36,36,KW-72,KH-72,SO,1,20,5);rekt(c,36,36,170,150,SO,1,20);tk(c,kode,121,146,'archivo',96,HV);tk(c,titel,590,150,'sofia',150,SO,maxw=700);c.save();c.clipRect(skia.Rect.MakeXYWH(60,206,KW-120,640),skia.ClipOp.kIntersect,True);billede(c);c.restore();rekt(c,60,206,KW-120,640,SO,1,0,6)
        for i,(a,b) in enumerate(rk):
            y=880+i*112;fed=i==len(rk)-1;rekt(c,60,y,KW-120,98,BL if fed else (.86,.88,.90),1,10);tk(c,a,86,y+68,'barlow',58,HV if fed else SO,just=-1);tk(c,b,914,y+70,'archivo',52,HV if fed else SO,just=1,maxw=430)
    return f
@C
def heli_kort():
    def b(c):
        fyld(c,60,206,880,640,rgrad(500,526,620,[(.20,.24,.29),(.05,.06,.08)]))
        for i in range(-8,16): lin_(c,60+i*70,206,60+i*70+640,846,(1,1,1),1.5,.06)
        cirk(c,500,526,262,HV,1,20);cirk(c,500,526,222,HV,.6,5);tk(c,'H',500,640,'archivo',330,HV,.92)
    return kort(kvartet_f('4C','HELIKOPTER',[('HØJDE','OP'),('TOPFART','312 KM/T'),('LARM','107 DB'),('STOPPES AF','INGEN')],b),seed=21,slid=.5)
@C
def heli():
    """helikopter set oppefra, naesen opad (uden rotor)"""
    def f(c):
        c.translate(400,470);m=(.93,.95,.97);md=(.12,.14,.17);form(c,[(-26,60),(-12,430),(12,430),(26,60)],m,skyg=None);form(c,[(12,430),(26,60)],(.45,.5,.56),.8,7,False);form(c,[(-9,200),(9,200),(5,400),(-5,400)],BL);rekt(c,-104,392,208,40,m,1,8);rekt(c,-104,392,40,40,BL,1,8);rekt(c,64,392,40,40,BL,1,8);form(c,[(-10,360),(10,360),(16,452),(-16,452)],(.12,.14,.17));rekt(c,14,368,13,104,(.75,.78,.82),.9,6)
        for s in(-1,1): rekt(c,s*122-9,-190,18,330,(.62,.67,.73),1,9);lin_(c,s*60,-90,s*122,-90,(.62,.67,.73),12);lin_(c,s*60,50,s*122,50,(.62,.67,.73),12)
        form(c,[(0,-262),(74,-250,96,-130,96,-20),(96,80,58,150,0,168),(-58,150,-96,80,-96,-20),(-96,-130,-74,-250,0,-262)],m);form(c,[(0,-262),(74,-250,96,-130,96,-20),(96,80,58,150,0,168),(-58,150,-96,80,-96,-20),(-96,-130,-74,-250,0,-262)],(.40,.45,.52),1,6);form(c,[(60,-200),(88,-120,88,40,52,140),(30,120),(62,40,66,-100,60,-200)],(.55,.60,.67),.8)
        g=skia.Paint(AntiAlias=True);g.setShader(grad(-80,-250,80,-90,[(.75,.86,.95),(.16,.24,.34),(.05,.08,.12)]));c.drawPath(sti([(0,-246),(60,-236,78,-150,80,-92),(30,-70,-30,-70,-80,-92),(-78,-150,-60,-236,0,-246)]),g);lin_(c,0,-246,0,-78,(.05,.06,.08),7);form(c,[(-60,40),(60,40),(50,96),(-50,96)],BL);tk(c,'BOC',0,86,'archivo',42,HV);rekt(c,-34,-46,68,76,(.17,.19,.22),1,10);cirk(c,0,-8,24,(.5,.54,.6))
    return tegn(800,1000,f)
@C
def rotor(sl=1.):
    def f(c):
        c.translate(520,520)
        for k in range(4):
            for j in range(16): c.save();c.rotate(k*90+j*1.9*sl);form(c,[(0,-13),(500,-21),(506,21),(0,13)],(.07,.08,.10),.17 if sl else 1/12);rekt(c,430,-21,70,42,(.95,.97,1.),.13);c.restore()
        cirk(c,0,0,26,(.35,.38,.42));cirk(c,0,0,12,(.7,.74,.8))
    return tegn(1040,1040,f)
# ---------- taletidskort ----------
@C
def taletid():
    w,h=1400,900
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,w,h,[(.97,.98,.99),(.80,.87,.95)]));form(c,[(0,560),(500,420,900,760,1400,470),(1400,900),(0,900)],BL);form(c,[(0,610),(500,480,900,810,1400,530),(1400,900),(0,900)],(.0,.20,.62));guil(c,0,560,w,340,HV,.18,18,3)
        tk(c,'TALETIDSKORT',60,172,'sofia',178,SO,just=-1);tk(c,'TIL FOLK MED MEGET AT SIGE',64,236,'barlow',50,(.25,.28,.33),just=-1,sp=.06);rekt(c,1080,70,250,120,BL,1,60);tk(c,'100 KR',1205,154,'archivo',62,HV)
        rekt(c,70,300,200,160,(.83,.70,.36),1,24)
        for u in(0,1,2): lin_(c,70+70*u+30,300,70+70*u+30,460,(.45,.36,.14),4);lin_(c,70,330+50*u,270,330+50*u,(.45,.36,.14),4)
        rekt(c,330,300,1000,250,(.93,.95,.97),1,22);rekt(c,330,300,1000,250,SO,1,22,5);tk(c,'SALDO',372,352,'barlow',44,(.3,.33,.38),just=-1,sp=.1);tk(c,'0,00 KR.',830,508,'archivo',178,SO,maxw=900);tk(c,'SKRAB FORSIGTIGT · TOMSNAK KOSTER INTET',60,840,'barlow',44,HV,just=-1,sp=.05);streg(c,1010,740,320,110,HV,3)
    return kort(f,w,h,54,seed=31,slid=.45)
@C
def skrabefelt(k=0):
    """soelvlak over saldoen. k: 0 helt, 1..6 mere og mere skrabet vaek"""
    w,h=960,210;S=skia.Surface(w,h);c=S.getCanvas();c.clear(0);fyld(c,0,0,w,h,grad(0,0,w,h,[(.62,.65,.70),(.82,.85,.90),(.55,.58,.64),(.80,.83,.88)]),16)
    for i in range(0,w,54): tk(c,'0 KR'if (i//54)%2 else 'BLA',i,80+(i//54)%3*50,'archivo',30,(.42,.45,.50),.5,-1)
    r=np.random.default_rng(3);p=P_((0,0,0),1.,34);p.setBlendMode(skia.BlendMode.kClear);p.setStrokeCap(skia.Paint.kRound_Cap);q=skia.Path();n=int(k*9);x,y=30,30;q.moveTo(x,y)
    for i in range(n): x=30+(w-60)*((i+1)/54.);y=(h-18 if i%2==0 else 18)+r.normal(0,8);q.lineTo(x+r.normal(0,9),y)
    p.setStyle(skia.Paint.kStroke_Style)
    if n: c.drawPath(q,p)
    return Tx(rgba(S))
@C
def boble(w=520,h=330,t='...'):
    def f(c):
        c.translate(20,20);q=skia.Path();q.addRoundRect(skia.Rect.MakeWH(w,h),90,90);b=sti([(w*.22,h-8),(w*.15,h+96),(w*.44,h-8)]);q=skia.Op(q,b,skia.PathOp.kUnion_PathOp);c.drawPath(q,P_((.93,.96,.99),.97));c.drawPath(q,P_(SO,1,10));tk(c,t,w/2,h*.5+56,'inter',160 if len(t)<4 else 120,(.55,.60,.67))
    return tegn(w+40,h+140,f)
# ---------- klippekort ----------
KLW,KLH=820,1400
@C
def klippekort():
    w,h=KLW,KLH
    def f(c):
        rekt(c,0,0,w,h,(.90,.925,.95));guil(c,0,0,w,h,BL,.30,60,5,2.2);rekt(c,0,0,w,170,BL);tk(c,'KLIPPEKORT',400,132,'sofia',170,HV,maxw=720);rekt(c,176,196,w-200,560,(.96,.97,.98),1,14);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(176,196,w-200,560),14,14),skia.ClipOp.kIntersect,True);fyld(c,176,196,w-200,560,rgrad(500,420,520,[(.40,.47,.56),(.10,.13,.18)]));sbil(c,bil('cali',.80,0,.86,rim=.2),500,640,w=560);c.restore();rekt(c,176,196,w-200,560,SO,1,14,5)
        for i in range(6): y=196+i*196;rekt(c,20,y,136,182,(.98,.985,.99),.9,8);rekt(c,20,y,136,182,BL,1,8,4);tk(c,str(6-i),88,y+176-52,'archivo',88,BL,.28)
        for i,(a,b) in enumerate((('KUNDE','BENNY JAMZ'),('ZONER','ALLE'),('KONTROL',''),('SÆDE',''))): y=782+i*140;lin_(c,176,y+124,w-24,y+124,SO,3,.5);tk(c,a,180,y+42,'barlow',38,(.25,.28,.33),just=-1,sp=.06);tk(c,b,180,y+112,'sofia',86,SO,just=-1)
        tk(c,'GÆLDER HELE VEJEN',(176+w-24)/2,1378,'barlow',40,BL,sp=.1)
    return kort(f,w,h,26,seed=41,slid=.9)
@C
def stempel(t,w=560,ramme=True,f=BL,n='elite',s=110,seed=1):
    """gummistempel: ujaevn sværte"""
    def g(c):
        if ramme: rekt(c,14,14,w-28,150,f,1,16,9)
        tk(c,t,w/2,128,n,s,f,maxw=w-70)
    x=tegn(w,178,g);a=x.m[0];h_,w_=a.shape[:2];m=np.clip(1.25-1.5*np.clip(_til(stoej(1024,60,seed+90,4),h_,w_)-.42,0,1)-.7*np.clip(_til(stoej(1024,5,seed+91,2),h_,w_)-.55,0,1),0,1);return Tx(a*m[...,None]*.93)
# ---------- synstavle ----------
@C
def synstavle():
    w,h=1200,2100
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,0,h,[(.97,.975,.98),(.90,.92,.94)]));tk(c,'SYNSKORT',84,110,'barlow',52,(.35,.38,.43),just=-1,sp=.3);tk(c,'AFSTAND: LANGT FORAN',w-84,110,'barlow',52,(.35,.38,.43),just=1,sp=.05);lin_(c,84,140,w-84,140,(.35,.38,.43),4);sbil(c,bil('fly',.86,0,.80),660,1595,w=1180);fyld(c,0,1960,w,140,grad(0,1960,0,2100,[(.9,.92,.94,0),(.9,.92,.94,.9)]))
    return kort(f,w,h,0,seed=51,slid=0,kant=False)
# ---------- holdkort ----------
@C
def holdkort():
    w,h=1400,1100
    def f(c):
        rekt(c,0,0,w,h,HV);c.save();c.clipRect(skia.Rect.MakeXYWH(44,44,w-88,h-250),skia.ClipOp.kIntersect,True);fyld(c,44,44,w-88,h-88,grad(0,44,0,900,[(.10,.15,.23),(.30,.38,.48),(.72,.80,.88)],[0,.55,1]))
        for i in range(12): cirk(c,90+i*112,120,15,(.95,.98,1.),.95);cirk(c,90+i*112,120,46,(.75,.88,1.),.20)
        for n,x,y,b,s in(('kenny',330,640,560,0),('koldt',1050,600,700,1),('fly',700,560,640,0),('troeje',560,760,330,0),('jamo',1180,850,520,0),('okay',250,900,560,1),('1010',720,870,640,0)): sbil(c,bil(n,.86,0,.85,None,bool(s),.3),x,y,w=b)
        c.restore();rekt(c,44,44,w-88,h-250,SO,1,0,6);rekt(c,44,h-190,w-88,146,SO);tk(c,'HOLDKORT',84,h-76,'sofia',150,HV,just=-1);tk(c,'ALLE MAND',w-84,h-122,'barlow',50,IS,just=1,sp=.08);tk(c,'SAMME MAND',w-84,h-66,'barlow',50,HV,just=1,sp=.08)
    return kort(f,w,h,40,seed=61,slid=.5)
# ---------- karakterkort + liga ----------
SK=[(500,0),(640,42,820,52,1000,30),(1000,1080),(985,1230,700,1330,500,1440),(300,1330,15,1230,0,1080),(0,30),(180,52,360,42,500,0)]
@C
def rating():
    w,h=1000,1440
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,w,h,[(.82,.90,.98),(.26,.52,.92),(.90,.95,1.),(.05,.20,.62)],[0,.34,.6,1]));q=sti(SK);c.save();c.translate(500,720);c.scale(.945,.955);c.translate(-500,-720);p=skia.Paint(AntiAlias=True);p.setShader(grad(0,0,0,h,[(.06,.14,.34),(.02,.06,.16),(.0,.10,.34)]));c.drawPath(q,p);c.drawPath(q,P_(IS,.8,5));c.restore()
        for i in range(18): c.save();c.translate(560,560);c.rotate(i*20);form(c,[(0,0),(-30,-900),(30,-900)],IS,.055);c.restore()
        c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,w,846));sbil(c,bil('troeje',.80,0,.80,rim=.25),610,745,w=590);c.restore();tk(c,'KLD',208,400,'sofia',100,IS);boc(c,208,520,62,HV);form(c,[(70,856),(930,856)],IS,.8,5,False);tk(c,'BENNY JAMZ',500,985,'sofia',140,HV);form(c,[(150,1010),(850,1010)],IS,.5,3,False)
        for i,(a,b) in enumerate((('99','FLOW'),('99','RIM'),('99','KULDE'),('99','FORM'),('99','STIL'),('00','STOP'))): x=258+(i%3)*242;y=1112+(i//3)*104;tk(c,a,x-4,y,'sofia',98,HV,just=1);tk(c,b,x+8,y,'sofia',58,IS,just=-1)
    return kort(f,w,h,0,seed=71,slid=.12,klip=sti(SK),holo=lambda c:(c.drawPath(sti(SK),P_(SO,.33)),c.drawPath(sti(SK),P_(SO,1,70))))
@C
def liga():
    w,h=1000,1440
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,w,h,[(.82,.90,.98),(.26,.52,.92),(.90,.95,1.),(.05,.20,.62)],[0,.34,.6,1]));q=sti(SK);c.save();c.translate(500,720);c.scale(.945,.955);c.translate(-500,-720);c.drawPath(q,P_((.955,.965,.975)));c.restore();tk(c,'VORES EGEN LIGA',500,240,'sofia',150,(.0,.12,.42),maxw=760);rekt(c,110,290,780,64,SO);tk(c,'#   HOLD',130,338,'barlow',46,HV,just=-1)
        for i,q in enumerate(('K','V','T','P')): tk(c,q,610+i*80,338,'barlow',46,HV)
        rekt(c,110,362,780,110,BL);tk(c,'1',150,444,'archivo',74,HV);tk(c,'OS',214,446,'sofia',104,HV,just=-1)
        for i,q in enumerate(('26','26','0','78')): tk(c,q,610+i*80,438,'archivo',44,HV)
        for i in range(6): y=482+i*92;rekt(c,110,y,780,84,(.80,.83,.87) if i%2 else (.87,.89,.92));tk(c,str(i+2),150,y+60,'archivo',46,(.55,.58,.63));lin_(c,214,y+46,540,y+46,(.62,.65,.70),6,1,True)
        tk(c,'INGEN ANDRE TILMELDT',500,1140,'barlow',56,(.35,.38,.43),sp=.04)
    return kort(f,w,h,0,seed=72,slid=.3,klip=sti(SK))
@C
def tal(t,n='sofia',f=None): return ordtx(t,n)
if __name__=='__main__':
    import sys,time
    G=dict(helt=helt,bagside=bagside,alm=lambda:alm(2),kopi=lambda:alm(1,True),pakke=pakke,heli_kort=heli_kort,heli=heli,rotor=rotor,taletid=taletid,klippekort=klippekort,synstavle=synstavle,holdkort=holdkort,rating=rating,liga=liga,boble=boble,stempel=lambda:stempel('KONTROLLERET'),skrab=lambda:skrabefelt(3));R=[]
    for n,g in G.items():
        t0=time.time();x=g();a=x.m[1];bg=np.full(a.shape[:2]+(3,),.05,np.float32);b=bg*(1-a[...,3:])+a[...,:3];b=(np.clip(b,0,1)**(1/2.2)*255).astype(np.uint8)[:,:,::-1];s=min(470/b.shape[1],620/b.shape[0]);b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);z=np.full((640,480,3),60,np.uint8);z[10:10+b.shape[0],5:5+b.shape[1]]=b;R.append(z);print(n,round(time.time()-t0,2),x.w,x.h)
    while len(R)%6: R.append(np.full((640,480,3),60,np.uint8))
    cv2.imwrite(K+'st/art1.jpg',np.vstack([np.hstack(R[i:i+6]) for i in range(0,len(R),6)]),[1,88])

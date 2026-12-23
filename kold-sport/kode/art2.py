"""kortenes tryk, del 2: proev lykken, stop, musikkort, kabine, boarding, vejr, betaling, shorts, oenskekort, froe, seddel, taktik, roedt, Ford, foto, landkort, outro"""
from art1 import *
from art1 import _til
GEO=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/geo.json'))
def land(c,P,pr,f,a=1.,st=0.,skyg=None):
    q=skia.Path()
    for r in P: Q=[pr(*p) for p in r];q.addPath(sti(Q))
    if skyg: s=P_((0,0,0),skyg[3]);s.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,skyg[2]));c.save();c.translate(skyg[0],skyg[1]);c.drawPath(q,s);c.restore()
    c.drawPath(q,P_(f,a,st))
def racer(c,x,y,s,f=SO,spejl=False):
    """lille gammeldags racerbil fra braetspillet"""
    c.save();c.translate(x,y);c.scale(-s if spejl else s,s);form(c,[(-150,20),(-140,-20,-90,-34),(-40,-40),(-24,-66,0,-66),(20,-64,26,-40),(110,-30),(150,-16,152,14),(146,26),(-146,26)],f);cirk(c,-92,24,36,f);cirk(c,92,24,36,f);cirk(c,-92,24,17,HV);cirk(c,92,24,17,HV);cirk(c,-2,-74,16,f);c.restore()
@C
def lykke():
    w,h=1400,880
    def f(c):
        rekt(c,0,0,w,h,(.965,.97,.975));rekt(c,34,34,w-68,h-68,SO,1,10,6);rekt(c,50,50,w-100,h-100,SO,1,6,2);tk(c,'PRØV LYKKEN',w/2,196,'bask',112,SO,sp=.10);lin_(c,w/2-190,232,w/2+190,232,SO,4);tk(c,'De kan ikke stoppe os.',w/2,392,'bask4',98,SO,maxw=1180);tk(c,'– heller ikke, hvis De ønsker det.',w/2,478,'bask4',50,(.3,.33,.38))
        racer(c,250,690,1.05);tk(c,'Ryk frem til',880,650,'bask4',66,SO);tk(c,'START',880,772,'bask',116,SO,sp=.08);form(c,[(470,712),(560,712),(560,684),(622,730),(560,776),(560,748),(470,748)],BL)
    return kort(f,w,h,36,seed=81,slid=.55)
@C
def lykke_bag():
    w,h=1400,880
    def f(c):
        rekt(c,0,0,w,h,BL);rekt(c,34,34,w-68,h-68,HV,1,10,8);tk(c,'?',w/2,690,'bask',720,HV);tk(c,'PRØV LYKKEN',w/2,h-70,'bask',50,HV,.9,sp=.2);c.save();c.rotate(180,w/2,h/2);tk(c,'PRØV LYKKEN',w/2,h-70,'bask',50,HV,.9,sp=.2);c.restore()
    return kort(f,w,h,36,seed=82,slid=.6)
@C
def braet():
    """udsnit af en spilleplade: felter i en raekke"""
    N_=[('KOLDINGVEJ','4.000',(.0,.33,1.)),('PRØV LYKKEN','?',None),('ISTEDGADE','5.600',(.0,.33,1.)),('FÆNGSEL','PÅ BESØG',None),('VINTERGADE','6.000',(.55,.80,1.)),('SNEVEJ','6.400',(.55,.80,1.)),('START','→',(.03,.04,.05))];w,h=len(N_)*330,480
    def f(c):
        rekt(c,0,0,w,h,(.90,.93,.95))
        for i,(a,b,q) in enumerate(N_):
            x=i*330;rekt(c,x,0,330,h,SO,1,0,8)
            if q: rekt(c,x+4,4,322,110,q);lin_(c,x,114,x+330,114,SO,7)
            tk(c,a,x+165,182 if q else 84,'barlow',50,SO,maxw=300)
            if a=='FÆNGSEL':
                rekt(c,x+75,120,180,210,(.12,.14,.17))
                for k in range(5): rekt(c,x+88+k*36,120,14,210,(.78,.82,.86))
                tk(c,b,x+165,430,'barlow',46,SO)
            elif a=='START': tk(c,'START',x+165,300,'bask',74,SO,maxw=290);form(c,[(x+60,372),(x+200,372),(x+200,344),(x+272,392),(x+200,440),(x+200,412),(x+60,412)],BL)
            elif b=='?': tk(c,'?',x+165,400,'bask',300,BL)
            else: tk(c,b+' KR.',x+165,430,'barlow6',46,SO)
    return kort(f,w,h,0,seed=83,slid=.25)
@C
def racertx(): return tegn(400,220,lambda c:(racer(c,200,130,1.12,(.03,.035,.045)),form(c,[(66,132),(80,104),(330,112),(340,130)],(.5,.56,.62),.35)))
# ---------- stop ----------
@C
def stopkort(v=0):
    def f(c):
        g=[(.03,.035,.045),HV,BL][v];k=[HV,SO,HV][v];rekt(c,0,0,KW,KH,HV if v!=1 else SO);rekt(c,40,40,KW-80,KH-80,g,1,30);p=[(500+math.sin((i+.5)*math.pi/4)*392,700-math.cos((i+.5)*math.pi/4)*392) for i in range(8)];form(c,p,k);p=[(500+(x-500)*.93,700+(y-700)*.93) for x,y in p];form(c,p,g);p=[(500+(x-500)*.955,700+(y-700)*.955) for x,y in p];form(c,p,k,1,0) if 0 else None;tk(c,'STOP',500,815,'sofia',330,k,maxw=620)
        for r in(0,180): c.save();c.rotate(r,500,700);tk(c,'STOP',84,170,'sofia',120,k,just=-1);c.restore()
        if v==0:                                                                                  # haand der siger stop
            pass
    return kort(f,seed=90+v,slid=.6)
# ---------- musikkort ----------
@C
def musik_for():
    def f(c):
        fyld(c,0,0,KW,KH,grad(0,0,0,KH,[(.01,.04,.13),(.03,.14,.40),(.10,.36,.80)]));r=np.random.default_rng(7)
        for i in range(120): x,y=r.random()*KW,r.random()**1.4*KH*.8;stjerne(c,x,y,r.uniform(3,13),HV,r.uniform(.4,1),4,.22)
        form(c,[(-20,1180),(260,1040,540,1170,1020,1020),(1020,1420),(-20,1420)],(.93,.96,1.));form(c,[(-20,1240),(300,1120,620,1260,1020,1130),(1020,1420),(-20,1420)],(.80,.88,.96))
        tk(c,'ØNSK',500,560,'dafoe',330,HV);tk(c,'– og bliv ved med det –',500,660,'caveat',70,IS)
        for x,s in((190,1.),(790,1.25),(880,.7)): form(c,[(x,1210-230*s),(x+70*s,1210),(x-70*s,1210)],(.02,.10,.22));form(c,[(x,1210-300*s),(x+50*s,1210-120*s),(x-50*s,1210-120*s)],(.02,.10,.22))
        tk(c,'MED LYD',500,1340,'barlow',54,(.0,.16,.45),sp=.3)
    return kort(f,seed=101,slid=.35,r=10)
@C
def musik_ind(side=1):
    """indersiden. side 0: venstre (bagsiden af forsiden), 1: hoejre med hoejttaler"""
    def f(c):
        fyld(c,0,0,KW,KH,grad(0,0,KW,0,[(.80,.84,.88),(.95,.965,.98)] if side else [(.95,.965,.98),(.78,.82,.87)]))
        if side:
            tk(c,'De ønsker,',500,250,'caveat',150,(.02,.12,.40));tk(c,'de ku\'...',500,400,'caveat',150,(.02,.12,.40));cirk(c,500,860,300,(.10,.12,.15));cirk(c,500,860,300,(.55,.62,.70),1,14);cirk(c,500,860,214,(.17,.19,.23));cirk(c,500,860,214,(.03,.035,.045),1,18);cirk(c,500,860,92,(.42,.47,.54));cirk(c,474,832,30,(.85,.9,.95),.6);rekt(c,300,1230,400,90,(.02,.13,.46),1,8)
            for i in range(9): rekt(c,320+i*42,1318,18,40,(.75,.78,.82))
            for i in range(5): rekt(c,330+i*74,1250,50,34,(.05,.06,.07),1,4)
            lin_(c,500,1160,500,1230,(.1,.45,1.),6);lin_(c,524,1156,540,1230,(.1,.1,.12),6)
        else:
            for i in range(7): lin_(c,140,420+i*130,860,420+i*130,(.55,.62,.70),3,.7)
            tk(c,'Hilsen',300,390,'caveat',120,(.05,.07,.12));tk(c,'de andre',400,520,'caveat',130,(.05,.07,.12))
    return kort(f,seed=103+side,slid=.2,r=10)
# ---------- kabine ----------
CBW,CBH=5200,1120
def saede(c,x,y,b,h,f,arm=True):
    """flysaede set oppefra, naesen mod hoejre"""
    q=[v*.72 for v in f];rekt(c,x-b/2,y-h/2,b,h,q,1,b*.16);rekt(c,x-b*.26,y-h*.36,b*.70,h*.72,f,1,b*.12);rekt(c,x-b*.47,y-h*.40,b*.24,h*.80,[min(1,v*1.12) for v in f],1,b*.10)
    if arm: rekt(c,x-b*.22,y-h*.52,b*.62,h*.13,[v*.55 for v in f],1,h*.06);rekt(c,x-b*.22,y+h*.39,b*.62,h*.13,[v*.55 for v in f],1,h*.06)
@C
def kabine():
    w,h=CBW,CBH;LX=3560                                                                            # her begynder first class
    def f(c):
        q=[(0,0),(4300,0),(4900,40,5120,330,5150,560),(5120,790,4900,1080,4300,1120),(0,1120)];form(c,q,(.62,.66,.71));q=[(0,34),(4290,34),(4860,74,5070,350,5100,560),(5070,770,4860,1046,4290,1086),(0,1086)];form(c,q,(.90,.92,.94));c.save();c.clipPath(sti(q),skia.ClipOp.kIntersect,True);rekt(c,LX,0,w-LX,h,(.86,.92,.985));raster(c,LX,0,w-LX,h,BL,.07,26);rekt(c,0,505,LX,110,(.78,.80,.83));rekt(c,LX,470,1000,180,BL,.9);r=np.random.default_rng(3)
        for i in range(23):
            x=100+i*150
            for j,y in enumerate((92,232,372,748,888,1028)):
                saede(c,x,y,112,122,(.55,.575,.61));qf=[(.12,.13,.15),(.30,.32,.35),(.05,.055,.065)][(i*5+j*3)%3];form(c,[(x-34,y-52),(x+8,y-60,x+26,y-40,x+20,y),(x+26,y+40,x+8,y+60,x-34,y+52)],[(.36,.39,.44),(.62,.65,.70),(.22,.25,.30)][(i+j*2)%3]);cirk(c,x-4,y,29,qf);cirk(c,x-10,y-7,13,[v+.12 for v in qf],.6);cirk(c,x+24,y,7,(.74,.70,.66),.9)
            tk(c,str(26-i),x,575,'barlow',46,(.35,.37,.41))
        rekt(c,LX-54,0,44,460,(.20,.24,.30));rekt(c,LX-54,660,44,460,(.20,.24,.30))
        for i in range(12): rekt(c,LX-50+(i%2)*4,i*38,36,20,(.30,.36,.45)) if i<12 else None;rekt(c,LX-50+(i%2)*4,664+i*38,36,20,(.30,.36,.45))
        for i,x in enumerate((3880,4420)):
            for y in(250,870): saede(c,x,y,310,300,(.80,.86,.93) if not(i==1 and y==250) else (.10,.42,1.));rekt(c,x+170,y-110,90,220,(.70,.78,.88),1,20)
            tk(c,str(2-i),x,592,'archivo',84,HV)
        tk(c,'1A',4420,425,'archivo',46,(.0,.15,.5));rekt(c,4700,300,150,520,(.70,.76,.83),1,24);tk(c,'FIRST CLASS',4170,95 if 0 else 1068-0,'barlow',54,BL,sp=.3) if 0 else None;c.restore()
        for i in range(27): cirk(c,120+i*156,17,11,(.90,.95,1.));cirk(c,120+i*156,1103,11,(.90,.95,1.))
    return kort(f,w,h,0,seed=111,slid=0,klip=None,kant=False,mg=0)
# ---------- boardingkort ----------
BOW,BOH=1500,680
def _stiplet(c,x,h):
    for i in range(20): cirk(c,x,18+i*34,5.5,(.45,.48,.53))
@C
def boarding():
    w,h=BOW,BOH;sx=1080
    def felt(c,x,y,a,b,s=84,f=SO,n='sofia',mw=None): tk(c,a,x,y,'barlow6',32,(.36,.40,.46),just=-1,sp=.06);tk(c,b,x,y+s*.92,n,s,f,just=-1,maxw=mw)
    def f(c):
        rekt(c,0,0,w,h,(.965,.972,.98));rekt(c,0,0,w,126,BL);boc(c,84,63,46,HV);tk(c,'BOARDINGKORT',156,92,'sofia',96,HV,just=-1);tk(c,'BOC AIR',1040,86,'archivo',54,HV,just=1);tk(c,'BOC AIR',1450,86,'archivo',46,HV,just=1);guil(c,0,150,sx,520,BL,.13,34,9,2)
        felt(c,56,190,'NAVN','JAMZ / BENNY',104);tk(c,'CPH',56,470,'sofia',210,SO,just=-1);tk(c,'KØBENHAVN',60,512,'barlow',38,(.36,.40,.46),just=-1);form(c,[(330,398),(430,398),(430,372),(486,412),(430,452),(430,426),(330,426)],BL);tk(c,'TOP',512,470,'sofia',210,SO,just=-1);tk(c,'1. PLADSEN',518,512,'barlow',38,(.36,.40,.46),just=-1);felt(c,800,190,'KLASSE','FIRST',104,BL);felt(c,860,356,'SÆDE','1A',128,SO,'archivo')
        streg(c,56,556,700,86,SO,4);felt(c,800,556,'GATE','1',70);felt(c,880,556,'DØR','FORREST',70,mw=170)
        felt(c,1130,190,'NAVN','JAMZ / BENNY',72,mw=330);felt(c,1130,316,'SÆDE','1A',128,SO,'archivo');felt(c,1370,316,'GATE','1',128,SO,'archivo');streg(c,1130,520,330,120,SO,5);_stiplet(c,sx,h)
    return kort(f,w,h,34,seed=121,slid=.35)
@C
def boarding_dele():
    x=1080/BOW;return riv(boarding(),(x,-.05),(x,1.05),7,1.6,5)
@C
def folie_ord(t='FIRST CLASS'):
    """folietryk: soelvblaa bogstaver"""
    s=230;w=int(bred(t,'sofia',s))+60
    def f(c): c.save();p=skia.Paint(AntiAlias=True);p.setShader(grad(0,0,w,240,[(.72,.86,1.),(.10,.42,1.),(.90,.96,1.),(.05,.25,.75),(.75,.88,1.)],[0,.3,.5,.72,1]));c.drawString(t,30,200,fnt('sofia',s),p);c.restore()
    return tegn(w,250,f)
# ---------- vejrkort ----------
VW,VH=1200,1560
def vpr(lo,la): return 95+(lo-7.95)*146*1.0,1250-(la-54.48)*146/math.cos(math.radians(56))*1.0
@C
def vejrkort():
    def f(c):
        fyld(c,0,0,VW,VH,grad(0,0,0,VH,[(.03,.10,.26),(.05,.20,.50)]))
        for i in range(9): form(c,[(-50,120+i*170),(300,60+i*170,700,240+i*170,1260,110+i*170)],IS,.13,3,False)
        for n in('Germany','Sweden','Norway'): land(c,GEO[n],vpr,(.12,.22,.38))
        land(c,GEO['Denmark'],vpr,(.93,.955,.98),1,0,(14,20,16,.5));land(c,GEO['Denmark'],vpr,(.55,.72,.92),1,4);rekt(c,0,0,VW,150,(.965,.972,.98));tk(c,'VEJRKORT',50,122,'sofia',150,SO,just=-1);tk(c,'I DAG',VW-50,80,'barlow',50,BL,just=1);tk(c,'FOR DE ANDRE',VW-50,130,'barlow',44,(.36,.40,.46),just=1);rekt(c,0,VH-130,VW,130,SO);tk(c,'UDSIGT: KOLD SPORT',50,VH-42,'sofia',96,HV,just=-1)
        P=[(60,1010),(240,900,420,1010,640,890),(860,780,1000,900,1190,800)]
        q=sti(P,False);c.drawPath(q,P_(BL,1,9));ms=skia.PathMeasure(q,False);L=ms.getLength()
        for i in range(11): p,t_=ms.getPosTan(L*(i+.5)/11);a=math.atan2(t_.y(),t_.x());u,v=math.cos(a),math.sin(a);form(c,[(p.x()-u*26,p.y()-v*26),(p.x()+u*26,p.y()+v*26),(p.x()+v*-40,p.y()+u*40)],BL)
    return kort(f,VW,VH,44,seed=131,slid=.45)
VBY=[('AALBORG',9.92,57.05),('AARHUS',10.2,56.16),('ESBJERG',8.70,55.64),('ODENSE',10.45,55.10),('KBH',12.35,55.70),('RØNNE',14.75,55.12)]
@C
def ikon(n):
    def f(c):
        c.translate(120,120)
        if n=='sol':
            for i in range(12): a=i*math.pi/6;lin_(c,math.cos(a)*66,math.sin(a)*66,math.cos(a)*102,math.sin(a)*102,(1,1,1),13,1,True)
            cirk(c,0,0,52,(1,1,1))
        else: fnug(c,0,0,104,(1,1,1),1,14)
    return tegn(240,240,f)
@C
def tempskilt(f=SO): return tegn(260,120,lambda c:(rekt(c,4,4,252,112,HV,1,22),rekt(c,4,4,252,112,f,1,22,7)))
# ---------- betaling ----------
@C
def betalingskort():
    w,h=1400,880
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,w,h,[(.10,.12,.15),(.03,.035,.045),(.14,.16,.20)]));raster(c,0,0,w,h,(1,1,1),.035,16);tk(c,'KØBEKORT',70,170,'sofia',150,HV,just=-1);rekt(c,80,290,200,154,(.80,.83,.87),1,26)
        for u in(0,1,2): lin_(c,110+70*u,290,110+70*u,444,(.40,.43,.48),4);lin_(c,80,318+48*u,280,318+48*u,(.40,.43,.48),4)
        for i in range(4): r=40+i*30;c.drawArc(skia.Rect.MakeLTRB(320-r,367-r,320+r,367+r),-42,84,False,P_(HV,.9,11))
        tk(c,'1234 5678 0000 0000',72,610,'mono',104,HV,.95,just=-1,maxw=1240);tk(c,'UDLØBER: SOMMER',76,700,'barlow',46,(.75,.78,.82),just=-1,sp=.08);tk(c,'DE ANDRE',72,812,'mono',86,HV,.95,just=-1);cirk(c,1160,760,78,BL);cirk(c,1262,760,78,IS,.85)
    return kort(f,w,h,60,seed=141,slid=.3)
@C
def terminal(trin=0):
    """trin 0: er du sikker, 1: godkendt"""
    w,h=700,1120
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,w,h,[(.24,.26,.30),(.10,.11,.13)]),70);rekt(c,18,18,w-36,h-36,(.45,.48,.53),.5,58,4);rekt(c,64,80,w-128,430,(.02,.03,.04),1,26);fyld(c,80,96,w-160,398,grad(0,96,0,494,[(.80,.90,.98),(.62,.76,.90)]),14)
        if trin==0: tk(c,'1 STK. SHORTS',110,172,'tech',58,SO,just=-1,maxw=480);tk(c,'299,00 KR',w-110,250,'tech',72,SO,just=1);tk(c,'UDE: -18 °C',110,330,'tech',52,(.0,.2,.7),just=-1);rekt(c,110,366,480,96,SO,1,12);tk(c,'ER DU SIKKER?',350,434,'tech',60,HV,maxw=440)
        else: tk(c,'GODKENDT',350,250,'tech',104,SO,maxw=480);form(c,[(260,340),(330,420),(450,290)],(.0,.25,.8),1,30,False,True)
        for i in range(12):
            x,y=92+(i%3)*182,560+(i//3)*132;q=[(.72,.75,.79)]*9+[(.86,.16,.16) if 0 else (.36,.39,.44),(.72,.75,.79),BL];rekt(c,x,y+6,152,104,(.05,.05,.06),.8,22);rekt(c,x,y,152,104,q[i],1,22);t=(list('123456789')+['X','0','OK'])[i];tk(c,t,x+76,y+74,'archivo',60 if len(t)<2 else 46,SO if i not in(9,11) else HV)
    return kort(f,w,h,70,seed=145,slid=0)
@C
def shorts():
    """badeshorts, stive af frost, med istapper og prisskilt"""
    w,h=1040,1060
    def f(c):
        q=[(150,90),(890,90),(905,190),(985,770),(610,800),(538,430),(502,430),(430,800),(55,770),(135,190)];c.save();form(c,q,(.10,.42,1.));c.clipPath(sti(q),skia.ClipOp.kIntersect,True);r=np.random.default_rng(9)
        for i in range(26):
            x,y,a,s=r.uniform(60,980),r.uniform(170,790),r.uniform(0,72),r.uniform(.55,1.);c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
            for k in range(5): c.save();c.rotate(k*72);form(c,[(0,0),(-46,-30,-40,-88),(-16,-104,0,-90),(16,-104,40,-88),(46,-30,0,0)],HV,.95);form(c,[(0,-14),(0,-62)],(.10,.42,1.),.6,5,False);c.restore()
            cirk(c,0,0,13,(.02,.20,.62));lin_(c,0,0,20,-46,(.02,.20,.62),6,1,True);cirk(c,20,-48,7,(.02,.20,.62));c.restore()
        fyld(c,0,0,w,800,grad(0,0,w,0,[(0,0,0,.35),(0,0,0,0),(0,0,0,.22),(1,1,1,.10),(0,0,0,.30)],[0,.18,.5,.75,1]))
        for x0,x1 in((250,180),(400,330),(640,700),(800,870)): form(c,[(x0,190),(x1,770)],(0,.12,.40),.45,9,False)
        rekt(c,140,90,760,92,(.05,.28,.80))
        for i in range(26): lin_(c,150+i*29,96,150+i*29,176,(0,.10,.35),7,.7)
        c.restore();form(c,[(490,182),(455,300,430,330)],HV,1,13,False,True);form(c,[(530,182),(556,280,590,320)],HV,1,13,False,True);r=np.random.default_rng(4)
        for i in range(24):
            u=(i+.5)/24;x=60+u*920
            if 440<x<600: continue
            y=770+(30*(x-55)/375 if x<440 else 30*(985-x)/375);L=r.uniform(50,210);b=r.uniform(12,24);form(c,[(x-b,y-12),(x+b,y-12),(x+b*.5,y+L*.5,x,y+L),(x-b*.5,y+L*.5,x-b,y-12)],(.80,.92,1.),.93);form(c,[(x-b*.3,y-6),(x-b*.1,y+L*.7)],HV,.9,4,False)
        for i in range(420): x,y=r.uniform(60,980),r.uniform(90,790);cirk(c,x,y,r.uniform(1.5,6),HV,r.uniform(.3,.9)) if y>640 or y<140 or r.random()<.12 else None
        c.save();c.rotate(-9,800,300);rekt(c,690,226,310,190,HV,1,16);rekt(c,690,226,310,190,SO,1,16,6);cirk(c,722,320,13,SO);tk(c,'299,-',866,318,'archivo',84,SO);tk(c,'KORTE BUKSER',866,384,'barlow',42,BL,maxw=250);c.restore()
    t=tegn(w,h,f);t.kh,t.kw,t.mg=h,w,0;return t
# ---------- oenskekort der rives ----------
@C
def hadekort():
    w,h=1400,1000
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,w,h,[(.98,.985,.99),(.89,.92,.95)]));rekt(c,40,40,w-80,h-80,BL,1,14,8);lin_(c,840,110,840,890,(.45,.5,.56),4);b=(.03,.07,.20)
        for i,t in enumerate(('Hej Benny!','Vi ønsker dig','alt det dårligste','og ingen streams.','Knus fra De andre')): c.save();c.rotate(-2.5,400,500);tk(c,t,92,238+i*142,'caveat',122,b,just=-1,maxw=710);c.restore()
        for i in range(4): lin_(c,900,560+i*92,1300,560+i*92,(.45,.5,.56),4)
        tk(c,'Benny Jamz',910,548,'caveat',84,b,just=-1);tk(c,'1. pladsen',910,640,'caveat',84,b,just=-1);rekt(c,1080,110,220,270,(.86,.90,.94));rekt(c,1080,110,220,270,SO,1,0,4);sbil(c,bil('koldt',.9),1190,262,w=200);tk(c,'10 KR',1190,372,'archivo',36,SO);cirk(c,1010,220,110,SO,.55,7);cirk(c,1010,220,82,SO,.55,4);tk(c,'KBH',1010,238,'elite',56,SO,.6)
    return kort(f,w,h,20,seed=151,slid=.55)
# ---------- froekort ----------
def froe_(c,hop=0.,f=(.02,.40,1.)):
    """pilegiftfroe set oppefra, hovedet opad. hop 0: sidder, 1: strakt"""
    m=(.01,.05,.16);ly=(.35,.72,1.)
    def ben(P,b,f_): form(c,P,m,1,b+12,False,True);form(c,P,f_,1,b,False,True)
    for s in(-1,1):
        if hop<.5: ben([(s*62,120),(s*190,40),(s*212,150),(s*104,196)],40,f);[ben([(s*104,196),(s*(150+k*26),236-k*4)],13,f) for k in range(3)];ben([(s*74,-60),(s*150,-30),(s*164,-110)],26,f);[ben([(s*164,-110),(s*(138+k*28),-150+abs(k-1)*-8)],11,f) for k in range(3)]
        else: ben([(s*56,130),(s*118,260),(s*70,400),(s*96,520)],36,f);[ben([(s*96,520),(s*(72+k*30),584-k*6)],13,f) for k in range(3)];ben([(s*70,-70),(s*120,-170),(s*112,-250)],25,f);[ben([(s*112,-250),(s*(88+k*26),-298)],11,f) for k in range(3)]
    q=[(0,-196),(78,-196,104,-120,98,-50),(120,40,96,170,0,196),(-96,170,-120,40,-98,-50),(-104,-120,-78,-196,0,-196)];form(c,q,m,1,14);form(c,q,f);c.save();c.clipPath(sti(q),skia.ClipOp.kIntersect,True);r=np.random.default_rng(5)
    for i in range(17): cirk(c,r.uniform(-90,90),r.uniform(-90,180),r.uniform(9,25),m)
    form(c,[(-60,-170),(-92,0,-60,150)],ly,.75,15,False,True);c.restore()
    for s in(-1,1): cirk(c,s*62,-150,36,m);cirk(c,s*62,-152,29,ly);cirk(c,s*66,-158,15,(.01,.01,.02));cirk(c,s*60,-166,6,HV)
@C
def froe(hop=0): return tegn(560,1000,lambda c:(c.translate(280,370),froe_(c,hop)))
@C
def froekort(i=0,tom=False):
    navn,kp,an,sk=[('FRØ','30','HOP VÆK','10'),('TUDSE','20','TOMSNAK','0'),('HALETUDSE','10','ØNSKE SIG','0')][i%3]
    def f(c):
        fyld(c,0,0,KW,KH,grad(0,0,KW,KH,[(.72,.88,1.),(.30,.60,.98),(.78,.91,1.)]));rekt(c,46,46,KW-92,KH-92,(.93,.965,1.),1,16);tk(c,navn,86,160,'fred',104,SO,just=-1,maxw=520);tk(c,'KP',650,156,'fred',44,SO);tk(c,kp,762,160,'fred',104,SO);fnug(c,884,122,40,BL);fyld(c,76,196,KW-152,600,rgrad(500,500,560,[(.88,.96,1.),(.42,.70,.95),(.10,.30,.62)]));r=np.random.default_rng(i+2)
        for k in range(26): x,y=r.uniform(90,900),r.uniform(210,780);form(c,[(x,y),(x+r.uniform(30,120),y+r.uniform(-30,30)),(x+r.uniform(20,90),y+r.uniform(10,50))],HV,.35)
        c.save();c.clipRect(skia.Rect.MakeXYWH(76,196,KW-152,600));c.translate(500,520);c.rotate([-18,14,-6][i%3]);c.scale(1.18,1.18) if i!=2 else c.scale(.8,.8);(None if tom else froe_(c,0,(.02,.40,1.) if i==0 else (.45,.50,.58)));c.restore();rekt(c,76,196,KW-152,600,(.05,.22,.55),1,0,9);tk(c,'Basis · Springer over, hvor isen er tyndest',500,850,'inter6',34,(.2,.25,.33))
        fnug(c,140,956,38,BL);tk(c,an,210,984,'fred',84,SO,just=-1);tk(c,sk,900,984,'fred',92,SO,just=1);tk(c,'Rammer aldrig Benny Jamz.',210,1040,'inter6',38,(.2,.25,.33),just=-1);lin_(c,86,1090,914,1090,(.3,.4,.55),4);tk(c,'svaghed',200,1148,'inter6',36,(.2,.25,.33));fnug(c,160,1216,34,BL);tk(c,'×2',240,1234,'fred',60,SO);tk(c,'flugt',500,1148,'inter6',36,(.2,.25,.33));tk(c,'HVER GANG',500,1232,'fred',56,SO);tk(c,'form',790,1148,'inter6',36,(.2,.25,.33));tk(c,'DÅRLIG',790,1232,'fred',56,SO);tk(c,'FRØSPORT 1/999',500,1316,'inter6',34,(.2,.25,.33))
    return kort(f,seed=161+i,slid=.4)
# ---------- skejs ----------
SEW,SEH=1500,730
@C
def seddel():
    """egen fantasiseddel (ikke en rigtig): 1000 kolde"""
    w,h=SEW,SEH;b=(.02,.16,.46)
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,w,0,[(.86,.93,.99),(.70,.84,.98),(.90,.95,1.)]));guil(c,20,20,w-40,h-40,(.05,.30,.75),.42,40,11,2.2)
        for i in range(26): c.save();c.translate(960,365);c.rotate(i*180/26);c.drawOval(skia.Rect.MakeLTRB(-300,-110,300,110),P_((.05,.30,.75),.45,2.2));c.restore()
        c.save();q=skia.Path();q.addOval(skia.Rect.MakeXYWH(120,60,470,610));c.clipPath(q,skia.ClipOp.kIntersect,True);rekt(c,100,40,520,660,(.80,.90,.98));p=P_(b,.55,2.4)
        for i in range(90): c.drawLine(100,40+i*7.4,620,40+i*7.4,p)
        sbil(c,bil('koldt',.8,0,.86),356,420,w=520);c.restore();c.drawOval(skia.Rect.MakeXYWH(120,60,470,610),P_(b,1,8));tk(c,'1000',960,470,'bask',250,b);tk(c,'KOLDE KRONER',960,560,'bask',60,b,sp=.08);tk(c,'BOC BANK',960,150,'bask',58,b,sp=.2);tk(c,'1000',1390,120,'bask',70,b);tk(c,'1000',680,690,'bask',58,b);rekt(c,1370,170,64,500,IS);fnug(c,1402,420,60,HV);rekt(c,14,14,w-28,h-28,b,1,0,5)
    return kort(f,w,h,6,seed=171,slid=.1)
@C
def haevekort():
    w,h=1400,880
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,w,h,[(.0,.22,.72),(.0,.40,1.),(.0,.16,.55)]));guil(c,0,0,w,h,HV,.16,40,14,3);tk(c,'HÆVEKORT',70,190,'sofia',170,HV,just=-1);rekt(c,80,300,200,154,(.80,.83,.87),1,26)
        for u in(0,1,2): lin_(c,110+70*u,300,110+70*u,454,(.40,.43,.48),4);lin_(c,80,328+48*u,280,328+48*u,(.40,.43,.48),4)
        tk(c,'BENNY JAMZ',72,790,'mono',96,HV,just=-1);tk(c,'GRÆNSE: INGEN',76,640,'barlow',62,IS,just=-1,sp=.06);boc(c,1220,170,90,HV)
    return kort(f,w,h,60,seed=172,slid=.25)
@C
def automat():
    """front paa en haeveautomat: kortsprække og seddelsprække"""
    w,h=1500,1000
    def f(c):
        fyld(c,0,0,w,h,grad(0,0,0,h,[(.30,.33,.38),(.14,.155,.18)]));raster(c,0,0,w,h,(1,1,1),.03,10);rekt(c,120,90,620,470,(.02,.03,.04),1,18);fyld(c,140,110,580,430,grad(0,110,0,540,[(.02,.22,.62),(.01,.09,.28)]),10);tk(c,'HVOR MEGET?',430,210,'tech',80,HV);tk(c,'100',220,320,'tech',60,IS,.6);tk(c,'500',220,400,'tech',60,IS,.6);rekt(c,320,256,370,230,HV,1,10);tk(c,'FLER\'',505,360,'tech',104,(.0,.1,.4));tk(c,'SKEJS',505,456,'tech',104,(.0,.1,.4));rekt(c,840,130,560,120,(.05,.055,.065),1,30);rekt(c,880,180,480,18,(0,0,0));tk(c,'KORT',1120,310,'barlow',60,(.75,.78,.82),sp=.2)
        for i in range(12): rekt(c,900+(i%3)*150,340+(i//3)*66,126,54,(.70,.73,.78),1,10)
        rekt(c,60,690,w-120,190,(.04,.045,.055),1,40);rekt(c,110,760,w-220,46,(0,0,0),1,20);tk(c,'SEDLER',w/2,742,'barlow',50,(.55,.58,.63),sp=.4)
    return kort(f,w,h,0,seed=173,slid=0,kant=False,mg=0)
# ---------- taktik + roedt kort ----------
TAW,TAH=1100,1500
@C
def taktik():
    w,h=TAW,TAH
    def f(c):
        rekt(c,0,0,w,h,(.955,.965,.975));b=(.25,.45,.80);rekt(c,40,130,w-80,h-180,b,1,150,8);lin_(c,40,810,w-40,810,(.70,.10,.12) if 0 else SO,10);lin_(c,40,520,w-40,520,BL,14);lin_(c,40,1100,w-40,1100,BL,14)
        for x,y in((300,320),(800,320),(300,1300),(800,1300),(550,810)): cirk(c,x,y,120,b,1,7);cirk(c,x,y,13,b)
        for y in(190,1392): rekt(c,480,y,140,48,b,1,0,6)
        tk(c,'TAKTIKKORT',60,104,'sofia',104,SO,just=-1);tk(c,'PLAN: TACKLE BENNY',w-60,94,'marker',42,(.1,.12,.16),just=1,maxw=460)
    return kort(f,w,h,40,seed=181,slid=.4)
@C
def kryds():
    return tegn(240,240,lambda c:(lin_(c,42,48,198,196,(.04,.05,.07),30,1,True),lin_(c,200,40,44,200,(.04,.05,.07),30,1,True)))
@C
def brikrund():
    def f(c): c.translate(160,160);cirk(c,0,0,150,HV);c.save();q=skia.Path();q.addCircle(0,0,132);c.clipPath(q,skia.ClipOp.kIntersect,True);fyld(c,-140,-140,280,280,grad(0,-140,0,140,[(.0,.40,1.),(.0,.16,.55)]));sbil(c,bil('1010',.82),0,80,w=330);c.restore();cirk(c,0,0,141,BL,1,17)
    return tegn(320,320,f)
@C
def roedt(tekst_=False):
    def f(c):
        fyld(c,0,0,KW,KH,grad(0,0,KW,KH,[(.93,.04,.06),(.80,.0,.03)]))
        if tekst_:
            for i,(a,b) in enumerate((('UDVIST','DE ANDRE'),('GRUND','TACKLING PÅ NR. 1'),('STRAF','HELE SÆSONEN'))): y=690+i*132;tk(c,a,340,y,'barlow',27,(1,.80,.80),just=-1,sp=.12);tk(c,b,340,y+66,'sofia',72,HV,just=-1,maxw=350);lin_(c,340,y+84,690,y+84,(1,.75,.75),2.4,.7)
    return kort(f,r=50,seed=191,slid=.25,papir=1.0)
@C
def dommer():
    """dommerens arm i stribet troeje og sort handske"""
    w,h=900,1700
    def f(c):
        arm=[(300,620),(620,620),(760,1700),(170,1700)];c.save();c.clipPath(sti(arm),skia.ClipOp.kIntersect,True);rekt(c,0,600,w,1100,HV)
        for i in range(8): form(c,[(200+i*92,600),(246+i*92,600),(300+(i-2.6)*130,1700),(236+(i-2.6)*130,1700)],(.03,.035,.045))
        fyld(c,100,600,700,1100,grad(160,0,780,0,[(0,0,0,.65),(0,0,0,0),(0,0,0,0),(0,0,0,.6)],[0,.3,.6,1]));c.restore();rekt(c,280,560,360,110,(.05,.055,.065),1,34);rekt(c,280,560,360,22,(.35,.38,.42),.6,10);g=(.045,.05,.06);rekt(c,280,250,360,350,g,1,90)
        form(c,[(300,470),(180,400,170,250,230,190),(290,180,330,260,360,330),(400,480)],g);form(c,[(196,330),(190,250,230,206,262,214)],(.40,.44,.49),.8,9,False,True)
        for i in range(4): x=330+i*84;rekt(c,x,160+abs(i-1.4)*20,74,300,g,1,37);rekt(c,x+10,176+abs(i-1.4)*20,12,220,(.38,.42,.47),.55,6)
    t=tegn(w,h,f);t.kh,t.kw,t.mg=h,w,0;return t
# ---------- groen Ford ----------
def ford_(c,lys=0.,f=(.015,.36,.17)):
    """civil stationcar fra siden, front til hoejre, 1200 x 440"""
    b=[(66,318),(48,300),(44,238),(58,186),(92,118,130,84),(170,66,240,62),(560,56),(640,58,700,96,800,166),(960,178,1062,206,1102,248),(1116,276,1110,318,1086,326),(1024,330),(1020,232,836,232,832,330),(352,332),(348,234,164,234,160,330)];p=skia.Paint(AntiAlias=True);q=sti(b);s=P_((0,0,0),.55);s.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14));c.drawOval(skia.Rect.MakeLTRB(50,366,1110,420),s);cirk(c,256,330,92,(.01,.012,.015));cirk(c,926,330,92,(.01,.012,.015));p.setShader(grad(0,50,0,340,[[min(1,v*1.7+.10) for v in f],f,[v*.55 for v in f],[v*.30 for v in f]],[0,.42,.75,1]));c.drawPath(q,p);form(c,[(58,190),(400,176),(800,184),(1080,232)],[min(1,v*1.8+.16) for v in f],.85,6,False)
    g=skia.Paint(AntiAlias=True);g.setShader(grad(0,70,0,176,[(.30,.38,.45),(.05,.07,.09)]))
    for P in([(112,166),(140,104,176,88,250,84),(322,82),(322,168)],[(338,168),(338,82),(530,78),(530,168)],[(546,168),(546,78),(600,78,650,90,742,168)]): c.drawPath(sti(P),g)
    for x in(330,538): lin_(c,x,80,x,300,(0,.05,.02),4,.7)
    form(c,[(760,170),(752,300)],(0,.05,.02),.6,4,False);rekt(c,430,200,70,14,[v*.4 for v in f],1,7);rekt(c,640,200,70,14,[v*.4 for v in f],1,7);form(c,[(1010,214),(1090,240),(1096,262),(1030,250)],(.92,.97,1.));form(c,[(48,190),(80,186),(74,250),(46,250)],(.75,.04,.05));form(c,[(740,150),(790,140),(796,166),(752,170)],[v*.8 for v in f])
    c.save();c.translate(1052,284);c.scale(1,.44);cirk(c,0,0,34,(.02,.14,.50));cirk(c,0,0,34,(.85,.9,.95),1,5);c.restore();tk(c,'Ford',1052,291,'dafoe',25,HV);c.save();c.translate(560,266);c.scale(1,.42);cirk(c,0,0,66,(.02,.14,.50));cirk(c,0,0,62,(.88,.92,.96),1,7);c.restore();tk(c,'Ford',560,280,'dafoe',46,HV)
    for x in(256,926):
        cirk(c,x,336,76,(.035,.04,.045));cirk(c,x,336,52,(.55,.60,.66));cirk(c,x,336,46,(.16,.18,.20))
        for k in range(10): a=k*math.pi/5+.2;lin_(c,x+math.cos(a)*10,336+math.sin(a)*10,x+math.cos(a)*48,336+math.sin(a)*48,(.68,.73,.79),9)
        cirk(c,x,336,13,(.75,.8,.86))
    rekt(c,612,36,64,26,(.05,.30,1.) if not lys else (.55,.80,1.),1,10);rekt(c,606,58,76,9,(.02,.02,.03))
@C
def ford(lys=0): return tegn(1200,440,lambda c:ford_(c,lys))
@C
def ford_kort():
    def b(c):
        fyld(c,60,206,880,640,grad(0,206,0,846,[(.10,.12,.15),(.34,.38,.43),(.16,.18,.21)],[0,.62,1]))
        for i in range(8): x=80+i*118;hh=[230,310,190,270,340,210,290,240][i];rekt(c,x,640-hh,100,hh,(.07,.08,.10));[rekt(c,x+14+(k%3)*28,660-hh+(k//3)*44,16,22,(.85,.90,.95),.55 if (i*7+k*5)%4 else .08) for k in range(12)]
        rekt(c,60,640,880,206,(.13,.145,.165));lin_(c,60,742,940,742,(.85,.88,.92),10,.8,streg=(80,50))
    return kort(kvartet_f('2B','PANSER',[('BIL','FORD'),('FARVE','GRØN'),('TOPFART','FOR LAV'),('FANGET I DAG','0')],b),seed=201,slid=.5)
# ---------- fartfoto og bladrebog ----------
def bagfra(c,x,y,s,lys=1.):
    """sort bil bagfra"""
    c.save();c.translate(x,y);c.scale(s,s);p=P_((0,0,0),.5);p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10));c.drawOval(skia.Rect.MakeLTRB(-190,-14,190,26),p);rekt(c,-168,-46,62,60,(.02,.02,.025),1,12);rekt(c,106,-46,62,60,(.02,.02,.025),1,12);form(c,[(-180,-22),(-186,-110),(-160,-150),(-118,-236),(-90,-250,0,-256),(90,-250,118,-236),(160,-150),(186,-110),(180,-22)],(.045,.05,.06));form(c,[(-128,-156),(-98,-226),(98,-226),(128,-156)],(.30,.36,.43));form(c,[(-128,-156),(-98,-226),(-20,-226),(-70,-156)],(.55,.62,.70),.6);rekt(c,-178,-134,92,26,(1,.10,.10) if lys else (.3,.0,.0),1,8);rekt(c,86,-134,92,26,(1,.10,.10) if lys else (.3,.0,.0),1,8);rekt(c,-62,-88,124,34,HV,1,4);tk(c,'BOC 1',0,-61,'archivo',28,SO);rekt(c,-150,-40,300,10,(.18,.2,.23));c.restore()
@C
def bladkort(i,n=16):
    """side i i bladrebogen: bilen koerer vaek"""
    w,h=1300,950;k=i/(n-1)
    def f(c):
        rekt(c,0,0,w,h,(.965,.97,.975));hy=360;p=P_(SO,1,7)
        form(c,[(0,h),(w*.5-14,hy),(w*.5+14,hy),(w,h)],(.80,.825,.85));form(c,[(0,h),(w*.5-14,hy)],SO,1,7,False);form(c,[(w,h),(w*.5+14,hy)],SO,1,7,False);lin_(c,0,hy,w,hy,SO,6)
        for j in range(9):
            z=((j+i*.55)%9)/9;z=z**2.4;z2=min(1,z*1.35+.004);y0,y1=hy+(h-hy)*z,hy+(h-hy)*z2;b0,b1=3+34*z,3+34*z2;form(c,[(w/2-b0/2,y0),(w/2+b0/2,y0),(w/2+b1/2,y1),(w/2-b1/2,y1)],SO)
        for j in range(5):
            z=((j+i*.55)%5)/5;z=z**2.2
            for s in(-1,1): x=w/2+s*(50+z*760);y=hy+(h-hy)*z*.92;H_=40+330*z;lin_(c,x,y,x,y-H_,SO,3+9*z);cirk(c,x,y-H_,5+16*z,SO)
        s=1.55*(.055+.945*(1-k)**2.3);bagfra(c,w/2+math.sin(i*.8)*10*(1-k),hy+26+(h-hy-90)*(1-k)**2.1,s);tk(c,str(i+1),w-60,64,'cour',46,(.4,.43,.48),just=1)
    return kort(f,w,h,22,seed=211+i%5,slid=.3)
@C
def fartfoto():
    w,h=1300,1000
    def f(c):
        rekt(c,0,0,w,h,HV);fyld(c,40,40,w-80,h-210,grad(0,40,0,h-170,[(.18,.20,.22),(.55,.58,.61),(.36,.38,.41)],[0,.55,1]));c.save();c.clipRect(skia.Rect.MakeXYWH(40,40,w-80,h-210));form(c,[(40,h),(560,360),(740,360),(w-40,h)],(.27,.285,.30));r=np.random.default_rng(6)
        for i in range(120): y=r.uniform(380,800);x=r.uniform(40,1200);lin_(c,x,y,x+r.uniform(120,520),y,HV,r.uniform(1,5),r.uniform(.05,.35))
        for y in(560,592): fyld(c,300,y,960,13,grad(300,0,1260,0,[(1,.2,.2,0),(1,.15,.12,.95)]))
        form(c,[(1140,430),(1270,430),(1270,690),(1120,690),(1104,560)],(.03,.035,.04));rekt(c,1118,548,60,60,(1,.12,.10),1,10);c.restore();tk(c,'FARTKONTROL',60,h-92,'tech',70,SO,just=-1);tk(c,'A7  ·  214 KM/T',60,h-28,'tech',56,(.25,.28,.32),just=-1);tk(c,'FØRER:',w-60,h-92,'tech',56,(.25,.28,.32),just=1);tk(c,'FOR HURTIG',w-60,h-28,'tech',70,BL,just=1)
    return kort(f,w,h,10,seed=221,slid=.3)
# ---------- landkort ----------
LKW,LKH=1500,2900;LY0,LY1=55.62,51.98
def kpr(lo,la): s=(LKH)/(LY0-LY1);return LKW/2+(lo-9.86)*s*math.cos(math.radians(53.8)),(LY0-la)*s
RUTE=[(9.47,55.62),(9.44,55.49),(9.40,55.25),(9.36,55.05),(9.345,54.83),(9.38,54.76),(9.50,54.52),(9.62,54.35),(9.80,54.20),(9.93,54.07),(9.95,53.85),(9.93,53.68),(9.95,53.55),(9.98,53.40),(9.93,53.20),(9.86,52.99),(9.78,52.75),(9.80,52.55),(9.75,52.37),(9.82,52.10),(9.85,51.98)]
@functools.lru_cache(None)
def rutepkt(n=400):
    P=np.array([kpr(*p) for p in RUTE]);from scipy.interpolate import PchipInterpolator;d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,d[-1],n);return np.stack([PchipInterpolator(d,P[:,0])(u),PchipInterpolator(d,P[:,1])(u)],1)
@C
def landkort():
    w,h=LKW,LKH
    def f(c):
        rekt(c,0,0,w,h,(.60,.80,.98));land(c,GEO['Germany'],kpr,(.93,.945,.955));land(c,GEO['Denmark'],kpr,(.985,.99,.995));land(c,GEO['Germany'],kpr,(.35,.52,.72),1,4);land(c,GEO['Denmark'],kpr,(.35,.52,.72),1,4);r=np.random.default_rng(8)
        for V in([(8.0,53.55),(8.8,53.08),(9.73,52.37)],[(8.80,53.08),(9.6,53.3),(9.99,53.55),(10.69,53.87)],[(9.99,53.55),(10.9,53.3),(11.6,53.4)],[(9.93,54.07),(10.14,54.32)],[(9.73,52.37),(10.52,52.27),(11.7,52.2)],[(9.73,52.37),(8.9,52.2),(8.0,52.2)],[(9.43,54.79),(8.9,54.6),(8.75,54.3),(9.1,54.0),(9.6,53.75)],[(9.47,55.49),(8.45,55.47)]): P=[kpr(*p) for p in V];form(c,P,(.55,.58,.63),1,13,False,True);form(c,P,(1,1,1),1,7,False,True)
        for i in range(70):                                                                        # smaaveje
            x,y=r.uniform(0,w),r.uniform(0,h);a=r.uniform(0,6.3);P=[(x,y)]
            for k in range(r.integers(3,8)): a+=r.normal(0,.5);x+=math.cos(a)*60;y+=math.sin(a)*60;P.append((x,y))
            form(c,P,(.74,.77,.81),.8,4,False,True)
        P=[kpr(*p) for p in((9.0,53.86),(9.4,53.70),(9.75,53.55),(9.99,53.53),(10.3,53.42),(10.7,53.36),(11.2,53.15),(11.6,53.0))];form(c,P,(.45,.70,.95),1,20,False,True);Q=[tuple(p) for p in rutepkt()[::8]];form(c,Q,(.02,.14,.46),1,30,False,True);form(c,Q,(.10,.45,1.),1,20,False,True)
        P=[kpr(*p) for p in((8.60,54.90),(8.9,54.90),(9.2,54.84),(9.345,54.83),(9.42,54.83),(9.6,54.86),(9.8,54.83))];form(c,P,(.06,.07,.09),.28,40,False,True);p=P_((.05,.06,.08),1,13);p.setPathEffect(skia.DashPathEffect.Make([40,16,8,16],0));c.drawPath(sti(P,False),p)
        tk(c,'DANMARK',330,kpr(9,54.98)[1],'barlow',78,(.35,.40,.48),sp=.25,just=-1);tk(c,'TYSKLAND',330,kpr(9,54.70)[1],'barlow',78,(.35,.40,.48),sp=.25,just=-1)
        for n,lo,la,s,j in(('Kolding',9.47,55.49,52,-1),('Aabenraa',9.42,55.04,46,-1),('Flensborg',9.43,54.78,50,-1),('Kiel',10.14,54.32,56,-1),('Lübeck',10.69,53.87,52,-1),('Bremen',8.80,53.08,60,1),('Soltau',9.84,52.99,44,-1),('Braunschweig',10.52,52.27,48,-1)): x,y=kpr(lo,la);cirk(c,x,y,13,(1,1,1));cirk(c,x,y,13,(.05,.06,.08),1,6);tk(c,n,x+26*(-j),y+17,'inter6',s,(.08,.09,.11),just=j)
        for n,lo,la in(('HAMBORG',9.99,53.55),('HANNOVER',9.73,52.37)): x,y=kpr(lo,la);form(c,[(x-90,y-20),(x-30,y-80),(x+60,y-64),(x+100,y+10),(x+30,y+76),(x-70,y+56)],(.78,.72,.60) if 0 else (.72,.77,.84));cirk(c,x,y,22,(1,1,1));cirk(c,x,y,22,(.05,.06,.08),1,9);tk(c,n,x+118,y+34,'archivo',88,(.03,.04,.05),just=-1)
        for la in(54.45,53.25,52.68):
            i=int(np.argmin(np.abs(rutepkt()[:,1]-kpr(0,la)[1])));x,y=rutepkt()[i];form(c,[(x-62,y-30),(x-34,y-44),(x+34,y-44),(x+62,y-30),(x+50,y+44),(x-50,y+44)],(1,1,1));form(c,[(x-54,y-25),(x-31,y-36),(x+31,y-36),(x+54,y-25),(x+43,y+36),(x-43,y+36)],(.02,.22,.68));tk(c,'A7',x,y+26,'archivo',58,(1,1,1))
        for i in range(1,5): c.drawLine(w*i/5,0,w*i/5,h,P_((.3,.4,.55),.22,2))
        for i in range(1,9): c.drawLine(0,h*i/9,w,h*i/9,P_((.3,.4,.55),.22,2))
        for i,q in enumerate('ABCDE'): tk(c,q,w*(i+.5)/5,60,'inter6',44,(.2,.3,.45),.7)
    t=kort(f,w,h,0,seed=231,slid=.15,mg=0);a=t.m[0]                                                # folder: hvert felt har sit eget lys, knaek er slidt hvide
    for i in range(6): y0,y1=int(h*i/6),int(h*(i+1)/6);k=np.linspace(-1,1,y1-y0)[:,None,None];a[y0:y1,:,:3]*=1+(.075*(1 if i%2 else -1)*k)
    for i in range(2): x0,x1=int(w*i/2),int(w*(i+1)/2);k=np.linspace(-1,1,x1-x0)[None,:,None];a[:,x0:x1,:3]*=1+(.06*(1 if i%2 else -1)*k)
    sl=_til(stoej(1024,30,95,3),h,w)
    for i in range(1,6): y=int(h*i/6);m=np.exp(-((np.arange(h)-y)/2.2)**2)[:,None]*np.clip(sl*1.8-.35,0,1);a[...,:3]=a[...,:3]*(1-m[...,None]*.8)+m[...,None]*.62
    x=w//2;m=np.exp(-((np.arange(w)-x)/2.2)**2)[None,:]*np.clip(sl*1.8-.35,0,1);a[...,:3]=a[...,:3]*(1-m[...,None]*.8)+m[...,None]*.62;u=Tx(a);u.kh,u.kw,u.mg=h,w,0;return u
@C
def vejskilt(t='Hannover',km='150 km'):
    w,h=900,300
    def f(c): rekt(c,0,0,w,h,HV,1,26);rekt(c,14,14,w-28,h-28,(.0,.19,.60),1,20);tk(c,t,60,178,'inter6',124,HV,just=-1,maxw=500);tk(c,km,w-50,178,'inter6',92,HV,just=1,maxw=260);rekt(c,60,212,120,56,HV,1,8);tk(c,'A7',120,256,'archivo',46,(.0,.19,.60))
    return kort(f,w,h,26,seed=241,slid=.12)
MVW,MVH=1600,745
@C
def motorvej(n=0):
    """blaat motorvejsskilt uden tekst: sangteksten skrives ovenpaa. n=0: graenseskilt med ring af stjerner, 1/2: A7 og pil"""
    w,h=MVW,MVH
    def f(c):
        rekt(c,0,0,w,h,HV,1,46);fyld_=grad(0,0,0,h,[(.0,.20,.64),(.0,.12,.46)]);p=skia.Paint(AntiAlias=True,Shader=fyld_) if isinstance(fyld_,skia.Shader) else P_((.0,.16,.55));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(20,20,w-40,h-40),32,32),p)
        if n==0:
            for i in range(12): a=math.radians(i*30);x,y=w/2+math.cos(a)*300,h/2+math.sin(a)*300;form(c,[(x+(34 if j%2==0 else 14)*math.sin(j*math.pi/5),y-(34 if j%2==0 else 14)*math.cos(j*math.pi/5)) for j in range(10)],HV,.26)
        else:
            x,y=190,155;form(c,[(x-104,y-50),(x-58,y-74),(x+58,y-74),(x+104,y-50),(x+84,y+74),(x-84,y+74)],HV);form(c,[(x-90,y-42),(x-53,y-60),(x+53,y-60),(x+90,y-42),(x+72,y+60),(x-72,y+60)],(.0,.15,.54));tk(c,'A7',x,y+36,'archivo',92,HV)
            x,y=1410,155;form(c,[(x,y-78),(x+70,y-4),(x+36,y+14),(x+18,y-6),(x+18,y+78),(x-18,y+78),(x-18,y-6),(x-36,y+14),(x-70,y-4)],HV)
    return kort(f,w,h,46,seed=245+n,slid=.14)
@C
def bil_op():
    """lille sort bil set oppefra, naesen nedad"""
    def f(c):
        c.translate(120,200);form(c,[(-60,-150),(-74,-120,-74,110),(-68,160,-40,176,0,178),(40,176,68,160,74,110),(74,-120,60,-150),(0,-166)],(.03,.035,.045));form(c,[(-60,-150),(-74,-120,-74,110),(-68,160,-40,176,0,178),(40,176,68,160,74,110),(74,-120,60,-150),(0,-166)],(.55,.60,.67),.8,5);form(c,[(-56,64),(-48,20,48,20),(56,64),(0,78)],(.45,.58,.70));form(c,[(-52,-96),(-46,-70,46,-70),(52,-96),(0,-110)],(.35,.45,.55));rekt(c,-48,-62,96,78,(.08,.09,.11),1,14);tk(c,'BOC',0,2,'archivo',34,HV)
        for s in(-1,1): c.drawOval(skia.Rect.MakeXYWH(s*46-17,146,34,20),P_((.95,.98,1.)));rekt(c,s*46-17,-152,34,12,(1,.08,.08),1,4)
    return tegn(240,400,f)
# ---------- outro ----------
def hjerte(c,x,y,r,f):
    form(c,[(x,y+r*.92),(x-r*1.35,y+r*.05,x-r*.95,y-r*.95,x-r*.38,y-r*.72),(x-r*.14,y-r*.62,x,y-r*.30),(x+r*.14,y-r*.62,x+r*.38,y-r*.72),(x+r*.95,y-r*.95,x+r*1.35,y+r*.05,x,y+r*.92)],f)
@C
def like():
    def f(c):
        rekt(c,0,0,KW,KH,HV);tk(c,'LIKE',500,360,'sofia',360,SO);tk(c,'hvis den ramte',500,456,'inter6',78,(.25,.28,.33));hjerte(c,500,790,270,RD)
        for r in(0,180): c.save();c.rotate(r,500,700);tk(c,'A',112,1210,'bask',150,RD);hjerte(c,112,1280,54,RD);c.restore() if r==0 else c.restore()
    return kort(f,seed=251,slid=.3)
@C
def foelg():
    def f(c):
        fyld(c,0,0,KW,KH,grad(0,0,KW,KH,[(.0,.42,1.),(.0,.22,.75)]));guil(c,0,0,KW,KH,HV,.14,50,15,3);tk(c,'FØLG',500,360,'sofia',360,HV);tk(c,'for mere',500,456,'inter6',78,(.85,.93,1.));cirk(c,500,850,300,HV);c.save();q=skia.Path();q.addCircle(500,850,278);c.clipPath(q,skia.ClipOp.kIntersect,True);rekt(c,200,550,600,600,(.05,.12,.28));sbil(c,bil('koldt',.86),500,930,w=580);c.restore();cirk(c,752,1050,86,HV);cirk(c,752,1050,73,BL);lin_(c,712,1050,792,1050,HV,20,1,True);lin_(c,752,1010,752,1090,HV,20,1,True);tk(c,'MEDLEMSKORT',500,1290,'barlow',70,HV,sp=.2)
    return kort(f,seed=252,slid=.3)
@C
def skriv_():
    def f(c):
        rekt(c,0,0,KW,KH,(.97,.975,.98));rekt(c,30,30,KW-60,KH-60,BL,1,24,8);tk(c,'SKRIV',500,360,'sofia',360,SO);tk(c,'hvad du synes',500,456,'inter6',78,(.25,.28,.33));rekt(c,720,560,200,250,(.84,.90,.96));rekt(c,720,560,200,250,SO,1,0,4);sbil(c,bil('kenny',.9),820,696,w=184);tk(c,'POSTKORT',90,660,'barlow',70,BL,just=-1,sp=.12)
        for i in range(4): lin_(c,90,880+i*124,910,880+i*124,(.45,.5,.56),4)
        for i,t in enumerate(('Og ønsk','det næste','nummer ...')): tk(c,t,110,862+i*124,'caveat',130,(.02,.10,.36),just=-1,maxw=780)
    return kort(f,seed=253,slid=.3)
# ---------- smaating ----------
def som(t):
    """giv en tegning maal som et kort"""
    if not hasattr(t,'kh'): t.kh,t.kw,t.mg=t.h,t.w,0
    return t
@C
def klods():
    w,h=360,1500
    def f(c):
        rekt(c,0,0,w,h,(.90,.92,.94))
        for i in range(-2,14): form(c,[(0,i*150+90),(w,i*150-90),(w,i*150-15),(0,i*150+165)],(.03,.035,.045))
        for y in(70,h-70): cirk(c,w/2,y,30,(.40,.43,.47));cirk(c,w/2,y,18,(.12,.13,.15))
    return kort(f,w,h,26,seed=7,slid=1.6,mg=8)
@C
def tang():
    """klippetang i staal, set oppefra"""
    def f(c):
        fyld(c,0,60,470,92,grad(0,60,0,152,[(.86,.90,.95),(.42,.46,.52),(.70,.75,.80)]),40);fyld(c,0,248,470,92,grad(0,248,0,340,[(.70,.75,.80),(.36,.40,.46),(.62,.67,.73)]),40);fyld(c,0,40,190,320,grad(0,40,190,40,[(.20,.22,.26),(.60,.65,.72)]),50);fyld(c,360,110,110,180,grad(360,0,470,0,[(.55,.60,.66),(.92,.95,.98)]),20);cirk(c,95,200,42,(.30,.33,.38));cirk(c,95,200,24,(.75,.8,.86))
    return som(tegn(480,400,f))
@C
def halvmaane(): return som(tegn(140,140,lambda c:cirk(c,70,70,62,(.90,.925,.95))))
@C
def tommel():
    def f(c):
        c.translate(200,200);cirk(c,0,0,190,HV);cirk(c,0,0,170,SO);form(c,[(-96,-70),(-40,-70),(-40,42),(-96,42)],HV);form(c,[(-26,-72),(30,-84,78,-80),(104,-74,100,-48),(120,-34,106,-14),(120,6,100,22),(104,46,74,46),(26,46),(44,120,18,132),(-8,136,-12,104),(-16,66,-26,42)],HV)
    return som(tegn(400,400,f))
@C
def flysilhuet():
    def f(c): c.translate(500,500);form(c,[(0,-470),(46,-420,46,-330),(46,-150),(470,120),(470,190),(46,90),(36,330),(170,430),(170,480),(0,440),(-170,480),(-170,430),(-36,330),(-46,90),(-470,190),(-470,120),(-46,-150),(-46,-330),(-46,-420,0,-470)],(1,1,1))
    return tegn(1000,1000,f)
@C
def notering(): return som(tegn(200,240,lambda c:(cirk(c,56,190,38,(1,1,1)),lin_(c,88,190,88,40,(1,1,1),14),form(c,[(82,30),(170,60,150,130),(140,80,82,76)],(1,1,1)))))
@C
def mosaikbillede(n='koldt',w_=1640,y=1880,F=((.10,.44,1.),(.02,.16,.50),(.0,.03,.12)),g=.80):
    w,h=1588,2822
    def f(c):
        fyld(c,0,0,w,h,rgrad(w/2,1650,1800,list(F),[0,.5,1]))
        for i in range(24): c.save();c.translate(w/2,1750);c.rotate(i*15);form(c,[(0,0),(-120,-3200),(120,-3200)],(.55,.80,1.),.09);c.restore()
        r=np.random.default_rng(2);[fnug(c,r.uniform(0,w),r.uniform(0,h),r.uniform(20,70),HV,r.uniform(.15,.5)) for _ in range(46)];sbil(c,bil(n,g,0,.86,rim=.25),w/2,y,w=w_)
    S=skia.Surface(w,h);f(S.getCanvas());return S.makeImageSnapshot().withDefaultMipmaps()
@C
def kegle():
    def f(c): c.translate(220,220);cirk(c,0,0,214,(.17,.19,.23));cirk(c,0,0,214,(.03,.035,.045),1,16);cirk(c,0,0,150,(1,1,1),.05,5);cirk(c,0,0,92,(.42,.47,.54));cirk(c,0,0,92,(.75,.8,.86),.5,3);cirk(c,-26,-28,30,(.85,.9,.95),.6)
    return som(tegn(440,440,f))
@C
def stjerneskud():
    def f(c): form(c,[(40,100),(1500,84),(1560,60),(1600,100),(1560,140),(1500,116)],(.75,.90,1.),.0);fyld(c,0,60,1500,80,grad(0,0,1500,0,[(.5,.8,1.,0),(.8,.93,1.,.9)]),40);stjerne(c,1500,100,96,(1,1,1),1.,5,.42)
    return som(tegn(1640,200,f))
if __name__=='__main__':
    import sys,time
    G=dict(pakke=pakke,rating=rating,liga=liga,lykke=lykke,lykke_bag=lykke_bag,braet=braet,racer=racertx,stop0=lambda:stopkort(0),stop1=lambda:stopkort(1),stop2=lambda:stopkort(2),mfor=musik_for,mind0=lambda:musik_ind(0),mind1=lambda:musik_ind(1),kabine=kabine,boarding=boarding,folie=folie_ord,vejr=vejrkort,sol=lambda:ikon('sol'),betal=betalingskort,term=terminal,shorts=shorts,had=hadekort,froe0=froe,froe1=lambda:froe(1),fk0=froekort,fk1=lambda:froekort(1),seddel=seddel,haeve=haevekort,automat=automat,taktik=taktik,brik=brikrund,roedt=roedt,dommer=dommer,ford=ford,fordkort=ford_kort,blad0=lambda:bladkort(2),blad1=lambda:bladkort(9),foto=fartfoto,landkort=landkort,skilt=vejskilt,bilop=bil_op,like=like,foelg=foelg,skriv=skriv_)
    V=sys.argv[2].split(',') if len(sys.argv)>2 else list(G);R=[]
    for n in V:
        t0=time.time();x=G[n]();a=x.m[min(1,len(x.m)-1)];bg=np.full(a.shape[:2]+(3,),.05,np.float32);b=bg*(1-a[...,3:])+a[...,:3];b=(np.clip(b,0,1)**(1/2.2)*255).astype(np.uint8)[:,:,::-1];s=min(390/b.shape[1],520/b.shape[0]);b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);z=np.full((540,400,3),60,np.uint8);z[10:10+b.shape[0],5:5+b.shape[1]]=b;R.append(z);print(n,round(time.time()-t0,2),end=' ')
    while len(R)%8: R.append(np.full((540,400,3),60,np.uint8))
    cv2.imwrite(K+'st/'+(sys.argv[1] if len(sys.argv)>1 else 'art2.jpg'),np.vstack([np.hstack(R[i:i+8]) for i in range(0,len(R),8)]),[1,88])

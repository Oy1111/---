from hjaelp import *
from grund import _mk,_korn
from scene import _YX
from scA import t_
LAMPE=(1.55,1.06,.60)
class S9(Sc):
    """Fuck det, det' lige meget, jeg har det SUPER: posen fra supermarkedet fyldes med vind og flyver op i linsen"""
    a,b=18.45,21.45;lys='skum';gren=.45;grens=3;EV=[(18.65,14),(18.97,12),(19.67,8),(20.35,28),(20.89,12)];jl=.12;eks=1.1;kontakt=.5
    def lysm(s,t): return ((1.05,.70,.50),(.26,.29,.42))
    def kam(s,t): dx,dy=rys(t,s.EV);return kam(540,960,1.05-.05*ud3((t-18.5)/.7)+.06*puls(t,20.35,.18),.06-.045*(t-18.5),dx,dy)
    def byg(s):
        t=t_(8);s.pl=Plade(jord('pavement_04',1800,2600,1500,1.45,(1.0,.98,.96),seed=21,plet=.3),-360,-340)
        s.ORD=linje([("FUCK",t(0)),("DET,",t(1))],372,215,mb=840,stil='spray',col=(.93,.25,.015),v=0)+linje([("DET'",t(2)),("LIGE",t(3)),("MEGET,",t(4))],566,128,mb=860)+linje([("JEG",t(5)),("HAR",t(6)),("DET",t(7))],716,128,mb=760)
        s.ORD.append(Ord("(JAJA)",815,1395,104,t(9),v=-.12,stil='spray',col=(.93,.25,.015)));B=Blade(1000,s.rng,(-300,-300,1380,2220),st=(110,185));s.dæk(B,s.ORD,pad=8);s.ramme(B,-10,-1e4,1090,1560)
        gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>t(0)]=(1200,-3900);s.mu=Mund(s,[(w.t0,w.x,w.y+40,2400+w.h*7) for w in s.ORD]+[(20.12,540,1222,6500)],base=(330,1420),foelg=.12,ud=20.95)
        s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.95)+[(20.10,540,1222,460,4600,1100,.14)],gust=gu);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.4),col=((.05,.05,.05),(.5,.14,.02),(.8,.78,.72)) if w.stil=='spray' else ((.05,.05,.05),(.35,.31,.26),(.8,.78,.72))) for w in s.ORD]);s.pose=pose()
    def under(s,o,Mc,t): pass
    def oeverst(s,o,Mc,t): s.posen(o,Mc,t)
    def posen(s,o,Mc,t,op=0.,lys=1.):
        T=20.35;t0=20.08
        if t<t0: return
        q=(t-t0)/(T-t0)
        if q<1: e=ud3(q);x=540-900*(1-e);y=1222+700*(1-e);v=-.9*(1-e);k=.60+.40*e;z=30+340*math.sin(q*math.pi)
        else:
            u=t-T;x=540+10*math.sin(u*9);y=1222-14*math.sin(u*7);v=.05*math.sin(u*8)*1.;k=1.+.05*puls(t,T,.12)+.025*math.sin(u*13);z=30+40*u
            if t>20.92: h=t-20.92;k+=1.2*h+150*h**3.;x+=40*h;y-=1250*h;v+=.0;v+=.8*h*h;z=60+900*h
        p=pose()[int(t*15)%3];p.tegn(o,Mc,x,y-op,k*.86,v,z=min(z,900),lys=lys)
@functools.lru_cache(1)
def pose():
    """plastikpose med SUPER: laerred + kunstige folder som lys og skygge. tre udgaver, saa den blafrer"""
    U=[]
    for n in range(3):
        w,h=860,1000;f=Flade(w,h);P=skia.Path();P.moveTo(70,300);P.cubicTo(120,280,150,230,160,60);P.cubicTo(165,20,225,14,240,60);P.cubicTo(250,150,270,215,330,235);P.cubicTo(400,255,460,255,530,235);P.cubicTo(590,215,610,150,620,60);P.cubicTo(635,14,695,20,700,60);P.cubicTo(710,230,740,280,790,300);P.cubicTo(815,520,812,760,796,930);P.cubicTo(700,985,560,962,430,972);P.cubicTo(300,962,160,985,64,930);P.cubicTo(48,760,45,520,70,300);P.close()
        f.c.drawPath(P,pn((.90,.895,.87)));f.c.save();f.c.clipPath(P,True);rk(f.c,0,350,w,300,(.86,.150,.010));rk(f.c,0,336,w,8,(.86,.150,.010));rk(f.c,0,656,w,8,(.86,.150,.010));q=745/bred('SUPER','ark',1.);f.c.save();f.c.translate(w/2,618);f.c.scale(1,236/(cap('ark')*q));skriv(f.c,'SUPER',0,0,'ark',q,pn((.96,.955,.93)));f.c.restore();tx(f.c,'jeg har det',w/2,744,'let',46,(.05,.05,.05),True);tx(f.c,'– altid åbent, altid blæst –',w/2,800,'let',30,(.25,.25,.25),True);f.c.restore();a=f.arr()
        al=a[...,3];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);D=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5);puf=np.minimum(D/210,1)**.6*150
        def lang(sk,st,sd): q=stoej(int(h/st)+2,w,sk,sd,3);return cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC)
        # lange folder fra hankene og ned, faa og skarpe
        u=xx+.16*(yy-300)*np.sin(xx/w*math.pi*2)+46*(lang(260,1.,61+n)-.5);k1=np.abs(cv2.remap(lang(74,7.,31+n),u.astype(np.float32),yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)-.5);k2=np.abs(lang(210,1.4,41+n)-.5)
        z=puf-np.exp(-(k1/.055)**2)*7.5*np.minimum(D/50,1)-np.exp(-(k2/.05)**2)*9+(lang(150,1.6,51+n)-.5)*62;z=cv2.GaussianBlur(z,(0,0),2.6);gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3)/8;nn=np.sqrt(gx*gx+gy*gy+1);l=((-gx*SOLV[0]-gy*SOLV[1])+SOLV[2])/nn/SOLV[2];hv=np.clip((-gx*(-.36)-gy*(-.36)+.86)/nn,0,1);sp=hv**70
        a[...,:3]=a[...,:3]*np.clip(.52+.48*l,.22,1.35)[...,None]+al[...,None]*(np.clip(sp-.30,0,1)*.55)[...,None]
        k=Ark.__new__(Ark);k.m=_mk(a);b=np.pad(al,((50,50),(50,50)));q_=np.zeros(b.shape+(4,),np.float32);q_[...,3]=cv2.GaussianBlur(b,(0,0),7);k.s1=_mk(q_);q_=q_.copy();q_[...,3]=cv2.GaussianBlur(b,(0,0),20);k.s2=_mk(q_);k.w,k.h=w,h;U.append(k)
    return U
class S10(Sc):
    """livet er en KAMP (fodboldbane om dagen), i nat er det KRIG (naboens blaa loevblaeser kommer fra hoejre)"""
    a,b=21.05,24.25;gren=.35;grens=1;hk=1900.;EV=[(22.43,26),(22.79,10),(23.05,8),(23.63,36)];jl=.13;kontakt=.42
    def nat(s,t): return f1(22.72,22.92,t)
    def lysm(s,t): k=s.nat(t);return (tuple(a*(1-k) for a in (1.16,1.04,.84)),tuple(a*(1-k)+b*k for a,b in zip((.36,.41,.48),(.050,.066,.135))))
    def kam(s,t): dx,dy=rys(t,s.EV);w=5*f1(23.55,23.7,t);return kam(540,960,1.06-.05*ud3((t-21.1)/.8)+.05*puls(t,22.43,.2)+.07*puls(t,23.63,.2),-.05+.035*(t-21.1),dx+w*math.sin(t*83),dy+w*math.cos(t*71))
    def byg(s):
        t=t_(9);g=jord('leafy_grass',1800,2600,1500,.66,(.62,1.10,.55),seed=26,maet=.75,plet=.3).astype(np.float32);m=np.zeros((2600,1800),np.float32);X0,Y0=-360,-340;cv2.rectangle(m,(0,int(1339-Y0)),(1800,int(1361-Y0)),1.,-1);cv2.circle(m,(int(540-X0),int(1350-Y0)),246,1.,20,cv2.LINE_AA);cv2.circle(m,(int(540-X0),int(1350-Y0)),17,1.,-1,cv2.LINE_AA)
        for i in range(0,2600,430): g[i:i+215]*=1.07
        k=stoej(2600,1800,3.2,7,1)*.7+stoej(2600,1800,46,8,4)*.3;m=np.clip(cv2.GaussianBlur(m,(0,0),2.)*1.1-k*.62,0,.42)/.42*.9;g=g*(1-m[...,None])+m[...,None]*np.array([226,228,222]);s.pl=Plade(np.clip(g,0,255).astype(np.uint8),X0,Y0);kr=dict(stil='kridt',col=(.94,.94,.91))
        s.ORD=linje([("DE",t(0)),("SIGER",t(1)),("LIVET",t(2)),("ER",t(3)),("EN",t(4))],330,104,mb=900,**kr)+linje([("KAMP,",t(5))],518,240,mb=860,**kr)+linje([("MEN",t(6)),("I",t(7)),("NAT",t(8)),("ER",t(9)),("DET",t(10))],744,104,mb=880,**kr)+linje([("KRIG",t(11))],945,272,mb=900,**kr)
        B=Blade(1500,s.rng,(-300,-300,1380,2220),st=(72,125),skala=.85);s.dæk(B,s.ORD,pad=8);s.ramme(B,10,-1e4,1070,1400);f=np.arange(s.F)/30+s.a;gu=np.zeros((s.F,2));gu[(f>21.27)&(f<22.8)]=(900,-3600);gu[f>=22.8]=(0,-1100)
        s.mu=[Mund(s,[(w.t0,w.x,w.y+40,2300+w.h*6) for w in s.ORD[:6]]+[(22.80,620,1240,5200),(23.2,640,1190,5600),(23.60,600,1100,8000)],base=lambda q:(300,1450-30*f1(22.7,23.,q)),foelg=.12,vmax=1.35),
              Mund(s,[(22.86,470,1235,5200),(23.2,440,1180,5600),(23.60,480,1100,8000)],base=lambda q:(1300-520*f1(22.70,22.98,q),1420),foelg=.02,navn='rival',vmax=1.35)]
        # egen simulering med begge straaler: rivalens straale som stoed langs linjen
        D=s.mu[0].dy();D2=s.mu[1].dy();ST=s.stoed(s.ORD[:-1],.9)+[(q,820,1290,330,1900+1500*(q>23.5),650,.07) for q in np.arange(22.95,24.2,.08)]+[(23.58,540,925,620,8200,2400,.16),(23.60,540,1300,520,4200,2600,.16)]
        s.bl=B.koer(s.a,s.F,D,ST,HVI=[(22.95,24.3,540,1220,1500,1500,900,360)],gust=gu);C=Blade(620,s.rng,(120,1010,960,1480),st=(72,120),skala=.85);C.P0[:,0]=np.clip(s.rng.normal(540,150,620),60,1020);C.P0[:,1]=np.clip(s.rng.normal(1260,110,620),1010,1560);C.P0[:,2]=s.rng.uniform(20,260,620);C.P0[:,9]=1.;C.koer(22.8,int((s.b-22.8)*30)+2,None,[(23.58,540,925,560,6400,2200,.16)],HVI=[(22.7,24.3,540,1210,2300,1900,1150,330)],g=1000.);C.a0=22.92;s.bl=[s.bl,C]
        s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.45),col=((.30,.32,.26),(.12,.17,.05),(.85,.85,.82))) for w in s.ORD]+[grus(s.rng,[(q,540,1210,200,160,None)],40,col=((.10,.16,.05),(.25,.17,.08),(.5,.45,.35))) for q in np.arange(22.95,24.1,.12)])
    def under(s,o,Mc,t):
        T=22.43
        if t<T+.55: q=max(0,t-T);x=540+1650*q;y=1350-1150*q+300*q*q;h=math.sin(min(q/.5,1)*math.pi)*260;tg(o,'bold%02d'%(int(q*34)%16),Mc,x,y,.92*(1+h*.0011),.9 if q>0 else .2,skyg=None if q==0 else 10+h,lys=1.05)
    def lyskort(s,L,Mc,t):
        k=s.nat(t)
        if k>0:
            f=1.+.7*math.exp(-max(0,t-23.60)/.08)*(t>=23.60);fl=f1(22.84,22.97,t)
            for x,y,r,c in ((30,150,470,(.92,.98,1.10)),(1050,150,470,(.92,.98,1.10)),(540,600,400,(.52,.56,.64)),(540,1200,330,(.74,.77,.84))): X,Y=pkt(Mc,x,y);pulje(L,X,Y,r,tuple(q*k*f*fl*.86 for q in c),1.7)
class S11(Sc):
    """De lukker ikke alle IND: lyset fra doeren smaekker i, og doermandens skygge staar tilbage"""
    a,b=23.85,26.95;gren=0.;EV=[(24.94,8),(25.27,32),(25.52,10),(26.41,10)];jl=.10;eks=1.2;DX=540;DY_=1130
    def lysm(s,t): return ((0,0,0),(.115,.14,.255))
    def kam(s,t): dx,dy=rys(t,s.EV);return kam(540,960,1.0+.05*(t-23.9)/3+.05*puls(t,25.27,.15),.03*math.sin((t-23.9)*1.2),dx,dy)
    def byg(s):
        t=t_(10);s.pl=Plade(jord('cobblestone_floor_08',1800,2600,1650,.50,(1.0,.97,.95),seed=31,maet=.6,kontr=1.1),-360,-340)
        s.ORD=linje([("DE",t(0)),("LUKKER",t(1))],345,140,mb=700)+linje([("IKKE",t(2)),("ALLE",t(3)),("IND,",t(4))],510,140,mb=860,slid=.2)
        B=Blade(760,s.rng,(-300,-300,1380,2220),st=(105,175));s.dæk(B,s.ORD,pad=8,ekstra=[(540,1235,400,235,24.02),(540,790,440,160,25.45)]);s.ramme(B,-10,-1e4,1090,1500)
        gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>t(0)]=(900,-3300);gu[(f>25.24)&(f<25.6)]=(-300,1500);s.mu=Mund(s,[(w.t0,w.x,w.y+40,2300+w.h*7) for w in s.ORD]+[(25.50,540,745,3600),(25.84,540,850,3000)],base=(880,1560),foelg=.12);s.mu.S[np.arange(s.F)/30+s.a<24.0]=3000
        s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.95)+[(23.98,540,1235,430,3800,700,.13),(25.45,540,745,360,3600,700,.12)],gust=gu);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.4)) for w in s.ORD])
        def maatte(c,w,h):
            rk(c,0,0,w,h,(.020,.017,.015),8);rk(c,14,14,w-28,h-28,(.235,.125,.052),4)
        def m2(c,w,h):
            maatte(c,w,h);rk(c,34,34,w-68,h-68,(.030,.022,.017),2,1,7);skriv(c,'VELKOMMEN',w/2,h*.55,'vej',w*.215,pn((.022,.017,.014)));skriv(c,'(ikke alle)',w/2,h*.80,'let',w*.060,pn((.022,.017,.014)))
        s.mt=Ark(760,430,m2,papir=.0,seed=5);n=np.random.default_rng(3).normal(0,1,(430,760)).astype(np.float32);n=n*.6+cv2.GaussianBlur(n,(0,0),1.2)*1.3;a=s.mt.m[0];a[...,:3]*=np.clip(1+.55*n,.15,2.2)[...,None];s.mt.m=_mk(a)
        def dymo(c,w,h): rk(c,0,0,w,h,(.012,.012,.013),6);skriv(c,'N***R,',w/2,h*.76,'mono',h*.80,pn((.92,.92,.90)),mel=.12)
        s.dy=Ark(470,118,dymo,papir=.02);tt=[t(6),t(7),t(8),t(9)]
        def boble(k):
            def f(c,w,h):
                p=pn((.93,.93,.90),1,9);P=skia.Path();P.addRoundRect(skia.Rect.MakeXYWH(12,12,w-24,h-90),70,70);c.drawPath(P,p);c.drawLine(w*.62,h-79,w*.70,h-14,p);c.drawLine(w*.70,h-14,w*.76,h-79,p)
            return f
        s.bo=Ark(960,350,boble(0),papir=0);m=s.bo.m[0];q=np.clip(1.15-stoej(350,960,3.2,9,1)*.8-stoej(350,960,60,10,4)*.35,0,1);s.bo.m=_mk(m*q[...,None]);s.HS=linje([("HVA'",tt[0]),("SKA'",tt[1]),("JEG",tt[2]),("SIGE?",tt[3])],806,128,mb=800,stil='kridt',col=(.95,.95,.92));s.ORD+=s.HS;s.vg=ting('s_vagt')
    def doer(s,t):
        """hvor aaben doeren er (1..0)"""
        return .97-.10*f1(24.0,25.1,t) if t<25.12 else max(0.,.87*(1-ind3((t-25.12)/.15)))
    def under(s,o,Mc,t):
        s.mt.tegn(o,Mc,540,1235,1.05,.03,z=5)
        q=(t-25.52)
        if q>-.03: e=ud3((q+.03)/.08);pass
        h=t-25.72
        if h>0: laeg(o,s.bo.m,Mc,540,838,1.+.05*math.exp(-h/.06),0.,f1(0,.10,h)*.95)
        if q>-.03: s.dy.tegn(o,Mc,792,650,1.0*(1.5-.5*e),-.05,al=e,z=3+60*(1-e))
    def lyskort(s,L,Mc,t):
        # doeraabningen er nederst: et varmt lysfelt med doermandens skygge
        k=s.doer(t);x0,y0=pkt(Mc,540,2060);d=y0-_YX[0];u=(_YX[1]-x0);b=360+d*.24;v=(u/b+1)/2     # 0..1 paa tvaers
        lk=1-k;ind=np.clip((v-lk)/.03+.5,0,1)*np.clip((1-v)/.05,0,1);fald=np.exp(-np.maximum(d-200,0)/1500)
        sk=np.zeros_like(u,np.float32);m=s.vg[1];h,w=m.shape[:2];sx=(u/(1+d*.00042))/1.75+w/2;sy=h-(d-420)/3.0;sk=cv2.remap(m[...,3],sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);sk=cv2.GaussianBlur(sk,(0,0),1.6)
        L+=(ind*fald*(1-.90*sk)*(1. if k>.02 else 0.))[...,None]*np.array((2.15,1.32,.66),np.float32)
        g=f1(25.27,25.45,t);X,Y=pkt(Mc,540,700);pulje(L,X,Y,900,tuple(q*(.30+.70*g) for q in (1.05,.86,.62)),1.5)
        if t>25.27: e=math.exp(-(t-25.27)/.30);n=.55+.45*math.sin(t*4);L+=(np.exp(-((_YX[0]-1985)/40.)**2)*(.35+.65*e))[...,None]*np.array((2.2,1.3,.6),np.float32)      # striben under doeren
@functools.lru_cache(1)
def plakat():
    """valgplakat uden ansigt: 'dit ansigt her'"""
    def f(c,w,h):
        p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,h)],[skia.ColorSetRGB(232,236,240),skia.ColorSetRGB(150,178,206)]));c.drawRect(skia.Rect.MakeWH(w,h),p);rk(c,0,0,w,372,(.80,.80,.78))
        P=skia.Path();P.moveTo(60,h);P.cubicTo(66,h-300,110,h-352,300,h-398);P.lineTo(500,h-398);P.cubicTo(690,h-352,734,h-300,740,h);P.close();c.drawPath(P,pn((.018,.028,.060)))
        P=skia.Path();P.moveTo(318,h-402);P.lineTo(400,h-150);P.lineTo(482,h-402);P.close();c.drawPath(P,pn((.80,.80,.80)));P=skia.Path();P.moveTo(378,h-372);P.lineTo(422,h-372);P.lineTo(414,h-335);P.lineTo(436,h-175);P.lineTo(400,h-128);P.lineTo(364,h-175);P.lineTo(386,h-335);P.close();c.drawPath(P,pn((.80,.13,.012)))
        for q in (-1,1): P=skia.Path();P.moveTo(400+q*84,h-404);P.lineTo(400+q*150,h-330);P.lineTo(400+q*8,h-128);P.close();c.drawPath(P,pn((.030,.045,.090)))
        rk(c,346,h-470,108,96,(.40,.42,.44),20);c.drawOval(skia.Rect.MakeXYWH(268,h-752,264,330),pn((.50,.52,.54)));q=pn((.10,.12,.16),1,5);q.setPathEffect(skia.DashPathEffect.Make([16,12],0));c.drawOval(skia.Rect.MakeXYWH(282,h-738,236,302),q);tx(c,'DIT',400,h-625,'osw',50,(.06,.07,.10),True);tx(c,'ANSIGT',400,h-570,'osw',50,(.06,.07,.10),True);tx(c,'HER',400,h-515,'osw',50,(.06,.07,.10),True)
        rk(c,0,h-112,w,112,(.80,.13,.012));tx(c,'STEM PERSONLIGT PÅ LISTE  =',w/2,h-38,'osw',50,(.95,.94,.91),True)
        for x in (26,w-26):
            for y in (26,h-26): c.drawCircle(x,y,9,pn((.02,.02,.02)));c.drawCircle(x,y,13,pn((.55,.56,.58),1,4))
    return Ark(800,1180,f,papir=.03,fold=.16,seed=12)
def ark_paa(o,a,Mc,x,y,sk,v,z=4.,fx=1.,fy=1.): a.tegn(o,Mc,x,y,sk,v,fx=fx,fy=fy,z=z)
def moent(o,Mc,x,y,k,spin,v=0.,tyk=1.,z=0.,al=1.):
    """moenten: tyk=1 ligger fladt, tyk<1 staar den paa kant og triller langs retningen v"""
    m,g=udenskygge('moent');n=460/36e-3/1000;q=k/n;c,s=math.cos(v),math.sin(v);cs,ss_=math.cos(spin)*q,math.sin(spin)*q
    def A(f): return (c*cs-s*f*ss_,-c*ss_-s*f*cs,s*cs+c*f*ss_,-s*ss_+c*f*cs)
    laegA(o,g,Mc,x+SK[0]*(6+z+13*k*(1-tyk)),y+SK[1]*(6+z+13*k*(1-tyk)),A(max(tyk,.42)),.62*al)
    if tyk<.9: laegA(o,m,Mc,x-s*5.5*k*.30,y+c*5.5*k*.30,A(tyk),al,.42)
    laegA(o,m,Mc,x,y,A(tyk),al)
class S12(Sc):
    """IKKE minister for ligestilling, et barn uden en SKILLING: plakaten er blaest ned; smaa stoevler; moenten triller sin vej"""
    a,b=26.55,29.80;gren=.40;grens=5;EV=[(26.80,24),(26.95,6),(27.65,12),(28.31,8),(28.49,10),(29.33,16)];jl=.12;D=1500;PV=-.035;PX,PY=540,1010
    def lysm(s,t): return ((1.06,.96,.80),(.38,.42,.50))
    def cx(s,t): return 540+14000*max(0.,t-29.42)**2
    def kam(s,t): dx,dy=rys(t,s.EV);p=f1(28.02,28.29,t);return kam(s.cx(t),960+s.D*p,1.03+.02*(t-26.7)-.05*p+.03*puls(t,27.65,.2),.02+.02*(t-26.7)-.09*p,dx,dy)
    def byg(s):
        t=t_(11);D=s.D;s.pl=Plade(jord('square_concrete_pavers',2700,4000,2700,1.15,(1.,.98,.95),seed=41,plet=.35),-360,-340);s.po=plakat();c,q=math.cos(s.PV),math.sin(s.PV);P=lambda x,y:(s.PX+c*(x-400)-q*(y-590),s.PY+q*(x-400)+c*(y-590))
        s.ORD=[Ord("IKKE",535,325,205,t(0),v=-.05,stil='spray',col=(.93,.22,.012))]+linje([("ET",t(4)),("BARN",t(5))],D+372,200,mb=840,stil='kridt',col=(.95,.95,.92))+linje([("UDEN",t(6)),("EN",t(7))],D+580,160,mb=800,stil='kridt',col=(.95,.95,.92))+linje([("SKILLING",t(8))],D+800,215,mb=900,col=(.98,.62,.06))
        s.PO=[Ord(x,*P(px,py),h,t(i),v=s.PV,stil='tryk',col=cc,d=.07) for x,px,py,h,i,cc in (("MINISTER",400,120,150,1,(.012,.035,.16)),("FOR",112,282,96,2,(.012,.035,.16)),("LIGESTILLING",490,282,96,3,(.75,.12,.010)))]
        B=Blade(950,s.rng,(-300,-320,1500,3500),st=(115,190));s.dæk(B,s.ORD+s.PO,pad=6,ekstra=[(300,D+1290,210,200,28.36),(745,D+1300,150,130,28.95)]);y=B.P0[:,1];x=B.P0[:,0];paa=(np.abs(x-540)<400)&(y>420)&(y<1560)&(y>760);B.P0[paa,0]+=6000;s.ramme(B,-20,-1e4,1100,D+1560);k=(y>1560)&(y<D+200);B.rel[k]=1e9
        gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[(f>26.75)&(f<28.0)]=(1300,-3600);gu[f>28.30]=(1500,-3300);s.mu=Mund(s,[(w.t0,w.x,w.y+40,2400+w.h*7) for w in s.ORD+s.PO]+[(28.95,745,D+1300,3000)],base=(860,1600),foelg=.10,ind=26.72)
        s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD+s.PO,.95)+[(28.36,300,D+1290,300,3200,600,.12),(28.95,745,D+1300,260,3000,600,.1)],gust=gu);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.4),col=((.05,.05,.05),(.5,.14,.02),(.8,.78,.72)) if w.stil=='spray' else ((.05,.05,.05),(.35,.31,.26),(.8,.78,.72))) for w in s.ORD])
    def falder(s,t): return ud3((t-26.62)/.20)
    def under(s,o,Mc,t):
        e=s.falder(t)
        if e>=1:
            fl=(math.sin(t*17)+math.sin(t*29))*.5;s.po.tegn(o,Mc,s.PX,s.PY,1.,s.PV,fx=1-.006*abs(fl),z=5+3*abs(fl))
            for w in s.PO: w.tegn(o,Mc,t,.45)
        tg(o,'stoevler%d'%(0),Mc,322,s.D+1300,2.0,-.10+.03*math.sin(t*11)*puls(t,28.49,.3))
    def over(s,o,Mc,t):
        if t<29.33: u=max(0,t-29.02);w=min(u/.3,1.);moent(o,Mc,745+24*w,s.D+1310-14*w,9.2,.4+3.5*u,.05,1-.62*w,z=8*w)
    def moentpos(s,t): q=t-29.33;return 769+650*q+(s.cx(t)-540),s.D+1296-30*q
    def oeverst(s,o,Mc,t):
        v=(s.cx(t+1/60)-s.cx(t-1/60))
        if v>8: pisk(o,v*.55)
        if t>=29.33: q=t-29.33;x,y=s.moentpos(t);moent(o,Mc,x,y,9.2,1.4+q*9+q*q*30,.02,.38+.06*math.sin(q*20),z=10)
        e=s.falder(t)
        if e<1: s.po.tegn(o,Mc,s.PX+30*(1-e),s.PY-60*(1-e),1.+1.25*(1-e),s.PV+.16*(1-e),z=5+900*(1-e))
@functools.lru_cache(1)
def printer():
    def f(c,w,h):
        rk(c,0,0,w,h,(.030,.031,.034),44);p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(w*.5,h)],[skia.ColorSetRGB(92,94,98),skia.ColorSetRGB(38,39,42)]));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(10,8,w-20,h-20),38,38),p);rk(c,26,120,w-52,h-150,(.022,.023,.025),26);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,120),skia.Point(0,h)],[skia.ColorSetRGB(74,76,80),skia.ColorSetRGB(34,35,38)]));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(30,126,w-60,h-160),24,24),p)
        rk(c,34,38,w-68,46,(.002,.002,.002),8);[c.drawLine(40+i*12,84,46+i*12,74,pn((.42,.43,.45),1,3)) for i in range(int((w-80)/12))];rk(c,60,h-104,250,46,(.70,.13,.010),8);tx(c,'BONPRINTER',74,h-69,'osw',34,(.95,.94,.9));c.drawCircle(w-86,h-82,11,pn((.02,.9,.18)));c.drawCircle(w-86,h-82,22,pn((.02,.9,.18),.18));rk(c,w-250,h-106,110,48,(.10,.10,.11),12);tx(c,'FEED',w-195,h-72,'let',22,(.6,.6,.6),True)
    return Ark(850,430,f,papir=.10,seed=8)
class S13(Sc):
    """laver endnu en BESTILLING (bonprinteren koerer), tror jeg er MANU SAREEN (navneskilt), jaer"""
    a,b=29.55,33.00;lys='gylden';gren=.40;grens=4;EV=[(29.69,8),(30.02,8),(30.42,8),(30.54,16),(31.05,8),(31.36,24),(31.72,8),(32.46,18)];jl=.45;YS=1128;eks=.92
    FT=((29.4,150),(29.60,165),(29.67,318),(29.97,318),(30.03,483),(30.37,483),(30.43,648),(30.49,650),(30.56,813),(30.67,813),(30.70,858),(30.76,858),(30.79,903),(30.85,903),(30.88,948),(30.99,948),(31.06,1135),(31.24,1135),(31.37,1815),(32.40,1815),(32.47,2030),(32.60,2030))
    def ud(s,t): a,b=zip(*s.FT);return float(np.interp(t,a,b))+(0 if t<32.62 else 9000*(t-32.62)**1.35)
    def kam(s,t): dx,dy=rys(t,s.EV);q=14000*max(0.,29.78-t)**2;return kam(540-q,960,1.07-.05*ud3((t-29.7)/.6)+.05*puls(t,30.54,.2)+.04*puls(t,31.36,.2),.035-.018*(t-29.6),dx,dy+4*math.sin(t*140)*(abs(s.ud(t+.02)-s.ud(t-.02))>10))
    def byg(s):
        t=t_(12);r=s.rng;s.pl=Plade(jord('asphalt_04',2400,2700,1500,1.1,(1.04,1.,.95),seed=43,plet=.3),-1000,-360);Q=dict(stil='tryk',col=(.022,.022,.028),d=.05)
        def bon(c,w,h):
            rk(c,0,0,w,h,(.80,.79,.75));P=skia.Path();P.moveTo(0,0);[P.lineTo(w*i/60,10 if i%2 else 0) for i in range(61)];P.close();p=skia.Paint();p.setBlendMode(skia.BlendMode.kClear);c.drawPath(P,p)
            tx(c,'BAR BLÆST',w/2,74,'ark',50,mid=True);tx(c,'23.12  KL. 03:14  BORD: ALLE',w/2,118,'mono',30,mid=True);tx(c,'-'*46,w/2,146,'mono',28,mid=True)
            for y,a,b in ((846,'1 ØL','45,-'),(891,'1 ØL (DEN SIDSTE)','45,-'),(936,'1 ØL (DEN ALLERSIDSTE)','45,-')): tx(c,a,44,y,'mono',38);tx(c,b,w-44-bred(b,'mono',38),y,'mono',38)
            tx(c,'I ALT: FOR MEGET',w/2,1168,'mono',34,mid=True) if 0 else None
        s.bon=Ark(720,2200,bon,papir=.03,fold=.10,seed=21);s.pr=printer()
        W_=[("LAVER",540,230,132,0,1.),("ENDNU",540,395,132,1,1.),("EN",540,560,132,2,1.),("BESTILLING",540,725,132,3,1.)];s.W=[Ord(x,xx,p,h,t(i)-.02,**Q) for x,xx,p,h,i,_ in W_]+linje([("TROR",t(4)),("JEG",t(5)),("ER",t(6))],1052,122,mb=650,**Q)+[Ord("JAER",540,1915,185,t(9)-.02,**Q)]
        def sk(c,w,h):
            rk(c,0,0,w,h,(.012,.075,.42),34);tx(c,'HEJ',w/2,112,'ark',104,(.95,.95,.93),True);tx(c,'JEG HEDDER',w/2,160,'let',38,(.95,.95,.93),True);rk(c,20,184,w-40,h-214,(.88,.87,.84),10)
        s.sk=Ark(700,600,sk,rund=34,papir=.02,seed=4);s.NA=[Ord("Manu",-60,-28,150,t(7),f='haand',straek=1.05,col=(.010,.010,.030),stil='tryk',v=-.05,d=.10),Ord("Sareen",22,158,150,t(8),f='haand',straek=1.05,col=(.010,.010,.030),stil='tryk',v=-.05,d=.12)]
        B=Blade(560,r,(-900,-330,1500,2250),st=(110,185));x,y=B.P0[:,0],B.P0[:,1];k=(np.abs(x-540)<470)&(y<1600);B.P0[k,0]+=6000;s.dæk(B,[],resten=1e9);s.mu=Mund(s,[(29.75,540,700,600),(30.54,560,800,900),(31.36,560,760,900),(32.62,540,900,2600)],base=(930,1660),foelg=.05,ind=29.62,vmax=.7);s.bl=B.koer(s.a,s.F,s.mu.dy());s.gr=None
    def papir(s,o,Mc,t,z=1.,x0=540.):
        F=s.ud(t);L=int(min(F,2200));m=s.bon.m[0][:L];top=s.YS-F;sv=.010*math.sin(t*5);yc=top+L/2;q=np.zeros((L+80,800,4),np.float32);q[40:-40,40:-40,3]=1;mm=_mk(m)
        laeg(o,_mk(cv2.blur(q,(19,19))),Mc,x0+20,yc+24,1.,0,.46);laeg(o,mm,Mc,x0,yc,1.,0)
        for w in s.W:
            if s.YS-(F-w.y)<s.YS-10 or 1: w.tegn(o,Mc,t,.55,dx=x0-540,dy=s.YS-F)
    def tag(s,o,Mc,t,x0=540.):
        T=31.36;F=s.ud(t)
        if t>T-.10:
            e=ud3((t-T+.10)/.10);Y=s.YS-F+1425;k=1+1.4*(1-e);s.sk.tegn(o,Mc,x0+4,Y,k*(1+.03*math.sin((t-T)*40)*puls(t,T,.08)),-.055,z=5+260*(1-e))
            for w in s.NA: w.tegn(o,Mc,t,.6,dx=x0+4,dy=Y)
    def under(s,o,Mc,t):
        s.pr.tegn(o,Mc,540,s.YS+155,1.,0.,z=26);s.papir(o,Mc,t)
        # aabningen: kanten foran papiret
        rkm=_kantm();laeg(o,rkm,Mc,540,s.YS+16,1.,0.)
        if t>=31.345: s.tag(o,Mc,t)
        q=t-29.55;x=880-465*(max(0,29.95-t)/.40)**1.4;f=max(0,t-29.93);tyk=.38+.62*min(f/.35,1)+(.22*math.sin(f*34)*math.exp(-f/.16) if f>0 else 0);moent(o,Mc,x,1420,9.2,4+q*11 if t<29.93 else 8.18+f*2*math.exp(-f*4),.02,min(tyk,1.),z=26)
    def oeverst(s,o,Mc,t):
        if 31.26<t<31.345: s.tag(o,Mc,t)          # i luften: over blade og moent
        v=14000*(max(0.,29.78-t+1/60)**2-max(0.,29.78-t-1/60)**2)
        if v>8: pisk(o,v*.55)
@functools.lru_cache(1)
def _kantm():
    f=Flade(790,34);rk(f.c,0,0,790,34,(.055,.056,.060),6);rk(f.c,0,0,790,5,(.30,.31,.33),3);return _mk(f.arr())
class S14(Sc):
    """tiden FLYVER fra mig (tal og visere blaeser af uret), jeg maa HOLDE om mit ur"""
    a,b=32.62,35.42;lys='dag';gren=.35;grens=2;EV=[(32.77,10),(33.11,24),(33.66,8),(34.20,30),(34.75,18)];jl=.12;D=1130;C=(540,1290);US=2.1
    def lysm(s,t): return ((1.20,.98,.72),(.34,.39,.48))
    def kam(s,t):
        dx,dy=rys(t,s.EV);p=f1(33.70,33.93,t);z0=math.exp(1.75*(1-ud3((t-32.62)/.42)));e=1-ud3((t-32.62)/.42);v=2.2*ind3((t-34.95)/.22);return kam(540*(1-0)+s.D*p,960+(s.C[1]-960)*min(1,e*2.2),(1.0+.04*puls(t,33.11,.2)+.05*puls(t,34.20,.18))*z0,-.05*(1-p)+.03*p+.5*e+v,dx,dy)
    def byg(s):
        t=t_(13);D=s.D;s.pl=Plade(jord('grass_path_2',3100,2600,1700,.95,(1.02,1.,.92),seed=47,plet=.3),-360,-340)
        s.ORD=linje([("TIDEN",t(0))],345,190,mb=840)+linje([("FRA",t(2)),("MIG,",t(3))],790,140,mb=760)+linje([("JEG",t(4)),("MÅ",t(5))],330,160,x=540+D,mb=760)+linje([("HOLDE",t(6))],558,245,x=540+D,mb=900)+linje([("OM",t(7)),("MIT",t(8)),("UR",t(9))],793,175,x=540+D,mb=860)
        s.FL=linje([(c,t(1)+.012*i) for i,c in enumerate("FLYVER")],565,235,mb=880,sp=.045,col=(.98,.50,.03))
        B=Blade(1150,s.rng,(-300,-320,2700,2250),st=(105,175));s.dæk(B,s.ORD+s.FL,pad=6,ekstra=[(540,1290,350,330,-1.),(540+D,1290,330,330,33.75)]);x,y=B.P0[:,0],B.P0[:,1];B.P0[np.hypot(x-540,y-1290)<390,0]-=6000;s.ramme(B,-20,-1e4,1100+D,1570)
        gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[(f>32.7)&(f<33.1)]=(900,-900);gu[f>=33.1]=(4600,-1500);gu[f>33.95]=(1500,-3300);s.mu=Mund(s,[(32.77,540,400,3300),(33.11,560,900,6200),(33.41,540,820,3600),(33.84,540+D,400,3000),(34.2,540+D,560,3600),(34.46,540+D,800,2800)],base=(230,1560),foelg=.12,ind=32.72,ud=33.98,vmax=.8)
        s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD+s.FL[1:5:3],.9),gust=gu);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,-.2)],int(25+w.h*.4)) for w in s.ORD])
        # uret uden tal
        m=ting('ur')[0].copy();h,w=m.shape[:2];cx,cy=w/2-.02*2450,h/2-.02*2450;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);R=np.hypot(xx-cx,yy-cy);ring=(R>150)&(R<185);c=np.median(m[ring],0);k=np.clip((306-R)/6,0,1)[...,None];sh=1+.05*(xx-cx)/300*-1;fc=np.concatenate([c[:3]*np.ones((h,w,3),np.float32)*sh[...,None],np.ones((h,w,1),np.float32)],2);m=m*(1-k)+fc*k;s.ur=_mk(m.astype(np.float32));s.urk=2450/1000
        s.tal=[];r=np.random.default_rng(9)
        for i in range(1,13):
            a=i*math.pi/6;s.tal.append((maerke(150,130,lambda c,w,h,i=i: tx(c,str(i),w/2,100,'let',96,(.012,.012,.014),True)),s.C[0]+math.sin(a)*.104*s.US*1000,s.C[1]-math.cos(a)*.104*s.US*1000,33.07+r.uniform(0,.26),r.uniform(1100,2300),r.uniform(-.75,.12),r.uniform(-9,9),r.uniform(200,900)))
        s.vi=[(maerke(60,60+L,lambda c,w,h,b=b: rk(c,w/2-b/2,20,b,h-40,(.012,.012,.014),b/2)),L,om,t0,vx,vr) for L,b,om,t0,vx,vr in ((190,22,1.1,33.13,1500,-.45),(260,15,13.,33.16,1900,-.2))]
        s.dg=[Ark(210,120,lambda c,w,h,q=q:(rk(c,0,0,w,h,(.32,.37,.30),6),tx(c,q,w/2,96,'mono',100,(.015,.02,.015),True,mel=-.04)),papir=.02) for q in ('03:14','04:27','05:48','06:33','07:59','09:12')]
    def under(s,o,Mc,t):
        cx,cy=s.C;q=s.US/s.urk;laeg(o,s.ur,Mc,cx+.02*s.US*1000,cy+.02*s.US*1000,q,0.)
        for m,L,om,t0,vx,vr in s.vi:
            if t<t0: a=(t-32.6)*om*(1+3*max(0,t-32.8));lmaerke(o,m,Mc,cx+math.sin(a)*(L*.5-22),cy-math.cos(a)*(L*.5-22),1.,a,z=5)
        lmaerke(o,_dup(),Mc,cx,cy,1.,0,z=3)
        for m,x,y,t0,vx,r,w,lz in s.tal:
            if t<t0: j=1.5*math.sin(t*90+x)*(t>32.95);lmaerke(o,m,Mc,x+j,y,.60,0)
        for i,w in enumerate(s.FL):
            t0=33.52+i*.035;h=max(0,t-t0)
            if h<=0: w.tegn(o,Mc,t,s.jl)
    def over(s,o,Mc,t):
        # armbaandsuret og haanden
        D=s.D;x,y=540+D,1300;h=t-34.20
        if t>33.6:
            sl=(-60+60*min((t-33.8)/.4,1)) if h<0 else 0.;j=(6*math.sin(t*61) if h<0 else 0.);v=-.62+(.05*math.sin(t*37) if h<0 else 0);X,Y=x+sl+j,y+sl*.3;tg(o,'armur',Mc,X,Y,4.3,v);i=int((t-33.6)*22)%6 if h<0 else 2;s.dg[i].tegn(o,Mc,X,Y,.46,v,z=0)
    def oeverst(s,o,Mc,t):
        for i,w in enumerate(s.FL):
            t0=33.52+i*.035;h=t-t0
            if 0<h<.8: w.tegn(o,Mc,t,s.jl,al=1.,dx=480*h+1500*h*h,dy=-1000*h-3200*h*h,sk=1+.9*h,dv=(.9 if i%2 else -1.2)*h*2)
        for m,x,y,t0,vx,r,w,lz in s.tal:
            h=t-t0
            if 0<=h<1.6: e=h+h*h*.9;lmaerke(o,m,Mc,x+math.cos(r)*vx*e,y+math.sin(r)*vx*e-90*math.sin(h*4),.60*(1+lz/420*h),w*h,fx=.55+.45*math.cos(h*w*1.3),z=20+lz*h)
        for m,L,om,t0,vx,r in s.vi:
            h=t-t0
            if 0<=h<1.5: a=(t0-32.6)*om*(1+3*max(0,t0-32.8));cx,cy=s.C;e=h+h*h;lmaerke(o,m,Mc,cx+math.sin(a)*(L*.5-22)+math.cos(r)*vx*e,cy-math.cos(a)*(L*.5-22)+math.sin(r)*vx*e,1+1.1*h,a+(9 if L>200 else -7)*h,z=16+500*h)
        h=t-34.20;D=s.D
        if h>-.13: e=ud3((h+.13)/.13);k=1+.45*(1-e)-.02*puls(t,34.75,.08);tg(o,'haand',Mc,540+D+30+420*(1-e)-10*puls(t,34.75,.1),1330+560*(1-e),2.35*k,-.42,skyg=8+260*(1-e))
        p=33.70<t<33.95
        if p: v=s.D*(f1(33.70,33.93,t+1/60)-f1(33.70,33.93,t-1/60));pisk(o,v*.5)
    def efter(s,o,Mc,t):
        if t<33.04: z=1.75*(ud3((t-32.62)/.42)-ud3((t-32.655)/.42));drejsloer(o,.25*z,z=z*.9,cx=540,cy=1000)
        v=2.2*(ind3((t-34.95+.017)/.22)-ind3((t-34.95-.017)/.22));drejsloer(o,v)
@functools.lru_cache(1)
def _dup(): return maerke(60,60,lambda c,w,h:(c.drawCircle(30,30,17,pn((.012,.012,.014))),c.drawCircle(26,26,5,pn((.3,.3,.3)))))
class S15(Sc):
    """alle blev SLOEVE (ude af fokus) af de SKARPE (skarpt igen, shots i ring), nu det ogsaa MIN TUR: flasken peger paa dig"""
    a,b=35.02,38.28;lys='skum';gren=.45;grens=6;EV=[(35.52,14),(36.20,34),(36.98,6),(37.22,10),(37.44,28)];jl=.12;eks=1.12;C=(540,1405);R=282
    def lysm(s,t): return ((1.22,.78,.50),(.30,.33,.46))
    def kam(s,t):
        dx,dy=rys(t,s.EV);v=-2.4*(1-ud3((t-35.02)/.34));k=ind3((t-37.70)/.36);return kam(540,960+(1712-960)*min(1,k*2.4),(1.0+.025*(t-35)/3+.06*puls(t,36.20,.2)+.05*puls(t,37.44,.2))*math.exp(2.5*k),v+.05*math.sin((t-35.)*1.3)+1.4*k,dx,dy)
    def byg(s):
        t=t_(14);s.pl=Plade(jord('sparse_grass',1900,2700,1500,1.0,(.92,1.02,.72),seed=51,plet=.35,maet=.9),-410,-390);K=dict(stil='kridt',col=(.96,.95,.90))
        s.ORD=linje([("ALLE",t(0)),("BLEV",t(1)),("SLØVE",t(2))],328,150,mb=880,**K)+linje([("AF",t(3)),("DE",t(4)),("SKARPE,",t(5))],505,165,mb=880,**K)+linje([("NU",t(6)),("DET",t(7)),("OGSÅ",t(8))],672,122,mb=760,**K)+linje([("MIN",t(9)),("TUR",t(10))],862,190,mb=760,stil='kridt',col=(1.,.60,.06))
        def taeppe(c,w,h):
            rk(c,0,0,w,h,(.80,.78,.72));n=9;q=w/n
            for i in range(n):
                if i%2: rk(c,i*q,0,q,h,(.020,.075,.26),a=.60);rk(c,0,i*q,w,q,(.020,.075,.26),a=.60)
        s.ta=Ark(960,960,taeppe,papir=.05,fold=.55,seed=33);a=s.ta.m[0];yy,xx=np.mgrid[0:960,0:960];a[...,:3]*=(.90+.10*np.sin(xx*2.1)*np.sin(yy*2.1))[...,None].astype(np.float32);s.ta.m=_mk(a)
        B=Blade(760,s.rng,(-320,-330,1400,2260),st=(105,170));s.dæk(B,s.ORD,pad=6);x,y=B.P0[:,0],B.P0[:,1];k=(np.abs(x-540)<500)&(y>985)&(y<1900);B.P0[k,0]+=6000;s.ramme(B,0,-1e4,1080,1700);s.mu=Mund(s,[(w.t0,w.x,w.y+40,2300+w.h*7) for w in s.ORD],base=(975,1450),foelg=.05,ud=37.5,vmax=.75);gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>35.2]=(-1300,-3700);s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.95),gust=gu);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.4)) for w in s.ORD])
    def spin(s,t):
        """flaskens vinkel: ender med halsen lige nedad (mod dig) paa 'tur'"""
        q=max(0.,37.44-t);h=max(0.,t-37.44);return math.pi-(1.5*q+3.4*q*q)*2.2+.16*math.sin(h*22)*math.exp(-h/.13)
    def under(s,o,Mc,t):
        s.ta.tegn(o,Mc,540,1450,.94,.03,z=6);cx,cy=s.C
        for i in range(8):
            a=i*math.pi/4+math.pi/8;x,y=cx+s.R*math.cos(a),cy+s.R*math.sin(a);te=35.30+i*.115;tom=te<=t<36.18;hop=.10*puls(t,36.20,.09);tg(o,'shot3' if tom else 'shot%d'%(i%3),Mc,x,y,1.62*(1+hop+.10*puls(t,te,.06)),0.)
    def over(s,o,Mc,t):
        cx,cy=s.C;tg(o,'flaske0',Mc,cx,cy,1.42,s.spin(t),skyg=16)
        q=t-37.42
        if q>-.18: e=ud3((q+.18)/.24);tg(o,'shot1',Mc,540,1712+500*(1-e),2.0*(1+.10*puls(t,37.44,.07)),0.)
    def efter(s,o,Mc,t):
        r=17*f1(35.46,35.80,t)*(1-f1(36.12,36.19,t));uskarp(o,r)
        g=puls(t,36.20,.16);cx,cy=s.C
        if g>.03:
            for i in range(8): a=i*math.pi/4+math.pi/8;X,Y=pkt(Mc,cx+s.R*math.cos(a)-26,cy+s.R*math.sin(a)-26);glimt(o,X,Y,120*(.7+.3*((i*7)%3)/2),1.5*g,v=.2+g*.5)
            X,Y=pkt(Mc,505,428);glimt(o,X,Y,130,1.2*g,v=.1+g*.6)
        v=-2.4*(ud3((t-35.02-.017)/.34)-ud3((t-35.02+.017)/.34));drejsloer(o,v)
        k=ind3((t-37.70+.017)/.36)-ind3((t-37.70-.017)/.36);drejsloer(o,1.4*k,z=2.5*k*.8)
SC=[S9,S10,S11,S12,S13,S14,S15]

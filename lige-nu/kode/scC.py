from hjaelp import *
from grund import _mk,_korn
from scene import _YX
from hjaelp import _fbm
from scA import t_
def stjernesti(cx,cy,R,r,v=-math.pi/2):
    P=skia.Path()
    for i in range(10): a=v+i*math.pi/5;q=R if i%2==0 else r;(P.moveTo if i==0 else P.lineTo)(cx+math.cos(a)*q,cy+math.sin(a)*q)
    P.close();return P
@functools.lru_cache(4)
def flise(navn,guld):
    """stjerneflise: terrazzo med messingkanter"""
    def f(c,w,h):
        rk(c,0,0,w,h,(.020,.021,.025));P=stjernesti(w/2,h/2+18,w*.455,w*.455*.42);c.drawPath(P,pn((.72,.46,.10) if guld else (.46,.10,.095)));c.drawPath(P,pn((.62,.44,.17),1,9));tx(c,navn,w/2,h/2+34,'osw',88,(.10,.05,.01) if guld else (.80,.62,.30),True)
        q=pn((.10,.05,.01) if guld else (.80,.62,.30),1,6)
        if guld: c.drawCircle(w/2,h/2+92,30,q);tx(c,'kr',w/2,h/2+104,'let',34,(.10,.05,.01),True)
        else: rk(c,w/2-32,h/2+70,64,44,(.80,.62,.30),7,1,6);c.drawCircle(w/2,h/2+92,12,q);rk(c,w/2-12,h/2+59,24,12,(.80,.62,.30),3)
        rk(c,4,4,w-8,h-8,(.50,.36,.15),0,1,7)
    a=Ark(900,900,f,papir=.02,seed=17+guld);m=a.m[0];r=np.random.default_rng(4);n=cv2.resize(r.random((300,300)).astype(np.float32),(900,900),interpolation=cv2.INTER_NEAREST);n=cv2.medianBlur((cv2.GaussianBlur(n,(0,0),1.4)*255).astype(np.uint8),5).astype(np.float32)/255
    m[...,:3]*=np.where(n>.60,1.9,np.where(n<.40,.55,1.))[...,None].astype(np.float32);a.m=_mk(m);return a
@functools.lru_cache(1)
def blistre():
    """pillekort med 0..10 tomme huller: (billeder, pillernes pladser i meter)"""
    a=ting('blister0')[0];b=ting('blister1')[0];h,w=a.shape[:2];r=np.random.default_rng(6).permutation(10);U=[a.copy()];C=[]
    # huller: 2 x 5, fundet i billedet (hvide piller)
    hv=(a[...,:3].min(2)>.45).astype(np.uint8);hv=cv2.morphologyEx(hv,cv2.MORPH_OPEN,np.ones((9,9)));n,_,S,Z=cv2.connectedComponentsWithStats(hv);P=[(Z[i][0],Z[i][1]) for i in range(1,n) if S[i][4]>500];P=sorted(P,key=lambda q:(round(q[1]/60),q[0]))[:10];yy,xx=np.mgrid[0:h,0:w];m=a.copy()
    for i in r:
        if i>=len(P): continue
        k=np.clip((78-np.hypot(xx-P[i][0],yy-P[i][1]))/4,0,1)[...,None].astype(np.float32);m=m*(1-k)+b*k;U.append(m.copy());C.append(((P[i][0]-w/2)/5000+.004,(P[i][1]-h/2)/5000+.004))
    return [_mk(q.astype(np.float32)) for q in U],C
class S16(Sc):
    """de kendte de popper PILLER, de rige de popper 'PAGNE: to stjernefliser"""
    a,b=37.95,40.95;gren=0.;EV=[(38.29,8),(38.63,20),(38.98,28),(39.58,10),(40.06,34),(40.38,26)];jl=.05;eks=1.18;D=1130
    def lysm(s,t): return ((.52,.44,.40),(.20,.215,.29))
    def kam(s,t):
        dx,dy=rys(t,s.EV);p=f1(39.12,39.33,t);z0=math.exp(-1.1*(1-ud3((t-38.0)/.40)));w=7*f1(40.36,40.45,t);return kam(540+s.D*p,960+(1290-960)*(1-ud3((t-38.0)/.40)),(1.+.03*(t-38)/3+.05*puls(t,38.98,.2)+.07*puls(t,40.06,.2))*z0,-.9*(1-ud3((t-38.0)/.40))+.05-.05*p*2+.02*(t-38),dx+w*math.sin(t*87),dy+w*math.cos(t*79))
    def byg(s):
        t=t_(15);D=s.D;g=jord('clean_asphalt',3000,2600,1500,.50,(.92,.95,1.12),seed=61,plet=.4).astype(np.float32);X0,Y0=-330,-340
        for x in list(range(0,3000,565)): g[:,max(0,x-3+375-X0*0-330+0):x+4+45]*=1.
        s.pl=Plade(np.clip(g,0,255).astype(np.uint8),X0,Y0);G=dict(col=(.98,.60,.06))
        s.ORD=linje([("DE",t(0)),("KENDTE,",t(1))],335,160,mb=820)+linje([("DE",t(2)),("POPPER",t(3))],522,160,mb=820)+linje([("PILLER,",t(4))],752,250,mb=900)+linje([("DE",t(5)),("RIGE,",t(6))],335,160,x=540+D,mb=820,**G)+linje([("DE",t(7)),("POPPER",t(8))],522,160,x=540+D,mb=820)+linje([("'PAGNE",t(9))],752,250,x=540+D,mb=900,**G)
        s.f0,s.f1_=flise('KENDT',0),flise('RIG',1);s.bk,s.bp=blistre();r=s.rng
        B=Blade(900,r,(-320,-330,2700,2250),st=(95,160));s.dæk(B,s.ORD,pad=6,ekstra=[(540,1310,380,350,38.03),(540+D,1310,380,350,39.36)]);s.ramme(B,-20,-1e4,1100+D,1650);k=s.rng.random(B.n)<.35;B.P0[k,0]-=7000
        gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>38.0]=(-1200,-3500);gu[f>39.33]=(1300,-3500);s.mu=Mund(s,[(w.t0,w.x,w.y+40,2300+w.h*7) for w in s.ORD]+[(38.03,540,1290,2600)],base=lambda q:(930-740*f1(39.15,39.35,q),1590),foelg=.05,vmax=.8,ud=40.0)
        s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.95)+[(38.02,540,1310,420,3300,700,.12),(39.36,540+D,1310,420,3300,700,.12)],gust=gu);s.gr=np.concatenate([grus(r,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.4)) for w in s.ORD]+[grus(r,[(38.63,742,1330,120,120,None),(38.98,742,1330,160,200,None)],60,col=((.9,.9,.88),(.7,.7,.72)),v=(300,1500))])
        # hvornaar hver pille popper
        tp=[38.63,38.66,38.70,38.80,38.98,39.00,39.03,39.06,39.09,39.12];s.pp=[(q,r.uniform(-1.9,-1.1)+(i%3-1)*.55,r.uniform(700,1500),r.uniform(1300,2300),r.uniform(-9,9)) for i,q in enumerate(tp)]
        # skum: draaber fra flaskehalsen
        s.BV=.56;s.BX,s.BY=668+D,1405;s.TX,s.TY=s.BX+math.sin(s.BV)*334,s.BY-math.cos(s.BV)*334;n=900;tt=40.06+r.random(n)**1.3*.75;a=s.BV-math.pi/2+r.normal(0,.20,n);v=r.uniform(900,4200,n);c=r.uniform(.75,1.05,n)
        s.dr=np.stack([tt,np.full(n,s.TX),np.full(n,s.TY),np.cos(a)*v,np.sin(a)*v,r.uniform(.25,.6,n),r.uniform(1.6,6.5,n),c,c*.97,c*.88,np.full(n,.9)],1)
    BL=(742,1335,2.75,.26)
    def under(s,o,Mc,t):
        D=s.D;s.f0.tegn(o,Mc,540,1300,.80,0.,z=1);s.f1_.tegn(o,Mc,540+D,1300,.80,0.,z=1)
        x,y,k,v=s.BL;n=sum(t>=q[0] for q in s.pp);h=.035*sum(puls(t,q[0],.05) for q in s.pp);laeg(o,s.bk[min(n,len(s.bk)-1)],Mc,x+math.cos(v)*.004*k*1000-math.sin(v)*.004*k*1000*-1,y+.004*k*1000,k/5*(1+h),v+h*.4)
    def over(s,o,Mc,t):
        x,y,k,v=s.BL;c,q=math.cos(v),math.sin(v)
        for i,(t0,r,vx,vz,w) in enumerate(s.pp):
            h=t-t0
            if h<0 or h>1.1 or i>=len(s.bp): continue
            mx,my=s.bp[i];mx*=k*1000;my*=k*1000;z=max(0.,vz*h-2300*h*h);X=x+c*mx-q*my+math.cos(r)*vx*h;Y=y+q*mx+c*my+math.sin(r)*vx*h;tg(o,'pille',Mc,X,Y,k*1.02*(1+z/620),w*h*.6,fx=.35+.65*abs(math.cos(h*w*1.7)),skyg=6+z)
        jt=puls(t,40.06,.12);tg(o,'flaske3',Mc,s.BX-math.sin(s.BV)*30*jt+3*math.sin(t*70)*(39.8<t<40.06),s.BY+math.cos(s.BV)*30*jt,2.1,s.BV,skyg=14)
        h=t-40.06
        if 0<=h<.6: z=900*h;e=3600*h;tg(o,'prop',Mc,s.TX+math.sin(s.BV)*e*.60,s.TY-math.cos(s.BV)*e*.75,2.3*(1+5.5*h+20*h*h),h*17,skyg=20+z)
    def efter(s,o,Mc,t):
        h=t-40.06
        if h>=0:
            X,Y=pkt(Mc,s.TX,s.TY);v=s.BV+zv(Mc)[1];k=min(h/.10,1.);f=fane(X,Y,math.sin(v),-math.cos(v),300+2600*h,20,70+300*h,3.2*k);h2=max(0.,t-40.38);g=f
            roeg(o,t,g,vind=(500,-1500),col=(1.05,1.02,.94),st=1.,sk=.42,taerskel=.20,seed=15);_korn(o,s.dr,Mc,t,3.2)
        if t<38.42: d=ud3((t-38.0+.017)/.40)-ud3((t-38.0-.017)/.40);drejsloer(o,.9*d,z=-1.1*d,cx=540,cy=960)
        if 39.12<t<39.33: pisk(o,s.D*(f1(39.12,39.33,t+1/60)-f1(39.12,39.33,t-1/60))*.55)
@functools.lru_cache(1)
def baeger():
    def f(c,w,h):
        P=skia.Path();P.moveTo(0,0);P.lineTo(w,0);P.lineTo(w*.86,h);P.lineTo(w*.14,h);P.close();c.clipPath(P,True);rk(c,0,0,w,h,(.86,.84,.80));n=7
        for i in range(n):
            if i%2==0: Q=skia.Path();a,b=i/n,(i+1)/n;g=lambda u:.14+.72*u;Q.moveTo(a*w,0);Q.lineTo(b*w,0);Q.lineTo(g(b)*w,h);Q.lineTo(g(a)*w,h);Q.close();c.drawPath(Q,pn((.62,.020,.016)))
        c.drawOval(skia.Rect.MakeXYWH(w*.24,h*.34,w*.52,h*.30),pn((.90,.88,.83)));tx(c,'POP',w/2,h*.535,'ark',w*.17,(.62,.020,.016),True);rk(c,0,0,w,14,(.95,.93,.9))
        p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(w,0)],[skia.Color4f(0,0,0,.42).toColor(),skia.Color4f(0,0,0,0).toColor(),skia.Color4f(1,1,1,.10).toColor(),skia.Color4f(0,0,0,.45).toColor()],[0.,.38,.55,1.]));c.drawRect(skia.Rect.MakeWH(w,h),p)
    return Ark(430,520,f,papir=.02,seed=2)
def pop(B,rng,k=.18):
    """goer et bladsaet til popcorn"""
    B.mip=popmip();B.kort=rng.integers(0,6,B.n).astype(np.int32);e=rng.uniform(.86,1.10,B.n)[:,None];B.tint=(np.array([[1.,.985,.93]])*e).astype(np.float32);B.kr=B.kr*.3;B.vk=k;B.P0[:,4]=rng.uniform(0,.3,B.n);return B
def flad(B):
    """popcorn vipper mindre end blade"""
    q=B.ud[...,4];B.ud[...,4]=.55*np.sin(q);return B
class S17(Sc):
    """det maa vaere det, de unge kalder POPKULTUR: popcorn i stedet for blade paa den roede loeber"""
    a,b=40.55,44.30;lys='dag';gren=0.;EV=[(41.42,8),(42.10,8),(42.44,34),(42.785,12),(43.13,14),(43.475,12),(43.82,10)];jl=.09
    def lysm(s,t): return ((1.10,1.02,.92),(.34,.35,.38))
    def kam(s,t): dx,dy=rys(t,s.EV);return kam(540,960,1.09-.07*ud3((t-40.7)/.8)+.06*puls(t,42.44,.2)+.022*sum(puls(t,q,.10) for q in (42.785,13e9,43.13,43.475,43.82)),-.05+.03*(t-40.7),dx,dy)
    def byg(s):
        t=t_(16);r=s.rng;h,w=2600,1800;g=np.ones((h,w,3),np.float32)*np.array([.235,.010,.014],np.float32);n=r.normal(0,1,(h,w)).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),1.)*2.2;st_=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),sigmaX=5,sigmaY=.8)*3.;g*=np.clip(1+.26*n+.16*st_+(stoej(h,w,330,5)-.5)*.5,.25,2.)[...,None]
        for x in (118+360,962+360): g[:,x-7:x+7]=g[:,x-7:x+7]*.25+np.array([.60,.36,.07],np.float32)*.75*np.clip(1+.3*n[:,x-7:x+7],.3,2)[...,None]
        s.pl=Plade(til8(g),-360,-340);s.ORD=linje([("DET",t(0)),("MÅ",t(1)),("VÆRE",t(2)),("DET,",t(3))],332,122,mb=800)+linje([("DE",t(4)),("UNGE",t(5)),("KALDER",t(6))],486,122,mb=800);s.ORD+=[Ord("KULTUR",540,1048,230,t(7)+.03,col=(.98,.66,.10),slid=.08)]
        B=pop(Blade(980,r,(-300,-330,1400,2260),st=(72,112),lag=8.),r);s.dæk(B,s.ORD,pad=4,ekstra=[(540,750,330,190,42.40)]);s.ramme(B,60,-1e4,1020,1230);gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>t(0)]=(1300,-3700)
        s.mu=Mund(s,[(w.t0,w.x,w.y+40,2700+w.h*7) for w in s.ORD]+[(42.40,540,800,6500)],base=(330,1500),foelg=.12);DY=s.mu.dy();sl=[42.785,43.13,43.475,43.82];ST=s.stoed(s.ORD[:-1],1.1)+[(42.38,540,800,560,5200,1500,.14)]
        s.bl=[flad(B.koer(s.a,s.F,DY,ST,gust=gu))]
        m=ordflade('POP',292,f='let',straek=1.0,mel=.045,tyk=0);m=cv2.erode(m,np.ones((9,9)));P=pop(Samling(760,r,m,540-m.shape[1]/2,752-.7*292,t(7),st=(33,47),ind=.40,skala=.6,styrke=3000.,loeft=1500.),r);P.rel[:]=1e9;q=r.random(P.n)<.13;P.rel[q]=r.choice(sl,q.sum());P.klar(s.a,s.F,None,[(u,540,760,520,1500,3400,.06) for u in sl]);P.rv[...,4]=.5*np.sin(P.rv[...,4]);s.bl.append(flad(P))
        s.gr=np.concatenate([grus(r,[(w.t0,w.x,w.y,w.w,w.h,None)],int(20+w.h*.3),col=((.30,.02,.02),(.9,.85,.7),(.6,.05,.04))) for w in s.ORD]+[grus(r,[(u,540,760,620,300,None)],70,col=((.95,.9,.75),(.85,.55,.12)),v=(500,2600)) for u in [42.44]+sl]);s.bg=baeger()
    def under(s,o,Mc,t): pass
    def over(s,o,Mc,t): h=puls(t,42.44,.10)+.4*puls(t,43.13,.1);s.bg.tegn(o,Mc,800+8*h,1500-12*h,.92*(1+.03*h),2.25+.05*h,z=26)
@functools.lru_cache(1)
def byskilt():
    def f(c,w,h):
        rk(c,0,0,w,h,(.86,.86,.85),22);rk(c,9,9,w-18,h-18,(.010,.010,.012),16,1,9);p=pn((.010,.010,.012));y=h*.56
        # silhuet: fyr, kirke, huse
        rk(c,70,y-8,w-140,8,(.01,.01,.012))
        for x,b,hh in ((90,60,40),(150,46,58),(330,62,44),(392,50,62),(500,64,46),(566,52,38)):
            rk(c,x,y-hh,b,hh,(.01,.01,.012));P=skia.Path();P.moveTo(x-5,y-hh);P.lineTo(x+b/2,y-hh-26);P.lineTo(x+b+5,y-hh);P.close();c.drawPath(P,p)
        rk(c,236,y-108,30,108,(.01,.01,.012));rk(c,230,y-118,42,12,(.01,.01,.012));rk(c,241,y-140,20,24,(.01,.01,.012));P=skia.Path();P.moveTo(237,y-140);P.lineTo(251,y-156);P.lineTo(265,y-140);P.close();c.drawPath(P,p);rk(c,452,y-92,34,92,(.01,.01,.012));P=skia.Path();P.moveTo(446,y-92);P.lineTo(469,y-150);P.lineTo(492,y-92);P.close();c.drawPath(P,p)
        tx(c,'Skagen',w/2,h*.88,'let',88,(.01,.01,.012),True)
    return Ark(690,330,f,rund=22,papir=.02,seed=7)
@functools.lru_cache(1)
def sandorm():
    """traktorbussen paa Grenen set oppefra"""
    def f(c,w,h):
        rk(c,34,0,92,96,(.05,.12,.34),12);rk(c,46,34,68,42,(.60,.66,.70),8);[rk(c,x,y,22,b,(.012,.012,.012),6) for x,y,b in ((14,46,56),(124,46,56),(22,4,30),(116,4,30))]
        rk(c,72,94,16,30,(.05,.05,.05));rk(c,16,120,128,250,(.42,.030,.022),16);rk(c,26,132,108,226,(.70,.68,.64),10);[rk(c,34,144+i*42,92,30,(.55,.54,.51),5) for i in range(5)]
    return Ark(160,374,f,rund=0,papir=.03,seed=9)
LYSSAND=1.22
class S18(Sc):
    """paa toppen, og vi deler vande ligesom SKAGEN goer: Grenen fra luften, to have moedes"""
    a,b=43.72,47.85;gren=0.;EV=[(44.16,8),(45.23,18),(45.89,30),(46.33,10)];jl=.30;hk=1500.
    def lysm(s,t): return ((1.06,1.00,.88),(.24,.27,.33))
    def kam(s,t): dx,dy=rys(t,s.EV,.7);return kam(540,960,1.16-.14*ud3((t-43.8)/1.3)-.012*(t-44)+.03*puls(t,45.89,.25),.07-.035*(t-43.8),dx,dy)
    def byg(s):
        t=t_(17);r=s.rng;s.pl=Plade(jord('aerial_beach_01',2200,2900,1300,LYSSAND,(1.10,1.0,.80),seed=71,plet=.14,maet=.8,kontr=.8),-560,-490);K=dict(stil='grav')
        s.ORD=linje([("PÅ",t(0)),("TOPPEN",t(1))],408,140,mb=560,**K)+linje([("OG",t(2)),("VI",t(3)),("DELER",t(4)),("VANDE",t(5))],572,130,mb=770,**K)+linje([("LIGESOM",t(6))],716,120,mb=700,**K)+linje([("SKAGEN",t(7))],905,275,mb=810,**K)+linje([("GØR",t(8))],1106,135,mb=700,**K)
        B=Blade(70,r,(-200,-100,1280,2000),st=(40,64),skala=.6);x,y=B.P0[:,0],B.P0[:,1];s.dæk(B,s.ORD,resten=1e9);k=np.abs(x-540)>400;B.P0[k,0]+=9000
        s.mu=Mund(s,[(w.t0,w.x,w.y+40,2300+w.h*6) for w in s.ORD]+[(45.86,540,1410,2200)],base=(850,1640),foelg=.08,vmax=.75);s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.7))
        s.gr=np.concatenate([grus(r,[(w.t0+u,w.x,w.y,w.w,w.h,None)],int(110+w.h*.9),col=((.55,.44,.30),(.40,.31,.20),(.80,.68,.50)),liv=(.3,.9),st=(1.1,3.),v=(300,1900)) for w in s.ORD for u in (0,.05)]);s.sk=byskilt();s.so=sandorm();s.md=maerke(230,90,_maage)
    def kyst(s,x,y,t):
        dx=x-540-26*np.sin(y*.005+1);f=dx*dx/(452.*452.)-(y-232)/300.;d1=f/np.sqrt((2*dx/(452.*452.))**2+(1/300.)**2);d=np.maximum(d1,np.abs(dx)-452-np.maximum(y-700,0)*.035);q=slag(t,4)*2*math.pi;return d+(_fbm(x*.20+9,y*.20+3,4)-.45)*92-14*math.sin(q+1)-60*math.exp(-((t-45.36)/.24)**2)
    def under(s,o,Mc,t):
        a,b,tx_,c,d_,ty=Mc;D=a*d_-b*c;yy,xx=_HX;X=(d_*(xx-tx_)-b*(yy-ty))/D;Y=(-c*(xx-tx_)+a*(yy-ty))/D;d=s.kyst(X,Y,t);vm=d>-95
        n1=_fbm(X*.55+t*7,Y*.55-t*5,5,t*.8);n2=_fbm(X*.26-t*4,Y*.26+t*6,4,t*.5);bl=np.zeros(d.shape+(3,),np.float32)
        side=1/(1+np.exp(-(X-540-60*np.sin(Y*.006+t))/70.));dyb=np.array([.016,.085,.105],np.float32)*(1-side[...,None])+np.array([.012,.120,.200],np.float32)*side[...,None];lav=np.array([.115,.330,.300],np.float32);k=np.exp(-np.maximum(d,0)/120)[...,None];bl=dyb*(1-k)+lav*k
        gx=cv2.Sobel(n1,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(n1,cv2.CV_32F,0,1,ksize=3);sol=np.clip((gx+gy)*-3.6,-1,1.6);bl*=(1+.55*sol)[...,None]
        ph=(d+118*t)/104+n2*1.5;fr=ph-np.floor(ph);n3=_fbm(X*1.7+40,Y*1.7-t*9,4,t*1.1);kam_=np.exp(-(np.maximum(fr-.5,0)/.05+np.maximum(.5-fr,0)/.17)**1.5);bryd=np.clip((n1-.44)*5+(n3-.47)*3.2,0,1);sk1=kam_*bryd*np.clip(1.1-d/380,0,1)*(d>0);bl*=(1+.35*np.exp(-((fr-.36)/.07)**2)*np.clip(1-d/500,0,1))[...,None]
        kant=np.exp(-(np.maximum(d-4,0)/9)**2)*(d>-2)*np.clip(.25+1.5*(n3-.25),0,1);blonde=np.clip(1-np.abs(n3-.47)/.035,0,1)*np.clip(1-d/95,0,1)*(d>0)*.55;gl=np.clip(sol-.95,0,1)*1.5*np.clip(d/120,0,1);sku=np.clip(sk1*1.05+kant+blonde,0,1)
        al=np.clip(1-np.exp(-np.maximum(d,0)/34.),0,1)*(d>0);vaad=np.exp(-np.maximum(-d,0)/38.)*.50*(d<=0)+.42*(d>0)
        R=lambda m: cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
        o*=(1-R(vaad))[...,None];A=R(al)[...,None];o*=1-A;o+=A*R(bl);S=R(cv2.GaussianBlur(sku.astype(np.float32),(0,0),.7))[...,None];o*=1-S;o+=S*np.array([.86,.90,.90],np.float32);o+=R(gl)[...,None]*.55
    def midt(s,o,Mc,t):
        # hjulspor, sandormen og skiltet
        q=t-43.8;x,y=262,1700-46*q;s.so.tegn(o,Mc,x,y,.40,.02,z=9);e=ud3((t-45.80)/.10)
        if e>0: s.sk.tegn(o,Mc,560,1400,.82*(1.35-.35*e),-.07+.02*math.sin((t-45.9)*30)*puls(t,45.9,.12),al=min(1,e*1.6),z=6+90*(1-e))
    def oeverst(s,o,Mc,t):
        for i,(x0,y0,vx,vy,z,k) in enumerate(((-260,1250,330,-120,210,.62),(1290,420,-290,60,260,.55),(-500,700,390,30,320,.72))):
            q=t-43.9;x,y=x0+vx*q,y0+vy*q;f=.72+.28*math.sin(t*9+i*2);v=math.atan2(vy,vx)+math.pi/2;laeg(o,s.md[1],Mc,x+SK[0]*z,y+SK[1]*z,k,v,.42,1.,f,1.);laeg(o,s.md[0],Mc,x,y,k,v,1.,1.,f,1.)
_HX=np.mgrid[0:H//2,0:W//2].astype(np.float32)*2+1
def _maage(c,w,h):
    p=pn((.86,.87,.88));P=skia.Path();P.moveTo(6,40);P.cubicTo(50,12,84,16,115,30);P.cubicTo(146,16,180,12,224,40);P.cubicTo(180,30,150,38,128,52);P.lineTo(121,82);P.lineTo(109,82);P.lineTo(102,52);P.cubicTo(80,38,50,30,6,40);P.close();c.drawPath(P,p);q=pn((.10,.10,.11));[c.drawPath(_t(a),q) for a in (((6,40),(34,25),(30,34)),((224,40),(196,25),(200,34)))];c.drawOval(skia.Rect.MakeXYWH(107,12,16,30),p);c.drawOval(skia.Rect.MakeXYWH(112,6,6,10),pn((.9,.45,.04)))
def _t(a): P=skia.Path();P.moveTo(*a[0]);[P.lineTo(*q) for q in a[1:]];P.close();return P
@functools.lru_cache(1)
def _kalbilleder():
    """billederne paa kalenderbladene: de rigtige scener. 23. = Skagen lige nu, 22. = samme fliser som i starten"""
    from scA import S2
    a=S18().tegn(47.42);b=S2().tegn(4.35);return [cv2.resize(np.clip(q,0,1.6),(470,836),interpolation=cv2.INTER_AREA) for q in (a,b)]
def kalender(i,dag,tal):
    def f(c,w,h):
        rk(c,0,0,w,h,(.83,.82,.78));rk(c,20,872,w-40,4,(.05,.05,.05));tx(c,dag,28,944,'osw',50,(.03,.03,.03));tx(c,'DECEMBER',28,1000,'osw',50,(.72,.10,.012));tx(c,tal,w-28-bred(tal,'ark',168),1006,'ark',168,(.03,.03,.03));tx(c,'i dag: lidt for blæst' if i==0 else 'i går: også lidt for blæst',28,1058,'haand',48,(.02,.05,.30))
        [c.drawCircle(40+k*(w-80)/11,9,6,pn((.10,.10,.10))) for k in range(12)]
    a=Ark(510,1080,f,papir=.02,seed=30+i);m=a.m[0];m[20:856,20:490,:3]=_kalbilleder()[i];a.m=_mk(m);return a
class S19(Sc):
    """men vi var her ogsaa DAGEN FOER: Skagen var et kalenderblad. Vinden river det af, og dagen foer ser ud som i dag"""
    a,b=47.40,49.70;lys='gylden';gren=.62;grens=1;EV=[(47.60,8),(48.16,8),(48.66,24),(49.06,12)];jl=.13;KX,KY=540,1262
    def kam(s,t): dx,dy=rys(t,s.EV);k=math.exp(math.log(1080/470.)*(1-ud3((t-47.42)/.40))) if t>47.42 else 1080/470.;e=(k-1)/(1080/470.-1);return kam(540,960+(s.KY-540+20+418-960)*e,k*(1+.02*(t-47.4)*(1-e)),.035*(1-e)-.02*(t-47.5)*(1-e),dx*(1-e),dy*(1-e))
    def byg(s):
        t=t_(18);s.pl=Plade(jord('concrete_tiles_02',2500,1680,2500,1.12,(1.04,1.,.94),seed=4,off=(380,300)),-300,-290);s.ORD=linje([("MEN",t(0)),("VI",t(1)),("VAR",t(2)),("HER",t(3))],335,150,mb=880,slid=.26)+linje([("OGSÅ",t(4)),("DAGEN",t(5)),("FØR",t(6))],535,165,mb=930,slid=.22,col=(.98,.60,.08))
        B=Blade(240,s.rng,(-300,-280,1380,2200),st=(170,270),skala=1.);s.dæk(B,s.ORD,pad=0);s.ramme(B,-40,-1e4,1120,1700);gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>47.55]=(1200,-4200);s.mu=Mund(s,[(w.t0,w.x,w.y+60,2600+w.h*8) for w in s.ORD]+[(48.62,540,1300,7000)],base=(960,1560),foelg=.05,vmax=.95,ind=47.5)
        s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.95),gust=gu);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.4)) for w in s.ORD]);s.k0,s.k1=kalender(0,'ONSDAG','23'),kalender(1,'TIRSDAG','22')
    def under(s,o,Mc,t): tg(o,'glas2',Mc,128,1500,3.0,.4);tg(o,'flaske1',Mc,962,1120,1.9,.22)
    def efter(s,o,Mc,t):
        h=t-48.62;s.k1.tegn(o,Mc,s.KX,s.KY,1.,.0,z=5,lys=.92) if t>47.9 else None
        if h<0: fl=0 if t<47.95 else .5*math.sin(t*31)*min((t-47.95)*2,1);s.k0.tegn(o,Mc,s.KX,s.KY,1.,.012*fl,fy=1-.012*abs(fl),z=5+5*abs(fl))
        elif h<.62: k=1+.5*h+2.0*h*h;s.k0.tegn(o,Mc,s.KX-700*h-7600*h*h,s.KY+60*h+300*h*h,k,-1.1*h-2.2*h*h,fx=1-.30*math.sin(h*9)**2,z=10+500*h)
        s.mu.tegn(o,t,lys=1.1)
class S20(Sc):
    """de aeldre siger, at man ikk' ka' vaere EVIGT UNG: hinkerude med aldre; den gamle mands skygge begynder at hoppe"""
    a,b=49.25,52.75;gren=.22;grens=4;EV=[(49.70,6),(50.43,6),(51.44,16),(51.89,28),(52.235,14),(52.58,14)];jl=.16;eks=1.04
    def lysm(s,t): return ((1.30,1.06,.74),(.33,.37,.46))
    def kam(s,t): dx,dy=rys(t,s.EV);return kam(540,960,1.03+.02*(t-49.5)/3+.05*puls(t,51.89,.2),-.045+.028*(t-49.5),dx,dy)
    FE=((540,1800,'10'),(540-92,1622,'20'),(540+92,1622,'30'),(540,1444,'40'),(540-92,1266,'50'),(540+92,1266,'60'),(540,1088,'70'))
    def byg(s):
        t=t_(19);w,h=1900,2700;X0,Y0=-410,-390;g=jord('asphalt_02',w,h,1700,1.42,(.98,1.,1.04),seed=81,plet=.25).astype(np.float32);f=Flade(w,h);c=f.c;c.translate(-X0,-Y0);F=[(.95,.95,.92),(.98,.55,.10),(.95,.95,.92),(.98,.80,.12),(.20,.62,.95),(.95,.95,.92),(.98,.36,.40)]
        for (x,y,n),q in zip(s.FE,F): c.drawRect(skia.Rect.MakeXYWH(x-(88 if x!=540 else 92),y-86,176 if x!=540 else 184,172),pn(q,1,13));tx(c,n,x,y+44,'vej',128,q,True)
        c.drawArc(skia.Rect.MakeXYWH(540-130,1002-128,260,256),180,180,False,pn((.95,.95,.92),1,13));q=pn((.98,.55,.10),1,13);P=skia.Path();P.moveTo(540,950);P.cubicTo(575,905,625,915,625,950);P.cubicTo(625,985,575,995,540,950);P.cubicTo(505,905,455,915,455,950);P.cubicTo(455,985,505,995,540,950);c.drawPath(P,q)
        m=f.arr();n3=stoej(h,w,3.2,9,1);n1=stoej(h,w,60,10,4);a=np.clip(m[...,3]*1.1-(n3*.70+n1*.30)*.62,0,.42)/.42*.90;col=m[...,:3]/np.maximum(m[...,3:],.01);g=LUT[np.clip(g,0,255).astype(np.uint8)];g=g*(1-a[...,None])+a[...,None]*col;s.pl=Plade(til8(g),X0,Y0);K=dict(stil='kridt',col=(.95,.95,.92));CO=[(.98,.55,.10),(.98,.80,.12),(.20,.62,.95),(.98,.36,.40),(.40,.85,.35)]
        s.ORD=linje([("DE",t(0)),("ÆLDRE",t(1)),("SIGER,",t(2))],318,140,mb=880,**K)+linje([("AT",t(3)),("MAN",t(4)),("IKK'",t(5)),("KA'",t(6)),("VÆRE",t(7))],478,128,mb=868,**K)
        L=linje([(q,t(8)+.012*i) for i,q in enumerate("EVIGT")]+[(' ',0)]+[(q,t(9)+.012*i) for i,q in enumerate("UNG")],690,245,mb=905,sp=.035,**K);L=[q for q in L if q.txt!=' '];[setattr(q,'col',np.array(CO[(i*2)%5],np.float32)) for i,q in enumerate(L)];s.ORD+=L
        B=Blade(640,s.rng,(-300,-320,1400,2250),st=(100,165));s.dæk(B,s.ORD,pad=4);s.ramme(B,20,-1e4,1060,835);x,y=B.P0[:,0],B.P0[:,1];k=(np.abs(x-540)<270)&(y>840);B.P0[k,0]+=6000;gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>49.5]=(-1200,-3500)
        s.mu=Mund(s,[(w.t0,w.x,w.y+40,2400+w.h*7) for w in s.ORD],base=(170,1560),foelg=.08,vmax=.8);s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD[:8],.95)+[(t(8)-.05,380,700,420,3600,800,.12),(t(9)-.05,820,700,400,3600,800,.12)],gust=gu);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(20+w.h*.3),col=((.8,.8,.78),tuple(w.col),(.10,.10,.10))) for w in s.ORD])
    HOP=((51.89,'s_barn0',810,1500),(52.235,'s_barn1',800,1330),(52.58,'s_barn0',800,1180))
    def over(s,o,Mc,t):
        """skyggerne: den gamle mand til 'evigt', saa hopper skyggen som et barn paa slagene"""
        def sky(n,x,y,h,v,al,sp=1.):
            m,g=ting(n),_blod(n);k=h/m[0].shape[0];laeg(o,g,Mc,x+math.sin(v)*h/2,y-math.cos(v)*h/2,k,v,al,0.,sp,1.)
        T=51.80
        if t<T: ind=ud3((t-49.42)/.45);nik=.035*math.sin((t-49.5)*9)*(t<51.2)+.02*math.sin(t*3);ry=.10*f1(51.44,51.78,t);sky('s_gammel',985+500*(1-ind),1660,980*(1-ry),-.30+nik,.80*ind,1+ry)
        else:
            q=[h for h in s.HOP if h[0]-.10<=t][-1] if t>=s.HOP[0][0]-.10 else s.HOP[0];u=t-(q[0]-.10);z=max(0.,math.sin(min(u/.31,1.)*math.pi));sky(q[1],q[2]-90*z,q[3]+120-95*z,760*(1+.05*z),-.30+.10*math.sin(t*6),.82*(1-.18*z),1.)
@functools.lru_cache(8)
def _blod(n):
    a=ting(n)[0][...,3];q=np.zeros(a.shape+(4,),np.float32);q[...,3]=cv2.GaussianBlur(a,(0,0),2.6);return _mk(q)
class Mal(Ord):
    """tegning malet paa jorden (flere farver), afsloeres fra venstre"""
    def __init__(s,w,h,x,y,t0,tegn,d=.12,v=0.):
        f=Flade(w,h);tegn(f.c,w,h);a=f.arr();m=a[...,3];q=int(t0*100);n1=stoej(h,w,46,q%977,5);n3=stoej(h,w,3.2,q%551,1);k=np.clip(m*1.1-(n3*.70+n1*.30)*.50,0,.50)/.50*.96;s.q=np.dstack([a[...,:3]/np.maximum(m[...,None],.01)*k[...,None],k]).astype(np.float32);R=np.arange(w,dtype=np.float32)[None]/w*.8+n1*.3;s.R=((R-R.min())/(R.max()-R.min())).astype(np.float32);s.x,s.y,s.w,s.h,s.t0,s.d,s.v,s.slut=x,y,w,h,t0,d,v,1e9;s.col=(1,1,1);s.stil='kridt'
    def tegn(s,o,Mc,t,lysm=.12):
        p=(t-s.t0+.035)/s.d
        if p<=0: return
        a,b,tx_,c,d,ty=Mc;X,Y=pkt(Mc,s.x,s.y);hx=.5*(abs(a)*s.w+abs(b)*s.h)+2;hy=.5*(abs(c)*s.w+abs(d)*s.h)+2;x0,x1,y0,y1=int(max(0,X-hx)),int(min(W,X+hx)),int(max(0,Y-hy)),int(min(H,Y+hy))
        if x1-x0<2 or y1-y0<2: return
        Q=np.array([[a,b,X-a*s.w/2-b*s.h/2-x0],[c,d,Y-c*s.w/2-d*s.h/2-y0]]);R=o[y0:y1,x0:x1];m=cv2.warpAffine(s.q,Q,(x1-x0,y1-y0),flags=cv2.INTER_AREA)
        if p<1.25: m*=np.clip((p*1.25-cv2.warpAffine(s.R,Q,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR))/.2,0,1)[...,None]
        g=np.clip(R.mean(2)/lysm,.35,1.7);R*=1-m[...,3:];R+=m[...,:3]*(.62+.38*g)[...,None]*(1+.5*math.exp(-max(0,t-s.t0)/.09))
class Krone(Blade):
    """traekroner set oppefra: kupler af smaa blade i hoejden (parallakse og skygge fra motoren)"""
    def __init__(s,rng,T):
        n=[int(r*r/92) for _,_,r,_ in T];N_=sum(n);super().__init__(N_,rng,(0,0,1,1),st=(36,62));P=[];K=[];C=[]
        for (x,y,r,v),k in zip(T,n):
            a=rng.uniform(0,2*np.pi,k);d=np.sqrt(rng.random(k))*r*(1+.10*np.sin(a*5+x)+.06*np.sin(a*9+y));z=np.sqrt(np.maximum(1-(d/r/1.12)**2,0));p=np.zeros((k,10));p[:,0]=x+np.cos(a)*d;p[:,1]=y+np.sin(a)*d;p[:,2]=40+z*r*.72+rng.uniform(-14,14,k);p[:,3]=rng.uniform(0,6.28,k);p[:,4]=np.abs(rng.normal(0,.4,k));p[:,5]=rng.uniform(0,6.28,k);p[:,9]=1.;l=np.clip(.46+.60*(-np.cos(a)*d/r*.62-np.sin(a)*d/r*.62)+.34*z,.26,1.25)*rng.uniform(.75,1.15,k);P.append(p);K.append(udvalg(rng,k,v));C.append(l)
        P,K,C=np.concatenate(P),np.concatenate(K),np.concatenate(C);i=np.argsort(P[:,2]);s.P0=P[i];s.kort=K[i].astype(np.int32);s.tint=(C[i][:,None]*np.array([[1.,.97,.92]])).astype(np.float32);s.fa=rng.uniform(0,6.28,N_)
    def til(s,t): P=s.P0.copy();P[:,0]+=3.5*np.sin(t*2.1+s.P0[:,0]*.01)+2*np.sin(t*6+s.fa);P[:,1]+=3*np.cos(t*1.8+s.P0[:,1]*.012)+2*np.cos(t*5.3+s.fa);P[:,4]+=.10*np.sin(t*7+s.fa);return P
def _hjerte(c,x,y,r,col): P=skia.Path();P.moveTo(x,y+r*.95);P.cubicTo(x-r*1.5,y-.1*r,x-r*.85,y-r*1.15,x,y-r*.35);P.cubicTo(x+r*.85,y-r*1.15,x+r*1.5,y-.1*r,x,y+r*.95);c.drawPath(P,pn(col))
def raekke(i,ordet,sub,t0,y):
    def f(c,w,h):
        hv=(.96,.96,.93)
        if i==0: _hjerte(c,72,h*.50,50,(.95,.05,.05))
        elif i==1: c.drawCircle(72,h*.5,47,pn(hv,1,11));rk(c,72-24,h*.5-5.5,48,11,hv,4);rk(c,72-5.5,h*.5-24,11,48,hv,4)
        else:
            P=skia.Path();P.addRoundRect(skia.Rect.MakeXYWH(20,h*.5-46,104,76),24,24);c.drawPath(P,pn(hv));P=skia.Path();P.moveTo(44,h*.5+24);P.lineTo(40,h*.5+58);P.lineTo(78,h*.5+26);P.close();c.drawPath(P,pn(hv));[c.drawCircle(50+22*k,h*.5-8,7,pn((.06,.10,.03))) for k in range(3)]
        st=140;b=bred(ordet,'vej',st);tx(c,ordet,150,h*.5+cap('vej')*st/2,'vej',st,hv);tx(c,sub,150+b+26,h*.5+24,'haand',76,(1.,.72,.12))
    return Mal(860,150,560,y,t0,f)
class S21(Sc):
    """saa jeg FLYVER HOEJT som Peter Pan goer: op over parken, skyggen flyver forbi, slutkortet er malet paa plaenen, og saa dykker vi ned i bladbunken (= starten)"""
    a,b=52.35,55.00;gren=0.;hk=2600.;EV=[(53.10,8),(53.38,22),(54.16,10),(54.51,8)];jl=.16;eks=1.15;BU=(540,1640)
    def lysm(s,t): return ((1.34,1.08,.74),(.30,.35,.46))
    def kam(s,t):
        dx,dy=rys(t,s.EV);q=ud3((t-52.40)/1.02);k=max(0.,(t-54.52)/.36)**2.3;z=math.exp(.98*(1-q))*(1-.035*(t-52.4)/2.1)*math.exp(1.32*k);e=min(1.,k*1.15);return kam(540+(s.BU[0]-540)*e,960+(s.BU[1]-960)*e,z,.30*(1-q)-.05+.05*q+.35*k,dx,dy)
    def byg(s):
        t=t_(20);r=s.rng;w,h=2600,3400;X0,Y0=-760,-740;g=jord('leafy_grass',w,h,820,.60,(.68,1.02,.52),seed=91,plet=.35,maet=.75).astype(np.float32);sti=jord('grass_path_2',w,h,900,1.15,(1.05,1.,.90),seed=92).astype(np.float32);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);xx+=X0;yy+=Y0;n=stoej(h,w,60,14,4)
        c=783+20*np.sin(xx*.0042+.6);d=np.abs(yy-c)-29+(n-.5)*22;m=1/(1+np.exp(np.clip(d/3.5,-40,40)));g=g*(1-m[...,None])+sti*m[...,None];s.pl=Plade(np.clip(g,0,255).astype(np.uint8),X0,Y0);K=dict(stil='kridt',col=(.97,.97,.94))
        s.ORD=linje([("SÅ",t(0)),("JEG",t(1)),("FLYVER",t(2))],318,140,mb=800,**K)+linje([("HØJT",t(3))],508,225,mb=800,stil='kridt',col=(1.,.66,.08))+linje([("SOM",t(4)),("PETER",t(5)),("PAN",t(6)),("GØR",t(7))],671,116,mb=820,**K)
        s.RK=[raekke(0,'LIKE','hvis den ramte',52.92,893),raekke(1,'FØLG','for mere',53.20,1062),raekke(2,'SKRIV','hvad du synes',53.46,1220),Mal(860,110,560,1338,53.66,lambda c,w,h: tx(c,'og ønsk det næste nummer',150,h*.5+24,'haand',76,(1.,.72,.12)))];s.ORD+=s.RK
        gul,ora,roe=dict(gul=.8,orange=.2),dict(orange=.7,brun=.3),dict(roed=.5,orange=.3,brun=.2);s.kr=Krone(r,[(-95,430,215,ora),(1205,250,225,gul),(1185,830,190,roe),(-85,960,205,gul),(1175,1390,205,ora),(-60,1560,230,roe),(1110,1900,235,gul),(20,60,200,roe),(560,-150,240,ora),(1350,560,190,ora),(-330,700,220,gul),(100,2080,240,ora)])
        B=Blade(2300,r,(-560,-560,1640,2450),st=(30,48),skala=.6);s.dæk(B,s.ORD,pad=2);s.ramme(B,60,-1e4,1020,1480,boelge=40);gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>52.7]=(380,-1000)
        s.mu=Mund(s,[(w.t0,w.x,w.y+40,2300+w.h*6) for w in s.ORD],base=(215,1650),foelg=.10,vmax=.8,ind=52.55,ud=54.3);bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.8),gust=gu)
        n=1500;C=Blade(n,r,(0,0,1,1),st=(32,50),skala=.6);a=r.uniform(0,6.28,n);d=np.sqrt(r.random(n))*215*(1+.08*np.sin(a*5));C.P0[:,0]=s.BU[0]+np.cos(a)*d;C.P0[:,1]=s.BU[1]+np.sin(a)*d*.94;C.P0[:,2]=np.maximum(0,1-(d/225)**2)*46+r.uniform(0,10,n);C.P0=C.P0[np.argsort(C.P0[:,2])];C.rel[:]=1e9;C.koer(s.a,s.F,None);s.bl=[bl,C,s.kr]
        # guldstoev efter skyggen
        n=420;u=r.random(n);tt=53.72+u*.85;x,y=s.sti(tt);P=np.zeros((n,11));P[:,0]=tt+.02;P[:,1]=x+r.normal(0,60,n);P[:,2]=y+r.normal(0,60,n);P[:,3]=r.normal(-60,90,n);P[:,4]=r.normal(60,90,n);P[:,5]=r.uniform(.35,.9,n);P[:,6]=r.uniform(1.6,3.8,n);P[:,7:10]=(2.6,1.9,.6);P[:,10]=.95;s.st=P
        s.folk=[(150,806,.5,'s_vagt',(.45,.06,.03)),(232,818,.46,'s_gammel',(.03,.06,.22)),(905,812,.48,'s_vagt',(.05,.20,.10)),(985,800,.34,'s_barn0',(.75,.42,.03)),(830,764,.44,'s_vagt',(.40,.38,.36))]
    def sti(s,t): q=(t-53.70)/.92;return -260+1640*q,1500-1240*q+70*np.sin(q*7)
    def midt(s,o,Mc,t):
        for x,y,k,n,col in s.folk:
            m=_blod(n);hh=170*k;q=hh/m[0].shape[0];v=2.30;laeg(o,m,Mc,x+math.sin(v)*hh*.5,y-math.cos(v)*hh*.5,q,v,.62,0.);X,Y=pkt(Mc,x,y);z=zv(Mc)[0]
            if -40<X<W+40 and -40<Y<H+40: r=17*k*z*1.5;cv2.ellipse(o,(int(X*8),int(Y*8)),(int(r*8),int(r*.62*8)),20,0,360,tuple(float(c) for c in col),-1,cv2.LINE_AA,3);cv2.circle(o,(int(X*8),int(Y*8)),int(r*.46*8),(.10,.055,.03),-1,cv2.LINE_AA,3)
    def over(s,o,Mc,t):
        q=(t-53.70)/.92
        if -.05<q<1.1: x,y=s.sti(t);m=_blod('s_pan');h=760*(1+.05*math.sin(t*8));laeg(o,m,Mc,x,y,h/m[0].shape[0],.62+.10*math.sin(t*9),.80,0.)
        _korn(o,s.st,Mc,t,2.)
    def efter(s,o,Mc,t):
        if t>54.55: f=lambda u:1.32*max(0.,(u-54.52)/.36)**2.3;drejsloer(o,.10,z=min(f(t+.017)-f(t-.017),.5)*.9)
SC=[S16,S17,S18,S19,S20,S21]

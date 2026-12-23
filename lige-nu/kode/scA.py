from hjaelp import *
from grund import _mk,_korn
from scene import _YX
def t_(l): return lambda i:od(l,i)
class S1(Sc):
    """Jeg svaerger, jeg' saa BLAEST lige nu: hele loevtaeppet ryger paa ordet"""
    a,b=-.36,2.45;lys='gylden';gren=.5;EV=[(.11,5),(.31,7),(.70,5),(.84,6),(1.06,34),(1.46,10),(1.74,14)];jl=.10
    def kam(s,t):
        z=1.30-.26*ud3(t/1.0)+.10*puls(t,1.06,.16)-.03*max(t,0);z*=math.exp(-.52*(1-ud3((t+.34)/.34))) if t<0 else 1.;dx,dy=rys(t,s.EV);return kam(540,960,z,-.11*(1-ud3(t/1.05))+.035*f1(1.06,2.4,t),dx,dy)
    def byg(s):
        t=t_(0);s.pl=Plade(jord('asphalt_02',2700,1900,1650,1.25,(1.02,1.,.97),drej=1,seed=2),-400,-400)
        s.ORD=linje([("JEG",t(0)),("SVÆRGER,",t(1)),("JEG'",t(2)),("SÅ",t(3))],352,88,mb=880)+linje([("BLÆST",t(4))],600,330,mb=960)+linje([("LIGE",t(5)),("NU",t(6))],884,150,mb=760)
        B=Blade(1700,s.rng,(-330,-400,1410,2300),st=(130,205));s.dæk(B,s.ORD);s.ramme(B,30,-1e4,1050,1330);T=t(4);gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>T]=(700,-2700)
        ST=s.stoed(s.ORD[:4],.8,.7)+[(T-.06,540,700,900,9200,2300,.16),(T-.02,540,1500,700,5200,1500,.14)]+s.stoed(s.ORD[5:],.9)
        s.mu=Mund(s,[(w.t0,w.x,w.y+40,2600+w.h*9) for w in s.ORD],base=(640,1300),ind=-.5);s.bl=B.koer(s.a,s.F,s.mu.dy(),ST,gust=gu)
        s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(30+w.h*.7)) for w in s.ORD])
class S2(Sc):
    """Ta' et sip, ta' et hvaes: glasset bliver toemt, smoegen gloeder, og blaeseren tager roegen"""
    a,b=1.95,5.75;lys='gylden';gren=.62;grens=1;EV=[(2.35,9),(3.14,16),(3.51,6),(3.78,8),(4.17,10),(4.85,12)];jl=.13;GL=(300,1235);SM=(742,1180);SV=-.42
    def kam(s,t): dx,dy=rys(t,s.EV);return kam(540,960,1.0+.10*(1-ud3((t-2.0)/.8))+.035*(t-2)/3.5+.03*puls(t,3.14,.2),.07*(1-ud3((t-2.0)/1.1))-.03*f1(2.6,5.4,t),dx,dy)
    def byg(s):
        t=t_(1);s.pl=Plade(jord('concrete_tiles_02',2500,1680,2500,1.12,(1.04,1.,.94),seed=4,off=(380,300)),-300,-290)
        s.ORD=linje([("TA'",t(0)),("ET",t(1)),("SIP,",t(2))],372,190,mb=800,slid=.26)+linje([("TA'",t(3)),("ET",t(4)),("HVÆS",t(5))],600,190,mb=880,slid=.26)+linje([("LIGE",t(6)),("NU,",t(7)),("JA,",t(8)),("JA",t(9))],806,112,mb=900,slid=.24)
        B=Blade(330,s.rng,(-300,-280,1380,2200),st=(230,350),skala=1.3);s.dæk(B,s.ORD,pad=0,ekstra=[(s.GL[0],s.GL[1],150,150,t(1)),(s.SM[0],s.SM[1],240,130,t(3)+.05)]);s.ramme(B,-60,-1e4,1140,1600)
        s.mu=Mund(s,[(w.t0,w.x,w.y+60,2600+w.h*9) for w in s.ORD]+[(t(1)+.02,s.GL[0],s.GL[1],4200)],base=(860,1500),foelg=.10,vmax=.95);gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>t(0)]=(1300,-4200);gu[f>3.6]=(420,-1750);gu[f>5.1]=(900,-2800)
        s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.95)+[(t(1)-.05,*s.GL,240,3600,700,.12),(t(3),*s.SM,300,3600,700,.12)],gust=gu);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.4)) for w in s.ORD])
    def under(s,o,Mc,t):
        x,y=s.GL;q=t_(1);n=0. if t<q(2) else min((t-q(2))/.34,1.)
        if t>=q(8): n=1+min((t-q(8))/.35,1.)
        i=min(int(n),1);f=n-i;w=5*math.sin((t-q(2))*42)*puls(t,q(2),.22)+5*math.sin((t-q(8))*42)*puls(t,q(8),.2);k=1.42*(1+.05*puls(t,q(2),.1)+.05*puls(t,q(8),.1))
        tg(o,'glas%d'%i,Mc,x+w,y,3.55*k/1.42*1.0,.02*w/5)
        if f>.02: tg(o,'glas%d'%(i+1),Mc,x+w,y,3.55*k/1.42,.02*w/5,al=f)
        x,y=s.SM;tg(o,'smoeg',Mc,x,y,5.2,s.SV)
    def _gl(s,t): q=t_(1);return min(1.6,(ss(q(5)-.03,q(5)+.07,t)*1.15*math.exp(-max(0,t-q(5)-.35)/.35)+ss(q(9)-.03,q(9)+.07,t)*1.4))+.18*(t>q(5))*(1+.3*math.sin(t*23))
    def lyskort(s,L,Mc,t):
        g=float(s._gl(t))*(1-f1(4.95,5.25,t));x,y=s.spids(Mc)
        if g>.02: pulje(L,x,y,190,(3.4*g,.95*g,.14*g),1.6)
    def spids(s,Mc,l=.0415): c,q=math.cos(s.SV),math.sin(s.SV);return pkt(Mc,s.SM[0]+c*l*5200-q*0,s.SM[1]+q*l*5200)
    def oeverst(s,o,Mc,t):
        g=float(s._gl(t));x,y=s.spids(Mc)
        if g>.02:
            r=26;x0,y0=int(x),int(y);yy,xx=np.mgrid[y0-r:y0+r,x0-r:x0+r].astype(np.float32);f=stoej(2*r,2*r,9,int(t*30)%7);e=np.exp(-(((xx-x)/15)**2+((yy-y)/13)**2))*g*(.5+.9*f);o[y0-r:y0+r,x0-r:x0+r]+=e[...,None]*np.array([4.5,.95,.06],np.float32)
    def efter(s,o,Mc,t):
        x,y=s.spids(Mc);q=t_(1);h=t-q(5)
        if h>0: f=fane(x,y-6,1.,-1.35,60+1500*(1-math.exp(-h/.55)),14,70+330*min(h/1.4,1.),min(h/.12,1.)*(1.15 if h<.8 else 1.15*math.exp(-(h-.8)/1.2)+.25));roeg(o,t,f,vind=(620,-820),col=(.98,.90,.80),st=.80,sk=.30,taerskel=.40)
        h=t-q(9)
        if h>0: k=h/.62;roeg(o,t,lambda X,Y:np.clip(2.6*k-np.hypot(X-x,(Y-y)*.8)/(320+1500*k)*1.5,0,2.4*k*k+.35),vind=(300,-900),col=(.92,.86,.79),st=1.,sk=.22,taerskel=.36,seed=40)
class S3(Sc):
    """samme linje i storm: have med trampolin, havestole og en paraply, der vender og flyver op i linsen"""
    a,b=5.30,7.75;lys='graa';gren=0.;hk=1700.;EV=[(5.83,8),(6.22,6),(6.58,36),(6.98,10),(7.26,14)];jl=.14;eks=.92
    def kam(s,t): dx,dy=rys(t,s.EV);return kam(540+14*math.sin(t*5),960,1.02+.06*puls(t,6.58,.2),.09*math.sin((t-5.3)*1.7)-.05,dx+3*math.sin(t*31),dy)
    def byg(s):
        t=t_(2);s.pl=Plade(jord('leafy_grass',1700,2500,1500,.62,(.70,1.05,.62),seed=6,plet=.35,maet=.8),-300,-290)
        s.ORD=linje([("JEG",t(0)),("SVÆRGER,",t(1)),("JEG'",t(2)),("SÅ",t(3))],352,92,mb=900,stil='kridt',col=(.93,.93,.90))+[Ord(c,x,612+d,330,t(4)-.02+k*.012,v=v,stil='kridt',col=(.95,.95,.92)) for k,(c,x,d,v) in enumerate((('B',165,4,-.07),('L',345,-10,.05),('Æ',545,8,-.04),('S',742,-12,.09),('T',915,10,.14)))]+linje([("LIGE",t(5)),("NU",t(6))],892,150,mb=760,stil='kridt',col=(.93,.93,.90))
        n=1700;B=Blade(n,s.rng,(-900,-500,1500,2400),st=(44,86),skala=.7);f=np.arange(s.F)/30+s.a;gu=np.zeros((s.F,2));k=np.interp(f,[5.3,6.5,6.6,7.0,7.8],[.75,.8,2.,1.5,1.3]);gu[:,0]=1050*k;gu[:,1]=-330*k*(1+.6*np.sin(f*5));B.P0[::2,9]=1.;B.P0[::2,2]=s.rng.uniform(20,700,len(B.P0[::2]));B.P0[::2,6]=900
        C=Blade(900,s.rng,(-3400,-500,-200,2400),st=(50,100),skala=.7);C.P0[:,9]=1.;C.P0[:,2]=s.rng.uniform(20,1100,900);C.P0[:,6]=900
        s.mu=Mund(s,[(w.t0,w.x,w.y+40,2300+w.h*6) for w in s.ORD],base=(330,1390),ind=-.5,ud=7.2);s.bl=[B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.6),gust=gu,g=1100.),C.koer(s.a,s.F,None,(),gust=gu,g=700.,sd=4.)]
        s.gr=grus(s.rng,[(s.a+k*.08,-100,k2,300,900,.0-.25) for k in range(26) for k2 in (400,1300)],26,v=(900,3400),liv=(.4,.9),st=(1.,2.2),col=((.20,.26,.10),(.33,.30,.16),(.6,.6,.55)))
        def avis(c,w,h):
            rk(c,0,0,w,h,(.80,.78,.71));tx(c,'EFTERÅRSBLADET',w/2,62,'osw',52,mid=True);c.drawLine(26,82,w-26,82,pn((.05,.05,.05),1,3));tx(c,'ONSDAG 23. DECEMBER · STORMTILLÆG',w/2,106,'mono',17,mid=True);c.drawLine(26,118,w-26,118,pn((.05,.05,.05),1,1.5));tx(c,'LIGE NU:',30,196,'ark',60);tx(c,'BLÆST',28,318,'ark',132);tx(c,'Vindstyrke: en halv pelikan',30,362,'let',26)
            rk(c,30,388,w*.52,190,(.42,.43,.42));[c.drawLine(30+k*24,578,60+k*24,392,pn((.62,.62,.60),1,5)) for k in range(10)]
            for j in range(15): rk(c,w*.60,392+j*13,w*.34*(1 if j%5<4 else .6),5,(.25,.24,.23))
            for j in range(12): [rk(c,30+q*(w-40)/3,604+j*13,(w-100)/3*(1 if j%6<5 else .5),5,(.28,.27,.26)) for q in range(3)]
        s.avis=Ark(560,780,avis,papir=.06,fold=.55,seed=3)
    def under(s,o,Mc,t):
        T=6.58;k=max(0,t-T);x=250+30*math.sin(t*9)*(t<T)+1500*k*k+90*k;tg(o,'trampolin',Mc,x,1470-120*k,.205,.05+.8*k,lys=.95)
        for i,(x0,y0,v0,w0,f0) in enumerate(((-330,1130,1080,2.4,0),(-900,1560,1250,-3.,2),(-1500,820,1420,3.4,1))):
            q=t-5.3;hop=abs(math.sin(q*5.2+i*1.3));j=int(q*7+f0)%5;x=x0+v0*q*(1+.35*(t>T));tg(o,'stol%d'%j,Mc,x,y0-130*q*(.4+i*.3)-hop*36,.36*(1+hop*.13),q*w0*.35,lys=.95)
        if t<T: e=ud3((t-5.36)/.42);fl=math.sin(t*19)*.5+math.sin(t*31)*.5;s.avis.tegn(o,Mc,-420+(285+420)*e+5*fl,1105+6*math.sin(t*23),.66,-.16-.9*(1-e)+.022*fl,fx=1-.035*abs(fl),fy=1+.015*fl,z=9+7*abs(fl)+60*(1-e))
        else: q=t-T;s.avis.tegn(o,Mc,285+5600*q*q+800*q,1105+90*q-500*q*q,.66*(1+1.1*q),-.16+4.2*q,fx=.62+.38*math.cos(q*13),z=30+500*q)
    def over(s,o,Mc,t):
        T=6.58;x,y=705,1235
        if t<T: w=t-5.3;tg(o,'paraply0',Mc,x+10*math.sin(w*13),y+7*math.sin(w*17),.355*(1+.03*math.sin(w*21)),.12*math.sin(w*9)+.05*math.sin(w*23))
    def oeverst(s,o,Mc,t): s.paraply(o,Mc,t)
    def paraply(s,o,Mc,t,op=0.,lys=1.):
        T=6.58
        if t>=T:                       # vender, danser nede i haven til "nu" er sunget, og flyver saa op i linsen
            k=t-T;kk=max(0.,k-.76);p=min(kk/.20,1.);z=(1+.35*k)*math.exp(1.70*p**1.5)*(1+1.4*max(0.,kk-.20));e=p*p*(3-2*p);x=705+80*math.sin(k*5.2);y=1235+165*f1(0.,.25,k)-26*abs(math.sin(k*9));x+=(540-x)*e;y+=(960-y)*e;tg(o,'paraply1',Mc,x,y-op,.355*z,.05+k*2.6+1.2*k*k,skyg=min(30+60*abs(math.sin(k*9))+1500*p,1500),lys=lys)
MOS=dict(gul=dict(gul=1.),lys=dict(brun=1.),orange=dict(orange=1.),roed=dict(roed=1.),brun=dict(brun=.8,moerk=.4))
class S4(Sc):
    """ta' et sip, ta' et hvaes, lige nu, lige nu: bladene samler sig selv til et krus, en smoeg og ordene"""
    a,b=7.45,11.05;lys='skum';gren=.5;grens=2;EV=[(7.87,16),(8.66,16),(9.03,6),(9.30,6),(9.67,16),(9.91,14),(10.33,16),(10.58,20)];jl=.05;eks=1.2;D=1500
    def lysm(s,t): return ((1.18,.72,.46),(.27,.30,.44))
    def kam(s,t):
        dx,dy=rys(t,s.EV);p=f1(9.36,9.66,t);return kam(540,960+s.D*p,1.0+.09*(1-ud3((t-7.45)/.7))+.03*(t-7.5)/3-.08*f1(9.66,10.9,t),.05*math.sin((t-7.4)*1.3)+(-.04+.09*f1(9.66,10.9,t))*p,dx,dy)
    def byg(s):
        t=t_(3);u=t_(4);r=s.rng;D=s.D;s.pl=Plade(jord('clean_asphalt',1900,3900,1500,.72,(.95,.98,1.10),seed=8,plet=.4),-410,-300)
        s.ORD=linje([("TA'",t(0)),("ET",t(1)),("SIP,",t(2))],356,170,mb=860)+linje([("TA'",t(3)),("ET",t(4)),("HVÆS",t(5))],562,170,mb=940)+linje([("LIGE",t(6)),("NU",t(7))],740,122,mb=600);M=[]
        # krus: glas (brunt), oel (gult), skum (lyst), hank
        def f(w,h,d): q=Flade(w,h);d(q.c);return q.arr()[...,3]
        krus=f(420,520,lambda c:(rk(c,30,90,270,410,(1,1,1),26,1,34),c.drawArc(skia.Rect.MakeXYWH(250,170,140,220),-100,200,False,pn((1,1,1),1,34))));oel=f(420,520,lambda c:rk(c,54,190,222,288,(1,1,1),8));sku=f(420,520,lambda c:(rk(c,22,80,286,110,(1,1,1),50),[c.drawCircle(60+i*55,82,46,pn((1,1,1))) for i in range(5)]))
        x0,y0=60,920
        for m,n,v,d,tn in ((krus,330,dict(brun=.4,moerk=.6),-.10,(.62,.55,.50)),(oel,330,dict(gul=1.),-.04,(1.15,.95,.7)),(sku,190,dict(brun=1.),.0,(2.3,2.3,2.2))): b=Samling(n,r,m,x0,y0,t(2)+d,st=(46,74),v=v,ind=.5,skala=.6);b.tint*=np.array(tn,np.float32);M.append(b)
        c0,c1=(610,1370),(985,1050);L=math.hypot(c1[0]-c0[0],c1[1]-c0[1]);an=math.atan2(c1[1]-c0[1],c1[0]-c0[0])
        def stang(a0,a1,b): return f(460,520,lambda c:(c.translate(c0[0]-560,c0[1]-920),c.rotate(math.degrees(an)),rk(c,a0*L,-b/2,(a1-a0)*L,b,(1,1,1),6)))
        for (a0,a1),n,v,d,tn in (((0,.27),110,dict(orange=1.),-.10,(1.,.80,.6)),((.27,.93),260,dict(brun=1.),-.04,(2.4,2.4,2.3)),((.93,1.04),70,dict(roed=1.),.02,(1.5,.9,.6))): b=Samling(n,r,stang(a0,a1,86),560,920,t(5)+d,st=(44,70),v=v,ind=.5,skala=.6,fra=(-500,1200) if 0 else None);b.tint*=np.array(tn,np.float32);M.append(b)
        for w in M: w.rel[:]=9.40;w.b0=9.68
        # ordene af blade
        for (tx_,x,y,h,tt,v) in (("LIGE",322,520,330,u(0),dict(orange=.6,gul=.4)),("NU",842,520,330,u(1),dict(roed=.5,orange=.5)),("LIGE",322,930,330,u(2),dict(gul=.8,orange=.2)),("NU",842,930,330,u(3),dict(orange=.55,roed=.45))):
            m=ordflade(tx_,h,straek=1.62,mel=.07);k=1.;b=Samling(1150 if tx_=='LIGE' else 700,r,m,x-m.shape[1]/2,D+y-.7*h,tt+.02,st=(27,43),v=v,ind=.36,skala=.55,styrke=3600.);b.tint*=np.array((1.25,1.1,.9),np.float32);b.rel[:]=10.80;M.append(b)
        # spredte blade i kanten
        B=Blade(560,r,(-300,-300,1380,3800),st=(60,120),skala=.7);s.ramme(B,20,-1e4,1060,1560,t=9.40);k=(B.P0[:,0]>20)&(B.P0[:,0]<1060)&~((B.P0[:,1]>1600)&(B.P0[:,1]<1900)|(B.P0[:,1]>1600+D));B.P0[k,0]+=5000;j=B.P0[:,1]>1700;B.rel[j]=10.82
        s.mu=Mund(s,[(t(2)-.3,300,1100,1200),(t(5)-.3,800,1150,1200),(9.42,540,1000,3000),(u(0),300,D+560,0),(u(1),800,D+560,0),(u(2),300,D+960,0),(u(3),800,D+960,0),(10.84,540,D+800,7000)],base=(600,1500),foelg=.16);DY=s.mu.dy();DY[:,4]*=(np.arange(s.F)/30+s.a>9.3);ST=[(9.42,300,1150,500,4200,900,.14),(9.42,800,1150,500,4200,900,.14),(10.82,540,D+800,900,8800,2600,.16)];gu=np.zeros((s.F,2));f_=np.arange(s.F)/30+s.a;gu[(f_>9.40)&(f_<9.68)]=(-200,-1500);gu[f_>10.82]=(0,-900)
        for b in M: b.klar(s.a,s.F,DY,ST,gust=gu)
        s.bl=[B.koer(s.a,s.F,DY,ST,gust=gu)]+M
    def efter(s,o,Mc,t):
        q=t_(3);h=t-q(5)
        if 0<h<1.2: x,y=pkt(Mc,985,1040);roeg(o,t,fane(x,y,.25,-1.,60+700*(1-math.exp(-h/.5)),16,120,min(h/.15,1.)),vind=(120,-520),col=(.72,.62,.56),st=.55,taerskel=.40)
NAT=((0.,0.,0.),(.105,.135,.25))
class S6(Sc):
    """Saa vi bestiller bare en UBER: telefonen lyser, bilen triller ind, og forlygterne taender ordet"""
    a,b=10.80,13.35;gren=0.;hk=2600.;EV=[(11.22,8),(12.19,26)];jl=.05;eks=1.25;BX=690;kontakt=.42
    def lysm(s,t): return NAT
    def by(s,t): return 1575+1500*(1-ud3((t-11.15)/1.02))**1.0-40*math.exp(-max(0,t-12.17)/.09)*(t>12.17)*math.sin((t-12.17)*40)*.4
    def kam(s,t): dx,dy=rys(t,s.EV);return kam(540,960,1.10-.10*ud3((t-10.85)/.6)+.02*(t-11),-.05+.035*(t-10.8),dx,dy)
    def byg(s):
        t=t_(5);g=jord('asphalt_02',1800,2700,1500,.62,(.90,.95,1.08),seed=12);r=np.random.default_rng(3);m=np.zeros(g.shape[:2],np.float32)
        def ln(x0,y0,x1,y1): cv2.rectangle(m,(x0+360,y0+400),(x1+360,y1+400),1.,-1)
        ln(395,905,413,2100);ln(965,905,983,2100);ln(395,905,983,923);k=stoej(*m.shape,38,5,4)*.6+stoej(*m.shape,6,6,2)*.4;m=cv2.GaussianBlur(m,(0,0),1.)*np.clip((k-.30)/.14,.1,1);g=(g*(1-m[...,None])+m[...,None]*np.array([205,203,196])).astype(np.uint8);s.pl=Plade(g,-360,-400)
        s.ORD=linje([("SÅ",t(0)),("VI",t(1)),("BESTILLER",t(2))],350,130,mb=880)+linje([("BARE",t(3)),("EN",t(4))],504,130,mb=700)+linje([("UBER",t(5))],728,300,mb=860)
        B=Blade(1500,s.rng,(-300,-350,1380,2300),st=(52,92),skala=.75);s.dæk(B,s.ORD);s.ramme(B,30,-1e4,1050,1500,t=1e9);k=(B.P0[:,0]>380)&(B.P0[:,0]<1010)&(B.P0[:,1]>880);B.rel[k]=-1e9
        s.mu=Mund(s,[(w.t0,w.x,w.y+40,2400+w.h*6) for w in s.ORD[:3]]+[(11.3,300,700,2600)],base=(800,1420),ud=11.45,sk=.70);bl=[(q,s.BX,s.by(q)-600,330,2300+(q>12.1)*2600,500,.09) for q in np.arange(11.35,12.2,.07)]
        s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD[:-1],.85)+bl+[(t(5)-.05,540,760,560,7000,1500,.14)]);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.5)) for w in s.ORD])
        def tlf(c,w,h,st):
            rk(c,0,0,w,h,(.01,.01,.012),54);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(12,12,w-24,h-24),44,44),True);rk(c,12,12,w-24,h-24,(.78,.80,.80))
            for a in ((40,-20,300,420),(-40,300,480,60),(200,0,160,760),(60,120,420,300),(0,420,420,340),(330,0,60,500)): c.drawLine(a[0],a[1],a[0]+a[2],a[1]+a[3],pn((.97,.97,.96),1,20))
            rk(c,60,60,90,120,(.62,.76,.62),14);rk(c,250,330,110,90,(.60,.74,.86),20);P=skia.Path();P.moveTo(120,470);P.lineTo(150,330);P.lineTo(245,290);P.lineTo(232,190);c.drawPath(P,pn((.01,.01,.012),1,11));c.drawCircle(120,470,13,pn((.01,.01,.01)));rk(c,219,176,26,26,(.01,.01,.01),3)
            if st: c.save();c.translate(150 if st==1 else 196,330 if st==1 else 306);c.rotate(20 if st==1 else 72);rk(c,-13,-25,26,50,(.02,.02,.022),9);rk(c,-9,-12,18,20,(.35,.38,.40),4);c.restore()
            rk(c,12,540,w-24,h-552,(.96,.96,.96),26);tx(c,'Uber',34,54,'let',30)
            if st==0: tx(c,'UberX',36,600,'let',30);tx(c,'129 kr.',w-150,600,'let',28);rk(c,32,640,w-64,74,(.008,.008,.009),14);tx(c,'Bestil UberX',w/2,688,'let',29,(.96,.96,.96),True)
            else: tx(c,'1 min væk' if st==1 else 'Bilen er her',36,604,'let',36);tx(c,'Sort Tesla · BL Æ5T',36,646,'let',23,(.25,.25,.25));rk(c,36,676,w-72,10,(.80,.80,.80),5);rk(c,36,676,(w-72)*(.62 if st==1 else 1.),10,(.02,.30,.12),5)
            c.restore();c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(3,3,w-6,h-6),52,52),pn((.22,.22,.24),1,5));rk(c,w/2-46,26,92,24,(.005,.005,.005),12)
        s.tl=[Ark(400,790,lambda c,w,h,q=q: tlf(c,w,h,q),papir=0.,rund=54) for q in range(3)]
    TP=(205,1215);TV=-.13
    def under(s,o,Mc,t): pass
    def midt(s,o,Mc,t): s.st=0 if t<11.32 else(1 if t<12.19 else 2);p=.02*puls(t,11.24,.07);s.tl[s.st].tegn(o,Mc,*s.TP,.80*(1-p),s.TV,lys=.001,z=9)
    def bil(s,o,Mc,t):
        if t<12.76: tg(o,'bil',Mc,s.BX,s.by(t),.262,0.,lys=1.6)
    def over(s,o,Mc,t): s.bil(o,Mc,t)
    def lyskort(s,L,Mc,t):
        pulje(L,540,470,900,(1.25,.80,.42),1.4,1.15);x,y=pkt(Mc,*s.TP);pulje(L,x,y,330,(.34,.42,.50),1.3)
        by=s.by(t)
        for sx in (-1,1):
            X,Y=pkt(Mc,s.BX+sx*160,by-560);d=Y-_YX[0];w=np.abs(_YX[1]-X-(d*.03*sx))/(42+np.maximum(d,1)*.34);k=np.exp(-w**2.4)*np.clip(d/60,0,1)*np.exp(-np.maximum(d,0)/760)*(1.+.35*math.exp(-max(0,t-12.17)/.12)*(t>12.17));L+=k[...,None]*np.array((1.35,1.30,1.18),np.float32)
    def efter(s,o,Mc,t):
        # skaermen lyser selv
        m=s.tl[s.st].m;laeg(o,m,Mc,*s.TP,.80*(1-.02*puls(t,11.24,.07)),s.TV,.93,.92);h=t-11.22
        if 0<h<.35: x,y=pkt(Mc,s.TP[0]+38,s.TP[1]+224);r=20+260*h;yy,xx=np.mgrid[max(0,int(y-150)):int(y+150),0:max(1,int(x+170))].astype(np.float32);e=np.exp(-((np.hypot(xx-x,yy-y)-r)/9)**2)*(1-h/.35)*.9;o[max(0,int(y-150)):int(y+150),0:max(1,int(x+170))]+=e[...,None]*.8
        for sx in (-1,1):    # selve lygterne og lyset i luften
            x,y=pkt(Mc,s.BX+sx*170,s.by(t)-545)
            if -200<y<H+200 and t<12.76:
                r=130;x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r)),int(max(0,y-r)),int(min(H,y+r))
                if x1>x0 and y1>y0: yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);d=np.hypot(xx-x,(yy-y));o[y0:y1,x0:x1]+=(np.exp(-(d/13)**2)*3.+np.exp(-d/34)*.42)[...,None]*np.array((1.,.96,.86),np.float32)
def ristdele():
    m=ting('rist')[0];l=m[...,:3].max(2);hul=(l<.0075)&(m[...,3]>.9);k=cv2.morphologyEx(hul.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)));b=m.copy();b*=(1-cv2.GaussianBlur(k.astype(np.float32),(0,0),.8))[...,None];return _mk(b)
class S7(Sc):
    """Der' jo ingen, der ka' KOERE, naar vi BOOZER: bilnoeglen ryger i risten, og flaskerne triller ind"""
    a,b=12.90,16.05;gren=0.;EV=[(13.12,5),(13.72,8),(14.16,20),(14.88,30),(15.25,6)];jl=.09;eks=1.15;RX,RY=540,1235;kontakt=.5
    def lysm(s,t): return ((0,0,0),(.12,.145,.24))
    def kam(s,t):
        dx,dy=rys(t,s.EV);k=ind3((t-15.14)/.56);return kam(540+(s.RX-540)*k,960+(s.RY-960)*min(1,k*1.5),1.03+.05*puls(t,14.16,.2)+.05*puls(t,14.88,.2)+(math.exp(3.6*k)-1),.05-.03*(t-13)+1.1*k,dx,dy)
    def byg(s):
        t=t_(6);s.pl=Plade(jord('concrete_pavement',1800,2600,1750,.98,(.98,.97,1.0),seed=14,off=(120,60)),-360,-340);s.bar=ristdele()
        s.ORD=linje([("DER'",t(0)),("JO",t(1)),("INGEN,",t(2))],344,122,mb=880)+linje([("DER",t(3)),("KA'",t(4)),("KØRE,",t(5))],512,176,mb=868)+linje([("NÅR",t(6)),("VI",t(7)),("BOOZER",t(8))],718,176,mb=868)
        B=Blade(620,s.rng,(-300,-300,1380,2220),st=(130,215));s.dæk(B,s.ORD,pad=6,ekstra=[(s.RX,s.RY,330,410,13.45)]);s.ramme(B,-40,-1e4,1120,1640)
        gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>t(0)]=(1100,-4000)
        s.mu=Mund(s,[(w.t0,w.x,w.y+40,2400+w.h*7) for w in s.ORD]+[(13.42,s.RX,s.RY,4600)],base=(850,1520),foelg=.12,ud=15.35);s.bl=B.koer(s.a,s.F,s.mu.dy(),s.stoed(s.ORD,.95)+[(13.42,s.RX,s.RY+60,420,5200,1000,.12),(14.86,s.RX,1300,500,2600,700,.1)],gust=gu);s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.w,w.h,None)],int(25+w.h*.4)) for w in s.ORD])
        def dyb(c,w,h): rk(c,0,0,w,h,(.0035,.004,.005),6)
        s.dyb=Ark(740,940,dyb,papir=0)
    def under(s,o,Mc,t):
        k=1.72;s.dyb.tegn(o,Mc,s.RX,s.RY,.385*k,0,z=.1);tk=14.13
        # vandet dernede
        h=t-14.36
        if 0<h<.7: x,y=pkt(Mc,s.RX+20,s.RY+20);r=(40+420*h)*zv(Mc)[0];x0,x1,y0,y1=int(max(0,x-260)),int(min(W,x+260)),int(max(0,y-330)),int(min(H,y+330));yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);d=np.hypot(xx-x,yy-y);o[y0:y1,x0:x1]+=((np.exp(-((d-r)/9)**2)+.6*np.exp(-((d-r*.6)/8)**2))*(1-h/.7)*.20)[...,None]*np.array((.7,.85,1.),np.float32)
        nk=t>=tk
        if nk and t<14.5: q=(t-tk)/.24;tg(o,'noegle',Mc,s.RX+18+q*6,s.RY+10+q*16,2.0*(1-.42*min(q,1)),.35+q*1.2,lys=max(0.,.85*(1-q*.85)),al=1. if q<1.1 else max(0,1-(q-1.1)*3),fx=max(.42,1-.58*min(q*2.2,1)),skyg=0)
        tg(o,'rist',Mc,s.RX,s.RY,k,mm=s.bar)
        if not nk and t>13.02:
            q=min((t-13.02)/(tk-13.02),1);e=1-(1-q)**1.9;x=1230+(s.RX+18-1230)*e;y=640+(s.RY+10-640)*e;hp=abs(math.sin(q*math.pi*2.6))*(1-q)*150;tg(o,'noegle',Mc,x,y,2.0*(1+hp*.0011),.35+7.5*(1-e)**1.2,skyg=6+hp)
    def midt(s,o,Mc,t): pass
    def over(s,o,Mc,t):
        for n,x1,y1,v1,x0,t0,d,k in (('flaske0',118,1215,.13,-900,14.38,.50,1.75),('flaske1',962,1190,-.10,1900,14.46,.42,1.75),('flaske2',255,1625,1.32,-800,14.62,.46,1.6),('daase',800,1640,1.05,1700,14.72,.5,2.3)):
            q=(t-t0)/d
            if q<=0: continue
            e=ud3(q)*1.0;st=(1-min(q,1))*.0;b=.05*math.sin((t-t0-d)*16)*math.exp(-max(0,t-t0-d)/.2)*(q>1);tg(o,n,Mc,x0+(x1-x0)*e,y1,k,v1+(1-e)*1.4*(1 if x0<0 else -1)+b,skyg=14)
    def lyskort(s,L,Mc,t): x,y=pkt(Mc,500,760);pulje(L,x,y,1080*zv(Mc)[0],(1.55,1.06,.60),1.7,.95)
class OrdDal(Ord):
    """ord, der daempes, naar naeste linje kommer: dal=((tid,andel),...)"""
    dal=()
    def tegn(s,o,Mc,t,lysm=.12,al=1.,*a,**k):
        for td,q in s.dal: al*=1-(1-q)*ss(0.,.22,t-td)
        Ord.tegn(s,o,Mc,t,lysm,al,*a,**k)
class S8(Sc):
    """for meget - sku' vi ikk' ha' vaeret DREJET: bilen koerer ligeud, kameraet tager svinget"""
    a,b=15.65,18.80;gren=0.;hk=2600.;EV=[(16.59,8),(16.93,16),(17.97,8),(18.29,26)];jl=.05;eks=1.2;kontakt=.42
    def lysm(s,t): return ((0,0,0),(.095,.125,.235))
    def cy(s,t): q=t-15.65;return 1060-470*q
    def bilp(s,t):
        y=s.cy(t)+800-max(0,t-17.75)**2*640;x=540+75*math.sin((t-15.6)*4.1)*f1(15.9,16.8,t)*(1-f1(17.6,18.,t));v=.17*math.cos((t-15.6)*4.1)*f1(15.9,16.8,t)*(1-f1(17.6,18.,t));return x,y,v
    def kam(s,t): dx,dy=rys(t,s.EV);k=f1(17.96,18.34,t);cy=s.cy(min(t,18.0));return kam(540+(1090-540)*k,cy+(-990-cy)*k,1.0+.07*math.sin(k*math.pi)+.04*puls(t,16.93,.2),-.5*math.pi*k+.03*math.sin((t-15.6)*2.)*(1-k),dx,dy)
    def byg(s):
        t=t_(7);w,h=2700,4300;X0,Y0=-500,-2050;as_=jord('asphalt_02',w,h,1500,.60,(.92,.96,1.06),seed=16);gr=jord('leafy_grass',w,h,1500,.42,(.75,1.,.6),seed=17,maet=.8);vej=np.zeros((h,w),np.float32);R=lambda m,x0,y0,x1,y1,c=1.: cv2.rectangle(m,(int(x0-X0),int(y0-Y0)),(int(x1-X0),int(y1-Y0)),c,-1)
        R(vej,110,-1380,970,2400);R(vej,110,-1380,2400,-600);kant=cv2.GaussianBlur(vej,(0,0),5);n=stoej(h,w,24,8,3);v=np.clip((kant-.5+(n-.5)*.35)/.2+.5,0,1)[...,None];g=as_*v+gr*(1-v);k=stoej(h,w,38,5,4)*.6+stoej(h,w,6,6,2)*.4;m=np.zeros((h,w),np.float32)
        R(m,150,-1370,164,2400);R(m,916,-600,930,2400);R(m,164,-1354,2400,-1340);R(m,930,-640,2400,-626);[R(m,533,y,547,y+110) for y in range(700,2300,230)]
        # pilen: til hoejre
        P=[(540,-640),(540,-840),(560,-930),(620,-985),(710,-1002),(800,-1002)];Q=np.array([(int((x-X0)*8),int((y-Y0)*8)) for x,y in P]);cv2.polylines(m,[Q],False,1.,44,cv2.LINE_AA,3);cv2.fillPoly(m,[np.array([((x-X0)*8,(y-Y0)*8) for x,y in ((790,-1092),(930,-1002),(790,-912))],np.int32)],1.,cv2.LINE_AA,3)
        m=cv2.GaussianBlur(m,(0,0),1.)*np.clip((k-.26)/.14,.08,1);g=g*(1-m[...,None])+m[...,None]*np.array([206,204,197])
        sp=np.zeros((h,w),np.float32)
        for sx in (-1,1):
            q=[s.bilp(u) for u in np.arange(15.4,19.2,.03)];L=np.array([((x+sx*165*math.cos(v)-X0)*8,(y-300-Y0)*8) for x,y,v in q],np.int32);cv2.polylines(sp,[L],False,.0,30,cv2.LINE_AA,3)
        s.pl=Plade(np.clip(g,0,255).astype(np.uint8),X0,Y0)
        s.ORD=linje([("JEG",t(0)),("TROR,",t(1))],389,170,mb=640)+linje([("JEG",t(2)),("HAR",t(3)),("FÅET",t(4))],190,170,mb=740)+linje([("FOR",t(5)),("MEGET,",t(6))],-25,210,mb=740)+linje([("SKU'",t(7)),("VI",t(8)),("IKK'",t(9))],-262,170,mb=740)+linje([("HA'",t(10)),("VÆRET",t(11))],-480,170,mb=740)
        s.ORD.append(Ord("DREJET?",1300,-990,235,t(12),v=math.pi/2,slid=.2));s.sp=[]
        for i,ned in zip(range(12),((2,5),(2,5),(5,7),(5,7),(5,7),(7,10),(7,10),(10,12),(10,12),(10,12),(12,),(12,))): s.ORD[i].__class__=OrdDal;s.ORD[i].dal=tuple((t(q)-.03,(.55,.55)[j]) for j,q in enumerate(ned))   # den nyeste linje er altid den klareste
        B=Blade(2700,s.rng,(-480,-2000,2150,2200),st=(42,80),skala=.65);x,y=B.P0[:,0],B.P0[:,1];pa=((x>110)&(x<970)&(y>-1380))|((y>-1380)&(y<-600)&(x>110));k=pa&(s.rng.random(B.n)<.80);B.P0[k,0]+=6000
        D=Blade(700,s.rng,(120,-2000,960,-1490),st=(50,95),skala=.7);BI=[(q,*(lambda p:(p[0],p[1]-420))(s.bilp(q)),300,1700,420,.09) for q in np.arange(15.7,18.7,.09)];BI+=[(18.36,540,-1600,700,7600,2600,.2),(18.46,540,-1800,900,8600,2300,.25)];gu=np.zeros((s.F,2));f=np.arange(s.F)/30+s.a;gu[f>18.42]=(2600,3300)
        s.bl=[B.koer(s.a,s.F,None,BI+s.stoed(s.ORD,.7)),D.koer(s.a,s.F,None,BI,gust=gu,g=700.)];s.gr=np.concatenate([grus(s.rng,[(w.t0,w.x,w.y,w.h if w.v else w.w,w.w if w.v else w.h,None)],int(25+w.h*.4)) for w in s.ORD])
    def under(s,o,Mc,t):
        # daekspor paa det stykke, bilen har koert
        n=int((t-15.65)/.045)
        for i in range(max(0,n-46),n):
            u=15.65+i*.045;x,y,v=s.bilp(u);x2,y2,_=s.bilp(u+.045);L=math.hypot(x2-x,y2-y)+4
            for sx in (-1,1): laeg(o,_spor(),Mc,x+sx*168*math.cos(v),y+300+sx*168*math.sin(v),1.,v,.34+.30*f1(16.5,17.,u),fy=L/16)
    def over(s,o,Mc,t): x,y,v=s.bilp(t);tg(o,'bil',Mc,x,y,.225,v,lys=1.6)
    def lyskort(s,L,Mc,t):
        for x,y in ((540,330),(400,-700),(1300,-990)): X,Y=pkt(Mc,x,y);pulje(L,X,Y,780,(1.30,.82,.40),1.5)
        x,y,v=s.bilp(t);z,vz=zv(Mc);v+=vz
        for sx in (-1,1):
            X,Y=pkt(Mc,x+sx*140*math.cos(v-vz)+math.sin(v-vz)*480,y+sx*140*math.sin(v-vz)-math.cos(v-vz)*480);rx,ry=_YX[1]-X,_YX[0]-Y;d=rx*math.sin(v)-ry*math.cos(v);w=np.abs(rx*math.cos(v)+ry*math.sin(v))/(36+np.maximum(d,1)*.33);L+=(np.exp(-w**2.4)*np.clip(d/50,0,1)*np.exp(-np.maximum(d,0)/620))[...,None]*np.array((2.2,2.1,1.85),np.float32)
@functools.lru_cache(1)
def _spor():
    a=np.zeros((16,34,4),np.float32);a[...,3]=np.exp(-((np.arange(34)-16.5)/11.)**6)*(.75+.25*(np.arange(34)%8<5));return [np.ascontiguousarray(a)]
SC=[S1,S2,S3,S4,S6,S7,S8]

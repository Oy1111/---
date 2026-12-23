"""scener 9,4-24,5 s: ud af billedet, ribbensvingerne, solen paa hvidt papir, rullegardinet, uret, maanehaengekoejen, lommen med oejne, skeletterne i skabet, knoglebilen"""
from ting import *
import tekst as T
from sA import kirkegaard,bt,gang,oejekant
SC=[]
def sc(a,b,**k):
    def d(f): SC.append(dict(n=f.__name__,a=a,b=b,f=f,**k));return f
    return d
# ---------------------------------------------------------------- ud af billedet
RX0,RX1,RY0,RY1=150,930,235,1215
def _tapet(A):
    A.l=Lys(300,-200,600);A.skrav([(-60,-60),(1300,-60),(1300,2200),(-60,2200)],.17,90,.65,1.)
    from tekst import halvmaane
    for j in range(16):
        for i in range(9):
            x,y=(i+(.5 if j%2 else 0))*150-20,j*132+30
            for q in (-1,1): halvmaane(A.I,None,x+q*17,y,58,-q,.30,.75)
            A.kugle(x+75,y,5,al=.35,ao=0)
def _ramme(A):
    A.l=Lys(250,-300,480);B=70;o=[(RX0-B,RY0-B),(RX1+B,RY0-B),(RX1+B,RY1+B),(RX0-B,RY1+B)];i=[(RX0,RY0),(RX1,RY0),(RX1,RY1),(RX0,RY1)];A.form(o,R=30,al=.98,sd=2,v=0,ao=46,hul=[i]);A.form([(x+(14 if x<540 else -14),y+(14 if y<700 else -14)) for x,y in o],R=13,al=1.0,sd=5,v=90,ao=0,hul=[[(x+(-16 if x<540 else 16),y+(-16 if y<700 else 16)) for x,y in i]])
    for (x,y),v in zip(o,(45,135,225,315)):
        c=(x+(38 if x<540 else -38),y+(38 if y<700 else -38))
        for f in (-1,1): ornament(A,c[0],c[1],150,v+f*46,f,1.0)
        A.kugle(c[0],c[1],24,al=1.1,sd=3,ao=10)
    for sg in (-1,1): ornament(A,540,RY0-38,120,-90+sg*82,sg,1.0);ornament(A,540,RY1+38,120,90+sg*82,sg,1.0)
    A.kugle(540,RY0-38,26,al=1.1,ao=10);A.form([(420,RY1+88),(660,RY1+88),(660,RY1+138),(420,RY1+138)],R=9,al=.95,v=0,ao=12)
@sc(9.42,10.66)
def ude(C,t):
    C.l=Lys(330,150,470);lag('tapet',_tapet,1200,2160);lag('ramme',_ramme,1080,1500);lag('kirke',kirkegaard,2000,1200);u=ud(lin(t,9.66,10.02),2.4);h=ind(lin(t,10.36,10.66),2.);z=1.02+.05*lin(t,9.4,10.6)
    with C.kam(z,540,900,-1.2*math.sin((t-9.4)*2),540,900):
        laeg(C,'tapet',-60,-60)
        C.dis(300,500,900,.08);C.flad([(RX0,RY0),(RX1,RY0),(RX1,RY1),(RX0,RY1)],.02);M=C.I.copy();stjerner(C,t,.9,900);C.maane(700,520,170,glo=.2);laeg(C,'kirke',540,1010,.55,0,(1000,300));s=100
        X=mix(500,600,u)+420*h;Y=mix(980,1010,u)-620*h
        f=Fig(X,Y,s,ryg=mix(4,18,u)+30*h,bue=6,skr=-6*u,hoft=6*u,hov=(mix(0,-6,u)+20*h,26,mix(0,-6,u)),lid=.75,blik=(.5,.2),ha=(mix(330,RX0+230,u)+430*h,mix(760,RY1-20,u)-900*h),hb=(X+s*mix(1.2,3.7+.25*math.sin(t*18),u)+h*170,Y-s*mix(2.0,3.9-.35*math.sin(t*18),u)-h*120),ba=-1,bb=-1,fa=(X-s*1.0-120*h,mix(1240,1160,u)-300*h),fb=(X+s*mix(.6,1.45,u)-300*h,Y+s*mix(4.6,3.9,u)-80*h),ka=-1,kb=-1,ga='hold' if h<=0 else 'spred',gb='spred',va=60 if h<=0 else None)
        i=np.zeros_like(C.I);Q=C.mm([(RX0,RY0),(RX1,RY0),(RX1,RY1),(RX0,RY1)]);f.ben(C,'a')
        if u<.5: f.ben(C,'b');f.hals(C);f.krop(C);f.hoved(C);f.arm(C,'a');f.arm(C,'b')
        cv2.fillPoly(i,[np.round(Q*16).astype(np.int32)],1.,cv2.LINE_AA,4);C.I[:]=M*(1-i)+C.I*i;laeg(C,'ramme',0,0)
        if u>=.5: f.ben(C,'b');f.hals(C);f.krop(C);f.hoved(C);f.arm(C,'b');f.arm(C,'a')
# ---------------------------------------------------------------- ribbensvingerne
def _by(A):
    """koebenhavnske tage om natten, 3400 x 620, gulv i y=600"""
    A.l=Lys(1700,-900,900);r=np.random.default_rng(12);x=-40
    while x<3400:
        b=r.uniform(95,175);h=r.uniform(150,300);tg=r.uniform(40,90);A.form([(x,620),(x,600-h),(x+b/2,600-h-tg),(x+b,600-h),(x+b,620)],R=16,al=.42,sd=x,v=88,ao=18,loft=.7)
        for q in range(int(h//52)):
            for w in range(int(b//40)):
                a=r.random();xx=x+18+w*40;yy=600-h+22+q*52;A.flad([(xx,yy),(xx+17,yy),(xx+17,yy+26),(xx,yy+26)],.92 if a>.72 else .05)
        A.form([(x+b*.66,600-h-tg*.4),(x+b*.66,600-h-tg-22),(x+b*.80,600-h-tg-22),(x+b*.80,600-h-tg*.1)],R=6,al=.5,sd=x+1,v=0,ao=6);x+=b+r.uniform(-4,6)
    def rund(x): A.form([(x-70,620),(x-70,210),(x-78,210),(x-78,180),(x+78,180),(x+78,210),(x+70,210),(x+70,620)],R=46,al=.62,sd=3,v=90,ao=20);A.form([(x-34,182),(x-34,140),(x+34,140),(x+34,182)],R=20,al=.6,ao=8);[A.flad([(x-52+k*34,250+j*70),(x-36+k*34,250+j*70),(x-36+k*34,290+j*70),(x-52+k*34,290+j*70)],.05 if (k+j)%3 else .9) for k in range(4) for j in range(4)]
    def frelser(x):
        A.form([(x-54,620),(x-54,300),(x+54,300),(x+54,620)],R=26,al=.6,sd=4,v=90,ao=18)
        for k in range(9): w=62-6.2*k;y=296-24*k;A.form(kurve([(x-w,y),(x-w*.9,y-15),(x,y-20),(x+w*.9,y-15),(x+w,y),(x,y+8)],4,True),R=10,al=.85,sd=k,v=8,ao=7)
        A.kaede([(x,84),(x,40)],[6,3],.9,1,4);A.kugle(x,46,11,al=1.,ao=4)
    def kuppel(x): A.form([(x-120,620),(x-120,360),(x+120,360),(x+120,620)],R=22,al=.5,sd=6,v=90,ao=18);A.form(kurve([(x-104,362),(x-98,250),(x-50,180),(x,160),(x+50,180),(x+98,250),(x+104,362)],5),R=80,al=.72,sd=7,v=90,ao=16);A.form([(x-20,166),(x-20,120),(x,84),(x+20,120),(x+20,166)],R=12,al=.8,ao=8)
    def raad(x): A.form([(x-46,620),(x-46,170),(x-58,166),(x-58,140),(x-32,128),(x,20),(x+32,128),(x+58,140),(x+58,166),(x+46,170),(x+46,620)],R=24,al=.62,sd=8,v=90,ao=18);A.kugle(x,214,28,al=1.2,ao=6)
    rund(640);frelser(1240);kuppel(1810);raad(2360);frelser(3020)
def vinge(C,f,sg,fl,al=1.):
    """ribbenene som vinger: seks lange ribben med hud imellem"""
    with f.ud(C):
        r2=math.radians(f.r2);B=lambda x,y:f.top+rot((x,y),r2);K=[]
        for i in range(6): w=(4.5,4.35,3.9,3.2,2.4,1.55)[i]*fl;K.append(kurve([B(sg*.15,.32+i*.33),B(sg*w*.42,-.38+i*.36),B(sg*w*.80,.05+i*.56),B(sg*w,1.0+i*.62)],6))
        for i in range(5):
            e=[mix(K[i][-1],K[i+1][-1],.5)+rot((-sg*.30*fl,-.34),r2)];C.flad(np.vstack([K[i],e,K[i+1][::-1]]),.03,.85);C.skrav(np.vstack([K[i],e,K[i+1][::-1]]),.36*al,f.r2+90+sg*30,.75,.9);C.linje(np.vstack([K[i][-1:],e,K[i+1][-1:]]),.05,.8,.9)
        for i in range(6): C.kaede(K[i],np.linspace(.12,.045,19),al,i,8);C.kugle(*K[i][6],.12,al=al,sd=i,ao=3)
@sc(10.66,12.12)
def flyv(C,t):
    u=lin(t,10.66,12.12);dag=gl(t,11.35,12.12);C.l=Lys(mix(160,1000,dag),200,480);lag('by',_by,3400,640,z=.8);b=(t-D0)/SL;fl=.66+.36*math.sin(2*math.pi*b+1.2);z=1.04-.02*u
    with C.kam(z,540,900,-3+2*u,540,900):
        C.skrav([(-200,-200),(1400,-200),(1400,2100),(-200,2100)],.10+.30*dag,-14,.62,1.,grad=(1300,300,1.+1.5*dag,-100,900,.35));stjerner(C,t,1-dag*.8,1300,(-260*u,0));C.maane(300-420*u,330,150,glo=.22*(1-dag))
        r=np.random.default_rng(8)
        for k in range(7):
            x=(r.uniform(0,1700)-(900+300*(k%3))*(t-10.6))%1900-400;y=r.uniform(140,1180);q=r.uniform(90,190)
            for j in range(4): C.moerk(x+j*q*.55,y+18*math.sin(j*2),q*.7,q*.30,.18);C.dis(x+j*q*.55,y+18*math.sin(j*2),q*.8,.085+.06*dag,q*.36)
        laeg(C,'by',-300-1050*(t-10.6),1010,1.25,ly=.8+.5*dag);C.moerk(540,1880,900,420,.72)
        for k in range(9): y=180+k*131+60*math.sin(k*5);x=1300-((t*2600+k*433)%2200);C.linje([(x,y),(x+190+k*16,y)],3,.5,.6)
        X=mix(230,450,ud(u,1.6));Y=760-46*math.sin(2*math.pi*b+.6)-90*gl(u);s=88;v=74-6*math.sin(2*math.pi*b)
        f=Fig(X,Y,s,ryg=v,bue=6,skr=0,hoft=v,hov=(v-46,34,-6),nak=-22,lid=.8,blik=(.8,.1),ha=(X+s*5.6,Y-s*2.7),hb=(X+s*5.9,Y-s*.35),ba=1,bb=-1,fa=(X-s*4.4,Y-s*.30+18*math.sin(t*13)),fb=(X-s*4.3,Y+s*.75-18*math.sin(t*13)),ka=1,kb=-1,ga='knyt',gb='slap',fv=(150,150),fod=(-1,-1))
        vinge(C,f,-1,fl);vinge(C,f,1,fl*.86);f.arm(C,'a');f.ben(C,'a');f.ben(C,'b');f.krop(C);f.hals(C);f.hoved(C);f.arm(C,'b')
        C.dis(1180,560,900,.75*dag**2)
# ---------------------------------------------------------------- solen: hvidt papir, straalerne er knogler
def briller(C,s):
    """store sorte solbriller"""
    for sg in (-1,1):
        P=kurve([(sg*.07*s,.06*s),(sg*.50*s,-.04*s),(sg*.98*s,.0*s),(sg*1.0*s,.26*s),(sg*.86*s,.62*s),(sg*.48*s,.74*s),(sg*.16*s,.52*s)],6,True);C.form(P,R=.09*s,al=.95,sd=sg+3,v=20,ao=14);m=P.mean(0);Q=m+(P-m)*.82;C.flad(Q,.012)
        for a,b_,w in ((-.20,.10,.10),(.02,.24,.045)): C.form([(m[0]+(a)*s,m[1]+.24*s),(m[0]+(a+w*1.4)*s,m[1]+.24*s),(m[0]+(b_+w*1.4)*s,m[1]-.22*s),(m[0]+(b_)*s,m[1]-.22*s)],R=.03*s,al=1.2,ao=0)
    C.kaede([(-.13*s,.10*s),(0,.05*s),(.13*s,.10*s)],[.06*s,.055*s,.06*s],1.,1,6)
@sc(12.12,15.04,lys=1)
def sol(C,t):
    C.I[:]=.93;C.l=Lys(540,820,900,1.30);u=lin(t,12.12,15.04);kal=.12+ .9*bt(t,12.64,12.76)*(1-bt(t,13.12,13.24))+.55*bt(t,13.44,13.56)*(1-bt(t,14.0,14.2))+.12*slag(t);p=bt(t,13.92,14.20);z=1.04-.03*u+.02*slag(t)
    with C.kam(z,540,760,2*math.sin(t*1.1),540,760):
        C.skrav([(-200,-200),(1400,-200),(1400,2200),(-200,2200)],.96,24,1.,.55,br=.8);x,y=540,mix(640,560,p);s=230
        # straaler af knogler
        for i in range(20):
            a=i*18+24*(t-12)+0;L=(300 if i%2 else 210)*(1+.10*slag(t+.25*(i%2),6))*ud(lin(t,11.98+.012*i,12.40+.012*i),2.4);w=math.radians(a)
            if L>30: d=s*1.42+L*.55+20;stor_knogle(C,x+math.cos(w)*d,y+math.sin(w)*d,L,17 if i%2 else 13,a,1.0,i,16)
        C.kugle(x,y,s*1.40,al=1.25,sd=3,ao=36);C.kugle(x,y,s*1.27,al=1.15,sd=4,ao=0);C.kranie(x,y-10,s*.98,3*math.sin(t*5),ya=4*math.sin(t*2),pi=-4,lid=.85,blik=(.2*math.sin(t*2),.75),gab=kal,vred=.25,ao=34)
        # lyd fra munden
        for q in (12.67,13.0,13.45):
            for k in range(3):
                w=(t-q-.07*k)/.55
                if 0<w<1:
                    for sg in (-1,1): C.linje([(x+sg*(math.sin(e)*(250+330*w)),y+300+math.cos(e)*(40+300*w)*.8) for e in np.linspace(.55,1.25,14)],10*(1-w)+2,.10,1-w)
        # han staar op: solbriller paa slaget
        if p>0:
            s2=216;Y=1360+620*(1-ud(p,2.4))-10*slag(t);dr=ud(lin(t,14.18,14.40),1.6);st=ryst(t,((14.40,10),));C.l=Lys(540,700,900,1.25);f=Fig(540,Y+s2*5.6,s2,hov=(2.5*math.sin(t*3)-1,0,-3),lid=.34*(1-dr)+.0,blik=(0,-.4),ha=(270,Y+900),hb=(810,Y+900));f.hals(C);f.krop(C);f.hoved(C)
            with C.k(1.,540,mix(120,Y-6,dr)+st*math.sin(t*70),mix(-26,2.5*math.sin(t*3)-1,dr)): 
                if t>14.10: briller(C,s2)
            g=(t-14.42)/.5
            if 0<g<1:
                for k in range(8): a=k*math.pi/4+.2;L=(150 if k%2==0 else 70)*math.sin(math.pi*g);C.linje([(690,Y+30),(690+math.cos(a)*L,Y+30+math.sin(a)*L)],9*(1-g)+2,1.0)
# ---------------------------------------------------------------- rullegardinet
def _gardin(A):
    """gardinet: moerkt papir med coverets maaner, 1240 x 2100, bunden i y=2000"""
    A.l=Lys(400,-200,700);A.flad([(-20,-20),(1260,-20),(1260,2000),(-20,2000)],.05);A.skrav([(-20,-20),(1260,-20),(1260,2000),(-20,2000)],.20,90,.6,1.)
    from tekst import halvmaane
    for j in range(15):
        for i in range(8):
            x,y=(i+(.5 if j%2 else 0))*172+10,j*140+40
            if (i+j)%2: A.maane(x,y,34,fase=.42,glo=0,al=.75)
            else: A.kugle(x,y,7,al=.7,ao=0);A.linje([(x-20,y),(x+20,y)],2.5,.6,.8);A.linje([(x,y-20),(x,y+20)],2.5,.6,.8)
    A.form([(-20,1966),(1260,1966),(1260,2030),(-20,2030)],R=30,al=.85,sd=4,v=0,ao=30)
@sc(15.04,15.88)
def morgen(C,t):
    lag('gardin',_gardin,1240,2140,z=.85);n=ud(lin(t,15.12,15.50),2.2);C.I[:]=.93;C.l=Lys(540,300,450,1.2);y=mix(-60,1650,n)+26*math.exp(-9*max(0,t-15.50))*math.sin((t-15.50)*40)*(t>15.5)-10
    with C.kam(1.03,540,900,0,540,900):
        C.skrav([(-200,-200),(1400,-200),(1400,2200),(-200,2200)],.96,24,1.,.55,br=.8)
        if n<.98: x,s=540,150;[stor_knogle(C,x+math.cos(math.radians(i*22.5+20*t))*330,560+math.sin(math.radians(i*22.5+20*t))*330,150,12,i*22.5+20*t,1.,i,14) for i in range(16)];C.kugle(x,560,s*1.38,al=1.25,ao=26);C.kranie(x,552,s,0,lid=.9,blik=(0,.6),vred=.2,ao=22)
        for q in ((540,-100,540,1900),(-60,980,1140,980)): C.kaede([q[:2],q[2:]],[22,22],.75,1,14)
        laeg(C,'gardin',-80,y-2000)
        # snoren og haanden, der traekker
        C.linje([(540,y+26),(540,y+110)],6,.8);C.kugle(540,y+128,20,al=1.1,ao=8);s=250;h=ind(lin(t,15.52,15.86),2.)*900
        with C.k(s,560,y+250+h): C.knogle((.30,2.6),(.05,.05),.2,.12,.13,.21,1.05,1,16);C.knogle((.62,2.6),(.14,.0),.16,.09,.09,.15,.95,2,12);haand(C,(0,0),-98,'hold',-1,3,1.35,1.08,14)
# ---------------------------------------------------------------- uret falder af
@sc(15.88,17.36)
def haand_(C,t):
    lag('gardin',_gardin,1240,2140,z=.85);C.l=Lys(330,260,480);u=lin(t,15.88,17.36);n=bt(t,16.40,16.76);fa=max(0,t-16.78);s=330;v=6+4*math.sin(t*2.6)
    with C.kam(1.03+.04*u,540,900,0,540,900):
        C.skrav([(-200,-200),(1400,-200),(1400,2200),(-200,2200)],.10,55,.6,1.);C.maane(790,420,210,glo=.24)
        with C.k(1.,560,920,v):
            # urets plads: omkring haandleddet, snurrer og glider saa ned ad knoglen
            y=70+26*math.sin(t*20)*(16.40<t<16.8)*.4+ (0 if fa<=0 else 150*min(fa/.22,1)**2+ (0 if fa<.22 else 40*(fa-.22)+2600*(fa-.22)**2));ro=720*n+ (260*fa if fa>0 else 0);a=math.radians(ro);R=134;ry=33
            def rem(for_):
                q=np.linspace(0,math.pi,22) if for_ else np.linspace(math.pi,2*math.pi,22);tl=(fa-.22)*70 if fa>.22 else 0
                with C.k(1.,0,y,tl):
                    P=[(math.cos(e)*R,math.sin(e)*ry) for e in q]
                    for k in range(-2,3): C.kaede([(px,py+k*13) for px,py in P],[8.5]*22,.80 if for_ else .38,k,3 if k else 9)
                    if for_: [C.kugle(math.cos(e)*R*1.0,math.sin(e)*ry,4.5,al=.1,ao=0) for e in np.linspace(.2,2.9,12) if abs(math.cos(e)-math.sin(a))>.55]
            def skive():
                cx,cz=math.sin(a),math.cos(a)
                with C.k(1.,0,y,(fa-.22)*70 if fa>.22 else 0):
                    X=cx*R;b=max(abs(cz),.16)
                    if cz>-.05:
                        C.kugle(X,cz*ry,94*b+8,96,al=.95,sd=3,ao=16);C.kugle(X+cx*4,cz*ry,79*b,81,al=1.75,sd=4,ao=0)
                        for k in range(12): e=k*math.pi/6;C.linje([(X+cx*4+math.cos(e)*62*b,cz*ry+math.sin(e)*62),(X+cx*4+math.cos(e)*74*b,cz*ry+math.sin(e)*74)],5,.05)
                        for L,e in ((44,t*9),(64,t*40)): C.linje([(X+cx*4,cz*ry),(X+cx*4+math.cos(e)*L*b,cz*ry+math.sin(e)*L)],6,.03)
            if fa<.9: rem(False);  (skive() if math.cos(a)<=-.05 else None)
            C.knogle((62,1300),(30,52),.23*s,.125*s,.12*s,.19*s,1.05,1,20);C.knogle((-52,1300),(-34,40),.19*s,.095*s,.09*s,.15*s,.98,2,16)
            with C.k(s,0,0): haand(C,(0,-.02),-90+3*math.sin(t*5),(.10+.35*bt(t,16.74,16.86)*(1-bt(t,17.0,17.15)),1.15),1,2,1.45,1.05,14)
            if fa<.9: rem(True);(skive() if math.cos(a)>-.05 else None)
        for k in range(3):
            w=(t-16.42-.10*k)/.42
            if 0<w<1: C.linje([(560+math.cos(e)*(190+30*k),990+math.sin(e)*(56+8*k)) for e in np.linspace(.3+w*5,1.9+w*5,14)],6*(1-w)+1,.9,1-w)
# ---------------------------------------------------------------- maanehaengekoejen
@sc(17.36,18.20)
def droem(C,t):
    C.l=Lys(540,1500,420,1.);g=3.5*math.sin((t-17.2)*2*math.pi/(4*SL));u=lin(t,17.36,18.2)
    with C.kam(1.0+.05*u,540,800,0,540,800):
        C.skrav([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.09,20,.55,1.);stjerner(C,t,1.2,1900)
        with C.k(1.,540,-420,g,(540,-420)):
            for x in (150,930): C.linje([(x,-40),(x+(-1 if x<540 else 1)*0,760)],3.5,.7)
            for x,y in ((330,250),(470,140),(690,190),(800,330)): C.linje([(x,-60),(x,y-34)],2.5,.5);P=[(x+math.cos(a)*r_,y+math.sin(a)*r_) for a,r_ in ((-math.pi/2+k*math.pi/5,34 if k%2==0 else 15) for k in range(10))];C.form(P,R=10,al=1.15,v=20,ao=8)
            C.l=Lys(540,1700,520,1.1);C.maane(540,560,440,ro=60,fase=.30,lv=-90,bag=0.,glo=0,al=1.1,kun=True);C.dis(540,900,560,.10);C.l=Lys(300,100,520,1.)
            s=74;X,Y=560,800;f=Fig(X,Y,s,ryg=-58,bue=8,skr=0,hoft=-70,hov=(-38+3*math.sin(t*3),18,6),nak=26,lid=0.,ha=(X-s*4.6,Y-s*2.6),hb=(X-s*1.1,Y-s*1.2),ba=1,bb=1,fa=(X+s*3.9,Y-s*2.0),fb=(X+s*3.7,Y-s*2.75),ka=-1,kb=-1,fod=(1,1),fv=(-70,-60),ga='hvil',gb='hvil');f.tegn(C,'a')
            # nathue
            with C.k(s,f.w(f.ho)[0],f.w(f.ho)[1],f.hov[0]): q=.10*math.sin(t*3);C.form(kurve([(-1.02,-.50),(-.72,-1.18),(-.05,-1.62),(.80,-1.70),(1.62+q,-1.12),(1.78+q,-.62),(1.52+q,-.70),(1.0,-1.02),(.98,-.52),(0,-.72)],6,True),R=.34,al=.95,sd=5,v=70,ao=12);C.kaede(kurve([(-1.08,-.44),(0,-.68),(1.06,-.46)],5),[.13]*11,1.15,2,8);C.kugle(1.70+q,-.52,.20,al=1.2,ao=8)
        from tekst import ordet
        for k in range(3):
            w=((t*.9+k*.33)%1);ordet(C.I,'z',int(60+90*w),330-120*w+40*math.sin(w*6),470-260*w,.95*math.sin(math.pi*w)**.5 if w<1 else 0,1,sk=.3)
# ---------------------------------------------------------------- oejnene i lommen
def _bukser(A):
    A.l=Lys(300,-300,700);A.flad([(-90,-90),(1200,-90),(1200,2100),(-90,2100)],.05);A.skrav([(-90,-90),(1200,-90),(1200,2100),(-90,2100)],.34,52,.70,1.,br=1.5)
    for i in range(150): x=i*8.2-60;A.linje([(x,-80),(x+math.sin(i)*2,2080)],1.6,.20 if i%2 else .10,.5,i)
    A.form([(-90,150),(1200,128),(1200,330),(-90,352)],R=16,al=.48,sd=3,v=0,ao=26,loft=.8)
    for y in (174,322): A.linje([(-90,y+2),(1200,y-20)],0.1,.0);[A.kaede([(x,y-x*.018),(x+20,y-(x+20)*.018)],[3.4,3.4],.95,x,2) for x in range(-80,1200,36)]
    for x in (170,900): A.form([(x-36,110),(x+36,110),(x+36,376),(x-36,376)],R=12,al=.60,sd=x,v=90,ao=18);[A.kaede([(x+q,y),(x+q,y+18)],[3,3],.95,1,1) for q in (-24,24) for y in range(122,366,32)]
def _lommen(A):
    """lommen, 760 x 800, overkant i y=60"""
    A.l=Lys(250,-300,560);P=[(20,60),(740,60),(740,560),(380,770),(20,560)];A.form(P,R=18,al=.60,sd=5,v=52,ao=30,loft=.8);A.skrav([(40,80),(720,80),(720,550),(380,748),(40,550)],.42,52,.75,.55,br=1.5)
    def st(a,b,n):
        a,b=np.array(a,float),np.array(b,float)
        for k in range(n): p,q=mix(a,b,(k+.12)/n),mix(a,b,(k+.72)/n);A.kaede([p,q],[3.8,3.8],1.05,k,2)
    for e in (22,46): st((20+e,60+e*.6),(20+e,560-e*.55),14);st((740-e,60+e*.6),(740-e,560-e*.55),14);st((20+e,560-e*.55),(380,770-e*1.15),12);st((740-e,560-e*.55),(380,770-e*1.15),12)
    for y in (92,150): st((44,y),(716,y),20)
    A.kugle(26,68,13,al=1.3,ao=6);A.kugle(734,68,13,al=1.3,ao=6)
@sc(18.20,19.98)
def lomme(C,t):
    C.l=Lys(330,150,460);lag('bukser',_bukser,1300,2160);lag('lommen',_lommen,770,800);u=lin(t,18.2,19.98);tr=52*fj(t-18.71,5,12)+60*fj(t-19.26,5,12);ws=2.2*math.sin(t*16)*(18.7<t<19.3)
    with C.kam(1.03+.05*u,540,900,0,540,900):
        laeg(C,'bukser',-70+0,-60);y0=690+tr;C.moerk(540,y0+10,420,90,.8);r=[(250,96,0),(395,120,.07),(560,104,.02),(705,126,.10),(842,90,.05)]
        P=[(180,y0+6),(900,y0+6),(900,y0+70),(180,y0+70)];C.flad(P,.01)
        for i,(x,q,d) in enumerate(r):
            op=ud(lin(t,18.16+d,18.40+d),2.2);bk=1-max(0,1-abs(t-(18.95+.07*i))/.08);a=t*2.1+i;bl=(math.sin((t-18.2)*4+i*.6)*.8,.15) if t<18.95 else (mix(math.sin(i*.6),(540-x)/500,gl(t,18.95,19.1)),mix(.15,.55,gl(t,18.95,19.1)));Y=y0+30-(q+72+12*math.sin(t*7+i))*op;C.kaede(kurve([(x,y0+80),(x+10*math.sin(a),(Y+y0+80)/2),(x,Y+30)],5),[13]*11,.7,i,8);oejeaeble(C,x,Y,(58,66,60,68,54)[i],bl,.88*bk+.0,1.,i)
        laeg(C,'lommen',540+ws*2,y0-60,1.,ws*.5,(380,0))
        # smaa haender over lommens kant
        for i,(x,q,d) in enumerate(r):
            if t>18.44+.04*i:
                g=ud(lin(t,18.44+.04*i,18.60+.04*i),2)
                for sg in (-1,1):
                    X=x+sg*46;C.kaede([(X-sg*10,y0+8-34*g),(X,y0-6)],[8,9],1.05,i,5)
                    for k in range(4): C.kaede([(X-15+k*10,y0-8),(X-17+k*11,y0-2+16*g),(X-16+k*11,y0+4+38*g)],[6,6.5,4.6],1.15,k,4)
        # knapmaaner falder ud, naar lommen giver efter
        for k in range(6):
            w=t-19.30-.05*k
            if w>0: x=300+k*96;yy=y0+120-520*w+1500*w*w;C.maane(x+(k-2.5)*70*w,yy,26,ro=300*w,glo=0) if yy<2000 else None
# ---------------------------------------------------------------- skeletterne i skabet
def _skab(A):
    """skabet indvendig, 1080 x 1920"""
    A.l=Lys(540,-100,560);A.flad([(-20,-20),(1100,-20),(1100,1940),(-20,1940)],.02);A.skrav([(60,120),(1020,120),(1020,1300),(60,1300)],.13,90,.6,1.,grad=(540,120,1.3,540,1500,.5))
    for x in (28,1052): A.form([(x-34,-20),(x+34,-20),(x+34,1940),(x-34,1940)],R=22,al=.62,sd=x,v=90,ao=30)
    for y in (470,830,1190): A.form([(50,y),(1030,y),(1030,y+34),(50,y+34)],R=15,al=.80,sd=y,v=0,ao=34)
    A.form([(-20,-20),(1100,-20),(1100,120),(-20,120)],R=26,al=.62,sd=5,v=0,ao=34)
    for i,x in enumerate((66,556)): A.form([(x,1262),(x+458,1262),(x+458,1900),(x,1900)],R=20,al=.50,sd=9+i,v=0,ao=16);A.form([(x+40,1304),(x+418,1304),(x+418,1860),(x+40,1860)],R=14,al=.55,sd=11+i,v=0,ao=10)
def _doer(A):
    """skabsdoer, 540 x 1920, haengslet i venstre side"""
    A.l=Lys(700,-200,620);A.form([(0,0),(538,0),(538,1920),(0,1920)],R=22,al=.62,sd=3,v=90,ao=0,loft=.8)
    for a,b in ((90,820),(900,1330),(1410,1830)): A.form([(66,a),(472,a),(472,b),(66,b)],R=26,al=.40,sd=a,v=90,ao=22);A.form([(96,a+30),(442,a+30),(442,b-30),(96,b-30)],R=20,al=.66,sd=a+1,v=90,ao=14)
    A.maane(269,455,130,fase=.42,glo=0,ro=0,al=.9,ao=0);A.kugle(498,1010,20,al=1.3,ao=10)
HIST=[(20.60,'r',0),(20.80,None,1),(21.10,'h',2),(21.38,None,3),(21.54,'b',4),(21.72,'n',5),(21.96,'r',6),(22.06,None,7),(22.25,'h',8)]
@sc(19.98,22.88)
def skab(C,t):
    lag('skab',_skab,1080,1920);lag('doer',_doer,540,1920);aa=ud(lin(t,20.17,20.46),2.);luk=ind(lin(t,22.60,22.86),2.);aa=aa*(1-luk);C.l=Lys(540,250,480);u=lin(t,19.98,22.88);ba=9*math.sin(t*70)*(20.02<t<20.17)
    with C.kam(1.0+.07*u,540,860+60*u,0,540+ba,860+60*u):
        laeg(C,'skab',0,0)
        if aa>.02:
            for q,sl,i in HIST:
                x=212+(i%3)*328;y=(306,666,1026)[i//3];w=ud(lin(t,q-.03,q+.12),2);h=26*math.exp(-7*max(0,t-q))*abs(math.sin((t-q)*17)) if t>q else 0;fd=ud(lin(t,20.17+.02*i,20.42+.02*i),2.);X=x+(1-fd)*0;ro=(-14 if i%2 else 12)*(1-w)+5*math.sin(t*4+i)*w;ya=(28 if i%3==0 else -28 if i%3==2 else 0)*(1-w*.3)
                C.moerk(x,y+128,120,36,.8)
                with C.k(103,X,y+8-h,ro):
                    al=.46+.62*w
                    if sl in('h','r') and sl=='h': haarlok(C,.3*math.sin(t*3+i),t+i,True,al,.36)
                    C.kranie(0,0,1.,0,ya=ya,pi=2,lid=.80*w,blik=((540-x)/420,(860-y)/700),ao=20,al=al,sd=i,gab=.25*w*abs(math.sin(t*12+i)))
                    if sl=='h': haarlok(C,.3*math.sin(t*3+i),t+i,False,al,.36)
                    if sl=='b':
                        with C.k(1.,0,0): briller(C,1.)
                    if sl=='n': C.form(kurve([(-1.02,-.50),(-.72,-1.18),(-.05,-1.55),(.80,-1.50),(1.42,-.92),(1.50,-.42),(1.30,-.52),(1.0,-.92),(.98,-.52),(0,-.72)],6,True),R=.34,al=al,sd=5,v=70,ao=12);C.kaede(kurve([(-1.08,-.44),(0,-.68),(1.06,-.46)],5),[.13]*11,al*1.2,2,8);C.kugle(1.42,-.34,.19,al=al*1.2,ao=8)
                    if sl=='r': C.kaede(kurve([(-.98,-.42),(0,-.66),(.98,-.42)],5),[.20]*11,al*.55,2,8);C.form(kurve([(-.78,-.55),(-.70,-1.30),(-.30,-1.44),(0,-1.34),(.30,-1.44),(.70,-1.30),(.78,-.55),(0,-.78)],5,True),R=.24,al=al*.62,sd=7,v=80,ao=12);C.kaede(kurve([(-1.42,-.42),(-.8,-.62),(0,-.72),(.8,-.62),(1.42,-.42)],5),[.07,.075]+[.08]*17+[.075,.07],al*.72,3,8)
        # doerene
        for sg in (-1,1):
            w=max(.10,1-aa*.92);x0=0 if sg<0 else 1080;F,B,z=__import__('blyant')._sp['doer'];M=np.float32([[C.z*w*(1 if sg<0 else -1),0,C.m((x0,0))[0]],[ (-.10*aa*C.z) ,C.z*(1+.10*aa),C.m((0,-96*aa))[1]+(0)]]);f=cv2.warpAffine(F,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=0);b=cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=1);C.I[:]=C.I*b+f*(1-.35*aa)
# ---------------------------------------------------------------- knoglebilen
def snegl(C,x,y,s,t,al=1.):
    P=kurve([(-1.6,.0),(-.6,-.10),(.6,-.12),(1.3,-.18),(1.62,-.80+.05*math.sin(t*4)),(1.70,-1.10)],6)
    with C.k(s,x,y): 
        C.kaede(P,np.linspace(.10,.24,len(P)),al*.85,1,10)
        for q in (-.16,.12): C.kaede([(1.70+q,-1.10),(1.78+q*2.2,-1.62)],[.05,.045],al,2,3);oejeaeble(C,1.78+q*2.2,-1.70,.13,(.6,.1),1.,al)
        C.kugle(-.05,-.92,.98,al=al*.8,sd=3,ao=14);h=0;p=np.array([-.05,-.92]);Q=[p+np.array([math.cos(a),math.sin(a)])*(.90*(1-a/17.5)) for a in np.linspace(0,16,70)];C.kaede(Q,np.linspace(.13,.05,70),al*1.1,4,7)
@sc(22.88,24.47)
def bil(C,t):
    ti=t if t<23.81 else 23.81+ (1-math.exp(-4.2*(t-23.81)))/4.2*1.0+.06*(t-23.81);f_=1 if t<23.81 else math.exp(-4.2*(t-23.81))+.06;C.l=Lys(820,150,470);d=(ti-22.88)*1500;u=lin(t,22.88,24.47);bu=(5*math.sin(ti*46)+3*math.sin(ti*31))*(.25+.75*f_)
    with C.kam(1.04+.04*u,540,900,0,540,792):
        C.skrav([(-200,-200),(1300,-200),(1300,1250),(-200,1250)],.09,8,.55,1.);stjerner(C,t,.9,1000,(-d*.02,0));C.maane(800-d*.012,330,150,glo=.24)
        for k in range(5): x=(k*430-d*.16)%2150-420;bakke(C,[(x-330,1130),(x,960+40*(k%2)),(x+330,1130)],v=.13,bund=1260,vin=60,lys=.35,sd=k)
        r=np.random.default_rng(6)
        for k in range(4): x=(k*560-d*.62)%2240-420;trae(C,x,1190,430,t,sd=k+20,al=.55,dyb=4) if -260<x<1340 else None
        # vejen
        Q=[(-200,1180),(1300,1180),(1300,2100),(-200,2100)];C.flad(Q,.03);C.skrav(Q,.22,0,.6,1.,grad=(540,1180,1.3,540,1900,.4));C.linje([(-200,1182),(1300,1182)],5,.6)
        for k in range(6): x=(k*330-d)%1980-420;C.form([(x,1330),(x+190,1330),(x+170,1358),(x-20,1358)],R=9,al=1.05,sd=k,v=0,ao=0)
        for k in range(9): y=420+k*92;x=1400-((ti*3800+k*517)%2600);C.linje([(x,y),(x+260+30*k,y)],4,.55,.65*f_)
        y0=1170+bu*.5;s=80
        # to venner i bilen
        w=.7*f_+.3
        for X,hr,lk in ((470,None,(.9,0)),(640,None,(.6,.1))):
            g=t>23.0 and X<500;F_=Fig(X,y0-130+bu,s,ryg=-6,bue=2,skr=0,hoft=0,hov=(3*math.sin(t*9+X)-2,34 if X>500 else 40,0),lid=.8,blik=lk,ha=(X-s*.6,y0-250) if not g else (X-s*.2,y0-250),hb=(X+s*2.3,y0-330) if X>500 else (X+s*1.9,y0-330-70*bt(t,23.57,23.7)-22*math.sin(t*19)*(23.6<t<24.2)),ba=1,bb=-1,ga='hold',gb='hold' if X>500 else 'aaben',gab=.35*abs(math.sin(t*13)) if X<500 else 0.);F_.arm(C,'a');F_.hals(C);F_.krop(C);F_.hoved(C);F_.arm(C,'b')
        C.kaede([(835,y0-190),(790,y0-330)],[9,9],.9,1,6);C.kaede([(790+math.cos(a)*30,y0-335+math.sin(a)*82) for a in np.linspace(0,6.3,24)],[9]*24,1.05,2,8)
        # karosseri: ribben paa en rygsoejle
        for i in range(15):
            x=150+i*56;h=(118,150,170,176,172,164,156,150,150,150,154,160,150,128,96)[i];C.kaede(kurve([(x-34,y0-6),(x+4,y0-h*.62),(x+40,y0-h),(x+64,y0-h+6)],5),np.linspace(17,9,16),1.02,i,9,B=np.linspace(.6,1.1,16))
        for i in range(24): C.kugle(112+i*37,y0+4+6*math.sin(i*.4),24,18,al=1.0,sd=i,ao=5)
        C.kranie(988,y0-70,64,-82,ya=0,pi=8,lid=1.,blik=(0,0),ao=14);C.kegle(1040,y0-78,4,20,190,520,.55,.2);C.dis(1052,y0-80,200,.35)
        for X in (292,812):
            C.kugle(X,y0+36,128,al=.34,sd=4,ao=22);v=ti*1500/118
            if f_>.5: [C.kaede([(X+math.cos(a+v)*104,y0+36+math.sin(a+v)*104) for a in np.linspace(q,q+1.4,12)],[6]*12,.75,q,0) for q in (0,2.1,4.2)]
            for k in range(6): a=v+k*math.pi/3;C.knogle((X+math.cos(a)*20,y0+36+math.sin(a)*20),(X+math.cos(a)*92,y0+36+math.sin(a)*92),12,8,8,15,.95-.35*f_*(t<23.81),k,4)
            C.maane(X,y0+36,40,ro=math.degrees(v),glo=0)
        # sneglen overhaler
        if t>23.86: snegl(C,mix(-190,800,lin(t,23.86,24.62)**.8),1322,84,t)
        C.moerk(540,1200,900,30,.3)

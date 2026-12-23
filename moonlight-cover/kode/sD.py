"""scener 35,3-54,5 s: haanden bliver hos hende, dummehatten, kisten til to, masken, fossilerne, gardinet, bladet med coveret, fiskehistorien, viskelaederet, aarstiderne, natten"""
from ting import *
import tekst as T
from tekst import ordet,maske
from sA import bt,gang,scene_dans,kirkegaard,par,MX,MY,MR,oejekant
from sB import _tapet
from sC import midt,rum,GULV
SC=[]
def sc(a,b,**k):
    def d(f): SC.append(dict(n=f.__name__,a=a,b=b,f=f,**k));return f
    return d
# ---------------------------------------------------------------- hans haand bliver i hendes
def lygte(C,x,y,h):
    C.knogle((x,y),(x,y-h),20,11,9,14,.8,1,10);C.kaede(kurve([(x,y-h+6),(x+4,y-h-60),(x+60,y-h-92),(x+110,y-h-60)],6),np.linspace(9,7,19),.8,2,6);C.kegle(x+110,y-h-40,90,34,240,h+20,.42,.2);C.dis(x+110,y-h-40,210,.55);C.kranie(x+110,y-h-26,46,180,tom=True,ao=8);C.kugle(x+110,y-h-6,20,al=2.4,ao=0)
@sc(35.28,37.33)
def smut(C,t):
    C.l=Lys(330,160,500);u=lin(t,35.28,37.33);y0=1262;s=88;gaa=max(0,t-35.52);x2=690+ (330*gaa+ 520*gaa*gaa if gaa>0 else 0);loes=35.86;tr=ind(lin(t,36.66,37.33),1.8);hop=abs(math.sin((t-36.6)*13))*(t>36.6)
    with C.kam(1.03+.03*u,540+30*u,880,0,540,880):
        C.skrav([(-200,-200),(1400,-200),(1400,1290),(-200,1290)],.10,20,.6,1.,grad=(540,300,1.2,540,1290,.5));stjerner(C,t,1.,900);C.maane(230,330,120,fase=.62,glo=.24)
        for i in range(7): x=-150+i*230;C.form([(x,1240),(x,860-60*(i%3)),(x+100,790-60*(i%3)),(x+200,860-60*(i%3)),(x+200,1240)],R=18,al=.24,sd=i,v=88,ao=14);[C.flad([(x+40+q*70,930+w*90),(x+74+q*70,930+w*90),(x+74+q*70,976+w*90),(x+40+q*70,976+w*90)],.75 if (i*5+q+w*2)%4==0 else .03) for q in range(2) for w in range(3)]
        C.flad([(-200,1236),(1400,1236),(1400,2100),(-200,2100)],.02);C.skrav([(-200,1236),(1400,1236),(1400,2100),(-200,2100)],.24,3,.65,1.,grad=(540,1236,1.2,540,1900,.25));C.linje([(-200,1237),(1400,1237)],4,.5);lygte(C,905,1250,820)
        # han gaar
        p=(t-D0)/(2*SL)*1.25;a=gang(p);b=gang(p+.5);go=kl(gaa*4);px=x2;py=y0-s*4.62+6*math.sin(p*12.6)*go;hx,hy=505,y0-s*4.35
        arm_med=t<loes;f=Fig(px,py,s,ryg=9*go,bue=-3,hov=(-4*go,34,2),lid=.55,blik=(.6,0),ha=(hx+30,hy) if arm_med else (px-s*2.2,py),hb=(px+s*(1.0-.9*math.sin(p*6.28)*go),py-s*(.6)),ba=1,bb=-1,fa=(px+s*(mix(-.35,a[0],go)),y0-s*a[1]*go),fb=(px+s*(mix(.35,b[0],go)),y0-s*b[1]*go),ka=-1,kb=-1,fv=(a[2]*go,b[2]*go),fod=(1,1),ga='hold',gb='slap')
        if px<1500:
            f.ben(C,'a');f.ben(C,'b');f.hals(C);f.krop(C);f.hoved(C);f.arm(C,'b')
            if arm_med:
                sk=f.w(f.sa);rk=np.array([hx+20,hy]);e=mix(sk,rk,.5)+(0,40*(1-kl(gaa*4)));C.knogle(sk,e,.225*s,.13*s,.115*s,.19*s,1.,3,12);C.knogle(e+(0,6),rk+(0,5),.105*s,.062*s,.055*s,.085*s,.86,4,6);C.knogle(e-(0,3),rk-(0,4),.165*s,.088*s,.074*s,.12*s,1.,5,8)
                if gaa>.18: [C.linje([(sk[0]-14+q*9,sk[1]-34),(sk[0]-20+q*14,sk[1]-58-14*(q%2))],5,.9) for q in range(-2,4)]
        # hun staar med armen i haanden, saa bliver hun trukket med
        X=mix(330,1560,tr);v=78*gl(tr,0,.35);hh=np.array([mix(hx,hx+1330,tr)-0,hy-70*hop*(1-tr*.4)+140*gl(tr,0,.3)]);P=(X-s*1.0*gl(tr,0,.4)*2.2,mix(y0-s*4.62,y0-s*3.6,gl(tr,0,.4)))
        g=Fig(P[0],P[1],s,ryg=v*.86,bue=v*.14,hoft=v*.8,hov=(v*.5+3*math.sin(t*4),28,4+8*(35.9<t<36.6)),lid=.6+.4*bt(t,35.88,36.0),blik=(.8,.55 if t>35.9 else 0),ha=(P[0]-s*mix(1.0,3.0,gl(tr,0,.4)),P[1]-s*mix(.4,3.2,gl(tr,0,.4))),hb=hh,ba=1,bb=-1,fa=(P[0]-s*mix(.35,4.3,gl(tr,0,.4)),mix(y0,P[1]-s*.4,gl(tr,0,.4))+14*math.sin(t*20)*tr),fb=(P[0]+s*mix(.35,-4.4,gl(tr,0,.4)),mix(y0,P[1]+s*.6,gl(tr,0,.4))-14*math.sin(t*20)*tr),ka=1 if tr<=0 else -1,kb=-1 if tr<=0 else 1,fod=(1,1),fv=(60*gl(tr),60*gl(tr)),ga='slap',gb='hold',haar=(-.3-3.0*tr,t));g.tegn(C,'a')
        if not arm_med:
            q=t-loes;w=(12+30*math.exp(-6*q)*math.cos(q*20) if t<36.62 else mix(12,-14,gl(t,36.62,36.75))+8*math.sin(t*26));L=2.0
            with C.k(s,hh[0]+8,hh[1],w):
                C.knogle((.10,.07),(1.62,.10),.085,.055,.062,.105,.88,4,6);C.knogle((.10,-.05),(1.62,0),.12,.074,.088,.165,1.05,5,8);C.knogle((1.62,0),(3.25,-.12),.185,.115,.135,.225,1.05,3,12)
                if t>36.62: haand(C,(3.25,-.12),30+26*math.sin(t*26),'aaben',1,4,1.15) if False else None
            C.kugle(hh[0]+8,hh[1],15,al=1.,ao=0)
            for j in range(4): C.kaede([(hh[0]+10,hh[1]-14+j*9),(hh[0]-16,hh[1]-18+j*11),(hh[0]-34,hh[1]-10+j*10)],[8,8,5],1.1,j,4)
        for k in range(3):
            if t>36.7: C.linje([(X-300-k*50,900+k*90),(X-520-k*60,900+k*90)],6,.7,1)
# ---------------------------------------------------------------- dummehatten
@sc(37.33,38.53)
def dum(C,t):
    C.l=Lys(330,200,560);u=lin(t,37.33,38.53);h=ud(lin(t,37.74,37.92),1.5);ry=ryst(t,((37.92,9),));s=236;x,y=450,800;kig=ud(lin(t,38.02,38.34),2.4);fl=bt(t,37.40,37.6)
    with C.kam(1.03+.05*u,540,860,0,540,860+ry*math.sin(t*80)):
        C.skrav([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.12,30,.6,1.,grad=(540,600,1.3,540,1800,.3));lag('tavle',lambda A:(A.form([(0,0),(1000,0),(1000,560),(0,560)],R=24,al=.7,sd=2,v=0,ao=30),A.flad([(34,34),(966,34),(966,526),(34,526)],.05),A.skrav([(34,34),(966,34),(966,526),(34,526)],.14,8,.7,1.)),1010,600);laeg(C,'tavle',60,210)
        midt(C,'1+1=3',118,812,400,.70,0,0)
        # hans hoved dukker op bagved
        X=mix(1330,850,kig);C.kranie(X,905,175,-14,ya=-30,pi=-2,lid=.42,blik=(-.8,.1),ao=26,al=.95,vred=.35);C.kaede([(X+40,1190),(X+110,1500)],[30,30],.5,1,10) if False else None
        f=Fig(x,y+s*5.35,s,skr=0,hov=(-6+4*math.sin(t*5),-26+10*math.sin(t*2.2),-8),lid=.72,blik=(-.9 if t<38.2 else mix(-.9,.9,bt(t,38.2,38.3)),-.8 if t<38.2 else 0),gab=-.35*fl+.12*fl*math.sin(t*30),haar=(.3*math.sin(t*5),t),ha=(x-s*2.4,y+s*4.4),hb=(x+s*2.2,y+s*4.4));f.hals(C);f.krop(C);f.hoved(C)
        # hatten
        hy=mix(-900,0,h)-26*math.exp(-9*max(0,t-37.92))*abs(math.sin((t-37.92)*20))*(t>37.92)
        with C.k(s,x-4,y+hy,-6+4*math.sin(t*5)):
            C.form(kurve([(-.80,-.72),(-.42,-1.62),(0,-2.62),(.42,-1.62),(.80,-.72),(0,-.55)],5,True) if False else [(-.86,-.72),(0,-2.75),(.86,-.72),(.5,-.60),(0,-.56),(-.5,-.60)],R=.55,al=1.25,sd=6,v=70,ao=20);midt(C,'DUM',.62*1,0,-1.12,.04,0,0) if False else None
            C.kugle(0,-2.78,.15,al=1.2,ao=6)
        if h>.05: p=(x-4+s*.115,y+hy-s*1.10);midt(C,'DUM',118,p[0]-26,p[1],.03,0,0)
        # floejt
        for q in (37.42,37.64,38.0,38.2):
            w=(t-q)/.8
            if 0<w<1: from_=(x-150,y+250);__import__('sC').node(C,from_[0]-230*w-20*math.sin(w*9),from_[1]-330*w,52*(.6+.5*w),12*math.sin(w*9),1.2*(1-w**3),q in(37.64,38.2))
# ---------------------------------------------------------------- kisten til to
def _kiste(A):
    """kiste set oppefra, 1080 x 1500, midte (540,740)"""
    A.l=Lys(250,-300,620);b,h=800,1230;O=[(540+x,740+y) for x,y in kiste(b,h,.26)];I_=[(540+x,740+y) for x,y in kiste(b-86,h-86,.26)]
    A.form(O,R=26,al=.95,sd=2,v=90,ao=44,hul=[I_]);A.form(I_,R=60,al=.58,sd=3,v=86,ao=0,loft=.9)
    for j in range(9):
        for i in range(7):
            x,y=540-300+i*100+(50 if j%2 else 0),230+j*132
            if cv2.pointPolygonTest(np.float32(I_),(float(x),float(y)),True)>30: A.moerk(x,y,46,46,.5);A.kugle(x,y,9,al=.8,ao=4)
    for sg in (-1,1): A.form(kurve([(540+sg*30,216),(540+sg*170,196),(540+sg*(230),226),(540+sg*300,400),(540+sg*180,424),(540+sg*36,410)],6,True),R=52,al=1.02,sd=5+sg,v=20,ao=24)
@sc(38.53,40.23)
def ender(C,t):
    C.l=Lys(300,100,560);lag('kiste',_kiste,1080,1500);u=lin(t,38.53,40.23);n=ud(lin(t,38.90,39.12),1.6);ry=ryst(t,((39.12,14),));z=1.0+.05*u
    with C.kam(z,540,780,3-4*u,540,780+ry*math.sin(t*85)):
        C.skrav([(-300,-300),(1400,-300),(1400,2200),(-300,2200)],.26,48,.62,1.,grad=(540,780,1.1,540,2100,.4));r=np.random.default_rng(2)
        for k in range(190): x,y=r.uniform(-60,1140),r.uniform(-60,1900);h=r.uniform(16,40);v=r.uniform(0,6.28);C.linje([(x,y),(x+math.cos(v)*h,y+math.sin(v)*h)],3,r.uniform(.18,.5))
        for x,y,q in ((70,300,1),(1010,220,1.2),(60,1080,1.1),(1020,1010,.9),(90,1370,.8)): [C.kugle(x+math.cos(a)*24*q,y+math.sin(a)*24*q,15*q,10*q,math.degrees(a),al=1.0,ao=6) for a in np.linspace(0,5.24,6)];C.kugle(x,y,11*q,al=.4,ao=3)
        laeg(C,'kiste',0,60);s=84;Y=700
        # han ligger klar og klapper paa den tomme pude
        kl_=max(0,math.sin((t-38.5)*22))*(t<39.0);f=Fig(382,Y+20,s,ryg=0,hov=(mix(6,9,n),mix(24,34,n),0),lid=.7*(1-bt(t,39.9,40.0)*0),blik=(.8,.1),ha=(382-s*1.5,Y-s*4.9),hb=(382+s*mix(2.5,1.9,n),Y-s*mix(3.7-.25*kl_,2.6,n)),ba=-1,bb=1,fa=(382-s*.55,Y+s*4.75),fb=(382+s*.45,Y+s*4.72),ka=1,kb=-1,fod=(-1,1),ga='hvil',gb='aaben' if n<.5 else 'slap')
        f.tegn(C,'a')
        if n>0:
            zz=mix(2.6,1.,n);X=mix(1000,680,n);Y2=mix(-700,Y+36,n)
            C.moerk(X,Y2,190*zz,560*zz,.3*n)
            g=Fig(X,Y2,s*zz,ryg=-4*n,hov=(mix(30,-14,n),-26,0),nak=-4,lid=.75-.75*bt(t,39.46,39.6),blik=(-.7,.1),ha=(X-s*1.5*zz,Y2-s*mix(5.2,2.9,n)*zz),hb=(X+s*mix(3.2,1.0,n)*zz,Y2-s*mix(5.,1.6,n)*zz),ba=1,bb=-1,fa=(X-s*mix(1.6,.5,n)*zz,Y2+s*4.6*zz),fb=(X+s*mix(1.6,.5,n)*zz,Y2+s*4.6*zz),ka=1,kb=-1,fod=(-1,1),ga='slap',gb='slap',haar=(.9*(1-n)+.1*math.sin(t*2),t));g.tegn(C,'b')
        for q,x in ((39.16,540),(39.40,470),(39.62,610),(39.86,520)):
            w=(t-q)/1.0
            if 0<w<1: hjerte(C,x+30*math.sin(w*7),470-330*w,34+26*w,0,12*math.sin(w*8),1.25*(1-w**3))
# ---------------------------------------------------------------- masken: bag den er maanen
@sc(40.23,41.63)
def vide(C,t):
    C.l=Lys(250,150,560);w=bt(t,40.60,41.12);u=lin(t,40.23,41.63);s=262;x,y=540,730;hz=3*math.sin(t*3)
    with C.kam(1.03+.05*u,540,860,0,540,860):
        C.skrav([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.11,-30,.6,1.,grad=(540,600,1.3,540,1800,.3));stjerner(C,t,1.*w,1900);C.dis(x,y,900,.10+.22*w)
        f=Fig(x,y+s*5.3,s,hov=(hz,0,0),ha=(x-s*2.4,y+s*4.2),hb=(x+s*3,y+s*4));f.hals(C);f.krop(C)
        with C.k(s,x,y,hz): haarlok(C,.25*math.sin(t*3)+.5*w*math.sin(t*9),t,True,1.)
        C.maane(x,y-6,s*.99,ro=-18+20*w,glo=.30*w,al=1.05)
        # maanen smiler med coverets oejne: to buer
        if w>.4:
            a=gl(w,.4,1.);[C.linje([(x+sg*95+math.cos(q)*52,y+20+math.sin(q)*34) for q in np.linspace(3.5,5.93,16)],17*a,.03,.95) for sg in (-1,1)];C.linje([(x+math.cos(q)*92,y+92+math.sin(q)*58) for q in np.linspace(.35,2.79,20)],15*a,.03,.95)
        with C.k(s,x,y,hz): haarlok(C,.25*math.sin(t*3)+.5*w*math.sin(t*9),t,False,1.) if w>.25 else None
        mx,my,mv=x+mix(0,285,w),y+mix(0,250,w)-60*math.sin(math.pi*w),mix(hz,24,w)
        C.kranie(mx,my,s*mix(1.,.86,w),mv,ya=mix(0,-16,w),lid=mix(.6,0,gl(w,.1,.5)),blik=(.5*math.sin(t*4),0),ao=30)
        with C.k(s,x,y,hz): haarlok(C,.25*math.sin(t*3),t,False,1.) if w<=.25 else None
        # haanden holder masken i kanten
        g=ud(lin(t,40.28,40.58),2);hx,hy=mix(1300,mx+s*1.02*mix(1.,.86,w),g),mix(1300,my+s*.42,g)
        with C.k(225,hx,hy): C.knogle((2.6,3.0),(.06,.06),.21,.13,.13,.2,1.,1,16);C.knogle((2.9,2.8),(.12,-.06),.16,.09,.09,.14,.92,2,12);haand(C,(0,0),204,(.55,.7),-1,3,1.35,1.08,12)
# ---------------------------------------------------------------- fossilerne: ned gennem fortiden
def ammonit(A,x,y,r,v=0.,al=.95):
    with A.k(1.,x,y,v):
        A.kugle(0,0,r*1.04,al=al*.42,sd=2,ao=20);Q=[(math.cos(a)*r*.93*math.exp(-a*.135),math.sin(a)*r*.93*math.exp(-a*.135)) for a in np.linspace(0,17,150)];A.kaede(Q,np.array([r*.215*math.exp(-a*.135) for a in np.linspace(0,17,150)]),al,3,12)
        for a in np.linspace(0,14,62): e=math.exp(-a*.135);p=np.array([math.cos(a),math.sin(a)])*r*.93*e;n=np.array([math.cos(a),math.sin(a)]);A.linje([p-n*r*.17*e,p+n*r*.17*e],max(3.4*e*2,1.5),.04,.7)
def fiskeben(A,x,y,L,v=0.,al=1.,glip=0.):
    with A.k(L/10,x,y,v):
        P=[(-3.6+k*.42,.10*math.sin(k*.7)) for k in range(20)];A.kaede(P,np.linspace(.20,.09,20),al,1,8)
        for k in range(1,18): h=(1.55*math.sin(math.pi*(k+3)/24)**.8);px,py=P[k];[A.kaede(kurve([(px,py),(px+.18,py+g*h*.6),(px+.52,py+g*h)],4),np.linspace(.085,.04,9),al,k,4) for g in (-1,1)]
        A.form(kurve([(-3.3,-.95),(-4.2,-.86),(-5.3,-.05),(-4.5,.42),(-3.9,.86),(-3.3,.86)],5,True),R=.42,al=al,sd=4,v=0,ao=10);A.kugle(-4.25,-.18,.24,al=.05,ao=0);A.linje([(-5.2,.02),(-4.5,.12-glip*.2)],.09,.02)
        for g in (-1,1): A.form([(4.3,0),(5.5,g*1.25),(5.2,g*.2)],R=.16,al=al,sd=5,v=30,ao=6)
def dino(A,x,y,s,v=0.,al=1.):
    """T-rex-kranie fra siden"""
    with A.k(s,x,y,v):
        A.form(kurve([(1.25,-.95),(.35,-1.10),(-.6,-.88),(-1.55,-.55),(-2.0,-.18),(-1.95,.22),(-1.2,.30),(-.2,.34),(.5,.42),(.95,.86),(1.32,.80),(1.42,0)],6,True),R=.40,al=al,sd=3,v=8,ao=18,hul=[kurve([(.55,-.62),(.88,-.50),(.86,-.12),(.60,-.20)],5,True),kurve([(-.05,-.55),(.34,-.52),(.30,-.10),(-.25,-.12)],5,True),kurve([(-1.45,-.30),(-1.2,-.34),(-1.15,-.16),(-1.4,-.12)],5,True)])
        A.form(kurve([(1.20,.95),(.75,1.12),(-.4,.98),(-1.75,.86),(-1.9,.62),(-1.0,.66),(.2,.72),(.9,.70)],6,True),R=.24,al=al*.92,sd=4,v=4,ao=14)
        for k in range(11): q=-1.82+k*.20;A.form([(q,.24),(q+.15,.24),(q+.05,.58-.02*k)],R=.05,al=al*1.15,sd=k,v=90,ao=4)
        for k in range(9): q=-1.68+k*.20;A.form([(q,.72),(q+.13,.72),(q+.06,.44)],R=.045,al=al*1.05,sd=k,v=90,ao=3)
def _jord(A):
    """fortiden set i snit, 1080 x 4200"""
    A.l=Lys(300,-500,1500);A.skrav([(-20,560),(1100,560),(1100,4220),(-20,4220)],.26,4,.66,1.);r=np.random.default_rng(15)
    for k,y in enumerate((900,1380,1900,2440,3000,3560,4040)):
        P=[(x,y+26*math.sin(x*.006+k)+r.uniform(-9,9)) for x in range(-40,1200,90)];K=kurve(P,4);A.skrav(np.vstack([K,[(1160,y+230),(-40,y+230)]]),.16+.13*(k%2),6-14*(k%3),.6,.75);A.kaede(K,[7]*len(K),.42,k,14)
    for k in range(210): x,y=r.uniform(0,1080),r.uniform(640,4180);q=r.uniform(4,17);A.kugle(x,y,q,q*.7,r.uniform(0,180),al=r.uniform(.25,.6),sd=k,ao=6)
    bakke(A,[(-60,560),(300,520),(640,512),(900,530),(1160,566)],v=.24,bund=660,graes=260,lys=.7,gh=36,sd=3)
    for x,v,L in ((150,1.45,300),(420,1.75,240),(700,1.3,330),(960,1.65,260)):
        for w in (-.35,0,.4): A.kaede(kurve([(x,560),(x+math.cos(v+w)*L*.4,560+math.sin(v+w)*L*.4),(x+math.cos(v+w*1.6)*L*(.9 if w else 1.1),560+math.sin(v+w*1.6)*L*(.9 if w else 1.1))],5),np.linspace(11,3,11),.5,1,6)
    # hendes gamle minder
    ammonit(A,250,1130,150,20);fiskeben(A,740,1120,480,-12)
    hjerte(A,300,1620,120,.45,-14,.95);A.kaede([(120,1700),(500,1520)],[9,9],1.,1,6);A.form([(500,1520),(470,1496),(528,1500),(516,1556)],R=6,al=1.,ao=5)
    f=Fig(735,1690,58,ryg=-86,bue=-6,hoft=-84,hov=(-96,20,0),nak=0,lid=0,ha=(735-190,1690-120),hb=(735-140,1690+30),fa=(735+230,1690-60),fb=(735+250,1690+30),ga='hold',gb='slap',fv=(-90,-90));f.tegn(A,'a')
    P=kurve([(560,1572),(590,1500),(570,1440)],5);A.kaede(P,[6]*len(P),.8,1,5);[A.kugle(570+math.cos(a)*22,1428+math.sin(a)*22,17,13,math.degrees(a),al=1.,ao=5) for a in np.linspace(0,5,6)];A.kugle(570,1428,14,al=1.1,ao=4)
    dino(A,560,2230,205,-5);[A.kaede([(860+i*70,2330+i*22),(890+i*70,2230+i*24)],[26,20],.9,i,10) for i in range(4)]
    ammonit(A,860,2760,190,-40);[ammonit(A,x,y,q,v,.85) for x,y,q,v in ((150,2650,74,60),(300,2760,52,10),(620,2620,60,200))];fiskeben(A,300,2900,330,14,.8)
    A.maane(540,3430,330,ro=30,al=.85,glo=0,ao=0);A.moerk(540,3430,350,350,.12)
@sc(41.63,44.43)
def fort(C,t):
    lag('jord',_jord,1080,4240,z=.9);C.l=Lys(540,700,600);K=[(41.6,330),(41.97,560),(42.42,1130),(42.72,1230),(42.93,1720),(43.42,1840),(43.62,2260),(43.95,2330),(44.45,3440)];x=[k[0] for k in K];q=float(np.interp(t,x,[k[1] for k in K]))
    # bloedt mellem punkterne
    for (a,ya),(b,yb) in zip(K,K[1:]):
        if a<=t<b: q=mix(ya,yb,gl(t,a,b))
    v=np.interp(t+.03,x,[k[1] for k in K])-np.interp(t-.03,x,[k[1] for k in K]);z=1.04+.03*math.sin(t*1.7)
    with C.kam(z,540,q+130,1.5*math.sin(t*1.3),540,860):
        stjerner(C,t,1.,470,(0,-40));C.maane(800,150,90,glo=.25);laeg(C,'jord',0,0)
        # lampen: en lyskreds foelger med ned
    Y,X=np.mgrid[0:H:8,0:W:8].astype(F32);m=np.clip(1.55-((X-540-120*math.sin(t*2.3))**2/620**2+(Y-740)**2/700**2),.16,1.35);C.I*=cv2.resize(m,(W,H))
    C.dis(540,740,760,.05)
# ---------------------------------------------------------------- gardinet for vores liv
def fold(C,x0,x1,y0,y1,n,t,al=.75,sd=0):
    b=(x1-x0)/n
    for i in range(n): x=x0+(i+.5)*b;C.kaede([(x,y0),(x+5*math.sin(t*3+i),(y0+y1)/2),(x+3*math.sin(t*4+i*2),y1)],[b*.66]*3,al*(.72+.28*(i%2)),sd+i,10)
@sc(44.43,45.73)
def liv(C,t):
    C.l=Lys(540,200,520);u=lin(t,44.43,45.73);g=ud(lin(t,45.10,45.52),2.);lag('tapet',_tapet,1200,2160)
    with C.kam(1.02+.07*u,540,820,0,540,820):
        C.skrav([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.20,0,.6,1.,br=1.4)
        for j in range(17): C.linje([(-60,j*118-20),(1140,j*118-20)],3,.32);[C.linje([(i*190+(95 if j%2 else 0)-60,j*118-20),(i*190+(95 if j%2 else 0)-60,j*118+98)],3,.28) for i in range(8)]
        x0,x1,y0,y1=170,910,240,1250;C.form([(x0-54,y0-54),(x1+54,y0-54),(x1+54,y1+54),(x0-54,y1+54)],R=22,al=.95,sd=3,v=0,ao=40,hul=[[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]]);C.form([(x0-90,y1+46),(x1+90,y1+46),(x1+90,y1+104),(x0-90,y1+104)],R=20,al=1.,sd=4,v=0,ao=30)
        M=C.I.copy();Q=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];C.flad(Q,.60);C.skrav(Q,.66,80,.9,.6,grad=(540,560,1.2,540,1250,.55));C.dis(540,700,760,.30)
        # stue: en lampe og de to, der danser taet
        C.l=Lys(540,330,420,.95);C.kaede([(540,y0),(540,330)],[5,5],.4,1,4);C.form(kurve([(440,430),(500,330),(580,330),(640,430),(540,446)],5,True),R=30,al=1.5,ao=10)
        ser=bt(t,44.80,44.95);s=92;yy=1330;sw=math.sin(math.pi*(t-D0)/SL)*(1-ser)
        h=Fig(420+10*sw,yy-s*3.0,s,ryg=3*sw,hov=(4*sw-3,mix(34,0,ser),0),lid=.5+.45*ser,blik=(.7*(1-ser),.1),ha=(mix(560,x0+26,bt(t,44.98,45.12)),mix(yy-s*4.4,700,bt(t,44.98,45.12))),hb=(620,yy-s*4.0),ba=1 if t>45.05 else -1,bb=1,ga='hold')
        k=Fig(670+10*sw,yy-s*2.9,s,ryg=3*sw,hov=(4*sw+3,mix(-34,0,ser),0),lid=.2+.75*ser,blik=(-.7*(1-ser),.1),ha=(520,yy-s*4.6),hb=(mix(560,x1-26,bt(t,44.98,45.12)),mix(yy-s*5.0,700,bt(t,44.98,45.12))),ba=1,bb=-1 if t>45.05 else 1,haar=(.6*sw,t),gb='hold');k.arm(C,'a');h.arm(C,'b');k.hals(C);k.krop(C);k.hoved(C);h.hals(C);h.krop(C);h.hoved(C);h.arm(C,'a');k.arm(C,'b')
        C.l=Lys(540,100,620);w=mix(70,(x1-x0)/2+14,g)
        for sg in (-1,1): a,b=(x0-20,x0+w) if sg<0 else (x1-w,x1+20);fold(C,a,b,y0-20,y1+20,7,t,.86,sg+3)
        ms=np.zeros_like(C.I);cv2.fillPoly(ms,[np.round(C.mm(Q)*16).astype(np.int32)],1.,cv2.LINE_AA,4);C.I[:]=M*(1-ms)+C.I*ms
        if g<.98: C.kaede([(540,y0),(540,y1)],[9,9],.75,1,8);C.kaede([(x0,620),(x1,620)],[9,9],.75,2,8)
        C.dis(540,740,700,-.0)
        if t>45.5: p=ud(lin(t,45.52,45.62),2);C.kaede([(470,560),(540,430),(610,560)],[4,4,4],.9,1,3);C.form([(330,560),(750,560),(750,730),(330,730)],R=14,al=1.05,sd=5,v=0,ao=20);midt(C,'PRIVAT',int(124*p)+8,540,644,.03,0,0)
# ---------------------------------------------------------------- bladet: coveret er forsiden
COV=None
def cover():
    global COV
    if COV is None: a=cv2.imread(HER+'/../dele/cover.jpg',0).astype(F32)[56:676,46:666];a=cv2.resize(a,(1000,1000),interpolation=cv2.INTER_CUBIC);COV=np.interp(a,np.array([0,17,38,75,104,136,158,255.]),np.array([.0,.03,.24,.50,.66,.80,.90,1.])).astype(F32)*1.10
    return COV
def _blad(A):
    """bladet, 940 x 1330"""
    from tekst import maske
    A.l=Lys(300,-300,700);A.form([(20,20),(920,20),(920,1310),(20,1310)],R=8,al=.9,sd=2,v=0,ao=16);A.flad([(26,26),(914,26),(914,1304),(26,1304)],.030);z=A.z
    c=cover();x,y=A.m((36,250));n=int(868*z);k=cv2.resize(c,(n,n),interpolation=cv2.INTER_AREA);X,Y=int(x),int(y);A.I[Y:Y+n,X:X+n]=np.maximum(A.I[Y:Y+n,X:X+n],k*(.86+.28*TAND[:n,:n]))
    midt(A,'MÅNEPOSTEN',148,470,132,.95,0,0);A.linje([(50,226),(890,226)],5,.8);A.linje([(50,238),(890,238)],2.5,.6)
    midt(A,'Nr. 1',40,110,34+14,.7,0,0);midt(A,'Natudgave',40,470,34+14,.7,0,0);midt(A,'Pris: 1 dans',40,800,34+14,.7,0,0)
    midt(A,'HAN ER VÅGEN',92,470,1180,.92,0,0);midt(A,'Set i måneskin. Danser stadig.',50,470,1254,.72,0,0)
@sc(45.73,48.43)
def fors(C,t):
    lag('tapet',_tapet,1200,2160);lag('blad',_blad,940,1330,z=1.15);C.l=Lys(330,150,520);u=lin(t,45.73,48.43);ind_=ud(lin(t,45.76,46.05),2.2);ned=ud(lin(t,47.58,47.86),2.);ry=ryst(t,((47.01,12),));fl=math.exp(-8*max(0,t-47.01))*(t>=47.01);z=mix(1.03,.93,gl(t,46.2,47.05))+.03*lin(t,47.05,48.43)
    with C.kam(1.0,540,900,0,540+ry*math.sin(t*90),900):
        laeg(C,'tapet',-60,-60,ly=.8);C.dis(540,700,900,.06)
        # manden bag bladet
        s=176;f=Fig(540,640+s*5.35,s,hov=(3*math.sin(t*3),0,-2),lid=.10+.75*ned,blik=(.0,.15),ha=(150,1100),hb=(930,1100));f.hals(C);f.krop(C);f.hoved(C)
        Y=mix(2100,632,ind_)+750*ned;v=1.4*math.sin(t*2.3)
        laeg(C,'blad',540,Y,.98*z,v,(470,650))
        for sg in (-1,1):
            hx,hy=540+sg*450*z*.98*.98,Y+250
            with C.k(205,hx,hy): C.knogle((sg*1.5,3.0),(0,.1),.21,.13,.13,.2,1.,1,16);C.knogle((sg*1.85,2.9),(sg*.12,.06),.16,.09,.09,.14,.92,2,12)
            for j in range(4): C.kaede(kurve([(hx+sg*6,hy-30+j*30),(hx-sg*34,hy-52+j*34),(hx-sg*84,hy-44+j*35)],5),np.linspace(20,13,11),1.12,j,9);C.kugle(hx-sg*34,hy-52+j*34,20,al=1.1,sd=j,ao=5)
        C.I*=1-(.55*ind_*(1-ned)+.80*ned)*np.clip((np.arange(H,dtype=F32)[:,None]-1255)/150,0,1)
        if fl>.02: C.dis(540,760,1100,.55*fl);C.I+=.35*fl
# ---------------------------------------------------------------- fiskehistorien
@sc(48.43,49.74)
def overdriv(C,t):
    C.l=Lys(330,150,520);u=lin(t,48.43,49.74);g=.16*bt(t,48.46,48.6)+.24*fj(t-48.81,6,11)+1.0*fj(t-49.05,5,9)+.35*bt(t,49.3,49.7);s=104;x,y=540,820;hw=130+470*g;ry=ryst(t,((49.05,12),))
    with C.kam(1.03-.05*kl(g),540,860,0,540+ry*math.sin(t*88),860):
        rum(C);C.dis(540,600,800,.10);C.moerk(540,GULV-28,300,44,.8)
        f=Fig(x,y,s,hov=(4*math.sin(t*6),0,-3),lid=.7+.3*kl(g),blik=(math.sin(t*7)*.7,.2),gab=.5*abs(math.sin(t*12)),fa=(x-96,y+s*4.55),fb=(x+96,y+s*4.55),ka=1,kb=-1,fod=(-1,1),ha=(x-300,y-200),hb=(x+300,y-200));f.ben(C,'a');f.ben(C,'b');f.hals(C);f.krop(C);f.hoved(C);yh=y-s*3.2
        # armene faar flere og flere led
        for sg,sk in ((-1,f.w(f.sa)),(1,f.w(f.sb))):
            e=np.array([x+sg*hw,yh+10*math.sin(t*9)]);d=abs(e[0]-sk[0]);n=max(2,int(math.ceil(d/150)));n+=n%2;P=[sk]
            for k in range(1,n): P.append(np.array([mix(sk[0],e[0],k/n),mix(sk[1],e[1],k/n)+(74 if k%2 else -20)*(1-.3*kl(g))+(0 if d>200 else 60)]))
            P.append(e)
            for k in range(n): a,b=P[k],P[k+1];C.knogle(a,b,.20*s,.12*s,.10*s,.17*s,1.,k,10)
            with C.k(s,e[0],e[1]): haand(C,(0,0),-90 if sg<0 else -90,'aaben',sg,1,1.35,1.08)
        fiskeben(C,x,yh-20,max(2*hw-60,80)*1.0,2*math.sin(t*8),1.25,abs(math.sin(t*12)))
        for sg in (-1,1): C.linje([(x+sg*(hw+0),yh-190),(x+sg*(hw+0),yh-150)],6,.9)
        midt(C,('%d cm'%int(12+300*g**1.6)) if g<1.25 else '9 meter',104,246,806,.95,0,.6)
# ---------------------------------------------------------------- aarstiderne
def viskelaeder(C,x,y,z=1.,v=-24.):
    """et rigtigt viskelaeder i en knoglehaand; (x,y) er hjoernet, der gnider"""
    with C.k(z,x,y,v):
        C.moerk(120,40,240,90,.6);C.form([(0,0),(330,-20),(336,-150),(8,-132)],R=26,al=1.75,sd=2,v=0,ao=26);C.form([(120,-6),(340,-22),(346,-156),(128,-142)],R=18,al=.55,sd=3,v=0,ao=8);C.kaede([(140,-76),(326,-90)],[3,3],1.6,1,0)
        with C.k(205,400,-60): C.knogle((2.6,1.9),(.05,.05),.21,.13,.13,.2,1.,1,16);C.knogle((2.9,1.6),(.10,-.08),.16,.09,.09,.14,.92,2,12)
        for j in range(4): C.kaede(kurve([(410-j*8,-150+j*34),(330,-196+j*46),(236,-176+j*44)],5),np.linspace(23,14,11),1.12,j,10);C.kugle(330,-196+j*46,23,al=1.12,sd=j,ao=6)
        for k in range(7): C.kugle(-20-k*17,8+10*math.sin(k*3),6+3*math.sin(k*5),4,k*40,al=1.2,ao=3)
_ar=np.random.default_rng(31);GREN=[]
def _hgren():
    """traeet er en haand op af jorden: fingrene er grene. giver knoglerne og enderne (til blomster, blade og sne)"""
    r=np.random.default_rng(23);K=[];E=[]
    def g(p,v,l,w,d):
        q=np.array(p)+np.array([math.cos(v),math.sin(v)])*l;K.append((tuple(p),tuple(q),w))
        for k in range(3): E.append((mix(np.array(p),q,.35+.3*k),d))
        if d<4:
            for dv in ((-.62,-.18,.24,.66) if d==0 else (-.42,.40)): g(q,v+dv+r.normal(0,.10),l*(.80 if d else .74)*r.uniform(.85,1.1),w*.70,d+1)
        else: E.append((q,d))
    g((760,1210),-1.62,265,30,0);return K,E
@sc(49.74,52.43)
def aar(C,t):
    global GREN
    if not GREN: GREN=_hgren()
    K,E=GREN;C.l=Lys(330,150,520);S=[50.26,50.82,51.32,51.83];b=(t-D0)/SL;f_=lambda k:bt(t,S[k]-.03,S[k]+.16);foraar=f_(0)*(1-f_(1));som=f_(1)*(1-f_(2));eft=f_(2)*(1-bt(t,51.72,51.95));vin=f_(3);u=lin(t,49.74,52.43);vind=.02*math.sin(t*2)+.05*eft
    with C.kam(1.02+.05*u,560,860,0,540,860):
        C.skrav([(-200,-200),(1400,-200),(1400,1300),(-200,1300)],.10+.10*som,20-30*eft,.6,1.,grad=(540,200,1.2,540,1290,.7));stjerner(C,t,1-som*.5,1000);C.maane(230,360,120,glo=.24)
        bakke(C,[(-80,1236),(300,1216),(700,1206),(1160,1240)],v=mix(.24,.95,vin),vin=60,taet=mix(.62,.98,vin),graes=int(170*(1-vin)),lys=.65,gh=28+18*som,sd=4,t=t)
        for i,(p,q,w) in enumerate(K): C.knogle(p,q,w*1.5,w*.90,w*.78,w*1.25,.95,i,10 if w>15 else 5)
        C.knogle((772,1330),(760,1210),52,42,36,44,.95,2,14)
        for i,(p,d) in enumerate(E):
            h=(i*.618)%1;x,y=p[0]+18*math.sin(i*2.4),p[1]+16*math.cos(i*3.1)+4*math.sin(t*3+i)
            if d<1: continue
            a=foraar*ud(kl((t-S[0]+.03)/.3-h*.5),2.2) if t<S[1]+.2 else 0
            if a>.05: q=22*a*(.7+.5*h);[C.kugle(x+math.cos(e)*q*.75,y+math.sin(e)*q*.75,q*.52,al=1.35,sd=i,ao=3) for e in np.linspace(h*6,h*6+5.03,5)];C.kugle(x,y,q*.30,al=.3,ao=0)
            a=som*ud(kl((t-S[1]+.03)/.26-h*.4),2.)
            if a>.05: q=34*a*(.7+.5*h);v=h*360+12*math.sin(t*3+i);[C.kugle(x+math.cos(math.radians(v+e))*q*.7,y+math.sin(math.radians(v+e))*q*.7,q*.72,q*.36,v+e,al=.80,sd=i+e,ao=5) for e in (0,95,200)]
            if eft>.02:
                w=t-S[2]-h*.55;q=27*(.7+.5*h);x_=x-(max(w,0)*210+60*math.sin(w*5+i))*(w>0);y_=y+(max(w,0)**1.4*620);
                if y_<1235+40*h: v=h*360+w*300*(w>0);C.kugle(x_,y_,q,q*.42,v,al=1.0*min(1,eft*2),sd=i,ao=4);C.linje([(x_-math.cos(math.radians(v))*q,y_-math.sin(math.radians(v))*q),(x_+math.cos(math.radians(v))*q*1.4,y_+math.sin(math.radians(v))*q*1.4)],2.4,.1)
            if vin>.02 and i%2==0: C.kugle(x,y-10,24*vin*(.7+.5*h),12*vin,0,al=1.7,ao=0)
        # baenken og de to: han er der kun hver anden aarstid
        for yy in (940,1010): C.kaede([(70,yy),(560,yy)],[15,15],.85,int(yy),12)
        s=74;her=(1-lin(t,50.02,50.24)) if t<50.6 else bt(t,50.80,50.96) if t<51.2 else 1-lin(t,51.30,51.46) if t<51.7 else bt(t,51.84,52.0);vk=1-her
        def hun(X,op): return Fig(X,1070,s,hov=(op,mix(22,-24,1) if op<3 else 20,2),lid=.75,blik=(-.6,.2) if vk<.5 else (-.4,.6),ha=(X-s*1.2,1070-s*.2),hb=(X+s*1.1,1070-s*.1),ba=1,bb=-1,fa=(X-s*.6,1240),fb=(X+s*.7,1240),ka=-1,kb=1,fod=(1,1),haar=(.2*math.sin(t*2)-1.2*eft,t))
        f=Fig(190,1070,s,hov=(5,26,2),lid=.7,blik=(.7,.1),ha=(190-s*1.2,1070-s*.2),hb=(190+s*1.9,1070-s*.2),ba=1,bb=-1,fa=(190-s*.6,1240),fb=(190+s*.6,1240),ka=-1,kb=1,fod=(1,1))
        if her>.02:
            I0=C.I.copy();f.tegn(C,'a')
            if her<1:
                # han viskes ud: udtvaeret blyant i siksak
                m=np.ones_like(C.I);n=int(17*(1-her)+.5)
                for k in range(n): yy=576+k*45;a,b_=C.m((60,yy)),C.m((330,yy+30));cv2.line(m,(int(a[0]),int(a[1])),(int(b_[0]),int(b_[1])),0.,int(52*C.z),cv2.LINE_AA)
                C.I[:]=I0*(1-m)+C.I*m
                if t<50.6: vl=(math.sin((t-50.02)*58)*.5+.5);viskelaeder(C,mix(60,330,vl),576+17*(1-her)*45,1.,-128)
        if vk>.4:
            for k in range(9): yy=690+k*62;C.linje([(80+20*math.sin(k*2),yy),(300+18*math.cos(k*3),yy+26)],24,.16,.30*vk)
        if vin>.02: C.kaede([(70,928),(560,928)],[15*vin,15*vin],1.7,1,0)
        g=hun(410,-6 if vk<.5 else 8);
        if vin>.02 and her>.5: f.tegn(C,'a');C.kugle(f.w(f.ho)[0],f.w(f.ho)[1]-s*1.10,s*.85*vin,s*.26*vin,0,al=1.7,ao=0)
        g.tegn(C,'b')
        if vin>.02:
            r=np.random.default_rng(5);C.kugle(g.w(g.ho)[0],g.w(g.ho)[1]-s*1.10,s*.85*vin,s*.26*vin,0,al=1.7,ao=0)
            for k in range(130): x,y,w=r.uniform(-60,1200),r.uniform(0,1),r.uniform(2.5,8);yy=((y+t*.42*(1+w*.08))%1)*1700-100;C.kugle(x+26*math.sin(t*2+k),yy,w,al=1.8*vin,ao=0)
# ---------------------------------------------------------------- natten: tilbage paa kirkegaarden, og de rejser sig til dansen
def ikon(C,k,x,y,s,al=.95):
    if k==0: hjerte(C,x,y,s*.92,0,0,1.5)
    elif k==1: C.kaede([(x-s*.7,y),(x+s*.7,y)],[s*.2]*2,1.5,1,4);C.kaede([(x,y-s*.7),(x,y+s*.7)],[s*.2]*2,1.5,2,4)
    else:
        C.form(kurve([(x-s*.9,y-s*.65),(x+s*.9,y-s*.65),(x+s*.95,y+s*.35),(x-s*.15,y+s*.42),(x-s*.55,y+s*.85),(x-s*.5,y+s*.42),(x-s*.95,y+s*.3)],5,True),R=s*.3,al=1.4,ao=6)
        for j in (-1,0,1): C.kugle(x+j*s*.42,y-s*.12,s*.12,al=.05,ao=0)
STEN=[(214,'LIKE','hvis den ramte',52.72),(540,'FØLG','for flere',52.98),(866,'SKRIV','din yndlingslinje',53.22)]
def nat_par(C,t,op):
    """paa bakken: siddende (op = 0) til dansestilling (op = 1). den sidste stilling er den foerste i videoen"""
    if op>=1: par(C,540,1236,82,t,0);return
    x,y,s=540,1236,82;e=gl(op);b=(t-D0)/SL;sw=math.sin(math.pi*b);k=e;bo=abs(math.sin(math.pi*b));lf=max(0,sw)*.42*k;lg=max(0,-sw)*.42*k;hop=-.12*(1-bo)*k;M=lambda a,b_:tuple(mix(np.array(a,float),np.array(b_,float),e))
    hx,hy=M((x-1.72*s,y-.62*s),(x+s*(-1.80+.16*sw*k),y-s*(4.72-hop-.10*bo*k)));px,py=M((x+1.66*s,y-.62*s),(x+s*(1.72+.16*sw*k),y-s*(4.62-hop-.10*bo*k)));g=M((x,y-.55*s),(x+s*(.05+.35*sw*k),y-s*(7.55+.22*sw*k)))
    f1=M((x-3.1*s,y+1.0*s),(x-s*(2.05-.18*sw*k),y-s*lf));f2=M((x-1.75*s,y+1.25*s),(x-s*(.95-.18*sw*k),y-s*lg));h1=M((x+1.6*s,y+1.25*s),(x+s*(.95+.18*sw*k),y-s*lg));h2=M((x+2.95*s,y+1.0*s),(x+s*(2.05+.18*sw),y-s*lf))
    HN=Fig(px,py,s,ryg=mix(-6,4*sw*.72,e),bue=mix(-4,4*sw*.28,e),skr=-5*sw*k,hoft=4*sw*k,hov=(mix(-16+2*math.sin(t*2),4*sw+5,e),mix(-10,-34,e),mix(-6,4,e)),nak=mix(-6,-4,e),ha=g,hb=M((px+1.3*s,py+.6*s),(hx+s*.75,hy-s*3.05)),ba=1,bb=-1 if e<.5 else 1,fa=h1,fb=h2,ka=1 if e>.5 else -1,kb=1,ga='hold',gb='slap',lid=0. if e>.5 else .55*(1-e),blik=(-.8,-.3),haar=(1.1*math.cos(math.pi*b)*k+.2*math.sin(t*2)*(1-e),t),fod=(1 if e<.5 else -1,1 if e<.5 else -1),fv=(-14*lg/.42 if lg else 0,0))
    HA=Fig(hx,hy,s,ryg=mix(5,4*sw+2,e),bue=mix(3,1,e),skr=5*sw*k,hoft=-4*sw*k,hov=(mix(10+2*math.sin(t*2),4*sw-4,e),mix(16,36,e),mix(-6,4,e)),nak=3,ha=M((hx-1.3*s,hy+.6*s),(px-s*.25,py-s*1.35)),hb=g,ba=1 if e<.5 else -1,bb=1,fa=f1,fb=f2,ka=-1,kb=-1 if e>.5 else 1,ga='slap',gb='hold',lid=.55*(1-e)+.42*e,blik=(.8,mix(-.3,.1,e)))
    HA.arm(C,'b');HN.arm(C,'a');HN.ben(C,'b');HA.ben(C,'b');HN.ben(C,'a');HN.hals(C);HN.krop(C);HN.hoved(C);HA.ben(C,'a');HA.hals(C);HA.krop(C);HA.hoved(C);HN.arm(C,'b');HA.arm(C,'a')
@sc(52.43,TOT+.01)
def nat(C,t):
    q=t-TOT;C.l=Lys(540,250,430);lag('kirke',kirkegaard,2000,1200);op=lin(t,53.98,54.44);u=1-gl(t,52.43,54.40);kz=1.-.05*u
    with C.kam(kz,540,900,.8*math.sin(q*1.2),540,900):
        stjerner(C,q,.9,1250);C.dis(MX,MY,1150,.13);C.maane(MX,MY,MR+4*slag(t),glo=.20);laeg(C,'kirke',540,1236,1.,0,(1000,300))
        with C.k(1.,540,1246): C.moerk(0,6,330,46,.75*gl(op)+.2)
        nat_par(C,q,op)
        for i,(x,o,un,q0) in enumerate(STEN):
            n=ud(lin(t,q0,q0+.20),1.8)*(1-ind(lin(t,54.16+.04*i,54.38+.04*i),1.8));h=318
            if n<=.01: continue
            y=1572+4;yt=y+(1-n)*(h+40);b=296;I0=C.I.copy();l=C.l;C.l=Lys(x-200,900,520,1.05);gravsten(C,x,yt,b,h,(-3,0,3)[i],0 if i!=1 else 2,None,i,.92)
            with C.k(1.,x,yt,(-3,0,3)[i]):
                ikon(C,i,0,-h*.72,44*(1+.10*slag(t,6)));midt(C,o,96 if len(o)<5 else 88,0,-h*.40,1.,0,.75);midt(C,un,38,0,-h*.17,.88,0,.6)
            C.l=l;yk=C.m((x,y+6))[1];Y=int(yk)
            if Y<H: C.I[Y:]=I0[Y:]
            r=np.random.default_rng(i)
            for k in range(26): a=x+r.uniform(-b*.62,b*.62);hh=r.uniform(18,44);C.linje([(a,y+18),(a+r.uniform(-10,10),y+12-hh)],3.2,r.uniform(.4,.8))
            w=(t-q0)/.35
            if 0<w<1: [C.kugle(x+(k-4.5)*34*(1+w),y-150*w*(1-w)*4*(.5+.5*((k*7)%5)/4),9*(1-w)+2,al=.7,ao=0) for k in range(10)]

"""scener 24,5-35,3 s: uret med for mange arme, laaget paa hovedet, xylofonen, maanebalancen, ribbenslaagen og faldet, forkert samlet, skriget, hjertet fra coveret"""
from ting import *
import tekst as T
from tekst import ordet,maske
from sA import bt
SC=[]
def sc(a,b,**k):
    def d(f): SC.append(dict(n=f.__name__,a=a,b=b,f=f,**k));return f
    return d
def midt(C,o,n,x,y,v=.95,neg=0,sk=.5,z=1.):
    """et ord med midten i (x,y) i verden"""
    m=max(int(n*C.z),8);X,Y=C.m((x,y));b=maske(o,m,0)[3];ordet(C.I,o,m,X-b/2,Y+m*.33,v,1.,0,neg,sk,z)
# ---------------------------------------------------------------- klokken: viserne er arme, og der kommer flere og flere
UX,UY,UR=540,690,392
def _ur(A):
    """standuret, 1080 x 2000"""
    A.l=Lys(300,-250,620);A.skrav([(-60,-60),(1140,-60),(1140,2060),(-60,2060)],.12,40,.6,1.)
    P=kurve([(150,2060),(150,1180),(96,1120),(70,700),(150,330),(330,170),(540,110),(750,170),(930,330),(1010,700),(984,1120),(930,1180),(930,2060)],7);A.form(P,R=70,al=.52,sd=2,v=86,ao=50,loft=.9)
    A.form([(280,1210),(800,1210),(800,1960),(280,1960)],R=26,al=.62,sd=4,v=90,ao=20);A.flad([(318,1248),(762,1248),(762,1940),(318,1940)],.015);A.skrav([(318,1248),(762,1248),(762,1940),(318,1940)],.10,20,.5,1.)
    A.kugle(UX,UY,UR+48,al=.90,sd=3,ao=40);A.kugle(UX,UY,UR+16,al=.20,ao=0)
    for k in range(24): a=k*math.pi/12;A.kugle(UX+math.cos(a)*(UR+31),UY+math.sin(a)*(UR+31),10,al=1.1,sd=k,ao=5)
    q=np.linspace(0,6.283,120);A.flad([(UX+math.cos(a)*UR,UY+math.sin(a)*UR) for a in q],.06);A.skrav([(UX+math.cos(a)*UR,UY+math.sin(a)*UR) for a in q],.26,30,.6,1.)
    for k in range(60): a=k*math.pi/30;L=22 if k%5 else 40;A.linje([(UX+math.cos(a)*(UR-16),UY+math.sin(a)*(UR-16)),(UX+math.cos(a)*(UR-16-L),UY+math.sin(a)*(UR-16-L))],3.5 if k%5 else 9,.8)
    for k in range(12): a=math.radians(k*30-60);midt(A,str(k+1),92,UX+math.cos(a)*(UR-104),UY+math.sin(a)*(UR-104),.60)
    for sg in (-1,1): ornament(A,540+sg*250,250,150,90-sg*40,-sg,.9)
def armviser(C,v,L,ud_,sd,al=1.45):
    """en visende knoglearm fra urets midte"""
    if ud_<=.02: return
    s=L/3.75*ud_;q_=1.45
    with C.k(s,UX,UY,v): C.knogle((.0,0),(1.62,.10),.25*q_,.15*q_,.13*q_,.21*q_,al,sd,18);C.knogle((1.62,.24),(2.9,.14),.10*q_,.06*q_,.055*q_,.09*q_,al*.85,sd+1,8);C.knogle((1.62,.06),(2.9,.0),.17*q_,.09*q_,.08*q_,.13*q_,al,sd+2,12);haand(C,(2.9,.03),0,(.98,.62),1,sd,1.42,al,10,peg=1.)
ARME=[(24.0,-62,360,20),(24.0,150,268,1.7),(25.13,38,350,-26),(25.31,-128,330,34),(25.36,96,366,-14),(25.41,-20,290,48),(25.46,200,340,-40),(25.65,128,300,30),(25.70,-95,372,-20),(25.81,64,280,60),(25.86,-168,350,-50)]
@sc(24.47,25.97)
def klok(C,t):
    lag('ur',_ur,1080,2000);C.l=Lys(360,150,430);u=lin(t,24.47,25.97);ry=ryst(t,((24.77,12),(25.31,16),(25.81,12)))
    with C.kam(1.0+.07*u,540,UY+60,ry*.12*math.sin(t*80),540+ry*math.sin(t*95),UY+60):
        laeg(C,'ur',0,0);a=24*math.sin((t-D0)*math.pi/SL);r_=math.radians(90-a);px,py=540+math.cos(r_)*560,1130+math.sin(r_)*560;C.kaede([(540,1240),(px,py-60)],[9,9],.8,1,8);C.kranie(px,py,92,-a*.8,lid=.8,blik=(math.sin((t-D0)*math.pi/SL)*.9,0),ao=20)
        for i,(q,v,L,w) in enumerate(ARME): armviser(C,v+w*(t-24.4)*(3.5 if i>1 else 1)+(0 if i else 0),L,kl(fj(t-q,8,13),0,1.25) if q>24.4 else 1.,i)
        C.kugle(UX,UY,44,al=1.05,sd=3,ao=18);C.maane(UX,UY,33,glo=0)
        for q in (24.77,25.31,25.81):
            w=(t-q)/.5
            if 0<w<1:
                for sg in (-1,1): [C.linje([(UX+sg*math.cos(e)*(UR+70+120*w+36*k),UY-60+math.sin(e)*(UR+70+120*w+36*k)) for e in np.linspace(-.5,.5,12)],8*(1-w)+2,.95,1-w) for k in range(3)]
# ---------------------------------------------------------------- laaget paa hovedet
@sc(25.97,27.20)
def taenkt(C,t):
    C.l=Lys(330,160,560);op=kl(fj(t-26.77,6,12),0,1.15);u=lin(t,25.97,27.2);s=270;x,y=540,850;hz=3*math.sin(t*4)
    with C.kam(1.02+.05*u,540,860,0,540,860+30*gl(t,26.7,26.95)):
        C.skrav([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.11,-50,.6,1.,grad=(540,600,1.3,540,1800,.3));C.dis(540,760,800,.09)
        with C.k(s,x,y,hz): haarlok(C,.2*math.sin(t*3),t,True,1.,1.)
        I0=C.I.copy();C.kranie(x,y,s,hz,ya=0,pi=0,lid=.75,blik=(.5*math.sin(t*2.2),-.75*op-.1),ao=26);K=C.I.copy()
        cut=y-.42*s;q=np.linspace(0,2*math.pi,60);rx,ry_=.955*s,.20*s
        if op>.02:
            # skaeret: alt over snittet flyttes med laaget
            X,Y=C.m((x,cut));m=np.zeros((H,W),F32);yy,xx=np.mgrid[0:H,0:W].astype(F32);e=1-((xx-X)/(rx*C.z))**2;kant=Y+np.sqrt(np.clip(e,0,1))*ry_*C.z;m=np.clip(kant-yy+.5,0,1);C.I[:]=I0*m+K*(1-m);d=np.abs(K-I0);lm=((d>.004)&(m>0)).astype(np.uint8);lm=cv2.morphologyEx(lm,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)).astype(F32)*m*np.clip((((xx-X)/(1.02*s*C.z))**2+((yy-C.m((x,y))[1])/(1.20*s*C.z))**2<1.03).astype(F32),0,1)
            C.flad([(x+math.cos(a)*rx,cut+math.sin(a)*ry_) for a in q],.03);C.linje([(x+math.cos(a)*rx,cut+math.sin(a)*ry_) for a in np.linspace(0,2*math.pi,60)],9,.92,1.);C.dis(x,cut-60,s*1.2,.5*min(op,1))
            # fjederen med spoergsmaalstegnet
            h=(330+70*math.sin((t-26.8)*22)*math.exp(-4*(t-26.8)))*min(op,1.1);FJ=[(x+math.cos(a)*48*(1-.25*a/44),cut+20-h*a/44+math.sin(a)*13) for a in np.linspace(0,44,150)];
            f0=[(x+math.cos(a)*rx,cut+math.sin(a)*ry_) for a in np.linspace(0,math.pi,40)];C.linje(f0,11,.95,1.)
            # laaget: haengslet i venstre side
            A=cv2.getRotationMatrix2D((X-rx*C.z,Y),62*op,1.);f=cv2.warpAffine(K*lm,A,(W,H),flags=cv2.INTER_LINEAR);b=cv2.warpAffine(lm,A,(W,H),flags=cv2.INTER_LINEAR);C.I[:]=C.I*(1-b)+f
        with C.k(s,x,y,hz):
            if op<=.02: haarlok(C,.2*math.sin(t*3),t,False,1.,1.)
        # hans haand loefter laaget
        w=ud(lin(t,26.30,26.70),2);lx,ly=(x-rx+math.cos(math.radians(62*op))*rx*1.0,cut-math.sin(math.radians(62*op))*rx*1.0-s*.72*math.cos(math.radians(62*op)));hx,hy=mix(1300,lx+36,w),mix(200,ly-10,w);an=math.degrees(math.atan2(ly-420,lx-1250))
        with C.k(230,hx,hy): C.knogle((3.2,-1.2+.10),(.05,.05),.21,.13,.13,.2,1.,1,16);C.knogle((3.2,-1.5+.10),(.05,-.10),.16,.09,.09,.14,.92,2,12);haand(C,(0,0),158,'hold',1,3,1.35,1.05,12)
        if op>.02: C.kaede(FJ,[8]*150,1.2,3,6);C.linje([(x+math.cos(a)*rx,cut+math.sin(a)*ry_) for a in np.linspace(0,math.pi,40)],11,.95,1.);midt(C,'?',int(340*min(op,1.08)),x+10*math.sin(t*16),cut-h-96,1.,0,.9)
# ---------------------------------------------------------------- xylofonen
def node(C,x,y,s,v=0.,al=1.,to=False):
    with C.k(s,x,y,v):
        for q in ((0,) if not to else (-.55,.55)): C.kugle(q-.20,.62,.27,.20,-22,al=al,ao=5);C.kaede([(q+.03,.58),(q+.03,-.62)],[.05,.05],al,1,3)
        if to: C.form([(-.56,-.70),(.62,-.86),(.62,-.62),(-.56,-.46)],R=.06,al=al,ao=3)
        else: C.kaede(kurve([(.03,-.62),(.28,-.34),(.42,-.10),(.30,.18)],5),np.linspace(.09,.03,16),al,2,3)
SLAG=[(27.27,1,1),(27.47,3,-1),(27.81,0,1),(28.06,2,-1),(28.19,4,1),(28.33,1,-1)]
@sc(27.20,28.47)
def sang(C,t):
    C.l=Lys(540,900,420);u=lin(t,27.2,28.47);s=286;x,y=540,880;lys_=fj(t-27.27,7,12)*(t>27.27);bo=10*slag(t)
    with C.kam(1.05-.03*u,540,860,1.5*math.sin(t*3),540,860):
        C.skrav([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.10,60,.6,1.);C.dis(540,740,900,.13*lys_+.05);C.l=Lys(540,560,560,.70+.22*lys_)
        f=Fig(x,y+s*2.4+bo,s,ha=(-300,1500),hb=(1400,1500),hov=(0,0,0));T0=f.w(f.top)
        with f.ud(C):
            B=lambda a,b:f.top+(a,b)
            for i in range(6):
                yy=.30+i*.355;w=(.74,.98,1.13,1.19,1.15,1.0)[i]
                for sg in (-1,1): C.kaede([B(sg*.05,yy-.10),B(sg*w*.55,yy-.02),B(sg*w*.93,yy+.20)],[.05,.055,.05],.34,i,0)
            for i in range(7): C.kugle(*B(0,.10+i*.34),.125,.10,al=.5,sd=i,ao=4)
        hjerte(C,540,T0[1]+s*1.22,s*.50*(1+.07*slag(t,6)),al=.7+.75*lys_)
        C.dis(540,T0[1]+s*1.2,s*1.0,.26*lys_)
        with f.ud(C):
            for i in range(6):
                yy=.30+i*.355;w=(.74,.98,1.13,1.19,1.15,1.0)[i];hg=(.42,.50,.56,.58,.60,.66)[i];n_=(.12,.12,.13,.15,.24,.48)[i]
                for sg in (-1,1):
                    e=max([math.exp(-5.5*(t-q)) for q,k,g in SLAG if k==i and g==sg and t>=q]+[0]);sv=.05*e*math.sin((t*62)%6.283);C.kaede(kurve([B(sg*w*.90,yy-.02),B(sg*w,yy+.16+sv),B(sg*w*.90,yy+.34+sv),B(sg*w*.55,yy+hg*.95+sv),B(sg*n_,yy+hg*.90)],6),np.linspace(.078,.108,25)*(1-.35*np.linspace(0,1,25)**3)*(1+.25*e),1.+1.1*e,i,10,B=np.minimum(np.linspace(.35,2.2,25),1.08))
            C.kaede(kurve([B(0,.28),B(0,1.0),B(0,2.0)],5),np.linspace(.125,.075,11),1.,4,8)
            for sg,q in ((-1,f.sa),(1,f.sb)): C.kaede(kurve([B(sg*.12,.22),B(sg*.50,.02),(B(sg*.9,.02)+q)/2,q+(0,-.06)],5),np.linspace(.09,.12,16),1.,5+sg,8)
            for j in range(4): C.kugle(*(f.top+(0,-.06-.22*j)),.17,.11,al=.95-.1*j,sd=j,ao=5)
        # koellerne: knogler med maaner i enden
        for sg in (-1,1):
            L=[(q,k) for q,k,g in SLAG if g==sg];nx=next(((q,k) for q,k in L if q>=t-.02),None);fo=[(q,k) for q,k in L if q<t-.02];k=(nx or fo[-1])[1];q=(nx or fo[-1])[0];yy=.30+k*.355;w=(.74,.98,1.13,1.19,1.15,1.0)[k];p=f.w(f.top+(sg*w*.80,yy+.36));d=abs(t-q);loft=min(d*7,1.)**.8 if nx else .9
            hx,hy=p[0]+sg*150*loft*.6,p[1]-170*loft;gx,gy=p[0]+sg*300,p[1]+300-60*loft;C.knogle((gx,gy),(hx,hy),16,14,12,16,1.1,7,16);C.maane(hx,hy,50,ro=200*loft,glo=.10)
            with C.k(235,gx+sg*16,gy+14): C.knogle((sg*.9,2.8),(0,.12),.2,.12,.12,.2,1.05,1,16);C.knogle((sg*1.25,2.8),(sg*.12,.10),.15,.085,.085,.14,.95,2,12);haand(C,(0,.05),-90-sg*38,'knyt',sg,3,1.35,1.08,12)
        for q,k,g in SLAG:
            w=(t-q)/.9
            if 0<w<1: node(C,540+g*(330+150*w)+30*math.sin(w*8+k),T0[1]+s*(.3+k*.355)-420*w,62*(.6+.5*w),14*math.sin(w*9),1.25*(1-w**3),k%2==0)
# ---------------------------------------------------------------- balancen: en fod paa maanen, hovedet paa fingeren
@sc(28.47,29.97)
def balance(C,t):
    u=lin(t,28.47,29.97);vg=(.45+.55*bt(t,29.1,29.9))*math.sin((t-28.4)*2*math.pi/1.02);C.l=Lys(540,-100,560);s=60;bx=540+92*vg;by=1185;R=136
    with C.kam(1.03+.05*u,540,820,-2*vg,540,820):
        C.skrav([(-200,-200),(1300,-200),(1300,1300),(-200,1300)],.10,90,.6,1.)
        for i in range(-1,9): C.form([(i*150-20,-60),(i*150+130,-60),(540+(i*150+130-540)*2.3,1260),(540+(i*150-20-540)*2.3,1260)],R=60,al=.24 if i%2 else .12,sd=i,v=90,ao=0,loft=.7)
        C.kegle(540,-140,90,60,420,1500,.40,.2);C.dis(540,-40,300,.3)
        q=np.linspace(0,2*math.pi,60);C.form([(540+math.cos(a)*620,1345+math.sin(a)*112) for a in q],R=26,al=.55,sd=3,v=0,ao=30);C.skrav([(540+math.cos(a)*560,1334+math.sin(a)*90) for a in q],.50,0,.8,1.,grad=(540,1240,1.2,540,1430,.6));C.moerk(bx,by+R+34,190,34,.85)
        C.maane(bx,by,R,ro=(bx-540)/R*57,glo=.12)
        fx,fy=bx-6*vg,by-R+2;px,py=bx-30*vg,fy-s*4.62;le=-9*vg
        hb=(px+s*(1.55-.3*vg),py-s*6.45);sk=(hb[0]+.10*s-8*vg,hb[1]-s*2.30)
        f=Fig(px,py,s,ryg=le,bue=-le*.8,skr=8*vg,hoft=8*vg,ha=(px-s*(3.6),py-s*(3.0+1.1*vg)),hb=hb,ba=1,bb=1,fa=(px-s*(2.5+.5*vg),py+s*(2.0-.6*vg)),fb=(fx,fy-s*.36),ka=-1,kb=-1 if vg>0 else 1,ga='spred',gb=(1.0,.5),vb=-86,peg=(None,1.),fod=(-1,1),fv=(30,8*vg),los=(px,py))
        f.arm(C,'a');f.ben(C,'a');f.ben(C,'b');f.krop(C)
        with f.ud(C):
            for j in range(3): C.kugle(*(f.top+(0,-.02-.20*j)),.155,.105,al=.95,sd=j,ao=5)
        f.arm(C,'b');C.kranie(sk[0],sk[1],s*1.12,9*vg,ya=((t-28.4)*300)%360 if t<29.18 else 0+18*vg,pi=0,lid=.9,blik=(-.7*vg,.8),ao=16,vred=.0)
        for k in range(3):
            a=t*5+k*2.1;X=sk[0]+math.cos(a)*s*2.0;Y=sk[1]-s*.4+math.sin(a)*s*.55
            if math.sin(a)>-.9: midt(C,'?!…'[k] if k<2 else '?',56,X,Y,.9 if math.sin(a)>0 else .45,0,.3)
# ---------------------------------------------------------------- laagen i brystet, og saa vaelter han
def dele(f):
    """figuren skilt ad: (navn, midte, vinkel, laengde) i verden"""
    O=[]
    def sg_(n,a,b): a,b=f.w(a),f.w(b);d=b-a;O.append((n,(a+b)/2,math.degrees(math.atan2(d[1],d[0])),math.hypot(*d)/f.s))
    for q,(l,k,h) in (('a',(f.la,f.ka,f.fa)),('b',(f.lb,f.kb,f.fb))): sg_('fod',h,h+np.array([.9*(1 if q=='b' else -1),.3]));sg_('skinne',k,h);sg_('laar',l,k)
    O.append(('baekken',f.o,f.hoft,1.))
    for i in range(5): O.append(('hvirvel',f.w(mix(f.lend+(0,.4),f.midt,i/4)),0,.3))
    for i in range(6):
        for sg in (-1,1): O.append(('ribben%d'%sg,f.w(f.top+(sg*.55*(.74,.98,1.13,1.19,1.15,1.0)[i],.55+i*.355)),0,(.74,.98,1.13,1.19,1.15,1.0)[i]))
    for q,(k,e,h) in (('a',(f.sa,f.ea,f.ha)),('b',(f.sb,f.eb,f.hb))): sg_('over',k,e);sg_('under',e,h);sg_('haand',h,h+np.array([0,.9]))
    O.append(('kranie',f.w(f.ho),0,1.));return O
def del_(C,n,p,v,L,s,sd,al=1.,lid=.8,blik=(0,0)):
    with C.k(s,p[0],p[1],v):
        h=L/2
        if n in('laar','over'): w=1. if n=='laar' else .84;C.knogle((-h,0),(h,0),.25*w,.15*w,.13*w,.22*w,al,sd,12)
        elif n in('skinne','under'): w=1. if n=='skinne' else .86;C.knogle((-h,.10),(h,.08),.10*w,.06*w,.055*w,.09*w,al*.85,sd+1,6);C.knogle((-h,-.02),(h,0),.18*w,.105*w,.082*w,.135*w,al,sd,9)
        elif n=='fod': C.kugle(-h-.05,.05,.17,.14,al=al,sd=sd,ao=5);[C.kaede([(-h,0),(0,-.05+.06*j),(h,.0+.05*j)],[.10,.08,.05],al,j,5) for j in range(3)]
        elif n=='haand': haand(C,(-h,0),0,'slap',1,sd,1.,al)
        elif n=='hvirvel': C.kaede([(-.2,0),(.2,0)],[.045,.045],al*.7,sd,3);C.kugle(0,0,.135,.095,al=al,sd=sd,ao=5)
        elif n.startswith('ribben'): g=int(n[6:]);C.kaede(kurve([(g*L*.40,-.27),(g*L*.48,-.09),(g*L*.38,.09),(g*L*.02,.24),(-g*L*.45,.22)],6),np.linspace(.075,.10,25)*(1-.35*np.linspace(0,1,25)**3),al,sd,8)
        elif n=='baekken':
            kn=[(-.10,-.02),(-.34,-.30),(-.74,-.52),(-1.02,-.34),(-.94,.02),(-.66,.30),(-.42,.62),(-.16,.52),(0,.40)];kn=kn+[(-x,y) for x,y in kn[-2::-1]];C.form(kurve(kn,6,True),R=.20,al=al*.95,sd=2,v=60,ao=12,hul=[[(g*.33+.13*math.cos(a),.28+.12*math.sin(a)) for a in np.linspace(0,6.28,16)] for g in (-1,1)])
        elif n=='kranie': C.kranie(0,0,1.,0,lid=lid,blik=blik,ao=16,al=al)
_rb=np.random.default_rng(9);BUNKE=[(_rb.uniform(-1,1),_rb.uniform(0,1),_rb.uniform(-170,170),_rb.uniform(0,.10),_rb.uniform(30,110)) for _ in range(40)]
def bunke(n,i,m,gulv):
    """sted og vinkel i dyngen"""
    x,y,v,d,b=BUNKE[i]
    if n=='kranie': return (560,gulv-226),16.
    if n=='baekken': return (440,gulv-120),-24.
    return (540+x*330*(1-.45*y),gulv-26-y*150*(1-abs(x)**1.6)),v
def stativ(t): b=.05*math.sin(t*5);return Fig(540,796,104,ryg=0,hov=(3*math.sin(t*3),0,0),ha=(540-104*(2.4),796-104*(1.9)),hb=(540+104*2.4,796-104*1.9),ba=1,bb=-1,fa=(540-88,796+104*4.55),fb=(540+88,796+104*4.55),ka=1,kb=-1,fod=(-1,1),lid=.8,ga='slap',gb='slap')
GULV=1330
def rum(C,v=.10):
    C.skrav([(-200,-200),(1300,-200),(1300,1290),(-200,1290)],v,35,.6,1.,grad=(540,500,1.2,540,1290,.5));C.flad([(-200,1290),(1300,1290),(1300,2100),(-200,2100)],.02);C.skrav([(-200,1290),(1300,1290),(1300,2100),(-200,2100)],.24,0,.65,1.,grad=(540,1290,1.2,540,1900,.25));C.linje([(-200,1291),(1300,1291)],4,.5)
@sc(29.97,31.22)
def vaelt(C,t):
    C.l=Lys(330,120,520);u=lin(t,29.97,31.22);ab=kl(fj(t-30.40,6,11),0,1.15)*(t>30.40);ry=ryst(t,((31.02,16),(31.12,10)))
    with C.kam(1.02+.05*bt(t,30.3,30.6)-.03*bt(t,30.84,31.0),540,900,0,540+ry*math.sin(t*90),900+ry*math.cos(t*77)):
        rum(C);C.dis(540,620,760,.10);f=stativ(t);s=f.s
        if t<30.84:
            C.moerk(540,GULV-28,300,44,.8);f.ga=f.gb='hold' if ab>0 else 'slap';f.lid=.55+.4*ab
            f.ben(C,'a');f.ben(C,'b');f.hals(C);R0=C.I.copy()
            f.krop(C,ribben=ab<=.01)
            if ab>.01:
                T0=f.w(f.top);C.moerk(T0[0],T0[1]+s*1.2,s*1.5,s*1.6,.75);C.dis(T0[0],T0[1]+s*1.2,s*2.2,.55*min(ab,1));hjerte(C,T0[0],T0[1]+s*1.18,s*.62*(1+.10*slag(t,6)),al=1.5)
                with f.ud(C):
                    B=lambda a,b:f.top+(a,b)
                    for i in range(6):
                        y=.30+i*.355;w=(.74,.98,1.13,1.19,1.15,1.0)[i];hg=(.42,.50,.56,.58,.60,.66)[i]
                        for sg in (-1,1):
                            L=[(w*.90,y-.02),(w,y+.16),(w*.90,y+.34),(w*.55,y+hg*.95),((.12,.12,.13,.15,.24,.48)[i],y+hg*.90)];hx=w*.98;P=[B(sg*(hx+(px-hx)*(1-1.75*ab*(.95 if px<hx else 0))),py-.12*ab*(hx-px)) for px,py in L];C.kaede(kurve(P,6),np.linspace(.075,.10,25)*(1-.30*np.linspace(0,1,25)**3),1.05,i,10)
                    for sg in (-1,1): C.kaede(kurve([B(sg*(.06+1.75*ab*.95),.28),B(sg*(.06+1.90*ab*.95),1.1),B(sg*(.06+1.70*ab*.95),2.0)],5),np.linspace(.10,.06,11),1.,4,6)
            f.hoved(C);f.ha=(f.top+np.array([mix(-2.3,-2.2-.4*ab,1),1.2]));f.arm(C,'a');f.arm(C,'b')
        else: fald(C,f,t-30.84)
def fald(C,f,q,samling=None):
    D=dele(f);n=len(D);C.moerk(540,GULV-24,430,60,.8*kl(q*4))
    for i,(nv,p,v,L) in enumerate(D):
        d=BUNKE[i][3]+(0.10 if nv in('kranie',) else 0)+max(0,(1000-p[1]))*.00006;T_=.20+.20*kl((GULV-p[1])/1000);w=(q-d)/T_;b,vb=bunke(nv,i,n,GULV)
        if w<=0: X,Y,V=p[0]+3*math.sin(q*90+i),p[1],v
        elif w<1: X=mix(p[0],b[0],w);Y=mix(p[1],b[1],w*w);V=v+(vb-v)*w
        else: h=BUNKE[i][4]*math.exp(-7*(w-1)*T_)*abs(math.sin((w-1)*T_*12));X,Y,V=b[0],b[1]-h,vb+6*math.exp(-6*(w-1)*T_)*math.sin((w-1)*T_*24)
        D[i]=(nv,(X,Y),V,L)
    for i,(nv,p,V,L) in enumerate(D): del_(C,nv,p,V,L,f.s,i,1.,.85,(-.3,-.2))
# ---------------------------------------------------------------- forkert samlet
@sc(31.22,32.52)
def samm(C,t):
    C.l=Lys(330,120,520);u=lin(t,31.22,32.52);h=ud(lin(t,31.22,31.52),2.2);b=(t-D0)/SL;sw=math.sin(math.pi*b)*4;s=98
    with C.kam(1.02+.05*u,540,860,0,540,860):
        rum(C);C.dis(540,620,760,.10);C.moerk(540,GULV-28,300,44,.8);x,y=540+6*sw,824+(1-h)*300
        f=Fig(x,y,s,ryg=sw,skr=-sw,los=(x,y));t0=f.top;W_=lambda a:f.w(a)
        # ben = arme, haender = foedder
        for sg,l in ((-1,f.la),(1,f.lb)):
            k,e=led(l,l+np.array([sg*.35,3.35]),1.95,1.75,-sg)
            with f.ud(C): C.knogle(l,k,.225,.135,.115,.185,1.,3,12);C.knogle(k+(.07,0),e+(.05,0),.105,.062,.055,.085,.86,4,6);C.knogle(k-(.03,0),e-(.04,0),.165,.088,.074,.12,1.,5,8);haand(C,e+(0,.02),90-sg*62,'slap',-sg,6,1.15)
        # kroppen paa hovedet: brystkassen vendt om
        with f.ud(C):
            for j in range(6): p=mix(np.array([0,-.2]),t0+(0,2.4),j/5);C.kaede([p+(-.2,0),p+(.2,0)],[.045]*2,.7,j,3);C.kugle(p[0],p[1],.135,.095,al=.95,sd=j,ao=5)
            q=Fig(0,0,1.);d=[z for z in dele(q) if z[0].startswith('ribben')]
            for i in range(7): C.kugle(t0[0],t0[1]+.10+i*.34,.125,.10,al=.5,sd=i,ao=4)
        for i in range(6):
            for sg in (-1,1): L=(1.0,1.15,1.19,1.13,.98,.74)[i];del_(C,'ribben%d'%sg,W_(t0+(sg*.55*L,.45+i*.355)),180,L,s,i)
        # hovedet sidder, hvor baekkenet skulle vaere
        C.kranie(W_((0,.10))[0],W_((0,.05))[1],s*.92,180+4*math.sin(t*9),lid=.85,blik=(-.3,.3),ao=16)
        # baekkenet er blevet hovedet, med oejne i hullerne
        p=W_(t0+(0,-.95))
        with C.k(1.45*s,p[0],p[1],5*math.sin(t*4)):
            kn=[(-.10,-.02),(-.34,-.30),(-.74,-.52),(-1.02,-.34),(-.94,.02),(-.66,.30),(-.42,.62),(-.16,.52),(0,.40)];kn=kn+[(-a,c) for a,c in kn[-2::-1]];C.form(kurve(kn,6,True),R=.20,al=1.,sd=2,v=60,ao=14)
            for sg in (-1,1): oejeaeble(C,sg*.33,.10,.19,(.6*math.sin(t*5),.3),1.,1.)
        for j in range(3): C.kugle(*W_(t0+(0,.05-.18*j)),.155*s,.105*s,al=.95,sd=j,ao=5)
        # arme = ben, foedder = haender
        ar=ud(lin(t,31.55,31.85),2)
        for sg,k0 in ((-1,f.sa),(1,f.sb)):
            k,e=led(k0,k0+np.array([sg*mix(1.6,3.0,ar),mix(3.2,-1.3+.25*math.sin(t*9),ar)]),2.36,2.26,sg)
            with f.ud(C):
                C.knogle(k0,k,.27,.155,.13,.225,1.,1,12);uv=(e-k)/2.26;C.knogle(k,e,.19,.108,.082,.135,1.,2,8);a=math.atan2(uv[1],uv[0]);T_=lambda px,py:e+rot((px,py*sg),a)
                for j,(aa,bb) in enumerate(((.92,.30),(.98,.36),(.94,.42))): C.kaede([T_(-.05,-.05),T_(.10,.40+.05*j),T_(.05,.70+.03*j),T_(-.02+.05*j,aa)],[.10,.085,.075,.05],1.,j,5)
                C.kugle(*T_(.02,-.16),.17,.14,al=1.,ao=5)
# ---------------------------------------------------------------- skriget
@sc(32.52,34.03)
def bange(C,t):
    b=kl(fj(t-33.39,7,12),0,1.12)*(t>33.39);u=lin(t,32.52,34.03);C.l=Lys(300,300,560);ry=5*b*math.exp(-1.4*max(0,t-33.4));s=205
    with C.kam(1.0+.03*u+.09*min(b,1),540,860,0,540+ry*math.sin(t*88),860+ry*math.cos(t*71)):
        # himlen fra Munch: boelgende streger
        am=18+52*b;C.flad([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.03)
        for k in range(26):
            y0=-60+k*40;P=[(x_,y0+am*math.sin(x_*.0062+k*.34+t*(1.2+2.6*b))+am*.45*math.sin(x_*.0135-k*.5-t*1.7)) for x_ in range(-80,1200,52)];C.kaede(P,[13+7*math.sin(k*1.7)]*len(P),.30+.22*math.sin(k*.9)**2,k,8)
        C.maane(870,250,86,glo=.25)
        # fjorden og broen
        for k in range(9): y0=930+k*30;P=[(x_,y0+am*.4*math.sin(x_*.008+k*.5-t*2)) for x_ in range(-80,1200,64)];C.kaede(P,[12]*len(P),.24,k+5,6)
        Q=[(-200,1060),(260,1010),(760,2100),(-200,2100)];C.flad([(-260,1130),(1340,1290),(1340,2150),(-260,2150)],.05);C.skrav([(-260,1130),(1340,1290),(1340,2150),(-260,2150)],.34,9,.7,1.,grad=(540,1200,1.2,540,2000,.4))
        for y1,y2,w in ((1010,1190,20),(1090,1300,15),(1180,1420,15)): C.kaede([(-80,y1),(1160,y2)],[w,w*1.25],.72,int(y1),12)
        for xx in (60,330,610,900,1130): C.kaede([(xx,1005+xx*.145),(xx,1200+xx*.20)],[11,14],.66,xx,8)
        # hun
        x,y=540,760+16*b;f=Fig(x,y+s*5.3,s,hov=(2.5*math.sin(t*3)*(1-min(b,1)),0,0),lid=.45+.55*min(b,1),blik=(-.5*(1-min(b,1))*math.sin(t*3),.0),gab=1.5*min(b,1.1),haar=(.2*math.sin(t*3),t,1.,min(b,1.)),ha=(x-s*mix(2.6,1.02,min(b,1)),y+s*mix(4.4,1.02,min(b,1))),hb=(x+s*mix(2.6,1.02,min(b,1)),y+s*mix(4.4,1.02,min(b,1))),ba=1 if b<.05 else -1,bb=-1 if b<.05 else 1,ga='slap' if b<.3 else (.12,.42),gb='slap' if b<.3 else (.12,.42),va=-100 if b>.3 else None,vb=-80 if b>.3 else None)
        f.hals(C);f.krop(C);f.hoved(C);f.arm(C,'a');f.arm(C,'b')
# ---------------------------------------------------------------- hjertet fra coveret
_sk=np.random.default_rng(3);SKAAR=[(_sk.uniform(-.25,.25),_sk.uniform(-.4,.8),_sk.uniform(-420,420),_sk.uniform(-900,-260),_sk.uniform(6,20),_sk.uniform(-500,500)) for _ in range(26)]
@sc(34.03,35.28)
def aendret(C,t):
    k=kl(fj(t-34.89,5,9),0,1.2)*(t>34.89);re=lin(t,34.36,34.86);u=lin(t,34.03,35.28);C.l=Lys(330,150,480);ry=ryst(t,((34.43,6),(34.89,26)));s=232;x,y=540,850;pu=1+.05*slag(t,6)*(k<=0)
    with C.kam(1.0+.09*u-.05*min(k,1),540,840,0,540+ry*math.sin(t*92),840+ry*math.cos(t*81)):
        C.skrav([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.10,50,.6,1.,grad=(540,600,1.3,540,1700,.3));C.dis(540,850,820,.12+.10*min(k,1))
        # lange arme oppefra, som paa coveret; haar haenger ned over dem
        gx=.34*k*s
        for sg in (-1,1):
            px,py=x+sg*(s*.86+gx),y-s*.30+.10*k*s;ex,ey=x+sg*250,240;C.knogle((x+sg*120,-260),(ex,ey),52,34,31,46,.95,1,24);C.knogle((ex+sg*26,ey+8),(px+sg*22,py-26),26,16,15,22,.85,2,12);C.knogle((ex,ey),(px,py-20),44,25,22,34,1.,3,18)
        L=[(-150,1.0,0),(-96,1.25,1),(-44,1.1,0),(12,1.35,-1),(64,1.12,0),(118,1.3,1),(164,.95,0)]
        for i,(dx,l,kr) in enumerate(L): P=kurve([(x+dx*.6,-60),(x+dx+18*math.sin(t*1.6+i),60*l),(x+dx*1.1+26*math.sin(t*1.6+i+1),170*l),(x+dx*1.0+30*math.sin(t*1.6+i+2),290*l)],6);C.kaede(P,np.linspace(24,7,len(P)),.95,i,10,B=.5+.6*np.abs(np.sin(np.linspace(0,3.6,len(P))+i)))
        hjerte(C,x,y,s*pu,k,0,1.12,1,re)
        # fingrene griber om hver sin halvdel
        for sg in (-1,1):
            px,py=x+sg*(s*.88+gx),y-s*.22+.10*k*s
            for j in range(4): a=math.radians((118,92,66,40)[j]);d=np.array([-sg*math.cos(a-1.25)*1.,math.sin(a)*1.]);q=np.array([px,py])+np.array([sg*8,j*30-8]);C.kaede(kurve([q,q+(-sg*50,6+j*7),q+(-sg*108,24+j*12),q+(-sg*142,56+j*14)],4),np.linspace(20,11,13),1.1,j,10);C.kugle(q[0]-sg*50,q[1]+6+j*7,20,al=1.1,sd=j,ao=4)
            C.kugle(px+sg*4,py-22,36,al=1.05,sd=5,ao=8)
        if k>0:
            q=t-34.89
            for i,(a,b_,vx,vy,r_,w) in enumerate(SKAAR):
                X,Y=x+a*s+vx*q,y+b_*s+vy*q+1500*q*q
                if Y<1900:
                    with C.k(r_*1.3,X,Y,w*q): C.form([(-1,-.6),(.4,-1),(1,.2),(-.2,1)],R=.5,al=1.1,sd=i,ao=5)
            if q<.4: [C.linje([(x+math.cos(a)*(120+600*q),y+math.sin(a)*(150+700*q)),(x+math.cos(a)*(200+1300*q),y+math.sin(a)*(230+1500*q))],9*(1-q/.4)+1,1.,1-q/.4) for a in np.linspace(.2,6.4,18)]

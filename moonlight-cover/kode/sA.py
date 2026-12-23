"""scener 0-9,4 s: dansen paa kirkegaarden, telefonen med maanen som drejeskive, kraniehuset, lillefingrene, catwalken"""
from ting import *
import tekst as T
SC=[]
def sc(a,b,**k):
    def d(f): SC.append(dict(n=f.__name__,a=a,b=b,f=f,**k));return f
    return d
MX,MY,MR=540,640,560
def par(C,x,y,s,t,dyk=0.,lod=0.,al=1.):
    """de to danser: x,y = midt mellem foedderne. dyk = 0..1 hun laegger sig bagover i hans arm"""
    b=(t-D0)/SL;sw=math.sin(math.pi*b);bo=abs(math.sin(math.pi*b));d=gl(dyk);k=1-d
    lf=max(0,sw)*.42*k;lg=max(0,-sw)*.42*k;hop=-.12*(1-bo)*k
    hx=x+s*(-1.80+.16*sw*k-.0*d);hy=y-s*(4.72-hop-.10*bo*k-.34*d);px=x+s*(1.72+.16*sw*k-.15*d);py=y-s*(4.62-hop-.10*bo*k-.75*d)
    g=(x+s*(.05+.35*sw*k+1.1*d),y-s*(7.55+.22*sw*k-1.2*d));f1=(x-s*(2.05-.18*sw*k+.55*d),y-s*(lf));f2=(x-s*(.95-.18*sw*k-.75*d),y-s*(lg))
    h1=(x+s*(.95+.18*sw*k+.45*d),y-s*(lg));h2=(x+s*mix(2.05+.18*sw,-.05,d),y-s*mix(lf,4.0,d))
    lean=mix(4*sw,56,d);ro=mix(4*sw+5,58,d)
    HN=Fig(px,py,s,ryg=lean*.72,bue=lean*.28,skr=-5*sw*k,hoft=4*sw*k+18*d,hov=(ro,mix(-34,-10,d),mix(4,-16,d)),nak=mix(-4,8,d),ha=g if d<.5 else (g[0],g[1]),hb=(hx+s*(.75),hy-s*3.05),ba=mix(1,1,d),bb=1,fa=h1,fb=h2,ka=1,kb=1 if d<.4 else -1,ga='hold',gb='slap',lid=.0+.62*gl(d,.5,1),blik=(-.8,0),haar=(1.1*math.cos(math.pi*b)*k+2.9*d,t),fod=(-1,-1),fv=(-14*lg/.42 if lg else 0,30*d),al=al)
    HA=Fig(hx,hy,s,ryg=mix(4*sw+2,24,d),bue=mix(1,12,d),skr=5*sw*k,hoft=-4*sw*k,hov=(mix(4*sw-4,24,d),36,mix(4,12,d)),nak=mix(3,4,d),ha=(px-s*mix(.25,.05,d),py-s*mix(1.35,1.75,d)),hb=g,ba=-1,bb=1,fa=f1,fb=f2,ka=-1,kb=-1,ga='slap',gb='hold',lid=.42*(1-d)+.5*d,blik=(.8,.1),al=al)
    HA.arm(C,'b');HN.arm(C,'a');HN.ben(C,'b');HA.ben(C,'b');HN.ben(C,'a');HN.hals(C);HN.krop(C);HN.hoved(C);HA.ben(C,'a');HA.hals(C);HA.krop(C);HA.hoved(C);HN.arm(C,'b');HA.arm(C,'a');return HA,HN
def kirkegaard(A):
    """bakken med gravsten, 2000 x 1200, bakketoppen i (1000,300)"""
    A.l=Lys(1000,-700,700)
    for x,b in ((250,.7),(1790,.8)): trae(A,x,430,560*b,sd=int(x),al=.55,dyb=5)
    bakke(A,[(-60,560),(300,430),(640,330),(1000,296),(1360,328),(1700,430),(2060,570)],v=.24,bund=1300,vin=58,graes=420,lys=.62,gh=30,toning=640)
    for x,y,b,h,v,sl,tx,sd in ((455,470,120,170,-7,0,'RIP',1),(1600,480,125,150,8,2,'RIP',2),(690,392,60,110,5,1,None,3),(1330,398,66,96,-9,0,None,4),(300,560,95,150,6,1,None,5),(1760,590,140,190,-5,0,'RIP',6)): gravsten(A,x,y,b,h,v,sl,tx,sd,.85)
    r=np.random.default_rng(4)
    for x,y in ((455,480),(1600,490),(690,400),(1330,404),(300,570),(1760,600)):
        for k in range(16): a=x+r.uniform(-90,90);h=r.uniform(14,34);A.linje([(a,y+r.uniform(4,22)),(a+r.uniform(-9,9),y+10-h)],2.6,r.uniform(.25,.6))
def scene_dans(C,t,dyk,kz=1.,ky=0.,kv=0.):
    C.l=Lys(540,250,430);lag('kirke',kirkegaard,2000,1200)
    with C.kam(kz,540,900,kv,540,900+ky):
        stjerner(C,t,.9,1250);C.dis(MX,MY,1150,.13);C.maane(MX,MY,MR+4*slag(t),glo=.20);laeg(C,'kirke',540,1236,1.,0,(1000,300))
        with C.k(1.,540,1246): C.moerk(0,6,330,46,.75)
        par(C,540-150*gl(dyk),1236,82,t,dyk)
@sc(0,2.55)
def moon(C,t): scene_dans(C,t,bt(t,1.44,1.80),1.+.045*lin(t,0,2.6)+.012*slag(t),0,.8*math.sin(t*1.2))
def bt(t,a,b): u=lin(t,a,b);return u*u*(3-2*u)
# ---------------------------------------------------------------- telefonen: maanen er drejeskiven, roeret er en knogle
def _telefon(A):
    A.l=Lys(500,-300,700);P=kurve([(80,2300),(90,1700),(120,1180),(230,640),(330,400),(540,340),(750,400),(850,640),(960,1180),(990,1700),(1000,2300)],8);A.form(P,R=120,al=.55,sd=2,v=82,ao=30,loft=.9)
    for sg in (-1,1): A.form(kurve([(540+sg*330,440),(540+sg*300,330),(540+sg*330,210),(540+sg*400,205),(540+sg*420,330),(540+sg*400,470)],6,True),R=34,al=.8,sd=4,v=90,ao=22)
    A.form(kurve([(250,430),(540,372),(830,430),(830,480),(540,430),(250,480)],6,True),R=22,al=.7,sd=5,v=0,ao=16)
def drej(t):
    """drejeskivens vinkel: fingeren drejer paa 'ringer', skiven loeber tilbage"""
    return 158*gl(t,3.30,3.86)-158*lin(t,3.96,4.72)+ (0 if t<4.72 else 5*math.exp(-9*(t-4.72))*math.sin(40*(t-4.72)))
@sc(2.55,4.85)
def ringer(C,t):
    C.l=Lys(300,60,560);lag('telefon',_telefon,1080,2100);z=1.03+.05*lin(t,2.55,4.85);ry=ryst(t,((3.41,5),(3.87,9)));dx=ry*math.sin(t*90)
    with C.kam(z,540,820,-1.5+2*lin(t,2.55,4.85),540+dx,820):
        C.skrav([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.13,28,.55,1.,grad=(540,300,1.,540,1700,.25));C.dis(540,840,760,.10);laeg(C,'telefon',0,60)
        # roeret: en knogle i gaflen, loeftes paa 'foerst'
        lo=ud(lin(t,3.80,4.12),2.6);rv=-24*lo;hop=14*abs(math.sin((t-3.41)*42))*math.exp(-3.5*max(0,t-3.41))*(3.41<=t<3.9)
        stor_knogle(C,540,300-hop-150*lo,760,52,rv+2.0*math.sin(t*60)*(3.41<=t<3.85),1.05,3,26)
        r=432;v=drej(t);C.kugle(540,850,r+34,al=.30,sd=3,ao=30);C.maane(540,850,r,ro=-18+v,glo=.12)
        # hullerne
        for i in range(10):
            a=math.radians(-62-i*28.5+v);x,y=540+math.cos(a)*r*.765,850+math.sin(a)*r*.765;C.kugle(x,y,63,al=.55,sd=i,ao=5);C.kugle(x,y,54,al=.02,ao=0);C.linje([(x+math.cos(q)*56,y+math.sin(q)*56) for q in np.linspace(2.6,5.4,16)],3.,.8,.8)
        C.kugle(540,850,132,al=.62,sd=4,ao=16);C.kugle(540,850,112,al=.10,ao=0)
        C.form([(540+r*.93,1100),(540+r*1.12,1062),(540+r*1.12,1112),(540+r*.95,1140)],R=12,al=1.1,ao=12)
        # hendes navn i midten: et lille hjerte
        hjerte(C,540,846,56+5*slag(t),0)
        a=math.radians(-62-5*28.5+(v if t<3.90 else 158));fx,fy=540+math.cos(a)*r*.765,850+math.sin(a)*r*.765;ud_=gl(t,3.88,4.15);ind_=1-gl(t,2.75,3.20);fx+=260*ud_+300*ind_;fy+=560*ud_+700*ind_
        # haanden med pegefingeren i hullet
        w=-118 +10*gl(t,3.3,3.86);p=np.array([fx,fy])-np.array([math.cos(math.radians(w)),math.sin(math.radians(w))])*385
        with C.k(272,p[0],p[1]): C.knogle((.55*0,0),(.62,1.9),.17,.10,.12,.2,1.05,1,20/1);C.knogle((.16,.0),(.86,1.85),.12,.065,.07,.12,.9,2,12);haand(C,(0,0),w,(.95,.62),1,2,1.35,1.08,14,peg=1.)
# ---------------------------------------------------------------- kraniehuset
def oejekant(sg,d=-.02,n=40):
    O=[]
    for a in np.linspace(0,2*math.pi,n,endpoint=False):
        lo,hi=0.,1.2
        for _ in range(18):
            m=(lo+hi)/2;x,y=sg*.405+math.cos(a)*m,.36+math.sin(a)*m
            if o2(x,y,sg)<d: lo=m
            else: hi=m
        O.append((sg*.405+math.cos(a)*lo,.36+math.sin(a)*lo))
    return O
def o2(x,y,sg): return _oej2.py_func(x,y,float(sg))
from blyant import _oej2
def vindue(C,sg,s,x,y,on,t):
    P=[(x+a*s,y+b*s) for a,b in oejekant(sg,-.035)]
    C.flad(P,.03+.93*on)
    if on>.05:
        C.skrav(P,.98*on,80,1.0,.35);cx=x+sg*.385*s;cy=y+.36*s;C.dis(cx,cy,s*1.5,.40*on)
        for q in ((cx,cy-.75*s,cx,cy+.62*s),(cx-.40*s,cy-.02*s,cx+.40*s,cy-.02*s)): 
            pass
@sc(4.85,6.12)
def hjem(C,t):
    C.l=Lys(180,60,480);s=300;x,y=540,720;z=1.0+.10*lin(t,4.85,6.1)
    on1=bt(t,4.90,4.98)*(1-.35*(5.02<t<5.06));on2=bt(t,5.12,5.18)*(1-.4*(5.22<t<5.25))
    with C.kam(z,540,900,0,540,900):
        stjerner(C,t,1.,1300,(120,0));C.maane(178,240,92,fase=.32,glo=.22)
        # skorsten med roeg
        C.form([(640,470),(640,300),(735,300),(735,520)],R=14,al=.75,sd=2,v=0);C.form([(624,318),(624,284),(751,284),(751,318)],R=10,al=.9,sd=3,v=0)
        for k in range(5): u=((t*.42+k/5)%1);C.dis(690+90*u*u+22*math.sin(t*2+k*2),270-300*u,50+110*u,.13*math.sin(math.pi*u))
        C.kranie(x,y,s,0,ya=0,pi=0,tom=True,ao=40);P=[]
        for sg,on in ((-1,on1),(1,on2)):
            P=[(x+a*s,y+b*s) for a,b in oejekant(sg,-.03)];C.flad(P,.02+.94*on);cx=x+sg*.395*s;cy=y+.34*s
            if on>0: C.dis(cx,cy,s*1.25,.34*on)
            if sg>0 and on>0:
                # hun staar i vinduet med telefonen (en knogle) ved oeret
                M=C.I.copy();g=Fig(cx+10,cy+196,41,hov=(-9+4*math.sin(t*6),-14,0),ha=(cx-46,cy-2),ga='hold',haar=(.4*math.sin(t*3),t),al=1.);l0=C.l;C.l=Lys(0,0,500,0.,0.);g.tegn(C);stor_knogle(C,cx-50,cy-6,70,7,74);C.l=l0
                ms=np.zeros_like(C.I);Q=C.mm(P);cv2.fillPoly(ms,[np.round(Q*16).astype(np.int32)],1.,cv2.LINE_AA,4);C.I[:]=M*(1-ms)+C.I*ms
            # sprosser
            for q in ([(cx,cy-160),(cx,cy+130)],[(cx-90,cy-34),(cx+90,cy-34)]): C.kaede(q,[7,7],.9 if not on else .10,1,0)
            C.linje(P+[P[0]],7,.86,.9)
        # doeren i masken
        C.form(kurve([(505,1160),(505,1060),(540,1026),(575,1060),(575,1160)],6),R=12,al=.9,ao=10);C.kugle(562,1108,5,al=1.3,ao=0)
        bakke(C,[(-80,1190),(200,1140),(420,1122),(660,1122),(880,1142),(1160,1200)],v=.22,vin=60,graes=150,lys=.62,gh=30,sd=5,t=t)
        # havelaage af knogler, sti og postkasse
        Q=[(505,1160),(575,1160),(700,1330),(860,1560),(1010,1960),(120,1960),(280,1560),(400,1330)];C.skrav(kurve(Q,5,True),.34,5,.75,.8,grad=(540,1150,1.,540,1700,.25))
        for i in list(range(-7,-1))+list(range(2,8)): xx=540+i*86+(20 if i>0 else -20);C.knogle((xx,1270+abs(i)*6),(xx,1160+abs(i)*4),13,8,8,15,.85,i,6)
        for sg in (-1,1): C.kaede([(540+sg*170,1212),(540+sg*660,1236)],[7,7],.7,2,5)
        C.knogle((878,1420),(878,1240),14,11,11,14,.9,1,8);C.form(kurve([(820,1240),(820,1190),(850,1160),(930,1160),(950,1190),(950,1240)],5),R=18,al=1.,ao=10)
        fl=-90*bt(t,5.2,5.4);C.k
        with C.k(1.,942,1200,fl): C.kaede([(0,0),(46,0)],[4,4],1.2,1,3);C.form([(28,-16),(56,-16),(56,2),(28,2)],R=4,al=1.3,ao=3)
# ---------------------------------------------------------------- lillefingrene
@sc(6.12,7.86)
def lover(C,t):
    C.l=Lys(540,60,430);m=ud(lin(t,6.30,7.36),2.2);kn=kl(fj(t-7.40,6,13),0,1.1);z=1.0+.05*lin(t,6.1,7.9)+.06*math.exp(-7*max(0,t-7.42))*(t>7.42);op=30*math.sin((t-7.42)*2*math.pi/SL)*math.exp(-1.0*(t-7.42)) if t>7.42 else 0.
    with C.kam(z,540,760,0,540,760):
        C.skrav([(-200,-200),(1300,-200),(1300,2100),(-200,2100)],.12,-35,.5,1.,grad=(540,500,1.2,540,1800,.3));C.maane(540,640,440+5*slag(t),glo=.2,al=.62);s=330;g=(1-m)*330
        def arm_(q):
            X=540-q*(g+1.42*s);Y=760+op
            C.knogle((X-q*2.2*s,Y+.34*s),(X-q*.04*s,Y+.10*s),.21*s,.13*s,.135*s,.22*s,1.,1+q,24);C.knogle((X-q*2.2*s,Y-.06*s),(X,Y-.10*s),.17*s,.09*s,.09*s,.15*s,.92,2+q,16)
            K=lambda x,y:(X+q*x*s,Y+y*s)
            for j,(x,y) in enumerate(((.74,-.44),(.84,-.21),(.86,.02))):
                C.kaede([K(0,-.06),K(x*.5,y*.72),K(x,y)],[.09*s,.10*s,.11*s],.95,j+q,14,B=[.7,1.,1.]);C.kaede([K(x,y),K(x+.36,y+.07)],[.115*s,.10*s],1.05,j+q+3,12);C.kaede([K(x+.36,y+.07),K(x+.30,y+.24)],[.10*s,.085*s],.9,j,8);C.kugle(*K(x,y),.135*s,al=1.05,sd=j,ao=8);C.kugle(*K(x+.36,y+.07),.115*s,al=1.05,sd=j+1,ao=6)
            C.kaede(kurve([K(.02,-.14),K(.34,-.50),K(.80,-.60),K(1.14,-.42)],6),np.linspace(.115,.085,19)*s,1.06,7,16);C.kugle(*K(.42,-.55),.125*s,al=1.08,sd=5,ao=6)
        def lille(q,dele):
            X=540-q*(g+1.42*s);Y=760+op;h=kn;u=-q
            P=[(X+q*.04*s,Y+.14*s),(X+q*.72*s,Y+(.34)*s),(X+q*mix(1.22,1.26,h)*s,Y+(.34+.10*q*h)*s),(X+q*mix(1.62,1.80,h)*s,Y+(.34+q*mix(.0,.13,h))*s),(X+q*mix(1.94,1.66,h)*s,Y+(.34-q*mix(0,.36,h))*s)];R=[.085,.12,.105,.095,.080]
            for i in dele: C.knogle(P[i],P[i+1],R[i]*1.28*s,R[i]*.84*s,R[i+1]*.80*s,R[i+1]*1.24*s,1.12,i+q,16,.1)
        for q in (1,-1): arm_(q)
        lille(1,(0,1,2,3));lille(-1,(0,1,2,3))
        if kn>.35: lille(1,(2,))
        if t>7.42:
            u=(t-7.42)/.36
            if u<1:
                for i in range(16): a=i/16*6.28+.2;C.linje([(540+math.cos(a)*(230+260*ud(u)),872+math.sin(a)*(210+230*ud(u))),(540+math.cos(a)*(290+370*ud(u)),872+math.sin(a)*(265+330*ud(u)))],8*(1-u)+1,.98*(1-u*u))
# ---------------------------------------------------------------- catwalken: hun baerer sig selv
def gang(p,sk=1.05,lf=.55):
    """fodens sted i et skridt (p = 0..1): staar 55 %, svinger 45 %"""
    p%=1
    if p<.55: return (sk*(1-2*p/.55),0.,0.)
    u=(p-.55)/.45;return (sk*(-1+2*u*u*(3-2*u)),lf*math.sin(math.pi*u),34*math.sin(math.pi*u)-18*u)
def salen(A):
    """publikum bagfra: moerke kranier i to raekker, 1500 x 520"""
    A.l=Lys(750,-500,300);r=np.random.default_rng(3)
    for q,(y,s,al) in enumerate(((190,74,.34),(330,96,.42))):
        for i in range(9): A.kugle(60+i*172+(86 if q else 0)+r.uniform(-14,14),y+r.uniform(-14,14),s,s*1.12,al=al,sd=i,ao=18);A.kugle(60+i*172+(86 if q else 0),y+s*1.7,s*1.25,s*.8,al=al*.7,sd=i,ao=14)
@sc(7.86,9.42)
def baerer(C,t):
    lag('salen',salen,1500,620);p=(t-D0)/(2*SL);C.l=Lys(430,-60,520);gx=lin(t,7.86,9.42)
    with C.kam(1.02+.05*gx,540,900,0,540,900):
        # projektoerer
        C.skrav([(-200,-200),(1300,-200),(1300,1300),(-200,1300)],.07,90,.6,1.)
        for i in range(9): C.kaede([(-40+i*145,-20),(-40+i*145,1250)],[34,34],.13,i,0)
        for x,v,a in ((120,72,.8),(540,90,1.),(960,108,.8)): C.kegle(x,-60,v+5*math.sin(t*2.4+x),20,300,1500,.30*a,.25);C.dis(x,-10,190,.35*a)
        C.form([(-60,1255),(1140,1255),(1240,1330),(-160,1330)],R=20,al=.62,sd=4,v=0,ao=20);C.skrav([(-60,1255),(1140,1255),(1240,1330),(-160,1330)],.62,0,.9,.5,grad=(540,1250,1.2,540,1330,.6))
        for i in range(14): a=.5+.5*math.sin(t*9-i*.9);C.kugle(-20+i*86,1346,13,al=.4+1.3*a,ao=6);C.dis(-20+i*86,1346,60,.20*a)
        X=300+400*gx;s=112;y=1268;ph=p*1.;a=gang(ph);b=gang(ph+.5);bob=.10*math.cos(4*math.pi*ph)
        hv=8*math.sin(2*math.pi*ph);px,py=X,y-s*(4.64+bob);ho=(px+s*1.62,py-s*1.15)
        F_=Fig(px,py,s,ryg=-3,bue=4+2*math.sin(2*math.pi*ph),skr=-hv*.7,hoft=hv,hov=(0,0,0),ha=(px-s*(1.9+.5*math.sin(2*math.pi*ph)),py-s*(.5-.25*math.sin(2*math.pi*ph))),hb=(px+s*2.35,py+s*.10),ba=1,bb=-1,fa=(px+s*(a[0]-.05),y-s*a[1]),fb=(px+s*(b[0]+.05),y-s*b[1]),ka=-1,kb=-1,ga='slap',gb='hold',fv=(a[2],b[2]),fod=(1,1),va=100)
        F_.arm(C,'a');F_.ben(C,'a');F_.ben(C,'b');F_.krop(C)
        with F_.ud(C):
            for j in range(3): C.kugle(*(F_.top+(0,-.02-.20*j)),.155,.105,al=.95,sd=j,ao=5)
        # hendes hoved under armen; hun blinker paa 'selv'
        bl=1-max(0,1-abs(t-9.24)/.09) if t>9.1 else 1.
        with C.k(s*1.02,ho[0],ho[1],10+4*math.sin(2*math.pi*ph)): haarlok(C,.5*math.cos(2*math.pi*ph),t,True,1.,.62);C.kranie(0,0,1.,0,ya=16,pi=2,lid=.72*bl,blik=(.2,.1),ao=16);haarlok(C,.5*math.cos(2*math.pi*ph),t,False,1.,.62)
        F_.arm(C,'b')
        laeg(C,'salen',-210+math.sin(t*3)*6,1560-10*slag(t))
        # blitz fra publikum
        for q,x,yy in ((8.16,180,1600),(8.63,850,1640),(8.92,420,1650),(9.2,960,1590)):
            u=(t-q)/.18
            if 0<=u<1:
                C.dis(x,yy,560,.60*(1-u));C.dis(x,yy,90,1.2*(1-u))
                for k in range(8): a=k*math.pi/4;L=(150 if k%2==0 else 80)*(1-u);C.linje([(x,yy),(x+math.cos(a)*L,yy+math.sin(a)*L)],7*(1-u)+1,1.)

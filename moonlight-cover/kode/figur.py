"""knoglefolket: coverets figur som en dukke med led. Fig regner leddene ud (ben og arme finder selv vej), og tegner i lag, saa to kan danse ind foran hinanden"""
from blyant import *
def rot(p,v): c,s=math.cos(v),math.sin(v);return np.array([p[0]*c-p[1]*s,p[0]*s+p[1]*c])
def led(a,b,l1,l2,bg):
    """to-leds ben/arm: fra a mod b, knaekket til siden bg (+1/-1). Er b for langt vaek, straekkes den"""
    a,b=np.asarray(a,float),np.asarray(b,float);d=b-a;L=math.hypot(*d)+1e-9;M=(l1+l2)*.998
    if L>M: b=a+d/L*M;d=b-a;L=M
    L=max(L,abs(l1-l2)*1.02+.02);k=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(l1*l1-k*k,0.));u=d/(math.hypot(*d)+1e-9);return a+u*k+np.array([-u[1],u[0]])*h*bg,b
HAAND={'aaben':(.10,1.),'slap':(.42,.55),'hold':(.80,.45),'knyt':(1.05,.35),'spred':(.0,1.45),'hvil':(.28,.75)}
def haand(C,p,v,g='slap',sp=1,sd=0.,s=1.,al=1.,ao=6.,peg=None):
    """haand i p med retning v (grader), sp = hvilken side tommelen er. peg = 0..1 lader pegefingeren straekke sig"""
    kr,spr=HAAND[g] if isinstance(g,str) else g;v=math.radians(v);A=[(-58,.40,.62,.075),(-19,.50,1.,.070),(-5,.56,1.05,.070),(9,.52,1.02,.066),(24,.42,.95,.060)]
    for i in (4,3,2,1,0):
        w,l,mk,r=A[i];k=kr if i else kr*.55
        if i==1 and peg is not None: k=mix(kr,.02,peg)
        w=v+math.radians(w*spr)*sp;q=np.asarray(p,float);u=np.array([math.cos(w),math.sin(w)]);P=[q,q+u*.42*mk*s];h=w
        for j,f in enumerate((.50,.32,.24)): h+=k*(1.05,1.25,.95)[j]*sp*(1 if i else -1);P.append(P[-1]+np.array([math.cos(h),math.sin(h)])*l*f*s*1.05)
        R=np.array([.062,r*1.15,r*.98,r*.86,r*.62])*s;C.kaede(P,R,al,sd+i,ao,B=[.55,1.05,1.,1.05,1.])
        for j in (1,2): C.kugle(*P[j],r*1.12*s,al=al*1.02,sd=sd+j,ao=0)
def haarlok(C,sv,t,bag=True,al=1.,laengde=1.,rejst=0.):
    """hendes haar: tykke lokker med kroel i spidsen, som paa coveret. Tegnes i kraniets verden (1 = kraniets halve bredde). sv = sving (-1..1), rejst = 0..1 staar haaret til alle sider"""
    if bag: L=[(sg*w,r,l,kr,ks*sg) for sg in (-1,1) for w,r,l,kr,ks in ((40,1.10,2.75,0,1),(52,1.20,3.25,.34,-1),(64,1.30,2.9,0,1),(74,1.38,3.45,.30,1),(84,1.46,2.7,.36,-1),(94,1.50,2.2,.30,-1))]
    else: L=[(sg*w,r,l,kr,ks*sg) for sg in (-1,1) for w,r,l,kr,ks in ((4,1.00,1.45,0,1),(12,1.05,1.75,.0,1),(21,1.10,2.05,.26,-1),(31,1.16,1.65,0,1),(42,1.22,2.25,.0,1))]
    for i,(w,r,l,kr,ks) in enumerate(L):
        sg=-1 if w<0 else 1;l*=laengde;n=18;P=[];e=None
        for k in range(n):
            u=k/(n-1)
            if u<.40: f=u/.40;a=math.radians(-90+sg*(4+(86+abs(w)*.10)*f));rx=r*(.93+.07*f);x=math.cos(a)*rx;y=math.sin(a)*(1.19+.05*(r-1)*4)-.02+(.10 if not bag else 0)*f;e=(x,y)
            else: f=(u-.40)/.60;q=f*l;x=e[0]+sg*(.17*math.sin(q*2.0+i*1.25+t*1.5)*f+.03*q-(.10*q if not bag and abs(w)<25 else 0))+sv*q*q*.12;y=e[1]+q*.80
            if rejst>0: b=math.radians(-90+w*1.25+7*math.sin(i*2.1+t*31)*u);R_=1.02+u*l*.72;x=mix(x,math.cos(b)*R_*.98+.10*sg*math.sin(u*7+i),rejst*min(1,u*3.));y=mix(y,math.sin(b)*R_*1.05,rejst*min(1,u*3.))
            P.append((x,y))
        P=kurve(P,3)
        if kr:
            d=P[-1]-P[-4];h=math.atan2(d[1],d[0]);x,y=P[-1];K=[]
            for k in range(24): u=k/23;rr=kr*(1-.78*u);h+=ks*-.40*(.6+.9*u);x+=math.cos(h)*rr*.36;y+=math.sin(h)*rr*.36;K.append((x,y))
            P=np.vstack([P,K])
        m=len(P);U=np.linspace(0,1,m);C.kaede(P,(.118+.022*(i%2))*(1-.66*U**2.0)*np.minimum(.35+U*7,1.),al,i*1.7,8,B=(.72 if bag else .92)*(.84+.36*np.abs(np.sin(U*math.pi*1.9+.5+i*.7))**1.6))
class Fig:
    """x,y = baekkenets midte, s = px pr. enhed (kraniet er 2 enheder bredt, figuren ca. 11.4 hoej)"""
    def __init__(f,x,y,s,ryg=0.,bue=0.,skr=0.,hoft=0.,hov=(0,0,0),nak=0.,ha=None,hb=None,ba=1,bb=-1,fa=None,fb=None,ka=1,kb=1,ga='slap',gb='slap',va=None,vb=None,lid=0.,blik=(0,0),gab=0.,haar=None,al=1.,sd=0.,vred=0.,fod=(1,1),fv=(0,0),bryst=1.,peg=(None,None),los=None):
        f.s,f.al,f.sd=s,al,sd;f.o=np.array([x,y],float);R=math.radians;r1=R(ryg);r2=R(ryg+bue);f.bk=np.zeros(2)
        f.lend=rot((0,-.55),r1);f.midt=f.lend+rot((0,-.55),R(ryg+bue*.5));f.top=f.midt+rot((0,-2.45),r2);f.r2=ryg+bue;f.hoft,f.skr=hoft,skr
        f.sa=f.top+rot((-1.32,.16),r2+R(skr));f.sb=f.top+rot((1.32,.16),r2+R(skr));f.ho=f.top+rot((0,-1.92),r2+R(nak));f.hov=hov;f.los=los is not None;f.ho=f.ho if los is None else (np.asarray(los,float)-f.o)/s
        f.la,f.lb=rot((-.62,.22),R(hoft)),rot((.62,.22),R(hoft));N=lambda p,d:d if p is None else (np.asarray(p,float)-f.o)/s
        f.ea,f.ha=led(f.sa,N(ha,f.sa+np.array([-.5,3.0])),1.68,1.60,ba);f.eb,f.hb=led(f.sb,N(hb,f.sb+np.array([.5,3.0])),1.68,1.60,bb);f.ka,f.fa=led(f.la,N(fa,f.la+np.array([-.25,4.5])),2.36,2.26,ka);f.kb,f.fb=led(f.lb,N(fb,f.lb+np.array([.25,4.5])),2.36,2.26,kb)
        g=lambda e,h:math.degrees(math.atan2(h[1]-e[1],h[0]-e[0]));f.va=g(f.ea,f.ha) if va is None else va;f.vb=g(f.eb,f.hb) if vb is None else vb;f.ga,f.gb,f.lid,f.blik,f.gab,f.haar,f.vred,f.fod,f.fv,f.bryst,f.peg=ga,gb,lid,blik,gab,haar,vred,fod,fv,bryst,peg
    def w(f,p): return f.o+np.asarray(p)*f.s
    def ud(f,C): return C.k(f.s,f.o[0],f.o[1])
    def arm(f,C,q,haand_=True,over=True,under=True):
        sk,e,h,v,g,pg=(f.sa,f.ea,f.ha,f.va,f.ga,f.peg[0]) if q=='a' else (f.sb,f.eb,f.hb,f.vb,f.gb,f.peg[1]);d=f.sd+(3 if q=='a' else 7)
        with f.ud(C):
            if over: C.knogle(sk,e,.225,.135,.115,.185,f.al,d,12)
            if under:
                u=h-e;u=u/(math.hypot(*u)+1e-9);n=np.array([-u[1],u[0]]);C.knogle(e+n*.07,h+n*.055-u*.06,.105,.062,.055,.085,f.al*.86,d+1,6);C.knogle(e-n*.035,h-n*.045-u*.04,.165,.088,.074,.120,f.al,d+2,8)
            if haand_: haand(C,h,v,g,1 if q=='a' else -1,d,1.,f.al,peg=pg)
    def ben(f,C,q):
        l,k,h,w,fv=(f.la,f.ka,f.fa,f.fod[0],f.fv[0]) if q=='a' else (f.lb,f.kb,f.fb,f.fod[1],f.fv[1]);d=f.sd+(11 if q=='a' else 15)
        with f.ud(C):
            C.knogle(l,k,.27,.155,.130,.225,f.al,d,12);u=h-k;u=u/(math.hypot(*u)+1e-9);n=np.array([-u[1],u[0]]);C.knogle(k+n*.10*w,h+n*.07*w-u*.04,.10,.058,.052,.09,f.al*.82,d+1,6);C.knogle(k-n*.02,h-u*.02,.19,.108,.082,.135,f.al,d+2,8)
            r=math.radians(fv);T=lambda x,y:h+rot((x*w,y),r*w)
            for j,(a,b) in enumerate(((.92,.30),(.98,.36),(.94,.42))): C.kaede([T(-.05,.10),T(.40,.13+.05*j),T(.70,.28+.03*j),T(a,b)],[.10,.085,.075,.05],f.al,d+j,5,B=[.8,1.,1.05,1.1])
            C.kugle(*T(-.12,.24),.17,.14,al=f.al,sd=d,ao=5)
    def krop(f,C,ribben=True):
        with f.ud(C):
            r2=math.radians(f.r2);B=lambda x,y:f.top+rot((x,y),r2);b=f.bryst
            # rygsoejle forneden
            P=[rot((0,-.12),math.radians(f.hoft)),f.lend,f.midt,f.midt+(f.top-f.midt)*.25];K=kurve(P,5)
            for j,p in enumerate(K[::2]): C.kaede([p+rot((-.20,.0),r2),p+rot((.20,.0),r2)],[.045,.045],f.al*.7,f.sd+j,3);C.kugle(p[0],p[1],.135,.095,f.r2,al=f.al*.95,sd=f.sd+j,ao=5)
            # baekken
            h=math.radians(f.hoft);Q=lambda x,y:rot((x,y),h);kn=[(-.10,-.02),(-.34,-.30),(-.74,-.52),(-1.02,-.34),(-.94,.02),(-.66,.30),(-.42,.62),(-.16,.52),(0,.40)];kn=kn+[(-x,y) for x,y in kn[-2::-1]];C.form([Q(*p) for p in kurve(kn,6,True)],R=.20,al=f.al*.95,sd=f.sd+2,v=60,ao=12,hul=[[Q(sg*.33+.13*math.cos(a),.28+.12*math.sin(a)) for a in np.linspace(0,6.28,16)] for sg in (-1,1)])
            if ribben:
                # bagsiden af brystkassen (moerk), rygrad, saa ribbenene foran
                for i in range(6):
                    y=.30+i*.355;w=(.74,.98,1.13,1.19,1.15,1.0)[i]*b
                    for sg in (-1,1): C.kaede([B(sg*.05,y-.10),B(sg*w*.55,y-.02),B(sg*w*.93,y+.20)],[.045,.05,.045],f.al*.30,f.sd+i,0)
                for i in range(7): C.kugle(*B(0,.10+i*.34),.125,.10,f.r2,al=f.al*.45,sd=f.sd+i,ao=4)
                for i in range(6):
                    y=.30+i*.355;w=(.74,.98,1.13,1.19,1.15,1.0)[i]*b;hg=(.42,.50,.56,.58,.60,.66)[i];ind_=(.12,.12,.13,.15,.24,.48)[i]
                    for sg in (-1,1): C.kaede(kurve([B(sg*w*.90,y-.02),B(sg*w,y+.16),B(sg*w*.90,y+.34),B(sg*w*.55,y+hg*.95),B(sg*ind_,y+hg*.90)],6),np.linspace(.070,.100,25)*(1-.35*np.linspace(0,1,25)**3),f.al,f.sd+i+(9 if sg>0 else 0),9,B=np.minimum(np.linspace(.25,2.2,25),1.08))
                C.kaede(kurve([B(0,.28),B(0,1.0),B(0,2.0)],5),np.linspace(.125,.075,11),f.al,f.sd+4,8)
                for j in range(5): C.kugle(*B(0,.42+.40*j),.105,.085,f.r2,al=f.al*1.08,sd=f.sd+j,ao=3)
            for sg,q in ((-1,f.sa),(1,f.sb)): C.kaede(kurve([B(sg*.12,.22),B(sg*.50,.02),(B(sg*.9,.02)+q)/2,q+rot((0,-.06),r2)],5),np.linspace(.085,.105,16),f.al,f.sd+5+sg,8)
    def hals(f,C):
        with f.ud(C):
            for j in range(3 if f.los else 6):
                u=j/5;q=f.top+rot((0,-1.92),math.radians(f.r2)) if f.los else f.ho;p=mix(f.top+(0,.12),q+rot((0,1.10),math.radians(0 if f.los else f.hov[0])),u);C.kugle(p[0],p[1],.155-.02*u,.105,f.r2*(1-u)+(0 if f.los else f.hov[0]*u),al=f.al*(.95-.45*u),sd=f.sd+j,ao=5)
    def hoved(f,C):
        with f.ud(C):
            if f.haar is not None:
                with C.k(1.,f.ho[0],f.ho[1],f.hov[0]): haarlok(C,f.haar[0],f.haar[1],True,f.al,*f.haar[2:])
            C.kranie(f.ho[0],f.ho[1],1.,f.hov[0],ya=f.hov[1],pi=f.hov[2],lid=f.lid,blik=f.blik,gab=f.gab,al=f.al,sd=f.sd,vred=f.vred,ao=16)
            if f.haar is not None:
                with C.k(1.,f.ho[0]+f.hov[1]*.006,f.ho[1],f.hov[0]): haarlok(C,f.haar[0],f.haar[1],False,f.al,*f.haar[2:])
    def tegn(f,C,bag='b'):
        o='a' if bag=='b' else 'b';f.arm(C,bag);f.ben(C,bag);f.ben(C,o);f.hals(C);f.krop(C);f.hoved(C);f.arm(C,o)
def hjerte(C,x,y,s,knaek=0.,v=0.,al=1.,sd=0.,revne=0.):
    """coverets hjerte. revne = 0..1 revnen loeber ned gennem det hele hjerte; knaek = 0..1 halvdelene gaar fra hinanden"""
    n=[(0,-.42),(.22,-.78),(.60,-.88),(.93,-.62),(.98,-.20),(.74,.28),(.36,.68),(0,1.02)];z=[(0,-.44),(.09,-.22),(-.07,-.04),(.12,.20),(-.10,.44),(.10,.66),(0,1.02)];H_=kurve(n,8)
    with C.k(s,x,y,v):
        if knaek<=0:
            C.form(np.vstack([H_,np.stack([-H_[::-1][1:-1,0],H_[::-1][1:-1,1]],1)]),R=.50,al=al,sd=sd,v=70,ao=12)
            if revne>0: Z=np.array(z);m=revne*6;k=int(m);P=list(Z[:k+1])+([Z[k]+(Z[k+1]-Z[k])*(m-k)] if k<6 else []);C.linje(P,.10,.0,.95);C.linje(np.array(P)+(.035,0),.025,.95,.9)
        else:
            for sg in (-1,1):
                with C.k(1.,sg*.34*knaek,.12*knaek,sg*17*knaek): C.form(np.vstack([np.stack([H_[:,0]*sg,H_[:,1]],1),np.array(z)[::-1][1:-1]]),R=.50,al=al,sd=sd+sg,v=70,ao=12)
def stor_knogle(C,x,y,L,w,v=0.,al=1.,sd=0.,ao=20):
    """tegneserieknogle i ét stykke: skaft med to knopper i hver ende"""
    h=L/2;P=[(-h+w*1.4,-w*.95),(0,-w*.80),(h-w*1.4,-w*.95),(h-w*.5,-w*1.75),(h+w*.65,-w*1.85),(h+w*1.15,-w*.85),(h+w*.62,0),(h+w*1.15,w*.85),(h+w*.65,w*1.85),(h-w*.5,w*1.75),(h-w*1.4,w*.95),(0,w*.80),(-h+w*1.4,w*.95),(-h+w*.5,w*1.75),(-h-w*.65,w*1.85),(-h-w*1.15,w*.85),(-h-w*.62,0),(-h-w*1.15,-w*.85),(-h-w*.65,-w*1.85),(-h+w*.5,-w*1.75)]
    with C.k(1.,x,y,v): C.form(kurve(P,6,True),R=w*1.05,al=al,sd=sd,v=0,ao=ao,loft=1.05)
def oejeaeble(C,x,y,r,blik=(0,0),lid=1.,al=1.,sd=0.):
    """loest oejeaeble"""
    C.kugle(x,y,r,al=1.55*al,sd=sd,ao=10);px,py=x+blik[0]*r*.42,y+blik[1]*r*.42;C.kugle(px,py,r*.46,al=.42,sd=sd+1,ao=0);C.kugle(px,py,r*.24,al=.01,ao=0);C.kugle(px-r*.14,py-r*.16,r*.085,al=2.4,ao=0)
    if lid<1:
        a=np.linspace(math.pi,2*math.pi,24);h=-r*1.02+2.04*r*(1-lid);P=[(x+math.cos(q)*r*1.04,y+math.sin(q)*r*1.04) for q in a];b=np.linspace(1,-1,14);yk=y+h;w=math.sqrt(max(1.08*r*r-h*h,1.));P=[p for p in P if p[1]<=yk]
        P=[(x-w,yk)]+[p for p in P if x-w<p[0]<x+w or p[1]<yk]+[(x+w,yk)]+[(x+w*q,yk+r*.10*(1-q*q)) for q in b[1:-1]];C.form(P,R=r*.5,al=.9*al,sd=sd+3,v=0,ao=4)

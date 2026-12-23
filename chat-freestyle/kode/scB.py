"""scenerne 10-23: resten af verset"""
from scA import *
from lys import _lige,_glat
from fx import _straal
_a10=[(-1.45,2.6,150,.38),(1.3,2.3,205,.38),(-.75,4.2,175,.38),(.95,4.6,185,.38)]
def s10(t):
    """Pungen er tung: den gaar til bunds. Og de gifter (sig) nu: et brudepar dukker op samme sted"""
    q=lin(t,15.3,16.9);k=kam(t,ln(.10,-.06,q),.60,ln(-1.62,-1.32,q),0,ln(4.,2.8,q));L=ny(k,t,foto=204);z=.72;fa=lin(t,15.90,16.03)
    y=ln(.34+.03*math.sin(t*22)*lin(t,15.76,15.9),-1.0,fa**1.7)
    if y>-.98: L.tegn(PUNG,0,y,z,.86,p=lin(t,15.36,15.74),w=.0165,col=GUL,a=1.1,lys=1.2,spejl=y>-.3);(tekst3(L,'SUBS',-.10,y+.86*.21,z,.085,'stor',VARM,lin(t,15.62,15.70),mel=.02) if y>-.05 else None)
    if t>15.93: spr(L,0,.03,z,t,15.955,70,2.5,VARM,5,.62,op=1.2,a=1.2);ringe(L,0,z,t,15.955,5,1.9,VARM,1.3,1.0,w=.018)
    w_=t-15.98;h=.17*math.exp(-w_*3.2)*math.sin(w_*9.5) if w_>0 else 0
    L.anden(-.66-.06*lin(t,15.96,16.2),1.05 if 0 else ln(.70,1.15,bl(t,16.0,16.3)),.44,ret=70,y=vug(t)+max(h,-.05),hero=True,g=1.05,rot=-h*60)
    flok(L,t,_a10,.85)
    if t>16.04:   # brudeparret
        u=back(lin(t,16.08,16.34),1.6);yy=ln(-.62,0,u)+vug(t);kys=.035*math.sin(math.pi*lin(t,16.66,16.86));st=.47
        for s,r in((-1,90),(1,270)): L.anden(s*(.315-kys),z,st,ret=r,y=yy,g=1.05+.3*math.exp(-max(0,t-16.34)*4)*(t>16.34),dyk=.12)
        X,Y,Z=paa(-.315+kys,z,st,.545,.115,yy);L.tegn(SLOER,X,Y-.355*.42+.02,Z,.44,p=lin(t,16.24,16.46),w=.026,col=HVID,bag=False,lys=.3,hoved=False,spejl=False)
        X,Y,Z=paa(.315-kys,z,st,.455,.115,yy);yh_=Y-.02+.25*(1-lin(t,16.30,16.44));L.fyld([(X+.46*a_,yh_+.46*b_,Z) for a_,b_ in((-.17,.02),(-.155,.36),(.155,.36),(.17,.02))],.93*lin(t,16.26,16.34),-.03);L.tegn(HAT,X,yh_,Z,.46,p=lin(t,16.26,16.40),w=.034,col=VARM,bag=False,lys=.2,rot=-.12,hoved=False,spejl=False)
        L.tegn(HJERTE,0,.60+.02*slag(t),z,.42*(1+.08*slag(t,6)),p=lin(t,16.30,16.50),w=.028,col=ROED,a=1.2,lys=.9)
        for j,(x,zz,t0) in enumerate([(-.86,1.5,16.30),(.84,1.35,16.42),(.45,2.3,16.52),(-.40,2.6,16.60),(1.15,.75,16.66)]):
            p=lin(t,t0-.32,t0+.02);yg=ln(2.3,.0,p**1.6)+(.05*math.exp(-(t-t0)*6)*abs(math.sin((t-t0)*14)) if t>t0 else 0)
            if p>0: L.tegn(GAVE,x,yg,zz,.52,p=1,w=.022,col=GUL if j%2 else VARM,a=.95,lys=.35,rot=(1-p)*.5*(1 if j%2 else -1),hoved=False);tekst3(L,'SUB',x,yg+.10,zz-.01,.055,'stor',HVID,.9);(ringe(L,x,zz,t,t0,2,.9,VARM,.8) if t>t0 else None)
    return L
_a11=[(s*(1.14+.05*(i%2)),.35+.52*i,(180-s*(-72)) %360,.38) for i in range(6) for s in(-1,1)]
def s11(t):
    """vi slog rekorden: helten svoemmer gennem maalsnoren"""
    q=lin(t,16.7,17.8);k=kam(t,ln(.06,-.05,q),.58,ln(-1.62,-1.45,q),0,2.8);L=ny(k,t,foto=62);tb=17.27;z=.70;e=t-tb
    zh=ln(3.3,z+.10,lin(t,16.70,tb)) if e<0 else z+.10-1.55*(1-math.exp(-e*1.35))
    L.anden(0,zh,.50,ret=180,y=vug(t)+.03*abs(math.sin(t*22)),hero=True,g=1.1+.6*math.exp(-max(0,e)*5)*(e>0));L.spor([(.0+s_*0,0,zh+.05+.05*i) for s_ in(0,) for i in range(40)],.16,GUL,.7);
    for s in(-1,1): L.rum([(s*(.06+.17*u),.0,zh-.10+1.5*u) for u in np.linspace(0,1,16)],.016,VARM,.9,vand=True)
    for j,(x,zz,r,st) in enumerate(_a11): L.anden(x,zz,st,ret=90 if x<0 else 270,y=vug(t,j)+.07*abs(math.sin(t*9.5+j))*(1 if e>0 else .4),g=.9+.4*math.exp(-max(0,e)*4)*(e>0))
    for s in(-1,1):
        L.rum([(s*.82,y,z) for y in np.linspace(0,1.06,20)],.018,VARM,.9);L.tegn(FLAG,s*.82,.62+.42,z,.42,p=1,w=.022,col=VARM,a=.8,lys=.3,sx=-s*(1+.06*math.sin(t*14)),hoved=False)
    y=.46;b=.085
    if e<0:
        for d in(-b,b): L.rum([(x,y+d+.012*math.sin(x*6+t*9),z) for x in np.linspace(-.82,.82,40)],.013,GUL,1.1)
        tekst3(L,'DANMARKSREKORD',0,y,z,.088,'lille',HVID,1.25,mel=.035,lys=.4)
    else:
        f=math.exp(-e*2.2)
        for s,tx in((-1,'DANMARKS'),(1,'REKORD')):   # snoren springer og flyver til siderne
            v=.25+2.1*lin(e,0,.42);L_=[]
            for d in(-b,b): P=[(s*(.82-.80*u*math.cos(v*u*1.05)),y+d-.62*u*u*math.sin(v)*.9+.05*math.sin(u*9-e*26)*u,z-.30*u*math.sin(v)) for u in np.linspace(0,1,26)];L.rum(P,.013,GUL,1.1*f+.2)
            tekst3(L,tx,s*(.50+.05*v),y-.12*v*.9,z,.070,'lille',HVID,1.2*f+.1,mel=.03,rot=s*24*v*.6,spejl=False)
        linspr(L,-.7,.7,y,z,t,tb,110,2.2,GUL,11,.55,a=1.4);ringe(L,0,z,t,tb,3,1.6,VARM,1.1)
    return L
def s110(t):
    """kun paa dag to: kalenderbladet DAG 1 rives af"""
    q=lin(t,17.6,18.8);k=kam(t,ln(-.14,.10,q),.60,ln(-1.50,-1.34,q),ln(-2.4,2.0,q),3.2);L=ny(k,t,foto=300);z=.95;st=1.16;y=.20;tr=18.0;t2=18.27
    fl=math.exp(-max(0,t-t2)*5)*(t>t2);L.tegn(KAL,0,y,z,st,p=lin(t,17.52,17.86),w=.0145,col=GUL,a=1.05+.8*fl,lys=1.4+1.4*fl);tekst3(L,'DAG',0,y+.695*st,z,.105,'lille',HVID,lin(t,17.72,17.80),mel=.16)
    if t<t2+.5:   # blad 1
        e=max(0.,t-tr);v=min(1.,e/.42);dx=.55*v*v+.10*math.sin(v*7)*v;dy=-.75*v**1.8;ro=-62*v;sk=1+.0*v
        c,s=math.cos(math.radians(-ro)),math.sin(math.radians(-ro));P=np.array([(-.33,.03),(.33,.03),(.33,.56),(-.33,.56),(-.33,.03)])*st;P=_lige(P);Q=np.stack([dx+P[:,0]*c-P[:,1]*s,y+dy+P[:,0]*s+P[:,1]*c,0*P[:,0]+z-.1*v],-1)
        if e>0: L.rum(Q,.013,VARM,(1-v*.6)*(t<t2+.3))
        cx,cy=dx-.30*st*s,y+dy+.30*st*c
        if cy>.1: tekst3(L,'1',cx,cy,z,.36,'stor',VARM,(1.1-.7*v)*lin(t,17.78,17.86),rot=ro)
    if t>t2-.05: tekst3(L,'2',0,y+.305*st,z,.40*back(lin(t,t2-.05,t2+.09),2.4),'stor',GUL,1.25+.9*fl,lys=1.);ringspr(L,0,.56,z-.02,.26,t,t2,70,1.7,GUL,13,.45,a=1.3)
    L.anden(-.47,.42,.44,ret=140,y=vug(t)+.12*math.sin(math.pi*lin(t,t2,t2+.26)),hero=True,g=1.05+.4*fl);flok(L,t,[(.68,.55,215,.38),(1.12,1.5,215,.38),(-1.2,1.9,150,.38),(-.62,2.6,170,.38),(.5,2.7,190,.38)],.85+.4*fl)
    return L
_r12=R_(5);_bl12=[(_r12.uniform(-1.5,1.5),_r12.uniform(.12,.5),_r12.uniform(1.9,4.5),18.95+i*.078+_r12.uniform(-.03,.03)) for i in range(18)];_a12=tilf(13,8,-1.8,1.8,1.7,5.2,.36,180,.46)
def s12(t):
    """Bedste streamer til dato: oeverst paa skamlen, krone paa, og kameraet saetter dato paa billedet"""
    q=lin(t,18.6,20.5);k=kam(t,ln(-.16,.14,q),ln(.42,.50,q),ln(-1.66,-1.30,q),ln(-2.5,2.4,q),ln(5.,6.5,q));L=ny(k,t,foto=338);z=.80;st=.84;y1=.52*st
    L.fyld([(a_*st,b_*st,z+.01) for a_,b_ in((-1.02,0),(-1.02,.32),(-.34,.32),(-.34,.52),(.34,.52),(.34,.22),(1.02,.22),(1.02,0))],.82*lin(t,18.70,18.98),.02)
    L.tegn(SKAMMEL,0,.0,z,st,p=lin(t,18.56,18.98),w=.0155,col=GUL,a=1.05,lys=1.5);h=.40*(1-back(lin(t,18.62,18.90),1.4))
    L.anden(0,z,.46,ret=mod(k,0,z)+4*SN(t,9),y=y1+.056-h*0+.10*math.sin(math.pi*lin(t,18.66,18.86)),hero=True,g=1.15+.25*slag(t,8),glod=0,dyk=.12);L.anden(-.68*st,z,.38,ret=165,y=.32*st+.046,g=.95,glod=0);L.anden(.68*st,z,.38,ret=195,y=.22*st+.046,g=.95,glod=0)
    L.tegn(LAUR,0,y1+.02,z+.03,.86,p=lin(t,19.02,19.40),w=.0135,col=VARM,a=1.,lys=.8)
    X,Y,Z=paa(0,z,.46,.5,.07,y1+.056);a=ind(t,18.66,18.82,2);L.tegn(KRONE,X,ln(Y+.7,Y-.018,a)+.03*math.exp(-max(0,t-18.82)*8)*abs(math.sin((t-18.82)*18))*(t>18.82),Z,.46,p=1,w=.034,col=GUL,a=1.2*lin(t,18.62,18.68),bag=False,lys=.5,hoved=False)
    if t>18.8: spr(L,0,Y,z,t,18.82,34,1.6,GUL,17,.5,op=.4)
    flok(L,t,_a12,.55)
    for x,y,zz,t0 in _bl12:   # publikums blitz
        e=t-t0
        if 0<=e<.13: g=1-e/.13;L.gnist(x,y+.25,zz,.085*g+.01,HVID,1.5*g);L.lampe(x,y+.3,zz,HVID,1.2*g,.4)
    n=int(16*lin(t,19.42,19.74));s="TIL DATO: DAG 02"[:n]
    if n: c=L.F['fr'].c;L.F['fr'].n+=1;c.save();skriv(c,s,1022-bred('TIL DATO: DAG 02','maskin',54),1602,'maskin',54,pn(ORA,2.3),0,False);c.restore()
    return L
_a13=[(-.64,.62,.44),(.66,.70,.44),(-1.12,1.55,.42),(1.16,1.65,.42),(-.36,1.95,.42),(.42,2.15,.42)]
def s13(t):
    """Dem der hatede er blevet fans: moerke ænder med vrede oejenbryn taendes, og skiltet vendes"""
    q=lin(t,20.2,22.0);k=kam(t,ln(.12,-.10,q),.60,ln(-1.60,-1.36,q),ln(2,-1.6,q),2.6);L=ny(k,t,foto=272)
    for j,(x,z,st) in enumerate(_a13):
        tf=21.29+.03*j;p=lin(t,tf,tf+.16);g=ln(.035,1.05,p)*(1+.9*math.exp(-max(0,t-tf)*5)*(t>tf));ry=.012*math.sin(t*34+j*2)*(1-p);hop=.13*math.sin(math.pi*lin(t,tf,tf+.28));y=vug(t,j)+hop
        L.anden(x+ry,z,st,ret=mod(k,x,z),y=y,g=g,d=ln(.10,.02,p),kl=.10*(1-p))
        X,Y,Z=paa(x+ry,z,st,.5,.172,y);T_=VREDE if p<.5 else GLADE;L.tegn(T_,X,Y-(0 if p<.5 else .015),Z-.02,st*1.06,p=lin(t,20.24+.03*j,20.46+.03*j),w=.058,col=ROED if p<.5 else GUL,a=1.25,bag=False,spejl=False,lys=.35,hoved=False)
        sv=6*math.sin(t*7+j)*(1-p)+10*math.exp(-max(0,t-tf)*5)*math.sin((t-tf)*20)*(t>tf);sx=math.cos(math.pi*p);yy=.74+y*.8;xs=x+(.20 if x<0 else -.20);L.rum([(xs,u,z+.02) for u in np.linspace(.12,yy,10)],.010,VARM,.25);skilt(L,'hater' if p<.5 else 'fan',xs,yy,z+.02,.36,ln(.42,.95,p),sv,sx=abs(sx)*.98+.02)
        if t>tf+.06: e=t-tf-.06;L.tegn(HJERTE,x-.16+.04*math.sin(e*7+j),.52+.42*e,z,.17*min(1,e*9),p=1,w=.062,col=ROED,a=1.2*(1-lin(e,.35,.62)),bag=False,lys=.2,hoved=False)
    L.anden(-.02,.05,.44,ret=4+6*SN(t,7),y=vug(t),hero=True,g=1.05+.2*slag(t,8))
    return L
def _ring14():
    o=[]
    for D,n,b,st in((1.25,3,30,.40),(1.85,5,44,.40),(2.6,7,54,.40),(3.5,9,58,.40),(4.6,11,60,.42)):
        for i in range(n): a=math.radians((i-(n-1)/2)/max(1,(n-1)/2)*b/2+3*math.sin(i*3.3+D));o.append((D*math.sin(a),D*math.cos(a),st))
    return o
_a14=_ring14()
def s14(t):
    """De har set paa mig hele dagen: alle ser ind i kameraet, mens døgnet løber hen over dem"""
    q=lin(t,21.6,23.6);k=kam(t,0,.50,0,ln(-5,5,q),ln(5.5,7.5,q));dr=1.1*bl(t,21.9,23.7);L=ny(k,t,foto=92,drej=STJ(t)+dr,spor=.05+.30*lin(t,21.9,22.2)*(1-lin(t,23.4,23.7)),st=5.);l=L.tm[0][1]
    for j,(x,z,st) in enumerate(_a14):
        hop=.10*math.sin(math.pi*lin(t,22.49+.012*j,22.72+.012*j));f=1-.10*bl(t,22.46,22.62);L.anden(x*f,z*f,st,ret=mod(k,x,z),y=vug(t,j)+hop,g=(1.05+.25*slag(t,8))*(1-.42*min(1,l*7)),d=min(.55,.045+l*3.2),glod=1-.6*min(1,l*7))
    for T_,a,b,cc in((SOL,22.10,23.42,1),(MAANE,23.10,24.4,0)):
        u=lin(t,a,b)
        if 0<u<1: az=math.radians(ln(-28,28,u));el=.36+1.45*math.sin(math.pi*u);L.tegn(T_,5.2*math.sin(az)*1.0,.55+el,5.2*math.cos(az),1.55,p=1,w=.020,col=GUL if cc else VARM,a=1.5,lys=.0,rot=t*1.2 if cc else 0,hoved=False)
    return L
_a15=[(-.62,.35,.42,.95),(.66,.55,.42,1.15),(-1.12,.9,.40,1.35),(1.15,1.2,.40,1.5),(.30,1.7,.40,1.7),(-.38,2.0,.40,1.9)]
def s15(t):
    """Alle de andre er bagud: kapsvoemning med lysspor, og paa GO er han vaek"""
    u=t-23.35;zc=1.9-1.75*u;gas=ind(t,25.30,25.74,2.4);klem=bl(t,25.10,25.28)*(1-lin(t,25.36,25.42));k=kam(t,ln(-.10,.12,lin(t,23.4,25.7)),.56-.06*klem,zc,0,2.6,roll=2.2*math.sin(t*3.8));L=ny(k,t,foto=184,st=3.)
    zh=zc+1.85-1.55*gas+.16*klem;xh=.04*math.sin(t*5)-.52*gas;L.anden(xh,zh,.50,ret=180,y=.02*abs(math.sin(t*19))+.03*klem*0,hero=True,g=1.15+.25*slag(t,8)+gas,sq=1-.13*klem+.10*lin(t,25.38,25.5),rot=4*math.sin(t*9))
    L.spor([(xh*(1-i/50)+.05*math.sin((t-i*.03)*5)*0,0,zh+.05+.075*i) for i in range(50)],.17,GUL,.95)
    for s in(-1,1): L.rum([(xh+s*(.05+.20*a),0,zh-.12+1.7*a) for a in np.linspace(0,1,16)],.017,VARM,.9,vand=True)
    for j,(x,d,st,v) in enumerate(_a15):
        dz=d+v*.62*max(0,t-23.6)+2.4*gas;z=zh+dz;L.anden(x+.05*math.sin(t*4+j),z,st,ret=180+8*math.sin(t*5+j),y=.02*abs(math.sin(t*15+j)),g=(.95+.15*slag(t,8))*(1-.45*lin(t,24.5,25.0)));L.spor([(x,0,z+.05+.05*i) for i in range(26)],.10,VARM,.55*(1-.5*lin(t,24.5,25)),n=5)
    for x in(-.36,.36,-.92,.92): # baner
        z0=math.floor(zc/.7)*.7
        for i in range(9): a=z0+.7*i+.4; L.rum([(x,0,a),(x,0,a+.18),(x,0,a+.36)],.013,VARM,.55*math.exp(-.12*i),vand=True) if a>zc+.35 else None
    if t>24.6: x,d,st,v=_a15[2];lysboble(L,BOB1,'VENT!',x+.18,.52,zh+d+v*.62*(t-23.6)-.05,.80,t,24.67,.13,VARM,25.45)
    if t>25.38: spr(L,xh,.10,zh+.25,t,25.40,60,3.0,ORA,21,.4,op=.2,a=1.5)
    return L
def s16(t):
    """Topstreamer man vil se og hoere: taarn af ænder med helten oeverst, et oeje og et oere af lys"""
    q=lin(t,25.6,27.6);k=kam(t,ln(-.10,.10,q),ln(.50,.62,q),ln(-1.75,-1.50,q),ln(-1.6,1.6,q),ln(6.5,8.,q));L=ny(k,t,foto=24);z=.95;st=.42;h=.305;n=0
    for r,m in enumerate((4,3,2)):
        for i in range(m):
            t0=25.62+.028*n;p=lin(t,t0,t0+.16);n+=1
            if p<=0: continue
            y=r*h+(0 if r else 0)+ln(1.6,0,ind(t,t0-.05,t0+.14,2))+.018*math.sin(t*7+r)*r*.4;L.anden((i-(m-1)/2)*.45+.012*r*math.sin(t*6.2),z+.0*r,st,ret=mod(k,(i-(m-1)/2)*.45,z)+10*math.sin(i*2+r),y=max(y,0)+(vug(t,i) if r==0 else 0),g=(.9+.22*slag(t,8)),glod=1 if r==0 else 0,dybde=-.02*r,dyk=.12)
    y=3*h+ln(1.7,0,ind(t,25.74,25.96,2))-.02*math.exp(-max(0,t-25.96)*8)*(t>25.96);L.anden(.03*math.sin(t*6.2),z,.48,ret=mod(k,0,z)+5*SN(t,11),y=y,hero=True,g=1.15+.3*slag(t,8),glod=0,dybde=-.1)
    if t>25.95: spr(L,0,y+.1,z,t,25.96,40,1.8,GUL,23,.5,op=.4)
    P=ved(k,205,1010,2.3);ser=.02*math.sin(t*3);L.tegn(OEJE,P[0]+ser,P[1],P[2],.60,p=lin(t,26.62,26.90),w=.026,col=GUL,a=1.05,lys=.8)
    P=ved(k,872,1000,2.3);L.tegn(OERE,P[0],P[1],P[2],.62,p=lin(t,26.93,27.18),w=.026,col=GUL,a=1.05,lys=.8)
    if t>27.1: a=((t-27.1)*3.2)%1;[L.tegn(Tegn(bue(0,0,.10+.10*(i+a),.12+.12*(i+a),134,226),ryst=.002),P[0]-.26,P[1]-.02,P[2],.42,p=1,w=.030,col=VARM,a=.9*(1-abs((i+a)/3-.4)),lys=0,hoved=False) for i in range(3)]
    return L
def s17(t):
    """Gi'r ikk' en fuck for Se og Hør: halen til, vand i hovedet, og ned med bladet"""
    q=lin(t,27.3,29.2);k=kam(t,ln(.10,-.06,q),.58,ln(-1.56,-1.34,q),ln(1.5,-1,q),2.4);L=ny(k,t,foto=236);z=.62;tk=27.93;ts=28.62
    y=.43+.012*math.sin(t*3.1)-1.05*ind(t,ts,29.02,1.8);sv=2.4*math.sin(t*2.6)+7*math.exp(-max(0,t-tk-.12)*5)*math.sin((t-tk-.12)*19)*(t>tk+.12)+10*lin(t,ts,29.)
    skilt(L,'bladet',.33,y,z,.62,.80,sv);L.lampe(.2,.7,-.3,HVID,.55,.4)
    hj=lin(t,28.24,28.42);op=math.sin(math.pi*hj)
    if t<28.24: x,yh,zz=-.40,vug(t),.42;r=ln(120,300,bl(t,27.52,27.78)) if t>27.52 else 120;rot=-20*math.exp(-abs(t-tk)*9)
    else: x=ln(-.40,.33,hj);zz=ln(.42,z-.03,hj);r=ln(300,180,hj);top=y+.40;yh=ln(0,top+.045,hj)+.34*op;rot=0;yh=max(yh,vug(t)-.02) if y>-.42 else vug(t)
    L.anden(x,zz,.46,ret=r,y=yh,hero=True,g=1.1+.2*slag(t,8),rot=rot,glod=1 if yh<.06 else 0,dybde=-.4 if t>28.24 else 0)
    if t>tk-.02:   # halen slaar vand op i ansigtet paa forsiden
        R=R_(4);e=t-tk
        for i in range(70):
            li=R.uniform(.28,.55);a=R.uniform(.35,1.15);v=R.uniform(1.2,2.7);e_=e-R.uniform(0,.10)
            if not 0<e_<li: continue
            ox,oy=R.uniform(-.05,.05),R.uniform(0,.12)
            u=np.linspace(max(0,e_-.09),e_,6);X=-.20+ox+v*math.cos(a)*u;Y=.03+oy+v*math.sin(a)*u-2.0*u*u;Z=.42+.35*u;m=Y>0
            if m.sum()>2: L.rum(np.stack([X,Y,Z],-1)[m],.0075,HVID,.75*(1-e_/li)**.6,bag=False,spejl=False)
    if t>ts: ringe(L,.33,z,t,ts+.02,5,1.4,VARM,1.2,.9);spr(L,.33,.02,z,t,ts+.06,50,1.6,VARM,9,.6,op=1.);
    flok(L,t,[(-1.25,2.1,150,.38),(1.3,2.0,210,.38),(-.45,2.9,175,.38),(1.1,3.6,190,.38)],.85)
    return L
TAARN=(-16.2,)
def s18(t):
    """CEO topdirektoer: udkigstaarnet er firmaets hovedkontor, og helten sidder paa taget"""
    p=ln(7.0,17.3,back(lin(t,29.06,29.50),.9));yw=ln(-15.2,-16.6,lin(t,29,30.8));k=Kam(.012*SN(t,11),.62,-1.55,yw+.2*SN(t,8),p,.4*SN(t,7),1830*(1+.012*slag(t,7)+.05*lin(t,29.5,30.8)));L=ny(k,t,foto=0,dis=.2);L.kw['stj']=1.3
    def pos(az,el,D=12.): a=math.radians(az);return D*math.sin(a),.62+D*math.tan(math.radians(el)),-1.55+D*math.cos(a)
    X,Y,Z=pos(-16.35,23.9);fl=math.exp(-max(0,t-29.72)*4)*(t>29.72);L.anden(X,Z,1.86,ret=mod(k,X,Z)+4*SN(t,9),y=Y,hero=True,g=1.15+.25*slag(t,8)+.4*fl,glod=0,spejl=False,dyk=.12,lys=.5)
    x_,y_,z_=paa(X,Z,1.86,.5,.50,Y);L.fyld([(x_+1.34*a_,y_+1.34*b_,z_-.04) for a_,b_ in((-.055,0),(.055,0),(.035,-.075),(.085,-.38),(0,-.47),(-.085,-.38),(-.035,-.075))],.96*lin(t,29.16,29.26),-.5);L.tegn(SLIPS,x_,y_,z_-.05,1.86*.72,p=lin(t,29.14,29.34),w=.052,col=ROED,a=1.5,bag=False,spejl=False,lys=.3)
    for j,(az,el,st,r) in enumerate([(-19.4,16.4,1.15,12),(-13.3,16.4,1.15,-10),(-19.2,9.3,1.15,8),(-15.9,9.1,1.15,0),(-12.9,9.3,1.15,-12)]):
        a,b,c_=pos(az,el,12.2);tt=29.70+.06*j;g=lin(t,tt,tt+.08);hop=.10*math.sin(math.pi*lin(t,tt,tt+.24));L.anden(a,c_,st,ret=mod(k,a,c_)+r,y=b+hop,g=.05+1.0*g+.5*math.exp(-max(0,t-tt)*5)*(t>tt),d=.05,glod=0,spejl=False,lys=.25)
    # organisationsdiagram i lys
    u=lin(t,29.55,29.98);H1=pos(-16.35,21.6,11.9);M=pos(-16.35,20.2,11.9);A=[pos(-19.4,20.2,11.9),pos(-13.3,20.2,11.9)];
    for e,(P0,P1) in enumerate([(H1,M),(A[0],A[1]),(A[0],pos(-19.4,18.9,11.9)),(A[1],pos(-13.3,18.9,11.9))]):
        v=lin(u,e*.2,e*.2+.35)
        if v>0: L.rum(_lige([P0,tuple(ln(a,b,v) for a,b in zip(P0,P1))],d=.1),.055,GUL,1.2,bag=False,spejl=False)
    if t>29.66:
        a,b,c_=pos(-16.3,13.35,11.7);s=back(lin(t,29.66,29.84),2.);skilt(L,'topdir',a,b,c_,1.95*s,1.1+.8*fl,2*math.exp(-max(0,t-29.8)*4)*math.sin(t*15),spejl=False,klip=False);L.lampe(a,b,c_-1.5,VARM,2.2+3*fl,1.2)
    L.lampe(X,Y+.5,Z-1.8,VARM,5.+3*fl,1.6)
    return L
def s19(t):
    """Det her niveau kan ingen roere: vandet loefter helten, og haenderne naar ikke op"""
    q=lin(t,30.6,32.5);lo=back(lin(t,31.02,31.40),1.1);yh=1.02*lo;k=kam(t,ln(-.12,.10,q),ln(.60,.86,bl(t,31.0,31.5)),ln(-1.95,-1.72,q),ln(-2,1.6,q),ln(3.5,6.2,bl(t,31.,31.5)));L=ny(k,t,foto=152);z=.80
    L.anden(0,z,.48,ret=mod(k,0,z)+5*SN(t,9),y=yh+.02*math.sin(t*9)*lo+vug(t),hero=True,g=1.15+.25*slag(t,8),glod=1 if yh<.06 else 0,rot=3*math.sin(t*6)*lo)
    R=R_(6)
    if lo>.02:   # springvandet
        for i in range(64):
            ph=(t*R.uniform(1.5,2.4)+R.random())%1;w_=R.uniform(-1,1);x=.17*w_*(.55+.45*abs(1-ph));u=np.linspace(max(0,ph-.16),ph,7);Y=yh*np.minimum(1,1.12*u)*(1-.02*w_*w_);L.rum(np.stack([x+.10*w_*u**3,Y,z+.12*R.uniform(-1,1)+0*u],-1),.0085,HVID if i%3 else GUL,.85*lo*(1-.4*ph))
        for i in range(26):
            e=(t*1.6+R.random())%1;s=1 if i%2 else -1;u=np.linspace(max(0,e-.14),e,7);X=s*(.14+.42*u*R.uniform(.6,1.2));Y=yh-.05+.18*u-1.25*u*u;m=Y>0
            if m.sum()>2: L.rum(np.stack([X,Y,z+0*u],-1)[m],.0075,VARM,.8*lo*(1-.5*e))
        ringe(L,0,z,(t-30.9)%.42+30.9,30.9,3,1.5,VARM,.9*lo,.8)
    # maalestok
    X=.80;p=lin(t,30.62,31.0);L.rum(_lige([(X,0,z),(X,1.42*p,z)],d=.05),.017,GUL,1.)
    for i in range(int(15*p)): L.rum(_lige([(X-(.13 if i%5==0 else .065),.05+i*.095,z),(X,.05+i*.095,z)],d=.04),.012,GUL,.95)
    tekst3(L,'ANDRE',X+.02,-.0+.17,z,.050,'lille',VARM,lin(t,30.9,31.0),mel=.05) if 0 else None;tekst3(L,'de andre',.55,.10,z,.052,'lille',VARM,lin(t,30.86,30.96));tekst3(L,'28',X+.13,1.00,z,.10,'stor',GUL,lin(t,31.30,31.38)*(1.2+.8*math.exp(-max(0,t-31.34)*5)))
    yp=yh+.05;L.rum(_lige([(X-.27,yp+.05,z),(X-.16,yp,z),(X-.27,yp-.05,z)],d=.03),.016,HVID,1.2)
    for j,(x,zz,h,t0,s) in enumerate([(-.40,.55,.30,31.55,1),(.36,.50,.24,31.66,-1),(-.72,.95,.36,31.76,1),(.10,.35,.12,31.88,1)]):
        u=back(lin(t,t0,t0+.22),1.5)-.35*bl(t,32.12,32.4);L.tegn(HAAND,x+.02*math.sin(t*13+j),h*u-.55*(1-min(u,1))+.02*math.sin(t*17+j)-.10,zz,.52,p=1,w=.026,col=VARM,a=1.,lys=.25,sx=s,rot=.10*math.sin(t*8+j),hoved=False,bag=False) if t>t0-.02 else None
    if t>31.68: a=ud(t,31.68,31.86,2);xs=ln(-1.6,-.62,a);sv=8*math.exp(-max(0,t-31.86)*4)*math.sin((t-31.86)*15)*(t>31.86);skilt(L,'roerikke',xs,1.06,z+.05,.44,1.0,sv,spejl=True);L.rum(_lige([(xs-.12,1.17,z+.05),(xs-.03,1.9,z+.05)],d=.05),.007,VARM,.4);L.rum(_lige([(xs+.12,1.17,z+.05),(xs+.03,1.9,z+.05)],d=.05),.007,VARM,.4)
    flok(L,t,[(-1.15,1.8,150,.36),(1.25,2.0,215,.36),(-.5,2.6,170,.36),(.55,2.9,190,.36)],.8)
    return L
def _navneskilt(L,t,navn,x,z,st,y,r=0,lys=.95): X,Y,Z=paa(x,z,st,.5,.615,y);skilt(L,navn,X,Y,Z-.16*st,st*.50,lys,r,spejl=True,dybde=-.1)
def s20(t):
    """Wendel sagde hej til Lars: to ænder med navneskilt, og kameraet pisker fra den ene til den anden"""
    p=bl(t,33.10,33.32);sm=math.sin(math.pi*lin(t,33.10,33.32));yw=ln(-21,21,p);k=kam(t,ln(-.10,.10,p),.50,ln(-1.10,-1.00,lin(t,32.3,34.1)),yw,1.6);L=ny(k,t,foto=ln(46,46,p));xw,xl,z=-.56,.56,.42;s=.52
    vf=.10*math.sin(t*15)*lin(t,32.6,32.8);yw_=vug(t);L.anden(xw,z,s,ret=mod(k,xw,z),y=yw_,g=1.05+.2*slag(t,8),kl=.05);_navneskilt(L,t,'navn_wendel',xw,z,s,yw_,3*math.sin(t*3))
    X,Y,Z=paa(xw,z,s,.80,.60,yw_);L.tegn(HAAND,X+.05,Y-.02,Z,.44,p=lin(t,32.52,32.78),w=.026,col=GUL,a=1.1,lys=.6,rot=-.18+.30*math.sin(t*15)*lin(t,32.75,32.9),bag=False,hoved=True,spejl=False)
    lysboble(L,BOB1,'HEJ!',xw+.10,.62,z,.62,t,32.93,.15,GUL,33.6)
    yl=vug(t,3)+.05*math.sin(math.pi*lin(t,33.36,33.55));L.anden(xl,z,s,ret=mod(k,xl,z)+(18*(1-lin(t,33.3,33.5))),y=yl,g=1.05+.2*slag(t,8),kl=.05);_navneskilt(L,t,'navn_lars',xl,z,s,yl,-3*math.sin(t*2.7))
    if t>33.62:   # shit: svedende overrasket Lars
        X,Y,Z=paa(xl,z,s,.5,.05,yl)
        for i in range(5): a=math.radians(30+30*i);u=ud(t,33.64,33.80);L.rum(_lige([(X+.15*math.cos(a),Y+.02+.10*math.sin(a),Z),(X+(.15+.13*u)*math.cos(a),Y+.02+(.10+.13*u)*math.sin(a),Z)],d=.02),.012,GUL,1.2,bag=False,spejl=False)
        lysboble(L,BOB3,'?!',xl+.34,.60,z,.62,t,33.66,.17,VARM)
    flok(L,t,[(-1.2,2.3,170,.36),(-.15,2.6,180,.36),(1.1,2.5,190,.36),(.45,3.4,180,.36)],.7);L.kw['uro']=1.
    if sm>.15: L.sl=int(sm*190)
    return L
def _kikk(k,t): return (540-228,1020),(540+228,1020),300
def s21(t):
    """Tror ikk' at manden har set ham foer: spoergsmaalstegn, og saa ser vi gennem Lars' kikkert"""
    q=lin(t,33.9,34.8);k=kam(t,ln(.08,-.05,q),.50,ln(-1.10,-.92,q),0,1.6);L=ny(k,t,foto=214);z=.42;s=.54;y=vug(t);L.anden(0,z,s,ret=mod(k,0,z)+10*math.sin(t*2.2)*0,y=y,g=1.05+.2*slag(t,8),kl=.05,rot=5*math.sin(t*4.2));_navneskilt(L,t,'navn_lars',0,z,s,y,3*math.sin(t*3))
    X,Y,Z=paa(0,z,s,.5,.232,y);u=ud(t,34.42,34.66,2);L.tegn(KIKK,X,ln(Y-.42,Y,u),Z-.03,s*.92,p=lin(t,34.28,34.52),w=.046,col=GUL,a=1.15,bag=False,spejl=False,lys=.5)
    for j,(x,yy,st,t0) in enumerate([(0,.56,.42,34.06),(-.36,.50,.30,34.20),(.37,.52,.32,34.34)]): L.tegn(SPM,x+.012*math.sin(t*5+j),yy+.03*math.sin(t*4+j*2),z+.1,st,p=lin(t,t0,t0+.20),w=.040,col=VARM if j else GUL,a=1.1,lys=.5,rot=.12*math.sin(t*3+j*2))
    flok(L,t,[(-1.0,2.0,165,.36),(1.0,2.2,195,.36),(.2,3.2,180,.36)],.75)
    return L
_MK=None
def s210(t):
    """gennem kikkerten: Wendel vinker langt vaek"""
    q=lin(t,34.6,35.8);k=Kam(.02*math.sin(t*1.9)+.012*math.sin(t*5.1),.62+.012*math.sin(t*3.3),-1.55,.5*math.sin(t*2.1),-1.3+.3*math.sin(t*2.7),0,2700+350*q);L=ny(k,t,foto=214);z=3.9;s=.60;y=vug(t);hop=.09*abs(math.sin((t-34.7)*9.));L.anden(0,z,s,ret=mod(k,0,z),y=y+hop,g=1.1+.2*slag(t,8),kl=.05);_navneskilt(L,t,'navn_wendel',0,z,s,y+hop,5*math.sin(t*9))
    X,Y,Z=paa(0,z,s,.80,.60,y+hop);L.tegn(HAAND,X+.05,Y-.02,Z,.50,p=1,w=.026,col=GUL,a=1.1,lys=.4,rot=-.18+.34*math.sin(t*15),bag=False,hoved=False,spejl=False);flok(L,t,[(-.8,5.2,170,.4),(.9,5.6,190,.4)],.6)
    def mask(I,B):
        global _MK
        if _MK is None:
            a=np.zeros((H,W),np.float32)
            for x in(540-205,540+205): a=np.maximum(a,np.clip((330-np.hypot(GX-x,GY-1040))/16+.5,0,1))
            _MK=a[...,None]
        return I*(_MK*.985+.015),B*_MK
    L.efter.append(mask);return L
_TR=[(35.65,0),(35.78,1),(35.97,2),(36.29,3),(36.41,4),(36.49,5),(36.63,6)]
def _trin(i): return -.98+.285*i,.02+.158*i,1.25-.045*i
def s22(t):
    """Han kom gaaende op ad den trappe: et trin pr. ord, og andefoedder af lys bliver staaende"""
    q=lin(t,35.5,37.3);n=0
    for a,i in _TR: n=i if t>=a-.10 else n
    u=0.
    for j,(a,i) in enumerate(_TR):
        if t>=a-.12: p=lin(t,a-.12,a+.02);x0,y0,z0=_trin(max(0,i-1));x1,y1,z1=_trin(i);X,Y,Z=ln(x0,x1,p),ln(y0,y1,bl(p,0,1))+.13*math.sin(math.pi*p),ln(z0,z1,p);u=i
    if t<_TR[0][0]-.12: X,Y,Z=_trin(0);X-=.0
    k=kam(t,ln(-.10,.12,q),ln(.58,.98,bl(t,35.6,36.9)),ln(-1.62,-1.42,q),ln(-2,1.4,q),ln(3.,5.2,q));L=ny(k,t,foto=98);P=[]
    for i in range(8): x,y,z=_trin(i);P+=[(x-.14,y,z),(x+.145,y,z),(x+.145,y+.158,z)]
    P=_lige(P[:-1],d=.02);m=int(len(P)*lin(t,35.42,36.42))
    if m>2: L.rum(P[:m],.0165,GUL,1.1);L.rum(P[:m]+np.array([.05,.035,.22]),.010,VARM,.55);L.gnist(*P[m-1],.055,HVID,1.) if m<len(P) else None;L.lampe(P[m//2][0],P[m//2][1]+.2,.8,GUL,1.6*m/len(P),.5)
    for i in range(8):
        if m>i*len(P)/8.: x,y,z=_trin(i);L.rum(_lige([(x-.14,y,z),(x-.09,y+.035,z+.22)],d=.03),.010,VARM,.5)
    for a,i in _TR:   # fodspor
        if t>a+.02 and i<u:
            x,y,z=_trin(i)
            for dx in(-.05,.05): F=[(-.030,.035),(0,-.012),(0,.045),(0,-.012),(.030,.035)];L.rum([(x+dx+fx_,y+.012+(fy+.012)*.55,z+.02) for fx_,fy in F],.0085,ORA,1.2,spejl=False)
    L.anden(X,Z-.03,.44,ret=62,y=Y+.052,g=1.1+.2*slag(t,8),glod=0,rot=-7*math.sin(math.pi*lin((t*3)%1,0,1)));_x,_y,_z=paa(X,Z-.03,.44,.56,.66,Y+.052);skilt(L,'navn_wendel',_x,_y,_z-.06,.21,.9,2,spejl=False,dybde=-.2)
    if t>36.6: spr(L,X,Y+.1,Z,t,36.65,36,1.7,GUL,31,.55,op=.5)
    helt(L,t,-.50,.36,.44,ret=38,g=1.);flok(L,t,[(.55,.45,330,.38),(1.05,2.6,300,.36),(.35,3.4,250,.36)],.85)
    return L
MAD=[Tegn(_glat([(-.5,.1),(-.42,.42),(0,.55),(.42,.42),(.5,.1),(-.5,.1)],7),_glat([(-.54,.02),(-.27,-.05),(0,.03),(.27,-.05),(.54,.02)],7),_lige([(-.5,-.12),(.5,-.12)]),_glat([(-.48,-.2),(-.40,-.38),(.40,-.38),(.48,-.2),(-.48,-.2)],6),seed=51,ryst=.004),
     Tegn(_lige([(-.42,.30),(.42,.30),(0,-.52),(-.42,.30)]),_glat([(-.46,.34),(0,.44),(.46,.34)],7),bue(-.12,.12,.075,None,0,365),bue(.14,.10,.075,None,0,365),bue(.0,-.16,.075,None,0,365),seed=52,ryst=.004),
     Tegn(_lige([(-.26,.12),(-.18,-.48),(.18,-.48),(.26,.12),(-.26,.12)]),*[_lige([(x,.12),(x*1.3,.50-.12*abs(i-2)),(x*1.3+.07,.50-.12*abs(i-2)),(x+.07,.12)]) for i,x in enumerate((-.20,-.11,-.02,.07,.15))],seed=53,ryst=.003)]
def s23(t):
    """aldrig salat i hans spiseroer: roentgen. Burger, pizza og pomfritter glider ned, salaten bliver afvist"""
    q=lin(t,37.1,39.6);bu=ind(t,38.9,39.7,2.);k=kam(t,ln(-.06,.05,q),ln(.52,.56,q),ln(-1.18,-1.02,q)+.0*bu,ln(-1.5,1.2,q),2.);L=ny(k,t,foto=206);x,z,s=-.12,.42,.80;y=vug(t)
    xr=lin(t,38.12,38.30);L.anden(x,z,s,ret=90,rot=-3*lin(t,37.35,37.6)*(1-lin(t,38.0,38.2)),y=y,g=ln(1.05,.13,xr)+.05*slag(t,8)*(1-xr),d=ln(.05,.13,xr),kl=.05+.14*xr,lys=1.2 if xr<1 else .5)
    X=lambda a,b:paa(x,z,s,a,b,y)
    # salaten kommer flyvende og bliver afvist
    if t<38.6:
        r=lin(t,38.02,38.45);px=850+(1-ud(t,37.24,37.60,2))*330+520*r*r;py=745-70*math.sin(math.pi*r)+420*r*r;P=ved(k,px,py,k.f/833.);sa=.36;L.tegn(SALAT,*om_midt(SALAT,0,.38,P[0],P[1],sa,.25*math.sin(t*5)+3*r),P[2],sa,p=lin(t,37.20,37.60),w=.028,col=(.36,1.,.08),a=1.1*(1-lin(t,38.3,38.5)),lys=.35,rot=.25*math.sin(t*5)+3*r,bag=False)
        f=lin(t,37.70,37.86);L.tegn(FORBUDT,P[0],P[1],P[2]-.03,sa*1.05,p=f,w=.055,col=ROED,a=1.4*(1-lin(t,38.3,38.5)),bag=False,lys=.4) if f>0 else None
    # roeret
    if t>38.0:
        A=[X(.80,.355),X(.66,.36),X(.565,.40),X(.555,.48),X(.545,.56),X(.50,.62)];P=_glat(np.array(A),16);n=int(len(P)*lin(t,38.10,38.40));N_=np.gradient(P,axis=0);N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-9;nn=np.stack([-N_[:,1],N_[:,0],0*N_[:,0]],-1)
        for d in(-.052,.052):
            if n>3: L.rum((P+nn*d)[:n]-np.array([0,0,.04]),.0125,GUL,1.2,bag=False,spejl=False)
        mv=np.array(X(.46,.64));B=bue(mv[0],mv[1],.20,.105,70,430,50);m=int(50*lin(t,38.34,38.56));(L.rum(np.stack([B[:m,0],B[:m,1],0*B[:m,0]+mv[2]-.04],-1),.0125,GUL,1.2,bag=False,spejl=False) if m>3 else None)
        for j in range(6):
            t0=38.36+.20*j;u=lin(t,t0-.24,t0);v=lin(t,t0,t0+.42);T_=MAD[j%3]
            if u<=0: continue
            if v<=0: st_=ln(.24,.105,u);pp=np.array(X(.80,.355))+np.array([.85*(1-u),.55*(1-u)**1.5,0])
            else:
                w_=v*(len(P)-1);i=int(w_);pp=P[min(i,len(P)-1)];st_=.105
                if v>=1: r_=R_(j);pp=mv+np.array([(j%3-1)*.095,(-.035 if j<3 else .03)+.006*math.sin(t*6+j),0]);st_=.10
            L.tegn(T_,pp[0],pp[1],z-.10,st_,p=1,w=.055,col=VARM if j%3 else GUL,a=1.25,bag=False,spejl=False,lys=.12,rot=(1-u)*4+v*2.5*(v<1),hoved=False)
    if t>38.50: skilt(L,'salatf',ln(1.25,.52,ud(t,38.50,38.75,2)),.92,z+.25,.36,1.0,6*math.exp(-max(0,t-38.75)*4)*math.sin((t-38.75)*16)*(t>38.75),spejl=True)
    lysboble(L,BOB1,'YEAH',-.60,.60,1.25,.70,t,38.71,.14,GUL)
    flok(L,t,[(-.86,1.4,150,.38),(1.0,1.8,205,.38),(-.2,2.7,175,.38)],.8*(1-.5*xr))
    return L
OVB=[(10,lambda A,B,p,t:ov_loeb(A,B,p,1.3),15.32,15.62),(11,lambda A,B,p,t:ov_zoom(A,B,p,540,1100),16.74,16.96),(110,lambda A,B,p,t:ov_pisk(A,B,p,1),17.58,17.78),(12,lambda A,B,p,t:ov_blitz(A,B,p),18.62,18.90),(13,lambda A,B,p,t:ov_dobbelt(A,B,p),20.26,20.54),(14,lambda A,B,p,t:ov_spiral(A,B,p,540,1000),21.70,21.96),
 (15,lambda A,B,p,t:ov_pisk(A,B,p,-1),23.36,23.58),(16,lambda A,B,p,t:ov_ring(A,B,p,540,1000),25.64,25.94),(17,lambda A,B,p,t:ov_boerste(A,B,p),27.34,27.66),(18,lambda A,B,p,t:ov_dyk(A,B,p),28.92,29.22),(19,lambda A,B,p,t:ov_stang(A,B,p,-1),30.62,30.90),(20,lambda A,B,p,t:ov_lukker(A,B,p),32.28,32.52),
 (21,lambda A,B,p,t:ov_draabe(A,B,p),33.90,34.18),(210,lambda A,B,p,t:ov_blitz(A,B,p),34.68,34.86),(22,lambda A,B,p,t:ov_ring(A,B,p,540,1040,(1.,.72,.35)),35.44,35.74),(23,lambda A,B,p,t:ov_pisk(A,B,p,1,1),37.12,37.36)]

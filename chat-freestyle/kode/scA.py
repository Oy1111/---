"""scenerne 0-9: omkvaed 1 og de to foerste linjer af verset. Tiderne er ordenes tider i sangen"""
from skilte import *
from lys import _lige,_glat
RAPS=('rap','rap rap','RAP!','rap?','rap')
def f01(t,a,b): return lin(t,a,b)
def s0(t):
    """Se hvor vi er: helt alene i skumringen, og en nål af lys lander paa anden"""
    if t>40: t-=TOT
    q=bl(t,-1.0,1.2);k=kam(t,-.03,ln(.70,.60,q),ln(-2.75,-1.72,q),0,ln(4.6,3.2,q));L=ny(k,t,tm=tid('skumring'));L.expo=.80
    d=ud(t,.44,.655,2);y=ln(.66,.40,ind(t,.42,.645,2.2))+.10*math.exp(-lin(t,.645,1.6)*7)*abs(math.sin(max(0,t-.645)*15))
    helt(L,t,0,.35,.46,ret=172,g=1.05,sq=1) if 0 else L.anden(0,.35,.46,ret=172,y=vug(t)-.05*math.exp(-lin(t,.645,1.6)*9)*(t>.645),hero=True,g=1.1+.5*math.exp(-max(0,t-.645)*7)*(t>.645))
    for j,(x,z) in enumerate([(-.4,10.5),(.55,12.),(.1,14.)]): L.anden(x+.05*SN(t,6,j),z,.40,ret=175,g=.8)
    L.tegn(PIN,.0,y,.33,.80,p=lin(t,-.42,.36),w=.0165,col=GUL,lys=1.1)
    if t>.62: ringe(L,0,.33,t,.645,3,1.3,GUL,1.1,.9)
    b=lin(t,.70,.80);tekst3(L,'DU ER HER',.47,y+.52,.33,.040,'lille',HVID,b,mel=.10,spejl=False)
    return L
_a1=[(-.62,1.5,196,.40),(.66,1.75,170,.40),(.05,2.6,180,.40),(-1.15,2.9,190,.4),(1.2,3.3,176,.4)]
def s1(t):
    """ka' ikk' taenk: kradseri over hovedet, der bliver til solbriller paa 'godt'"""
    k=kam(t,ln(.10,-.04,lin(t,1.0,3.3)),.49,ln(-1.30,-1.06,ud(t,1.0,3.3,2)),0,1.2);L=ny(k,t,foto=232);r=180+4*SN(t,9);r=180
    g=lin(t,1.75,2.1);L.anden(0,.35,.47,ret=mod(k,0,.35),y=vug(t),hero=True,g=1.05+.6*math.exp(-max(0,t-2.19)*6)*(t>2.19),sq=1+.03*slag(t,8))
    for j,(x,z,rr,st) in enumerate(_a1):
        L.anden(x,z,st,ret=mod(k,x,z),y=vug(t,j)+(.07*math.sin(math.pi*lin(t,2.58,2.80)) if j<3 else 0),g=.85+.5*math.exp(-max(0,t-2.59)*5)*(t>2.59))
        if j<3:
            X,Y,Z=paa(x,z,st,.5,.225,vug(t,j));L.tegn(BRILLER,X,Y,Z-.02,st*.92,p=lin(t,2.52+.03*j,2.68+.03*j),w=.052,col=VARM,bag=False,spejl=False,lys=.2,hoved=False)
    kx=.012*math.sin(t*37);L.tegn(KAOS,kx,.50+.01*math.sin(t*29),.35,.50,p=lin(t,1.10,1.72),u=ud(t,1.80,2.12,2),w=.013,col=VARM,a=1.,lys=1.2,rot=.03*math.sin(t*23))
    X,Y,Z=paa(0,.35,.47,.5,.228,vug(t));L.tegn(BRILLER,X,Y,Z-.02,.47*.98,p=lin(t,1.98,2.19),w=.046,col=GUL,bag=False,spejl=False,lys=.5)
    if t>2.16: q=t-2.19;L.gnist(X+.085,Y+.02,Z-.03,.022*math.exp(-abs(q)*5.5)+.002,HVID,1.4*math.exp(-abs(q)*4),spejl=False)
    lysboble(L,BOB1,'GODT',.70,.64,1.70,.92,t,2.55,.125,GUL,3.05,dx=.0)
    return L
_r2=R_(12);_p2=tilf(38,3,-1.75,1.75,.2,7.5,.40,None,.44,0.,0.);_p2=[q for q in _p2 if math.hypot(q[0],q[1]-1.0)>.52][:32]
def s2(t):
    """De vil alle vaere her: ænder stroemmer til fra alle sider med lysspor efter sig"""
    q=lin(t,3.1,4.6);k=kam(t,ln(-.25,.2,q),ln(1.75,2.05,q),ln(-1.9,-1.55,q),ln(3,-3,q),ln(-19,-22,q));L=ny(k,t,foto=0);L.txsp=0.;L.expo=.95
    L.anden(0,1.,.52,ret=mod(k,0,1.),y=vug(t),hero=True,g=1.25+.3*slag(t,8))
    for j,(x,z,r,st) in enumerate(_p2):
        t0=3.12+.032*j;tm_=.62;p=ud(t,t0,t0+tm_,2.4);v=math.atan2(x,z-1.0)+.5*math.sin(j);D=2.6+.9*math.sin(j*2.3)
        def pos(p): return x+math.sin(v)*D*(1-p),z+math.cos(v)*D*(1-p)*1.2+.0
        if p<=0: continue
        X,Z=pos(p);rt=math.degrees(math.atan2(-math.sin(v),-math.cos(v)))%360;h=.10*math.sin(math.pi*lin(t,4.33+.01*j,4.55+.01*j));L.anden(X,Z,st,ret=ln(rt,rt,p),y=vug(t,j)+h,g=(.95+.2*slag(t,8))*min(1,p*6))
        if j%2==0 and p<.999: L.spor([(*pos(ud(max(t-.016*i,t0),t0,t0+tm_,2.4)),0) for i in range(22)] and [(a,0,b) for a,b in(pos(ud(max(t-.016*i,t0),t0,t0+tm_,2.4)) for i in range(22))],.10,VARM,.85*(1-p)**.4,n=5)
    for j,(i,dt) in enumerate([(3,3.62),(8,3.80),(1,4.0),(12,4.12),(6,4.26),(17,4.36)]):
        if i<len(_p2): x,z,_,st=_p2[i];lysboble(L,BOB3,RAPS[j%5],min(x+.05,k.x+(z-k.z)*.31),.50,z,.62,t,dt,.10,GUL if j%2 else VARM,dt+.62)
    return L
_a3=tilf(9,5,-1.7,1.7,1.2,4.5,.38,180,.5,0,.55)
def ur(t):
    """subathon-uret: ænder giver mere tid"""
    s=28*3600-int((t-4.5)*1)+(60 if t>=6.05 else 0);return '%02d:%02d:%02d'%(s//3600,s//60%60,s%60)
def s3(t):
    """jeg' live paa mit Soenderthon: LIVE-skilt og et ur af lys mellem to pæle"""
    q=lin(t,4.4,6.7);k=kam(t,ln(.22,-.18,q),.60,ln(-1.55,-1.30,q),ln(-4,3,q),2.6);L=ny(k,t,foto=78);fl=math.exp(-max(0,t-6.05)*5)*(t>6.05)
    helt(L,t,-.02,.42,.52,ret=mod(k,0,.42)-6,g=1.05+.4*fl);flok(L,t,_a3,.8)
    z=1.55;p=lin(t,4.42,4.98)
    for x in(-.98,.98): L.rum([(x,y,z) for y in np.linspace(0,1.24*p,24)],.018,VARM,.9)
    P=rkt(-.98,.80,1.96,.46,.05);n=int(len(P)*lin(t,4.55,5.05));
    if n>3: L.rum(np.stack([P[:n,0],P[:n,1],0*P[:n,0]+z],-1),.018,GUL,1.+fl)
    b=lin(t,4.98,5.06)*(1+1.2*fl);tekst3(L,ur(t),0,1.00,z,.185,'maskin',GUL if fl>.1 else VARM,b,mel=.02,lys=.7);tekst3(L,'TID TILBAGE',0,1.185,z,.045,'lille',HVID,b*.8,mel=.16)
    if t>6.02: tekst3(L,'+1 AND',.55,1.35+.08*ud(t,6.05,6.5),z,.105*back(lin(t,6.03,6.18)),'stor',GUL,1.3)
    # LIVE-skiltet staar oven paa uret
    x,y,zz=-.62,1.275,1.53;L.tegn(RAMME,x,y,zz,.52,p=lin(t,4.62,4.80),w=.020,col=ROED,bag=False,lys=.9);b=lin(t,4.72,4.78)*(.75+.35*(math.sin(t*9)>-.3));tekst3(L,'LIVE',x+.066,y+.114,zz,.110,'lille',(1.,.022,.008),1.5*b,bag=False,mel=.04);px,py,kk=L.k.pr(x-.208,y+.114,zz);L.F['fr'].c.drawCircle(px,py,.034*kk,pn((1.,.016,.006),2.2*b));L.F['fr'].n+=1
    return L
def _bane(u): return np.array([ln(-1.45,1.02,u),.12+1.50*u**1.8,ln(1.9,1.1,u)])
def s4(t):
    """En vild karriere: en vildand letter i lysmaling, fase for fase"""
    q=lin(t,6.4,7.8);k=kam(t,ln(-.35,.25,q),ln(.42,.55,q),-1.75,ln(-7,4,q),ln(4,13,bl(t,6.45,7.6)));L=ny(k,t,foto=122);L.expo=1.
    L.anden(-.55,.55,.50,ret=62-20*q,y=vug(t),hero=True,g=1.1+.2*slag(t,8));L.anden(.15,2.6,.40,ret=80,y=vug(t,2),g=.8);L.anden(.75,1.9,.40,ret=300,y=vug(t,3),g=.8)
    for i in range(8):
        t0=6.50+i*.115;P=_bane(.06+i*.128)
        if t<t0: continue
        nu=math.exp(-max(0,t-t0-.10)*4.2);L.tegn(VILD[(i*1+1)%8],P[0],P[1],P[2],1.02,p=lin(t,t0,t0+.10),w=.0135,col=GUL if i%2==0 else VARM,a=.16+1.05*nu,lys=.8*nu,rot=.55*lin(i,0,7)**1.2,hoved=nu>.8)
    u=np.linspace(0,min(1,lin(t,6.45,7.50)),40);B=np.array([_bane(v) for v in u]);L.rum(B-np.array([0,.09,0]),.009,ORA,.7)
    if t<7.1: spr(L,-1.35,.05,1.8,t,6.52,30,1.7,VARM,4,.6)
    b=lin(t,6.95,7.05);tekst3(L,'fig. 1: VILDAND',-.52,1.02,1.3,.062,'maskin',HVID,b*.9,spejl=False)
    return L
_dk5=(.0,.06,1.95,1.78)
def dkp(n): x,y=BY[n];return _dk5[0]+x*_dk5[3]-.05,_dk5[1]+y*_dk5[3]
def s5(t):
    """hele Danmark de snakker om: Danmark tegnet over vandet, og byerne siger rap"""
    q=lin(t,7.4,9.9);k=kam(t,ln(-.20,.16,q),.62,ln(-1.62,-1.42,q),ln(-3,2.6,q),3.4);L=ny(k,t,foto=182);x0,y0,z,st=_dk5;fl=math.exp(-max(0,t-8.05)*4)*(t>8.05)
    L.tegn(DANMARK,x0-.05,y0,z,st,p=lin(t,7.44,8.06),w=.0085,col=GUL,a=1.+1.3*fl+.18*slag(t,8),lys=1.5+2*fl,dobbelt=False)
    L.anden(-.05,.42,.44,ret=4+10*SN(t,5),y=vug(t),hero=True,g=1.05+.2*slag(t,8))
    flok(L,t,[(-.80,.75,12,.36),(.74,.68,350,.36),(-1.25,1.25,25,.36),(1.2,1.3,338,.36)],.85)
    for j,(n,tt) in enumerate([('AARHUS',8.35),('KBH',8.48),('AALBORG',8.62),('ESBJERG',8.76),('ODENSE',8.90)]):
        X,Y=dkp(n);b=lin(t,tt-.35,tt-.25);px,py,kk=L.k.pr(X,Y,z)
        if b>0: L.F['bag'].c.drawCircle(px,py,.020*kk,pn(HVID,2.2*b))
        s=-1 if n in('ESBJERG','AALBORG') else 1;lysboble(L,BOB1 if n=='KBH' else BOB3,('RAP','RAP RAP','rap','rap?','RAP!')[j],X+.05*s,Y+.13,z-.06-.02*j,.62 if n!='KBH' else .60,t,tt,.105,VARM)
    X,Y=_dk5[0]+geo(14.9,55.13)[0]*st-.05,y0+geo(14.9,55.13)[1]*st;lysboble(L,BOB2,'snakker om',X-.28,Y+.22,z-.2,.80,t,9.16,.088,GUL,dx=.0)
    return L
def s6(t):
    """Lad det brist' eller baere: sæbeboblen brister, og vandet baerer"""
    k=kam(t,.06,.60,-1.42,0,ln(4.5,3.,lin(t,9.8,10.9)));L=ny(k,t,foto=262);tb=10.16;q=t-tb
    y=.06+.50*bl(t,9.62,10.16) if q<0 else max(0.,.56-.5*7.6*q*q) if t<10.545 else -.10*math.exp(-(t-10.545)*7)*math.cos((t-10.545)*16)
    L.anden(0,.42,.48,ret=mod(k,0,.42)+(12*math.sin(q*16)*math.exp(-q*3) if q>0 else 6*SN(t,40)),y=y,hero=True,g=1.1,rot=(8*math.sin(q*18)*math.exp(-q*2.2) if q>0 else 0))
    if q<.02: st_=.92+.02*math.sin(t*20);X_,Y_=om_midt(SAEBE,0,.5,0,y+.21,st_,t*.6);L.tegn(SAEBE,X_,Y_,.42,st_,p=lin(t,9.62,9.86),w=.013,col=VARM,a=1.1,bag=False,lys=.7,rot=t*.6)
    else:
        ringspr(L,0,.77,.42,.46,t,tb,80,1.7,GUL,3,.42,a=1.5)
        for i in range(12):
            v=i*30+11;r=.46+1.2*q;b=bue(0,.77,r,None,v-10*(1-q*2),v+10*(1-q*2),6)
            if q<.30 and (b[:,1]>0).all(): L.rum(np.stack([b[:,0],b[:,1],0*b[:,0]+.42],-1),.014,GUL,1.2*(1-q/.30),bag=False)
    if t>10.52: spr(L,0,.03,.42,t,10.54,46,1.75,VARM,8,.6,op=.9);ringe(L,0,.42,t,10.54,4,1.7,VARM,1.3,.9,w=.017)
    flok(L,t,[(-.85,1.5,170,.4),(.9,1.7,190,.4),(-1.25,2.8,170,.4),(.4,3.2,185,.4)],.8)
    b=lin(t,10.58,10.66)
    if b>0:   # vandet baerer: to pile af lys
        for x in(-.62,.62): u=ud(t,10.56,10.80);P=_lige([(x,.03),(x,.03+.36*u)]);L.rum(np.stack([P[:,0],P[:,1],0*P[:,0]+.42],-1),.017,GUL,b,bag=False);h=.03+.36*u;P=_lige([(x-.075,h-.085),(x,h),(x+.075,h-.085)]);L.rum(np.stack([P[:,0],P[:,1],0*P[:,0]+.42],-1),.017,GUL,b,bag=False)
    return L
def sky_(k): P=ved(k,555,650,3.);return P
def s7(t):
    """det vi droemmer om: en tankeboble stiger op, og kameraet flyver ind i den"""
    q=lin(t,10.7,12.4);pi=ln(4.,15.5,bl(t,10.80,11.45));k=kam(t,0,.55,-1.5,0,pi);L=ny(k,t,foto=48)
    L.anden(.0,.62,.50,ret=150,y=vug(t),hero=True,g=1.05);flok(L,t,[(-.95,1.5,120,.4),(1.0,1.9,215,.4)],.8)
    kf=kam(t,0,.55,-1.5,0,15.5);P=sky_(kf);L.tegn(SKY,P[0],P[1]-.62,P[2],1.86,p=lin(t,11.0,11.62),w=.0125,col=VARM,a=1.+.2*slag(t,7),lys=.8);s7.P=P
    return L
def s7_omr(k,t):
    P=s7.P if hasattr(s7,'P') else sky_(kam(t,0,.55,-1.5,0,15.5));q=SKY.st[0][:,:2];W3=np.stack([P[0]+1.86*q[:,0],P[1]-.62+1.86*q[:,1],0*q[:,0]+P[2]],-1);return k.prn(W3)[0]
def s8(t):
    """et rodet værelse paa Oesterbro: kameraet staar inde i tegningen"""
    q=lin(t,11.9,13.9);k=kam(t,ln(-.10,.12,q),.72,ln(-1.62,-1.34,ud(t,12.0,13.9,2)),ln(3.,-3.,q),1.0,b=.012);L=ny(k,t,foto=275);L.kw['stj']=.4;z0=.30
    L.tegn(ROD,0,.0,z0,1.0,p=lin(t,11.92,12.74),w=.0125,col=VARM,a=1.,lys=1.7,spejl=True)
    L.lampe(.02,1.1,z0+.75,VARM,1.0*lin(t,12.3,12.5),.3);px,py,kk=L.k.pr(.02,1.10,z0+.75);b=lin(t,12.3,12.4)*(1 if not 12.52<t<12.56 else .3);L.F['bag'].c.drawCircle(px,py,.035*kk,pn(HVID,3.*b));L.F['bag'].c.drawCircle(px,py,.09*kk,pn(VARM,.8*b,blur=.04*kk))
    L.anden(-.02,z0+.62,.40,ret=mod(k,0,1.)-14,y=vug(t),hero=True,g=1.05+.2*slag(t,8))
    if t>12.20: skilt(L,'ryd',.55,.95,z0+1.66,.24*back(lin(t,12.24,12.36)),.75,-7)
    a=ud(t,12.84,13.04,2.);y=1.02
    if t>12.84:
        sv=9*math.exp(-max(0,t-13.04)*4.5)*math.sin((t-13.04)*17)*(t>13.04);X=ln(1.35,.27,a);L.rum([(X,yy,.02) for yy in np.linspace(y-1.02,y+.16,20)],.030,VARM,.55,bag=True);skilt(L,'oesterbro',X,y,.0,.60,1.05,sv);L.lampe(X,.9,-.2,HVID,.35,.3)
        if t>13.03: ringe(L,X,.02,t,13.04,3,1.2,VARM,1.1)
    return L
_a9=[(s*(.56+.40*i),1.0+.66*i,(0-s*14)%360,.36) for i in range(4) for s in(-1,1)]
def s9(t):
    """Til et mansion med chatten og Wendelbo: palæet tændes, og der er en and i hvert vindue"""
    q=lin(t,13.3,15.6);k=kam(t,ln(-.18,.10,q),ln(.55,.66,q),ln(-1.9,-1.25,ud(t,13.3,15.6,1.6)),ln(-2,1.4,q),3.6);L=ny(k,t,foto=108);z=4.6;st=1.86;g1=math.exp(-max(0,t-15.13)*7)*(t>15.13);g2=math.exp(-max(0,t-15.35)*6)*(t>15.35);fl=max(g1,g2)
    L.tegn(PALAE,0,.03,z,st,p=lin(t,13.52,14.06),w=.0085,col=VARM,a=1.+1.1*fl,lys=1.6+1.6*fl,dobbelt=False)
    for i,(vx,vy) in enumerate(VIN):
        b=lin(t,14.12+.028*i,14.17+.028*i)*(1+.9*fl)
        if b<=0: continue
        P=[(vx*st+dx*st,.03+(vy+dy)*st) for dx,dy in((0,0),(.13,0),(.13,.20),(0,.20))];Q=[L.k.pr(a,b_,z+.02)[:2] for a,b_ in P];L.F['bag'].c.drawPath(sti(Q,True),pn(GUL,.42*b));L.anden((vx+.065)*st,z-.05,.27,ret=mod(k,(vx+.065)*st,z),y=.055+vy*st,g=1.0*min(1.5,b),glod=0,lys=.3,spejl=True)
    L.anden(.0,.55,.46,ret=2+7*SN(t,6),y=vug(t),hero=True,g=1.05+.2*slag(t,8))
    for j,(x,zz,r,s_) in enumerate(_a9): p=lin(t,13.9+.05*(j//2),14.05+.05*(j//2)); L.anden(x,zz,s_*p,ret=r,y=vug(t,j),g=.95+.3*fl) if p>.05 else None
    a=ud(t,14.52,14.73,2.)
    if t>14.5: y=.60;sv=8*math.exp(-max(0,t-14.73)*4.5)*math.sin((t-14.73)*16)*(t>14.73);X=ln(1.4,.50,a);L.rum([(X,yy,.30) for yy in np.linspace(max(0,y-.60),y,14)],.022,VARM,.5);skilt(L,'wendelbo',X,y,.28,.46,1.05,sv);L.lampe(X,.6,0,HVID,.25,.3);(ringe(L,X,.30,t,14.73,3,1.,VARM) if t>14.72 else None)
    lysboble(L,BOB2,'GANG GANG',-.42,.66,.95,.78,t,15.09,.105,GUL,dx=.0)
    return L

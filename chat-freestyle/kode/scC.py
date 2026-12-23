"""scenerne 24-31 (omkvaed 2: nu er alle kommet) og slutkortet"""
from scB import *
from lys import _lige,_glat
G,L_i=_glat,_lige
PARAPLY=Tegn(G([(-.56,.50),(-.46,.74),(-.24,.92),(0,.98),(.24,.92),(.46,.74),(.56,.50)],9),*[G([(x,.50),(x+.093,.565),(x+.187,.50)],7) for x in(-.56,-.373,-.187,0,.187,.373)],G([(-.187,.50),(-.13,.78),(0,.98)],8),G([(.187,.50),(.13,.78),(0,.98)],8),_lige([(0,1.06),(0,.06)]),G([(0,.06),(-.03,-.02),(-.10,-.02),(-.11,.05)],8),seed=60,ryst=.003)
PLUSR=Tegn(bue(0,0,.42,None,90,455),_lige([(-.20,0),(.20,0)]),_lige([(0,.20),(0,-.20)]),seed=61,ryst=.004)
def _brede(n,s,z0,z1,b,afs,mid=.55):
    r=R_(s);P=[]
    for _ in range(n*80):
        z=z0+(z1-z0)*r.random()**.85;w_=bredde(z,b)-.25;x=midt(z)+r.uniform(-w_,w_);d=afs*(1+.035*z)
        if math.hypot(x,(z-.55))<mid: continue
        if all((x-a[0])**2+(z-a[1])**2>d*d for a in P): P.append((x,z,r.uniform(150,210),r.uniform(.34,.42)))
        if len(P)>=n: break
    return P
_a24=_brede(210,3,-1.6,13.5,2.7,.40);_p24=sorted([q for q in _a24 if .8<q[1]<7.],key=lambda q:q[1])[::4][:14]
def s24(t):
    """Se hvor vi er (igen): kameraet stiger, og aaen er fuld til horisonten. Nu har alle en nål"""
    q=ud(t,39.62,41.1,2.2);k=kam(t,ln(-.12,.10,q),ln(.60,2.75,q),ln(-1.7,-3.3,q),ln(-2,2,q),ln(3.,-10.5,q));L=ny(k,t,foto=0,bred=2.7,spor=.05+.55*lin(t,39.7,40.9),drej=STJ(t)+.55*lin(t,39.7,40.9));L.kw['stj']=1.5;L.txsp=.0;fl=math.exp(-max(0,t-39.75)*3.5)
    L.anden(0,.55,.56,ret=mod(k,0,.55),y=vug(t),hero=True,g=1.2+.3*slag(t,8)+.4*fl)
    for j,(x,z,r,st) in enumerate(_a24):
        D=math.hypot(x,z+1.);a=lin(t,39.60+.028*D,39.72+.028*D);b=math.sin(t*7.6-D*1.1);L.anden(x+.02*SN(t,11,j),z,st,ret=r+8*SN(t,13,j*2.2),y=vug(t,j)+.035*max(0,b),g=a*(.85+.30*slag(t,8)+.25*max(0,b)),glod=.42 if z<6 else 0,lys=.45,spejl=z<7)
    for j,(x,z,r,st) in enumerate(_p24):
        t0=40.34+.026*j;u=ind(t,t0-.18,t0,2);y=ln(1.5,.44,u)+.05*math.exp(-max(0,t-t0)*9)*abs(math.sin((t-t0)*19))*(t>t0)
        if t>t0-.18: L.tegn(PIN,x,y,z-.02,.50,p=1,w=.022,col=GUL,a=1.1,lys=.15,hoved=False,bag=False,spejl=False)
    u=ind(t,40.18,40.38,2);y=ln(1.6,.52,u)
    if t>40.16:
        Pn=PIN.st[0];L.fyld(np.stack([1.15*Pn[:,0],y+1.15*Pn[:,1],0*Pn[:,0]+.50],-1),.93,-3.);L.tegn(PIN,0,y,.49,1.15,p=1,w=.034,col=GUL,a=1.5,lys=.9,hoved=False,bag=False,spejl=False)
        v=back(lin(t,40.42,40.56),1.8)
        if v>.02: hs,ws=.17*v,.80*v;yy=y+1.22;Q=rkt(-ws/2,yy-hs/2,ws,hs,.05*v);L.fyld(np.stack([Q[:,0],Q[:,1],0*Q[:,0]+.50],-1),.95,-3.1);L.rum(np.stack([Q[:,0],Q[:,1],0*Q[:,0]+.49],-1),.012,GUL,1.1,bag=False,spejl=False);tekst3(L,'VI ER HER',.0,yy-.022*v,.49,.092*v,'lille',HVID,1.3,mel=.06,spejl=False,bag=False)
    if t>40.36: ringe(L,0,.55,t,40.38,4,2.4,GUL,1.3,1.)
    return L
_a25=[(-1.05,1.2,140,.40),(1.08,1.3,220,.40),(-1.35,2.4,160,.38),(1.35,2.6,200,.38),(-.55,3.0,172,.38),(.62,3.3,188,.38),(.05,3.9,180,.38),(-1.1,3.9,165,.38),(1.0,4.5,195,.38)]
def s25(t):
    """vi har det godt (igen): badekar af lys midt i aaen, skum og to glas, der skåler paa 'godt'"""
    q=lin(t,40.8,43.0);k=kam(t,ln(.14,-.10,q),.62,ln(-1.62,-1.34,ud(t,40.8,43.,1.6)),ln(2.4,-1.8,q),3.0);L=ny(k,t,foto=250,spor=.35,drej=STJ(t)+.5);z=.62;st=.80;tk=41.92
    fl=math.exp(-max(0,t-tk)*4)*(t>tk);sv=.012*math.sin(t*5.2);yk=.035+.012*math.sin(t*4.1)
    L.anden(-.04,z+.02,.52,ret=mod(k,0,z)-8+5*SN(t,13),y=yk+.47*st,hero=True,g=1.15+.25*slag(t,8)+.3*fl,glod=0,rot=2.5*math.sin(t*5.2),dyk=.12)
    T_=KAR.st[0][:,:2];kant=[(-.88,.64),(-.80,.68),(.80,.68),(.88,.64)];P=np.vstack([[(-.86,.655)],T_,[(.86,.655)]]);L.fyld(np.stack([st*P[:,0],yk+st*P[:,1],0*P[:,0]+z-.12],-1),.988,-.14)
    L.tegn(KAR,0,yk,z-.13,st,p=lin(t,40.82,41.34),w=.020,col=GUL,a=1.1+.5*fl,lys=1.4,bag=False,rot=sv*.3)
    R=R_(8)
    for i in range(34):   # skum og bobler
        x=R.uniform(-.62,.62)*st;ph=(t*R.uniform(.25,.6)+R.random())%1;b=i%3==0;y=yk+.66*st+(.55*ph if b else R.uniform(0,.05));r=R.uniform(.014,.034);a=lin(t,41.1,41.3)*((1-ph) if b else 1)
        if a>.03: c=bue(x+(.03*math.sin(ph*9+i) if b else 0),y,r,None,0,360,12);L.rum(np.stack([c[:,0],c[:,1],0*c[:,0]+z-.14],-1),.0055,HVID,.85*a,bag=False,spejl=False)
    for s in(-1,1):   # glassene
        u=ud(t,41.50,tk-.02,1.6) if t<tk else 1;x=s*ln(1.5,.112,u)+s*.05*(1-math.exp(-max(0,t-tk)*6))*(t>tk);y=1.10+.012*math.sin(t*6+s);L.tegn(GLAS,*om_midt(GLAS,0,.4,.0+x,y,.56,-s*ln(.1,.26,u)),z-.2,.56,p=1,w=.020,col=VARM,a=1.15+.6*fl,lys=.4,rot=-s*ln(.1,.26,u),bag=False,hoved=False,spejl=False) if t>41.48 else None
    if t>tk-.01: L.gnist(0,1.20,z-.21,.09*math.exp(-(t-tk)*5)+.004,HVID,1.6*math.exp(-(t-tk)*4),spejl=False);spr(L,0,1.19,z-.2,t,tk,60,2.0,GUL,41,.6,op=.3,g=2.6,a=1.3)
    flok(L,t,_a25,.95+.35*fl);lysboble(L,BOB1,'GODT',-.70,.80,.95,.70,t,42.28,.13,GUL);lysboble(L,BOB1,'GODT',.56,1.17,1.05,.64,t,42.36,.13,VARM)
    return L
_r26=R_(19);_a26=[(x,z,st,43.02+.034*i+_r26.uniform(-.02,.02),_r26.uniform(0,360)) for i,(x,z,r,st) in enumerate(sorted(_brede(36,31,.9,6.5,2.2,.52,.6),key=lambda q:_r26.random()))]
def s26(t):
    """De vil alle vaere her (igen): det regner med ænder, og helten har slaaet paraplyen op"""
    q=lin(t,42.8,44.4);k=kam(t,ln(-.10,.10,q),.52,ln(-1.55,-1.38,q),ln(-1.6,1.6,q),ln(8.5,6.5,q));L=ny(k,t,foto=310,bred=2.2)
    L.anden(0,.45,.50,ret=mod(k,0,.45)+4*SN(t,9),y=vug(t),hero=True,g=1.1+.25*slag(t,8));L.tegn(PARAPLY,.20,.20+.01*math.sin(t*9),.44,.86,p=lin(t,42.84,43.20),w=.018,col=GUL,a=1.1,lys=.9,rot=-.16+.03*math.sin(t*7),bag=False)
    for j,(x,z,st,t0,r) in enumerate(_a26):
        e=t-t0;f=.42
        if e<-f: continue
        if e<0:
            y=3.6*(1-((e+f)/f)**1.5) ;L.anden(x,z,st,ret=r,y=y+.02,g=1.15,glod=0,rot=(1-(e+f)/f)*70*(1 if j%2 else -1),spejl=y<1.5);L.rum(_lige([(x,y+.35,z),(x,y+.35+.75,z)],d=.05),.014,GUL,.55,spejl=False);L.rum(_lige([(x+.08,y+.42,z),(x+.08,y+.42+.45,z)],d=.05),.008,VARM,.45,spejl=False)
        else:
            y=-.16*math.exp(-e*6)*math.cos(e*15);L.anden(x,z,st,ret=r+20*e,y=y+vug(t,j),g=.95+.5*math.exp(-e*5));ringe(L,x,z,t,t0,2,1.1,VARM,.9,.6);spr(L,x,.03,z,t,t0,9,1.3,VARM,j,.4,op=1.)
    for j,tt in enumerate((43.45,43.83,44.05)): x,z=(-.62,.75,.1)[j],(1.3,1.6,2.2)[j];lysboble(L,BOB3,('RAP!','RAP','RAP')[j],x,.52,z,.62,t,tt,.11,VARM)
    return L
# ---------- s27: skaerm i skaermen ----------
def _droste(I,al,R,U,p):
    """R=(x0,y0,x1,y1): skaermen. Billedet ligger i sig selv; p = hvor mange niveauer kameraet er floejet ind"""
    x0,y0,x1,y1=R;r=(x1-x0)/W;J=I.copy();yy0,yy1=int(round(y0)),int(round(y1));xx0,xx1=int(round(x0)),int(round(x1));m=np.zeros((H,W),np.float32);m[yy0:yy1,xx0:xx1]=1;m*=1-al;J*=(1-m)[...,None];J+=U*m[...,None]
    c=np.array([x0/(1-r),y0/(1-H*r/H)]);p=p%1. ;Z=(1/r)**p;P=[J];
    for _ in range(4): a=P[-1];P.append(cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA))
    Mm=[m]
    for _ in range(4): a=Mm[-1];Mm.append(cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA))
    def warp(Q,n):
        s=Z*r**n;l=int(min(4,max(0,math.floor(-math.log2(s)+.25)))) if s<1 else 0;g=2**l;A=np.float32([[s*g,0,c[0]*(1-s)],[0,s*g,c[1]*(1-s)]]);return cv2.warpAffine(Q[l],A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    o=warp(P,0);M=warp(Mm,0)
    for n in range(1,5):
        o+=warp(P,n)*M[...,None];M=M*warp(Mm,n)
        if Z*r**n*W<30: break
    return o
_CH=[('and_42','RAP RAP'),('rapmand','28!!!'),('gulbib','LET\'S GO'),('and_7','rekord??'),('kvak_dk','ay'),('badeAND','TOP!')]
def s27(t):
    """live paa mit Soenderthon (igen): skaermen viser sig selv, og kameraet flyver ind i den i takt"""
    k=Kam(.0,.62,-1.55,0,0,0,1250,540,1040);L=ny(k,t,foto=78+0,spor=.3,drej=STJ(t)+.4);z=.75;kk=1250/2.3;R=(415.,587.,845.,587.+430/1080*1920);fl=math.exp(-max(0,t-45.78)*5)*(t>45.78)
    L.anden(-.43,.22,.47,ret=mod(k,-.43,.22)-14+4*math.sin(t*3),y=.008*math.sin(t*9),hero=True,g=1.1+.25*slag(t,8)+.3*fl);flok(L,t,[(1.02,.95,215,.38),(1.25,2.0,205,.38),(-1.15,1.9,160,.38),(-1.4,3.0,165,.38),(.98,3.3,195,.38),(-.72,3.8,172,.38)],.85)
    wp=lambda x,y:((x-540)/kk,.62-(y-1040)/kk)
    for e,w_,c_ in((8,.020,GUL),(22,.010,VARM)): a,b=wp(R[0]-e,R[3]+e);c,d=wp(R[2]+e,R[1]-e);Q=rkt(a,b,c-a,d-b,.05+e/kk*.5);n=int(len(Q)*lin(t,44.22,44.55));(L.rum(np.stack([Q[:n,0],Q[:n,1],0*Q[:n,0]+z],-1),w_,c_,1.1+.6*fl) if n>3 else None)
    L.lampe(.25,.7,z-.6,VARM,.7,.5)
    def post(I):
        al=np.zeros((H,W),np.float32);q=L.F['an'].S.makeImageSnapshot().toarray(colorType=skia.kRGBA_F16_ColorType,alphaType=skia.kPremul_AlphaType)[...,3].astype(np.float32);al[:]=np.clip(q,0,1)
        f=s27_ui();f.ryd();c=f.c;x0,y0,x1,y1=R;b=.8+.35*(math.sin(t*9)>-.3);yb=y1-78;c.drawRoundRect(skia.Rect.MakeXYWH(x0+20,yb,132,50),12,12,pn(ROED,1.6*b,3.));c.drawCircle(x0+44,yb+25,8,pn(ROED,2.6*b));skriv(c,'LIVE',x0+60,yb+39,'lille',42,pn((1.,.03,.01),2.2*b),0,False);skriv(c,'28.%03d'%(int((t-44)*433)%1000),x0+172,yb+39,'maskin',38,pn(HVID,1.4),0,False)
        for i in range(4):
            j=int((t-44.2)/.32)+i;y=y1-108-44*(3-i)
            if j>=0: u,v=_CH[j%6];X=x0+120;skriv(c,u,X,y,'let',22,pn(GUL,1.2),0,False);skriv(c,v,X+bred(u,'let',22)+12,y,'let',22,pn(HVID,1.2),0,False)
        for i in range(7):
            h=((t*.8+i*.143)%1);X=x1-44+16*math.sin(h*8+i);Y=y1-60-420*h;s=9+5*math.sin(i);p=skia.Path();p.moveTo(X,Y+s);p.cubicTo(X-s*1.9,Y-s*.2,X-s*.9,Y-s*1.3,X,Y-s*.4);p.cubicTo(X+s*.9,Y-s*1.3,X+s*1.9,Y-s*.2,X,Y+s);c.drawPath(p,pn(ROED,2.*(1-h)))
        f.n=1;U=f.arr()[...,:3]*Q8;p=2*lin(t,44.34,46.22);p=p+.045*math.sin(2*math.pi*(t-T0)/SL)*(0<p<2);p=max(0.,min(p,1.9999));return _droste(I,al,R,U+.010,p)
    L.post=post;return L
_UI=None
def s27_ui():
    global _UI
    if _UI is None: _UI=Flade()
    return _UI
def _sving(u):
    """karrierens kurve: op, rundt i et loop og videre ud af billedet"""
    a,b=.40,.72
    if u<a: v=u/a;return ln(-.86,.0,v),.16+.42*v**2.2,0.
    if u<b: v=(u-a)/(b-a);w_=-math.pi/2+2*math.pi*v;return .0+.27*math.cos(w_)+.06*v,.85+.27*math.sin(w_),v
    v=(u-b)/(1-b);return ln(.06,.92,v),.58+1.35*v**1.7,1.
_SV=np.array([_sving(u)[:2] for u in np.linspace(0,1,400)])
def s28(t):
    """En vild karriere (igen): grafen er en rutsjebane, og helten koerer paa den"""
    q=lin(t,46.2,47.5);k=kam(t,ln(-.08,.10,q),ln(.62,.80,q),ln(-1.66,-1.46,q),ln(-2.,2.,q),ln(4.5,8.,bl(t,46.4,47.3)));L=ny(k,t,foto=130,spor=.3,drej=STJ(t)+.4);z=.70
    ax=lin(t,46.26,46.44);L.rum(_lige([(-.86,.07,z),(-.86,.07+1.30*ax,z)],d=.04),.014,VARM,.85);L.rum(_lige([(-.86,.07,z),(-.86+1.72*ax,.07,z)],d=.04),.014,VARM,.85)
    for i in range(6): L.rum(_lige([(-.90,.07+.22*i,z),(-.82,.07+.22*i,z)],d=.03),.011,VARM,.8*ax)
    for i,s in enumerate(('DAG 1','DAG 2','DAG 3')): tekst3(L,s,-.55+.56*i,.018,z,.044,'lille',HVID,ax,mel=.04)
    n=int(400*lin(t,46.40,47.30)**1.15);n=max(2,min(399,n));P=np.stack([_SV[:n,0],_SV[:n,1],0*_SV[:n,0]+z],-1);L.rum(P,.024,GUL,1.25);L.rum(P-np.array([0,.045,0]),.011,ORA,.9)
    x,y=_SV[n-1];d=_SV[min(399,n+2)]-_SV[max(0,n-4)];v=math.degrees(math.atan2(d[1],d[0]));L.anden(x-.06*math.sin(math.radians(v))*0,z-.02,.42,ret=80,y=y+.035,hero=True,g=1.2+.2*slag(t,8),glod=0,rot=-v,dyk=.12,dybde=-.05)
    R=R_(int(t*30)%7)
    for i in range(22): a=math.radians(v+180+R.uniform(-28,28));l=R.uniform(.06,.26);o=R.uniform(.20,.34);L.rum(_lige([(x+o*math.cos(a),y+.05+o*math.sin(a),z),(x+(o+l)*math.cos(a),y+.05+(o+l)*math.sin(a),z)],d=.03),.008,ORA if i%2 else GUL,1.1,spejl=False)
    L.lampe(x,y+.1,z-.2,GUL,1.2,.4);flok(L,t,[(-1.0,1.6,60,.38),(.9,1.5,330,.38),(-.35,2.6,30,.38),(.5,2.9,345,.38),(1.4,2.7,320,.38)],.85)
    return L
_DK29=3.45;_O29=(-.10,-1.62)
def _inde(P,poly):
    return cv2.pointPolygonTest((poly*1000).astype(np.float32).reshape(-1,1,2),(float(P[0]*1000),float(P[1]*1000)),True)/1000
def _dk29():
    r=R_(2);o=[];s=.047
    for iy in range(-1,26):
        for ix in range(-12,20):
            p=np.array([(ix+.5*(iy%2))*s,iy*s*.87])+r.normal(0,.0025,2)
            for j,pl in enumerate(DKP):
                if _inde(p,pl)>-.004: o.append((p[0],p[1],j));break
    b=DKP[[j for j,p in enumerate(DKP) if p[:,0].mean()>.6][0]].mean(0) if any(p[:,0].mean()>.6 for p in DKP) else np.array([.765,.19]);o=[q for q in o if q[0]<.6]+[(b[0]-.02,b[1]+.01,99),(b[0]+.03,b[1]-.015,99)];return o
_a29=_dk29()
def s29(t):
    """hele Danmark (igen): set oppefra er det ænderne selv, der er landkortet"""
    q=lin(t,47.2,49.8);k=Kam(.05*SN(t,9),ln(4.75,5.35,ud(t,47.2,49.8,1.7)),.20+.05*SN(t,7),ln(-5,4,q),-88.2,0,1250*(1+.012*slag(t,7)));L=ny(k,t,foto=0,bred=5.,uro=.7,dis=.1);X0,Z0=_O29;s=_DK29;kb=geo(12.57,55.71);L.expo=1.
    for j,(x,y,_) in enumerate(_a29):
        X,Zz=X0+s*x,Z0+s*y;d=math.hypot(x-kb[0],y-kb[1]);t0=47.24+.42*((j*.6180339)%1);p=ud(t,t0,t0+.40,2.3);v=math.atan2(X,Zz)+1.0*(1-p);D=math.hypot(X,Zz)+2.8*(1-p);x_,z_=D*math.sin(v),D*math.cos(v)
        if p<=0: continue
        b=max(0,math.sin((t-48.05)*7.6-d*9.)) if t>48. else 0;L.anden(x_,z_,.235,ret=(j*47)%360+30*(1-p),y=.004*math.sin(t*6+j)+.05*b*0,g=(.72+.2*slag(t,8)+.75*b+.8*math.exp(-max(0,t-47.80-d*.35)*5)*(t>47.80+d*.35)),glod=.55,sq=1+.08*b,lys=.35,spejl=False)
    X,Zz=X0+s*kb[0],Z0+s*kb[1];h=back(lin(t,47.42,47.60),2.);L.anden(X,Zz,.40*h,ret=200+20*math.sin(t*2),g=1.3,glod=1.2,spejl=False,dybde=-1)
    for i in range(3): r=.26+.10*i+.05*slag(t,6);c=bue(X,Zz,r,None,0,360,50);L.rum(np.stack([c[:,0],0*c[:,0]+.01,c[:,1]],-1),.016,GUL if i==0 else VARM,1.1*lin(t,47.5,47.6)*(1-.28*i),bag=True,spejl=False)
    tekst3(L,'MIG',X+.18,.05,Zz+.66,.14,'stor',GUL,1.4*lin(t,47.76,47.84),mel=.02,spejl=False);L.rum(_lige([(X+.06,.05,Zz+.30),(X+.13,.05,Zz+.53)],d=.03),.016,GUL,1.2*lin(t,47.74,47.80),spejl=False);c=bue(X,Zz,.125,None,0,360,30);L.rum(np.stack([c[:,0],0*c[:,0]+.30,c[:,1]],-1),.026,HVID,1.5*lin(t,47.5,47.6),bag=False,spejl=False)
    def bob(T_,s_,n,t0,st,col,h=.105,dx=0):
        if t<t0: return
        a,b=geo(*n);a,b=X0+s*a+dx,Z0+s*b+.24;u=back(lin(t,t0,t0+.16),2.2);P=T_.st[0];L.fyld(np.stack([a+st*u*P[:,0],0*P[:,0]+.3,b+st*u*P[:,1]],-1),.86,-2.);L.tegn(T_,a,.31,b,st*u,p=ud(t,t0,t0+.11),w=.018,col=col,lys=0,hoved=False,bag=False,spejl=False,flad=True)
        px,py,kk=L.k.pr(a,.31,b+.17*st*u);c=L.F['fr'].c;hp=h*st*u*kk;skriv(c,s_,px,py+hp/2,'lille',hp/cap('lille'),pn(hvidt(col,.3),1.7*lin(t,t0+.04,t0+.10)),.02)
    for n,t0,s_,st in(((9.0,56.7),48.08,'RAP',.86),((9.2,55.35),48.21,'RAP RAP',1.02),((9.75,56.45),48.38,'rap',.80),((8.75,56.0),48.55,'RAP!',.86),((11.6,55.0),48.70,'rap?',.80)): bob(BOB1,s_,n,t0,st,VARM,.115)
    bob(BOB2,'snakker om',(12.35,54.30),48.90,1.42,GUL,.11,0)
    return L
_a30=[(x,z,r,st) for x,z,r,st in _brede(40,77,1.35,5.5,1.9,.42,0)];_r30=R_(3);_br=[(i,s,_r30.uniform(-1,1),_r30.uniform(1.6,3.2),_r30.uniform(-5,5)) for i in range(5) for s in(-1,0,1)]
def s30(t):
    """Lad det brist' eller baere (igen): daemningen brister, og ænderne baerer helten paa haender"""
    q=lin(t,49.4,50.8);k=kam(t,ln(.08,-.08,q),ln(.58,.70,q),ln(-1.62,-1.46,q),ln(1.4,-1.4,q),3.4);L=ny(k,t,foto=236,st=1.);tb=49.89;e=t-tb;z=.95;ry=.010*math.sin(t*60)*lin(t,49.6,tb)*(e<0)
    for x in(-1.02,1.02): L.rum(_lige([(x,0,z),(x,1.02,z)],d=.04),.024,VARM,.9)
    for i,s,vr,vf,sp in _br:   # planker af lys
        y0=.12+i*.19;L0=.64;xc=s*.66
        if e<0: P=_lige([(xc-L0/2+ry,y0+ry*vr,z),(xc+L0/2+ry,y0+ry*vr+.01*vr,z)],d=.04);L.rum(P,.022,GUL,1.05*lin(t,49.46,49.6))
        else:
            a=sp*e;X=xc*(1+.9*e)+.6*vr*e;Y=y0+(1.1+.5*vr)*e-3.4*e*e;Zz=z-vf*e*.75;c,d=math.cos(a)*L0/2,math.sin(a)*L0/2
            if Zz>-1.2 and e<.75: L.rum(_lige([(X-c,Y-d,Zz),(X+c,Y+d,Zz)],d=.04),.022,GUL,1.1*(1-e/.75))
    if e<0:   # revner
        for j in range(5): g=lin(t,49.62+.04*j,49.80+.04*j);x0=-.6+.30*j;P=_glat([(x0,.06,z-.01),(x0+.05,.28,z-.01),(x0-.04,.46,z-.01),(x0+.07,.68,z-.01),(x0+.0,.90,z-.01)],7);n=int(len(P)*g);(L.rum(P[:n],.010,HVID,1.4) if n>3 else None)
        tekst3(L,'DÆMNING',0,1.06,z,.06,'lille',HVID,lin(t,49.55,49.62),mel=.14)
    else: linspr(L,-.95,.95,.45,z,t,tb,120,2.7,GUL,5,.5,a=1.4);spr(L,0,.1,z,t,tb,50,2.6,HVID,6,.5,op=.8)
    ud_=ud(t,tb,50.55,2.);b=bl(t,50.08,50.33)
    for j,(x,zz,r,st) in enumerate(_a30):
        Zz=zz-(1.55+.35*math.sin(j*2.1))*ud_;X=x*(1-.25*ud_)+0;y=vug(t,j)+(.10*abs(math.sin(e*13+j))*math.exp(-e*2.5) if e>0 else 0)
        if abs(X)<.30 and -.1<Zz<.75: X+=.34*(1 if X>0 else -1)
        if Zz>-1.05: L.anden(X,Zz,st,ret=180+12*math.sin(j*3.3+t*3),y=y,g=.9+.25*slag(t,8)+.4*math.exp(-max(0,e)*4)*(e>0))
    hy=.0 if e<0 else ln(0,.44,b)+.12*math.sin(math.pi*lin(t,tb,50.1));L.anden(0,.42 if e<0 else ln(.42,.40,b),.48,ret=mod(k,0,.42),y=hy+vug(t)+.02*math.sin(t*12)*b,hero=True,g=1.15+.25*slag(t,8),glod=1-b,rot=(9*math.sin(e*15)*math.exp(-e*3) if e>0 else 0)+4*math.sin(t*8)*b,dyk=.12)
    if b>0:
        for x,zz in((-.27,.40),(.0,.36),(.27,.42)): L.anden(x,zz,.40,ret=180+x*40,y=ln(-.55,0,b)+vug(t,x),g=1.05+.2*slag(t,8))
    return L
def s31(t):
    """det vi droemmer om (igen): stjernerne samler sig til en and"""
    q=lin(t,50.5,52.3);k=kam(t,0,.55,-1.5,ln(-1.2,1.2,q),ln(9.,16.5,bl(t,50.55,51.2)));L=ny(k,t,foto=52);L.kw['stj']=1.9;kf=kam(51.5,0,.55,-1.5,0,16.5);c=ved(kf,540,770,3.4);s=1.75;fl=math.exp(-max(0,t-51.51)*4)*(t>51.51)
    P=[(c[0]+s*(x-.08),c[1]+s*(y-.38),c[2]) for x,y in STJA];n=len(P)
    for i,(x,y,z) in enumerate(P[:-1]):
        a=lin(t,50.66+.030*i,50.74+.030*i)
        if a>0: L.gnist(x,y,z,(.015+.006*(i%3))*(1+.4*slag(t,8)+.7*fl)*(1+2.2*math.exp(-max(0,t-50.70-.030*i)*9)),HVID,.62*a,bag=True)
    u=lin(t,51.02,51.50);Q=[];
    for a,b in zip(P[:-1],P[1:]): Q+=[tuple(ln(p,q_,v) for p,q_ in zip(a,b)) for v in np.linspace(.0,1,10)]
    m=int(len(Q)*u);(L.rum(np.array(Q[:m]),.0150,GUL,1.05+.9*fl) if m>3 else None);L.lampe(c[0],1.6,2.0,GUL,.8*u+1.5*fl,.8)
    x,y=STJA[2][0]-.02,STJA[2][1]-.115
    if u>.9: L.gnist(c[0]+s*(x-.0),c[1]+s*(y-.32),c[2],.016,GUL,.8,bag=True)
    q_=ved(kf,540,1072,3.4);tekst3(L,'STJERNEBILLEDET ANDEN',q_[0],q_[1],q_[2],.075,'lille',VARM,1.1*lin(t,51.30,51.44),mel=.22,spejl=False)
    L.anden(.0,.62,.50,ret=12+6*SN(t,7),y=vug(t),hero=True,g=1.1+.2*slag(t,8));flok(L,t,[(-.85,.95,20,.40),(.88,1.05,345,.40),(-1.25,2.0,15,.38),(1.3,2.2,350,.38),(-.40,2.3,5,.38),(.48,2.6,355,.38),(0.05,3.6,0,.38)],.9)
    return L
def s32(t):
    """slutkort i samme verden: hjerte, plus og taleboble af lys, og ællingerne foelger efter helten"""
    q=lin(t,51.9,54.6);k=kam(t,ln(.10,-.08,q),.62,ln(-1.62,-1.50,q),ln(1.6,-1.2,q),3.4);L=ny(k,t,foto=20);Z=2.4;fl=slag(t,6.)
    P=ved(k,205,262,Z);L.tegn(HJERTE,P[0],P[1]-.34*.40,P[2],.40*(1+.07*fl),p=lin(t,52.12,52.40),w=.040,col=ROED,a=1.25,lys=.7,bag=True)
    P=ved(k,205,490,Z);L.tegn(PLUSR,P[0],P[1],P[2],.42*(1+.05*fl),p=lin(t,52.54,52.80),w=.036,col=GUL,a=1.1,lys=.6)
    P=ved(k,205,722,Z);u=lin(t,52.94,53.18);L.tegn(BOB3,P[0]-.0,P[1]-.13,P[2],.88*(1+.04*fl),p=u,w=.019,col=VARM,a=1.1,lys=.6);tekst3(L,'rap?',P[0],P[1]+.02,P[2],.085,'lille',HVID,1.2*lin(t,53.12,53.2))
    x0=ln(-.95,.62,lin(t,51.9,54.9));L.anden(x0,.52,.52,ret=90,y=vug(t),hero=True,g=1.1+.25*fl)
    for i in range(7): x=x0-.44-.27*i+.012*math.sin(t*6+i);L.anden(x,.52+.05*math.sin(i*2.),.25,ret=90,y=vug(t,i)*.7+.012*abs(math.sin(t*7.6+i*1.1)),g=1.+.25*fl)
    L.spor([(x0-.1-.05*i,0,.52) for i in range(40)],.10,GUL,.5);flok(L,t,[(1.0,1.8,200,.38),(-1.1,2.0,160,.38),(.3,2.9,182,.38),(-.5,3.4,176,.38),(1.2,3.6,190,.38)],.8*(1-.5*lin(t,53.6,54.4)))
    return L
def ov_mave(A,B,p,t):
    k=s23.k;x,z,s=-.12,.42,.80;mv=paa(x,z,s,.46,.64,vug(t));b=bue(mv[0],mv[1],.20,.105,0,360,60);P=k.prn(np.stack([b[:,0],b[:,1],0*b[:,0]+mv[2]-.04],-1))[0];c=P.mean(0);return ov_motiv(A,B,p,P,c[0],c[1],9.,0)
def ov_skaerm(A,B,p,t): R=(415.,587.,845.,587.+430/1080*1920);r=430/1080;return ov_motiv(A,B,p,rkt(R[0],R[1],R[2]-R[0],R[3]-R[1]),R[0]/(1-r),R[1]/(1-r),2.62,0)
OVC=[(24,ov_mave,39.50,39.86),(25,lambda A,B,p,t:ov_draabe(A,B,p,540,1200),40.76,41.04),(26,lambda A,B,p,t:ov_zoom(A,B,p,540,900),42.84,43.08),(27,lambda A,B,p,t:ov_pisk(A,B,p,1,1),44.16,44.38),(28,ov_skaerm,46.22,46.48),(29,lambda A,B,p,t:ov_spiral(A,B,p,540,1000,-1.),47.20,47.46),(30,lambda A,B,p,t:ov_stang(A,B,p,1),49.44,49.68),(31,lambda A,B,p,t:ov_dyk(A,B,p),50.50,50.78),(32,lambda A,B,p,t:ov_and(A,B,p,-1),51.96,52.28),(0,lambda A,B,p,t:ov_boerste(A,B,p,-1),54.10,54.52)]

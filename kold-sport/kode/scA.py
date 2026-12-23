"""scene 0-8: pakken, de ens kort, helikopteren, taletid, klippekort, synskort, holdkort, karakterkort, proev lykken"""
from fl import *
from fl import _til,_saet,_skyg,_korn,_o1,_o4,_plus
def sl_(f,t):
    """bevaegelse i lukkertiden ud fra stillingen lige foer og lige efter"""
    a,b=f(t-LUK/2),f(t+LUK/2)
    return None if a is None or b is None else tuple(b.v-a.v)
def lf(I,k,tx,f,t,h,ly=1.,al=1.,**q):
    p=f(t)
    if p is not None: s=sl_(f,t);laeg(I,k,tx,p,h,ly,al,sl=s if s is not None and max(abs(s[0]),abs(s[1]),abs(s[2]),abs(s[3])/60,abs(s[4])/60,abs(s[5])/60)>.0012 else None,**q)
def med(k,L):
    """tryk ting fast paa et kort: L=[(tx,x,y,h,rot)] i kortpixel"""
    a=k.m[0].copy();b=np.ascontiguousarray(a[...,:3]);M=np.array([[1,0,k.mg],[0,1,k.mg],[0,0,1.]])
    for q in L: paa(b,M,*q)
    a[...,:3]=b;t=Tx(a);t.kh,t.kw,t.mg=k.kh,k.kw,k.mg
    if hasattr(k,'holo'): t.holo=k.holo
    return t
# ---------- 0-2 ----------
V0=1.30;PH_=.92
def px_(t): return V0*t if t<1.56 else V0*1.56+V0*.09*(1-math.exp(-(t-1.56)/.09))
X1=V0*1.56+V0*.09;XB=V0*1.56+.315+.138
GP=[(-.325,.205),(.325,.205),(0,.205),(-.325,-.235),(.325,-.235),(-.325,-.675),(0,-.675),(.325,-.675)];GT=[1.93,1.97,2.06,2.13,2.20,2.28,2.36,2.45];GF=[2.82,2.86,3.06,3.10,3.19,3.23,3.36,3.40]
@functools.lru_cache(None)
def klodsdele(): return riv(klods(),(-.1,.40),(1.1,.55),4,18,14)
@functools.lru_cache(None)
def heli_fuld(): return med(heli_kort(),[(som(heli()),500,526,640),(som(rotor(0)),500,526-640*.038,640*1.06,20)])
def _hero(t):
    w=lin(t,2.6,3.0);p=fald(t,2.56,X1,-.23,-2.)
    if p is None: return None
    P=p[0];th=180*eio(lin(t,4.48,4.72));P.v[2]+=.012+.30*math.sin(math.radians(th));P.v[4]+=2.6*w*math.sin(t*2.5);P.v[5]+=5.*w*math.sin(t*3.1)*(1-lin(t,4.3,4.5))+th;P.v[3]*=1-lin(t,4.4,4.7);return P
def v0(t):
    lead=.20*eio(lin(t,.85,1.42))*(1-eio(lin(t,1.60,2.0)));cx=px_(t)+lead+.02*max(0,t-2.);y=key(t,(3.75,0.),(4.60,-.07));z=key(t,(3.60,1.4),(4.62,1.0),(5.5,1.0),(6.2,.985));S=[(1.46,.9),(1.565,1.7),(2.56,1.2),(3.36,.5),(4.72,.5),(5.43,1.0)]+[(q,.22) for q in GT+GF];k=cam(t,cx,y,z,87,S=S,dr=0.,uro=1. if t>1.6 else .6);fa=V0 if t<1.56 else V0*math.exp(-(t-1.56)/.09);I=isen(k,t,bob=26,slor=fa*LUK*k.maal(0,0,0))
    if t<1.70 or t>54: P=lambda q:Pose(px_(q),-.225,.03,-3+1.6*math.sin(q*3.),1.2*math.sin(q*2.3),2.2*math.sin(q*3.1))
    if t<2.15:                                                                                     # klodsen
        if t<1.56:
            p=fald(t,1.46,XB,-.12,2,z0=1.0,dr=10,vip=8)
            if p: laeg(I,k,klods(),p[0],1.15,.95,sl=p[1],glans=.10);stoev(I,k,t,1.46,XB,-.65,70,3,.9,.12,.8,None,.0026)
        else:
            A,B=klodsdele();u=ud_(t-1.56,.20);lf(I,k,A,lambda q:Pose(XB+1.25*ud_(q-1.56,.20),-.12+.30*ud_(q-1.56,.2),.10*math.sin(min(1,(q-1.56)/.3)*3.14),2-70*ud_(q-1.56,.25)),t,1.15,.95,glans=.1);lf(I,k,B,lambda q:Pose(XB+1.05*ud_(q-1.56,.20),-.12-.35*ud_(q-1.56,.2),.05,2+55*ud_(q-1.56,.25)),t,1.15,.95,glans=.1);stoev(I,k,t,1.56,XB-.13,-.15,240,8,1.8,.20,1.3,(1.4,.0),.0034)
    if t<1.56: p=P(t);laeg(I,k,pakke(),p,PH_,1.05,sl=(V0*LUK*.12,0,0,0,0,0),ns=2,glans=.55)
    elif t<2.2:
        T_,B_=pakke_revet();lf(I,k,B_,lambda q:Pose(px_(t)+.04*lin(q,1.56,1.7),-.225-2.3*max(0,q-1.66)**1.35*1.5,.03,-3-16*lin(q,1.6,2.1)),t,PH_,1.05,glans=.55);lf(I,k,T_,lambda q:Pose(px_(t)+.75*(q-1.56),-.225+1.35*(q-1.56),.05+1.1*(q-1.56),-3+150*(q-1.56),60*(q-1.56)),t,PH_,1.05,glans=.55)
    if 1.55<t<4.25:
        for i,((gx,gy),T,F) in enumerate(zip(GP,GT,GF)):
            s=1 if i%2 else -1;e=((i*37)%11-5)*.6
            def f(q,i=i,gx=gx,gy=gy,T=T,F=F,s=s,e=e):
                u=(q-T+.34)/.34
                if u<0: return None
                if u<1: a=eo(u,2);return Pose(X1+gx*a,.12+(gy-.12)*a,.62*math.sin(math.pi*u**.8)+.01,e+s*230*(1-u),s*150*(1-u),90*(1-u))
                th=180*eio(lin(q,F,F+.17));d=max(0,q-3.75-.012*i);n=math.hypot(gx,gy+.23)+.01;v=1.1*d+13*d*d;return Pose(X1+gx+gx/n*v+.2*d,gy+(gy+.23)/n*v,.012*math.exp(-(q-T)/.05)+.13*math.sin(math.radians(th))+1.6*d,e+s*420*d,s*160*d,th+120*d)
            if t<3.75+.40: lf(I,k,alm(i),f,t,.405,.82,bag=alm(i,True),glans=.12)
    p=_hero(t)
    if p is not None and t<4.72: s=sl_(_hero,t);laeg(I,k,helt(),p,.72,1.06,bag=heli_fuld(),sl=s if t<2.57 or t>4.45 else None,glans=.34,holo=1.35);[stoev(I,k,t,2.56,X1+a,-.23+b,60,5+j,1.1,.12,.8,None,.0028) for j,(a,b) in enumerate(((0,.36),(0,-.36),(-.26,0),(.26,0)))]
    if t>=4.72:
        laeg(I,k,heli_kort(),Pose(X1,-.23,.012,0),.72,1.0,glans=.2);[stoev(I,k,t,q,X1,-.2,70,int(q*50),2.6,.30,.35,None,.0022,liv=.5) for q in np.arange(4.95,6.2,.11)]
        def h_(q): return Pose(X1+.03*math.sin(q*3.7)*lin(q,5.1,5.6),key(q,(5.0,-.1405),(5.5,-.16),(6.05,-.07)),key(q,(4.98,.016),(5.43,.33),(5.92,.42),(6.24,.88)),(5*math.sin(q*4.1)+4)*lin(q,5.05,5.5),4*math.sin(q*3)*lin(q,5.1,5.4),6*math.sin(q*2.6)*lin(q,5.1,5.4))
        g=20+900*max(0,t-4.80)**2*(1 if t<5.3 else 0)+(225+900*(t-5.3) if t>=5.3 else 0);sl=0 if t<4.86 else .5 if t<5.05 else 1.;hp=h_(t);lf(I,k,som(heli()),h_,t,.329,1.15,glans=0,holo=0,skyg=.85);r=Pose(hp.v[0],hp.v[1]+.329*.038,hp.v[2]+.02,g,hp.v[4],hp.v[5]);laeg(I,k,som(rotor(sl)),r,.329*1.06,1.2,glans=0,holo=0,skyg=.35)
    return I
# ---------- 3: taletidskort ----------
BO=[(6.36,-.30,.13,.19,'BLA',7.70),(6.56,.27,.20,.20,'...',7.84),(6.79,-.05,.26,.21,'BLA BLA',7.97),(7.04,.34,.00,.16,'BLA',8.10),(7.18,-.33,-.05,.15,'...',8.24)]
def v3(t):
    S=[(6.30,.7),(7.04,1.1)]+[(q[5],.35) for q in BO];k=cam(t,0,0,1.4,86.5,S=S,dr=.045,t0=7.4);I=isen(k,t,ox=.7,bob=30);h=.60;smaek(I,k,taletid(),t,6.30,0,-.37,h,-3,1.03,glans=.32,dx=-.5,dr=-30)
    if t>=6.30:
        p=fald(t,6.30,0,-.37,-3)[0];M=kM(k,p,h,taletid());u=lin(t,7.04,7.50);n=int(round(6*u))
        paa(I,M,skrabefelt(n),830,425,240,sx=.905)
        if 6.95<t<7.68:
            X=350+960*u;Y=425+(95 if int(u*54)%2 else -95)*(1 if 0<u<1 else 0);P=M@np.array([X,Y,1.]);P=P[:2]/P[2];x,y=k.C[0]+(P[0]-W/2)/k.maal(0,0,0),k.C[1]+(H/2-P[1])/k.maal(0,0,0)+.03;q=lin(t,6.95,7.04);r=lin(t,7.54,7.66);x+=.5*(1-q)+.7*r*r;y+=.2*(1-q);puck(I,k,x,y,.072,40+t*200,.02+.25*(1-q),1.25,'BOC',(.02,.06) if 0<u<1 else (0.,0.))
            if 0<u<1: stoev(I,k,t,t-.04,x-.03,y-.02,26,int(t*300)%997,.5,.03,.5,None,.0022)
    for i,(T,x,y,s,tx,Pp) in enumerate(BO):
        if t<T-.02 or t>Pp+.8: continue
        if t<Pp:
            q=back(lin(t,T-.02,T+.14),2.2);b=som(boble(520 if len(tx)<4 else 640,330,tx));laeg(I,k,b,Pose(x+.008*math.sin(t*3+i),y+.010*math.sin(t*2.3+i*2),.07+.02*math.sin(t*2+i),(4 if i%2 else -4)+2*math.sin(t*2.7+i)),s*1.35*max(.02,q),1.0,glans=0,holo=0,skyg=.5)
        else:
            d=t-Pp;a=1-lin(d,0,.07)
            if a>0: laeg(I,k,som(boble(520 if len(tx)<4 else 640,330,tx)),Pose(x,y,.08,0),s*1.35*(1+2.2*d),1.2,a,glans=0,holo=0,skyg=0)
            stoev(I,k,t,Pp,x,y,90,70+i,1.6,.06,.9,None,.0036);z=.35*max(0,1-(d/.20)**2);laeg(I,k,notering(),Pose(x,y-.02,z+.01,-14+10*i%23,0,0),.17,1.2,min(1,d/.05),glans=0,holo=0,skyg=.6)
    return I
# ---------- 4: klippekort ----------
KT=[8.784,8.904,9.024,9.184,9.664,9.984]
def v4(t):
    S=[(q,.30) for q in KT]+[(9.184,1.1),(9.984,.9)];k=cam(t,.03,0,1.38,86.5,S=S,dr=.035,t0=9.4);I=isen(k,t,ox=1.6,bob=30);h=1.12;po=Pose(.02,-.265,.012,2.5);K_=klippekort();laeg(I,k,K_,po,h,1.02,glans=.22);M=kM(k,po,h,K_)
    for i,T in enumerate(KT):
        if t>=T:
            y=287+i*196;paa(I,M,skive(256),88,y,112,0,(.010,.013,.018));paa(I,M,ring(.10,256),88,y,118,0,(.70,.74,.78),.8);stoev(I,k,t,T,k.C[0]-.34,-.265+h*(.5-y/1400),26,i+3,.6,.02,.7,None,.0036)
    for T,tx,y,r,b in((9.184,'KONTROLLERET',1122,-5,600),(9.984,'COMFORT  ✓',1262,3,560)):
        d=t-T
        if d>-.12: q=lin(d,-.12,0);s=1+1.3*(1-q*q);paa(I,M,stempel(tx.replace('  ✓',' OK')),500,y,150*s,r,None,(q*.7)**2 if d<0 else 1.)
        if 0<=d<.5: stoev(I,k,t,T,.05,-.265+h*(.5-y/1400),50,int(T*9),.8,.15,.5,None,.0022)
    # tangen
    i=max(0,min(5,sum(t>=q+.045 for q in KT)));T=KT[i];a=KT[i-1] if i else 8.45;u=lin(t,max(a+.045,T-.16),T-.02);u=u*u*(3-2*u);y0=(287+(i-1)*196) if i else 60;Y=y0+(287+i*196-y0)*u;ud=.75*lin(t,10.03,10.22)**2+.5*(1-lin(t,8.52,8.74));lk=min(abs(t-q) for q in KT);kl=1-.20*math.exp(-(lk/.022)**2);w=.36;x=k.C[0]*0+.02-h*820/1400*.5-w*.5+.075-ud;tx=tang();xx,yy=x,-.265+h*(.5-Y/1400);laeg(I,k,tx,Pose(xx,yy,.03,0,math.degrees(math.acos(kl)),0),w*400/480,1.05,glans=0,holo=0,skyg=.8,sl=(0,0 if u in(0,1) else -.02,0,0,0,0));return I
# ---------- 5: synskort ----------
SY=[([0,1,2],300,125,0),([3,4],520,215,0),([5,6,7],735,140,0),([8,9,10],945,185,0)]
def v5(t):
    S=[(11.304,.9),(12.124,.9)];z=key(t,(10.2,1.36),(11.25,1.34),(11.42,1.26),(12.9,1.22));k=cam(t,0,key(t,(10.2,.0),(11.4,.06),(12.9,.05)),z,88.5,S=S,dr=0.);I=np.zeros((H,W,3),np.float32)+.02;po=Pose(0,0,0,-.8);T_=synstavle();h=1.92;laeg(I,k,T_,po,h,.80,glans=.0,skyg=0);M=kM(k,po,h,T_);sv=(.012,.014,.018)
    for ix,y,s,xm in SY:
        L=[(O[5][i][0],O[5][i][1]) for i in ix];T=[ordtx(q[0]) for q in L];b=sum(q.br for q in T)+.34*(len(T)-1);s=min(s,850/b);g=.34*s;b*=s;x=600-b/2
        for tx,(q,T0) in zip(T,L):
            w=tx.br*s;d=t-T0;a=.13 if d<-.03 else 1.;e=1+.16*math.exp(-max(0,d)/.05) if d>=-.03 else 1.;paa(I,M,tx,x+w/2,y,s*e,0,sv if q!="LI'" else (.0,.06,.75),.93*a)
            if q=='SE' and d>=0: u=eo(lin(d,0,.18));paa(I,M,firkant(400,24,0,12),x+w/2,y+s*.72,20,0,(.0,.075,.95),u,sx=w/400*20/24*1.2)
            x+=w+g
    d=t-12.124                                                                                    # tommelen ned
    if d>-.14: q=lin(d,-.14,0);p=Pose(-.335,-.585,.02+.7*(1-q*q),-9+30*(1-q));laeg(I,k,tommel(),p,.30,.85,min(1,q*2),glans=.2,holo=0,skyg=.7);stoev(I,k,t,12.124,-.335,-.585,60,4,.9,.12,.6,None,.0022)
    s=key(t,(10.2,11.),(11.12,8.5),(11.30,0.)) if t<11.30 else 2.2*math.exp(-(t-11.30)/.05)*abs(math.cos((t-11.3)*40))
    if s>.4: q=cv2.resize(I,(W//2,H//2),interpolation=cv2.INTER_AREA);I=cv2.resize(cv2.GaussianBlur(q,(0,0),s/2),(W,H),interpolation=cv2.INTER_LINEAR)
    return I*1.02
# ---------- 6: holdkort, HOLDSPORT -> KOLD SPORT ----------
def ordstykker(I,t,y,h):
    """HOLDSPORT -> KOLD SPORT: H slaas ud af et frossent K"""
    n='sofia';cp=cap(n);px=h/cp;f_=min(1.,985/(bred('KOLD',n,px)+.27*h+bred('SPORT',n,px)));h*=f_;px*=f_;g=.27*h;B=lambda s:bred(s,n,px);tot=B('KOLD')+g+B('SPORT');x0=540-tot/2;xo=x0+B('KO')-B('O');Tk,Ts=14.211,14.411;T0=13.431;D=[]
    def nor(c): return (.86,.90,.94) if c is None else c
    is2=(.0,.085,.95);q=lin(t,Ts-.05,Ts+.02);sg=g*back(q,2.4) if q<1 else g+.10*g*math.exp(-(t-Ts)/.06)*math.cos((t-Ts)*40)
    def ch(s,x,T,f,dx=0,dy=0,rot=0.,al=1.,z=0.):
        tx=bogstav(s);k=h/tx.cap*(1+z);X,Y=x+B(s)/2+dx,y+dy;ss=slor2(tx,max(1.,(5+z*26)/4/k));u=.8*al;c,q_=math.cos(rot)*k*4,math.sin(rot)*k*4;ss.paa(I,np.array([[c,-q_,X+5+z*150-c*ss.cx+q_*ss.cy],[q_,c,Y+8+z*200-q_*ss.cx-c*ss.cy],[0,0,1.]]),None,u/(1+z*1.5),'skygge')
        sd=[v*.30 for v in f]
        for j in range(max(2,int(h*.03)),0,-1): _saet(I,tx,X+j*.55,Y+j*.95,k,sd,al,rot)
        _saet(I,tx,X,Y,k,f,al,rot)
    if t<T0-.14: return
    fv=lambda i:tuple(mix(a,b,lin(t,Tk+.02+.035*i,Tk+.10+.035*i)) for a,b in zip((.86,.90,.94),is2))
    d=t-T0;z=0.;a=1.
    if d<0: q=(d+.14)/.14;z=(1-q*q)*.62;a=min(1,q*2.6)
    m=540+(x0+(tot-g)/2-540)*0;c0=x0+(tot-g)/2
    def sk(x): return c0+(x-c0)*(1+z)
    xs=xo
    for i,s in enumerate('OLD'): ch(s,sk(xs),T0,fv(i+1),al=a,z=z);xs+=B(s)
    xs2=xs
    for i,s in enumerate('SPORT'): ch(s,sk(xs2)+(sg if t>Ts-.05 else 0),T0,fv(i+4),al=a,z=z);xs2+=B(s)
    if t<Tk: ch('H',sk(xo-B('H')),T0,(.86,.90,.94),al=a,z=z)
    else: e=t-Tk;ch('H',xo-B('H')-1500*e,T0,(.86,.90,.94),0,-520*e+2600*e*e,-9*e,max(0,1-e*2.6),e*.6)
    e=t-Tk
    if e>-.15: q=lin(e,-.15,0);z2=(1-q*q)*1.5;ch('K',x0,Tk,is2,dx=0,dy=-60*(1-q),rot=-.35*(1-q),al=min(1,q*2.),z=z2+(.05*math.exp(-e/.05)*math.cos(e*36) if e>=0 else 0))
def v6(t):
    S=[(13.05,.6),(13.431,1.2),(14.211,1.9),(14.411,1.)];k=cam(t,0,0,1.4,86.5,S=S,dr=.05,t0=13.7);I=isen(k,t,ox=2.3,bob=30);smaek(I,k,holdkort(),t,13.05,0,-.36,.70,2,1.02,glans=.34,dx=.4,dr=26);e=lin(t,14.211,14.40)
    if e>0: I=I*(1+(np.float32([.52,.80,1.22])-1)*e*.75);stoev(I,k,t,14.211,-.33,.52,260,9,1.6,.10,1.1,None,.0036);P=k.pkt(-.02,-.47,0);I=frost(I,.66*eo(e)+.16*lin(t,14.4,14.8),5,.86,[(P[0],P[1],330)])
    return I
def t6(I,t):
    tb(I,t,12.94,14.60,[(O[6][:3],205,80)] if t<13.88 else [([q+(((.0,.06,.62),) if t>14.24 else ()) for q in O[6][4:6]],205,80)]);ordstykker(I,t,400,232)
# ---------- 7: karakterkort -> liga ----------
def v7(t):
    S=[(14.88,.5),(15.054,1.3),(15.66,.5),(16.094,.7),(16.354,1.2)];k=cam(t,0,0,1.4,86.5,S=S,dr=.05,t0=15.7);I=isen(k,t,ox=3.1,bob=30);h=1.02
    def f(q): p=fald(q,14.72,0,-.265,0);P=p[0] if p else None;th=180*eio(lin(q,15.44,15.66));P.v[2]+=.012+.36*math.sin(math.radians(th));P.v[5]+=th+3*math.sin(q*3);P.v[4]+=2*math.sin(q*2.3);return P
    P=f(t) if t>14.53 else None
    if P is None: return I
    th=180*eio(lin(t,15.44,15.66));lf(I,k,rating(),f,t,h,1.05,bag=liga(),glans=.36,holo=1.1)
    if th<88:
        M=kM(k,P,h,rating());n=int(round(99*lin(t,14.80,15.054)**.7));e=1+.45*math.exp(-max(0,t-15.054)/.07)*(t>=15.054);paa(I,M,ordtx(f'{n:02d}','archivo'),205,255,118*e,0,(.92,.96,1.),1.)
    for T,x in((15.054,0),(16.354,0)):
        for sx in(-1,1): stoev(I,k,t,T,x+sx*.33,-.02,90,int(T*7+sx),1.6,.05,1.4,(sx*.6,.5),.0034)
    if th>=179.9:
        q=max(math.exp(-(t-16.094)/.10)*.6 if t>=16.094 else 0,math.exp(-(t-16.354)/.14) if t>=16.354 else 0)
        if q>.02: P.v[5]-=180;M=kM(k,P,h,liga());paa(I,M,firkant(780,110,0,4),500,417,110*(1+.10*q),0,(.75,.88,1.),.75*q)
    return I
# ---------- 8: proev lykken ----------
CT=[16.60,17.104,17.424,17.674,17.974,18.115,18.254]
def _bilx(t):
    i=sum(t>=q for q in CT)-1;i=max(0,min(6,i));x=(i-3)*.42;z=0.
    if i<6:
        q=lin(t,CT[i+1]-.17,CT[i+1]);x+=.42*q;z=.13*math.sin(math.pi*q)
    return x,z
def v8(t):
    S=[(q,.45) for q in CT[1:]]+[(17.674,1.2),(17.974,.8),(18.254,1.2),(18.70,1.2)];cx=sum(_bilx(t+j*.05)[0] for j in range(-3,6))/9;k=cam(t,cx,0,1.4,86.5,S=S,dr=0.);v=(sum(_bilx(t+j*.05+.02)[0] for j in range(-3,6))/9-cx)/.02;I=isen(k,t,ox=.4,bob=30,slor=abs(v)*LUK*k.maal(0,0,0));bh=.42*480/330;yb=-.315;laeg(I,k,braet(),Pose(0,yb,.008,0),bh,.98,glans=.10,sl=(-v*LUK*.8,0,0,0,0,0) if abs(v)>.3 else None,ns=int(min(14,2+abs(v)*5)))
    def f(q): x,z=_bilx(q);return Pose(x,-.345,.02+z,-10*math.sin(z*20))
    for i,T in enumerate(CT[1:]): stoev(I,k,t,T,(i+1-3)*.42,-.43,60,i,.9,.10,.7,None,.0026)
    if t>=17.674: M=kM(k,Pose(0,yb,.008,0),bh,braet());d=t-17.674;[paa(I,M,firkant(14,210,0,2),3*330+95+j*36+(j-2)*700*d,225-(400*d-1500*d*d),210,(j-2)*220*d+3,(.7,.75,.8),max(0,1-d*2.2)) for j in range(5) if d<.5]
    lf(I,k,som(racertx()),f,t,.25,1.1,glans=0,holo=0,skyg=.8);smaek(I,k,lykke(),t,18.70,1.26,-.32,.60,-4,1.04,glans=.30,bag=lykke_bag(),dr=40,vip=30);return I

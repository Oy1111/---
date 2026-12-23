"""scene 17-23: hadekort, froesport, haevekort, taktik og roedt kort, groen Ford, bladrebog, landkort, og alle kort tilbage i pakken"""
from scB import *
from scB import _til,_saet,_skyg,_korn,_o1,_o4,_plus,_g
def tilbil(tx,g=1.):
    a=tx.m[0];m=getattr(tx,'mg',0);a=a[m:a.shape[0]-m,m:a.shape[1]-m] if m else a;b=np.dstack([np.clip(np.power(np.clip(a[...,:3]/np.maximum(a[...,3:],1e-3),0,1),1/2.2)*g,0,1)*a[...,3:],a[...,3:]]);return skia.Image.fromarray(np.ascontiguousarray((b*255).astype(np.uint8)),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType).withDefaultMipmaps()
SQ=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
@functools.lru_cache(1)
def sedbil(): return tilbil(seddel())
# ---------- 17: hadekortet rives ----------
@functools.lru_cache(1)
def haddele(): A,B=riv(hadekort(),(.53,-.05),(.46,1.05),6,16,13);return [riv(A,(-.1,.44),(1.1,.56),7,14,12),riv(B,(-.1,.55),(1.1,.46),8,14,12)],(A,B)
def v17(t):
    S=[(42.635,1.7),(43.194,1.3),(43.614,1.7)];k=cam(t,0,0,1.4,86.5,S=S,dr=.05,t0=43.2);I=isen(k,t,ox=1.45,bob=30);h=.66;y=-.30;T1,T2,T3=42.635,43.194,43.614
    if t<T1: laeg(I,k,hadekort(),Pose(0,y,.012,-3),h,1.0,glans=.25);return I
    Q,(A,B)=haddele()
    if t<T2:
        for g,s in((A,1),(B,-1)): lf(I,k,g,lambda q,s=s:Pose(s*.055*ud_(q-T1,.05)+s*.02*(q-T1),y+s*.02*ud_(q-T1,.06),.03+.10*math.exp(-(q-T1)/.08),-3-s*7*ud_(q-T1,.06)),t,h,1.02,glans=.25)
        stoev(I,k,t,T1,0,y,160,5,1.1,.05,1.,None,.003)
    elif t<T3+.5:
        for a,s in enumerate((1,-1)):
            for b,g in enumerate(Q[a]):
                v=1 if b==0 else -1
                def f(q,s=s,v=v,a=a,b=b): u=ud_(q-T2,.06);w_=max(0,q-T3);return Pose(s*(.055+.02+.075*u+2.6*w_),y+s*.02+v*(.085*u+1.9*w_)-.05*u,.03+.12*math.exp(-(q-T2)/.08)+1.0*w_,-3-s*7-s*v*13*u-s*v*300*w_,s*260*w_,v*200*w_)
                lf(I,k,g,f,t,h,1.02,glans=.25)
        stoev(I,k,t,T2,0,y,180,6,1.2,.2,1.1,None,.003)
    smaek(I,k,helt('koldt',fw=1010,fy=760),t,T3,0,-.29,1.02,2,1.05,glans=.35,holo=1.3,z0=.9,stoev_=2.);return I
# ---------- 18: froesport ----------
FX=.80;FL=[44.514,44.80,45.05];FA=[44.27,44.57,44.85]
def _froe(t):
    i=sum(t>=q for q in FL);u=lin(t,FA[i],FL[i]) if i<3 else 0;return i*FX+FX*u,u
def v18(t):
    cx=sum(_froe(t+j*.035)[0] for j in range(-5,9))/14;v=(sum(_froe(t+.02+j*.035)[0] for j in range(-5,9))/14-cx)/.02;S=[(q,1.) for q in FL]+[(44.27,.4)];k=cam(t,cx,0,1.4,86.5,S=S,dr=.0);px=k.maal(0,0,0);I=isen(k,t,ox=.15,bob=30,slor=abs(v)*LUK*px*.8);h=.94;y=-.30
    for i in range(4):
        if abs(i*FX-cx)<1.0: laeg(I,k,froekort(i%3,True),Pose(i*FX,y,.012,(2,-3,3,-2)[i]),h,1.0,glans=.24,sl=(-v*LUK*.8,0,0,0,0,0) if abs(v)>.3 else None,ns=int(np.clip(abs(v)*LUK*px/6+1,1,10)))
    x,u=_froe(t);sn=math.sin(math.pi*u);hf=1000*1.18/1400*h*.86;yf=y+(700-520)/1400*h
    def f(q): x,u=_froe(q);sn=math.sin(math.pi*u);i=sum(q>=z for z in FL);ro=(-18,-60,-70,-14)[min(3,i)];ro=mix(ro,-90,min(1,sn*2.2));return Pose(x,yf-.02,.02+.42*sn,ro,0,0,px=0,py=.13)
    lf(I,k,som(froe(1 if .10<u<.86 else 0)),f,t,hf*(1+.05*math.exp(-min(abs(t-q) for q in FL)/.05)),1.08,glans=0,holo=0,skyg=.8)
    for i,T in enumerate(FL): stoev(I,k,t,T,(i+1)*FX,yf-.02,110,i+4,1.3,.10,.9,None,.003)
    if t>45.08: q=back(lin(t,45.08,45.22),2.);laeg(I,k,som(boble(640,330,'KVÆK')),Pose(3*FX+.20,yf+.33,.10,4+2*math.sin(t*6)),.30*max(.02,q),1.,glans=0,holo=0,skyg=.5)
    return I
# ---------- 19: haevekort ----------
_sr=np.random.default_rng(17);NS=64;SB=[(45.76+1.02*(i/NS)**.8,_sr.normal(0,.27),-.42+_sr.normal(0,.20)+.42*(i/NS)**2*_sr.random(),_sr.uniform(-180,180),_sr.normal(0,1),_sr.normal(0,1)) for i in range(NS)]
def v19(t):
    S=[(45.60,.5),(45.794,1.1),(46.474,.9),(46.754,.9)];k=cam(t,0,0,1.4,86.5,S=S,dr=.05,t0=46.2);I=isen(k,t,ox=2.45,bob=30);h=.58;y=.005;w=h*1.5;laeg(I,k,automat(),Pose(0,y,.02,0),h,1.05,glans=.0,skyg=.9)
    u=lin(t,45.40,45.70);kx,ky=(1120-750)/1000*h,y+(500-190)/1000*h
    if u<1: hh=.30;M=kM(k,Pose(0,y,.02,0),h,automat());yy=mix(ky+.42,ky-.02,u*u);laeg(I,k,haevekort(),Pose(kx,yy,.06,90),hh,1.05,min(1,(1-u)*8),glans=.3)
    s=Sk();c=s.c;im=sedbil();sh=.245;sw=sh*SEW/SEH;sy=y+(500-783)/1000*h;m=skia.Paint(AntiAlias=True)
    for i,(T,x1,y1,r1,a,b) in enumerate(SB):
        if t<T: continue
        n=3 if t<T+.40 else 1
        for g in range(n):
            q=lin(t+(g/n-.5)*LUK*(n>1),T,T+.40);e=eo(q,2);x=mix((a*.05),x1,e);yy=mix(sy,y1,e);z=.50*math.sin(math.pi*q**.7)*(1 if q<1 else 0)+.004;ro=math.radians(mix(0,r1,e));vx=(1-q)*a*2.4;vy=(1-q)*b*2.4;X,Y=np.meshgrid([-sw/2,sw/2],[sh/2,-sh/2]);P=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1);cx_,sx_=math.cos(vx),math.sin(vx);cy_,sy_=math.cos(vy),math.sin(vy);R=np.array([[math.cos(ro),-math.sin(ro),0],[math.sin(ro),math.cos(ro),0],[0,0,1]])@np.array([[1,0,0],[0,cx_,-sx_],[0,sx_,cx_]])@np.array([[cy_,0,sy_],[0,1,0],[-sy_,0,cy_]]);P=P@R.T+[x,yy,z]
            if g==0:
                Z=P.copy();Z[:,0]+=.40*Z[:,2]+.008;Z[:,1]-=.60*Z[:,2]+.012;Z[:,2]=0;qd=skaerm(k,Z);p=skia.Path();p.addPoly([skia.Point(float(qd[o,0]),float(qd[o,1])) for o in(0,1,3,2)],True);pp=P_((0,0,0),.38);pp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,4+z*30));c.drawPath(p,pp)
            qd=skaerm(k,P);mt=skia.Matrix();mt.setPolyToPoly([skia.Point(0,0),skia.Point(100,0),skia.Point(0,100),skia.Point(100,100)],[skia.Point(float(v[0]),float(v[1])) for v in qd]);c.save();c.concat(mt);m.setAlphaf(1. if n==1 else 1/(g+1));c.drawImageRect(im,skia.Rect.MakeWH(100,100),SQ,m);nl=R[:,2];ly=.50+.50*abs(nl[2]);rekt(c,0,0,100,100,(0,.02,.06),(1-ly)*(1. if n==1 else .4));c.restore()
    s.ud(I,1.0);return I
# ---------- 20: taktik og roedt kort ----------
XO=[(-.24,.10,200),(.24,.06,340),(-.27,-.42,130),(.26,-.50,40),(.02,-.66,90)]
def v20(t):
    TT=47.594;S=[(46.90,.5),(47.594,1.9),(47.994,1.),(48.214,1.9)];k=cam(t,0,0,1.4,86.5,S=S,dr=.05,t0=47.5);I=np.zeros((H,W,3),np.float32)
    if t<48.36: I=isen(k,t,ox=.85,bob=30);h=1.16;y=-.275;laeg(I,k,taktik(),Pose(0,y,.012,1),h,1.0,glans=.22)
    bx,by=.0,-.26
    if t<48.30:
        s=Sk()                                                                                      # tuschpile
        for i,(x,yy,_) in enumerate(XO):
            T=[46.914,47.114,47.274,47.314,47.474][i];q=lin(t,T,T+.22)*(1-lin(t,TT,TT+.08))
            if q>0: a,b=k.pkt(x,yy,.012),k.pkt(mix(x,bx,.62),mix(yy,by,.62),.012);e=(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q);lin_(s.c,*a,*e,(.05,.06,.08),13,.9,True,None);an=math.atan2(b[1]-a[1],b[0]-a[0]);[lin_(s.c,*e,e[0]-46*math.cos(an+o),e[1]-46*math.sin(an+o),(.05,.06,.08),13,.9,True) for o in(.55,-.55)]
        s.ud(I)
        for i,(x,yy,r0) in enumerate(XO):
            T=[46.914,47.114,47.274,47.314,47.474][i];n=math.hypot(x-bx,yy-by);dx,dy=(x-bx)/n,(yy-by)/n
            def f(q,i=i,x=x,yy=yy,T=T,n=n,dx=dx,dy=dy):
                p=fald(q,T,x,yy,(12,-9,8,-14,5)[i],z0=.7)
                if p is None: return None
                P=p[0];u=lin(q,TT-.17,TT);P.v[0]=mix(x,bx+dx*.20,u*u);P.v[1]=mix(yy,by+dy*.20,u*u);d=max(0,q-TT)
                if d>0: P.v[0]+=dx*3.4*ud_(d,.28)*.75;P.v[1]+=dy*3.4*ud_(d,.28)*.75+.1*d;P.v[2]+=.9*d*(1-d);P.v[3]+=(1 if i%2 else -1)*560*d;P.v[4]+=300*d
                return P
            lf(I,k,som(kryds()),f,t,.185,1.,glans=0,holo=0,skyg=.5)
        e=math.exp(-max(0,t-TT)/.09)*(t>=TT);laeg(I,k,som(brikrund()),Pose(bx,by,.02+.03*e,0),.33*(1+.16*e),1.08,glans=.25,holo=0,skyg=.85)
        if t>=TT:
            d=t-TT;[ring(.05).paa(I,k.plan(.02)@pl(ring(.05),bx,by,2*(.18+1.7*d)*ring(.05).h/(2*ring(.05).r)),(.0,.10,1.),max(0,.95-d*2.4))];stoev(I,k,t,TT,bx,by,260,31,2.1,.14,1.4,None,.0036)
    # dommerens arm med det roede kort
    if t>47.74:
        u=back(lin(t,47.76,47.96),1.4) if t<47.96 else 1.;q=eio(lin(t,48.09,48.214));f=lambda z:Pose(.16,-1.75+1.05*(back(lin(z,47.76,47.96),1.4) if z<47.96 else 1.)-.9*eio(lin(z,48.12,48.32)),.18,8,0,0)
        g=lambda z:Pose(mix(.10,0,eio(lin(z,48.09,48.214))),mix(-1.10+1.05*(back(lin(z,47.76,47.96),1.4) if z<47.96 else 1.),0,eio(lin(z,48.09,48.214))),mix(.20,.62,eio(lin(z,48.09,48.214))),mix(8,0,eio(lin(z,48.09,48.214))))
        if t<48.35: lf(I,k,roedt(),g,t,mix(.70,1.55,q),1.15,glans=.30,skyg=.8);lf(I,k,dommer(),f,t,1.30,1.05,glans=0,holo=0,skyg=.8)
        if t>=48.214: P=Pose(0,0,.62,0);laeg(I,k,roedt(True),P,1.55*(1+.03*math.exp(-(t-48.214)/.06)),1.15,glans=.34,skyg=0)
    return I
# ---------- 21: groen Ford ----------
def v21(t):
    S=[(49.034,1.3),(49.874,.8),(50.354,1.4)];k=cam(t,0,0,1.4,86.5,S=S,dr=.05,t0=49.7);I=isen(k,t,ox=1.05,bob=30);h=1.08;y=-.285;K_=ford_kort();laeg(I,k,K_,Pose(0,y,.012,-1.5),h,.98,glans=.22);bl=int(t*7.4)%2
    def f(q):
        u=lin(q,49.70,50.354);e=1-(1-u)**2.1;d=q-50.354;ni=2.4*math.exp(-abs(d)/.09)*(1 if d<0 else math.cos(d*34));return Pose(mix(-1.55,.0,e),y+.085,.09,-1.5-ni)
    if t>49.68: lf(I,k,som(ford(bl)),f,t,.375,1.15,glans=0,holo=0,skyg=.7);p=f(t);x=p.v[0]+(644-600)/1200*1.02;yy=y+.085+.15;t_=skive(256);a,b=k.pkt(x,yy,.1);r=360 if bl else 150;g=Tx(cv2.GaussianBlur(skive(128,20).m[0],(0,0),10));k_=2*r/128;g.paa(I,np.array([[k_,0,a-r],[0,k_,b-r],[0,0,1.]]),(.03,.22,1.6),.55 if bl else .12,'plus')
    X,Y=_g()                                                                                        # blaa blink fejer hen over isen
    w_=lin(t,48.95,49.2);an=t*7.4*math.pi;m=.5+.5*np.cos((X/W-.5)*2.2-an);I*=1+w_*(.55*m**4)[...,None]*(np.float32([.25,.7,2.6])-1)*.55
    u=lin(t,48.95,49.16)
    if u<1 and t<49.16: laeg(I,k,roedt(True),Pose(-1.9*u*u,.5*u*u,.62,26*u),1.55,1.15,glans=.34,skyg=.6)
    if t>50.30: stoev(I,k,t,50.354,.30,y-.03,120,8,1.4,.08,.5,(1.1,.1),.003)
    return I
# ---------- 22: bladrebogen ----------
def v22(t):
    S=[(50.594,.8),(51.134,.8),(51.494,1.9)];k=cam(t,0,0,key(t,(50.4,1.40),(51.5,1.34)),86.5,S=S,dr=.05,t0=51.2);I=isen(k,t,ox=.65,bob=30);h=.70;y=-.30;TF=51.494
    if t<TF+.03:
        Q=lambda z:float(np.interp(z,[50.62,51.13,51.50],[0,6.2,15.]))
        for j in range(5): laeg(I,k,bladkort(15),Pose(.004*(4-j),y-.005*(4-j),.004*j,-2),h,.86,glans=0,skyg=.6 if j==0 else 0)
        n=1 if Q(t+1/60)<=.10 or Q(t-1/60)>=15 else 14;R=np.zeros_like(I)                            # siderne vender saa hurtigt, at hele billedets tid skal med: ellers flimrer bagsiderne
        for g in range(n):
            q=Q(t+((g+.5)/n-.5)/30);i=min(15,int(q));u=q-i;J=I.copy();laeg(J,k,bladkort(min(15,i+1)),Pose(0,y,.024,-2),h,1.02,glans=.15,skyg=0)
            if i>0: laeg(J,k,bladkort(0),Pose(0,y+h/2,.026,-2,-179.5,0,py=.5),h,1.02,bag=bagside(),glans=.10,skyg=.5)      # de vendte sider bliver liggende ovenfor
            if i<15: laeg(J,k,bladkort(i),Pose(0,y+h/2,.028,-2,-179.5*eio(lin(u,.12,1.)),0,py=.5),h,1.02,bag=bagside(),glans=.10,skyg=.5 if u>.12 else 0)
            R+=J/n
        I=R
    else:
        smaek(I,k,fartfoto(),t,TF+.0,0,-.31,.71,3,1.06,glans=.30)
    d=t-TF
    if -.004<=d<.30: I=I+math.exp(-max(0,d)/.055)*2.1*np.float32([.85,.95,1.1])
    return I
@C
def bagside():
    def f(c): rekt(c,0,0,1300,950,(.05,.07,.12));rekt(c,30,30,1240,890,(.010,.024,.075),1,20);rekt(c,30,30,1240,890,IS,.35,20,3)
    return kort(f,1300,950,22,seed=5,slid=.12)
@C
def tompapir():
    def f(c):
        rekt(c,0,0,1300,950,(.05,.07,.12));rekt(c,34,34,1232,882,(.012,.03,.10),1,20)
        for i in range(9): c.save();c.translate(650,475);c.rotate(i*20);rekt(c,-300,-300,600,600,IS,.20,30,3);c.restore()
        rekt(c,34,34,1232,882,IS,.6,20,4);boc(c,650,475,170,HV,.9)
    return kort(f,1300,950,22,seed=3,slid=.2)
# ---------- 23: landkortet, over graensen ----------
MS=1.12/1000.
def mv(px,py): return (px-LKW/2)*MS,(LKH/2-py)*MS
RY=rutepkt()[:,1];RX=rutepkt()[:,0]
BYT=[(51.9,250),(52.225,330),(52.60,470),(52.764,556),(53.065,760),(53.40,1010),(53.664,1330),(53.845,1640),(54.215,2130),(54.355,2585),(54.60,2690),(55.4,2790)]
def bilpx(t):
    y=float(np.interp(t,*zip(*BYT)));return float(np.interp(y,RY,RX)),y
def bilgl(t): q=[bilpx(t+j*.03) for j in range(-2,3)];return sum(a for a,_ in q)/5,sum(b for _,b in q)/5
OUT=[(53.065,-.318,-.520,5),(53.25,.0,-.500,0),(53.435,.318,-.520,-5)]
SK=[(52.06,0,-1.6),(53.62,1,1.2),(54.17,2,-.7)]
def outk(): return like(),foelg(),skriv_()
def v23(t,kort_=True):
    x,y=mv(*bilgl(t));a=mv(*bilgl(t-.02));b=mv(*bilgl(t+.02));vx,vy=(b[0]-a[0])/.04,(b[1]-a[1])/.04;S=[(52.904,1.5),(53.845,.8),(54.355,1.3)]+[(q[0],.5) for q in OUT];z=1.4;lad=.02 if t<53.2 else mix(.02,-.16,eio(lin(t,53.1,53.5)));k=cam(t,mix(0,x,.55),y+.10*0-lad*0+(-.0 if t<53.1 else mix(0,-.12,eio(lin(t,53.1,53.5)))),z,88.5,S=S,dr=0.);px=k.maal(0,0,0);I=isen(k,t,ox=.35,bob=0) if abs(k.C[1])>.55 else np.zeros((H,W,3),np.float32)+.02;sl=(0,-vy*LUK*.9,0,0,0,0) if abs(vy)>.5 else None
    laeg(I,k,landkort(),Pose(0,0,.012,0),LKH*MS,.92,glans=.10,sl=sl,ns=int(np.clip(abs(vy)*LUK*px/5+1,1,12)))
    # graensebommen
    gx,gy=mv(float(np.interp(660,RY,RX)),660);T=52.904
    for s in(-1,1):
        def f(q,s=s): d=max(0,q-T);return Pose(gx+s*(.115+.9*ud_(d,.3)),gy-(.55*ud_(d,.2)),.05+.5*d*(1-d),0+s*(-150*ud_(d,.35)),0,s*160*d)
        if t<T+.8: lf(I,k,bom(),f,t,.055,1.05,glans=.1,holo=0,skyg=.7)
    stoev(I,k,t,T,gx,gy,220,6,1.5,.08,1.3,(0,-1.1),.0036)
    # bilen
    bx,by=bilpx(t);X,Y=mv(bx,by);dy=8;x2,y2=mv(*bilpx(t+.02));x1,y1=mv(*bilpx(t-.02));ro=math.degrees(math.atan2(x2-x1,-(y2-y1)+1e-6));hz=.05*math.sin(math.pi*lin(t,T-.02,T+.26));lf(I,k,som(bil_op()),lambda q:Pose(*mv(*bilpx(q)),.03+.10*math.sin(math.pi*lin(q,T-.02,T+.26)),ro),t,.25,1.15,glans=.0,holo=0,skyg=.85)
    for TT,n in((53.845,(9.99,53.55)),(54.355,(9.73,52.37))):                                     # byerne lyser op
        d=t-TT
        if 0<=d<.6: q=ring(.06);xx,yy=mv(*kpr(*n));q.paa(I,k.plan(.02)@pl(q,xx,yy,2*(.05+.9*d)*q.h/(2*q.r)),(.0,.12,1.),max(0,1-d*1.8))
    for TT,tx,s in((53.70,('Hamborg','A7'),-1),(54.02,('Hannover','150 km'),1)):                  # vejskilte, der suser forbi
        q=lin(t,TT,TT+.42)
        if 0<q<1 and 0: pass
    for T_,n,r in SK:                                                                              # motorvejsskiltet, som teksten staar paa
        if t>T_-.2: smaek(I,k,motorvej(n),t,T_,k.C[0],k.C[1]+.590,.392,r,1.06,glans=.22,z=.10,z0=.6,dy=.5,dr=-9,fra=.16,skyg=.9)
    if kort_: outro(I,k,t)
    return I
def outro(I,k,t,al=1.):
    for g,(T,x,y,r) in zip(outk(),OUT):
        p=fald(t,T,k.C[0]+x,k.C[1]+y,r,z0=.8,dy=-.5)
        if p: P=p[0];P.v[2]+=.06;laeg(I,k,g,P,.452,1.08,al,sl=p[1],glans=.28,skyg=.95)
@C
def bom():
    def f(c):
        rekt(c,0,0,900,100,HV,1,20)
        for i in range(7): form(c,[(40+i*130,0),(105+i*130,0),(65+i*130,100),(i*130,100)],(.03,.035,.045))
        rekt(c,0,0,900,100,(.2,.22,.25),1,20,5)
    return kort(f,900,100,20,seed=4,slid=.6,mg=8)
# ---------- 24: alt suges ned i pakken, som lukker sig ----------
SUG0,SUG1=54.78,55.02
def v24(t):
    """slutningen: samme koerende is som i starten; landkort og kort suges ned i pakken"""
    u=t-TOT;k=cam(u,px_(u),0,1.4,87,S=[(q-TOT,s) for q,s in((54.90,.9),(55.10,1.2))],dr=0.,uro=.6);I=isen(k,u,bob=26,slor=V0*LUK*k.maal(0,0,0));q=lin(t,SUG0,SUG1+.06);mx,my=540.,820.
    P=lambda z:Pose(px_(z-TOT),-.225,.03,-3+1.6*math.sin((z-TOT)*3.),1.2*math.sin((z-TOT)*2.3),2.2*math.sin((z-TOT)*3.1))
    if t<55.10:
        if q<1:
            A=v23(min(t,54.95),False);s=max(.012,(1-q)**1.7);X,Y=_g();yy=(Y-my)/s;pin=np.clip(np.abs(yy)/900,.0,1.)**.8*(1-0)+(1-min(1.,q*3));pin=np.clip(pin,.10,1.);xx=(X-mx)/(s*pin);an=q*q*1.1;ca,sa=math.cos(an),math.sin(an);xr,yr=xx*ca+yy*sa,-xx*sa+yy*ca;a=cv2.remap(A,(xr+540).astype(np.float32),(yr+my).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);m=cv2.remap(np.ones((H,W),np.float32),(xr+540).astype(np.float32),(yr+my).astype(np.float32),cv2.INTER_LINEAR);I=I*(1-m[...,None])+a
        T_,B_=pakke_revet()
        def fb(z): p=P(z);p.v[1]-=1.5*(1-eo(lin(z,54.70,54.90),2.4));return p
        lf(I,k,B_,fb,t,PH_,1.05,glans=.55)
        for i,(g,(T,x,y,r)) in enumerate(zip(outk(),OUT)):                                        # kortene flyver ned i aabningen
            def f(z,i=i,x=x,y=y,r=r):
                e=lin(z,54.76+.05*i,54.98+.05*i);e2=e*e;X=px_(z-TOT);return Pose(X+mix(x,0,e2),mix(y,.16,e)+.18*math.sin(math.pi*e),mix(.06,.05,e)+.55*math.sin(math.pi*e),r+e2*(200 if i%2 else -200),e*50)
            e=lin(t,54.76+.05*i,54.98+.05*i)
            if e<1: laeg(I,k,g,f(t),.452*(1-.72*e*e),1.08,sl=sl_(f,t),glans=.28,skyg=.8*(1-e))
        r=lin(t,54.96,55.10)
        if r>0: lf(I,k,T_,lambda z:(lambda p,c:Pose(p.v[0]+.5*c,p.v[1]+.55*c,.03+.5*c,p.v[3]+80*c,50*c))(P(z),1-eio(lin(z,54.96,55.10))),t,PH_,1.05,glans=.55)
    else:
        laeg(I,k,pakke(),P(t),PH_,1.05,sl=(V0*LUK*.12,0,0,0,0,0),ns=2,glans=.55);[stoev(I,k,t,55.10,px_(u)+a,.20,60,5+j,1.,.12,.8,None,.0028) for j,a in enumerate((-.2,0,.2))]
    return I
# ---------- overgange ----------
def ov_sedler(A,B,p):
    """en byge af sedler blaeser sidelaens hen over skaermen"""
    I=(A if p<.5 else B).copy();s=Sk();c=s.c;r=np.random.default_rng(5);im=sedbil();bw,bh=700,341;m=skia.Paint(AntiAlias=True)
    for i in range(34):
        gy=(i%9)*240-60+r.uniform(-60,60);gx=(i//9)*330-120+r.uniform(-80,80);e=r.random();x=gx+(1-lin(p,.0+.10*e,.42+.10*e))**1.5*-1900+lin(p,.46+.10*e,.90+.10*e)**1.6*2100;a=r.uniform(-28,28)+r.uniform(-90,90)*(p-.5);c.save();c.translate(x+350,gy+120*math.sin(p*5+i));c.rotate(a);c.scale(1,.80+.2*math.cos(p*9+i));rekt(c,-bw/2+6,-bh/2+14,bw,bh,(0,0,0),.30,6);c.drawImageRect(im,skia.Rect.MakeXYWH(-bw/2,-bh/2,bw,bh),SQ,m);c.restore()
    a=rgba(s.S);v=int(90*abs(p-.5));a=cv2.blur(a,(v|1,1)) if v>3 else a;_o4(I,np.ascontiguousarray(a),1.,.95,.95,.95);return I

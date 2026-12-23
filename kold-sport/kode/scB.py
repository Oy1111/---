"""scene 9-16: STOP-kort, musikkort, dominoboelge, korthus, kabine, boardingkort, vejrkort, shorts"""
from scA import *
from scA import _til,_saet,_skyg,_korn,_o1,_o4,_plus
from kort import _holo
from fl import _g
# ---------- 9: tre STOP-kort ----------
SX=[0.,1.25,2.5];ST=[19.894,20.424,20.955]
@functools.lru_cache(None)
def stopdele(): return riv(stopkort(0),(.56,-.05),(.42,1.05),8,14,12),riv(stopkort(1),(-.1,.66),(1.1,.30),9,.8,2.5),knus(stopkort(2),4,17,.5,.48)
def v9(t):
    cx=key(t,(19.40,0.),(19.93,.04),(20.03,1.21),(20.46,1.29),(20.565,2.46),(21.4,2.54));v=(key(t+.01,(19.40,0.),(19.93,.04),(20.03,1.21),(20.46,1.29),(20.565,2.46),(21.4,2.54))-key(t-.01,(19.40,0.),(19.93,.04),(20.03,1.21),(20.46,1.29),(20.565,2.46),(21.4,2.54)))/.02
    S=[(q,1.6) for q in ST];k=cam(t,cx,0,1.4,86.5,S=S,dr=0.);px=k.maal(0,0,0);I=isen(k,t,ox=.9,bob=30);h=.98;y=-.285;A,B,C_=stopdele();R=(3,-5,2)
    for i,(x,T) in enumerate(zip(SX,ST)):
        if abs(x-cx)>1.3: continue
        d=t-T;P=Pose(x,y,.012,R[i])
        if d<0: laeg(I,k,stopkort(i),P,h,1.02,glans=.26);continue
        if i==0:
            for q,g in enumerate(A): s=-1 if q else 1;lf(I,k,g,lambda z,s=s:Pose(x+s*1.5*ud_(z-T,.25)*.62,y+.10*s*(z-T)-.9*(z-T)**2,.03+.55*math.sin(min(1,(z-T)/.5)*2.4),3-s*62*(z-T),s*40*(z-T),s*70*(z-T)),t,h,1.04,glans=.26)
        elif i==1:
            for q,g in enumerate(B): s=1 if q==0 else -1;lf(I,k,g,lambda z,s=s:Pose(x+s*.55*ud_(z-T,.16)+s*.5*(z-T),y+s*.20*ud_(z-T,.16),.02+.3*(z-T),-5+s*16*(z-T)),t,h,1.04,glans=.26)
            u=lin(d,0,.13)
            if u<1:                                                                                # skoejten: en lysende klinge gennem kortet
                a,b=k.pkt(x-.75,y-.02-.75*.42+.13),k.pkt(x+.75,y-.02+.75*.42+.13);s=Sk();q0,q1=max(0,u*1.5-.5),min(1,u*1.5+.1);f=lambda q:(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q);lin_(s.c,*f(q0),*f(q1),(.75,.9,1.),20,.55,True);lin_(s.c,*f(q0),*f(q1),(1,1,1),7,1,True);s.ud(I,1.6)
            stoev(I,k,t,T,x,y+.12,240,12,1.4,.40,1.1,(1.2,.55),.0034)
        else:
            for q,(tx,px_t,py_,ds) in enumerate(C_):
                e=((q*53)%17-8)/8;f=lambda z,px_t=px_t,py_=py_,ds=ds,e=e:Pose(x+px_t*h*(1+5.2*(z-T)),y+py_*h*(1+5.2*(z-T))-.6*(z-T)**2,.02+1.6*(z-T)*(1-.6*ds),R[i]+e*260*(z-T),e*300*(z-T),(1-abs(e))*260*(z-T));lf(I,k,tx,f,t,h*tx.kh/1440*1.0,1.04,glans=0)
            stoev(I,k,t,T,x,y,300,14,2.2,.10,1.6,None,.0036)
    if t<20.955: 
        q=lin(t,20.80,20.955)
        if q>0: puck(I,k,mix(cx+.05,SX[2],q),mix(-1.3,y,q),.075,t*500,.9*(1-q)**2,1.25,'BOC',(.0,1.45*LUK/.155*1.0))
    return kblur(I,v*LUK*px*1.0,0) if abs(v)>.6 else I
# ---------- 10: musikkort ----------
AHT=[23.375,23.615,23.875,24.145,24.405]
def v10(t):
    S=[(21.895,.5),(23.375,1.5)]+[(q,.8) for q in AHT[1:]];z=key(t,(20.9,1.44),(22.4,1.36),(23.3,1.40),(23.40,1.32),(25.3,1.24));k=cam(t,key(t,(22.4,0.),(23.3,-.03),(25.3,.02)),0,z,86.5,S=S,dr=.02,t0=22.);I=isen(k,t,ox=1.9,bob=30);h=1.06;w=h*1000/1400;x,y=0.,-.275
    a=key(t,(22.38,0.),(23.34,1.),(23.36,1.));vy=-158*eio(a) if a>0 else 0.
    if a>0:
        laeg(I,k,musik_ind(1),Pose(x,y,.008,0),h,1.0,glans=.10);M=kM(k,Pose(x,y,.008,0),h,musik_ind(1));pu=max([math.exp(-(t-q)/.07)*math.cos((t-q)*46) for q in AHT if t>=q] or [0.]);paa(I,M,kegle(),500,860,440*(1+.13*pu))
        for q in AHT:
            d=t-q
            if 0<=d<.75: r=.22+1.9*d;g=ring(.018 if d<.2 else .012);s=k.plan(.02)@pl(g,x,y+(700-860)*h/1400,2*r*g.h/(2*g.r));g.paa(I,s,(.35,.70,1.),.95*(1-d/.75)**1.3)
    f=lambda q:Pose(x-w/2,y,.012,0,0,(-158*eio(key(q,(22.38,0.),(23.34,1.))) if q>22.38 else 0)+1.6*math.sin(q*2)*(q<22.4),px=-.5)
    if a<.98 or 1: lf(I,k,musik_for(),f,t,h,1.02,bag=musik_ind(0),glans=.30)
    d=(t-21.60)/.62                                                                                # stjerneskuddet
    if 0<d<1.25:
        g=stjerneskud();X,Y=-300+1500*d,250+760*d;al=min(1,d*5)*(1-lin(d,.95,1.25));an=math.atan2(760,1500);c,s=math.cos(an),math.sin(an);m=np.array([[c,-s,X-c*1500+s*100],[s,c,Y-s*1500-c*100],[0,0,1.]]);g.paa(I,m,(1.8,1.9,2.),al);r=np.random.default_rng(int(t*30));_korn(I,X-r.uniform(0,700,60)*c+r.normal(0,24,60),Y-r.uniform(0,700,60)*s+r.normal(0,24,60),r.uniform(1.5,5,60),np.full(60,.7*al),.8,.92,1.)
    return I
# ---------- 11: dominoboelgen, der bliver til Bennys ansigt ----------
DN,DM=16,20;DW,DH=1.10,1.955;DX,DY=DW/DN,DH/DM;DL=DX*1.24
DB=[('koldt',1640,1880,((.10,.44,1.),(.02,.16,.50),(.0,.03,.12))),('1010',1520,1780,((.86,.92,.98),(.50,.62,.78),(.10,.16,.28))),('kenny',1500,1900,((.10,.44,1.),(.02,.16,.50),(.0,.03,.12)))]
_dr=np.random.default_rng(6);DT=np.array([[np.interp((i+.5)/DN,[0,.22,.40,.52,.75,1.],[25.26,26.10,26.40,26.72,27.30,27.80])+.018*abs(j-DM*.62)+_dr.normal(0,.018) for i in range(DN)] for j in range(DM)]);DF=[28.392,28.923,29.454]
def v11(t):
    S=[(26.17,.9),(26.47,.6),(26.75,.8)]+[(q,1.2) for q in DF[:3]];x=key(t,(25.0,-.36),(26.17,-.22),(27.0,.02),(27.9,0.));z=key(t,(25.0,.62),(26.17,.72),(26.9,.98),(27.95,1.46),(29.9,1.40));y=key(t,(25.1,-.12),(26.6,-.12),(27.9,0.));k=cam(t,x,y,z,87.5 if t<27 else 88.5,S=S,dr=0.);I=isen(k,t,ox=2.7,bob=12) if t<28. else np.zeros((H,W,3),np.float32)+.01;s=Sk();c=s.c
    n=sum(t>=q-.20 for q in DF);im0=mosaikbillede(*DB[min(2,max(0,n-1))][:4]) if n>0 else mosaikbillede(*DB[0]);bi=[mosaikbillede(*q) for q in DB];sq=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear);PX=1588/DW;pp=skia.Paint(AntiAlias=True);C=k.C
    def quad(P): q=skaerm(k,np.array(P,float));return [skia.Point(float(a),float(b)) for a,b in q]
    def flade(P,im,src,ly):
        m=skia.Matrix();m.setPolyToPoly([skia.Point(0,0),skia.Point(100,0),skia.Point(100,100),skia.Point(0,100)],quad(P));c.save();c.concat(m)
        if im is None: rekt(c,0,0,100,100,src)
        else: c.drawImageRect(im,src,skia.Rect.MakeWH(100,100),sq,pp)
        if ly<1: rekt(c,0,0,100,100,(0,.01,.03),1-ly)
        elif ly>1: rekt(c,0,0,100,100,(1,1,1),min(.8,ly-1))
        c.restore()
    vis=lambda i,j:abs(-DW/2+(i+.5)*DX-C[0])*k.f/max(.2,C[2]-.1)<W*.5+190 and abs(DH/2-(j+.5)*DY-C[1])*k.f/max(.2,C[2]-.1)<H*.5+220
    # skygger foerst
    for j in range(DM):
        for i in range(DN):
            if not vis(i,j): continue
            q=lin(t,DT[j,i],DT[j,i]+.24);a=q*q*math.pi/2;x0=-DW/2+i*DX;y1=DH/2-j*DY;y0=y1-DY;hz=DL*math.cos(a);xt=x0+DL*math.sin(a)
            if t<28.2: qd=quad([(x0,y0+.004,0),(x0,y1-.004,0),(xt+.40*hz+.006,y1-.004-.60*hz,0),(xt+.40*hz+.006,y0+.004-.60*hz,0)]);p=skia.Path();p.addPoly(qd,True);c.drawPath(p,P_((0,0,0),.42))
    fl_=[lin(t,q-.13,q+.10) for q in DF]
    for i in range(DN-1,-1,-1):
        for j in range(DM):
            if not vis(i,j): continue
            q=lin(t,DT[j,i],DT[j,i]+.24);d=t-DT[j,i]-.24;a=q*q*math.pi/2
            if d>0: a-=.16*math.exp(-d/.05)*abs(math.sin(d*42))
            x0=-DW/2+i*DX;y1=DH/2-j*DY;y0=y1-DY;m=.0022;src=skia.Rect.MakeLTRB(i*DX*PX,j*DY*2822/DH,(i*DX+DL)*PX,(j+1)*DY*2822/DH);ca,sa=math.cos(a),math.sin(a)
            nr=0;u=1.
            for w_i,T in enumerate(DF):                                                            # hele fladen vender om paa hvert STOP'
                e=t-T-.0085*(i+abs(j-12)*.6)+.16
                if e>0: nr=w_i;u=min(1.,e/.17);
            if t<DF[0]-.16 or (nr==0 and t<DF[0]-.16): nr,u=-1,1.
            bill=bi[(max(0,nr)+0)%3] if nr>=0 else bi[0]
            if nr>=0 and u<1:
                th=u*math.pi;cc=math.cos(th);old=bi[(nr-1)%3] if nr>0 else bi[0];ny=bi[(nr+1)%3] if 0 else None;im=(DBS(nr-1) if cc>0 else DBS(nr));xm=x0+DL/2;hw=DL/2*abs(cc);zz=.05+DL/2*math.sin(th);P=[(xm-hw,y1-m,zz),(xm+hw,y1-m,zz),(xm+hw,y0+m,zz),(xm-hw,y0+m,zz)];flade(P,bi[im],src,.35+.65*abs(cc)+(.35*math.sin(th) if cc<0 else 0));continue
            im=bi[DBS(nr)]
            if q<1 and t<28.3:
                # kortet: bund ved x0, top falder mod hoejre. kameraet ser forsiden, naar den vender opad
                P=[(x0,y1-m,0),(x0+DL*sa,y1-m,DL*ca),(x0+DL*sa,y0+m,DL*ca),(x0,y0+m,0)];ns=np.array([-ca,0,sa]);foran=ns@(C-np.array([x0,y0,0]))>0
                if foran: flade(P,im,src,.30+.75*sa)
                else: flade(P,None,(.80,.84,.88),.55+.3*ca)
                a_,b_=quad([(x0+DL*sa,y1-m,DL*ca),(x0+DL*sa,y0+m,DL*ca)]);lin_(c,a_.x(),a_.y(),b_.x(),b_.y(),(.95,.97,1.),max(2.,.004*k.f/max(.2,C[2]-DL*ca)))
            else: ly=.93+.07*((i*7+j*13)%5)/4;P=[(x0,y1-m,.004),(x0+DL*sa,y1-m,.004+DL*ca),(x0+DL*sa,y0+m,.004+DL*ca),(x0,y0+m,.004)];flade(P,im,src,min(1.,ly));a_,b_=quad([(x0+DL*sa,y1-m,.004),(x0+DL*sa,y0+m,.004)]);lin_(c,a_.x()+3,a_.y(),b_.x()+3,b_.y(),(0,0,0),5,.35);lin_(c,a_.x(),a_.y(),b_.x(),b_.y(),(.9,.95,1.),1.6,.55)
    return s.ud(I,1.0)
def DBS(n): return 0 if n<0 else [1,2,0][n%3]
# ---------- 12: korthus ----------
KL=.34;KD=.24;LA=math.radians(19);KS_,KC_=KL*math.sin(LA),KL*math.cos(LA)
def _hus():
    """[(bund, top i (x,z), tid, slags, etage)]"""
    o=[];T=[29.60,29.881,30.131,30.391,30.681,30.931]
    for j in range(3): xc=(j-1)*2*KS_;o+=[((xc-KS_,0),(xc,KC_),T[0]+.07*j,0),((xc+KS_,0),(xc,KC_),T[0]+.035+.07*j,0)]
    for j in range(2): xc=(j-.5)*2*KS_;o+=[((xc-KL/2,KC_),(xc+KL/2,KC_),T[1]+.06*j,0)]
    for j in range(2): xc=(j-.5)*2*KS_;o+=[((xc-KS_,KC_),(xc,2*KC_),T[2+j],1),((xc+KS_,KC_),(xc,2*KC_),T[2+j]+.04,1)]
    o+=[((-KL/2,2*KC_),(KL/2,2*KC_),T[4],1),((-KS_,2*KC_),(0,3*KC_),T[5],2),((KS_,2*KC_),(0,3*KC_),T[5]+.04,2)];return o
HUS=_hus();_hr=np.random.default_rng(8);HV_=_hr.normal(0,1,(len(HUS),6))
@functools.lru_cache(20)
def almbil(i): a=alm(i).m[0];a=a[20:-20,20:-20];b=np.dstack([np.clip(np.power(np.clip(a[...,:3]/np.maximum(a[...,3:],1e-3),0,1),1/2.2)*1.42,0,.97),np.ones(a.shape[:2])]);return skia.Image.fromarray(np.ascontiguousarray((b*255).astype(np.uint8)),skia.kRGBA_8888_ColorType).withDefaultMipmaps()
@functools.lru_cache(2)
def heltbil():
    x=helt();a=x.m[0].copy();o=np.empty(x.holo.shape+(3,),np.float32);v_,u_=np.mgrid[0:1:17j,0:1:13j].astype(np.float32);_holo(x.holo,*foliekort(),(u_*.7+v_*.3).astype(np.float32),(v_*.6).astype(np.float32),1.5,o);a[...,:3]+=cv2.resize(o,(a.shape[1],a.shape[0]));a=a[20:-20,20:-20];b=np.dstack([np.power(np.clip(a[...,:3]/np.maximum(a[...,3:],1e-3),0,1),1/2.2),np.ones(a.shape[:2])]);return skia.Image.fromarray(np.ascontiguousarray((b*255).astype(np.uint8)),skia.kRGBA_8888_ColorType).withDefaultMipmaps()
YT=31.875
def v12(t):
    S=[(q[2],.18) for q in HUS]+[(YT,1.6)]+[(q,.7) for q in(32.11,32.37,32.64,32.90)];an=math.radians(key(t,(29.2,-38.),(31.6,-31.),(33.2,-24.)));R=key(t,(29.2,1.62),(31.7,1.46),(33.3,1.40));zc=.60;k=kam_(t,R*math.sin(-an)*-1*-1,-R*math.cos(an),zc,-3.,math.degrees(an) if 0 else -math.degrees(-an)*1.,0.,1500.,S,1.);I=isen(k,t,[(0,.0,1.3,1.5),(0,2.5,2.2,.7)],.10,ox=.3,bob=0,spejl=.7);X_,Y_=_g();gl=np.exp(-((X_-540)/430)**2-((Y_-1120)/560)**2);I+=(gl*.085)[...,None]*np.float32([.35,.62,1.]);s=Sk();c=s.c;sp_=Sk();cs=sp_.c;sq=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
    def tegn_(c,P,im,ly,N_,al=1.):
        q=skaerm(k,np.array(P,float));e=(q[1]-q[0])[0]*(q[3]-q[0])[1]-(q[1]-q[0])[1]*(q[3]-q[0])[0];m=skia.Matrix();m.setPolyToPoly([skia.Point(0,0),skia.Point(100,0),skia.Point(100,140),skia.Point(0,140)],[skia.Point(float(a),float(b)) for a,b in q]);c.save();c.concat(m);p=skia.Paint(AntiAlias=True,Alphaf=al);R_=skia.RRect.MakeRectXY(skia.Rect.MakeWH(100,140),4.4,4.4);c.clipRRect(R_,skia.ClipOp.kIntersect,True)
        if e<0: c.translate(100,0);c.scale(-1,1)
        c.drawImageRect(im,skia.Rect.MakeWH(100,140),sq,p);rekt(c,0,0,100,140,(0,.01,.025),(1-ly)*al) if ly<1 else rekt(c,0,0,100,140,(1,1,1),(ly-1)*al);c.restore()
    L=[]
    for i,(a,b,T,et) in enumerate(HUS):
        if t<T-.16: continue
        u=lin(t,T-.16,T);fz=.55*(1-u*u);al=min(1.,u*3);ax,az,bx,bz=a[0],a[1]+fz,b[0],b[1]+fz;P=np.array([(ax,-KD/2,az),(ax,KD/2,az),(bx,KD/2,bz),(bx,-KD/2,bz)]);Tf=YT+(.02 if et==0 else .05+.03*et)+.01*i;d=t-Tf
        if t>YT-.02 and d>0:
            m=P.mean(0);g=HV_[i];v=np.array([1.5+.9*g[0],-1.1+.8*g[1],1.0+.7*abs(g[2])+.3*et]);pos=m+v*d+np.array([0,0,-3.4*d*d]);pos[2]=max(.02+.01*(i%3),pos[2]);rr=min(1.,d*1.6);A1,A2=g[3]*7*d,g[4]*6*d;Q=P-m;ca,sa=math.cos(A1),math.sin(A1);Q=Q@np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]]).T;ca,sa=math.cos(A2),math.sin(A2);Q=Q@np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]]).T;P=pos+Q
        dy=float(((P-k.C)@k.F).min())                                                             # kort, der flyver forbi kameraet, toner ud i stedet for at daekke skaermen
        if dy<.32: continue
        al*=min(1.,(dy-.32)/.24);L.append((float(np.linalg.norm(P.mean(0)-k.C)),P[[3,2,1,0]],i,al))   # kortets top opad, saa navnet kan laeses
    hx=None;d=t-YT
    if t>YT-.30:                                                                                   # Benny-kortet skaerer sidelaens gennem huset
        xh=-.0+3.4*(t-YT) if t<YT else 3.4*(1-math.exp(-d/.10))*.10+.0;ro=t*620 if t<YT else YT*620+30*(1-math.exp(-d/.2));zz=.34+.02*math.sin(t*9)+.12*lin(t,YT,YT+.5);yy=-.35*lin(t,YT-.05,YT+.35);xh=mix(xh,-yy*math.tan(-an),eio(lin(t,YT+.04,YT+.58)));sk=.30+.32*eio(lin(t,YT,YT+.6));th=math.radians(ro if t<YT else mix(YT*620%360-360,0,eo(lin(d,0,.5))));ti=mix(1.35,0.,eio(lin(t,YT-.05,YT+.40)));w,h=sk*5/7,sk;Q=np.array([(-w/2,0,h/2),(w/2,0,h/2),(w/2,0,-h/2),(-w/2,0,-h/2)]);ca,sa=math.cos(th),math.sin(th);Q=Q@np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]]).T;ca,sa=math.cos(ti),math.sin(ti);Q=Q@np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]]).T;f=np.array([k.R[0],k.R[1],0]);f/=np.linalg.norm(f);b2=np.array([-f[1],f[0],0]);Q=Q[:,:1]*f+Q[:,1:2]*b2+Q[:,2:]*np.array([0,0,1.]);P=np.array([xh,yy,zz])+Q;L.append((float(np.linalg.norm(P.mean(0)-k.C))-(.6 if d>.1 else 0),P,-1,1.))
    for _,P,i,al in sorted(L,key=lambda q:-q[0]):
        n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n)+1e-9;v=k.C-P.mean(0);n=n if n@v>0 else -n;ly=(.55+.62*max(0.,float(n@np.array([-.35,-.55,.76]))))*(float(np.clip((_-.30)/.55,.10,1.)) if i>=0 else 1.);Pm=P*np.array([1,1,-1.]);tegn_(cs,Pm,almbil(i) if i>=0 else heltbil(),ly,n,.9);tegn_(c,P,almbil(i%12) if i>=0 else heltbil(),ly*(1. if i>=0 else 1.25),n,al)
    a=rgba(sp_.S);a=cv2.GaussianBlur(a,(0,0),5);_o4(I,a,.17,1.,1.,1.);s.ud(I,1.0)
    if d>=0: stoev(I,k,t,YT,0,-.1,300,33,2.,.25,2.2,(1.,-.5),.006);[stoev(I,k,t,q,.25,-.4,70,int(q*9),1.4,.3,1.2,None,.005) for q in(32.11,32.37,32.64,32.90)]
    return I
# ---------- 13: kabinen ----------
CBS=1.06/CBH
def kabx(px): return (px-CBW/2)*CBS
def v13(t):
    def X(q): return key(q,(33.0,kabx(260)),(33.5,kabx(620)),(34.90,kabx(4300)),(36.2,kabx(4440)))
    v=(X(t+.01)-X(t-.01))/.02;S=[(34.944,1.5),(33.324,.6)];z=key(t,(33.0,1.4),(34.9,1.4),(35.5,1.18),(36.2,1.05));k=cam(t,X(t),key(t,(34.95,0.),(35.6,-.06)),z,86.8,S=S,dr=0.);px=k.maal(0,0,0);I=isen(k,t,ox=.2,bob=20,slor=abs(v)*LUK*px*.6);y=-.30;[laeg(I,k,vinge(),Pose(kabx(2280),y+sg*(.53+.62),.0,0 if sg>0 else 180,0,0 if sg>0 else 180),1.30,.9,glans=0,bag=vinge()) for sg in(1,-1)];laeg(I,k,kabine(),Pose(0,y,.02,0),1.06,.98,glans=.0,sl=(-v*LUK,0,0,0,0,0) if abs(v)>.15 else None,ns=int(np.clip(abs(v)*LUK*px/5+1,1,14)));sx,sy=kabx(4420),y+(560-250)*CBS
    if t>=34.944: d=t-34.944;[ring(.05).paa(I,k.plan(.03)@pl(ring(.05),sx,sy,2*(.17+1.1*(d-o))*ring(.05).h/(2*ring(.05).r)),(.2,.55,1.),max(0,.9-(d-o)*2.2)) for o in(0,.53) if d>o]
    smaek(I,k,helt(),t,34.944,sx,sy,.34,4,1.08,glans=.35,holo=1.25,z0=1.0,dx=-.4,dr=60);return I
@C
def vinge():
    def f(c): form(c,[(420,1300),(1380,1300),(700,60),(560,0),(470,20)],(.46,.50,.56));form(c,[(420,1300),(470,20)],(.70,.75,.82),1,14,False);form(c,[(1040,1300),(640,90)],(.33,.36,.41),1,8,False);rekt(c,560,620,170,330,(.60,.64,.70),1,70);rekt(c,560,560,170,90,(.12,.14,.17),1,40)
    return som(tegn(1500,1300,f))
# ---------- 14: boardingkort ----------
def v14(t):
    S=[(36.05,.6),(36.56,.8),(36.804,1.1),(37.044,1.4)];k=cam(t,0,0,1.4,86.5,S=S,dr=.05,t0=37.);I=isen(k,t,ox=1.2,bob=30);h=.43;x,y,r=0.,-.13,-3.;A,B=boarding_dele();T=37.044
    def f1(q): p=fald(q,36.05,x,y,r);return p[0] if p else None
    def f2(q):
        p=fald(q,36.05,x,y,r)
        if p is None: return None
        d=max(0,q-T);P=p[0];P.v[0]+=.16*ud_(d,.10)+.10*d;P.v[1]+=-.02*ud_(d,.1)-.24*d*d;P.v[2]+=.03*ud_(d,.1);P.v[3]+=9*ud_(d,.12)+10*d;return P
    if t<T: smaek(I,k,boarding(),t,36.05,x,y,h,r,1.02,glans=.3,dx=.6,dr=-40)
    else: lf(I,k,B,f1,t,h,1.02,glans=.3);lf(I,k,A,f2,t,h,1.02,glans=.3);stoev(I,k,t,T,.21,-.24,90,5,.9,.02,.7,None,.0026)
    if t>=36.05:
        M=kM(k,f1(t),h,boarding());d=t-36.804
        if 0<=t-36.56<.30: u=(t-36.56)/.30;q=firkant(16,120,3);paa(I,M,q,60+690*u,599,150,0,(.25,.6,1.),.95)                                           # stregkoden laeses
        if d>0: u=lin(d,0,.14);paa(I,M,tuschring(int(u*8)),920,258,210,0,(1.,1.,1.),1.)
    smaek(I,k,flykort(),t,36.56,-.225,-.585,.50,5,1.0,glans=.3,dx=-.4);smaek(I,k,helt(),t,36.804,.215,-.60,.52,-4,1.06,glans=.35,holo=1.25,dx=.4)
    d=lin(t,37.05,38.05)                                                                           # flyets skygge glider over
    if 0<d<1: g=flyslor();m=k.plan(.0)@pl(g,-1.9+3.8*d,-.75+.95*d,1.9,-76);g.paa(I,m,None,.62,'skygge')
    return I
@functools.lru_cache(None)
def tuschring(n):
    def f(c): p=P_((.0,.33,1.),.96,17);p.setStrokeCap(skia.Paint.kRound_Cap);c.drawArc(skia.Rect.MakeLTRB(24,24,476,216),-160,46*max(1,n),False,p)
    return tegn(500,240,f)
@functools.lru_cache(1)
def flyslor(): a=cv2.resize(flysilhuet().m[0][...,3],(500,500));return Tx(cv2.GaussianBlur(cv2.copyMakeBorder(a,60,60,60,60,cv2.BORDER_CONSTANT),(0,0),9))
@C
def flykort():
    def b(c): fyld(c,60,206,880,640,grad(0,206,0,846,[(.10,.32,.80),(.55,.80,1.)]));r=np.random.default_rng(4);[cirk(c,r.uniform(60,940),r.uniform(560,846),r.uniform(30,90),HV,.5) for _ in range(26)];c.save();c.translate(500,520);c.rotate(52);c.scale(.56,.56);c.translate(-500,-500);c.translate(500,500);form(c,[(0,-470),(46,-420,46,-330),(46,-150),(470,120),(470,190),(46,90),(36,330),(170,430),(170,480),(0,440),(-170,480),(-170,430),(-36,330),(-46,90),(-470,190),(-470,120),(-46,-150),(-46,-330),(-46,-420,0,-470)],HV);c.restore()
    return kort(kvartet_f('1A','PRIVATFLY',[('HØJDE','40.000 FOD'),('SÆDER','1'),('KØ','INGEN'),('KLASSE','FIRST')],b),seed=23,slid=.5)
# ---------- 15: vejrkort ----------
@functools.lru_cache(1)
def frostkort():
    T,S=frosttex(5);T,S=[cv2.resize(q,(400,520),interpolation=cv2.INTER_AREA) for q in(T,S)];return T,S
def v15(t):
    S=[(38.944,1.6),(39.47,.5),(40.0,.5)];k=cam(t,0,0,key(t,(38,1.42),(40.5,1.36)),86.5,S=S,dr=.04,t0=39.);I=isen(k,t,ox=2.1,bob=30);h=1.24;p=fald(t,37.62,0,-.295,1.5)
    if p is None: return I
    laeg(I,k,vejrkort(),p[0],h,1.0,sl=p[1],glans=.26);M=kM(k,p[0],h,vejrkort());fr=t>=38.944;tp=(24,22,23,25,24,21)
    for i,(n,lo,la) in enumerate(VBY):
        x,y=vpr(lo,la);T0=38.16+.03*i;u=back(lin(t,T0,T0+.12),1.8)
        if u<=0: continue
        g=lin(t,38.30,38.944);T_=int(round(mix(tp[i],-18-(i*3)%7,g**1.6))) if t<38.944 else -18-(i*3)%7-(3 if t>=39.47 else 0)-(4 if t>=40.0 else 0);X=min(max(x,190),VW-190);e=1+.30*math.exp(-max(0,t-38.944)/.07)*fr;fa=(.0,.075,.95) if T_<0 else (.016,.018,.022)
        paa(I,M,tempskilt(),X,y-10,132*u*e);s=f'{T_}°'.replace('-','−');q=ordtx(s,'archivo');lg=T_<-9;paa(I,M,q,X+(44 if lg else 46)*e,y-10,(49 if lg else 62)*u*e,0,fa);paa(I,M,ikon('sne' if T_<0 else 'sol'),X-(94 if lg else 78)*e,y-10,(60 if lg else 78)*u*e,(t*40 if T_<0 else t*60),fa)
    if fr:                                                                                         # kortet fryser til is, og det sner
        T_,Sx=frostkort();q=.10+.27*eo(lin(t,38.944,39.4))+.16*lin(t,39.4,40.4);m=np.clip((q-T_)/.12,0,1);b=np.clip(m*.30+m*Sx*.75,0,.90);g=Tx(np.dstack([b*.74,b*.86,b*1.,b]).astype(np.float32));paa(I,M,g,VW/2,VH/2+10,VH-20,sx=(VW-10)/(VH-20)*520/400);stoev(I,k,t,38.944,0,-.2,320,9,1.8,.3,1.4,None,.0036)
        r=np.random.default_rng(3);n=170;y0=r.uniform(0,H+200,n);x0=r.uniform(-60,W+60,n);z=r.uniform(.5,1.6,n);a=lin(t,38.95,39.2);_korn(I,(x0+60*np.sin(t*1.7*z+x0)+90*(t-39)*z)%W,(y0+(t-38.9)*430*z)%(H+60)-30,1.6+3.0*z,np.full(n,.75*a),.80,.88,.97)
    return I
# ---------- 16: koeb shorts ----------
def v16(t):
    S=[(41.074,1.1),(41.314,1.7)];k=cam(t,0,0,1.4,86.5,S=S,dr=.05,t0=41.5);I=isen(k,t,ox=.55,bob=30);ok=t>=41.074;smaek(I,k,terminal(1 if ok else 0),t,40.58,.235,-.13,.76,4,1.08,glans=.18,dx=.5)
    def f(q): u=eo(lin(q,40.62,41.06),2.2);w_=ud_(max(0,q-41.10),.3);return Pose(mix(-1.0,-.12,u)-.10*w_,mix(-.55,-.16,u)+.02*w_,mix(.45,.05,u),mix(-60,-12,u))
    if t>40.60: lf(I,k,betalingskort(),f,t,.37,1.05,glans=.34)
    if ok: d=t-41.074;[ring(.03).paa(I,k.plan(.05)@pl(ring(.03),.13,-.10,2*(.08+1.3*(d-o))*ring(.03).h/(2*ring(.03).r)),(.3,.65,1.),max(0,.9-(d-o)*3)) for o in(0,.09) if d>o]
    if t>41.10:
        smaek(I,k,shorts(),t,41.314,-.07,-.50,.90,-5,1.05,glans=0,holo=0,z0=1.05,dr=14,vip=10,stoev_=2.)
        if t>=41.314: r=np.random.default_rng(3);n=130;y0=r.uniform(0,H+200,n);x0=r.uniform(-60,W+60,n);z=r.uniform(.5,1.6,n);a=lin(t,41.32,41.5);_korn(I,(x0+60*np.sin(t*1.7*z+x0)+90*(t-39)*z)%W,(y0+(t-38.9)*430*z)%(H+60)-30,1.6+3.0*z,np.full(n,.75*a),.80,.88,.97)
    return I
def ov_blaa(A,B,p):
    """ind i det blaa saede, ud af det blaa felt"""
    bl=np.float32([.0,.075,.85])
    if p<.5: q=(p/.5)**2;a=zblur(zoom(A,1+7*q,.50,.55),.5*q);u=lin(p,.28,.5);return a*(1-u)+bl*u
    q=((1-p)/.5)**2;a=zblur(zoom(B,1+3*q,.5,.60),.4*q);u=1-lin(p,.5,.72);return a*(1-u)+bl*u
def ov_regn(A,B,p):
    """graa kort daekker skaermen et oejeblik og falder vaek igen"""
    I=(A if p<.5 else B).copy();s=Sk();c=s.c;r=np.random.default_rng(21);sq=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear);bw,bh=430,602
    for i in range(26):
        gx,gy=(i%4)*330-20+r.uniform(-50,50),(i//4)*300-60+r.uniform(-50,50);a=r.uniform(-24,24);u=lin(p,.32*(i%7)/7,.42+.08*(i%7)/7);v=lin(p,.52+.06*(i%5)/5,.92+.08*(i%5)/5);y=gy-(1-u*u)*(gy+900)+v*v*2300;x=gx+(1-u)*r.uniform(-300,300);c.save();c.translate(x+bw/2,y+bh/2);c.rotate(a+(1-u)*r.uniform(-120,120)+v*r.uniform(-60,60));rekt(c,-bw/2-7,-bh/2+4,bw+14,bh+14,(0,0,0),.35,22);c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-bw/2,-bh/2,bw,bh),18,18),skia.ClipOp.kIntersect,True);c.drawImageRect(almbil(i%12),skia.Rect.MakeXYWH(-bw/2,-bh/2,bw,bh),sq,skia.Paint(AntiAlias=True));c.restore()
    a=rgba(s.S);v=6*p if p<.42 else 0 if p<.55 else (p-.55)*160;a=cv2.blur(a,(1,int(40*(1-lin(p,0,.4))+v)|1)) if (p<.4 or p>.56) else a;_o4(I,np.ascontiguousarray(a),1.,.9,.9,.9);return I

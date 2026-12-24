"""det svenske vers: 0,22-14,17"""
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.realpath(__file__)),'..'))
from smed import *
RAP=CM+'/rap/'                                    # rappernes billeder hentes af opsaet.sh og ligger ikke i repoet
def fil(n): return next(f for f in(MFOTO+n+'.webp',RAP+n+'_fri.png') if os.path.exists(f))
@functools.lru_cache(24)
def ting(n,**k): return Ting(fil(n),**k)
@functools.lru_cache(16)
def raafri(n):
    I=cv2.imread(fil(n),-1).astype(f32)/255;return np.power(I[...,2::-1],2.2)@f32((.2126,.7152,.0722)),I[...,3]
def fritoner(n,cx,cy,s,ux,uy,flip=False,**k):
    """udklip -> lys paa laerredet. (cx,cy) i fotoets pixels lander paa (ux,uy), s = skala"""
    g,a=raafri(n);h,w=g.shape;g=plac(g,ux,uy,w*s,(1-cx/w) if flip else cx/w,cy/h,flip=flip);a=np.clip(plac(a,ux,uy,w*s,(1-cx/w) if flip else cx/w,cy/h,flip=flip),0,1);return toner(g*a,a,**k),a
YY=gitter()[1];XX=gitter()[0]
bundfald=lambda y0=1690,y1=1930:np.clip((y1-YY)/(y1-y0),0,1)
# ------------------------------------------------------------------ 1. "Ena dan aelskad, andra dan hatad": Barre samler sig, og saa skubber den anden pol
MG1=(905.,800.)
@billede('barre')
def _():
    g,a=fritoner('barre',440,470,1.42,520,1210);return B_(g*bundfald(),base=flad([(960,720,1.),(880,930,-1.)]))
skift('barre',.66,.92,'fej',fra=(-260.,1640.),til=MG1,bue=.12,zoom=(1.0,1.03))
def _m1(t):
    k=(t+.26)/.92
    if k<1: e=max(0,k);x=-260+(MG1[0]+260)*e+0;y=1640+(MG1[1]-1640)*e;x-=(MG1[1]-1640)*.12*4*e*(1-e);y+=(MG1[0]+260)*.12*4*e*(1-e);return x,y,mix(20,115,blod(e)),mix(230,176,e),.35
    f=8*math.sin((t-.66)*4.2);ve=180*blod(d_(t,1.10,1.44));r=d_(t,1.52,1.60)*(1-d_(t,1.60,1.86));return MG1[0]+22*r,MG1[1]+f-12*r,115+3*math.sin(t*3.1),176*(1+.08*r),.30+.25*math.sin(math.pi*d_(t,1.10,1.50)),ve
magnet(-.27,1.93,_m1,R=150.,kraft=.35)
# ------------------------------------------------------------------ 2. "boom, pow": to kratere. "skallarna rakad": kraniet mister haaret
def feltlys(k=.42,seed=5,stor=560): n=stoej(W,H,stor,seed,2);return np.clip(k*(.70+.45*n),0,1).astype(f32)
BR=[(2.37,345.,1015.,430.),(2.59,745.,1345.,470.)]
def _braget(x,y):
    """(hvilket brag er naermest, afstand / raekkevidde, vinkel ud fra midten)"""
    U=[]
    for i,(_,cx,cy,R) in enumerate(BR):
        dx,dy=x-cx,y-cy;th=np.arctan2(dy,dx);r=np.random.default_rng(40+i);a=cv2.GaussianBlur(np.tile(r.random(180).astype(f32),3)[None],(0,0),1.1)[0,180:360];a=(a-a.min())/(a.max()-a.min());s_=np.interp((th+np.pi)/(2*np.pi)*180,np.arange(181),np.r_[a,a[:1]]);U.append((np.hypot(dx,dy)/(R*(.50+.52*s_)),np.hypot(dx,dy),th))
    n=U[1][0]<U[0][0];return n,np.where(n,U[1][0],U[0][0]),np.where(n,U[1][1],U[0][1]),np.where(n,U[1][2],U[0][2])
@billede('brag')
def _():
    """to poler slaar til under bordet: spaanerne staar som straaler ud fra dem"""
    n,q,d,th=_braget(XX,YY);L=np.clip(1.05-q**1.5,0,1)**.75*np.clip((d-30)/34,0,1);P=B_(L.astype(f32),bund=.0035,rille=1.1,rn=16,uro=.12,base=lambda x,y:_braget(x,y)[3].astype(f32),glans=.6,s1=30.,s2=30.,antal=.46);P.a=(_braget(P.x,P.y)[3]+.17*SP().va).astype(f32);P.t=np.minimum(P.t,.92);return P
skift('brag',1.95,.45,'spraeng',c=(845.,790.),k=1.5,zoom=(1.03,1.03))
@R1
def _brg(): P=pic('brag');n,q,_,_=_braget(P.x,P.y);return n,q<1.1
@liv('brag')
def _(X,t):
    n,i=_brg();X.alfa=np.broadcast_to(X.alfa,(N,)).copy();X.z=X.z.copy()
    for m,(tc,cx,cy,_) in zip((i&~n,i&n),BR):
        if t<tc-.03: X.alfa[m]*=(1-d_(t,1.62,1.90)) if t<1.95 else 0.;continue
        u=SP().u[m];q=1-(1-np.clip((t-tc+.03)/(.10+.13*u),0,1))**3;k=.06+.94*q+.07*np.sin(np.pi*np.clip((t-tc-.05)/.22,0,1));X.x[m]=cx+(X.x[m]-cx)*k;X.y[m]=cy+(X.y[m]-cy)*k;X.z[m]=X.z[m]+np.sin(np.pi*np.clip((t-tc+.03)/.28,0,1))*190*u;X.t[m]=X.t[m]*(1+.55*math.exp(-9*max(0,t-tc)))
for q in(2.37,2.59): lampe(q-.01,q+.01,1.,1.5);lampe(q+.02,q+.17,1.5,1.)
stoed(2.37,15);stoed(2.59,17)
SK_=(540.,1175.,600.)
def _skalle(z=0.):
    a=raafri('kranie')[1];return np.clip(plac(a,SK_[0],SK_[1],SK_[2]),0,1)
@billede('haar')
def _():
    """afrohaar: 6500 totter paa op til 20 spaaner, der vokser ud af issen"""
    m=(_skalle()>.5).astype(np.uint8);r=np.random.default_rng(31);k,_h=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(k,key=len)[:,0,:].astype(f32);cx,cy=505.,1010.;op=k[(k[:,1]<cy+30)&(k[:,1]<1190-.55*(k[:,0]-250))];ns,nk=6500,20;P=X_();i=r.integers(0,len(op),ns);ro=op[i]+r.normal(0,3,(ns,2));ind_=r.random(ns)**1.4*70;v=np.arctan2(ro[:,1]-cy-60,ro[:,0]-cx);ro=ro-np.c_[np.cos(v),np.sin(v)]*ind_[:,None];lg=r.uniform(.75,1.15,ns)*(150+22*np.sin(v*7+1)+14*np.sin(v*13))+ind_;v=v+r.normal(0,.13,ns);kr=r.normal(0,1.5,ns);j=np.arange(N);t=j//nk;q=(j%nk)/(nk-1.);paa=t<ns;t=np.minimum(t,ns-1);w=v[t]+kr[t]*q*q*.8+.35*np.sin(q*9+t);P.x=(ro[t,0]+np.cos(v[t]+kr[t]*q*.25)*lg[t]*q+np.sin(q*8+t)*5*q).astype(f32);P.y=(ro[t,1]+np.sin(v[t]+kr[t]*q*.25)*lg[t]*q+np.cos(q*7+t*2)*5*q+16*q*q).astype(f32);P.a=(w+.10*SP().va).astype(f32);P.t=(.34+.55*q+.12*SP().va*.5).astype(f32).clip(.2,1);l=~paa;P.x[l]=r.uniform(-20,W+20,l.sum());P.y[l]=r.uniform(-20,H+20,l.sum());P.a[l]=r.uniform(0,3.1,l.sum());P.t[l]=.5;P.al=np.where(paa,1.,(U2()<.12)*1.).astype(f32);o=np.lexsort((np.random.default_rng(1).random(N),));P.x,P.y,P.a,P.t,P.al=P.x[o],P.y[o],P.a[o],P.t[o],P.al[o];return P
skift('haar',2.77,0,'klip',zoom=(1.0,1.04));stoed(2.77,12)
@billede('skaldet')
def _(): m=_skalle();return kantpels(m,9.,.35,.02,.004,seed=6,antal=.16)
skift('skaldet',3.50,.36,'fej',fra=(-220.,760.),til=(1330.,820.),spred=60.,zoom=(1.04,1.06))
magnet(3.0,3.62,lambda t:((-220+1550*d_(t,3.14,3.50)),760+60*d_(t,3.14,3.50)-40*math.sin(math.pi*d_(t,3.14,3.50)),-8+10*math.sin(t*9),205,.40),R=170.,kraft=.45)
@over(2.72,3.70)
def _(L,t):
    k=ud(d_(t,2.72,2.77));ud_=ind(d_(t,3.60,3.70));laeg_ting(L,ting('kranie',maet=0.,lys=.95),SK_[0]-ud_*0,SK_[1]+ud_*40,SK_[2]*(1+.5*(1-k)),v=-3*(1-k),z=.02+.8*(1-k),alfa=k*(1-ud_));glimt(L,452,935,190,math.sin(math.pi*d_(t,3.36,3.62))*.9,20*t)
# ------------------------------------------------------------------ 3. smiley -> X X -> plaster paa trommerne
SM=(540.,1160.,395.)
def smil(doed):
    cx,cy,r=SM
    def fn(c):
        p=lambda k,**kw:skia.Paint(AntiAlias=True,Color=0xFF000000|int(k*255)*0x010101,**kw);c.drawCircle(cx,cy,r,p(.52));c.drawCircle(cx,cy,r-10,p(1.,Style=skia.Paint.kStroke_Style,StrokeWidth=22));s=lambda b:p(0.,Style=skia.Paint.kStroke_Style,StrokeWidth=b,StrokeCap=skia.Paint.kRound_Cap)
        if not doed: c.drawOval(skia.Rect.MakeXYWH(cx-r*.42-38,cy-r*.42,76,r*.42),p(0.));c.drawOval(skia.Rect.MakeXYWH(cx+r*.42-38,cy-r*.42,76,r*.42),p(0.));q=skia.Path();q.addArc(skia.Rect.MakeXYWH(cx-r*.62,cy-r*.60,r*1.24,r*1.22),18,144);c.drawPath(q,s(46))
        else:
            for sx in(-1,1):
                X,Y,k=cx+sx*r*.42,cy-r*.20,r*.17;c.drawLine(X-k,Y-k,X+k,Y+k,s(44));c.drawLine(X-k,Y+k,X+k,Y-k,s(44))
            q=skia.Path();q.addArc(skia.Rect.MakeXYWH(cx-r*.46,cy+r*.30,r*.92,r*.7),200,140);c.drawPath(q,s(46))
    g=tegnet(fn,2.0);n=stoej(W,H,60,4,2);return g*(.80+.32*n)
@billede('glad')
def _(): return B_(smil(0),bund=.007,rille=.7)
@billede('doed')
def _(): return B_(smil(1),bund=.007,rille=.7)
skift('glad',4.08,.44,'hvirvel',c=SM[:2],v=2.2,zoom=(1.,1.03));skift('doed',4.60,.12,'ryst',k=40.,n=3,zoom=(1.03,1.03));stoed(4.60,12,0.)
@over(4.90,5.52)
def _(L,t):
    k=ud(d_(t,4.93,5.02));q=ind(d_(t,5.36,5.50));laeg_ting(L,plaster(),SM[0]+118+q*700,SM[1]-272-q*900,330*(1+.9*(1-k)),v=-24-30*(1-k)+q*90,z=.02+1.*(1-k)+q,alfa=min(1,k*1.5),vel=(q*90,-q*120))
stoed(5.02,22);lampe(5.0,5.03,1.,1.45);lampe(5.03,5.40,1.45,1.)
@liv('doed')
def _(X,t):
    if 5.0<=t<5.30: X.z=X.z+math.sin(math.pi*d_(t,5.0,5.26))*170*SP().u**1.5
# ------------------------------------------------------------------ 4. haandjernene ryger af. "jagad": en kugle bliver jagtet
HJ=(540.,1130.,860.)
@billede('jern')
def _(): return kantpels(np.clip(plac(raafri('haandjern')[1],*HJ),0,1),24.,.9,.015,.0018,seed=2,antal=.50)
skift('jern',5.46,.24,'ring',c=(540.,1130.),z=120.,zoom=(1.,1.03));stoed(5.46,14)
def _mjern(t): e=blod(d_(t,5.72,5.94));u=ind(d_(t,6.00,6.24));return 560+20*math.sin(t*5)-u*60,mix(180,960,e)-u*1500,0+6*math.sin(t*8)*(1-e),230,.45+u*.6
magnet(5.66,6.30,_mjern,R=190.,kraft=.5)
@over(5.36,6.30)
def _(L,t):
    k=ud(d_(t,5.38,5.46));u=ind(d_(t,6.00,6.24));du=u-ind(d_(t-1/30,6.00,6.24));g=blod(d_(t,5.93,6.0))*.25;laeg_ting(L,ting('haandjern',maet=.35,lys=1.25),HJ[0]-u*60,HJ[1]-u*1500-g*60,HJ[2]*(1+.45*(1-k)),v=-10*(1-k)-g*40-u*30,z=.03+.8*(1-k)+g+u*.6,vel=(0,-du*1500))
def bane(P,n=240):
    """bloed kurve gennem punkterne: (n,2)"""
    P=np.array(P,float);P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);U=[];m=len(P)-3
    for i in range(n): u=i/(n-1)*m;k=min(m-1,int(u));f=u-k;a,b,c,d=P[k:k+4];U.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    return np.array(U)
@nb.njit(fastmath=True,cache=True)
def _naer(x,y,B,U,D_):
    for i in range(len(x)):
        m=1e12;k=0
        for j in range(len(B)):
            dx=x[i]-B[j,0];dy=y[i]-B[j,1];d=dx*dx+dy*dy
            if d<m: m=d;k=j
        U[i]=k/(len(B)-1.);D_[i]=math.sqrt(m)
def naer(x,y,B): u=np.empty(len(x),f32);d=np.empty(len(x),f32);_naer(x.astype(np.float64),y.astype(np.float64),B.astype(np.float64),u,d);return u,d
BJ=bane([(-140,760),(330,740),(860,800),(905,1010),(560,1090),(190,1180),(230,1400),(640,1450),(1240,1360)])
@R1
def _nj(): P=pic('felt3');return naer(P.x,P.y,BJ)
@billede('felt3')
def _():
    """en vej af spaaner langs kuglens bane; resten af bordet er toemt"""
    m=np.ones((H,W),np.uint8);cv2.polylines(m,[BJ.astype(np.int32)],False,0,3);d=cv2.distanceTransform(m,cv2.DIST_L2,5);return B_((.55*np.exp(-np.power(d/(112*(.62+.76*stoej(W,H,90,16,2))),2.6))).astype(f32),rille=.55,bund=.003,base=lambda x,y:-.25+.5*np.sin(y/520.+x/900.),glans=.4,s1=30.,s2=30.,antal=.56)
skift('felt3',6.34,.30,'fald',zoom=(1.,1.02))
_uj=lambda t,d=0.:max(0.,(t-d-6.30)/.80)**1.12*1.02
def plov(X,t,u_i,d_i,B,u,R=58.):
    """noget har koert ad banen B til punktet u: spaanerne ligger som en vold paa hver side"""
    k=np.clip((u-u_i)*len(B)/9.,0,1);j=np.clip((u_i*(len(B)-1)).astype(int),0,len(B)-1);dx=X.x-B[j,0];dy=X.y-B[j,1];d=np.maximum(d_i,1e-3);p=2.6;d2=(d**p+(R*k)**p)**(1/p);X.x=X.x+dx/d*(d2-d);X.y=X.y+dy/d*(d2-d);X.z=X.z+np.sin(np.pi*k)*40*np.exp(-d/70)*SP().u
@liv('felt3')
def _(X,t):
    if t<6.30: return
    u,d=_nj();plov(X,t,u,d,BJ,_uj(t))
@over(6.28,7.14)
def _(L,t):
    n=len(BJ)-1;f=lambda u:BJ[min(n,max(0,int(u*n)))]
    for i in range(9):                                                                             # jaegerne
        r=np.random.default_rng(i+3);u=_uj(t,.20+.035*i+.02*r.random());
        if 0<u<.99: p=f(u);v=(p-f(u-.012))*1.2;o=r.normal(0,16,2);laeg_ting(L,kugle(),p[0]+o[0],p[1]+o[1],58,z=.03,vel=tuple(v),lys=.62)
    u=_uj(t)
    if u<.99: p=f(u);v=(p-f(u-.012))*1.2;laeg_ting(L,kugle(),p[0],p[1],118,z=.03,vel=tuple(v),lys=1.15)
# ------------------------------------------------------------------ 5. Stockholm: redningskransen fra havnen, og saa tre kroner
@functools.lru_cache(1)
def krans():
    I=cv2.imread(MFOTO+'redningskrans.webp').astype(f32)/255;h,w=I.shape[:2];y,x=np.mgrid[0:h,0:w].astype(f32);r=np.hypot((x-494)/297,(y-355)/296);a=np.clip((1-r)*150,0,1)*np.clip((r-.595)*150,0,1);I=I[...,::-1];m=(a>.9)&(I.max(2)-I.min(2)<.22)&(I.mean(2)>.55);hv=np.percentile(I[m],70,axis=0);I=np.clip((I/hv-.10)/.88,0,1)*.93;rd=np.clip((I[...,0]-I[...,1]-.16)/.16,0,1);I[...,2]=I[...,2]*(1-rd)+(I[...,1]*.80)*rd;I[...,1]*=1-.28*rd;return Ting(I=I,a=a,maet=1.0,gam=1.05,lys=1.0,skaer=(190,52,798,658))
RG=(470.,1130.,700.)
@billede('kransen')
def _():
    r=np.hypot(XX-RG[0],YY-RG[1]);m=((r<RG[2]/2)&(r>RG[2]*.30)).astype(f32);return kantpels(m,22.,.9,.015,.0018,seed=12,antal=.42)
skift('kransen',7.66,.40,'sug',c=(470.,1130.),r=120.,zoom=(1.,1.03));stoed(7.66,18,0.)
def _xk(t): return mix(-820,0,blod(d_(t,7.10,7.62)))+ind(d_(t,7.86,8.06))*1500
magnet(7.08,8.06,lambda t:(RG[0]+RG[2]/2+205+_xk(t),RG[1]+12*math.sin(t*7),90+4*math.sin(t*6),215,.30),R=150.,kraft=.3)
@over(7.08,8.06)
def _(L,t): x=_xk(t);laeg_ting(L,krans(),RG[0]+x,RG[1],RG[2],v=(x*.12) if t<7.8 else x*.05,z=.03+.12*(1-d_(t,7.56,7.66)),vel=(x-_xk(t-1/30),0))
KN=[(300.,930.),(780.,930.),(540.,1345.)]
def krone(c,x,y,b,k=1.):
    """svensk krone: buer, perler og kugle paa toppen"""
    s=b/400.;c.save();c.translate(x,y);c.scale(s,s);p=lambda v,**q:skia.Paint(AntiAlias=True,Color=0xFF000000|int(v*k*255)*0x010101,**q);q=skia.Path();q.moveTo(-150,120);q.lineTo(-188,-70);q.lineTo(-104,20);q.lineTo(-78,-120);q.lineTo(0,10);q.lineTo(78,-120);q.lineTo(104,20);q.lineTo(188,-70);q.lineTo(150,120);q.close();c.drawPath(q,p(.92));c.drawRoundRect(skia.Rect.MakeXYWH(-158,132,316,44),14,14,p(1.))
    for a,b_,r in((-188,-88,22),(-78,-142,24),(0,-14,18),(78,-142,24),(188,-88,22)): c.drawCircle(a,b_,r,p(1.))
    for a in(-96,-32,32,96): c.drawOval(skia.Rect.MakeXYWH(a-13,82,26,30),p(0.))
    c.restore()
def _kroner(c): [krone(c,*q,430) for q in KN]
@billede('kroner')
def _(): return B_(tegnet(_kroner,1.6)*(.8+.3*stoej(W,H,50,5,2)),bund=.007,rille=.8)
TK=[O('sthlm',6)+.02,O('sthlm',7)+.02,O('sthlm',8)+.02]
skift('kroner',TK[0],.24,'fald',zoom=(1.,1.05))
@liv('kroner')
def _(X,t):
    """en krone pr. ord: vem - som - gaeller"""
    P=pic('kroner');g=np.where((P.y<1140)&(P.x>540)&(P.y>740),1,np.where((P.y>1150)&(P.y<1560)&(np.abs(P.x-540)<230),2,0))
    for j in(1,2):
        q=d_(t,TK[j]-.17,TK[j]);m=g==j
        if t<TK[j]: e=np.clip((q-.25*SP().u[m])/.75,0,1);X.x[m]=P.x[m];X.y[m]=P.y[m]-(1-e*e)*1900
for i in range(3): stoed(TK[i],(10,12,16)[i])

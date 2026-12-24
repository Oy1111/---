"""18,77-34,62: rulleoejne, 63 AMG, startknap, daekspor, aeslet, galaksen, stjernerne, STOP, stiletten, kaederne, BESTIES"""
from sc_b import *
IND=lambda t,a,b:blod(d_(t,a,b))
def slaaet(t,t0,d=.07): return ud(d_(t,t0-d,t0))                     # 0->1: en ting, der bliver smaekket ned praecis paa t0
@billede('tomt')
def _(): P=B_(np.full((H,W),.12,f32)*(.6+.8*stoej(W,H,240,4,2)),antal=.15,base=lambda x,y:.4+1.2*np.sin(x/400.+y/700.),s1=30.,s2=30.);P.t=P.t*1.1;return P
# ------------------------------------------------------------------ 12. "Alle vendt' oeje, fra sekundet vi traadt' ind"
MO=(540.,1165.)
@R1
def oejne():
    r=np.random.default_rng(12);U=[]
    for d,n in((205,6),(165,8),(130,10),(100,16),(74,20)):
        for _ in range(900):
            if n<=0: break
            x,y=r.uniform(d*.5+18,W-d*.5-18),r.uniform(735+d*.5,1660-d*.4)
            if math.hypot(x-MO[0],(y-MO[1])*.92)<215+d*.5: continue
            if all(math.hypot(x-a,y-b)>(d+e)*.5+9 for a,b,e,_ in U): U.append((x,y,d,r.random()));n-=1
    return U
skift('tomt',18.86,.26,'ring',c=(540.,1200.),z=140.,zoom=(1.,1.03));stoed(18.80,9)
def _mo(t): e=IND(t,19.36,20.10);n=slaaet(t,20.38,.10);return mix(-330,MO[0],e),MO[1]-120-40*math.sin(math.pi*e)+20*n,mix(-28,0,e)+4*math.sin(t*7)*(1-e),196*(1+.05*n),mix(.75,.12,n)
@over(18.66,20.62)
def _(L,t):
    U=oejne();mx,my=_mo(t)[:2];hop=math.exp(-12*(t-20.38))*math.sin(26*(t-20.38)) if t>20.38 else 0.
    for i,(x,y,d,u) in enumerate(U):
        t0=18.68+.17*u;k=min(1.,d_(t,t0,t0+.10));q=ind(d_(t,20.44+.06*u,20.56+.06*u))
        if k<=0 or q>=1: continue
        s=(1+.22*math.sin(math.pi*k))*ud(k)*(1-q);w0=2*math.pi*((u*7.3)%1);w1=math.atan2(my+100-y,mx-x);sp=blod(d_(t,18.99+.05*u,19.26+.05*u));dv=(w1-w0+math.pi)%(2*math.pi)-math.pi;w=w0+(dv+2*math.pi*(1 if i%2 else -1))*sp;R_o=900 if t<19.3 else max(math.hypot(mx-x,my+100-y),30.);rulleoeje(L,x,y-hop*26*(1-u*.5),d*s,(x+R_o*math.cos(w),y+R_o*math.sin(w)),z=.04+abs(hop)*.3)
magnet(19.34,20.62,lambda t:(lambda q:(q[0],q[1]-ind(d_(t,20.46,20.62))*1500,*q[2:]))(_mo(t)),R=150.,kraft=.4);stoed(20.38,15)
# ------------------------------------------------------------------ 13. "Soixante trois, skwa skwa skwa": 63 og AMG i krom, tre brag gaar ud gennem spaanerne
C63=(540.,1075.);TS=[O('63',2),O('63',3),O('63',4)]
@billede('f63')
def _():
    r=np.hypot(XX-C63[0],YY-C63[1]-60);return B_((.50*np.exp(-np.power(r/(500*(.80+.40*stoej(W,H,170,33,2))),2.6))).astype(f32),rille=.9,bund=.003,rn=18,base=lambda x,y:np.arctan2(y-C63[1]-60,x-C63[0])+.0,glans=.4,s1=30.,s2=30.,antal=.60)
skift('f63',20.56,.30,'spraeng',c=(540.,1150.),k=1.0,zoom=(1.,1.03))
@functools.lru_cache(4)
def ciffer(s,st='krom',ft='inter-600',h=760,sk=1.10,fas=26,**k):
    f=skia.Font(tf(ft),h);b=f.measureText(s)*sk;w=int(b+90);hh=int(h*.727+90)
    def fn(c): c.save();c.translate(45,hh-45);c.scale(sk,1);c.drawString(s,0,0,f,P_(1.));c.restore()
    return metal(form(w,hh,fn),fas,st,**k)
@R1
def amg(): m=logomaske('amg',1500);m=cv2.copyMakeBorder(m,20,20,20,20,cv2.BORDER_CONSTANT,value=0);return metal(m,9,'krom')
def ringe(X,t,cx,cy,tider,fart=2500.,hoej=150.,skub=90.,br=95.):
    d=np.hypot(X.x-cx,X.y-cy)+1e-3
    for tk in tider:
        if t<tk or t>tk+.8: continue
        r=(t-tk)*fart+120;g=np.exp(-((d-r)/br)**2)*math.exp(-1.6*(t-tk));X.x=X.x+(X.x-cx)/d*g*skub;X.y=X.y+(X.y-cy)/d*g*skub;X.z=X.z+g*hoej*(.3+SP().u)
@liv('f63')
def _(X,t): ringe(X,t,C63[0],C63[1]+60,TS+[O('63',0)+.02,O('63',1)])
@over(20.42,22.36)
def _(L,t):
    a,b=O('63',0)+.02,O('63',1);k1,k2=slaaet(t,a),slaaet(t,b);k3=slaaet(t,TS[0]);pu=slag(t,TS,8.) if t>=TS[0] else 0.;q=ind(d_(t,22.22,22.36));s=(1+.055*pu)*(1-.35*q)
    if k1>0: laeg_ting(L,ciffer('6'),C63[0]-212*s,C63[1],405*s*(1+.7*(1-k1)),z=.05+.8*(1-k1)+.12*pu,alfa=min(1,k1*2)*(1-q),lys=1+.35*pu)
    if k2>0: laeg_ting(L,ciffer('3'),C63[0]+204*s,C63[1],392*s*(1+.7*(1-k2)),z=.05+.8*(1-k2)+.12*pu,alfa=min(1,k2*2)*(1-q),lys=1+.35*pu)
    if k3>0: laeg_ting(L,amg(),C63[0],C63[1]+390*s,800*s*(1+.6*(1-k3)),z=.04+.7*(1-k3)+.08*pu,alfa=min(1,k3*2)*(1-q),lys=1.05+.4*pu)
    for i,tk in enumerate(TS): glimt(L,(338,880,560)[i],(880,868,1455)[i],250,math.exp(-7*(t-tk))*.9 if t>=tk else 0,18*i)
for i,q in enumerate([O('63',0)+.02,O('63',1)]+TS): stoed(q,(14,14,20,18,20)[i],(None,0.,None,0.,None)[i])
for q in TS: lampe(q-.01,q+.01,1.,1.55);lampe(q+.02,q+.20,1.55,1.)
# ------------------------------------------------------------------ 14. "Push til' start": knappen
KP=(540.,1165.,640.)
@billede('knap')
def _(): r=np.hypot(XX-KP[0],YY-KP[1]);return kantpels((r<KP[2]/2).astype(f32),26.,.95,.02,.003,seed=22,antal=.55)
TP=O('push',2)+.02
skift('knap',22.34,.20,'sug',c=KP[:2],r=160.,zoom=(1.,1.04));stoed(22.34,12)
@liv('knap')
def _(X,t):
    ringe(X,t,KP[0],KP[1],[TP],3000.,200.,150.,120.)
    if t>TP: X.x=X.x+math.sin(t*190)*3.;X.y=X.y+math.cos(t*170)*3.
@over(22.24,23.10)
def _(L,t):
    k=slaaet(t,22.33);p=d_(t,TP-.05,TP)*(1-d_(t,TP+.10,TP+.18));q=ind(d_(t,22.92,23.06));r=math.sin(t*180)*2.4*(t>TP);laeg_ting(L,knap(),KP[0]+r,KP[1]+r*.7+q*1300,KP[2]*(1+.6*(1-k))*(1-.045*p),z=.10+.8*(1-k)-.08*p,alfa=min(1,k*2),lys=1.05+.30*(t>=TP)*math.exp(-5*max(0,t-TP)));e=(t>=TP)*(1-q)
    if e: g=.6+.8*math.exp(-6*(t-TP));lysplet(L,KP[0],KP[1],360,.17*g*e,(1.,.03,.02));lysplet(L,KP[0],KP[1],640,.055*g*e,(1.,.05,.03))
stoed(TP,24)
# ------------------------------------------------------------------ 15. "Man er vaek herfra": to daekspor gennem hele billedet
@billede('fspor')
def _(): return B_((feltlys(.50,51)*np.exp(-np.power(np.abs(XX-495)/430.,5))*np.clip((YY-420)/420,.10,1)).astype(f32),rille=.55,bund=.003,base=lambda x,y:.15+.5*np.sin(x/600.),glans=.4,s1=30.,s2=30.,antal=.66)
skift('fspor',22.98,.16,'stig',zoom=(1.,1.05))
SPO=[bane([(170,2200),(230,1800),(300,1400),(300,1050),(240,700),(250,300),(330,-200)]),bane([(560,2200),(640,1800),(730,1400),(740,1050),(690,700),(690,300),(760,-200)])]
@R1
def _nsp(): P=pic('fspor');return [naer(P.x,P.y,b) for b in SPO]
_usp=lambda t:ud(d_(t,O('vaek',1)-.04,O('vaek',2)+.10))*1.02
def daekspor(X,t,Ns,B,u,R=62.):
    for (ui,di),b in zip(Ns,B): 
        plov(X,t,ui,di,b,u,R)
@liv('fspor')
def _(X,t):
    u=_usp(t)
    if u<=0: return
    P=pic('fspor');R=66.
    for (ui,di),b in zip(_nsp(),SPO):
        L_=2550.;s=ui*L_;j=np.clip((ui*(len(b)-1)).astype(int),1,len(b)-1);tx,ty=b[j,0]-b[j-1,0],b[j,1]-b[j-1,1];l=np.hypot(tx,ty);sd=((P.x-b[j,0])*(-ty)+(P.y-b[j,1])*tx)/l;m=(((s+np.abs(sd)*.75)%46)<21)&(di<R-6)|(np.abs(np.abs(sd)-26)<4)
        k=np.clip((u-ui)*40,0,1);d=np.maximum(di,1e-3);ud_=(di<R)&~m;f=np.where(ud_,1.,0.);nx,ny=(X.x-b[j,0])/d,(X.y-b[j,1])/d;mv=(R+6+SP().v**2*46-di)*f*k;X.x=X.x+nx*mv;X.y=X.y+ny*mv;X.z=X.z+np.sin(np.pi*k)*150*SP().u*(di<R+50);X.t=np.where(m&(di<R)&(k>0),X.t*.55,X.t)
@over(22.95,23.75)
def _(L,t):
    u=_usp(t)
    if 0<u<1.0:
        for b in SPO: p=b[min(len(b)-1,int(u*(len(b)-1)))];lysplet(L,p[0],p[1]-60,60,1.0,(1.,.03,.015));lysplet(L,p[0],p[1]-40,230,.20,(1.,.03,.015))
stoed(23.22,16)
# ------------------------------------------------------------------ 16. "Ma kat fhamsh kil hmar": aeslet
@billede('aesel')
def _():
    g,a=fritoner('aesel',285,520,1.12,540,1275,gam=1.15,lo=1,hi=98,k=3.,clahe=.45);n=stoej(W,H,40,8,2)*90;return B_(g*np.clip((1745-YY-n)/150,0,1)*np.clip((YY-694-n*.3)/30,0,1),bund=.005,rille=.35,base=lambda x,y:1.4+.2*np.sin(x/200.),antal=.95)
skift('aesel',23.84,.32,'hvirvel',c=(540.,1200.),v=-2.4,zoom=(1.,1.05));stoed(23.84,11)
@liv('aesel')
def _(X,t):
    P=pic('aesel');f=lambda px,py:(540+(px-285)*1.12,1275+(py-520)*1.12)
    for (bx,by),(cx,cy,rx,ry),sg,t0 in(((170,225),(100,110,150,165),1,24.45),((385,235),(462,140,130,150),-1,24.45),((385,235),(462,140,130,150),-1,24.10)):
        BX,BY=f(bx,by);CX,CY=f(cx,cy);w=np.clip(1.7-1.2*np.sqrt(((P.x-CX)/rx)**2+((P.y-CY)/ry)**2),0,1);dt=t-t0+.03
        if dt<0 or dt>.42: continue
        v=sg*math.radians(24)*math.sin(dt*math.pi*2/.21)*math.exp(-5*dt)*w;dx,dy=X.x-BX,X.y-BY;c,q=np.cos(v),np.sin(v);X.x=BX+dx*c-dy*q;X.y=BY+dx*q+dy*c
stoed(24.45,12)
# ------------------------------------------------------------------ 17. "Oh my god, deep in space": lampen gaar ned, og galaksen drejer
GA=(540.,1150.)
@billede('rum')
def _():
    I=cv2.imread(MFOTO+'galakse.webp').astype(f32)/255;g=np.power(I[...,::-1],2.2)@f32((.2126,.7152,.0722));q=plac(g,GA[0],GA[1],2150,.49,.51);r=np.hypot(XX-GA[0],YY-GA[1]);q=toner(q,None,lo=25,hi=99.6,gam=2.1,clahe=.45,k=3.5)*np.clip(1.30-r/900,.02,1)+.9*np.exp(-(r/60)**2);return B_(np.clip(q,0,1),bund=.0035,rille=.45,gam=1.05,s1=2.4,s2=6.,base=lambda x,y:np.arctan2(y-GA[1],x-GA[0])+1.45,antal=.97)
skift('rum',25.16,.40,'hvirvel',c=GA,v=3.4,zoom=(1.,1.09))
@liv('rum')
def _(X,t):
    dx,dy=X.x-GA[0],X.y-GA[1];r=np.hypot(dx,dy);v=-(t-25.16)*(.62/(1+r/420.));c,s=np.cos(v),np.sin(v);X.x=GA[0]+dx*c-dy*s;X.y=GA[1]+dx*s+dy*c;X.a=X.a+v.astype(f32);X.t=X.t*(1+.25*np.sin(t*9+SP().u*60))
lampe(24.92,25.16,1.,.80);lampe(27.86,28.02,.80,1.)
@over(24.98,26.42)
def _(L,t): k=d_(t,25.0,25.2)*(1-d_(t,26.30,26.42));z=1+2.4*ind(d_(t,26.06,26.42));lysplet(L,GA[0],GA[1],70*z,.95*k,(1.,.90,.74));lysplet(L,GA[0],GA[1],260*z,.07*k,(.62,.76,1.))
# ------------------------------------------------------------------ 18. "Man er made in stars": D1ma af stjerner
DS=1.5;_dx=lambda x:540+(x-352)*DS;_dy=lambda y:716+(y-42)*DS
@R1
def _d1m():
    """D1mas silhuet fra coveret til "Tom Indeni" (boellehat, maske, snore): (hele figuren, lyset i hat, maske og snore)"""
    hat=[(258,66),(285,48),(330,40),(372,50),(392,74),(410,112),(441,124),(468,143),(469,162),(450,183),(420,200),(414,250),(300,268),(262,251),(225,241),(198,225),(188,205),(201,184),(232,138),(246,100)];v=[(262,244),(243,264),(212,305),(166,342),(130,380),(102,430),(81,484),(64,560),(53,640),(47,720),(50,900)];h=[(704-x,y) for x,y in v]
    def fn(c):
        for P in(bane(hat+[hat[0]],160),np.vstack([bane(v,120),bane(h,120)[::-1]])):
            q=skia.Path();q.moveTo(_dx(P[0][0]),_dy(P[0][1]));[q.lineTo(_dx(x),_dy(y)) for x,y in P[1:]];q.close();c.drawPath(q,P_(1.))
    m=tegnet(fn,1.2);G=cv2.imread(RAP+'d1ma-tom-indeni.jpg')[180:1000,40:560].astype(f32).mean(2)/255;hh,ww=G.shape;y,x=np.mgrid[0:hh,0:ww].astype(f32);w=np.where(y<232,1.,np.clip((92-np.abs(x-352))/20,0,1)*np.clip((470-y)/40,0,1));q=np.clip((G-.10)/.46,0,1)**.85*w;q=cv2.warpAffine(cv2.GaussianBlur(q,(0,0),.6),f32([[DS,0,_dx(0)],[0,DS,_dy(0)]]),(W,H),flags=cv2.INTER_CUBIC);i=cv2.erode(m,np.ones((9,9),np.uint8));return m,np.clip(q,0,1)*cv2.GaussianBlur(i,(0,0),2.)
@billede('stjerner')
def _():
    m,q=_d1m();d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5);n=stoej(W,H,150,44,2);L=np.maximum(q*.92,(.82*np.exp(-np.power(d/(36+86*n),1.2))+.006)*(m<.5));g=cv2.GaussianBlur(d,(0,0),7);gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=5);v=np.arctan2(gy,gx).astype(f32)
    P=B_(np.clip(L,0,1),bund=.0022,rille=.55,gam=.9,antal=.62);iy,ix=np.clip(P.y.astype(int),0,H-1),np.clip(P.x.astype(int),0,W-1);u=m[iy,ix]<.5;P.a=np.where(u,bland_vinkel(P.a,v[iy,ix]+.20*SP().va,np.full(N,.96,f32)),P.a).astype(f32);return P
skift('stjerner',26.52,.46,'dyk',c=(540.,1150.),s=4.,zoom=(1.,1.05))
@R1
def _stj():
    """stjernerne inde i ham (og nogle faa rundt om): (x, y, u, inde)"""
    m,q=_d1m();i=cv2.erode((m>.5).astype(np.uint8),np.ones((61,61),np.uint8));r=np.random.default_rng(12);U=[]
    for n,k,sted in((34,0,1),(16,1,0)):
        for _ in range(4000):
            if n<=0: break
            x,y=r.uniform(50,1030),r.uniform(1085 if sted else 700,1790);
            if (i[int(y),int(x)]>0)!=bool(sted) or (not sted and m[int(y),int(x)]>.5) or (sted and abs(x-540)<85 and y<1370) or any(math.hypot(x-a,y-b)<78 for a,b,*_ in U): continue
            U.append((x,y,r.random(),sted));n-=1
    return U
@over(26.46,28.0)
def _(L,t):
    b=1-d_(t,27.86,28.0);T_=O('stars',4)
    for i,(x,y,u,inde) in enumerate(_stj()):
        t0=26.62+.52*u;k=ud(d_(t,t0,t0+.12));p=math.exp(-3.6*(t-T_-.05*u)) if t>T_+.05*u else 0;g=(.20+.20*max(0,math.sin(t*(3+4*u)+u*40))**2+p*(.35+.55*u**2))*(1 if inde else .45);f=(.86,.93,1.) if i%3 else (1.,.90,.72);lysplet(L,x,y,3.2+2.6*u,1.5*k*b,f);glimt(L,x,y,(64+130*u*u)*(1+.7*p),g*k*b,0,f)
stoed(O('stars',4),10)
# ------------------------------------------------------------------ 19. "Ho-Ho-Hold up, vent lige": STOP, og alt haenger stille i luften
SG=(540.,1165.);TH=(28.04,28.24,28.46)
@R1
def stop():
    I=cv2.imread(fil('stop'),-1);a=I[...,3];o=cv2.morphologyEx(cv2.copyMakeBorder(a,80,80,80,80,cv2.BORDER_CONSTANT,value=0),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(151,151)))[80:-80,80:-80];a=cv2.GaussianBlur(np.minimum(a,cv2.dilate(o,np.ones((5,5),np.uint8))),(0,0),.8);ys,xs=np.where(a>128);I=I[ys.min():ys.max(),xs.min():xs.max()];a=a[ys.min():ys.max(),xs.min():xs.max()];J=I[...,2::-1].astype(f32)/255;return Ting(I=np.clip((J-.06)*1.12,0,1),a=a.astype(f32)/255,maet=1.35,gam=1.05,lys=1.1)
@billede('hold')
def _(): r=np.hypot(XX-SG[0],YY-SG[1]);return B_((.56*np.exp(-np.power(r/(500*(.82+.36*stoej(W,H,120,61,2))),4.))).astype(f32),rille=.8,bund=.003,base=lambda x,y:np.arctan2(y-SG[1],x-SG[0]),glans=.4,s1=30.,s2=30.,antal=.58)
skift('hold',28.06,.20,'spraeng',c=SG,k=1.2,zoom=(1.,1.02))
def _svaev(t): return blod(d_(t,28.64,29.10))*(1-ind(d_(t,29.68,29.80)))
@liv('hold')
def _(X,t):
    ringe(X,t,SG[0],SG[1],TH,2700.,190.,130.,110.);k=_svaev(t)
    if k>0: u,v=SP().u,SP().v;h=(u**1.5)*430*k;X.z=X.z+h;X.y=X.y-h*.55+np.sin(t*1.5+v*40)*9*k;X.x=X.x+np.cos(t*1.2+u*50)*9*k+(X.x-540)*.10*k*u;X.a=(X.a+(v-.5)*k*(1.6+.9*(t-28.7))).astype(f32)
@over(27.94,29.96)
def _(L,t):
    n=sum(t>=q for q in TH);b=(0,470,610,770)[n];j=min(2,n);k=slaaet(t,TH[j],.08) if n<3 else 1.;q=max([math.exp(-13*(t-x))*(t>=x) for x in TH]+[0]);s=_svaev(t);e=ind(d_(t,29.72,29.90));B2=(470,610,770)[j] if n<3 and k>0 else b
    if n==0 and k<=0: return
    bb=mix(b if n else B2*1.5,B2,k) if n<3 else b;laeg_ting(L,stop(),SG[0]+6*math.sin(t*1.3)*s-e*1100,SG[1]-60*s+10*math.sin(t*2.1)*s,bb*(1+.05*q),v=(-7,5,0,0)[n]+3.5*math.sin((t-28.7)*1.7)*s-e*40,z=.05+.75*s+.5*(1-k if n<3 else 0),alfa=1 if n else min(1,k*2),vel=(-e*180,0))
for i,q in enumerate(TH): stoed(q,(15,17,24)[i])
# ------------------------------------------------------------------ 20. "Hvordan er den bitch saa sexy": magneten bliver selv trukket hen til den roede stilet
SH=(390.,1215.,690.)
@billede('hael')
def _(): return kantpels(np.clip(plac(raafri('stilet')[1],*SH),0,1),22.,.95,.03,.004,seed=31,antal=.46)
skift('hael',29.98,.28,'fald',zoom=(1.,1.03))
TX=O('sexy',5)+.02
def _mh(t):
    i=blod(d_(t,30.10,30.42));r=d_(t,30.50,31.02);g=ind(d_(t,31.0,TX));w=math.sin(t*52)*9*r*(1-g);q=ind(d_(t,31.56,31.74));x=mix(mix(1420,905,i),760,g)-28*r*(1-g)+w;y=mix(955,1010,g)+w*.6;return x+q*0,y-q*1400,mix(mix(150,112,i),98,g)+w*.4,198,.30-.18*g
@over(29.78,31.90)
def _(L,t):
    k=slaaet(t,29.98,.10);q=ind(d_(t,31.56,31.74));e=math.exp(-10*(t-TX))*math.sin(30*(t-TX)) if t>TX else 0;du=q-ind(d_(t-1/30,31.56,31.74));laeg_ting(L,ting('stilet',maet=1.15,lys=1.25),SH[0]+10*e,SH[1]-(1-k)*200-q*1400,SH[2]*(1+.4*(1-k)),v=-16*(1-k)+3*e,z=.05+.9*(1-k)+.05*abs(e),alfa=min(1,k*2),vel=(0,-du*1400))
    if t>TX: 
        for i,(x,y) in enumerate(((235,1000),(500,1385),(720,1010))): glimt(L,x,y,230,math.exp(-5*(t-TX-.05*i))*(t>TX+.05*i)*(1-q),12*i,(1.,.86,.82))
magnet(30.08,31.80,_mh,R=150.,kraft=.35);stoed(29.98,13);stoed(TX,20,180.)
# ------------------------------------------------------------------ 21. "mands drip saa heftig": Barres vedhaeng og en Rolex haenger i magneten
@functools.lru_cache(4)
def kaede(i):
    I=cv2.imread(fil('kaeder'),-1);h,w=I.shape[:2];M=np.zeros((h,w),np.uint8);n,l,st,_=cv2.connectedComponentsWithStats((I[...,3]>110).astype(np.uint8),connectivity=4);o=sorted(range(1,n),key=lambda q:-st[q][4])[:2];o=sorted(o,key=lambda q:st[q][0])
    if len(o)>1 and st[o[1]][4]>.2*st[o[0]][4]: M=(l==o[i]).astype(np.uint8)
    else: x,y=np.meshgrid(np.arange(w),np.arange(h));M=((x<452) if i==0 else (x>=452)).astype(np.uint8)
    a=I[...,3]*cv2.dilate(M,np.ones((3,3),np.uint8));ys,xs=np.where(a>110);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();J=I[y0:y1,x0:x1,2::-1].astype(f32)/255;return Ting(I=np.clip((J-.03)*1.12,0,1),a=a[y0:y1,x0:x1].astype(f32)/255,maet=1.05,lys=1.35,gam=1.05)
@R1
def rolex(): return Ting(fil=FO+'rolex.webp',lys=1.15,maet=1.1)
MD=(540.,872.,186.)
TD_=[O('drip',2)+.02,O('drip',4)+.02,O('drip',6)+.02]
@billede('drip')
def _(): return feltbillede([(MD[0]-.62*MD[2],MD[1]+1.04*MD[2],1.),(MD[0]+.62*MD[2],MD[1]+1.04*MD[2],-1.)],k=.60,r=330.,antal=.42,seed=9)
skift('drip',31.86,.26,'bolge',v=90.,z=120.,zoom=(1.,1.04))
magnet(31.66,33.40,lambda t:(MD[0],MD[1]-900*(1-blod(d_(t,31.70,31.92)))-1500*ind(d_(t,33.18,33.38)),2.5*math.sin(t*4),MD[2],.35),R=130.,kraft=.2,lag=6)
@over(31.9,33.40)
def _(L,t):
    op=1500*ind(d_(t,33.18,33.38));y0=MD[1]+1.04*MD[2]
    for T,x,b,tk,sd,uy,dx in((kaede(0),MD[0]-.62*MD[2]-105,400,TD_[0],-1,.02,-90),(kaede(1),MD[0]+.62*MD[2]+120,270,TD_[1],1,.03,130),(rolex(),MD[0]+8,262,TD_[2],0,.03,0)):
        k=blod(d_(t,tk-.16,tk));
        if t<tk-.16: continue
        e=math.exp(-3.2*(t-tk))*math.sin(11*(t-tk)) if t>tk else 0;q=1-k;laeg_ting(L,T,x+sd*q*520+dx*0,y0+42+q*620-op,b,v=9*e*(sd or 1)+sd*q*50,z=.06+.5*q,ux=.5,uy=uy,vel=(-sd*70*q*(k>0),-60*q))
        if t>tk-.02: g=math.exp(-4*(t-tk));h=b*T.h/T.w;r=np.random.default_rng(int(b))
        else: continue
        for i in range(5): u,w,f=r.random(3);glimt(L,x+(u-.5)*b*.7,y0+42+h*(.12+.70*w)-op,70+90*f,(g*.42+.22*max(0,math.sin(t*(5+5*f)+i*2))**4),0,(1.,.97,.92))
for i,q in enumerate(TD_): stoed(q,(12,15,19)[i])
# ------------------------------------------------------------------ 22. "Benefit bitches, ingen besties": to ens poler skubber hinanden vaek
BB=[(330.,1150.),(750.,1150.)]
@billede('best')
def _(): return feltbillede([(BB[0][0]-20,BB[0][1],1.),(BB[1][0]+20,BB[1][1],1.)],k=.52,r=400.,antal=.55,seed=17)
skift('best',33.36,.26,'stig',zoom=(1.,1.03))
@functools.lru_cache(2)
def halv(i):
    w,h=900,860;zz=[(450,0),(450,150),(520,215),(392,330),(512,450),(400,560),(470,680),(450,860)]
    def fn(c):
        c.save();q=skia.Path();q.moveTo(*zz[0]);[q.lineTo(*p) for p in zz[1:]]
        if i==0: q.lineTo(0,860);q.lineTo(0,0)
        else: q.lineTo(900,860);q.lineTo(900,0)
        q.close();c.clipPath(q,doAntiAlias=True);c.drawPath(hjertesti(450,470,800),P_(1.));c.restore()
    m=form(w,h,fn);g=form(w,h,lambda c:skrift_i(c,('BES','TIES')[i],(268,640)[i],470,150,'anton',sp=6,b=(230,250)[i]));T=metal(m,22,'guld',grav=g*m,dybde=.9,rund=0,puds=.004,seed=5+i);return T
TI=O('best',2)
def _bb(t,i):
    s=-1 if i==0 else 1;k=blod(d_(t,33.22,33.40));naer_=blod(d_(t,33.42,33.98));r=math.sin(t*47+i)*5*d_(t,33.70,33.98)*(t<TI);g=ud(d_(t,TI-.02,TI+.20));e=math.exp(-6*max(0,t-TI-.1));q=ind(d_(t,34.50,34.66));o=mix(170,34,naer_)+r;o=mix(o,218,g);return 540+s*o+s*q*800+s*(1-k)*900,1150+g*26*s,s*(3*(1-naer_)+20*g)+2*math.sin(t*3+i),k
@over(33.18,34.70)
def _(L,t):
    for i in(0,1): x,y,v,k=_bb(t,i);x1=_bb(t-1/30,i)[0];laeg_ting(L,halv(i),x,y,690,v=v,z=.06+.3*(1-k)+.12*(t>TI)*math.exp(-4*max(0,t-TI)),ux=.5,uy=.52,vel=(x-x1,0))
    for i,(x,y) in enumerate(((300,930),(800,960))): glimt(L,x,y,170,.6*math.exp(-6*max(0,t-TI))*(t>=TI),0,(1.,.85,.55))
@liv('best')
def _(X,t):
    if TI-.02<t<TI+.5: ringe(X,t,540.,1150.,[TI],2600.,170.,120.,110.)
stoed(33.40,9);stoed(TI,20,0.)

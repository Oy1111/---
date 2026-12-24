"""34,65-55,08: omkvaedet (sedler, hest, moenter, Nike, coveret, kortet, det hele) og slutkortet"""
from sc_c import *
import seddel,udklip
from numpy.random import default_rng as RG_
# ------------------------------------------------------------------ 23. "Come my way, lacag they come my way": rigtige danske sedler kommer flyvende
M1=(540.,1010.,215.)
@billede('penge')
def _(): return feltbillede([(M1[0]-.62*M1[2],M1[1]+1.04*M1[2],1.),(M1[0]+.62*M1[2],M1[1]+1.04*M1[2],-1.)],k=.58,r=430.,antal=.46,seed=23)
skift('penge',34.78,.30,'fej',fra=(540.,-300.),til=(540.,1500.),spred=120.,zoom=(1.,1.04))
def _mk1(t): e=IND(t,34.60,34.92);q=ind(d_(t,36.72,36.94));return M1[0]+7*math.sin(t*5),M1[1]-1300*(1-e)-1500*q,5*math.sin(t*4.4),M1[2]*(1+.03*slag(t,SLAG,7.)),.42
K1T=[34.98,35.09,35.20,35.31,35.50,35.62,35.79,35.90,36.01,36.20,36.31,36.42,36.56,36.66]
def _sed(i):
    r=RG_(500+i);w=math.radians((-172,-8,-150,-35,172,12,150,38,125,60,98,-165,-20,82)[i]+r.uniform(-5,5));R=(300,300,280,290,300,300,310,310,300,300,285,345,345,380)[i];v=(1000,500,200,1000,100,1000,500,1000,200,1000,50,1000,500,1000)[i];return w,R,v,r.uniform(-14,14),r.uniform(0,6.28),r.choice([-1,1]),r.uniform(0,1)
@over(34.60,37.0,1)
def _(L,t):
    q=ind(d_(t,36.72,36.94))
    def fn(c):
        for i,t0 in enumerate(K1T):
            if t<t0-.40: continue
            w,R,v,ro,fa,sg,u=_sed(i);k=d_(t,t0-.40,t0);e=k*k*(1.6-.6*k);D=1500*(1-e);cx,cy=M1[0],M1[1]+175;pu=math.exp(-9*(t-t0)) if t>t0 else 0;x=cx+math.cos(w+.5*(1-e)*sg)*(R+D);y=cy+math.sin(w+.5*(1-e)*sg)*(R*.86+D)-1500*q;rz=math.degrees(w)+ro+(180 if abs(w)>math.pi/2 else 0)+120*(1-e)*sg;fl=6*math.sin(t*9+fa);seddel.en(c,x,y,392*(1+.35*(1-e)+.05*pu),v,rx=24+fl+260*(1-e)*sg,ry=(20+fl)*(-1 if math.cos(w)<0 else 1)+300*(1-e),rz=rz,boej=.055+.03*math.sin(t*8+fa),fase=fa+t*7,n=(16,4),amb=.74)
    skialag(L,fn,z=.30,lys=1.10,skyg=.85)
magnet(34.60,36.96,_mk1,R=150.,kraft=.25,lag=5)
for q in(34.92,35.50,35.79,36.01,36.20,36.42): stoed(q,9)
# ------------------------------------------------------------------ 24. "I make 'em run my way": Muybridges hest galopperer efter magneten
HE=(395.,1200.,1.)
@R1
def _hest():
    U=[]
    for i in range(11):
        g=cv2.imread(MFOTO+'hest_%02d.webp'%i,0).astype(f32)/255;h,w=g.shape;g=g[14:206,8:332];m=np.clip((.40-cv2.GaussianBlur(cv2.resize(g,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),(0,0),1.6))/.10,0,1);n,l,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8));j=1+int(np.argmax(st[1:,4]));k=cv2.dilate((l==j).astype(np.uint8),np.ones((3,3),np.uint8));m=m*k
        for y in(158,163,168,172): pass
        ys,xs=np.where(m>.5);U.append((m,(xs.min()+xs.max())/2,m.shape[0]))
    return U
@functools.lru_cache(11)
def hest(i):
    m,cx,hh=_hest()[i];s=1010/ m.shape[1];q=np.clip(cv2.warpAffine(m,f32([[s,0,HE[0]-cx*s],[0,s,HE[1]-hh*.5*s]]),(W,H),flags=cv2.INTER_CUBIC),0,1);sh=cv2.GaussianBlur(q,(0,0),16);rel=np.clip(.62+1.5*(cv2.warpAffine(sh,f32([[1,0,14],[0,1,16]]),(W,H))-cv2.warpAffine(sh,f32([[1,0,-14],[0,1,-16]]),(W,H)))*-1,.34,1.25);jord=np.exp(-((YY-(HE[1]+hh*.5*s-22))/10)**2)*.0
    return B_(np.clip(q*rel*(1.05+.25*stoej(W,H,50,3,2))+jord,0,1),bund=.004,rille=.35,antal=.92,base=lambda x,y:0.*x+.02)
@billede('hest0')
def _(): return hest(0)
T2=36.94;PER=float(np.diff(SLAG).mean())
skift('hest0',T2,.28,'bolge',v=0.,z=130.,zoom=(1.,1.04))
@liv('hest0')
def _(X,t):
    if t<T2: return
    A=hest(int((t-T2)/PER*11+1e-4)%11);lo=A.t<.30;v=(t-T2)*1700*(.5+.9*SP().v);X.x=np.where(lo,(A.x-v)%(W+60)-30,A.x).astype(f32);X.y=np.where(lo,A.y,A.y-9*abs(math.sin(math.pi*(t-T2)/PER))).astype(f32);X.a=np.where(lo,.05*SP().va,A.a).astype(f32);X.t=A.t;X.alfa=A.al;X.vm=lo.astype(f32);X.z=np.zeros(N,f32)
def _mk2(t): e=blod(d_(t,36.90,37.14));q=ind(d_(t,38.80,38.98));p=math.sin(2*math.pi*(t-T2)/PER);return mix(1400,985,e)+12*p+q*600,1075-24*p,90+7*p,170,.45
magnet(36.88,39.0,_mk2,R=130.,kraft=.25)
# ------------------------------------------------------------------ 25. "Lacag they come my way": kroner, der haenger i kaede fra polerne
M3=(540.,835.,192.)
@billede('kaede')
def _(): return feltbillede([(M3[0]-.62*M3[2],M3[1]+1.04*M3[2],1.),(M3[0]+.62*M3[2],M3[1]+1.04*M3[2],-1.)],k=.60,r=300.,antal=.36,seed=29)
skift('kaede',39.03,.26,'hvirvel',c=(540.,1100.),v=2.,zoom=(1.,1.04))
MOE=[(0,20),(1,5),(0,10),(1,2),(0,5),(1,20),(0,2),(1,10),(0,20),(1,1)];T3=[39.05,39.19,39.36,39.45,39.54,39.65,39.76,39.87,39.98,40.09]
@over(38.95,40.45)
def _(L,t):
    q=ind(d_(t,40.22,40.40));n=[0,0];y=[M3[1]+1.04*M3[2]+26]*2;U=[]
    for (s,v),t0 in zip(MOE,T3):
        d=udklip.MM[v]*5.25;U.append((s,v,t0,y[s]+d/2,d,n[s]));y[s]+=d*.93;n[s]+=1
    def fn(c):
        for s,v,t0,yy,d,j in U:
            if t<t0-.26: continue
            k=d_(t,t0-.26,t0);e=k*k;sg=-1 if s==0 else 1;sv=sum(math.exp(-4*(t-a))*math.sin(12*(t-a)) for (b,_),a in zip(MOE,T3) if b==s and t>a)*(4+7*j)+5*math.sin(t*3.2+s*2)*(j+1)*.5;x=M3[0]+sg*.62*M3[2]+sv;x=x+sg*(1-e)*(620-60*j);udklip.moent(c,v,x,yy+(1-e)*(330-90*j)-q*1700,d*(1+.35*(1-e)),grader=(1-e)*540*sg+8*math.sin(t*6+j),rot=8*math.sin(j*2.1+t*2)+(1-e)*200)
    skialag(L,fn,z=.16,lys=1.12,skyg=.85)
magnet(38.94,40.42,lambda t:(M3[0],M3[1]-1000*(1-blod(d_(t,38.96,39.06)))-1700*ind(d_(t,40.22,40.40)),2*math.sin(t*4),M3[2],.35),R=130.,kraft=.2)
for q in T3[::2]: stoed(q,8)
# ------------------------------------------------------------------ 26. "I make 'em run my way": Nike-spor, ét pr. ord
@billede('spor')
def _():
    """feltet gaar op i sig selv: top og bund passer sammen, saa det kan rulle"""
    q=feltlys(.42,71);w=np.sin(np.pi*YY/H)**2;q=q*w+np.roll(q,H//2,0)*(1-w);q=q*1.25*np.exp(-np.power(np.abs(XX-540)/425.,5));return B_(q.astype(f32),rille=.55,bund=.003,base=lambda x,y:.5+.42*np.sin(2*np.pi*y/H+x/800.),glans=.4,s1=30.,s2=30.,antal=.72)
skift('spor',40.40,.20,'fald',zoom=(1.,1.03))
T4=[O('k4',i)+.02 for i in range(6)];SKR=268.;HH=float(H)
FOD=[((330,745)[i%2],1080.-SKR*i,(-6,7)[i%2],i%2) for i in range(6)]
def _rul(t):
    s=0.
    for i in range(5): s+=SKR*blod(d_(t,T4[i]+.015,T4[i+1]-.005))
    return s
@R1
def _saal():
    """Nike-saal set nedefra (venstre fod): kant, sildeben og swoosh. 0-1"""
    w,h=420,980
    def ydre(c,p,s=1.):
        q=skia.Path();c.save();c.translate(w/2,h/2);c.scale(s,s**.5 if s<1 else s);c.translate(-w/2,-h/2);q.moveTo(205,20);q.cubicTo(330,20,392,140,384,290);q.cubicTo(378,410,318,480,316,590);q.cubicTo(315,680,350,740,342,830);q.cubicTo(334,925,280,962,212,962);q.cubicTo(140,962,92,920,88,826);q.cubicTo(84,720,112,640,98,540);q.cubicTo(84,430,28,360,34,240);q.cubicTo(40,110,100,20,205,20);q.close();c.drawPath(q,p);c.restore();return q
    ud_=form(w,h,lambda c:ydre(c,P_(1.)));ind_=form(w,h,lambda c:ydre(c,P_(1.),.86))
    def riller_(c):
        for i in range(18): y=10+i*56;c.drawPath((lambda q:(q.moveTo(0,y+46),q.lineTo(105,y),q.lineTo(210,y+46),q.lineTo(315,y),q.lineTo(420,y+46),q)[-1])(skia.Path()),ST(1.,30))
    m=np.maximum(np.clip(ud_-ind_,0,1),ind_*form(w,h,riller_));f=form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(64,376,262,150),30,30,P_(1.)))*ind_;m=m*(1-f);sw=logomaske('nike',230);S=np.zeros((h,w),f32);S[395:395+sw.shape[0],80:80+sw.shape[1]]=sw[:h-395,:w-80];m=np.maximum(m,S*f);m=m*(1-form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(120,770,190,86),18,18,P_(1.))));return np.maximum(m,form(w,h,lambda c:skrift_i(c,'NIKE',214,842,82,'anton',sp=6))*ind_)
@R1
def _nf():
    """hvilke spaaner hvert spor rammer, i begge kopier af det rullende felt"""
    P=pic('spor');S=_saal();U=[]
    for i,(fx,fy,v,hj) in enumerate(FOD):
        M=plac(S,300,560,226,v=v,w=600,h=1120,flip=bool(hj));r=[]
        for n in(0,1):
            yy=P.y-n*HH-fy+560;xx=P.x-fx+300;ok=(yy>=0)&(yy<1119)&(xx>=0)&(xx<599);m=np.zeros(N,bool);m[ok]=M[yy[ok].astype(int),xx[ok].astype(int)]>.45;r.append((m,np.hypot(P.x-fx,(P.y-n*HH-fy)*.5)<190))
        U.append(r)
    return U
@liv('spor')
def _(X,t):
    if t<T4[0]-.02: return
    s=_rul(t);P=pic('spor');n=np.floor((P.y+s)/HH);y=P.y+s-n*HH;X.y=np.where(np.abs(X.y-P.y)<1.,y,X.y).astype(f32) if t<41.42 else (X.y+(y-P.y)).astype(f32);X.t=X.t.copy();X.z=X.z.copy();X.alfa=np.broadcast_to(X.alfa,(N,)).copy();u=SP().u
    for r,t0 in zip(_nf(),T4):
        if t<t0: continue
        k=min(1.,(t-t0)/.05);m=np.where(n<=0,r[0][0],r[1][0]);w=np.where(n<=0,r[0][1],r[1][1])&~m;X.alfa[m]*=1-.97*k;X.t=np.where(w,X.t*(1+.35*math.exp(-5*(t-t0))),X.t);X.z=X.z+w*math.sin(math.pi*min(1,(t-t0)/.28))*130*u*u
    X.alfa=X.alfa*np.clip((X.y-600)/230,.05,1);X.vm=np.full(N,.38,f32)
for q in T4: stoed(q,13)
# ------------------------------------------------------------------ 27. "Come-Come my way": coveret er revet over, og halvdelene klapper sammen med et lyn
CV=(540.,1180.,880.);TC=O('k5',2)+.02
@R1
def _revne():
    r=np.random.default_rng(14);P=[(362,-4)];x=362.
    for y in range(24,724,24): x+=r.normal(0,9)+(355-x)*.10;P.append((x,y))
    P.append((x,724));return np.array(P,float)
@functools.lru_cache(2)
def cover_(i):
    I=cv2.cvtColor(cv2.imread(RAP+'cover.jpg'),cv2.COLOR_BGR2RGB).astype(f32)/255;I=cv2.resize(I,(1440,1440),interpolation=cv2.INTER_CUBIC);h,w=I.shape[:2];y=np.arange(h);xr=np.interp(y,_revne()[:,1]*2,_revne()[:,0]*2);n1=cv2.GaussianBlur(np.random.default_rng(20+i).standard_normal(h).astype(f32),(1,0),sigmaX=1,sigmaY=7).ravel()*13;hv=9+6*np.interp(y,np.arange(0,h,40),np.random.default_rng(30+i).random(len(range(0,h,40))));x=np.arange(w)[None].astype(f32)
    if i==0: a=np.clip(xr[:,None]+n1[:,None]-x,0,1);k=np.clip(xr[:,None]+n1[:,None]-hv[:,None]-x,0,1)
    else: a=np.clip(x-xr[:,None]-n1[:,None],0,1);k=np.clip(x-xr[:,None]-n1[:,None]-hv[:,None],0,1)
    pa=(.86+.08*stoej(w,h,4,9,2))[...,None]*f32((1.,.98,.94));I=I*k[...,None]+pa*(1-k[...,None]);return Ting(I=np.clip(I,0,1),a=a.astype(f32),lys=1.55,gam=.90,mx=1500)
@billede('lyn')
def _():
    m=((np.abs(XX-CV[0])<CV[2]/2)&(np.abs(YY-CV[1])<CV[2]/2)).astype(f32);return kantpels(m,24.,.9,.03,.004,seed=41,antal=.50)
skift('lyn',TC,.42,'sug',c=(540.,1180.),r=150.,zoom=(1.,1.04));stoed(TC,24,0.)
def _lynkurve(t,seed):
    r=np.random.default_rng(seed);P=_revne();U=[]
    for x,y in P: U.append(((x-360)/720*CV[2]+CV[0]+r.normal(0,16),(y-360)/720*CV[2]+CV[1]))
    return U
def lyn(L,k,seed):
    if k<=.02: return
    U=_lynkurve(0,seed);kk=K();G=np.random.default_rng(seed)
    def fn(c):
        def gren(P,b):
            q=skia.Path();q.moveTo(*P[0]);[q.lineTo(*p) for p in P[1:]];c.drawPath(q,ST(1.,b))
        V=[kk.xy(*p) for p in U];gren(V,7)
        for _ in range(7):
            i=int(G.integers(2,len(V)-4));x,y=V[i];s=G.choice([-1,1]);R=[(x,y)]
            for _ in range(int(G.integers(3,7))): x+=s*G.uniform(14,52);y+=G.uniform(8,46);R.append((x,y))
            gren(R,3)
    g=tegnet(fn);L+=(g*4.5*k)[...,None]*f32((.86,.93,1.))+(bloed(g,10)*2.2*k)[...,None]*f32((.55,.74,1.))+(bloed(g,60)*2.4*k)[...,None]*f32((.38,.55,1.))
@over(41.30,43.98)
def _(L,t):
    e=ind(d_(t,41.60,TC))**1.3;i0=ud(d_(t,41.32,41.52));r=math.sin(t*55)*4*d_(t,41.75,TC)*(t<TC);b=math.exp(-9*(t-TC))*math.sin(34*(t-TC)) if t>TC else 0;q=ind(d_(t,43.80,43.96));pu=slag(t,[O('k5',3),O('k5',5),O('k5',7)],8.) if t>TC+.2 else 0
    for i in(0,1):
        s=-1 if i==0 else 1;o=(1-e)*(330+500*(1-i0))+(5+10*pu)+8*abs(b);e1=ind(d_(t-1/30,41.60,TC))**1.3;laeg_ting(L,cover_(i),CV[0]+s*(o+r)+s*q*900,CV[1]+4*b,CV[2],v=s*(7*(1-e)+.6+1.2*pu+20*q),z=.05+.35*(1-e)+.06*pu,vel=(-s*(e-e1)*330+s*q*60,0))
    if t>=TC-.03: lyn(L,max(math.exp(-6*(t-TC))*(1 if int(t*30)%3 else .55),.55*pu*(int(t*30)%2),.10*(math.sin(t*37)>.86)),int(t*15))
lampe(TC-.02,TC+.01,1.,1.9);lampe(TC+.02,TC+.35,1.9,1.)
for q in(O('k5',3),O('k5',5),O('k5',7)): stoed(q+.02,9,0.)
@liv('lyn')
def _(X,t): ringe(X,t,540.,1180.,[TC],2700.,200.,140.,120.)
# ------------------------------------------------------------------ 28. "I make 'em run my way": fra Stockholm til Koebenhavn langs feltlinjerne
GRAD=150.;KBH,STO=(12.57,55.68),(18.07,59.33)
def geo(lon,lat): return 440+(lon-KBH[0])*GRAD*.538,1450-(lat-KBH[1])*GRAD
@R1
def _land():
    U={int(k):[np.array(r) for r in v] for k,v in json.load(open(MFOTO+'norden.json')).items()}          # laengde og bredde, landenes ISO-numre
    def tegn_(ids):
        def fn(c):
            for i in ids:
                for R_ in U.get(i,[]):
                    x,y=geo(R_[:,0],R_[:,1])
                    if x.max()<-50 or x.min()>W+50 or y.max()<-50 or y.min()>H+50: continue
                    q=skia.Path();q.moveTo(float(x[0]),float(y[0]));[q.lineTo(float(a),float(b)) for a,b in zip(x[1:],y[1:])];q.close();c.drawPath(q,P_(1.))
        return tegnet(fn)
    return tegn_((208,)),tegn_((752,)),tegn_((578,246,276,616))
PK,PS=geo(*KBH),geo(*STO)
@billede('kort')
def _():
    d,s,o=_land();top=np.clip((YY-600)/160,.10,1);k=np.zeros((H,W),f32)
    for m,v in((d,1.),(s,.80),(o,.13)): e=cv2.GaussianBlur(m,(0,0),5);kn=np.clip(1-np.abs(e-.5)*3.2,0,1);k=np.maximum(k,m*(v*.62+.55*v*kn))
    sea=(1-np.maximum(np.maximum(d,s),o));k=k*1.15*(.8+.3*stoej(W,H,60,5,2))+sea*.022;return B_(np.clip(k*top,0,1),bund=.003,rille=.75,rn=20,s1=1.8,s2=4.,base=lambda x,y:np.arctan2(*felt(x,y,[(*PS,1.),(*PK,-1.)])[::-1]),antal=.90)
skift('kort',43.92,.32,'ring',c=PS,z=150.,zoom=(1.,1.05));stoed(43.92,11)
def feltbane(j):
    """feltlinje fra Stockholm til Koebenhavn som en bue; j = -1..1 hvor meget den bugter ud"""
    a,b=np.array(PS),np.array(PK);n=np.array([-(b-a)[1],(b-a)[0]])/np.linalg.norm(b-a);m=(a+b)/2;L_=np.linalg.norm(b-a);u=np.linspace(0,1,60)[:,None];return a+(b-a)*u+n*np.sin(np.pi*u)**.85*L_*.62*j
@R1
def skilt_(): return [_skilt('STOCKHOLM'),_skilt('KØBENHAVN')]
def _skilt(s):
    f=skia.Font(tf('inter-600'),92);b=f.measureText(s)+20*1;w,h=int(b+130),170;m=form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(5,5,w-10,h-10),34,34,P_(1.)));return metal(m,12,'staal',grav=form(w,h,lambda c:skrift_i(c,s,w/2,118,92,'inter-600',sp=3)),dybde=.9,seed=len(s)+3)
@functools.lru_cache(1)
def nipsenaal():
    """roed blank knappenaal set oppefra"""
    d=160;y,x=np.mgrid[0:d,0:d].astype(f32);x=(x+.5)/d*2-1;y=(y+.5)/d*2-1;r2=x*x+y*y;nz=np.sqrt(np.clip(1-r2,0,1));l=np.clip(x*LP[0]+y*LP[1]+nz*LP[2],0,1);hs=np.clip(x*HV[0]+y*HV[1]+nz*HV[2],0,1)**60;I=f32((.62,.012,.012))*(.22+.95*l)[...,None]+(hs*1.6)[...,None];a=np.clip((1-np.sqrt(r2))*d/2,0,1);T=Ting(I=np.zeros((d,d,3),f32),a=a);T.I=np.ascontiguousarray((I*a[...,None]).astype(f32));return T
@over(43.80,46.02)
def _(L,t):
    q=1-ind(d_(t,45.86,46.0));k=slaaet(t,43.96);k2=slaaet(t,44.24);n=0
    if k>0: laeg_ting(L,nipsenaal(),*PS,64*q*(1+.6*(1-k)),z=.10+.6*(1-k),alfa=min(1,k*2)*q);laeg_ting(L,skilt_()[0],PS[0]-190,PS[1]-78,360*(1+.4*(1-k)),v=-3,z=.05+.5*(1-k),alfa=min(1,k*2)*q)
    if k2>0: laeg_ting(L,nipsenaal(),*PK,64*q*(1+.6*(1-k2)),z=.10+.6*(1-k2),alfa=min(1,k2*2)*q);laeg_ting(L,skilt_()[1],PK[0]+150,PK[1]+84,360*(1+.4*(1-k2)),v=2,z=.05+.5*(1-k2),alfa=min(1,k2*2)*q)
    for j in range(5):
        B=feltbane((0,-.55,.55,-1.,1.)[j])
        for m in range(5):
            t0=44.36+.085*((j*3+m*5)%25)*.62;u=(t-t0)/.62
            if not 0<u<1: continue
            e=u*u*(1.7-.7*u);f=lambda e:B[min(59,int(e*59))]*(1-(e*59)%1)+B[min(59,int(e*59)+1)]*((e*59)%1);p=f(e);g=f(max(0,e-.05));laeg_ting(L,kugle(),p[0],p[1],50*min(1,(1-u)*8,u*8),z=.05,vel=tuple((p-g)*.9),lys=1.05,alfa=q)
stoed(44.24,9);stoed(45.68,12)
# ------------------------------------------------------------------ 29. "La-Lacag they come my way": alt fra filmen haenger paa magneten
M7=(540.,1120.,250.)
@billede('alt')
def _(): r=np.hypot(XX-M7[0],YY-M7[1]-60);return B_((.50*np.exp(-np.power(r/(590*(.82+.36*stoej(W,H,150,81,2))),3.2))).astype(f32),rille=.9,rn=20,bund=.003,base=lambda x,y:np.arctan2(y-M7[1]-60,x-M7[0]),glans=.4,s1=30.,s2=30.,antal=.50)
skift('alt',45.98,.36,'sug',c=(540.,1180.),r=170.,zoom=(1.,1.06))
T7=[45.90,46.02,46.12,46.24,46.34,46.43,46.52,46.61,46.71,46.82,46.93,47.05]
@R1
def _alle(): return [(stop(),-250,-215,330,-14),(ting('kranie',maet=0.,lys=.95),265,-235,300,12),(halv(0),-330,70,330,-10),(rolex(),355,60,190,14),(ting('haandjern',maet=.35,lys=1.25),0,372,440,-6),(ting('stilet',maet=1.15,lys=1.25),-285,330,360,-12),(kaede(1),215,250,200,10),(amg(),40,-365,520,-4),(knap(),322,300,235,8),(kaede(0),-95,215,300,-8),(plaster(),-190,-60,210,-32),(ciffer('6'),150,40,170,9)]
@over(45.70,47.62)
def _(L,t):
    q=ind(d_(t,47.20,47.46));cx,cy=M7[0],M7[1]+110
    for (T,dx,dy,b,v),t0 in zip(_alle(),T7):
        if t<t0-.30: continue
        k=d_(t,t0-.30,t0);e=k*k*(1.5-.5*k);w=math.atan2(dy,dx);D=1250*(1-e);pu=math.exp(-10*(t-t0)) if t>t0 else 0;r=math.sin(t*31+dx)*1.6;ud_=1+q*3.4;e1=d_(t-1/30,t0-.30,t0);e1=e1*e1*(1.5-.5*e1);laeg_ting(L,T,cx+dx*ud_+math.cos(w)*D+r,cy+dy*ud_+math.sin(w)*D+r,b*(1+.06*pu+.3*(1-e)+.5*q),v=v+150*(1-e)*(1 if dx>0 else -1)+q*60,z=.10+.5*(1-e)+.4*q,vel=(-math.cos(w)*1250*(e-e1),-math.sin(w)*1250*(e-e1)))
def _mk7(t): e=IND(t,45.70,45.94);return M7[0]+math.sin(t*37)*2,M7[1]-1500*(1-e),3*math.sin(t*5),M7[2]*(1+.03*slag(t,T7,12.)),.40
magnet(45.68,47.50,lambda t:(lambda m,q:(m[0],m[1]+q*1500,m[2]+q*20,m[3],m[4]+q*.5))(_mk7(t),ind(d_(t,47.18,47.44))),R=170.,kraft=.35,lag=5)
MT=(540.,1500.)
for q in T7[1::2]: stoed(q,8)
stoed(47.05,20)
# ------------------------------------------------------------------ 30. titlen i spaaner, ét ord ad gangen
TI_=[O('o1',i)+.02 for i in range(3)]
RK=[('COME',552.,408.),('MY',932.,408.),('WAY',1312.,408.)]
def _tord(i):
    def fn(c): skrift_i(c,RK[i][0],540,RK[i][1],RK[i][2],'anton',sp=10)
    return tegnet(fn,1.2)*(.86+.22*stoej(W,H,60,91,2))
@R1
def _tdel():
    """de tre ord hver for sig, og hvilket ord hver spaan ender i (efter ordenes areal)"""
    G=[_tord(i) for i in range(3)];a=np.cumsum([g.sum() for g in G]);u=RG_(9).random(N)*a[-1];b=lambda x,y:np.arctan2(*felt(x,y,[(MT[0]-120,MT[1]-195,1.),(MT[0]+120,MT[1]-195,-1.)])[::-1])
    return [B_(g,bund=.0045,rille=.55,base=b,gam=.8) for g in G],np.searchsorted(a,u).clip(0,2)
def _titel(n):
    """COME har alle spaanerne, saa loeber de fra linje til linje: COME -> MY -> WAY"""
    P,g=_tdel();o=np.minimum(g,n-1);X=X_()
    for k in('x','y','a','t','al'): setattr(X,k,np.choose(o,[getattr(q,k) for q in P]).astype(f32))
    return X
for n_ in(1,2,3): billede(f'titel{n_}')((lambda n:lambda:_titel(n))(n_))
skift('titel1',TI_[0],.24,'spraeng',c=(540.,1230.),k=1.4,zoom=(1.,1.01));skift('titel2',TI_[1],.25,'drys',zoom=(1.01,1.02));skift('titel3',TI_[2],.20,'drys',zoom=(1.02,1.05))
for i,q in enumerate(TI_): stoed(q,(16,17,22)[i])

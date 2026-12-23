from film import *
HJERTE='M0,34 C-10,14 -44,6 -44,-18 C-44,-38 -16,-44 0,-22 C16,-44 44,-38 44,-18 C44,6 10,14 0,34 Z'
def hjerte(c,x,y,s,p):
    q=skia.Path(); q.moveTo(0,40); q.cubicTo(-14,20,-52,4,-52,-22); q.cubicTo(-52,-50,-16,-56,0,-26); q.cubicTo(16,-56,52,-50,52,-22); q.cubicTo(52,4,14,20,0,40); q.close(); c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(q,p); c.restore()
# ---------- 1: dartpilene i de skaarne hjerter, bordet paa havet
HX=((232,985,2.05),(545,1040,2.25),(850,975,2.05))
@mem(1)
def _f1():
    F=bordF(kant=True,oy=120); I=('U+K','UK','N.B.')
    def f(c):
        for (x,y,s),i in zip(HX,I): hjerte(c,x,y,s,pn((1,1,1),1,8/s)); 
        c.save(); c.translate(150,1795); c.rotate(-6); skriv(c,'KBH N',0,0,'permanent-marker-400',56,pn((1,1,1)),-1); c.restore(); c.drawLine(900,1330,905,1390,pn((1,1,1),1,6)); [c.drawLine(900+16*i,1330-3*i,905+16*i,1390-3*i,pn((1,1,1),1,6)) for i in range(4)]; c.drawLine(892,1382,962,1326,pn((1,1,1),1,6))
    ridse(F,f,5.); plet(F,760,1560,118,.34); plet(F,330,1500,112,.30,2); Skrift(F,[[("JEG PRØVER'",o('jeg1'),'emalje'),],[("STIK'",o('jeg1',2),'emalje'),('I',o('jeg1',3),'emalje')],[('DE',o('jeg1',4),'emalje'),('HOES',o('jeg1',5),'blod')]],y=120,b=930,maxs=292,mel=.15); F.sk[-1].o[0]['dur']=.36; return F
PIL=((0,o('jeg1',0),-6),(1,o('jeg1',2),4),(2,o('jeg1',5),-2))
def dart(B,t,x,y,t0,rot=0.,sk=.62,fra=(260,-420)):
    d=t-t0
    if d<-.13: return
    if d<0: k=(d+.13)/.13; k=k*k; B.saet('dart',ln(x+fra[0],x,k),ln(y+fra[1],y,k),sk,rot,ln(1500,0,k),blur=(-fra[0]*.16,-fra[1]*.16)); return
    B.saet('dart',x,y,sk,rot+7*math.exp(-6*d)*math.sin(46*d))
def drys(B,t,ting_,sk=1.):
    """loese ting paa bordet, der skrider med krængningen: (navn eller Ting, x, y, rot, stoerrelse, glathed)"""
    for T,x,y,r,s,g in ting_: dx,dy=rulx(t,g); B.saet(T() if callable(T) else T,x+dx,y+dy,s*sk,r+dx*.12)
LOEST=[('rat',545,1735,8,.40,3),('kompas',208,1455,-14,.40,16),('lommeur',860,1545,18,.36,20),(lambda:moent(20),640,1395,20,.62,34),(lambda:moent(10),420,1370,-30,.60,30),('kapsel',300,1640,10,.40,40),('kapsel',705,1330,70,.40,42),(lambda:moent(5),980,1290,50,.66,30),('kapsel',120,1230,130,.40,40)]
def _vid1(t,z,x=W/2,y=H/2,r=0.,ax=0.,ay=0.):
    ry=sum(9*puls(t,p[1],.07) for p in PIL); B=Sc(t,kam(t,z,x,y,r,ry,.010),lamp(t,ax=190,styrke=3.0,h=1050)); B.flade(_f1()); drys(B,t,LOEST)
    for i,t0,r_ in PIL: dart(B,t,HX[i][0],HX[i][1]+4,t0,r_)
    return vid(B,ax+2.6*math.sin(4*pi*t/(8*SLAG)),ay+rul(t,6.5),off=(0,t*60))
@scene(0.,skyl,.92,m=.56,ret=-96,bred=1000)
def s1(t):
    k=eio(kl((t-.55)/1.35)); return _vid1(t,ln(.76,1.0,k),540,ln(960,905,k),ln(-3.5,0,k))
# ---------- 2: skeerne ligger i ske
@mem(1)
def _dyne():
    w,h=820,1000; s=.62 if SK<.7 else 1.; r=np.random.default_rng(5)
    def f(c):
        c.clear(skia.Color(236,230,216)); q=82
        for i in range(0,w//q+1,2): c.drawRect(skia.Rect.MakeXYWH(i*q,0,q,h),pn((.72,.05,.07),.62))
        for i in range(0,h//q+1,2): c.drawRect(skia.Rect.MakeXYWH(0,i*q,w,q),pn((.72,.05,.07),.62))
        for i in range(0,w,4): c.drawLine(i,0,i,h,pn((0,0,0),.05,1))
        for i in range(0,h,4): c.drawLine(0,i,w,i,pn((1,1,1),.06,1))
        c.drawRect(skia.Rect.MakeXYWH(0,0,58,h),pn((.95,.93,.88),.9)); c.drawLine(62,0,62,h,pn((.5,.1,.1),.5,3))
    H_,W_=int(h*s),int(w*s); X,Y=np.meshgrid(np.arange(W_)/s,np.arange(H_)/s); z=np.zeros((H_,W_),f32)
    for x,a,b in ((130,1.,.0009),(330,.8,-.0012),(560,1.1,.0007),(720,.7,-.0006)): z+=a*np.exp(-(np.abs(X-x-60*np.sin(Y*.004+x)-b*(Y-500)**2*.2)/42)**1.6)*.55
    for i in range(6): z+=.55*np.exp(-((Y-(66+i*150+20*np.sin(X*.004)))/56)**2)                 # skeerne aftegner sig under stoffet
    z+=.55*np.exp(-((X-30)/34)**2)+_glid(H_,W_,18*s,3,.05); return tegnting(w,h,f,s,34,z.astype(f32),.3)
@mem(1)
def _f2():
    F=bordF(oy=700,ox=300); plet(F,860,1660,120,.3,4); Skrift(F,[[('DE',o('ske1')),('PRØVER',o('ske1',1)),('AT',o('ske1',2))],[('LIGGE',o('ske1',3)),('I',o('ske1',4)),('SKE',o('ske1',5),'guld')],[('MED',o('ske1',6)),('DE',o('ske1',7)),('HOES',o('ske1',8),'blod')]],y=110,b=940,maxs=250,mel=.18); return F
SKE=((o('ske1')-.35,1,0),(o('ske1',1),-1,1),(o('ske1',2),1,2),(o('ske1',3),-1,3),(o('ske1',5),1,4),(o('ske1',8)-.12,-1,5))
@scene(2.185,svirp,.24,dx=1,dy=.1)
def s2(t):
    B=Sc(t,kam(t,1.03+.05*eio(kl((t-2.2)/2)),520,960,-1.5),lamp(t,y=900)); B.flade(_f2()); dx,_=rulx(t,20); put=5*math.sin(2*pi*t/(2*SLAG))
    for t0,s,i in SKE:
        y=790+i*150; f=lambda q,s=s,t0=t0,y=y,i=i:glid(q,t0-.12,.34,(540+s*1250,y+s*-120,s*24),(520+(i%2)*10,y+(5-i)*-2,-1.2+.8*(i%3)),lambda k:tilb(k,1.1)); q=f(t); B.ind('ske',lambda u,f=f,i=i:(lambda a:(a[0]+dx*.6,a[1]+put*(i%2-.5)*(u>4),a[2]))(f(u)),sk=.985)
    td=o('ske1',6)-.04
    if t>td-.02: B.ind(_dyne(),lambda q:glid(q,td,.36,(1750,1240,7),(870+dx,1190,-1.5),lambda k:tilb(k,.8)),sk=1.)
    return B.lys()
# ---------- 3: kopimaskinen stjaeler stilen
@mem(2)
def _duo(): a=cv2.imread(os.path.join(ROD,'uk','foto-01.jpg'))[...,::-1]; return cv2.resize(a,(760,760),interpolation=cv2.INTER_AREA).astype(f32)/255
@mem(10)
def _kopi(n):
    a=_duo().copy(); h=760
    if n==0: q=np.ones((840,820,3),f32)*np.array([.97,.96,.93]); q[36:796,30:790]=a
    else:
        g=a.mean(2); r=np.random.default_rng(n); g=np.clip((g-.5)*(1.5+.5*n)+.5+.05*n,0,1); y,x=np.mgrid[0:h,0:h]; d=.5+.5*np.sin((x+y)*2*pi/7.)*np.sin((x-y)*2*pi/7.); g=np.where(g+(d-.5)*.55*min(1,n/3)>.5,.95,.10); g=np.clip(g+.10*r.standard_normal((h,h)),0,1); g=np.clip(g+.06*n*(np.exp(-((x-140*n)/16)**2)),0,1); q=np.ones((840,820,3),f32)*.94; t=np.array([[1,1,1],[.86,.97,1.],[1,.90,.94],[1,.98,.80],[.88,1,.90],[1,.92,.80]][n%6]); q[36:796,30:790]=g[...,None]; q=q*t
    al=np.ones((840,820,1),f32); im=np.dstack([q,al]).astype(f32)
    if n:
        s=lav(820,840,lambda c:(c.translate(600,690),c.rotate(-13),c.drawRoundRect(skia.Rect.MakeXYWH(-150,-62,300,112),10,10,pn((.80,.05,.07),.88,9)),skriv(c,'KOPI',0,26,'archivo-900',88,pn((.80,.05,.07),.88),0))); im[...,:3]=im[...,:3]*(1-s[...,3:])+s[...,:3]*s[...,3:]
    k=1. if SK>.7 else .6; im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); H_,W_=im.shape[:2]; X,Y=np.meshgrid(np.linspace(-1,1,W_),np.linspace(-1,1,H_)); r=np.random.default_rng(n+20); return papir(im,40*k,(.5*np.clip(X*r.uniform(-1,1)+Y*r.uniform(-1,1)-.6,0,2)**2*1.6+_glid(H_,W_,70*k,n,.05)).astype(f32),.03)
@mem(1)
def _f3():
    F=bordF(oy=1200,ox=620); Skrift(F,[[('DE',o('stil1')),('PRØVER',o('stil1',1))],[('STJÆLE',o('stil1',2)),('MIN',o('stil1',3))],[('STIL',o('stil1',4),'guld')]],y=105,b=930,maxs=330,mel=.16); return F
KOP=[(1,4.62,(250,1420,-13)),(2,4.80,(830,1500,11)),(3,4.97,(200,1100,8)),(4,5.13,(880,1130,-9)),(5,5.29,(400,1660,5)),(6,5.45,(720,1690,-7))]
@scene(4.40,daek,.34,T=lambda t:_dyne(),sk=3.1,rot=(6,-8))
def s3(t):
    B=Sc(t,kam(t,1.04+.03*kl((t-4.4)/1.3),540,960,1.2),lamp(t,y=1000)); B.flade(_f3()); dx,_=rulx(t,14)
    for n,t0,(x,y,r) in reversed(KOP):
        if t>t0-.02: B.ind(_kopi(n),lambda q,x=x,y=y,r=r,t0=t0:glid(q,t0,.30,(540,1270,0),(x+dx,y,r)),sk=.66/(1 if SK>.7 else .6))
    B.saet(_kopi(0),540+dx*.4,1270,.80/(1 if SK>.7 else .6),-2+1.5*slagbump(t,1.)); I=B.lys()
    for t0 in (4.45,4.72,4.93,5.29,5.47):
        d=(t-t0)/.24
        if 0<d<1: X=(np.arange(BW)/SK); Y=np.arange(BH)/SK; x0=ln(150,930,d); m=np.exp(-((X-x0)/20)**2)+.22*np.exp(-((X-x0)/110)**2); v=np.clip((Y-900)/60,0,1)*np.clip((1650-Y)/60,0,1); I=I+(v[:,None]*m[None])[...,None].astype(f32)*np.array([.75,1.5,1.25],f32)*1.4*math.sin(pi*d)
    return I
# ---------- 4-6: flous, bil, hus
@mem(1)
def _f4():
    F=bordF(oy=300,ox=900); plet(F,240,900,120,.3,1); Skrift(F,[[('LIGESOM',o('flous'),'emalje',.30)],[('STIK',o('flous',1)),('MIG',o('flous',2)),('DIN',o('flous',3))],[('FLOUS',o('flous',4),'guld')]],y=110,b=940,maxs=330,mel=.15); return F
def seddelfald(B,t,L,sk=1.):
    for i,(t0,x,y,r,v) in enumerate(L):
        d=(t-t0)/.42
        if d<0: continue
        if d<1: e=1-(1-d)**1.6; z=ln(1700,0,e); B.saet(seddel(v,i%6),x+(1-e)*260*math.sin(i*2.3+d*5),y+(1-e)*-300*math.cos(i*1.7),sk,r+(1-e)*150*math.sin(i*1.3+1),z,blur=(0,0) if d>.7 else (20*math.cos(i),20*math.sin(i)))
        else: dx,dy=rulx(t,14+i%4*5); u=6*math.exp(-(t-t0-.42)*7); B.saet(seddel(v,i%6),x+dx,y+dy+u,sk,r+dx*.06)
FL=[(6.36,300,1240,-24,1000),(6.44,820,1330,19,1000),(6.50,560,1130,-6,1000),(6.58,240,1600,34,500),(6.62,890,1660,-28,1000),(6.66,500,1500,12,1000),(6.74,770,1080,-42,1000),(6.80,350,1390,58,1000),(6.88,960,1450,75,500),(6.94,160,1100,8,1000)]
@scene(5.68,lyn,.30,farve=(.72,1.02,1.12),styrke=3.0)
def s4(t):
    B=Sc(t,kam(t,1.02+.05*kl((t-5.7)/1.4),540,960,-1.,8*puls(t,6.62,.08)),lamp(t,y=900,ax=200)); B.flade(_f4()); seddelfald(B,t,FL[:5],1.02); h=lambda q:glid(q,o('flous',1)-.16,.34,(610,2700,-8),(560,1720,-4),lambda k:tilb(k,.7)); B.ind(haand('flade'),lambda q:(lambda a:(a[0]+rulx(q,8)[0],a[1]+14*puls(q,6.62,.10)+10*math.sin(2*pi*q/SLAG),a[2]))(h(q)),sk=1.12)
    if t>o('flous',4)-.16: k=ind3((t-o('flous',4)+.16)/.16); [B.saet(seddel(1000,(i*2)%6),556+rulx(t,8)[0]+i*3-9,1480+14*puls(t,6.62,.10)+i*5-14,.94,-10+5*i,ln(1500,26+i*5,k)) for i in range(5)]
    seddelfald(B,t,FL[5:],1.02); return B.lys()
@mem(1)
def _f5():
    F=bordF(oy=300,ox=2000); Skrift(F,[[('STIK',o('bil')),('MIG',o('bil',1)),('DIN',o('bil',2))],[('BIL',o('bil',3),'hvid')]],y=130,b=930,maxs=560,mel=.17); plet(F,200,1600,118,.3,3); return F
@scene(7.09,svirp,.22,dx=1)
def s5(t):
    B=Sc(t,kam(t,1.02+.06*kl((t-7.09)/.8),540,960,.6),lamp(t,x=520,y=1000,styrke=2.4)); B.flade(_f5()); f=lambda q:(lambda a:(a[0]+rulx(q,10)[0],a[1],a[2]))(glid(q,7.05,.50,(1700,1540,300),(545,1290,-14),ud5)); B.saet(seddel(1000,1),130,1690,1.02,28); B.saet(seddel(1000,4),985,1770,1.02,-17); B.ind('noegle',f,sk=1.02); I=B.lys(); b=max(puls(t,7.66,.06),puls(t,7.80,.09))*.95
    if b>.01:                                                                   # bilen laases op: forlygterne lyser hen over bordet
        X,Y=np.meshgrid((np.arange(BW//4)+.5)*4/SK,(np.arange(BH//4)+.5)*4/SK); L=0
        for x in (170,910): d=np.maximum(2040-Y,1); L=L+np.exp(-((X-x-(X-540)*0)/(70+.36*d))**2)*np.exp(-d/1500)*1.2
        L=cv2.resize(L.astype(f32),(BW,BH))[...,None]*b; I=I*(1+L*2.6)+L*np.array([.10,.095,.08],f32)
    return I
@mem(1)
def _f6():
    F=bordF(oy=300,ox=3100); Skrift(F,[[('OG',o('hus')),('DIT',o('hus',1))],[('HUS',o('hus',2),((.02,.62,.17),.18,.12))]],y=120,b=930,maxs=520,mel=.16); return F
@scene(7.86,zoomind,.28,x=505,y=1098,z=5.)
def s6(t):
    t0=o('hus',2)-.02; B=Sc(t,kam(t,1.02+.05*kl((t-7.86)/.85),540,960,-.6,17*puls(t,t0+.02,.08)),lamp(t,x=640,y=950)); B.flade(_f6()); k=kl((t-t0+.17)/.17)**2; s=fjed(t-t0,5.5,9)
    for i,(x,y,r) in enumerate(((200,1640,20),(900,1700,-24),(960,1130,62))): u=30*puls(t,t0,.12); B.saet(seddel(1000,i),x+(x-540)*.03*u*.3,y+(y-1330)*.03*u*.3,1.,r+u*.1*(-1)**i)
    if t>t0-.17: B.saet('hus',540,1325,1.12*(1 if t<t0 else .94+.06*s),-9,ln(1900,0,k))
    return B.lys()
# ---------- 7: mand over bord
@mem(1)
def _f7():
    F=bordF(kant=True,oy=120); Skrift(F,[[('MAND',o('mob1'),'hvid')],[('OVER',o('mob1',1),'hvid')],[('BORD',o('mob1',2),'hvid')]],y=95,b=960,maxs=360,mel=.13); return F
MTID=9.62
def _mpos(t):
    """papirmanden skrider hen over bordet og ud over kanten"""
    a=kl((t-9.06)/.56); e=a**2.3; return (ln(505,1420,e),ln(1330,1190,e)-120*math.sin(pi*a)*a,ln(-3,64,e**1.1))
@mem(1)
def _mvand():
    """manden i vandet: den nederste del er under vandet"""
    T=mand(); A=T.A.copy(); h=A.shape[0]; y=np.arange(h)[:,None]/h; n=stoej(512,77,4,5); q=n[:h,:A.shape[1]] if h<=512 and A.shape[1]<=512 else cv2.resize(n,(A.shape[1],h)); f=1-sm(.70,.86,y+.10*(q-.5)); K=[k*f for k in T.K]; return Ting(np.stack(K),A*f,T.Z*f,T.ppc,T.skygge*.5,alb=T.alb*f[...,None])
@mem(2)
def _skum7(): return Skum([[('MAND',o('mob2'))],[('OVER',o('mob2',1))]],y=120,b=960,maxs=330),Skum([[('MAND',o('mob3')),('OVER',o('mob3',1))],[('BORD',o('mob3',2))]],y=120,b=970,maxs=430,mel=.14)
SEV=[('noegle',250,1560,-30,.46),('hus',830,1560,14,.42),(lambda:seddel(1000,1),260,1010,-18,.60),(lambda:seddel(1000,3),850,1030,24,.60),(lambda:seddel(500,4),560,1690,8,.60),('kompas',880,1290,10,.34),(lambda:moent(20),160,1300,0,.55),(lambda:moent(10),700,1450,0,.55),(lambda:moent(5),420,1500,0,.55)]
def _kast(t,x,y,r,i):
    t0=9.12+.045*((i*5)%9); a=kl((t-t0)/(.62+.05*(i%3))); e=a**2.2; return (ln(x,1500+40*(i%4),e),y-60*e*math.sin(i),r+e*90*(-1)**i)
@scene(8.70,zoomud,.40,z=1.6,m=.3)
def s7(t):
    if t<10.10: return _s7a(t)
    if t>10.34: return _s7b(t)
    p=(t-10.10)/.24; return svirp(_s7a(t),_s7b(t),p,1.,.12)
def _s7a(t):
    k=kl((t-9.0)/.62); ay=rul(t,4)+27*eio(k)-20*eio(kl((t-9.72)/.7)); B=Sc(t,kam(t,.80,540,975,-2.5-3*eio(k),7*puls(t,MTID,.10),.010),lamp(t,ax=300,styrke=3.0,h=1050)); B.flade(_f7())
    for i,(T,x,y,r,s) in enumerate(SEV): B.ind(T() if callable(T) else T,lambda q,x=x,y=y,r=r,i=i:_kast(q,x,y,r,i),sk=s) if _kast(t,x,y,r,i)[0]<1420 else None
    if t<MTID+.02: B.ind(mand(),_mpos,sk=.80,lys=.55)
    X,Y=felt(B.kam); hx,hy,ro=ringe(X,Y,1290,1180,t,MTID,1.3); 
    for i,(T,x,y,r,s) in enumerate(SEV): a,b,c=ringe(X,Y,1270,_kast(99,x,y,r,i)[1],t,9.12+.045*((i*5)%9)+.60,.45); hx+=a; hy+=b; ro=np.maximum(ro,c)
    return vid(B,rul(t,2),ay,ro=ro,varp=(hx,hy),off=(0,t*60),hv=dict(uro=1.05))
def _s7b(t):
    """nede paa vandet: han flyder, kransen lander"""
    z=1.02+.05*kl((t-10.3)/2.6); K_=kam(t,z,540,960,2*math.sin(t*1.1),12*puls(t,11.80,.10)); B=Sc(t,K_,Lampe(-420,700,h=700,styrke=2.2)); X,Y=felt(K_,2); gx,gy=540+22*math.sin(t*1.7),1275+16*math.sin(t*2.3+1); t0=o('mob3',2); hx,hy,ro=ringe(X,Y,gx,gy,t,9.75,1.1); a,b,c=ringe(X,Y,gx,gy+10,t,t0,1.4); hx+=a; hy+=b; ro=np.maximum(ro,c); d=np.hypot((X-gx)/1.25,Y-gy-120); ro=np.maximum(ro,.62*np.exp(-((d-250)/55)**2)*(.6+.4*math.sin(t*5)))
    s1,s2=_skum7(); r1=s1.ro(t,K_,ud=11.20,opl=.5); k1=s1.K; r2=s2.ro(t,K_,ud=12.46,opl=.16); s2.K=np.maximum(s2.K,k1); ro=np.maximum(np.maximum(ro,r1),r2); ro=np.maximum(ro,_ja().ro(t,K_)) if t>12.45 else ro; T=_mvand(); B.ting=[]; B.saet(T,gx,gy,.84,6*math.sin(t*1.9)); 
    if t>t0-.20: k=kl((t-t0+.20)/.20); B.saet('redningskrans',gx+ln(700,0,k),gy+30+ln(-900,0,k),1.02*(1 if t<t0 else .95+.05*fjed(t-t0,4,6)),ln(-120,0,k)+8*math.sin(t*1.5),ln(1300,0,k*k),blur=(0,0) if t>=t0 else (-46,60))
    S=B._skygger(); S=1-(1-S)*.55; I=hav(B,S,uro=1.0,ro=ro,varp=(hx,hy),off=(t*40,t*60)); I=s2.lys(I,B)
    if t<t0: B._tegn(I,B.ting[0]); [B._tegn(I,q) for q in B.ting[1:]]
    else: B._tegn(I,B.ting[1]); B._tegn(I,B.ting[0]); 
    if t>12.45: ja=_ja(); ja.ro(t,K_); I=ja.lys(I,B)
    return I
@mem(1)
def _ja(): return Skum([[('JA!',o('ja'))]],y=130,b=900,maxs=600)

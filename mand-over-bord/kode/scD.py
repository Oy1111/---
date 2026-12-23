from film import *
from scB import _draaber
from scC import rulle
# ---------- 24: brandmanden
@mem(1)
def _ord24():
    q=2; w,h=W//q,H//q; L=[]; R=[[('JEG',o('sind')),('SIGER',o('sind',1))],[('MIT',o('sind',2)),('SIND',o('sind',3))],[('ER',o('sind',4)),('EN',o('sind',5)),],[('STIKKENDE',o('sind',6))],[('RUS,',o('sind',7))]]; R=[R[0],R[1]+R[2][:0],R[2]+[],R[3],R[4]]; R=[[('JEG',o('sind')),('SIGER',o('sind',1))],[('MIT',o('sind',2)),('SIND',o('sind',3))],[('ER',o('sind',4)),('EN',o('sind',5))],[('STIKKENDE',o('sind',6))]]
    n='alfa-slab-one'; cap=-font(n,100).getPath(font(n,100).textToGlyphs('H')[0]).getBounds().top()/100; yy=100
    for r,mx in ((R[0],150),(R[1],200),(R[2],120),(R[3],400),([('RUS,',o('sind',7))],0)):
        if not mx: L.append((r[0][1],*_m24(r[0][0],n,540,905,330,q),True)); break
        wt=sum(bred(a[0],n,100,4) for a in r)/100+.30*(len(r)-1); S=min(mx,930/wt); X=W/2-wt*S/2; yy+=S*cap
        for a in r: L.append((a[1],*_m24(a[0],n,X+bred(a[0],n,S,4*S/100)/2,yy,S,q),False)); X+=bred(a[0],n,S,4*S/100)+.30*S
        yy+=S*.17
    return L
def _m24(tx,n,x,y,S,q):
    p,w=sti(tx,n,S,4*S/100); m=skia.Matrix(); m.setTranslate(x-w/2,y); p.transform(m); Su=skia.Surface(W//q,H//q); c=Su.getCanvas(); c.clear(0); c.scale(1/q,1/q); c.drawPath(p,pn((1,1,1))); a=Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(f32)/255; g=cv2.GaussianBlur(a,(0,0),20/q); e=np.clip(a-cv2.GaussianBlur(a,(0,0),7/q),0,1)*2; return a,g,e
def gople(t,x,y,r,puls_,seed=0,q=2,lang=1.,frem=0.):
    """brandmand set oppefra: gloedende skaerm med lapper, kanaler og lange braendtraade. Giver lys (h,w,3) i lav oploesning"""
    w,h=W//q,H//q; S=skia.Surface(w,h); c=S.getCanvas(); c.clear(skia.ColorBLACK); c.scale(1/q,1/q); rn=np.random.default_rng(seed); R=r*(1+.13*puls_); add=lambda col,al,b,bl=0: (lambda p:(p.setBlendMode(skia.BlendMode.kPlus),p)[1])(pn(col,al,b,bl))
    for i in range(74):
        a0=2*pi*i/74+rn.uniform(-.04,.04); L=rn.uniform(420,1050)*lang*(1+frem*.75); f1,f2,f3=rn.uniform(1.5,3.2),rn.uniform(0,6.3),rn.uniform(.6,1.4); p=skia.Path(); px,py=x+math.cos(a0)*R*.86,y+math.sin(a0)*R*.86; p.moveTo(px,py); n=16; am=rn.uniform(.16,.34)*(1-.6*frem)
        for k in range(1,n+1): u=k/n; a=a0+am*math.sin(u*5*f3-t*f1*2+f2)*u+.35*(1-frem)*u*math.sin(t*.8+seed); d=R*.86+L*u; p.lineTo(x+math.cos(a)*d,y+math.sin(a)*d+70*u*u*(1-frem))
        col=(1.,.36,.10) if i%3 else (1.,.62,.30); c.drawPath(p,add(col,.17+.20*(i%4==0)+.25*frem,rn.uniform(2.2,5.5)))
    n=16; pth=skia.Path()
    for i in range(n*12+1):
        a=2*pi*i/(n*12); rr=R*(1+.055*math.cos(n*a)+.02*math.sin(3*a+t)); (pth.moveTo if i==0 else pth.lineTo)(x+math.cos(a)*rr,y+math.sin(a)*rr)
    g=pn((1,1,1),1); g.setShader(skia.GradientShader.MakeRadial(center=(x,y),radius=R*1.05,colors=[skia.Color4f(1.,.42,.14,.98).toColor(),skia.Color4f(.86,.16,.05,.90).toColor(),skia.Color4f(.95,.30,.12,.72).toColor(),skia.Color4f(1.,.62,.36,.88).toColor()],positions=[0,.34,.78,1.])); c.drawPath(pth,g)
    for i in range(n): a=2*pi*i/n+.02*math.sin(t*2); c.drawLine(x+math.cos(a)*R*.20,y+math.sin(a)*R*.20,x+math.cos(a)*R*.93,y+math.sin(a)*R*.93,add((1.,.70,.42),.34,5)); a+=pi/n; c.drawLine(x+math.cos(a)*R*.62,y+math.sin(a)*R*.62,x+math.cos(a)*R*.9,y+math.sin(a)*R*.9,add((.8,.2,.08),.25,8))
    for i in range(4): a=2*pi*i/4+.4; c.drawOval(skia.Rect.MakeXYWH(x+math.cos(a)*R*.22-R*.17,y+math.sin(a)*R*.22-R*.17,R*.34,R*.34),add((1.,.78,.45),.42,9))
    G=S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(f32)/255; G=G**1.8*1.5; return G+cv2.GaussianBlur(G,(0,0),26/q)*.55+cv2.GaussianBlur(cv2.resize(G,(w//4,h//4)),(0,0),70/q/4).repeat(4,0).repeat(4,1)[:h,:w]*.9 if w%4==0 and h%4==0 else G+cv2.GaussianBlur(G,(0,0),26/q)*.55+cv2.resize(cv2.GaussianBlur(cv2.resize(G,(w//4,h//4)),(0,0),70/q/4),(w,h))*.9
def _hav24(t):
    """havet, der ses bag bordet, mens det vender"""
    return hav(Sc(t,kam(t,1.05,540,960,2.),Lampe(540,760,h=900,styrke=1.3)),np.ones((BH,BW,3),f32),uro=.95,off=(t*30,-t*70))
@scene(43.66,vend,.46,hav_=_hav24)
def s24(t):
    ts=o('sind',6); K_=kam(t,1.02+.05*kl((t-43.6)/1.9),540,960,1.5*math.sin(t),6*puls(t,ts,.10)); B=Sc(t,K_,Lampe(-900,300,h=700,styrke=.4)); I=hav(B,np.ones((BH,BW,3),f32),uro=.42,off=(t*30,-t*70),glim=.30,maane=(.10,.22,.42),dyb=(.0010,.0050,.0125),gr=(.003,.020,.036)); frem=ud3(kl((t-ts+.05)/.22))*(1-.45*kl((t-ts-.3)/.5)); y=1330-40*eio(kl((t-43.6)/1.9)); G=gople(t,540+26*math.sin(t*1.3),y,215,math.sin(2*pi*t/SLAG),3,2,1.,frem); f=int(round(t*FPS))%N; h_,w_=G.shape[:2]; n=stoej(1024,240,6,40); T=np.zeros((h_,w_),f32); X,Y=np.meshgrid(np.arange(w_),np.arange(h_)); s1=n[(Y*2+int(t*40))%1024,(X*2)%1024]; s2=n[(Y*2+300)%1024,(X*2+int(t*70))%1024]; gn=np.clip((s1*s2-.24)/.10,0,1)
    for t0,a,g,e,over in _ord24():
        k=kl((t-t0+.04)/.14)
        if k<=0: continue
        p=puls(t,t0,.16); T+=k*(a*(.58+.9*gn+1.3*p)+e*(.75+1.2*p)+g*(.26+.9*p))
    G=G*(1-np.clip(T*.75,0,.92))[...,None]+T[...,None]*np.array([.055,.62,1.05],f32)*1.15; A,_=_boelge(0,f),0; bx=cv2.resize(A[:384,:256],(w_,h_),interpolation=cv2.INTER_LINEAR); G=cv2.remap(G,(X+bx[...,0]*1.6).astype(f32),(Y+bx[...,1]*1.6).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); M=np.array([[K_.z,0,W/4*(1-K_.z)],[0,K_.z,H/4*(1-K_.z)]],np.float64); G=cv2.warpAffine(G,M,(w_,h_)); I=I+cv2.resize(G,(BW,BH),interpolation=cv2.INTER_LINEAR)
    r=np.random.default_rng(77); L=[]
    for i in range(70): x,y_=r.uniform(0,W),r.uniform(0,H); fa=r.uniform(0,6.3); s=max(0,math.sin(t*r.uniform(2,5)+fa))**6; L.append((x+20*math.sin(t+fa),(y_+t*r.uniform(-60,-15))%H,x+20*math.sin(t+fa)+.6,(y_+t*0)%H if 0 else (y_+t*r.uniform(-60,-15))%H,r.uniform(3,7),s)) if s>.05 else None
    L=[(a,b,a+.6,b,c_,d) for a,b,_,_,c_,d in L]; return straaler(I,B,L,(.10,.75,1.),1.6)
from hav import _boelge
# ---------- 25: skoene sejler
@mem(1)
def _ord25(): return Skum([[('SÅ',o('sko')),('HAN',o('sko',1)),('SIGER,',o('sko',2))],[('HAN',o('sko',3)),('FORSTÅR',o('sko',4))],[('MEN',o('sko',5)),('ER',o('sko',6)),('IKKE',o('sko',7))],[('I',o('sko',8)),("MIN'",o('sko',9)),('SKO',o('sko',10))]],y=95,b=960,maxs=215,mel=.17)
def _sko(q,i):
    t0=45.40+.12*i; a=ud3(kl((q-t0)/.9)); x=(285,790)[i]+26*math.sin(q*1.7+i*2); y=ln(2500,(1325,1265)[i],a)+18*math.sin(2*pi*q/(4*SLAG)+i*1.4); h=puls(q,o('sko',10),.14)*(q>=o('sko',10)); return (x,y-46*h,(-5,6)[i]+5*math.sin(2*pi*q/(4*SLAG)+i*1.4+.7),1+.06*h)
@scene(45.47,skyl,.44,m=.10,ret=78,bred=760)
def s25(t):
    ts=o('sko',10); K_=kam(t,1.0+.05*kl((t-45.5)/2.3),540,960,2*math.sin(t*1.1),9*puls(t,ts,.10)); B=Sc(t,K_,Lampe(1500,500,h=800,styrke=2.0,kold=(.24,.42,.72))); X,Y=felt(K_,2); off=(0.,520*(t-45.4)); n=stoej(512,5,4,6); q1=n[((Y-off[1])*.40).astype(int)%512,((X-off[0])*.40).astype(int)%512]; ro=np.zeros_like(X); hx=np.zeros_like(X); hy=np.zeros_like(X)
    for i in (0,1):
        x,y,r,_=_sko(t,i); v=_sko(t,i)[1]-_sko(t-.03,i)[1]; a=math.radians(r); u=(X-x)*math.cos(a)+(Y-y)*math.sin(a); w=-(X-x)*math.sin(a)+(Y-y)*math.cos(a); d=np.sqrt((u/125)**2+(w/350)**2); ro=np.maximum(ro,1.05*np.exp(-np.clip((d-.93),0,None)/.16)*(.35+.9*q1)); dy=w-120; arm=np.exp(-((np.abs(u)-112-.30*np.maximum(dy,0))/(24+.09*np.maximum(dy,0)))**2)*(dy>-260)*np.exp(-np.maximum(dy,0)/900); mid=np.exp(-(u/(104+.10*np.maximum(dy,0)))**4)*(dy>110)*np.exp(-np.maximum(dy,0)/620); bov=np.exp(-(((w+342)/66)**2+(u/108)**2)); ro=np.maximum(ro,(1.0*arm+.9*mid+.9*bov)*(.30+1.0*q1)); g=ringe(X,Y,x,y-120,t,ts,1.0) if t>ts else None
        if g: hx+=g[0]; hy+=g[1]; ro=np.maximum(ro,g[2])
    S_=_ord25(); ro=np.maximum(ro,S_.ro(t,K_)); B.ting=[]; [B.ind('sko_v' if i==0 else 'sko_h',lambda q,i=i:_sko(q,i),sk=.84*30/ting('sko_h').ppc) for i in (0,1)]; Sg=B._skygger(); I=hav(B,1-(1-Sg)*.62,uro=.95,ro=ro,varp=(hx,hy),off=off); I=S_.lys(I,B); [B._tegn(I,q) for q in B.ting]; return I
# ---------- 26: malstroemmen
@mem(1)
def _f26():
    F=bordF(kant=True,oy=120); Skrift(F,[[('BEFINDER',o('rus'))],[('MIG',o('rus',1)),('MIDT',o('rus',2))],[('I',o('rus',3)),('EN',o('rus',4))]],y=130,b=950,maxs=235,mel=.15); Skrift(F,[[('RUS',o('rus',5),'gin')]],y=F.sk[-1].bund+4,b=960,maxs=500); return F
@scene(47.83,zoomud,.44,z=2.1,m=.35)
def s26(t):
    d=t-47.8; ts=o('rus',5); r=-20+15*d+26*max(0,t-ts)**2*2.2; K_=Kam(540+10*math.sin(t*3),985+10*math.cos(t*2.6),ln(.73,.645,kl(d/2))*(1+slagbump(t,.012)),r+3*puls(t,ts,.12)*math.sin(t*44)); B=Sc(t,K_,lamp(t,ax=330,ay=150,per=4,styrke=3.1,h=1050)); B.flade(_f26()); B.saet('rat',540,1590,.44,d*150)
    for i,(T,rr,v,s) in enumerate((('kompas',12,240,.44),(lambda:moent(20),0,200,.62),('kapsel',40,190,.44),(lambda:seddel(1000,3),20,270,.60))): a=2*pi*i/4+d*1.1; B.saet(T() if callable(T) else T,540+math.cos(a)*330,1590+math.sin(a)*270,s,rr+d*150)
    X,Y=felt(K_); dx,dy=X-540,Y-985; R=np.hypot(dx,dy)+1; th=np.arctan2(dy,dx); n=stoej(512,5,4,6); w=n[(Y*.30+t*30).astype(int)%512,(X*.30).astype(int)%512]-.5; f=3*th+4.6*np.log(R/300)+t*7.5+2.2*w; arm=(.5+.5*np.cos(f))**2.2; f2=5*th+7*np.log(R/300)+t*10+3*w; arm=np.maximum(arm,.65*(.5+.5*np.cos(f2))**4); ro=arm*np.exp(-((R-1050)/760)**2)*1.02*(.55+.9*(w+.5)); rp=np.cos(f*2)*.10*np.exp(-((R-1000)/800)**2); hx=(-.30*dx/R*np.exp(-R/1500)+rp*dx/R).astype(f32); hy=(-.30*dy/R*np.exp(-R/1500)+rp*dy/R).astype(f32); return vid(B,ax=5*math.sin(t*5.1),ay=6*math.cos(t*4.3),ro=ro.astype(f32),varp=(hx,hy),hv=dict(uro=.72,skumf=(.80,.88,.92)))
# ---------- 27: kalenderen og gruset
@mem(1)
def _f27(): F=bordF(oy=640,ox=7400); Skrift(F,[[('TIL',o('grus')),('DEN',o('grus',1))],[('DAG',o('grus',2),'guld')]],y=100,b=900,maxs=360,mel=.15); return F
KD=[('LØRDAG',26),('TIRSDAG',5),('FREDAG',19),('ONSDAG',30),('MANDAG',14),('TORSDAG',8),('SØNDAG',21),('MANDAG',2)]; MDR=('DECEMBER','MARTS','AUGUST','OKTOBER','MAJ','JULI','NOVEMBER','APRIL')
@mem(12)
def _blad(i):
    w,h=720,820; s=.7 if SK<.7 else 1.2; dg,nr=('ONSDAG',23) if i==0 else KD[(i-1)%8]; md='DECEMBER' if i==0 else MDR[i%8]; aar=2026 if i==0 else 2026+i*4; ro=(.78,.03,.05); sort=(.06,.06,.07); fa=ro if dg in('SØNDAG',) or i==0 else sort
    def f(c): c.clear(skia.Color(250,248,240)); c.drawRect(skia.Rect.MakeXYWH(0,0,w,18),pn((.55,.5,.42),.5)); skriv(c,md,48,112,'archivo-900',62,pn(ro),-1); skriv(c,str(aar),w-48,112,'archivo-900',62,pn(sort),1); skriv(c,str(nr),w/2,628,'archivo-900',560,pn(fa),0,-16); skriv(c,dg,w/2,756,'archivo-900',84,pn(sort),0); c.drawRect(skia.Rect.MakeXYWH(3,3,w-6,h-6),pn((.6,.56,.48),.5,3))
    H_,W_=int(h*s),int(w*s); T=tegnting(w,h,f,s,40,(_glid(H_,W_,60*s,27+i,.04)).astype(f32),.05); T.s=s; return T
TB=[50.00,50.17,50.30,50.38,50.45,50.51,50.565,50.615]                                         # bladene ryger hurtigere og hurtigere
@mem(1)
def _grus():
    F=trae(Flade(-70,-80,1150,2000),'gravel_floor_02',1250,300,200,(.62,.66,.74),.50,0,1.6,(.5,.9),1.4); return F
class Grusskrift(Hoejt):
    """bogstaver lagt i lyse sten oven paa det moerke grus"""
    def __init__(s,F,*a,**k): super().__init__(F,*a,**k); d,n,r=_tex('clean_pebbles'); s.tex=_flise(d,F,820,0,0)*np.array([3.2,3.0,2.7],f32); q=_flise(n,F,820,0,0)*1.3; s.tn=q
    def til(s,t):
        def f(alb,n,ru,emi):
            for q in s.o:
                p=kl((t-q['t']+.03)/.10)
                if p<=0: continue
                z=q['z']; a=q['a'][...,None]*p; alb[z]=alb[z]*(1-a)+s.tex[z]*a; n[z]=n[z]*(1-a)+(s.tn[z]-np.dstack([q['gx'],q['gy']])*.8)*a; ru[z]=ru[z]*(1-a[...,0])+.8*a[...,0]
        return f
from motor import _tex,_flise
@mem(1)
def _gr27(): return Grusskrift(_grus(),[[('GRUS',o('grus',6))]],y=520,b=960,maxs=560,af=5,hoej=20,skraa=30,ujaevn=.16)
@mem(12)
def planke(i,tekst=None):
    """et braekket braet fra bordet. tekst = [(ord,x)] er skaaret i"""
    s=.6 if SK<.7 else 1.; w,h=(860,150) if tekst else ((560,120),(430,132),(640,112),(380,140),(500,118),(700,126))[i%6]; F=Flade(0,0,w,h,s/SK); trae(F,'dark_wooden_planks',1500,300+i*210,130+i*77,(.70,.47,.33),1.05,0,1.15,(.2,.62),1.45); H_,W_=F.h,F.w; r=np.random.default_rng(i+4); X,Y=F.felt(); e=[cv2.GaussianBlur((r.standard_normal((H_,1))*1.).astype(f32),(1,0),sigmaX=1,sigmaY=b)[:,0] for b in (2.*s,9*s,2.*s,9*s)]; x0=6+30*s*0+e[0]*22+e[1]*70+18; x1=w-(e[2]*22+e[3]*70+18); A=np.clip((X-x0[:,None])*s+.5,0,1)*np.clip((x1[:,None]-X)*s+.5,0,1)*np.clip((Y-3)*s,0,1)*np.clip((h-3-Y)*s,0,1); d=np.minimum(np.minimum(Y-3,h-3-Y),np.minimum(X-x0[:,None],x1[:,None]-X)); Z=1.3*np.clip(d/7,0,1)**.5; nz=F.n; K=papir(np.dstack([np.ones((H_,W_,3),f32),A]),40*s,Z.astype(f32),.05).K; g=[(1,0),(0,-1),(-1,0),(0,1)]
    for j,(a,b) in enumerate(g): K[j+1]=np.clip(K[j+1]+.62*(nz[...,0]*a+nz[...,1]*b),0,1.4)
    al=F.alb.copy(); end=np.exp(-np.clip(np.minimum(X-x0[:,None],x1[:,None]-X),0,None)/9)[...,None]; al=al*(1-end*.8)+np.array([.50,.30,.15],f32)*end*.8; T=Ting(K.astype(f32),A.astype(f32),(Z*A).astype(f32),40*s,1.,alb=(al*A[...,None]).astype(f32)); T.s=s; return T
@mem(1)
def _ink27(): return Blaek(860,150,planke(9,True).s,[('JEG',o('grus',3),52,108,96,'alfa-slab-one',FYLD['emalje'][0],.12),('LIGGER',o('grus',4),310,108,96,'alfa-slab-one',FYLD['emalje'][0],.20),('I',o('grus',5),742,108,96,'alfa-slab-one',FYLD['emalje'][0],.08)])
PL=[(0,190,1230,64,.0),(1,880,1140,-38,.02),(2,560,1660,-9,.03),(3,150,1690,28,.05),(4,930,1530,82,.04),(5,430,1390,-24,.01)]
@scene(49.87,drej,.34,ret=1,g=62)
def s27(t):
    if t<50.54: return _s27a(t)
    if t>50.78: return _s27b(t)
    return daek(_s27a(t),_s27b(t),(t-50.54)/.24,T=_blad(4),sk=3.4/_blad(4).s,rot=(-16,22),fra=(.5,1.9),til=(-.4,-1.9))
def _s27a(t):
    B=Sc(t,kam(t,1.02+.05*kl((t-49.9)/.8),540,960,.8,4*max([puls(t,q,.05) for q in TB])),lamp(t,x=540,y=900,styrke=1.9)); B.flade(_f27()); x,y=540,1215; n=min(8,sum(t>=q for q in TB)); B.saet(planke_bag(),x,y+6,1/planke_bag().s,.4); B.saet(_blad(n),x,y,1/_blad(n).s,.4,20.)
    for j,q in reversed(list(enumerate(TB))):
        k=(t-q)/.30
        if 0<=k<1: s=(-1)**j; f=lambda u,s=s,q=q:(lambda k:(x+s*1450*k**1.7,y+(640*k*k-330*k)*(1 if j%3 else 1.5),.4+s*74*k**1.4,1+.16*k,20+620*math.sin(pi*min(1,k)*.6)))(max(0,(u-q)/.30)); B.ind(_blad(j),f,sk=1/_blad(j).s)
    return B.lys()
@mem(1)
def planke_bag():
    s=.7 if SK<.7 else 1.2; w,h=780,900
    def f(c): c.drawRoundRect(skia.Rect.MakeXYWH(4,4,w-8,h-8),18,18,pn((.42,.04,.05))); c.drawRoundRect(skia.Rect.MakeXYWH(4,4,w-8,58),18,18,pn((.10,.10,.11))); [c.drawCircle(w*u,34,9,pn((.75,.72,.65))) for u in (.2,.5,.8)]
    T=tegnting(w,h,f,s,40,None,.5); T.s=s; return T
def _s27b(t):
    t0=o('grus',6); k=kl((t-50.67)/1.6); sol=Lampe(ln(2300,1900,k),ln(300,240,k),h=ln(620,760,k),styrke=ln(2.3,4.4,k),farve=(1.,.56,.27),kold=(ln(.20,.40,k),ln(.32,.50,k),ln(.60,.66,k)),fald=.55); B=Sc(t,kam(t,1.02+.05*kl((t-50.7)/1.7),540,960,-1.+2*puls(t,t0,.14)*math.sin(t*46),24*puls(t,t0,.12),0.,.25),sol); B.flade(_grus()); B.krog.append(_gr27().til(t))
    for i,x,y,r,dt in PL:
        a=kl((t-t0-dt+.24)/.24); 
        if a<=0: continue
        e=1 if a>=1 else ud3(a); f=lambda q:0; u=puls(t,t0+dt,.10)*(t>t0+dt); B.saet(planke(i),ln(540,x,e),ln(1250,y,e)-22*u,1/planke(i).s,ln(-80,r,e)+u*8,0 if a>=1 else 900*math.sin(pi*min(1,a))**.8*(1-a),blur=None if a>=1 else ((x-540)*.10,(y-1250)*.10))
    T=planke(9,True); B.saet(medalb(T,_ink27().paa(T.alb,t)),540,330,1.12/T.s,-2.4+2*puls(t,t0,.1),6.,lys=.62); B.saet('rat',800,1350,.44,28+20*ud3(kl((t-t0)/.6)),lys=.42) if t>t0-.05 else B.saet('rat',ln(540,800,kl((t-t0+.35)/.3)),1350,.44,28-200*(1-kl((t-t0+.35)/.3)),500*(1-kl((t-t0+.35)/.3)),lys=.42) if t>t0-.35 else None
    I=B.lys(); L=[]
    for i in range(3): L+=spray(t,t0+.01*i,200+340*i,980,34,(300,2100),.55,None,180,270+i,(7,18),.012,900)
    return _draaber(I,B,L,(.13,.115,.11))
# ---------- 28: sorgerne kan flyde
@mem(8)
def _bog(ch):
    """et traebogstav"""
    s=.8 if SK<.7 else 1.2; S=215; p,w=sti(ch,'alfa-slab-one',S,0); b=p.getBounds(); W_,H_=int((b.width()+16)*s),int((b.height()+16)*s); Su=skia.Surface(W_,H_); c=Su.getCanvas(); c.clear(0); c.scale(s,s); c.translate(8-b.left(),8-b.top()); c.drawPath(p,pn((1,1,1))); a=Su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3].astype(f32)/255; d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)/s; t=_tex('worn_planks')[0]; i=ord(ch)*37%900; al=cv2.resize(t[i:i+520,i:i+int(520*W_/H_)],(W_,H_),interpolation=cv2.INTER_AREA); al=al/al.mean()*np.array([.62,.36,.18],f32); T=papir(np.dstack([np.ones((H_,W_,3),f32),a]),40*s,(1.2*np.clip(d/9,0,1)**.6).astype(f32),.3); T.alb=(np.clip(al,0,1)*a[...,None]).astype(f32); T.mip=[(T.K,T.A,T.alb)]; T.s=s; T.b=(b.width()+16); return T
@mem(1)
def _ord28(): return Skum([[('JEG',o('sorg')),("PRØVER'",o('sorg',1))],[('DRUKNE',o('sorg',2)),('MINE',o('sorg',3))]],y=230,b=900,maxs=215,mel=.17)
OL=(1.,.62,.16)
@scene(52.36,skyl,.56,m=.42,ret=-90,bred=440,farve=(1.,.90,.68),lys=.74,ton=(.05,.30,.80))
def s28(t):
    td,ts=o('sorg',2),o('sorg',4); K_=kam(t,1.02+.05*kl((t-52.4)/1.4),540,960,1.2*math.sin(t*1.4),10*puls(t,ts,.10)); B=Sc(t,K_,Lampe(330,820,h=820,styrke=1.35)); X,Y=felt(K_,2); R=np.hypot(X-540,(Y-960)*.90); n=stoej(512,5,4,6); q1=n[(Y*.40+20*t).astype(int)%512,(X*.40).astype(int)%512]; ro=1.25*np.exp(-np.clip(900-R,0,None)/75)*(.40+.9*q1)*(R<960); hx=np.zeros_like(X); hy=np.zeros_like(X); L=[]; bo='SORGER'; Ts=[_bog(c) for c in bo]; bw=sum(q.b for q in Ts)*1.0; x=540-bw/2*.94
    for i,T in enumerate(Ts):
        cx=x+T.b*.47; x+=T.b*.94; ned=ud3(kl((t-td-.03*i)/.16)); op=kl((t-ts-.014*i+.10)/.10); k=ned*(1-op); f=fjed(t-ts-.014*i,3.6,6) if t>ts else 0; b_=7*math.sin(2*pi*t/(2*SLAG)+i*1.1); y=1120+b_*(1-k)+30*k; L.append((T,cx+8*math.sin(t*2+i)*k,y,k,op,f,i))
        for t0,st in ((td+.03*i,.55),(ts+.022*i,.95)): a=ringe(X,Y,cx,1120,t,t0,st); hx+=a[0]; hy+=a[1]; ro=np.maximum(ro,a[2]*.75)
        d=np.hypot((X-cx)/ (T.b*.52),(Y-1120)/118); ro=np.maximum(ro,(1-k)*.85*np.exp(-np.clip(d-.95,0,None)/.10)*(.3+.9*q1))
    w=_ord28(); ro=np.maximum(ro,w.ro(t,K_)); w_=dict(uro=.34,dyb=(.17,.040,.0015),gr=(.50,.165,.006),maane=(.50,.36,.18),glim=.30,skumf=(1.,.93,.78)); B.ting=[]
    I=hav(B,np.ones((BH,BW,3),f32),ro=ro,varp=(hx,hy),off=(t*12,t*8),**w_); r=np.random.default_rng(28); bl=[]
    for i in range(80): u=(t*r.uniform(.5,1.1)+r.random())%1; bx,by=r.uniform(80,1000),r.uniform(330,1800); bl.append((bx+16*u*r.uniform(-1,1),by+10*u,bx+.6,by+10*u,ln(3,11,u),.55*(1-u)**.5))
    I=straaler(I,B,[(a,b,a+.6,b,c,d) for a,b,_,_,c,d in bl],(1.,.80,.42),.55); I=w.lys(I,B,farve=(1.05,.93,.74),moerk=.62)
    for T,cx,y,k,op,f,i in L:
        if k>0: q=.72*k; B.ting=[(T,cx,y,1/T.s*(1-.16*k),6*math.sin(i*2.1+t*2)*k,0.,1.,(1-.10*k,1-.52*k,1-.90*k),0.,None,1-.35*k,False,0.)]; J=I.copy(); B._tegn(J,B.ting[0]); I=I*q+J*(1-q)
        else: s=1+.16*(f-1)*(f>0)+(.10*puls(t,ts+.014*i,.1) if op>0 else 0); B.ting=[(T,cx,y,1/T.s*s,3*math.sin(i*2.1+t*2),14.,1.,(1.45,1.25,1.05) if op>0 else (.72,.68,.62),1.,None,1.,False,0.)]; S=B._skygger(); I*=1-(1-S)*.6; B._tegn(I,B.ting[0])
    k1=ud3(kl((t-td+.22)/.20))*(1-ud3(kl((t-ts+.02)/.14))); 
    if k1>0: B.ting=[('peger',0,0,0,0,0,0,None,1.,None,1.,False,0.)]; B.ting=[]; B.saet('peger',620+30*math.sin(t*9),ln(2700,1730,k1),.74,-6+2*math.sin(t*9),30.); S=B._skygger(); I*=1-(1-S)*.5; B._tegn(I,B.ting[0])
    l=[]; [l.extend(spray(t,ts+.022*i,q[1],1120,7,(300,1300),.40,None,180,280+i,(5,12),.014)) for i,q in enumerate(L)]; I=_draaber(I,B,l,(1.0,.60,.14),.9); x_,y_=np.meshgrid((np.arange(BW)+.5)/SK,(np.arange(BH)+.5)/SK); M=np.linalg.inv(np.vstack([K_.M,[0,0,1]])); u,v=M[0,0]*x_+M[0,1]*y_+M[0,2],M[1,0]*x_+M[1,1]*y_+M[1,2]; R=np.hypot(u-540,(v-960)*.90); g=np.exp(-((R-968)/11)**2)+.6*np.exp(-((R-1010)/8)**2); ud=np.clip((R-955)/6,0,1)[...,None]; return I*(1-ud)+ud*(np.array([.030,.018,.010],f32)+g[...,None]*np.array([.75,.62,.42],f32)*.9)
# ---------- 29-30: de raaber, men jeg er ikke en matros
@mem(1)
def _ord29(): return Skum([[('SÅ',o('raab')),('DE',o('raab',1)),('RÅBER',o('raab',2))],[('"MAND',o('raab',3)),('OVER',o('raab',4))],[('BORD"',o('raab',5))]],y=95,b=950,maxs=330,mel=.15)
@mem(1)
def _ord30(): return Skum([[('MEN',o('matros')),("JEG'",o('matros',1)),('IKKE',o('matros',2))],[('EN',o('matros',3))],[('MATROS',o('matros',4))]],y=110,b=950,maxs=300,mel=.16) if 0 else Skum([[('MEN',o('matros')),("JEG'",o('matros',1))],[('IKKE',o('matros',2)),('EN',o('matros',3))],[('MATROS',o('matros',4))]],y=100,b=950,maxs=250,mel=.15)
@mem(1)
def _hue():
    """matroshue tegnet med tusch paa papir og klippet ud"""
    s=.8 if SK<.7 else 1.3; w,h=420,250
    def form():
        p=skia.Path(); p.moveTo(40,228); p.cubicTo(20,200,22,150,44,128); p.cubicTo(66,112,80,112,88,110); p.cubicTo(96,50,150,22,214,22); p.cubicTo(282,22,330,52,336,110); p.cubicTo(352,112,366,116,380,130); p.cubicTo(402,152,402,202,382,228); p.cubicTo(300,240,120,240,40,228); p.close(); return p
    def f(c):
        p=form(); c.drawPath(p,pn((1,1,1),1,20)); c.drawPath(p,pn((1,1,1))); k=pn((.05,.09,.22),1,7); c.drawPath(p,k); q=skia.Path(); q.moveTo(88,112); q.cubicTo(150,130,280,130,336,112); c.drawPath(q,k); [c.drawLine(x,124+4*math.sin(x),x-8+x*.04,150,pn((.05,.09,.22),1,4)) for x in range(110,330,34)]; c.drawLine(214,30,214,112,pn((.05,.09,.22),1,4)); c.save(); c.translate(212,190); a=pn((.05,.09,.22),1,7); c.drawLine(0,-24,0,24,a); c.drawLine(-14,-12,14,-12,a); b=skia.Path(); b.moveTo(-24,4); b.quadTo(-18,26,0,26); b.quadTo(18,26,24,4); c.drawPath(b,a); c.drawCircle(0,-28,6,a); c.restore()
    T=tegnting(w,h,f,s,40,None,.12); T.s=s; return T
@mem(1)
def _kryds():
    s=.8 if SK<.7 else 1.3; T=tegnting(330,250,lambda c:(c.drawLine(24,24,306,226,pn((.86,.03,.06),1,30)),c.drawLine(306,30,28,222,pn((.86,.03,.06),1,30))),s,40,None,.02); T.s=s; return T
@mem(4)
def _cta(i):
    """oelbrik med hjerte, plus eller taleboble"""
    s=.8 if SK<.7 else 1.2; d=292; tx,un=(('LIKE','hvis den ramte'),('FØLG','for mere'),('SKRIV','hvad du synes'))[i]; fa=((.80,.03,.07),(.02,.36,.24),(.05,.20,.52))[i]
    def f(c):
        c.drawCircle(d/2,d/2,d/2-2,pn((.97,.955,.90))); c.drawCircle(d/2,d/2,d/2-12,pn(fa,1,6)); c.save(); c.translate(d/2,92); p=pn(fa)
        if i==0: q=skia.Path(); q.moveTo(0,40); q.cubicTo(-14,20,-52,4,-52,-22); q.cubicTo(-52,-50,-16,-56,0,-26); q.cubicTo(16,-56,52,-50,52,-22); q.cubicTo(52,4,14,20,0,40); q.close(); c.drawPath(q,p)
        elif i==1: c.drawCircle(0,-4,44,pn(fa,1,11)); c.drawLine(-21,-4,21,-4,pn(fa,1,11)); c.drawLine(0,-25,0,17,pn(fa,1,11))
        else: q=skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-54,-44,108,72),22,22); q.moveTo(-26,20); q.lineTo(-34,52); q.lineTo(8,24); q.close(); c.drawPath(q,p); [c.drawCircle(x,-8,7,pn((.97,.955,.90))) for x in (-25,0,25)]
        c.restore(); skriv(c,tx,d/2,206,'alfa-slab-one',62,pn((.09,.08,.08)),0); skriv(c,un,d/2,240,'inter-600',23,pn((.22,.20,.19)),0)
    T=tegnting(d,d,f,s,40,None,.16); T.s=s; return T
CT=((o('raab',3),176,1452,-7),(o('raab',4),484,1494,4),(o('raab',5),792,1448,7))
@scene(53.82,cirkel,.40,m=.24,x=540,y=1120)
def s29(t):
    ti=o('matros',2); tm=o('matros',4); K_=kam(t,1.0+.03*kl((t-53.8)/2.9),540,960,1.6*math.sin(t*1.2),10*sum(puls(t,q[0],.08) for q in CT)); B=Sc(t,K_,Lampe(-420,600,h=760,styrke=2.2,kold=(.22,.40,.72))); X,Y=felt(K_,2); gx,gy=520+16*math.sin(t*1.7),1040+14*math.sin(t*2.3+1); hx=np.zeros_like(X); hy=np.zeros_like(X); ro=np.zeros_like(X); r_=5*math.sin(t*1.9); op=ud3(kl((t-53.88)/.30)); gy+=(1-op)*190; a,b,c=ringe(X,Y,gx,1130,t,53.92,1.3); hx+=a; hy+=b; ro=np.maximum(ro,c)                 # han dykker op
    for t0,x,y,_ in CT: a,b,c=ringe(X,Y,x,y,t,t0,.9); hx+=a; hy+=b; ro=np.maximum(ro,c); d=np.hypot(X-x,Y-y); ro=np.maximum(ro,(t>t0)*.8*np.exp(-np.clip(d-148,0,None)/16)*(.5+.5*math.sin(t*5+x)*.4))
    n=stoej(512,5,4,6); q1=n[(Y*.4-t*20).astype(int)%512,(X*.4).astype(int)%512]; d=np.hypot((X-gx)/1.45,(Y-gy-120)); ro=np.maximum(ro,.75*op*np.exp(-((d-262)/56)**2)*(.35+.9*q1)); w1,w2=_ord29(),_ord30(); r1=w1.ro(t,K_,ud=[55.12]*5+[55.43],opl=.13); r2=w2.ro(t,K_); hue_x,hue_y=gx+112,gy-178
    kast=kl((t-ti)/.36); hp=(gx+ln(118,318,kast),gy-ln(330,205,kast)-190*math.sin(pi*kast),-14+r_+ln(0,164,kast)*1.0,560*math.sin(pi*kast)); a,b,c=ringe(X,Y,gx+318,gy-205,t,ti+.36,.7); hx+=a; hy+=b; ro=np.maximum(ro,c); ro=np.maximum(np.maximum(ro,r1),r2); B.ting=[]; M_=_mvand(); B.saet(M_,gx,gy,.90,r_,a=op); T=_hue(); B.saet(T,hp[0],hp[1]+(8*math.sin(t*3) if kast>=1 else 0),ln(1.02,.88,kast)/T.s,hp[2]+(6*math.sin(t*2.4) if kast>=1 else 0),hp[3]+4,a=op)
    if t>tm-.02: q=_kryds(); s=1+.5*(1-ud3(kl((t-tm+.02)/.12))); B.saet(q,hp[0],hp[1]+8*math.sin(t*3),ln(1.,.88,1)*s/q.s,8,8,min(1,(t-tm+.02)/.05))
    for i,(t0,x,y,r) in enumerate(CT):
        k=kl((t-t0+.18)/.18)
        if k>0: T=_cta(i); b=1+.045*puls(t%SLAG,0,.12)*(t>t0+.2); B.saet(T,x+8*math.sin(t*1.8+i*2),y+8*math.sin(t*2.2+i),1.0*b/T.s*(1 if k<1 else .95+.05*fjed(t-t0,4,7)),r+4*math.sin(t*1.6+i*1.7)+(1-k)*120,ln(1500,0,k*k),blur=None if k>=1 else (0,34))
    S=B._skygger(); I=hav(B,1-(1-S)*.58,uro=1.0,ro=ro,varp=(hx,hy),off=(t*40,t*60)); I=w1.lys(I,B) if t<55.6 else I; I=w2.lys(I,B) if t>55.2 else I; [B._tegn(I,q) for q in B.ting]; return I
from scA import _mvand

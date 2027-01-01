"""Ukendt Kunstner – Feelings. Månetrykket: 24 rigtige træsnit i to farver, månen altid samme sted"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from mt import *
N=1711; B=2.3765/4; S=1e9
def toer(t,f=12): return math.floor(t*f+1e-6)/f
def pl(t,**k):
    """hver plade har sit tidspunkt: pl(t, K=1.2, L=1.5). Plader uden tid er trykt fra starten"""
    return {a:(1. if b is None else d_(t,b-.05,b+.17)) for a,b in k.items()}
def frisk(t,*ts): v=[t-x for x in ts if t>=x-.05]; return math.exp(-3.2*max(0,min(v))) if v else 0.
def skub(A,cx,cy,rx,ry,dx,dy,rot=0.):
    """skub et sted på trykket blødt til siden (hånden, båden, hovedet)"""
    x0,y0,x1,y1=[int(v) for v in (max(0,cx+PAD-2.4*rx),max(0,cy+PAD-2.4*ry),min(WP,cx+PAD+2.4*rx),min(HP,cy+PAD+2.4*ry))]; y,x=np.mgrid[y0:y1,x0:x1].astype(f32); u,v=x-cx-PAD,y-cy-PAD; g=np.exp(-.5*((u/rx)**2+(v/ry)**2)**1.6); a=math.radians(rot); A[y0:y1,x0:x1]=cv2.remap(A,x-g*dx+g*a*v,y-g*dy-g*a*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return A
def bundfald(A,y0=1500,y1=1950,d=.9):
    """mørk bokashi forneden"""
    k=np.clip((np.arange(HP)-PAD-y0)/(y1-y0),0,1)[:,None]**1.2*d*255; A[...,0]=np.maximum(A[...,0],(k*(A[...,3]>0)).astype(np.uint8)); return A
BEAT=[i*B for i in range(97)]
def puls(t,k=.07): return 1+k*slag(t,[x for x in BEAT[::2]],6)
M0=(540,560,340)
_m={}
def mo(navn,*a,**k):
    q=(navn,a,tuple(sorted(k.items())))
    if q not in _m: _m[q]=Motiv(navn,*a,**k)
    return _m[q]
def ark(t,A,H_,O=None,kart=None,t0=0,**k):
    """tryk + tekst + kartouche"""
    T=Ha=None; y=9.
    if O is not None: T,Ha,y=O.tegn(t)
    v=max(k.pop('vaad',0.),math.exp(-3.5*y)*.8); l=k.pop('lys',None) or Lys(bag=1.*puls(t)); L=tryk(A,H_,t,tekst=T,halo=Ha,lys=l,vaad=v,**k)
    if kart: stempel(L,*kartouche(*kart),k=1.)
    return L
# ================================================================ scenerne
from overgang import *; import lys as _l
from overgang import _kant
HA=dict(maks=900,mellem=.04)
def lyst(A,k,fra=.0): d=A[...,0].astype(f32)/255; A[...,0]=np.where(d>fra,np.clip(d+k,0,1)*255,d*255).astype(np.uint8); return A
def boks(A,x0,y0,x1,y1,d=None,r=None,f=None,s_=None):
    s=np.s_[y0+PAD:y1+PAD,x0+PAD:x1+PAD]
    for k,v in ((0,d),(1,s_),(2,r),(3,f)):
        if v is not None: A[s][...,k]=int(v*255)
    return A
O1=Ord((322,90,[('HUN',.262),("TA'R",.562)],3.0,dict(maks=470)),(500,206,[('MIN',.942),('HÅND',1.242)],3.0),(330,100,[('OG',3.372)],S),(478,186,[('INSISTERER',3.672)],S,dict(maks=1000)))
def s1(t):
    tt=toer(t)
    if t<1.242-1e-6: A=mo('goyu2',.80,-870,-60,gam=.85).lag(); A=skub(A,430,1420,210,290,5*math.sin(tt*9),0,.8*math.sin(tt*9))
    else:
        q=[3.672,7*B]; r=sum(d_(t,x-.03,x+.10) for x in q); rk=max(slag(t,q,5),0); vip=math.sin(tt*9)*(.5 if t<3.3 else 1); A=mo('goyu2',1.10,-1306,-656,gam=.85).lag(dx=40*r,zz=1+.07*r,om=(430,1400)); A=skub(A,420,1370,240,280,12*vip+46*rk,-8*rk,1.6*vip+3*rk)
    return ark(t,bundfald(A,1400,2000),himmel(.97,.88,.62,300,980,1),O1,('Hiroshige','1834'),vaad=.6*frisk(t,1.242))
O2=Ord((318,84,[('JEG',5.112),('VÅGNER',5.392)],7.38,dict(maks=500)),(446,200,[('OP',6.272)],7.38),(312,80,[('MEN',7.452),('KAN',7.772),("IKK'",8.112)],S,dict(maks=470)),(424,190,[('SIGE',8.332),('MERE',8.952)],S,dict(maks=880)))
def s2(t):
    op=ud(d_(t,6.18,6.42)); A=mo('vaagn',.72,-500,118,gam=.72).lag(dy=230*(1-op)); tt=toer(t); b=math.sin(tt*2*math.pi/B)*(1 if t>7.4 else 0); A=skub(A,475,1210+230*(1-op),130,85,15*b,-4*b)
    return ark(t,A,himmel(.97,.88,.72,300,1400,2),O2,('Yoshitoshi','1888'),plader=pl(t,K=4.6,L=5.392,M=5.392,D=6.272,R=6.272),vaad=.6*frisk(t,5.392,6.272))
O3=Ord((306,76,[('FOR',9.472),('JEG',10.422),('TROR',10.682)],S,dict(maks=480)),(402,76,[("IKK'",11.132),('JEG',11.362)],S),(542,172,[('FORSTÅR',11.602)],S,dict(maks=900)))
def s3(t):
    A=mo('coversnit',.516,-50,760,pap=.80,sort=.012,doed=.03,roed=0.,streg=1.2).lag(); A[PAD+1900:,:,0]=250; A[PAD+1900:,:,3]=255; h=slag(t,[11.602],5)
    return ark(t,bundfald(A,1500,1950),himmel(.97,.88,.46,300,1300,3),O3,('Ukendt Kunstner','Feelings'),plader=pl(t,K=8.,L=8.,M=10.422,D=10.682),vaad=.6*frisk(t,10.422,10.682))
O4=Ord((318,110,[('HUN',12.832)],14.03),(470,200,[('VENDER',13.142),('SIG',13.662)],14.03,dict(maks=980)),(296,84,[('OG',14.072)],S),(530,222,[('GÅR',14.262)],S,dict(maks=880)))
def kvx(t): u=max(0,toer(t,15)-14.262); return 120*u+1050*u*u
def s4(t):
    g=t>14.262; u=max(0,toer(t,15)-14.262); A=mo('kanal',1.62,-120,40,gam=.85).lag(dx=-60*u); A[...,2]=0; v=blod(d_(t,13.08,13.42)); sx=math.cos(math.pi*v); sx=sx if abs(sx)>.04 else .04*(1 if sx>=0 else -1); K_=mo('kvinde',1.62,30,110,gam=.85).lag(om=(495.,960),sx=sx,dx=kvx(t),dy=-20*abs(math.sin(u*11)) if g else 0,rot=2.2*math.sin(u*11) if g else 1.2*math.sin(toer(t)*3)); A=oven(A,K_)
    return ark(t,bundfald(A,1400,2000),himmel(.97,.88,.62,300,900,4,60),O4,('Hiroshige','1857'))
O5=Ord((350,76,[("JEG'",15.202),('IKKE',15.682)],16.58,dict(maks=430)),(462,176,[('SIKKER',16.032)],16.58,dict(maks=600)),(340,84,[('MEN',16.642),('JEG',17.002)],17.62,dict(maks=430)),(458,240,[('VED',17.272)],17.62),(326,74,[('AT',17.672)],18.44),(470,170,[('MÅNEN',17.872)],18.42,dict(maks=560)),(326,66,[('MÅNEN',18.40),('ER',18.452)],S,dict(maks=400)),(430,260,[('FULD',18.60)],S,dict(maks=600)))
def s5(t):
    A=mo('fyr',2.06,-383,-1283,None,gam=.9).lag(); k=1-d_(t,17.22,17.30); tt=toer(t); w=27*k; fejl=[(w*math.sin(tt*5+i*2.1),w*.7*math.cos(tt*4.1+i*1.7)) for i in range(5)]; A[...,2]=0
    _ring(A); f=d_(t,18.55,18.68); lyst(A,.06+.36*f,.05)
    # vandet fortsætter nedad: spejlet af det vand, der er i trykket
    y0=PAD+1200; n=HP-y0; src=A[y0-330:y0][::-1]; A[y0:]=cv2.resize(src,(WP,n),interpolation=cv2.INTER_LINEAR); A[y0:,:,3]=255; A[y0:,:,1]=0; kk=np.clip((np.arange(n)/420.),0,1)[:,None]; A[y0:,:,0]=np.clip(A[y0:,:,0]*.34+(mix(.34,.44,f)+.20*kk)*255,0,250).astype(np.uint8); A[y0-26:y0+26,:,:3]=cv2.GaussianBlur(A[y0-60:y0+60,:,:3],(0,0),9)[34:86]
    fase=-1.
    for b_,y_ in ((17.872,-.62),(18.16,-.05),(18.452,.5),(18.60,1.1)): fase=mix(fase,y_,ud(d_(t,b_-.05,b_+.12)))
    L=ark(t,A,himmel(.97,.88,.80,300,1250,5,40),O5,('Hiroshige','1857'),fejl=fejl,maane=(540,560,322),moerk=.86,fase=-fase,lys=Lys(bag=mix(.5,1.1,f)*puls(t),styrke=mix(.62,.55,f)),hul=_spejl(t)*f if f>0 else None,vaad=.6*frisk(t,17.27)+.5*frisk(t,18.60)); return L
def _spejl(t):
    """månen i vandet: vandrette glimt"""
    S0=np.zeros((H,W),np.uint8); r=np.random.default_rng(8)
    for i in range(34):
        y=1262+i*19+r.uniform(-4,4); b=(150-i*1.6)*(.35+.65*abs(math.sin(i*1.9+t*3.1+r.uniform(0,6)))); x=540+r.normal(0,26)+12*math.sin(t*2.4+i); h=4.5+i*.10; cv2.ellipse(S0,(int(x*4),int(y*4)),(int(b*4),int(h*4)),0,0,360,int(255*(1-i/44)),-1,cv2.LINE_AA,2)
    return S0.astype(f32)/255*.8
def _ring(A):
    """inde i grenens ring er der kun månen"""
    y,x=np.ogrid[0:HP,0:WP]; r=np.hypot(x-540-PAD,y-560-PAD); A[...,3]=np.where(r<326,np.where(A[...,0]>120,A[...,3]*(r>290),0),A[...,3]); return A
OF=Ord((430,260,[('FULD',18.60)],S,dict(maks=600)))
def s5b(t):
    """samme måne, fire gange, ét slag til hver"""
    i=max(0,int((t-32*B)/B+1e-6)); tt=toer(t); u=t-(32+i)*B
    if i==0: A=mo('blomme',1.87,-367,102,gam=.6).lag(rot=1.*math.sin(tt*6),om=(200,1300)); S_=himmel(.97,.86,.30,300,1250,6); q=('Hiroshige','1840-tal')
    elif i==1: A=mo('harer',1.61,-36,523,roed=1.5).lag(dy=-26*abs(math.sin(u*math.pi/B*2)) if 0 else 0); polygon(A,[(-27,1548),(122,1528),(300,1520),(300,1947),(-27,1947)],0,0); polygon(A,[(-27,1548),(122,1528),(300,1520),(300,1947),(-27,1947)],1,3); boks(A,-28,1640,1108,1948,d=.02,f=1,s_=0,r=0); S_=himmel(.97,.86,.60,300,1400,7); q=('Hiroshige','ca. 1850')
    elif i==2: A=mo('gaes',1.9,-340,110,gam=.8).lag(dx=150-260*u,dy=60+150*u); S_=himmel(.97,.86,.20,300,1700,8); q=('Hiroshige','1800-tal')
    else: A=mo('krage',.62,-960,330).lag(rot=1.2*math.sin(tt*8),om=(700,1700)); S_=himmel(.97,.86,.34,300,1500,9); q=('Kyosai','1880-tal')
    return ark(t,A,S_,OF,q,vaad=.5*frisk(t,(32+i)*B))
OA1=Ord((440,176,[('UHH-AH',21.75)],22.80,dict(maks=720)),(420,250,[('HA-',22.83),('HA',23.38)],S,HA))
def s6a(t):
    if t<22.80: q=toer(t); A=mo('ugle',1.6,-140,80,gam=.85).lag(rot=1.*math.sin(q*7),om=(600,1900)); A=skub(A,800,760,150,130,0,0,-13*math.sin(d_(t,21.8,22.5)*math.pi)); return ark(t,A,himmel(.97,.88,.55,300,1600,10,30),OA1,('Hiroshige','1830-tal'),vaad=.4*frisk(t,21.39))
    h=slag(t,[22.83,23.38],9); A=mo('hannya',1.72,-255,490,gam=.85).lag(dy=-30*h,rot=-2.4*h,om=(600,1900)); return ark(t,A,himmel(.97,.92,.80,300,1200,11),OA1,('Hokusai','1831'),vaad=.5*frisk(t,22.83))
O6=Ord((312,92,[('JEG',24.132),('HYLER',24.372)],S,dict(maks=470)),(446,206,[('NATTEN',25.002)],25.46,dict(maks=900)),(446,250,[('SORT',25.522)],S,dict(maks=900)))
def s6(t):
    A=mo('raeve2',.60,-215,-330,gam=.72).lag(); so=d_(t,25.48,25.60); tt=toer(t)
    for i,(x,y) in enumerate(((330,1260),(400,1330),(480,1250),(560,1330),(470,1480),(370,1500))): skub(A,x,y,34,40,0,-5*max(0,math.sin(tt*6+i*1.7)))
    d=A[...,0].astype(f32)/255; A[...,0]=(np.where(d>.20,np.clip(d-.07+so*.42,0,1),d*.6)*255).astype(np.uint8)
    return ark(t,A,himmel(.97,mix(.70,.99,so),mix(.52,.985,so),300,1100,12,140),O6,('Hiroshige','1857'),plader=pl(t,K=23.6,L=23.6,M=24.372,D=25.002),vaad=.7*frisk(t,25.50),hul=_ild(t),lys=Lys(styrke=mix(.62,.5,so),bag=puls(t)))
def _ild(t):
    """rævenes små flammer"""
    S0=np.zeros((H,W),np.uint8)
    for i,(x,y) in enumerate(RILD): q=.55+.45*math.sin(t*17+i*2.3)*math.sin(t*7.1+i); cv2.ellipse(S0,(int(x*4),int((y-3*q)*4)),(int((5+2*q)*4),int((11+5*q)*4)),8*math.sin(t*9+i),0,360,int(255*(.55+.45*q)),-1,cv2.LINE_AA,2)
    return cv2.GaussianBlur(S0,(0,0),1.3).astype(f32)/255
RILD=[]
O7=Ord((318,88,[('HUN',25.882),('TITTER',26.132)],27.02,dict(maks=480)),(446,236,[('FREM',26.742)],27.07,dict(maks=620)),(306,80,[('MAN',27.082),('VED',27.382),("IKK'",27.782)],S,dict(maks=480)),(474,196,[('HVORNÅR',28.012)],S,dict(maks=980)))
SPR=[(12*4*B,(540,560)),(49*B,(230,640)),(50*B,(700,905)),(51*B,(540,560))]
def s7(t):
    A=mo('skyer',3.5,-370,10,None,gam=.9,pap=.62,sort=.02,roed=0.,doed=.0).lag(dx=-30*(t-25.9)); d=A[...,0].astype(f32)/255; y=(np.arange(HP)-PAD)[:,None]; x=(np.arange(WP)-PAD)[None]; sky=np.clip((1000-y)/160,0,1); blend=np.clip((d-.52)/.12,0,1); A[...,3]=(np.maximum(1-sky,sky*blend*np.clip((y-385)/110,0,1)*np.clip((860-y)/60,0,1))*255).astype(np.uint8); A[...,0]=(np.clip(np.where(y>1000,d*.9+.14,d),0,1)*255).astype(np.uint8); A[...,1]=(A[...,1]*(1-sky)).astype(np.uint8)
    k=ud(d_(t,26.50,26.95)); mx,my=540,mix(1080,560,k)
    for ts,(a,b) in SPR:
        if t>=ts: mx,my=a,b
    return ark(t,bundfald(A,1500,2000,.8),himmel(.97,.86,.60,300,1100,13),O7,('Kiyochika','tryk 1929'),maane=(mx,my,340),vaad=.4*frisk(t,*[q for q,_ in SPR]))
OA2=Ord((440,176,[('UHH-AH',31.25)],32.30,dict(maks=720)),(410,250,[('HA-',32.33),('HA',32.88)],S,HA))
def s8(t):
    h=slag(t,[32.33,32.88],9); sl=blod(d_(t,33.14,33.27)); A=mo('hotei',1.42,-70,330).lag(dy=-20*h,rot=-1.8*h,om=(560,1900)); return ark(t,A,himmel(.97,.88,.62,300,1500,14),OA2,('Yoshitoshi','1881'),vaad=.4*frisk(t,30.9),lys=Lys(bag=(1-sl)*puls(t),styrke=.62*(1-.9*sl),skaer=.1*(1-sl)))
O9=Ord((330,88,[('HUN',33.612),('LYSER',33.892)],S,dict(maks=480)),(462,216,[('NATTEN',34.502)],35.13,dict(maks=900)),(462,270,[('OP',35.172)],S))
def s9(t):
    l=ud(d_(t,33.95,34.5)); o=ud(d_(t,35.12,35.35)); b=d_(t,33.86,33.92); A=mo('fyrvaerk',1.72,-180,200,gam=1.).lag(); lyst(A,-.20*l-.22*o,.05); A[...,2]=0; L=ark(t,A,himmel(.985,mix(mix(.98,.86,l),.70,o),mix(mix(.98,.52,l),.20,o),300,1050,15,50),O9,('Hiroshige','1858'),maane=(540,560,mix(4,340,ud(d_(t,33.86,34.06)))),lys=Lys(styrke=mix(.26,.62,l),bag=mix(0,1.35,b)*(1-.25*d_(t,34.2,35)+.5*o)*puls(t),skaer=mix(0,.24,b)*(1+1.2*o),grund=.012+.05*o),hul=_gnist(t),moerk=.9*(1-b),fase=1.2); return L
@functools.lru_cache(1)
def _gpkt():
    r=np.random.default_rng(4); return [(r.uniform(0,2*math.pi),r.uniform(.55,1.25),r.uniform(2.5,6.5),r.uniform(0,1)) for _ in range(230)]
def _gnist(t):
    S0=np.zeros((H,W),np.uint8)
    if t<33.9:          # raketten på vej op
        k=d_(t,33.3,33.88); 
        for j in range(26):
            q=k-j*.012
            if 0<q<=1: cv2.circle(S0,(int((540+70*math.sin(q*2.4+.8)-50*(1-q))*4),int(mix(1330,560,ud(q))*4)),int((6-j*.2)*4),int(255*(1-j/28)),-1,cv2.LINE_AA,2)
    else:
        u=t-33.88; e=1-math.exp(-3.2*u)
        for a,v,rr,f in _gpkt():
            r=(330+430*v*e); x,y=540+r*math.cos(a),560+r*math.sin(a)+120*u*u*.8*v; al=max(0,1-d_(u,.5+f*.6,1.1+f*.7)); q=.6+.4*math.sin(40*t+f*99)
            if al>0:
                cv2.circle(S0,(int(x*4),int(y*4)),int(rr*4),int(255*al*q),-1,cv2.LINE_AA,2)
                x2,y2=540+(r-60*math.exp(-2*u)-8)*math.cos(a),560+(r-60*math.exp(-2*u)-8)*math.sin(a)+120*u*u*.8*v; cv2.line(S0,(int(x*4),int(y*4)),(int(x2*4),int(y2*4)),int(150*al*q),2,cv2.LINE_AA,2)
    return S0.astype(f32)/255
O10=Ord((288,72,[('HUN',35.352),('FØRER',35.642)],36.84,dict(maks=440)),(458,176,[('HÅNDEN',36.312)],36.84,dict(maks=880)),(288,72,[('GENNEM',36.892),('MIT',37.472)],S,dict(maks=470)),(470,206,[('HÅR',37.702)],S))
def s10(t,ud_=None):
    tt=toer(t); u=math.sin((tt-36.3)*2*math.pi/(2*B)) if t>36.3 else 0; A=mo('haar',1.55,-165,600).lag(); A=skub(A,930,1430,170,90,-28*u,16*u); q=pl(t,K=35.2,L=35.642,M=36.312,R=36.312,D=37.702); return ark(t,A,himmel(.97,.88,.72,300,1400,16),O10,('Utamaro','1798'),plader=q,vaad=.6*frisk(t,35.642,36.312)+1.1*frisk(t,37.70),**({'ud_':ud_} if ud_ is not None else {}))
_b={}
def blok(t):
    """træblokken, som trykket lige er løftet af"""
    if 'b' not in _b: u=[]; s10(38.6,u); _b['b']=Blok(u[0])
    k=d_(t,38.4,40.45); z=1.0+.16*k; L=_b['b'].lys(mix(1150,-60,blod(k)),mix(250,1150,k)); return cv2.warpAffine(L,f32([[z,0,540*(1-z)],[0,z,1050*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
OA3=Ord((400,176,[('UHH-AH',40.77)],41.79,dict(maks=720)),(400,250,[('HA-',41.83),('HA',42.38)],S,HA))
def s11(t):
    i=0 if t<41.80 else 1 if t<42.35 else 2; h=slag(t,[40.77,41.83,42.38],9); m=(('ansigtC',3.2,-1487,-1550),('ansigtB',3.2,-1237,666),('ansigtA',3.2,-76,-262))[i]; A=mo('ansigt',m[1],m[2],m[3],m[0]).lag(dy=-24*h,rot=(-2,2,-2)[i]*h,om=(540,1900)); A[...,2]=0; i==0 and boks(A,905,880,1080,1050,f=0); return ark(t,A,himmel(.97,.88,.74,300,1400,17+i),OA3,('Kuniyoshi','1848'),vaad=.5*frisk(t,41.83,42.38))
O12=Ord((318,104,[('HUN',43.092)],S),(456,196,[('DANSER',43.402)],43.98,dict(maks=900)),(456,196,[('DANSEN',44.022)],S,dict(maks=900)))
def s12(t):
    tt=toer(t); v=math.sin(tt*math.pi/B*2)
    if t<44.0: A=mo('kuzunoha',.47,-10,640,gam=.8).lag(rot=4*v,om=(520,1950),dx=30*v); q=('Shunei','1795')
    else: A=mo('danseraev',.70,-60,-60,gam=.75).lag(rot=6*v,om=(620,1750),dx=30*v,dy=-34*abs(v)); q=('Ohara Koson','1900-tal')
    return ark(t,A,himmel(.97,.88,.62,300,1500,20),O12,q,vaad=.5*frisk(t,44.0))
O13=Ord((318,88,[('TRÆKKER',44.562)],S,dict(maks=480)),(446,184,[('TIDEVANDET',45.182)],S,dict(maks=1000)))
def s13(t):
    k=blod(d_(t,44.45,46.3)); s=math.sin(t*2.6); A=mo('boelge',.66,-360,720).lag(dy=560*(1-k)+14*s,dx=-60*k+8*math.cos(t*2.1),rot=-1.2*s); return ark(t,A,himmel(.97,.88,.40,300,1500,21),O13,('Hokusai','1831'),vaad=.4*frisk(t,45.18))
OY=Ord((312,96,[('ÅR',46.522)],S),(444,96,[('EFTER',46.812)],S),(620,190,[('ÅR',47.382)],S))
def s14(t):
    s=math.sin(t*2.6)
    if t<47.34: A=mo('naruto',.62,-270,300).lag(dy=12*s,dx=10*math.cos(2.1*t),zz=1.02,om=(300,1700)); A[:PAD+885,:,3]=0; q=('Hiroshige','1855'); S_=himmel(.97,.88,.30,300,1300,22)
    else: A=mo('sekka',2.75,-60,860).lag(dy=14*s,dx=16*math.cos(2.1*t)); q=('Sekka','1909'); S_=himmel(.97,.88,.60,300,1000,23)
    return ark(t,A,S_,OY,q,vaad=.5*frisk(t,46.52,47.38))
OA4=Ord((440,176,[('UHH-AH',50.27)],51.30,dict(maks=720)),(410,250,[('HA-',51.33),('HA',51.88)],S,HA))
def s15(t):
    tt=toer(t); A=mo('graes',2.9,-700,330,gam=1.1).lag(rot=1.1*math.sin(tt*2),om=(540,1900),dx=16*math.sin(tt*1.3)); L=ark(t,A,himmel(.97,.88,.46,300,1500,24),OA4,('Sekka','1909'))
    for i,(o,t0) in enumerate((('LIKE',82*B),('FØLG',83*B),('SKRIV',84*B))):
        if t>=t0-.04: k=d_(t,t0-.04,t0+.02); a,h=_segl(o,212+314*i,1150,(-5,3,-3)[i],round(1+.25*(1-ud(d_(t,t0-.04,t0+.10))),3)); L=stempel(L,a,h,k=.97*k,lysn=1.15+.3*math.exp(-6*max(0,t-t0)))
    return L
@functools.lru_cache(64)
def _segl(o,cx,cy,rot,z):
    f=skia.Font(_l._tf('anton'),112); S_=skia.Surface(W,H); c=S_.getCanvas(); c.clear(0); c.translate(cx,cy); c.rotate(rot); c.scale(z,z); b=max(f.measureText(o)+54,214); rr=skia.Rect.MakeXYWH(-b/2,-92,b,184); c.drawRoundRect(rr,20,20,skia.Paint(AntiAlias=True,Color=0xFFFF0000)); c.drawRoundRect(skia.Rect.MakeXYWH(-b/2+9,-83,b-18,166),13,13,skia.Paint(AntiAlias=True,Color=0xFF00FF00,Style=skia.Paint.kStroke_Style,StrokeWidth=4.)); c.drawString(o,-f.measureText(o)/2,112*.44,f,skia.Paint(AntiAlias=True,Color=0xFF00FF00)); q=S_.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255; r=stoej(W,H,7,33,2); a=q[...,3]*(1-.55*np.clip((r-.70)*6,0,1)); return a,q[...,1]
O16=Ord((312,76,[("JEG'",52.632),('IKKE',53.072)],54.60,dict(maks=470)),(420,186,[('SIKKER',53.532)],54.60,dict(maks=900)),(312,80,[('MEN',54.652),('JEG',54.962)],55.61,dict(maks=470)),(420,220,[('TROR',55.192)],55.61,dict(maks=900)),(306,74,[('AT',55.652)],56.34),(440,180,[('MÅNEN',55.842)],56.34,dict(maks=900)),(312,68,[('MÅNEN',56.32),('ER',56.35)],S,dict(maks=440)),(410,250,[('FULD',56.60)],S,dict(maks=940)))
def s16(t):
    tt=toer(t); v=math.sin((t-52.5)*2.6); d=d_(t,56.54,56.62); m=mo('gotobei2',1.5,-90,135); A=m.lag(rot=3.2*v,om=(560,2100),dx=30*v); fejl=[(13*d*math.sin(tt*9+i*2),9*d*math.cos(tt*8+i*2)) for i in range(5)]; h=_skive(540+150*d,560+46*d,340)*.75*(1-A[PAD:-PAD,PAD:-PAD,3]/255.) if d>0 else None
    return ark(t,A,himmel(.97,.88,.55,300,1500,25),O16,('Shunei','1790'),maane=(540+46*v*(1-.3*d),560+18*math.sin((t-52.5)*5.2),340),fejl=fejl,hul=h)
def _skive(cx,cy,R): x,y=gitter(); return np.clip(R-np.hypot(x-cx,y-cy)+.5,0,1)
SC=[(0,s1),(4.85,s2),(9.34,s3),(12.60,s4),(15.0,s5),(32*B,s5b),(36*B,s6a),(23.84,s6),(25.85,s7),(30.90,s8),(33.27,s9),(35.60,s10),(38.70,blok),(40.32,s11),(42.85,s12),(44.50,s13),(46.49,s14),(48.55,s15),(52.44,s16)]
SKIFT=[(4.60,5.06,lambda a,b,p,t:krol(a,b,p,38)),(9.27,9.46,lambda a,b,p,t:ark_ned(a,b,p,(.25,-1),-5)),(12.36,12.82,lambda a,b,p,t:gnides(a,b,p,1)),(36*B-.07,36*B+.20,lambda a,b,p,t:vend(a,b,p)),(23.72,24.04,lambda a,b,p,t:dyk(a,b,p)),(30.74,31.12,lambda a,b,p,t:riv(a,b,p)),(38.46,38.98,lambda a,b,p,t:krol(a,b,p,-62,150)),(40.22,40.44,lambda a,b,p,t:ark_ned(a,b,p,(0,1),4,7)),(42.74,43.00,lambda a,b,p,t:vend(a,b,p,False)),(44.38,44.60,lambda a,b,p,t:boelgekant(a,b,p,True,t)),(48.36,48.70,lambda a,b,p,t:boelgekant(a,b,p,False,t)),(52.30,52.56,lambda a,b,p,t:ryk(a,b,p,(1,.1)))]
def nr(t): return [i for i,(a,f) in enumerate(SC) if t>=a-1e-6][-1]
def raa(t):
    for a,b,f in SKIFT:
        if a<t<b: i=nr(a); return f(SC[i][1](t),SC[i+1][1](t),(t-a)/(b-a),t)
    if 14.58<t<15.5:          # hun trækker det næste tryk med sig ud
        a,b=s4(t),s5(t); x,y=gitter(); e=mix(-80,495+kvx(t)-150,blod(d_(t,14.58,14.90)))+10*_kant(3,H)[:,None]; m=np.clip(e-x+.5,0,1); O=a*(1-.55*np.exp(-np.maximum(x-e,0)/45)*(1-m))[...,None]; return O*(1-m[...,None])+b*m[...,None]
    if 35.42<t<35.80:         # lyset brænder igennem papiret
        k=blod(d_(t,35.42,35.62)); u=1-d_(t,35.62,35.80); f=s9 if t<35.60 else s10; q=k if t<35.60 else u; L=f(t); P,TR,_,_=washi(); return L*(1-.72*q)+TR[...,None]*f32((1.,.80,.50))*.95*q
    if t>56.90: return ryk(s16(t),s1(t-N/FPS),(t-56.90)/(N/FPS-56.90),(1,-.1))
    return SC[nr(t)][1](t)
def billede(n):
    t=n/FPS; L=raa(t); I=fremkald(L,t,1.25,gloed=.055,graense=.8,korn=.028,vig=.50,sort=.012); I=maerkat(I,'POV: du er forelsket i månen',t); return vandmaerke(I,a=.30)
if __name__=='__main__':
    if sys.argv[1]=='stil':
        for n in sys.argv[3:]: gem(billede(int(float(n)*FPS) if '.' in n else int(n)),f'{sys.argv[2]}/{int(float(n)*FPS) if "." in n else int(n):04d}.png')
    elif sys.argv[1]=='del':
        import subprocess
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write((np.clip(billede(n),0,1)*255+.5).astype(np.uint8).tobytes())
        p.stdin.close(); assert p.wait()==0

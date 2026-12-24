from sc2 import *
from lys import _ordlag
# ============================================================ 8 GODFATHER: haanden holder marionetkorset, bogstaverne haenger i snore, og CORLEONE bliver klippet ned
KORT_=dict(st=236,y=905)
HOLD=p((-2,58,64,34),(0,62,66,36),(2,64,68,36),(4,62,66,34),(10,62,20,18,26))
def s08(t):
    S,A=mursten();g0,ing,cor=O('god',0),O('god',1),O('god',2);kl=cor+.62;ind_=ud(d_(t,17.86,18.16));ud_h=ind(d_(t,20.55,21.15))
    x,y=gitter();r=mix(1500.,820.,ud(d_(t,17.80,18.14)))+900*ind(d_(t,20.75,21.2));V=np.clip((r-np.hypot((x-540)*1.05,(y-960)*.86))/70+.5,0,1);V=blod_np(V)*(1.06-.22*np.hypot(x-540,y-900)/1100)
    sv=lambda i,f=1.:(3.4*math.sin(2.645*(t-18.)+i*.55)+5*math.exp(-3*max(0,t-g0))*math.sin(9*(t-g0)+i))*f
    hx_,hy=540+9*math.sin(2.645*(t-18.)),-40-760*(1-ind_)-900*ud_h-10*slag(t,SLAG,7);st=640
    hv=[han(HOLD,hx_-6,hy,st,0,38,178)]
    kx,ky=hx_,hy+st*.70;dr=5*math.sin(2.645*(t-18.)+.4);cs,sn=math.cos(math.radians(dr)),math.sin(math.radians(dr));R=lambda u,v:(kx+u*cs-v*sn,ky+u*sn+v*cs)
    # korset
    kors=lambda c:[c.drawLine(*R(*a),*R(*b),skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)) for a,b,w in(((-400,14),(400,14),26),((-230,-46),(230,74),22),((0,-60),(0,60),30))]
    V=V*skygge(hv,s0=3.,s1=13.);V=V*(1-gobo(kors,2.4,2))
    M1,top=haengt(None,None,'GODFATHER',236,540,KORT_['y'],t,vink=sv,dxy=lambda i:(6*math.sin(2.645*(t-18.)+i*.4),0-1000*(1-ind_)+4*math.sin(5.29*t+i)-1100*ud_h),hoej=1.18);n=len(top);øje=[R(-400+800*i/(n-1),20) for i in range(n)];V=snore(V,list(zip(øje,top)))
    M=M1;ls=GLØD
    # INGEN / CORLEONE
    k3=ud(d_(t,cor-.05,cor+.08))
    if k3>0:
        fal=max(0.,t-kl)
        def dx3(i):
            r_=np.random.default_rng(40+i);f=max(0.,fal-.02*r_.random()*3);y_=.5*5200*f*f;gulv=LAND[i][1]-CORY;y2=min(y_,gulv);return (LAND[i][0]*min(1,f/.55)+3*math.sin(2.645*t+i)*(fal<=0),y2-46*abs(math.sin(9*(f-tg)))*math.exp(-7*(f-tg)) if (tg:=math.sqrt(gulv/2600))<f else y2)
        def v3(i): r_=np.random.default_rng(70+i);return sv(i,.8)*(fal<=0)+LAND[i][2]*min(1,fal/.5)
        M3,top3=haengt(None,None,'CORLEONE',236,540,CORY,t,vink=v3,dxy=dx3,hoej=1.12);M3=M3*k3;ACCM=M3
        if fal<=0: V=snore(V,[((X_+(X_-540)*.0,KORT_['y']+6),(X_,Y_)) for X_,Y_ in top3],styrke=.92*k3)
        elif fal<.4: V=snore(V,[((X_,KORT_['y']+6),(X_+18*math.sin(30*fal+i),KORT_['y']+6+(CORY-KORT_['y']-236)*.55*max(0,1-fal*2.5))) for i,(X_,Y_) in enumerate([(540+(j-3.5)*112,0) for j in range(8)])],styrke=.92)
    else: ACCM=None
    # saksen: to fingre klipper snorene over
    if cor+.12<t<kl+.55:
        kx_=nogle(t,[(cor+.12,640.),(kl-.06,0.),(kl+.10,0.),(kl+.5,700.)]);ab=nogle(t,[(cor+.12,22.),(kl-.10,24.),(kl,1.),(kl+.2,10.)]);saks=p((ab*.62,4,6,4),(-ab*.62,4,6,4),KN,KN,(20,58,36,46,54));V=V*skygge([hun(saks,900+kx_,1088,560,0,0,-92)],s0=2.6,s1=13.)
    dx_,dy_=22,18
    sk=cv2.warpAffine(np.maximum(M,ACCM) if ACCM is not None else M,f32([[1,0,dx_],[0,1,dy_]]),(W,H));V=V*(1-.92*cv2.GaussianBlur(sk,(0,0),4.));L=lyset(S,A,V,ls);paa_L(L,M,SORT)
    if ACCM is not None: paa_L(L,ACCM,ACC)
    return L
GLØD=((1.62,1.30,.92),(.26,.25,.29));CORY=1430
LAND=[(-30,1700,-78),(-22,1755,24),(-10,1690,96),(-6,1760,-14),(10,1700,82),(14,1752,-30),(-34,1690,-92),(-52,1758,38)]
def tekst08(L,ls,t):
    ing=O('god',1);tekst(L,stak2_(1010,[([('INGEN',ing)],175,())],20.62),t);return L
def stak2_(y,rk,til):
    from tekster import stak2;return stak2(y,rk,til)
# ============================================================ 9 VELSIGNELSE: foldede haender i lyset fra et kirkevindue med rosa glas
b9=p((0,2,4,3),t=(8,16,0,4,4),led=(-48,0))
def s09(t):
    S,A=vaeg('white_plaster_02',1.3,maet=.12,lys=.68);V3=kirkerude();k=bølge(t,21.02,21.40);u=.985+.03*math.sin(1.5*t);dx=150*(1-ud(d_(t,20.98,21.55)));V3=V3*(k*u);b=5*slag(t,SLAG,8);sp_=(1-bølge(t,21.08,21.50));V3=np.roll(V3,0,0) if dx<1 else cv2.warpAffine(V3,f32([[1,0,-dx],[0,1,-dx*.5]]),(W,H))
    Hs=skygge([han(b9,452-260*sp_,1660+b,720,0,86,3-18*sp_),hun(b9,628+260*sp_,1660+b,720,0,86,-3+18*sp_,True)],s0=3.,s1=13.);return lyset(S,A,V3*Hs[...,None],((1.72,1.56,1.38),(.30,.285,.33)),bounce=.5)
# ============================================================ 10 BEDSTE VEN: lillefingrene griber hinanden. SMILENDE: billedet af de to venner bliver sat paa vaeggen
li=p(KN,KN,KN,(-6,-6,34,40),(26,48,36,42,50))
@R_(6)
def foto_(navn,x0,y0,b,h,B,rot): return tape(*print_(HA+'/foto/'+navn+'.jpg',x0,y0,b,h,B),rot)
def s10(t):
    S,A=vaeg('white_stucco',1.6,dx=.55,dy=.3);v0,v1=O('ven',2),O('ven',4);kf=bølge(t,v1-.16,v1+.03);V=np.clip(vindue_(540,1000,1020,1800,1,2,.03,8.,-.12,9.),0,1)*palme(t+9,((1160,1500,900,-160,-34,3),(-60,240,820,28,40,8)),17)
    g=nogle(t,[(22.72,520.),(v0-.05,12.),(v0+.03,0.),(v1-.18,0.),(v1+.04,560.)]);tr=10*math.sin(22*(t-v0))*math.exp(-6*(t-v0)) if t>v0 else 0;b=4*slag(t,SLAG,8)
    if g<540: V=V*skygge([han(li,150-g,1250+tr-b,620,0,0,84,True),hun(li,962+g,1276-tr-b,620,0,0,-84,False)],s0=3.,s1=12.)
    if kf>0:
        S,A=S.copy(),A.copy();V=V.copy();F,a=foto_('v3',400,107,810,480,820,-4.);n=(.06*math.sin(26*(t-v1)))*math.exp(-9*max(0,t-v1));sk=1+.16*(1-kf);sm=O('ven',6);F2,a2=(cv2.resize(F,None,fx=sk,fy=sk),cv2.resize(a,None,fx=sk,fy=sk)) if sk>1.002 else (F,a);paa_mur(S,A,V,F2,a2*min(1,kf*3),530,1235-260*(1-kf),5+70*(1-kf))
        x=nogle(t,[(v1-.1,420.),(sm-.26,240.),(sm-.02,0.),(sm+.12,0.),(sm+.42,420.)]);q=np.radians(-28);tx,ty=np.sin(q),-np.cos(q);st=560;V=V*skygge([hun(ved(PEG,led=(0,8)),700-tx*(st*.86+x),1435-ty*(st*.86+x),st,0,0,-28)],s0=3.,s1=15.)
    return lyset(S,A,V,DAG)
# ============================================================ 11 LOYAL: hunden af haender goer paa slaget, og hendes haand klapper den
def s11(t):
    S,A=vaeg('painted_plaster_wall',1.3,dx=.6,dy=.5);V=np.clip(loevlys(t,3,140)*.55+.72*vindue_(520,1220,960,1120,1,1,0.,-6.,.10,24.),0,1);lo=O('loyal',3);i=[O('loyal',j) for j in(4,5,6,7)];ind_=ud(d_(t,24.74,25.02))
    gø=[lo,lo+.297,i[1]+.02,i[3]]+[25.26];m=max([0.]+[math.exp(-((t-a-.06)/.075)**2) for a in gø]);hop=26*m;rul=-7*m+3*math.sin(3*t);kl=bølge(t,i[0]-.30,i[0]);klap=nogle(t,[(i[0],0.),(i[1]-.08,1.),(i[1]+.12,0.),(i[2]-.02,1.),(i[2]+.16,0.),(i[3]-.02,1.),(27.4,0.)])
    H_=hund(m,770+560*(1-ind_),1330-hop,720,rul+5*kl,14*math.sin(6*t)*(1-kl)*.3+16*kl);Hs=skygge(H_,s0=3.,s1=12.)
    ex,ey=770+560*(1-ind_)-.30*720,1330-hop-.115*720;x,y=gitter();oej=np.exp(-(((x-ex)/15)**2+((y-ey)/11)**2)**2);Hs=np.maximum(Hs,oej)
    if kl>0: fl=p((2,10,14,8),(0,10,14,8),(-3,11,15,8),(-7,13,16,9),(30,20,0,8,8));V=V*skygge([hun(ved(fl,led=(20,0)),1010+500*(1-kl),900-140*(1-klap)-hop*.5,560,0,-90,-58-8*klap)],s0=5.,s1=16.)
    return lyset(S,A,V*Hs,DAG)

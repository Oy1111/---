from sc3 import *
# ============================================================ 12 10'ERNE: aarene bliver revet af kalenderen
@R_(8)
def aarside(aar,ny=False):
    b,h=640,700
    def g(c):
        c.drawRect(skia.Rect.MakeWH(b,h),skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(250,248,243)));f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/anton.ttf'),300);f2=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/inter-600.ttf'),25);s=str(aar);w=f.measureText(s);c.save();c.translate(b/2,345);c.scale(min(1.,560/w),1.);c.drawString(s,-w/2,0,f,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(*( (214,38,78) if ny else (24,22,24)))));c.restore();m=['JAN','FEB','MAR','APR','MAJ','JUN','JUL','AUG','SEP','OKT','NOV','DEC']
        for i,q in enumerate(m): x,y=74+(i%6)*98.5,436+(i//6)*122;c.drawString(q,x-f2.measureText(q)/2+0,y,f2,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(60,58,60)));[c.drawRect(skia.Rect.MakeXYWH(x-33+10*(k%7),y+14+13*(k//7),6,6),skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(*( (214,38,78) if k%7==6 else (150,147,146))))) for k in range(30)]
        c.drawLine(0,74,b,74,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(110,120,116,112),StrokeWidth=2,Style=skia.Paint.kStroke_Style,PathEffect=skia.DashPathEffect.Make([7,6],0)))
    F,a=rgba(b,h,g);F=F*(1-.05*stoej(b,h,240,aar,2)[...,None])*(.985+.03*stoej(b,h,5,aar+1,2)[...,None]);return F.astype(f32),a
@R_(1)
def ryg_():
    def g(c):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(4,4,680,84),8,8),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,88)],[skia.ColorSetRGB(236,60,96),skia.ColorSetRGB(206,34,72),skia.ColorSetRGB(150,20,48)])))
        for x in(120,344,568): c.drawCircle(x,46,15,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x-5,40),18,[skia.ColorSetRGB(250,250,250),skia.ColorSetRGB(170,172,178),skia.ColorSetRGB(84,86,92)])))
    return rgba(688,92,g)
def s12(t):
    S,A=vaeg('white_planks_clean',1.1,maet=.2);S,A=S.copy(),A.copy();V=np.clip(vindue_(560,960,1060,1900,1,2,.03,10.,-.16,10.),0,1)*palme(t+4,((1160,300,950,150,40,5),(-80,1560,820,-24,34,12)),17);V=V.copy();T=[O('tierne',1)+.02,O('tierne',3)+.02,O('tierne',5)+.02,O('tierne',9)];AAR=[2016,2017,2018,2019,2020];n=sum(t>=q for q in T);cx,cy=540,1300;ind_=ud(d_(t,27.10,27.36));cy+=1100*(1-ind_)
    F,a=aarside(AAR[n],n==4);b_=1+.02*slag(t,SLAG,9)
    for i in(3,2,1): paa_mur(S,A,V,F*.86,a,cx+3*i,cy+4*i,3.) if n<4 else None
    paa_mur(S,A,V,F,a,cx,cy,4.);R,ra=ryg_();paa_mur(S,A,V,R,ra,cx,cy-350,12.)
    # sider, der er revet af, falder
    for i,q in enumerate(T):
        u=(t-q)/.78
        if 0<=u<1.15:
            F,a=aarside(AAR[i]);h,w=a.shape;sd=1 if i%2 else -1;v=math.radians(sd*(6+58*u));lf=math.sin(min(1,u*2.4)*math.pi/2);cy_=cy+60*u+1750*u*u;cx_=cx+sd*(40*u+260*u*u);kort=math.cos(1.25*math.sin(min(1.2,u*1.6)*1.5));zz=1+.10*lf;c0,s0=math.cos(v),math.sin(v);P0=np.array([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]])*zz;P0[:,1]*=max(.25,kort);per=1+.16*lf*np.array([-1,-1,1,1]);P0=P0*per[:,None];Q=np.stack([P0[:,0]*c0-P0[:,1]*s0+cx_,P0[:,0]*s0+P0[:,1]*c0+cy_],1);x0,y0=np.floor(Q.min(0)).astype(int)-2;x1,y1=np.ceil(Q.max(0)).astype(int)+2
            if y0>H or x1<0 or x0>W: continue
            M=cv2.getPerspectiveTransform(f32([[0,0],[w,0],[w,h],[0,h]]),(Q-[x0,y0]).astype(f32));G=cv2.warpPerspective(F,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);ga=cv2.warpPerspective(a,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);paa_mur(S,A,V,G*(.80+.20*kort),ga,(x0+x1)/2,(y0+y1)/2,14+90*u)
    # haanden, der river
    K=[(27.1,0.)]
    for q in T: K+=[(q-.13,0.),(q+.10,1.),(q+.26,0.)] if q-.13>K[-1][0] else [(q+.10,1.),(q+.26,0.)]
    k=nogle(t,K);gr=p((0,46,46,18),(-1,52,48,20),(-2,56,50,22),(-3,60,52,24),(22,60,0,4,14));ud_h=520*(1-bølge(t,27.12,27.4))+900*bølge(t,T[3]+.14,T[3]+.5)
    V=V*skygge([han(ved(gr,led=(10,0)),1010+ud_h-70*k,1190+470*k,620,0,-90,-62-34*k)],s0=3.6,s1=15.);return lyset(S,A,V,DAG)
# ============================================================ 13 HVOR VIL DU HEN: fingeren peger rundt, og haenderne boejer tremmerne fra hinanden
def tremmer(k,s=6.):
    def g(c):
        c.clear(0xFFFFFFFF);z=P(0.,Style=skia.Paint.kStroke_Style,StrokeWidth=46,StrokeCap=skia.Paint.kRound_Cap)
        for i in range(-1,8):
            x0=64+i*158.7;sd=1 if x0>540 else -1;am=sd*k*300*math.exp(-max(0,abs(x0-540)-60)/230);q=skia.Path()
            for j in range(61): y=-40+j*2000/60;x=x0+(y-960)*.045+am*math.exp(-((y-1240)/400)**2);q.lineTo(x,y) if j else q.moveTo(x,y)
            c.drawPath(q,z)
        for y in(70,1845): c.drawLine(-20,y,1100,y+16,P(0.,Style=skia.Paint.kStroke_Style,StrokeWidth=52))
    return gobo(g,s)
def s13(t):
    S,A=vaeg('white_stucco',1.6,dx=.15,dy=.6);w=[O('hen',i) for i in range(4)];ing=O('hen',5);be=O('hen',6);k=ud(d_(t,ing-.02,be+.24));k=k+.05*math.sin(20*(t-be))*math.exp(-5*max(0,t-be))*(t>be);gr=bølge(t,30.92,31.10)
    V=tremmer(k)*(1-.0*k);
    if k>0: V=V*(1-(1-palme(t+20,((560,1960,1100,-112,40,21),(520,1960,1000,-66,-36,22)),12))*k*.9)
    pk=nogle(t,[(w[0]-.2,-104),(w[0]-.02,-52),(w[1]-.12,-50),(w[1],2),(w[2]-.08,4),(w[2]+.02,46),(w[3]-.06,48),(w[3]+.06,88),(30.95,88)])
    if gr<1: V=V*skygge([han(ved(PEG,led=(0,pk*.55)),540,1480+700*gr,610,0,0,pk)],s0=3.,s1=13.)
    if gr>0: x=300*k*.80;V=V*skygge([han(NAEVE,428-x-300*(1-gr),1420,520,0,0,14-24*k),hun(NAEVE,652+x+300*(1-gr),1420,540,0,0,-14+24*k,True)],s0=3.,s1=12.)
    return lyset(S,A,V,bl(DAG,VARM,k),eks=.94+.14*k)
# ============================================================ 14 RINGEFINGER: en rigtig guldring glider ned over skyggens finger. ANDRE FÅR LANGEFINGEREN
def guldring(b,h,band,for_=True,px=2,v=0.):
    """ringen set lidt ovenfra: forreste og bageste bue. (farve, alfa)"""
    w=int((b+8)*px);hh=int((h+band+8)*px);y,x=np.mgrid[0:hh,0:w].astype(f32);x=(x/px-4-b/2)/(b/2);y=y/px-4;e=np.sqrt(np.clip(1-x*x,0,1));f=h/2+(1 if for_ else -1)*e*h/2;m=np.clip((y-f)*px+.5,0,1)*np.clip((f+band-y)*px+.5,0,1)*(np.abs(x)<1);th=np.arcsin(np.clip(x,-1,1))+v;s=(y-f)/band;rund_=1-.55*(2*s-1)**4
    g=.34+.95*np.exp(-((th+.62)/.17)**2)+.60*np.exp(-((th-.50)/.13)**2)+.35*np.exp(-((th+.05)/.42)**2)-.20*np.exp(-((th-.95)/.25)**2)+.45*np.exp(-((th-1.32)/.10)**2);g=np.clip(g*rund_,.03,2.)*(1 if for_ else .42);F=np.stack([g*1.02,g*.70,g*.26],2)+np.clip(g-.95,0,1)[...,None]*f32((.4,.55,.7));return F.astype(f32),(m*np.clip((1-np.abs(x))*30,0,1)).astype(f32)
RH=p((8,2,5,4),(1,0,4,3),(-6,2,5,4),(-16,4,7,5),(46,12,0,8,8))
def s14(t):
    S,A=vaeg('beige_wall_001',1.4,maet=.12,dx=.4);S,A=S.copy(),A.copy();x,y=gitter();V=np.clip(vindue_(560,900,1040,1900,2,2,.03,-10.,.15,9.),0,1)*palme(t+14,((-60,1650,900,-34,30,31),(1140,240,860,146,-30,33)),18);V=V.copy();r0=O('ring',4);an=O('ring',5);la=O('ring',8);st=900
    lk=bølge(t,an-.02,an+.24);op=ud(d_(t,la-.10,la+.05));RHx=ved(RH);kn=dict(Index=KN,Middle=(1,84,92,58),Ring=(-2,86,92,58),Pinky=(-4,86,92,58),Thumb=(26,50,40,42,50),led=(0,0));q=bland(ved(RH,led=(0,0)),kn,lk);q['Middle']=bland(dict(a=q['Middle']),dict(a=(0,0,4,3)),op)['a']
    b=5*slag(t,SLAG,8);rys=9*math.sin(30*(t-la))*math.exp(-6*max(0,t-la))*(t>la);ind_=ud(d_(t,31.90,32.20));hx_,hy=560,1830+800*(1-ind_)-b-190*lk;rz=-3+rys*.35+3*lk
    a=arm('ham');V=V*skygge([(a,q,hx_,hy,st,0,0,rz,False)],s0=3.,s1=11.);a.stil(q);p1,p2=a.led_nu['HandRing1'][0],a.led_nu['HandRing2'][0];z=paa((p1+(p2-p1)*np.array([[.40],[1.],[2.2]])),hx_,hy,st,0,0,rz,False);d=z[1]-z[0];vin=math.degrees(math.atan2(d[0],-d[1])) if lk<.35 else 0.
    if t>r0-.42:
        k=nogle(t,[(r0-.42,0.),(r0-.16,.55),(r0+.05,1.)]);tipy=z[2][1];tx=z[2][0];X=mix(tx+18*(1-k),z[0][0],blod(max(0,(k-.45)/.55)));Y=mix(-120,tipy-10,min(1,k/.55)) if k<.55 else mix(tipy-10,z[0][1],(k-.55)/.45);B_=104.;glid=(k>.5);v=.9*math.sin(5*t)
        for for_ in(False,True):
            if not for_ and glid: continue
            F,al=guldring(B_,34,30,for_,v=.25*math.sin(3*t));F,al=drejet(F,al,vin+(1-k)*22);F=cv2.resize(F,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);al=cv2.resize(al,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);paa_mur(S,A,V,F,al,X,Y,mix(40,7,k),moerk=.9 if for_ else .5)
    return lyset(S,A,V,bl(VARM,GYLDEN,.5))
# ============================================================ 15 SNAK TIL MIG: to haender snakker, og paa RART taender discokuglen
def disko(t,s=5.):
    n=0;S_=skia.Surface(W//3,H//3);c=S_.getCanvas();c.clear(0xFF000000);c.scale(1/3,1/3);r=np.random.default_rng(6)
    for j in range(-7,8):
        for i in range(26):
            th=j*.155;ph=(i/26+(.5/26)*(j%2))*6.283+t*.62;X=math.tan(max(-1.35,min(1.35,((ph+math.pi)%6.283)-math.pi))) if abs(((ph+math.pi)%6.283)-math.pi)<1.35 else None
            if X is None: continue
            d=math.sqrt(1+X*X);x=540+X*620;y=560+math.tan(th)*d*900
            if not(-120<x<1200 and -120<y<2040): continue
            w=30*(1+.35*X*X);h=36*d;vv=math.degrees(math.atan2(y-560,x-540+1e-6))*.0;c.save();c.translate(x,y);c.rotate(math.degrees(math.atan(math.tan(th)*X/d))*1.0);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w,-h/2,2*w,h),9,9),P(.55+.45*((i*7+j*3)%5)/4));c.restore()
    a=S_.toarray()[...,0].astype(f32)/255;return cv2.resize(cv2.GaussianBlur(a,(0,0),s/3),(W,H),interpolation=cv2.INTER_CUBIC)
def s15(t):
    S,A=vaeg('white_stucco',1.6,dx=.8,dy=.1);w=[O('snak',i) for i in range(10)];ra=w[7];k=bølge(t,w[3]-.04,w[3]+.40);ks=bølge(t,ra-.10,ra+.12);dk=bølge(t,w[4],ra)
    m=lambda T,b=.075:max([0.]+[math.exp(-((t-a-.05)/b)**2) for a in T]);mh=m([w[0],w[1],w[2]]);md=m([35.42,w[3],w[4],w[5],w[6]]);lampe=vindue_(540,1180,1060,1500,1,1,0.,-8.,.10,30.);V=lampe*(1-.72*dk)+disko(t)*1.25*dk
    ind_=ud(d_(t,34.86,35.06));hx=lambda:182-420*(1-ind_)+66*k+102*ks;V=V*skygge([han(ved(tale(mix(.10,1.,mh)*(1-ks)+.2*ks),led=(6*mh,0)),hx(),1600-14*mh,640,0,90,10+10*ks+4*math.sin(5.3*t)),hun(ved(tale(mix(.10,1.,md)*(1-ks)+.2*ks),led=(6*md,0)),1080-hx(),1590-14*md,640,0,90,-10-10*ks+4*math.sin(5.3*t+2),True)],s0=3.,s1=12.)
    V3=V[...,None]*(1-dk*(1-f32((1.10,.74,.78))));return lyset(S,A,V3,GYLDEN,op=1-.32*dk)
# ============================================================ 16 GÅ HEL' VEJEN: to par fingre gaar side om side hen ad hylden mod solen
@R_(1)
def hylde():
    h=150;y,x=np.mgrid[0:h,0:W].astype(f32);al=.66*(1+.10*(stoej(W,h,220,3,3)-.5)+.05*(stoej(W,h,9,4,2)-.5));lys_=np.where(y<20,1.25,np.where(y<104,.80-.0012*(y-20),.32));F=(al*lys_)[...,None]*f32((1,.985,.95));a=np.clip((y+.5),0,1)*np.clip(106-y,0,1);return F.astype(f32),a.astype(f32)
def s16(t):
    S,A=vaeg('painted_plaster_wall',1.3,dx=.15,dy=.35);S,A=S.copy(),A.copy();x,y=gitter();V=np.clip(vindue_(640,1000,1000,1900,2,3,.03,-14.,.24,9.),0,1);F,a=hylde();yb=1545;u=d_(t,36.62,38.66);hx_=mix(96,900,u);fs=(t-36.83)/(60/101.)*math.pi*1.0+.2
    def par(hv,dx,ph,dy):
        s_=30*math.sin(fs*2+ph);løft=9*abs(math.cos(fs*2+ph));z=hv(ved(ben(s_),led=(0,0)),hx_+dx,yb-440+dy-løft,470,0,90,180-16+2.5*math.sin(fs*2+ph));return z
    V=V*skygge([par(hun,-215,1.2,14),par(han,75,0.,0)],s0=3.,s1=12.);y0=yb-4;V=np.where(y>y0+20,V*0+np.clip(vindue_(640,1000,1000,1900,2,3,.03,-14.,.24,9.),0,1),V);V=V.astype(f32);q=np.clip((y-(yb+104))/6,0,1)*np.exp(-np.clip(y-(yb+104),0,None)/60);V=V*(1-.95*q*(y>yb+100));S[yb-4:yb-4+150]=S[yb-4:yb-4+150]*(1-a[...,None])+F*a[...,None];A[yb-4:yb-4+150]=A[yb-4:yb-4+150]*(1-a[...,None])+F*a[...,None];A[yb+104:yb+260]*=(1-.5*np.exp(-np.arange(156)/50.))[:,None,None]
    return lyset(S,A,V,GYLDEN,eks=.92+.22*u)

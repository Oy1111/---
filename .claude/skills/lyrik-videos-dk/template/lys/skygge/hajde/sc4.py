from sc3 import *
# ============================================================ 12 10'ERNE: aarene bliver revet af kalenderen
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
def s13(t):
    S,A=vaeg('white_stucco',1.6,dx=.15,dy=.6);w=[O('hen',i) for i in range(4)];ing=O('hen',5);be=O('hen',6);k=ud(d_(t,ing-.02,be+.24));k=k+.05*math.sin(20*(t-be))*math.exp(-5*max(0,t-be))*(t>be);gr=bølge(t,30.92,31.10)
    V=tremmer(k)*(1-.0*k);
    if k>0: V=V*(1-(1-palme(t+20,((560,1960,1100,-112,40,21),(520,1960,1000,-66,-36,22)),12))*k*.9)
    pk=nogle(t,[(w[0]-.2,-104),(w[0]-.02,-52),(w[1]-.12,-50),(w[1],2),(w[2]-.08,4),(w[2]+.02,46),(w[3]-.06,48),(w[3]+.06,88),(30.95,88)])
    if gr<1: V=V*skygge([han(ved(PEG,led=(0,pk*.55)),540,1480+700*gr,610,0,0,pk)],s0=3.,s1=13.)
    if gr>0: x=300*k*.80;V=V*skygge([han(NAEVE,428-x-300*(1-gr),1420,520,0,0,14-24*k),hun(NAEVE,652+x+300*(1-gr),1420,540,0,0,-14+24*k,True)],s0=3.,s1=12.)
    return lyset(S,A,V,bl(DAG,VARM,k),eks=.94+.14*k)
# ============================================================ 14 RINGEFINGER: en rigtig guldring glider ned over skyggens finger. ANDRE FÅR LANGEFINGEREN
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
def s15(t):
    S,A=vaeg('white_stucco',1.6,dx=.8,dy=.1);w=[O('snak',i) for i in range(10)];ra=w[7];k=bølge(t,w[3]-.04,w[3]+.40);ks=bølge(t,ra-.10,ra+.12);dk=bølge(t,w[4],ra)
    m=lambda T,b=.075:max([0.]+[math.exp(-((t-a-.05)/b)**2) for a in T]);mh=m([w[0],w[1],w[2]]);md=m([35.42,w[3],w[4],w[5],w[6]]);lampe=vindue_(540,1180,1060,1500,1,1,0.,-8.,.10,30.);V=lampe*(1-.72*dk)+disko(t)*1.25*dk
    ind_=ud(d_(t,34.86,35.06));hx=lambda:182-420*(1-ind_)+66*k+102*ks;V=V*skygge([han(ved(tale(mix(.10,1.,mh)*(1-ks)+.2*ks),led=(6*mh,0)),hx(),1600-14*mh,640,0,90,10+10*ks+4*math.sin(5.3*t)),hun(ved(tale(mix(.10,1.,md)*(1-ks)+.2*ks),led=(6*md,0)),1080-hx(),1590-14*md,640,0,90,-10-10*ks+4*math.sin(5.3*t+2),True)],s0=3.,s1=12.)
    V3=V[...,None]*(1-dk*(1-f32((1.10,.74,.78))));return lyset(S,A,V3,GYLDEN,op=1-.32*dk)
# ============================================================ 16 GÅ HEL' VEJEN: to par fingre gaar side om side hen ad hylden mod solen
def s16(t):
    S,A=vaeg('painted_plaster_wall',1.3,dx=.15,dy=.35);S,A=S.copy(),A.copy();x,y=gitter();V=np.clip(vindue_(640,1000,1000,1900,2,3,.03,-14.,.24,9.),0,1);F,a=hylde();yb=1545;u=d_(t,36.62,38.66);hx_=mix(96,900,u);fs=(t-36.83)/(60/101.)*math.pi*1.0+.2
    def par(hv,dx,ph,dy):
        s_=30*math.sin(fs*2+ph);løft=9*abs(math.cos(fs*2+ph));z=hv(ved(ben(s_),led=(0,0)),hx_+dx,yb-440+dy-løft,470,0,90,180-16+2.5*math.sin(fs*2+ph));return z
    V=V*skygge([par(hun,-215,1.2,14),par(han,75,0.,0)],s0=3.,s1=12.);y0=yb-4;V=np.where(y>y0+20,V*0+np.clip(vindue_(640,1000,1000,1900,2,3,.03,-14.,.24,9.),0,1),V);V=V.astype(f32);q=np.clip((y-(yb+104))/6,0,1)*np.exp(-np.clip(y-(yb+104),0,None)/60);V=V*(1-.95*q*(y>yb+100));S[yb-4:yb-4+150]=S[yb-4:yb-4+150]*(1-a[...,None])+F*a[...,None];A[yb-4:yb-4+150]=A[yb-4:yb-4+150]*(1-a[...,None])+F*a[...,None];A[yb+104:yb+260]*=(1-.5*np.exp(-np.arange(156)/50.))[:,None,None]
    return lyset(S,A,V,GYLDEN,eks=.92+.22*u)

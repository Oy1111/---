# Livsstil som dashcam-optagelse: 22 takter, 16 aar, ét koeretur. python3 film.py stil MAPPE/ n n n | del a b fil.mp4
from ting import *
import subprocess,skaerme as SK,udklip as UK
T=lambda m:m-T0                                                                        # mp3-tid -> t
# ================================================================== vejret og smaatingene
def fnug(L,t,t0,n=46,seed=3,st=1.):
    """blade og papir, der blaeser paa tvaers"""
    k=A_(t,t0-.05,t0+.12)*(1-A_(t,t0+.75,t0+1.1))
    if k<=0: return L
    r=np.random.default_rng(seed)
    def g(c):
        for i in range(n):
            z=r.random(); fart=1500+2600*z; x=-500-1600*r.random()+fart*(t-t0); y=r.uniform(150,1620)+60*math.sin(7*t+i); s=7+40*z**2.2; w=r.uniform(0,360)+r.uniform(-900,900)*t; gl=r.uniform(.25,.9); hv=r.random()<.35
            if x<-200 or x>1300: continue
            for j in range(4):
                c.save(); c.translate(x-j*fart/30*.16,y+j*3*math.sin(i)); c.rotate(w-j*6); c.scale(1,.35+.65*abs(math.cos(w*.011+i))); p=skia.Path(); 
                if hv: p.addRect(skia.Rect.MakeXYWH(-s*.8,-s*.55,s*1.6,s*1.1))
                else: p.moveTo(-s,0); p.quadTo(-s*.2,-s*.75,s,0); p.quadTo(-s*.2,s*.75,-s,0)
                c.drawPath(p,BL((gl,gl,gl),.34*k)); c.restore()
    return paa(L,sk_lag(g),.75*st)
def mod_os(c,t,n=34,seed=5,fart=15.,v=1000,a=1.,t0=0.,farve=False,hoej=(.1,5.2)):
    """sedler, der kommer imod forruden som sne"""
    r=np.random.default_rng(seed); Q=[]
    for i in range(n):
        ph,X,Y,w=r.random(),r.uniform(-5.5,5.5),r.uniform(*hoej),r.uniform(0,360); rx,ry,rz=[r.uniform(-320,320) for _ in range(3)]; Z=26*(1-((t*fart/26+ph)%1)); t_ind=t-(26-Z)/fart
        if t_ind<t0 or Z<1.1: continue
        Q.append((Z,X,Y,w,rx,ry,rz,i))
    for Z,X,Y,w,rx,ry,rz,i in sorted(Q,reverse=True):
        x,y=K0.p(X,Y,Z); b=1.15*F_/Z
        if x<-b or x>W+b or y<-b or y>H+b: continue
        al=a*A_(Z,26,20)*(1-A_(Z,1.6,1.1)); s=dict(rx=rx*t+w,ry=ry*t+w*2,rz=rz*.4*t+w); sp=None
        if Z<6:
            x2,y2=K0.p(X,Y,Z+fart/30*.5); b2=1.15*F_/(Z+fart/30*.5); sp=[dict(x=mix(x,x2,j/5),y=mix(y,y2,j/5),b=mix(b,b2,j/5)) for j in range(6)]
        FA.buet(c,seddelbil(v),x,y,b,bag=seddelbil(v),a=al,boej=.05,fase=i+8*t,lys=(-.1,-.3,.95),amb=.5,n=(14,3),spor=sp,**s)
def sus(L,t,t0,st=1.):
    """kamera-stoed"""
    return stoed(t,[(t0,st)])
@functools.lru_cache(1)
def _klap():
    w,h=420,900; q=LY.stoej(w,h,90,4,4); k=LY.stoej(w,h,5,9,2); y=np.linspace(1,0,h)[:,None]; x=(np.arange(w)[None]+.5)/w*10.8-5.4; G=(.10+.16*q+.12*k)*(.35+.9*np.exp(-(y/.5)**2)); d=((1-y)*24)%6<3
    for X,tyk,st in ((-3.6,.12,0),(3.6,.12,0),(0,.10,1)): G=np.where((np.abs(x-X)<tyk)&(d if st else True),.95*(.4+.6*np.exp(-(y/.7)**2)),G)
    for yy in np.arange(0,24,3.): G*=1-.35*np.exp(-(((1-y)*24-yy)/.07)**2)
    G[:,:9]=.16; G[:,-9:]=.16; G[-14:]=.34; G[:12]=.5; return np.repeat(G[...,None],3,2).astype(f32)
def vejplade(L,a,Zh=11.,lg=24.,br=5.4):
    """et stykke af vejen klappes op som en broklap. a = grader"""
    if a<=.2: return L
    K=K0; tw,th=420,900; Tx=_klap()
    ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a)); 
    def P_(X,d): return K.p(X,d*sa,Zh+d*ca)
    # hullet og himlen bag klappen
    y0=int(K.p(0,0,Zh)[1]); xl,xr=K.p(-br-.7,0,Zh)[0],K.p(br+.7,0,Zh)[0]; hul=np.zeros((H,W),f32); cv2.fillPoly(hul,[np.int32([[xl,y0],[xr,y0],K.p(br+.7,0,90),K.p(-br-.7,0,90)])],1.); hul=cv2.GaussianBlur(hul,(0,0),2)*bl(a/12); L=L*(1-hul[...,None]*.96)
    n=14; ly=np.zeros((H,W),f32)+1
    hj=[P_(-br,lg),P_(br,lg),P_(br,0),P_(-br,0)]; L=saet(L,pyr((Tx,np.ones((th,tw),f32))),hj,lys=.42+.38*bl(a/50))
    for s in (-1,1):                                                                   # roede lamper langs kanten
        for i in range(8): x,y=P_(s*br,(i+.5)*lg/8); d=max(1,Zh+(i+.5)*lg/8*ca); glimt(L,x,y,520/d+14,(1.,.05,.04),1.1,0)
        q=[P_(s*br,0),P_(s*br,lg)]; cv2.line(L,tuple(int(v) for v in q[0]),tuple(int(v) for v in q[1]),(.16,.16,.16),4,cv2.LINE_AA)
    return L
def blinkere(L,t,Z,X=4.6,Y=3.0,st=1.):
    """roede vekselblink i begge sider"""
    for s in (-1,1):
        stang(L,s*X,0,Y+.5,Z,.16,lys=.22); x,y=K0.p(s*X,Y,Z); w=F_/Z
        for j in (0,1):
            on=(int(t*3.2)+j)%2; xx=x+(j-.5)*.8*w; cv2.circle(L,(int(xx),int(y)),max(2,int(.27*w)),(.02,.02,.02),-1,cv2.LINE_AA); cv2.circle(L,(int(xx),int(y)),max(1,int(.19*w)),(.9*on+.05,.02,.02),-1,cv2.LINE_AA)
            if on: glimt(L,xx,y,2.2*w*st,(1,.05,.04),1.0,4)
    return L
@functools.lru_cache(1)
def _tog():
    """en togstamme set fra siden, 60 m: roed stribe og lyse ruder"""
    w,h=3600,260
    def g(c):
        for v in range(3):
            x=v*1200; c.drawRRect(RR_(x+6,10,1188,214,22),BL('#1b1c1f')); c.drawRect(skia.Rect.MakeXYWH(x+6,150,1188,44),BL(RO)); c.drawRect(skia.Rect.MakeXYWH(x+30,222,1140,20),BL('#060606'))
            for i in range(11): c.drawRRect(RR_(x+70+i*98,52,74,70,8),BL('#fff3d8' if (i*7+v*3)%9 else '#4a463c'))
            for d in (20,560,1130): c.drawRect(skia.Rect.MakeXYWH(x+d,40,40,170),BL('#26282c'))
    c,a=tegn(w,h,g); c=np.repeat((c@f32((.3,.59,.11)))[...,None],3,2)*np.where(np.abs(c[...,:1]-c[...,2:])>.25,0,1)+c*np.where(np.abs(c[...,:1]-c[...,2:])>.25,1,0); return c.astype(f32),a
def tog(L,t,t0,t1,Z=17.):
    """toget suser forbi fra hoejre mod venstre. Forenden er ved midten til t0, og halen forlader billedet ved t1"""
    k=F_/Z*3.9/260; q=_togl(round(k,3)); h,w=q[1].shape; y=int(K0.p(0,3.9,Z)[1]+.1*F_/Z); x0=1080; fart=(1080+w)/(t1-t0); x=x0-fart*(t-t0)
    if x>W or x+w<0: return L
    C,A=q; xs=np.arange(W); i=(xs-x).astype(int); ok=(i>=0)&(i<w); i=np.clip(i,0,w-1); U=L[y:y+h]; al=(A[:,i]*ok[None])[...,None]; L[y:y+h]=U*(1-al)+C[:,i]*al
    gl=C[:,i]*al; sp=cv2.flip(gl,0)*.10; y2=min(1600,y+h+sp.shape[0]); L[y+h:y2]+=cv2.GaussianBlur(sp,(0,0),9)[:y2-y-h]; L[max(0,y-90):y+h+120]+=cv2.GaussianBlur(np.pad(gl,((min(y,90),120),(0,0),(0,0))),(0,0),26)*.16; return L
@functools.lru_cache(3)
def _togl(k):
    c,a=_tog(); w,h=int(3600*k),int(260*k); C=cv2.resize(c*a[...,None],(w,h),interpolation=cv2.INTER_AREA); A=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); n=61; C=cv2.blur(C,(n,1)); A=cv2.blur(A,(n,1)); return (C/np.maximum(A,1e-3)[...,None]*1.5).astype(f32),A
def bom(L,a,Z=12.5,Y=1.15):
    """roed og hvid bom fra begge sider. a = grader op"""
    for s in (-1,1):
        n=12; lg=4.9; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a)); pv=(s*5.1,Y)
        stang(L,s*5.1,0,1.5,Z,.34,lys=.35)
        for i in range(n):
            q=[]; 
            for d in (i*lg/n,(i+1)*lg/n): x,y=pv[0]-s*d*ca,pv[1]+d*sa; q+=[(x,y)]
            nx,ny=s*sa*.085,ca*.085; P=[K0.p(q[0][0]+nx,q[0][1]+ny,Z),K0.p(q[1][0]+nx,q[1][1]+ny,Z),K0.p(q[1][0]-nx,q[1][1]-ny,Z),K0.p(q[0][0]-nx,q[0][1]-ny,Z)]; f=(.85,.02,.03) if i%2==0 else (.85,.85,.85); cv2.fillConvexPoly(L,np.int32(np.array(P)*16),f,cv2.LINE_AA,4)
        x,y=K0.p(pv[0]-s*lg*ca,pv[1]+lg*sa,Z); glimt(L,x,y,70,(1,.06,.05),1.2,4)
    return L
def rul(L,g):
    if abs(g)<.01: return L
    M=cv2.getRotationMatrix2D((VX,VY),g,1.+.10*abs(math.sin(math.radians(g)))); return cv2.warpAffine(L,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def lav_ned(L,h):
    """kameraet synker: h = ny hoejde / den gamle"""
    if h>.995: return L
    d=np.maximum(_y-VY,0)/h; dc=1655-VY; k=np.minimum(1,dc/np.maximum(d,1)); y=np.where(_y>VY,VY+np.minimum(d,dc),_y).astype(f32); return cv2.remap(L,(VX+(_x-VX)*k).astype(f32),y,cv2.INTER_LINEAR)
from kerne import _x,_y
def lygter(L,k,rest=.05):
    """forlygterne: k = 1 taendt, 0 slukket. Lamper langt vaek bliver ved med at lyse"""
    if k>=1: return L
    l=np.clip((L.max(2)-.30)/.25,0,1)*np.clip((1180-_y)/60,0,1); m=np.clip(k+(1-k)*np.maximum(rest,l*.9),0,1); return L*m[...,None]
# ================================================================== scenerne: hver giver (lys-billede, zoom, rystelse)
GA=[('LIVSSTIL',-2.25),('HOBBY',2.85)]
def bro(L,Z,Y=6.3,x0=-5.4,x1=5.9,dz=0.):
    """galgen, som skiltene haenger paa"""
    if Z<1: return L
    ly=.05+.35*kl(9/Z); stang(L,x0,0,Y+1.3,Z,.28,lys=ly); stang(L,x1,0,Y+1.3,Z,.28,lys=ly); stang(L,x0,0,0,Z,.16,lys=ly,X1=x1,Y=Y+1.25); stang(L,x0,0,0,Z,.16,lys=ly,X1=x1,Y=Y+.35); return L
def skiltlys(Z): return .30+1.05*kl(16/max(Z,1)-.2)
def sA(t):
    L=film('A',t); v=16.5; Z=34-v*t; z=1.; ry=0
    bro(L,Z)
    if Z>1:
        for i,(n,X) in enumerate(GA):
            a,b_=(T(11.36),T(12.02)); on=A_(t,(a,b_)[i]-.06,(a,b_)[i]+.03); plade(L,portal(n),X,6.3,Z,4.7,2.3,lys=skiltlys(Z)*(.30+.85*on),dz=v/30); j=A_(t,T(11.76),T(11.76)+.05) if i else A_(t,T(11.36)-.04,T(11.36)+.02); plade(L,lampe('x' if i else 'v',1 if j>.5 else 0),X,8.35,Z,1.35,1.35,lys=1.25,dz=v/30)
            if j>.5: x,y=K0.p(X,8.35,Z); glimt(L,x,y,1900/Z,(1,.06,.05) if i else (1,1,1),.35,0)
    k=bl(A_(t,T(12.70),T(13.0)))*(1-bl(A_(t,T(13.5),T(14.1)))); z=1+.13*k; fnug(L,t,T(13.26)); return L,z,sus(L,t,T(13.26),26)
def sB(t):
    L=film('B',t); k=hop(A_(t,T(17.15)-.14,T(17.15)+.42),.06); L=vejplade(L,66*k); blinkere(L,t,10.5,4.9,2.6); return L,1+.05*k,sus(L,t,T(17.15),14)
def sC(t):
    L=film('C',t); d=bl(A_(t,T(18.63)-.10,T(18.63)+.22)); L=lav_ned(L,1-.70*d); k=1-A_(t,T(19.97)-.05,T(19.97)+.02)*.985; L=lygter(L,k); return L,1+.10*d,sus(L,t,T(18.63),18)
def sD(t):
    L=film('D',t); k=A_(t,b(16)-.02,b(16)+.03); k*=1-.55*(A_(t,b(16)+.07,b(16)+.09)-A_(t,b(16)+.12,b(16)+.14)); L=L*(.02+.98*k)
    v=17.; Z=9.6+v*(T(22.18)-t); X=2.55
    if 1<Z<60: stang(L,X-1.1,0,1.5,Z,.10,lys=.3); stang(L,X+1.1,0,1.5,Z,.10,lys=.3); plade(L,byskilt('HOBBY'),X,2.35,Z,3.1,1.79,yaw=-6,lys=skiltlys(Z)*1.02,dz=v/30)
    Z2=11.5+v*(T(21.38)-t)
    if 1<Z2<60: stang(L,-2.6-1.1,0,1.5,Z2,.10,lys=.3); stang(L,-2.6+1.1,0,1.5,Z2,.10,lys=.3); plade(L,byskilt('LIVSSTIL',False),-2.6,2.35,Z2,3.1,1.79,yaw=6,lys=skiltlys(Z2)*1.02,dz=v/30)
    s=sus(L,t,T(23.37),34); g=A_(t,T(23.37)-.03,T(23.37)+.1)*(1-A_(t,T(24.3),T(24.8)))
    if g>0: q=film('D',t+1.3); L=np.maximum(L,cv2.warpAffine(q,cv2.getRotationMatrix2D((VX,VY),11+30*(t-T(23.37)),1.25),(W,H))*g*.9)
    t0=T(23.71)-.55; a=A_(t,T(23.71)-.12,T(23.71)+.05)*(1-A_(t,T(24.99)+.15,T(24.99)+.55))
    if a>0: L=paa(L,sk_lag(lambda c:mod_os(c,t,64,5,15.,a=a,t0=t0-3)),1.)
    return L,1+.06*g,s
def sE(t):
    L=film('E',t); o=hop(A_(t,T(27.25)-.12,T(27.25)+.40),.05); tog(L,t,SC['E'][0]-.62,T(27.03)+.02); blinkere(L,t,12.6,4.3,3.1); 
    zk=ind(A_(t,T(27.45),SC['E'][1]+.1)); L=bom(L,82*o,12.5-6*zk); return L,1+1.3*zk,sus(L,t,T(27.25),12)+3*math.sin(t*90)*(1-A_(t,T(27.03)-.2,T(27.03)))
def sF(t):
    L=film('F',t); v=15.
    # den lave bro: kanten kommer imod os paa LAYLOW, og moerket under den er HOLD KAEFT
    Zb=7.2+13*(T(28.74)+.06-t); SKILTE=1; d=bl(A_(t,T(28.74)-.02,T(28.74)+.30))
    if Zb<60:
        Zb=max(Zb,.9); yk=K0.p(0,2.55,Zb)[1]-60*d; yt=K0.p(0,5.9,Zb)[1]-60*d; ly=.07+.50*kl(9/Zb-.1)*(1-A_(Zb,2.2,1.)); y0,y1=int(kl(yt,0,H)),int(kl(yk,0,H))
        if y1>y0:
            s=_beton(); yy=np.linspace((y0-yt)/max(1,yk-yt),(y1-yt)/max(1,yk-yt),y1-y0)*(s.shape[0]-1); xx=((np.arange(W)-540)*Zb/F_*90+1000)%(s.shape[1]-1); m=s[yy.astype(int)][:,xx.astype(int)]*(.35+.9*np.exp(-(((np.arange(W)-540)/620.)**2)))[None]; L[y0:y1]=(m*ly)[...,None]
        if y0>0 and Zb<2: L[:y0]*=.02
        plade(L,forbud('lav'),0,4.1,Zb,1.9,1.9,K=Kam(0,OEJE,F_,540,VY-60*d),lys=skiltlys(Zb)*1.1,dz=13/30)
        for n,tt,X,Z0 in (('snak',T(27.79),2.15,8.2),('stik',T(28.38),-2.15,7.4)):
            Z=Z0+v*(tt-t)
            if 1<Z<70: stang(L,X,0,1.6,Z,.09,lys=.35); plade(L,forbud(n),X,2.35,Z,1.75,1.75,lys=skiltlys(Z)*1.05,dz=v/30)
        mk=A_(t,T(29.42)-.25,T(29.42)+.05); L=lygter(L,1-.93*mk,.10)
        if t>T(29.35):
            Zm=5.2+6*max(0,T(30.06)+.05-t); stang(L,0,0,.7,Zm,.07,lys=.25); plade(L,forbud('mund'),0.,1.22,Zm,1.55,1.55,lys=1.05*A_(t,T(29.42)-.05,T(29.42)+.2),dz=.1)
    L=lav_ned(L,1-.30*d); return L,1+.03*d,sus(L,t,T(28.74),20)
@functools.lru_cache(1)
def _beton():
    w,h=2000,300; q=LY.stoej(w,h,120,3,5); k=LY.stoej(w,h,10,8,3); y=np.linspace(0,1,h)[:,None]; G=.42*(.65+.5*q)*(.85+.3*k); G*=1-.5*np.exp(-((y-.0)/.06)**2); G*=1-.6*np.exp(-((y-1.)/.03)**2); G[int(h*.90):int(h*.985)]=np.where(((np.arange(w)[None]+np.arange(int(h*.985)-int(h*.90))[:,None])//34)%2==0,.75,.02); return G.astype(f32)
def sG(t):
    L=film('G',t); v=13.5; Z=13.+v*(T(32.32)-t); X=2.35
    if 1.5<Z<90: stang(L,X-2.5,0,3.,Z,.3,lys=.16); stang(L,X+2.5,0,3.,Z,.3,lys=.16); plade(L,reklame(),X,5.9,Z,9.6,5.76,yaw=-7,lys=.05+1.0*A_(Z,8.,11.5),dz=v/30); x,y=K0.p(X,5.9,Z); glimt(L,x,y,6500/Z,(1,1,1),.07*A_(Z,8,11.5),0)
    g=180*(bl(A_(t,T(33.61)-.10,T(33.61)+.42))+bl(A_(t,T(34.89)-.10,T(34.89)+.42))); L=rul(L,g); return L,1.,sus(L,t,T(33.61),16)+sus(L,t,T(34.89),16)
def sH(t): L=film('H',t); return L,1+.03*A_(t,25.,29.7),sus(L,t,T(37.95),10)
LED1=[("HVA'",T(41.36)),("VIL",T(41.54)),("DU",T(41.70)),("HA'",T(41.86)),("JEG",T(42.02)),("SKA'",T(42.18)),("SIGE",T(42.38))]; LED2=[("MAN",T(42.70)),("HAR",T(42.88)),("IKK'",T(43.02)),("SÅ",T(43.16)),("MEGET",T(43.30)),("AT",T(43.59)),("SIGE",T(43.71))]
def sI(t):
    L=film('I',t); Z=11.3+11.*math.exp(-1.25*(t-29.5))-1.1*max(0,t-31.); Y=6.9; Q,d=(LED1,4) if t<T(42.70)-.03 else (LED2,3); n=sum(t>=q-.03 for _,q in Q); r1=' '.join(o for o,_ in Q[:min(n,d)]); r2=' '.join(o for o,_ in Q[d:n])
    P=(("HVA-"," ") if t>T(40.44)-.03 else ()) if t<T(41.36)-.03 else (r1 or ' ',r2 or ' ')
    bro(L,Z,Y-.9,-5.,5.); plade(L,lystavle(P),0,Y,Z,9.4,9.4*520/1300,lys=1.,dz=.1); x,y=K0.p(0,Y,Z)
    if P: glimt(L,x,y,8200/Z,(1,.07,.05),.10,0)
    return L,1+.9*ind(A_(t,33.02,33.2)),0.
def sJ(t): L=film('J',t); return L*.80,1.,sus(L,t,T(43.97),30)
def sK(t):
    L=film('K',t); v=19.; Z=9.5+v*(T(47.27)-t)
    if 1<Z<60: stang(L,2.1,0,3.,Z,.16,lys=.3); plade(L,gaffel(),2.1,3.3,Z,3.9,2.69,yaw=-5,lys=skiltlys(Z)*1.02,dz=v/30)
    k=A_(t,T(47.67)-.12,T(47.75)); u=A_(t,T(47.75)-.25,SC['K'][1])
    if k>0:
        Zl=30*(1-u)**1.3+1.5; g=(300+5200/Zl)
        for s in (-.62,.62): x,y=K0.p(-1.25+s,.75,Zl); glimt(L,x,y,g*1.25,(1,1,1),k*(1.3+2.2*u*u),4)
        L+=k*(u**7)*2.6
    return L,1.,sus(L,t,T(47.75),16)
def sL(t): L=film('L',t); u=ind(A_(t,39.55,SC['L'][1])); return L+u*2.6,1+.10*u,0.
def sM(t):
    L=film('M',t); k=bl(A_(t,T(51.24),T(52.13))) *.5+.5*hop(A_(t,T(52.48),T(52.73)+.03),.2); v=7.5; Z=9.2+v*(T(52.73)-t) if t<T(52.73)+.14 else 8.15*math.exp(-4.3*(t-T(52.73)-.14)); X=.75+1.3*A_(t,T(52.73)+.1,SC['M'][1])
    tal=f'{int(round(mix(74,6,bl(A_(t,T(51.54),T(52.37))))))  :02d}'
    if Z>1: stang(L,X,0,1.1,Z,.14,lys=.35); plade(L,dinfart(tal,k,2.2*math.sin(40*t)*A_(t,T(52.73)-.05,T(52.73))),X,2.45,Z,2.5,3.49,lys=1.05,dz=.3)
    return L,1.,sus(L,t,T(52.73),18)
# ------------------------------------------------------------------ klovnene
@functools.lru_cache(None)
def klovn(i,uden=False):
    f=f'{K_}/klovne/klovn{i}_ok.webp'
    if not os.path.exists(f): return None
    q=cv2.imread(f,-1).astype(f32)/255; u_=cv2.imread(f.replace('_ok','_uden'),-1)[...,3].astype(f32)/255 if uden else 1.; I=q[...,:3][...,::-1]; a=np.clip((q[...,3]-.25)/.6,0,1); nn,l,sa,_c=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8)); a=a*np.isin(l,[k for k in range(1,nn) if sa[k,4]>600])
    mx,mn=I.max(2),I.min(2); d=mx-mn+1e-4; R,G,B=I[...,0],I[...,1],I[...,2]; hh=np.where(mx==R,((G-B)/d)%6,np.where(mx==G,(B-R)/d+2,(R-G)/d+4))*60; hr=np.minimum(hh,360-hh); sat=d/(mx+1e-3); k=np.clip((20-hr)/8,0,1)*np.clip((sat-.50)/.14,0,1)*np.clip((mx-.25)/.15,0,1); k=cv2.GaussianBlur(k,(0,0),1.)[...,None]; Y=(I@f32((.3,.59,.11)))[...,None]; Y=np.clip((Y-.03)*1.12,0,1); C=Y*(1-k)+np.concatenate([np.clip(mx*1.05,0,1)[...,None],Y*.25,Y*.25],2)*k; ys=np.flatnonzero((a>.5).any(1)); xs=np.flatnonzero((a>.5).any(0)); y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; return pyr(((C[y0:y1,x0:x1]**2.2).astype(f32),((a*u_)[y0:y1,x0:x1]).astype(f32))),(x1-x0)/(y1-y0)
def sN(t):
    L=film('N',t); q=A_(t,42.9,44.2); D=[(1,T(53.75),-.15,1.,1),(2,T(54.37)-.08,-1.18,1.05,1),(3,T(54.37)+.10,1.12,1.05,-1)]; Zk=lambda o:mix(12.,3.75,ud(A_(t,42.75,44.3)))+o
    for i,tt,X,hg,sp in sorted(D,key=lambda d:-(0 if d[0]==1 else .9)):
        K=klovn(i,i==1 and t>=BAL0); k=A_(t,tt-.10,tt+.05)
        if K is None or k<=0: continue
        P,f=K; h=2.0*hg*(1.02 if i!=1 else 1.08); Z=Zk(0 if i==1 else .55); dans=math.radians(6*math.sin(2*math.pi*(t-b(0))/(2*BEAT)+i)); x,y=K0.p(X,0,Z); g=LY.bloed; r=F_/Z
        cv2.ellipse(sk:=np.zeros((H,W),f32),(int(x),int(y)),(int(.62*r),int(.10*r)),0,0,360,1,-1); L*=(1-.8*k*cv2.GaussianBlur(sk,(0,0),.06*r))[...,None]
        plade(L,P,X+math.sin(dans)*.5,h/2+.03*abs(math.sin(math.pi*(t-b(0))/BEAT)),Z,h*f,h,rul=math.degrees(dans)*.6,lys=.62+.5*kl(6/Z),a=k)
    return L,1+.02*q,sus(L,t,T(54.37),16)
def sO(t):
    L=film('O',t); u=t-T(57.53); 
    return L,1.,sus(L,t,T(57.53),20)
LIK=[b(80),b(81),b(82)]
@functools.lru_cache(20)
def _bag(k):
    """bagsiden af en lastbil: doere, laasestaenger, baglygter, kofanger og hjul. k = hvor mange raekker der er taendt"""
    w,h=1000,1500
    def g(c):
        for x in (70,700): c.drawRRect(RR_(x,1180,230,300,40),BL('#070708')); c.drawRRect(RR_(x+104,1180,12,300,4),BL('#000000')); [c.drawLine(x+10,1196+i*24,x+220,1196+i*24,BL('#1b1b1d',1,4)) for i in range(12)]
        c.drawRect(skia.Rect.MakeXYWH(20,1130,960,70),BL('#17181a')); c.drawRect(skia.Rect.MakeXYWH(120,1290,760,46),BL('#3a3c40'))
        for i in range(12): c.save(); c.clipRect(skia.Rect.MakeXYWH(120,1290,760,46)); c.drawLine(110+i*70,1346,160+i*70,1280,BL(RO if i%2 else '#e9e9e7',1,34)); c.restore()
        c.drawRRect(RR_(0,0,1000,1140,10),BL('#5c6066')); c.drawRect(skia.Rect.MakeXYWH(22,24,956,1092),BL('#c9cbc9')); c.drawLine(500,24,500,1116,BL('#2b2d30',1,7))
        for x in (150,395,605,850): c.drawLine(x+5,30,x+5,1110,BL('#000000',.35,16,3)); c.drawLine(x,30,x,1110,BL('#8f9397',1,15)); c.drawLine(x-4,30,x-4,1110,BL('#eff0ee',.7,3)); [c.drawRRect(RR_(x-18,y,36,26,5),BL('#64686d')) for y in (60,560,1050)]
        for x in (150,605): c.drawRRect(RR_(x-10,880,150,24,8),BL('#4b4f54'))
        for x in (26,956): [c.drawRect(skia.Rect.MakeXYWH(x,y,20,50),BL('#7d8186')) for y in (110,420,730,1000)]
        for i,(n,ik) in enumerate((('LIKE','hjerte'),('FØLG','plus'),('SKRIV','boble'))):
            y=190+i*265; on=i<k; c.drawRRect(RR_(70,y-112,860,224,20),BL('#111215')); c.save(); c.translate(215,y); c.scale(.86,.86); al=1. if on else .22
            if ik=='hjerte': p=skia.Path(); p.moveTo(0,95); p.cubicTo(-150,-10,-110,-120,-40,-112); p.cubicTo(-10,-108,0,-80,0,-66); p.cubicTo(0,-80,10,-108,40,-112); p.cubicTo(110,-120,150,-10,0,95); c.drawPath(p,BL(RO,al))
            elif ik=='plus': c.drawCircle(0,0,104,BL(RO,al)); c.drawLine(-56,0,56,0,BL(HV,al,24)); c.drawLine(0,-56,0,56,BL(HV,al,24))
            else: p=skia.Path(); p.addRRect(RR_(-112,-96,224,152,46)); p.moveTo(-60,40); p.lineTo(-74,112); p.lineTo(8,48); p.close(); c.drawPath(p,BL(RO,al)); [c.drawCircle(-54+54*j,-20,14,BL(HV,al)) for j in range(3)]
            c.restore(); skr(c,n,345,y+72,205,HV if on else '#55585c','anton','v',maks=540)
        for x in (34,826): c.drawRRect(RR_(x,1146,140,46,10),BL('#5a0507')); c.drawRRect(RR_(x+8,1152,80,34,6),BL('#e0101a'))
        c.drawRRect(RR_(395,1150,210,46,5),BL(HV)); c.drawRect(skia.Rect.MakeXYWH(395,1150,22,46),BL('#3b3d42')); skr(c,'NUL 06 06' if False else 'LS 20 06',512,1187,38,SO,'overpass-800')
    c,a=tegn(w,h,g); y,x=np.mgrid[0:h,0:w].astype(f32); ly=.34+.95*np.exp(-(((x-500)/520)**2+((y-880)/620)**2)); c=c*(slid(w,h,5,.22)*ly)[...,None]; return pyr((c.astype(f32),a))
def sP(t):
    L=film('P',t); n=sum(t>=q-.03 for q in LIK); k=ud(A_(t,SC['P'][0]-.1,50.95)); u=A_(t,52.50,T(63.81)+.08); Z=mix(30,5.75,k)-4.5*ind(u); X=.05+.05*math.sin(1.7*t)+2.9*bl(u)**1.3; br=max([math.exp(-7*(t-q)) for q in LIK if t>=q]+[0])
    q=t-SEK                                                                            # galgen fra begyndelsen er allerede i syne, saa loopet ikke hopper
    if q>-1.3:
        Zg=34-16.5*q; bro(L,Zg); [(plade(L,portal(n_),X_,6.3,Zg,4.7,2.3,lys=skiltlys(Zg)*.30),plade(L,lampe('x' if i else 'v',0),X_,8.35,Zg,1.35,1.35,lys=1.25)) for i,(n_,X_) in enumerate(GA)]
    if Z>1.05 and u<1:
        x,y=K0.p(X,0,Z); sk=np.zeros((H//4,W//4),f32); cv2.ellipse(sk,(int(x/4),int(y/4)),(int(1.45*F_/Z/4),int(.16*F_/Z/4)),0,0,360,1.,-1); L*=(1-.85*cv2.resize(cv2.GaussianBlur(sk,(0,0),5),(W,H)))[...,None]
        plade(L,_bag(n),X,1.96,Z,2.62,3.93,lys=(.55+.55*kl(7/Z)),dz=.25*u)
        for s_ in (-1,1): x,y=K0.p(X+s_*1.10,.90,Z); glimt(L,x,y,1500/Z+30,(1.,.05,.04),.35+1.5*br,4)
    fnug(L,t,T(63.81),30,9); return L,1+.05*A_(t,T(63.3),T(63.8))*(1-A_(t,T(64.2),T(64.8))),sus(L,t,T(63.81),24)
SCENE=dict(A=sA,B=sB,C=sC,D=sD,E=sE,F=sF,G=sG,H=sH,I=sI,J=sJ,K=sK,L=sL,M=sM,N=sN,O=sO,P=sP)
# ================================================================== det, der sidder paa ruden
GRA=f32((.3,.59,.11))
def klaebere(L,Q,t,th=None,op=True,lys=.85):
    q=sk_lag(lambda c:[k.tegn(c,t,th,op) for k in Q]); return paa(L,q,lys,.45)
SA=[Klaebet(T(13.60),330,985,430,-14,fra=(-700,300),seed=1),Klaebet(T(13.90),765,1085,450,9,fra=(800,200),seed=2),Klaebet(T(14.22)-.12,455,1205,430,21,fra=(-500,700),seed=3),Klaebet(T(14.54)-.14,800,880,420,-24,fra=(900,-500),seed=4),Klaebet(T(14.86)-.12,555,1010,470,-5,fra=(100,900),seed=5)]
SP=[Klaebet(T(64.13),330,985,430,-14,fra=(-700,300),seed=1),Klaebet(T(64.43),765,1085,450,9,fra=(800,200),seed=2),Klaebet(T(64.75)-.12,455,1205,430,21,fra=(-500,700),seed=3)]
SH_=[Klaebet(T(38.62),285,905,420,-9,50,(-700,100),1),Klaebet(T(38.80),775,870,430,7,200,(700,-200),2),Klaebet(T(38.98),300,1205,430,6,100,(-600,500),3),Klaebet(T(39.16),790,1185,440,-7,1000,(800,400),4)]
ANT=[(50,'tri',(.42,.14,.80),T(39.60)),(200,'pind',(.10,.62,.16),T(39.66)),(100,'krol',(1.,.66,.05),T(39.72)),(1000,'ring',(.88,.03,.05),T(39.78))]
def antenner(c,t):
    """Tinky Winky, Dipsy, Laa-Laa og Po: trekanten, pinden, kroellen og ringen vokser op af sedlerne"""
    for k,(v,art,f,t0) in zip(SH_,ANT):
        u=hop(A_(t,t0-.08,t0+.16),.28)
        if u<=0.02: continue
        b=k.b*SE.BR[v]; h=b*460/1082; w=math.radians(k.rz); x=k.x+math.sin(w)*h*.5; y=k.y-math.cos(w)*h*.5; c.save(); c.translate(x,y+6); c.rotate(k.rz+6*math.sin(9*t+v)); c.scale(u,u); p=skia.Path()
        if art=='tri': p.moveTo(0,0); p.lineTo(0,-34); p.moveTo(-62,-128); p.lineTo(62,-128); p.lineTo(0,-34); p.close()
        elif art=='pind': p.moveTo(0,0); p.lineTo(0,-140)
        elif art=='krol':
            p.moveTo(0,0); p.cubicTo(-6,-30,-34,-40,-30,-66)
            for i in range(41): a=i/40*2*math.pi*1.6+math.pi; r=36*(1-i/40*.72); (p.lineTo)(6+r*math.cos(a),-76+r*math.sin(a))
        else: p.moveTo(0,0); p.lineTo(0,-46); p.addCircle(0,-88,42)
        fs=tuple(kl(q)**(1/2.2) for q in f); 
        for dx,dy,tyk,ff,al,sl in ((8,10,24,(0,0,0),.45,8),(0,0,25,tuple(q*.55 for q in fs),1,0),(-1.5,-1.5,20,fs,1,0),(-5,-5,6,tuple(min(1,q*.5+.5) for q in fs),.55,2)):
            c.save(); c.translate(dx,dy); g=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=tyk,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,Color4f=skia.Color4f(*ff,al)); 
            if sl: g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,sl))
            c.drawPath(p,g); c.restore()
        c.restore()
@functools.lru_cache(1)
def _klat():
    """fuglelorten: en skaev, vaad klat i flere lag, graa og sort indeni, med spraet til siderne"""
    r=np.random.default_rng(7); h,w=1100,1000; Y,X=np.mgrid[0:h,0:w].astype(f32); F=np.zeros((h,w),f32); N=LY.stoej(w,h,120,3,5); N2=LY.stoej(w,h,38,11,4)
    for x,y,rx,ry,k in ((470,400,170,120,1.),(590,470,130,100,.9),(400,500,100,95,.8),(530,560,90,120,.85),(660,380,70,50,.7),(345,390,60,45,.65)): F+=k*np.exp(-(((X-x)/rx)**2+((Y-y)/ry)**2))
    a=F+.55*(N-.5)+.25*(N2-.5); a=np.clip((a-.52)/.05,0,1); S_=np.zeros((h,w),f32)
    for i in range(70):
        q=r.uniform(0,2*np.pi); d=r.uniform(200,470)*(1. if r.random()<.6 else .8); s=r.uniform(3,20)*(1-d/680)+2; x,y=500+d*1.05*math.cos(q),470+d*.85*math.sin(q); cv2.ellipse(S_,(int(x),int(y)),(int(s*r.uniform(1.,2.6)),int(max(2,s*.75))),math.degrees(q),0,360,1,-1,cv2.LINE_AA)
    for i in range(7): q=r.uniform(0,2*np.pi); p0=(int(500+150*math.cos(q)),int(470+120*math.sin(q))); d=r.uniform(260,430); cv2.line(S_,p0,(int(500+d*math.cos(q)),int(470+d*.8*math.sin(q))),1,int(r.uniform(4,11)),cv2.LINE_AA)
    a=np.maximum(a,cv2.GaussianBlur(S_,(0,0),1.2)); hj=cv2.GaussianBlur(a,(0,0),13)*a+.5*N2*a; gx=cv2.Sobel(cv2.GaussianBlur(hj,(0,0),5),cv2.CV_32F,1,1,ksize=5)*.05+cv2.Sobel(cv2.GaussianBlur(hj,(0,0),4),cv2.CV_32F,0,1,ksize=5)*.035
    m=np.clip((F*.62+1.1*(N2-.5)+.5*(N-.5)-.58)/.16,0,1); m=np.maximum(m,np.clip((N2-.80)/.06,0,1)*.7*np.clip(F*2,0,1)); c=np.clip(.72+.22*N-.50*gx,.35,1.15)*(1-.95*m)+(.012+.05*N2)*m; return np.repeat(np.clip(c,.01,1.15)[...,None],3,2).astype(f32),a
DRYP=[(385,.9,17),(470,1.3,24),(548,.7,15),(600,1.05,20),(668,.55,13)]
def klat(L,t,t0,th=None):
    k=A_(t,t0-.045,t0+.03)
    if k<=0: return L
    C,A=_klat(); A=A.copy()
    if k<1: A=A*(k>.4)
    u=t-t0
    for x,v,b_ in DRYP: y1=560+min(430,v*330*max(0,u-.05)); cv2.line(A,(x,520),(x,int(y1)),1.,b_,cv2.LINE_AA); cv2.circle(A,(x,int(y1)),int(b_*.72),1.,-1,cv2.LINE_AA)
    s=.72+.38*ud(k); h,w=int(1100*s),int(1000*s); C2,A2=cv2.resize(C,(w,h)),cv2.resize(A,(w,h)); X,Y=590-int(500*s),880-int(430*s); fuld=np.zeros((H,W),f32); cf=np.zeros((H,W,3),f32)+.75; y0,x0=max(0,Y),max(0,X); y1,x1=min(H,Y+h),min(W,X+w); fuld[y0:y1,x0:x1]=A2[y0-Y:y1-Y,x0-X:x1-X]; cf[y0:y1,x0:x1]=C2[y0-Y:y1-Y,x0-X:x1-X]; return fuld,cf
@functools.lru_cache(1)
def _smurt():
    """klatten traukket ud langs viskerens bue: for hver radius et gennemsnit"""
    fuld,cf=klat(None,T(43.97)+.55,T(43.97)); rb=(RR/3).astype(int); tot=np.bincount(rb.ravel(),(fuld*1.).ravel()); n=np.bincount(rb.ravel()); p=np.clip(tot/np.maximum(n,1)*3.0,0,1); r=np.random.default_rng(2); st=cv2.GaussianBlur(r.standard_normal((1,len(p))).astype(f32),(0,0),1.3)[0]*2.6; p=np.clip(p*(1+.55*st),0,1)*.86; return p[rb].astype(f32)
def side_gl(L,t):
    """sprinklervaeske: to straaler, der rammer ruden"""
    k=A_(t,T(44.45),T(44.5))*(1-A_(t,T(44.80),T(44.95)))
    if k<=0: return L
    r=np.random.default_rng(int(t*30)); M=np.zeros((H,W),f32)
    for x0,x1,y1 in ((300,420,640),(800,690,600)):
        u=A_(t,T(44.45),T(44.56)); q=np.linspace(0,u,60); xs=x0+(x1-x0)*q; ys=1660+(y1-1660)*q; [cv2.circle(M,(int(x+r.normal(0,3+18*a)),int(y+r.normal(0,9))),int(3+5*a),1.,-1,cv2.LINE_AA) for x,y,a in zip(xs,ys,q)]
        if u>=1: [cv2.circle(M,(int(x1+r.normal(0,90)),int(y1+r.normal(30,70))),int(r.uniform(2,8)),.9,-1,cv2.LINE_AA) for _ in range(90)]
    M=cv2.GaussianBlur(M,(0,0),2.2); return L*(1-.3*k*M[...,None])+(M*k*.42)[...,None]
# boeden under viskeren
@functools.lru_cache(20)
def _boede(n,sv):
    w,h=760,900; r=np.random.default_rng(2)
    def g(c):
        c.drawRect(skia.Rect.MakeWH(w,h),BL('#f2f1ec')); c.drawRect(skia.Rect.MakeXYWH(0,0,w,26),BL(RO)); 
        skr(c,'POLITIET',54,104,48,SO,'inter-900','v'); skr(c,'Sag 17-11-2026',w-54,100,26,'#55585c','inter-600','h'); skr(c,'HVEM KØRTE BILEN?',54,232,68,SO,'anton','v',maks=650); c.drawLine(54,262,w-54,262,BL(SO,1,3))
        N=['Navn','Navn','Navn']; L_=[(150,),(170,),(120,)]
        for i in range(3):
            y=372+i*150; skr(c,f'Navn {i+1}:',54,y-34,26,'#55585c','inter-600','v'); c.drawLine(54,y+34,w-54,y+34,BL('#9a9c9e',1,2))
            b=(430,520,360)[i]; k=kl(n/20.-i)
            if k<1: skr(c,('B. J. HANSEN','S. T. PETERSEN','G. NIELSEN')[i],60,y+18,46,'#1b2f6b','permanent-marker-400','v',maks=b-20) if False else c.drawRRect(RR_(60,y-12,b-40,18,8),BL('#8c8f94',.5))
            if k>0: c.drawRect(skia.Rect.MakeXYWH(54,y-22,(b)*k,48),BL('#060606'))
        skr(c,'Ikke underskrevet',54,860,26,'#55585c','inter-600','v')
    c,a=tegn(w,h,g); q=LY.stoej(w,h,9,3,2)[...,None]; x=np.linspace(0,1,w)[None,:,None]; fold=1-.16*np.exp(-((np.linspace(0,1,h)[:,None,None]-.5)/.008)**2); return pyr(((c*(.93+.07*q)*(.86+.14*np.sin(3+4.5*x))*fold).astype(f32),a))
NV=[T(58.67),T(58.82),T(59.14),T(59.44)]
def boede(L,t,th=None,op=True):
    k=A_(t,T(57.91)-.16,T(57.91)+.02)
    if k<=0: return L
    n=20*A_(t,T(58.82),T(58.82)+.18)+20*A_(t,T(59.14),T(59.14)+.18)+20*A_(t,T(59.44),T(59.44)+.20); x,y=540,1005; rz=-4+22*(1-ud(k)); y+=(1-ud(k))*900; x+=(1-ud(k))*300; b,h=640,758
    if th is not None:
        vx,vy=x-PIV[0],y-PIV[1]; r=math.hypot(vx,vy); v0=math.degrees(math.atan2(-vy,-vx)); m=11.
        if th+m>v0: v1=th+m; rz+=(v1-v0)*1.2; x=PIV[0]-r*math.cos(math.radians(v1)); y=PIV[1]-r*math.sin(math.radians(v1))
    c_,s_=math.cos(math.radians(rz)),math.sin(math.radians(rz)); fl=7*math.sin(21*t)*(k>=1); hj=[(x+u*b*c_-v*h*s_+(fl if v<0 else 0),y+u*b*s_+v*h*c_+(fl*.6 if u>0 else 0)) for u,v in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
    sk=np.zeros((H//4,W//4),f32); cv2.fillConvexPoly(sk,np.int32((np.array(hj)+(10,18))/4),1.); L=L*(1-.6*cv2.resize(cv2.GaussianBlur(sk,(0,0),6),(W,H)))[...,None]; return saet(L,_boede(int(round(n)) if n<60 else 60,0),hj,lys=.80)
# telefonen i holderen
def telefon(L,t,k):
    if k<=0: return L
    def skaerm(c,w,h):
        c.drawRect(skia.Rect.MakeWH(w,h),BL('#050506')); F=lambda s,x,y,st,f='#ffffff',fo='inter-600',j='m',a=1.:(lambda q:c.drawString(s,x-(q.measureText(s)/2 if j=='m' else q.measureText(s) if j=='h' else 0),y,q,BL(f,a)))(skia.Font(TF(fo),st)); F('23:06',46,38,18,j='v'); F('Intet signal',w-26,38,16,'#ff3b3f',j='h'); F('23:06',w/2,160,76,fo='inter-600'); F('onsdag 17. november',w/2,84,18,a=.8)
        n=0 if t<T(48.51)-.05 else 1+sum(t>=T(q) for q in (49.02,49.30)); O=[(T(48.51),'Ubesvaret opkald','Ukendt nummer',0),(T(49.02),'Ubesvarede opkald (7)','Min bror',0),(T(49.30),'HOLDET','Ikke sendt. Intet signal',1)]; y=205
        for i,(t0,a_,b_,r) in enumerate([q for q in O if t>=q[0]-.05][::-1]):
            u=hop(A_(t,t0-.05,t0+.16),.10) if i==0 else 1; yy=y+i*104-(1-u)*70; c.drawRRect(RR_(14,yy,w-28,92,22),BL('#2a2b2e' if not r else '#4a1013',.98 if i else u)); c.drawCircle(52,yy+46,22,BL('#e3141c')); _ikon(c,52,yy+46,r); F(a_,88,yy+40,20,j='v',fo='inter-900'); F(b_,88,yy+66,17,j='v',a=.8)
        if t>T(49.63)-.04:
            u=hop(A_(t,T(49.63)-.04,T(49.63)+.14),.14); c.save(); c.translate(w/2,590); c.scale(u,u); c.drawRRect(RR_(-170,-52,340,104,52),BL('#3a3b3f')); c.drawCircle(118,0,42,BL('#e3141c')); F('Flytilstand',-146,9,26,j='v'); _fly(c,118,0); c.restore()
    ry=1500*(1-ud(k)); f=sk_lag(lambda c:(c.drawRRect(RR_(470,1560+ry,140,260,20),BL('#08090a')),UK.iphone(c,540,1135+ry+2*math.sin(40*t),960,skaerm,rot=-3.)))
    if f is not None: f=(np.where((np.abs(f[0][...,:1]-f[0][...,2:])>.12)&(f[0][...,:1]>f[0][...,2:]),f[0],np.repeat((f[0]@GRA)[...,None],3,2)).astype(f32),)+f[1:]
    return paa(L,f,.95,.5)
def _ikon(c,x,y,r):
    p=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4.5,StrokeCap=skia.Paint.kRound_Cap,Color=0xFFFFFFFF)
    if r: c.drawLine(x,y-10,x,y+3,p); c.drawCircle(x,y+11,2.6,BL('#ffffff'))
    else: q=skia.Path(); q.moveTo(x-11,y-3); q.quadTo(x,y+7,x+11,y-3); c.drawPath(q,p); c.drawLine(x-11,y-3,x-11,y+5,p); c.drawLine(x+11,y-3,x+11,y+5,p)
def _fly(c,x,y):
    c.save(); c.translate(x,y); c.rotate(45); p=skia.Path(); [(p.moveTo if i==0 else p.lineTo)(*q) for i,q in enumerate(((0,-28),(5,-20),(5,-7),(28,9),(28,15),(5,8),(4,20),(11,26),(11,30),(0,27),(-11,30),(-11,26),(-4,20),(-5,8),(-28,15),(-28,9),(-5,-7),(-5,-20)))]; p.close(); c.drawPath(p,BL('#ffffff')); c.restore()
# den roede ballon, der rammer ruden
BAL0=44.25
def ballon(L,t):
    t0,t1=BAL0,SC['N'][1]; k=A_(t,t0,t1)
    if k<=0 or t>=t1: return L
    r=mix(41,900,ind(k)); x=mix(424,560,bl(k)); y=mix(912,900,bl(k))-210*math.sin(math.pi*min(1,k*1.25))+12*math.sin(6*(t-t0)); m=max(0,k-.86)/.14; d=np.hypot((_x-x)/(r*(1+.10*m)),(_y-y)/(r*(1.16-.16*m))); a=np.clip((1-d)*r/2.5,0,1); n=np.sqrt(np.clip(1-d*d,0,1)); hl=np.exp(-(((_x-x+r*.34)/(r*.15))**2+((_y-y+r*.46)/(r*.20))**2)); hl2=.25*np.exp(-(((_x-x-r*.4)/(r*.10))**2+((_y-y-r*.45)/(r*.25))**2)); C=np.stack([.16+.66*n**.8+.7*hl+hl2,.006+.02*n+.6*hl+hl2,.010+.02*n+.6*hl+hl2],2); q=(a*(.975))[...,None]; P_=np.int32([(x+r*.16*math.sin(3.2*v+7*t)*v,y+r*1.1+v*r*3.2) for v in np.linspace(0,1,24)]); cv2.polylines(L,[P_],False,(.34,.02,.03),max(1,int(r*.030)),cv2.LINE_AA); return L*(1-q)+C*q
def smaeld(L,t,t0):
    """ballonen springer: laser og et par draaber"""
    u=t-t0
    if u<0 or u>.45: return L
    r=np.random.default_rng(3)
    def g(c):
        for i in range(34):
            w=r.uniform(0,6.28); v=r.uniform(900,3200); d=240+v*u; x,y=560+d*math.cos(w),900+d*math.sin(w)+900*u*u; s=r.uniform(20,90)*(1-.6*u/.45); c.save(); c.translate(x,y); c.rotate(math.degrees(w)+r.uniform(-500,500)*u); p=skia.Path(); p.moveTo(-s,-s*.2); p.quadTo(0,-s*.55,s,0); p.quadTo(s*.2,s*.15,s*.1,s*.5); p.quadTo(-s*.3,s*.1,-s,-s*.2); c.drawPath(p,BL((.80*r.uniform(.6,1),.05,.06))); c.restore()
    return paa(L,sk_lag(g),.9,a=1-A_(u,.25,.45))
# ================================================================== teksten
R_2=RD; GROEN=(.20,.95,.36); SV=(.035,.035,.04); 
def TB():
    B=[]; a=lambda y,til,*L,**k:B.append(Blok(y,til,*L,**k))
    a(190,T(12.36)-.10,(104,[('DET',T(10.92)),('MIN',T(11.23))]),(300,[('LIVSSTIL',T(11.36))],'slag')); B[-1].til=T(11.76)-.06
    a(190,T(12.36)-.04,(104,[("IKK'",T(11.76)),('MIN',T(11.90))]),(330,[('HOBBY',T(12.02))],'slag'))
    a(190,T(13.60)-.12,(104,[('JEG',T(12.36)),('VAR',T(12.50)),('PÅ',T(12.70))]),(250,[('HELT',T(13.04)),],'ton'),(290,[('BLÆST',T(13.26))],'slag'))
    a(190,T(14.22)-.08,(250,[('TÆL',T(13.60))],'slag'),(290,[("PENG'",T(13.90))],'slag'))
    a(190,SC['A'][1]-.10,(104,[('SIDEN',T(14.22))]),(330,[('NUL',T(14.54),RD),('SEKS',T(14.86),RD)],'slag'),(104,[('NUL',T(15.19)),('SEKS',T(15.48))]))
    a(190,T(17.47)-.05,(104,[('DER',T(15.98)),("IKK'",T(16.15)),('SÅ',T(16.29)),('MEGET',T(16.49))]),(250,[('VI',T(16.77)),('GÅR',T(16.93))]),(300,[('OP',T(17.15)),('I',T(17.26))],'op'))
    a(230,T(18.09)-.07,(150,[("IKK'",T(17.47))]),(330,[('SNAK',T(17.69))],'slag')); a(230,T(18.63)-.09,(150,[("IKK'",T(18.09))]),(330,[('STIK',T(18.27))],'slag'))
    a(330,T(19.27)-.08,(300,[('LAYLOW',T(18.63))],'ned')); a(230,SC['C'][1]-.06,(150,[("BAR'",T(19.27))]),(250,[('HOLD',T(19.67))]),(300,[('KÆFT',T(19.97),RD)],'slag'))
    a(190,T(21.84)-.06,(104,[('DET',T(21.02)),('MIN',T(21.16))]),(300,[('LIVSSTIL',T(21.36))],'slag')); a(190,T(22.48)-.05,(104,[("IKK'",T(21.84)),('MIN',T(22.02))]),(330,[('HOBBY',T(22.18))],'slag'))
    a(190,T(23.71)-.10,(104,[('JEG',T(22.48)),('VAR',T(22.60)),('PÅ',T(22.80))]),(250,[('HELT',T(23.14))]),(290,[('BLÆST',T(23.37))],'slag')); a(190,T(24.33)-.08,(250,[('TÆL',T(23.71))],'slag'),(290,[("PENG'",T(24.03))],'slag'))
    a(190,SC['D'][1]-.10,(104,[('SIDEN',T(24.33))]))
    a(190,T(27.57)-.05,(104,[('DER',T(26.09)),("IKK'",T(26.25)),('SÅ',T(26.39)),('MEGET',T(26.59))]),(250,[('VI',T(26.89)),('GÅR',T(27.03))]),(300,[('OP',T(27.25)),('I',T(27.36))],'op'))
    a(230,T(28.21)-.07,(150,[("IKK'",T(27.57))]),(330,[('SNAK',T(27.79))],'slag')); a(230,T(28.74)-.07,(150,[("IKK'",T(28.21))]),(330,[('STIK',T(28.38))],'slag')); a(230,T(29.42)-.08,(300,[('LAYLOW',T(28.74))],'ned')); a(230,SC['F'][1]-.04,(150,[("BAR'",T(29.42))]),(250,[('HOLD',T(29.78))]),(300,[('KÆFT',T(30.06),RD)],'slag'))
    a(190,T(32.00)-.08,(300,[('LIVSSTIL',T(31.36))],'slag')); a(190,T(32.62)-.06,(104,[("IKK'",T(32.00)),('NOGEN',T(32.14))]),(330,[('HOBBY',T(32.32))],'slag'))
    for d in ((32.62,32.80,32.98,33.27,33.41,33.61,33.79,33.89),(33.89,34.05,34.23,34.51,34.67,34.89,35.13,36.2)):
        a(190,T(d[7])-.10,(104,[("IKK'",T(d[0])),('SÅ',T(d[1])),('MEGET',T(d[2]))]),(250,[('VI',T(d[3])),('GÅR',T(d[4]))]),(300,[('OP',T(d[5])),('I',T(d[6]))],'op'))
        if d[0]==32.62: B[-1].graa=T(33.89)-.05; B[-1].til=T(35.13)
    a(160,T(38.17)-.06,(104,[('ME-',T(36.55)),('MEN',T(36.85)),('DU',T(37.01)),('KAN',T(37.13))]),(104,[('GODT',T(37.33)),('SE',T(37.51)),('AT',T(37.69)),('DET',T(37.79))]),(275,[("GRØN'",T(37.95),GROEN)],'slag'))
    a(200,T(39.45)-.05,(104,[('DET',T(38.17)),("KOM'",T(38.31)),('I',T(38.52))]),(210,[('FORSKELLIGE',T(38.62))]),(290,[("FARVE'",T(39.22))],'farver'))
    a(230,SC['H'][1]-.14,(110,[('SOM',T(39.45))]),(230,[('TELETUBBIES',T(39.62))],'tele'))
    pass
    a(200,T(45.60)-.06,(270,[('NEDEREN',T(43.97),SV)],'slag'),(200,[('OVER',T(44.25),SV)]),(104,[('MEN',T(44.45),SV),("SÅ'N",T(44.59),SV),('ER',T(44.81),SV),('DET',T(44.89),SV)])); a(200,T(46.33)-.08,(104,[("SÅ'N",T(45.66),SV),('ER',T(45.90),SV),('DET',T(46.09),SV)]))
    a(190,T(47.03)-.05,(104,[('DE-E-DET',T(46.33)),('OP',T(46.63)),('TIL',T(46.69))]),(300,[('DIG',T(46.81))],'slag')); a(190,T(48.15)-.02,(112,[('AT',T(47.03)),('GØR',T(47.11)),('NOGET',T(47.27))]),(112,[("VE'",T(47.59)),('OG',T(47.67))]),(290,[('STRESS',T(47.75),RD)],'slag'),(104,[('DER',T(47.92)),('KOMMER',T(47.97))]))
    a(150,T(49.02)-.07,(104,[('INGEN',T(48.15)),('KAN',T(48.36))]),(250,[('KONTAKT',T(48.51))],'slag'),(104,[('MIG',T(48.85))])); a(150,T(50.60)-.06,(125,[('SELVOM',T(49.02)),('HOLDET',T(49.30))]),(270,[('FUCK',T(49.63),RD),("DET'",T(49.96),RD)],'slag')); a(150,SC['L'][1]-.12,(150,[("(PENG')",T(50.60))]))
    a(190,T(52.78)-.05,(104,[('KA-A-KAN',T(51.24)),("IKK'",T(51.70)),('ANDET',T(52.13))]),(104,[('END',T(52.37)),('AT',T(52.48))]),(280,[("GRIN'",T(52.73)-.06,RD)],'slag')); B[-1].til=T(53.16)-.10
    a(190,T(54.13)-.05,(104,[('FOR',T(52.90)-.02),('DE',T(52.94)),("IKK'",T(53.05)),('ANDET',T(53.16)),('END',T(53.55))]),(300,[('JOKES',T(53.75))],'slag')); B[-1].fra=T(53.16)-.02
    a(190,SC['N'][1]-.5,(104,[('OG',T(54.13))]),(300,[("KLOVN'",T(54.37),RD)],'slag'))
    a(190,T(57.91)-.10,(104,[('OG',T(56.71)),('HVIS',T(56.85)),('DU',T(57.05)),("BLIR'",T(57.19))]),(330,[('TAGET',T(57.53))],'slag')); a(190,T(58.67)-.07,(104,[("IKK'",T(57.91))]),(250,[('SIG',T(58.11)),('NOGET',T(58.45))],'slag')); a(190,SC['O'][1]-.12,(104,[("IKK'",T(58.67)),('NÆVN',T(58.82)),('NOGEN',T(59.14))]),(300,[("NAVN'",T(59.44))],'slag'))
    a(190,T(62.28)-.06,(104,[('DET',T(61.58)),('MIN',T(61.76))]),(300,[('LIVSSTIL',T(61.88))],'slag')); a(190,T(62.90)-.05,(104,[("IKK'",T(62.28)),('MIN',T(62.40))]),(300,[('HOBBY',T(62.54))],'slag'))
    a(190,T(64.13)-.10,(104,[('JEG',T(62.90)),('VAR',T(63.02)),('PÅ',T(63.24))]),(250,[('HELT',T(63.51))]),(290,[('BLÆST',T(63.81))],'slag')); a(190,T(64.75)-.08,(250,[('TÆL',T(64.13))],'slag'),(290,[("PENG'",T(64.43))],'slag'))
    a(190,SEK-.13,(104,[('SIDEN',T(64.75))]),(330,[('NUL',T(65.07),RD),('SEKS',T(65.37),RD)],'slag'),(104,[('NUL',T(65.73)),('SEKS',T(66.01))])); B=[q for q in B if q.R]
    for p,q in zip(B,B[1:]): p.til=min(p.til,(q.R[0][4]-.055 if q.fra is None else q.fra-.05) if not hasattr(p,'graa') else 99)
    return B
BLOK=TB()
FV=[(.66,.36,.98),(.22,.85,.34),(1.,.74,.16),(.95,.16,.18)]
def tekst(I,t):
    for q in BLOK:
        if t<q.R[0][4]-.1 or (q.fra is not None and t<q.fra): continue
        if t>q.til+.30: continue
        ve=A_(t,q.til,q.til+.035)
        for o,x,y,st,t0,f,m in q.R:
            k=A_(t,t0-.05,t0+.06)
            if k<=0: continue
            z=1.; sl=0.; yy=y; xx=x; a=ud(k); rot=0.; u=t-t0
            if m=='slag': z=1+.42*(1-ud(k))**1.5; sl=7*(1-k)
            elif m=='ton': yy+=(1-ud(k))*st*.10
            elif m=='ned': yy+=-(1-hop(A_(t,t0-.10,t0+.12),.2))*280; sl=5*(1-k)
            elif m=='op': yy+=(1-hop(A_(t,t0-.08,t0+.24),.18))*230
            if o=='BLÆST' and t>t0+.14:                                            # ordet blaeser vaek bogstav for bogstav
                B=[bredde(c,st) for c in o]; X=x-sum(B)/2
                for i,(c,b_) in enumerate(zip(o,B)):
                    u2=A_(t,t0+.13+.035*(4-i),t0+.46+.02*(4-i)); ordet(I,c,X+b_/2+1500*u2**2.1,y-170*u2+70*math.sin(5*u2+i),st,1,f,1-.25*u2,rot=150*u2*u2*(1 if i%2 else -1),slor=9*u2) if u2<1 else None; X+=b_
                continue
            a*=1-ve; yy-=ve*26
            if m in('farver','tele') or o=='FORSKELLIGE':
                B=[bredde(c,st) for c in o]; X=x-sum(B)/2
                for i,(c,b_) in enumerate(zip(o,B)):
                    tt=t0+(.05*i if o=='FORSKELLIGE' else 0.); k2=A_(t,tt-.05,tt+.06); 
                    if k2>0: ordet(I,c,X+b_/2,yy+(1-hop(A_(t,tt-.05,tt+.16),.2))*40,st,ud(k2)*(1-ve),FV[i%4],1.,slor=5*ve)
                    X+=b_
                continue
            if getattr(q,'graa',99)<t: a*=.34*(1 if m!='op' else 1)
            ordet(I,o,xx,yy,st,a,f,z,rot=rot,slor=sl+5*ve,skygge=0 if f is SV else .75,gl=(.06,.34,.10) if o=="GRØN'" else None)
    return I
# kilometertaelleren, hvor nul og seks falder paa plads
@functools.lru_cache(1)
def _hjul():
    h=300; S=skia.Surface(200,h*10); c=S.getCanvas(); c.clear(0xFF0B0C0E); f=skia.Font(TF('anton'),270)
    for i in range(10): s=str(i); c.drawString(s,100-f.measureText(s)/2,h*i+h/2+.442*270,f,BL('#f3f2ec'))
    return S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(f32)/255
def taeller(I,t):
    """2010 ruller tilbage til 2006. Sidste ciffer er roedt"""
    t0=T(24.33)-.06; t1=SC['D'][1]-.10
    if t<t0 or t>t1+.12: return I
    a=ud(A_(t,t0,t0+.12))*(1-A_(t,t1,t1+.12)); G=_hjul(); w,h=196,300; y=330; X=540-2*w-9; r=lambda x:x
    def ruller(maal,tl,start,fart=34.):                                               # ruller hurtigt og stopper praecis til tl
        u=max(0.,tl-t); return (maal+(fart*u-fart*.10*(1-math.exp(-u/.10)) if u>0 else 0))%10 if u>0 else (maal-.10*math.exp(-14*(t-tl))*math.cos(30*(t-tl)))%10
    n2,s2=T(25.31),T(25.63); D=[2.,0.,ruller(0,T(24.67),1) if t<T(24.67)+.45 else ruller(0,n2,0,26.),ruller(6,T(24.99),0) if t<T(24.99)+.40 else ruller(6,s2,0,26.)]; kn=max(A_(t,T(24.99)-.05,T(24.99)+.02)*math.exp(-5*max(0,t-T(24.99))),A_(t,s2-.05,s2+.02)*math.exp(-5*max(0,t-s2)))
    yy=np.linspace(-1,1,h); ny=np.arcsin(yy)/ (math.pi/2); ly=np.sqrt(np.clip(1-yy*yy,0,1))[:,None,None]
    U=I[y-22:y+h+22,X-22:X+4*w+40]; m=np.zeros(U.shape[:2],f32); m[10:-10,10:-10]=1; m=cv2.GaussianBlur(m,(0,0),6)[...,None]*a; U[:]=U*(1-.93*m)+.02*m
    for i,d in enumerate(D):
        fart=abs(d-round(d))>.02; pos=(d*300+150+ny*150)%3000; P=cv2.remap(np.vstack([G,G[:300]]),np.tile(np.linspace(2,197,w)[None],(h,1)).astype(f32),np.tile(pos[:,None],(1,w)).astype(f32),cv2.INTER_LINEAR)
        if fart: P=cv2.GaussianBlur(P,(1,0) if False else (0,0),sigmaX=.1,sigmaY=9)
        P=P*(.20+.80*ly)
        if i==3: P=P*f32((1.,.12,.12))*(1+.25*kn)+f32((.20,.0,.0))*ly
        x=X+i*(w+6); V=I[y:y+h,x:x+w]; V[:]=V*(1-a)+np.clip(P,0,1)*a
    return I
# ================================================================== dashcam-linjen
def fart(t):
    P=[(0,74),(1.95,74),(2.4,131),(3.4,96),(5.1,74),(6.3,61),(6.9,70),(8.0,48),(9.3,40),(10.2,66),(12.6,58),(15,62),(16.3,44),(17,68),(18.1,40),(20.3,62),(25.2,74),(26.2,38),(27.1,0),(27.5,22),(29.7,52),(33,64),(35.5,71),(37.4,88),(40,80),(40.6,74),(41.7,6),(42.7,40),(43.6,0),(45.5,0),(46.1,62),(46.8,97),(47.6,70),(50,74),(52.5,74),(53.0,124),(54,92),(SEK,74)]; return float(np.interp(t,*zip(*P)))
def osd(I,t,s):
    aar=AAR[s]; e=''; p=0.; tid=None
    if s=='C': e='MIC FRA' if t>T(17.69)-.03 else ''; e='MIC+GPS FRA' if t>T(18.27)-.03 else e; e='LYS FRA' if t>T(19.97)-.05 else e
    for a,b_ in ((T(14.54),T(14.86)),(T(15.19),T(15.48)),(T(65.07),T(65.37)),(T(65.73),T(66.01))):
        for q in (a,b_): p=max(p,.35*math.exp(-7*(t-q)) if t>=q else 0)
    if s=='A' and t>T(13.60)-.02 : n=sum(t>=k.t0 for k in SA); e=f'{n}.000 KR.' if n else ''
    if s=='P':
        u=A_(t,T(64.75),T(65.37)); aar=int(round(mix(2027,2006,bl(u)))); q=bl(A_(t,T(64.75),T(66.01)+.15)); tid=ur(mix(t,0,q)) ; n=sum(t>=k.t0 for k in SP); e=f'{n}.000 KR.' if n and t<T(64.75) else ''
    I=hud(I,t,aar,fart(t),tid,e,puls=p); return ikoner(I,t,s)
def ikoner(I,t,s):
    if s=='C':
        for art,t0,t1 in (('mic',T(17.69),T(18.09)-.06),('gps',T(18.27),T(18.63)-.08)):
            k=A_(t,t0-.07,t0+.03)*(1-A_(t,t1,t1+.08))
            if k>0: q=_ikonbil(art,round(ud(A_(t,t0-.05,t0+.10)),2)); z=1+.2*(1-ud(A_(t,t0-.07,t0+.05))); I=_laegbil(I,q,540,890,z,k)
    if s=='P' and t>T(64.75)-.05:
        k=A_(t,T(64.75)-.05,T(64.75)+.05)*(1-A_(t,SEK-.16,SEK-.06)); u=A_(t,T(64.95),T(66.01)+.1); I=_laegbil(I,_sdkort(int(u*40),int(t*4)%2),540,1010,1+.12*(1-ud(A_(t,T(64.75)-.05,T(64.75)+.1))),k)
    return I
def _laegbil(I,q,x,y,z=1.,a=1.):
    c,al=q; h,w=al.shape; M=f32([[z,0,x-z*w/2],[0,z,y-z*h/2]]); x0,y0,x1,y1=[int(v) for v in (max(0,x-z*w/2-30),max(0,y-z*h/2-30),min(W,x+z*w/2+30),min(H,y+z*h/2+30))]; M[:,2]-=(x0,y0); A=cv2.warpAffine(al,M,(x1-x0,y1-y0)); C=cv2.warpAffine(c*al[...,None],M,(x1-x0,y1-y0)); U=I[y0:y1,x0:x1]; g=LY.bloed(A,10); U*=(1-.6*a*g)[...,None]; U[:]=U*(1-A[...,None]*a)+C*a; return I
def _ren(w,h,fn): S=skia.Surface(w,h); c=S.getCanvas(); c.clear(0); fn(c); a=S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255; return a[...,:3],a[...,3]
@functools.lru_cache(40)
def _ikonbil(art,k):
    def g(c):
        p=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=17,StrokeCap=skia.Paint.kRound_Cap,Color=0xFFF4F4F2)
        if art=='mic': c.drawRRect(RR_(155,50,90,170,45),BL('#f4f4f2')); q=skia.Path(); q.moveTo(115,160); q.cubicTo(115,300,285,300,285,160); c.drawPath(q,p); c.drawLine(200,268,200,320,p); c.drawLine(150,324,250,324,p)
        else: q=skia.Path(); q.moveTo(200,330); q.cubicTo(120,215,105,190,105,145); q.cubicTo(105,20,295,20,295,145); q.cubicTo(295,190,280,215,200,330); q.close(); q.addCircle(200,145,38); q.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(q,BL('#f4f4f2'))
        r=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=26,StrokeCap=skia.Paint.kRound_Cap,Color=0xFFE3141C); c.drawLine(62,50,62+276*k,50+276*k,r)
    return _ren(400,380,g)
@functools.lru_cache(90)
def _sdkort(n,bl_):
    def g(c):
        c.drawRRect(RR_(6,6,708,250,20),BL('#060607',.86)); c.drawRRect(RR_(6,6,708,250,20),BL('#f1f1ee',.9,3)); q=skia.Path(); [(q.moveTo if i==0 else q.lineTo)(*v) for i,v in enumerate(((46,60),(112,60),(142,92),(142,196),(46,196)))]; q.close(); c.drawPath(q,BL(RO)); [c.drawRect(skia.Rect.MakeXYWH(56+i*18,72,10,30),BL('#f1f1ee')) for i in range(4)]
        F='share-tech-mono-400'; skr(c,'SD-KORT FULDT',176,104,54,'#ff2a30' if bl_ or n>2 else '#f1f1ee',F,'v'); skr(c,'OVERSKRIVER 2006',176,160,46,HV,F,'v'); c.drawRect(skia.Rect.MakeXYWH(176,184,500,26),BL('#f1f1ee',.8,2)); c.drawRect(skia.Rect.MakeXYWH(181,189,490*n/40,16),BL(RO))
    return _ren(720,262,g)
# ================================================================== samlet
EKS=dict(A=1.35,B=1.35,C=1.0,D=1.,E=1.15,G=1.25,J=.95,K=1.2,M=1.3,N=1.1,O=1.05,P=1.35)
ORD='ABCDEFGHIJKLMNOP'
def scene_ved(t):
    for s in ORD:
        if SC[s][0]<=t<SC[s][1]: return s
    return 'P'
def verden(s,t):
    L,z,ry=SCENE[s](t); return np.maximum(L,0),z,ry
VISK=[(SC['A'][1]-.17,'A','B',True),(SC['D'][1]-.17,'D','E',False),(SC['H'][1]-.17,'H','I',True),(SC['J'][1]-.17,'J','K',False),(SC['O'][1]-.17,'O','P',True)]
def rude(L,s,t,th=None,op=True):
    """det, der sidder paa ruden i scene s"""
    if s=='A' and t>SA[0].t0-.2: L=klaebere(L,SA,t,th,op)
    if s=='P' and t>SP[0].t0-.2:
        L0=L; L=klaebere(L.copy(),SP,t,th,op); k=A_(t,T(65.37),T(66.01)); L=L*(1-k)+L0*k if k>0 else L
    if s=='H' and t>SH_[0].t0-.2:
        L=klaebere(L,SH_,t,th,op,.95)
        if th is None or not op: L=paa(L,sk_lag(lambda c:antenner(c,t)),.95)
        else: L=paa(L,sk_lag(lambda c:antenner(c,t)),.95,a=1-A_(t,SC['H'][1]-.17,SC['H'][1]-.05))
    if s=='O': L=boede(L,t,th,op); L=smaeld(L,t,SC['O'][0])
    if s=='N': L=ballon(L,t)
    if s=='L': L=telefon(L,t,A_(t,T(48.15),T(48.36))*(1-ind(A_(t,39.75,40.15))))
    return L
def billede(n):
    t=(n%N)/FPS; s=scene_ved(t); V=next((v for v in VISK if v[0]<=t<v[0]+.36),None); stj=0.
    if V:
        t0,a,b_,op=V; th,v=tor(t,t0,.34,op); La,za,ra=verden(a,min(t,SC[a][1]+.3)); Lb,zb,rb_=verden(b_,t); La=kam2(La,za,0,ra); Lb=kam2(Lb,zb,0,rb_); m=visker_maske(th,op)[...,None]
        if a=='J': La=smurtlag(La,t)
        La=draabelag(La,a,t); La=rude(La,a,t,th,op); L=La*(1-m)+Lb*m
        if a=='O' : L=np.where(m>.5,Lb,La) if False else boede(L,t,th,op)
        if a in 'AH': L=klaebere(L,SA if a=='A' else SH_,t,th,op,.9)
        L=visker(L,th,v); z=1.; ry=0.
    else:
        L,z,ry=verden(s,t); L=kam2(L,z,0,ry)
        if s=='J': L=smurtlag(L,t)
        L=draabelag(L,s,t); L=rude(L,s,t)
        if s=='J': L=side_gl(L,t); th,v=tor(t,T(44.59)-.14,.34,True); L=visker(L,th,v) if T(44.59)-.14<=t<T(44.59)+.22 else L
    # bloede skift
    if s=='C' and t<SC['C'][0]+.16: k=A_(t,SC['C'][0],SC['C'][0]+.16); L=LY.whip(L,.5*(1-k)**2,False)
    if s=='B' and t>SC['B'][1]-.10: k=A_(t,SC['B'][1]-.10,SC['B'][1]); L=LY.whip(L,.5*k*k,False)
    if s in 'GF' :
        k=A_(t,SC['F'][1]-.02,SC['F'][1]+.20)
        if s=='G' and k<1: ykant=int(1700*(1-ud(k))-60); m=np.clip((_y-ykant)/26,0,1)[...,None]; L=L*m+.002*(1-m)
    if SC['G'][1]-.35<t<SC['G'][1]+.45:
        k=bl(A_(t,SC['G'][1]-.35,SC['G'][1]+.45)); lag=LY.stoej(W,H,300,21,4); mm=np.clip((k*1.5-.25-lag*.5)*3.2,0,1)[...,None]; Lg=kam2(*[film('G',min(t,SC['G'][1]+.4)),1.]) if s=='H' else L; Lh=verden('H',max(t,SC['H'][0]-.4))[0] if s=='G' else L; L=Lg*(1-mm)+Lh*mm
    if s=='I' and t>33.02: L=L+ind(A_(t,33.02,SC['I'][1]))*1.6
    if s=='J': L=L+1.6*(1-A_(t,SC['J'][0],SC['J'][0]+.14))**2
    if s=='L': L=L+2.2*(1-A_(t,SC['L'][0]-.03,SC['L'][0]+.20))**2.6
    if s=='M': L=L+2.6*(1-A_(t,SC['M'][0],SC['M'][0]+.30))**2
    if s=='M' and t>SC['M'][1]-.14: L=LY.whip(L,.45*ind(A_(t,SC['M'][1]-.14,SC['M'][1])))
    if s=='N' and t<SC['N'][0]+.14: L=LY.whip(L,.45*(1-A_(t,SC['N'][0],SC['N'][0]+.14))**2)
    if s=='O':                                                                        # blitzen fra fartkontrollen
        u=t-(T(57.53)-.02)
        if u>=0: L=L*(1+5*math.exp(-u*14))+f32((1.,.16,.14))*2.4*math.exp(-u*15); 
        x,y=K0.p(3.1,2.1,max(3.5,9+14*(T(57.53)-t)))
        if u<0 and t>SC['O'][0]+.3: Zk=9+14*(T(57.53)-t); stang(L,3.1,0,2.4,Zk,.22,lys=.2)
    hj=1-(.93*A_(t,T(19.97)-.05,T(19.97)+.02) if s=='C' else 0); ned=0
    L=hjelm(L,t); L=stjerne(L,t,lys=None if hj>.5 else .004)
    day=s=='J'; I=frem(L,t,eks=EKS.get(s,1.12),korn=.046 if not day else .032,vig=.62 if not day else .35)
    I=np.ascontiguousarray(I,f32); I=taeller(I,t); I=tekst(I,t); I=osd(I,t,s); I=note(I,'POV: samme rute siden 2006',t,4.,1236); return faerdig(I)
def draabelag(L,s,t):
    """regnvejr paa ruden i nogle af scenerne. Mest lige foer viskeren"""
    R=dict(A=(300,1,1.1,5.1),F=(260,7,16.9,20.3),K=(200,5,35.9,37.5),O=(260,9,45.9,49.9),M=(160,4,40.7,42.7),P=(300,1,50.6,99.))
    if s not in R: return L
    n,sd,a,b_=R[s]; D=draaber(n,sd); r=_raek(sd); m=np.clip((A_(t,a,b_)*1.1-r)*9,0,1)
    if s=='P': m=m*(1-A_(t,T(65.37),T(66.01)))
    return D.paa(L,m) if m.max()>0 else L
@functools.lru_cache(8)
def _raek(sd): r=np.random.default_rng(sd); q=r.random((60,34)).astype(f32); return cv2.resize(q,(W,H),interpolation=cv2.INTER_NEAREST)
def smurtlag(L,t):
    t0=T(43.97)
    if t<t0-.05: return L
    fuld,cf=klat(None,t,t0) if t>t0-.045 else (np.zeros((H,W),f32),np.zeros((H,W,3),f32)); ts=T(44.59)-.14
    if t<ts: q=fuld; C=cf
    else: th,_=tor(t,ts,.34,True); m=visker_maske(th,True); q=fuld*(1-m)+_smurt()*m; C=cf*(1-m[...,None])+.80*m[...,None]
    sk=cv2.GaussianBlur(cv2.warpAffine(q,f32([[1,0,6],[0,1,10]]),(W,H)),(0,0),8); L=L*(1-.35*sk)[...,None]; q=q[...,None]; return L*(1-q)+C*q
# ================================================================== koersel
if __name__=='__main__':
    if sys.argv[1]=='stil':
        for n in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}/{int(n):04d}.png',billede(int(n)))
    elif sys.argv[1]=='del':
        a,b_=int(sys.argv[2]),int(sys.argv[3]); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b_): p.stdin.write(billede(n).tobytes())
        p.stdin.close(); p.wait()

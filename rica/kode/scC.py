"""Scene 18-25: kigger hen, mand er varm, salsa, danse, Zanzibar, Balthazar, sanserne, herfra, tag min haand, LIKE/FOELG/SKRIV og loopet."""
from scB import *
# ---------- 18: jeg ka' se, hun kigger hen
@mem(1)
def _c1(): return Raekke([("Jeg",o('varm',0)),("ka'",o('varm',1)),('se',o('varm',2))],150,('orange','groen','pink'),fs=200,seed=2),Raekke([('hun',o('varm',3)),('kigger',o('varm',4)),('hen',o('varm',5)-.07)],1340,('blaa','roed','lilla'),fs=190,seed=5),Haeng(oejne(),540,860,1.28,L=1500,vug=.02,th=.0)
@scene(34.92,slag,.30,side=1)
def c1(t):
    a,b,h=_c1(); I,k,L=rum(t,62+3*(t-34.9),8,ryk=[(o('varm',5),.5)]); h.tegn(I,t,L); X,Y,_a,_d,_t=h.sted(t); K=o('varm',4); g=ud3(kl((t-K)/.26)); bl=max(0,1-abs(t-35.40)/.07); p=pupil(); B=lag()
    for s_ in (-1,1): dx=ln(-20+30*math.sin(t*2.2),92,g); dy=ln(34,-6,g); tegn(B,p,X+s_*236+dx,Y+dy+8,1.12,th=.10+.35*g,t=t,lys=L)
    over(I,B); a.tegn(I,t,L); b.tegn(I,t,L); return ryst(I,k)
# ---------- 19: fordi at mand er varm
@_c
def solbriller():
    def f(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(10,16,480,20),10,10,pn('#15131c'))
        for x in (26,266): p=skia.Path(); p.moveTo(x,18); p.lineTo(x+208,18); p.cubicTo(x+214,120,x+168,172,x+104,172); p.cubicTo(x+40,172,x-6,120,x,18); p.close(); c.drawPath(p,pn('#15131c')); q=skia.Path(); q.moveTo(x+34,40); q.lineTo(x+86,40); q.lineTo(x+52,120); q.close(); c.drawPath(q,pn((1,1,1),.34))
    return Sprite(lav(500,190,f,1.3),500)
@mem(1)
def _c2(): return Raekke([('fordi',o('mand',0)),('at',o('mand',1))],150,('tyrk','pink'),fs=200,seed=3),Raekke([('mand',o('mand',2)),('er',o('mand',3))],1176,('groen','blaa'),fs=170,seed=6),Raekke([('varm',o('mand',4)-.04)],1398,('orange',),fs=250,seed=4,bred=760),Haeng(chili(),540,850,1.05,L=1400,vug=.05,th=.1)
def flammer(I,x,y,t,n,b,h,styrke,seed=2):
    """ild af papirstrimler, der blafrer op fra (x,y)"""
    if styrke<=.01: return I
    r=np.random.default_rng(seed); P=np.zeros((n,16),f32); q=(r.random(n)+t*r.uniform(1.1,2.2,n))%1; X=x+r.uniform(-b,b,n)*(1-.55*q)+18*np.sin(t*9+r.uniform(0,6,n)+q*5); Y=y-q*h*r.uniform(.6,1.1,n)*styrke; L_=r.uniform(60,130,n)*(1-q*.55); P[:,0]=X*SK; P[:,1]=Y*SK; a=-pi/2+.5*np.sin(t*7+r.uniform(0,6,n)+q*6); P[:,2]=np.cos(a); P[:,3]=np.sin(a); P[:,4]=.5*np.sin(t*8+r.uniform(0,6,n)); P[:,5]=L_*SK; P[:,6]=r.uniform(26,44,n)*(1-q*.4)*SK; P[:,7]=4*SK; c=np.stack([np.interp(q,[0,.3,.7,1],z) for z in ((3.4,2.9,2.2,.9),(1.9,1.1,.42,.08),(.34,.16,.05,.02))],1); P[:,8:11]=c; P[:,11]=P[:,12]=1; P[:,13]=r.random(n); P[:,15]=np.clip((1-q)*3,0,1)*np.clip(q*9,0,1); P=P[np.argsort(-q)]; B=np.dstack([I,np.ones((BH,BW),f32)]).astype(f32); _strim(B,P,_crepe(),0.,0.,0.); return B[...,:3]
@scene(36.15,svirp,.22,m=.4,dx=1.15)
def c2(t):
    a,b,c,h=_c2(); V=o('mand',4); I,k,L=rum(t,118+3*(t-36.1),8,ryk=[(V,1.1)]); br=kl((t-V-.17)/.60); gl=.35+.65*sm(36.1,37.2,t); I=I*(1+.10*gl*np.array([1.6,.6,.1],f32)); I=flammer(I,530,1200,t,190,400,900,gl,3); h.tegn(I,t,L,dy=-20*slagpuls(t)); X,Y,a_,_d,_t=h.sted(t); u=(t-(o('mand',2)-.10))/.16
    if u>0: y=Y-40-900*(1-ud3(u)) if u<1 else Y-40-14*slagpuls(t)-12*daemp(t-o('mand',2),4,8); s=solbriller(); s.skyg(I,X+40+6,y+18,.98,-.10,.4,8); s.tegn(I,X+40,y,.98,-.10,1,1,1,plys(L)*1.2)
    I=flammer(I,530,1215,t,70,380,330,gl,8); a.tegn(I,t,L,braend=br*.9 if br>0 else None); b.tegn(I,t,L,braend=br*.8 if br>0 else None); c.tegn(I,t,L,braend=br if br>0 else None); return ryst(I,k)
# ---------- 20: Mamacita, sig mig, hvor du har din salsa fra
@_c
def etiket(): 
    def f(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(3,3,494,344),16,16,pn('#fbf7ec')); c.drawRect(skia.Rect.MakeXYWH(3,20,494,10),pn('#f2b51d')); c.drawRect(skia.Rect.MakeXYWH(3,320,494,10),pn('#f2b51d')); logo(c,'santa-maria',250,120,400,skygge=None); skriv(c,'SALSA',250,296,FED,104,pn('#d0201c'),0,3)
    return Sprite(lav(500,350,f,1.3),500)
def _netto(c):
    import skilte; im=skilte.butik('NETTO'); k=min(420/im.width(),250/im.height()); b,h=im.width()*k,im.height()*k; c.drawImageRect(im,skia.Rect.MakeXYWH(220-b/2,135-h/2,b,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
@_c
def nettoskilt():
    def f(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(3,3,434,474),20,20,pn('#ffffff')); c.drawRoundRect(skia.Rect.MakeXYWH(10,10,420,250),16,16,pn('#ffd500')); _netto(c); skriv(c,'SALSA',220,352,'inter-900',92,pn('#15131c'),0); skriv(c,'GANG 4',184,432,'inter-900',56,pn('#e4002b'),0); pil(c,318,412,70,'#e4002b')
    return Sprite(lav(440,480,f,1.3),440)
@mem(1)
def _c3(): return Raekke([('Mamacita',o('salsa',0))],140,('pink',),fs=200,seed=2),Raekke([('sig',o('salsa',1)),('mig',o('salsa',2)),('hvor',o('salsa',3)),('du',o('salsa',4))],352,('blaa','groen','lilla','orange'),fs=150,seed=4),Raekke([('har',o('salsa',5)),('din',o('salsa',6)),('salsa',o('salsa',7)),('fra?',o('salsa',8)-.04)],1402,('tyrk','pink','roed','groen'),fs=170,seed=7)
@scene(37.50,braend,.40,m=.2,y=1500)
def c3(t):
    a,b,c=_c3(); I,k,L=rum(t,164+3*(t-37.4),8,ryk=[(o('salsa',7),.8),(o('salsa',8),.6)]); u,v=hofte(t); x=540-(150*sm(39.55,39.75,t))+44*u; y=985-20*abs(math.sin((t-D0)/SLAG*pi)); rul=.13*u; F=salsaglas(); th=.42*u*.6; B=lag(); snor(B,540,-60,x-rul*300,y-330,7.); tegn(B,F,x,y,.98,th=th,rul=rul,t=t,lys=L,vind=1.4,inerti=-.06*v); s=etiket(); m=plys(L)*1.1; co,si=math.cos(rul),math.sin(rul); Z=.98*F.D*.42 if hasattr(F,'D') else 80; ex,ey=math.sin(th)*Z,30; s.tegn(B,x+ex*co-ey*si,y+ex*si+ey*co,.94,rul,math.cos(th),1,1,m); skygge(I,B[...,3],46,70,28,.42); over(I,B); q=(t-(o('salsa',8)-.16))/.18
    if q>0: s=nettoskilt(); X=842; Y=930-1200*(1-ud3(q)) if q<1 else 930; r=.05*daemp(t-o('salsa',8),1.8,3)+.02*math.sin(t*2.4); reb(I,X,-60,X,Y-220,5.); s.skyg(I,X+16,Y+30,.86,r,.42,22); s.tegn(I,X,Y,.86,r,1,1,1,m)
    a.tegn(I,t,L); b.tegn(I,t,L); c.tegn(I,t,L); return ryst(I,k)
# ---------- 21: rykker taettere, bare fordi hun gerne vil danse med mig
@mem(1)
def _c4(): return Raekke([('Rykker',o('ryk',0)),('tættere',o('ryk',1))],150,('roed','blaa'),fs=190,seed=3),Raekke([('bare',o('dans',0)),('fordi',o('dans',1)),('hun',o('dans',2)),('gerne',o('dans',3))],366,('tyrk','lilla','pink','groen'),fs=140,seed=5),Raekke([('vil',o('dans',4)),('danse',o('dans',5)),('med',o('dans',6)),('mig',o('dans',7))],1386,('orange','pink','blaa','roed'),fs=170,seed=8)
@scene(40.06,flagvask,.32,m=.36,farve='#0a9440',ret=-1,g=-8.)
def c4(t):
    a,b,c=_c4(); I,k,L=rum(t,212+3.5*(t-40),8); D=o('dans',5); s=sum(ud3(kl((t-q)/.16)) for q in (40.013,40.303,40.62,40.93,41.25)); af=ln(470,196,s/5); d=eio(kl((t-D+.04)/.42)); d2=eio(kl((t-D-.42)/.34)); u,v=hofte(t); B=lag(); y=985
    for i,(F,sg) in enumerate(((lama(),1),(aesel(),-1))):                          # sg = hvilken side den staar paa
        g=(d+d2)*pi*sg; hop=sum(math.exp(-(t-q)*9)*math.sin(min(1,(t-q)/.16)*pi) for q in (40.013,40.303,40.62,40.93,41.25,D) if 0<t-q<.16); x=540+sg*af*(1-.10*math.sin(d*pi))+18*u*sg; yy=y-60*hop-46*math.sin(d*pi); r=-.10*sg*(1-s/5)+.09*u; snor(B,x-r*300,-60,x-r*260+0,yy-270,6.); tegn(B,F,x,yy,.86 if i==0 else .84,th=.20*sg+g,rul=r,t=t,lys=L,vind=1.5,inerti=-.05*v*sg)
    skygge(I,B[...,3],46,76,28,.42); over(I,B); H_=[(D+.1+i*.11,540+math.sin(i*2.4)*210,760-i*22) for i in range(7)]
    for (q,x,yh) in H_:
        z=t-q
        if 0<z<1.2: hj=_minihj(); hj.tegn(I,x+30*math.sin(z*5+x),yh-260*z,.9*tilb(min(1,z/.18)) if z<.18 else .9*(1-.4*z),.2*math.sin(z*6+x),1,1,min(1,(1.2-z)*4),plys(L)*1.3)
    a.tegn(I,t,L); b.tegn(I,t,L); c.tegn(I,t,L); return ryst(I,k)
@_c
def _minihj(): return Sprite(lav(120,120,lambda c:ikon(c,'red-heart',60,60,112),1.4),120)
# ---------- 22: saa jeg la' hende smage lidt af Zanzibar (me gusta)
@mem(1)
def _c5(): return Raekke([('Så',o('zanz',0)),('jeg',o('zanz',1)),("la'",o('zanz',2)),('hende',o('zanz',3))],150,('groen','pink','orange','blaa'),fs=160,seed=2),Raekke([('smage',o('zanz',4)),('lidt',o('zanz',5)),('af',o('zanz',6))],346,('roed','tyrk','lilla'),fs=170,seed=5),Raekke([('Zanzibar',o('zanz',7))],1376,('tyrk',),fs=220,seed=9),Raekke([('me',o('gus2',0)),('gusta',o('gus2',1))],1360,('blaa','pink'),fs=210,seed=4)
@scene(42.44,svirp,.24,dx=0.,dy=-1.)
def c5(t):
    a,b,c,e=_c5(); T=[o('zanz',4)+.10,o('zanz',5)+.06,o('zanz',7)+.02,44.86]; I,k,L=rum(t,258+3*(t-42.4),8,ryk=[(q,.6) for q in T]); n=sum(t>=q for q in T); F=oe(n); sq=sum(daemp(t-q,3.4,7) for q in T if t>q); y=1000; B=lag(); snor(B,540,-60,540,y-350,7.); tegn(B,F,540+10*sq,y+16*sq,1.06,th=.30*math.sin(t*1.1),rul=.05*sq+.02*math.sin(t*2),t=t,lys=L,vind=1.3,brud=None); skygge(I,B[...,3],46,76,28,.42); over(I,B); BB=((560,300),(690,470),(250,330),(150,640))
    for i,q in enumerate(T): x,yb=BB[i]; knald(I,t,q,540+(x-400)*1.06,y+(yb-400)*1.06,46,.55,seed=60+i,ns=0,lys=L,farver=(['#5aa83a','#8ccf4c','#2f7d32'] if i!=1 else ['#8ccf4c','#5aa83a','#ffc91f']) if i<3 else ['#e8b04a','#25a7d8','#ffffff'])
    a.tegn(I,t,L); b.tegn(I,t,L); g=kl((t-44.72)/.20); c.tegn(I,t,L,dy=900*g*g,sving=.5*g) if g<1 else None
    if t>44.66: q=(t-44.66)/.16; e.tegn(I,t,L,dx=1300*(1-ud3(q)) if q<1 else 0,sving=.12*daemp(t-44.82,2,3)); z=(t-45.03)/.14; s=_like(); (s.skyg(I,790,1238,.8*tilb(kl(z)),-.1,.4,14),s.tegn(I,780,1220,.8*tilb(kl(z)),-.1+.10*daemp(t-45.1,2.4,4),1,1,1,plys(L)*1.25)) if z>0 else None
    return ryst(I,k)
@_c
def _like(): return Sprite(lav(300,300,lambda c:(c.drawCircle(150,150,146,pn('#ffffff')),logo(c,'facebook',150,150,1,skygge=None) if False else c.drawCircle(150,150,134,pn('#0866ff')),ikon(c,'thumbs-up',150,146,196,skift={'#ffc83d':'#ffffff','#d67d00':'#9fc4ff'})),1.3),300)
# ---------- 23: helt lam ind paa Balthazar
def _bue(cx,cy,rx,ry,a0,a1,n=14): return [(cx+rx*math.cos(a0+(a1-a0)*i/n),cy+ry*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
STREG=dict(A=(.62,[[(0,1),(.31,0),(.62,1)],[(.125,.66),(.495,.66)]]),L=(.48,[[(0,0),(0,1),(.48,1)]]),T=(.58,[[(0,0),(.58,0)],[(.29,.10),(.29,1)]]),H=(.56,[[(0,0),(0,1)],[(.56,0),(.56,1)],[(.11,.5),(.45,.5)]]),Z=(.54,[[(0,0),(.54,0),(0,1),(.54,1)]]),
    B=(.54,[[(0,1),(0,0),(.28,0)]+_bue(.28,.24,.22,.24,-pi/2,pi/2)+[(.10,.48)],[(.30,.48)]+_bue(.30,.74,.24,.26,-pi/2+.5,pi/2)+[(.10,1)]]),R=(.54,[[(0,1),(0,0),(.30,0)]+_bue(.30,.25,.24,.25,-pi/2,pi/2)+[(.10,.50)],[(.28,.60),(.54,1)]]))
@functools.lru_cache(8)
def _paerer(tekst,h,mel,af):
    """pærerne i et lysskilt: én raekke pærer langs stregerne i hvert bogstav -> [(x, y, bogstav)]"""
    P=[]; x=0.
    for i,z in enumerate(tekst):
        w,S_=STREG[z]
        for s in S_:
            s=np.array(s,float)*(h,h); d=np.r_[0,np.cumsum(np.hypot(*np.diff(s,axis=0).T))]; n=max(1,int(round(d[-1]/af)))
            for q in np.linspace(0,d[-1],n+1): P.append((x+np.interp(q,d,s[:,0]),np.interp(q,d,s[:,1])-h/2,i))
        x+=w*h+mel
    b=x-mel; return [(u-b/2,v,i) for u,v,i in P],b
def paereskilt(I,t,tekst,x,y,h,t0,d=.034,mel=36,af=21,farve=(1.,.72,.30),r=8.6):
    P,b=_paerer(tekst,h,mel,af); on={}
    for i in range(len(tekst)): u=t-t0-i*d; on[i]=0. if u<0 else (.25+.75*(math.sin(u*120)>-.2) if u<.12 else 1.)*(1-.10*(hash((i,int(t*7)))%5==0))
    M=lav(W,H,lambda c:[c.drawCircle(x+u,y+v,r,pn((on[i],0,0),1.)) for u,v,i in P],SK); A=M[...,3:]; T=M[...,:1]; kold=np.array([.20,.19,.17],f32); I[:]=I*(1-A)+(kold*(1-T)+np.array([5.6,4.4,2.7],f32)*T)*A; g=T[...,0]*A[...,0]; G=hslor(g,5*SK)*.55+hslor(g,24*SK)*.8+hslor(g,120*SK)*1.6; I+=G[...,None]*np.array(farve,f32)*.8; return I
@mem(1)
def _c6(): return Raekke([('Helt',o('lam',0)),('lam',o('lam',1))],150,('roed','lilla'),fs=230,seed=2),Raekke([('ind',o('lam',2)),('på',o('lam',3))],1100,('blaa','pink'),fs=130,seed=6,bred=620,hoej=176)
def pladen(I,x,y,b,h,L):
    """sort skilteplade med guldkant og pærer rundt om"""
    def f(c): c.drawRoundRect(skia.Rect.MakeXYWH(x-b/2,y-h/2,b,h),26,26,pn('#d49a2a')); c.drawRoundRect(skia.Rect.MakeXYWH(x-b/2+9,y-h/2+9,b-18,h-18),20,20,pn('#171019'))
    M=lav(W,H,f,SK); A=M[...,3:]; sh=hslor(M[...,3],26*SK); I*=1-.5*np.roll(sh,int(36*SK),0)[...,None]; I[:]=I*(1-A)+til_lin(M[...,:3])*plys(L)*1.4*A; return I
@scene(45.56,konfetti,.36,ret=-1,seed=5)
def c6(t):
    a,b=_c6(); B0=o('lam',4); I,k,L=rum(t,306+3*(t-45.5),9,ryk=[(o('lam',1),.5),(B0,.8)]); pladen(I,540,1424,1000,236,L); paereskilt(I,t,'BALTHAZAR',540,1424,128,B0,.030,mel=29,af=19.,r=8.2)
    u=kl((t-45.5)/.62); x=ln(-420,520,ud3(u)); n=t-46.1; hop=abs(math.sin((t-45.5)*9.5))*(1-sm(46.0,46.3,t)); r=.20*math.sin(t*5.2)*sm(45.7,46.2,t)+.05; y=770-90*hop; B=lag(); snor(B,x+r*300,-60,x+r*240,y-300,7.); tegn(B,lam(),x,y,.82,th=-.10+.22*math.sin(t*2.6),rul=r,t=t,lys=L,vind=1.5); skygge(I,B[...,3],40,70,28,.42); over(I,B); K=t-45.9
    if K>0:                                                                      # svimle stjerner rundt om hovedet
        for i in range(5): q=t*4.4+i*2*pi/5; s=_ministj(i); kk=.62+.25*math.sin(q); s.tegn(I,x-120+math.cos(q)*240,y-215+math.sin(q)*62+r*-80,kk*min(1,K*5),t*3+i,1,1,1,plys(L)*(1.1+.4*math.sin(q)))
    a.tegn(I,t,L); b.tegn(I,t,L); return ryst(I,k)
@_c
def _ministj(i): return Sprite(lav(110,110,lambda c:ikon(c,'star',55,55,104,skift={'#fcd53f':('#ffc91f','#ff2f8e','#27c24c','#10b8c9','#ff7a1a')[i]}),1.4),110)
# ---------- 24: haelder ned, til vi ikke flere sanser har
@_c
def moetetiket():
    def f(c): c.drawRoundRect(skia.Rect.MakeXYWH(2,2,346,226),10,10,pn('#f7f0df')); c.drawRect(skia.Rect.MakeXYWH(2,12,346,8),pn('#c9962a')); c.drawRect(skia.Rect.MakeXYWH(2,210,346,8),pn('#c9962a')); logo(c,'moet',175,112,290,skygge=None)
    return Sprite(lav(350,230,f,1.3),350)
@mem(1)
def _c7(): return Raekke([('Hælder',o('sans',0)),('ned',o('sans',1))],150,('groen','orange'),fs=200,seed=4),Raekke([('til',o('sans',2)),('vi',o('sans',3)),('ikke',o('sans',4)),('flere',o('sans',5))],1238,('lilla','roed','blaa','tyrk'),fs=150,seed=7),Raekke([('sanser',o('sans',6)),('har',o('sans',7))],1410,('pink','orange'),fs=190,seed=2)
SANSP=((140,960),(330,1096),(540,1140),(750,1096),(940,960))
@scene(47.42,zoomud,.30,m=.4,z=2.4)
def c7(t):
    a,b,c=_c7(); Ts=[o('sans',i) for i in (2,3,4,5,6)]; I,k,L=rum(t,350+3*(t-47.4),8,ryk=[(o('sans',1),.7)]); g=eio(kl((t-47.44)/.42)); rul=ln(.25,2.42,g)+.03*math.sin(t*4); x,y=400+26*math.sin(t*1.7),690-10*slagpuls(t); F=flaske(); B=lag(); H0=F.h/2; co,si=math.cos(rul),math.sin(rul); mx,my=x+si*H0*.76,y-co*H0*.76; m=plys(L)
    n=int(620*kl((t-47.72)/.4)*(1-sm(49.75,50.0,t)))
    if n>0:                                                                      # guldkonfetti i en straale
        r=np.random.default_rng(3); q=(r.random(n)+t*r.uniform(1.25,1.7,n))%1; X=mx+(si*340*q+r.normal(0,1,n)*(12+90*q**1.3)); Y=my+(-co)*260*q+1250*q**1.7+r.normal(0,1,n)*20; ok=Y<1900; P=np.zeros((n,16),f32); an=r.uniform(0,6.28,n)+t*r.uniform(-14,14,n); P[:,0]=X*SK; P[:,1]=Y*SK; P[:,2]=np.cos(an); P[:,3]=np.sin(an); P[:,4]=r.uniform(-.5,.5,n); P[:,5]=r.uniform(16,40,n)*SK; fl=np.abs(np.cos(t*r.uniform(8,18,n)+r.uniform(0,6,n))); P[:,6]=P[:,7]=r.uniform(12,22,n)*SK*np.maximum(.25,fl); P[:,8:11]=np.array([[1.,.62,.12],[1.,.80,.36],[.85,.42,.05],[1.,.93,.75]],f32)[r.integers(0,4,n)]*(.5+1.9*fl[:,None]**4+.5*fl[:,None])*float(m.mean())*1.5; P[:,11]=1; P[:,12]=.9; P[:,13]=r.random(n); P[:,15]=np.clip(q*20,0,1); Z=np.dstack([I,np.ones((BH,BW),f32)]).astype(f32); _strim(Z,P[ok].copy(),_crepe(),2*SK,4*SK,.25); I=Z[...,:3]
    for i,(sx,sy) in enumerate(SANSP):                                            # sanserne gaar ud en ad gangen
        q=t-Ts[i]; F2=sans(i); dy=0 if q<0 else 1500*max(0,q-.10)**2*1.6; 
        if sy+dy<2100: S=lag(); reb(I,sx,-60,sx,sy-90,3.) if False else None; e=1. if q<0 else max(.16,1-q*9); LL=dict(L); LL['sc']=tuple(np.array(L['sc'])*e); LL['am']=tuple(np.array(L['am'])*e); en=eio(kl((t-47.42-i*.03)/.2)); tegn(S,F2,sx,sy+dy-(1-en)*900,.76*(1+.10*slagpuls(t)*(q<0)),th=.25*math.sin(t*2+i),rul=.08*math.sin(t*3+i*1.3)+(0 if q<0 else q*4*(1 if i%2 else -1)),t=t,lys=LL,vind=1.2); skygge(I,S[...,3],20,34,14,.35); over(I,S)
    tegn(B,F,x,y,.76,th=.12*math.sin(t*2),rul=rul,t=t,lys=L,vind=1.4); s=moetetiket(); ly=F.h*.215*.76; s.tegn(B,x-si*ly,y+co*ly,.70,rul,1,1,1,m*1.15); skygge(I,B[...,3],40,64,24,.4); over(I,B); a.tegn(I,t,L); b.tegn(I,t,L); c.tegn(I,t,L); return ryst(I,k)
# ---------- 25: Ay, mig og dig, vi burde tage herfra
@_c
def udgang():
    def f(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(3,3,714,284),18,18,pn('#e9f5ee')); c.drawRoundRect(skia.Rect.MakeXYWH(12,12,696,266),12,12,pn('#00873e')); w=pn((1,1,1)); c.save(); c.translate(120,150); c.scale(1.12,1.12)
        c.drawRect(skia.Rect.MakeXYWH(-70,-100,96,196),w); g=pn('#00873e'); g.setStyle(skia.Paint.kStroke_Style); g.setStrokeWidth(22); g.setStrokeCap(skia.Paint.kRound_Cap); g.setStrokeJoin(skia.Paint.kRound_Join); c.drawCircle(-10,-66,15,pn('#00873e')); p=skia.Path(); p.moveTo(-14,-38); p.lineTo(-30,14); p.lineTo(2,44); p.lineTo(-8,88); p.moveTo(-30,14); p.lineTo(-52,52); p.lineTo(-88,56); p.moveTo(-14,-34); p.lineTo(20,-10); p.lineTo(40,-26); p.moveTo(-14,-34); p.lineTo(-50,-22); p.lineTo(-56,6); c.drawPath(p,g); c.restore()
        skriv(c,'UDGANG',446,185,'inter-900',98,w,0,3)
    return Sprite(lav(720,290,f,1.3),720)
@mem(1)
def _c8(): return Raekke([('Ay',o('ay',0))],130,('pink',),fs=190,seed=3,bred=420),Raekke([('mig',o('ay',1)),('og',o('ay',2)),('dig',o('ay',3))],1200,('orange','tyrk','groen'),fs=190,seed=5),Raekke([('vi',o('ay',4)),('burde',o('ay',5)),('tage',o('ay',6)),('herfra',o('ay',7)-.04)],1420,('blaa','roed','lilla','pink'),fs=170,seed=9)
@scene(49.98,riv,.30)
def c8(t):
    a,b,c=_c8(); Z=o('ay',7); d=t-Z; I,k,L=rum(t,36+3*(t-50),8,ryk=[(Z,1.)]); s=udgang(); on=.55+.45*sm(51.7,51.75,t); m=plys(L); r=.018*math.sin(t*1.9); B=lag(); P=[]
    for i,(F,sg,q) in enumerate(((lama(),-1,o('ay',1)),(aesel(),1,o('ay',3)))):
        hop=math.exp(-(t-q)*6)*math.sin(min(1,(t-q)/.2)*pi)*70 if t>q else 0; x=540+sg*250; y=985-hop+8*math.sin(t*2.3+i*2); r_=.06*math.sin(t*2.4+i)+(0 if d<0 else sg*-.2*d)
        if d>0: x+=sg*-30*d+7000*d*d; y+=-1100*d+2600*d*d                      # snoren er klippet: de springer ud mod hoejre
        if d<0: snor(B,x-r_*300,-60,x-r_*250,y-250,6.)                         # snorene haenger bag skiltet
        else: snor(B,540+sg*250-sg*20,-60,540+sg*250+30*math.sin(d*22)*math.exp(-d*4),330-160*min(1,d*4),6.)
        P.append((i,F,x,y,r_))
    over(I,B); [reb(I,540+q,-60,540+q,500,4.) for q in (-300,300)]; s.skyg(I,556,630,.92,r,.4,24); s.tegn(I,540,596,.92,r,1,1,1,np.maximum(m,1.5*on)); g=np.zeros((BH//8,BW//8),f32); g[int(500*SK/8):int(700*SK/8),int(210*SK/8):int(870*SK/8)]=1; I+=cv2.resize(cv2.GaussianBlur(g,(0,0),110*SK/8),(BW,BH))[...,None]*np.array([.03,.34,.12],f32)*on; B=lag()
    for i,F,x,y,r_ in P: tegn(B,F,x,y,.70 if i==0 else .66,th=(.35 if i==0 else -.35)+(0 if d<0 else d*3),rul=r_+(0 if d<0 else .9*d),t=t,lys=L,vind=1.3)
    skygge(I,B[...,3],40,66,26,.42); over(I,B); a.tegn(I,t,L); b.tegn(I,t,L); c.tegn(I,t,L); return ryst(I,k)
# ---------- 26: mami, tag min haand, for du burde tage med mig + LIKE / FOELG / SKRIV
@mem(2)
def _hulmaske():
    """hullet i hjertet: flosset papkant og moerkt indeni"""
    w=int(560*SK); X,Y=np.meshgrid((np.arange(w)+.5)/SK-280,(np.arange(w)+.5)/SK-280); g=np.arctan2(Y,X); d=np.hypot(X,Y*.92); r=1+.13*np.sin(g*3+.6)+.09*np.sin(g*7+2)+.06*np.sin(g*13+1); q=d/r; return np.clip((150-q)*SK*.7,0,1).astype(f32),np.clip((178-q)*SK*.7,0,1).astype(f32)
def hullet(I,x,y,k,lm):
    a,b=_hulmaske(); w=a.shape[0]; M=np.float32([[k,0,x*SK-k*w/2],[0,k,y*SK-k*w/2]]); A,B_=[cv2.warpAffine(z,M,(BW,BH),flags=cv2.INTER_LINEAR)[...,None] for z in (a,b)]; I=I*(1-B_)+np.array([.50,.34,.18],f32)*lm*B_*(1-A); return I*(1-A)+np.array([.010,.0075,.005],f32)*A
@mem(1)
def _c9(): return Raekke([('Mami',o('haand',0)),('tag',o('haand',1))],150,('blaa','roed'),fs=190,seed=3),Raekke([('min',o('haand',2)),('hånd',o('haand',3)-.05)],384,('groen','orange'),fs=190,seed=5),Raekke([('for',o('mig',0)),('du',o('mig',1)),('burde',o('mig',2))],150,('tyrk','pink','blaa'),fs=170,seed=7),Raekke([('tage',o('mig',3)),('med',o('mig',4)),('mig',o('mig',5)-.06)],346,('orange','lilla','groen'),fs=170,seed=8)
UD=((540,830,1.02,'LIKE','pink'),(262,1230,.72,'FØLG','tyrk'),(818,1230,.72,'SKRIV','groen'))
@mem(1)
def _udflag(): return [Flag(n,f,96 if i==0 else 88,hoej=170,m=34,moe=i,seed=3+i,min_=0,bund=46) if False else Raekke([(n,None)],0,(f,),bred=420,fs=112 if i==0 else 92,hoej=168 if i==0 else 146,x=540,seed=3+i,haeng=0,m=30,bund=44) for i,(x,y,s,n,f) in enumerate(UD)]
@scene(52.52,svirp,.20,m=.4,dx=1.)
def c9(t):
    a,b,c,e=_c9(); I,k,L=rum(t,82+2.6*(t-52.4),8,ryk=[(o('haand',3),.6)]+[(53.62+i*.3125,.5) for i in range(3)]); lm=float(plys(L).mean()); S2=53.57; g=ud3(kl((t-52.50)/.36)); v=ind2(kl((t-S2)/.22))
    if t<S2+.26:
        rk=.04*math.sin(t*6); B=lag(); x=ln(1500,560,g)+1500*v; y=1080+14*math.sin(t*3.3); gr=.10*daemp(t-o('haand',3),2.6,5); snor(B,x-60,-60,x,y-300,7.); tegn(B,haand(),x,y,1.02*(1+.06*g),th=-.18+gr,rul=rk+gr,t=t,lys=L,vind=1.4); skygge(I,B[...,3],46,76,28,.42); over(I,B); a.tegn(I,t,L,dx=-1400*v); b.tegn(I,t,L,dx=1400*v)
    if t>S2:
        U=_udflag(); T=[53.62,53.93,54.24]; st=lambda i:(lambda x,y,sk,z:(x,(y-1500*(1-ind2(z)) if z<1 else y+24*daemp(t-T[i],4,8)),sk,z))(UD[i][0],UD[i][1],UD[i][2],(t-(T[i]-.18))/.18); [reb(I,st(i)[0],-60,st(i)[0],st(i)[1]-150*st(i)[2],6.) for i in (1,2,0) if st(i)[3]>0]
        q=(t-S2)/.2; c.tegn(I,t,L,dy=-700*(1-ud3(q)) if q<1 else 0,sving=.1*daemp(t-S2-.2,2,3)); e.tegn(I,t,L,dy=-900*(1-ud3(q)) if q<1 else 0,sving=.1*daemp(t-S2-.2,2,3)); 
        for i in (1,2,0):
            x,y,sk,n,f=UD[i]; F=(hjerte,plus,boble)[i](); z=(t-(T[i]-.18))/.18
            if z<=0: continue
            yy=y-1500*(1-ind2(z)) if z<1 else y+24*daemp(t-T[i],4,8); B=lag(); pu=1+.07*slagpuls(t); tegn(B,F,x,yy,sk*pu,th=.28*math.sin(t*1.7+i*2),rul=.05*math.sin(t*2.3+i),t=t,lys=L,vind=1.2); skygge(I,B[...,3],36,60,22,.42); over(I,B)
            if i==0: hz=kl((t-54.40)/.10); I=hullet(I,x,yy-6,.62*tilb(hz)*sk*pu,lm) if hz>0 else I; knald(I,t,54.40,x,yy,90,1.35,seed=77,ns=5,lys=L); slagglimt(I,t,54.40,x,yy)
            r=U[i]; r.y=yy+(196 if i==0 else 150)*sk/(1.02 if i==0 else .72)*(1. if i==0 else 1.); 
            for f_,xx,_t in zip(r.F,r.X,r.T): f_.tegn(I,x,r.y,t,T[i]-.05,L,vind=.8,fald=False)
        pind(I,t,54.40,560,830,1,lys=L,op=.13,ned=.10)
    return ryst(I,k)
__all__=[n for n in dir() if not n.startswith('__')]

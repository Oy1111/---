"""Scene 9-17: papegoejen, Kiko, Shakiras skoert, Hadida/Gerica, kufferten, huset og omkvaedet med de tre portraetter."""
from scA import *
RED='#e4002b'
@functools.lru_cache(120)
def navneskilt(navn,trin=12,w=780):
    """det spanske 'HELLO my name is'-klistermaerke; navnet bliver skrevet med tusch (trin 0-12)"""
    h=520; fs=210
    while bred(navn,'permanent-marker-400',fs)>w-110: fs-=4
    def f(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(3,3,w-6,h-6),54,54,pn('#fbf8f1')); c.drawRoundRect(skia.Rect.MakeXYWH(16,16,w-32,h-32),44,44,pn(RED)); skriv(c,'HOLA',w/2,122,'inter-900',116,pn((1,1,1)),0,6); skriv(c,'mi nombre es',w/2,172,'inter-600',46,pn((1,1,1)),0,1); c.drawRect(skia.Rect.MakeXYWH(16,196,w-32,250),pn('#fbf8f1')); c.save(); b=bred(navn,'permanent-marker-400',fs); c.clipRect(skia.Rect.MakeXYWH(0,190,w/2-b/2-10+(b+24)*trin/12,262)); c.translate(w/2,0); c.rotate(-2.2); skriv(c,navn,0,322+fs*.34,'permanent-marker-400',fs,pn('#15131c'),0); c.restore()
    return Sprite(lav(w,h,f,1.2),w)
def plys(L): return np.array(L['sc'],f32)*.45+np.array(L['am'],f32)*.75
def reb(I,x0,y0,x1,y1,b=6.): B=lag(); snor(B,x0,y0,x1,y1,b); over(I,B); return I
# ---------- 9: Hun siger ¿como te llamas?
@mem(1)
def _s9(): return Raekke([('Hun',o('como',0)),('siger',o('como',1))],150,('pink','blaa'),fs=190,seed=3),Raekke([('¿como',o('como',2)),('te',o('como',3)),('llamas?',o('como',4))],366,('orange','roed','groen'),fs=170,seed=8),Haeng(papegoeje(),540,1020,1.10,L=1300,vug=.03,th=-.12,slag=[(12.78,.8)])
@scene(12.66,lyn,.22,styrke=1.5)
def s9(t):
    a,b,h=_s9(); I,k,L=rum(t,12+4*(t-12.6),9,ryk=[(o('como',2),.5)]); hop=sum(math.exp(-(t-o('como',i))*9) for i in range(5) if t>=o('como',i)); h.tegn(I,t,L,dy=(1-ud3((t-12.60)/.3))*-600-30*min(1,hop),drul=-.09*min(1,hop)); a.tegn(I,t,L); b.tegn(I,t,L); return ryst(I,k)
# ---------- 10: siger si, Kiko Harerra
@mem(1)
def _s10(): return Raekke([('siger',o('kiko',0)),('si',o('kiko',1))],160,('lilla','groen'),fs=210,seed=2)
def _skrevet(t,t0,d): return int(round(12*kl((t-t0)/d)))
@scene(13.92,slag,.26,m=.4,side=1)
def s10(t):
    a=_s10(); T=o('kiko',2); I,k,L=rum(t,52+3*(t-13.8),8,ryk=[(T,.6),(o('kiko',3),.8)]); m=plys(L); sw=.055*math.sin((t-13.8)*3.4)*math.exp(-(t-13.8)*.5)+.012*math.sin(t*2); 
    for i,(n,q,y) in enumerate((('KIKO',T,770),('HARERRA',o('kiko',3),1262))):
        u=(t-(q-.26))/.24; dy=-1500*(1-ud3(u)) if u<1 else 0; r=sw*(1 if i else -1)+(.03 if i else -.035); s=navneskilt(n,_skrevet(t,q-.02,.24)); y=y+dy+7*slagpuls(t)
        for d in (-250,250): reb(I,540+d*math.cos(r),y-215+d*math.sin(r),540+d*1.02,y-1400 if i==0 else y-300,5.)
        s.skyg(I,540+22,y+40,1.08,r,.40,24); s.tegn(I,540,y,1.08,r,1,1,1,m)
    a.tegn(I,t,L); return ryst(I,k)
# ---------- 11: Ai, ai, hun vil vaere min Shakira
@_c
def guldmoent(b=74):
    def f(c):
        c.drawCircle(b/2,b/2,b/2-1,pn('#a86a08')); c.drawCircle(b/2,b/2-1,b/2-3,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,0),(b,b)],[skia.Color(255,236,150),skia.Color(236,168,30),skia.Color(255,214,92)]))); c.drawCircle(b/2,b/2,b/2-11,sti_streg('#b87a10',3))
    return Sprite(lav(b,b,f,1.5),b)
def sti_streg(f,b): p=pn(f); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(b); return p
@mem(1)
def _s11(): return Raekke([('Ai',o('shak',0)),('ai',o('shak',1))],150,('roed','orange'),fs=220,seed=5),Raekke([('hun',o('shak',2)),('vil',o('shak',3)),('være',o('shak',4))],390,('blaa','groen','lilla'),fs=170,seed=2),Raekke([('min',o('shak',5)),('Shakira',o('shak',6))],1372,('tyrk','pink'),fs=200,seed=7)
def hofte(t):
    """hoften slaar ud til hver sin side paa slaget -> (udslag -1..1, fart)"""
    f=lambda q:(lambda n,u:(1 if n%2 else -1)*(-1+2*eio(kl((u+.16)/.32))))(math.floor((q-D0)/SLAG+.5),((q-D0)/SLAG+.5)%1-.5); return f(t),(f(t+.02)-f(t-.02))/.04
@scene(15.50,riv,.30)
def s11(t):
    a,b,c=_s11(); I,k,L=rum(t,92+3.5*(t-15.5),8,ryk=[(o('shak',6),.7)]); u,v=hofte(t); x=540+62*u; rul=.17*u; F=skoert(); y=975-22*abs(v)*.02; B=lag()
    for d in (-1,1): snor(B,540+d*150,-60,x+d*150,y-300,7.)
    tegn(B,F,x,y,1.10,th=.42*u,rul=rul,t=t,lys=L,vind=1.6,inerti=-.10*v); skygge(I,B[...,3],46,70,28,.42); over(I,B); m=plys(L)*1.15; co,si=math.cos(rul),math.sin(rul); G=guldmoent()
    for r_ in range(3):                                                          # tre raekker moenter i baeltet
        u2,_v=hofte(t-.045-.05*r_); n=9-r_%2
        for i in range(n):
            q=(i-(n-1)/2)*(372/(8)); X,Y=q*(1+.10*r_),-262+66*r_; fl=.5+.5*abs(math.sin(t*9+i*1.7+r_)); X+=(u2-u)*46*(r_+1)*.6; G.tegn(I,x+(X*co-Y*si)*1.1,y+(X*si+Y*co)*1.1+abs(u2-u)*-14,1.05,rul*1.6,ln(.55,1,fl),1,1,m*(1+.8*fl**6))
    a.tegn(I,t,L); b.tegn(I,t,L); c.tegn(I,t,L); return ryst(I,k)
# ---------- 12: Hadida, Gerica?
NAVNE=('CAMILA','SOFIA','ANA','LUCIA','CARMEN','ELENA','MARIA','PALOMA')
@mem(1)
def _s12(): return Haeng(spoerg(),540,930,.90,L=1400,vug=.02,th=.2,slag=[(19.06,.9,40,-120),(19.38,-.9,40,-120)],brud=19.69,om=(20,-120),kraft=1.1)
@scene(17.98,flagvask,.38,farve='#d9661a',ret=-1,g=-9.)
def s12(t):
    h=_s12(); I,k,L=rum(t,132+3*(t-18),8,ryk=[(19.06,.8),(19.38,.9),(19.69,1.4)]); m=plys(L); h.tegn(I,t,L,dy=-900*(1-ud3((t-17.9)/.4)) if t<18.3 else 0); [pind(I,t,q,600,830,1 if q!=19.38 else -1,lys=L,op=.14,ned=.14) for q in (19.06,19.38,19.69)]; [slagglimt(I,t,q,600,830) for q in (19.06,19.38,19.69)]; knald(I,t,19.69,560,880,lys=L,seed=12)
    for i,(n,q,x,y,r) in enumerate((('HADIDA?',o('hadida',0),470,400,-.07),('GERICA?',o('hadida',1),610,1290,.06))):
        u=(t-(q-.10))/.24
        if u>0: 
            fx=math.sin(min(1,u)*pi/2) if u<1 else 1.; w=1+.10*daemp(t-q,3,6); s=navneskilt(n,_skrevet(t,q-.02,.28)); r=r+.05*daemp(t-q,1.6,3); s.skyg(I,x+20,y+36,.86*w,r,.4,22); s.tegn(I,x,y,.86*w,r,max(.03,fx),1,1,m)
    r_=np.random.default_rng(4); tb=t-19.69
    if tb>0:
        for i,n in enumerate(NAVNE):
            g=r_.uniform(0,6.28); v=r_.uniform(700,1500); x,y=560+math.cos(g)*v*tb,900+math.sin(g)*v*tb*1.1-500*tb+1500*tb*tb; navneskilt(n,12).tegn(I,x,y,r_.uniform(.26,.42)*(1+1.2*tb),r_.uniform(-.6,.6)+tb*r_.uniform(-7,7),math.cos(tb*r_.uniform(4,10)),1,1,m)
    return ryst(I,k)
def pil(c,x,y,b,f):
    p=pn(f); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(b*.20); p.setStrokeCap(skia.Paint.kRound_Cap); c.drawLine(x,y,x+b,y,p); c.drawLine(x+b*.62,y-b*.34,x+b,y,p); c.drawLine(x+b*.62,y+b*.34,x+b,y,p)
# ---------- 13: AAh mami, hvor skal du hen lige nu?
@_c
def bagagemaerke():
    def f(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(2,2,196,416),18,18,pn('#fbfaf5')); c.drawCircle(100,34,13,pn('#8a7a66')); c.drawRect(skia.Rect.MakeXYWH(2,66,196,86),pn('#1a2fa0')); logo(c,'sas',100,109,132,skygge=None,farve='#ffffff'); skriv(c,'CPH',100,232,'inter-900',76,pn('#15131c'),0); skriv(c,'???',128,312,'inter-900',62,pn('#e4002b'),0); pil(c,20,290,44,'#e4002b'); r=np.random.default_rng(1); x=22
        while x<176: w=int(r.choice([3,4,7])); c.drawRect(skia.Rect.MakeXYWH(x,338,w,58),pn('#15131c')); x+=w+int(r.choice([3,5,6]))
    return Sprite(lav(200,420,f,1.3),200)
def paa_jorden(I,k,T,U0=.60,v0=.80,v1=2.9,styrke=1.,y0=0.,y1=H,slor_=0.,bl=.72,ud=.62):
    """T (gennemlysning, BHxBWx3) lagt fladt paa brostenene foran kameraet, nederste raekke naermest: flagenes skygge med farven fra papiret, og solen gennem bogstaverne. bl og ud = hvor meget perspektivet bliver rettet ud, saa ordene langt vaek stadig kan laeses"""
    q=4; X,Y=np.meshgrid((np.arange(BW//q)+.5)*q/SK,(np.arange(BH//q)+.5)*q/SK); az,el=k.straale(X,Y); d=k.h/np.tan(np.clip(-el,.03,1.5)); r=az-math.radians(k.az); u,v=d*np.sin(r),np.maximum(d*np.cos(r),.05); li=(v-v0)/(v1-v0); re_=(1/v0-1/v)/(1/v0-1/v1); e=li*(1-bl)+re_*bl; U=U0*(v/v0)**ud; ux=((u/U+1)/2*W*SK).astype(f32); vy=((y1-e*(y1-y0))*SK).astype(f32); vy[el>-.05]=-99; ux,vy=[cv2.resize(z,(BW,BH),interpolation=cv2.INTER_LINEAR) for z in (ux,vy)]
    if slor_>0: T=hslor(T,slor_*SK)
    S=cv2.remap(T,ux,vy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(1,1,1)); return I*(1-styrke+styrke*S)
SKYL=dict(sc=(.62,.60,.56),am=(.10,.11,.15),bag=1.)
@mem(1)
def _s13(): return Raekke([('Åh',o('aah',0)),('mami',o('aah',1))],70,('groen','pink'),fs=300,seed=6,haeng=0),Raekke([('hvor',o('aah',2)),('skal',o('aah',3))],470,('lilla','roed'),fs=280,seed=3,haeng=0),Raekke([('du',o('aah',4)),('hen',o('aah',5))],850,('blaa','orange'),fs=300,seed=8,haeng=0),Raekke([('lige',o('aah',6)),('nu?',o('aah',7)-.05)],1260,('roed','tyrk'),fs=300,seed=2,haeng=0)
@scene(19.98,konfetti,.42)
def s13(t):
    T_=[o('aah',i) for i in (0,2,5,7)]; xs=[(19.7,-700),(20.3,300),(21.0,430),(21.6,600),(22.2,730),(22.5,760)]; ly=(1,0,0); k=Kamera(114+5*(t-19.9)+.3*vifte(t,1),-26.5,45,-2.5+1.3*(t-19.9)); L=lys_paa(k,lystid(t)); g=lystid(t)[1]; I=gaard(k,(1-g*.0,0,0),1.0)*np.array([1.,1-.13*g,1-.34*g],f32); jord(I,k,t,ly,1.); T=np.ones((BH,BW,3),f32); [r.tegn(T,t,SKYL,vind=1.4,glo=(1.38,1.33,1.18),fald=False) for r in _s13()]; Q=.30+.70*T; Q=np.where(T>1.02,T,Q*np.minimum(1,.10+T*1.05)); I=paa_jorden(I,k,Q.astype(f32),U0=.70,v0=1.26,v1=5.2,y0=50,y1=1600,slor_=1.2,bl=.80)
    x=float(np.interp(t,[q[0] for q in xs],[q[1] for q in xs])); d=.06; v=(float(np.interp(t+d,[q[0] for q in xs],[q[1] for q in xs]))-float(np.interp(t-d,[q[0] for q in xs],[q[1] for q in xs])))/(2*d); F=kuffert(); rul=.00022*v+.05*math.sin(t*5.2)+.10*sum(daemp(t-q,2.4,5) for q in T_ if t>q); y=318+20*math.sin(t*2.1); B=lag(); snor(B,x+math.sin(rul)*300,-60,x+math.sin(rul)*230,y-250,7.); tegn(B,F,x-math.sin(rul)*60,y+20,.70,th=.35+.25*math.sin(t*2.4),rul=rul,t=t,lys=L,vind=1.5,inerti=.0002*v); m=plys(L); s=bagagemaerke(); r=.25+rul*2.2+.10*math.sin(t*4); X,Y=x+110,y-70; s.tegn(B,X-math.sin(r)*90,Y+math.cos(r)*90,.56,r,.9+.1*math.sin(t*3),1,1,m); skygge(I,B[...,3],-90,420,34,.55); over(I,B); return I
# ---------- 14: vi kan bare blive herhjemme lige nu
@mem(1)
def _s14(): return Raekke([('Vi',o('blive',0)),('kan',o('blive',1)),('bare',o('blive',2))],140,('orange','blaa','roed'),fs=150,seed=4),Raekke([('blive',o('blive',3)),('blive',o('blive',4))],352,('groen','lilla'),fs=180,seed=1),Raekke([('herhjemme',o('blive',5))],1284,('pink',),fs=190,seed=9),Raekke([('lige',o('blive',6)),('nu',o('blive',7)-.07)],1478,('tyrk','orange'),fs=130,seed=5,bred=560,hoej=170)
@scene(22.52,svirp,.20,m=.4,dx=-1.)
def s14(t):
    a,b,c,d=_s14(); T=23.89; T1,T2=o('blive',3),o('blive',4); I,k,L=rum(t,206+3*(t-22.4),8,ryk=[(T1,1.),(T2,1.1),(T,1.7)])
    if t<T2+.45:                                                                # kufferten fra linjen foer: slaaet paa foerste "blive", slaaet vaek paa det andet
        q=max(0.,t-T2); z=max(0.,t-T1); rul=.05*math.sin(t*5.2)-(.16*daemp(z,2.2,4.6) if z>0 else 0)-7.*q; x=540-2700*q-(60*daemp(z,2.4,4.6) if z>0 else 0); y=900-900*q+2600*q*q; B=lag()
        if q==0: snor(B,540,-60,x,y-330,8.)
        tegn(B,kuffert(),x,y,.98,th=.30+.22*math.sin(t*2.2)+q*7,rul=rul,t=t,lys=L,vind=1.5,slag=[(z,170.,-20.,1.)] if z>0 else []); s=bagagemaerke(); r=.22+rul*1.6+.08*math.sin(t*4); X,Y=x+150,y-130; s.tegn(B,X-math.sin(r)*120,Y+math.cos(r)*120,.80,r,.9+.1*math.sin(t*3),1,1,plys(L)); skygge(I,B[...,3],46,70,26,.45); over(I,B)
    [pind(I,t,q,650,900,1,lys=L,op=.13,ned=.14) for q in (T1,T2)]; [slagglimt(I,t,q,660,900) for q in (T1,T2)]; knald(I,t,T2,600,900,70,.7,seed=41,ns=0,lys=L)
    u=(t-(T-.34))/.34; y=915+(-1700*(1-ind2(u)) if u<1 else 34*daemp(t-T,3.4,7)); w=1.+.0*(t); tr=math.exp(-(t-T)*9) if t>T else 0; B=lag(); [snor(B,540+q,-60,540+q,y-250,8.) for q in (-190,190)] if t<T else None; F=hus(); sk=.86; tegn(B,F,540,y,sk,th=.16*math.sin(t*1.6),rul=.03*daemp(t-T,2.6,5) if t>T else .04*math.sin(t*7),t=t,lys=L,vind=1.+2*(u<1),slag=[(t-T,q,300.,.8) for q in (-200.,0.,200.)] if t>T else []); skygge(I,B[...,3],46,76,30,.45); over(I,B)
    if t>T: knald(I,t,T,540,1262,150,.62,seed=22,ns=0,lys=L)
    a.tegn(I,t,L); b.tegn(I,t,L); c.tegn(I,t,L); d.tegn(I,t,L); return ryst(I,k)
# ---------- omkvaedet
STF=('#ffc91f','#ff2f8e','#27c24c','#ff7a1a')
@functools.lru_cache(30)
def stjerne(tekst,f):
    b=360
    def g(c):
        p=skia.Path(); n=15
        for i in range(2*n): r=(172 if i%2==0 else 132); a=pi*i/n; (p.moveTo if i==0 else p.lineTo)(b/2+math.sin(a)*r,b/2-math.cos(a)*r)
        p.close(); c.drawPath(p,pn('#fffaf0')); c.save(); c.translate(b/2,b/2); c.scale(.90,.90); c.translate(-b/2,-b/2); c.drawPath(p,pn(f)); c.restore(); skriv(c,tekst,b/2+5,b/2+58,FED,164,pn((.08,.05,.12),.35),0); skriv(c,tekst,b/2,b/2+52,FED,164,pn((1,1,1)),0)
    return Sprite(lav(b,b,g,1.2),b)
def stj(I,t,t0,x,y,tekst,f,k=1.,L=None,r=0.):
    u=t-t0
    if u<0: return
    q=ud3(u/.10)*(1+.38*math.exp(-u*11)*math.cos(u*32)); s=stjerne(tekst,f); rr=r+.16*daemp(u,2.2,4); s.skyg(I,x+14,y+24,k*q,rr,.4,18); s.tegn(I,x,y,k*q,rr,1,1,1,plys(L)*1.1)
AJA=('AJ','JA','JA','JA')
def bogst(I,t,L,H_,T0,dt=.03):
    """bogstaverne falder ned paa ordet: H_ = liste af Haeng"""
    for i,h in reversed(list(enumerate(H_))):
        u=(t-(T0+i*dt-.13))/.15; h.tegn(I,t,L,dy=(-1500*(1-ind2(kl(u)*1.) if u<1 else 0) if u<1 else 30*daemp(t-T0-i*dt-.02,4.,8)),drul=0.) if u>0 else None
def slagene(I,t,L,H_,AJ,sider,seed=0,k=.78,slik_='penge',n=170):
    for i,h in enumerate(H_):
        q=AJ+i*SLAG/2; x,y=h.x,h.y; pind(I,t,q,x+sider[i]*30,y-10,sider[i],lys=L,op=.12,ned=.13,sving=24); 
    for i,h in enumerate(H_):
        q=AJ+i*SLAG/2; x,y=h.x,h.y; slagglimt(I,t,q,x,y); knald(I,t,q,x,y,n,.85,seed=seed+i,slik_=slik_,ns=11,lys=L); stj(I,t,q+.05,x,y,AJA[i],STF[i],k,L,(-.12,.10,-.06,.12)[i])
@mem(1)
def _k1(): 
    A=o('aj1',0); return Raekke([('Mami',o('ri1',0))],132,('blaa',),fs=150,seed=3,bred=560,hoej=212),portraet('gilli'),[Haeng(ordform(b,f,400,f2=None),x,1372,.80,L=420,vug=.05,fase=i*1.3,th=(.25,.12,-.10,-.25)[i],snor_=False,brud=A+i*SLAG/2,om=(0,0),kraft=1.15) for i,(b,f,g,x) in enumerate((('R','#ff2f8e','#ffffff',165),('I','#ffc91f','#ffffff',372),('C','#27c24c','#ffffff',592),('A','#10b8c9','#ffffff',868)))]
@scene(24.93,zoomind,.25,m=.24,x=470,y=1010,z=5.)
def k1(t):
    a,p,H_=_k1(); A=o('aj1',0); I,k,L=rum(t,248+3*(t-24.8),8,ryk=[(o('ri1',1),.8)]+[(A+i*SLAG/2,1.) for i in range(4)]); p.vis(I,540,338,t,(o('ri1',0),o('ri1',1)+.10,o('ri1',1)+.36,o('ri1',1)+.52),L,sk=1.0,skyg=.35); a.tegn(I,t,L); m=float(plys(L).mean()); snoren(I,-60,1190,W+60,1206,26,6.,m)
    for h in H_: u=t-(h.brud or 9e9); reb(I,h.x,1214,h.x+(0 if u<0 else 30*math.sin(u*30)*math.exp(-u*5)),h.y-h.F.h*.4+20 if u<0 else ln(h.y-150,1240,min(1,u*7)),5.) if t>o('ri1',1) else None
    bogst(I,t,L,H_,o('ri1',1)); slagene(I,t,L,H_,A,(-1,-1,1,1),100); return ryst(I,k)
@mem(1)
def _k2():
    A=o('aj2',0); return portraet('kesi'),[Haeng(F,818,y,sk,L=y+500,vug=.02,fase=i,snor_=False,th=-.16+.08*i,brud=A+i*SLAG/2,kraft=1.1) for i,(F,y,sk) in enumerate(((ordform('BO','#ff7a1a',400),330,.78),(ordform('NI','#ff2f8e',400),660,.80),(ordform('TA','#27c24c',400),990,.84),(hjerte(),1310,.70)))]
@scene(27.50,svirp,.22,m=.4,dx=1.)
def k2(t):
    p,H_=_k2(); A=o('aj2',0); I,k,L=rum(t,292+3*(t-27.4),8,ryk=[(o('bo',0),.6),(27.65,.8)]+[(A+i*SLAG/2,1.) for i in range(4)]); p.vis(I,322,216,t,(27.55,27.88,28.18,28.30),L,sk=.98,skyg=.35)
    B=lag(); snor(B,818,-60,818,1100 if t<A+.6 else 60,6.) if t<A else None; over(I,B) if t<A else None
    for i,h in enumerate(H_):
        T=(27.49,27.65,27.85,28.02)[i]; u=(t-(T-.12))/.14; h.tegn(I,t,L,dx=900*(1-ind2(u)) if u<1 else -26*daemp(t-T,3.6,7)) if u>0 else None
    slagene(I,t,L,H_,A,(1,1,1,1),120,.74); return ryst(I,k)
@mem(1)
def _k3():
    A=o('aj3',0); return Raekke([('Mami',o('ni',0))],132,('roed',),fs=150,seed=5,bred=560,hoej=212),portraet('sivas'),[Haeng(ordform(b,f,400),x,y,.78,L=y+400,vug=.03,fase=i*2.,th=(.3,-.3,.3,-.3)[i],brud=A+i*SLAG/2,kraft=1.1) for i,(b,f,x,y) in enumerate((('N','#ff7a1a',158,560),('I','#27c24c',925,560),('T','#10b8c9',150,1190),('A','#ff2f8e',918,1190)))]
@scene(29.97,slag,.25,m=.4,side=-1)
def k3(t):
    a,p,H_=_k3(); A=o('aj3',0); I,k,L=rum(t,336+3*(t-29.8),8,ryk=[(o('ni',1),.8)]+[(A+i*SLAG/2,1.) for i in range(4)]); p.vis(I,540,352,t,(o('ni',0),o('ni',1)+.14,o('ni',1)+.44,o('ni',1)+.56),L,sk=1.0,skyg=.35); a.tegn(I,t,L); bogst(I,t,L,H_,o('ni',1),.05); slagene(I,t,L,H_,A,(-1,1,-1,1),140,.74); return ryst(I,k)
@mem(1)
def _k4(): return Raekke([('Mami',o('ri2',0))],140,('lilla',),fs=200,seed=1,bred=600),[Haeng(ordform(b,f,560,f2=None),x,y,1.0,L=y+500,vug=.02,fase=i,th=(.3,-.3,.3,-.3)[i]) for i,(b,f,g,x,y) in enumerate((('R','#ff2f8e','#ffffff',300,640),('I','#ffc91f','#ffffff',760,640),('C','#27c24c','#ffffff',300,1080),('A','#10b8c9','#ffffff',772,1080)))],Haeng(tommel(),540,880,1.12,L=1500,vug=.03,th=.2,slag=[(33.86,-.8,120,-60),(34.18,.8,-120,-40)],brud=34.49,om=(0,0),kraft=1.2),Raekke([('me',o('gus1',0)),('gusta',o('gus1',1))],1396,('blaa','pink'),fs=200,seed=4)
@scene(32.46,flagvask,.31,m=.35,farve='#6a1fd0',ret=1,g=10.)
def k4(t):
    a,H_,h,b=_k4(); G=33.10; q=max(0,t-33.13); I,k,L=rum(t,20+3*(t-32.3),8,ryk=[(o('ri2',1)-.04,1.),(33.32,.9),(33.86,.8),(34.18,.8),(34.49,1.4)])
    if t<33.55:
        for i,x in reversed(list(enumerate(H_))):
            T0=o('ri2',1)-.05+i*.035; u=(t-(T0-.13))/.15; sx=(-1 if i%2==0 else 1); x.tegn(I,t,L,dx=sx*q*q*9000,dy=(-1500*(1-ind2(u)) if u<1 else 30*daemp(t-T0,4.,8))-q*q*3000,drul=sx*q*3) if u>0 else None
    if t>33.07:
        u=(t-33.08)/.22; h.tegn(I,t,L,dy=1500*(1-ud3(u)) if u<1 else -30*daemp(t-33.3,3.6,6))
    if t<33.5: a.tegn(I,t,L,dy=-7000*q*q)
    if t>33.05: b.tegn(I,t,L,dy=700*(1-ud3((t-33.05)/.16)) if t<33.21 else 0)
    [pind(I,t,q,600+(80 if s>0 else -200),840,s,lys=L,op=.13,ned=.14) for q,s in ((33.86,1),(34.18,-1),(34.49,1))]; [slagglimt(I,t,q,x,840) for q,x in ((33.86,660),(34.18,420),(34.49,600))]; knald(I,t,34.49,560,870,lys=L,seed=31,farver=['#0866ff','#ffffff','#7ab0ff','#ff2f8e','#ffc91f']); return ryst(I,k)
__all__=[n for n in dir() if not n.startswith('__')]

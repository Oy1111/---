"""tingene fra sangen, tegnet i coverets streg"""
from linje import *
rng=np.random.default_rng
def flaske(c,x,y,s=1.,tekst=(),niv=0.,t=0.,rot=0.,lab=True,hals=True,neg=False,lh=(-300,-120)):
    b,v=(V,B) if neg else (B,V);c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=9/max(s,.35)**.55
    P=K([(-30,-640,1),(30,-640,1),(31,-606,1),(26,-600,1),(27,-455),(58,-398),(91,-330),(93,-200),(93,-26),(72,0),(-72,0),(-93,-26),(-93,-200),(-91,-330),(-58,-398),(-27,-455),(-26,-600,1),(-31,-606,1)]);flade(c,P,b,v,w)
    if niv>0: c.save();c.clipPath(P,doAntiAlias=True);yy=-590*niv;c.drawPath(poly([(X,yy+math.sin(X*.05+t*8)*4) for X in range(-100,101,10)]+[(100,10),(-100,10)]),mal(R));c.restore()
    if hals: c.drawPath(K([(-27,-560,1),(27,-572,1),(27,-500,1),(-27,-486,1)]),mal(v))
    if lab:
        c.drawPath(K([(-92,lh[0]+4,1),(0,lh[0]+13),(92,lh[0]+4,1),(92,lh[1],1),(0,lh[1]+10),(-92,lh[1],1)]),mal(v))
        for o,yy,z in tekst: skr(c,o,0,yy,z,b)
    penst(c,[(72,-330),(78,-220),(76,-60)],6,v,.4,.4) if not lab else penst(c,[(66,-372),(77,-338),(79,-318)],6,v,.4,.4);c.restore()
def glas(c,x,y,s=1.,niv=.55,t=0.,rot=0.,vip=0.,neg=False):
    b,v=(V,B) if neg else (B,V);c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=8/max(s,.35)**.55
    linje(c,[(0,-150),(0,-14)],15,v);c.drawPath(kr(0,-10,62,11),mal(v));P=K([(-70,-330,1),(70,-330,1),(80,-262),(52,-176),(0,-150),(-52,-176),(-80,-262)]);flade(c,P,b,v,w)
    if niv>0:
        yy=mix(-152,-322,niv);c.save();c.clipPath(P,doAntiAlias=True);q=[(X,yy+X*math.tan(math.radians(-rot))*.8+math.sin(X*.07+t*9)*(3+vip)) for X in range(-90,91,8)];c.drawPath(poly(q+[(95,-120),(-95,-120)]),mal(R));c.restore();c.drawPath(P,mal(v,w*.9))
    c.drawPath(kr(0,-330,70,11),mal(b));c.drawPath(kr(0,-330,70,11),mal(v,w*.75));penst(c,[(-58,-300),(-64,-258),(-48,-206)],7,v,.4,.4);c.restore()
def prop(c,x,y,s=1.,rot=0.,neg=False):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);P=K([(-34,-60,1),(34,-60,1),(30,60,1),(-30,60,1)]);flade(c,P,V,B,7);r=rng(3)
    for _ in range(16): a,b=r.uniform(-26,26),r.uniform(-48,50);c.drawPath(kr(a,b,r.uniform(2.5,5.5),r.uniform(2,4)),mal(B))
    c.restore()
def praest(c,x,y,s=1.,op=0.,dyb=0.,dr=0.,t=0.):
    """vingeproptraekkeren som praest: ringen er hovedet med glorie, armene gaar op (op 0-1), naar spiralen skrues ned (dyb 0-1)"""
    c.save();c.translate(x,y);c.scale(s,s)
    for i in range(12):                                                             # glorie
        a=i*math.pi/6+t*.4;penst(c,[(math.cos(a)*92,-452+math.sin(a)*92),(math.cos(a)*(124+14*(i%2)),-452+math.sin(a)*(124+14*(i%2)))],10,V,.1,.6)
    for k in range(9):                                                              # spiralen
        yy=-190+dyb*150+k*24;a=math.sin(dr*6.283+k*2.1)
        penst(c,[(-26*math.cos(dr*6.283),yy),(26*math.cos(dr*6.283),yy+14)],10,V,.2,.2)
    linje(c,[(0,-205+dyb*150),(0,20+dyb*150)],5)
    for sg in(-1,1):                                                                # armene
        a=math.radians(mix(14,152,op));px,py=sg*36,-268;ex,ey=px+sg*math.sin(a)*236,py+math.cos(a)*236
        P=K([(px-sg*18,py-14),(px+sg*4,py-26),(mix(px,ex,.55)+sg*math.cos(a)*22,mix(py,ey,.55)-math.sin(a)*22),(ex+sg*math.cos(a)*13,ey-math.sin(a)*13),(ex+sg*math.sin(a)*22,ey+math.cos(a)*22),(ex-sg*math.cos(a)*13,ey+math.sin(a)*13),(mix(px,ex,.5)-sg*math.cos(a)*24,mix(py,ey,.5)+math.sin(a)*24),(px-sg*6,py+24)]);flade(c,P,B,V,8);c.drawPath(kr(ex,ey,8),mal(V))
    P=K([(-40,-320,1),(40,-320,1),(46,-250),(38,-206,1),(54,-120),(60,0,1),(-60,0,1),(-54,-120),(-38,-206,1),(-46,-250)]);flade(c,P,B,V,9)
    linje(c,[(0,-286),(0,-214)],12);linje(c,[(-20,-264),(20,-264)],12)                # korset paa brystet
    linje(c,[(-22,-180),(-28,-20)],6);linje(c,[(22,-180),(28,-20)],6)
    flade(c,K([(-16,-392),(16,-392),(18,-320,1),(-18,-320,1)]),B,V,8);flade(c,kr(0,-452,62),B,V,10);c.drawPath(kr(0,-452,34),mal(B));c.drawPath(kr(0,-452,34),mal(V,9));c.restore()
def rose(c,x,y,s=1.,rot=0.,stilk=True,neg=False,fald=0.):
    v,b=(B,V) if neg else (V,B);c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if stilk:
        linje(c,[(0,40),(8,130),(-6,220),(4,300)],19,b);linje(c,[(0,40),(8,130),(-6,220),(4,300)],10,v)
        for sg,yy in((1,118),(-1,190)):
            P=K([(sg*4,yy,1),(sg*34,yy-34),(sg*84,yy-36),(sg*104,yy-14,1),(sg*70,yy+12),(sg*28,yy+14)]);flade(c,P,v,b,5);penst(c,[(sg*6,yy),(sg*50,yy-14),(sg*96,yy-14)],5,b,.1,.4)
        for q in(80,160,250): penst(c,[(6,q),(22,q-9)],8,v,0,.9)
        for a in(-40,0,40): penst(c,[(0,44),(a,66)],15,v,.1,.6)
    r=rng(7);c.drawPath(kr(0,0,72),mal(b))
    for i in range(6):
        a=i*1.047+.3;P=K([(math.cos(a-.62)*30,math.sin(a-.62)*30),(math.cos(a-.55)*66,math.sin(a-.55)*64),(math.cos(a)*76,math.sin(a)*72),(math.cos(a+.55)*66,math.sin(a+.55)*64),(math.cos(a+.62)*30,math.sin(a+.62)*30)]);flade(c,P,R,b,4)
    for i in range(4):
        a=i*1.57+.9;P=K([(math.cos(a-.8)*12,math.sin(a-.8)*12),(math.cos(a-.6)*43,math.sin(a-.6)*42),(math.cos(a)*49,math.sin(a)*47),(math.cos(a+.6)*43,math.sin(a+.6)*42),(math.cos(a+.8)*12,math.sin(a+.8)*12)]);flade(c,P,R,b,4)
    q=[(math.cos(u)*(3+u*2.7),math.sin(u)*(3+u*2.6)) for u in np.linspace(0,8.6,40)];c.drawPath(kr(0,0,26),mal(R));penst(c,np.array(q),5,b,.05,.2,ra=True);c.restore()
def blad_(c,x,y,s,rot): c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);flade(c,[(-34,0),(-14,-20),(22,-17),(38,2),(18,18),(-16,17)],R,B,4);penst(c,[(-24,0),(6,-4),(30,2)],4,B);c.restore()
def pille(c,x,y,s=1.,rot=0.,tekst='SANDHED',neg=False):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=9/max(s,.35)**.5;P=ka(-150,-64,150,64,64);c.drawPath(P,mal(B,2*w+12));flade(c,P,B,V,w);c.save();c.clipRect(skia.Rect.MakeLTRB(-170,-90,6,90));c.drawPath(P,mal(V));c.restore()
    if tekst: skr(c,tekst,-70,14,43,B,'londrina-solid-900',m=.02);skr(c,'500 mg',76,14,40,V,'londrina-solid-900')
    penst(c,[(-118,-40),(-60,-51),(-14,-50)],6,B,.3,.5);penst(c,[(24,-46),(80,-46),(118,-28)],7,V,.4,.4);c.restore()
def flamme(c,x,y,h,b,t,seed=0,inde=True,neg=False,col=None):
    v,k=(B,V) if neg else (V,B);r=rng(seed);f=r.uniform(0,6.28,6)
    def P(q,h,b,yy):
        L=[];Rr=[]
        for u in np.linspace(0,1,11):
            w=b*.5*max(0.,math.sin(math.pi*(.20+.80*u)))**1.15;sv=math.sin(u*4.2-t*9+f[0]+q)*b*.17*u+math.sin(u*8-t*14+f[1])*b*.07*u;Y=yy-h*u*(1+.07*math.sin(t*11+f[2]))
            L.append((x+sv-w*(1+.18*math.sin(u*9-t*12+f[3])),Y));Rr.append((x+sv+w*(1+.18*math.sin(u*9-t*13+f[4])),Y))
        return K(L+Rr[::-1],True,5)
    c.drawPath(P(0,h,b,y),mal(k,14));c.drawPath(P(0,h,b,y),mal(col or v))
    if inde: c.drawPath(P(.5,h*.62,b*.58,y-h*.02),mal(k));c.drawPath(P(1.,h*.34,b*.3,y-h*.02),mal(v))
def draabe(c,x,y,r,vink=0.,col=R,l=1.7,kant=None):
    c.save();c.translate(x,y);c.rotate(vink);P=K([(0,-r*l,1),(r*.55,-r*.55),(r*.92,r*.1),(r*.6,r*.78),(0,r),(-r*.6,r*.78),(-r*.92,r*.1),(-r*.55,-r*.55)])
    if kant is not None: c.drawPath(P,mal(kant,10))
    c.drawPath(P,mal(col));c.restore()
def splash(c,x,y,u,n=11,r=230,col=V,seed=0,op=1.,st=1.,kant=None):
    """draaber, der slynges ud og falder; u = 0-1"""
    if not 0<u<1: return
    q=rng(seed)
    for i in range(n):
        a=mix(-math.pi*.95,-math.pi*.05,(i+q.uniform(.2,.8))/n);v=q.uniform(.55,1.15)*r;px=x+math.cos(a)*v*u*1.5;py=y+math.sin(a)*v*1.7*u*op+980*u*u*.62*(r/230);vx,vy=math.cos(a)*1.5,math.sin(a)*1.7*op+2*980/230*u*.62;draabe(c,px,py,q.uniform(9,24)*st*(1-u*.45),math.degrees(math.atan2(vy,vx))-90,col,1.9,kant)
def straale(c,x0,y0,x1,y1,b0,b1,t,col=R,bue=0.,kant=True):
    """vinstraale fra (x0,y0) til (x1,y1)"""
    n=22;u=np.linspace(0,1,n);X=x0+(x1-x0)*u**(.55 if bue else 1.);Y=y0+(y1-y0)*u;w=(b0+(b1-b0)*u)*(1+.10*np.sin(u*17-t*26)+.06*np.sin(u*31-t*41))/2;X=X+np.sin(u*9-t*17)*b1*.10
    P=poly(list(zip(X-w,Y))+list(zip((X+w)[::-1],Y[::-1])))
    if kant: c.drawPath(P,mal(V if kant is True else kant,13))
    c.drawPath(P,mal(col));q=np.stack([X-w*.45,Y],1);k=int(n*((t*1.9)%1));q=np.roll(q,0,0)[max(0,k-7):k+1]
    if len(q)>3: penst(c,q,max(5,b1*.10),V if kant is True else B,.4,.4,ra=True)
def boble(c,x,y,b,h,hx,hy,seed=0,fyld=V,kant=B,w=9):
    r=rng(seed);P=K([(x+math.cos(a)*b/2*r.uniform(.97,1.04),y+math.sin(a)*h/2*r.uniform(.96,1.04)) for a in np.arange(0,6.28,.52)]);a=math.atan2(hy-y,hx-x);nx,ny_=-math.sin(a),math.cos(a);m=min(b,h)*.13;bx,by=x+math.cos(a)*b*.36,y+math.sin(a)*h*.36
    T=K([(bx+nx*m,by+ny_*m,1),(mix(bx,hx,.6)+nx*m*.35,mix(by,hy,.6)+ny_*m*.35),(hx,hy,1),(mix(bx,hx,.55)-nx*m*.6,mix(by,hy,.55)-ny_*m*.6),(bx-nx*m,by-ny_*m,1)])
    for p in(P,T): c.drawPath(p,mal(kant,2*w))
    for p in(P,T): c.drawPath(p,mal(fyld))
def straaler(c,x,y,r0,r1,n,t=0.,w=16,col=V,dr=0.,hop=.12):
    for i in range(n):
        a=dr+i*6.2832/n;q=1+hop*math.sin(i*2.4+t*9);penst(c,[(x+math.cos(a)*r0,y+math.sin(a)*r0),(x+math.cos(a)*r1*q,y+math.sin(a)*r1*q)],w,col,.15,.75)
def fart(c,x,y,r0,r1,n,seed=0,w=9,col=V):
    r=rng(seed)
    for i in range(n): a=r.uniform(0,6.28);k=r.uniform(.85,1.2);penst(c,[(x+math.cos(a)*r0*k,y+math.sin(a)*r0*k),(x+math.cos(a)*r1*k,y+math.sin(a)*r1*k)],w*r.uniform(.6,1.4),col,.7,.1)
def lys(c,x,y,s,t,neg=False):
    """stearinlys i en tom flaske"""
    flaske(c,x,y,s,(),0,t,lab=True,hals=False,neg=neg);v,b=(B,V) if neg else (V,B);c.save();c.translate(x,y-640*s);c.scale(s,s);flade(c,K([(-19,6,1),(-19,-150,1),(19,-150,1),(19,6,1)]),v,b,5)
    for q,l in((-24,60),(22,95),(8,40)): linje(c,[(q,-8),(q+2,l-10)],13,v)
    c.restore();flamme(c,x,y-(640+150)*s,120*s,62*s,t,int(x)%97,True,neg)
# ---------------------------------------------------------------- manden fra coveret
from dele_former import HOVED,KROP
PH,PK,PIV=K(HOVED),K(KROP),(985,1075)
def hp(x,y,rot):
    a=math.radians(rot);dx,dy=x-PIV[0],y-PIV[1];return PIV[0]+dx*math.cos(a)-dy*math.sin(a),PIV[1]+dx*math.sin(a)+dy*math.cos(a)
def mand(c,x,y,s=.6,hrot=0.,rot=0.,sp=False,mund=0.,neg=False,niv=None,t=0.,foer=None,haar=False,kn=False,hoved=True,mf=None,rund=False):
    """coverets mand; (x,y) = nakken. hrot drejer hovedet bagover, mund 0-1 aabner det, niv = hvor fuld af vin han er (0-1)"""
    b,v=(V,B) if neg else (B,V);c.save();c.translate(x,y);c.rotate(rot);c.scale(-s if sp else s,s);c.translate(-PIV[0],-PIV[1])
    if foer: foer(c)
    i=INFO['krop'];c.drawImage(del_('krop',neg),i['x'],i['y'],SM)
    if hrot>12:                                                                      # strubens linje, naar hovedet er lagt tilbage
        a=hp(868,1186,hrot);N_=K([(a[0]+16,a[1]-6),(mix(a[0],905,.5)-2,mix(a[1],1236,.45)+8),(919,1240),(1010,1200),(1118,1118),(1130,1040),(1020,960)]);c.drawPath(N_,mal(v,24));c.drawPath(N_,mal(b));linje(c,[(925,1240),(1010,1217),(1090,1160),(1130,1106)],11,v)
    if niv is not None:
        yy=mix(3000,660 if hrot<12 else 760,niv);c.save();c.clipPath(PK,doAntiAlias=True);c.drawPath(poly([(X,yy+math.sin(X*.012+t*7)*14+math.sin(X*.03-t*9)*6) for X in range(700,1600,20)]+[(1600,3050),(700,3050)]),mal(R));c.restore()
        if hrot>12: c.drawPath(N_,mal(R if niv>.80 else b));linje(c,[(925,1240),(1010,1217),(1090,1160),(1130,1106)],11,v)
        c.drawImage(del_('krop','lin'),i['x'],i['y'],SM)
    if hoved:
        c.save();c.translate(*PIV);c.rotate(hrot);c.translate(-PIV[0],-PIV[1]);i=INFO['hoved'];c.drawImage(del_('hoved',neg),i['x'],i['y'],SM)
        if niv is not None and niv>.7:
            c.save();c.clipPath(PH,doAntiAlias=True);c.translate(*PIV);c.rotate(-hrot);c.translate(-PIV[0],-PIV[1]);yy=mix(3000,660 if hrot<12 else 700,niv);c.drawPath(poly([(X,yy+math.sin(X*.012+t*7)*12) for X in range(500,1700,20)]+[(1700,3050),(500,3050)]),mal(R));c.restore()
        if mund>0 and rund:                                                                  # en rigtig aaben mund: vin inde i, taender foroven
            m=mund;c.save();c.translate(788,1022);c.rotate(-14);r1,r2=62-6*m,8+58*m;P=K([(-r1,-r2*.35),(-r1*.45,-r2*.86),(r1*.35,-r2*.80),(r1,-r2*.20),(r1*.62,r2*.55),(-.05*r1,r2),(-r1*.72,r2*.62)]);c.drawPath(P,mal(v,22));c.drawPath(P,mal(R));c.save();c.clipPath(P,doAntiAlias=True)
            if m>.25: c.drawPath(K([(-90,-90,1),(90,-90,1),(90,-r2*.36,1),(20,-r2*.30),(-90,-r2*.42,1)]),mal(v))
            c.restore();c.restore()
        elif mund>0:
            m=mund;P=K([(712,962,1),(790,985-8*m),(868,1012),(812,1040+34*m),(752,1052+38*m,1),(700,1010)]);c.drawPath(P,mal(v,20));c.drawPath(P,mal(mf or (b if niv is None or niv<.7 else R)));c.save();c.clipPath(K([(640,930,1),(736,930,1),(752,1110,1),(640,1110,1)]));c.drawPath(P,mal(mf or b,20 if mf else None));c.restore()
            if niv is None and m>.45:                                                        # roedvinstungen
                G_=K([(876,1012),(842,1008+8*m),(806,1012+14*m),(786,1026+20*m),(800,1046+26*m),(842,1034+22*m)]);c.drawPath(G_,mal(B if mf else v,9));c.drawPath(G_,mal(R))
        if haar: haaret(c,v,b)
        c.restore()
    c.restore()
def haaret(c,v=V,b=B):
    P=K([(716,770),(770,668),(880,618),(1000,650),(1082,752),(1116,890),(1140,1040),(1206,1170),(1240,1290),(1165,1318),(1090,1278),(1035,1190),(1012,1060),(1000,960),(962,850),(868,772),(780,790),(722,850)]);flade(c,P,b,v,12)
    for p in([(870,650),(985,720),(1050,860),(1080,1020),(1140,1180),(1185,1280)],[(850,690),(950,752),(1015,880),(1040,1040),(1090,1170),(1120,1262)],[(900,640),(1025,700),(1085,840),(1108,980),(1165,1120)],[(800,720),(870,720),(945,790)],[(780,745),(740,790)]): penst(c,p,11,v,.3,.4)
    P=K([(742,1035,1),(760,1120),(800,1210),(846,1300),(872,1330),(905,1296),(950,1220),(985,1120),(940,1150),(868,1172),(800,1120)]);flade(c,P,b,v,11)
    for p in([(800,1165),(850,1270)],[(850,1190),(872,1300)],[(905,1180),(890,1280)]): penst(c,p,9,v,.3,.4)
def glorie(c,x,y,r,t,u=1.,ry=.3,col=V):
    if u<=0: return
    c.drawPath(kr(x,y,r*u,r*ry*u),mal(B,30));c.drawPath(kr(x,y,r*u,r*ry*u),mal(col,14))
def lampe(c,x,y,s,tnd=0.,t=0.):
    """coverets lampe som glorie: (x,y) = midt under skaermen"""
    c.save();c.translate(x,y);c.scale(s,s);linje(c,[(0,-170),(0,-1500)],8);P=K([(-78,-170,1),(78,-170,1),(168,0,1),(0,26),(-168,0,1)]);flade(c,P,B,V,9);flade(c,kr(0,-170,78,17),B,V,8)
    if tnd>0: c.drawPath(kr(0,2,164,27),mal(V))
    c.restore()
def gardin(c,x0,x1,y0,y1,t,seed=0,neg=False,fold=9,bund=True):
    """gardinet fra coveret: moerk flade med lange hvide streger"""
    v,b=(B,V) if neg else (V,B);r=rng(seed);n=fold*2;X=np.linspace(x0,x1,n+1);sv=lambda u:math.sin(u*2.2+t*2.6+seed)*10
    q=[(x0,y0)]+[(x1,y0)]+[(x1+sv(.3),mix(y0,y1,.5)),(x1+sv(1),y1)]+[(xx+sv(xx*.01),y1+(24 if i%2 else -6)) for i,xx in enumerate(X[::-1][1:-1])]+[(x0+sv(2),y1),(x0+sv(.6),mix(y0,y1,.5))];P=K([(a,d,1) if i<2 else (a,d) for i,(a,d) in enumerate(q)]);flade(c,P,b,v,9)
    for i in range(fold*3):
        xx=mix(x0,x1,(i+r.uniform(.15,.85))/(fold*3));a=r.uniform(-.05,.62);l=r.uniform(.22,.6);p=[(xx+sv(a+k*.5)+r.uniform(-4,4),mix(y0,y1,a+l*k)) for k in(0,.33,.66,1)];penst(c,[(u,kl(w,y0-20,y1-12)) for u,w in p],r.uniform(5,10),v,.35,.4)
def haand(c,x,y,s=1.,rot=0.,sp=False,neg=False,ting=None):
    """arm med haand, der griber om noget lodret (stilk eller mikrofon). (x,y) = grebet"""
    v,b=(B,V) if neg else (V,B);c.save();c.translate(x,y);c.rotate(rot);c.scale(-s if sp else s,s)
    A=K([(46,36),(120,92),(300,210),(520,330,1),(470,450,1),(250,330),(70,200),(8,120),(-14,60)]);flade(c,A,b,v,9);penst(c,[(150,138),(260,214),(360,270)],7,v,.4,.4)
    if ting: ting(c)
    for i in range(4):
        yy=-34+i*34;P=K([(-46,yy-15),(6,yy-19),(52,yy-8),(58,yy+8),(20,yy+16),(-40,yy+16),(-58,yy)]);flade(c,P,b,v,7)
    P=K([(66,-6),(34,-62),(8,-92),(-14,-88),(-12,-64),(10,-30),(34,10),(60,40)]);flade(c,P,b,v,7);c.restore()
def braedder(c,y0,y1,vx,vy,n=9,t=0.,w=7,col=V,spr=1500):
    """gulvbraedder i perspektiv mod (vx,vy)"""
    c.save();c.clipRect(skia.Rect.MakeLTRB(-400,y0,W+400,y1))
    for i in range(-n,n+1):
        xb=vx+i*spr/n;u=(y0-vy)/(y1-vy);penst(c,[(mix(vx,xb,u),y0),(xb,y1)],w,col,.02,.02,2)
    r=rng(2)
    for i in range(26):
        yy=mix(y0,y1,r.uniform(.03,1)**1.3);u=(yy-vy)/(y1-vy);k=r.integers(-n,n);xa=mix(vx,vx+(k+.5)*spr/n,u);l=(yy-vy)*.07;penst(c,[(xa-(xa-vx)*.05,yy-l),(xa+(xa-vx)*.05,yy+l)],4.5,col)
    c.restore()

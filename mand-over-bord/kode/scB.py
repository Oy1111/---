from film import *
ILD=((1.,.36,.05),.35,1.5); LUE=(1.,.52,.20)
MOERK=dict(kold=(.20,.44,.82))
# ---------- 8: taendstikken, den tænder i andet forsoeg
@mem(1)
def _f8():
    F=bordF(oy=500,ox=500,vaad=.75); Skrift(F,[[("JEG PRØVER'",o('jeg2'))],[("STIK'",o('jeg2',2)),('I',o('jeg2',3)),('DE',o('jeg2',4))],[('HOES',o('jeg2',5),ILD)]],y=115,b=940,maxs=330,mel=.16); return F
def _hoved(t):
    """taendstikkens hoved: to strøg op langs aesken, saa holder den stille"""
    a=eio(kl((t-13.78)/.20)); b=eio(kl((t-13.98)/.16)); c=eio(kl((t-14.15)/.15)); d=ud3(kl((t-14.30)/.45)); y=1690-430*a+430*b-470*c-10*d; x=640+30*(1-a)-0*b+ln(0,70,d)+10*math.sin(t*2.2)*d; return x,y+8*math.sin(t*2.9)*d,ln(36,20,d)
@scene(13.09,skyl,.80,m=.62,ret=-60,bred=820)
def s8(t):
    ild=kl((t-14.27)/.12); vok=ln(.45,1.,kl((t-14.5)/.32)); fl=1+.07*math.sin(t*47)+.05*math.sin(t*71+1); hx,hy,r=_hoved(t); g=max(puls(t,13.93,.05),puls(t,14.24,.07)); fx,fy=hx+30,hy-170*vok; B=Sc(t,kam(t,1.03+.04*kl((t-13.1)/2),540,960,-1.,5*puls(t,14.26,.08)),Lampe(ln(hx,fx,ild),ln(hy,fy,ild),h=ln(230,520*vok+160,ild),styrke=(3.6*vok*fl*ild+2.4*g)+.001,farve=LUE,fald=ln(2.4,1.75,vok*ild),**MOERK)); B.flade(_f8()); dx,_=rulx(t,8)
    B.saet('aeske',330+dx,1450,.98,-9); a=math.radians(r); L=350; B.saet('taendstik' if t<14.5 else 'taendstik',hx+math.cos(a)*L*1.0,hy+math.sin(a)*L*1.0,.94,r+180,34.); I=B.lys(); I=straaler(I,B,spray(t,13.90,hx,hy,26,(500,2000),.34,-60,60,3)+spray(t,14.20,hx,hy,60,(500,2900),.42,-70,75,5)); I=flamme(I,B,hx+6,hy+10,330*vok*ild*fl,14*math.sin(t*3),t,min(1,ild*1.2)); return I
# ---------- 9: taendstikkerne ligger i ske
@mem(1)
def _plaid():
    w,h=640,500; s=.7 if SK<.7 else 1.2
    def f(c):
        c.clear(skia.Color(38,62,92)); 
        for i in range(0,w,96): c.drawRect(skia.Rect.MakeXYWH(i,0,40,h),pn((.86,.82,.70),.42)); c.drawRect(skia.Rect.MakeXYWH(i+62,0,7,h),pn((.80,.16,.12),.75))
        for i in range(0,h,96): c.drawRect(skia.Rect.MakeXYWH(0,i,w,40),pn((.86,.82,.70),.42)); c.drawRect(skia.Rect.MakeXYWH(0,i+62,w,7),pn((.80,.16,.12),.75))
        for i in range(0,w,3): c.drawLine(i,0,i,h,pn((0,0,0),.07,1))
        c.drawRect(skia.Rect.MakeXYWH(0,0,w,46),pn((.88,.85,.76),.95)); c.drawLine(0,48,w,48,pn((0,0,0),.4,3))
    H_,W_=int(h*s),int(w*s); X,Y=np.meshgrid(np.arange(W_)/s,np.arange(H_)/s); z=.55*np.exp(-((Y-24)/26)**2)
    for i in range(7): z+=.34*np.exp(-((X-(74+i*82))/26)**2)
    return tegnting(w,h,f,s,40,(z+_glid(H_,W_,15*s,6,.05)).astype(f32),.5)
@mem(1)
def _pude():
    w,h=560,170; s=.7 if SK<.7 else 1.2; H_,W_=int(h*s),int(w*s); X,Y=np.meshgrid(np.linspace(-1,1,W_),np.linspace(-1,1,H_)); z=1.5*np.clip(1-np.abs(X)**6,0,1)**.5*np.clip(1-np.abs(Y)**3,0,1)**.5; return tegnting(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(3,3,w-6,h-6),46,46,pn((.93,.92,.89))),s,40,(z+_glid(H_,W_,13*s,7,.05)).astype(f32),.3)
@mem(1)
def _f9():
    F=bordF(oy=900,ox=120); Skrift(F,[[('DE',o('ske2')),("PRØVER'",o('ske2',1))],[('LIGGE',o('ske2',2)),('I',o('ske2',3)),('SKE',o('ske2',4),'guld')],[('MED',o('ske2',5)),('DE',o('ske2',6)),('HOES',o('ske2',7),'blod')]],y=110,b=940,maxs=260,mel=.18); return F
@scene(15.26,lyn,.28,farve=(1.6,.75,.25),styrke=1.9)
def s9(t):
    fl=1+.05*math.sin(t*41)+.04*math.sin(t*67+1); B=Sc(t,kam(t,1.02+.05*kl((t-15.3)/2.1),540,975,1.2),Lampe(900+10*math.sin(t*9),850,h=640,styrke=2.3*fl,farve=LUE,fald=1.7,kold=(.11,.23,.42))); B.flade(_f9()); dx,_=rulx(t,9); X0=500+dx; put=lambda i:4*math.sin(2*pi*t/(2*SLAG)+i*.5)
    B.saet('stage',890,905,.60*46/ting('stage').ppc,20); B.saet(stearin(),890,905,.62/stearin().s,0,60.); B.saet('aeskebund',X0,1330,1.42,0,ton=(.50,.43,.38)); B.saet(_pude(),X0,1010,1.0/(.7 if SK<.7 else 1.2),0); ti=[o('ske2')-.5,o('ske2')-.05,o('ske2',1),o('ske2',2),o('ske2',3)-.02,o('ske2',4)]; tb=o('ske2',7)-.30; tr=eio(kl((t-o('ske2',7)+.10)/.22))
    for i,t0 in enumerate(ti):
        xm=X0-215+i*(74-6*tr); f=lambda q,i=i,t0=t0,xm=xm:glid(q,t0-.10,.26,(xm+(300 if i%2 else -300),2250,-90+(40 if i%2 else -40)),(xm+put(i),1318,-90+.7*(i%3-1)),lambda k:tilb(k,.9))
        if t>t0-.10: B.ind('taendstik',f,sk=.86)
    if t>tb: f=lambda q:glid(q,tb,.42,(1330,1500,-140),(X0+216,1322,-90),lambda k:tilb(k,1.4)); B.ind('taendstik_b',f,sk=.86)
    td=o('ske2',5)-.10
    if t>td: B.ind(_plaid(),lambda q:glid(q,td,.30,(X0,2250,5),(X0+3,1580+5*math.sin(2*pi*q/(2*SLAG)),-.8),lambda k:tilb(k,.7)),sk=.98/(.7 if SK<.7 else 1.2),z=30)
    I=B.lys(); return flamme(I,B,890,902,215*fl,8*math.sin(t*3.1),t,1.,2)
# ---------- 10: en dansk stil med 12, som bliver revet
SV=.62 if SK<.7 else 1.
@mem(1)
def _ark():
    w,h=1010,1560; r=np.random.default_rng(8)
    def f(c):
        c.clear(skia.Color(244,241,230)); [c.drawLine(0,250+i*92,w,250+i*92,pn((.45,.62,.86),.55,3)) for i in range(15)]; c.drawLine(150,0,150,h,pn((.86,.30,.34),.7,4)); [c.drawCircle(62,y,21,pn((.16,.10,.06))) for y in (190,770,1350)]
        skriv(c,'DANSK STIL',190,96,'special-elite-400' if os.path.exists(os.path.join(HER,'ttf','special-elite-400.ttf')) else 'courier-prime-700',46,pn((.12,.12,.14)),-1); skriv(c,'9.B',870,96,'caveat-700',60,pn((.08,.14,.45)),-1); g=pn((.16,.32,.74),1.,7.5); g.setPathEffect(skia.DashPathEffect.Make([.1,16.],0)); g.setStrokeCap(skia.Paint.kRound_Cap); [skriv(c,q,x,y,'caveat-700',s_,g,-1) for q,x,y,s_ in (('De prøver',178,392,222),('stjæle min',178,576,206),('stil',184,836,340))]; T_=('Bordet sejler, og jeg','sejler med. Klokken er','tre, og ingen kan','længere finde land.','Min stil er min egen.')
        for i,q in enumerate(T_): skriv(c,q,185,1076+i*92,'caveat-700',84,pn((.08,.14,.45),.92),-1)
    H_,W_=int(h*SV),int(w*SV); X,Y=np.meshgrid(np.linspace(-1,1,W_),np.linspace(-1,1,H_)); return tegnting(w,h,f,SV,40,(.35*np.exp(-(Y/.02)**2)*.25+.8*np.clip(np.abs(X+.2*Y)-.8,0,1)**1.5+_glid(H_,W_,60*SV,4,.05)).astype(f32),.04)
@mem(1)
def _ink10():
    bl=lin((.05,.12,.46)); ro=lin((.82,.05,.07)); f='caveat-700'; return Blaek(1010,1560,SV,[('De prøver',o('stil2'),178,392,222,f,bl,.34),('stjæle min',o('stil2',2),178,576,206,f,bl,.52),('stil',o('stil2',4)-.09,184,836,340,f,bl,.10),('12',o('stil2',4)-.06,790,866,290,'permanent-marker-400',ro,.16,0,-9)])
@mem(1)
def _f10(): return bordF(oy=1500,ox=900)
@scene(17.46,daek,.32,T='aeske',sk=4.1,rot=(-7,5),fra=(.1,1.6),til=(-.1,-1.6))
def s10(t):
    B=Sc(t,kam(t,1.02+.04*kl((t-17.5)/1.2),540,960,-1.4,6*puls(t,o('stil2',4),.07)),lamp(t,x=560,y=800,styrke=1.55)); B.flade(_f10()); dx,_=rulx(t,9); T=_ark(); al=_ink10().paa(T.alb,t); k=kl((t-o('stil2',4)+.06)/.14)
    if k>0: m=lav(1010,1560,lambda c:(c.save(),c.translate(792,770),c.rotate(-12),c.drawArc(skia.Rect.MakeXYWH(-190,-158,380,300),-60,372*k,False,pn((1,1,1),1,13)),c.restore()),SV)[...,3:]; al=al*(1-m)+np.array(lin((.82,.05,.07)),f32)*m
    traek=6*math.sin(t*38)*kl((t-18.45)/.2); B.saet(medalb(T,al),540+dx+traek,960,1/SV,1.2); h=lambda q:glid(q,18.18,.30,(1600,1850,-60),(1105,1660,-50),ud3)
    B.ind(haand('ryg'),lambda q:(lambda a:(a[0]+traek*1.4,a[1],a[2]))(h(q)),sk=1.0,z=20); return B.lys()
# ---------- 11: juu
@mem(1)
def _f11():
    F=bordF(oy=200,ox=1400); plet(F,880,960,120,.3,5); Skrift(F,[[('LIGESOM',o('juu'),'emalje',.30)],[('STIK',o('juu',1)),('MIG',o('juu',2)),('DIN',o('juu',3))]],y=110,b=930,maxs=250,mel=.18); return F
@mem(1)
def _juu(): return Roegskrift('JUU',540,800,405,seed=1)
@scene(18.80,riv,.44,m=.30)
def s11(t):
    B=Sc(t,kam(t,1.02+.05*kl((t-18.7)/1.5),540,960,1.),lamp(t,x=600,y=1000,styrke=2.4)); B.flade(_f11()); dx,_=rulx(t,9); B.saet(cover(),222+dx*.3,1450,.80/cover().s,-11); B.saet('lighter',868+dx,1715,.52*60/ting('lighter').ppc,-18,lys=.42); B.saet('askebaeger',560+dx*.5,1330,1.0,8); k=ud3(kl((t-o('juu',1)+.05)/.5)); jx,jy,jr=ln(770,800,k),ln(1450,1500,k),ln(30,24,k)+1.5*math.sin(t*3); B.saet('joint',jx+dx*.5,jy,.66,jr+180,26.); a=math.radians(jr); ex,ey=jx+dx*.5-math.cos(a)*320,jy-math.sin(a)*320
    puf=.55+.45*math.sin(2*pi*t/(2*SLAG)); I=B.lys(); I=straaler(I,B,[(ex,ey,ex+1,ey,30,.35+.4*puf)],(1.,.28,.05),2.4); px,py=B.kam.til(ex,ey); I=slaeng(I,Roegsoejle(1).felt(t,px,py,1150,-96,(5,80),.42),(.46,.43,.40)); I=slaeng(I,_juu().felt(t,o('juu',4)),(.80,.76,.70)); return I
# ---------- 12: vin og booze
@mem(1)
def _f12():
    F=bordF(oy=1100,ox=1400); Skrift(F,[[('STIK',o('vin')),('MIG',o('vin',1)),('DIN',o('vin',2))],[('VIN',o('vin',3),'vin',.24)],[('OG',o('vin',4)),('DIN',o('vin',5)),('BOOZE',o('vin',6),'oel')]],y=105,b=940,maxs=420,mel=.13); return F
@mem(1)
def _pyt12(): return Pyt(_f12(),900,1020,(.40,.006,.018),.045,2,20,1.25,.7)
@scene(20.16,roeg,.50)
def s12(t):
    t0=o('vin',3); B=Sc(t,kam(t,1.02+.03*kl((t-20.2)/1.6),540,960,-1.,9*puls(t,t0+.03,.07)),lamp(t,x=520,y=1000,styrke=2.5)); F=_f12(); B.flade(F); dx,_=rulx(t,9); d=t-t0+.06; B.krog.append(_pyt12()(0 if d<=0 else 330*(1-math.exp(-d*3.4))+60*d)); a=kl((t-t0+.22)/.24)**2; n='vinglas0' if a<.18 else 'vinglas34' if a<.5 else 'vinglas66' if a<.88 else 'vinglas90'; s=fjed(t-t0-.02,5,9) if a>=1 else 0; B.saet(n,490+dx*.4,1010+0*s,.98,-6+ (3*(s-1) if a>=1 else 0),ton=(.62,.42,.42) if n!='vinglas90' else (.95,.72,.72))
    if t>o('vin',5)-.10: B.ind('jd',lambda q:(lambda u:(u[0]+rulx(q,8)[0],u[1],u[2]))(glid(q,o('vin',5)-.10,.34,(1750,1750,150),(600,1545,64),lambda k:tilb(k,.9))),sk=.98)
    I=B.lys(); L=spray(t,t0,930,1005,40,(200,1500),.34,0,62,7,(9,24),.010); return _draaber(I,B,L,(.42,.01,.02))
def _draaber(I,B,L,farve,st=1.):
    """dråber, der dækker (ikke lys)"""
    if not L: return I
    S=skia.Surface(BW,BH); c=S.getCanvas(); c.clear(0); c.scale(SK,SK)
    for x0,y0,x1,y1,b,a in L: p,q=B.kam.til(x0,y0),B.kam.til(x1,y1); c.drawLine(p[0],p[1],q[0],q[1],pn((1,1,1),kl(a*1.5),b*B.kam.z))
    m=S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3:].astype(f32)/255; return I*(1-m)+np.array(farve,f32)*st*m
# ---------- 13: bartender, krus
@mem(1)
def _f13():
    F=bordF(oy=200,ox=2300,navn='wood_table_worn',ton=(.62,.40,.30),kontrast=1.25,lys=.95,maal=1900); plet(F,760,1120,140,.4,6); plet(F,240,1650,130,.35,7); Skrift(F,[[('BARTENDER',o('krus'),'guld',.34)],[('STIK',o('krus',1)),('MIG',o('krus',2)),('ET',o('krus',3))],[('KRUS',o('krus',4),'oel')]],y=110,b=940,maxs=350,mel=.16); return F
@scene(21.84,flod,.50,ret=90)
def s13(t):
    t0=o('krus',4); B=Sc(t,kam(t,1.02+.04*kl((t-21.9)/1.5),540,960,.8,8*puls(t,t0,.08)),lamp(t,x=500,y=950,styrke=2.2)); B.flade(_f13()); dx,_=rulx(t,7); ding=[21.90,22.45,22.68]; p=max(puls(t,q,.05) for q in ding); B.saet('klokke',235+dx,1080,.72*(1-.035*p),3*math.sin(t*60)*p)
    B.ind(brik('tuborg',430),lambda q:glid(q,22.42,.34,(1500,1480,140),(620,1440,-10),lambda k:tilb(k,.8)),sk=1/(SK if SK>.7 else .7)); f=lambda q:glid(q,t0-.40,.42,(1650,1360,24),(650,1400,-8),lambda k:tilb(k,.6)); 
    if t>t0-.42: B.ind('krus',f,sk=1.03)
    I=B.lys(); 
    for q in ding:
        d=t-q
        if 0<d<.5:
            X,Y=np.meshgrid((np.arange(BW//2)+.5)*2/SK,(np.arange(BH//2)+.5)*2/SK); px,py=B.kam.til(235+dx,1080); R=np.hypot(X-px,Y-py); m=sum(np.exp(-((R-210-900*d+i*60)/7)**2)*(1-i*.3) for i in range(3))*(1-d/.5); I=I+cv2.resize(m.astype(f32),(BW,BH))[...,None]*np.array([.8,.55,.22],f32)*.5
    return _draaber(I,B,spray(t,t0,560,1300,30,(400,2200),.42,190,70,9,(6,16),.016)+spray(t,t0+.04,610,1230,18,(300,1500),.40,230,80,10,(8,20),.012),(.86,.78,.62))
# ---------- 14: sjus
@mem(1)
def _f14():
    F=bordF(oy=1300,ox=2300,navn='wood_table_worn',ton=(.62,.40,.30),kontrast=1.25,lys=.95,maal=1900); plet(F,820,880,130,.35,8); Skrift(F,[[('STIK',o('sjus')),('MIG',o('sjus',1)),('EN',o('sjus',2))],[('SJUS',o('sjus',3),'cola')]],y=120,b=940,maxs=470,mel=.15); F.sk[-1].o[-1]['fyld']=((.50,.13,.03),.05,.35); return F
@scene(23.43,svirp,.22,dx=0,dy=1)
def s14(t):
    t0=o('sjus',3); B=Sc(t,kam(t,1.02+.05*kl((t-23.4)/1.1),540,960,-.8,7*puls(t,t0,.07)),lamp(t,x=560,y=950,styrke=2.1)); B.flade(_f14()); f=lambda q:(lambda u:(u[0]+rulx(q,9)[0],u[1],u[2]))(glid(q,t0-.38,.40,(-700,1300,-120),(420,1330,12),lambda k:tilb(k,.7))); g=lambda q:(lambda u:(u[0]+rulx(q,9)[0],u[1],u[2]))(glid(q,23.52,.42,(1700,1500,140),(850,1370,14),lambda k:tilb(k,.8))); B.ind('cola',g,sk=1.02); B.ind('sjus',f,sk=1.18); I=B.lys(); return _draaber(I,B,spray(t,t0,470,1270,22,(300,1700),.36,-20,80,12,(5,12),.016),(.16,.04,.012))
# ---------- 15: gin og juice
@mem(1)
def _f15():
    F=bordF(oy=700,ox=3300,navn='wood_table_worn',ton=(.62,.40,.30),kontrast=1.25,lys=.95,maal=1900); Skrift(F,[[('STIK',o('gin')),('MIG',o('gin',1))],[('LIDT',o('gin',2)),('GIN',o('gin',3),'gin')],[('OG',o('gin',4)),('LIDT',o('gin',5)),('JUICE',o('gin',6),'juice')]],y=110,b=940,maxs=260,mel=.17); return F
@scene(24.53,drej,.30,ret=1,g=50)
def s15(t):
    a,b=o('gin',3),o('gin',6); B=Sc(t,kam(t,1.02+.04*kl((t-24.5)/1.7),540,960,.8,6*(puls(t,a,.07)+puls(t,b,.07))),lamp(t,x=540,y=1000,styrke=2.1)); B.flade(_f15()); dx=lambda q:rulx(q,8)[0]; k=eio(kl((t-b-.02)/.22)); B.ind('ginglas',lambda q:(lambda u:(u[0]+dx(q)*.6,u[1],u[2]))(glid(q,24.60,.40,(540,2350,-60),(545,1540,-150),lambda k:tilb(k,.7))),sk=.82)
    if k>0: B.saet('juiceglas',545+dx(t)*.6,1540,.82,-150,a=k)
    B.ind('gin',lambda q:(lambda u:(u[0]+dx(q),u[1],u[2]))(glid(q,a-.34,.38,(-600,1500,-80),(205,1260,-9),lambda k:tilb(k,.8))),sk=1.02); B.ind('caprisun',lambda q:(lambda u:(u[0]+dx(q),u[1],u[2]))(glid(q,b-.34,.38,(1700,1500,80),(845,1235,8),lambda k:tilb(k,.8))),sk=.86); I=B.lys(); return _draaber(I,B,spray(t,b,560,1480,26,(300,1800),.38,-90,90,14,(5,13),.016),(.90,.32,.02))

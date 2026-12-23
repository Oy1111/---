"""scenerne 10-17: de sagde noget, proptraekkeren, flaskerne, etiketten, Aah Gud, vrangen, scenen, sangen"""
from sA import *
def hovede(c,x,y,s,hrot=0.,sp=False,mund=0.,neg=False,kant=V):
    c.save();c.translate(x,y);c.scale(-s if sp else s,s);c.rotate(hrot);c.translate(-PIV[0],-PIV[1]);b,v=(V,B) if neg else (B,V);i=INFO['hoved'];c.drawImage(del_('hoved',neg),i['x'],i['y'],SM)
    if mund>0: m=mund;P=K([(712,962,1),(790,985-8*m),(868,1012),(812,1040+34*m),(752,1052+38*m,1),(700,1010)]);c.drawPath(P,mal(v,20));c.drawPath(P,mal(R))
    c.restore()
def s_ord(c,t):
    G=[T('sagde',i) for i in range(9)];s=ryst(t,[(G[1],16),(G[4],14),(G[8],22)]);c.drawPath(ka(-300,-300,W+300,H+300),mal(R));c.save();kam(c,1.0+.04*lin(t,17.2,20.9)+.012*puls(t),540,1050,0,s*math.sin(t*75),s*math.cos(t*66));sn=lambda i:.35+.65*abs(math.sin(t*(9+i*1.3)+i*2))
    if t<18.4: bobler(c,t,16.55)
    H_=[(118,1330,.56,G[1],1),(980,1360,.56,G[3],0),(44,1640,.66,G[1]+.13,1),(1046,1690,.66,G[3]+.10,0),(214,1900,.74,G[1]+.26,1),(880,1930,.74,G[3]+.2,0)]
    for i,(x,y,z,a,sp) in enumerate(H_):
        u=fj(t-a+.05)
        if u>0: hovede(c,x+(-1 if sp else 1)*300*(1-u),y,z,-10+6*math.sin(t*6+i),bool(sp),0)
    fs=t>=G[8]-.02;O=(('HOC EST',330,850,470,210,190,1180,G[2]),('CORPUS',772,1010,470,210,900,1210,G[3]),('MEUM',430,1180,400,190,190,1450,G[4])) if not fs else (('HOKUS',330,850,470,210,190,1180,G[8]),('POKUS',772,1010,470,210,900,1210,G[8]+.06),('???',430,1180,400,190,190,1450,G[8]+.12))
    for i,(o,x,y,b,h,hx,hy,a) in enumerate(O):
        u=fj(t-a+.04,7,13) if not fs else 1+.25*math.exp(-9*max(0,t-a))*math.cos((t-a)*30)
        if u<=0: continue
        c.save();c.translate(hx,hy);c.scale(u,u);c.rotate(3*math.sin(t*5+i));c.translate(-hx,-hy);boble(c,x,y,b,h,hx,hy,i+3)
        if not fs and t>G[5]-.05:                                                    # bogstaverne roder rundt, naar han ikke forstaar
            q=rng(int(t*10)+i);z=96
            for j,g in enumerate(o.replace(' ','')): c.save();c.translate(x-150+j*300/max(1,len(o)-2),y+q.uniform(-34,46));c.rotate(q.uniform(-60,60)*gl(t,G[5],G[6]));skr(c,g,0,26,z,B,'londrina-solid-900');c.restore()
        else: skr(c,o,x,y+38,104 if len(o)<8 else 92,B,'londrina-solid-900')
        c.restore()
    u=fj(t-G[5]+.05)
    if u>0:
        y=1690+400*(1-u);mand(c,540,y,.46,-8+20*gl(t,G[7],G[8])+4*math.sin(t*3),0);k=fj(t-G[7]+.03)
        if k>0: c.save();c.translate(470,y-330);c.rotate(8*math.sin(t*7));c.scale(k,k);ord_(c,'?',-52,70,250,'hvid');c.restore()
    c.restore()
def propbane(t):
    """proppen paa vej mod kameraet: (x, y, stoerrelse, drejning) paa skaermen"""
    w=max(0,t-T('flaske',2));q=ud(w*1.9,1.6);return 540+430*q,2590-640*1.95-62-120*fj(w,5,16)+190+260*q*q-100,1.35+9*q**2.4,w*560
def s_prop(c,t):
    a=T('flaske',2);s=ryst(t,[(a,34),(a+.5,6)]);c.save();kam(c,1.0+.05*lin(t,20.9,a)-.05*gl(t,a,a+.2)+.012*puls(t),540,1060,0,s*math.sin(t*75),s*math.cos(t*66));bue(c,540,640,480,1400)
    for x,z in((120,.56),(960,.56),(250,.42),(830,.42)): lys(c,x,1800 if z>.5 else 1700,z,t)
    braedder(c,1800,2000,540,1300,7,t,7);u=lin(t,20.93,a-.05);p=gl(t,a-.02,a+.08);w=t-a;yb=2590;top=yb-640*1.95
    if w>0: straaler(c,540,top-40,80+500*ud(w*2.2),170+900*ud(w*2.2),18,t,30*(1-kl(w*2.2))+.5);splash(c,540,top,lin(t,a,a+.62),15,330,R,5,1.5,1.7,V);splash(c,540,top,lin(t,a+.12,a+.8),11,260,R,9,1.4,1.4,V)
    k=math.exp(-6*max(w,0))*math.sin(w*30)*14 if w>0 else 0;c.save();c.translate(540+k*.3,yb);c.scale(1.95,1.95*(1+k*.0012));flaske(c,0,0,1.,[('JESU',-222,60),('BLOD',-160,60)],.86,t);c.restore()
    if w<0: prop(c,540,top-2,1.35)
    yy=top-62-70*(1-ud(u*3))-(120*fj(w,5,16) if w>0 else 0);praest(c,540+(10*math.sin(t*50) if u<1 and w<0 else 0),yy,1.0,(ud(u)*(1-p)),ud(u) if w<0 else 1.,t*3.2 if w<0 else a*3.2,t)
    if 0<w and t<22.04: x_,y_,s_,r_=propbane(t);prop(c,x_,y_+100,s_,r_)
    c.restore()
DG=['MANDAG','TIRSDAG','ONSDAG','TORSDAG','FREDAG']
def s_raekke(c,t):
    a,b=T('flaske',4),T('flaske',5);s=ryst(t,[(b,30)]);u=gl(t,22.15,b-.02);c.save();kam(c,1.0+.012*puls(t),mix(330,1330,u),1090,0,s*math.sin(t*75),s*math.cos(t*66))
    for i in range(6): x=-200+i*460;bue(c,x,900,190,640,7)
    linje(c,[(-500,1560),(2300,1560)],13);linje(c,[(-500,1590),(2300,1590)],7)
    for i in range(24):                                                              # alterdug med blonder
        x=-420+i*110;P=K([(x-55,1596,1),(x+55,1596,1),(x+55,1700,1),(x+40,1752),(x,1774),(x-40,1752),(x-55,1700,1)]);flade(c,P,V,B,5);c.drawPath(kr(x,1722,15),mal(B));[c.drawPath(kr(x+math.cos(q)*30,1722+math.sin(q)*26,5),mal(B)) for q in np.arange(0,6.3,1.05)]
    for i in range(18): penst(c,[(-420+i*150,1800),(-430+i*150,2050)],8,V,.2,.5)
    for i,n in enumerate(DG): h=5*math.exp(-7*max(0,t-b))*math.sin((t-b)*40+i) if t>b else 0;flaske(c,30+i*232,1560,.96,[(n,-192,40 if len(n)>6 else 46)],0,t,(-3,2,-1,3,-2)[i]+h)
    if t>b-.17:
        q=lin(t,b-.17,b);w=t-b;y=1560-900*(1-ind(q,2))-(50*abs(math.sin(w*9))*math.exp(-7*w) if w>0 else 0);flaske(c,1330,y,1.42,[('JESU',-222,62),('BLOD',-160,62)],.88,t,4*math.sin(w*20)*math.exp(-6*w) if w>0 else 0)
        if 0<w<.4: straaler(c,1330,1540,170+300*w,300+800*w,16,t,20*(1-w/.4)+.5)
    c.restore()
def medaljon(c,x,y,rx,ry,t):
    c.save();c.drawPath(kr(x,y,rx+16,ry+16),mal(B));c.drawPath(kr(x,y,rx+4,ry+4),mal(V));c.drawPath(kr(x,y,rx-5,ry-5),mal(B));c.clipPath(kr(x,y,rx-5,ry-5),doAntiAlias=True)
    for i in range(24): a=i*.2618+t*.25;penst(c,[(x+math.cos(a)*110,y-20+math.sin(a)*110),(x+math.cos(a)*400,y-20+math.sin(a)*400)],15,V,.35,.02,2)
    c.drawPath(kr(x-8,y-30,112),mal(V,12));mand(c,x+16,y+46,.34,-4,0);c.restore()
def s_titel(c,t):
    a,b=T('flaske',7),T('flaske',8);s=ryst(t,[(a,26),(b,40)]);c.save();kam(c,1.0+.05*lin(t,23.2,25)+.014*puls(t),540,985,0,s*math.sin(t*75),s*math.cos(t*66));c.drawPath(ka(-200,-200,W+200,H+200),mal(V))
    for q,w in((36,14),(62,5)): c.drawPath(ka(q,q+34,W-q,H-q-20,26),mal(B,w))
    medaljon(c,540,560,196,236,t);[penst(c,[(540+sg*230,560),(540+sg*330,540+q*34),(540+sg*446,560+q*62)],12,B,.1,.6) for sg in(-1,1) for q in(-2,-1,0,1,2)]
    ua,ub=ud(lin(t,a,a+.36),2),ud(lin(t,b,b+.40),2)
    for o,yb,u,q,z in(('JESU',1176,ua,a,410),('BLOD',1546,ub,b,410)):
        w=bred(o,z);p=1 if t<q else 1+.16*math.exp(-9*(t-q))*math.cos((t-q)*24);c.save();c.translate(540,yb-z*.36);c.scale(p,p);c.translate(-540,-(yb-z*.36));ord_(c,o,540-w/2,yb,z,'vinblaa' if u>0 else 'tomblaa',vin=u if u>0 else None,t=t,kw=9);c.restore()
    if ub>0:                                                                          # det loeber ud af bogstaverne
        r=rng(4);GB=[g.getBounds() for g in glyffer('BLOD',410)];x0_=540-bred('BLOD',410)/2
        for i in range(20): g_=GB[i%4];x=x0_+mix(g_.left()+34,g_.right()-34,((i//4)+r.uniform(.2,.8))/5);l=r.uniform(.25,1.)*520*ud(lin(t,b+.08+r.uniform(0,.2),b+1.3),1.6);w=r.uniform(11,26);y0=1500;P=K([(x-w*.6,y0,1),(x+w*.6,y0,1),(x+w*.5,y0+l*.7),(x+w*.8,y0+l),(x,y0+l+w),(x-w*.8,y0+l),(x-w*.5,y0+l*.7)]);(c.drawPath(P,mal(R)) if l>4 else None)
    for o,y,z,m in(('APPELLATION NAZARET CONTRÔLÉE',1640,47,.02),('ÅRGANG 33',1722,76,.04)): skr(c,o,540,y,z,B,'londrina-solid-900',m=m,rand=V)
    skr(c,'75 cl',118,1800,50,B,just=0.,rand=V);skr(c,'13,5 % vol.',962,1800,50,B,just=1.,rand=V)
    if t>b: splash(c,540,1200,lin(t,b,b+.70),16,520,R,8,1.3,1.8,V)
    c.restore()
def kirkevindue(c,x,y0,b,y1,t,roed=0.):
    """spidsbuet vindue; roed = hvor langt vinen er loebet ned over ruderne"""
    h=b*1.02;P=K([(x-b,y1,1),(x-b,y0+h,1),(x-b*.86,y0+h*.52),(x-b*.5,y0+h*.18),(x,y0,1),(x+b*.5,y0+h*.18),(x+b*.86,y0+h*.52),(x+b,y0+h,1),(x+b,y1,1)]);c.drawPath(P,mal(V,64));c.drawPath(P,mal(B,42));c.drawPath(P,mal(V));c.save();c.clipPath(P,doAntiAlias=True)
    if roed>0:
        r=rng(12);q=[(x-b-10,y0-20)]
        for i in range(19): xx=x-b+i*2*b/18;q.append((xx,mix(y0,y1+260,kl(roed*r.uniform(.62,1.25)))-(60 if i%2 else 0)))
        q.append((x+b+10,y0-20));c.drawPath(K([(*q[0],1)]+q[1:-1]+[(*q[-1],1)]),mal(B,14));c.drawPath(K([(*q[0],1)]+q[1:-1]+[(*q[-1],1)]),mal(R))
    for q in(-.34,.34): linje(c,[(x+b*q,y0),(x+b*q,y1)],24,B)
    for q in(.36,.56,.76,.96): linje(c,[(x-b,mix(y0,y1,q)),(x+b,mix(y0,y1,q))],20 if q!=.56 else 30,B)
    c.drawPath(kr(x,y0+h*.56,b*.30),mal(B,54));c.restore();linje(c,[(x-b-52,y1+8),(x+b+52,y1+8)],44,B);linje(c,[(x-b-52,y1),(x+b+52,y1)],12);linje(c,[(x-b-70,y1+34),(x+b+70,y1+34)],12)
def s_gud(c,t):
    b=T('gud',1);s=ryst(t,[(b,26)]);g=gl(t,b-.04,b+.16);c.save();kam(c,1.05-.05*g+.04*lin(t,b,26.3)+.012*puls(t),540,1000,0,s*math.sin(t*75),s*math.cos(t*66))
    if g>0: straaler(c,540,760,640,640+900*g,26,t,34,V,.12)
    kirkevindue(c,540,60,392,1330,t,.52*gl(t,24.9,26.4));braedder(c,1500,2000,540,1000,8,t,8)
    for x,z,y in((92,.66,1700),(988,.66,1700),(214,.5,1590),(866,.5,1590)): lys(c,x,y,z,t)
    hr=mix(0,46,fj(t-25.05,5,8));mand(c,560,1420,.62,hr,0);k=fj(t-b+.02)
    if k>0: glorie(c,606,1086-10*math.sin(t*4),176,t,k,.27);straaler(c,606,1086,200,270*min(k,1.1),16,t,15,V)
    c.restore()
def soem(c,P,w=6,col=B,l=(26,18)): p=mal(col,w);p.setPathEffect(skia.DashPathEffect.Make(list(l),0));c.drawPath(P,p)
def vaskemaerke(c,x,y,rot,k,t):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(1,k);flade(c,K([(-210,0,1),(210,0,1),(206,560,1),(70,552),(-70,566),(-206,556,1)]),V,B,10);soem(c,K([(-190,18,1),(190,18,1)],False),6)
    skr(c,'100 % SJÆL',0,104,86,B,'londrina-solid-900');linje(c,[(-170,134),(170,134)],6,B);skr(c,'Vaskes med',0,196,56,B);skr(c,'vrangen ud',0,254,56,B)
    c.save();c.translate(-118,340);linje(c,[(-58,-26),(-46,34),(46,34),(58,-26)],9,B);penst(c,[(-58,-26),(-20,-14),(20,-34),(58,-24)],9,B,.05,.05);skr(c,'40',0,20,46,B,'londrina-solid-900');c.restore()
    c.save();c.translate(6,390);glas(c,0,0,.30,.5,t,0,0,True);linje(c,[(-50,-104),(50,8)],11,R);linje(c,[(50,-104),(-50,8)],11,R);c.restore()
    c.save();c.translate(126,340);c.drawPath(kr(0,0,44),mal(B,9));kors(c,0,2,38,58,9,B);c.restore();skr(c,'TÅLER IKKE RØDVIN',0,478,45,B,'londrina-solid-900');skr(c,'Fremstillet i Danmark',0,528,33,B);c.restore()
def s_vrang(c,t):
    a,b,d=T('gud',5),T('gud',7),T('gud',9);s=ryst(t,[(a,12),(d,34)]);u=gl(t,a-.02,d-.06);W_=ud(lin(t,d-.03,d+.22),2);z,x,y=.86,440,1190
    def bag(neg):
        b_,v=(V,B) if neg else (B,V);c.drawPath(ka(-300,-300,W+300,H+300),mal(b_));gardin(c,-190,120,-60,1500,t,4,neg,fold=5);gardin(c,W-120,W+190,-60,1500,t,8,neg,fold=5);braedder(c,1560,2050,540,900,8,t,8,v)
        for yy in(1520,1552): linje(c,[(-200,yy),(W+200,yy)],8,v)
    P=lambda c:(c.save(),c.translate(x,y),c.scale(z,z),c.translate(-PIV[0],-PIV[1]))
    rk=3.2*math.sin(t*31)*gl(t,26.45,26.62)*(1-gl(t,a-.02,a+.10))
    def ude(): mand(c,x,y,z,-3*puls(t)+rk*2,rk)
    def inde(baggrund):
        """vrangen: hvidt stof, soemme og det, der ellers er gemt"""
        if not baggrund: P(c);c.drawPath(PK,mal(B,44));c.restore()
        mand(c,x,y,z,-3*puls(t),0,neg=True);P(c);c.save();c.clipPath(PK,doAntiAlias=True);soem(c,PK,34*0+7);c.save();c.translate(1140,1900);c.scale(.955,.965);c.translate(-1140,-1900);soem(c,PK,8);c.restore();soem(c,K([(1330,1230),(1285,1420),(1290,1640),(1318,1815)],False),9);soem(c,K([(838,1900),(1080,1945),(1316,1905)],False),9)
        hx,hy=1010,1600;q=1+.10*puls(t,8);c.translate(hx,hy);c.scale(q,q);H_=K([(0,150,1),(-120,30),(-142,-60),(-92,-116),(-34,-104),(0,-52,1),(40,-108),(100,-112),(140,-50),(112,38)]);flade(c,H_,R,B,9);[linje(c,p,9,B) for p in([(-22,-66),(-46,-10),(-2,16),(-34,78)],[(52,-60),(38,-6)])];c.restore();c.restore()
    c.save();kam(c,1.0+.05*lin(t,26.2,29)+.012*puls(t),540,1010,0,s*math.sin(t*75),s*math.cos(t*66));bag(False);yl=mix(2050,1236,u)
    if u<=0: ude()
    else:
        ude();c.save();c.clipRect(skia.Rect.MakeLTRB(-300,yl,W+300,H+300));inde(False);c.restore()
        if W_<=0:                                                                   # den rullede kant
            xa,xb=(mix(395,262,lin(yl,1220,1420)),mix(640,892,lin(yl,1220,1420)))
            q=[(mix(xa-22,xb+22,i/12),yl+12*math.sin(i*1.1+t*9)) for i in range(13)];c.drawPath(K(q,False),mal(B,74));c.drawPath(K(q,False),mal(V,54));[linje(c,[(X-6,Y-24),(X+8,Y+22)],6,B) for X,Y in q[1:-1]]
    if W_>0:
        c.save();c.clipPath(kr(x,1300,1500*W_),doAntiAlias=True);bag(True);inde(True);c.restore();(c.drawPath(kr(x,1300,1500*W_),mal(V,20)) if W_<1 else None)
    k=fj(t-T('gud',8)+.02,6,10)
    if k>0: penst(c,[(500,1150),(620,1096),(826,1190)],9,B if W_>.5 else V,.05,.05);vaskemaerke(c,834,1180,5+5*math.sin(t*3.3)*math.exp(-.5*(t-28)),k,t)
    c.restore()
def publikum(c,t,y=1960,n=9,seed=1,s0=.62):
    r=rng(seed)
    for i in range(n):
        x=mix(-20,W+20,(i+.5)/n)+r.uniform(-20,20);z=s0*r.uniform(.86,1.16);h=26*abs(math.sin((t/SL+i*.5)*math.pi))**.7;flaske(c,x,y+r.uniform(-16,40)-h,z,(),r.uniform(0,.5),t,6*math.sin(t*6.28+i*1.7),lab=i%2==0)
def s_scene(c,t):
    a,d=T('scene',2),T('scene',5);s=ryst(t,[(a,20),(d,16)]);o=gl(t,a-.06,a+.36);c.save();kam(c,1.0+.07*lin(t,29,31)+.012*puls(t),540,1000,0,s*math.sin(t*75),s*math.cos(t*66))
    k=.0+gl(t,a,a+.14)*(1-.12*(math.sin(t*63)>.93));lampe(c,540,885,.80,k,t)
    if k>0: c.drawPath(K([(408,897,1),(672,897,1),(1000,1640,1),(80,1640,1)]),mal(V));c.drawPath(kr(540,1640,460,76),mal(V))
    braedder(c,1716,2000,540,1300,8,t,7);[linje(c,[(-100,1640+q),(80-abs(q)*2,1640+q)],7) for q in(0,)];linje(c,[(1000,1640),(1200,1640)],7)
    mand(c,550,1230+6*puls(t),.68,-5*puls(t)+mix(0,24,gl(t,29.6,30.2)),0)
    q=fj(t-d+.03)
    if q>0:
        c.save();c.translate(838,1060);c.rotate(5*math.sin(t*3));c.scale(q,q);flade(c,ka(-170,-92,170,92,18),B,V,11)
        for i in range(18):
            u=i/18*2*(300+144);px,py=(-150+u,-72) if u<300 else (150,-72+u-300) if u<444 else (150-(u-444),72) if u<744 else (-150,72-(u-744));c.drawPath(kr(px,py,9 if (i+int(t*6))%2 else 6),mal(V))
        skr(c,'DIN',0,44,128,V,'londrina-solid-900',m=.04);c.restore()
    publikum(c,t,2030);x=mix(545,1000,o);gardin(c,-260,545-x*.0-mix(0,590,o)+20,-80,1800,t,3,fold=8);gardin(c,535+mix(0,590,o)-20,W+260,-80,1800,t,6,fold=8);c.restore()
def s_syng(c,t):
    a,b=T('scene',8),T('scene',9);s=ryst(t,[(a,10),(b,20)]);c.save();kam(c,1.0+.05*lin(t,30.9,33.2)+.012*puls(t),540,1000,0,s*math.sin(t*75),s*math.cos(t*66));u=ud(lin(t,30.95,31.9),1.6);sy=.25+.75*abs(math.sin(t*11))*(1 if T('scene',6)<t<32.6 else .2)
    for i in range(5):                                                               # fem roede nodelinjer fra mikrofonen
        X=np.linspace(470,mix(470,-60,u),40);Y=1120+(i-2)*np.interp(X,[-60,300,470],[74,60,10])+np.sin(X*.009+t*4.2)*np.interp(X,[-60,470],[74,6]);q=np.stack([X,Y],1)
        if u>.02: penst(c,q,21,V,.02,.02,ra=True);penst(c,q,11,R,.02,.02,ra=True)
    for i in range(5):                                                               # noderne er vinglas
        v=((t-30.9)*.42+i*.2)%1.0;x=mix(430,-120,v);y=1120+((i*2)%5-2)*np.interp(x,[-60,300,470],[74,60,10])+math.sin(x*.009+t*4.2)*np.interp(x,[-60,470],[74,6])
        if t-30.9>i*.12: c.save();c.translate(x,y+60*(.4+v));c.rotate(14*math.sin(t*5+i));z=.35+.55*min(1,v*1.6);glas(c,0,60*z,z,.62,t+i);c.restore()
    for q,(x_,z_) in enumerate(((60,.62),(190,.52),(330,.60))): flaske(c,x_,2010-26*abs(math.sin((t/SL+q*.5)*math.pi))**.7,z_,(),.3*(q==1),t,6*math.sin(t*6.28+q*2),lab=q!=1)
    X=[(455,1290),(440,1480),(500,1640),(420,1790),(300,1880),(180,2050)];linje(c,X,26);linje(c,X,14,R);mand(c,760,1330,.98,20+7*math.sin(t*6.28)-3*puls(t),0,False,sy,rund=True)
    c.save();c.translate(440,1210);c.rotate(-24);flade(c,K([(-34,40,1),(34,40,1),(24,300,1),(-24,300,1)]),B,V,9);flade(c,kr(0,-14,60,66),V,B,8)
    for q in(-36,-12,12,36): linje(c,[(q,-60),(q,40)],5,B);linje(c,[(-50,q-12),(50,q-12)],5,B)
    linje(c,[(-46,44),(46,44)],20);c.restore();haand(c,508,1360,.95,-18,False)
    for i in range(3): q=((t*2+i/3)%1);penst(c,[(400-q*120,1010-q*40),(350-q*150,1080),(390-q*130,1150+q*40)],13*(1-q)+2,V,.3,.3)
    c.restore()

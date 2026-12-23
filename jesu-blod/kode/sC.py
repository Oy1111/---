"""scenerne 18-26: roserne, foedderne, kisten, tavlen, planten, salmetavlen, hjernen og rummet paa hovedet"""
from sB import *
def s_rose(c,t):
    a,b=T('fod',2),T('fod',3);s=ryst(t,[(a,12),(b,18)]);c.save();kam(c,1.0+.06*lin(t,33.1,34.9)+.012*puls(t),540,1000,0,s*math.sin(t*75),s*math.cos(t*66))
    lampe(c,540,885,.80,1,t);c.drawPath(K([(408,897,1),(672,897,1),(1000,1640,1),(80,1640,1)]),mal(V));c.drawPath(kr(540,1640,460,76),mal(V));braedder(c,1716,2000,540,1300,8,t,7);linje(c,[(-100,1640),(80,1640)],7);linje(c,[(1000,1640),(1200,1640)],7)
    mand(c,560,1230+6*puls(t),.68,mix(24,34,gl(t,33.2,33.8)),0);publikum(c,t,2030);r=rng(11)
    for i in range(26):                                                              # roserne kastes op fra salen
        t0=(a if i<11 else b)-.02+(i%11)*.045+(0 if i<22 else .3);u=(t-t0)/.95
        if not 0<u<1.15: continue
        x0=r.uniform(40,1040);x1=mix(x0,540,.35)+r.uniform(-260,260);h=r.uniform(760,1080);x=mix(x0,x1,u);y=1990-h*4*u*(1-u)*.95-300*u;z=mix(.55,1.05,u)*r.uniform(.8,1.15);rose(c,x,y,z,r.uniform(-60,60)+u*r.choice([-1,1])*r.uniform(300,620))
    c.restore()
def sko(c,x,y,s,sp=False):
    c.save();c.translate(x,y);c.scale(-s if sp else s,s)
    flade(c,K([(-96,-1800,1),(196,-1800,1),(168,-1100),(154,-560),(140,-330),(150,-214,1),(40,-196),(-84,-212,1),(-66,-330),(-76,-700),(-92,-1200)]),B,V,9);penst(c,[(150,-880),(60,-846),(-6,-860)],7,V,.2,.6);penst(c,[(-70,-820),(-10,-792),(40,-800)],7,V,.2,.6);penst(c,[(-20,-520),(-34,-380),(-10,-260)],7,V,.4,.4);penst(c,[(90,-500),(96,-380),(80,-280)],7,V,.4,.4);linje(c,[(-80,-238),(40,-222),(148,-240)],6)
    flade(c,K([(-88,-214,1),(140,-216,1),(156,-120),(150,-34,1),(-330,-34,1),(-338,-78),(-290,-118),(-190,-142),(-118,-180)]),B,V,9);flade(c,K([(-338,-70),(-300,-118),(-236,-132),(-206,-92),(-206,-34,1),(-334,-34,1)]),V,B,6);flade(c,ka(-344,-40,160,4,16),V,B,7);linje(c,[(-336,-18),(152,-18)],5,B)
    for i in range(5): q=(-186+i*26,-146-i*14);linje(c,[(q[0]-16,q[1]+16),(q[0]+34,q[1]-6)],9)
    c.drawPath(kr(94,-130,30),mal(V,7));kors(c,94,-128,22,34,6);c.restore()
def sok(c,x,y,s,t,vip=0.):
    c.save();c.translate(x,y);c.scale(s,s);flade(c,K([(-110,-1800,1),(180,-1800,1),(166,-1100),(150,-560),(138,-420),(142,-330,1),(-70,-330,1),(-58,-430),(-70,-700),(-100,-1200)]),B,V,9);penst(c,[(146,-900),(60,-862),(-10,-880)],7,V,.2,.6);penst(c,[(-72,-840),(0,-812)],7,V,.2,.6);penst(c,[(0,-530),(-14,-440),(4,-350)],7,V,.4,.4)
    P=K([(-60,-332,1),(128,-332,1),(134,-200),(152,-96),(120,-14),(20,2),(-190,2),(-318,0),(-366,-34),(-352,-82),(-270,-112),(-150,-140),(-84,-190)]);flade(c,P,V,B,8);c.save();c.clipPath(P,doAntiAlias=True)
    for q in(-296,-262,-228): linje(c,[(-90,q),(30,q+8),(150,q)],13,B)
    linje(c,[(60,-86),(96,-40),(150,-20)],6,B);c.restore();c.drawPath(kr(-316,-44,48,40),mal(B))
    c.save();c.translate(-318,-40);c.rotate(-10+vip);P=K([(34,-26),(-30,-40),(-84,-28),(-96,2),(-72,28),(-20,32),(34,24)]);flade(c,P,V,B,8);penst(c,[(-88,-16),(-62,-20),(-56,6),(-84,12)],6,B,.1,.1);c.restore()
    for a in(-60,-30,30,60): penst(c,[(-300+math.cos(math.radians(a))*44,-42+math.sin(math.radians(a))*36),(-300+math.cos(math.radians(a))*66,-42+math.sin(math.radians(a))*52)],6,B,.05,.5)
    c.restore()
def s_fod(c,t):
    f=T('fod',6);L=[(35.0,250,1560,-70),(35.5,860,1640,62),(36.0,560,1770,-84),(34.9,960,1330,40),(35.25,90,1720,96),(35.75,360,1690,14)];s=ryst(t,[(q[0],9) for q in L]+[(f,20)]);c.save();kam(c,1.0+.06*lin(t,34.8,36.5)+.012*puls(t),540,1060,0,s*math.sin(t*75),s*math.cos(t*66))
    c.drawPath(kr(540,1560,640,250),mal(V));c.save();c.clipPath(kr(540,1560,640,250),doAntiAlias=True);braedder(c,1300,1830,540,500,8,t,8,B);c.restore();c.save();P=ka(-300,1300,W+300,2300);c.clipPath(P);c.clipPath(kr(540,1560,640,250),skia.ClipOp.kDifference,True);braedder(c,1300,2060,540,500,8,t,8,V);c.restore();linje(c,[(-200,1300),(W+200,1300)],9)
    gardin(c,-190,70,-60,1290,t,4,fold=4);gardin(c,W-70,W+190,-60,1290,t,8,fold=4)
    tap=math.radians(1)*0;v=14*abs(math.sin(t*math.pi/SL));sko(c,430,1520,1.02);sok(c,850,1610,1.02,t,16*math.sin(t*6.28*2)*gl(t,f,f+.1))
    for q,x,y,ro in L:
        u=lin(t,q-.34,q)
        if u<=0: continue
        w=t-q;h=(-900*(1-u)**1.5) if u<1 else -46*abs(math.sin(min(w*8,math.pi)))*math.exp(-3*w);rose(c,x,y+h,1.02*(1+.35*(1-u)),ro+260*(1-u)*(1 if x<540 else -1))
        if 0<w<.3: [penst(c,[(x+sg*90,y+30),(x+sg*(120+200*w),y+36)],12*(1-w/.3)+1,B if 200<x<900 and y<1700 else V,.2,.6) for sg in(-1,1)]
    c.restore()
def s_kiste(c,t):
    a,b,d=T('kiste',2),T('kiste',3),T('kiste',6);s=ryst(t,[(a+.3,9),(b+.32,12),(d,36)]);c.save();kam(c,1.0+.05*lin(t,36.4,39)+.012*puls(t),540,1030,-3+3*lin(t,36.4,39),s*math.sin(t*75),s*math.cos(t*66));r=rng(21)
    for i in range(130):                                                             # graes og jord omkring hullet
        x,y=r.uniform(-60,1140),r.uniform(-60,2000);
        if 214<x<866 and 640<y<1890: continue
        ro=r.uniform(-.5,.5);penst(c,[(x,y),(x+math.sin(ro)*22,y-r.uniform(18,40))],r.uniform(5,8),V,.05,.7,6)
    H_=K([(236,664,1),(540,655),(846,668,1),(856,1270),(848,1876,1),(540,1886),(232,1874,1),(224,1270)]);c.drawPath(H_,mal(V,18));c.drawPath(H_,mal(B));I_=K([(292,730,1),(788,732,1),(794,1812,1),(288,1812,1)]);c.save();c.clipPath(H_,doAntiAlias=True)
    for p,q in(((236,664),(292,730)),((846,668),(788,732)),((848,1876),(794,1812)),((232,1874),(288,1812))): linje(c,[p,q],8)
    for i in range(26): u=i/26;penst(c,[(mix(230,292,.15),mix(690,1850,u)),(mix(230,292,.85),mix(730,1812,u))],5,V,.1,.5,2);penst(c,[(mix(852,790,.15),mix(690,1850,u)),(mix(852,790,.85),mix(730,1812,u))],5,V,.1,.5,2)
    c.restore();n=ud(lin(t,36.4,36.9));k=mix(1.25,1.,n);c.save();c.translate(540,1272);c.scale(k,k);h=22*math.exp(-8*max(0,t-d))*math.sin((t-d)*44) if t>d else 0;c.rotate(h*.12)
    P=K([(-120,-500,1),(120,-500,1),(226,-232,1),(130,506,1),(-130,506,1),(-226,-232,1)]);flade(c,P,B,V,12);P2=K([(-100,-470,1),(100,-470,1),(192,-228,1),(106,476,1),(-106,476,1),(-192,-228,1)]);c.drawPath(P2,mal(V,6));[penst(c,p,6,V,.3,.3) for p in([(-140,-120),(-120,120),(-96,400)],[(140,-120),(122,100),(98,390)],[(-40,240),(-36,430)],[(44,230),(38,440)])]
    kors(c,0,-240,190,340,44,V);kors(c,0,-240,164,314,20,B)
    c.save();c.translate(0,96);flade(c,ka(-168,-62,168,66,8),V,B,7);skr(c,'HAN PRØVEDE',0,-4,56,B,'londrina-solid-900');skr(c,'BARE',0,48,54,B,'londrina-solid-900');[c.drawPath(kr(x,y,6),mal(B)) for x,y in((-154,-48),(154,-48),(-154,52),(154,52))];c.restore();c.restore()
    F_=[(a-.02,430,820,-30),(a+.10,690,900,50),(a+.2,330,1210,110),(b,600,1560,-70),(b+.09,760,1330,20),(b+.18,420,1500,150),(b+.30,640,1130,-120),(b+.46,350,1720,70),(b+.62,730,1700,-20),(d-.30,480,1010,84),(d-.18,560,1400,200),(d+.02,300,950,20),(d+.12,800,1080,-60)]
    for t0,x,y,ro in F_:
        u=lin(t,t0,t0+.36)
        if u<=0: continue
        z=mix(5.2,.86,ud(u,2.2));w=t-t0-.36;rose(c,mix(540,x,ud(u,2)),mix(1000,y,ud(u,2)),z*(1+.10*math.exp(-9*max(w,0))*math.sin(w*40) if w>0 else z*0+1),ro+200*(1-u))
    if t>d: [penst(c,[(540+math.cos(q)*(330+500*lin(t,d,d+.3)),1272+math.sin(q)*(620+400*lin(t,d,d+.3))),(540+math.cos(q)*(420+640*lin(t,d,d+.3)),1272+math.sin(q)*(740+520*lin(t,d,d+.3)))],20*(1-lin(t,d,d+.3))+.3,V,.2,.5) for q in np.arange(0,6.28,.35)] if t<d+.3 else None
    c.restore()
def flipkort(c,x,y,b,h,fra,til,u):
    """tal, der klapper om som paa en gammel tavle (u 0-1)"""
    def halv(o,op,sk=1.):
        c.save();c.translate(x,y);c.scale(1,sk);c.clipRect(skia.Rect.MakeLTRB(-b/2-9,-h/2-9 if op else 0,b/2+9,0 if op else h/2+9));flade(c,ka(-b/2,-h/2,b/2,h/2,18),V,B,8);skr(c,o,0,h*.30,h*.92,B,'londrina-solid-900');c.restore()
    if u<=0: halv(fra,1);halv(fra,0)
    elif u>=1: halv(til,1);halv(til,0)
    else:
        halv(til,1);halv(fra,0)
        if u<.5: halv(fra,1,max(.02,math.cos(u*math.pi)))
        else: halv(til,0,max(.02,-math.cos(u*math.pi)))
    linje(c,[(x-b/2-6,y),(x+b/2+6,y)],7,B)
def s_dage(c,t):
    q=[T('lad1',i) for i in range(7)];j=q[6];s=ryst(t,[(q[3],8),(q[5],16),(j,34)]);c.save();kam(c,1.0+.05*lin(t,38.9,43.2)+.012*puls(t),540,1050,0,s*math.sin(t*75),s*math.cos(t*66));vindue_lys=0
    for i in range(7): linje(c,[(-100+i*200,690),(-100+i*200,1560)],4)
    linje(c,[(300,560),(340,740)],7);linje(c,[(780,560),(740,740)],7);sv=math.sin(t*3)*1.2+7*math.exp(-3.5*max(0,t-j))*math.sin((t-j)*15)*(t>j);c.save();c.translate(540,560);c.rotate(sv);c.translate(-540,-560);flade(c,ka(96,740,984,1186,26),B,V,12);c.drawPath(ka(118,762,962,1164,16),mal(V,5));skr(c,'DAGE UDEN RØDVIN',540,850,98,V,'londrina-solid-900',m=.02)
    E=[(q[1],'0','1'),(q[3],'1','2'),(q[5],'2','3'),(j,'3','0')];o,n,u='0','0',1.
    for t0,a_,b_ in E:
        if t>=t0-.03: o,n,u=a_,b_,lin(t,t0-.03,t0+.13)
    for x in(330,470): flipkort(c,x,1010,124,210,'0','0',1.)
    flipkort(c,610,1010,124,210,o,n,u);skr(c,'REKORD',806,980,54,V,'londrina-solid-400');skr(c,'3',806,1080,104,V,'londrina-solid-900');c.restore()
    linje(c,[(-100,1640),(1200,1640)],13);linje(c,[(-100,1672),(1200,1672)],7);[penst(c,[(x,1730+(x*7)%150),(x+190,1732+(x*7)%150)],7,V,.4,.4) for x in range(-40,1100,170)];flaske(c,170,1640,.86,[('JESU',-222,60),('BLOD',-160,60)],.72,t,1.5*math.sin(t*2))
    g=gl(t,j,j+.10);w=max(0,t-j);op=ud(lin(t,j+.12,j+.75))*(1-0);gx,gy=470+op*170+1300*ind(lin(t,42.72,43.3),2),1640-op*74;tr=math.sin(t*47)*5*gl(t,41.0,41.9)*(1-g)
    x=mix(1180,790,ud(lin(t,39.0,q[3])))-150*gl(t,q[3],q[4]-.05)+(330*ud(lin(t,q[5]-.02,q[5]+.12),2))-mix(0,420,gl(t,41.0,j))
    if w<=0:                                                                          # coverets arm raekker ud og traekker sig igen
        glas(c,470,1640,1.24,.6,t,1.2*math.sin(t*3),4*puls(t));c.save();c.translate(x+520+tr,1290+20*math.sin(t*2.4));c.rotate(66);c.scale(.80,.80);i=INFO['arm'];c.drawImage(del_('arm'),i['x']-i['px'],i['y']-i['py'],SM);c.restore()
        if 0<t-q[5]<.35: straaler(c,x-60,1450,40,170,9,t,16*(1-(t-q[5])/.35)+.5)
    else: haand(c,gx+4,gy-140,1.24,4-10*op,False,ting=lambda c:glas(c,0,120,1.0,.6,t,0,14*math.exp(-3*w)))
    c.restore()
def plante(c,x,y,s,t,vip,roed):
    """planten fra coveret; roed = hvor hoejt vinen er steget i bladene"""
    c.save();c.translate(x,y)
    if 'planteR' not in _pl:
        a=cv2.imread(KS+'/dele/plante.png',-1);_pl['planteR']=fra(np.dstack([a[...,2]*0,a[...,2],a[...,2]*0,a[...,3]]))
    i=INFO['plante'];h=_pl['planteR'].height()
    for n in range(96):                                                              # bladene svajer mere, jo hoejere oppe
        y0,y1=i['y']-i['py']+h*n/96,i['y']-i['py']+h*(n+1)/96;m=(1-n/95);c.save();c.rotate(vip*m*m);c.scale(s,s);c.clipRect(skia.Rect.MakeLTRB(-900,y0-2,900,y1+2));c.drawImage(del_('plante'),i['x']-i['px'],i['y']-i['py'],SM)
        if roed>0: yy=mix(12,i['y']-i['py']-30,roed);c.clipRect(skia.Rect.MakeLTRB(-900,yy,900,60));c.drawImage(_pl['planteR'],i['x']-i['px'],i['y']-i['py'],SM)
        c.restore()
    c.restore()
_pl={}
def s_plante(c,t):
    q=[T('lad2',i) for i in range(9)];s=ryst(t,[(q[4],10),(q[7],12),(q[8],24)]);c.save();kam(c,1.0+.05*lin(t,43.1,47.2)+.012*puls(t),540,1040,0,s*math.sin(t*75),s*math.cos(t*66));vindue(c,t,1330)
    g=gl(t,43.1,43.7);ud_=gl(t,45.98,46.34);ro=mix(-20,-104,gl(t,43.6,44.2)+0*ud_);gx,gy=mix(1300,905,g)+500*ud_,mix(700,812,g);n=gl(t,44.15,q[8]+.1);red=.04+.96*gl(t,44.5,q[8]+.15) if t>44.2 else 0;vip=5*math.sin(t*3.14)+gl(t,44.6,45.6)*13*math.sin(t*6.28)+(18*math.exp(-3*(t-q[8]))*math.sin((t-q[8])*18) if t>q[8] else 0)
    c.drawPath(ka(-300,1690,W+300,H+400),mal(B));linje(c,[(-100,1690),(1200,1690)],13);linje(c,[(-100,1722),(1200,1722)],7)
    plante(c,470,1376,1.18,t,vip,red);P=K([(290,1352,1),(650,1352,1),(616,1640),(590,1690,1),(350,1690,1),(324,1640)]);flade(c,P,B,V,11);flade(c,kr(470,1352,180,30),B,V,9);penst(c,[(330,1420),(350,1560),(372,1650)],8,V,.3,.4)
    c.save();c.translate(478,1572);c.rotate(-3);flade(c,ka(-124,-66,124,70,8),V,B,7);skr(c,'VAND',0,2,74,B,'londrina-solid-900');skr(c,'1 gang om ugen',0,48,40,B)
    k=fj(t-q[8]-.05,7,13)
    if k>0: linje(c,[(-86,-22),(88,-30)],13,R);c.save();c.translate(6,-82);c.rotate(-7);c.scale(k,k);skr(c,'VIN',0,26,112,R,'londrina-solid-900',rand=V);c.restore()
    c.restore()
    if t<46.98:
        rr=math.radians(ro);hx,hy=gx,gy;c.save();c.translate(hx,hy);c.rotate(ro);niv=mix(.62,.0,n);glas(c,0,150,1.12,max(niv,.02),t,0);c.restore();tx,ty=hx+math.sin(rr)*225,hy-math.cos(rr)*225
        if 44.12<t<q[8]+.12: u=ud(lin(t,44.12,44.36),2);straale(c,tx-6,ty+34,520,mix(ty+34,1350,u),18,34,t,R,.6,B);splash(c,520,1345,(t*2.3)%1,6,110,R,int(t*2.3),1,.75,B) if u>=1 else None
        haand(c,hx+6,hy+4,.98,-12+(ro+20)*.42,False)
    if t>q[8]+.10:
        k=fj(t-q[8]-.10,6,11);c.save();c.translate(662,1000);c.scale(k,k);c.rotate(3*math.sin(t*6));boble(c,96,-190,440,216,-60,40,5);skr(c,'HIK! EN TIL?',96,-162,80,B,'londrina-solid-900');c.restore()
    c.restore()
def hjerte(c,x,y,s,col=R,kant=B,w=8): c.save();c.translate(x,y);c.scale(s,s);flade(c,K([(0,60,1),(-52,14),(-60,-26),(-38,-50),(-12,-44),(0,-22,1),(12,-44),(38,-50),(60,-26),(52,14)]),col,kant,w);c.restore()
def s_tavle(c,t):
    """salmetavlen fra kirken: LIKE, FOELG og SKRIV sidder paa hvide kort i rillerne"""
    q=[T('lad3',i) for i in range(6)];R_=[(48.0,'LIKE','hvis den ramte'),(48.5,'FØLG','for mere'),(49.0,'SKRIV','hvad du synes')];s=ryst(t,[(47.44,18)]+[(a+.02,14) for a,_,_ in R_]+[(q[5],10)]);c.save();kam(c,1.0+.035*lin(t,47.2,52)+.012*puls(t),540,1040,0,s*math.sin(t*75),s*math.cos(t*66));c.drawPath(ka(-300,-300,W+300,H+300),mal(V));r=rng(3)
    for i in range(60): x,y=r.uniform(-40,1100),r.uniform(560,1960);penst(c,[(x,y),(x+r.uniform(30,80),y+r.uniform(-5,5))],r.uniform(3.6,6),B,.4,.4,6)
    for x in(76,1004): lys(c,x,1960,.66,t,neg=True)
    y0=-1500*(1-ud(lin(t,47.16,47.44),2))-26*math.sin(lin(t,47.44,47.72)*math.pi);c.translate(0,y0);c.translate(540,556);c.scale(.88,.88);c.translate(-540,-560);linje(c,[(300,-900),(300,690)],8,B);linje(c,[(780,-900),(780,690)],8,B)
    P=K([(160,1612,1),(160,760,1),(250,690),(400,650),(480,612),(540,560,1),(600,612),(680,650),(830,690),(920,760,1),(920,1612,1)]);c.drawPath(P,mal(B,24));c.drawPath(P,mal(B));P2=K([(186,1588,1),(186,776,1),(262,716),(410,676),(492,636),(540,594,1),(588,636),(670,676),(818,716),(894,776,1),(894,1588,1)]);c.drawPath(P2,mal(V,7));kors(c,540,726,84,130,17)
    for i,(a,o,u_) in enumerate(R_):
        y=940+i*244;linje(c,[(206,y+113),(874,y+113)],8);linje(c,[(206,y+126),(874,y+126)],5)
        for j,g in enumerate(o):
            u=lin(t,a-.16+j*.035,a+.02+j*.035);x=mix(1300,226+59+j*127,ud(u,2.4)) if u>0 else 9999;w=1+.10*puls(t,8)*(t>50)
            if u>0: c.save();c.translate(x,y);c.rotate(((j*7+i*3)%5-2)*.9);flade(c,ka(-58,-104,58,50,8),V,B,6);skr(c,g,0,20,138,R if t>a+.02 and (int((t-50)/SL)%3==i) and t>50 else B,'londrina-solid-900');c.restore()
        k=fj(t-a-.18)
        if k>0:
            c.save();c.translate(540,y+100);c.scale(1,min(k,1.1));c.translate(-540,-(y+100));skr(c,u_,230,y+97,58,V,'londrina-solid-900',0.,.02);c.restore()
            if len(o)<5: x=226+59+4*127;c.save();c.translate(x+22,y-28);c.scale(k,k);(hjerte(c,0,0,1.12*(1+.14*puls(t,6)),R,V,8) if i==0 else (linje(c,[(-46,0),(46,0)],24),linje(c,[(0,-46),(0,46)],24)));c.restore()
    k=fj(t-49.45)
    if k>0: c.save();c.translate(540,1686);c.rotate(-2);c.scale(k,k);flade(c,ka(-372,-52,372,56,12),B,V,9);skr(c,'og ønsk den næste sang',0,22,68,V,'londrina-solid-900');c.restore()
    c.restore()
def snoning(a,t,m):
    """vrider hele billedet som en proptraekker"""
    y=np.arange(H,dtype=np.float32)[:,None];g=np.exp(-((y-1180)/430)**2);dx=np.sin(y*.0135-t*9)*150*m*g;z=1+.34*np.cos(y*.0135-t*9)*m*g;X=(np.arange(W,dtype=np.float32)[None]-540)*z+540+dx;return cv2.remap(a,X.astype(np.float32),np.repeat(y,W,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def s_skrue(c,t):
    q=[T('skrue',i) for i in range(5)];s=ryst(t,[(q[2],16),(q[4],26)]);m=ud(lin(t,q[4]-.04,q[4]+.42),2)*(1+.2*math.sin(t*9));d=lin(t,51.95,q[4]);sf=ny();k=sf.getCanvas();k.save();kam(k,1.0+.06*lin(t,51.9,54)+.012*puls(t),540,1050,0,s*math.sin(t*75),s*math.cos(t*66))
    for i in range(3): bue(k,540,860+i*10,470-i*150,1300-0*i,8-i)
    hx,hy,z=640,1716,1.24;hovede(k,hx,hy,z,14);k.save();k.translate(hx,hy);k.scale(z,z);k.rotate(14);k.translate(-PIV[0],-PIV[1]);u=ud(lin(t,q[2]-.06,q[4]+.05),1.5);cx,cy,rx,ry=872,826,146,136
    HJ=K([(cx+math.cos(v)*rx*(1+.075*abs(math.sin(v*4.5))),cy+math.sin(v)*ry*(1+.075*abs(math.sin(v*4.5)))) for v in np.linspace(0,6.2832,72,endpoint=False)]);flade(k,HJ,B,V,11);s_=np.linspace(0,1,260)
    FO=[[(-.60,.34),(-.30,.16),(.06,.10),(.40,-.02),(.60,-.16)],[(-.70,-.20),(-.52,-.42),(-.28,-.40),(-.18,-.20),(-.34,-.06),(-.52,-.12)],[(-.38,-.74),(-.18,-.60),(-.02,-.66),(.02,-.86)],[(-.02,-.36),(.20,-.24),(.36,-.38),(.28,-.58),(.46,-.72)],[(.84,-.34),(.66,-.28),(.54,-.44)],[(.88,.10),(.70,.12),(.62,.32),(.40,.34),(.24,.24)],[(-.36,.70),(-.22,.46),(.02,.44),(.12,.62),(.02,.80)],[(.36,.80),(.36,.58),(.58,.54)],[(-.86,.08),(-.72,.22),(-.80,.40)]]
    rr=u*1.02;k.save();k.clipPath(kr(cx,cy,rr*rx+.1,rr*ry+.1),skia.ClipOp.kDifference,True)
    for f_ in FO: penst(k,[(cx+a*rx*(1+.03*math.sin(t*20+b*9)),cy+b*ry) for a,b in f_],15,V,.12,.12)
    k.restore()
    if u>.02: an=s_*np.pi*7+t*9;sp=np.stack([np.cos(an)*(.03+.86*s_)*rr*rx,np.sin(an)*(.03+.86*s_)*rr*ry],1);penst(k,sp+np.array([cx,cy]),mix(9,15,u),V,.03,.03,ra=True)
    k.restore()
    ax,ay=hx+(-115*math.cos(.244)+427*math.sin(.244))*z,hy+(-115*math.sin(.244)-427*math.cos(.244))*z;ro=14;k.save();k.translate(ax+8,ay+14);k.rotate(ro-6);k.scale(.94,.94);dy=d*130;an=t*7.5
    prop(k,0,-46,1.45);[penst(k,[(-32*math.cos(an),-330+dy+j*30),(32*math.cos(an),-312+dy+j*30)],12,V,.2,.2) for j in range(8) if -330+dy+j*30<-120];linje(k,[(0,-420+dy),(0,-125)],8);b_=max(.16,abs(math.cos(an)));flade(k,ka(-190*b_-20,-478+dy,190*b_+20,-408+dy,30),V,B,9);[0 for _ in ()];k.restore()
    if t>q[4]:
        for i in range(3): e=(t*1.6+i/3)%1;draabe(k,ax+60+i*54,ay+40+e*560+i*50,20*(1-e*.3),0,R,1.9,B)
    for i in range(4): e=(t*1.5+i*.25)%1;penst(k,[(ax-250+i*160,ay-150-e*60),(ax-262+i*160,ay-230-e*90)],14*(1-e)+1,V,.3,.3) if i not in(1,2) else None
    k.restore();a=arr(sf)
    if m>0: a=snoning(a,t,m)
    c.drawImage(som(a),0,0)

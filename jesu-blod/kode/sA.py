"""scenerne 1-10: harddisk, vigvand, vin, ligemand, pille, taar"""
from ting import *
def rummet(c,t,z,x,y,rot=0.,mand_=True,hr=0.,ting=None,dx=0.,dy=0.):
    c.save();kam(c,z,x,y,rot,dx,dy);c.drawImage(rum(),0,0,SM)
    if mand_: mand(c,985,1075,1.,hr)
    if ting: ting(c)
    c.restore()
def roeg(c,x,y,h,t,n=3,b=60,w=12,seed=0,col=V):
    for i in range(n):
        f=i*2.1+seed;u=np.linspace(0,1,14);X=x+(i-(n-1)/2)*b*.5+np.sin(u*7-t*5+f)*b*(.15+u*.8);Y=y-u*h*(1+.12*math.sin(t*3+f));penst(c,np.stack([X,Y],1),w,col,.3,.6,ra=True)
def vend(t):
    """rummets drejning over loopet: 54,5-55,55 paa hovedet, 55,85-56,47 rundt og op igen"""
    q=t if t>30 else t+TOT;return 180*fj_(q-54.46,.95)+180*gl(q,55.86,56.50)
def fj_(x,d): u=kl(x/d);return u*u*(3-2*u)+math.sin(u*math.pi)*u*.10
def s_rum(c,t):
    q=t if t>30 else t+TOT;r=vend(t);u=gl(t,.60,1.14) if t<30 else 0;v=gl(q,56.22,56.62)*(1 if t<30 else 0);z=mix(.775,1.66,u*u*.6+u*.4);x=mix(mix(1500,1235,v),2650,u);y=mix(mix(1500,1450,v),2330,u);sk=ryst(q,[(55.50,20),(56.5,12)])
    def ting(c):
        if t<30:
            a=gl(t,.45,.85)
            if a>0: roeg(c,2700,2290,560*a,t,3,120,20)
            for i,(fx,fy,fh) in enumerate(((2620,2420,230),(2760,2360,320),(2880,2480,260),(2960,2330,340))):
                b=gl(t,.62+i*.06,.95+i*.06)
                if b>0: flamme(c,fx,fy,fh*b,150*b,t,i)
    rummet(c,t,z*(1+.012*puls(t)),x,y,r%360,True,-5*puls(t),ting,sk*math.sin(t*70),sk*math.cos(t*61))
    if 54.95<q<56.9:
        for i,(x_,n) in enumerate(((150,'f'),(890,'g'),(520,'p'),(300,'g'),(1000,'f'),(660,'r'),(60,'p'),(420,'f'),(780,'p'),(230,'r'),(940,'g'))):
            u=q-(54.98+i*.075);yy=-420+u*620+u*u*2300;ro=(i*67)%360+u*(210 if i%2 else -260)
            if u<0 or yy>H+700: continue
            if n=='f': flaske(c,x_,yy,.62,[('JESU',-222,60),('BLOD',-160,60)],.45,q,ro)
            elif n=='g': glas(c,x_,yy,.95,.5,q,ro);[draabe(c,x_-30+k*34,yy-190-k*66,15-k*2,180,R,1.8,V) for k in range(3)]
            elif n=='p': pille(c,x_,yy,.62,ro,'')
            else: rose(c,x_,yy,.8,ro)
def s_laptop(c,t):
    s=ryst(t,[(1.51,14),(1.86,26)]);k=gl(t,1.86,2.12);c.save();kam(c,1.06+.05*lin(t,1.0,2.6)+.012*puls(t),540,985,-1.5+3*k,s*math.sin(t*80),s*math.cos(t*67))
    for x,h,b,sd in((90,560,260,1),(300,820,330,2),(560,960,360,3),(800,800,330,4),(1000,600,280,5)):
        g=ud(lin(t,1.02+sd*.10,1.50+sd*.10))*(1+.10*puls(t));flamme(c,x,1500,h*g+40,b,t,sd)
    linje(c,[(-80,1500),(1160,1490)],12);[penst(c,[(q,1690+(i*53)%170),(q+170,1688+(i*53)%170)],7,V,.4,.4) for i,q in enumerate(range(-60,1100,120))];glas(c,930,1800,1.05,.6,t,0,6*k);[penst(c,[(a,b),(a+30,b-9)],15,V,.12,.12,2) for a,b in((190,1740),(262,1772),(330,1724),(420,1790))]
    c.save();c.translate(540,1310);c.rotate(-9*k);c.scale(1,1-.16*k);c.translate(-540,-1310)
    flade(c,K([(150,812),(166,796),(914,786),(932,800),(946,1290,1),(134,1300,1)]),V,B,12);c.drawPath(K([(182,832,1),(900,822,1),(912,1262,1),(170,1272,1)]),mal(B))
    flade(c,ka(236,880,846,1206,10),V,None);c.drawPath(ka(236,880,846,950,10),mal(B));c.drawPath(ka(236,880,846,950,10),mal(V,8));skr(c,'FEJL 3:16',262,934,50,V,'londrina-solid-900',0.,.03);linje(c,[(800,900),(824,930)],8);linje(c,[(824,900),(800,930)],8)
    skr(c,'Harddisken er fuld.',541,1050,82,B,'londrina-solid-900');flade(c,ka(286,1098,520,1176,14),V,B,6);flade(c,ka(556,1098,796,1176,14),B,B,6);skr(c,'Glem det',403,1154,46,B);skr(c,'Skål!',676,1154,46,V)
    if k>0:
        for p in([(620,822,1),(560,930,1),(640,1010,1),(520,1130,1),(600,1270,1)],[(560,930,1),(420,980,1),(330,1080,1)],[(640,1010,1),(790,1060,1),(905,1030,1)]): linje(c,p,20,V);linje(c,p,8,B)
    c.restore();c.save();c.translate(0,30*k);flade(c,K([(130,1312,1),(950,1306,1),(1070,1590,1),(1064,1626,1),(14,1632,1),(10,1596,1)]),V,B,12)
    for r in range(4):
        for q in range(11):
            a,b=(r+.12)/4*.62+.04,(r+.88)/4*.62+.04;f=lambda u,v:(mix(mix(130,10,v),mix(950,1070,v),u),mix(1312,1594,v)+(18*k*math.sin(q*2+r*5) if k else 0));u0,u1=(q+.55)/12,(q+1.42)/12;c.drawPath(K([(*f(u0,a),1),(*f(u1,a),1),(*f(u1,b),1),(*f(u0,b),1)]),mal(B))
    flade(c,K([(400,1512,1),(680,1511,1),(698,1580,1),(384,1581,1)]),V,B,6);c.restore()
    for x,h,b,sd in((180,300,170,11),(420,380,190,12),(700,420,200,13),(930,320,170,14)):
        g=ud(lin(t,1.51+sd%10*.05,1.9+sd%10*.05));flamme(c,x,1560,h*g+10,b*g+4,t,sd)
    c.restore()
def font(c,x,y,sk=1.,front=True,t=0.,lab=True):
    c.save();c.translate(x,y);c.scale(sk,sk)
    if not front:
        c.drawPath(kr(0,0,352,70),mal(V,20));c.drawPath(kr(0,0,352,70),mal(B));
        for i in range(3): u=((t*.9+i/3)%1);q=kr(0,8,60+u*270,10+u*50);c.drawPath(q,mal(V,7*(1-u)+2.5))
    else:
        P=K([(-352,6,1),(-300,56),(0,84),(300,56),(352,6,1),(330,120),(236,236),(96,300,1),(84,420),(110,470,1),(240,520,1),(250,580,1),(-250,580,1),(-240,520,1),(-110,470,1),(-84,420),(-96,300,1),(-236,236),(-330,120)]);flade(c,P,B,V,10)
        c.save();c.clipPath(P,doAntiAlias=True);linje(c,[(-346,60),(-290,108),(0,138),(290,108),(346,60)],9);
        for i in range(-4,5): q=i*82;yy=150-q*q*.00042*100/100*1.;linje(c,[(q-38,yy+96),(q-38,yy+48),(q-22,yy+22),(q,yy+14),(q+22,yy+22),(q+38,yy+48),(q+38,yy+96)],6)
        c.restore();linje(c,[(-98,306),(98,306)],8);linje(c,[(-90,340),(90,340)],5);linje(c,[(-238,524),(238,524)],8)
        if lab: skr(c,'VIGVAND',0,126,46,V,'londrina-solid-900',.5,.18)
    c.restore()
def bue(c,x,y,r,h,w=9):
    for q in(0,44): linje(c,[(x-r+q,y+h),(x-r+q,y),(x-(r-q)*.707,y-(r-q)*.707),(x,y-r+q),(x+(r-q)*.707,y-(r-q)*.707),(x+r-q,y),(x+r-q,y+h)],w-q*.05)
    for i in range(9): a=math.pi+i*math.pi/8;penst(c,[(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a)*(r-44),y+math.sin(a)*(r-44))],7,V,.02,.02,2)
def s_font(c,t):
    s=ryst(t,[(3.02,20),(3.62,16)]);u=gl(t,3.75,4.32);c.save();kam(c,(1.03+.012*puls(t))*mix(1,2.6,u**2),mix(540,430,u),mix(960,1240,u),0,s*math.sin(t*75),s*math.cos(t*66))
    bue(c,540,700,470,1300);braedder(c,1640,1960,540,1240,8,t,6)
    a=mix(-6,-46,ind(lin(t,2.50,3.0),2));a+=-15*ud(lin(t,3.0,3.3))+5*math.sin((t-3)*9)*math.exp(-3*(t-3)) if t>3 else 0;ra=math.radians(a);sz=.66;vx,vy=-105*sz,-1325*sz;nx,ny_=1215+vx*math.cos(ra)-vy*math.sin(ra),1690+vx*math.sin(ra)+vy*math.cos(ra)
    font(c,430,1240,1.,False,t);mand(c,nx,ny_,sz,-4,a);font(c,430,1240,1.,True,t)
    c.save();c.translate(430,1590);c.rotate(3*math.sin(t*5));linje(c,[(-70,-36),(0,-92),(70,-36)],5);flade(c,ka(-150,-38,150,52,10),V,B,7);skr(c,'IKKE DRIKKEVAND',0,22,41,B,'londrina-solid-900');c.restore()
    for i,(q,n) in enumerate(((3.0,13),(3.62,9))): splash(c,410,1215,lin(t,q,q+.62),n,250,V,i+2,1.1,1.25,B)
    g=gl(t,3.10,3.5)*(1-gl(t,3.9,4.2))
    if g>0: roeg(c,430,1190,430*g,t,5,130,26,1)
    c.restore()
def kors(c,x,y,b,h,w,col=V): linje(c,[(x,y-h/2),(x,y+h/2)],w,col);linje(c,[(x-b/2,y-h*.16),(x+b/2,y-h*.16)],w,col)
def s_kop(c,t):
    c.save();kam(c,(1.0+.05*lin(t,4.2,6.3)+.014*puls(t)),540,960,4*math.sin(t*1.1));x,y,r_=540,1372,436;c.drawPath(kr(x,y,r_+44),mal(V));c.drawPath(kr(x,y,r_+26),mal(B));c.drawPath(kr(x,y,r_+8),mal(V));c.drawPath(kr(x,y,r_-8),mal(B));c.save();c.clipPath(kr(x,y,r_-7),doAntiAlias=True)
    for i in range(5):
        u=(t*.55+i/5)%1;q=[(x+math.cos(a)*u*r_*1.1,y+math.sin(a)*u*r_*1.1) for a in np.linspace(i*1.3,i*1.3+4.3,40)];penst(c,np.array(q),12*(1-u)+3,V,.2,.2,ra=True)
    v=T('vin',1);u=lin(t,v-.02,v+1.05);w=gl(t,T('vin',4)-.02,T('vin',4)+.30)
    if t>v-.30 and u<=0: k=lin(t,v-.3,v);c.drawPath(kr(x,y,mix(170,26,k)),mal(V,16));c.drawPath(kr(x,y,mix(170,26,k)),mal(R))
    if u>0:
        q=[]
        for a in np.linspace(0,6.2832,150,endpoint=False):
            rr=(30+330*ud(u,2)+240*w)*(1+(.17*math.sin(3*a+1+t)+.12*math.sin(5*a-t*1.4)+.10*math.sin(8*a+t*2))*(1-w)*ud(u*2)+.02*math.sin(12*a-t*5));dr=a+u*1.1*(1-w);q.append((x+math.cos(dr)*rr,y+math.sin(dr)*rr))
        P=poly(q);c.drawPath(P,mal(V,18));c.drawPath(P,mal(R))
        for i in range(3): e=lin(t,v+i*.12,v+.7+i*.12);(c.drawPath(kr(x,y,40+e*(r_+20)),mal(V if i%2==0 else R,9*(1-e)+2)) if 0<e<1 else None)
    k=gl(t,T('vin',3)-.03,T('vin',3)+.12)
    if k>0:                                                                          # vinduets spejling: korset staar tilbage i roedt
        c.save();c.translate(x-10,y+10);c.rotate(-7+math.sin(t*3)*2);c.scale(1,mix(.05,1,k))
        for sx,sy,bb,hh in((-1,-1,1,.62),(1,-1,1,.62),(-1,1,1,1.25),(1,1,1,1.25)):
            x0,x1=sx*36,sx*(36+176*bb);y0,y1=(-96+sy*34),(-96+sy*(34+230*hh));wv=lambda X,Y:(X+math.sin(Y*.03+t*7)*8,Y+math.sin(X*.028-t*6)*6);c.drawPath(K([(*wv(x0,y0),1),wv((x0+x1)/2,y0),(*wv(x1,y0),1),wv(x1,(y0+y1)/2),(*wv(x1*.96,y1),1),wv((x0+x1)/2,y1),(*wv(x0,y1),1),wv(x0,(y0+y1)/2)]),mal(V))
        c.restore()
    c.restore();c.restore()
def s_lige(c,t):
    b=T('lige',4);s=ryst(t,[(b,20)]);c.save();kam(c,1.02+.012*puls(t)+.05*gl(t,b-.1,b+.2),540,1000,0,s*math.sin(t*75),s*math.cos(t*66))
    for i in range(12):                                                              # hoejdemaalet paa vaeggen
        yy=930+i*96;m=i%2==0;linje(c,[(0,yy),(70 if m else 40,yy)],7);linje(c,[(W-(70 if m else 40),yy),(W,yy)],7)
        if m: skr(c,str(190-i*5),84,yy+15,42,V,'londrina-solid-400',0.);skr(c,str(190-i*5),W-84,yy+15,42,V,'londrina-solid-400',1.)
    u=gl(t,6.22,6.55);v=gl(t,T('lige',1)-.05,T('lige',1)+.30);yh=1066
    q=np.linspace(0,W*gl(t,7.0,7.4),60);[linje(c,[(a,yh),(a+24,yh)],6) for a in q[::2]] if t>7.0 else None
    hop=16*puls(t,6)
    mand(c,mix(-300,290,ud(u)),1346+hop*.3,.62,-3*puls(t),0,True);xj=mix(1400,790,ud(v));mand(c,xj,1346+hop*.3,.62,-3*puls(t),0,False,haar=True)
    g=gl(t,T('lige',1)+.15,T('lige',1)+.45);glorie(c,xj-70,1046-14*math.sin(t*4),134,t,g,.26);straaler(c,xj-70,1046,176,230,14,t,12,V,math.pi/14) if g>=1 else None
    g=fj(t-b+.02) if t>b-.02 else 0
    if g>0:
        glorie(c,360,1046-14*math.sin(t*4+1),134,t,g,.26);straaler(c,360,1046,176,230*min(g,1.1),14,t,12,V,0)
    k=lin(t,7.05,b);k=ind(k,2.2);d=mix(230,0,k)-(18*math.sin((t-b)*22)*math.exp(-8*(t-b)) if t>b else 0)
    haand(c,452-d,1700+d*.3,1.02,-6+k*10,True,ting=lambda c:glas(c,0,120,1.06,.55,t,0,8*math.exp(-3*max(0,t-b))));haand(c,628+d,1700+d*.3,1.02,6-k*10,False,ting=lambda c:glas(c,0,120,1.06,.55,t+1,0,8*math.exp(-3*max(0,t-b))))
    if t>b: straaler(c,540,1490,50+240*lin(t,b,b+.3),120+330*lin(t,b,b+.3),13,t,18*(1-gl(t,b+.15,b+.4))+.1,V) if t<b+.4 else None;splash(c,540,1455,lin(t,b,b+.7),10,240,R,4,1.,1.1,V)
    c.restore()
    g=fj(t-b)
    if g>0:
        c.save();c.translate(540,1226);c.scale(g*.86,g*.86)
        for yy in(-26,26): linje(c,[(-58,yy),(58,yy)],58,B);linje(c,[(-58,yy),(58,yy)],28,V)
        c.restore()
def hals(c,hrot,p,t,w=26):
    """roentgen: mund -> hals -> mave i kroppens maal; p = hvor langt pillen er (0-1)"""
    a=hp(800,1030,hrot);b=hp(905,1090,hrot);q=pkt([a,b,(1000,1170),(1040,1330),(1050,1560),(1040,1760)],False,14);d=np.gradient(q,axis=0);l=np.hypot(*d.T);n=np.stack([-d[:,1]/l,d[:,0]/l],1);s=np.linspace(0,1,len(q));bul=62*np.exp(-((s-p)/.085)**2);br=(w+bul)[:,None]
    M=K([(1010,1740),(940,1800),(890,1910),(930,2040),(1060,2090),(1180,2030),(1190,1900),(1110,1800),(1075,1740)]);P=poly(np.concatenate([q+n*br,(q-n*br)[::-1]]))
    c.drawPath(M,mal(V,16));c.drawPath(P,mal(V,16));c.drawPath(M,mal(B));c.drawPath(P,mal(B));return q,M,P
def vindue(c,t,y1,neg=False):
    """coverets store hvide vindue med gardiner, karm og flasker"""
    c.drawPath(ka(-300,-300,W+300,y1),mal(V));c.drawPath(ka(-300,y1,W+300,H+400),mal(B))
    for yy in(34,66): linje(c,[(-200,y1+yy),(W+200,y1+yy)],8)
    for x,s_ in((250,.34),(905,.30)): flaske(c,x,y1+16,s_,(),0,t,lab=False,hals=False)
    for p in([(-60,y1+250),(180,y1+170),(420,y1+210),(620,y1+160),(900,y1+220),(1160,y1+170)],[(60,y1+330),(300,y1+280),(520,y1+320)],[(700,y1+300),(860,y1+270),(1040,y1+320)]): penst(c,p,10,V,.3,.3)
    gardin(c,-150,96,-60,y1+130,t,4,fold=4);gardin(c,W-96,W+150,-60,y1+130,t,8,fold=4)
def s_svaer(c,t):
    a,b,d=T('pille',2),T('pille',3),T('pille',4);s=ryst(t,[(a,24),(d,18)]);c.save();kam(c,1.0+.05*lin(t,8.4,10.1)+.012*puls(t),540,1040,0,s*math.sin(t*75),s*math.cos(t*66))
    vindue(c,t,1500)
    hr=mix(0,62,fj(t-8.52,6,9));m=gl(t,8.7,8.95);mand(c,640,1330,.80,hr,0,False,m,mf=V)
    k=ud(lin(t,8.55,a),2);x,y=mix(-260,300,k),mix(700,1062,k)
    for q in(a,d):
        if t>q: x-=70*math.sin(min(1,(t-q)*3.4)*math.pi)*math.exp(-1.5*(t-q));y-=60*math.sin(min(1,(t-q)*3.4)*math.pi)
    P=lambda c:(flade(c,K([(-520,176),(-300,140),(-180,96),(-160,60,1),(168,60,1),(150,96),(60,118),(-60,120),(-180,134),(-300,176),(-520,214)]),B,V,9),pille(c,4,0,1.08,0,'SANDHED'))
    c.save();c.translate(x-40,y-30);c.rotate(18);P(c);c.restore()
    for q in(a,d):
        if q<t<q+.35: straaler(c,452,1080,60+150*(t-q)/.35,120+260*(t-q)/.35,12,t,20*(1-(t-q)/.35)+.5,B)
    c.restore()
def krukke(c,x,y,s,rot,t):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);flade(c,ka(-190,-470,190,0,46),B,V,10);flade(c,ka(-206,-590,206,-456,22),V,B,8)
    for i in range(-8,9): penst(c,[(i*24,-576),(i*24,-470)],7,B,.1,.1,2)
    c.drawPath(ka(-186,-400,186,-66,4),mal(V));skr(c,'SANDHEDEN',0,-318,82,B,'londrina-solid-900');linje(c,[(-150,-292),(150,-292)],6,B);skr(c,'500 mg',0,-236,58,B,'londrina-solid-900');skr(c,'Sluges hel.',0,-178,46,B);skr(c,'Må ikke tages',0,-132,42,B);skr(c,'med rødvin.',0,-90,42,B);c.restore()
def s_pille(c,t):
    a,b=T('pille',7),T('pille',8);s=ryst(t,[(a,10),(b,30)]);c.save();kam(c,1.0+.04*lin(t,9.9,12.1)+.012*puls(t),540,1050,-2+2*lin(t,9.9,12),s*math.sin(t*75),s*math.cos(t*66))
    linje(c,[(-60,1560),(540,1552),(1150,1562)],12);[penst(c,[(q,1600+(i%3)*70),(q+190,1602+(i%3)*70)],7,V,.4,.4) for i,q in enumerate(range(-40,1100,150))]
    flaske(c,930,1552,1.0,[('JESU',-222,60),('BLOD',-160,60)],.5,t,3*math.sin(t*2));[penst(c,[(q,1650+(q*7)%130),(q+34,1640+(q*7)%130)],17,V,.12,.12,2) for q in(130,300,420,610,780,960)]
    k=gl(t,a-.16,a+.12);krukke(c,mix(520,300,k),1552-60*math.sin(k*math.pi),1.12*(1+.03*puls(t)),-58*k,t)
    if t>a:
        u=lin(t,a+.02,b);x=mix(560,700,u);y=mix(1180,1476,ind(u,2))-210*math.sin(u*math.pi)*(1-u*.4);r=mix(-60,368,u);w=t-b
        if w>0: y-=70*abs(math.sin(min(w*5.2,2*math.pi)))*math.exp(-5*w);r=368+9*math.sin(w*16)*math.exp(-6*w)
        if w>0:
            for g in range(9): q=-2.9+g*.33;l=90+150*((g*37)%10)/10;penst(c,[(700+math.cos(q)*60,1562-math.sin(q)*14),(700+math.cos(q)*l,1566-math.sin(q)*l*.35),(700+math.cos(q+.18)*l*1.7*ud(w*5),1572-math.sin(q+.1)*l*.62*ud(w*5))],10,V,.02,.7)
        pille(c,x,y,1.36,r,'HÅRD')
        if 0<w<.4: straaler(c,700,1500,150+260*w,260+700*w,14,t,18*(1-w/.4)+.5)
    c.restore()
def hv(q,i): d=q[min(i+1,len(q)-1)]-q[max(i-1,0)];return math.degrees(math.atan2(d[1],d[0]))
def ned_p(t):
    """hvor langt nede i halsen pillen sidder; den hopper ned paa hvert ord og glider tilbage"""
    G=[T('ned',i) for i in range(7)];return .26+sum(d*math.exp(-5.5*(t-q))*math.sin(min(1,(t-q)*6)*math.pi/2) for q,d in((G[0],.03),(G[2],.02),(G[4],.10),(G[5],.12),(G[6],.17)) if t>q)
def ned_ting(c,t):
    """roentgensedlen og NED-pilen; begge falder ned og ud, naar han faar den ned"""
    G=[T('ned',i) for i in range(7)];k=fj(t-G[2]+.03,6,12);f=ind(lin(t,G[6]+.10,G[6]+.52),2)
    if k>0 and f<1:
        c.save();c.translate(222-60*f,1610+620*f);c.rotate(-4+1.2*math.sin(t*5)-38*f);c.scale(k,k);flade(c,ka(-190,-142,190,142,10),V,B,9);c.drawPath(ka(-190,-142,190,-74,10),mal(B));c.drawPath(ka(-190,-142,190,142,10),mal(V,9));skr(c,'RØNTGEN',0,-90,54,V,'londrina-solid-900',m=.05);skr(c,'Fremmedlegeme:',0,-26,46,B);skr(c,'SANDHEDEN',0,46,74,B,'londrina-solid-900');skr(c,'sidder fast',0,104,50,R if t>G[4] else B,'londrina-solid-900');c.restore()
    k=gl(t,G[6]-.05,G[6]+.08);f=ind(lin(t,G[6]+.20,G[6]+.60),2)
    if k>0 and f<1:
        c.save();c.translate(930,1330+20*math.sin(t*12)+800*f);c.scale(1.25*k,1.25*k);flade(c,K([(-46,-150,1),(46,-150,1),(46,10,1),(104,10,1),(0,140,1),(-104,10,1),(-46,10,1)]),V,B,9);c.save();c.rotate(90);skr(c,'NED',-60,24,74,B,'londrina-solid-900');c.restore();c.restore()
def s_ned(c,t):
    G=[T('ned',i) for i in range(7)];s=ryst(t,[(G[4],10),(G[5],12),(G[6],24)]);c.save();kam(c,1.0+.03*lin(t,12,13.7)+.012*puls(t),540,1050,0,s*math.sin(t*75),s*math.cos(t*66));p=ned_p(t)
    x,y,z=560,1190,.96;mand(c,x,y,z,62,0,False,.25);c.save();c.translate(x,y);c.scale(z,z);c.translate(-PIV[0],-PIV[1]);q,M,P=hals(c,62,p,t);i=int(p*(len(q)-1));d=q[min(i+1,len(q)-1)]-q[max(i-1,0)];pille(c,q[i][0],q[i][1],.78,math.degrees(math.atan2(d[1],d[0])),'')
    for sg in(-1,1): g=math.sin(t*21)*8;penst(c,[(q[i][0]+sg*(120+g),q[i][1]-60),(q[i][0]+sg*(146+g),q[i][1]),(q[i][0]+sg*(120+g),q[i][1]+60)],13,V,.3,.3)
    c.restore();ned_ting(c,t);c.restore()
def bobler(c,t,t0,n=26,seed=4):
    """luftbobler, der stiger op gennem vinen"""
    r=rng(seed)
    for i in range(n):
        a=t0+r.uniform(0,.75);x=r.uniform(40,1040);q=r.uniform(11,46);v=r.uniform(900,1700);y=H+60-(t-a)*v
        if t>a and y>-80: x+=math.sin(t*7+i)*16;c.drawPath(kr(x,y,q),mal(B,13));c.drawPath(kr(x,y,q),mal(V,7));penst(c,[(x-q*.5,y-q*.1),(x-q*.32,y-q*.42),(x+q*.05,y-q*.55)],6,V,.3,.3)
def s_taar(c,t):
    a,b,j=T('taar',3),T('taar',4),T('taar',5);s=ryst(t,[(a,14),(b,14),(j,26)]);z=mix(.96,.62,gl(t,13.72,14.5));x,y=mix(560,650,gl(t,13.7,14.5)),mix(1190,1150,gl(t,13.7,14.5));c.save();q0=gl(t,13.68,14.5);kam(c,1.0+.03*(1-q0)+.012*puls(t),540,mix(1050,960,q0),0,s*math.sin(t*75),s*math.cos(t*66))
    w=lambda px,py:(x+(px-PIV[0])*z,y+(py-PIV[1])*z);mx,my=w(*hp(775,1015,62));u=ud(lin(t,a-.22,a+.06),2);n=.02+.42*gl(t,a+.25,b+.1)+.56*gl(t,b+.05,j+.05);p=mix(ned_p(t),1.05,ind(lin(t,a,a+.42),1.6))
    g=ud(lin(t,13.70,a-.1));ro=mix(92,121,gl(t,14.0,a-.02))+1.5*math.sin(t*7);rr=math.radians(ro);fx,fy=mx-46-mix(700,0,g),my-168;c.save();c.translate(fx-math.sin(rr)*640*.98,fy+math.cos(rr)*640*.98);c.rotate(ro);flaske(c,0,0,.98,[('JESU',-222,60),('BLOD',-160,60)],mix(.9,.25,lin(t,a,16)),t);c.restore()
    mand(c,x,y,z,62,0,False,1.,niv=n if t>a+.2 else None,t=t)
    if t<b+.2: c.save();c.translate(x,y);c.scale(z,z);c.translate(-PIV[0],-PIV[1]);q,M,P=hals(c,62,min(p,.99),t,30) if n<.25 else (None,None,None);(c.drawPath(P,mal(R)) if t>a else None,pille(c,*q[int(min(p,.99)*(len(q)-1))],.78,hv(q,int(min(p,.99)*(len(q)-1))),'')) if q is not None else None;c.restore()
    if u>0: straale(c,mx-40,my-160,mx+4,mix(my-160,my+14,u),26,48,t,R,.5);splash(c,mx,my,(t*2.1)%1,6,120,R,int(t*2.1),1,.8,V)
    if t>j:
        k=lin(t,j,j+.4);straaler(c,x-20,y-60,300+300*k,420+640*k,16,t,20*(1-k)+.5) if k<1 else None
    ned_ting(c,t);c.restore();v=gl(t,16.35,17.18)
    if v>0: yy=mix(H+80,-120,v);P=poly([(q,yy+math.sin(q*.011+t*8)*34+math.sin(q*.023-t*11)*16) for q in range(-20,W+30,18)]+[(W+20,H+60),(-20,H+60)]);c.drawPath(P,mal(V,26));c.drawPath(P,mal(R));c.save();c.clipPath(P,doAntiAlias=True);bobler(c,t,16.55);c.restore()

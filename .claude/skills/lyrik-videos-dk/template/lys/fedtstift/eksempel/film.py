"""TJEP (Benny Jamz, KESI). Alt, han har, er et sort-hvidt foto. Alt, han drømmer om, bliver tegnet ovenpå med én gul streg."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.realpath(__file__))))          # motoren: pen.py og base.py
from base import *
from pen import kurve,lin,ring,flueben,kryds,kruse,boks,gnist,stjerne,hjerte,pil,krone,vinge,fart,traad,flyt,saet,quad,skriv,hent,taet
N=1656
G=GUL; SEDB=(1082,460)
@functools.lru_cache(20)
def streger(n): return hent(f'{HER}/st/{n}.npz')
def sedl(p_,hel=True):
    """1000-kr.-sedlen som streg på en firkant"""
    return quad(p.tusind() if hel else boks((0,0),(1082,0),(1082,460),(0,460),over=10),SEDB,p_)
def sedfirkant(x,y,b,rot=0.,h=None):
    h=h or b*.425; c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot)); return [(x+c*u-s*v,y+s*u+c*v) for u,v in ((-b/2,-h/2),(b/2,-h/2),(b/2,h/2),(-b/2,h/2))]
memo={}
def en(k,f):
    if k not in memo: memo[k]=f()
    return memo[k]
# ================================================================ scenerne: (fra, til, funktion). t er altid filmens tid
def hkam(t):          # hånden er både det første og det sidste billede: ét kamera hen over loopet
    u=t if t<20 else t-TS; return kam(t,.93+.045*(u+1.2)/3.3,-10+8*u,-170-14*u,-1.2+.8*u)
def s_haand(t):
    M=hkam(t); I=billede('haand',M); q=[(265,1130),(1085,985),(1132,1310),(312,1455)]
    T=en('h',lambda:[Tegning([traad((-80,1900),(265,1130),-.25,1,80)]+boks(*q),.22,.92,11,to=3),Tegning(skriv('til: mig',345,1262,92,rot=-10),.80,1.12,7),
        Tegning(skriv('1.000.000,-',430,1392,128,rot=-10),1.20,1.46,9),Tegning([kurve((860,1175),(900,1110),(925,1180),(955,1105),(985,1165),(1015,1090),(1060,1120),(1110,1070)),lin((850,1205),(1090,1162))],1.50,1.70,7),Tegning([flueben(700,1290,560)],1.80,2.02,24,to=5)])
    return tegn(I,T,t,M)
def bankplade(n,farve):
    """banken på mobilens skærm: hjørnerne følger mobilen, og den hvide skærm er selv masken"""
    def lav():
        a=cv2.imread(f'{HER}/pl/bank_{n}.png'); f=cv2.imread(f'{HER}/pl/telefon_f.jpg'); g=cv2.cvtColor(f,6); lab=(g>225).astype(np.uint8); k,l,st,_=cv2.connectedComponentsWithStats(lab); i=1+int(np.argmax(st[1:,4])); m=(l==i).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); y,x=np.where(m>0); x0,x1,y0,y1=np.percentile(x,.5),np.percentile(x,99.5),y.min(),y.max(); m=cv2.GaussianBlur(m*255,(0,0),1.)
        q=cv2.warpPerspective(a,cv2.getPerspectiveTransform(f32([(0,0),(1179,0),(1179,2556),(0,2556)]),f32([(x0-2,y0-1),(x1+3,y0-5),(x1+1,y1),(x0-4,y1+3)])),(1350,2400),flags=cv2.INTER_AREA)
        if farve: b=f*f32((.86,.90,.98)); u=b*(1-m[...,None]/255.)+q*(m[...,None]/255.); return np.clip(u,0,255).astype(np.uint8)[...,::-1].copy()
        g=pl('telefon').astype(f32); u=cv2.cvtColor(q,6).astype(f32)*.80; return np.clip(g*(1-m/255.)+u*(m/255.),0,255).astype(np.uint8)
    return en('bank'+n+str(farve),lav)
def s_telefon(t):
    i=sum(t>=x-.05 for x in (3.65,3.97,4.27)); u=(t-2.1)/3; M=kam(t,(.98,1.10,1.22,1.36)[i]+.05*u,(-10,-30,10,-10)[i],(40,10,-10,-60)[i]-30*u,(-1,1.5,-2,1)[i]); g=bankplade('a',0); I=tre(vp(g,M)); a='telefon'
    T=en('t',lambda:[Tegning([traad((-60,700),(450,1075),.12,1,60),kruse((480,1062),(790,1056),9,50)],2.18,2.50,9,ud=(4.02,4.25)),Tegning(skriv('1.000.000',395,1010,118,rot=-3),2.50,3.02,9,ud=(3.66,4.0)),Tegning([ring(640,1010,330,125,-3)],2.98,3.22,9,ud=(3.62,3.86))])
    I=tegn(I,T,t,M); X=[]          # for hvert "tjep" flyver én seddel ud af mobilen på sine egne vinger
    for k,(t0,vx,vy,rot) in enumerate(((3.65,-620,-520,-16),(3.97,640,-420,15),(4.27,-60,-900,-5))):
        a=t-t0+.05
        if a<=0 or a>1.05: continue
        s=.42+.75*ud_(a/.45); w=int(t*12)%4; fl=(0,1,2,1)[w]; S_=en(('ts',fl),lambda:(sedl(sedfirkant(0,0,520)),vinge(-160,-70,400,-1,-34+fl*20)+vinge(160,-70,400,1,34-fl*20)))
        x,y=640+vx*(a*1.15+.5*a*a),1480+vy*(a*1.0+1.4*a*a)
        X+=[Tegning(flyt(S_[0],x,y,s,rot),0,0,8,to=2),Tegning(flyt(S_[1],x,y,s,rot),0,0,10)]+([Tegning(flyt(fart(0,190,330,4,260,90,k+3),x,y,s,rot),0,0,10)] if a>.08 else [])
    return tegn(I,X,t,M)
RAEK=((560,'jet'),(1010,'yacht'),(1460,'merc'))
def blokkam(t,a): u=t-a; return kam(t,.98+.022*u,6-5*u,-10-6*u,-1.6+.5*u)
def s_blok(t):
    M=blokkam(t,5.1); I=billede('blok',M)
    T=en('b',lambda:[Tegning([traad((-40,300),(260,640),.2,1,70)]+saet(streger('jet')[:34],500,800,580,-4),5.12,5.60,5.5),Tegning(saet(lystyacht(),505,1215,520,-3),5.52,5.86,7),Tegning(saet(streger('merc')[:34],505,1635,480,-3),5.80,6.10,5.5),
        *[Tegning([flueben(985,y,330)],t0-.03,t0+.14,24,to=5) for y,t0 in ((800,6.07),(1215,6.40),(1635,6.70))]])
    return tegn(I,T,t,M)
def s_kasse(t):
    u=t-6.9; M=kam(t,1.04+.05*u,0,-70,1-.8*u); f=blod(d_(t,7.30,7.72)); I=tre(vp(pl('kasse'),M))
    T=en('k',lambda:[Tegning([traad((1300,300),(620,560),.2,1,80)]+sedl(sedfirkant(560,740,560,-12)),6.94,7.24,8),Tegning(pil((600,910),(560,1040),(590,1210),h=80),7.24,7.42,15,to=4)])
    T2=en('k2',lambda:[Tegning([ring(560,1660,480,250,-3)]+gnist(1130,1240,90,8),7.42,7.70,11)])
    M2=M.copy(); M2[:,2]+=M[:,:2]@f32([20*f,330*f]); return tegn(tegn(I,T,t,M2 if t>7.3 else M),T2,t,M)
def s_loeb(t):
    i=sum(t>=x-.05 for x in (8.45,8.76,9.09)); u=(t-7.8); M=kam(t,(.90,1.0,1.12,1.02)[i]+.02*u,(0,20,60,-20)[i]-10*u,(40,110,190,60)[i],(0,-2,2,-1)[i]); Mf=M.copy(); f=ind_(d_(t,9.55,10.2)); Mf[:,2]+=(-1500*f,-900*f); T0=en('l0',lambda:[Tegning(fart(640,1230,760,4,430,-6,5),8.44,8.62,14,to=3),Tegning(fart(560,820,860,4,360,-6,8),8.75,8.92,14,to=3),Tegning(fart(700,1880,800,4,260,-6,9),9.08,9.26,16,to=3)]); I=billede('loeb',M,Mf,lambda I: tegn(I,T0,t,M),fg=1 if f>0 else None)
    v=math.sin((t-8.4)*21)*(12 if t>8.4 else 0); T=[en('l1',lambda:Tegning([traad((1500,700),(935,1560),.15,1,80)],7.88,8.10,12,ud=(8.3,8.5)))]+[en(('l2',int(v//4)),lambda:Tegning(vinge(935,1570,470,1,4+v),8.02,8.36,14,to=4))]; return tegn(I,T,t,Mf)
ind_=lambda x: kl(x)**3
def s_venner(t):
    u=t-10.2; M=kam(t,1.0+.05*u,-4*u,-75+20*u,.6-.6*u); Mf=kam(t,1.0+.075*u,-6*u,-75+24*u,.6-.6*u); I=billede('venner',M,Mf)
    T=en('v',lambda:[Tegning([traad((-50,900),(330,1180),.15,1,60)]+krone(462,1130,230,140),10.25,10.62,11,to=3),*[Tegning(sedl(sedfirkant(x,y,300,r),False)+quad(skriv('1000',300,330,300),SEDB,sedfirkant(x,y,300,r)),t0,t0+.16,7) for x,y,r,t0 in ((560,1985,-28,10.92),(660,1950,-6,11.05),(760,1975,16,11.18))],
        Tegning([lin((428,1640),(470,1590),(470,1850)),lin((420,1852),(530,1848))],11.48,11.66,20,to=5),Tegning([ring(690,1560,560,480,-3,1.08)],11.58,11.95,10)])
    return tegn(I,T,t,Mf)
DAT=((375,500),(900,500),(375,890),(915,890),(380,1285),(915,1290),(380,1670),(915,1670))
def s_kalender(t):
    u=t-12.; f=blod(d_(t,13.25,13.8)); M=kam(t,1.02+.03*u+4.2*f**2.2,(380-675)*blod(f*1.3)+0,(2065-1200)*blod(f*1.3),-2+1.2*u); I=tre(vp(pl('kalender'),M))
    T=en('ka',lambda:[Tegning(kryds(x,y,230,210),12.06+i*.075,12.06+i*.075+.13,15,to=4) for i,(x,y) in enumerate(DAT)]+[Tegning([ring(380,2050,260,240,0,2.2,glid=.10)],12.68,12.98,18,to=5)])
    return tegn(I,T,t,M)
def s_is(t):
    u=t-13.8; M=kam(t,1.0+.10*u,-10,40,-3+4*u); I=billede('is',M)*1.12
    T=en('i',lambda:[Tegning(stjerne(x,y,r) if 0 else [stjerne(x,y,r)],t0,t0+.10,9) for x,y,r,t0 in ((725,1555,130,14.08),(1000,1580,150,14.24),(330,1190,100,14.38),(560,1330,110,14.52),(1120,1040,110,14.57),(780,1140,90,14.62))]+[Tegning([kurve((225,1000),(420,1240),(300,1400),(620,1500),(520,1700),(900,1760),(760,1950),(1300,2150))],14.42,14.72,13,to=4)])
    return tegn(I,T,t,M)
def s_ski(t):
    u=t-14.7; M=kam(t,1.0+.02*u,40-30*u,20,-3); Mf=kam(t,1.02+.06*u,60-70*u,10-50*u,-3+3*math.sin(u*9)); I=billede('ski',M,Mf)
    P=[(180,560),(430,700),(330,880),(560,1000)]; T=en('s',lambda:[Tegning([kurve((100,420),(520,560),(180,760),(480,980),(260,1280),(560,1560),(330,1800),(820,1830),(620,2060),(1350,2300))],14.72,15.30,16,to=5),*[Tegning([lin((x,y),(x+6,y-l)),lin((x+6,y-l),(x+s*92,y-l+34),(x+8,y-l+74))],t0,t0+.12,13) for x,y,l,s,t0 in ((560,640,210,1,15.05),(150,900,240,-1,15.12),(250,1470,290,-1,15.22),(280,2000,330,-1,15.32),(1060,1990,330,1,15.42))]])
    b=billede('ski',M,Mf); return tegn(I,T,t,M)
def s_dame(t):
    v=t>=17.2; u=t-15.9; M=kam(t,(1.0+.03*u) if not v else 1.12+.03*u,20,(20 if not v else -40),0); Mf=kam(t,(1.0+.045*u) if not v else 1.12+.05*u,20,(20 if not v else -40),0); I=billede('dame',M,Mf,lambda I: None)
    T=en('d',lambda:[*[Tegning([kurve((x,y),(x+s*50,y-60),(x+s*20,y-130),(x+s*90,y-190),(x+s*50,y-260))],t0,t0+.2,14,to=4,ud=(17.02,17.2)) for x,y,s,t0 in ((330,640,-1,16.55),(1080,640,1,16.62))],Tegning([lin((455,905),(660,965)),lin((985,900),(790,955))],16.70,16.88,16,to=4,ud=(17.05,17.2)),
        Tegning([hjerte(588,1040,235)],17.24,17.40,17,to=5),Tegning([hjerte(858,1026,225)],17.38,17.52,17,to=5),Tegning([kurve((470,1255),(560,1360),(730,1400),(900,1345),(975,1240))],17.50,17.64,14,to=4),
        Tegning([kurve((390,660),(400,500),(560,400),(720,385),(900,405),(1030,500),(1050,660)),kurve((380,662),(700,600),(1060,662),(1200,740),(1160,780),(700,690),(380,725))],17.52,17.76,14,to=4),Tegning(skriv('FAN',560,585,190),17.80,18.0,15)])
    return tegn(I,T,t,Mf)
def s_stabl(t):
    u=t-18.; M=kam(t,1.0,0,20-130*blod(d_(t,18.3,19.1)),-1.5); I=en('bordet',bordet).copy(); I=tre(vp(I,M))
    def bundt(i):
        y=1640-i*128; x=675+(-1)**i*(14+i*3); b=640; d=70; return [kurve((x-b/2,y),(x-b/2,y+100)),kurve((x-b/2,y+100),(x+b/2-60,y+116),(x+b/2-50,y+116)),kurve((x+b/2-50,y+116),(x+b/2-50,y+12)),kurve((x-b/2,y),(x+b/2-50,y+12)),kurve((x-b/2,y),(x-b/2+d,y-46),(x+b/2+20,y-34),(x+b/2-50,y+12)),kurve((x+b/2+20,y-34),(x+b/2+20,y+64),(x+b/2-50,y+116)),lin((x-60,y+4),(x-60,y+106)),lin((x+50,y+7),(x+50,y+110))]+skriv('1000',x-265,y+88,82)
    T=en('st',lambda:[Tegning(([traad((1400,1500),(355,1640),.1,1,80)] if i==0 else [])+bundt(i),18.10+i*.155,18.10+i*.155+(.24 if i==0 else .17),8.5) for i in range(8)]); return tegn(I,T,t,M)
def bordet():
    """et bord i mørke med den eneste rigtige seddel, han har: en 50'er"""
    a=cv2.imread(SK+'/ting/maerker/foto/seddel-50.webp',-1); a=a if a.shape[2]==4 else np.dstack([a,np.full(a.shape[:2],255,np.uint8)]); h,w=a.shape[:2]; g=cv2.cvtColor(a[...,:3],6).astype(f32)*.78; m=a[...,3].astype(f32)/255; k=pl('kasse')[2060:2400].astype(f32); y,x=np.mgrid[0:2400,0:1350].astype(f32)
    tr=cv2.resize(cv2.GaussianBlur(cv2.cvtColor(cv2.imread('../fo/kasse.jpg')[2650:2990,200:1900],6),(0,0),1.2),(1350,900),interpolation=cv2.INTER_CUBIC).astype(f32); P=np.zeros((2400,1350),f32); P[1500:]=np.clip((tr-tr.mean())*1.5+62,6,150); P*=np.clip((y-1470)/120,0,1); P+=10*np.clip(1-y/1500,0,1); lys=np.exp(-(((x-640)/560)**2+((y-1850)/420)**2)); P*=.25+1.35*lys
    D=f32([(385,1700),(905,1668),(1010,1890),(400,1935)]); V=cv2.getPerspectiveTransform(f32([(0,0),(w,0),(w,h),(0,h)]),D); G_=cv2.warpPerspective(g,V,(1350,2400),flags=cv2.INTER_AREA); m=cv2.warpPerspective(m,V,(1350,2400)); s=cv2.GaussianBlur(np.roll(m,(16,10),(0,1)),(0,0),13); P=P*(1-.75*s); P=P*(1-m)+G_*m*(.45+.75*lys); return np.clip(P,0,255).astype(np.uint8)
def s_dronning(t):
    u=t-19.2; z=1.0+.03*u; n=t>=20.40; M=kam(t,z+(.12 if n else 0),40,20-(20 if n else 0),(-3+1.5*u) if not n else 2); I=billede('dronning',M)*1.08
    T=en('dr',lambda:[Tegning([ring(610,1290,470,640,2,1.05)],19.24,19.55,12,to=3,ud=(20.25,20.42)),Tegning([lin((360,740),(905,1840))],20.42,20.54,34,to=8),Tegning([lin((1010,700),(330,1860))],20.52,20.64,34,to=8)])
    return tegn(I,T,t,M)
def s_tacho(t):
    u=t-21.3; i=t>=21.92; M=kam(t,(1.25 if not i else 1.72)+.05*u,(20 if not i else 62),(60 if not i else -60),1.5-1.2*u); I=billede('tacho',M)*1.05
    T=en('ta',lambda:[Tegning([lin((528+k*66,1352),(576+k*66,1350))],21.68+k*.05,21.68+k*.05+.05,11) for k in range(5)]+[Tegning([ring(908,1274,32,44,4,1.1,start=-1.8)],21.95,22.12,15,to=2),Tegning([lin((880,1350),(940,1348))],22.10,22.16,11),Tegning([ring(715,1290,285,125,-2,1.1)],22.20,22.45,10,to=3),Tegning(skriv('OLI',560,1560,190,rot=-4)+[kurve((540,1600),(760,1580),(960,1590))],22.40,22.72,14,to=3)])
    return tegn(I,T,t,M)
def s_moenter(t):
    v=t>=23.75; u=t-23.1; M=kam(t,(.98+.04*u) if not v else 1.30+.04*u,(0 if not v else 20),(30 if not v else 190),(-1.5+u) if not v else 1.5-u); I=tre(vp(en('mo',danskemoenter),M))
    T=en('m',lambda:[Tegning([traad((1400,250),(250,960),.1,1,90)]+sedl([(190,1070),(1120,870),(1200,1340),(275,1555)]),23.12,23.62,8,to=2,ud=(23.72,23.95)),
        Tegning([ring(478,1490,215,195,8)],23.80,23.98,12,to=3),Tegning([ring(830,1455,250,170,6)],24.0,24.16,12,to=3),Tegning([kruse((250,1330),(1100,1620),13,420,4)],24.62,24.98,22,to=6)])
    return tegn(I,T,t,M)
def danskemoenter():
    """de to store mønter i hånden bliver til en dansk 5-krone og 2-krone (rigtige møntfotos, samme lys)"""
    g=pl('moenter').astype(f32); og=g.copy()
    for f,c,ak,rot,lys in (('moent-5kr',(478,1487),(163,128),16,.78),('moent-2kr',(815,1450),(196,98),8,.80)):
        a=cv2.imread(SK+f'/ting/maerker/foto/{f}.webp',-1); h,w=a.shape[:2]; a=a if a.shape[2]==4 else np.dstack([a,cv2.ellipse(np.zeros((h,w),np.uint8),(w//2,h//2),(w//2-3,h//2-3),0,0,360,255,-1)]); q=cv2.cvtColor(a[...,:3],6).astype(f32); q=np.clip((q-q.mean())*1.25+118,0,255); al=a[...,3].astype(f32)/255; R=math.radians(rot); A=f32([[math.cos(R)*ak[0]*2/w,-math.sin(R)*ak[1]*2/h,0],[math.sin(R)*ak[0]*2/w,math.cos(R)*ak[1]*2/h,0]]); A[:,2]=f32(c)-A[:,:2]@f32([w/2,h/2]); Q=cv2.warpAffine(q,A,(1350,2400),flags=cv2.INTER_AREA); m=cv2.GaussianBlur(cv2.warpAffine(al,A,(1350,2400)),(0,0),1.2); b=cv2.GaussianBlur(og,(0,0),34)/118*lys
        if f=='moent-2kr': fi=cv2.GaussianBlur((np.zeros_like(g)),(0,0),1); y,x=np.mgrid[0:2400,0:1350]; finger=((x-845)/75.)**2+((y-1300)/115.)**2<1; m*=1-cv2.GaussianBlur(finger.astype(f32),(0,0),3)
        g=g*(1-m)+np.clip(Q*b*1.1,0,235)*m
    return np.clip(g,0,255).astype(np.uint8)
def s_baenk(t):
    u=t-25.5; M=kam(t,1.0+.035*u,30,40+10*u,-.8+.4*u); lys=.16+.84*(1 if t>25.86 else (.7 if 25.66<t<25.74 else 0)); I=billede('baenk',M)*lys
    T=en('ba',lambda:[Tegning([lin((968,262),(966,20)),lin((800,520),(880,270),(1050,268),(1130,515),(800,520))],25.72,25.92,13,to=4),
        Tegning([traad((-80,1500),(262,2000),.1,1,60),kurve((262,2010),(258,1560),(262,1400),(330,1330),(420,1400),(425,1700))],26.30,26.52,14,to=4),Tegning([kurve((330,1800),(700,1812),(1240,1800)),kurve((1200,2030),(1204,1640),(1240,1560),(1290,1640),(1290,2040)),kurve((320,1960),(760,1972),(1200,1955))],26.45,26.66,14,to=4),
        Tegning([kurve((440,1790),(410,1700),(470,1640),(640,1630),(720,1670),(710,1770),(600,1800),(440,1790))],26.58,26.72,13,to=3),Tegning([kurve((700,1700),(820,1640),(1010,1670),(1220,1640),(1230,1880),(1140,1930),(1040,1880),(940,1935),(840,1885),(750,1935),(690,1870),(700,1700)),kurve((760,1720),(900,1760),(1000,1720)),kurve((880,1830),(1000,1800),(1120,1830))],26.68,26.95,13,to=3),
        Tegning(sum([skriv('z',560+k*70,1560-k*105,120+k*46,rot=-12) for k in range(3)],[]),26.72,27.0,12,ud=(27.12,27.26)),
        Tegning([ring(560,1330,118,118,0,1.06),lin((560,1330),(560,1255)),lin((560,1330),(612,1352)),ring(480,1212,46,36,-35,1.05),ring(642,1212,46,36,35,1.05),lin((490,1430),(462,1470)),lin((630,1430),(660,1470))],26.98,27.20,12,to=2),Tegning(sum([gnist(560,1330,250,8,.2,.72)],[]),27.22,27.34,13)])
    for k in (27.28,27.40,27.52): 
        if k<=t<k+.05: M=M.copy(); M[:,2]+=(6,0)
    return tegn(I,T,t,M)
def s_fisker(t):
    u=t-27.6; f=ud_(d_(t,28.96,29.30)); M=kam(t,1.0+.03*u,122,20,-.6+.4*u); Mf=kam(t,1.0+.03*u,122,20,-.6+.4*u-1.5*math.exp(-7*max(0,t-29.0))*(t>=29.)); I=tre(vp(pl('fisker'),Mf))
    y=1560-440*f; sv=26*math.sin((t-29.)*7)*math.exp(-1.6*max(0,t-29.)) if t>29. else 0.; T=en('f',lambda:[Tegning([ring(1165,1700,120,26,0,1.05),ring(1165,1700,190,44,0,1.05)],28.34,28.62,9,ud=(28.9,29.05)),Tegning(fart(1165,1660,170,7,300,-90,4),29.0,29.12,11,ud=(29.2,29.35))])
    if t>=27.86:
        top=(1196,838); X=[Tegning([kurve(top,(1180,(top[1]+y)/2),(1165+sv,y))],27.86,28.30,7)]
        if t>=28.96: X.append(Tegning(flyt(en('fs',lambda:sedl(sedfirkant(0,0,560,78))),1100+sv*1.4,y+270,1.,sv*.4)+[ring(1160+sv,y+10,26,26)],28.90,29.10,8,to=2))
        I=tegn(I,X,t,Mf)
    return tegn(I,T,t,Mf)
# ---------------------------------------------------------------- filmstrimlen fra coveret, med billeder fra musikvideoerne
def yt(n,cx=.5,cy=.5,w=742,farve=False,sort=8,hv=205,ga=1.15):
    def lav():
        I=cv2.imread(f'../rap/yt/{n}.jpg')[...,::-1]; h=int(w*545/742); x=int(kl(cx*1280-w/2,0,1280-w)); y=int(kl(cy*720-h/2,0,720-h)); a=cv2.resize(I[y:y+h,x:x+w],(844,620),interpolation=cv2.INTER_CUBIC); 
        if farve: return a.astype(f32)/255
        g=np.clip((cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(f32)-sort)/(hv-sort),0,1)**ga; return np.repeat(g[...,None],3,2)*.88
    return en(('yt',n,cx,cy,w,farve),lav)
def foto(n,x,y,w,farve=False,loft=.85,ga=1.25):
    def lav():
        I=cv2.imread(f'../fo/{n}.jpg')[...,::-1]; h=int(w*620/844); a=cv2.resize(I[y:y+h,x:x+w],(844,620),interpolation=cv2.INTER_AREA)
        if farve: return a.astype(f32)/255
        g=np.clip((cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(f32)-10)/215,0,1)**ga; return np.repeat(g[...,None],3,2)*loft
    return en(('fo',n,x,y,w,farve),lav)
FX,FY,PIT=253,890,700          # det midterste billedes hjørne på pladen
@functools.lru_cache(1)
def strimmelbund():
    a=np.full((2400+2*PIT,1350,3),.030,f32); r=np.random.default_rng(4); S=skia.Surface(1350,2400+2*PIT); c=S.getCanvas(); c.clear(0); q=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)
    for k in range(-1,30):
        y=20+k*PIT/4
        for x in (148,1132): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,70,104),16,16,q)
    m=S.toarray()[...,3].astype(f32)/255; pap=.80+.05*cv2.resize(p._rund(3,31),(1350,2400+2*PIT))+.04*cv2.resize(p._rund(30,32),(1350,2400+2*PIT)); s=cv2.GaussianBlur(m,(0,0),2); a=a*(1-m[...,None])+(pap*.92)[...,None]*m[...,None]*f32((1,.985,.94)); x=np.arange(1350); kant=((x<92)|(x>1258))[None,:,None]; a=np.where(kant,(pap*.80)[...,None]*f32((1,.985,.94)),a); a+=(.010*cv2.resize(p._rund(2,33),(1350,2400+2*PIT)))[...,None]*(1-m[...,None]); a[:,96:99]+=.05; a[:,1251:1254]+=.04; return a
def strimmel(F,rul=0.,nr=11):
    """F = {pladsnummer: billede 844 x 620}. rul i billeder. -> plade (float, 1350 x 2400)"""
    o=(rul%1.)*PIT; g=strimmelbund(); y0=int(o)+0; P=g[y0+PIT//4*0:y0+2400].copy(); b=int(math.floor(rul))
    for k in range(-3,4):
        y=int(FY+(k)*PIT-o)
        im=F.get(b+k)
        if y>=2400 or y+620<=0: continue
        a,c=max(0,y),min(2400,y+620)
        if im is not None: P[a:c,FX:FX+844]=im[a-y:c-y]
        else: P[a:c,FX:FX+844]=.012
    return P
def stk(I_,M): return cv2.warpAffine(I_,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def rullet(x): return 0.
STR1={-4:('balou_3',.52,.5),-3:('op_1',.5,.5),-2:('tjep_1',.52,.5),-1:('woodstock_0',.5,.55),0:('ibiza_0',.52,.5),1:('hajde_3',.66,.5),2:('tjep_2',.40,.5),3:('ibiza_2',.62,.5)}
def s_strimmel(t):
    u=t-30.3; r=-2+blod(d_(t,30.42,30.62))+blod(d_(t,31.22,31.42)); F={k:yt(*v) for k,v in STR1.items()}
    z0=d_(t,30.3,30.55); z=1.33-.31*ud_(z0)+.03*u; M=kam(t,z,0,0,-1.2+.8*u); I=stk(strimmel(F,r),M)
    T=en('sr',lambda:[Tegning([ring(FX+180,FY+112,84,108,0)],31.66,31.80,10,to=2,ud=(31.94,32.02)),Tegning([ring(FX+402,FY+88,80,100,0)],31.86,32.0,10,to=2,ud=(32.14,32.22)),Tegning([ring(FX+430,FY+320,470,340,0,1.10)],32.14,32.44,16,to=5),Tegning(krone(FX+402,FY-2,150,100),32.40,32.58,10,to=2)])
    return tegn(I,T,t,M)
def s_bon(t):
    u=t-33.; v=t>=34.5; M=kam(t,(1.0+.03*u) if not v else 1.10+.03*u,(20 if not v else 60),(20 if not v else -20),-1+.8*u); I=billede('bon',M)
    T=en('bo',lambda:[Tegning(skriv('jeg gi\'r!',300,1330,180,rot=-7),33.36,33.86,14,to=3),Tegning([kruse((860,985),(1240,970),9,130,2)],34.10,34.32,17,to=5),Tegning([kruse((760,1465),(1290,1455),10,170,3)],34.72,34.98,20,to=6),Tegning([flueben(560,1900,420)],35.02,35.2,24,to=6)])
    return tegn(I,T,t,M)
def s_skak(t):
    u=t-35.4; f=blod(d_(t,35.78,36.0)); M=kam(t,.98+.03*u,0,20,1-.5*u); Mf=kam(t,.98+.05*u,0,20-60*math.sin(math.pi*f),1-.5*u-5*math.sin(math.pi*f)); I=billede('skak',M,Mf,lambda I: tegn(I,en('sk0',lambda:[Tegning(pil((690,1500),(1000,1320),(1180,1500),(1190,1760),h=90),35.80,36.05,18,to=5)]),t,M))
    T=en('sk',lambda:[Tegning([traad((-60,2000),(500,1960),.2,1,60)]+skriv('kr',560,1985,300,rot=-4),35.46,35.76,20,to=5)])
    return tegn(I,T,t,Mf)
def s_line(t):
    u=t-36.3; g=blod(kl(u/1.25)); sk=math.sin(u*10.5); M=kam(t,1.12+.16*u,40+60*g,150+90*g,2-2*u); dx,dy=95*g,111*g; Mf=M.copy(); R=kam(t,1.12+.16*u,40+60*g,150+90*g,2-2*u+3.5*sk); q=pr(M,775+dx,1575+dy)-pr(R,775+dx,1575+dy); Mf=R.copy(); Mf[:,2]+=q+M[:,:2]@f32([dx,dy-7*abs(sk)]); I=tre(vp(pl('line_b'),M)); a=lambda x: 405+(x)*1.395
    T=en('li',lambda:[Tegning([taet([(-60,a(-60)),(780,1560)]),taet([(780,1560),(1420,2310)])],36.32,36.72,13,to=4)]); I=tegn(I,T,t,M); I=paa(I,tre(vp(pl('line'),Mf)),vp(ma('line'),Mf,cv2.BORDER_CONSTANT))
    T2=en('li2',lambda:[Tegning([kurve((520,1400),(780,1372),(1050,1420))],36.62,36.86,10,to=2)]); return tegn(I,T2,t,Mf)
def s_smil(t):
    u=t-37.5; i=sum(t>=x-.04 for x in (39.05,39.34,39.70)); F={k:yt(*v) for k,v in {-1:('tjep_1',.52,.5),0:('tjep_2',.40,.5,560),1:('tjep_3',.55,.5),-2:('hajde_1',.5,.5),2:('woodstock_1',.5,.5)}.items()}; r=-1+blod(d_(t,37.5,37.72)); z=(1.24+.035*u) if t<38.55 else .955+.02*(u-1.05)+.012*i; M=kam(t,z,0,(-150 if t<38.55 else -110),1.2-.7*u); I=stk(strimmel(F,r),M)
    T=en('sm',lambda:[Tegning([stjerne(FX+575,FY+262,62)],37.84,37.98,10,to=2,ud=(38.5,38.6)),Tegning(gnist(FX+548,FY+280,150,8,.2,.68),37.96,38.10,10,ud=(38.3,38.42)),Tegning([ring(FX+520,FY+225,215,275,0)],38.26,38.56,14,to=4),Tegning([stjerne(FX+130,FY+160,60),stjerne(FX+190,FY+430,70)],38.60,38.80,10)])
    I=tegn(I,T,t,M); X=[]          # en mønt i hvert hul, for hvert tik
    for k in range(14):
        t0=38.70+k*.09
        if t<t0: break
        x=183 if k%2==0 else 1167; y=20+52+(12-(k//2))*PIT/4-0; X.append(Tegning([ring(x,y,44,50,0,1.05,seed=k)]+skriv(('20','10','5')[k%3],x-(24 if k%3<2 else 12),y+20,44),t0,t0+.07,8))
    return tegn(I,X,t,M)
def s_hund(t):
    u=t-39.9; q=0 if t<41.1 else (1 if t<42.0 else 2); z=(1.0,1.34,.93)[q]+.03*u; X0=(-60,-90,-10)[q]-40*u; Y0=(60,325,-40)[q]; M=kam(t,z,X0,Y0,(0,-2,1.5)[q]); Mf=kam(t,z,X0+30*u-10,Y0+16*abs(math.sin(u*math.pi/.3)),(0,-2,1.5)[q]+2.2*math.sin(u*2*math.pi/.6)); I=billede('hund',M,Mf); f=u*.10
    flugt=ud_(d_(t,42.05,42.9)); sx,sy=720-95*u+14*math.sin(t*5)+240*flugt,1500-20*math.sin(t*4.4)-330*flugt
    S=en('hu',lambda:sedl(sedfirkant(0,0,480,-9))); V=[en(('hv',k),lambda k=k:vinge(-150,-60,380,-1,-44+k*19)+vinge(160,-105,380,1,24-k*19)) for k in range(3)]; w=V[(0,1,2,1)[int(t*12)%4]]
    X=[Tegning(flyt(S,sx,sy),39.92,40.12,8,to=2),Tegning(flyt(w,sx,sy),40.02,40.24,11,to=3),Tegning(flyt(fart(300,40,420,5,240,4,6),sx,sy),40.2,40.35,10),Tegning([taet([(1330,2160),(1080,2120)]),taet([(1360,2050),(1100,2020)]),taet([(1330,1940),(1120,1925)])],40.1,40.3,11)]
    return tegn(I,X,t,M)
def bus5c():
    g=pl('bus1').copy(); S=skia.Surface(420,150); c=S.getCanvas(); c.clear(0xFF0A0A0A); f=skia.Font(L._tf('barlow-condensed-800'),104); c.drawString('5C',18,112,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)); f2=skia.Font(L._tf('barlow-condensed-800'),62); c.drawString('NØRREBRO',134,98,f2,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF)); a=S.toarray()[...,0]; D=f32([(640,890),(1130,902),(1130,1010),(640,1004)]); V=cv2.getPerspectiveTransform(f32([(0,0),(420,0),(420,150),(0,150)]),D); q=cv2.warpPerspective(a,V,(1350,2400),flags=cv2.INTER_AREA); m=cv2.warpPerspective(np.full_like(a,255),V,(1350,2400)).astype(f32)/255; q=cv2.GaussianBlur(q,(0,0),1.); gl=cv2.GaussianBlur(q,(0,0),12); return np.clip(g*(1-m)+q*m+gl*.35,0,255).astype(np.uint8)
def busplader(): g=en('b5',bus5c); return g
def jetdele():
    vf=[lin((500,1330),(40,1610),(20,1690),(120,1690),(560,1500)),lin((120,1640),(520,1400))]; hale=[lin((60,900),(20,540),(170,540),(330,862)),kurve((-60,560),(100,520),(330,520)),lin((-60,590),(330,560))]; mot=[ring(300,1085,120,74,-6,1.06),kurve((190,1050),(90,1070),(60,1110),(90,1150),(200,1130)),ring(300,1085,60,38,-6)]; hv=[lin((1010,850),(1330,600),(1390,610),(1230,868))]
    return vf,hale,mot,hv
def s_bus(t):
    g=busplader(); u=t-42.9; op=blod(d_(t,43.56,44.24)); M=kam(t,.90+.02*u,-20,-130,0); Mf=kam(t,.90+.02*u+.04*op,-20,-130,-10*op); Mf[:,2]+=(20*op+60*op*op,-150*op-150*op*op); vib=1.5*(t<43.56)*math.sin(t*75); Mf[1,2]+=vib
    b=tre(vp(pl('bus1_b') if op>0 else g,M))
    if op>0: sk=np.zeros((H,W),np.uint8); q=pr(M,760,1800); cv2.ellipse(sk,(int(q[0]),int(q[1])),(int(520*(1-.3*op)),int(80*(1-.3*op))),0,0,360,255,-1); b*=(1-.7*(1-op)*cv2.GaussianBlur(sk,(0,0),30).astype(f32)/255)[...,None]
    vf,hale,mot,hv=en('jd',jetdele); T0=en('bu0',lambda:[Tegning(hale,43.44,43.64,13,to=4),Tegning(hv,43.58,43.68,13,to=4)]); I=tegn(b,T0,t,Mf); I=paa(I,tre(vp(g,Mf)),vp(ma('bus1'),Mf,cv2.BORDER_CONSTANT)) if op>0 else (paa(I,tre(vp(g,Mf)),vp(ma('bus1'),Mf,cv2.BORDER_REPLICATE)))
    T=en('bu',lambda:[Tegning([traad((1400,2050),(500,1330),-.15,1,90)]+vf,43.10,43.42,15,to=5),Tegning(mot,43.62,43.78,12,to=3),Tegning([taet([(-60-k*10,1120+k*34),(-560,1330+k*60)]) for k in range(4)],43.72,43.95,14,to=4),Tegning([taet([(200+k*180,1850),(150+k*170,2300)]) for k in range(5)],43.85,44.05,13,ud=(44.1,44.4))])
    return tegn(I,T,t,Mf)
def lystyacht():
    """en lystyacht i få streger, stævnen mod højre. Skroget ligger om svanebåden"""
    return [kurve((140,1120),(165,1230),(230,1292)),lin((230,1292),(1000,1292)),kurve((1000,1292),(1130,1210),(1265,1040)),kurve((1265,1040),(900,1112),(500,1128),(140,1120)),lin((178,1190),(1120,1190)),lin((250,1122),(300,1000)),kurve((300,1000),(560,985),(730,1000),(835,1108)),lin((345,1050),(740,1050)),lin((345,1050),(335,1090)),lin((740,1050),(785,1090)),lin((335,1092),(785,1092)),lin((390,990),(430,900)),kurve((430,900),(560,890),(650,915),(705,992)),lin((455,945),(640,945)),lin((520,888),(500,800)),lin((590,888),(560,800)),kurve((470,806),(540,784),(600,806))]+[ring(x,1238,20,20,0,1.05) for x in (330,460,590,720,850)]
def s_svane(t):
    u=t-44.4; f=blod(d_(t,45.0,45.9)); M=kam(t,1.0+.04*u,-10,20,0); Mf=kam(t,1.0+.04*u,-10-50*f,20+3*math.sin(t*4),1.2*math.sin(t*3.2)); I=billede('svane',M,Mf); 
    T=en('sv',lambda:[Tegning([traad((-80,900),(200,1240),.1,1,70)]+lystyacht(),44.46,45.05,11,to=3),Tegning([kurve((130,1330),(330,1310),(520,1345),(720,1315),(930,1345),(1130,1312),(1290,1340)),kurve((60,1400),(260,1375),(470,1410),(700,1380),(900,1412),(1120,1380),(1300,1400))],44.80,45.05,12,to=3),Tegning([taet([(700,700),(705,480)]),kurve((705,480),(800,500),(880,480),(960,505),(960,600),(870,580),(790,600),(704,580))]+gnist(1130,520,90,8),45.05,45.3,11)])
    return tegn(I,T,t,Mf)
ST3=(('jet',(150,250,3300)),('yacht',(180,2140,1960)),('w',None))
def frame3(i,farve):
    if i==0: return foto('jet',60,170,3480,farve)
    if i==1: return foto('yacht',60,1960,2080,farve,.85,1.4)
    return yt('woodstock_0',.42,.52,742,farve)
def linjer3():
    """stregerne lagt præcis oven på de rigtige billeder på strimlen"""
    o=(0,PIT//2); A=[(q-(60,170))*(844/3480)+(FX,FY-PIT)+o for q in streger('jet')]; Bq=[(q-(60,1960))*(844/2080)+(FX,FY)+o for q in streger('yacht')]; C=[(q)*1.+(FX,FY+PIT)+o for q in streger('wood')]; return A,Bq,C
def s_strimmel3(t):
    u=t-45.9; z=1.12-.30*ud_(d_(t,45.9,46.3))+.012*u; M=kam(t,z,0,8,.5-.4*u); tt=(46.88,47.18,47.49); F={}
    for i in range(3):
        k=d_(t,tt[i]-.02,tt[i]+.09); a=frame3(i,False)*(.80); F[i-1]=a if k<=0 else a*(1-k)+np.clip(frame3(i,True)*(1.06+.5*math.exp(-9*(t-tt[i]))),0,1)*k
    F[2]=yt('tjep_0',.55,.5); F[-2]=None; I=stk(strimmel(F,-.5),M); X=en('l3',linjer3)
    T=en('s3',lambda:[*[Tegning(X[i],46.0+i*.18,46.45+i*.18,(7,7,7)[i],ud=(tt[i]+.05,tt[i]+.42)) for i in range(3)],*[Tegning([flueben(FX+690,FY+(i-1)*PIT+PIT//2+(330 if i<2 else 210),430 if i<2 else 380)],tt[i]-.03,tt[i]+.12,30,to=6) for i in range(3)]])
    return tegn(I,T,t,M)
@functools.lru_cache(4)
def _sed(v): a=cv2.imread(f'{HER}/pl/sed{v}.png',-1); return a[...,[2,1,0]].astype(f32)/255,a[...,3].astype(f32)/255
def realseddel(I,x,y,b,rot,bue=.12,fase=0.,klem=1.,v=1000,slor=0,lys=1.):
    """rigtig seddel, der bøjer, i farver"""
    c,al=_sed(v); h,w=al.shape; n=int(b*1.5); u,q=np.meshgrid(np.linspace(-.75,.75,n,dtype=f32),np.linspace(-.75,.75,n,dtype=f32)); R=math.radians(-rot); X=math.cos(R)*u-math.sin(R)*q; Y=(math.sin(R)*u+math.cos(R)*q)/klem; Y=Y+bue*np.sin(X*4.2+fase); mx=(X+.5)*w; my=(Y*(w/h)+.5)*h; F=cv2.remap(c,mx,my,cv2.INTER_AREA if 0 else cv2.INTER_LINEAR); m=cv2.remap(al,mx,my,cv2.INTER_LINEAR,borderValue=0); sh=(.80+.32*np.cos(X*4.2+fase))*lys; F=F*sh[...,None]
    if slor: k=int(slor)|1; F=F*m[...,None]; F=cv2.blur(F,(3,k)); m=cv2.blur(m,(3,k)); F=F/np.maximum(m,.02)[...,None]
    x0,y0=int(x-n/2),int(y-n/2); a,b_,c0,d=max(0,x0),min(W,x0+n),max(0,y0),min(H,y0+n)
    if b_<=a or d<=c0: return I
    U=I[c0:d,a:b_]; m=m[c0-y0:d-y0,a-x0:b_-x0]; s=cv2.GaussianBlur(m,(0,0),12); U*=(1-.35*s)[...,None]; U*=(1-m)[...,None]; U+=np.clip(F[c0-y0:d-y0,a-x0:b_-x0],0,1)*m[...,None]; return I
def s_telefon2(t):
    tj=(49.24,49.57,49.87); i=sum(t>=x-.05 for x in tj); u=t-47.7; M=kam(t,(1.0,1.10,1.0,1.16)[i]+.03*u,(-20,-40,10,-20)[i],(40,0,60,-20)[i],(1.2,-1.5,2,-1)[i]); I=tre(vp(bankplade('b',1),M)); I=np.clip(I,0,1)**1.12*.92
    T=en('t2',lambda:[Tegning([ring(640,1012,310,105,-2)],48.16,48.42,11,to=3)]); I=tegn(I,T,t,M); r=np.random.default_rng(8)
    for k in range(27):          # ni sedler for hvert "tjep"
        j=k//9; x0,vx,vy,b,rot,vr,f=r.uniform(-120,120),r.uniform(-1,1),r.uniform(.75,1.35),r.uniform(260,520),r.uniform(-50,50),r.uniform(-260,260),r.uniform(0,6); a=t-tj[j]+.02-(k%9)*.012
        if a<=0: continue
        q=pr(M,640,1100); s=ud_(a/.5); X=q[0]+x0+vx*1500*a; Y=q[1]-2300*vy*a+900*a*a; bb=b*(.35+.9*s)
        if -400<Y<2300 and -400<X<1500: realseddel(I,X,Y,bb,rot+vr*a,.13,f+a*14,.75+.25*math.cos(f+a*9),1000 if k%3 else 500,slor=max(0,60*vy*(1-a*1.2)))
    if i>0: X=en('t2f',lambda:[Tegning(fart(x,y,l,5,330,-90+dx,sd),q-.02,q+.10,13,to=3,ud=(q+.16,q+.30)) for x,y,l,q,sd,dx in ((420,1500,620,tj[0],3,-10),(900,1500,620,tj[1],4,10),(660,1560,720,tj[2],5,0))]); I=tegn(I,X,t,M)
    return I
def s_slut(t):
    M=blokkam(t,50.7); I=billede('blok',M); tt=(51.67,51.99,52.29)
    T=en('sl',lambda:[Tegning([traad((1400,300),(200,720),.1,1,80)]+[lin((205,y-80),(372,y-86),(376,y+78),(210,y+84),(203,y-84)) for y in (820,1190,1560)],50.74,51.45,12,to=3,ud=(53.62,53.98)),*[Tegning([flueben(300,y,270)],q-.03,q+.11,27,to=6,ud=(53.66,53.95)) for y,q in zip((820,1190,1560),tt)],
        Tegning([kurve((560,1712),(800,1700),(1090,1716))],52.45,52.7,12,to=3,ud=(53.62,53.9))]); return tegn(I,T,t,M)
def s_igen(t):
    M=hkam(t); I=billede('haand',M); tj=(54.03,54.36,54.69)          # alt det gule løber ud af hånden igen, i tre ryk
    T=en('ig',lambda:[Tegning(sedl([(265,1130),(1085,985),(1132,1310),(312,1455)])+vinge(300,1190,420,-1,-10)+vinge(1050,1050,420,1,-10),50,50.1,9,to=2,ud=(54.02,54.30)),Tegning([traad((640,1300),(1500,500),.2,2,110),traad((600,1300),(-200,700),-.2,2,110)]+fart(300,900,700,6,380,-62,4),54.0,54.06,13,to=4,ud=(54.10,54.62)),Tegning([traad((680,1350),(1000,-100),-.2,2,120)]+fart(620,1000,800,7,500,-88,5),54.32,54.42,14,to=4,ud=(54.44,54.86)),Tegning([traad((680,1300),(200,-160),.25,3,100)]+fart(480,1100,900,7,420,-112,6),54.64,54.74,15,to=4,ud=(54.76,55.12))]); return tegn(I,T,t,M)
S=[(0,2.1,s_haand),(2.1,5.1,s_telefon),(5.1,6.9,s_blok),(6.9,7.8,s_kasse),(7.8,10.2,s_loeb),(10.2,12.0,s_venner),(12.0,13.8,s_kalender),(13.8,14.7,s_is),(14.7,15.9,s_ski),(15.9,18.0,s_dame),(18.0,19.2,s_stabl),(19.2,21.3,s_dronning),(21.3,23.1,s_tacho),(23.1,25.5,s_moenter),(25.5,27.6,s_baenk),(27.6,30.3,s_fisker),(30.3,33.0,s_strimmel),(33.0,35.4,s_bon),(35.4,36.3,s_skak),(36.3,37.5,s_line),(37.5,39.9,s_smil),(39.9,42.9,s_hund),(42.9,44.4,s_bus),(44.4,45.9,s_svane),(45.9,47.7,s_strimmel3),(47.7,50.7,s_telefon2),(50.7,54.0,s_slut),(54.0,55.2001,s_igen)]
# ================================================================ ordene
def Q(y,*r,**k): return stak(y,*r,**k)
g1=lambda *o: {x:G for x in o}
TX=[]
def til(*l): [TX.extend(x) if isinstance(x,list) else TX.append(x) for x in l]
def lille(o,til_,st=88,**k): return dict(ord=o,st=st,til=til_,**k)
til(Q(250,lille([("BAR'",.36),("GI'",.68),('MIG',.84),('DEN',1.0)],2.0,96)),
 Q(215,lille([('IND',2.24),('PÅ',2.33)],3.02,92),dict(ord=[('KONTOEN',2.52)],st=250,til=3.02,f=g1('KONTOEN'),ind='slag')), Q(215,lille([("LA'",3.11),('DEM',3.23),('GÅ',3.41)],5.0,96)),
 Q(215,lille([("BAR'",5.16),("GI'",5.47),('MIG',5.64),('DEN',5.80)],6.82,92)), *[[Lj([('CHECK',q)],y,150,6.82,x=760,ind='slag',max=330,f=g1('CHECK') if 0 else {})] for q,y in ()],
 Q(215,lille([('IND',7.03),('PÅ',7.15)],7.78,92),dict(ord=[('KONTOEN',7.36)],st=250,til=7.78,ind='slag')), Q(215,lille([("LA'",7.92),('DEM',8.03),('GÅ',8.21)],10.1,96)),
 Q(225,lille([('PRØVER',10.32),("LAV'",10.59)],11.98,96),dict(ord=[('PENGE',10.92)],st=250,til=11.98,ind='slag',f=g1('PENGE')),lille([('MED',11.19),('MIN',11.35),("DAG-ÉT'ER",11.51)],11.98,96)),
 Q(225,lille([('LIGEMEGET',12.09),('HVILKEN',12.37)],13.55,96),dict(ord=[('DATO',12.71)],st=300,til=13.55,ind='slag')),
 Q(235,lille([('SÅ',14.08),('MEGET',14.24)],14.60,104),dict(ord=[('IS',14.57)],st=360,til=14.90,ind='slag',fra=14.2)),
 Q(235,lille([('AT',14.72),('MAN',14.81),("KA'",14.95)],15.82,104,fra=14.70),dict(ord=[('SLALOM',15.08)],st=290,til=15.82,ind='slag',fra=15.0)),
 Q(215,lille([("HUN SAGD',",16.14)],17.12,88),lille([('HUN',16.53),("IKK'",16.68),("KA'",16.79)],17.12,88),lille([("LI'",16.90),('MIG',17.06)],17.12,88)) if 0 else [],
 Q(215,lille([('HUN',16.14),("SAGD',",16.30),('HUN',16.53)],17.42,96),lille([("IKK'",16.68),("KA'",16.79),("LI'",16.90),('MIG',17.02)],17.42,124)),
 Q(1690,lille([('HUN',17.25),('ER',17.41)],17.95,90) if 0 else lille([('HUN',17.25),('ER',17.41),('FAN',17.51),('NU',17.80)],18.12,150,f=g1('FAN'))),
 Q(225,lille([('JEG',18.15),('VIL',18.26),("BAR'",18.47)],19.17,92),dict(ord=[("STABL'",18.67)],st=260,til=19.17,ind='slag'),lille([('NOGET',19.01)],19.32,92,fra=18.8)),
 Q(215,lille([("IKK'",19.19),('TID',19.29),('TIL',19.43),('AT',19.55),("HA'",19.61),('NOGEN',19.72)],20.42,80),dict(ord=[('DAME',19.95),('PÅ',20.17)],st=230,til=20.43)), Q(300,dict(ord=[('NEJ',20.45)],st=400,til=21.2,ind='slag',f=g1('NEJ'),fra=20.43)),
 Q(235,lille([('FOR',21.35),("DET'",21.51)],23.02,96),dict(ord=[('SEKS',21.71),('CIFRE',21.95)],st=240,til=23.02,ind='slag'),lille([('OLI',22.37)],23.02,120,f=g1('OLI'))),
 Q(215,dict(ord=[('STORE',23.13)],st=230,til=23.70,ind='slag'),dict(ord=[('SEDLER',23.42)],st=230,til=23.70,ind='slag',f=g1('SEDLER'))), Q(250,dict(ord=[('SMÅPENGE',23.79)],st=130,til=25.42),lille([("DET'",24.39),('FOR',24.51),('SMÅLIGT',24.65)],25.42,96)),
 Q(215,lille([('EN',25.73),('AFTEN,',25.99)],27.52,92),dict(ord=[("IKK'",26.27),('EN',26.45),('SENG',26.59)],st=190,til=27.52,f=g1('SENG')),lille([('OG',26.87),("VÅGN'",26.97),('OP',27.18),('I',27.31)],27.60,92)),
 Q(225,lille([('FOR',27.80),('DE',28.00),('HER',28.18),('DAGE',28.34)],30.22,88),lille([('ER',28.52),('DET',28.64),('KUN',28.74)],30.22,88) if 0 else dict(ord=[('ER',28.52),('DET',28.64),('KUN',28.74)],st=88,til=30.22),dict(ord=[('PENGE',29.04)],st=250,til=30.22,ind='slag',f=g1('PENGE')),lille([("DER'",29.26),('MIN',29.44),('HOBBY',29.62)],30.22,110)),
 Q(215,lille([('DE',30.56),('VED,',30.70),("JEG'",30.88)],31.48,96),dict(ord=[('OK',31.06)],st=250,til=31.48,ind='slag')), Q(215,lille([('VED,',31.60),("JEG'",31.76),('EN',31.92),('AF',32.05)],32.92,96),dict(ord=[('DRENGENE',32.18)],st=230,til=32.92,ind='slag',f=g1('DRENGENE'))),
 Q(225,lille([('JEG',33.17)],33.95,92) if 0 else dict(ord=[('JEG',33.17),('BETALER',33.31)],st=190,til=33.95,f=g1('BETALER')),lille([("BAR'",33.70)],33.98,96,fra=33.4)), Q(225,lille([('JEG',34.03),('SER',34.15),("IKK'",34.35),('PÅ',34.53)],35.32,96),dict(ord=[('REGNINGEN',34.71)],st=230,til=35.32,ind='slag')),
 Q(225,lille([("TA'R",35.47)],36.24,96),dict(ord=[('PENGETRÆK',35.81)],st=230,til=36.24,ind='slag',f=g1('PENGETRÆK'))), Q(215,lille([('LAVER',36.40),('IKKE',36.65),('ET',36.86)],37.44,96),dict(ord=[('FEJLTRIN',36.99)],st=250,til=37.44,ind='slag')),
 Q(215,dict(ord=[('SMILER',37.78)],st=230,til=38.52,ind='slag',f=g1('SMILER')),lille([('ALTID',38.24)],38.52,110)), Q(225,lille([('SÅ',38.58),('LÆNGE',38.74),('DER',38.88),('TIKKER',39.05)],39.86,100),dict(ord=[('SKEJS',39.34),('IND',39.70)],st=230,til=39.87,f=g1('SKEJS'))),
 Q(1560,lille([('VI',39.07),('HAR',39.25),("AL'",39.49)],39.86,84)), Q(215,lille([("AL'",39.6),("DRØM'",39.80),('AT',39.93)],41.9,120) if 0 else dict(ord=[('VI',39.5),('HAR',39.5),("AL'",39.5)],st=88,til=41.9,fra=39.9),dict(ord=[("DRØM'",39.67)],st=250,til=41.9,fra=39.9,f=g1("DRØM'")),dict(ord=[('AT',39.93),("JAGT'",40.01)],st=190,til=41.9,fra=39.9)), Q(300,dict(ord=[('EY',42.10)],st=330,til=42.82,ind='slag')),
 Q(225,lille([('DRØMMER',43.28)],44.36,110),dict(ord=[('PRIVATJET',43.62)],st=250,til=44.36,ind='slag',f=g1('PRIVATJET'))), Q(225,lille([('DRØMMER',44.49)],45.84,110),dict(ord=[('YACHT',44.81)],st=300,til=45.84,ind='slag',f=g1('YACHT'))),
 Q(150,lille([("BAR'",45.97),("GI'",46.27),('MIG',46.44),('DEN',46.60)],47.62,92)) ,
 Q(215,lille([('IND',47.82),('PÅ',47.93)],48.62,92),dict(ord=[('KONTOEN',48.13)],st=250,til=48.62,ind='slag')), Q(215,lille([("LA'",48.74),('DEM',48.83),('GÅ',49.02)],50.6,96)),
 Q(215,lille([("BAR'",50.76),("GI'",51.06),('MIG',51.24),('DEN',51.40)],52.5,92)), Q(215,lille([('IND',52.62),('PÅ',52.75),('KONTOEN,',52.91)],53.92,92),lille([("LA'",53.45),('DEM',53.60),('GÅ',53.76)],54.08,92)))
def slams(I,t):
    tj=lambda a,b,c,e,y=520,**k: slam(I,'TJEP',t,(a,b,c),e,330,y,(CREME,G,CREME),**k)
    if t<2.1: slam(I,'CHECK',t,(1.26,1.58,1.88),2.04,330,640,(CREME,G,CREME))
    elif t<5.1: tj(3.65,3.97,4.27,5.0,610,skub=-260)
    elif t<6.9: [slam(I,'CHECK',t,(q,),6.82,118,y,(CREME,),x=775) for q,y in ((6.07,1000-0),(6.40,1410),(6.70,1820))] if 0 else slam(I,'CHECK',t,(6.07,6.40,6.70),6.82,230,535,(CREME,G,CREME))
    elif t<10.2: tj(8.45,8.76,9.09,10.1,610,skub=420)
    elif 45.9<t<47.7: slam(I,'CHECK',t,(46.88,47.18,47.49),47.62,230,478,(CREME,G,CREME))
    elif 47.7<t<50.7: tj(49.24,49.57,49.87,50.6,610,skub=-260)
    elif 50.7<t<54.0: slam(I,'CHECK',t,(51.67,51.99,52.29),52.5,230,535,(CREME,G,CREME)); [slam(I,o,t,(q,),53.7,235,y+98,(CREME,),x=715,maks=560) for o,q,y in (('LIKE',51.70,820-130),('FØLG',52.02,1190-130),('SKRIV',52.32,1560-130))]
    elif t>=54.0: tj(54.03,54.36,54.69,55.06,610,skub=300)
    return I
# ================================================================ overgange og hele billedet
def scene(t):
    for a,b,f in S:
        if a<=t<b: return a,b,f
    return S[-1]
def raa(t):
    a,b,f=scene(t); return np.clip(f(t),0,1.4)
HV={2.1:'ned',7.8:'ven',19.2:'op',27.6:'hoj',36.3:'ven',44.4:'hoj'}          # hurtige sving
RUL=(5.1,15.9,42.9)                                                           # filmen hopper et billede i porten
KRUS=(10.2,33.0)                                                              # stregen skraver hele billedet til
BRAND=(21.3,37.5,50.7)                                                        # lyslæk: den gule filmstart fra coveret
def overgang(t):
    for c,v in HV.items():
        x=(t-c)*FPS
        if -3<=x<4:
            k=(ind_((x+4)/4) if x<0 else 1-ud_((x+1)/4.5)); I=raa(t); lod=v in('ned','op'); s={'ned':-1,'op':1,'ven':-1,'hoj':1}[v]; d=s*(k*420 if x<0 else -k*420); I=ryk(I,0 if lod else d,d if lod else 0); return pisk(I,k*330,not lod)
    for c in RUL:
        x=(t-c)*FPS
        if -2<=x<4:
            k=blod((x+2)/6); A,Bq=raa(min(t,c-1/FPS)),raa(max(t,c)); o=int(k*(H+90)); U=np.full((H,W,3),.015,f32)
            if o<H: U[:H-o]=A[o:]
            z=H+90-o
            if z<H: U[max(0,z):]=Bq[:H-max(0,z)]
            return pisk(U,90*math.sin(math.pi*k),False)
    for c in KRUS:
        x=(t-c)*FPS
        if -5<=x<6:
            I=raa(t); K=en(('krus',c),lambda:[Tegning([kruse((-60,150),(1140,1800),17,1750,int(c))],c-5/30,c-.2/30,150,ud=(c+.4/30,c+6/30),skygge=0.,liv=2.),Tegning([kruse((1140,60),(-60,1880),15,1500,int(c)+3)],c-4/30,c-.1/30,120,ud=(c+.6/30,c+6/30),skygge=0.,liv=2.)]); return tegn(I,K,t,np.eye(2,3,dtype=f32))
    return raa(t)
LAEK=[(c,.62,1 if i%2 else -1) for i,c in enumerate(BRAND)]
HAARDT=(39.9,54.0)          # her er den gamle linje væk i selve klippet, fordi den nye lander samme sted
def billedet(n):
    t=n/FPS; I=overgang(t); film(I,t)
    I=np.clip(I,0,1,out=I)
    for c,k,s in LAEK:
        x=t-c
        if -.20<x<.42: laek(I,t,k*(blod((x+.20)/.20) if x<0 else (1-blod(x/.42))),s,int(c*10))
    for c in (2.4,8.4,48.0): 
        x=t-c
        if 0<=x<.5: laek(I,t,.42*math.sin(math.pi*x/.5),1 if c!=8.4 else -1,int(c*10))
    I=np.clip(I,0,1,out=I); skrift(I,[q for q in TX if not any(t>=c-.004 and q.til>c-.35 and q.fra<c-.35 and q.til<c+.2 for c in HAARDT)],t); slams(I,t); L.maerkat(I,'POV: drømmene er større end saldoen',t,4.0,1500,.2); L.vandmaerke(I); return np.clip(I,0,1)
def ud8(I,n): r=np.random.default_rng(n); return np.clip(I*255+r.random((H,W,1),dtype=f32),0,255).astype(np.uint8)
if __name__=='__main__':
    import subprocess
    os.chdir(HER); a=sys.argv[1]
    if a=='del':
        i,j,ud=int(sys.argv[2]),int(sys.argv[3]),os.path.join(os.environ.get('ROD','.'),sys.argv[4]); P_=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',ud],stdin=subprocess.PIPE)
        for n in range(i,j): P_.stdin.write(ud8(billedet(n),n).tobytes())
        P_.stdin.close(); P_.wait()
    elif a=='stil':
        for n in map(int,sys.argv[3:]): cv2.imwrite(f'{sys.argv[2]}/{n:04d}.png',cv2.resize(ud8(billedet(n),n)[...,::-1],(270,480),interpolation=cv2.INTER_AREA))
    elif a=='fuld':
        for n in map(int,sys.argv[3:]): cv2.imwrite(f'{sys.argv[2]}/{n:04d}.png',ud8(billedet(n),n)[...,::-1])

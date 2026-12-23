"""skaerer coveret (3000x3000) op i levende dele. Farvekode i billederne: roed kanal = hvid streg, groen kanal = vin, sort = moerkeblaa.
Skriver dele/rum.png (rummet uden manden, med tom seng) og dele/<navn>.png med alpha + dele/info.json (hjoerne og drejepunkt)"""
import cv2,numpy as np,skia,json,os,sys
KS=os.environ.get('JB',os.path.dirname(os.path.dirname(os.path.abspath(__file__))));os.makedirs(KS+'/dele',exist_ok=True)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from linje import K,penst
from dele_former import HOVED,KROP
C=cv2.imread(KS+'/hent/cover3000.jpg');g=cv2.cvtColor(C,cv2.COLOR_BGR2GRAY).astype(np.float32)
Wh=np.clip((cv2.GaussianBlur(g,(0,0),1.2)-70)/115,0,1);Wh=(Wh*255).astype(np.uint8)
def poly(p,ud=0,glat=True):
    m=np.zeros((3000,3000),np.uint8)
    if glat:
        s=skia.Surface(3000,3000);s.getCanvas().clear(0xFF000000);s.getCanvas().drawPath(K(p),skia.Paint(Color=0xFFFFFFFF,AntiAlias=True));m=s.toarray()[...,0].copy()
    else: cv2.fillPoly(m,[np.array(p,np.int32)],255)
    if ud: m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*ud+1,)*2)) if ud>0 else cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(-2*ud+1,)*2))
    return m
info={}
def gem(navn,al,wh,vin=None,pivot=(0,0)):
    ys,xs=np.where(al>8);x0,x1,y0,y1=max(xs.min()-4,0),min(xs.max()+5,3000),max(ys.min()-4,0),min(ys.max()+5,3000)
    o=np.zeros((y1-y0,x1-x0,4),np.uint8);o[...,2]=wh[y0:y1,x0:x1]
    if vin is not None: v=vin[y0:y1,x0:x1];o[...,1]=v;o[...,2]=np.where(v>127,0,o[...,2])
    o[...,3]=al[y0:y1,x0:x1];cv2.imwrite(KS+'/dele/%s.png'%navn,o,[cv2.IMWRITE_PNG_COMPRESSION,6]);info[navn]=dict(x=int(x0),y=int(y0),px=pivot[0],py=pivot[1])
def udklip(navn,p,ind=8,ud=13,pivot=(0,0),vin=None,glat=True,ekstra=None,ren=0):
    a=poly(p,ud,glat);i=poly(p,-ind,glat);w=np.where(i>127,Wh,255).astype(np.uint8)
    if ren: w=np.where((i>127)&(poly(p,-ind-ren,glat)<128)&(Wh<200),0,w).astype(np.uint8)
    if ekstra is not None: w=ekstra(w)
    gem(navn,a,w,vin,pivot)
def tegn(w,f):
    s=skia.Surface(3000,3000);c=s.getCanvas();c.clear(0xFF000000);b=np.zeros((3000,3000,4),np.uint8);b[...,0]=w;b[...,3]=255
    c.drawImage(skia.Image.fromarray(b,skia.kRGBA_8888_ColorType),0,0);f(c);return s.toarray(colorType=skia.kRGBA_8888_ColorType)[...,0].copy()
V=(255,0,0);B=(0,0,0)
# ---------------- manden
def halsren(w): w[960:1130,900:1040]=np.where(poly(HOVED,4)[960:1130,900:1040]>127,0,w[960:1130,900:1040]);return w
udklip('hoved',HOVED,pivot=(985,1075));udklip('krop',KROP,pivot=(1090,1900),ekstra=halsren)
ARM=[(1322,1822),(1400,1795),(1500,1775),(1499,1830),(1512,1950),(1480,2060),(1440,2150),(1405,2240),(1370,2330),(1340,2400),(1322,2480),(1312,2570),(1302,2640),(1285,2700),(1240,2722),(1195,2753),(1150,2740),(1120,2702),(1095,2682),(1108,2605),(1130,2550),(1160,2500),(1182,2440),(1222,2340),(1262,2200),(1302,2050),(1338,1940),(1326,1880)]
udklip('arm',ARM,pivot=(1420,1850))
# ---------------- planten: bladene findes som taette flader (stregerne i gardinet er tynde og falder fra)
EL=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
o=np.where(poly([(2370,1690),(2380,1560),(2560,1500),(2560,1390),(2740,1380),(2920,1310),(2960,1500),(2985,1600),(2960,1800),(2910,1990),(2830,2010),(2660,2010),(2470,1960)],0,False)>127,Wh,0);o=np.where(poly([(2360,1500),(2560,1480),(2560,1530),(2500,1545),(2380,1640)],0,False)>127,0,o).astype(np.uint8)
mm=cv2.morphologyEx(cv2.morphologyEx((o>120).astype(np.uint8)*255,cv2.MORPH_CLOSE,EL(8)),cv2.MORPH_OPEN,EL(12));a=cv2.GaussianBlur(cv2.dilate(mm,EL(7)),(0,0),2);gem('plante',a,Wh,None,(2745,2005))
# ---------------- rummet uden mand og med tom seng
r=Wh.copy();m=np.maximum(poly(HOVED,16),poly(KROP,16));m=np.maximum(m,poly(ARM,16));yy=np.arange(3000)[:,None]
r=np.where(m>127,np.where(yy<1209,255,0),r).astype(np.uint8)
KV=[(1500,1985),(1500,1850),(1590,1760),(1625,1640),(1690,1545),(1790,1590),(1830,1615),(1985,1522),(2075,1545),(2170,1530),(2200,1470),(2290,1432),(2390,1420),(2470,1420),(2560,1462),(2606,1530),(2600,1545),(2540,1700),(2480,1720),(2400,1800),(2330,1822),(2220,1800),(2140,1860),(2030,1870),(1970,1950),(1850,2040),(1790,2020),(1760,1900),(1640,1930)]
BLAD=[(2390,1668),(2430,1618),(2490,1562),(2550,1540),(2620,1545),(2690,1585),(2704,1598),(2640,1604),(2580,1606),(2540,1640),(2500,1655),(2440,1664)]
k=poly(KV,4);bl=poly(BLAD,5);r=np.where((k>127)&(bl<128),0,r).astype(np.uint8)
def rum(c):
    for p in([(236,2768),(300,2755),(385,2800),(340,2880),(285,2880),(238,2830)],[(1825,2262),(1865,2256),(1895,2290),(1912,2345),(1870,2352),(1840,2320)],[(2110,2345),(2150,2296),(2178,2300),(2172,2370),(2148,2412)]): c.drawPath(K(p),skia.Paint(Color=0xFF000000,AntiAlias=True))
    L=lambda p,w=11: penst(c,p,w,V,.04,.04)
    L([(890,1229),(1150,1238),(1400,1247)]);L([(890,1263),(1150,1269),(1420,1276)]);c.drawPath(K([(560,1204,1),(1500,1212,1),(1500,1216,1),(560,1208,1)]),skia.Paint(Color=0xFF000000,AntiAlias=True))
    L([(880,1262),(985,1275),(1052,1330),(1078,1430),(1064,1550),(985,1604),(880,1590),(800,1592)]);L([(1480,1374),(1360,1388),(1250,1432),(1196,1520),(1222,1610),(1330,1628),(1500,1596)])
    for p in([(930,1330),(975,1400),(980,1480)],[(1290,1470),(1340,1450),(1400,1462)],[(1310,1540),(1360,1570),(1440,1560)],[(940,1720),(1080,1690),(1230,1700),(1400,1670)],[(960,1860),(1090,1820),(1210,1840)],[(1010,2010),(1140,1960),(1290,1980),(1440,1930)],[(920,2090),(1010,2060),(1120,2100)],[(1180,2110),(1270,2080),(1390,2120)]): penst(c,p,9,V,.5,.5)
    c.drawPath(K([(770,1752,1),(908,1784,1),(908,1928,1),(770,2006,1)]),skia.Paint(Color=skia.Color(*V),AntiAlias=True));L([(908,1784),(912,1860),(908,1944)],9);L([(800,1992),(856,1962),(908,1930)],12);penst(c,[(778,1908),(850,1932),(905,1948)],5,B,.1,.1)
    L([(800,2202),(930,2214),(1010,2196),(1120,2222),(1230,2208),(1330,2236),(1430,2234)],12);L([(840,2438),(1100,2442),(1370,2450)],12);L([(880,2645),(1120,2632),(1370,2612)],12)
    for p in([(930,2260),(960,2330),(955,2400)],[(1080,2250),(1100,2330)],[(1190,2260),(1225,2340),(1230,2410)],[(1310,2270),(1300,2350)]): penst(c,p,8,V,.5,.5)
    # dynen i den tomme seng
    L([(1490,1690),(1600,1640),(1760,1655),(1930,1606),(2090,1622),(2230,1590),(2330,1640),(2410,1735),(2440,1800)],12);L([(2196,1500),(2300,1452),(2430,1448),(2530,1478),(2590,1520)],12);L([(2215,1560),(2300,1540),(2400,1545)],8)
    for p in([(1530,1770),(1640,1720),(1780,1740)],[(1580,1880),(1690,1800),(1840,1790),(1960,1740)],[(1540,1960),(1660,1900),(1800,1880),(1900,1900)],[(1850,1850),(1980,1800),(2100,1810)],[(1880,1690),(1960,1670),(2060,1690)],[(2080,1720),(2180,1690),(2290,1730)],[(1720,1990),(1830,1940),(1960,1950)],[(2130,1790),(2230,1770),(2310,1800)],[(1660,1690),(1740,1700),(1800,1690)],[(2310,1490),(2370,1510),(2440,1500)]): penst(c,p,9,V,.5,.5)
r=tegn(r,rum)
vin=np.zeros((3000,3000),np.uint8);GL=[(552,2168),(585,2172),(622,2164),(612,2188),(592,2202),(576,2198),(560,2184)];TU=[(2566,2182),(2598,2172),(2634,2180),(2630,2232),(2602,2246),(2572,2234)]
vin=np.maximum(poly(GL,5),poly(TU,6));o=np.dstack([np.zeros_like(r),vin,np.where(vin>127,0,r).astype(np.uint8)]);cv2.imwrite(KS+'/dele/rum.png',o,[cv2.IMWRITE_PNG_COMPRESSION,6])
json.dump(info,open(KS+'/dele/info.json','w'));print(info)

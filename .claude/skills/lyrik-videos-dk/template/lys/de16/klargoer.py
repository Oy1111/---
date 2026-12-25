#!/usr/bin/env python3
"""klargør alle billeder til de 16 klip:  ROD=arbejdsmappe python3 klargoer.py FOTOMAPPE
FOTOMAPPE er den, hent_billeder.sh har lavet. Frie fotos hentes til ROD/fo (StockSnap CC0 og Burst), og udsnittene lægges i ROD/ud. Omridset af personerne findes første gang, klippet kører."""
import os,subprocess,sys,cv2
from concurrent.futures import ThreadPoolExecutor as T
ROD=os.environ['ROD'].rstrip('/')+'/'; V=sys.argv[1].rstrip('/')+'/'; F=ROD+'fo/'; U=ROD+'ud/'; [os.makedirs(m,exist_ok=True) for m in (F,U)]
SS=['UVSNXMW1SY','LLR7GN4RIT','5NLKT00MVB','LFKUHOHQJN','2010434197','JM6KOTW1NW']; BU={'paraply':('red-umbrella-walk-in-the-rain',1400),'professional-man-portrait':('professional-man-portrait',1600),'hand-with-idea-lightbulb':('hand-with-idea-lightbulb',1600),'puffy-cloud':('puffy-cloud',1600)}
def hent(q): n,u=q; f=F+n+'.jpg'; return os.path.exists(f) or subprocess.run(['curl','-sf','-m','40','--retry','2','-A','Mozilla/5.0','-o',f,u]).returncode==0
J=[(i,f'https://cdn.stocksnap.io/img-thumbs/960w/{i}.jpg') for i in SS]+[(n,f'https://burst.shopifycdn.com/photos/{b}.jpg?width={w}&format=pjpg&exif=0&iptc=0') for n,(b,w) in BU.items()]
with T(5) as p: ok=list(p.map(hent,J))
# udsnit: fil, kilde, (x0, y0, x1, y1), (bredde, højde)
D=[('tg_a',V+'yt_topgunn/nj_1',(0,0,628,720),(754,864)),('tg_b',V+'yt_topgunn/nj_1',(634,0,1280,720),(775,864)),('nj_gl',V+'yt_nikjay/hot_1',(0,60,480,315),(1280,680)),
 ('be_balou_0',V+'yt_benny/balou_0',(3,90,1277,630),(2123,900)),('be_blod_0',V+'yt_benny/blod_0',(3,3,1277,717),(1606,900)),('be_spark_2',V+'yt_benny/spark_2',(203,3,833,717),(794,900)),
 ('demon_0',V+'yt_merro/demon_0',(307,0,1100,720),(1212,1100)),('jamaika',V+'yt_jamaika/champ_3',(380,0,1180,720),(1200,1080)),
 ('hjerne',F+'5NLKT00MVB',(240,128,720,544),(864,749)),('paraply',F+'paraply',(350,354,910,671),(560,317)),('hund',F+'JM6KOTW1NW',None,None),('sky',F+'puffy-cloud',None,None),
 ('mand',F+'professional-man-portrait',(80,0,1520,1067),(1350,1000)),('kvinde',F+'LFKUHOHQJN',(0,0,960,1440),(667,1000)),('haand',F+'hand-with-idea-lightbulb',(720,266,1600,1067),(1099,1000)),('ligger',F+'2010434197',(0,288,528,640),(1500,1000))]
mangler=[n for (n,_),o in zip(J,ok) if not o]
for n,k,r,s in D:
    I=cv2.imread(k+'.jpg')
    if I is None: mangler.append(k); continue
    if r: I=I[r[1]:r[3],r[0]:r[2]]; I=cv2.resize(I,s,interpolation=cv2.INTER_CUBIC if s[0]>I.shape[1] else cv2.INTER_AREA)
    cv2.imwrite(U+n+'.jpg',I,[1,95])
print(len(D)-sum(1 for m in mangler if '/' in m),'udsnit i',U,'| mangler:',mangler or 'intet')

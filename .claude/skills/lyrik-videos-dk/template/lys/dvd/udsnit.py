# trækker de brugte sekunder ud som billeder i 30 i sekundet: pl/<navn>/0001.jpg
import subprocess,os,sys,cv2
from concurrent.futures import ThreadPoolExecutor as T
K={ # navn: (fil, start, fart, sek ud, midte x 0-1)
 'spot':('m1038',1.0,1.,3.6,.5),'scene':('m4188',8.,1.,1.8,.52),'kaktus':('m4049',2.,2.2,1.4,.78),'cowboy':('m1150',9.,1.,2.5,.5),
 'spejl':('m50756',.15,1.,1.3,.66),'folk':('m4437',15.5,1.,1.2,.42),'fjern1':('fjern',62.,1.,.9,.45),'fjern2':('fjern',95.,1.,1.4,.38),
 'mik':('m4632',1.6,1.,1.1,.62),'vinge':('m4204',5.,2.,1.5,.62),'palme':('m1191',3.,1.,1.9,.5),'studie':('m2955',3.2,1.,1.5,.47),
 'mand':('m28287',10.4,1.,3.4,.5),'stjerne':('m4148',3.,5.,1.3,.5),'glas':('m4416',21.,1.2,1.2,.53),'oeje':('m4257',1.35,1.25,1.3,.5),
 'boers':('by',.4,1.,1.4,.5),'mobil1':('m41165',12.,1.,1.4,.44),'mobil2':('m4915',11.2,1.,1.5,.6),'vej':('vej',0.,3.,1.8,.36),
 'blaende':('m2374',6.3,2.9,2.2,.5),'kryds':('m4401',2.2,3.,1.5,.5),'mobil3':('m144',9.,1.,1.2,.3),'seng':('m39789',3.4,1.,2.4,.68),
 'kamera':('m1512',20.5,1.,1.2,.55),'alene':('m34486',5.,1.,1.7,.5),'prop':('m51549',4.1,1.,1.5,.5),'skaenk':('m51631',.2,1.3,1.8,.5),
 'nat':('seoul',.6,1.,2.2,.68),'bold':('m43484',.75,.8,1.,.5),'tric':('m42541',3.,1.,1.8,.5),'by':('kryds0',0,1,1,.5)}
del K['by']; BRED=('spot','studie')
def en(n):
    f,t,s,d,cx=K[n]; os.makedirs('pl/'+n,exist_ok=True); w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f'kl/{f}.mp4'],capture_output=True,text=True).stdout.strip().split(',')[:2])
    cw=min(w,int(h*9/16*(1.62 if n in BRED else 1.14))//2*2); x=int(min(max(cx*w-cw/2,0),w-cw)); vf=f'setpts=PTS/{s},fps=30,crop={cw}:{h}:{x}:0'+(',scale=702:1080' if h>1100 else '')
    r=subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-t',str(d*s+.3),'-i',f'kl/{f}.mp4','-an','-vf',vf,'-frames:v',str(round(d*30)),'-q:v','2',f'pl/{n}/%04d.jpg'],capture_output=True,text=True); return n,len(os.listdir('pl/'+n)),(cw,h),r.stderr[-200:]
N=sys.argv[1:] or list(K)
with T(4) as p:
    for q in p.map(en,N): print(*q,end=' | ')

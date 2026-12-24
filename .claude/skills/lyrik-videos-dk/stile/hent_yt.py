"""python3 hent_yt.py navn=ID ...   henter cover og tre billeder i fuld størrelse fra hver video + titel (oembed) + ét ark"""
import sys,cv2,numpy as np,subprocess,json
from concurrent.futures import ThreadPoolExecutor as T
def en(a):
    n,i=a.split('=',1); u=f'https://i.ytimg.com/vi/{i}/'; R=[]
    t=subprocess.run(['curl','-s','-m','15','-G','https://www.youtube.com/oembed','--data-urlencode',f'url=https://www.youtube.com/watch?v={i}','--data-urlencode','format=json'],capture_output=True,text=True).stdout
    try: t=json.loads(t); t=t['title']+' / '+t['author_name']
    except Exception: t='?'
    for k,L in enumerate((('maxresdefault','sddefault','hqdefault'),('maxres1','hq1'),('maxres2','hq2'),('maxres3','hq3'))):
        for q in L:
            f=f'{n}_{k}.jpg'; r=subprocess.run(['curl','-s','-m','25','--retry','2','-o',f,'-w','%{http_code}',u+q+'.jpg'],capture_output=True,text=True).stdout
            I=cv2.imread(f) if r=='200' else None
            if I is not None: R.append((f,I)); break
    return n,t,R
with T(6) as p: A=list(p.map(en,sys.argv[1:]))
S=[]
for n,t,R in A:
    print(n,'|',t,'|',[I.shape[:2] for _,I in R]); r=[]
    for f,I in (R+[(None,np.zeros((90,160,3),np.uint8))]*4)[:4]: I=cv2.resize(I,(400,225)); cv2.putText(I,str(f),(5,218),0,.6,(80,255,255),2); r.append(I)
    S.append(np.hstack(r))
cv2.imwrite('ark.jpg',np.vstack(S))

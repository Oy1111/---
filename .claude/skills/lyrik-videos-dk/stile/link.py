"""python3 stile/link.py LINK [mappe] : kigger paa et YouTube-link foer en edit (brugeren 2026-12-23: "kig altid paa det link, jeg sender").
Henter coveret og tre billeder fra selve videoen (i.ytimg.com virker, ogsaa naar YouTube selv er blokeret), og siger, om det er et COVER eller en MUSIKVIDEO.
COVER      -> coveret styrer KUN NOGLE FAA GANGE hele stilen (brugeren 2026-12-23, kl. 19.23). vaelg_stil.py traekker rollen:
              slet ikke / kun farverne / som en ting i videoen (plade, plakat, mobil) / hele stilen
MUSIKVIDEO -> brug klip fra den i editten (brugeren 2026-12-31): python3 stile/musikvideo.py "Kunstner - Titel" mappe
Skriver cover.jpg, v1-v3.jpg og ark.jpg i mappen og viser coverets farver"""
import sys,re,os,subprocess,numpy as np,cv2
def hent(u,f):
    r=subprocess.run(['curl','-s','-m','25','--retry','2','-o',f,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    I=cv2.imread(f) if r=='200' else None
    if I is None and os.path.exists(f): os.remove(f)
    return I
def uden_kant(I,g=14):
    """klipper de ensfarvede striber i siderne (og oppe/nede) af, som YouTube laver om et firkantet cover"""
    d=np.abs(np.diff(I.astype(np.int16),axis=0)).max(2);k=np.where((d>g).mean(0)>.01)[0];d=np.abs(np.diff(I.astype(np.int16),axis=1)).max(2);r=np.where((d>g).mean(1)>.01)[0]
    if len(k)<40 or len(r)<40: return I
    x0,x1,y0,y1=k[0],k[-1]+1,r[0],r[-1]+1;h,w=I.shape[:2]
    if h*1.2<w and x0>w*.1: x0,x1=(w-h)//2,(w+h)//2;y0,y1=0,h                      # firkantet cover midt i et 16:9-billede
    return I[y0:y1,x0:x1]
def farver(I,k=6):
    P=cv2.resize(I,(96,96),interpolation=cv2.INTER_AREA).reshape(-1,3).astype(np.float32);cv2.setRNGSeed(3)
    _,l,c=cv2.kmeans(P,k,None,(3,40,.5),4,cv2.KMEANS_PP_CENTERS);n=np.bincount(l.ravel(),minlength=k);o=np.argsort(-n)
    return [('#%02x%02x%02x'%tuple(int(v) for v in c[i][::-1]),n[i]/len(P)) for i in o]
if __name__=='__main__':
    m=re.search(r'(?:youtu\.be/|v=|shorts/|embed/|live/)([A-Za-z0-9_-]{11})',sys.argv[1])
    if not m: sys.exit('kan ikke finde videoens id i linket')
    d=sys.argv[2] if len(sys.argv)>2 else '.';os.makedirs(d,exist_ok=True);u='https://i.ytimg.com/vi/%s/'%m[1]
    C=next((x for x in (hent(u+n+'.jpg',d+'/cover.jpg') for n in ('maxresdefault','sddefault','hqdefault')) if x is not None),None)
    V=[]
    for i in (1,2,3): x=hent(u+'maxres%d.jpg'%i,d+'/v%d.jpg'%i);x=hent(u+'hq%d.jpg'%i,d+'/v%d.jpg'%i) if x is None else x;V.append(x)
    V=[x for x in V if x is not None]
    if C is None and not V: sys.exit('ingen billeder (er linket rigtigt, og er i.ytimg.com aabent?)')
    s=[cv2.resize(x,(160,90),interpolation=cv2.INTER_AREA).astype(np.float32) for x in V];f=max([np.abs(a-b).mean() for i,a in enumerate(s) for b in s[i+1:]] or [0])
    print('%s  (forskel mellem de tre billeder: %.1f)'%('MUSIKVIDEO: rigtige billeder, rapperen kan maaske bruges' if f>7 else 'COVER: vaelg_stil.py traekker, om du bruger farverne, et billede af det, hele stilen eller slet intet',f))
    K=uden_kant(V[0] if f<=7 and V else C);cv2.imwrite(d+'/cover_uden_kant.jpg',K,[1,95]);print('cover uden kant %dx%d  farver: %s'%(K.shape[1],K.shape[0],'  '.join('%s %d%%'%(h,round(100*p)) for h,p in farver(K))))
    A=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in ([C] if C is not None else [])+V];A+=[np.zeros_like(A[0])]*(-len(A)%2);cv2.imwrite(d+'/ark.jpg',np.vstack([np.hstack(A[i:i+2]) for i in range(0,len(A),2)]),[1,90]);print('se',d+'/ark.jpg')

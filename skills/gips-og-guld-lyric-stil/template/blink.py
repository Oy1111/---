"""blink.py [antal] – sidste kontrol af mellembilleder: finder dem, der stikker mest ud fra begge naboer, og lægger de værste i test/blink.jpg.
r = rigtig render, w = beregnet mellembillede. Høje tal i piskesmæld og på hårde hændelser er normalt; se på arket, om kanter eller stænger er knækket."""
import cv2,numpy as np,os,sys
from concurrent.futures import ThreadPoolExecutor
SC=[('block',0,868),('stage',868,1154),('final',1154,1320)]; KLIP={s for _,s,_ in SC}|{e-1 for *_,e in SC}
def kilde(f):
    d=next(n for n,a,b in SC if a<=f<b)
    for p in(f'fr/{d}/{f:05d}.jpg',f'fr/{d}/w{f:05d}.jpg'):
        if os.path.exists(p): return p
def lille(f): return cv2.GaussianBlur(cv2.resize(cv2.imread(kilde(f),0),(180,320),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),1.)
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 20; N=SC[-1][2]
    with ThreadPoolExecutor(4) as e: G=np.stack(list(e.map(lille,range(N))))
    o=[]
    for f in range(1,N-1):
        if f in KLIP or '/w' not in kilde(f): continue
        d=np.maximum(np.abs(G[f]-.5*(G[f-1]+G[f+1]))-.75*np.abs(G[f+1]-G[f-1])-2.5,0); o.append((float(cv2.blur(d,(24,24)).max()),float(d.mean()),f))
    o.sort(reverse=True); print('frame:lokalt udsving/gennemsnit ',' '.join(f'{f}:{a:.0f}/{b:.1f}' for a,b,f in o[:n])); I=[]
    for *_,f in o[:n]:
        a=cv2.resize(cv2.imread(kilde(f)),(270,480),interpolation=cv2.INTER_AREA); cv2.putText(a,str(f),(6,470),0,.6,(0,220,255),2); I.append(a)
    while len(I)%7: I.append(I[0]*0)
    os.makedirs('test',exist_ok=True); cv2.imwrite('test/blink.jpg',cv2.vconcat([cv2.hconcat(I[k:k+7]) for k in range(0,len(I),7)]),[1,91])

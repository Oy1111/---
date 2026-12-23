"""kontrol af den faerdige fil: python3 kontrol.py fil.mp4 ud-praefiks. Lysstyrke pr. billede, sorte/hvide billeder, frosne billeder og enkelt-billede-blink"""
import sys,cv2,numpy as np
v=cv2.VideoCapture(sys.argv[1]);S=[];n=0
while True:
    ok,f=v.read()
    if not ok: break
    S.append(cv2.resize(f,(54,96),interpolation=cv2.INTER_AREA).astype(np.float32));n+=1
S=np.stack(S);m=S.mean((1,2,3))/255;d=np.abs(np.diff(S,axis=0)).mean((1,2,3))/255
print('billeder',n,'%.3f s'%(n/30));print('sorte (<.02):',[round(i/30,2) for i in np.where(m<.02)[0]]);print('hvide (>.85):',[round(i/30,2) for i in np.where(m>.85)[0]])
fr=np.where(d<.0008)[0];print('frosne naboer:',len(fr),[round(i/30,2) for i in fr[:12]])
bl=[i for i in range(1,n-1) if d[i-1]>.05 and d[i]>.05 and np.abs(S[i-1]-S[i+1]).mean()/255<.35*min(d[i-1],d[i])];print('enkelt-billede-blink:',[round(i/30,2) for i in bl])
g=S.mean((1,2))[:, :];lum=m;fl=0;pr=0
for i in range(1,n):
    a=lum[i]-lum[i-1]
    if abs(a)>.10: fl+=1
print('spring i lysstyrke over 10 %:',fl);k=[round(i/30,2) for i in range(1,n) if abs(lum[i]-lum[i-1])>.10];print(k)

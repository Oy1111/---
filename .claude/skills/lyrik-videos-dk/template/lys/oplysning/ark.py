# kontaktark af en film: ark.py id trin kolonner [start slut]
import cv2,sys,numpy as np,os
S=os.environ['ROD']+'/'
def lav(i,trin,kol=16,a=0,b=None,w=112,tag=''):
    c=cv2.VideoCapture(f'{S}film/{i}.mp4'); fps=c.get(5); n=int(c.get(7)); b=b or n/fps; A=[]; k=0; naeste=a
    if a>30: c.set(cv2.CAP_PROP_POS_FRAMES,int((a)*fps)); k=int(c.get(1))
    while k/fps<b:
        ok=c.grab()
        if not ok: break
        if k/fps>=naeste:
            ok,I=c.retrieve(); I=cv2.resize(I,(w,int(w*.75)),interpolation=cv2.INTER_AREA); s=f'{int(naeste)//60}:{naeste%60:04.1f}' if trin<1 else f'{int(naeste)//60}:{int(naeste)%60:02d}'; cv2.putText(I,s,(2,10),0,.34,(0,0,0),2,cv2.LINE_AA); cv2.putText(I,s,(2,10),0,.34,(0,255,255),1,cv2.LINE_AA); A.append(I); naeste+=trin
        k+=1
    while len(A)%kol: A.append(np.zeros_like(A[0]))
    O=np.vstack([np.hstack(A[j:j+kol]) for j in range(0,len(A),kol)]); f=f'{S}film/ark_{i[:28]}{tag}.jpg'; cv2.imwrite(f,O,[1,86]); print(f,O.shape,round(n/fps))
if __name__=='__main__':
    a=sys.argv; lav(a[1],float(a[2]),int(a[3]),*(float(x) for x in a[4:6]),**({'w':int(a[6]),'tag':a[7]} if len(a)>7 else {}))

import cv2,sys,numpy as np
# ét stort billede pr. klip med gitter i klippets egne procent, til at læse forsvindingspunktet
A=[]
for a in sys.argv[2:]:
    n,s=a.split(':'); c=cv2.VideoCapture(f'film/raa/{n}.mp4'); c.set(1,int(float(s)*c.get(5))); ok,I=c.read(); h,w=I.shape[:2]; k=620/h; I=cv2.resize(I,(int(w*k),620),interpolation=cv2.INTER_AREA)
    I=(255*(I/255.)**.6).astype(np.uint8); w=I.shape[1]
    for i in range(1,20):
        g=(0,200,200) if i%2==0 else (70,70,0)
        if i%2==0: cv2.putText(I,f'{i*5}',(2,int(620*i/20)-2),0,.35,g,1); cv2.putText(I,f'{i*5}',(int(w*i/20)+2,614),0,.35,g,1)
        I[int(620*i/20),::3]=g; I[::3,int(w*i/20)]=g
    cv2.putText(I,a,(4,14),0,.5,(80,255,80),1); A.append(I)
R=[];r=[];b=0
for I in A:
    if b+I.shape[1]>2000: R.append(np.hstack(r)); r=[];b=0
    r.append(I); b+=I.shape[1]
R.append(np.hstack(r)); m=max(x.shape[1] for x in R); cv2.imwrite(sys.argv[1],np.vstack([np.pad(x,((0,0),(0,m-x.shape[1]),(0,0))) for x in R]),[1,85])

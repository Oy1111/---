# hele klippet som smaa billeder med tid: rulle.py ud.jpg navn antal kolonner
import cv2,sys,numpy as np
ud,n,k,kol=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); c=cv2.VideoCapture(f'film/raa/{n}.mp4'); N=int(c.get(7)); f=c.get(5); A=[]; T=[int((i+.5)*N/k) for i in range(k)]; i=0
while T and c.grab():
    if i==T[0]:
        T.pop(0); ok,I=c.retrieve(); h,w=I.shape[:2]; I=cv2.resize(I,(int(230*w/h),230) if w>h else (150,267),interpolation=cv2.INTER_AREA); cv2.putText(I,f'{i/f:.1f}',(4,16),0,.5,(80,255,255),1); A.append(I)
    i+=1
while len(A)%kol: A.append(np.zeros_like(A[0]))
cv2.imwrite(ud,np.vstack([np.hstack(A[i:i+kol]) for i in range(0,len(A),kol)]))

# strimler af filmen: strimler.py film ud.jpg fra til trin kolonner [hoejde]
import cv2,sys,numpy as np
f,ud,a,b,k,c=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); h=int(sys.argv[7]) if len(sys.argv)>7 else 420; C=cv2.VideoCapture(f); C.set(1,a); A=[]
for i in range(a,b):
    if not C.grab(): break
    if (i-a)%k==0: I=cv2.resize(C.retrieve()[1],(h*9//16,h),interpolation=cv2.INTER_AREA); cv2.putText(I,str(i),(4,h-6),0,.45,(80,255,255),1); A.append(I)
while len(A)%c: A.append(np.zeros_like(A[0]))
cv2.imwrite(ud,np.vstack([np.hstack(A[i:i+c]) for i in range(0,len(A),c)]))

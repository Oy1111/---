import cv2,numpy as np
I=cv2.imread('bi/716505768.jpg'); s=.5; J=cv2.resize(I,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,w=J.shape[:2]
m=np.full((h,w),cv2.GC_BGD,np.uint8)
P=np.array([(1030,215),(1140,130),(1140,340),(1240,370),(1350,430),(1290,560),(1190,600),(1140,680),(1110,800),(1110,900),(1150,960),(1430,980),(1430,1060),(1250,1070),(1160,1050),(1160,1130),(1260,1240),(1220,1250),(1130,1150),(1000,1170),(900,1100),(810,980),(780,1070),(740,1000),(710,940),(740,840),(600,840),(640,720),(700,630),(800,570),(830,520),(920,430),(980,400)])*s
cv2.fillPoly(m,[P.astype(np.int32)],cv2.GC_PR_FGD)
K=np.array([(1040,430),(1180,420),(1220,500),(1150,570),(1120,640),(1080,760),(1080,850),(1060,1010),(1120,1090),(1000,1120),(880,1030),(840,940),(830,800),(840,600),(930,480)])*s; cv2.fillPoly(m,[K.astype(np.int32)],cv2.GC_FGD)
b=np.zeros((1,65)); f=np.zeros((1,65)); cv2.grabCut(J,m,None,b,f,6,cv2.GC_INIT_WITH_MASK)
a=((m==1)|(m==3)).astype(np.uint8); n,L,st,_=cv2.connectedComponentsWithStats(a); k=1+st[1:,4].argmax(); a=(L==k).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),.9); a=np.clip((a-.28)/.6,0,1)
q=np.dstack([J,(a*255).astype(np.uint8)]); q=cv2.rotate(q,cv2.ROTATE_90_CLOCKWISE); y,x=np.where(q[...,3]>20); q=q[y.min()-4:y.max()+5,x.min()-4:x.max()+5]; print(q.shape); cv2.imwrite('f/bi.png',q)
A=q[...,3:]/255.; cv2.imwrite('f/bi_ark.jpg',(q[...,:3]*A+190*(1-A)).astype(np.uint8))

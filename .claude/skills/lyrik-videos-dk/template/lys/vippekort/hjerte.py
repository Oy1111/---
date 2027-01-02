"""urvaerket ud af roentgenbilledet: et loest udklip (hjerte.png) og billedet uden det (ai/roentgen_u.png)"""
import cv2, numpy as np, os
S=os.environ['S']+'/'; I=cv2.imread(S+'ai/roentgen.png'); x0,y0,x1,y1=250,890,400,1075
C=I[y0:y1,x0:x1]; m=np.full(C.shape[:2],cv2.GC_BGD,np.uint8); cv2.circle(m,(315-x0,953-y0),54,cv2.GC_PR_FGD,-1); cv2.line(m,(330-x0,990-y0),(372-x0,1048-y0),cv2.GC_PR_FGD,24); cv2.circle(m,(315-x0,953-y0),36,cv2.GC_FGD,-1); cv2.line(m,(333-x0,996-y0),(362-x0,1036-y0),cv2.GC_FGD,4)
a,b=np.zeros((1,65)),np.zeros((1,65)); cv2.grabCut(C,m,None,a,b,6,cv2.GC_INIT_WITH_MASK); M=((m==1)|(m==3)).astype(np.uint8)*255
n,l,st,_=cv2.connectedComponentsWithStats(M); M=(l==1+st[1:,4].argmax()).astype(np.uint8)*255; M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
U=cv2.resize(np.dstack([C,cv2.GaussianBlur(M,(3,3),0)]),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); cv2.imwrite(S+'b/hjerte.png',U)
# troejen igen, hvor urvaerket sad: et stykke strik fra siden, blødt kantet
V=I.copy().astype(np.float32); d=cv2.GaussianBlur(cv2.dilate(M,np.ones((25,25),np.uint8)),(21,21),0)[...,None]/255.; src=I[y0:y1,x0-128:x1-128].astype(np.float32); src*= (C.mean()/src.mean()); V[y0:y1,x0:x1]=V[y0:y1,x0:x1]*(1-d)+src*d; cv2.imwrite(S+'ai/roentgen_u.png',V.astype(np.uint8))
g=np.full(U.shape[:2]+(3,),90.); A=U[...,3:]/255.; cv2.imwrite('z.jpg',np.hstack([cv2.resize((g*(1-A)+U[...,:3]*A).astype(np.uint8),(600,740)),cv2.resize(V[700:1120].astype(np.uint8),(1127,740))]))

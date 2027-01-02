"""fodbolden (med hendes haand om) fra det andet billede, lagt frit paa knaeet ved siden af skiltet -> ai/hund_b4.png"""
import cv2, numpy as np, os
S=os.environ['S']+'/'; A=cv2.imread(S+'ai/hund_b2.png').astype(np.float32); B=cv2.imread(S+'ai/hund_b3.png').astype(np.float32); h,w=B.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
cx,cy,r=464.5,475.,71.; rb=cv2.GaussianBlur(A[...,2]-A[...,0],(0,0),1.); ly=A.mean(2); hud=(rb>16)&(rb<98)&(ly>105)&(X>456)&(X<578)&(Y>478)&(Y<560)&(np.hypot(X-cx,Y-cy)>r-22)
m=((np.hypot(X-cx,Y-cy)<r)|hud).astype(np.uint8); m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),.8)
s=1.1; M=np.float32([[s,0,500-s*cx],[0,s,742-s*cy]]); m2=cv2.warpAffine(m,M,(w,h)); I=cv2.warpAffine(A,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
sk=cv2.GaussianBlur(cv2.warpAffine(m2,np.float32([[1,0,9],[0,1,10]]),(w,h)),(0,0),7)[...,None]; T=B*(1-.62*sk*(1-m2[...,None])); T=T*(1-m2[...,None])+I*m2[...,None]; cv2.imwrite(S+'ai/hund_b4.png',np.clip(T,0,255).astype(np.uint8)); cv2.imwrite('z.jpg',cv2.resize(T[500:1000,150:640].clip(0,255).astype(np.uint8),None,fx=2,fy=2))

"""masken faar hendes eget smil: ansigtet fra portraettet lagt paa maskens form, under fingrene -> ai/maske_c.png"""
import cv2, numpy as np, os, math
S=os.environ['S']+'/'; M=cv2.imread(S+'ai/maske_b.png').astype(np.float32); P=cv2.imread(S+'ai/portraet.png').astype(np.float32); h,w=M.shape[:2]
def lg(s,v,p=(319,486),q=(325,752)): c,d=math.cos(math.radians(v))*s,math.sin(math.radians(v))*s; return np.float32([[c,-d,q[0]-c*p[0]+d*p[1]],[d,c,q[1]-d*p[0]-c*p[1]]])
F=cv2.warpAffine(P,lg(.74,6),(w,h),flags=cv2.INTER_AREA)
Y,X=np.mgrid[0:h,0:w].astype(np.float32); rb=cv2.GaussianBlur(M[...,2]-M[...,0],(0,0),1.1); ly=cv2.GaussianBlur(M.mean(2),(0,0),1.0)
inde=((X-309)/104)**2+((Y-792)/122)**2<1.0; inde&=Y>682; m=((rb<22)&(ly>120)&inde).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
ind=cv2.GaussianBlur(cv2.erode(m,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),2.2)[...,None]        # en lys kant af gummi hele vejen rundt
sk=cv2.GaussianBlur(M.mean(2),(0,0),5); sk=(sk/np.percentile(sk[m>0],70))[...,None]; T=M*(1-ind)+np.clip(F*np.clip(sk,.55,1.12)*.98,0,255)*ind
# kanten af masken faar tykkelse
k=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype(np.float32); T-=cv2.GaussianBlur(k,(0,0),1.)[...,None]*40
cv2.imwrite(S+'ai/maske_c.png',np.clip(T,0,255).astype(np.uint8)); cv2.imwrite('z.jpg',cv2.resize(np.hstack([T[420:1120],np.repeat(m[420:1120,:,None]*255.,3,2)]),None,fx=1.2,fy=1.2))

import cv2,numpy as np
I=cv2.imread('fo/monark.jpg'); h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV); H,S,V=[h[...,i].astype(int) for i in range(3)]
b=np.zeros(H.shape,bool); b[318:640,18:366]=1; o=(cv2.imread('mk/sf_h.png',0)>120)&b
m=((V<78)|o|((S<80)&(V>130)))&b; m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)))
k,l,s,c=cv2.connectedComponentsWithStats(m); m=(l==np.argmax(s[1:,4])+1).astype(np.uint8)
X0,X1,Y0,Y1=10,366,318,645; g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY); sp=lambda a: np.hstack([a[Y0:Y1,X0:X1],a[Y0:Y1,X0:X1][:,::-1]])
cv2.imwrite('mk/sf.png',np.dstack([sp(g),sp(cv2.GaussianBlur(o.astype(np.uint8)*255,(0,0),.9)),np.zeros_like(sp(g)),sp(cv2.GaussianBlur(m*255,(0,0),1.1))]))
print(sp(g).shape); q=cv2.imread('mk/sf.png',-1); cv2.imwrite('mk2.jpg',np.hstack([q[...,0],q[...,1],q[...,3]]))

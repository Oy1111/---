"""haanden klippet fri af donuten (fotoet er fra StockSnap, CC0)"""
import cv2,numpy as np,os
R=os.environ['ROD'];I=cv2.imread(R+'/f/hand.jpg').astype('f4');hsv=cv2.cvtColor(I.astype('u1'),cv2.COLOR_BGR2HSV).astype('f4')
g=I.mean(2);sat=hsv[...,1];x,y=np.meshgrid(np.arange(960),np.arange(640));bag=cv2.GaussianBlur(np.median(I[:60],0).mean()*np.ones_like(g),(0,0),3)
a=np.clip((sat-26)/18,0,1);d=np.hypot(x-421,y-315);donut=(d<150)&((g<118)|(d<118));a[cv2.dilate(donut.astype('u1'),np.ones((5,5)))>0]=0
n,l,s,_=cv2.connectedComponentsWithStats((a>.5).astype('u1'));k=1+np.argmax(s[1:,4]);a*=cv2.dilate((l==k).astype('u1'),np.ones((3,3)));f=cv2.morphologyEx((a>.5).astype('u1'),cv2.MORPH_CLOSE,np.ones((25,25)));f[d<150]=(a>.5)[d<150];a=np.maximum(a,cv2.erode(f,np.ones((5,5))).astype('f4'));a[(x<449)&(y<300)]=0;a[(d<141)]=0;a[(y<300)&(x<545)&(y>.42*(x-449)+176)]=0;hvid=cv2.dilate(((g>214)&(sat<24)).astype('u1'),np.ones((5,5)));a[hvid>0]=0
n,l,s,_=cv2.connectedComponentsWithStats((a>.5).astype('u1'));k=1+np.argmax(s[1:,4]);a*=(l==k);a=cv2.GaussianBlur(a,(0,0),1.)
cv2.imwrite(R+'/p/haand.png',np.dstack([I,np.clip(a,0,1)*255]).astype('u1'));J=I.copy();J=J*a[...,None]+(1-a[...,None])*np.array([60,160,60]);cv2.imwrite(R+'/st/haand.jpg',J)
E=cv2.resize(cv2.imread(R+'/f/jord.jpg',0),(1200,1200));q=(cv2.GaussianBlur(E,(0,0),3)>22);ys,xs=np.where(q);print('jord',xs.min(),xs.max(),ys.min(),ys.max())

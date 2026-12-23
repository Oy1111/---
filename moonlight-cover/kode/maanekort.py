# laver dele/maane.png: maanens forside set lige paa, ud fra NASA's maanekort (LROC). brug: python3 maanekort.py kort.tif
import cv2,numpy as np,sys,os
K=cv2.imread(sys.argv[1],-1).astype(np.float32);K=K.mean(2) if K.ndim==3 else K;K/=K.max();h,w=K.shape;n=1100;y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x+.5)/n*2-1;y=(y+.5)/n*2-1;d=np.sqrt(x*x+y*y);k=np.where(d>.998,.998/np.maximum(d,1e-6),1);x*=k;y*=k;z=np.sqrt(np.maximum(1-x*x-y*y,0));lon=np.arctan2(x,z);lat=np.arcsin(-y)
A=cv2.remap(K,((lon/np.pi+1)/2*w-.5).astype(np.float32),((.5-lat/np.pi)*h-.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP);m=d<.97;b=cv2.GaussianBlur(A,(0,0),90);A=A+1.1*(A-cv2.GaussianBlur(A,(0,0),7));lo,hi=np.percentile(A[m],[2,98.5]);A=np.clip((A-lo)/(hi-lo),0,1)**.85*.86+.12
cv2.imwrite(os.path.dirname(os.path.abspath(__file__))+'/../dele/maane.png',np.clip(A*255,0,255).astype(np.uint8))

"""coveret -> frit udklip (rgba) og ansigtets kant som en kurve x(y). Kør én gang"""
import cv2,numpy as np,os
from rembg import remove,new_session
from scipy.signal import medfilt
from scipy.ndimage import gaussian_filter1d
R=os.environ['ROD'];I=cv2.imread(R+'/f/cov1400.jpg')
I[590:700,1110:1400]=I[470:580,1110:1400]          # titlen paa coveret er malet over med vaeggen lige ovenover
a=np.array(remove(cv2.cvtColor(I,cv2.COLOR_BGR2RGB),session=new_session('isnet-general-use'),only_mask=True)).astype('f4')/255
G=cv2.GaussianBlur(I,(0,0),1.3).astype('f4');g=G@np.float32((.114,.587,.299));rod=G[...,2]-G[...,1]
inde=np.maximum(np.clip((165-g)/40,0,1),np.clip((rod-18)/14,0,1));m=a.copy();m[:1060]=np.maximum(m[:1060]*inde[:1060],(np.clip((150-g)/50,0,1)*(cv2.dilate(a,np.ones((25,25)))>.3))[:1060])
n,l,s,_=cv2.connectedComponentsWithStats((m>.5).astype('u1'));k=1+np.argmax(s[1:,4]);m*=cv2.dilate((l==k).astype('u1'),np.ones((5,5)))
n,l,s,_=cv2.connectedComponentsWithStats((m<.5).astype('u1'))
for i in range(1,n):
    if s[i,4]<2500:m[cv2.dilate((l==i).astype('u1'),np.ones((5,5)))>0]=1
m=np.clip((cv2.GaussianBlur(m,(0,0),2.2)-.5)*2.2+.5,0,1);D=cv2.fastNlMeansDenoisingColored(I,None,5,9,5,15)
# ingen lys rand: farven i kanten hentes inde fra hovedet
q=(cv2.erode((m>.98).astype('u1'),np.ones((7,7)))).astype('f4');t=cv2.GaussianBlur(q,(0,0),5);F=cv2.GaussianBlur(D.astype('f4')*q[...,None],(0,0),5)/np.maximum(t,1e-4)[...,None];v=cv2.GaussianBlur(q,(0,0),1.2)[...,None];I=np.where(t[...,None]>1e-3,D*v+F*(1-v),D).clip(0,255).astype('u1');cv2.imwrite(R+'/p/kundo.png',np.dstack([I,(m*255).astype('u1')]))
x=np.array([np.where(m[y]>.5)[0].max() if (m[y]>.5).any() else 0 for y in range(1400)],'f8');q=medfilt(x,31);x=np.where(abs(x-q)>7,q,x);x=gaussian_filter1d(x,2.2);np.save(R+'/p/kant.npy',x)
J=I.copy();J[m<.5]=(60,160,60)
for y in range(1400):cv2.circle(J,(int(x[y]),y),2,(0,0,255),-1)
cv2.imwrite(R+'/st/profil.jpg',cv2.resize(J,(700,700)))

"""AI-tingene klippet fri: manden, bamsen, pizzaen, skoen"""
import cv2,numpy as np,os,sys
from rembg import remove,new_session
R=os.environ['ROD'];N=new_session('isnet-general-use');J=[]
def fri(I,navn,stoerst=True):
    a=np.array(remove(cv2.cvtColor(I,cv2.COLOR_BGR2RGB),session=N,only_mask=True)).astype('f4')/255
    if stoerst:n,l,s,_=cv2.connectedComponentsWithStats((a>.5).astype('u1'));k=1+np.argmax(s[1:,4]);a*=cv2.dilate((l==k).astype('u1'),np.ones((5,5)))
    ys,xs=np.where(a>.1);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;O=np.dstack([I,np.clip(a,0,1)*255]).astype('u1')[y0:y1,x0:x1];cv2.imwrite(f'{R}/p/{navn}.png',O);b=O[...,3:]/255.;q=O[...,:3]*b+np.array([60,160,60])*(1-b);J.append(cv2.resize(q.astype('u1'),(int(q.shape[1]*700/q.shape[0]),700)));print(navn,O.shape)
I=cv2.imread(R+'/ai/mand.png')
if I is not None:fri(I,'mand')
I=cv2.imread(R+'/ai/skov.png');fri(cv2.resize(I[850:1130,290:490],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),'bamse')
I=cv2.imread(R+'/ai/pizza.png');g=cv2.GaussianBlur(I,(0,0),1).max(2);f=((g>70)|(cv2.cvtColor(I,cv2.COLOR_BGR2HSV)[...,1]>90)).astype('u1');(c,_)=cv2.findContours(cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((9,9))),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=cv2.contourArea);print('pizza',cv2.minEnclosingCircle(c))
m=np.zeros(f.shape,'u1');cv2.drawContours(m,[c],-1,255,-1);m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),1);cv2.imwrite(R+'/p/pizza.png',np.dstack([I,m]))
for n in ('korridor','minibar'):
    I=cv2.imread(f'{R}/ai/{n}.png')
    if I is not None:J.append(cv2.resize(I,(400,700)))
cv2.imwrite(R+'/st/forb2.jpg',np.hstack(J))

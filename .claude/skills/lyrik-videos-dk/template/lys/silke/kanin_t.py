"""den traette kanin: AI satte to haengende oerer paa UDEN at fjerne de to staaende. Her tages de staaende vaek, og kroppen er den vaagne kanins, saa kun oerer og oejne skifter"""
import cv2,numpy as np
import os; S=os.environ['S']
A=cv2.imread(S+'/ai/kanin.png').astype(np.float32); L=cv2.imread(S+'/ai/kanin_luk.png').astype(np.float32); print(A.shape,L.shape)
h,w=A.shape[:2]; L=cv2.resize(L,(w,h)) if L.shape!=A.shape else L
y,x=np.mgrid[0:h,0:w].astype(np.float32); x/=w; y/=h
m=np.clip((.60-y)/.05,0,1)[...,None]; P=L*m+A*(1-m)
g=np.random.default_rng(3); n=cv2.GaussianBlur(g.normal(0,1,(1,w)).astype(np.float32),(0,0),w*.0045); n/=n.std(); n=np.repeat(n,h,0)
e=np.clip(1-((x-.5)/.135)**2,0,None); dom=.402-.120*np.sqrt(e)+.0028*n
ud=np.where(np.abs(x-.5)<.135,y<dom,y<.335).astype(np.float32); ud=cv2.GaussianBlur(ud,(0,0),w*.0030)[...,None]
gron=A[int(h*.06),int(w*.5)]; G=cv2.GaussianBlur(A,(0,0),3)[:,int(w*.03):int(w*.03)+1]; G=np.repeat(np.median(A[:,int(w*.9):int(w*.97)],1)[:,None],w,1)
P=P*(1-ud)+G*ud; 
k=4; M=np.zeros((h*k,w*k),np.uint8)
for cx,sg in ((.412,-1),(.592,1)):
    t=np.linspace(-1,1,40); X=cx*w+t*.030*w; Y=.396*h+(1-t*t)*.013*h+sg*t*(-.004)*h
    cv2.polylines(M,[np.round(np.stack([X,Y],1)*k).astype(np.int32)],False,255,int(k*4.2),cv2.LINE_AA)
    for q in (-.75,-.3,.2,.7): i=int((q+1)/2*39); cv2.line(M,(int(X[i]*k),int(Y[i]*k)),(int((X[i]+q*7)*k),int((Y[i]+8)*k)),255,int(k*1.6),cv2.LINE_AA)
M=cv2.GaussianBlur(cv2.resize(M,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),1.1)[...,None]; P=P*(1-.93*M)+np.float32([40,34,40])*.93*M
cv2.imwrite(S+'/ai2/kanin_luk.png',P)

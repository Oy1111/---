import numpy as np,cv2,sys,os
UD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ud',''); bg=np.array([.10,.065,.045]); lamp=np.array([1.,.72,.42])*1.5; kold=np.array([.35,.55,.85])*.42
def s(x): x=np.clip(x,0,None); x=x/(1+.25*x)*1.05; return (np.clip(np.where(x<.0031308,12.92*x,1.055*np.clip(x,1e-8,None)**(1/2.4)-.055),0,1)*255).astype(np.uint8)[...,::-1]
R=[]
for n in sys.argv[2:]:
    d=np.load(UD+n+'.npz'); K,A=d['K'].astype(np.float32),d['A'].astype(np.float32)[...,None]; q=[]
    for w in ([.3,.99,0,0,0],[1,0,0,0,0],[.2,0,0,.7,.7]):
        im=np.tensordot(np.array(w,np.float32),K[:5],1)*lamp+K[5]*kold+(1-A)*bg*(lamp*.8+kold); q.append(s(im))
    im=np.vstack(q) if K.shape[2]>K.shape[1]*1.6 else np.hstack(q); k=900/im.shape[1]; R.append(cv2.resize(im,(900,int(im.shape[0]*k)),interpolation=cv2.INTER_AREA))
c=[[],[]]; hh=[0,0]
for r in R: i=int(hh[1]<hh[0]); c[i].append(r); hh[i]+=r.shape[0]
H=max(hh); c=[np.vstack(x+[np.zeros((H-sum(y.shape[0] for y in x),900,3),np.uint8)]) if x else np.zeros((H,900,3),np.uint8) for x in c]; cv2.imwrite(sys.argv[1],np.hstack(c))

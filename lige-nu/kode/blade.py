"""deler ambientCG's bladfotos (CC0) op i enkelte blade -> blade.npz: K blade, 256x256 premultipliceret RGBA + hoejdeskygge fra normalen, laengste side 236 px, spidsen opad"""
import cv2,numpy as np,glob,math
cv2.setNumThreads(2)
B=[];S=256
for n in '007 008 011 012 015 021 027 028 030'.split():
    p='../hent/blad/%s/LeafSet%s_2K-JPG_'%(n,n);C=cv2.imread(p+'Color.jpg');O=cv2.imread(p+'Opacity.jpg',0);N=cv2.imread(p+'NormalGL.jpg')
    m=(O>110).astype(np.uint8);k,l,st,ce=cv2.connectedComponentsWithStats(m,8);g=[i for i in range(1,k) if st[i,4]>9000];print(n,C.shape,'stk',len(g),[int(st[i,4]) for i in g])
    for i in g:
        x,y,w,h,a=st[i];q=6;x0,y0,x1,y1=max(x-q,0),max(y-q,0),min(x+w+q,C.shape[1]),min(y+h+q,C.shape[0])
        mm=cv2.dilate((l[y0:y1,x0:x1]==i).astype(np.uint8),np.ones((5,5)));al=O[y0:y1,x0:x1].astype(np.float32)/255*mm;c=C[y0:y1,x0:x1].astype(np.float32)/255;nn=N[y0:y1,x0:x1].astype(np.float32)/127.5-1
        ys,xs=np.nonzero(al>.5);P=np.stack([xs,ys],1).astype(np.float32);mu=P.mean(0);U,_,V=np.linalg.svd(np.cov((P-mu).T));v=V[0];ang=math.degrees(math.atan2(v[1],v[0]))+90
        pr=(P-mu)@v;L=pr.max()-pr.min();W=np.ptp((P-mu)@V[1]);k_=236/max(L,W);M=cv2.getRotationMatrix2D((float(mu[0]),float(mu[1])),ang,k_);M[:,2]+=[S/2-mu[0],S/2-mu[1]]
        fl=cv2.INTER_AREA if k_<1 else cv2.INTER_CUBIC
        if k_<.6: s=cv2.GaussianBlur;c=s(c,(0,0),.35/k_);al2=s(al,(0,0),.30/k_)
        else: al2=al
        c2=cv2.warpAffine(c,M,(S,S),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);A=np.clip((cv2.warpAffine(al2,M,(S,S),flags=cv2.INTER_LINEAR)-.25)/.6,0,1);n2=cv2.warpAffine(nn,M,(S,S),flags=cv2.INTER_LINEAR)
        r=math.radians(ang);nx=n2[...,2]*math.cos(r)-n2[...,1]*math.sin(r);ny=n2[...,2]*math.sin(r)+n2[...,1]*math.cos(r)
        lin=np.clip(c2,0,1)**2.2
        B.append((np.concatenate([lin*A[...,None],A[...,None]],2).astype(np.float32),np.stack([nx,ny],2).astype(np.float32),n))
T=np.stack([b[0] for b in B]);NN=np.stack([b[1] for b in B]);print(T.shape)
mid=np.array([t[...,:3].sum((0,1))/t[...,3].sum() for t in T]);daek=T[...,3].mean((1,2));np.savez('blade.npz',T=T.astype(np.float16),N=NN.astype(np.float16),n=np.array([b[2] for b in B]),mid=mid,daek=daek)
Q=[]
for i,t in enumerate(T):
    f=(np.clip(t[...,:3]+(1-t[...,3:])*.03,0,1)**(1/2.2)*255).astype(np.uint8);cv2.putText(f,'%d %s'%(i,B[i][2]),(4,16),0,.5,(255,255,255),1);Q.append(cv2.resize(f,(150,150),interpolation=cv2.INTER_AREA))
while len(Q)%12: Q.append(np.zeros_like(Q[0]))
cv2.imwrite('../st/blade.jpg',np.vstack([np.hstack(Q[i:i+12]) for i in range(0,len(Q),12)]),[1,88])

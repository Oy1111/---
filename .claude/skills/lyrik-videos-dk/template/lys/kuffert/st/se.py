"""python3 se.py ud.png bredde navn ...  : tingene i lampelys paa et ark"""
import sys,os,numpy as np,cv2
ROD=os.environ['ROD']; ud,b,*N=sys.argv[1:]; b=int(b); A=[]; MH=int(b*1.7)
for n in N:
    f=f'{ROD}/ud/{n}.npz'
    if not os.path.exists(f): print('mangler',n); continue
    d=np.load(f); K=d['K'].astype(np.float32); a=d['A'].astype(np.float32)[...,None]; I=(K[0]*.35+K[3]*.65+K[2]*.55)*np.array([1.,.86,.70])*1.15+K[5]*np.array([.30,.42,.55])*.5; I=I+.03*(1-a); I=I*(2.51*I+.03)/(I*(2.43*I+.59)+.14); I=(np.clip(I,0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1]; h=int(b*I.shape[0]/I.shape[1]); q=cv2.resize(I,(b,h),interpolation=cv2.INTER_AREA); q=np.vstack([q,np.zeros((max(0,b-h),b,3),np.uint8)]); cv2.putText(q,n,(6,18),0,.5,(80,255,255),1); A.append(q)
h=max(q.shape[0] for q in A); A=[np.vstack([q,np.zeros((h-q.shape[0],b,3),np.uint8)]) for q in A]; k=max(1,1800//b)
while len(A)%k: A.append(np.zeros_like(A[0]))
cv2.imwrite(ud,np.vstack([np.hstack(A[i:i+k]) for i in range(0,len(A),k)]))

"""python3 kig.py ud.jpg bredde kol fra-til:trin ... : billeder fra de faerdige bidder paa et ark"""
import sys,cv2,numpy as np,os
KS=os.environ.get('KS','..');N,K=1634,12;b=int(sys.argv[2]);kol=int(sys.argv[3]);U=[];cap={}
def fr(n):
    n%=N;i=next(q for q in range(K) if N*q//K<=n<N*(q+1)//K);a=n-N*i//K
    if i not in cap: cap[i]=[cv2.VideoCapture('%s/ud/del%02d.mp4'%(KS,i)),0]
    c=cap[i]
    if a<c[1]: c[0].set(cv2.CAP_PROP_POS_FRAMES,a);c[1]=a
    while c[1]<a: c[0].grab();c[1]+=1
    c[1]+=1;return c[0].read()[1]
for q in sys.argv[4:]:
    r,_,s=q.partition(':');x,y=map(float,r.split('-'));
    for n in range(int(round(x*30)),int(round(y*30))+1,int(s or 1)): f=cv2.resize(fr(n),(b,b*16//9),interpolation=cv2.INTER_AREA);cv2.putText(f,'%.2f'%(n/30),(3,11),0,.36,(0,255,255),1);U.append(f)
while len(U)%kol: U.append(np.zeros_like(U[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(U[i:i+kol]) for i in range(0,len(U),kol)]),[1,88])

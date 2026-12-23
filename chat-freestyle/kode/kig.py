"""python3 kig.py ud.jpg bredde kol t1-t2:trin ...  : billeder fra de faerdige bidder (tid i sekunder, trin i billeder). Hver bid laeses én gang forfra"""
import sys,cv2,numpy as np,os
from concurrent.futures import ThreadPoolExecutor as TP
cv2.setNumThreads(1);N,K=1639,12;w=int(sys.argv[2]);kol=int(sys.argv[3]);G=[N*i//K for i in range(K+1)];F=[]
for a in sys.argv[4:]:
    r,_,st=a.partition(':');x,_,y=r.partition('-');i0=int(round(float(x)*30));i1=int(round(float(y)*30)) if y else i0;F+=list(range(i0,i1+1,int(st or 1)))
def bid(j):
    q=sorted({i-G[j] for i in F if G[j]<=i<G[j+1]});U={};v=cv2.VideoCapture(f'arbejde/ud/del{j:02d}.mp4')
    for n in range((q or [-1])[-1]+1):
        if not v.grab(): break
        if n in q: ok,f=v.retrieve();f=cv2.resize(f,(w,w*16//9),interpolation=cv2.INTER_AREA);cv2.putText(f,'%.2f'%((n+G[j])/30),(4,13),0,.42,(120,255,255),1);U[n+G[j]]=f
    return U
A={}
with TP(2) as p:
    for u in p.map(bid,sorted({max(k for k in range(K) if G[k]<=i) for i in F})): A.update(u)
U=[A.get(i,np.zeros((w*16//9,w,3),np.uint8)) for i in F]
while len(U)%kol: U.append(np.zeros_like(U[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(U[i:i+kol]) for i in range(0,len(U),kol)]),[1,90]);print(len(F),'billeder,',len(F)-len([i for i in F if i in A]),'mangler')

import sys;from film import *;import overgang as o
a,b=int(sys.argv[1]),int(sys.argv[2]);U=[];B_=120
for (x,y,t0,t1,f) in o.SKI[a:b]:
    for k in range(6):
        n=int(round((t0-.04+(t1-t0+.08)*k/5)*30));I=cv2.resize(billede(n),(B_,B_*16//9),interpolation=cv2.INTER_AREA);cv2.putText(I,'%.2f'%(n/30),(2,10),0,.32,(0,255,255),1);U.append(I)
while len(U)%24: U.append(np.zeros_like(U[0]))
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(U[i:i+24]) for i in range(0,len(U),24)]),[1,90])

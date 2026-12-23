#!/bin/bash
# overg.sh [fra til]: hver overgang i 6 billeder, 4 processer, 8 overgange pr. ark -> ../st/ov_*.jpg
cd "$(dirname "$0")"; D=../st/ov; mkdir -p $D; a=${1:-0}; b=${2:-31}
for p in 0 1 2 3; do python3 - $p $a $b > $D/log$p 2>&1 <<'P' &
import sys,os;sys.path.insert(0,'.')
import film as F,overgang as O,cv2,numpy as np
p,a,b=map(int,sys.argv[1:]);J=list(range(a,b));m=(len(J)+3)//4
for i in J[p*m:(p+1)*m]:
    A,B,f,f0,f1=O.OV[i];g=O.S[B]['a'];R=[]
    for q in (.06,.24,.42,.58,.76,.94):
        n=int(round((g-f0+q*(f0+f1))*30));r=cv2.resize(F.billede(n),(150,267),interpolation=cv2.INTER_AREA);cv2.putText(r,'%.2f'%(n/30) if q!=.06 else '%d %s'%(i,f.__name__),(4,260),0,.36,(90,220,255),1,cv2.LINE_AA);R.append(r)
    cv2.imwrite('../st/ov/%02d.png'%i,np.hstack(R))
P
done; wait
python3 - <<'P'
import glob,cv2,numpy as np
F=sorted(glob.glob('../st/ov/*.png'));A=[cv2.imread(f) for f in F]
for j in range(0,len(A),8):
    a=A[j:j+8]
    while len(a)%2: a.append(np.zeros_like(a[0]))
    k=np.full((267,10,3),60,np.uint8);cv2.imwrite('../st/ov_%d.jpg'%(j//8),np.vstack([np.hstack([a[i],k,a[i+1]]) for i in range(0,len(a),2)]),[1,91])
print('faerdig',len(A))
P
cat $D/log?

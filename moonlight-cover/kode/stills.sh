#!/bin/bash
# stills.sh navn bredde kolonner t1 t2 … : 4 processer, samles til ../st/navn_*.jpg (16 pr. ark)
cd "$(dirname "$0")"; n=$1; export B=$2; k=$3; shift 3; T=("$@"); D=../st/$n; rm -rf $D; mkdir -p $D
for p in 0 1 2 3; do ( L=(); for ((i=p;i<${#T[@]};i+=4)); do L+=("${T[$i]}"); done; python3 - "$D" "${L[@]}" > $D/log$p 2>&1 <<'P'
import sys,os;sys.path.insert(0,'.')
import film as F,cv2
D=sys.argv[1];b=int(os.environ['B'])
for a in sys.argv[2:]:
    t=float(a);f=cv2.resize(F.billede(int(round(t*30))),(b,b*16//9),interpolation=cv2.INTER_AREA);cv2.putText(f,'%.2f'%t,(6,b*16//9-8),0,.42,(90,220,255),1,cv2.LINE_AA);cv2.imwrite('%s/%07.3f.png'%(D,t),f)
P
) & done; wait
python3 - $D $k <<'P'
import sys,glob,cv2,numpy as np
D,k=sys.argv[1],int(sys.argv[2]);F=sorted(glob.glob(D+'/*.png'));A=[cv2.imread(f) for f in F]
for j in range(0,len(A),4*k):
    a=A[j:j+4*k]
    while len(a)%k: a.append(np.zeros_like(a[0]))
    cv2.imwrite('%s_%d.jpg'%(D,j//(4*k)),np.vstack([np.hstack(a[i:i+k]) for i in range(0,len(a),k)]),[1,90])
print('faerdig',len(A))
P
cat $D/log? | grep -v '^$' | tail -5

#!/bin/bash
# bash ark.sh UD.jpg KOLONNER t1 t2 ... : stillbilleder på fire kerner og et ark med tiderne på
ud=$1; k=$2; shift 2; d=$(mktemp -d); cd "$(dirname "$0")"; printf '%s\n' "$@" | awk -v n=4 '{a[NR%n]=a[NR%n]" "$1} END{for(i in a) print a[i]}' | xargs -P4 -I{} bash -c "OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 python3 film.py stills $d {}" 2>&1 | grep -v ontc | tail -12
python3 - "$d" "$ud" "$k" <<'P'
import sys,glob,cv2,numpy as np
d,ud,k=sys.argv[1:]; k=int(k); F=sorted(glob.glob(d+'/s_*.png')); w=int(1960/k); h=int(w*16/9); U=[]
for f in F: I=cv2.resize(cv2.imread(f),(w,h),interpolation=cv2.INTER_AREA); s=f[-10:-4]; cv2.putText(I,s,(6,h-8),0,.5,(0,0,0),3,cv2.LINE_AA); cv2.putText(I,s,(6,h-8),0,.5,(80,255,255),1,cv2.LINE_AA); U.append(I)
while len(U)%k: U.append(U[0]*0)
cv2.imwrite(ud,np.vstack([np.hstack(U[i:i+k]) for i in range(0,len(U),k)]),[1,90])
P
rm -rf "$d"

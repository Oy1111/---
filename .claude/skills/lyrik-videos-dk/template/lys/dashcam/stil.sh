#!/bin/sh
# stil.sh ud.jpg kolonner n n n ...   4 processer ad gangen
cd "$(dirname "$0")/.."; o=$1; k=$2; shift 2; rm -f ud/stil/*.png; printf '%s\n' "$@" | xargs -P4 -n $(( ($#+3)/4 )) python3 kode/film.py stil ud/stil 2>&1 | grep -v -i "fontconfig\|imwrite" | tail -12
python3 - "$o" "$k" <<'E'
import cv2,glob,sys,numpy as np
A=[]
for f in sorted(glob.glob('ud/stil/*.png')): I=cv2.resize(cv2.imread(f),(360,640),interpolation=cv2.INTER_AREA); n=int(f[-8:-4]); cv2.putText(I,f'{n} {n/30:.2f}',(6,634),0,.5,(80,255,255),1); A.append(I)
k=int(sys.argv[2]); 
while len(A)%k: A.append(np.zeros_like(A[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(A[i:i+k]) for i in range(0,len(A),k)]))
E

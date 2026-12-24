#!/bin/bash
# prøvebilleder i fire processer: ROD=arbejdsmappe ark.sh film.py ud.jpg kolonner n1 n2 ...   (24 billeder på ca. 10 s)
# filmen skal kunne "python3 film.py stil MAPPE/ n1 n2" (se projektor/, fotokopi/ og lysbord/eksempel/)
f=$(realpath "$1"); ud=$2; k=$3; shift 3; m=$(mktemp -d)
printf '%s\n' "$@" | awk -v n=4 '{a[NR%n]=a[NR%n]" "$0} END{for(i=0;i<n;i++) if(a[i]!="") print a[i]}' | xargs -P4 -I{} sh -c "python3 $f stil $m/ {} 2>&1 | grep -E 'Error|line [0-9]+, in'"
python3 - $m $ud $k "$@" <<'P'
import cv2,sys,numpy as np
m,ud,k,*n=sys.argv[1:];k=int(k);A=[]
for q in n:
    I=cv2.imread(f'{m}/{int(q):04d}.png'); I=np.zeros((480,270,3),np.uint8) if I is None else I; cv2.putText(I,q,(4,474),0,.5,(80,255,255),1); A.append(I)
while len(A)%k: A.append(np.zeros_like(A[0]))
cv2.imwrite(ud,np.vstack([np.hstack(A[i:i+k]) for i in range(0,len(A),k)]),[1,90])
P
rm -r $m

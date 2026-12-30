#!/bin/bash
# kontaktark: ./ark.sh ud.jpg kolonner bredde t1 t2 ...   (tre processer ad gangen)
UD=$1; KOL=$2; BR=$3; shift 3; D=$SB_ROD/ud/st/$(basename $UD .jpg); mkdir -p $D; rm -f $D/s_*.jpg
printf '%s\n' "$@" | xargs -P${PROC:-3} -n${NPR:-3} python3 samlet.py stills $D 2>&1 | grep -vi "warn" | tail -${FEJL:-4}
python3 - $D $UD $KOL $BR <<'P'
import sys, glob, cv2, numpy as np
D, U, K, B = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); F = sorted(glob.glob(D + '/s_*.jpg')); R = [cv2.putText(cv2.resize(cv2.imread(f), (B, B * 16 // 9), interpolation=cv2.INTER_AREA), f[-10:-4], (6, B * 16 // 9 - 8), 0, .5, (0, 255, 255), 1) for f in F]
while len(R) % K: R.append(np.zeros_like(R[0]))
cv2.imwrite(U, np.vstack([np.hstack(R[i:i + K]) for i in range(0, len(R), K)])); print(len(F), 'billeder')
P

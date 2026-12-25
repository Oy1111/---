#!/bin/bash
# ROD=mappe ark.sh ud.jpg kolonner n… : billederne n fra filmen på ét kontaktark, 4 processer ad gangen. HOJ=760 sætter højden
F=$(dirname "$(realpath "$0")")/film.py; ud=$1; kol=$2; shift 2; A=("$@"); n=${#A[@]}; d=$(mktemp -d); export TRAADE=1
printf '%s\n' "${A[@]}" | nl -nrz -w4 | xargs -P4 -L1 sh -c 'python3 '$F' ark '$d'/$0.jpg 1 $1 2>'$d'/$0.fejl || tail -4 '$d'/$0.fejl'
python3 - $ud $kol $d <<'P'
import cv2,sys,glob,numpy as np
F=sorted(glob.glob(sys.argv[3]+'/*.jpg')); U=[cv2.imread(f) for f in F]; k=int(sys.argv[2])
while len(U)%k: U.append(U[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(U[i:i+k]) for i in range(0,len(U),k)]),[1,88])
P
rm -r $d

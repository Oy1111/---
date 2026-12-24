#!/bin/bash
# store billeder side om side: ROD=arbejdsmappe stor.sh film.py ud.jpg n1 n2 n3 n4   (læg dem ved siden af referencens egne billeder)
f=$(realpath "$1"); u=$2; shift 2; m=$(mktemp -d); i=0
for n in "$@"; do python3 -c "
import sys,importlib.util,cv2; sys.argv=['x','']; s=importlib.util.spec_from_file_location('film','$f'); q=importlib.util.module_from_spec(s); s.loader.exec_module(q); cv2.imwrite('$m/$i.png',cv2.resize(q.billede($n),(540,960),interpolation=cv2.INTER_AREA))" 2>&1 | grep Error & i=$((i+1)); done; wait
python3 -c "
import cv2,numpy as np
cv2.imwrite('$u',np.hstack([cv2.imread(f'$m/{i}.png') for i in range($i)]),[1,92])"; rm -r $m

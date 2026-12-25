#!/bin/bash
# de tre prøvebilleder side om side: ROD=arbejdsmappe ./ark3.sh
cd "$(dirname "$0")"; python3 -c "import skaerm" ; for q in a b c; do python3 proeve.py $q 2>&1 | tail -4 & done; wait
python3 -c "
import cv2,numpy as np
cv2.imwrite('$ROD/p.jpg',np.hstack([cv2.resize(cv2.imread(f'$ROD/p_{q}.png'),(630,1120),interpolation=cv2.INTER_AREA) for q in 'abc']),[1,92])"

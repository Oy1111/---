#!/bin/bash
# endelig render i fire dele paa en gang
cd "$(dirname "$0")"
export FULD=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
i=0; for r in "0 415" "415 830" "830 1245" "1245 1657"; do set -- $r; python3 samlet.py vid $1 $2 ../ud/del$i.mp4 > log/del$i.log 2>&1 & i=$((i+1)); done; wait; ls -la ../ud; date +%T

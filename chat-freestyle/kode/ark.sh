#!/bin/bash
# hele filmen som 8 kontaktark (et billede hvert kvarte sekund), 4 ad gangen: ./ark.sh NAVN -> arbejde/ark/NAVN0.jpg ... NAVN7.jpg
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd "$(dirname "$0")"; mkdir -p arbejde/ark
seq 0 7 | xargs -P 4 -I{} bash -c 'a=$(python3 -c "print({}*7.0+.05)"); b=$(python3 -c "print(min(54.6,{}*7.0+7.04))"); python3 film.py ark arbejde/ark/${0}{}.jpg $a $b .25 7 2>&1 | tail -n1' "${1:-a}"
echo ALLE

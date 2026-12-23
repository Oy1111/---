#!/bin/bash
# render kun nogle billeder om: ./lap.sh fra-til fra-til ...  -> ud/lap_FRA.mp4 (4 ad gangen)
cd "$(dirname "$0")"; export KS="${KS:-$PWD/..}" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
en(){ a=${1%-*}; b=${1#*-}; j=$(printf %04d $a); python3 film.py vid $a $b "$KS/ud/lap_$j.mp4" > "$KS/log/lap_$j.log" 2>&1; echo "lap_$j $a-$b $(tail -n1 "$KS/log/lap_$j.log")"; }
export -f en; printf '%s\n' "$@" | xargs -P${P:-4} -I{} bash -c 'en {}'

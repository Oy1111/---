#!/bin/bash
# endelig render: 12 bidder i en koe, 4 ad gangen. ./render.sh [bidder ...]  (uden tal: alle)
cd "$(dirname "$0")"; export KS="${KS:-$PWD/..}" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; mkdir -p "$KS/ud" "$KS/log"
export N=1655 K=12
en(){ i=$1; a=$((N*i/K)); b=$((N*(i+1)/K)); j=$(printf %02d $i); python3 film.py vid $a $b "$KS/ud/del$j.mp4" > "$KS/log/del$j.log" 2>&1; echo "del$j $a-$b $(tail -n1 "$KS/log/del$j.log")"; }
export -f en
(if [ $# -gt 0 ]; then printf '%s\n' "$@"; else seq 0 $((K-1)); fi) | xargs -P4 -I{} bash -c 'en {}'

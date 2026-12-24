#!/bin/bash
# ./render.sh [bidnumre ...] : hele filmen i 24 bidder, fire ad gangen -> ud/del00.mp4 ... Uden numre renderes alle. Loggen er log/render.log
# Ret aldrig i kode/, mens den koerer: kopier foerst til en anden mappe, og koer den derfra med K=min-kopi ./render.sh
cd "$(dirname "$0")"; export M=$PWD K="${K:-$PWD/kode}" SK=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; export RICA="${RICA:-$M}"; mkdir -p ud log
en(){ a=$((1650*$1/24)); b=$((1650*($1+1)/24)); j=$(printf %02d $1); python3 "$K/render.py" $a $b "$M/ud/ny$j.mp4" > "log/del$j.log" 2>&1 && mv "$M/ud/ny$j.mp4" "$M/ud/del$j.mp4"; echo "$(date +%T) del$j $(tail -n1 log/del$j.log)" >> log/render.log; }
export -f en; (if [ $# -gt 0 ]; then printf '%s\n' "$@"; else seq 0 23; fi) | xargs -P${P:-4} -I{} bash -c 'en {}'; echo "$(date +%T) ALT FAERDIGT" >> log/render.log

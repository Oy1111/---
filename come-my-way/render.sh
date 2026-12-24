#!/bin/bash
# ./render.sh [bidnumre ...] : hele filmen i 24 bidder, fire ad gangen -> ud/del00.mp4 ... Uden numre renderes alle. Loggen er log/render.log
# Koden bliver frosset i frys/ foerst, saa man roligt kan rette i kode/, mens den koerer.
cd "$(dirname "$0")"; export M=$PWD LYS_ROD=$PWD OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p ud log
G=../.claude/skills/lyrik-videos-dk/template; rm -rf frys; mkdir -p frys/template/lys; cp $G/lys/*.py frys/template/lys/; cp -r $G/lys/magnet frys/template/lys/; ln -s "$(realpath $G/ting)" frys/template/ting; export K=$PWD/frys/template/lys/magnet/come_my_way
en(){ a=$((1654*$1/24)); b=$((1654*($1+1)/24)); j=$(printf %02d $1); (cd "$K" && python3 samlet.py del "$M/ud/ny$j.mp4" $a $b) > "log/del$j.log" 2>&1 && mv "$M/ud/ny$j.mp4" "$M/ud/del$j.mp4"; echo "$(date +%T) del$j $(tail -n1 log/del$j.log)" >> log/render.log; }
export -f en; (if [ $# -gt 0 ]; then printf '%s\n' "$@"; else seq 0 23; fi) | xargs -P${P:-4} -I{} bash -c 'en {}'; echo "$(date +%T) ALT FAERDIGT" >> log/render.log

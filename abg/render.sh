#!/bin/bash
# ./render.sh [bidnumre ...] : hele filmen i 12 bidder, fire ad gangen -> ud/del00.mp4 ... Uden numre renderes alle. Ret ikke i kode/, mens den koerer
cd "$(dirname "$0")"; export ABG_ROD=$PWD; mkdir -p ud
(if [ $# -gt 0 ]; then printf '%s\n' "$@"; else seq 0 11; fi) | while read i; do echo $((1636*i/12)) $((1636*(i+1)/12)) $(printf %02d $i); done | xargs -P4 -L1 python3 kode/film.py del 2>&1 | grep -v Fontconf

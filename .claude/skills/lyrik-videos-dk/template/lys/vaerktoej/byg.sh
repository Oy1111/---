#!/bin/bash
# hele filmen i 12 dele, fire ad gangen: ROD=arbejdsmappe byg.sh film.py navn antal_billeder  ->  ROD/navn_raa.mp4   (3-6 minutter; kør den i baggrunden)
f=$(realpath "$1"); n=$2; N=$3; export ROD; cd "$ROD"; mkdir -p ${n}_del; k=12
for i in $(seq 0 $((k-1))); do echo "$((i*N/k)) $(((i+1)*N/k)) ${n}_del/$(printf %02d $i).mp4"; done | xargs -P4 -L1 python3 $f del 2>&1 | grep -vi font
for i in $(seq 0 $((k-1))); do echo "file '$PWD/${n}_del/$(printf %02d $i).mp4'"; done > ${n}_del/l.txt
ffmpeg -v error -y -f concat -safe 0 -i ${n}_del/l.txt -c copy ${n}_raa.mp4; echo SAMLET

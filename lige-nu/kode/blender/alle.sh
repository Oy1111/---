#!/bin/bash
# laver alle udklip i ting/ om (ca. 20 minutter paa 4 kerner). Kraever bpy, `python3 ../hent.py ting` og kroppene fra langt-vaek/figurer/mk.py (FIGURGLB=mappen med hero.glb og dreng1.glb)
cd "$(dirname "$0")"; L=../../log; mkdir -p $L ../../ting; export L SP=22 PXF=1 TR=1
printf '%s\n' "1 glas" "1 smoeg" "1 rist" "1 noegle" "1 bil" "1 paraply" "2 flaske" "2 stoevler" "2 ur" "2 armbaandsur" "2 shot" "2 blister" "1 trampolin" "1 stol" "2 moent" "2 prop" "2 daase" "2 popcorn" "2 bold" | xargs -P4 -L1 bash -c 'timeout 600 python3 t_ting$0.py $1 > $L/r_$1.log 2>&1; echo "$1 $(grep -c gemt $L/r_$1.log) $(grep -i "error:" $L/r_$1.log | tail -1)"'
export TR=2 SP=30
(python3 t_blaes.py blaes .86 .17 .012 925; python3 t_blaes.py rival .03 .16 .55 925) > $L/r_blaes.log 2>&1 &   # orange er vores, blaa er naboens
(python3 t_skygge.py vagt gammel barn pan; TW=.8 SP=26 python3 t_skygge.py haand) > $L/r_skygge.log 2>&1 &          # skygger og handsken
wait; echo faerdig

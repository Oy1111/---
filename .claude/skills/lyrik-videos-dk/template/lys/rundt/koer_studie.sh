#!/bin/sh
# alle tingene, to ad gangen. SB_ROD skal være sat
printf '%s\n' "$@" | TR=2 xargs -P2 -I{} sh -c 'python3 studie.py {} 20 > $SB_ROD/log/st_{}.txt 2>&1; tail -1 $SB_ROD/log/st_{}.txt >> $SB_ROD/log/studie.txt'

#!/bin/bash
cd $(dirname $0);export ROD=$(realpath ..) TR=1
k(){ nice -n 12 python blend.py $1 ../r/$1 .5 14 $(seq $2 $3 $4) > ../r/$1$2.log 2>&1 & }
k klods 1054 1 1102;k domino 1101 2 1169;k domino 1102 2 1169;k maske 1467 2 1542;k maske 1468 2 1542;wait

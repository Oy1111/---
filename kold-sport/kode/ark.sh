#!/bin/bash
# kontaktark: ./ark.sh NAVN fra til trin (sekunder) -> st/NAVN.jpg
cd "$(dirname "$0")"; export KS="${KS:-$PWD/arbejde}"; mkdir -p "$KS/st"; python3 film.py ark "$KS/st/$1.jpg" $2 $3 $4 8

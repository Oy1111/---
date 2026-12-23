#!/bin/bash
# ./lap.sh NAVN fra til : renderer kun billederne [fra,til) til ud/NAVN.mp4 (til smaa rettelser). Saml bagefter med scripts/loop/lapper.py i lyric-video-ultimate
cd "$(dirname "$0")"; export KS="${KS:-$PWD/arbejde}" TR=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; mkdir -p "$KS/ud"
until [ "$(pgrep -fc 'python3 film.py vid')" -lt 4 ]; do sleep 1.5; done
python3 film.py vid $2 $3 "$KS/ud/$1.mp4"

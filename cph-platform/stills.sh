#!/bin/bash
# brug: ./stills.sh mappe t1 t2 ...  -> kontaktark mappe/ark.jpg
D=$1;shift;rm -rf "$D";node render.mjs stills index.html "$D" "$@" --scale 0.5 2>&1 | grep -v '^$' | head -20
ffmpeg -y -loglevel error -pattern_type glob -i "$D/s_*.jpg" -vf "scale=270:480,tile=8x$(( ($#+7)/8 )):padding=4" -frames:v 1 "$D/ark.jpg"

#!/bin/bash
# EXR → 30 fps-billeder → tekst → mp4
cd "$(dirname "$0")"; set -e
mkdir -p fr ud
for k in 0 1 2 3; do SRC=ren python3 comp.py fr $k 1635 4 > comp.$k.log 2>&1 & done; wait
echo "comp: $(ls fr/*.jpg | wc -l)"
python3 titel.py
for k in 0 1 2 3; do FR=fr SCALE=1 node rend.mjs vid ud $k 1635 4 > vid.$k.log 2>&1 & done; wait
echo "tekst: $(ls ud/*.jpg | wc -l)"
ffmpeg -v error -y -framerate 30 -i ud/%05d.jpg -i ${LYD:-loop.wav} -c:v libx264 -preset slow -crf 19 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t 54.5 -movflags +faststart "Ukendt Kunstner - Langt væk (Neonlys-film).mp4"
echo SLUT

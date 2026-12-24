#!/bin/bash
# bygger hele arbejdsmappen til Neonlys-film (ARBEJDE, ellers langt-vaek/arbejde). Koeres en gang, ca. et minut.
#   w/ = 3D-scripts, skilte og plakater    bl/ = figurer    fire/ = flammer    ph/ = Poly Haven (CC0)
# kraever: python3 med bpy, numpy, opencv-python-headless, pillow, OpenEXR, samt node med playwright (kun til teksten)
set -e; cd "$(dirname "$0")"; HER=$PWD; export ARBEJDE="${ARBEJDE:-$HER/arbejde}"; mkdir -p "$ARBEJDE"/{w/tex,bl,fire,ph}
cp 3d/* tekst.html tekst.js rend.mjs titel.json "$ARBEJDE/w/"; cp tex/*.ttf "$ARBEJDE/w/tex/"; cp figurer/*.py "$ARBEJDE/bl/"
rm -rf "$ARBEJDE/bl/out"; ln -s "$HER/../.claude/skills/3d-lyric-stil/figurer" "$ARBEJDE/bl/out"
python3 hent_ph.py "$ARBEJDE/ph"; python3 ud.py "$ARBEJDE"
(cd "$ARBEJDE/w" && python3 tex.py && RES=.2 python3 scene.py cam | tail -n1)
echo "klar. Proev: cd $ARBEJDE/w && RES=.5 SPP=6 bash st.sh proeve 3 12 30 45 && python3 dsheet.py proeve 0 1635 1 ark.png 4"

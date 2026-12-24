#!/bin/bash
# goer mappen klar til at rendere. Koeres en gang. Kraever python3 med numpy numba scipy opencv-python-headless skia-python soundfile, samt ffmpeg
set -e; cd "$(dirname "$0")"; mkdir -p foto ud log; S=../.claude/skills/lyrik-videos-dk
# 1) vaeggene og himlen fra Poly Haven (CC0)
python3 $S/template/lys/hent.py hent tex:beige_wall_001 tex:painted_plaster_wall tex:white_planks_clean tex:white_plaster_02 tex:white_stucco tex:whitewashed_brick hdri:kloofendal_48d_partly_cloudy_puresky
# 2) tre billeder fra musikvideoen. Rigtige mennesker ligger ikke i repoet
[ -f foto/v3.jpg ] || { python3 $S/stile/link.py https://youtu.be/RrjvDHnMCH8 link; cp link/v1.jpg link/v2.jpg link/v3.jpg foto/; }
# 3) de to covers fra Deezer: Jay Sean - Ride It og Hajde
cover(){ [ -f foto/$2.jpg ] || curl -sSfL -o foto/$2.jpg "$(curl -sSf https://api.deezer.com/album/$1 | python3 -c 'import json,sys;print(json.load(sys.stdin)["cover_xl"])')"; }
cover 7261011 ride-it; cover 230012322 hajde
python3 - <<'P'
import cv2   # hajde-coveret bliver brugt i 1500 x 1500
I=cv2.imread('foto/hajde.jpg')
if I.shape[0]!=1500: cv2.imwrite('foto/hajde.jpg',cv2.resize(I,(1500,1500),interpolation=cv2.INTER_CUBIC),[1,95])
P
# 4) sangen: laeg den som lyd/hajde.mp3, og foelg README
echo klar

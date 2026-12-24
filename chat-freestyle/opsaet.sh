#!/bin/bash
# henter skoven og badeanden (Poly Haven, CC0), pakker de 96 faerdige ande-udklip ud og laver skovens tekstur. Koeres en gang, ca. et minut.
# kraever: python3 med numpy numba scipy opencv-python-headless skia-python OpenEXR bpy, samt curl
set -e; cd "$(dirname "$0")"; mkdir -p ph/duck/textures and/log; B=https://dl.polyhaven.org/file/ph-assets
hent(){ [ -s "$2" ] || curl -sfL -m 120 -o "$2" "$1"; }
hent $B/HDRIs/hdr/8k/autumn_forest_03_8k.hdr ph/skov8k.hdr
hent $B/Models/gltf/2k/rubber_duck_toy/rubber_duck_toy_2k.gltf ph/duck/duck.gltf
hent $B/Models/gltf/4k/rubber_duck_toy/rubber_duck_toy.bin ph/duck/rubber_duck_toy.bin
for t in arm diff nor_gl; do hent $B/Models/jpg/2k/rubber_duck_toy/rubber_duck_toy_${t}_2k.jpg ph/duck/textures/rubber_duck_toy_${t}_2k.jpg; done
(cd ph && python3 -I -c "import cv2,numpy as np;np.save('skov8k.npy',cv2.imread('skov8k.hdr',cv2.IMREAD_UNCHANGED).astype(np.float16))")
(cd kode && python3 miljo_lav.py)          # -> kode/skov.npy
if [ "$1" = blender ]; then                 # kun hvis anden skal laves om: 35 minutter i Blender
  (cd and && ./alle.sh a > log/a.log 2>&1 & ./and/alle.sh b > and/log/b.log 2>&1; wait)
  (cd and && python3 pak.py && python3 ud.py ind)
else (cd and && python3 ud.py); fi           # de 96 faerdige udklip -> and/pak/*.npy
echo klar

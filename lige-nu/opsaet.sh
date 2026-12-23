#!/bin/bash
# goer mappen klar til at rendere: henter bladfotos og jordfotos (CC0, ca. 300 MB i hent/) og laver kode/blade.npz. Koeres en gang.
# kraever: python3 med numpy numba scipy opencv-python-headless skia-python soundfile, samt curl og ffmpeg
set -e; cd "$(dirname "$0")"; mkdir -p hent ud log st
python3 kode/hent.py
(cd kode && python3 blade.py | tail -1)
echo klar

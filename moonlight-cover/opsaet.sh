#!/bin/bash
# goer mappen klar til at rendere: henter sangens cover fra YouTube-linket (forsiden paa "Maaneposten") og skaerer siderne fra. Koeres en gang.
# kraever: python3 med numpy opencv-python-headless pillow numba, samt ffmpeg
set -e; cd "$(dirname "$0")"; mkdir -p dele ud log st
curl -fsSL -o st/cover_raa.jpg https://i.ytimg.com/vi/inCG3QDk9dU/maxresdefault.jpg
python3 -c "import cv2;a=cv2.imread('st/cover_raa.jpg');assert a.shape[:2]==(720,1280),a.shape;cv2.imwrite('dele/cover.jpg',a[:,280:1000],[1,97])"
echo klar

#!/bin/bash
# goer mappen klar til at rendere: henter filmstykker, maanen, rumstationen og coveret (ca. 600 MB i bil/ og hent/). Koeres en gang.
# kraever: python3 med numpy opencv-python-headless pillow, samt ffmpeg
set -e; cd "$(dirname "$0")"; mkdir -p hent ud log st
python3 kode/hent.py
echo klar

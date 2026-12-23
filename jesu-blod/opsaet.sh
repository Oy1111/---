#!/bin/bash
# Alt, der skal bruges til at rendere, ligger allerede i mappen (dele/, kode/ttf/, lyd/ordtider.json).
# Koer kun det her, hvis delene skal skaeres ud af coveret igen (kode/dele.py). Kraever curl og python3 med numpy, opencv-python-headless og skia-python
set -e; cd "$(dirname "$0")"; mkdir -p hent ud log st
curl -fsS --retry 3 -o hent/cover3000.jpg "https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/68/7c/9f/687c9fc9-15bb-ae38-7581-c691f7fea168/886445775549.jpg/3000x3000bb.jpg"
python3 kode/dele.py
echo klar

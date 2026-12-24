#!/bin/bash
# goer mappen klar til at rendere. Koeres en gang. Kraever python3 med numpy numba scipy opencv-python-headless skia-python soundfile, samt ffmpeg
set -e; cd "$(dirname "$0")"; mkdir -p por ud log
# 1) gaardspladsen: tre panoramaer pakkes ud til lineaert lys (420 MB i alt)
[ -f gaard/pano_nat_f.npy ] || python3 gaard/pak.py ud
# 2) pressefotos af rapperne ligger ikke i repoet. De hentes fra Deezer og klippes fri:
S=../.claude/skills/lyrik-videos-dk/stile
hent(){ [ -f por/$2_fri.png ] && return; [ -f hent_$2/foto-01.jpg ] || python3 $S/rapper.py "$1" hent_$2 > log/$2.txt; cp hent_$2/foto-01.jpg por/$2.jpg; python3 $S/rapper.py --klip por/$2.jpg; }
hent Gilli gilli; hent KESI kesi; hent Sivas sivas
# 3) sangen: laeg den som lyd/sang.mp3, og foelg README (stemmen skilles fra, og loop.py klipper udsnittet)
echo klar

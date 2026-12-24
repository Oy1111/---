#!/bin/bash
# goer mappen klar til at rendere. Koeres en gang. Kraever python3 med numpy numba scipy opencv-python-headless skia-python soundfile, samt ffmpeg
set -e; cd "$(dirname "$0")"; mkdir -p rap ud log; S=../.claude/skills/lyrik-videos-dk
# 1) bordet: gummimaatten fra ambientCG (CC0)
python3 $S/template/lys/hent.py hent acg:Rubber004
# 2) billeder af rapperne og de to covers. De tilhoerer fotograferne og pladeselskaberne og ligger derfor ikke i repoet
D=https://cdn-images.dzcdn.net/images
hent(){ [ -s "rap/$2" ] || curl -sSfL -o "rap/$2" "$D/$1-000000-80-0-0.jpg"; }
hent artist/e8bc47365e5c77c0a55bc78abe78b03f/1400x1400 barre.jpg                 # VC Barre, pressefoto
hent cover/5e806bbef927d88bd8dcdc066fac1acd/1000x1000 kaeder.jpg                  # VC Barre - Kejsar (vedhaengene)
hent cover/1b0e6b634b2a812292b7169a2d063fc0/1000x1000 d1ma-tom-indeni.jpg        # D1MA - Tom Indeni (silhuetten)
[ -f rap/cover.jpg ] || { python3 $S/stile/link.py https://youtu.be/ZU05eN9SeBs link; cp link/cover_uden_kant.jpg rap/cover.jpg; }
[ -f rap/kaeder_fri.png ] || python3 $S/stile/rapper.py --klip rap/barre.jpg rap/kaeder.jpg
# 3) sangen: laeg den som lyd/sang.mp3, og foelg README
echo klar

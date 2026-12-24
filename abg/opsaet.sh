#!/bin/bash
# goer mappen klar til at rendere. Koeres en gang. Kraever python3 med numpy numba scipy opencv-python-headless skia-python soundfile rembg, samt ffmpeg
set -e; cd "$(dirname "$0")"; mkdir -p udkl rap ud st gem; S=../.claude/skills/lyrik-videos-dk
# 1) muren og gaden fra Poly Haven (CC0)
[ -f hent/t/blue_painted_planks_diff.jpg ] || python3 $S/template/lys/hent.py hent tex:blue_painted_planks hdri:hansaplatz
# 2) tre billeder fra musikvideoen
[ -f link/v1.jpg ] || python3 $S/stile/link.py https://youtu.be/CaW5JW8NXRo link
# 3) pressefotoet fra Deezer, klippet fri af baggrunden
[ -f rap/foto-01.jpg ] || curl -sSfL -o rap/foto-01.jpg https://cdn-images.dzcdn.net/images/artist/c7c157ea76bbc69ab6f9bf40c1f1c555/1400x1400-000000-80-0-0.jpg
[ -f udkl/foto-01.png ] || { python3 $S/stile/rapper.py --klip rap/foto-01.jpg; mv rap/foto-01_fri.png udkl/foto-01.png; }
# 4) sangen: laeg den som lyd/sang.wav (48 kHz), og koer: python3 kode/lyd.py lyd/sang.wav lyd/loop.wav
echo klar

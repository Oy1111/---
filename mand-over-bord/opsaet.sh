#!/bin/bash
# goer mappen klar til at rendere. Koeres en gang. Kraever python3 med numpy numba scipy opencv-python-headless skia-python soundfile, samt ffmpeg
set -e; cd "$(dirname "$0")"; mkdir -p ph ud log hp uk
# 1) syv teksturer (CC0, Poly Haven)
(cd ph && python3 ../st/hent.py "" wood_table_worn,dark_wooden_planks,worn_planks,weathered_planks,old_planks_02,gravel_floor_02,clean_pebbles)
# 2) billederne af kunstnerne og coveret ligger ikke i repoet. De hentes her:
S=../.claude/skills/lyrik-videos-dk/stile
[ -f uk/linkcover-01.jpg ] || python3 $S/rapper.py "Ukendt Kunstner" uk --link https://youtu.be/YvTwicBNZ5E
[ -f hp/mand.png ] || { python3 $S/rapper.py "Hans Philip" hp; echo "Klip personen fri: python3 $S/rapper.py --klip hp/<billede>.jpg, og lav saksekanten: python3 kode/mand.py hp/<billede>_fri.png hp/mand.png 1100"; }
# 3) sangen: laeg den som lyd/sang.mp3, og koer (cd lyd && python3 loop.py)
echo klar

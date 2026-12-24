#!/bin/bash
# ét kort klip fra start til slut (ca. 1-2 min.): ROD=arbejdsmappe klip.sh film.py navn lyd.wav "ud.mp4"   -> 8 dele i fire processer, lyd på, måling og ark
f=$(realpath "$1"); n=$2; H=$(dirname "$(realpath "$0")"); export ROD; cd "$ROD"; N=$(python3 -c "
import json;print(json.load(open('$(dirname $f)/klip.json'))['$n']['N'])"); mkdir -p ${n}_del; k=8
for i in $(seq 0 $((k-1))); do echo "$((i*N/k)) $(((i+1)*N/k)) ${n}_del/$i.mp4"; done | xargs -P4 -L1 python3 $f del 2>&1 | grep -E "Error|line " | head -5
for i in $(seq 0 $((k-1))); do echo "file '$PWD/${n}_del/$i.mp4'"; done > ${n}_del/l.txt; ffmpeg -v error -y -f concat -safe 0 -i ${n}_del/l.txt -c copy ${n}_raa.mp4
ffmpeg -v error -y -i ${n}_raa.mp4 -i $3 -map 0:v -map 1:a -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$4"
python3 $H/tjek.py "$4" & ffmpeg -v error -y -i "$4" -vf "fps=4.8,scale=135:-1,tile=16x3" -frames:v 1 -q:v 3 ${n}_ark.jpg & ffmpeg -v error -y -i "$4" -vf "select='lt(n,4)+gte(n,$((N-8)))',scale=135:-1,tile=12x1" -vsync 0 -frames:v 1 -q:v 2 ${n}_loop.jpg; wait; ls -la "$4" | awk '{print $5}'; ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 "$4" | tr '\n' ' '

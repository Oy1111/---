#!/bin/bash
# lyd på, komprimering, måling og ark: ROD=arbejdsmappe lever.sh navn lyd.wav ud.mp4 [crf]
H=$(dirname "$(realpath "$0")"); cd "$ROD"; D=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $1_raa.mp4)          # hele billedlængden, også når lyden er en brøkdel af et billede kortere
ffmpeg -v error -y -i $1_raa.mp4 -i $2 -map 0:v -map 1:a -c:v libx264 -crf ${4:-24} -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $D "$3" && ls -la "$3"
python3 $H/tjek.py "$3" & ffmpeg -v error -y -i "$3" -vf "fps=1.6,scale=180:-1,tile=12x5" -frames:v 1 -q:v 3 $1_ark.jpg; wait

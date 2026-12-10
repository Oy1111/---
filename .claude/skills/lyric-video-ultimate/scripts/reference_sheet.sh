#!/usr/bin/env bash
# Referencevideo -> kontaktark (1 billede/s) + scene-skift-billeder i fuld størrelse.
# Brug: bash reference_sheet.sh VIDEO.mp4 UDMAPPE [fps=1]
set -e
V="$1"; O="$2"; FPS="${3:-1}"
mkdir -p "$O/frames" "$O/cuts"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$V" | tee "$O/info.txt"
ffmpeg -v error -y -i "$V" -vf "fps=$FPS,scale=216:-1,tile=8x7:padding=4" "$O/sheet_%02d.jpg"
ffmpeg -v error -y -i "$V" -vf "fps=$FPS,scale=540:-1" -q:v 3 "$O/frames/f_%03d.jpg"
# scene-skift (> 0.45 forskel; tekst-pop kan tælle med) i fuld størrelse + tidsstempler: viser klip-rytmen
ffmpeg -v info -nostats -y -i "$V" -vf "select='gt(scene,0.45)',showinfo,scale=540:-1" -vsync vfr -q:v 3 "$O/cuts/c_%03d.jpg" 2> "$O/cuts.log" || true
grep -o 'pts_time:[0-9.]*' "$O/cuts.log" | cut -d: -f2 > "$O/cut_times.txt" || true
echo "klip: $(wc -l < "$O/cut_times.txt") · gns. scenelængde: $(awk -v d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V") 'END{ if(NR) printf "%.2f s", d/(NR+1)}' "$O/cut_times.txt")"
ls "$O"

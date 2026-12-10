#!/bin/bash
# strip.sh video t0 dur fps cols out.jpg   -> tile of frames with timestamps
v="$1"; t0="$2"; d="$3"; fps="$4"; cols="$5"; out="$6"
n=$(python3 -c "import math;print(math.ceil($d*$fps))")
rows=$(python3 -c "import math;print(math.ceil($n/$cols))")
ffmpeg -v error -y -ss "$t0" -t "$d" -i "$v" -vf "fps=$fps,scale=180:-2,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=13:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=${cols}x${rows}" -frames:v 1 -update 1 "$out"

#!/bin/bash
# final.sh UD.mp4 [a b fps_trin]  – tekst + filmfinish i 4 processer, derefter kodning med sangen
O=$1; A=${2:-0}; B=${3:-1332}; ST=${4:-1}; D=${5:-cl}; mkdir -p $D; N=$(( (B-A)/4+1 ))
N=$(( (N/2+1)*2 )); for i in 0 1 2 3; do s=$((A+i*N)); e=$((s+N)); [ $e -gt $B ] && e=$B; ../bl/bin/python comp.py video $D $s $e $ST > test/cf$i.log 2>&1 & done; wait
grep -h Error test/cf?.log
if [ $ST = 1 ]; then R="-framerate 24 -start_number $A -i $D/%05d.jpg"; else R="-framerate $((24/ST)) -pattern_type glob -i $D/*.jpg"; fi
SS=$(python3 -c "print($A/24)"); T=$(python3 -c "print(($B-$A)/24)"); V="-c:v libx264 -preset ${PRE:-medium} -crf ${CRF:-20} -maxrate ${MR:-8400k} -bufsize ${BS:-17M} -pix_fmt yuv420p -r 24 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv"
if [ $A = 0 ] && [ $B = 1332 ] && [ $ST = 1 ]; then      # hele filmen: lyden lægges på, så den looper uden klik, og loopet måles
  ffmpeg -v error -y $R -t $T $V "$O.v.mp4" && ../bl/bin/python loopmux.py "$O.v.mp4" lyd.wav "$O" && rm "$O.v.mp4" && ../bl/bin/python looptjek.py "$O"
else ffmpeg -v error -y $R -ss $SS -t $T -i lyd.wav $V -c:a aac -b:a 192k -movflags +faststart "$O"; fi
ls -la "$O"

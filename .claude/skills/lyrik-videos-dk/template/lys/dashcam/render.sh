#!/bin/sh
# hele filmen i 16 bidder, 4 ad gangen. koden fryses foerst
cd "$(dirname "$0")/.."; rm -rf frys dele; mkdir -p frys dele; cp -r kode/. frys/; export ROD=$PWD
python3 - <<'E' | xargs -P4 -L1 sh -c 'python3 frys/film.py del $0 $1 dele/d_$2.mp4 2>&1 | grep -i "error\|Trace"; echo faerdig $2'
n=1667; k=16
for i in range(k): print(i*n//k,(i+1)*n//k,f'{i:02d}')
E
for f in dele/d_*.mp4; do echo "file '$PWD/$f'"; done > dele/liste.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i dele/liste.txt -i lyd/loop.wav -map 0:v -map 1:a -fps_mode passthrough -c:v libx264 -crf 21 -maxrate 15M -bufsize 30M -preset medium -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart ud/film.mp4; ffprobe -v error -show_entries stream=nb_frames,duration,codec_type -of csv ud/film.mp4; echo SLUT

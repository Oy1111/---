#!/bin/bash
# ./saml.sh "FILM.mp4": samler de 24 bidder, laegger sangen paa og koder. Loopet beholdes i baade billede og lyd
set -e; cd "$(dirname "$0")"; UD="${1:-film.mp4}"; SK=../.claude/skills
: > ud/liste.txt; for i in $(seq -w 0 23); do [ -s ud/del$i.mp4 ] || { echo "mangler del$i"; exit 1; }; echo "file 'del$i.mp4'" >> ud/liste.txt; done
ffmpeg -v error -y -f concat -safe 0 -i ud/liste.txt -c:v libx264 -preset medium -crf 20 -maxrate 12.5M -bufsize 25M \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 30 -movflags +faststart ud/stum.mp4
python3 "$SK/lyric-video-ultimate/scripts/loop/loopmux.py" ud/stum.mp4 lyd/loop.wav "$UD" 192
ffprobe -v error -show_entries stream=codec_type,nb_frames,duration,width,height,bit_rate -of csv=p=0 "$UD"; ls -la "$UD"

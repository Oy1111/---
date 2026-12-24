#!/bin/bash
# ./saml.sh film.mp4 : samler bidderne, laegger sangen paa uden hul i loopet, og koder til levering
cd "$(dirname "$0")"; U="${1:-film.mp4}"; L="${L:-../.claude/skills/lyric-video-ultimate/scripts/loop}"
[ "$(ls ud/del*.mp4 | wc -l)" = 24 ] || { echo "der mangler bidder i ud/"; exit 1; }
ls ud/del*.mp4 | sort | sed "s/.*/file '..\/&'/" > ud/liste.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i ud/liste.txt -an -c:v libx264 -preset ${PR:-medium} -crf ${CRF:-20} -maxrate 12.5M -bufsize 25M -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 30 -movflags +faststart ud/stum.mp4
python3 $L/loopmux.py ud/stum.mp4 lyd/loop.wav "$U" 192 && ls -la "$U" && echo faerdig

#!/bin/bash
# samler de fire dele til en fil uden lyd: ./saml.sh [film.mp4]. Bitraten er styret (ca. 80 MB pr. 55 s), for filmkornet goer en crf-fil dobbelt saa stor
cd "$(dirname "$0")"; cd "${VASK:-$PWD/arbejde}/ud" || exit 1; U="${1:-film.mp4}"; for i in 0 1 2 3; do echo "file 'del$i.mp4'"; done > liste.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i liste.txt -an -c:v libx264 -preset ${PR:-fast} -b:v ${BV:-11600k} -maxrate 19M -bufsize 38M -pix_fmt yuv420p -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 30 -movflags +faststart "$U"
ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=width,height,nb_read_packets,duration,avg_frame_rate,color_space -of default=nw=1 "$U"; ls -la "$U"

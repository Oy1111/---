#!/bin/bash
# Mild maleri-film-look: varm halation på højlys, let korn, svagt lys-flimmer, blød vignet.
# brug: ./postfx.sh in.mp4 out.mp4
ffmpeg -y -loglevel error -i "$1" -filter_complex "
[0:v]format=gbrp,split=2[a][b];
[b]curves=all='0/0 0.55/0 1/1',gblur=sigma=36,colorchannelmixer=rr=1.15:gg=0.85:bb=0.5[hal];
[a][hal]blend=all_mode=screen:all_opacity=0.45,
eq=contrast=1.02:saturation=1.04:brightness='0.008*sin(n*1.7)+0.005*sin(n*0.31)':eval=frame,
format=yuv420p,
noise=c0s=9:c0f=t+u:c1s=2:c1f=t:c2s=2:c2f=t,
vignette=angle=PI/7[v]" -map "[v]" -map 0:a? -c:v libx264 -crf 21 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$2"

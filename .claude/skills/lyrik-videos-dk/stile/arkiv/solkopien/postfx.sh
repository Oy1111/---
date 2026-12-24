#!/bin/bash
# Solkopi-look: solstreifens højlys får en varm, blød halation (kun over ~0,8) som eftermiddagssol på papir,
# fint papirkorn og en anelse skarphed i papirkanterne. brug: ./postfx.sh in.mp4 out.mp4
ffmpeg -y -loglevel error -i "$1" -filter_complex "
[0:v]format=gbrp,split=2[a][b];
[b]curves=all='0/0 0.78/0 1/1',gblur=sigma=26,colorchannelmixer=rr=1:gg=.86:bb=.62[hal];
[a][hal]blend=all_mode=screen:all_opacity=0.2,
eq=contrast=1.02:saturation=1.03,
format=yuv420p,
unsharp=5:5:0.2:5:5:0,
noise=c0s=5:c0f=t+u:c1s=1:c1f=t:c2s=1:c2f=t[v]" -map "[v]" -map 0:a? -c:v libx264 -crf 21 -maxrate 12M -bufsize 24M -preset slow -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$2"

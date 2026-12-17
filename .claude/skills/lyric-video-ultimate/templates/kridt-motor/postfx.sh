#!/bin/bash
# Natkridt-look: lampernes højlys og kridtet får en svag halation (kun over ~0,8), fint korn som våd asfalt,
# en smule skarphed i kridtkornet. brug: ./postfx.sh in.mp4 out.mp4
ffmpeg -y -loglevel error -i "$1" -filter_complex "
[0:v]format=gbrp,split=2[a][b];
[b]curves=all='0/0 0.78/0 1/1',gblur=sigma=18[hal];
[a][hal]blend=all_mode=screen:all_opacity=0.28,
eq=contrast=1.04:saturation=1.05,
format=yuv420p,
unsharp=5:5:0.3:5:5:0,
noise=c0s=6:c0f=t+u:c1s=2:c1f=t:c2s=2:c2f=t[v]" -map "[v]" -map 0:a? -c:v libx264 -crf 21 -maxrate 12M -bufsize 24M -preset slow -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$2"

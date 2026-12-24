#!/bin/bash
# Let film-look til gravure: blød halation på lyse/guld-flader, lidt korn, ingen kraftig sløring (linjerne skal stå skarpt).
# brug: ./postfx.sh in.mp4 out.mp4
ffmpeg -y -loglevel error -i "$1" -filter_complex "
[0:v]format=gbrp,split=2[a][b];
[b]curves=all='0/0 0.55/0 1/1',gblur=sigma=22,colorchannelmixer=rr=1.1:gg=0.85:bb=0.55[bl];
[a][bl]blend=all_mode=screen:all_opacity=0.45,
eq=contrast=1.02:saturation=1.04:brightness='0.006*sin(n*1.7)':eval=frame,
format=yuv420p,noise=c0s=5:c0f=t+u[v]" -map "[v]" -map 0:a? -c:v libx264 -crf 19 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k "$2"

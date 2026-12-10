#!/bin/bash
# Skomagerens Nat – film-look: blød bloom + varm halation, let farveforskydning, grade, svagt flimmer, filmkorn, vignet.
# brug: ./postfx.sh in.mp4 out.mp4
ffmpeg -y -loglevel error -i "$1" -filter_complex "
[0:v]format=gbrp,split=3[a][b][c];
[b]curves=all='0/0 0.5/0 1/1',gblur=sigma=12[bl1];
[c]curves=all='0/0 0.58/0 1/1',gblur=sigma=44,colorchannelmixer=rr=1.2:gg=0.72:bb=0.4[bl2];
[a][bl1]blend=all_mode=screen:all_opacity=0.42[m1];
[m1][bl2]blend=all_mode=screen:all_opacity=0.55,
rgbashift=rh=-1:bh=1:edge=smear,
eq=gamma=1.0:contrast=1.06:saturation=1.08:brightness='0.008*sin(n*1.9)+0.005*sin(n*0.37)':eval=frame,
colorbalance=rs=0.01:bs=0.04:rh=0.04:gh=0.01:bh=-0.04,
format=yuv420p,
noise=c0s=10:c0f=t+u:c1s=3:c1f=t:c2s=3:c2f=t,
vignette=angle=PI/5.5[v]" -map "[v]" -map 0:a? -c:v libx264 -crf 20 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k "$2"

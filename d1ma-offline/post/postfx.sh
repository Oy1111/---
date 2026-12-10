#!/bin/bash
# Måneskins-film: kølig bloom, varm halation kun på lamper/telefon, let farveforskydning,
# kold grade, flimmer, filmkorn, løftet blå-sort og blød vignet.
# brug: post/postfx.sh in.mp4 lyd.mp3 out.mp4
ffmpeg -y -loglevel error -i "$1" -i "$2" -filter_complex "
[0:v]format=gbrp,split=3[a][b][c];
[b]curves=all='0/0 0.45/0 1/1',gblur=sigma=14,colorchannelmixer=rr=0.85:gg=0.95:bb=1.15[bl1];
[c]curves=r='0/0 0.55/0 1/1':g='0/0 0.6/0 1/1':b='0/0 0.7/0 1/1',gblur=sigma=46,colorchannelmixer=rr=1.25:gg=0.7:bb=0.4[bl2];
[a][bl1]blend=all_mode=screen:all_opacity=0.6[m1];
[m1][bl2]blend=all_mode=screen:all_opacity=0.85,
rgbashift=rh=-2:bh=2:edge=smear,
eq=gamma=1.04:contrast=1.04:saturation=1.02:brightness='0.01*sin(n*1.9)+0.007*sin(n*0.37)':eval=frame,
colorbalance=rs=-0.02:bs=0.05:rm=-0.01:bm=0.02:rh=0.01:bh=0.02,
colorlevels=romin=0.045:gomin=0.052:bomin=0.075,
format=yuv420p,
noise=c0s=16:c0f=t+u:c1s=4:c1f=t:c2s=4:c2f=t,
vignette=angle=PI/5.5[v]" -map "[v]" -map 1:a -c:v libx264 -crf 21 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$3"

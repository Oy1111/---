#!/bin/bash
# Let film-look til oliemaleri: blød bloom + varm halation på lyskilder, mild grade, fint korn, blød vignet.
# (Ingen flimmer/rgb-split – penselstrøgene "koger" allerede.)  brug: ./postfx.sh in.mp4 out.mp4
ffmpeg -y -loglevel error -i "$1" -filter_complex "
[0:v]format=gbrp,split=3[a][b][c];
[b]curves=all='0/0 0.55/0 1/1',gblur=sigma=12[bl1];
[c]curves=all='0/0 0.6/0 1/1',gblur=sigma=40,colorchannelmixer=rr=1.15:gg=0.8:bb=0.5[bl2];
[a][bl1]blend=all_mode=screen:all_opacity=0.35[m1];
[m1][bl2]blend=all_mode=screen:all_opacity=0.5,
eq=contrast=1.03:saturation=1.05,
colorbalance=rs=0.01:bs=0.03:rh=0.03:bh=-0.03,
format=yuv420p,
noise=c0s=7:c0f=t+u,
vignette=angle=PI/5.5[v]" -map "[v]" -map 0:a? -c:v libx264 -crf 21 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -c:a aac -b:a 256k "$2"

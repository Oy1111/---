#!/bin/bash
# Kirkevindue-look: baglyst glas = bloom på de lyse ruder, mættet og lidt kontrast, let korn og blød vignet.
# brug: ./postfx.sh in.mp4 lyd.wav out.mp4   (in kan også være et billede til test: ./postfx.sh in.png - out.png)
IN="$1"; AUD="$2"; OUT="$3"
FX="[0:v]format=gbrp,split=3[a][b][c];
[b]curves=all='0/0 0.55/0 1/1',gblur=sigma=10[bl1];
[c]curves=all='0/0 0.6/0 1/1',gblur=sigma=40,colorchannelmixer=rr=1.15:gg=0.85:bb=0.7[bl2];
[a][bl1]blend=all_mode=screen:all_opacity=0.55[m1];
[m1][bl2]blend=all_mode=screen:all_opacity=0.6,
eq=contrast=1.06:saturation=1.28:gamma=1.02:brightness='0.006*sin(n*1.3)':eval=frame,
colorbalance=bs=0.03:rh=0.03:bh=-0.02,
format=yuv420p,
noise=c0s=10:c0f=t+u:c1s=3:c1f=t:c2s=3:c2f=t,
vignette=angle=PI/5[v]"
if [ "$AUD" = "-" ]; then
  ffmpeg -y -loglevel error -i "$IN" -filter_complex "$FX" -map "[v]" -frames:v 1 "$OUT"
else
  ffmpeg -y -loglevel error -i "$IN" -i "$AUD" -filter_complex "$FX" -map "[v]" -map 1:a -c:v libx264 -crf 21 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart "$OUT"
fi

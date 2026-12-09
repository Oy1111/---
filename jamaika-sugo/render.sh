#!/bin/bash
# Fuld render: 3D-verden i bidder -> tilt-shift (miniature-sløring) + film-look -> tekstlag (alpha) ovenpå -> lyd.
set -e
mkdir -p out/chunks
N=1650; STEP=330; SCALE=${SCALE:-1}
: > out/list.tmp; i=0
for ((s=0; s<N; s+=STEP)); do
  e=$((s+STEP-1)); [ $e -ge $N ] && e=$((N-1))
  f=$(printf "out/chunks/c%02d.mp4" $i)
  if [ ! -s "$f" ]; then
    for try in 1 2 3; do npx remotion render World "$f" --frames=$s-$e --concurrency=4 --gl=angle --muted --scale=$SCALE --crf=14 && break; done
  fi
  echo "file 'chunks/$(basename $f)'" >> out/list.tmp; i=$((i+1))
done
mv out/list.tmp out/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i out/list.txt -c copy out/world.mp4
[ -s out/text.mov ] || npx remotion render Text out/text.mov --codec=prores --prores-profile=4444 --image-format=png --pixel-format=yuva444p10le --concurrency=4
ffmpeg -y -loglevel error -i out/world.mp4 -i out/text.mov -loop 1 -i public/tiltmask.png -i public/sugo.mp3 -filter_complex "
[0:v]scale=1080:1920:flags=lanczos,format=gbrp,split=4[a][b][c][d];
[b]gblur=sigma=11[bl];
[2:v]format=gray,scale=1080:1920,format=gbrp[m];
[a][bl][m]maskedmerge[ts];
[c]curves=all='0/0 0.45/0 1/1',gblur=sigma=14[g1];
[d]curves=all='0/0 0.55/0 1/1',gblur=sigma=44,colorchannelmixer=rr=1.2:gg=0.8:bb=0.5[g2];
[ts][g1]blend=all_mode=screen:all_opacity=0.6[m1];
[m1][g2]blend=all_mode=screen:all_opacity=0.8,eq=saturation=1.18:contrast=1.04:gamma=1.05,format=yuv444p[w];
[1:v]format=yuva444p[tx];
[w][tx]overlay=0:0:format=auto,
rgbashift=rh=-1:bh=1:edge=smear,
eq=brightness='0.01*sin(n*1.9)+0.006*sin(n*0.37)':eval=frame,
format=yuv420p,noise=c0s=12:c0f=t+u,vignette=angle=PI/7[v]" -map "[v]" -map 3:a -c:v libx264 -crf 19 -maxrate 14M -bufsize 28M -preset medium -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -t 55 "out/Jamaika - Sugo.mp4"
echo DONE

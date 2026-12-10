#!/bin/bash
# Film-look til lys-stile: let bloom + varm halation (svagere end papir/stue-stilene, da lyset allerede gløder),
# let farveforskydning, grade, flimmer, filmkorn, blød vignet.
# brug: ./postfx.sh in.mp4 out.mp4 [lyd.wav]   (lyd.wav erstatter videoens lydspor, fx med en blødere fade)
IN="$1"; OUT="$2"; AUD="$3"
if [ -n "$AUD" ]; then AIN=(-i "$AUD"); AMAP=(-map 1:a -c:a aac -b:a 256k -shortest); else AIN=(); AMAP=(-map 0:a? -c:a copy); fi
ffmpeg -y -loglevel error -i "$IN" "${AIN[@]}" -filter_complex "
[0:v]format=gbrp,split=3[a][b][c];
[b]curves=all='0/0 0.7/0 1/1',gblur=sigma=10[bl1];
[c]curves=all='0/0 0.72/0 1/1',gblur=sigma=40,colorchannelmixer=rr=1.15:gg=0.8:bb=0.5[bl2];
[a][bl1]blend=all_mode=screen:all_opacity=0.3[m1];
[m1][bl2]blend=all_mode=screen:all_opacity=0.4,
rgbashift=rh=-2:bh=2:edge=smear,
eq=gamma=1.0:contrast=1.05:saturation=1.06:brightness='0.008*sin(n*1.9)+0.005*sin(n*0.37)':eval=frame,
colorbalance=rs=0.01:bs=0.04:rh=0.04:gh=0.01:bh=-0.03,
format=yuv420p,
noise=c0s=14:c0f=t+u:c1s=3:c1f=t:c2s=3:c2f=t,
vignette=angle=PI/6[v]" -map "[v]" "${AMAP[@]}" -c:v libx264 -crf 21 -maxrate 14M -bufsize 28M -preset slow -pix_fmt yuv420p -movflags +faststart "$OUT"

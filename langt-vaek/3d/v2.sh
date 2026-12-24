#!/bin/bash
# version 2: rigtige billeder i de hurtige stræk + kamera-præcis uskarphed
cd "$(dirname "$0")"
python3 - <<'P'
import re;exec(re.search(r'^HARD=.*$',open('action.py').read(),re.M).group(0))
o=[i for i in range(1,1635,2) if any(x<=i/30<=y for x,y in HARD)];s=sorted({k for i in o for k in (i-1,i,i+1)})
open('odd.txt','w').write(' '.join(map(str,o)));open('nye.txt','w').write(' '.join(map(str,s)))
P
until python3 -c "
import os,sys;sys.exit(any(not os.path.exists(f'ren/{int(i):05d}.exr') for i in open('odd.txt').read().split()))"; do sleep 3; done
sleep 1
for f in $(cat nye.txt); do rm -f fr/$(printf %05d $f).jpg fr/$(printf %05d $f).z.png; done
echo "nye: $(wc -w < nye.txt)"
for k in 0 1 2 3; do python3 comp.py fr $k 1635 4 > comp.$k.log 2>&1 & done; wait
echo "comp: $(ls fr/*.jpg | wc -l)"; rm -f ud/*.jpg
for k in 0 1 2 3; do FR=fr SCALE=1 node rend.mjs vid ud $k 1635 4 > vid.$k.log 2>&1 & done; wait
echo "tekst: $(ls ud/*.jpg | wc -l)"
ffmpeg -v error -y -framerate 30 -i ud/%05d.jpg -i ${LYD:-loop.wav} -c:v libx264 -preset slow -crf 20 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t 54.5 -movflags +faststart "v2.mp4" && ls -la v2.mp4 && echo SLUT

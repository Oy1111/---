#!/bin/bash
# de brugte sekunder som billeder, 30 i sekundet: ROD=arbejdsmappe klip.sh      (navn id fra længde)
cd "$ROD"; mkdir -p k
grep -v '^#' <<'L' | xargs -P4 -L1 sh -c 'mkdir -p k/$0; ffmpeg -v error -y -ss $2 -t $3 -i kl/m$1.mp4 -vf fps=30 -q:v 2 k/$0/%04d.jpg; echo $0 $(ls k/$0 | wc -l)'
bane 22375 28.8 6.8
cockpit 6758 0.0 2.6
roeg 45298 0.6 6.0
tynd 1967 0.0 10.0
blaek 45675 1.8 3.4
lastbil 1919 0.9 1.6
tog 15994 24.4 2.4
tyfon 44981 0.0 1.4
skyer 17999 0.9 3.2
pyt 2208 0.2 3.0
papa 11170 0.0 3.2
papb 48849 0.0 3.2
dans 461 2.3 2.2
disko 1355 0.0 2.6
jul 46407 0.0 4.0
motor 7030 12.0 2.0
splat 181 0.8 3.0
L

#!/bin/bash
# Render i bidder med frisk browser pr. bid (én lang render løber tør for hukommelse i Chrome-fanen).
# brug: post/render-chunks.sh [bidstørrelse=420]
set -e
cd "$(dirname "$0")/.."
N=1650; S=${1:-420}; mkdir -p out/chunks; rm -f out/chunks/*.mp4 out/chunks/list.txt
CHROME=${CHROME:-/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell}
i=0
for ((a=0; a<N; a+=S)); do
  b=$((a+S-1)); [ $b -ge $N ] && b=$((N-1))
  f=$(printf "out/chunks/c%02d.mp4" $i)
  echo "bid $i: $a-$b"
  npx remotion render Kaerlighed "$f" --frames=$a-$b --browser-executable="$CHROME" --concurrency=4 --image-format=jpeg --jpeg-quality=92 --crf=14 --muted 2>&1 | grep -E "Error|crash" || true
  [ -f "$f" ] || { echo "FEJL i bid $i"; exit 1; }
  echo "file '$(basename $f)'" >> out/chunks/list.txt
  i=$((i+1))
done
ffmpeg -y -loglevel error -f concat -safe 0 -i out/chunks/list.txt -c copy out/raw.mp4
echo "FÆRDIG $(ffprobe -v error -show_entries format=duration -of csv=p=0 out/raw.mp4)"

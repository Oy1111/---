#!/bin/bash
# Render udvalgte bidder igen (fx efter en lille rettelse) og saml raw.mp4 på ny.
# brug: post/rerender.sh 1 2   (bid-numre, 420 frames pr. bid)
set -e
cd "$(dirname "$0")/.."
N=1650; S=420
CHROME=${CHROME:-/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell}
for i in "$@"; do
  a=$((i*S)); b=$((a+S-1)); [ $b -ge $N ] && b=$((N-1))
  f=$(printf "out/chunks/c%02d.mp4" $i); rm -f "$f"
  echo "bid $i: $a-$b"
  npx remotion render Offline "$f" --frames=$a-$b --browser-executable="$CHROME" --concurrency=4 --image-format=jpeg --jpeg-quality=92 --crf=14 --muted 2>&1 | grep -E "Error|crash" || true
  [ -f "$f" ] || { echo "FEJL i bid $i"; exit 1; }
done
ffmpeg -y -loglevel error -f concat -safe 0 -i out/chunks/list.txt -c copy out/raw.mp4
echo "FÆRDIG $(ffprobe -v error -show_entries format=duration -of csv=p=0 out/raw.mp4)"

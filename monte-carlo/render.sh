#!/bin/bash
# render hele videoen + film-look. brug: ./render.sh
set -e
npx remotion render MonteCarlo out/raw.mp4 --concurrency=4 --crf=18 --log=error
./postfx.sh out/raw.mp4 "out/Jimilian, Fouli - Monte Carlo.mp4"

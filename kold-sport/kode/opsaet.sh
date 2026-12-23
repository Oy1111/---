#!/bin/bash
# henter det, der ikke ligger i repoet, og goer det klar: covers, udklipsmodel og is-teksturer. Koeres een gang.
# kraever: python3 med numpy numba opencv-python-headless skia-python onnxruntime, samt curl og unzip
set -e; cd "$(dirname "$0")"; export KS="${KS:-$PWD/arbejde}"; mkdir -p "$KS"/{foto,cut,tex,mdl,st,ud,cache,dl}
[ -e "$KS/ttf" ] || cp -r ttf "$KS/ttf"; cp ../lyd/ordtider.json "$KS/ord.json"
for a in Ice001 Ice004 Scratches003 Scratches005; do (mkdir -p "$KS/tex/$a"; [ -f "$KS/tex/$a/${a}_2K-JPG_Color.jpg" ] || { curl -sfL -o "$KS/dl/$a.zip" "https://ambientcg.com/get?file=${a}_2K-JPG.zip"; unzip -qo "$KS/dl/$a.zip" -d "$KS/tex/$a"; }) & done; wait
[ -f "$KS/mdl/birefnet_portrait.onnx" ] || curl -fL -o "$KS/mdl/birefnet_portrait.onnx" https://huggingface.co/onnx-community/BiRefNet-portrait-ONNX/resolve/main/onnx/model.onnx
python3 -I hent.py "$KS/foto"; python3 -I klipfri.py "$KS/mdl/birefnet_portrait.onnx" "$KS/foto" "$KS/cut" 1010 fly kenny koldt cali jamo troeje okay
python3 -I rens.py "$KS/cut/fly.png" "$KS/cut/fly.png" 46 1262,1345,1835,1850
python3 -I rens.py "$KS/cut/okay.png" "$KS/cut/okay.png" 105 930,840,1690,1110 750,1310,1230,1690 905,1800,1100,1935 450,1910,515,1980 935,150,1060,270 800,100,1000,140
echo "klar: $KS"

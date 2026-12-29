#!/bin/bash
# alt råmaterialet til Ledningen:  ROD=arbejdsmappe bash hent.sh     (ca. 200 MB. Sang, cover og foto af kunstneren lægges selv ind: ROD/foto/cover.jpg og ROD/foto/finn.jpg)
set -e; H=$(dirname "$(realpath "$0")"); L=$(realpath "$H/../.."); mkdir -p "$ROD/foto" "$ROD/ud" "$ROD/log" "$ROD/../dans/pl/d"
python3 "$L/hent.py" "$ROD/../hent" tex:denmin_fabric_02:4k                      # denim, Poly Haven, CC0
cd "$ROD/../dans"; [ -f 4849.mp4 ] || curl -sfL -m 90 -A 'lyric-tool/1.0' -o 4849.mp4 https://assets.mixkit.co/videos/4849/4849-720.mp4          # danseren med hovedtelefoner, Mixkit. Svarer den 429, så vent
[ -f rvm.onnx ] || curl -sfL -m 90 -o rvm.onnx https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx
ffmpeg -v error -y -i 4849.mp4 -vf fps=30,scale=1280:-1 -q:v 2 pl/d/%04d.jpg; python3 "$L/dvd/maske.py" d; python3 "$H/danser.py" pl/d "$ROD/danser.npz"
# tingene (Blender, ca. 10 minutter i alt): iPod, propper, jackstik, pære, ringe, knap og nitte. De ligger også færdige i template/ting/oppefra
cd "$H/../st"; printf '%s\n' ipod prop_l prop_r ring_a ring_b paere jack knap nitte | xargs -P3 -I{} sh -c 'LILLE=.85 SP=12 TRAAD=1 STTMP=$ROD/tmp_{} python3 -W ignore ting_l.py {} > $ROD/log/{}.log 2>&1; rm -rf $ROD/tmp_{}'

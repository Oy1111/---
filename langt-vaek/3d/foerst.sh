#!/bin/bash
# hel video først: vent på alle lige billeder, så loop-sømmen, så samling
cd "$(dirname "$0")"
until python3 -c "
import os,sys;sys.exit(any(not os.path.exists(f'ren/{i:05d}.exr') for i in list(range(0,1635,2))+[1634]))"; do sleep 3; done
sleep 1; for p in $(pgrep -f "bash .*w/final.sh") $(pgrep -f "scene.py f ren"); do kill $p; done; sleep 2
RES=1 SPP=5 TH=4 python3 scene.py pre pre > pre.log 2>&1; echo "pre: $(ls pre/*.exr | wc -l)"
bash slut.sh

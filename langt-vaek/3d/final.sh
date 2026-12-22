cd /tmp/claude-0/s/126999458996/scratchpad/w; export RES=1 SPP=5 TH=2
python3 scene.py cam > cam.log 2>&1
for k in 0 1; do (for r in 1 2 3; do python3 scene.py f ren $k 2 >> ren.$k.log 2>&1 && break; done) & done; wait
python3 scene.py pre pre > pre.log 2>&1
echo FÆRDIG; ls ren | wc -l; ls pre | wc -l

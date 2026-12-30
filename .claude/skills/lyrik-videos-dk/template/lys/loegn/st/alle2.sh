B=../../bl/bin/python; export TR=${TR:-3}; cd "$(dirname "$0")"; k() { "$B" maskine.py "$@" 2>&1 | grep -E "middel|Error|error"; }
for t in sport comfort; do for l in lampe himmel $t; do TRYK=$t UDSNIT=knapper k panel $l 1.5 12; done; done
UDSNIT=alt k panel skraa .5 12; for l in sandt sport comfort; do UDSNIT=alt k panel $l .25 12; done
for l in sport comfort sandt; do UDSNIT=hus k panel $l 1 9; done
echo FÆRDIG

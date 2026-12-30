B=../../bl/bin/python; export TR=3; cd "$(dirname "$0")"; k() { "$B" maskine.py "$@" 2>&1 | grep -E "middel|Error|error"; }
UDSNIT=hus k panel maske 1.5 16; UDSNIT=hus k panel lampe 1.5 28; UDSNIT=hus k panel himmel 1.5 14
for n in HAM HENDE DIG; do for l in lampe himmel; do k pen $n 2 32 $l; DEL=arm k pen $n 2 32 $l; done; done
UDSNIT=hus k panel logn 1.5 20; UDSNIT=hus k panel sandt 1.5 20; UDSNIT=hus k panel sport 1.5 18; UDSNIT=hus k panel comfort 1.5 18
for t in sport comfort; do for l in lampe himmel $t; do TRYK=$t UDSNIT=knapper k panel $l 1.5 24; done; done
UDSNIT=alt k panel sandt .25 20; UDSNIT=alt k panel sport .25 20; UDSNIT=alt k panel skraa .5 24; UDSNIT=alt k panel comfort .25 20
echo FÆRDIG

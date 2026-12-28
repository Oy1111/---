#!/bin/bash
# de tre tilstande af plaenen i Blender/Cycles: op = straaene staar op, a = trykket mod oeverst til hoejre, b = mod nederst til venstre. Cirka 13 minutter paa 4 kerner.
# plader.sh ARBEJDSMAPPE   (koer den i baggrunden, og derefter: cd ARBEJDSMAPPE; python3 pak.py f op a b)
H=$(dirname "$(realpath "$0")"); mkdir -p "$1/plade" "$1/m"; cd "$1"; cp -n $H/{graes,pak,exr}.py .; rm -f plade/status
for q in "op 22" "a 14" "b 14"; do set -- $q; TR=4 nice -n 8 python3 graes.py $1 1.0 $2 plade/f_$1 > plade/$1.log 2>&1; echo $1 klar >> plade/status; done

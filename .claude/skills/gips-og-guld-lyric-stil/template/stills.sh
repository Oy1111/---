#!/bin/bash
# stills.sh SCRIPT OPLØSNING ARK KOL "t t t" "t t t" ["t t t"]  – pauser baggrunden, tester i parallel, samler ark
S=$1; Q=$2; O=$3; C=$4; shift 4; ./pause.sh stop; i=0; PS=""
for g in "$@"; do i=$((i+1)); timeout 108 ../bl/bin/python -W ignore $S $Q $g > test/log$i 2>&1 & PS="$PS $!"; done
wait $PS; ./pause.sh cont; grep -hE "Error|File|line " test/log[1-$i] | grep -v CUEW; grep -h RENDER test/log[1-$i] | wc -l; STILL=1 python3 plan.py $O $C $*

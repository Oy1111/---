#!/bin/bash
cd "$(dirname "$0")"; export TR=2
if [ "$1" = a ]; then python3 duck.py r hero 10 0 360 20 720 32; python3 duck.py r hero 30 0 360 30 720 28; python3 duck.py r and 34 0 360 30 420 20
else python3 duck.py r and 10 0 360 15 460 24; python3 duck.py r hero 10 10 360 20 720 32; python3 duck.py r and 84 0 360 30 300 16; fi
echo FAERDIG

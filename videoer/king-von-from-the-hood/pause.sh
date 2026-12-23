#!/bin/bash
# pause.sh stop|cont  – sætter KUN mine egne baggrundsrenders (rend.py/kw.py) på pause, mens stills testes
for p in $(pgrep -f "python (-W ignore )?(rend|kw).py"); do kill -$([ "$1" = stop ] && echo STOP || echo CONT) $p; done

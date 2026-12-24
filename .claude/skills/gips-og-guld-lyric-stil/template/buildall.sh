#!/bin/bash
# bygger alle figurer 4 ad gangen
printf "%s\n" "$@" | OMP_NUM_THREADS=1 xargs -P 4 -I{} sh -c '${PY:-python3} figs.py {} > test/f_{}.log 2>&1'

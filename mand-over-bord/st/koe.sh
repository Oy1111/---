#!/bin/sh
# koe.sh traade navn navn ...   fotograferer tingene en ad gangen; log i log/<navn>.txt
cd "$(dirname "$0")"; mkdir -p log; T=$1; shift; for n in "$@"; do TRAAD=$T PYTHONWARNINGS=ignore python3 studio.py $n > log/$n.txt 2>&1; grep -E "^$n |Error|error" log/$n.txt | tail -2; done >> koe.log 2>&1

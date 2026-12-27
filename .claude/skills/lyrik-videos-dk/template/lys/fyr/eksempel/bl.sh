#!/bin/bash
# alle renderinger af batteriet, én ad gangen
cd $(dirname $0); export TR=3; q(){ python3 batteri.py "$@" 2>&1 | grep FÆRDIG; python3 exr.py $1; }
q kasse front 0 1400 200; for v in 0 12 26 42 60 78 90; do q fald$v front $([ $v = 0 ] && echo .01 || echo $v) 620 110; done; for n in like folg skriv; do q $n $n 0 760 130; done

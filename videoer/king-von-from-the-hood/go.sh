#!/bin/bash
# go.sh NAVN "kommando"  – kører løsrevet med lav prioritet; skriver fr/NAVN.done når den er færdig
rm -f fr/$1.done; setsid nohup nice -n 12 bash -c "$2; echo \$? > fr/$1.done" > fr/$1.log 2>&1 < /dev/null &

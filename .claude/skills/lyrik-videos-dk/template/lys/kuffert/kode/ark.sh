#!/bin/bash
# proeveark: ark.sh navn t t t ...  -> $ROD/../navn.jpg  (halv stoerrelse)
export ROD=${ROD:?saet ROD til arbejdsmappen (ud/, foto/, ph/t/)} SK=${SK:-.5}; cd "$(dirname "$(realpath "$0")")"; n=$1; shift
python3 -W ignore film.py ark $ROD/../$n.jpg "$@" 2>&1 | grep -v ontconfig | tail -4 | cut -c1-300

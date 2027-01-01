#!/bin/bash
# ark.sh ud.jpg kolonner s1 s2 ... (tider i sangen)
ud=$1;k=$2;shift 2;cd $(dirname $0);n="";for s in "$@";do n="$n $(python3 -c "print(round(($s-14.73)*30))")";done
ROD=$(realpath ..) bash ${SKILL:-/home/user/---/.claude/skills/lyrik-videos-dk}/template/lys/vaerktoej/ark.sh film.py $ud $k $n

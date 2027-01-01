#!/bin/bash
# snitark.sh ud.jpg fra til : 8 billeder i traek omkring hvert snit
cd $(dirname $0);n=$(python3 - x $2 <<'P'
import sys,re
s=open('plan.py').read();T=[float(x) for x in re.findall(r"\((\d\d\.\d\d),'s\d'",s)]
print(*[round((T[i]-14.73)*30)+j for i in map(int,sys.argv[2].split(',')) for j in (-3,-2,-1,0,1,2,3,4,6)])
P
)
ROD=$(realpath ..) bash ${SKILL:-/home/user/---/.claude/skills/lyrik-videos-dk}/template/lys/vaerktoej/ark.sh film.py $1 18 $n

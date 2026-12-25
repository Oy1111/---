#!/bin/bash
# fotografér ting i kø, fire ad gangen: ROD=arbejdsmappe SP=14 LILLE=1 ./koe.sh navn navn ...   (log i ROD/log)
cd "$(dirname "$(realpath "$0")")"; mkdir -p "$ROD/log"; rm -f "$ROD/log/koe.done"
printf '%s\n' "$@" | xargs -P${PAR:-4} -I{} sh -c 'TRAAD=1 STTMP=$ROD/tmp_{} python3 -W ignore studio.py {} > $ROD/log/{}.log 2>&1; rm -rf $ROD/tmp_{}'
touch "$ROD/log/koe.done"

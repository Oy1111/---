cd "$(dirname "$0")"
while pgrep -f "koe.sh" >/dev/null; do sleep 2; done
for n in boks0 stak0 hold0; do python3 plader.py $n 12 1.0 > log/$n.log 2>&1; echo "$n $(date +%T)" >> log/koe.txt; done

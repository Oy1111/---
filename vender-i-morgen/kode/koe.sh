cd "$(dirname "$0")"
for n in port front strip drej gulv rum boks inde telefon etiket stak nystil vater dortlf hold; do python3 plader.py $n 12 1.0 > log/$n.log 2>&1; echo "$n $(date +%T)" >> log/koe.txt; done
python3 plader.py snor1 12 .85 > log/snor1.log 2>&1; echo "snor1 $(date +%T)" >> log/koe.txt

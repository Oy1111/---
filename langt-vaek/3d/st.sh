# st.sh mappe t... : to processer deles om billederne
d=$1;shift;rm -rf $d;a=();b=();i=0;for t in "$@";do if ((i%2));then b+=($t);else a+=($t);fi;i=$((i+1));done
(TH=2 python3 scene.py s $d "${a[@]}" > $d.1.log 2>&1 & TH=2 python3 scene.py s $d "${b[@]}" > $d.2.log 2>&1 & wait)
grep -h -E "Error|Traceback|line [0-9]+, in" $d.1.log $d.2.log | tail -5

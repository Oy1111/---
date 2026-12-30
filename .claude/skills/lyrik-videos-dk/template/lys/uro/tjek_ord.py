"""er alle ord med, og hvor længe står de?  ROD=mappe python3 tjek_ord.py   (sangens linjer står i LINJER)"""
import re, motor, tekst as T
from collections import Counter
LINJER = open(__file__.replace('tjek_ord.py', 'linjer.txt'), encoding='utf-8').read()
ren = lambda s: [re.sub(r"[^A-ZÆØÅ']", '', w.upper().replace('’', "'")) for w in s.split() if re.sub(r'\W', '', w)]
a, b = ren(LINJER), [re.sub(r"[^A-ZÆØÅ']", '', w) for q in sorted(T.B, key=lambda q: (q.fra, q.y)) for w, _ in q.ord]
print(len(b), 'ord på skærmen af', len(a), '| rækkefølgen passer:', a == b)
if a != b: print('mangler', dict(Counter(a) - Counter(b)), 'for mange', dict(Counter(b) - Counter(a)))
for q in T.B:
    for w, t in q.ord:
        if q.til - t < .3: print(f'{w:12s} {t:6.2f} s  står kun {q.til - t:.2f} s')

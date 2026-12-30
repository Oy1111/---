"""hvor længe står hvert ord fuldt synligt?  python3 tjek_ord.py"""
import sys, os; HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER, HER + '/..', HER + '/../..']
import tekst; F = .06; n = 0
for q in tekst.UD:
    for w, t in q.ord:
        d = q.til - max(t, q.fra) - F; n += 1
        if d < .26: print(f'{w:12s} {t:6.2f} -> {q.til:6.2f}  {d:.2f} s')
S = {w[0].upper().replace(',', '') for w in tekst.O['ord']}; U = [w for q in tekst.UD for w, _ in q.ord]; print(n, 'ord på skærmen af', len(tekst.O['ord']))
from collections import Counter; a = Counter(w[0].upper().replace(',', '') for w in tekst.O['ord']); b = Counter(U); print('mangler:', dict(a - b), 'for mange:', dict(b - a))

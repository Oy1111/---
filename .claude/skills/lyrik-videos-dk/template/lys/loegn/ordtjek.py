"""hvor længe står hvert ord stille nok til at læses? (blæk på, inde i billedet, papiret under 700 px/s) Alle sangens ord skal være med"""
import film as F, json, numpy as np, skia
L = []; side = [None]
def log(y, ords): [L.append((side[0], w[0], w[1], y)) for w in ords]
F.raek = lambda c, t, y, st, ords, *a, **k: log(y if y else 300, ords); F.HUL = lambda T, t, y, st, ords, *a: log(y, ords)
class X:
    def __getattr__(s, n): return lambda *a, **k: s
    def __iter__(s): return iter(())
class T_(X): sedler = []; over = []; fri = []; r = X(); h = X(); c = X(); k = X(); y0 = 0
for f in ('stempel', 'stjerner', 'prikbil', 'rrlogo', 'doere', 'spm'): setattr(F, f, lambda *a, **k: None)
c = skia.Surface(8, 8).getCanvas()
for i, q in enumerate(F.SID): side[0] = i; T_.sedler = []; T_.over = []; T_.fri = []; q['f'](c, q['a'] + .01, T_())
O = json.load(open('ord.json')); alle = sorted((t - (F.DUR if t > 53.7 else 0), w) for l in O.values() for w, t in l); print('ord i sangen', len(alle), 'ord i filmen', len(L)); brugt = sorted(round(q[2], 2) for q in L); m = [w for t, w in alle if min(abs(t - b) for b in brugt) > .02]; print('mangler:', m)
S = {n: F.S_(n / 60) for n in range(-240, int(F.DUR * 60) + 60)}
for i, w, t0, y in L:
    v = 0
    for n in range(int(t0 * 60), int(t0 * 60) + 240):
        if n + 1 not in S: break
        yy = y + F.OF[i] - S[n]; v += (30 < yy < 1200) and abs(S[n + 1] - S[n]) * 60 < 900
        if yy < 0: break
    if v / 60 < .29: print('%-10s side %-10s t %.2f  læses %.2f s' % (w, F.SID[i]['navn'], t0, v / 60))

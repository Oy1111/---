"""staar hvert ord i billedet paa sin tid? optager alle ord, mens kortene tegner deres tekst"""
import re
T = """ALLE .33 ER .83 VÆK 1.01 OG 1.38 DU 1.65 STÅR 1.89 HELT 2.32 ALENE 2.77 TILBAGE 3.39 TILBAGE 4.52 MÅSKE 8.25 DU 8.78 LIDT 8.98 FOR 9.19 GAMMEL 9.44 TIL 9.93 AT 10.23 OPFØRE 10.45 DIG 10.91 SÅDAN 11.13 HER 11.59 SÅ 11.97 TAG 12.19 DOG 12.51 NOGET 12.73 ANSVAR 13.33 ÅH 14.16 ÅH 14.33 ELLERS 15.53 ER 16.03 DIT 16.25 ETISKE 16.90 KOMPAS 17.64 DER 18.16 ER 18.40 FUCKED 18.58 OP 19.12 TROEDE 19.52 DET 20.03 VAR 20.21 GODT 20.50 NOK 21.00 FOR 21.81 NÅR 22.05 DU 22.32 GRÆDER 22.53 JA 23.03 SÅ 23.26 SER 23.45 JEG 23.82 IGENNEM 24.05 DET 24.71 DU 25.60 SPILLER 25.77 SKUESPIL 26.22 HELT 27.19 NEDE 27.46 PÅ 27.69 KNÆENE 27.90 ÅH 28.51 ÅH 28.96 JEG 29.62 HAR 29.84 GENNEMSKUET 30.08 ALT 31.16 VED 31.44 DIG 31.79 DU 32.39 KAN 32.65 IKKE 32.95 LÆNGER' 33.34 FAKE 33.78 DET 34.29 FOR 36.87 NÅR 37.09 DU 37.36 GRINER 37.58 ER 38.13 DET 38.29 SLET 38.45 IKKE 38.87 ÆGTE 39.43 KU' 40.61 KONFRONTERE 40.89 DIG 41.83 OG 42.10 DU 42.25 VILLE 42.51 BENÆGTE 42.72 ÅH 43.79 ÅH 44.07 JEG 44.61 HAR 44.83 GENNEMSKUET 45.07 ALT 46.18 VED 46.45 DIG 46.80 DU 47.39 KAN 47.66 IKKE 47.96 LÆNGER' 48.35 FAKE 48.82 DET 49.32""".split()
L = [(a, float(b)) for a, b in zip(T[::2], T[1::2])]
import scener as Z
from film import SC, nr
SET = []; g = Z.linje
def linje(T_, t, ord_, y, st, til=99., **k): SET.extend((t, o.strip(',').upper(), a, til) for o, a in ord_); return g(T_, t, ord_, y, st, til, **k)
Z.linje = linje; Z.skr = lambda *a, **k: None; import kort; kort.skr = lambda *a, **k: a[0]
Z.nyt = lambda: None; Z.greb = lambda *a, **k: None; import numpy as np; K0 = type('K', (), dict(im=np.zeros((3, 2133, 1200, 3), np.float32), bas=None, n=3))(); Z.hent = lambda n: K0; Z.hjerte = Z.draabe = Z.regn = Z.bobler = lambda *a, **k: None
for i in range(0, 1688):
    t = i / 30; f = SC[nr(t)][1]
    try: f(t) if f.__name__ != 's13' else Z.s12(t)
    except Exception: pass
fejl = 0
for a, b in L:
    q = sorted({(round(x, 3), round(til, 2)) for t, o, x, til in SET if o == a and abs(x - b) <= .08}); i = next(k for k, (s, _) in enumerate(SC) if k + 1 == len(SC) or SC[k + 1][0] > b)
    slut = min([SC[i + 1][0] if i + 1 < len(SC) else 99, q[0][1] if q else 99])
    if b > 48.7 and a in ('FAKE', 'DET'): continue                                                             # staar paa vaeggens kort
    if not q: fejl += 1; print('MANGLER', a, b, sorted({x for _, o, x, _ in SET if o == a}))
    elif slut - b < .25: print('kort tid', a, b, 'vises', round(slut - b, 2), 's')
print('ord:', len(L), 'mangler:', fejl)

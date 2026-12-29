"""teksten: en lille linje og et stort noegleord, oeverst"""
import json, os
from lys import stak, CREME
O = json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), 'ord.json'))); ORD, LIN = O['ord'], O['linje']
def linje(i): a = LIN[i]; b = LIN[i + 1] if i + 1 < len(LIN) else len(ORD); return [(o.upper(), t) for o, t in ORD[a:b]]
UD = []
def saet(til, *rk, y=218, luft=30):
    fra = min(o[1] for r in rk for o in r[0]) - .22; UD.extend(stak(y, *[dict(ord=o, st=st, til=til, fra=max(fra, o[0][1] - .6), ind='slag' if st > 150 else 'ton', max=940, venter=.0 if st > 150 else .16, **k) for o, st, k in [(r + ({},))[:3] for r in rk]], luft=luft))
L = [linje(i) for i in range(22)]; S_, B = 92, 330
OR = (1., .60, .22)
def omk(l0, l1, slut):
    saet(l0[2][1] + 1.10, (l0[:1], B), (l0[1:], 150)); saet(l1[1][1] - .18, (l1[:1], B)); saet(slut, (l1[1:4], S_), (l1[4:], B))
omk(L[0], L[1], 7.95)
saet(11.55, (L[2][2:4], S_), (L[2][4:], 250))
saet(13.55, (L[3][:2], S_), (L[3][2:], 230)); saet(15.36, (L[4][:2], S_), (L[4][2:], 300))
saet(18.24, (L[5][:3], S_), (L[5][3:], 230))
saet(20.25, (L[6][:1], 190), (L[6][1:], 215))
saet(22.35, (L[7][:4], S_), (L[7][4:], 330))
saet(24.18, (L[8][:3], S_), (L[8][3:], 200))
saet(26.35, (L[9][:4], S_), (L[9][4:], 300))
saet(28.42, (L[10][:3], S_), (L[10][3:], 300))
saet(30.52, (L[11][:3], S_), (L[11][3:], 240))
saet(32.95, (L[12][:4], S_), (L[12][4:], 250))
saet(34.62, (L[13], 230))
saet(36.95, (L[14][:1], 260), (L[14][1:], S_))
saet(38.48, (L[15][:2], S_), (L[15][2:], 300))
saet(41.0, (L[16][:4], S_), (L[16][4:], 290))
saet(42.52, (L[17][:1], 110), (L[17][1:], 280))
saet(44.96, (L[18][:4], S_), (L[18][4:5], 330), (L[18][5:], 130))
saet(46.62, (L[19][:4], S_), (L[19][4:5], 330)); saet(48.70, ([('MEN', 46.82)] + L[19][6:9], S_), (L[19][9:], 235))
omk(L[20], L[21], 56.0)
for q in UD:          # ORD skal staa mindst 0,3 s, saa linjen efter kommer foerst frem, naar den er vaek
    if q.ord[0] == ('JEG', 30.64): q.fra = 30.60

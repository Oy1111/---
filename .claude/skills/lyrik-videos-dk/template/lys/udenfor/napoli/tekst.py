"""teksten: en lille linje og et stort nøgleord foroven. NAPOLI anden gang er pizzeriaets eget lysskilt, så dér skriver filmen ikke selv"""
import json, os
from lys import stak, CREME
O = json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), 'ord.json'))); ORD, LIN = O['ord'], O['linje']
def linje(i): a = LIN[i]; b = LIN[i + 1] if i + 1 < len(LIN) else len(ORD); return [(o.upper().replace(',', ''), t) for o, t in ORD[a:b]]
UD, S_, B = [], 88, 300
def saet(til, *rk, y=300, luft=28):
    fra = min(o[1] for r in rk for o in r[0]) - .16; UD.extend(stak(y, *[dict(ord=o, st=st, til=til, fra=max(fra, o[0][1] - .55), ind='slag' if st > 150 else 'ton', max=900, venter=.0 if st > 150 else .15, skaev=.0, **k) for o, st, k in [(r + ({},))[:3] for r in rk]], luft=luft))
L = [linje(i) for i in range(14)]
saet(2.36, (L[0][:1], 130), (L[0][1:2], B)); saet(3.40, (L[0][2:], B))
saet(4.80, (L[1][:3], S_), (L[1][3:4], B)); saet(6.98, (L[1][5:], 230), y=650)
q = L[2]; saet(8.36, (q[:4], S_), (q[4:5], 360)); saet(9.40, (q[5:7], S_), (q[7:8], B)); saet(10.62, (q[8:10], S_), (q[10:11], B)); saet(12.34, (q[11:13], 260), (q[13:], 120))
q = L[3]; saet(14.75, (q[:4], S_), (q[4:5], 360)); saet(17.86, (q[5:8], S_), (q[8:9], B)); saet(18.93, (q[9:11], S_), (q[11:], B))
q = L[4]; saet(21.06, (q[:7], S_), (q[7:9], B)); saet(22.00, (q[9:11], S_), (q[11:], 260))
q = L[5]; BL = dict(farve=(.09, .09, .10)); saet(23.14, (q[:4], S_, BL), (q[4:5], B, BL)); saet(24.02, (q[5:7], S_, BL));          # sort tryk på papiret. FREMTID er trykt på selve vejledningen
saet(24.74, (q[8:10], S_), (q[10:11], 360)); saet(25.95, (q[11:15], S_), (q[15:], B))
q = L[6]; saet(26.60, (q[:2], S_), (q[2:3], 330)); saet(27.62, (q[3:5], S_), (q[5:6], B)); saet(29.32, (q[6:9], S_), (q[9:], 280))
q = L[7]; saet(31.26, (q[:6], S_), (q[6:7], 340)); saet(32.96, (q[7:13], S_), (q[13:], 330))
q = L[8]; saet(34.88, (q[:5], S_), (q[5:7], 250)); saet(36.64, (q[7:13], S_), (q[13:], B))
q = L[9]; saet(38.20, (q[:4], S_), (q[4:5], 330)); saet(40.64, (q[5:10], S_), (q[10:13], 140), (q[13:], 330))
q = L[10]; saet(41.34, (q[:1], 330)); saet(41.92, (q[1:2], 330)); saet(42.44, (q[2:3], 330)); saet(44.42, (q[3:8], S_), (q[8:], 250))
q = L[11]; saet(46.22, (q[:5], S_), (q[5:6], B)); saet(47.98, (q[6:10], S_), (q[10:], 250))
q = L[12]; saet(48.60, (q[:1], 330)); saet(49.88, (q[1:4], S_), (q[4:5], B)); saet(51.74, (q[5:8], S_), (q[8:], 270))
q = L[13]; saet(53.62, (q[:5], S_), (q[5:6], 330)); saet(54.62, (q[6:], 250))
# korte ord bliver stående, til det næste bliver sunget, så de når at blive læst
BLK = sorted({q.til for q in UD})
def forlaeng(til, ny):
    for q in UD:
        if q.til == til: q.til = ny
    n = min((q.ord[0][1] for q in UD if q.ord[0][1] > til - .05 and q.til > ny), default=99)
    for q in UD:
        if q.ord[0][1] >= n and q.fra < ny + .02: q.fra = ny + .02
def naeste(til): return min((w[1] for w in ORD if w[1] > til - .1), default=99)
for b_ in BLK:
    s = [w for q in UD if q.til == b_ for w in q.ord][-1]
    if b_ - s[1] < .36 and b_ < 54: forlaeng(b_, max(b_, min(s[1] + .36, naeste(b_) - .04)))

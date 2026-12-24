"""8 OVERHEADEN (Gigis - Gertrud). Et mørkt klasselokale og en overheadprojektor. 02 bliver skrevet på planchen tre gange, og Gertruds tusch retter det til 10. Hendes hånd er en skygge i lyset."""
from faelles2 import *; from lys import _rgba, _tf; import stil; from stil import han, hun, PEG, BLYANT
from haand import *
SEK, START, SANG = 12 * .5185, 26.69, 'gertrud'
o = lambda s, t: (s, t - START); ROED = (.95, .24, .17); TA, TB = 28.40 - START, 30.46 - START; K02 = [27.889 - START, 28.10 - START, 28.29 - START]; K10 = 30.176 - START; NEJ = 31.42 - START
L_ = stak(196, dict(ord=[o('OG', 27.12), o('JEG', 27.27), o('FIK', 27.48), o('ALTID', 27.63)], st=118, til=TA, fra=.1), dict(ord=[o('02', 27.889)], st=350, til=TA, ind='slag', fra=.2, venter=0)) \
   + stak(196, dict(ord=[o('MEN', 28.72), o('GERTRUD', 28.96)], st=118, til=TB, fra=TA + .22), dict(ord=[o('HUN', 29.47), o("GA'", 29.72), o('MIG', 29.92), o('10', 30.176)], st=300, til=TB, ind='ton', fra=TA + .5, f={'10': ROED}, gloed={'10': (.22, .03, .01)})) \
   + stak(190, dict(ord=[o('HUN', 30.56), o('SAGDE', 30.66), o('"ABDI', 30.97)], st=112, til=99, fra=TB + .13), dict(ord=[o('DU', 31.27), o('MÅ', 31.42), o("IKK'", 31.51)], st=190, til=99, ind='slag', luft=46, fra=TB + .3, venter=.10, f={"IKK'": ROED}), dict(ord=[o("END'", 31.92), o('PÅ', 32.0), o('GADEN"', 32.266)], st=112, til=99, luft=34, fra=31.4 - START))
POV, TITEL, NR = 'POV: den ene lærer, der troede på dig', 'Gigis – Gertrud', 8
MUR = Mat('white_plaster_02', 1.3, buk=.8, farve=(.62, .66, .70)); MUR.farve = np.clip(MUR.farve, 0, 1)
PB, PH_ = 900, 960; HJ = f32([[118, 722], [972, 742], [946, 1664], [150, 1690]])           # lærredet på væggen: lidt skævt, som når projektoren står skråt
MX = cv2.getPerspectiveTransform(f32([[0, 0], [PB, 0], [PB, PH_], [0, PH_]]), HJ)
HULB = cv2.warpPerspective(np.ones((PH_, PB), f32), MX, (W, H), flags=cv2.INTER_LINEAR)
q_ = cv2.perspectiveTransform(np.stack([X, Y], 2).reshape(1, -1, 2), np.linalg.inv(MX)).reshape(H, W, 2); PU, PV = q_[..., 0], q_[..., 1]
BLAA, TUSCH = 0xFF1B2F8C, 0xFFE0160C
def _streg(c, x0, x1, y, k, farve, st=7):
    if k <= 0: return
    p = skia.Path(); n = 26; p.moveTo(x0, y)
    for i in range(1, int(n * k) + 1): u = i / n; p.lineTo(x0 + (x1 - x0) * u, y + 4 * math.sin(u * 5) - 7 * u)
    c.drawPath(p, mal(farve, st))
def planche(t):
    """det, der står på den gennemsigtige planche: hvidt er lys, der slipper igennem"""
    def f(c):
        c.clear(0xFFFFFFFF); ord_(c, 'Abdi  8.B', 62, 128, 118, 'caveat-700', BLAA, False); _streg(c, 60, 470, 156, 1, BLAA, 6)
        for i, (fag, y) in enumerate((('Dansk', 312), ('Matematik', 460), ('Engelsk', 608))):
            ord_(c, fag, 70, y, 112, 'caveat-700', BLAA, False); k = d_(t, K02[i] - .10, K02[i] + .02)
            if k > 0: c.save(); c.clipRect(skia.Rect.MakeXYWH(560, y - 150, 300 * k, 200)); ord_(c, '02', 600, y + 6, 156, 'caveat-700', BLAA, False); c.restore()
        # tuschen retter: streg over alle tre, og et stort 10-tal med ring om
        for i, y in enumerate((280, 428, 576)): _streg(c, 566, 770, y, d_(t, 28.95 - START + .13 * i, 29.10 - START + .13 * i), TUSCH, 13)
        k = d_(t, K10 - .30, K10 - .14)
        if k > 0: p = skia.Path(); p.moveTo(330, 706); p.lineTo(388 + 0 * k, 706 - 20 * k); p.lineTo(388, 686 + 206 * k); c.drawPath(p, mal(TUSCH, 26))
        k = d_(t, K10 - .15, K10 + .02)
        if k > 0: p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(460, 684, 158, 212), -100, 359.5 * k); c.drawPath(p, mal(TUSCH, 26))
        k = blod(d_(t, K10 + .06, K10 + .40))
        if k > 0: p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(236, 636, 480, 306), -150, 359.5 * k); c.drawPath(p, mal(TUSCH, 13))
        k = d_(t, 30.97 - START, 31.7 - START)
        if k > 0: c.save(); c.translate(706, 846); c.rotate(-9); c.clipRect(skia.Rect.MakeXYWH(-10, -90, 230 * k, 140)); ord_(c, 'Gertrud', 0, 0, 78, 'reenie', TUSCH, False); c.restore()
    S = skia.Surface(PB, PH_); f(S.getCanvas()); return lin(_rgba(S)[..., :3] * 255)
# Gertruds hånd som skygge i lyset: hun skriver 10-tallet, og så løfter hun fingeren
def haand(t):
    if t < 28.70 - START: return None
    if t < K10 + .50:
        N = [(28.70, 1240, 1500), (28.95, 610, 990), (29.12, 800, 980), (29.22, 800, 1130), (29.40, 800, 1270), (29.70, 480, 1380), (K10 + START - .30, 470, 1390), (K10 + START - .14, 520, 1570), (K10 + START - .08, 620, 1400), (K10 + START + .02, 690, 1420), (K10 + START + .10, 420, 1350), (K10 + START + .26, 720, 1530), (K10 + START + .40, 760, 1370), (K10 + START + .52, 1260, 1700)]; i = max(j for j, q in enumerate(N) if t + START >= q[0]) if t + START >= N[0][0] else 0; a, b = N[i], N[min(i + 1, len(N) - 1)]; k = blod((t + START - a[0]) / max(.01, b[0] - a[0])); x, y = mix(a[1], b[1], k), mix(a[2], b[2], k)
        return 'pen', x, y, 0.
    k = blod(d_(t, 30.90 - START, 31.25 - START)); return 'peg', mix(1350, 806, k), mix(1900, 1560, k), 15 * math.sin(2 * math.pi * 2.6 * (t - NEJ)) * d_(t, NEJ - .1, NEJ + .05) * (1 - d_(t, NEJ + .95, NEJ + 1.2))
def _skyg(t):
    h = haand(t)
    if h is None: return np.zeros((H // 2, W // 2), f32), 1.
    if h[0] == 'pen':
        a = stil.tegn([hun(BLYANT, h[1] + 226, h[2] + 288, 330, 0, 0, -34)], W // 2, H // 2, sk=.5); q, m = tegn(W // 2, H // 2, lambda c: (c.scale(.5, .5), c.drawLine(h[1], h[2], h[1] + 250, h[2] + 110, mal(0xFFFFFFFF, 24)), c.drawLine(h[1], h[2], h[1] + 24, h[2] + 11, mal(0xFFFFFFFF, 11)))); return np.maximum(a, m), 2.
    return stil.tegn([hun(PEG, h[1], h[2], 440, 0, 0, -16 + h[3])], W // 2, H // 2, sk=.5), 4.
def skygge_(t):
    n = 3; A = 0; b = 1.
    for i in range(n): a, b = _skyg(t + (i - 1) * .010); A = A + a / n
    return cv2.resize(cv2.GaussianBlur(A, (0, 0), 1.2 + b * .5), (W, H), interpolation=cv2.INTER_LINEAR)
def _for(c):
    """i forgrunden: nakker i klassen og projektorens hoved"""
    p = mal()
    for x, y, r in ((66, 1768, 150), (352, 1900, 128), (1018, 1786, 158)): c.drawOval(skia.Rect.MakeXYWH(x - r * .80, y - r, r * 1.6, r * 2.1), p); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - r * 1.7, y + r * .85, r * 3.4, 500), 110, 110), p)
    c.drawRect(skia.Rect.MakeXYWH(712, 1690, 26, 400), p); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(566, 1640, 190, 92), 14, 14), p)
FOR = cv2.GaussianBlur(tegn(W, H, _for)[1], (0, 0), 7)
KEGLE = np.clip(1 - np.abs(X - mix(610, 545, np.clip((1600 - Y) / 900, 0, 1))) / (60 + np.clip(1600 - Y, 0, 900) * .47), 0, 1) ** .7 * np.clip((1700 - Y) / 60, 0, 1) * np.clip((Y - 690) / 260, 0, 1); ST_ = stoej(W, H, 120, 41, 4)
r_ = np.random.default_rng(8); STV = [(r_.uniform(100, 980), r_.uniform(800, 1600), r_.uniform(-14, 14), r_.uniform(-20, 6), r_.uniform(1.2, 3.4), r_.uniform(0, 6)) for _ in range(90)]
def bag(rute): return None
def billede(t, V, ren=False):
    tænd = 1 if t > .03 else .3; flak = tænd * (1 + .012 * math.sin(t * 41) + .03 * math.exp(-8 * max(0, t - K10)) * (t > K10)); P = planche(t); sk = skygge_(t); dx = 2.6 * math.sin(t * .9)
    fokus = 7 * math.exp(-t * 7) + .7; P = cv2.GaussianBlur(P, (0, 0), fokus); C = np.stack([cv2.remap(P[..., i], (PU + dx + e).astype(f32), (PV + e * .6).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for i, e in enumerate((-1.7, 0., 1.7))], 2)
    varm = np.clip(1.10 - .55 * np.hypot((PU - PB * .52) / PB, (PV - PH_ * .46) / PH_) ** 1.4, .3, 1.2); kant = np.stack([cv2.GaussianBlur(np.roll(HULB, e, 1), (0, 0), 2.2) for e in (-2, 0, 2)], 2); LY = C * (varm * (1 - .94 * sk))[..., None] * kant * f32((1., .925, .77)) * 1.12 * flak
    spild = bloed(LY.mean(2), 150); spild2 = bloed(LY.mean(2), 46); G = f32((1., .90, .74)); L = MUR.farve * (f32((.020, .028, .046)) + (spild * .95 + spild2 * .10 + .022)[..., None] * G) * (.6 + .5 * MUR.n[..., 1:2] * .4 + .5 * MUR.n[..., 2:]); lr = np.clip(HULB * 1.0, 0, 1)[..., None]; L = L * (1 - lr) + lr * (LY * (.93 + .07 * MUR.farve[..., 1:2] / .3) * .95 + .012)
    st = np.zeros((H // 2, W // 2), f32)
    for x, y, vx, vy, s, f in STV: a = .5 + .5 * math.sin(t * 1.3 + f); cv2.circle(st, (int((x + vx * t) * 4), int((y + vy * t) * 4)), int(s * 6), float(a), -1, cv2.LINE_AA, 3)
    L += (KEGLE * (.030 + .030 * ST_) * flak)[..., None] * G + (cv2.resize(cv2.GaussianBlur(st, (0, 0), .9), (W, H)) * KEGLE * .22 * flak)[..., None] * G
    L = L * (1 - FOR[..., None]) + FOR[..., None] * (f32((.006, .007, .011)) + (bloed(np.maximum(0, FOR - np.roll(FOR, 14, 0)), 5) * .16)[..., None] * G); li = np.exp(-((X - 624) ** 2 / 34 ** 2 + (Y - 1648) ** 2 / 15 ** 2)); L += (li * 2.6 * flak + .10 * np.exp(-((X - 624) ** 2 + (Y - 1648) ** 2) / 130 ** 2) * flak)[..., None] * G
    z = 1.0 + .035 * t / SEK + .02 * math.exp(-7 * max(0, t - K10)) * (t >= K10); L = kam(L, z, 540, 1180, dx=2 * math.sin(t * 1.7), dy=2 * math.cos(t * 1.3))
    I = fremkald(L, t, eks=1.05, gloed=.14, graense=.72, vig=.7, tone=((.0, .006, .020), (.010, .002, -.014)))
    if ren: return I
    I = skrift(I, L_, t); vandmaerke(I); maerkat(I, POV, t, 3.4, y=1650); return nummer(I, NR, TITEL, t)

"""11 SKRIVEMASKINEN (Will - Sætter Sig Fast). Maskinen skriver det samme spørgsmål linje efter linje. På "sætter sig fast" står vognen stille: bogstaverne rammer det samme sted, og typearmene sætter sig fast i hinanden."""
from faelles2 import *
SEK, START, SANG = 10 * .5005, 30.14, 'will'; BEAT = .5005
o = lambda s, t: (s, t - START); BLAEK = (.055, .047, .045); ROED = (.70, .045, .035); TA = 33.24 - START; ST, FA = 33.42 - START, 34.693 - START
L_ = stak(190, dict(ord=[o('ER', 30.61), o('DET', 30.925), o('SOM', 31.37), o('OM', 31.69)], st=130, til=TA, fra=.1), dict(ord=[o('DE', 31.97), o('SAMME', 32.36)], st=130, til=TA, fra=1.1), dict(ord=[o('SPØRGSMÅL', 32.67)], st=218, til=TA, ind='slag', fra=1.7, venter=0)) \
   + stak(190, dict(ord=[o('SÆTTER', 33.42), o('SIG', 34.06)], st=170, til=99, fra=TA + .10), dict(ord=[o('FAST', 34.693)], st=330, til=99, ind='slag', fra=TA + .5, venter=0, f={'FAST': ROED}))
for q in L_: q.farve = BLAEK
POV, TITEL, NR = 'POV: overtænker klokken 03.14', 'Will – Sætter Sig Fast', 11
SP = 'hvad gemmer du?'; FS = 84; CB = FS * .6; RK = 86; Y0 = 1236; NL = 2                    # Y0 = skrivelinjen på skærmen
PB = 1500; PAP = Mat('Paper001', 1.5, buk=1.3, w=PB, h=H); PAP.farve = PAP.farve * f32((.90, .84, .70)); pX, pY = gitter(PB, H); _n = nor(30 * stoej(PB, H, 640, 71, 2)); PAP.n[..., :2] += _n[..., :2] * 1.; PAP.n /= np.linalg.norm(PAP.n, axis=2, keepdims=True)
_uj = stoej(PB, H * 2, 9, 72, 3)
def slagene():
    """hvert anslag: (tid, linje, kolonne, tegn)"""
    A = []
    for l in range(3):
        for i, c in enumerate(SP): A.append((l * 2 * BEAT + .10 + i * .0515, l, i, c))
    return A
AN = slagene(); JA = [(ST + .02, 's'), (ST + .15, 'æ'), (ST + .28, 't'), (ST + .41, 't'), (34.06 - START, 'e'), (34.06 - START + .13, 'r'), (34.06 - START + .27, 's'), (34.06 - START + .40, 'i'), (FA - .02, 'g')]
def bogst(c, s, x, y, k, farve=0xFFFFFFFF): c.save(); c.translate(x + ((k * 7919) % 5 - 2) * .5, y + ((k * 104729) % 7 - 3) * .7); c.rotate(((k * 31) % 5 - 2) * .35); ord_(c, s, 0, 0, FS, 'courier-prime-700', farve); c.restore()
def side(t):
    """blækket på papiret. Papirets midte er midt på linjen"""
    ln = min(2, int(t / (2 * BEAT))); xs = lambda i: PB / 2 + (i - (len(SP) - 1) / 2) * CB
    def f(c):
        for l in range(-NL, ln + 1):
            y = Y0 + 1000 + l * RK
            for i, s in enumerate(SP):
                if s != ' ' and (l < 0 or t >= l * 2 * BEAT + .10 + i * .0515): c.save(); a = int(205 + ((l + 9) * 53 + i * 37) % 50); bogst(c, s, xs(i), y, (l + 9) * 31 + i, skia.Color(255, 255, 255, a)); c.restore()
        y = Y0 + 1000 + 3 * RK
        for j, (s_, b) in enumerate(JA):
            if t >= s_: bogst(c, b, xs(5) + (j % 3 - 1) * 3.2, y + (j % 2) * 3, 900 + j)
    return f, xs
def rul(t):
    """hvor langt papiret er rullet op, i linjer: hvert andet slag"""
    r = 0.
    for l in range(1, 4): s = l * 2 * BEAT - .10; r += ud(d_(t, s, s + .09)) + .10 * math.sin(math.pi * d_(t, s + .06, s + .16))
    return r
def vogn(t):
    """hvor på linjen maskinen slår nu, i tegn"""
    if t >= 3 * 2 * BEAT - .10: k = blod(d_(t, 6 * BEAT - .10, 6 * BEAT + .06)); return mix(14.6, 5., k)
    l = int((t + .10) / (2 * BEAT)); q = t - l * 2 * BEAT
    if q < .10 and l > 0: return mix(14.6, 0., blod(d_(q, -.10, .07)))
    return float(np.clip((q - .10) / .0515 + .35, 0, 14.6))
# maskinen: segmentet, typearmene, farvebåndet
CX, SX, SY_ = 540, 540, Y0 + 40; R0, R1 = 168, 470; NA_ = 42; VK = [math.radians(14 + 152 * i / (NA_ - 1)) for i in range(NA_)]; CY = Y0 + 116
def _staal(c, x0, y0, x1, y1, b, lys=1.):
    a = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(a), math.cos(a); g = abs(math.cos(a + .75)) ** 2.2; v = lambda q: int(np.clip(q * lys, 0, 255))
    for off, br, f in ((0, b, .055 + .06 * g), (-b * .10, b * .62, .16 + .24 * g), (-b * .22, b * .22, .34 + .66 * g)): q = f * 255; c.drawLine(x0 + nx * off, y0 + ny * off, x1 + nx * off, y1 + ny * off, mal(skia.Color(v(q), v(q * .97), v(q * .92)), br))
def _slug(c, x, y, a, s, lys=1.):
    c.save(); c.translate(x, y); c.rotate(math.degrees(a) + 90); v = lambda q: int(np.clip(q * lys, 0, 255)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-19, -34, 38, 68), 4, 4), mal(skia.Color(v(60), v(58), v(55)))); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-16, -32, 26, 62), 3, 3), mal(skia.Color(v(122), v(119), v(112)))); c.drawRect(skia.Rect.MakeXYWH(-16, -32, 6, 62), mal(skia.Color(v(225), v(220), v(208))))
    c.scale(-1, 1); ord_(c, s.upper(), 0, -6, 27, 'courier-prime-700', skia.Color(24, 22, 20)); ord_(c, s, 0, 21, 27, 'courier-prime-700', skia.Color(24, 22, 20)); c.restore()
TAST = 'qwertyuiopåasdfghjklæøzxcvbnm,.-123456789?+'
def _kurv(c):
    c.drawRect(skia.Rect.MakeXYWH(-200, CY - 30, W + 400, H), mal(skia.Color(9, 8, 8)))
    for i, v in enumerate(VK): x0, y0, x1, y1 = CX + R0 * math.cos(v), CY + R0 * math.sin(v), CX + R1 * math.cos(v), CY + R1 * math.sin(v); l = .50 + .50 * math.exp(-((v - 2.25) / .75) ** 2); c.drawLine(x0 + 7, y0 + 13, x1 + 7, y1 + 13, mal(0xB0000000, 13)); _staal(c, x0, y0, x1, y1, 11, l); _slug(c, x1, y1, v, TAST[i], l)
def _segment(c):
    P = skia.Path(); P.addArc(skia.Rect.MakeXYWH(CX - R0 + 14, CY - R0 + 14, 2 * R0 - 28, 2 * R0 - 28), 4, 172); c.drawPath(P, mal(skia.Color(52, 50, 48), 76)); P = skia.Path(); P.addArc(skia.Rect.MakeXYWH(CX - R0 + 44, CY - R0 + 44, 2 * R0 - 88, 2 * R0 - 88), 4, 172); c.drawPath(P, mal(skia.Color(150, 146, 138), 5)); P = skia.Path(); P.addArc(skia.Rect.MakeXYWH(CX - R0 - 18, CY - R0 - 18, 2 * R0 + 36, 2 * R0 + 36), 4, 172); c.drawPath(P, mal(skia.Color(98, 95, 90), 6))
    for v in VK: c.drawLine(CX + (R0 - 44) * math.cos(v), CY + (R0 - 44) * math.sin(v), CX + (R0 + 20) * math.cos(v), CY + (R0 + 20) * math.sin(v), mal(skia.Color(14, 13, 12), 4))
KU, KUa = tegn(W, H, lambda c: (_kurv(c), _segment(c))); KU = KU * (1.1 - .5 * np.clip((Y - 1700) / 260, 0, 1))[..., None]
def baand(t, hop):
    """farvebåndet: sort og rødt stof, der hopper op, når der slås"""
    y0 = Y0 + 46 - 46 * hop; b = 66
    def f(c):
        c.drawRect(skia.Rect.MakeXYWH(-20, y0, W + 40, b * .56), mal(skia.Color(22, 21, 23))); c.drawRect(skia.Rect.MakeXYWH(-20, y0 + b * .56, W + 40, b * .44), mal(skia.Color(118, 14, 12)))
        for s in (-1, 1): x = SX + s * 96; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 13, y0 - 12, 26, b + 90), 5, 5), mal(skia.Color(92, 89, 84))); c.drawRect(skia.Rect.MakeXYWH(x - 9, y0 - 8, 6, b + 80), mal(skia.Color(214, 208, 196)))
    q, a = tegn(W, H, f); vv = .8 + .25 * np.sin(X * 2.1) * np.sin(Y * 2.3) + .35 * np.exp(-((Y - y0 - 10) / 8) ** 2); return q * vv[..., None], a
def arm(c, i, k, s, lys=1., dx=0, dy=0):
    """en typearm på vej op: k 0 = nede, 1 = rammer papiret"""
    v = VK[i]; x0, y0 = CX + R0 * math.cos(v), CY + R0 * math.sin(v); xe, ye = mix(CX + R1 * math.cos(v), SX + dx, k), mix(CY + R1 * math.sin(v), Y0 - 16 + dy, k); _staal(c, x0, y0, xe, ye, 14, lys); _slug(c, xe, ye, math.atan2(ye - y0, xe - x0) + math.pi * 0, s, lys)
IX = lambda s: TAST.find(s) if s in TAST else 20
JAM = [(3, -.0, 26, 40), (36, 0, -40, 66), (10, 0, 54, 96), (30, 0, -8, 20), (22, 0, 6, 122)]                       # armene, der sætter sig fast
def bag(rute): return None
def billede(t, V, ren=False):
    vo = vogn(t); px = -(vo - 7) * CB; halv = px * .5                                         # papiret flytter sig, og kameraet følger halvt med
    ryst = 0; hop = 0
    for s, *_ in AN: ryst += 3.0 * math.exp(-max(0, t - s) * 34) * (t >= s); hop = max(hop, 1 - abs(t - s) / .040)
    for j, (s, _) in enumerate(JA): ryst += (6 + 1.6 * j) * math.exp(-max(0, t - s) * 13) * (t >= s); hop = max(hop, 1 - abs(t - s) / .055)
    fast = d_(t, FA - .06, FA); ryst += 26 * math.exp(-max(0, t - FA) * 8) * (t >= FA); hop = max(0, hop) * (1 - fast) + .55 * fast
    A = [Lampe(120, 300, 620, (1., .84, .62), 1.22, 1150), Lampe(1250, 900, 900, (.52, .68, 1.), .26, 1200)]; f, xs = side(t); r = rul(t); dy = int(round(r * RK * 2)) / 2
    # papiret og blækket rulles op sammen
    vX, vY = (gitter(PB, H)[0] + px + W / 2 - PB / 2).astype(f32), pY; Pp = PAP; roll = np.clip((pY - (Y0 - 96)) / 190, 0, 1); n = Pp.n.copy(); n[..., 1] += roll ** 1.6 * 1.6; n /= np.linalg.norm(n, axis=2, keepdims=True); M = Form.__new__(Form); M.n, M.farve, M.ru, M.ao = n, np.roll(Pp.farve, -int(dy), 0), Pp.ru, Pp.ao; L = flade(M, A, rum=(.12, .12, .13), blank=.12, xy=(vX, vY))
    B = tegn(PB, H + 1000, f)[1]; B = B[1000 + int(dy):1000 + int(dy) + H]; B = np.pad(B, ((0, H - B.shape[0]), (0, 0))); u = _uj[int(dy):int(dy) + H]; B = np.clip(B * (.78 + .5 * u), 0, 1); B = np.clip(B + .25 * np.clip(cv2.GaussianBlur(B, (0, 0), 2.4) - .25, 0, 1), 0, 1); hu = nor(-3.2 * cv2.GaussianBlur(B, (0, 0), 1.6)); L = L * (1 - .965 * B[..., None] * f32((.96, .97, .985))) * (1 + .55 * (hu[..., :1] * -.6 + hu[..., 1:2] * -.7))
    Mx = f32([[1, 0, W / 2 - PB / 2 + px], [0, 1, 0]]); vxf = abs(vogn(t) - vogn(t - 1 / 60)) * CB; L = cv2.blur(L, (int(vxf * .7) | 1, 1)) if vxf > 9 else L; vyf = abs(rul(t) - rul(t - 1 / 60)) * RK; L = cv2.blur(L, (1, int(vyf * .8) | 1)) if vyf > 6 else L; L = cv2.warpAffine(L, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # skygge ned mod valsen, og maskinen foran
    L = L * (1 - .55 * np.clip((Y - Y0 - 6) / 90, 0, 1))[..., None]; q, a = baand(t, hop); lys = (.42 + .8 * np.exp(-((X - 250) / 520) ** 2))[..., None] * f32((1., .92, .80)); L *= skygge_af(a, 8, -16, 12, .6)[..., None]; L = over(L, q * lys * a[..., None], a); k = KUa; L *= skygge_af(k, 0, -22, 22, .45)[..., None]; L = over(L, KU * lys * 1.15 * k[..., None], k)
    # typearmene
    def oppe(c, o_x=0, o_y=0, sk=False):
        for j, (s, l, i, b) in enumerate(AN):
            if b != ' ' and -.040 < t - s < .055: kk = 1 - abs(t - s) / (.040 if t < s else .055); arm(c, IX(b), kk ** .6, b)
        for j, (s, b) in enumerate(JA):
            if j < 4 and -.05 < t - s < .07: kk = 1 - abs(t - s) / (.05 if t < s else .07); arm(c, IX(b), kk ** .6, b)
        for j, (i, _, dx, dy_) in enumerate(JAM):
            s = JA[4 + j][0]; k = d_(t, s - .05, s)
            if k > 0: e = max(0, t - s); arm(c, i, k ** .7, TAST[i], 1.05, dx + 3 * math.exp(-9 * e) * math.sin(60 * e), dy_ + 5 * math.exp(-9 * e) * math.sin(47 * e))
    q, a = tegn(W, H, oppe)
    if a.max() > 0: L *= skygge_af(a, 20, 26, 9, .52)[..., None]; L = over(L, q * lys * 1.5 * a[..., None], a)
    z = 1.015 + .010 * t / SEK + .05 * blod(d_(t, ST, FA)) + .03 * ud(d_(t, FA - .03, FA + .10)); L = kam(L, z, 540, 1240, dx=-halv + ryst * math.sin(t * 173), dy=ryst * math.cos(t * 149)) if False else kam(L, z, 540, 1240, dx=float(np.clip(-halv, -7, 7)) + ryst * math.sin(t * 173), dy=ryst * math.cos(t * 149))
    I = fremkald(L, t, eks=1.05, gloed=.07, graense=.95, vig=.72, tone=((.004, .002, .006), (.010, .002, -.016)))
    if ren: return I
    I = skrift(I, L_, t, skygge=0, papir=.6); vandmaerke(I); maerkat(I, POV, t, 3.0, y=1640); return nummer(I, NR, TITEL, t)

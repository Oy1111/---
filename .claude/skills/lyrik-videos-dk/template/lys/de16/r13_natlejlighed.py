"""13 NATLEJLIGHEDEN (efter 'Udsigt på Frejas sal'): mørkeblå nat og varmt lampelys, malet med korn i lyset. Silhuetter med en tynd lysende kant, og hver linje sit eget rum. 16 streger på væggen bliver til 16 takter. Larry - 16
Hvert rum er: farver (skia) x lys (numpy) + det, der selv lyser. `rum(alb, lys, glo)` lægger dem sammen og drysser korn i lyset."""
from f16 import *
import seddel
ORD, N, T = laes('r13'); ORD = [list(w) for w in ORD]; ORD[24][1], ORD[25][1], ORD[26][1] = 7.19, 7.50, 7.65
O_ = [w[1] for w in ORD]; HV, AM, SO = (246, 241, 230), (247, 196, 118), (7, 8, 13)
S1, S2, S3, S4 = 1.26, 2.40, 4.50, 6.66; TX = Fraser(ORD, [(["HVORFOR TA'", '*16,*'], S1), (["NÅR JEG KA'", "*LÆG' 16?*"], S2), (['LÆNER MIG TILBAGE', 'OG TÆLLER', '*SKEJSEN*'], S3), (["JEG' TILBAGE IND I", '*STUDIET,*', 'FINDER *GEJSTEN*'], S4), (['TASKEN, DEN ER', '*PAKKET*'], 7.49), (["DER' INGEN", '*SLANGER*', 'MED PÅ REJSEN'], T + .3)], y=240, cap=(94, 176), max=900, luft=34, farver=dict(n=HV, k=HV, i=HV), mellem=.26)
for F in TX.F:
    for o in F[0]:
        if o['st'] == 'k' and o['s'] in ('16,', '16?', 'SKEJSEN', 'GEJSTEN', 'SLANGER'): o['gl'] = 1
SX, SY = 540, 960
@lru_cache(None)
def net(): y, x = np.mgrid[0:H // 4, 0:W // 4].astype(f32) * 4; return x, y
def op_(m): return cv2.resize(m.astype(f32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
@lru_cache(None)
def korn_(): return (stoej(1, W, H, 1.) * .55 + stoej(2, W, H, 2.2) * .45)[..., None]
@lru_cache(None)
def pensel(): a = stoej(5, W // 2, H, 5); a = cv2.resize(cv2.blur(a, (31, 3)), (W, H)); return (a * .9 + stoej(6, W, H, 60) * .25)[..., None]
def rum(alb, lys, glo=None):
    """farve x lys. Kornet følger lyset, så det ligner tørre penselstrøg"""
    l = lys * (1 + .26 * korn_() + .035 * pensel()); O = alb * np.maximum(l, 0); return O if glo is None else O + glo
def f3(*a): return np.array(a, f32) / 255
def plet(cx, cy, rx, ry, st, p=1.8): x, y = net(); return st / (1 + (((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2) ** (p / 2))
def kegle(cx, cy, v, st, laengde=900, bloed=.16):    # lampens lys nedad: 0 over skærmen
    x, y = net(); d = np.maximum(y - cy, 1); a = np.abs(x - cx) / (d + 34); return st * (1 - ss(v - bloed, v + bloed, a)) * ss(-4, 18, y - cy) * (.35 + .65 * np.exp(-d / laengde))
def silhuet(c, f, varm=(240, 178, 104), kold=(92, 116, 176), d=3.2, krop=(9, 9, 13)):
    """tegn f(c, paint) som sort krop med en tynd varm kant på den ene side og en kold på den anden"""
    for q, (dx, dy) in ((varm, (d, -d * .8)), (kold, (-d * .8, -d * .5))):
        if q: c.save(); c.translate(dx, dy); f(c, lambda w=0: P(q, 1, w)); c.restore()
    f(c, lambda w=0: P(krop, 1, w))
# ---------- byen gennem vinduet ----------
@lru_cache(None)
def byen():
    w, h = 1500, 1000; r = np.random.default_rng(12)
    def s(c):
        c.drawRect(R(0, 0, w, h), Sh(lin_((0, 0), (0, h * .74), [(12, 18, 38), (24, 36, 72), (66, 66, 92), (190, 134, 92), (236, 176, 104)], [0, .45, .74, .93, 1]))); [c.drawOval(R(x - l, y - 9, x + l, y + 9), P((14, 20, 40), .5, sloer=9)) for x, y, l in ((300, 330, 260), (900, 260, 330), (1250, 420, 240), (650, 470, 200))]
        for lag, (f, y0, n, bb, hh) in enumerate((((58, 58, 84), 690, 46, (24, 60), (20, 90)), ((30, 38, 66), 740, 30, (40, 90), (40, 210)), ((13, 19, 38), 800, 20, (60, 130), (40, 250)))):
            x = -20
            while x < w: b, q = r.uniform(*bb), r.uniform(*hh); y = y0 - q; c.drawRect(R(x, y, x + b, h), P(f)); [c.drawRect(R(xx, yy, xx + 5, yy + 8), P((255, 206, 128) if r.random() < .8 else (190, 214, 255), r.uniform(.5, 1))) for xx in np.arange(x + 7, x + b - 8, 12) for yy in np.arange(y + 10, h, 19) if lag and r.random() < .20]; x += b + r.uniform(-4, 6)
    a = flade(s, w, h)[..., :3]; return pust(a, 1.6) + pust(np.clip(a - .55, 0, 1), 12) * .8
def vindue(O, x0, y0, x1, y1, zoom=1., dx=0., st=1.):
    b = byen(); w, h = x1 - x0, y1 - y0; s = max(w / 1500, h / 1000) * zoom; M = np.float32([[s, 0, (w - 1500 * s) / 2 + dx], [0, s, h - 1000 * s + 60]]); g = cv2.warpAffine(b, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); O[y0:y1, x0:x1] = g * st; return O
def lampe(c, x, y, s=1., on=1.):
    c.drawLine(x, -20, x, y - 96 * s, P((30, 28, 30), 1, 5)); c.drawPath(blod([(x - 118 * s, y), (x - 92 * s, y - 46 * s), (x - 34 * s, y - 84 * s), (x - 14 * s, y - 100 * s), (x + 14 * s, y - 100 * s), (x + 34 * s, y - 84 * s), (x + 92 * s, y - 46 * s), (x + 118 * s, y)]), Sh(lin_((x - 118 * s, 0), (x + 118 * s, 0), [(26, 25, 28), (74, 68, 64), (32, 30, 33)])))
def skaer(c, x, y, s=1.): c.drawOval(R(x - 114 * s, y - 15 * s, x + 114 * s, y + 17 * s), P((255, 244, 212))); c.drawOval(R(x - 114 * s, y - 15 * s, x + 114 * s, y + 17 * s), P((255, 226, 160), 1, sloer=22))
# ---------- 1 + 2: væggen med 16 streger, der bliver til 16 takter ----------
LX, LY = 806, 712
def streger(t):
    """de 16: (x0, y0, x1, y1) for hver kridtstreg, og hvor langt den er tegnet"""
    U = []; m = float(ss(S1 + .02, S1 + .42, t))
    for i in range(16):
        g, k = divmod(i, 5); x = 150 + 196 * g; r = np.random.default_rng(i); a = (x + 30 * k + r.uniform(-4, 4), 872 + r.uniform(-8, 8), x + 30 * k + r.uniform(-7, 7), 1024 + r.uniform(-8, 8)) if k < 4 else (x - 22, 1000, x + 118, 890); X = 118 + 56.3 * i; e = abs(np.sin(i * 1.7 + 9.5 * t)) * .55 + .45 * abs(np.sin(i * .83 - 14 * t)); lv = 30 + 118 * e * (.45 + .55 * np.exp(-((i / 15 - ((t - S1) / 1.05)) / .16) ** 2) * 1.2) * float(ss(S1 + .2, S1 + .5, t)); b = (X, 950 - lv, X, 950 + lv); U.append(([p + (q - p) * m for p, q in zip(a, b)], float(np.clip((t - .10 - i * (O_[2] - .02) / 16) / .07, 0, 1))))
    return U, m
def vaeg_(t):
    x, y = net(); fl = 1 + .02 * np.sin(23 * t) * np.sin(7 * t); sv = 7 * np.sin(2 * np.pi * t / 2.4 + .4); a = np.zeros((H, W, 3), f32); lx = LX + sv; U, m = streger(t)
    alb = _vaegalb(); lys = f3(255, 214, 150) * op_(kegle(lx, LY, 1.02, 1.25 * fl, 620, .30) + plet(lx, LY + 90, 210, 190, .95 * fl)) + f3(70, 92, 160) * op_(plet(120, 500, 520, 700, .30)) + f3(26, 28, 40)
    r = op_(np.zeros_like(x)); O = rum(alb, lys)
    def kridt(c):
        for i, (p, k) in enumerate(U):
            if k > 0: c.drawLine(p[0], p[1], p[0] + (p[2] - p[0]) * k, p[1] + (p[3] - p[1]) * k, P((255, 255, 255), 1, 9 + 13 * m))
    M = flade(kridt)[..., 3:]; ru = np.clip(.78 + .5 * korn_() * (1 - .7 * m), 0, 1); f = f3(236, 230, 216) * (1 - m) + f3(255, 190, 96) * m; O = O * (1 - M * ru * .9) + f * M * ru * (.80 + .35 * m)
    if m > 0: O = O + pust(M[..., 0], 20)[..., None] * f3(255, 160, 60) * .75 * m
    def frem(c):
        # bordet med askebæger og notesbog, og sofaryggen helt fremme
        c.drawRect(R(330, 1268, 1100, 1296), Sh(lin_((330, 0), (1080, 0), [(52, 38, 28), (150, 106, 70), (90, 62, 42)]))); c.drawRect(R(330, 1296, 1100, 1308), P((22, 16, 13))); [c.drawRect(R(q, 1300, q + 18, 1700), P((16, 13, 12))) for q in (372, 1010)]
        c.save(); c.translate(560, 1262); c.drawRect(R(-110, -16, 110, 4), P((206, 194, 170))); c.drawRect(R(-110, -5, 110, 4), P((40, 44, 62))); c.drawLine(-60, -22, 72, -30, P((210, 160, 80), 1, 7)); c.restore(); c.drawPath(blod([(790, 1240), (806, 1268), (906, 1268), (922, 1240)], False), P((96, 90, 88))); c.drawRect(R(794, 1238, 920, 1246), P((150, 142, 134))); c.drawLine(880, 1240, 944, 1216, P((236, 226, 206), 1, 9)); c.drawLine(938, 1218, 946, 1215, P((255, 120, 40), 1, 9))
        lampe(c, lx, LY); silhuet(c, lambda q, p: (q.drawPath(blod([(-60, 1980), (-60, 1470), (40, 1408), (330, 1392), (560, 1410), (640, 1470), (660, 1980)]), p()), q.drawPath(blod([(700, 1990), (690, 1500), (760, 1420), (980, 1404), (1140, 1430), (1140, 1990)]), p())), (120, 84, 56), None, 3, (12, 11, 14))
    q = flade(frem); O = O * (1 - q[..., 3:]) + q[..., :3]
    def roeg(c):
        for j in range(26): p = ((t * .42 + j / 26) % 1); c.drawCircle(946 + 50 * np.sin(p * 5 + 1.4 * t) * p, 1212 - 470 * p, 10 + 62 * p, P((226, 206, 178), .14 * (1 - p) * min(1, p * 8), sloer=12 + 16 * p))
    O = oven(O, flade(roeg)); q = flade(lambda c: skaer(c, lx, LY)); return O * (1 - q[..., 3:]) + q[..., :3] * 1.1
@lru_cache(None)
def _vaegalb(): return np.clip(f3(96, 88, 88) * (1 + .07 * pensel() + .07 * stoej(9, W, H, 60)[..., None]), 0, 1)
# ---------- 3: stolen ved vinduet, og skejserne ----------
def mand_stol(l):
    def f(c, p):
        c.save(); c.rotate(-l); c.drawPath(blod([(-96, 60), (-150, -40), (-176, -230), (-150, -330), (-104, -330), (-92, -200), (-60, 20)]), p()); c.drawPath(blod([(-88, 44), (-112, -90), (-104, -218), (-60, -262), (0, -252), (40, -196), (52, -80), (62, 50)]), p()); c.drawPath(blod([(-70, -250), (-60, -300), (0, -306), (10, -244)]), p()); c.drawOval(R(-92, -416, 12, -288), p()); c.drawPath(blod([(-98, -352), (-90, -410), (-40, -434), (10, -414), (18, -372), (66, -366), (70, -356), (14, -352)]), p()); c.restore()
        a = np.radians(-l); ro = lambda x, y: (x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a)); s = ro(-14, -214); al = (96, -128); hd = (176, -206); q = skia.Path(); q.moveTo(*s); q.lineTo(*al); q.lineTo(*hd); c.drawPath(q, p(58)); c.drawCircle(*hd, 30, p()); q = skia.Path(); q.moveTo(-10, 16); q.lineTo(218, -96); q.lineTo(420, -10); c.drawPath(q, p(88)); c.drawPath(blod([(398, 34), (396, -86), (424, -124), (456, -118), (462, -40), (450, 36)]), p()); c.drawRRect(RR(-96, 34, 128, 84, 22), p()); c.drawRect(R(4, 80, 26, 214), p()); c.drawPath(blod([(-120, 236), (14, 200), (150, 236)], False), p(20)); [c.drawCircle(x, 246, 15, p()) for x in (-118, 14, 148)]
    return f
def stol(t):
    u = t - S2; O = np.zeros((H, W, 3), f32); l = 4 + 15 * float(tilbage((t - O_[10] + .14) / .42, 1.3)) - 1.2 * np.sin(5 * t); x, y = net(); alb = _stuealb(); lys = f3(250, 206, 140) * op_(plet(980, 560, 260, 300, .9) + plet(540, 1330, 560, 180, .30)) + f3(60, 78, 134) * op_(plet(540, 1000, 700, 500, .42)) + f3(16, 18, 28); O = rum(alb, lys); O = vindue(O, 150, 610, 930, 1250, 1.05 + .02 * u, -14 * u, .95)
    G = op_(plet(540, 1230, 420, 120, .22, 2.4)); O = O + G * f3(250, 176, 96) * .5
    def f(c):
        for a, b, d, e in ((138, 598, 942, 616), (138, 1244, 942, 1264), (138, 598, 156, 1260), (924, 598, 942, 1260), (532, 600, 548, 1256)): c.drawRect(R(a, b, d, e), P((22, 20, 26))); c.drawLine(a, b, d if d - a > e - b else a, b if d - a > e - b else e, P((150, 112, 78), .8, 2.5))
        for s in (0, 1):
            c.save(); s and (c.translate(W, 0), c.scale(-1, 1))
            for i in range(6): xx = -20 + 40 * i; c.drawPath(sti([(xx, 540), (xx + 41, 540), (xx + 41 - 7 * i, 1360), (xx - 7 * i, 1360)]), Sh(lin_((xx, 0), (xx + 41, 0), [(60, 42, 34), (150, 106, 72) if i > 2 else (104, 74, 54), (52, 38, 32)])))
            c.restore()
        c.drawRect(R(-10, 524, W + 10, 546), Sh(lin_((0, 524), (0, 546), [(120, 88, 62), (36, 26, 22)]))); c.drawRect(R(-10, 1420, W + 10, H + 10), Sh(lin_((0, 1420), (0, H), [(30, 26, 30), (12, 12, 17)]))); c.drawOval(R(120, 1586, 760, 1660), P((0, 0, 0), .6, sloer=18))
        c.drawRect(R(700, 1392, 1100, 1416), Sh(lin_((700, 0), (1080, 0), [(166, 116, 76), (96, 66, 44)]))); c.drawRect(R(700, 1416, 1100, 1430), P((26, 18, 15))); [c.drawRect(R(q, 1430, q + 20, 1660), P((20, 15, 14))) for q in (736, 1050)]
        c.save(); c.translate(330, 1396); silhuet(c, mand_stol(l), d=3.4); c.restore()
    q = flade(f); O = O * (1 - q[..., 3:]) + q[..., :3]
    def penge(c):
        hx_, hy = 330 + 176, 1396 - 206
        for i in range(5): c.save(); c.translate(hx_ + 6, hy - 8); c.rotate(-46 + 19 * i + 2.5 * np.sin(8 * t + i)); seddel.en(c, 0, -52, 132, rot=90, skygge=None); c.restore()
        n = int(np.clip((t - O_[12]) / .115, 0, 11)); 
        for i in range(4 + n): c.save(); c.translate(906 + 3 * np.sin(i * 2.1), 1382 - 9 * i); c.scale(1, .16); seddel.en(c, 0, 0, 216, rot=1.5 * np.sin(i * 1.3), skygge=None); c.restore(); c.drawRect(R(800 + 3 * np.sin(i * 2.1), 1385 - 9 * i, 1012 + 3 * np.sin(i * 2.1), 1391 - 9 * i), P((150, 70, 74), .55))
        for i in range(12):
            k = (t - O_[12] - i * .115 + .12) / .17
            if 0 < k < 1: c.save(); c.translate(hx_ + (906 - hx_) * k, hy - 60 + (1330 - 9 * i - hy + 60) * k - 150 * np.sin(np.pi * k)); c.rotate(-40 + 220 * k); c.scale(1, .35 + .5 * abs(np.cos(5 * k))); seddel.en(c, 0, 0, 180, skygge=None); c.restore()
    q = flade(penge); d = f3(255, 226, 186) * .80; O = O * (1 - q[..., 3:]) + q[..., :3] * d; q = flade(lambda c: (lampe(c, 980, 590, .72), skaer(c, 980, 590, .72))); O = O * (1 - q[..., 3:]) + q[..., :3]; z = 1 + .05 * u + .34 * float(ss(3.5, 4.35, t)); return zoom_(O, 700, 1230, z)
def zoom_(O, cx, cy, z): M = np.array([[1 / z, 0, cx - cx / z], [0, 1 / z, cy - cy / z]]); return cv2.warpAffine(O.astype(f32), M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
@lru_cache(None)
def _stuealb(): return np.clip(f3(92, 82, 88) * (1 + .07 * pensel()), 0, 1)
# ---------- 4: studiet ----------
@lru_cache(None)
def _skum():
    def s(c):
        for j in range(-1, 13):
            for i in range(8):
                x, y, b = 150 * i - 60, 150 * j + 20, 150; v = (i + j) % 2; c.drawRect(R(x, y, x + b, y + b), P((40, 38, 48)))
                for k in range(5): a = 30 * k; c.drawRect(R(x + a, y, x + a + 30, y + b) if v else R(x, y + a, x + b, y + a + 30), Sh(lin_((x + a, y), (x + a + 30, y), [(120, 108, 112), (58, 54, 66), (18, 18, 26)]) if v else lin_((x, y + a), (x, y + a + 30), [(132, 118, 118), (58, 54, 66), (18, 18, 26)])))
                c.drawRect(R(x, y, x + b, y + b), P((8, 8, 12), 1, 4))
    return flade(s)[..., :3]
def studie(t):
    u = t - S3; on = float(ss(O_[18] - .05, O_[18] + .06, t)); gj = float(ss(O_[19] - .02, O_[20] + .10, t)); door = float(ss(4.62, 5.15, t)); x, y = net(); pu = .8 + .2 * abs(np.sin(np.pi * 1.87 * t)); X = -160 + 1500 * door; st = np.exp(-((x + .35 * (y - 960) - X) / 260) ** 2) * .9 * (1 - ss(5.2, 5.6, t)); lys = f3(255, 190, 116) * op_(st + plet(1000, 1320, 380, 460, .30 + .16 * on) + gj * pu * plet(560, 1080, 330, 380, 1.05)) + f3(255, 46, 40) * op_(plet(210, 800, 330, 300, .95 * on)) + f3(58, 76, 140) * op_(plet(0, 1400, 600, 700, .5)) + f3(14, 15, 26); O = rum(_skum(), lys)
    def f(c):
        c.drawRRect(RR(84, 716, 344, 836, 12), P((10, 10, 13))); c.drawRRect(RR(96, 728, 332, 824, 8), Sh(lin_((0, 728), (0, 824), [(255, 92, 76), (226, 24, 28)])) if on > .5 else P((52, 18, 20))); txt(c, 'OPTAGER', 214, 800, 54, (255, 236, 226) if on > .5 else (96, 40, 40), 'barlow-condensed-600')
    q = flade(f); O = O * (1 - q[..., 3:]) + q[..., :3]; O = O + pust(q[..., 3] * on, 60)[..., None] * f3(255, 40, 36) * .55
    if gj > 0:
        def g(c): [c.drawCircle(560, 1100, 210 + 420 * ((t * 1.5 + i / 3) % 1), P((255, 190, 106), .34 * gj * (1 - (t * 1.5 + i / 3) % 1), 5, sloer=2)) for i in range(3)]
        O = oven(O, flade(g))
    def mik(c):
        c.save(); c.translate(560, 1100); c.rotate(1.2 * np.sin(2 * t)); c.scale(1.04 + .05 * u, 1.04 + .05 * u); mx = lambda a, b: Sh(lin_((a, 0), (b, 0), [(12, 12, 15), (64, 62, 68), (150, 138, 128), (52, 50, 56), (18, 18, 22), (236, 178, 104)], [0, .18, .32, .55, .93, 1]))
        c.drawPath(blod([(-20, 420), (-26, 640), (-10, 1000)], False), P((14, 14, 18), 1, 34)); c.drawPath(blod([(-6, 420), (-12, 640), (4, 1000)], False), P((230, 172, 100), .8, 3)); [c.drawLine(sx_ * 178, 60 + dy, sx_ * 96, 130 + dy * .5, P((26, 26, 30), 1, 7)) for sx_ in (-1, 1) for dy in (0, 170)]; c.drawOval(R(-196, 40, 196, 96), P((40, 40, 46), 1, 16)); c.drawOval(R(-196, 220, 196, 276), P((40, 40, 46), 1, 16)); c.drawArc(R(-196, 40, 196, 96), 300, 80, False, P((240, 184, 112), 1, 5)); c.drawArc(R(-196, 220, 196, 276), 300, 80, False, P((240, 184, 112), 1, 5)); [c.drawLine(q * 196, 68, q * 196, 248, P((30, 30, 35), 1, 13)) for q in (-1, 1)]
        c.drawRRect(RR(-104, 20, 104, 420, 34), mx(-104, 104)); c.drawRect(R(-104, 24, 104, 40), P((210, 160, 100), .9)); k = skia.Path(); k.addRRect(skia.RRect.MakeRectXY(R(-112, -300, 112, 30), 100, 100)); c.drawPath(k, mx(-112, 112)); c.save(); c.clipPath(k); [c.drawLine(-400 + 15 * i, -320, -40 + 15 * i, 40, P((0, 0, 0), .55, 3)) for i in range(56)]; [c.drawLine(40 + 15 * i - 400, 40, 400 + 15 * i - 400, -320, P((0, 0, 0), .55, 3)) for i in range(56)]; gj > 0 and c.drawOval(R(-84, -260, 84, 0), P((255, 176, 84), .85 * gj * pu, sloer=34)); c.restore(); c.drawPath(k, P((16, 16, 20), 1, 7)); c.drawArc(R(-112, -300, 112, -100), 285, 80, False, P((248, 196, 126), 1, 5)); c.drawLine(112, -190, 112, -70, P((248, 196, 126), 1, 5)); c.drawRect(R(-114, -148, 114, -132), P((130, 120, 114))); c.drawCircle(0, 130, 24, P((190, 150, 96))); c.drawCircle(0, 130, 24, P((30, 28, 30), 1, 4))
        c.drawPath(blod([(-190, 420), (-330, 300), (-330, 60), (-270, -60)], False), P((20, 20, 25), 1, 13)); c.drawCircle(-250, -140, 142, P((10, 10, 14), .42)); c.drawCircle(-250, -140, 142, P((28, 28, 34), 1, 15)); c.drawArc(R(-392, -282, -108, 2), 280, 110, False, P((240, 184, 112), .9, 4)); c.restore()
    q = flade(mik); O = O * (1 - q[..., 3:]) + q[..., :3] * (.62 + .30 * float(max(st.max(), gj)) + .1 * on)
    if gj > 0:
        r = np.random.default_rng(3)
        def gn(c):
            for i in range(80): p = (t * r.uniform(.6, 1.4) + r.random()) % 1; a = r.uniform(-np.pi, 0); d = 120 + 560 * p; X, Y = 560 + d * np.cos(a) * .8 + 30 * np.sin(6 * p + i), 1050 + d * np.sin(a) * .9; q = r.uniform(2, 5.5) * (1 - p * .6); c.drawCircle(X, Y, q * 3, P((255, 140, 40), .30 * gj * (1 - p), sloer=6)); c.drawCircle(X, Y, q, P((255, 214, 140), gj * (1 - p) ** .6))
        O = oven(O, flade(gn))
    return O
# ---------- 5: tasken i gangen og slangen, der må blive hjemme ----------
def tasken(t):
    u = t - S4; x, y = net(); lk = float(ss(O_[24] - .30, O_[24] + .05, t)); sl = float(np.clip((t - 7.60) / 1.08, 0, 1)); al = _gang(); lys = f3(255, 206, 138) * op_(plet(560, 900, 330, 420, 1.0) + plet(560, 1480, 640, 210, .60)) + f3(56, 74, 138) * op_(plet(100, 700, 420, 700, .5)) + f3(15, 17, 27); O = rum(al, lys)
    def bag(c):
        c.drawOval(R(150, 1470, 960, 1560), P((0, 0, 0), .75, sloer=20)); lu = 1 - lk
        c.drawPath(blod([(300, 1180), (330, 960), (440, 890), (650, 890), (760, 960), (790, 1180)], False), P((18, 18, 23), 1, 30)); c.drawPath(blod([(306, 1176), (336, 960), (444, 886), (654, 886), (766, 958)], False), P((236, 180, 110), .8, 3))
        if lu > .02:                                  # tingene, der er pakket, stikker op, til lynlåsen er lukket
            c.save(); c.translate(0, 120 * lk); c.save(); c.translate(400, 1070); c.rotate(-12); c.drawRRect(RR(-74, -120, 74, 100, 9), P((106, 26, 34))); c.drawRRect(RR(-74, -120, 74, 100, 9), P((180, 90, 80), 1, 3)); txt(c, 'DANMARK', 0, -74, 27, (222, 178, 92), 'barlow-condensed-600'); c.drawCircle(0, -20, 30, P((222, 178, 92), 1, 4)); txt(c, 'PAS', 0, 56, 34, (222, 178, 92), 'barlow-condensed-600'); c.restore()
            for i, (xx, yy, rr) in enumerate(((560, 1040, 5), (590, 1056, 12), (536, 1062, -7))): c.save(); c.translate(xx, yy); c.rotate(rr - 90); seddel.en(c, 0, 0, 230, skygge=(5, 7, 8, .5)); c.restore()
            c.drawArc(R(620, 930, 800, 1180), 180, 180, False, P((30, 30, 36), 1, 26)); c.drawArc(R(616, 924, 804, 1180), 190, 160, False, P((210, 166, 110), .8, 4)); [c.drawRRect(RR(q - 32, 1030, q + 32, 1130, 26), P((20, 20, 25))) for q in (630, 790)]; c.restore()
        k = blod([(170, 1500), (150, 1330), (196, 1180), (300, 1130), (540, 1118 - 26 * lk), (790, 1130), (892, 1180), (940, 1330), (920, 1500), (540, 1522)]); c.drawPath(k, Sh(lin_((150, 1120), (760, 1530), [(72, 62, 60), (34, 32, 38), (14, 14, 19)]))); c.save(); c.clipPath(k); [c.drawPath(blod([(qx, 1130), (qx + 34 * np.sin(qx), 1320), (qx + 10, 1520)], False), P((0, 0, 0), .35, 16, sloer=9)) for qx in (250, 390, 700, 850)]; c.drawPath(blod([(200, 1190), (540, 1150), (890, 1190)], False), P((250, 200, 130), .20, 34, sloer=16)); [c.drawRect(R(q, 1100, q + 34, 1540), P((12, 12, 16))) for q in (296, 760)]; [c.drawLine(q + 34, 1120, q + 34, 1530, P((200, 150, 96), .5, 2.5)) for q in (296, 760)]; c.restore(); c.drawPath(k, P((232, 176, 108), .55, 3))
        X = 250 + 590 * lk; z = lambda q: 1150 - 22 * np.sin(np.pi * (q - 230) / 620); lk < .98 and c.drawPath(blod([(X, z(X)), ((X + 850) / 2, z((X + 850) / 2) - 46 * lu), (850, z(850)), ((X + 850) / 2, z((X + 850) / 2) + 26 * lu)]), P((5, 5, 8))); [c.drawRect(R(q - 3, z(q) - 5, q + 3, z(q) + 5), P((222, 184, 128))) for q in np.arange(240, X, 11)]; c.save(); c.translate(X, z(X)); c.rotate(40 * np.sin(18 * t) * (1 - lk)); c.drawRRect(RR(-9, -4, 9, 40, 6), P((236, 190, 120))); c.restore()
        c.save(); c.translate(540, 1370); c.drawRRect(RR(-92, -44, 92, 44, 6), P((206, 196, 174))); txt(c, 'LARRY', 0, 20, 58, (26, 26, 32), 'anton'); c.restore()
    q = flade(bag); O = O * (1 - q[..., 3:]) + q[..., :3] * (.92 + .10 * (1 - op_(ss(300, 1000, x)))) * f3(255, 240, 220)
    if sl > 0:                                        # slangen kommer frem bag tasken og bliver sendt ud af billedet
        s0 = 1580 * sl ** .92
        def krop(q): X = 1010 - 0 * q; d = q; X = 850 - 900 * (d / 900); return X, 1552 + 30 * np.sin(d / 82) + 16 * np.sin(d / 240)
        pk = [krop(s0 - 640 + 640 * i / 60) for i in range(61)]
        def sn(c):
            for (off, f, w0) in (((6, 16), (0, 0, 0), 0), ((0, 0), (44, 66, 42), 0), ((0, -5), (112, 138, 72), -20)):
                for i in range(60): p = i / 60; w = (12 + 46 * np.sin(np.pi * min(1, p * 1.08 + .10)) ** .7) + w0; w > 2 and c.drawLine(pk[i][0] + off[0], pk[i][1] + off[1], pk[i + 1][0] + off[0], pk[i + 1][1] + off[1], P(f, 1 if f != (0, 0, 0) else .5, w, sloer=0 if f != (0, 0, 0) else 9))
            for i in range(2, 56, 3): (a, b), (g, h) = pk[i], pk[i + 1]; v = np.arctan2(h - b, g - a); w = 13 * np.sin(np.pi * i / 60) ** .6; c.save(); c.translate(a, b - 3); c.rotate(np.degrees(v)); c.drawPath(sti([(-13, 0), (0, -w), (13, 0), (0, w)]), P((28, 40, 26))); c.restore()
            (a, b), (g, h) = pk[-3], pk[-1]; v = np.degrees(np.arctan2(h - b, g - a)); c.save(); c.translate(g, h); c.rotate(v); tu = abs(np.sin(17 * t)); c.drawPath(blod([(52, 0), (52 + 40 * tu, -2), (52 + 58 * tu, -12)], False), P((214, 40, 44), 1, 5)); c.drawPath(blod([(52 + 40 * tu, -2), (52 + 58 * tu, 10)], False), P((214, 40, 44), 1, 5)); c.drawPath(blod([(-26, -26), (16, -36), (50, -16), (58, 0), (50, 16), (16, 36), (-26, 26)]), P((70, 98, 56))); c.drawPath(blod([(-20, -18), (16, -28), (46, -12)], False), P((160, 180, 100), .9, 5)); c.drawOval(R(18, -25, 34, -13), P((250, 206, 70))); c.drawOval(R(18, 13, 34, 25), P((250, 206, 70))); c.drawOval(R(24, -25, 28, -13), P(SO)); c.drawOval(R(24, 13, 28, 25), P(SO)); c.restore()
        q = flade(sn); O = O * (1 - q[..., 3:]) + q[..., :3] * f3(250, 226, 190)
    return zoom_(O, 540, 1240, 1 + .035 * u)
@lru_cache(None)
def _gang():
    def s(c):
        c.drawRect(R(0, 0, W, 1420), P((98, 88, 92))); c.drawRect(R(0, 1400, W, 1424), P((150, 128, 112))); c.drawRect(R(0, 1424, W, H), P((92, 70, 56))); [c.drawLine(540 + (q - 540) * .72, 1424, 540 + (q - 540) * 1.6, H, P((40, 28, 24), 1, 5)) for q in range(-400, 1500, 130)]
        c.drawRect(R(300, 560, 800, 1424), P((58, 48, 48))); c.drawRect(R(318, 578, 782, 1424), P((126, 100, 84))); [c.drawRRect(RR(a, b, a + 180, b + d, 6), P((92, 70, 60), 1, 9)) for a in (356, 564) for b, d in ((620, 300), (970, 380))]; c.drawCircle(744, 1010, 17, P((250, 206, 130))); c.drawRRect(RR(500, 640, 600, 676, 5), P((190, 160, 110))); txt(c, 'LARRY', 550, 670, 28, (40, 30, 24), 'barlow-condensed-600')
    return np.clip(flade(s)[..., :3] * (1 + .07 * pensel()), 0, 1)
SC = [(0, vaeg_), (S2, stol), (S3, studie), (S4, tasken)]; KA = [(S2, 1, 0, .15), (S3, 1, 0, .15), (S4, 0, -1, .15), (T, -1, 0, .16)]
def billede(n):
    t = n / 30; i = max(j for j in range(4) if t >= SC[j][0] - 1e-6); O = SC[i][1](t); s = 0
    for tc, dx, dy, d in KA:
        for o in (0, -T):
            u = (t - tc - o) / d
            if -1 < u < 1:
                q = .5 * abs(u + 1) ** 3 if u < 0 else .5 * abs(1 - u) ** 3 * -1; f = 1.5 * (1 - abs(u)) ** 2 / 30 / d; O = cv2.warpAffine(O.astype(f32), np.float32([[1, 0, -dx * q * W * .8], [0, 1, -dy * q * H * .5]]), (W, H), borderMode=cv2.BORDER_REFLECT); k = int(min(380, f * (W if dx else H * .6))) | 1; O = cv2.blur(O, (k, 1) if dx else (1, k)); O = O * (1 - .35 * (1 - abs(u)))
    O = O + pust(np.clip(O - .55, 0, 1), 24) * .5; O = O * f3(255, 252, 246)
    if t > S4: a = .60 * float(ss(S4 + .1, S4 + .5, t) * (1 - ss(T - .3, T - .02, t))); y = np.arange(H, dtype=f32)[:, None, None]; O = O * (1 - a * ss(1640, 1720, y))
    def top(c):
        for o, k, u in TX.nu(t):
            a = k * (1 - u); st = o['h'] / CAP; F = skrift(st); z = 1 + .12 * (1 - ud(k)); c.save(); c.translate(o['x'] + o['b'] / 2, o['y'] - o['h'] / 2); c.scale(z, z); c.translate(-o['x'] - o['b'] / 2, -o['y'] + o['h'] / 2); c.drawString(o['s'], o['x'] + 3, o['y'] + 7, F, P((0, 0, 0), .8 * a, sloer=9))
            if o.get('gl'): c.drawString(o['s'], o['x'], o['y'], F, P((255, 160, 60), .55 * a, sloer=22)); p = Sh(lin_((0, o['y'] - o['h']), (0, o['y']), [(255, 232, 190), (250, 190, 104)])); p.setAlphaf(a); c.drawString(o['s'], o['x'], o['y'], F, p)
            else: c.drawString(o['s'], o['x'], o['y'], F, P(HV, a))
            c.restore()
        note(c, t, 'POV: du vælger studiet\ni stedet for gaden', 'Larry – 16', y=1500, til=3.6, bund=(40, 38, 48)); vand(c, 1888, HV, .30); slut(c, t, S4 + .22, 300, 1716, HV, (255, 78, 66), .24, .82, t1=T - .18) if 0 else sl_(c, t)
    O = oven(O, flade(top)); return ud8(korn(vig(O, .34, .5, .5, .5), n, .024))[..., ::-1]
def sl_(c, t): slut(c, t, S4 + .22, 300, 1690, HV, (255, 78, 66), .24, .80, t1=T - .18)
if __name__ == '__main__': koer(billede, N)

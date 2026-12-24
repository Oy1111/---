"""4 TANKEN (efter Jamaika - Blændet af Penge): én benzinstander om natten. Kameraet kører mellem skiltet med rapperen, displayet, hylden, hanen og bilen ved siden af, og hvert ord sker på en af dem. Nik & Jay - Hot"""
from f16 import *
import bil, skilte
ORD, N, T = laes('r04'); V = os.environ.get('FOTO', ROD + '../v') + '/yt_nikjay/'; O_ = [w[1] for w in ORD]; CR = (246, 240, 226); GU = (255, 220, 172); OR = (255, 140, 40); TE = (38, 150, 128)
TX = Fraser(ORD, [(['21 ÅR,', '*DRENGESIND*'], 1.72), (['BRÆNDER', '*BENZIN* *AF*'], 3.05), (['PÅ H.C.', '*ANDERSENS* *BOULEVARD*'], 5.2), (['EN PIGE SPØRGER', 'OM ET', '*LIFT,*'], 6.40), (['HEY, DET ER', '*COOL* MED MIG'], 7.44), (['VI HAR SÆDET', '*TILBAGE*'], 8.56), (['VINDUET', '*NED*'], 9.38), (['VOLUMEN', '*OP*'], 10.24), (['SOMMERLUFTEN', '*IND*'], T + .3)], y=250, cap=(92, 156), max=900, luft=46, farver=dict(n=CR, k=GU, i=CR), mellem=.28)
for F in TX.F: F[0][0]['s'] = F[0][0]['s']
# ---------- verden: x -1300..1700, y -100..2900 ----------
X0, Y0, WW, WH, Q = -1300, -100, 3000, 3000, 1.3
MET = [(20, 24, 32), (44, 50, 62), (31, 36, 46), (24, 28, 36)]
def lag(tegn):
    I = flade(lambda c: (c.scale(Q, Q), c.translate(-X0, -Y0), tegn(c)), int(WW * Q), int(WH * Q)); h, w = I.shape[:2]; n = 1 + (cv2.resize(stoej(3, w // 2, h // 2, .9), (w, h)) * .055 + cv2.resize(stoej(5, w // 8, h // 8, 5), (w, h)) * .05)[..., None]; I[..., :3] *= n; return ud8(I)
def metal(x0, y0, x1, y1, lys=0): f = [tuple(int(q + lys) for q in z) for z in MET]; return Sh(lin_((x0, 0), (x1, 0), [f[0], f[1], f[2], f[3], f[2], f[0]], [0, .08, .3, .62, .9, 1]))
@lru_cache(None)
def bag():
    def t(c):
        c.drawPaint(Sh(lin_((0, 0), (0, 1500), [(8, 10, 16), (12, 15, 24), (22, 27, 42), (34, 38, 56)], [0, .35, .75, 1]))); r = np.random.default_rng(2)
        c.drawPath(blod([(-1400, 1330), (-900, 1250), (-400, 1300), (100, 1240), (700, 1290), (1200, 1230), (1800, 1300), (1800, 1600), (-1400, 1600)]), P((13, 15, 22)))
        for _ in range(60): x, y = r.uniform(-1300, 1700), r.uniform(1290, 1400); c.drawCircle(x, y, r.uniform(3, 6), P((255, 190, 110), r.uniform(.4, .9))); c.drawCircle(x, y, 18, P((255, 160, 70), .25, sloer=10))
        c.drawRect(R(-1300, 1420, 1700, 2900), Sh(lin_((0, 1420), (0, 2900), [(26, 29, 38), (17, 19, 25), (10, 11, 15)], [0, .3, 1])))
        for _ in range(26): x, y = r.uniform(-1300, 1700), r.uniform(1440, 1900); c.drawOval(R(x - 200, y - 6, x + 200, y + 6), P((120, 134, 168), .12, sloer=12))
        x0, x1 = -430, 235; c.drawRect(R(x0, 860, x1, 1440), P((58, 44, 28))); c.drawRect(R(x0, 880, x1, 1430), Sh(lin_((0, 880), (0, 1430), [(255, 214, 140), (246, 184, 104), (190, 126, 62)])))      # kiosken
        for y in range(960, 1430, 96):
            c.drawRect(R(x0, y, x1, y + 9), P((118, 76, 36)))
            for x in range(x0 + 8, x1 - 10, 21): h = r.uniform(34, 66); f = ((150, 74, 38), (214, 120, 48), (90, 104, 78), (236, 196, 130), (120, 52, 40), (70, 84, 104))[r.integers(0, 6)]; c.drawRect(R(x, y - h, x + 15, y), P(f)); c.drawRect(R(x + 2, y - h * .6, x + 13, y - h * .32), P((255, 236, 200), .5))
        for x in (x0, x0 + 222, x0 + 444, x1 - 10): c.drawRect(R(x, 860, x + 12, 1440), P((34, 30, 28)))
        c.drawRect(R(-1300, 500, 1700, 700), P((150, 156, 166))); c.drawRect(R(-1300, 500, 1700, 540), P((196, 202, 210))); c.drawRect(R(-1300, 580, 1700, 618), P(TE)); c.drawRect(R(-1300, 688, 1700, 712), P((60, 66, 78)))       # taget
        for x in range(-1200, 1700, 560):
            q = sti([(x, 300), (x + 330, 300), (x + 280, 372), (x + 40, 372)]); c.drawPath(q, P((226, 234, 246), .6, sloer=44)); c.drawPath(q, P((232, 238, 246)))
        for x in (-700, 1330): c.drawRect(R(x, 712, x + 90, 2500), Sh(lin_((x, 0), (x + 90, 0), [(30, 34, 44), (92, 98, 112), (40, 44, 56)])))
        c.drawPath(sti([(-200, 2560), (1280, 2560), (1500, 2900), (-420, 2900)]), P((66, 70, 80))); c.drawRect(R(-200, 2556, 1280, 2572), P((120, 126, 138))); [c.drawPath(sti([(1130 + i * 60, 2600), (1160 + i * 60, 2600), (1190 + i * 60, 2680), (1160 + i * 60, 2680)]), P((236, 184, 40))) for i in range(3)]
    I = lag(t); return I
@lru_cache(None)
def stander():
    G = cv2.cvtColor(cv2.imread(V + 'hot_3.jpg'), cv2.COLOR_BGR2GRAY); q, s = G.shape[0] / 360, G.shape[1] / 640; G = G[int(52 * q):int(300 * q), int(150 * s):int(462 * s)].astype(f32) / 255; G = cv2.resize(G, (770, 834), interpolation=cv2.INTER_CUBIC); lo, hi = np.percentile(G, (2, 99.4)); G = np.clip((G - lo) / (hi - lo), 0, 1) ** 1.25; G = np.clip(G + .5 * (G - pust(G, 4)), 0, 1) * .74 + .045; G = G + stoej(8, 770, 834, .9) * .03
    fo = til_skia(np.clip(np.dstack([G * .98, G, G * 1.03, np.ones_like(G)]), 0, 1) * 255)
    def t(c):
        c.drawRect(R(60, 236, 960, 2700), P((0, 0, 0), .55, sloer=46)); c.drawRect(R(100, 255, 920, 1112), Sh(lin_((100, 255), (920, 1112), [(188, 194, 204), (126, 132, 144), (170, 176, 188), (98, 104, 116)], [0, .3, .6, 1]))); c.drawRect(R(120, 275, 900, 1092), P((22, 24, 30))); c.drawImageRect(fo, R(128, 283, 892, 1084), skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.drawPath(sti([(128, 283), (520, 283), (250, 1084), (128, 1084)]), P((210, 224, 250), .055))
        c.drawRect(R(80, 1132, 940, 1740), metal(80, 0, 940, 0)); c.drawRect(R(80, 1132, 940, 1140), P((150, 158, 172))); c.drawRRect(RR(212, 1150, 812, 1590, 14), P((92, 100, 114))); c.drawRRect(RR(228, 1166, 796, 1574, 8), Sh(lin_((0, 1166), (0, 1574), [(10, 13, 20), (20, 25, 36)]))); [c.drawLine(250, y, 774, y, P((60, 68, 84), .7, 3)) for y in (1322, 1450)]
        c.drawPath(sti([(80, 1700), (940, 1700), (962, 1778), (58, 1778)]), Sh(lin_((0, 1700), (0, 1778), [(116, 124, 138), (176, 184, 198)]))); c.drawRect(R(58, 1778, 962, 1806), P((66, 72, 84))); c.drawRect(R(84, 1806, 936, 2600), metal(84, 0, 936, 0, 2)); c.drawRect(R(120, 1836, 900, 2570), P((10, 12, 17), 1, 5)); c.drawRect(R(125, 1841, 905, 2575), P((78, 84, 98), .6, 3))
        c.drawRRect(RR(136, 1850, 312, 1906, 8), P((24, 132, 66))); txt(c, 'Blyfri 95', 200, 1888, 26, (255, 255, 255), 'inter-600'); c.drawCircle(284, 1878, 20, P((255, 255, 255))); txt(c, 'E10', 284, 1884, 16, (16, 16, 16), 'inter-900')
        c.drawRRect(RR(700, 1850, 872, 1906, 8), P((14, 15, 18))); txt(c, 'Diesel', 758, 1890, 32, (255, 255, 255), 'inter-600'); c.drawRect(R(824, 1860, 860, 1896), P((244, 244, 244))); txt(c, 'B7', 842, 1886, 20, (16, 16, 16), 'inter-900')
        for x in (200, 800): c.drawOval(R(x - 40, 1990, x + 40, 2016), P((8, 9, 13)))
        c.drawRRect(RR(300, 2120, 560, 2262, 8), P((236, 236, 232))); c.drawCircle(366, 2190, 46, P((255, 255, 255))); c.drawRect(R(334, 2184, 398, 2196), P((20, 20, 20))); c.drawCircle(366, 2190, 44, P((206, 30, 34), 1, 11)); c.drawLine(336, 2160, 396, 2220, P((206, 30, 34), 1, 10)); txt(c, 'SLUK', 430, 2180, 32, (20, 20, 20), 'inter-900', just='v'); txt(c, 'MOTOREN', 430, 2212, 24, (20, 20, 20), 'inter-900', just='v')
        [c.drawRect(R(180, y, 500, y + 11), P((9, 10, 14))) or c.drawRect(R(180, y + 11, 500, y + 14), P((84, 90, 104), .7)) for y in range(2360, 2540, 27)]
    return lag(t)
@lru_cache(None)
def slange():
    def t(c):
        q = blod([(930, 1610), (1080, 1690), (1150, 1960), (1140, 2330), (1060, 2500), (960, 2400), (940, 2180), (925, 2040)], False); c.drawPath(q, P((0, 0, 0), .5, 44, sloer=14)); c.drawPath(q, P((14, 15, 20), 1, 34)); c.drawPath(q, P((74, 80, 94), .8, 6)); c.save(); c.translate(880, 1985); c.rotate(-32)
        c.drawRRect(RR(-66, -34, 90, 26, 16), P((22, 24, 31))); c.drawRRect(RR(-62, -32, 86, -12, 9), P((88, 94, 108))); c.drawPath(blod([(-60, -10), (-130, 6), (-196, 58), (-182, 70), (-120, 26), (-56, 18)]), Sh(lin_((0, -10), (0, 60), [(196, 202, 212), (108, 114, 126)]))); c.drawPath(blod([(-30, 24), (-20, 92), (60, 98), (84, 24)], False), P((150, 156, 168), 1, 13)); c.drawPath(blod([(4, 20), (10, 60), (34, 74)], False), P((64, 68, 80), 1, 12)); c.restore()
    return lag(t)
# ---------- kamera: (start, midte x, midte y, zoom, drejning, drift i zoom pr. sek.) ----------
SK = [(0., 510, 1100, .98, 0., .012), (1.80, 560, 1330, .60, 0., -.006), (3.06, 150, 1080, .74, 0., .012), (5.24, 830, 2170, 1.12, -2., .03), (7.50, -560, 1700, .92, -9., .0), (8.60, -560, 1700, 1.0, 0., .02), (9.43, 515, 1510, 1.42, 0., .05), (10.30, 510, 1100, .98, 0., .012)]
def pose(i, t):
    if i == len(SK) - 1: i, t = 0, t - T
    a, x, y, z, r, d = SK[i]; u = t - a; return np.array((x + 4 * np.sin(2.1 * u), y, z * (1 + d * u), r))
def kam(t):
    i = max(j for j in range(len(SK)) if t >= SK[j][0] - 1e-6 or j == 0); p = pose(i, t)
    if i + 1 < len(SK) and t > SK[i + 1][0] - .13: k = ss(SK[i + 1][0] - .13, SK[i + 1][0] + .17, t); p = p * (1 - k) + pose(i + 1, t) * k
    elif i and t < SK[i][0] + .17: k = ss(SK[i][0] - .13, SK[i][0] + .17, t); p = pose(i - 1, t) * (1 - k) + p * k
    return p
def mat(p, par=1., lift=0.):
    x, y, z, r = p; x = 510 + (x - 510) * par; y = 1100 + (y - 1100) * par; z = 1 + (z - 1) * (.35 + .65 * par); M = skia.Matrix(); M.setTranslate(-x, -y); M.postScale(z, z); M.postRotate(r); M.postTranslate(540, 960); return M
def warp(I, M): a = np.array([[M.getScaleX(), M.getSkewX(), M.getTranslateX()], [M.getSkewY(), M.getScaleY(), M.getTranslateY()]], np.float64); b = a.copy(); b[:, :2] /= Q; b[:, 2] = a[:, 2] + a[:, 0] * X0 + a[:, 1] * Y0; s = np.hypot(b[0, 0], b[1, 0]); return cv2.warpAffine(I, b, (W, H), flags=cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if I is bag() else cv2.BORDER_CONSTANT).astype(f32) / 255
SEG = lambda st: skrift(st, 'dseg7')
def tal(c, s, x, y, st, f, a=1.):
    F = SEG(st); q = F.measureText('8'); s = s.rjust(7) if ',' in s else s.rjust(6); X = x
    for z in reversed(s):
        if z == ',': c.drawPath(sti([(X - 4, y - st * .10), (X + 8, y - st * .10), (X - 2, y + st * .14), (X - 10, y + st * .14)]), P(f, a)); continue
        X -= q; c.drawString('8', X, y, F, P((90, 110, 150), .13 * a)); z != ' ' and (c.drawString(z, X, y, F, P(f, .55 * a, sloer=16)), c.drawString(z, X, y, F, P(f, a)))
def display(c, t):
    if t < .10 or t > 11.42: kr = 0.
    elif t < 1.86: kr = 21 * float(ud((t - .12) / .28))
    else: kr = 21 + 966 * float(ss(1.86, 5.3, t))
    if 9.35 < t < 11.42:
        v = 6 + 24 * float(ss(9.5, 10.12, t)); b = abs(np.sin(np.pi * 2.083 * t)); txt(c, 'VOL', 252, 1290, 74, (170, 196, 240), 'inter-900', just='v'); tal(c, f'{int(v):d}', 770, 1300, 108, (236, 244, 255)); r = np.random.default_rng(int(t * 15))
        for i in range(18):
            h = int(np.clip((4 + 6 * abs(np.sin(i * 1.3 + 9 * t)) * r.uniform(.6, 1.2)) * v / 30 * (.7 + .5 * b), 1, 11))
            for j in range(h): c.drawRect(R(252 + i * 29, 1552 - j * 20, 274 + i * 29, 1566 - j * 20), P(((90, 220, 160), (255, 200, 90), (255, 90, 60))[0 if j < 6 else 1 if j < 9 else 2]))
        return
    f = lambda v: f'{v:.2f}'.replace('.', ','); tal(c, f(kr), 660, 1296, 96, (238, 245, 255)); tal(c, f(kr / 13.79), 660, 1424, 74, (238, 245, 255)); tal(c, '13,79', 660, 1540, 58, (238, 245, 255)); [txt(c, a, 684, y, s, (188, 200, 222), 'inter-600', just='v') for a, y, s in (('KR', 1296, 38), ('LITER', 1424, 30), ('KR/LITER', 1540, 22))]
@lru_cache(None)
def skilt(): return skilte.gadeskilt('H. C. Andersens Boulevard')
@lru_cache(None)
def solb():
    def t(c): [c.drawRRect(RR(210 + s * 180 - 150, 60, 210 + s * 180 + 150, 220, 62), P((14, 14, 18))) or c.drawPath(sti([(210 + s * 180 - 110, 76), (210 + s * 180 - 20, 76), (210 + s * 180 - 80, 200), (210 + s * 180 - 128, 170)]), P((150, 180, 230), .42)) or c.drawRRect(RR(210 + s * 180 - 150, 60, 210 + s * 180 + 150, 220, 62), P((206, 164, 84), 1, 9)) for s in (0, 2)]; c.drawPath(blod([(350, 110), (390, 84), (430, 110)], False), P((206, 164, 84), 1, 13))
    return til_skia(flade(t, 780, 280) * 255, True)
def pap(c, t):
    """papskiltet, som pigen har hængt på hanen"""
    u = t - 5.30; g = 1 if u < 0 else 0; sv = 9 * np.exp(-1.2 * max(u, 0)) * np.sin(6.5 * u) if u > 0 else 0; k = tilbage(u / .26, .8) if u > 0 else 0
    if u <= 0 or t > 9.3: return
    c.save(); c.translate(850, 2010); c.rotate(sv - 3); c.translate(0, -700 * (1 - k)); [c.drawLine(0, 0, s * 210, 170, P((14, 12, 12), 1, 7)) for s in (-1, 1)]; q = sti([(-300, 172), (296, 160), (306, 520), (120, 528), (-306, 536), (-292, 360)]); c.save(); c.translate(16, 26); c.drawPath(q, P((0, 0, 0), .6, sloer=20)); c.restore(); c.drawPath(q, Sh(lin_((-300, 160), (300, 540), [(190, 142, 90), (164, 118, 70), (142, 100, 58)]))); [c.drawLine(-296, y, 300, y - 4, P((104, 70, 38), .28, 3)) for y in range(196, 530, 26)]
    l = t - 6.16; txt(c, 'LIFT?', -10, 420, 196, (24, 18, 16), 'permanent-marker-400'); 
    for s, x in ((1, 214), (.8, -236)): lp = blod([(x - 46 * s, 470), (x - 20 * s, 452), (x, 460), (x + 20 * s, 452), (x + 46 * s, 470), (x + 18 * s, 492), (x - 18 * s, 492)]); c.drawPath(lp, P((196, 24, 44), .9)); c.drawPath(blod([(x - 38 * s, 471), (x, 467), (x + 38 * s, 471)], False), P((150, 108, 64), 1, 5))
    l = t - O_[19] + .10
    if l > 0: b = ud(l / .16); saet(c, solb(), 0, 300 - 620 * (1 - b), 560, -6 + 30 * (1 - b), 1.)
    c.restore()
def vindue(c, t, glas=True):
    """bilen, der holder ved siden af standeren: sædet lægges ned, og ruden ruller ned"""
    LK = [(96, 20, 26), (150, 34, 38), (72, 12, 18), (38, 8, 12)]; c.drawRect(R(-1350, 2380, 90, 2520), P((0, 0, 0), .7, sloer=40)); kr = blod([(-1420, 1960), (-1290, 1900), (-1130, 1560), (-980, 1395), (-560, 1350), (-160, 1395), (-20, 1580), (70, 1900), (90, 2100), (80, 2400), (-1420, 2400)]); c.drawPath(kr, Sh(lin_((0, 1350), (0, 2400), LK, [0, .5, .72, 1])))
    ru = blod([(-1090, 1850), (-1040, 1640), (-930, 1470), (-560, 1420), (-190, 1458), (-80, 1620), (-40, 1850), (-560, 1862)]); c.save(); c.clipPath(ru, True); c.drawPaint(Sh(lin_((0, 1400), (0, 1880), [(16, 18, 28), (44, 34, 38)]))); c.drawCircle(-260, 1560, 330, P((255, 170, 90), .34, sloer=90)); c.drawCircle(-900, 1600, 220, P((90, 130, 220), .3, sloer=80)); v = 6 + 30 * float(tilbage((t - O_[23] + .06) / .30, .9))
    for dx, f in ((230, (26, 24, 32)), (0, (12, 12, 17))):
        c.save(); c.translate(-560 + dx, 1960); c.scale(-1, 1); c.rotate(-v); c.drawPath(blod([(-90, 30), (-120, -190), (-104, -300), (-60, -330), (60, -326), (92, -290), (100, -120), (90, 30)]), P(f)); c.drawRRect(RR(-66, -440, 62, -326, 36), P(f)); c.drawPath(blod([(-90, 30), (-120, -190), (-104, -300), (-60, -330)], False), P((255, 176, 104), .8, 5)); c.drawCircle(76, -392, 74, P(f)); c.drawPath(blod([(60, -470), (134, -452), (196, -440), (194, -424), (130, -424)]), P(f)); c.drawPath(blod([(10, -440), (60, -474), (130, -456)], False), P((255, 176, 104), .9, 5)); c.drawPath(blod([(60, -320), (150, -270), (190, -120), (150, 40), (60, 40)]), P(f)); c.restore()
    c.drawPath(blod([(-1000, 1880), (-960, 1760), (-900, 1720), (-850, 1880)], False), P((8, 8, 12), 1, 26)); g = 470 * float(ss(8.66, 9.16, t)); c.save(); c.translate(0, g); c.drawRect(R(-1200, 1380, 0, 1900), P((120, 150, 190), .16)); [c.drawPath(sti([(x, 1380), (x + w, 1380), (x + w - 260, 1900), (x - 260, 1900)]), P((226, 238, 255), .13)) for x, w in ((-560, 130), (-370, 40), (-830, 30))]; c.drawLine(-1200, 1398 + 26, 0, 1398 + 26, P((235, 244, 255), .8 if g > 4 else 0, 7)); c.restore(); c.restore()
    c.drawPath(ru, P((8, 8, 11), 1, 22)); c.drawPath(ru, P((190, 196, 208), .6, 5)); c.drawPath(blod([(-1130, 1580), (-980, 1400), (-560, 1355), (-170, 1400), (-30, 1580)], False), P((255, 196, 170), .55, 8)); c.drawPath(blod([(-1400, 1990), (-700, 1955), (80, 1985)], False), P((255, 150, 130), .4, 9)); c.drawPath(blod([(-1090, 1880), (-1080, 2200), (-1040, 2400)], False), P((24, 5, 8), 1, 6)); c.drawPath(blod([(-20, 1890), (0, 2150), (-10, 2400)], False), P((24, 5, 8), 1, 6)); c.drawRRect(RR(-250, 2050, -90, 2086, 18), P((30, 6, 10))); c.drawRRect(RR(-246, 2044, -94, 2070, 13), P((190, 70, 66)))
    c.drawPath(blod([(-1110, 1860), (-1190, 1800), (-1290, 1790), (-1310, 1870), (-1240, 1910), (-1120, 1900)]), P((60, 12, 17))); c.drawPath(blod([(-1190, 1800), (-1290, 1790), (-1310, 1870)], False), P((235, 130, 110), .7, 6))
def ting(c, t):
    display(c, t); im = skilt()
    k = tilbage((t - O_[7] + .16) / .26, 1.) if 3 < t < 5.4 else 0                  # gadeskiltet skydes op fra venstre
    c.save(); u = t - .91; kx = 210 + 560 * float(ud(u / .62)) if 0 < u < 9.4 else 210; c.drawOval(R(kx - 150, 1716, kx + 150, 1738), P((0, 0, 0), .5, sloer=8)); c.restore(); bil.tegn(c, 'papir', kx, 1742, 300, 'side', lak='#c62828', maerke='bmw', hjul=kx * 1.6, gulv=False)
    if k > 0: x = -140 - 900 * (1 - k); c.drawRect(R(x - 344, 600, x - 322, 2560), Sh(lin_((x - 344, 0), (x - 322, 0), [(60, 64, 74), (190, 196, 206), (60, 64, 74)]))); b = 735; h = b * im.height() / im.width(); c.drawRect(R(x - b / 2 + 14, 1300 - h / 2 + 22, x + b / 2 + 14, 1300 + h / 2 + 22), P((0, 0, 0), .55, sloer=18)); saet(c, im, x, 1300, b, .8 * np.sin(5 * t))
    pap(c, t)
def koerer(c, t):
    """biler bag standeren: lygter, der blænder, og røde streger"""
    for t0, y, d in ((1.95, 1660, .85), (3.5, 1610, 1.0), (4.35, 1690, .8)):
        u = (t - t0) / d
        if -.2 < u < 1.25: x = 1900 - 3400 * u; c.drawRect(R(x + 500, y - 126, x + 1700, y - 112), Sh(lin_((x + 500, 0), (x + 1700, 0), [(255, 50, 40, .9), (255, 40, 30, 0.)]))); bil.tegn(c, 'papir', x, y, 1000, 'side', lak='#20242e', hjul=x * .5, gulv=False, spejlvend=False); [c.drawCircle(x - 500, y - 120, r, P((225, 236, 255), a, sloer=r * .5)) for r, a in ((26, 1.), (90, .8), (260, .4))]
def frame(t):
    p = kam(t); s = ss(10.2, 10.95, t) * (1 - ss(11.37, T, t)); b = abs(np.sin(np.pi * 2.0833 * t)) ** 6 if 9.43 < t < 10.3 else 0; p = p + np.array((0, 0, .02 * b, 0)); B = warp(bag(), mat(p, .72))[..., :3]
    if s > 0: v = np.linspace(0, 1, H, dtype=f32)[:, None, None]; so = np.array((1.0, .52, .22), f32) * (.55 + .45 * np.exp(-((v - .62) / .28) ** 2)); B = B * (1 - .30 * s) + s * (so * .40 + B * so * .5)
    if 1.7 < t < 5.6: B = oven(B, flade(lambda c: (c.concat(mat(p, .8)), koerer(c, t))))
    if 7.2 < t < 9.8: B = oven(B, flade(lambda c: (c.concat(mat(p)), vindue(c, t))))
    B = oven(B, warp(stander(), mat(p))); B = oven(B, flade(lambda c: (c.concat(mat(p)), ting(c, t))) if t < 5.2 or t > 7.7 else flade(lambda c: (c.concat(mat(p)), display(c, t)))); B = oven(B, warp(slange(), mat(p)))
    if 5.2 <= t <= 7.7: B = oven(B, flade(lambda c: (c.concat(mat(p)), pap(c, t))))
    return B * (1 + s * np.array((.55, .20, -.12), f32)), s, p
def billede(n):
    t = n / 30; O, s, p = frame(t); v = np.abs(kam(t + .008) - kam(t - .008)); 
    if v[0] * v[2] + v[1] * v[2] + 700 * v[2] > 9: O = (O + sum(frame(np.clip(t + d, 0, T - 1e-3))[0] for d in (-.014, -.007, .007, .014))) / 5
    ly = np.clip(O - .55, 0, 1); O = O + sloer(ly, 18) * .8 + sloer(ly, 60, 8) * .9; y = np.arange(H, dtype=f32)[:, None, None]; O = O * (1 - .42 * ss(760, 150, y)); g = i = 0
    for a, st in ((O_[3], .12), (O_[27], .10), (O_[30], .14)): u = t - a; O = O + (st * np.exp(-u / .07) if 0 <= u < .3 else 0) * np.array((1., .66, .34), f32)
    def top(c):
        if s > 0:                                    # sommerluften: frø og blade på vej ind
            r = np.random.default_rng(5)
            for j in range(46):
                q = (r.random() + (t - 10.2) * r.uniform(.35, .8)) % 1; x, yy, z = -80 + 1260 * q, r.uniform(200, 1800) + 70 * np.sin(5 * q + j), r.uniform(8, 24); c.save(); c.translate(x, yy); c.rotate(200 * q + 40 * j)
                if j % 3: c.drawPath(blod([(0, -z), (z * .5, 0), (0, z), (-z * .5, 0)]), P(((150, 176, 76), (232, 186, 70), (240, 214, 150))[j % 3], .92 * s))
                else: c.drawLine(0, 0, 0, z * 1.4, P((255, 248, 226), .9 * s, 2.5)); [c.drawLine(0, 0, z * np.sin(w), -z * np.cos(w), P((255, 250, 236), .85 * s, 2)) for w in np.linspace(-1, 1, 7)]
                c.restore()
        def fo(c, o, st, nn, a, y): c.drawString(o['s'], o['x'], y + 5, skrift(st, nn), P((0, 0, 0), .7 * a, 12, sloer=10)); o['st'] == 'k' and (c.drawString(o['s'], o['x'], y, skrift(st, nn), P(OR, .60 * a, 26, sloer=24)), c.drawString(o['s'], o['x'], y, skrift(st, nn), P(OR, .8 * a, 8, sloer=6)))
        TX.tegn(c, t, foer=fo, pop=.05); note(c, t, 'POV: du er 21, og det er sommer', 'Nik & Jay – Hot', y=930 if t < 1.7 else 1500, til=4.2); vand(c, 1450 if False else 1800, (255, 255, 255), .22); c.drawRect(R(0, 1240, W, H), Sh(lin_((0, 1260), (0, 1440), [(6, 8, 14, 0.), (6, 8, 14, .66 * float(ss(9.4, 9.8, t) * (1 - ss(T - .16, T, t))))]))); slut(c, t, 9.55, 300, 1450, CR, (255, 120, 60), .26, 1., t1=T - .10)
    O = oven(vig(O, .42, .5, .5, .42), flade(top)); return ud8(korn(O, n, .02))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

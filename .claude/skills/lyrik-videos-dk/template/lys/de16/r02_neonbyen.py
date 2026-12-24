"""2 NEONBYEN (efter neon-avatar-videoen): en maskeret figur i dynejakke står fast i midten, og en lilla neonby kører forbi bag den. Lyset på jakken følger byen. S1 - Halloween"""
from f16 import *
ORD, N, T = laes('r02'); CR = (244, 238, 224); CY, PI, OR, GR, LI = (70, 232, 255), (255, 84, 214), (255, 142, 34), (96, 255, 128), (176, 120, 255)
KL = [0., 1.76, 2.72, 3.48, 4.78, 6.20, 7.38, 8.55, T]
G = lambda f: dict(n=CR, k=(255, 255, 255), i=CR)
TX = Fraser(ORD, [(['MEN _jeg_ LØJ _til_ DEN', '*B¤TCH,*', '_jeg_ VAR UDE _med_ *TO*'], KL[1]), (['*BAD* *B\'S*'], KL[2]), (['I\'ON KISS _n_ TELL'], KL[3]), (['_jeg_ TÆNDER _bar\'_ _en_', '*CALIWEED*'], KL[4]), (['_med_ DEMONER _siden_', 'START *OKTOBER*'], KL[5]), (['DEN RIGTIGE', '*HALLOWEEN*'], KL[6]), (['HALLO,', '*HALLOWEEN,*'], KL[7]), (['FINESHYT _du_', '_så_ *FIN*'], T + .3)], y=236, cap=(84, 146), max=900, luft=44, farver=dict(n=CR, k=CR, i=CR), mellem=.28)
FARVE = [CY, PI, PI, GR, LI, OR, OR, PI]
for i, F in enumerate(TX.F):
    for o in F[0]:
        if o['st'] == 'k': o['gl'] = FARVE[i]
        if o['s'] == 'B*TCH,': o['st'] = 'n'; o['gl'] = None
# ---------- figuren: puder pustet op med afstand til syningen, så lyset kan komme fra alle sider ----------
FH = 1130
@lru_cache(None)
def figur():
    def mk(tegn): return flade(tegn, W, FH)[..., 3]
    hv = P((255, 255, 255)); sort = lambda b: P((0, 0, 0), 1, b, BlendMode=skia.BlendMode.kClear)
    def jak(sx):
        def f(c):
            c.save(); c.translate(540, 0); c.scale(sx, 1); c.drawPath(blod([(60, 395), (130, 372), (250, 408), (345, 470), (392, 620), (408, 860), (420, 1200), (150, 1200), (120, 800), (92, 560)]), hv); s = sort(9)
            for y in (520, 630, 742, 856, 972, 1090): c.drawPath(blod([(80, y + 6), (170, y + 20), (262, y + 4)], False), s); c.drawPath(blod([(262, y - 34), (330, y - 14), (430, y - 42)], False), s)
            c.drawPath(blod([(262, 410), (268, 640), (286, 900), (300, 1200)], False), s); c.restore()
        return mk(f)
    J = np.maximum(jak(1), jak(-1)); kr = mk(lambda c: [c.drawPath(blod([(540 + s * 52, 392), (540 + s * 92, 330), (540 + s * 150, 372), (540 + s * 112, 440), (540 + s * 76, 520)]), hv) for s in (-1, 1)]); sk = mk(lambda c: c.drawPath(blod([(460, 400), (620, 400), (640, 560), (664, 800), (690, 1200), (390, 1200), (416, 800), (440, 560)]), hv))
    ha = mk(lambda c: c.drawPath(blod([(540, 28), (640, 52), (700, 150), (708, 280), (668, 392), (600, 452), (540, 470), (480, 452), (412, 392), (372, 280), (380, 150), (440, 52)]), hv)); an = mk(lambda c: c.drawPath(blod([(540, 62), (614, 88), (650, 180), (640, 290), (596, 372), (540, 402), (484, 372), (440, 290), (430, 180), (466, 88)]), hv))
    def bul(m, r): d = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5); u = np.clip(d / r, 0, 1); return np.sqrt(np.clip(1 - (1 - u) ** 2, 0, 1)) * r
    fold = stoej(21, W, FH, 14) * .7 + stoej(22, W, FH, 34) * 3.4
    dele = [(sk, bul(sk, 150) * .5 + fold * .8, (74, 70, 78), .06, .0), (J, bul(J, 46) + fold * 1.1, (214, 62, 26), .5, .25), (ha, bul(ha, 90) * .9 + fold * .7, (56, 52, 62), .10, .0), (kr, bul(kr, 26) + fold * .5, (190, 50, 22), .4, .2), (an, bul(an, 190) * .9, (16, 16, 22), 1.0, .6)]
    A = np.zeros((FH, W), f32); Al = np.zeros((FH, W, 3), f32); L = np.zeros((FH, W, 4), f32); S = np.zeros((FH, W, 3), f32); y, x = np.mgrid[0:FH, 0:W].astype(f32)
    for m, h, f, sp, gl in dele:
        h = cv2.GaussianBlur(h, (0, 0), 2.2); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 8; nz = 1 / np.sqrt(1 + (gx * 1.6) ** 2 + (gy * 1.6) ** 2); nx, ny = -gx * 1.6 * nz, -gy * 1.6 * nz
        l = np.stack([np.clip(-.86 * nx + .1 * nz - .25 * ny, 0, 1), np.clip(.86 * nx + .1 * nz - .25 * ny, 0, 1), np.clip(-.80 * ny + .42 * nz, 0, 1), np.clip(nz, 0, 1) ** 2], -1); s = np.stack([np.clip(-.72 * nx + .55 * nz - .4 * ny, 0, 1) ** 26, np.clip(.72 * nx + .55 * nz - .4 * ny, 0, 1) ** 26, np.clip(-.75 * ny + .66 * nz, 0, 1) ** 30], -1) * sp
        m = m[..., None]; sh = 1 - .6 * cv2.GaussianBlur(m[..., 0], (0, 0), 16)[..., None] * (1 - m) if f != (74, 70, 78) else 1.; L = L * sh; S = S * sh; L = L * (1 - m) + l * m; S = S * (1 - m) + s * m; Al = Al * (1 - m) + np.array(f, f32) / 255 * m; A = np.maximum(A, m[..., 0])
    ly = flade(lambda c: [c.drawPath(blod([(540 + s * 66, 470), (540 + s * 88, 600), (540 + s * 116, 820), (540 + s * 146, 1200)], False), P((188, 184, 190), 1, 11)) for s in (-1, 1)] + [c.drawPath(blod([(540 + s * 66, 470), (540 + s * 88, 600), (540 + s * 116, 820), (540 + s * 146, 1200)], False), P((60, 56, 62), 1, 11, PathEffect=skia.DashPathEffect.Make([3, 9], 0))) for s in (-1, 1)] + [c.drawPath(blod([(540 + s * 54, 440), (540 + s * 60, 560), (540 + s * 58, 690)], False), P((176, 170, 166), 1, 9)) for s in (-1, 1)], W, FH); Al = oven(Al, ly); dyb = (.45 + .55 * ss(1150, 500, y))[..., None]; return A[..., None], Al * dyb, L, S * dyb
def led(c, t, mood, f):
    """ansigtet af lys på masken: hver følelse er tænkt til ordet"""
    p = P(f); bl = 1. if (t % 2.45) > .10 else .1; q = lambda s, *z: sti([(540 + s * a, b) for a, b in z])
    if mood == 'smil': [c.drawRRect(RR(540 + s * 48 - 26, 178 + 22 * (1 - bl), 540 + s * 48 + 26, 222 - 20 * (1 - bl), 9), p) for s in (-1, 1)]; c.drawPath(blod([(492, 292), (540, 308), (588, 292)], False), P(f, 1, 11))
    if mood == 'loegn': [c.drawLine(540 + s * 48 - 24, 200 - 7 * s, 540 + s * 48 + 24, 200 + 7 * s, P(f, 1, 15)) for s in (-1, 1)]; c.drawPath(sti([(484 + i * 16, 300 + (9 if i % 2 else -9)) for i in range(8)], False), P(f, 1, 9))
    if mood == 'hjerte': [hjerte(c, 540 + s * 48, 200, 31 * (1 + .12 * np.sin(12 * t)), p) for s in (-1, 1)]; c.drawPath(blod([(490, 284), (540, 312), (590, 284)], False), P(f, 1, 11))
    if mood == 'kys': [c.drawLine(540 + s * 48 - 24, 200, 540 + s * 48 + 24, 200, P(f, 1, 13)) for s in (-1, 1)]; [c.drawLine(510 + 12 * i, 282, 510 + 12 * i, 306, P(f, 1, 6)) for i in range(6)]; c.drawLine(498, 294, 582, 294, P(f, 1, 7))
    if mood == 'stiv': [c.drawArc(R(540 + s * 48 - 28, 178, 540 + s * 48 + 28, 234), 180, 180, True, p) for s in (-1, 1)]; c.drawPath(blod([(496, 290), (540, 306), (584, 290)], False), P(f, 1, 10))
    if mood == 'demon': [c.drawPath(q(s, (18, 212), (84, 168), (76, 226), (32, 234)), p) for s in (-1, 1)]; c.drawPath(sti([(478, 286), (496, 312), (512, 288), (530, 314), (550, 314), (568, 288), (584, 312), (602, 286)], False), P(f, 1, 10))
    if mood == 'graeskar': [c.drawPath(q(s, (20, 226), (52, 160), (88, 226)), p) for s in (-1, 1)]; c.drawPath(sti([(524, 258), (556, 258), (540, 236)]), p); c.drawPath(sti([(458, 276), (492, 290), (498, 276), (524, 296), (530, 294), (532, 282), (552, 282), (554, 294), (560, 296), (584, 276), (588, 290), (622, 276), (596, 332), (572, 346), (566, 332), (546, 336), (544, 350), (516, 348), (512, 330), (484, 332)]), p)
@lru_cache(None)
def _raster(): y, x = np.mgrid[0:FH, 0:W]; return (((x % 7) < 5) & ((y % 7) < 5)).astype(f32)[..., None] * .9 + .1
MOOD = [('loegn', CY), ('hjerte', PI), ('kys', PI), ('stiv', GR), ('demon', (190, 120, 255)), ('graeskar', OR), ('graeskar', OR), ('hjerte', PI)]
# lys fra venstre, højre, top pr. klip
LYS = [((.35, .55, 1.0), (1.0, .35, .85), (.42, .30, .75)), ((1.0, .30, .80), (1.0, .35, .85), (.7, .3, .8)), ((1., .2, .5), (.45, .3, 1.), (.7, .2, .5)), ((.3, 1., .45), (.55, .35, 1.), (.4, .8, .4)), ((.45, .3, 1.), (.75, .3, 1.), (.4, .2, .8)), ((1., .5, .12), (1., .42, .1), (1., .55, .2)), ((1., .5, .12), (.7, .35, 1.), (1., .55, .2)), ((1., .4, .8), (.4, .7, 1.), (.9, .5, .9))]
def person(O, t, i, y0):
    A, Al, L, S = figur(); a, b, tp = (np.array(q, f32) for q in LYS[i]); pu = .8 + .25 * np.exp(-((t * 1.633) % 1) * 4); lys = L[..., 0:1] * a * 1.35 * pu + L[..., 1:2] * b * 1.35 + L[..., 2:3] * tp * .95 + L[..., 3:4] * np.array((.26, .22, .34), f32); F = Al * lys * 1.5 + S[..., 0:1] * a * .9 + S[..., 1:2] * b * .9 + S[..., 2:3] * tp * .5
    q = flade(lambda c: led(c, t, *MOOD[i]), W, FH)[..., :3] * _raster(); gl = sloer(q, 16) * 1.3 + sloer(q, 50) * .9; F = F + q * 1.25 + gl; dy = int(round(y0)); h = H - dy; M = A[:h]; O[dy:dy + h] = O[dy:dy + h] * (1 - M) + F[:h] * M + gl[:h] * (1 - M) * .8; return O
# ---------- byen ----------
SK = ['BOO!', 'SLIK', 'KEBAB', '24/7', 'KIOSK', 'BAR', 'GYS', 'S1', 'SUSHI', 'TATTOO', 'OKT', 'VAPE']
@lru_cache(None)
def skilt(i):
    s = SK[i % len(SK)]; f = (CY, PI, OR, GR, LI)[i * 3 % 5]; h = 74 * len(s) + 50
    def t(c):
        for b, a in ((26, .30), (12, .5)): c.drawRRect(RR(60, 60, 180, 60 + h, 10), P(f, a, b, sloer=b * .8))
        c.drawRRect(RR(60, 60, 180, 60 + h, 10), P((24, 14, 40), .92)); c.drawRRect(RR(60, 60, 180, 60 + h, 10), P(tuple(int(q * .4 + 255 * .6) for q in f), 1, 6)); [(txt(c, b, 120, 138 + 74 * j, 78, f, a=.8, p=P(f, .9, sloer=9)), txt(c, b, 120, 138 + 74 * j, 78, (255, 255, 255))) for j, b in enumerate(s)]
    return til_skia(flade(t, 240, h + 120) * 255, True)
def by(c, t, i, cam, him):
    c.drawPaint(Sh(lin_((0, 0), (0, H), [him[0], him[1], him[2]], [0, .55, 1]))); hy, f = 1010, 900; pr = lambda x, y, z: (540 + f * x / z, hy - f * y / z); r = np.random.default_rng(4)
    for _ in range(90): x, y, s = r.uniform(0, W), r.uniform(0, 900), r.uniform(1, 3.4); c.drawCircle(x, y, s, P((255, 250, 240), .3 + .6 * abs(np.sin(t * 2 + x))))
    if i in (5, 6): c.drawCircle(700, 640, 250, P((255, 168, 70), .35, sloer=70)); c.drawCircle(700, 640, 190, P((255, 206, 130))); [c.drawCircle(700 + a, 640 + b, q, P((236, 176, 96), .7)) for a, b, q in ((-60, -40, 38), (50, 60, 52), (80, -70, 24), (-90, 70, 20))]
    D = 9.; Z = []
    for k in range(9): z = k * D + D - (cam % D); Z.append((z, k + int(cam // D)))
    for z, k in reversed(Z):
        if z < 1.2: continue
        z1 = z + D; tg = np.clip(1.15 - z / 60, .12, 1); r = np.random.default_rng(100 + k % 6)
        for s in (-1, 1):
            hh = r.uniform(9, 17); x = 5.6; a, b, d, e = pr(s * x, hh, max(z, 1.2)), pr(s * x, hh, z1), pr(s * x, -2.2, z1), pr(s * x, -2.2, max(z, 1.2)); bf = tuple(np.array((30, 18, 56)) * tg + np.array(him[1]) * (1 - tg) * .6); c.drawPath(sti([a, b, d, e]), P(bf)); 
            for rk in range(int(hh / 1.5)):
                for kk in range(5):
                    if r.random() < .52: continue
                    za, zb = z + kk * D / 5 + .35, z + kk * D / 5 + 1.35; ya, yb = 1.4 + rk * 1.45, 2.2 + rk * 1.45
                    if za > 1.3 and yb < hh - .4: w = ((255, 196, 110), (150, 110, 255), (255, 120, 200), (110, 210, 255))[r.integers(0, 4)]; c.drawPath(sti([pr(s * x, yb, za), pr(s * x, yb, zb), pr(s * x, ya, zb), pr(s * x, ya, za)]), P(w, .75 * tg))
            za, zb = z + .6, z + D - .6
            if za > 1.3:
                w = ((255, 214, 150), (190, 220, 255), (255, 190, 235))[r.integers(0, 3)]; c.drawPath(sti([pr(s * x, .6, za), pr(s * x, .6, zb), pr(s * x, -1.9, zb), pr(s * x, -1.9, za)]), P(w, .85 * tg))
                for hyl in (-.1, -.8, -1.5):
                    for q in range(12): zz = za + (zb - za) * q / 12; c.drawPath(sti([pr(s * x, hyl + .42, zz + .08), pr(s * x, hyl + .42, zz + .42), pr(s * x, hyl, zz + .42), pr(s * x, hyl, zz + .08)]), P(((255, 90, 120), (80, 200, 255), (255, 200, 60), (120, 255, 150), (190, 110, 255))[r.integers(0, 5)], .85 * tg))
            zz = z + r.uniform(1, 5)
            if zz > 1.6: im = skilt(int(r.integers(0, 60))); X, Y = pr(s * (x - .75), r.uniform(3.2, 7), zz); b = f * 1.5 / zz * 1.25; saet(c, im, X, Y, b, 3 * np.sin(t * 2 + k), tg)
        if z > 1.6: q = [pr(-5.6 + 11.2 * u, 6.6 - 2.2 * np.sin(np.pi * u), z) for u in np.linspace(0, 1, 26)]; c.drawPath(sti(q, False), P((90, 70, 130), .7 * tg, max(1, 30 / z))); [(c.drawCircle(*a, 70 / z, P((CY, PI, OR)[j % 3], .45 * tg, sloer=60 / z + .5)), c.drawCircle(*a, 26 / z, P((255, 250, 240), tg))) for j, a in enumerate(q)]
        if z > 2 and i in (5, 6): [graes(c, *pr(s * 3.6, -2.2, z), f * 1.5 / z, tg, t + k) for s in (-1, 1)]
    r = np.random.default_rng(9)
    for _ in range(80): x, l = r.uniform(0, W), r.uniform(30, 90); y = (r.uniform(0, H) + t * 2100) % (H + 200) - 100; c.drawLine(x, y, x - 5, y + l, P((200, 190, 255), .16, 2))
def graes(c, x, y, b, a, t):
    if b < 8 or not -300 < x < W + 300: return
    c.drawOval(R(x - b * .9, y - b * 1.1, x + b * .9, y + b * .5), P(OR, .35 * a, sloer=b * .35)); [c.drawOval(R(x + q * b * .22 - b * .3, y - b * .62, x + q * b * .22 + b * .3, y + b * .1), P(((224, 98, 20), (244, 124, 32))[abs(q) % 2], a)) for q in (-2, 2, -1, 1, 0)]; c.drawLine(x, y - b * .6, x + b * .07, y - b * .8, P((70, 96, 40), a, b * .1)); g = P((255, 226, 110), a * (.75 + .25 * np.sin(t * 17))); [c.drawPath(sti([(x + s * b * .08, y - b * .28), (x + s * b * .2, y - b * .48), (x + s * b * .32, y - b * .28)]), g) for s in (-1, 1)]; c.drawPath(sti([(x - b * .34, y - b * .2), (x - b * .12, y - b * .12), (x, y - b * .18), (x + b * .12, y - b * .12), (x + b * .34, y - b * .2), (x + b * .16, y + .0), (x - b * .16, y)]), g)
def omrids(c, x, y, h, f, a=1., arm=0):
    """en kvinde som mørk silhuet med lysende kant"""
    q = lambda d: [(x + u * h, y - v * h) for u, v in d]; p = blod(q([(-.028, .87), (-.034, .835), (-.095, .805), (-.118, .74), (-.128, .62), (-.135, .52), (-.10, .53), (-.088, .64), (-.066, .60), (-.092, .48), (-.115, .38), (-.08, .0), (.08, .0), (.115, .38), (.092, .48), (.066, .60), (.088, .64), (.10, .53), (.135, .52), (.128, .62), (.118, .74), (.095, .805), (.034, .835), (.028, .87)])); hr = blod(q([(0, 1.0), (.052, .985), (.068, .93), (.066, .87), (.092, .80), (.078, .72), (.052, .70), (.05, .80), (.034, .85), (0, .858), (-.034, .85), (-.05, .80), (-.052, .70), (-.078, .72), (-.092, .80), (-.066, .87), (-.068, .93), (-.052, .985)]))
    for z in (skia.Op(p, hr, skia.PathOp.kUnion_PathOp),): c.drawPath(z, P(f, .55 * a, 26, sloer=18)); c.drawPath(z, P((18, 10, 32), a)); c.drawPath(z, P(tuple(int(b * .5 + 128) for b in f), a, 7))
    for s in (-1, 1): c.drawPath(blod(q([(s * .012, .928), (s * .026, .936), (s * .040, .930)]), False), P((255, 240, 250), a, 5))
    c.drawPath(blod(q([(-.018, .886), (-.006, .892), (0, .889), (.006, .892), (.018, .886), (0, .876)])), P((255, 60, 120), a))
def blad(c, x, y, r, p):
    for a, l in ((0, 1.), (34, .92), (-34, .92), (68, .74), (-68, .74), (104, .46), (-104, .46)): c.save(); c.translate(x, y); c.rotate(a); c.drawPath(blod([(0, 0), (.10 * r, -.28 * r), (.115 * r, -.52 * r), (0, -l * r), (-.115 * r, -.52 * r), (-.10 * r, -.28 * r)]) if l > .5 else blod([(0, 0), (.08 * r, -.2 * r), (0, -l * r), (-.08 * r, -.2 * r)]), p); c.restore()
    c.drawLine(x, y, x, y + .42 * r, P((255, 255, 255), .9, 9) if p.getStyle() == skia.Paint.kStroke_Style else p)
def neon(c, tegn, f, a=1., b=12): tegn(P(f, .5 * a, b * 3, sloer=b * 1.6)); tegn(P(f, .9 * a, b * 1.3, sloer=5)); tegn(P((255, 250, 250), a, b * .6))
def ting(c, t, i):
    u = t - KL[i]; k = ud(u / .22)
    if i == 0:                                       # LØJ: mobilen siger "sover", men de er to
        g = ud((t + .2) / .35); c.save(); c.translate(235, 1000 + 300 * (1 - g)); c.rotate(-9 + 2 * np.sin(2 * t)); c.drawRRect(RR(-170, -330, 170, 330, 46), P(CY, .5, 24, sloer=20)); c.drawRRect(RR(-170, -330, 170, 330, 46), P((16, 14, 26))); c.drawRRect(RR(-156, -316, 156, 316, 34), P((30, 26, 52))); txt(c, '23.58', 0, -226, 70, CR, 'inter-600'); c.drawRRect(RR(-130, -150, 60, -86, 26), P((70, 64, 96))); txt(c, 'hvor er du?', -112, -108, 32, CR, 'inter-600', just='v'); kk = tilbage((t - .33 + .12) / .2); kk > 0 and (c.drawRRect(RR(130 - 220 * kk, -62, 130, 8, 28), P((50, 130, 255))), txt(c, 'jeg sover', 114, -18, 34, (255, 255, 255), 'inter-600', a=kk, just='h')); txt(c, 'zZz', -20, 160, 110, (120, 110, 190), a=.7); c.restore(); a = ud((t - 1.38) / .16); a > 0 and [omrids(c, 540 + s * (330 + 60 * (1 - a)), 1900, 1000, (CY, PI)[(s + 1) // 2], a) for s in (-1, 1)]
    if i == 1: [omrids(c, 540 + s * (330 + 22 * np.sin(5.1 * t + s)), 1900, 1010 + 14 * np.sin(10 * t), (CY, PI)[(s + 1) // 2]) for s in (-1, 1)]
    if i == 2:
        L = blod([(-250, 10), (-120, -76), (-46, -92), (0, -62), (46, -92), (120, -76), (250, 10), (120, 104), (0, 128), (-120, 104)]); M = blod([(-250, 10), (-90, 0), (0, 14), (90, 0), (250, 10)], False); c.save(); c.translate(800, 720); c.rotate(12); c.scale(.92 + .1 * k, .92 + .1 * k); [neon(c, lambda p, q=q: c.drawPath(q, p), (255, 60, 110), 1 if (t * 30) % 11 > 2 else .4) for q in (L, M)]; c.restore(); lk = ud((t - 3.26 + .05) / .12); c.save(); c.translate(230, 760); c.rotate(-10); neon(c, lambda p: c.drawRRect(RR(-90, -30, 90, 130, 20), p), (255, 214, 80)); neon(c, lambda p: c.drawPath(sti([(-56, -30), (-56, -84 - 30 * (1 - lk)), (-34, -120 - 30 * (1 - lk)), (34, -120 - 30 * (1 - lk)), (56, -84 - 30 * (1 - lk)), (56, -30 - 30 * (1 - lk))], False), p), (255, 214, 80)); c.restore()
    if i == 3:
        g = tilbage((t - 4.34 + .16) / .22); c.save(); c.translate(810, 790); c.scale(.55 + .45 * max(g, 0), .55 + .45 * max(g, 0)); c.rotate(8 + 3 * np.sin(3 * t)); neon(c, lambda p: blad(c, 0, 60, 330, p), GR, 1, 9); c.restore(); r = np.random.default_rng(3)
        for j in range(26): v = (u * .55 + r.random()) % 1; x = 230 + 90 * np.sin(j + 3 * v) + r.uniform(-60, 60) * v * 3; c.drawCircle(x, 1240 - 900 * v, 40 + 150 * v, P((120, 210, 140), .15 * (1 - v) * k, sloer=36))
        c.save(); c.translate(230, 1240); c.rotate(-24); c.drawRRect(RR(-13, -170, 13, 60, 8), P((236, 230, 214))); c.drawCircle(0, -172, 15 + 5 * np.sin(20 * t), P((255, 130, 40))); c.drawCircle(0, -172, 60, P((255, 120, 30), .5, sloer=26)); c.restore()
    if i == 4:
        for j in range(7):
            a = j * .9 + 1.5 * u; x, y = 540 + 430 * np.cos(a), 800 + 190 * np.sin(a * 1.3 + j); s = (150 + 46 * np.sin(a)) * (.4 + .6 * k); w = [(x + s * .5 * np.cos(q) * (1 + .1 * np.sin(6 * t + j)), y + s * .62 * np.sin(q)) for q in np.linspace(np.pi, 2 * np.pi, 9)] + [(x + s * .5 - s * z, y + s * (.75 if n % 2 else .5) + 12 * np.sin(9 * t + n)) for n, z in enumerate(np.linspace(0, 1, 7))]; c.drawPath(sti(w), P((150, 90, 255), .4, sloer=22)); c.drawPath(sti(w), P((34, 16, 60), .92)); c.drawPath(sti(w), P((190, 140, 255), 1, 5)); [c.drawPath(sti([(x + q * s * .06, y - s * .08), (x + q * s * .30, y - s * .28), (x + q * s * .27, y - s * .02)]), P((255, 70, 90))) for q in (-1, 1)]; [c.drawPath(sti([(x + q * s * .2, y - s * .5), (x + q * s * .42, y - s * .92), (x + q * s * .40, y - s * .38)]), P((190, 140, 255))) for q in (-1, 1)]
        g = tilbage((t - 6.04 + .15) / .2); g > 0 and (c.save(), c.translate(820, 1080), c.rotate(9), c.scale(g, g), c.drawRRect(RR(-140, -170, 140, 170, 14), P(OR, .6, 24, sloer=20)), c.drawRRect(RR(-140, -170, 140, 170, 14), P((246, 240, 226))), c.drawRect(R(-140, -170, 140, -90), P((222, 60, 30))), txt(c, 'OKTOBER', 0, -108, 60, (255, 255, 255)), txt(c, '1', 0, 138, 250, (24, 20, 30)), c.restore())
    if i in (5, 6):
        r = np.random.default_rng(6)
        for j in range(13):
            v = (r.random() + t * r.uniform(.25, .5)) % 1; x, y, s = -150 + 1400 * v, r.uniform(420, 1000) + 60 * np.sin(6 * v + j), r.uniform(50, 130); fl = np.sin(20 * t + j) * .42; c.drawPath(sti([(x, y), (x - s * .3, y - s * (.3 + fl)), (x - s, y - s * (.1 + fl)), (x - s * .72, y + s * .14), (x - s * .42, y + s * .06), (x - s * .2, y + s * .3), (x, y + s * .36), (x + s * .2, y + s * .3), (x + s * .42, y + s * .06), (x + s * .72, y + s * .14), (x + s, y - s * (.1 + fl)), (x + s * .3, y - s * (.3 + fl))]), P((20, 8, 26))); [c.drawPath(sti([(x + q * s * .03, y), (x + q * s * .1, y - s * .16), (x + q * s * .13, y + s * .06)]), P((20, 8, 26))) for q in (-1, 1)]
    if i == 7:
        a = k; omrids(c, 850 + 8 * np.sin(4 * t), 1900, 1020, PI, a); r = np.random.default_rng(2)
        for j in range(16): v = (r.random() + u * .7) % 1; x = r.uniform(60, 1020); hjerte(c, x + 20 * np.sin(6 * v + j), 1300 - 900 * v, 12 + 20 * r.random(), P(PI, (1 - v) * k * .9))
HIM = [((22, 12, 50), (46, 22, 92), (18, 10, 36)), ((40, 12, 58), (96, 24, 100), (24, 10, 36)), ((44, 10, 44), (110, 20, 70), (24, 8, 30)), ((10, 26, 38), (22, 70, 66), (10, 16, 28)), ((14, 6, 34), (50, 14, 86), (12, 6, 26)), ((46, 14, 40), (150, 56, 30), (30, 12, 28)), ((46, 14, 40), (150, 56, 30), (30, 12, 28)), ((40, 12, 58), (104, 30, 110), (24, 10, 36))]
def kam(t):
    """byen kører hele tiden, og ved hvert klip pisker kameraet rundt"""
    z = 27 * t / T; r = 0.; s = 1.
    for a, v in zip(KL[1:], (1, -1, 1, -1, 1, 0, -1, 1)):
        for d in (0, -T):
            u = t - a - d if d else t - a
            if -.16 < u < .22 and v: e = (ss(-.16, 0, u) if u < 0 else ss(.22, 0, u)); r += v * 26 * e * (1 if u < 0 else -1); s += .28 * e
    return z, r, s
def bag(t):
    i = max(j for j in range(8) if t >= KL[j] - 1e-6); z, r, s = kam(t)
    def f(c): c.save(); c.translate(540, 1010); c.rotate(r); c.scale(s * 1.03, s * 1.03); c.translate(-540, -1010); by(c, t, i, z, HIM[i]); c.restore()
    return flade(f)[..., :3], abs(r)
def billede(n):
    t = n / 30; i = max(j for j in range(8) if t >= KL[j] - 1e-6); O, r = bag(t)
    if r > 2: O = (O + bag(max(t - .011, 0))[0] + bag(min(t + .011, T - 1e-3))[0] + bag(max(t - .02, 0))[0]) / 4
    y = np.arange(H, dtype=f32)[:, None, None]; O = O * (.62 + .38 * ss(200, 900, y)); q = flade(lambda c: ting(c, t, i)); O = oven(O, q); lyse = np.clip(O - .5, 0, 1); O = O + sloer(lyse, 14) * .9 + sloer(lyse, 48) * .9; O = person(O, t, i, 838 + 5 * np.sin(2 * np.pi * t / T * 4))
    for a in KL[1:-1]: u = t - a; O = O + (.20 * np.exp(-u / .05) if 0 <= u < .2 else 0) * np.array(FARVE[i], f32) / 255
    def top(c):
        def fo(c, o, st, nn, a, y): c.drawString(o['s'], o['x'], y + 4, skrift(st, nn), P((10, 4, 24), .75 * a, 10, sloer=9)); g = o.get('gl'); g and (c.drawString(o['s'], o['x'], y, skrift(st, nn), P(g, .75 * a, 26, sloer=22)), c.drawString(o['s'], o['x'], y, skrift(st, nn), P(g, .95 * a, 9, sloer=5)))
        TX.tegn(c, t, foer=fo, pop=.05); note(c, t, 'POV: dit kostume er dig selv', 'S1 – Halloween', y=1450, til=3.3); vand(c, 1770, (255, 255, 255), .26); c.drawRect(R(0, 1300, W, H), Sh(lin_((0, 1320), (0, 1480), [(8, 4, 18, 0.), (8, 4, 18, .62 * float(ss(7.5, 7.8, t)))]))); slut(c, t, 7.62, 330, 1490, CR, (255, 60, 110), .26, .95)
    O = oven(O, flade(top)); d = 3; O = np.dstack([np.roll(O[..., 0], d, 1) * .5 + O[..., 0] * .5, O[..., 1], np.roll(O[..., 2], -d, 1) * .5 + O[..., 2] * .5]); return ud8(korn(vig(O, .38, .5, .5, .5), n, .02))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

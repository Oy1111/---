"""Steder 2: verset (27,2-55,2 s)"""
from sc1 import *
from bj import _lagklip
BRUN, TAN = (104, 68, 42), (202, 158, 110)
def hjerte(T, x, y, s, rot=0., h=190, f=ROED, k=1.): T.save(); T.flyt(x, y); T.drej(rot); T.stor(s * k); _lagklip(T, sti((0, 1), (-.52, .55), (-.95, .05), (-1.0, -.42), (-.72, -.80), (-.30, -.80), (0, -.46), (.30, -.80), (.72, -.80), (1.0, -.42), (.95, .05), (.52, .55)), f, h, 7 / s); T.restore()
def drejet(x, y, rot, lx, ly): a = math.radians(rot); return x + lx * math.cos(a) - ly * math.sin(a), y + lx * math.sin(a) + ly * math.cos(a)
# ---------------------------------------------------------------- I  skolen, og beviset for 10. klasse
def s_I(T, t):
    vaeg(T, HIMMEL, 21); u = t - 28.446; ry = 7 * math.exp(-5 * u) * math.sin(38 * u) if u > 0 else 0
    for i, (x, y, s) in enumerate(((190, 860, 1.), (900, 800, .8))): x += 14 * toer(t) * (1 - 2 * i) - 380 * (1 - 2 * i); T.klip(sti((x - 120 * s, y + 40 * s), (x - 90 * s, y - 12 * s), (x - 20 * s, y - 50 * s), (x + 60 * s, y - 34 * s), (x + 120 * s, y + 6 * s), (x + 140 * s, y + 42 * s)), (196, 206, 208), 46, 5)
    T.save(); T.flyt(ry, 0); k = fj((t - 27.20) * 1.1, 1.6, 7); T.rejs(540, 1400, max(.02, k)) if k < .995 or t < 28 else None
    T.klip(sti((96, 1400), (96, 1010), (984, 1010), (984, 1400)), SAND, 70, 8); T.klip(sti((60, 1022), (128, 918), (952, 918), (1020, 1022)), MOERKT, 92, 7)
    T.klip(sti((350, 1400), (350, 908), (540, 790), (730, 908), (730, 1400)), (190, 180, 166), 112, 8); T.klip(sti((318, 922), (540, 776), (762, 922), (738, 944), (540, 816), (342, 944)), MOERKT, 138, 6)
    for x in (128, 234, 764, 870):
        for y in (1056, 1216): T.klip(kasse(x, y, 84, 116, 3, int(x + y)), (222, 216, 203), 84, 4); T.klip(kasse(x + 9, y + 9, 30, 98, 2), (62, 92, 112), 78, 0); T.klip(kasse(x + 45, y + 9, 30, 98, 2), (62, 92, 112), 78, 0)
    T.klip(rund(540, 900, 46, n=18), (230, 224, 211), 128, 5)
    for a, l, b in ((2.2 * t, 34, 5), (9.5 * t, 24, 7)): T.klip(lem((540, 900), (540 + l * math.sin(a * 2), 900 - l * math.cos(a * 2)), b, 3), NAT, 134, 1)
    T.klip(kasse(392, 972, 296, 84, 4, 2), (44, 66, 82), 128, 5); T.tekst('SKOLE', 540, 1038, 70, (226, 219, 205)); d = DOER; T.klip(kasse(d[0] - d[2] / 2 - 16, d[1] - d[3] / 2 - 16, d[2] + 32, d[3] + 20, 3), (222, 216, 203), 124, 4); T.klip(kasse(d[0] - d[2] / 2, d[1] - d[3] / 2, d[2], d[3] + 4, 2), (226, 186, 110), 100, 0); T.klip(kasse(420, 1398, 240, 34, 4), (160, 151, 138), 140, 5); T.restore()
    bund(T, 1428, (46, 68, 82), 150, 5); T.klip(sti((430, 1440), (650, 1440), (860, 2000), (220, 2000)), (148, 140, 128), 156, 3)
    u = (t - 28.06) / .62
    if 0 < u < 1.1: z = u ** 1.7; P('kryds').tegn(T, 540 - 330 * u, 1270 - 560 * u + 820 * u * u, 15 + 165 * z, h=170, dz=6, tyk=3, rot=-400 * u)
    if t > 29.05:                                                                                      # beviset
        k = ud((t - 29.05) / .24); x, y, r = BEVIS; T.save(); T.flyt(x, y - 1400 * (1 - k)); T.drej(r + 14 * (1 - k) + .5 * nik(t)); T.klip(kasse(-395, -318, 790, 640, 4, 2), (44, 66, 82), 186, 6); T.klip(kasse(-378, -302, 756, 608, 3, 4), (236, 231, 219), 194, 4); T.streg(kasse(-356, -280, 712, 564, 1), (126, 140, 146), 4)
        I_ = (24, 40, 54); T.tekst('AFGANGSBEVIS', 0, -196, 78, I_); T.tekst('Navn:', -322, -116, 44, I_, 'inter-600', 'v'); T.streg(sti((-190, -108), (322, -108), luk=False), (126, 140, 146), 3)
        for i, (f, g) in enumerate((('Dansk', '4'), ('Matematik', '02'), ('Mødepligt', '-3'), ('Frikvarter', '12'), ('At være dejlig', '12'))):
            yy = -36 + 66 * i; T.streg(sti((-322, yy + 18), (322, yy + 18), luk=False), (190, 190, 182), 2); T.tekst(f, -322, yy, 42, I_, 'inter-600', 'v')
            if t > 29.34 + .11 * i: T.tekst(g, 300 if i < 4 else 300, yy + 4, 66, ROED if g in ('-3',) else (34, 74, 110), 'caveat-700', 'h')
        u = (t - 30.13) / .12
        if u > 0: e = ud(u); T.save(); T.flyt(82, 78); T.drej(-15); T.stor(1 + 1.3 * (1 - e)); [T.streg(rund(0, 0, q, n=40, sk=.006), ROED, w, .88 * e) for q, w in ((152, 12), (128, 5))]; T.tekst('10.', 0, 20, 132, ROED, a=.9 * e); T.tekst('KLASSE', 0, 78, 58, ROED, a=.9 * e); T.restore()
        T.restore()
BEVIS = (540, 1108, -3.)
def b_I(T, t):
    x, y, b, h = DOER; r = BEVIS[2]; nx, ny = drejet(*BEVIS, 70, -134); B = bjaelke(nx, ny, 480, 56, r, 3, 6); C = bjaelke(540, 1356, 720, 54, 0, 4, 2)
    if t < 29.20:
        u = t - 28.446; ry = 7 * math.exp(-5 * u) * math.sin(38 * u) if u > 0 else 0; a = 1.25 * ud(d_(t, 28.05, 28.14)) * (1 - blod(d_(t, 28.55, 28.8))); c = math.cos(a); x0 = x - b / 2 + ry; p = np.array([(x0, y - h / 2), (x0 + b * c, y - h / 2 - 34 * math.sin(a)), (x0 + b * c, y + h / 2 + 40 * math.sin(a)), (x0, y + h / 2)]); sort(T, p, 158, 7); T.klip(rund(x0 + b * c * .84, y + 8, 9 * max(.3, c), 9), GULD, 176, 2); return
    if t < 31.12: sort(T, morf(bjaelke(x, y, b, h), B, d_(t, 29.20, 29.42), .1, 60), 226, 6); return
    sort(T, morf(B, C, d_(t, 31.12, 31.34), 0, -20), 226, 8)
# ---------------------------------------------------------------- J  stilet og taske
SKO = None
def sko():
    """stilettens omrids fra modelbilledet, og den roede saal"""
    global SKO
    if SKO is None: SKO = [np.array(q, float) for q in json.load(open(f'{S}/b/port/sko.json'))]
    return SKO
HANK = np.array([(-250, 200), (-236, 60), (-176, -60), (-80, -128), (0, -140), (80, -128), (176, -60), (236, 60), (250, 200), (206, 200), (194, 76), (146, -24), (66, -82), (0, -92), (-66, -82), (-146, -24), (-194, 76), (-206, 200)], float)
def s_J(T, t):
    vaeg(T, LAERRED, 24); T.klip(sti((-60, 1382), (540, 1376), (1140, 1386), (1140, 2000), (-60, 2000)), (168, 158, 144), 20, 5)
    u = t - 33.20
    if u > 0:
        k = ud(u / .12); y = 1142; T.save(); T.flyt(540, y + 200); T.stor(1 + .05 * puls(t, 7) + .5 * (1 - k), 1 - .04 * puls(t, 7) + .5 * (1 - k)); T.drej(nik(t) * .6); T.flyt(-540, -y - 200)
        q = sti((214, 950), (866, 950), (910, 1300), (882, 1352), (198, 1352), (170, 1300)); T.klip(q, BRUN, 120, 12); T.save(); T.maske(q)
        for i in range(-1, 9):
            for j in range(-1, 7):
                x, yy = 180 + 92 * i + 46 * (j % 2), 976 + 64 * j
                if (i + j) % 2: T.logo('louis-vuitton', x, yy, 50, (196, 152, 92))
                else: [T.tryk(rund(x + 13 * math.cos(a), yy + 13 * math.sin(a), 11, 11, 8), (196, 152, 92)) for a in np.arange(4) * math.pi / 2 + math.pi / 4]; T.tryk(rund(x, yy, 5, 5, 8), BRUN)
        T.restore(); [T.klip(sti(*p), TAN, 134, 5) for p in (((170, 1300), (198, 1352), (306, 1352), (176, 1240)), ((910, 1300), (882, 1352), (774, 1352), (904, 1240)), ((206, 936), (874, 936), (880, 1004), (200, 1004)))]
        T.logo('louis-vuitton-ord', 540, 962, 316, (92, 56, 34)); [T.klip(kasse(x - 30, 930, 60, 96, 3), TAN, 150, 4) for x in (312, 768)]; [T.klip(rund(x, 1000, 9, 9), GULD, 162, 2) for x in (312, 768)]
        T.klip(kasse(506, 1010, 68, 76, 5), GULD, 158, 6); T.streg(sti(*bue(540, 1012, 20, math.pi, 2 * math.pi), luk=False), GULD, 9); T.logo('louis-vuitton', 540, 1048, 40, (120, 82, 36)); T.restore()
def b_J(T, t):
    A = bjaelke(540, 1356, 720, 54, 0, 4, 2); S0, S1 = sko(); m = np.array([540, 1100.]); B = S0 * 740 + m; C = HANK + (540, 872)
    if t < 31.97: sort(T, A, 226, 8); return
    if t < 33.0:
        k = d_(t, 31.97, 32.12); z = 1 + .05 * fj(t - 32.417, 2, 9) * (t > 32.417); T.save(); T.drej(nik(t) * .7 * k, 540, 1380)
        if k >= 1: T.klip(P_(S1 * 740 + m), ROED, 226, 9)
        sort(T, morf(A, B, k, 0, 0), 234, 8)
        if k >= 1: T.klip(P_(np.array([(-.37, .288), (-.20, .226), (-.04, .115), (-.034, .134), (-.19, .25), (-.36, .306)]) * 740 + m), (96, 102, 110), 236, 0)
        T.restore(); return
    sort(T, morf(B, C, d_(t, 33.0, 33.22), 0, 0), 150 if t > 33.22 else 234, 8)
# ---------------------------------------------------------------- K  boller paa bageplade
PLADE = (540, 1304, 900, 62)
def bolle(T, i, x, y, r, rot=0., h=180, sy=1.): T.save(); T.flyt(x, y); T.drej(rot); T.stor(1, .80 * sy); P('bolle%d' % (i % 5)).tegn(T, 0, 0, r, h=h, dz=5, tyk=3); T.restore()
_rb = np.random.default_rng(4); PILE = [(540 + (j - (n - 1) / 2) * 132 + _rb.uniform(-8, 8), 1236 - 88 * r - _rb.uniform(0, 6), _rb.uniform(-9, 9)) for r, n in enumerate((6, 5, 4)) for j in range(n)]
def _raek(): return sorted(range(len(PILE)), key=lambda i: (-PILE[i][1] // 90, (i * 7) % 5))
def kok(T, x, y, d, t):
    T.save(); T.flyt(x, y); T.drej(-7 + nik(t)); T.stor(d); H_ = (238, 233, 222); [_lagklip(T, rund(a, b, r, n=12, seed=i), ton(H_, c), 176 + 6 * i, 5 / d) for i, (a, b, r, c) in enumerate(((-.72, -.95, .58, .95), (.70, -.98, .60, .97), (0, -1.28, .74, 1.)))]; _lagklip(T, sti((-.98, 0), (-1.06, -.82), (1.04, -.84), (.98, -.02)), H_, 200, 5 / d); [T.tryk(sti((a, -.10), (a + .03, -.10), (a + .05, -.72), (a + .02, -.72)), ton(H_, .72)) for a in (-.6, -.2, .2, .55)]; T.restore()
def s_K(T, t):
    vaeg(T, (96, 122, 136), 28); a = anker('pink'); v = blod(d_(t, 35.92, 36.12))
    if v < 1: T.save(); T.flyt(-1100 * v, 0); P('kryds').tegn(T, 540, 905 + nik(t) * 1.5, 100, h=40, dz=8, tyk=3, rot=nik(t) * .6); T.restore()
    if v > 0: T.save(); T.flyt(1100 * (1 - v), 0); T.drej(nik(t) * .8, 540, 1500); pf(T, 'pink', 540, 954, 78, h=90); kok(T, 540, 870, 74, t); T.restore()
    bund(T, 1410, MOERKT, 150, 6)
    r = -11 * fj(t - 35.0, 1.2, 4.5) * (1 - blod(d_(t, 35.86, 36.02))) if 35.0 < t < 36.0 else 0; x, y, b, h = PLADE; dy = 9 * math.exp(-9 * (t - 37.159)) if t > 37.159 else 0
    u = t - 34.50                                                                                      # hendes ene bolle: triller af, naar ingen skal med
    if 0 < u < 1.35:
        s = max(0, t - 35.10); xx = 620 - 900 * s * s; rr = -540 * s * s; yy = y - 66 - (xx - 540) * math.tan(math.radians(r)) * -1; kant = s > .80
        if kant: f = s - .80; xx = 620 - 900 * .64 - 1300 * f; yy += 2600 * f * f
        bolle(T, 0, xx, yy - op(u, 500, .12), 66, rr, 190, 1)
    for n, i in enumerate(_raek()):
        t0 = 36.16 + (.42 * n / 5 if n < 6 else .45 + .11 * (n - 5)); u = t - t0
        if u > 0: px, py, ro = PILE[i]; e = kl(u / .16); z = math.exp(-14 * max(0, u - .16)) * (u > .16); bolle(T, i, px, py + dy - 1100 * (1 - e * e) - 6 * puls(t, 8) * (py < 1200), 74, ro + 120 * (1 - e), 176 + 3 * (n % 6), 1 - .22 * z)
    for n in range(34):                                                                                # en masse: det regner videre
        u = t - 37.10 - .026 * n; r_ = np.random.default_rng(n + 70)
        if 0 < u < 1.1: bolle(T, n, r_.uniform(40, 1040), -90 + 2300 * u * u + 500 * u, r_.uniform(52, 84), 300 * u * r_.uniform(-1, 1), 168)
def b_K(T, t):
    k = d_(t, 34.10, 34.32); A = HANK + (540, 872); r = 0
    if 35.0 < t < 36.0: r = -11 * fj(t - 35.0, 1.2, 4.5) * (1 - blod(d_(t, 35.86, 36.02)))
    x, y, b, h = PLADE; dy = 9 * math.exp(-9 * (t - 37.159)) if t > 37.159 else 0
    sort(T, morf(A, bjaelke(x, y + dy, b, h, r, 3, 5), k, 0, 0), 214, 9)
    if k >= 1: T.save(); T.flyt(x, y + dy); T.drej(r); T.klip(kasse(-b / 2 - 12, -h / 2 - 14, b + 24, 20, 2), (52, 56, 62), 220, 4); T.restore()
# ---------------------------------------------------------------- L  kaerestebrevet
RIG = (38.879, 39.099, 39.309, 39.519); PH = 262
def s_L(T, t):
    vaeg(T, MELLEM, 31); I_ = (30, 48, 62)
    if t < 39.80:
        op_ = blod(d_(t, 39.60, 39.76)); y = 318
        for i, a in enumerate(RIG):
            k = ud((t - a + .09) / .15) * (1 - op_) if t > a - .09 else 0
            if k <= 0: break
            hh = PH * k; T.save(); T.flyt(540, y); T.drej(.5 * nik(t) * (i + 1) * .4); T.stor(1, max(.02, k)); b = 372 + 14 * i; T.klip(kasse(-b, 0, 2 * b, PH + 3, 3, i), ton((236, 231, 219), (1, .93)[i % 2]), 92 + 10 * i, 6, lys=.7 + .3 * k); T.ord('RIGTIG', 0, 74 + 96 + 16 * i, 150 + 38 * i, t, a, (NAT, NAT, NAT, ROED)[i], 130 + 10 * i, 9999, tyk=5); T.restore(); y += hh
    if t > 39.62:
        k = ud(d_(t, 39.70, 39.88)); T.save(); T.flyt(540, 704); T.drej(-1.2 + .35 * nik(t)); T.stor(1, max(.02, k)); T.klip(kasse(-400, 0, 800, 700, 3, 7), (238, 233, 221), 96, 8); [T.streg(sti((-392, y), (392, y), luk=False), (160, 184, 196), 2.5) for y in range(190, 690, 58)]; T.streg(sti((-318, 4), (-318, 694), luk=False), (206, 110, 108), 3)
        T.tekst('Vil du være min kæreste?', 22, 140, 84, I_, 'caveat-700')
        for i, o in enumerate(('JA', 'NEJ', 'MÅSKE')): y = BOKS[i]; T.streg(kasse(-250, y - 62, 74, 74, 4, i + 3), I_, 7); T.tekst(o, -130, y + 8, 116, I_, 'caveat-700', 'v')
        u = d_(t, 41.80, 41.90); w = d_(t, 41.92, 42.02); y = BOKS[0]
        if u > 0: T.streg(sti((-270, y - 84), (-270 + 116 * u, y - 84 + 112 * u), luk=False), ROED, 17)
        if w > 0: T.streg(sti((-158, y - 88), (-158 - 112 * w, y - 88 + 120 * w), luk=False), ROED, 17)
        T.restore()
        u = t - 42.05
        if u > 0: hjerte(T, 766, 704 + BOKS[0] - 16, 88, 10, 170, k=max(.01, fj(u * 1.3, 1.8, 7)) * (1 + .09 * puls(t, 8)))
BOKS = (272, 420, 568)
def b_L(T, t):
    x, y, b, h = PLADE; A = bjaelke(x, y, b, h, 0, 3, 5); St = bjaelke(540, 300, 820, 42, 0, 3, 2); St2 = bjaelke(540, 704, 860, 46, -1.2, 3, 2)
    if t < 39.60: sort(T, morf(A, St, d_(t, 38.02, 38.24), 0, 12), 226, 8); return
    u = t - 42.84; T.save(); u > 0 and (T.flyt(0, 2900 * u * u), T.drej(60 * u, 540, 700)); sort(T, morf(St, St2, d_(t, 39.60, 39.76)), 226, 8); T.restore()
    for i, (t0, bb) in enumerate(((41.00, 300), (41.43, 380))):
        nx, ny = drejet(540, 704, -1.2, -250 + bb / 2 + 92, BOKS[i + 1] - 31)
        if t > t0 - .14:
            q = morf(St2, bjaelke(nx, ny, bb, 124, -3 + 4 * i, 4, i + 5), d_(t, t0 - .14, t0 + .02), 0, 24)
            if i == 0 and t > 42.78: q = morf(q, bjaelke(540, EY, 470, 112, -2, 3, 1), d_(t, 42.78, 42.98), .1, -40)
            T.save(); i and u > 0 and (T.flyt(200 * u, 2900 * u * u - 200 * u), T.drej(90 * u, nx, ny)); sort(T, q, 232, 7); T.restore()
# ---------------------------------------------------------------- M  ekskaeresten bliver en nar
EY, ED = 1130, 142
HUE = np.array([(-1.36, -.92), (-1.38, -1.42), (-1.62, -1.84), (-1.98, -1.86), (-2.36, -1.42), (-2.26, -2.10), (-1.74, -2.48), (-1.12, -2.38), (-.62, -2.05), (-.58, -2.5), (-.3, -2.92), (.06, -3.20), (.28, -2.85), (.5, -2.45), (.62, -2.05), (1.12, -2.38), (1.74, -2.48), (2.26, -2.10), (2.36, -1.42), (1.98, -1.86), (1.62, -1.84), (1.38, -1.42), (1.36, -.92), (.7, -1.10), (0, -1.15), (-.7, -1.10)])
def s_M(T, t):
    vaeg(T, (58, 84, 102), 35); P('eks').tegn(T, 540, EY, ED, h=50, dz=8, tyk=3, rot=nik(t) * (1 if t < 44.9 else 1.7))
    u = t - 45.30
    if u > 0: a = nik(t) * 1.7; x, y = drejet(540, EY, a, 0, .62 * ED); T.save(); T.flyt(x, y); T.stor(max(.01, fj(u, 2.2, 9))); T.klip(rund(0, 0, 40, n=18, sk=.02), ROED, 200, 7); T.klip(rund(-12, -14, 9, n=8), (236, 150, 140), 206, 0); T.restore()
def b_M(T, t):
    A = bjaelke(540, EY, 470, 112, -2, 3, 1); a = nik(t) * (1 if t < 44.9 else 1.7); R = math.radians(a); M_ = np.array([[math.cos(R), math.sin(R)], [-math.sin(R), math.cos(R)]]); H0 = HUE * ED; n = takt(t)[1]; w = puls(t, 6)
    for j, s in ((4, -1), (11, 1), (18, 1)): H0[j] += (s * 10 * w, 16 * w)                             # spidserne dasker paa slaget
    H_ = H0 @ M_ + (540, EY); A = (A - (540, EY)) @ M_ + (540, EY); k = d_(t, 44.80, 44.96); F = bjaelke(540, 1180, 460, 960, 0, 2)
    if t < 46.30:
        sort(T, morf(A, H_, k, .12, 0), 232, 8)
        if t > 44.96:
            z = ud((t - 44.96) / .12); L_ = lambda J: P_(np.array([H0[i] for i in J]) @ M_ + (540, EY))
            T.klip(L_((8, 9, 10, 11, 12, 13, 14)), ROED, 236, 3) if z > .2 else None
            for i, j in enumerate((4, 11, 18)): x, y = H_[j]; z = max(.01, fj(t - 44.98 - .05 * i, 2.5, 7)); T.save(); T.flyt(x, y + 14); T.stor(z); T.klip(rund(0, 0, 32, n=16), GULD, 242, 6); T.klip(lem((-14, 8), (14, 8), 3, 3), (92, 62, 26), 244, 0); T.klip(rund(0, 9, 7, n=8), (92, 62, 26), 245, 0); T.restore()
            b = np.array([(-1.40, -.86), (-1.40, -1.14), (-.7, -1.32), (0, -1.37), (.7, -1.32), (1.40, -1.14), (1.40, -.86), (.7, -1.04), (0, -1.09), (-.7, -1.04)]) * ED @ M_ + (540, EY); T.klip(P_(b), GULD, 240, 5)
        return
    sort(T, morf(H_, F, d_(t, 46.30, 46.50), 0, 0), 226, 9)
# ---------------------------------------------------------------- N  telefonen: Far ringer
def rkasse(x, y, b, h, r, n=5): return np.array(bue(x + b - r, y + r, r, -math.pi / 2, 0, n) + bue(x + b - r, y + h - r, r, 0, math.pi / 2, n) + bue(x + r, y + h - r, r, math.pi / 2, math.pi, n) + bue(x + r, y + r, r, math.pi, 1.5 * math.pi, n))
TLF = (540, 1180, 470, 940)
def s_N(T, t): vaeg(T, PETROL, 38); [T.klip(kasse(-60, y, 1200, 500, 6, y), (38, 57, 72), 30, 6) for y in (1560,)]
def b_N(T, t):
    F = bjaelke(540, 1180, 460, 960, 0, 2); x, y, b, h = TLF; G = rkasse(x - b / 2, y - h / 2, b, h, 66); L = bjaelke(SAX[0], SAX[1] + 190, 74, 460, 0, 2)
    ring = t < 46.95; r = (2.6 * math.sin(2 * math.pi * 13 * toer(t)) if ring and t > 46.5 else 0) + nik(t) * .8
    if t < 46.62: sort(T, morf(F, G, d_(t, 46.44, 46.6)), 226, 9); return
    if t > 49.58: sort(T, morf(G, L, d_(t, 49.58, 49.78), 0, 90), 226, 9); return
    T.save(); T.drej(r, x, y); sort(T, G, 214, 12); T.klip(P_(rkasse(x - b / 2 + 16, y - h / 2 + 16, b - 32, h - 32, 52)), (50, 76, 94) if ring else (27, 42, 55), 218, 0); T.save(); T.maske(P_(rkasse(x - b / 2 + 16, y - h / 2 + 16, b - 32, h - 32, 52))); HV = (240, 236, 226)
    k = ud(d_(t, 46.95, 47.10)); T.save(); T.flyt(0, -900 * k)
    T.klip(rund(x, 880, 78, n=22), (214, 205, 190), 224, 4); T.klip(rund(x, 862, 28, n=14), (84, 110, 125), 228, 2); T.klip(sti((x - 50, 934), (x - 36, 900), (x, 890), (x + 36, 900), (x + 50, 934), (x, 952)), (84, 110, 125), 228, 2); T.tekst('Far', x, 1068, 104, HV, 'inter-600'); T.tekst('ringer …', x, 1124, 42, (176, 194, 204), 'inter-600')
    for i, (xx, f) in enumerate(((x - 104, ROED), (x + 104, (74, 130, 96)))):
        z = 1 - .22 * math.exp(-((t - 46.90) / .05) ** 2) if i == 0 else 1 + .05 * math.sin(20 * t); T.save(); T.flyt(xx, 1330); T.stor(z); T.klip(rund(0, 0, 62, n=24), f, 226, 5); T.drej(135 if i == 0 else 0); T.klip(sti((-32, -26), (-16, -32), (-6, -12), (-14, -3), (3, 14), (12, 6), (32, 16), (26, 32), (6, 30), (-22, 2)), HV, 232, 2); T.restore()
    T.restore()
    if t > 46.98:                                                                                      # ubesvarede opkald hober sig op
        T.tekst('Ubesvarede opkald', x, 806, 38, (176, 194, 204), 'inter-600', a=ud(d_(t, 47.05, 47.2)))
        for i in range(6):
            t0 = 47.142 + .2158 * i; u = t - t0 + .05
            if u > 0:
                yy = 840 + 92 * i; e = ud(u / .13); T.save(); T.flyt(460 * (1 - e), 0); T.klip(P_(rkasse(x - 202, yy, 404, 80, 20)), (226, 220, 207), 226 + i, 4); T.klip(rund(x - 160, yy + 40, 22, n=14), ROED, 232, 2); T.drej(135, x - 160, yy + 40); T.klip(skub(sti((-32, -26), (-16, -32), (-6, -12), (-14, -3), (3, 14), (12, 6), (32, 16), (26, 32), (6, 30), (-22, 2)), x - 160, yy + 40, .38), HV, 234, 0); T.drej(-135, x - 160, yy + 40); T.tekst('Far', x - 120, yy + 54, 44, (24, 40, 54), 'inter-600', 'v'); T.tekst(('man', 'tir', 'ons', 'tor', 'fre', 'i dag')[i], x + 180, yy + 52, 32, (112, 126, 134), 'inter-600', 'h'); T.restore()
        for i in range(6):                                                                             # og navnet bliver dækket, et ad gangen, naar hun siger far
            t0 = 48.413 + .07 * i
            if t > t0 - .05: censur(T, x - 78, 840 + 92 * i + 40, 106, 50, t, t0, -2 + (i % 3) * 2, None, i)
    T.restore(); T.klip(P_(rkasse(x - 58, y - h / 2 + 32, 116, 32, 16)), SO, 236, 2); T.restore()
# ---------------------------------------------------------------- O  saksen
SAX = (540, 1000)
def klinge(T, s, a, h=222, ring=1.):
    """s = -1 / 1. a = grader fra lodret. Saksen staar paa sine to ben: klingen er en halv bjaelke, grebet er roedt papir"""
    x, y = SAX; T.save(); T.flyt(x, y); T.drej(-s * a)
    if ring > 0: T.save(); T.flyt(-s * 62, -128); T.drej(-s * 16); T.stor(ring); q = skia.Path(); q.setFillType(skia.PathFillType.kEvenOdd); q.addPath(rund(0, 0, 76, 92, 16)); q.addPath(rund(0, 0, 42, 58, 14)); T.klip(q, ROED, h - 6, 8); T.restore()
    sort(T, np.array([(-s * 30, -76), (s * 34, -70), (s * 39, 190), (s * 6, 420), (-s * 2, 420), (-s * 4, 0)]), h, 8); T.restore()
def saks_vinkel(t): return 2 + 25 * fj(t - 50.02, 1.5, 6) * (1 - ud(d_(t, 51.76, 51.86))) + 7 * (t > 51.0) * math.exp(-5 * (t - 51.0)) * (t < 51.76) if t > 50.02 else 2
def s_O(T, t):
    vaeg(T, LAERRED, 42); T.klip(sti((-60, 1428), (1140, 1422), (1140, 2000), (-60, 2000)), (168, 158, 144), 20, 5); u = t - 51.83
    for s in (-1, 1):                                                                                  # det roede baand bliver klippet over paa mig
        T.save(); u > 0 and (T.flyt(s * 130 * ud(u / .5), 900 * u * u), T.drej(s * (38 * ud(u / .5)), 540 + s * 560, 1290)); w = 5 * math.sin(6 * toer(t)); T.klip(sti((540 - s * .5, 1262), (540 + s * 300, 1254 + w), (540 + s * 640, 1266), (540 + s * 640, 1324), (540 + s * 300, 1312 + w), (540 - s * .5, 1320)) if s > 0 else sti((540.5, 1262), (540.5, 1320), (240, 1312 - w), (-100, 1324), (-100, 1266), (240, 1254 - w)), ROED, 96, 6); T.restore()
def b_O(T, t):
    if t < 52.56:
        a = saks_vinkel(t); r = max(.01, fj(t - 49.80, 2, 8)) if t > 49.80 else 0; dy = -op_klip(t); T.save(); T.flyt(0, dy); T.drej(nik(t) * .9, 540, 1420); klinge(T, 1, a, 212, r); klinge(T, -1, a, 226, r); T.klip(rund(*SAX, 17, n=14), (176, 182, 186), 238, 4); T.klip(kasse(SAX[0] - 12, SAX[1] - 3, 24, 6), (70, 76, 82), 240, 0); T.restore()
def op_klip(t): return 0
# ---------------------------------------------------------------- P  parret, og LIKE / FOELG / SKRIV paa tre bjaelker
CTA = ((215, 53.087, 'LIKE'), (540, 53.518, 'FØLG'), (865, 53.950, 'SKRIV'))
def s_P(T, t):
    vaeg(T, PETROL)
    for i, x in enumerate((HX, MX)): T.save(); T.drej(nik(t), x, 1560); (P('kryds').tegn(T, x, OY, 108, h=50, dz=9, tyk=3) if i == 0 else pf(T, 'dor', x, OY, 112, h=130)); T.restore()
    bund(T)
def ikon(T, i, x, y, s, f):
    if i == 0: hjerte(T, x, y, s, 0, 244, f)
    elif i == 1: T.klip(sti(*[(x + a * s, y + b * s) for a, b in ((-.28, -1), (.28, -1), (.28, -.28), (1, -.28), (1, .28), (.28, .28), (.28, 1), (-.28, 1), (-.28, .28), (-1, .28), (-1, -.28), (-.28, -.28))]), f, 244, 3)
    else: T.klip(sti(*[(x + a * s, y + b * s) for a, b in ((-1, -.85), (1, -.85), (1, .45), (-.1, .45), (-.55, 1), (-.55, .45), (-1, .45))]), f, 244, 3)
def b_P(T, t):
    if t > TOT - .47: return
    for i, (x, t0, o) in enumerate(CTA):
        A = bjaelke(SAX[0], SAX[1] + 30 + 150 * i, 74, 150, 0, 2, i); B = bjaelke(x, 1330, 300, 104, (-2, 1, -1)[i], 3, i); k = d_(t, 52.50 + .06 * i, 52.74 + .06 * i); z = 1 + .10 * math.exp(-9 * max(0, t - t0)) * (t > t0); q = morf(A, B, k, 0, 30 * (1 - i)); m = q.mean(0); sort(T, (q - m) * z + m, 236, 8); u = (t - t0 + .05) / .12
        if u > 0: T.save(); T.flyt(x, 1330); T.drej((-2, 1, -1)[i]); T.stor(z * (1 + .5 * (1 - ud(u)))); ikon(T, i, -96, 0, 27, ROED); T.ord(o, 36, 30, 70, t, t0, CREME, 242, 190, tyk=3, skaev=1.); T.restore()

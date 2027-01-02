"""Steder 1: omkvaedet (0-27,2 s). Hvert sted er et ark papir s_X(T, t). Bjaelken bliver tegnet ovenpaa alle ark af b_X(T, t)"""
from bj import *
from bj import _lagklip
PO = {}
def P(n):
    if n not in PO: PO[n] = Portraet(n)
    return PO[n]
@functools.lru_cache(64)
def anker(f): return json.load(open(f'{S}/b/tryk/{f}.json'))
def pf(T, f, x, y, d, **k): foto(T, f'{S}/b/tryk/{f}.png', x, y, d / anker(f)[2], **k)
def levende(T, n, t, x, y, d, **k): film(T, n, t, x, y, d / 230, **k)
PETROL, NAVY, MELLEM, HIMMEL, LAERRED, MOERKT = (50, 74, 92), (33, 50, 65), (84, 110, 125), (120, 145, 157), (212, 204, 190), (24, 37, 49)
def bund(T, y=1580, f=(17, 28, 39), h=175, seed=2): r = np.random.default_rng(seed); T.klip(sti((-60, y), *[(x, y + r.uniform(-7, 7)) for x in range(60, 1080, 170)], (1140, y + 4), (1140, 2000), (-60, 2000)), f, h, 6)
def pop(T, x, y, k, sv=2.3, br=9.): z = max(.01, fj(k, sv, br)) if k > 0 else .01; T.flyt(x, y); T.stor(z); T.flyt(-x, -y)
def op(k, fra=1300, v=.20): return (1 - ud(k / v)) * fra if k > 0 else 9999
def fald(T, x, y, u, seed=1, vx=260, op_=320, rot=200):
    if u > 0: r = np.random.default_rng(seed); T.flyt(r.uniform(-1, 1) * vx * u, 2900 * u * u - op_ * u); T.drej(r.uniform(-1, 1) * rot * u, x, y)
# ---------------------------------------------------------------- A  coveret i papir -> hendes ansigt -> halvt hende, halvt ham
CX = lambda x: (x - 500) * 1.45 + 620
CY = lambda y: (y - 500) * 1.45 + 1010
BJ = [(35, 320, 110, 40, -4), (215, 500, 110, 44, -4), (405, 468, 110, 40, -3), (700, 193, 98, 32, 2), (842, 352, 70, 30, 8), (975, 26, 90, 34, -3)]
def tableau(T, t, dejl=True):
    """t < 0 = slutningen af filmen (den samler sig), t > .42 = den falder fra hinanden"""
    u = t - .40; e = 0
    T.save(); T.flyt(0, e); fald(T, 540, 1000, u, 4, 60, -500, 10); P('cover').tegn(T, 620, 1010, 1.45, h=30, dz=7, tyk=3.5); T.restore()
    T.save(); fald(T, 380, 600, u - .03, 7, 260, -350, 50); x, y = CX(332.7), CY(134); pf(T, 'dej', x, y, 50.7 * 1.45, h=110); T.klip(sti((172, 744), (652, 742), (640, 870), (560, 905), (400, 915), (250, 905), (186, 872)), (15, 27, 39), 108, 0); T.restore()
    T.save(); fald(T, 540, -200, u, 9, 0, -600, 10); kabler(T, t, 125); T.restore()
def s_A(T, t):
    vaeg(T, PETROL)
    if .42 < t < 4.3:
        y = 1050 + op(t - .43, 1400, .17) + 7 * puls(t); d = 222; g = blod(d_(t, 4.02, 4.26)) * 1000
        if t < 2.14: P('hun').tegn(T, 540, y, d, h=40, dz=11, tyk=3.5, rot=sv(t, .5, .6))
        else:
            k = d_(t, 2.14, 2.36); rk = ud(k)
            T.save(); T.flyt(-g, 0); T.maske(kasse(-700, 0, 1240, 1990)); P('hun2' if t > 3.02 else 'hun').tegn(T, 540, y, d, h=40, dz=11, tyk=3.5); T.restore()
            T.save(); T.flyt(g, 0); T.maske(kasse(540, 0, 1240, 1990)); pf(T, 'dej2', 540, y, d, h=70); T.restore()
            if k < 1: T.save(); T.maske(kasse(540, 0, 700, 1990)); T.flyt(540, 0); T.stor(max(.02, 1 - rk), 1); T.skaev(0, .25 * rk); T.flyt(-540, 0); P('hun').tegn(T, 540, y, d, h=90, dz=11, tyk=3.5, lys=1 - .35 * rk); T.restore()
    if t > 4.0: par_ens(T, t)
    if t < 1.3: tableau(T, t)
BRIL = np.array([(-1.06, -.34), (1.06, -.34), (1.04, .02), (.86, .36), (.30, .36), (.10, -.02), (-.10, -.02), (-.30, .36), (-.86, .36), (-1.04, .02)])
HX, MX, OY = 292, 800, 945
def nik(t): p, n = takt(t); return 2.6 * (-1) ** n * (1 - 2 * math.exp(-9 * p))
def par_ens(T, t):
    u = t - 7.16
    for i, (x, t0) in enumerate(((HX, 4.06), (MX, 4.12))):
        T.save(); T.flyt(0, op(t - t0, 1300, .2)); fald(T, x, 1000, u - .03 * i, 3 + i, 200, 200, 50); T.drej(nik(t) * kl(t - 4.5), x, 1560)
        (P('kryds').tegn(T, x, OY, 108, h=50, dz=9, tyk=3) if i == 0 else pf(T, 'dor', x, OY, 112, h=130)); T.restore()
    if t < 7.5: T.save(); T.flyt(0, op(t - 4.0, 500, .2)); fald(T, 540, 1700, u, 8, 0, 0, 8); bund(T); T.restore()
def b_A(T, t):
    if t < .40 or t > 30:
        tt = t if t < 30 else t - TOT
        for i, (x, y, b, h, r) in enumerate(BJ):
            q = bjaelke(CX(x), CY(y), b * 1.45, h * 1.45, r, 3, i); a = -.47 + .035 * i
            if tt < a: continue
            if i < 3: A = bjaelke((215, 540, 865)[i], 1330, 300, 104, (-2, 1, -1)[i], 3, i); q = morf(A, q, d_(tt, a, a + .22), .15, 20)
            else: q = q + (0, (1 - ud((tt - a) / .18)) * -900)
            sort(T, q, 190, 6)
    elif t < .92:
        for i, (x, y, b, h, r) in enumerate(BJ):
            if i == 3: sort(T, morf(bjaelke(CX(x), CY(y), b * 1.45, h * 1.45, r, 3, i), bjaelke(540, 1045 + 7 * puls(t), 640, 132, -2), d_(t, .40, .60), .1, -12), 222, 8)
            else: T.save(); fald(T, CX(x), CY(y), t - .40, i, 500, 400, 300); sort(T, bjaelke(CX(x), CY(y), b * 1.45, h * 1.45, r, 3, i), 190, 6); T.restore()
    elif t < 1.66:                                                                                     # den slipper hendes oejne og vender sig: bagsiden er roed
        u = t - .92; T.save(); T.flyt(60 * u, 1500 * u * u * 1.5 - 120 * u); flip(T, 540, 1045, 3.2 * u, lambda bag: sort(T, bjaelke(0, 0, 640, 132, -2), 235, 8, ROED if bag else SO), -2 + 26 * u); T.restore()
    elif t < 4.02: sort(T, bjaelke(540, 1160 + op(t - 1.66, 1600, .17) - 5 * puls(t), 30, 1180, .4, 2), 226, 7)
    elif t < 7.9:
        for i, (x, t0) in enumerate(((HX, 4.369), (MX, 5.619))):
            A = bjaelke(540, 1160, 30, 1180, .4, 2); sv_ = OY - (235 if i else 205); B = bjaelke(x, sv_ + 8 * math.sin(7 * t), 250, 52, -3 + 3 * math.sin(5 * t), 3, i); G = BRIL * 112 * (1 if i == 0 else 1.04) + (x, OY + 2); a = math.radians(nik(t) * kl(t - 4.5)); G = (G - (x, 1560)) @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + (x, 1560)
            q = morf(A, B, d_(t, 4.02, 4.28), 0, 30) if t < 4.3 else morf(B, G, d_(t, t0 - .07, t0 + .07))
            u = t - 7.16; T.save()
            if i == 0 or u < 0: fald(T, x, OY, u - .03 * i, 3 + i, 200, 200, 50)
            else: q = morf(G, bjaelke(*CENS['F1'][:2], CENS['F1'][2], CENS['F1'][3], -2.5, 4), d_(t, 7.16, 7.87), .35, 160)
            sort(T, q, 232, 6)
            if t > t0 + .07 and u < 0: [T.klip(P_(np.array([(a_, -.24), (a_ + .13, -.24), (a_ - .05, .20), (a_ - .18, .20)]) * 112 @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + (x, OY + 2)), (74, 82, 90), 234, 0) for a_ in (-.52, .66)]
            T.restore()
# ---------------------------------------------------------------- C  billederne paa vaeggen vender paa hovedet
def ramme(T, x, y, rot, tegn, i, h=70):
    T.save(); T.flyt(x, y); T.drej(rot); T.klip(kasse(-225, -300, 450, 600, 4, i), (232, 226, 214), h, 8); q = kasse(-190, -262, 380, 500, 2, i); T.klip(q, MELLEM, h - 18, 0); T.save(); T.maske(q); tegn(); T.restore(); T.restore()
def s_C(T, t):
    vaeg(T, NAVY, 5)
    for i, (x, a, b) in enumerate(((284, 7.781, 8.341), (796, 9.092, 9.973))):
        r = -3 + 5 * i; r += (26 if i == 0 else -24) * fj(t - a, 1.8, 4.5) + (154 if i == 0 else -158) * fj(t - b, 1.3, 4.2); yy = 1060 + op(t - 7.26 - .05 * i, 1200, .2)
        ramme(T, x, yy, r, (lambda: P('hun').tegn(T, 0, -14, 92, h=60, dz=6, tyk=2)) if i == 0 else (lambda: levende(T, 'a', t, 0, -20, 96, h=86, tyk=4)), i); T.save(); T.flyt(x, yy); T.drej(-8 + 15 * i); T.klip(kasse(-62, -338, 124, 58, 5, i), (196, 184, 160), 92, 2); T.restore()
# ---------------------------------------------------------------- D  ansigtet i tre strimler, blandet forkert
SKIFT = [(10.90, (0, 1, 0), (0, 0, 0)), (11.244, (0, 1, 1), (-30, 50, 40)), (11.804, (1, 0, 1), (-60, 30, 50)), (12.084, (1, 0, 0), (-44, 44, -58)), (12.544, (0, 1, 1), (24, -26, -18)), (13.065, (1, 0, 1), (16, -22, -6)), (13.60, (0, 1, 0), (-14, 20, -12))]   # kun baandet, der bytter person, flyver: ellers glimter en tredjedel af billedet
GR = [(560, 952), (952, 1150), (1150, 1990)]
def s_D(T, t):
    vaeg(T, (42, 62, 78), 9); n = max([i for i, q in enumerate(SKIFT) if t >= q[0]] + [0]); a, K0, X = SKIFT[n]; k = ud((t - a) / .13); y = 1050 + 5 * puls(t)
    for b, (y0, y1) in enumerate(GR):
        def tegn(hvem, x):
            T.save(); T.flyt(x, 0); T.maske(kasse(-400, y0, 1900, y1 - y0)); (pf(T, 'dej2', 540, y, 222, h=70) if hvem else P('hun2' if b == 2 and os.path.exists(f'{S}/b/port/hun2.json') else 'hun').tegn(T, 540, y, 222, h=40, dz=11, tyk=3.5)); T.restore()
        fra = (-1) ** (b + n)
        ny = n and SKIFT[n - 1][1][b] != K0[b]
        if ny and k < 1: tegn(SKIFT[n - 1][1][b], SKIFT[n - 1][2][b] - fra * 1100 * k)
        tegn(K0[b], X[b] + fra * 1100 * (1 - k) if ny else mix(SKIFT[max(0, n - 1)][2][b], X[b], k))
def b_CD(T, t):
    if 11.0 < t < 14.25:
        n = max([i for i, q in enumerate(SKIFT) if t >= q[0]] + [0]); u = t - 14.02; r = (-1) ** n * 1.6
        for i, y in enumerate((952, 1150)): T.save(); T.flyt(0, op(t - 11.08, 1300, .16)); q = bjaelke(540, y + 5 * puls(t), 1020, 34, r * (1 - 2 * i), 3, i); q = q if u < 0 or i else morf(q, bjaelke(540, 1230, 176, 420, 0, 2), d_(t, 14.02, 14.24), 0, 0); fald(T, 540, y, u if i else 0, 2, 100, 100, 60); sort(T, q, 232, 7); T.restore()
# ---------------------------------------------------------------- E  laebestift og kys
def laeber(T, x, y, s, rot=0., h=150, f=ROED, k=1.):
    """et kys i papir: overlaebe og underlaebe med de smaa streger"""
    T.save(); T.flyt(x, y); T.drej(rot); T.stor(s * k); o = sti((-1.0, .02), (-.62, -.24), (-.22, -.44), (0, -.34), (.22, -.44), (.62, -.24), (1.0, .02), (.5, -.03), (.14, .02), (0, -.02), (-.14, .02), (-.5, -.03)); n = sti((-.92, .09), (-.45, .07), (0, .12), (.45, .07), (.92, .09), (.58, .36), (.22, .50), (-.22, .50), (-.58, .36))
    for q, c in ((o, f), (n, ton(f, 1.06))): _lagklip(T, q, c, h, 5 / s)
    for i, a in enumerate((-.66, -.42, -.2, .02, .24, .44, .68)): T.tryk(sti((a, -.30 + .10 * abs(a)), (a + .035, -.30 + .1 * abs(a)), (a + .02, -.05), (a + .01, -.05)), ton(f, .62)); T.tryk(sti((a - .02, .15), (a + .02, .15), (a + .01, .42 - .22 * abs(a)), (a - .015, .40 - .22 * abs(a))), ton(f, .62))
    T.restore()
KYS = [(16.03, .78, .62, .30, -16), (16.88, -.74, .84, .27, 14)]                                   # paa ham selv, i oejenafstande
KYS2 = [(18.20, 190, 760, 105, -18), (18.42, 905, 840, 112, 14), (18.63, 150, 1120, 96, 8), (18.84, 930, 1180, 120, -12), (18.99, 255, 1420, 104, -24), (19.25, 842, 1480, 108, 20), (19.47, 540, 1330, 190, -7), (19.70, 120, 940, 84, 26), (19.88, 965, 1010, 88, -20), (19.99, 330, 1230, 150, 12), (20.29, 742, 1260, 130, -15), (20.50, 420, 1560, 120, 6), (20.72, 680, 1600, 112, -9)]
def s_E(T, t):
    vaeg(T, MELLEM, 12); d = 205; x, y = 540, 1030; u = t - 15.48
    if u > 0:
        r = nik(t) * .7; T.save(); T.flyt(0, op(u, 1500, .2)); T.drej(r, x, 1700); levende(T, 'a', t, x, y, d, h=90); [laeber(T, x + a * d, y + b * d, s * d, rr, 140, k=max(.01, fj((t - t0 + .05) * 1.5, 2, 9))) for t0, a, b, s, rr in KYS if t > t0 - .05]; T.restore()
    for i, (t0, a, b, s, rr) in enumerate(KYS2):
        k = (t - t0 + .05) / .12
        if k > 0: laeber(T, a, b, s, rr, 170 + 3 * (i % 4), ton(ROED, (1, 1.12, .9)[i % 3]), 1 + .8 * (1 - ud(k)))
def b_E(T, t):
    """bjaelken er hylstret paa en laebestift"""
    k = ud(d_(t, 14.68, 14.86)); u = blod(d_(t, 15.40, 15.75)); x, y, s, r = mix(540, 168, u), mix(1230, 1420, u), mix(1, .74, u), mix(0, -13, u) + (nik(t) * 1.3 if t > 15.7 else 0); q = d_(t, 20.95, 21.18)
    if t > 20.95: return
    T.save(); T.flyt(x, y); T.drej(r); T.stor(s); T.dh = 0
    if k > 0:
        g = 360 * k; T.klip(sti((-58, -200), (-58, -200 - g + 70), (-30, -200 - g - 10), (20, -200 - g - 28), (52, -200 - g + 4), (58, -200 - g + 60), (58, -200)), ROED, 196, 7); T.klip(sti((-34, -210), (-34, -200 - g + 74), (-14, -200 - g + 24), (-2, -210)), (214, 74, 72), 199, 0)
    T.klip(kasse(-74, -262, 148, 80, 2), ton(GULD, .84), 204, 6); sort(T, bjaelke(0, 0, 176, 420, 0, 2), 222, 9); T.klip(kasse(-90, -212, 180, 40, 2), GULD, 226, 5); T.klip(kasse(-62, -160, 15, 330, 2), (62, 66, 72), 223, 0); T.restore()
# ---------------------------------------------------------------- G  glassene paa bardisken vaelter
def glas(T, x, y, rot, piv, fyld, navn, h=90):
    """glas med foden i (x, y). piv = hjoernet, det vaelter om"""
    T.save(); T.flyt(x + piv * GS, y); T.drej(rot); T.stor(GS); T.flyt(-piv, 0); b0, b1, H_ = 92, 116, 262; kx = lambda yy: b0 + (b1 - b0) * (-yy) / H_
    T.klip(sti((-b0, 0), (-b1, -H_), (b1, -H_), (b0, 0)), (122, 150, 162), h, 5); yy = -20 - (H_ - 74) * fyld
    if fyld > .02: T.klip(sti((-b0 + 8, -18), (-kx(yy) + 9, yy), (kx(yy) - 9, yy + 8), (b0 - 8, -18)), ROED, h + 14, 0); T.klip(sti((-b0 + 22, -26), (-kx(yy) + 24, yy + 22), (-kx(yy) + 52, yy + 22), (-b0 + 46, -26)), (208, 66, 62), h + 16, 0)
    if fyld > .5: [(T.save(), T.flyt(a, b), T.drej(r), T.klip(kasse(-32, -32, 64, 64, 4, 3), (206, 220, 224), h + 24, 4), T.restore()) for a, b, r in ((-32, -178, 18), (36, -160, -24))]
    T.klip(sti((b1 - 40, -H_ + 24), (b1 - 20, -H_ + 24), (b0 - 14, -30), (b0 - 30, -30)), (196, 212, 216), h + 30, 0); T.klip(kasse(-62, -112, 124, 62, 3), (236, 230, 219), h + 40, 4); T.tekst(navn, 0, -64, 46, (20, 32, 42)); T.restore()
def sprojt(T, x, y, u, n=16, h=230, seed=0, br=1.):
    if 0 < u < .9:
        for i in range(n): r = np.random.default_rng(i + seed); a = r.uniform(-2.9, -.25); v = r.uniform(500, 1250) * br; T.klip(rund(x + math.cos(a) * v * u, y + math.sin(a) * v * u + 1900 * u * u, r.uniform(8, 24), None, 9, seed=i), (ROED, (206, 56, 54), ROED2)[i % 3], h, 4)
GS = 1.2
GL = [(170, 21.611, 21.95), (620, 22.922, 23.25)]; DISK = 1290
def haeld(t):
    u = t - 21.611; a = 0 if u <= 0 else 41 * min(1, (u / .2) ** 2) - (0 if u < .2 else 7 * math.exp(-7 * (u - .2)) * abs(math.sin(15 * (u - .2))))
    return a + 52 * min(1, (max(0, t - 23.08) / .16) ** 2)                                            # hun laener sig op ad ham, til han ogsaa vaelter
def vaelt(u): return 0 if u <= 0 else 93 * (min(1, (u / .26) ** 2)) + (0 if u < .26 else -9 * math.exp(-7 * (u - .26)) * abs(math.sin(16 * (u - .26))))
def s_G(T, t):
    vaeg(T, NAVY, 15)
    for i, (x, a, b) in enumerate(GL):
        r = haeld(t) if i == 0 else vaelt(t - a) + 5 * math.exp(-8 * (t - 21.8)) * math.sin(22 * (t - 21.8)) * (t > 21.8); T.save(); T.flyt(0, -op(t - 21.02 - .08 * i, 1300, .18)); T.drej(.9 * nik(t) * (r == 0), x, DISK); glas(T, x, DISK, r, 92, .84 * (1 - .8 * d_(t, a + .16, a + .8)), ('HUN', 'JEG')[i]); T.restore()
def draab(T, t):
    """det roede loeber ud over disken og drypper"""
    for i, (x, a, b) in enumerate(GL):
        u = t - a - .22
        if u <= 0: continue
        k = ud(u / 1.1); x0, x1 = x + 170 - 190 * k, x + 210 + 230 * k; T.klip(sti((x0, DISK + 4), (x0 + 22, DISK - 11), ((x0 + x1) / 2, DISK - 15), (x1 - 20, DISK - 10), (x1, DISK + 5), (x1 - 12, DISK + 24), (x0 + 16, DISK + 26)), ROED, 234, 3)
        for j in range(5): r = np.random.default_rng(j + 9 * i); xx = mix(x0 + 30, x1 - 30, (j + .5) / 5) + r.uniform(-10, 10); l = 430 * ud((u - .12 - r.uniform(0, .35)) / r.uniform(1.4, 2.6)) * r.uniform(.5, 1); w = r.uniform(10, 18); l > 4 and T.klip(sti((xx - w - 5, DISK + 8), (xx + w + 5, DISK + 8), (xx + w * .8, DISK + 30 + l * .7), (xx + w * 1.1, DISK + 30 + l), (xx + w * .4, DISK + 30 + l + w), (xx - w * .4, DISK + 30 + l + w), (xx - w * 1.1, DISK + 30 + l), (xx - w * .8, DISK + 30 + l * .7)), ROED, 236, 4)
        sprojt(T, min(x + 380, 1000), DISK - 90, u, 18, 238, 20 * i)
def b_G(T, t):
    A = bjaelke(168, 1420, 130, 310, -13, 2); B = bjaelke(540, DISK + 42, 1240, 84, 0, 3)
    if t < 21.2: sort(T, morf(A, B, d_(t, 20.95, 21.19)), 226, 9); return
    sort(T, B, 226, 9); draab(T, t)
# ---------------------------------------------------------------- H  de ligger begge to og flyder
def boelge(T, y, t, f, h, a=22, l=300, p=0., v=1.): T.klip(sti((-80, 2000), *[(x, y + a * math.sin(2 * math.pi * x / l + p + v * toer(t) * 4) + .4 * a * math.sin(2 * math.pi * x / (l * .47) - v * 5 * toer(t))) for x in range(-80, 1170, 50)], (1160, 2000)), f, h, 7)
def s_H(T, t):
    vaeg(T, (40, 60, 76), 18); n = 1 - ud((t - 24.98) / .55); y = 1150 + 800 * n; boelge(T, y - 46, t, ROED2, 70, 24, 420, .5, .7)
    for i, (x, f) in enumerate(((296, 1.0), (796, .9))):
        yy = y - 150 + 20 * math.sin(4.2 * toer(t) + 2.2 * i); r = (-1) ** i * (13 + 7 * math.sin(3.4 * toer(t) + i)); T.save(); T.drej(r, x, yy + 150); (P('hun').tegn(T, x, yy, 112, h=92, dz=6, tyk=3) if i == 0 else pf(T, 'dej', x, yy, 108, h=130)); T.restore()
    boelge(T, y + 40, t, ROED, 168, 24, 340, 2., -1.)
    for i, (x, v) in enumerate(((120, 1.), (560, 1.3), (960, .8))): T.save(); T.flyt(x + 26 * math.sin(t * 2 + i), y + 110 + 16 * math.sin(3 * toer(t) + 2 * i)); T.drej(20 * math.sin(2.1 * toer(t) + i)); T.klip(kasse(-50, -50, 100, 100, 6, i), (202, 217, 222), 186, 6); T.klip(kasse(-30, -34, 20, 62, 3, i), (232, 240, 241), 188, 0); T.restore()
    boelge(T, y + 160, t, (204, 54, 52), 206, 26, 380, 3.6, 1.2)
def b_H(T, t):
    y = mix(DISK + 42, 1196, ud((t - 24.98) / .4)); r = 7 * math.sin(3.1 * toer(t)) * kl(t - 25); A = bjaelke(540, y, 1240 - 760 * ud((t - 24.98) / .3), 84, r, 3)
    if t > 26.98: A = morf(A, bjaelke(*DOER, 0, 2), d_(t, 26.98, 27.24), .1, -40)
    sort(T, A, 236, 9)
DOER = (540, 1275, 132, 246)
# noegleordenes bjaelker: FUCKED staar midt for med grundlinjen y og stoerrelsen st: bjaelken daekker U, C og K
def _cens(o, i0, i1, y, st, x=540, maks=900, sp=.012):
    B = [bogstav(c, 400)[1] / 400 for c in o]; b = sum(B) + sp * (len(o) - 1); st = min(st, min(maks, 870) / b); X = x - b * st / 2; p = np.r_[0, np.cumsum(np.array(B) + sp)] * st + X; return ((p[i0] + p[i1]) / 2, y - .43 * st, p[i1] - p[i0] + 18, .60 * st)
CENS = {'F1': _cens('FUCKED', 1, 4, 560, 330), 'F2': _cens('FUCKED', 1, 4, 560, 330), 'B': _cens('BENENE', 1, 5, 560, 330)}

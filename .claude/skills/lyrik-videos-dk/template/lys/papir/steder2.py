"""Beatet skifter, det bliver nat, og arket naar til Roskilde"""
from verden import *
from verden import _tyk as tyk_
from steder1 import GY, boble, snakker, haand, solen, boelger, aeske, lygte, sproejt
import seddel, faelles, json
BLAEK = (40, 37, 35); PAP = (243, 239, 231)
def skift(t, a=27.2): return CREME if t > a else BLAEK
# ---------------------------------------------------------------- 7: larmen i skraldespanden
def spand(T, t, x):
    u = toer(t); T.klip(sti((x - 210, 1000), (x + 210, 1000), (x + 176, 1560), (x - 176, 1560)), (58, 54, 51), 90, 0); lk = kl((t - 23.86) / .10); b = t - 23.95; ry = 5 * math.exp(-6 * b) * math.sin(38 * b) if b > 0 else 0
    for i, (dx, o, t1, r0) in enumerate(((-60, 'BLA', 21.95, 30), (70, 'BLA', 22.33, -40), (-30, 'PSST', 22.62, 70), (40, 'BLA', 21.62, -25))):
        q = (t - t1 + .5) / .62
        if 0 < q < 1.25: y = 150 + 1050 * q * q; s = .95 - .28 * kl(q); T.save(); T.flyt(x + dx * (2.6 - 1.7 * kl(q)), y); boble(T, 0, 0, s, o, CREME, 130, 1, r0 * q + 6 * math.sin(6 * u)); T.restore()
    for i, c in enumerate('LARM'):
        q = (t - 23.32 - .10 * i) / .34
        if -2.2 < q < 1.2: p, w = bogstav(c, 320.); X = x + (-262, -98, 84, 288)[i]; y = 520 if q < 0 else 520 + 900 * q * q; e = kl(q); T.save(); T.flyt(mix(X, x + (-40, 30, -20, 30)[i], e), y); T.drej(3 * (-1) ** i + 60 * e * (-1) ** i, 0, -140); T.stor(1 - .45 * e); k = kl((t - 22.62 - .05 * i) / .12); T.stor(max(.01, k)); T.klip(p, BLAEK, 126, 7); T.restore()
    T.save(); T.drej(ry * .5, x, 1560); T.klip(sti((x - 224, 1040), (x + 224, 1040), (x + 184, 1580), (x - 184, 1580)), MIDT, 168, 9); [T.klip(kasse(x - 190 + 80 * i + 6, 1080, 22, 440, 2), ton(MIDT, .84), 172, 3) for i in range(5)]; T.klip(kasse(x - 240, 1006, 480, 50, 3), ton(MIDT, 1.1), 178, 7); T.ordtryk('LARM TAK', x, 1330, 92, CREME)
    T.save(); T.flyt(x - 236, 1010); T.drej(-104 * (1 - ind(lk)) + ry); T.klip(sti((-14, 0), (30, -70), (440, -70), (490, 0)), OR, 196, 9); T.klip(sti((190, -70), (200, -112), (270, -112), (282, -70)), OR2, 200, 6); T.restore(); T.restore()
    if t > 23.95: T.ord('RO', x, 560, 420, t, 24.02, BLAEK, 200, 600, 'fald')
# ---------------------------------------------------------------- 8: byen om natten: KBH er tre huse
def kbh(T, t, x):
    ned = blod(d_(t, 26.0, 28.0)); T.save(); T.maske(kasse(x - 1200, -600, 2400, 2104)); solen(T, x + 40, 560 + 1240 * ned, 190, t, 1, 26, .2 * puls(t)) if ned < 1 else None; T.restore()
    m = blod(d_(t, 27.8, 28.7)); T.klip(sti(*bue(x + 300, 1100 - 700 * m, 120, -1.2, 2.6, 12), *[(x + 300 + 34 + 112 * math.cos(a), 1100 - 700 * m - 30 + 112 * math.sin(a)) for a in np.linspace(2.5, -1.1, 10)]), CREME, 32, 6) if m > 0 else None
    r = np.random.default_rng(11)
    for i, (c, t0, f) in enumerate((('K', 25.62, MIDT), ('B', 25.80, LYS), ('H', 26.02, MIDT))):
        q, b = bogstav(c, 740.); k = kl(fj(t - t0, 1.6, 6), 0, 1.10); X = x + (-338, 0, 338)[i]; F = mix3_(f, (104, 99, 94) if i % 2 else (84, 79, 75), nat(t))
        if t < t0: continue
        T.save(); T.flyt(X, GY + 20); T.rejs(0, 0, k); T.stor(306 / b, 1.0); T.klip(q, F, 112 + 6 * i, 13); T.maske(q)
        for a in range(12):
            for d in range(12):
                wx, wy = -232 + 42 * a, -622 + 52 * d; on = t > 27.23 + r.random() * 1.6 and r.random() < .5; on = on if t < SKIFT else (11 - d) < 11.5 * (.30 + .70 * ((math.sin(12.9898 * (a // 2 + 4 * i) + 78.233 * takt(t)[1]) * 43758.5453) % 1)) * math.exp(-1.7 * takt(t)[0]); s = kasse(wx, wy, 19, 29, 1, a * 3 + d); T.klip(s, (252, 158, 74) if on else ton(F, .62), 104 + 6 * i, 0); on and T.glo(s, OR, .75 + .25 * puls(t))
        T.restore()
    for i in range(6): X = x - 618 + 226 * i + 10; T.klip(rund(X, 1540, 44 + 12 * (i % 2), 40, 9, seed=i), mix3_((112, 110, 100), (44, 43, 40), nat(t)), 150, 6)
    lygte(T, x - 520, 160, 760); lygte(T, x + 520, 160, 760)
def mix3_(a, b, k): return tuple(int(mix(p, q, k)) for p, q in zip(a, b))
# ---------------------------------------------------------------- 9: bitter
def bitter(T, t, x):
    k = kl(d_(t, 29.75, 30.85)); y = 1080; ry = 4 * math.exp(-6 * max(0, t - 30.15)) * math.sin(40 * (t - 30.15)) * (t > 30.15); T.save(); T.drej(ry, x, y + 300)
    T.klip(sti((x - 380, 1500), (x + 380, 1500), (x + 300, 1580), (x - 300, 1580)), MOERK, 110, 8); T.klip(rund(x, y, 330, 326, 26, sk=.006), CREME, 128, 12)
    for i in range(10): a = i * math.pi / 5 + .2; T.klip(sti((x + 36 * math.cos(a), y + 36 * math.sin(a)), (x + 290 * math.cos(a - .23), y + 290 * math.sin(a - .23)), (x + 304 * math.cos(a), y + 304 * math.sin(a)), (x + 290 * math.cos(a + .23), y + 290 * math.sin(a + .23))), OR3, 134, 4)
    # skraellen: en spiral, der falder af
    n = 46; P = []; Q = []
    for i in range(n): a = -2.4 + i * .27; u = i / n; off = max(0, u - (1 - k)) * 1.5; r = 342 - 70 * u; rr = 74; cx, cy = x + r * math.cos(a) * (1 + .3 * off), y + r * math.sin(a) + 900 * off ** 1.6; P.append((cx + rr * .5 * math.cos(a), cy + rr * .5 * math.sin(a))); Q.append((cx - rr * .5 * math.cos(a), cy - rr * .5 * math.sin(a)))
    for i in range(0, n - 2, 2): T.klip(sti(*P[i:i + 3], *Q[i:i + 3][::-1]), ton(OR, 1.0 if i % 4 else .94), 150 + i, 5)
    s = kl((t - 30.02) / .12); e = 1 - .75 * s
    for sd in (-1, 1): T.klip(rund(x + sd * 104, y - 40, 62, 62 * max(.16, e), 12), PAP, 206, 5); T.klip(rund(x + sd * 104 + 14 * sd * s, y - 36, 26, 26 * max(.3, e), 9), SORT, 210, 0); T.save(); T.flyt(x + sd * 104, y - 120 + 34 * s); T.drej(sd * (-6 + 30 * s)); T.klip(kasse(-70, -14, 140, 28, 3), SORT, 212, 4); T.restore()
    m = [(x - 90, y + 116), (x - 50, y + 88 + 22 * (1 - s)), (x, y + 80 + 44 * (1 - s)), (x + 50, y + 88 + 22 * (1 - s)), (x + 90, y + 116), (x + 56, y + 128), (x, y + 108 + 50 * (1 - s)), (x - 56, y + 128)]; T.klip(sti(*m), SORT, 208, 3); T.restore()
    T.ord('BITTER', x, 520, 330, t, 30.15, CREME, 214, 900, 'fald')
# ---------------------------------------------------------------- 10: naesen
def naese(T, t, x):
    l = 230 + 700 * ind(d_(t, 30.98, 32.10)) ** .55 if t > 30.98 else 230; y = 1110; bob = 6 * math.sin(20 * t) * d_(t, 31.0, 31.4)
    T.klip(sti((x - 560, 1540), (x - 540, 1290), (x - 330, 1240), (x - 90, 1250), (x + 60, 1360), (x + 90, 1540)), KUL, 120, 10); T.klip(sti((x - 250, 1240), (x - 130, 1240), (x - 60, 1400), (x - 150, 1540), (x - 260, 1400)), CREME, 126, 5); T.klip(sti((x - 205, 1270), (x - 150, 1268), (x - 120, 1450), (x - 170, 1530), (x - 215, 1450)), MIDT, 132, 5)
    T.klip(sti((x - 400, 760), (x - 250, 640), (x - 40, 650), (x + 40, 760), (x + 44, 880), (x + 70, 960), (x + 40, 1050), (x + 60, 1100), (x + 20, 1160), (x + 10, 1230), (x - 120, 1290), (x - 280, 1260), (x - 400, 1060)), (172, 152, 134), 140, 11); T.klip(sti((x - 420, 1000), (x - 440, 720), (x - 260, 590), (x - 20, 600), (x + 60, 720), (x - 60, 730), (x - 230, 760), (x - 310, 900), (x - 320, 1020)), (54, 48, 45), 152, 8); T.klip(rund(x - 250, 960, 44, 62, 9), (150, 130, 114), 150, 6)
    T.klip(rund(x - 34, 850, 44, 40, 11), PAP, 150, 3); T.klip(rund(x - 16, 852, 18, 20, 8), SORT, 152, 0); T.klip(sti((x - 90, 780), (x + 30, 758), (x + 34, 784), (x - 86, 806)), (54, 48, 45), 156, 5); T.klip(sti((x - 60, 1130), (x + 40, 1112), (x + 34, 1150), (x - 40, 1160)), (70, 40, 34), 146, 0)
    yy = 960 + bob; T.klip(sti((x + 10, 880), (x + 40 + l, yy - 30), (x + 72 + l, yy), (x + 40 + l, yy + 34), (x + 20, 1030), (x - 10, 960)), OR, 186, 10); [T.streg(sti((x + 160 + 210 * i, yy - 60 + 5 * i), (x + 150 + 210 * i, yy + 50 - 4 * i), luk=False), OR2, 5) for i in range(int(l // 240))]
    for i, c in enumerate('LØGN'):
        t0 = 31.13 + .09 * i; k = t - t0 + .05
        if k > 0: q, b = bogstav(c, 356.); X = x + 225 + 192 * i; e = ud(k / .13); T.save(); T.flyt(X, yy - 34 - 160 * (1 - e) + 5 * i * 0); T.drej((-1) ** i * 3 + 8 * (1 - e), 0, 0); T.klip(q, CREME, 206, 8); T.restore()
# ---------------------------------------------------------------- 11: historierne: en pop op-bog
def bog(T, t, x):
    o = kl(fj(t - 32.22, 1.0, 6.5), 0, 1.06); y = 1450
    T.klip(sti((x - 470, y - 40), (x, y - 10), (x + 470, y - 40), (x + 540, y + 170), (x, y + 200), (x - 540, y + 170)), KUL, 108, 12)
    T.save(); T.flyt(x, 0); v = mix(-.96, 1, kl(o))                                     # forsiden vender om ryggen
    T.klip(sti((0, y - 20), (450, y - 50), (512, y + 146), (0, y + 176)), PAP, 122, 8)
    if t > 32.0: T.stor(1, 1); L = sti((0, y - 20 - 420 * math.sin(math.pi * kl(o)) * .4), (-450 * v, y - 50 - 420 * math.sin(math.pi * kl(o))), (-512 * v, y + 146 - 300 * math.sin(math.pi * kl(o))), (0, y + 176)); T.klip(L, PAP if v > 0 else OR, 126, 8)
    T.restore(); f = lambda a, d: kl(fj(t - a, 1.7, 6), 0, 1.12)
    def op(a, dx, dy, tegn):
        k = f(a, 0)
        if t > a: T.save(); T.flyt(x + dx, y + dy); T.rejs(0, 0, k); tegn(); T.restore()
    def slot():
        for a, w, hh in ((-250, 110, 520), (250, 110, 480), (0, 170, 640)):
            T.klip(sti((a - w, 0), (a - w, -hh + 60), *[p for i in range(4) for p in ((a - w + 2 * w * i / 4, -hh), (a - w + 2 * w * (i + .55) / 4, -hh), (a - w + 2 * w * (i + .55) / 4, -hh + 34), (a - w + 2 * w * (i + 1) / 4, -hh + 34))], (a + w, -hh + 60), (a + w, 0)), OR if a == 0 else OR2, 170 if a == 0 else 158, 9); T.klip(sti((a - w * .8, -hh - 6), (a, -hh - 230), (a + w * .8, -hh - 6)), CREME, 162, 7) if a else T.klip(sti((a - w * .7, -hh - 6), (a, -hh - 210), (a + w * .7, -hh - 6)), CREME, 176, 7); [T.klip(kasse(a - 16 + d, -hh + 100 + 130 * j, 32, 66, 2), (70, 30, 12), 150, 0) for j in range(3) for d in ((-50, 50) if a == 0 else (0,))]
        T.klip(sti((-56, 0), (-56, -120), (-30, -160), (30, -160), (56, -120), (56, 0)), (52, 26, 14), 154, 0)
    pp = takt(t); da = lambda i: 1 + (.035 * (-1) ** (pp[1] + i) * (1 - 2 * math.exp(-16 * pp[0]))) * (t > 33.0)
    T.save(); T.stor(1, da(0), py=y - 10); op(32.44, 0, -10, slot); T.restore()
    [T.klip(sti((x + a, yy), (x + a + 84, yy + 24 + 9 * math.sin(10 * toer(t) + a)), (x + a, yy + 50)), CREME, 184, 4) for a, yy in ((0, y - 960 + 90),) if t > 32.95]
    op(32.62, -340, 60, lambda: (T.klip(sti((-90, 0), (-100, -180), (-40, -300), (0, -190), (50, -330), (100, -170), (90, 0)), MIDT, 190, 7))); op(32.72, 350, 70, lambda: (T.klip(sti((-80, 0), (-90, -140), (-30, -250), (20, -160), (60, -270), (100, -130), (90, 0)), MIDT, 190, 7)))
    op(32.86, 130, 110, lambda: figur(T, 0, 0, 34, 'kasket', (((-.6, -.9), (-1.0 + .3 * math.sin(14 * toer(t)), -1.9)), ((.6, -.9), (1.0 + .3 * math.sin(14 * toer(t)), -1.9))), .3, KUL, MOERK, 206, hop=26 * abs(math.sin(math.pi * pp[0] / B2))))
    def ulv(): T.klip(sti((-150, 0), (-150, -90), (-196, -170), (-120, -130), (40, -140), (96, -196), (100, -230), (126, -196), (150, -236), (160, -190), (214, -150), (160, -132), (120, -96), (110, 0), (80, 0), (74, -76), (-90, -70), (-110, 0)), BLAEK, 204, 7); T.klip(rund(148, -176, 9, 8, 6), OR, 206, 0)
    op(33.05, -190 + 90 * d_(t, 33.3, 33.9), 120 - 16 * abs(math.sin(math.pi * pp[0] / B2)), ulv)
    T.ord('HISTORIER', x, 440, 280, t, 32.44, CREME, 214, 930, 'fald')
# ---------------------------------------------------------------- 12: landet er en maskine
DK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dk.json')))
@functools.lru_cache(4)
def danmark(s, eps=.012):
    q = skia.Path()
    for u in DK:
        a = cv2.approxPolyDP(f32(u)[:, None], eps, True)[:, 0]
        if len(a) < 3: continue
        if a[:, 0].min() > 2.2: a = a - a.mean(0) + f32((1.42, -1.12))          # Bornholm i sin egen ramme, som paa rigtige kort
        q.moveTo(*(float(v) for v in a[0] * s)); [q.lineTo(*(float(v) for v in p * s)) for p in a[1:]]; q.close()
    return q
def lap(T, x, y, b, h, v=1000, **k):
    px, py = faelles.ark(int(1082 * seddel.BR.get(v, 1.)), 460, x, y, b * seddel.BR.get(v, 1.), **{**k, 'n': (10, 2)})[:2]; px, py = np.asarray(px), np.asarray(py); P = [(float(a), float(c)) for a, c in zip(px[0], py[0])] + [(float(a), float(c)) for a, c in zip(px[-1][::-1], py[-1][::-1])] if px.ndim == 2 else None
    seddel.en(T.a, x, y, b, v, **k)
    if P: q = sti(*P); [c.drawPath(q, p) for c, p in ((T.z, skia.Paint(AntiAlias=True, Color=skia.Color(h, h, h))), (T.e, skia.Paint(Color=skia.ColorBLACK)), (T.x, skia.Paint(Color=0xFFE6E6E6)))]
def tandhjul(T, x, y, r, n, a, f, h):
    p = []
    for i in range(n):
        for d, rr in ((-.32, r * .84), (-.18, r), (.18, r), (.32, r * .84)): g = a + (i + d) * 2 * math.pi / n; p.append((x + rr * math.cos(g), y + rr * math.sin(g)))
    T.klip(sti(*p), f, h, 7); T.klip(rund(x, y, r * .32, r * .32, 10), ton(f, .5), h - 10, 0)
def maskine(T, t, x):
    p, n = takt(t); g = (n + ud(p / .16)) * .35; ryst = 4 * math.exp(-9 * p); T.save(); T.flyt(x + ryst * (-1) ** n, 0)
    for i, a in enumerate((34.30, 34.56, 34.80, 35.10)):
        q = (t - a + .16) / .42
        if 0 < q < 1.3 and 1: yy = mix(230, 800, q) if q < 1 else 800 + 300 * (q - 1); T.save(); T.maske(kasse(-700, -400, 1400, 1150)); lap(T, -10 + (-40, 30, -20, 40)[i] * (1 - q), yy, 400, 120, (1000, 500, 1000, 200)[i], rx=30 * (1 - q), ry=70 * (1 - q) * (-1) ** i, rz=90 - 60 * (1 - kl(q)) * (-1) ** i, boej=.08 * (1 - kl(q)), fase=6 * t); T.restore()
    tandhjul(T, -440, 940, 150, 12, g, LYS, 88); tandhjul(T, 450, 1200, 180, 14, -g * .86, MIDT, 88)
    T.klip(kasse(-400, 760, 800, 760, 5), MOERK, 110, 12); T.klip(sti((-250, 762), (-170, 690), (170, 690), (250, 762)), KUL, 128, 8); T.klip(kasse(-140, 700, 280, 26, 2), SORT, 96, 0)
    T.save(); T.flyt(-60, 988); T.klip(danmark(142), CREME, 132, 6); T.streg(kasse(142, -214, 122, 112, 1), CREME, 5); T.restore()
    T.save(); T.flyt(400, 960); T.drej(g * 57.3 * 1.2); T.klip(lem((0, 0), (0, -170), 20, 17), LYS, 150, 6); T.klip(rund(0, -176, 38, 38, 10), OR, 168, 7); T.restore(); T.klip(rund(400, 960, 38, 38, 10), KUL, 160, 6)
    for i, (o, a) in enumerate((('RENTER', 35.74), ('GEBYR', 36.10), ('GÆLD', 36.60))):
        k = kl(fj(t - a + .05, 1.7, 7), 0, 1.15); X = -262 + 262 * i; T.klip(kasse(X - 118, 1240, 236, 92, 2), SORT, 92, 0)
        if t > a - .05: T.save(); T.flyt(X, 1332); T.drej(3 * math.sin(9 * t + i) * math.exp(-3 * (t - a))); T.stor(k); T.klip(kasse(-126, -104, 252, 108, 4), OR, 176, 7); T.ordtryk(o, 0, -22, 82 if len(o) < 6 else 74, CREME); T.restore()
        else: T.klip(kasse(X - 112, 1244, 224, 84, 2), ton(MOERK, .8), 116, 5)
    T.klip(kasse(-330, 1390, 660, 60, 3), SORT, 90, 0)
    for i in range(7):
        a = 35.80 + .19 * i; q = t - a
        if 0 < q < 1.6: X = -230 + 78 * i; yy = 1410 + 60 * ud(q / .2) + 900 * max(0, q - .16) ** 2; T.save(); T.maske(kasse(-900, 1418, 1800, 900)); T.flyt(X + 180 * (q) * (-1) ** i * .4, yy); T.drej((-1) ** i * 26 * q); T.klip(kasse(-92, -60, 184, 118, 3), PAP, 186 + i * 3, 5); T.klip(kasse(-92, 22, 184, 36, 2), OR, 187 + i * 3, 0); T.tekst('AT BETALE', 0, -26, 30, BLAEK, 'barlow-condensed-800'); T.tekst(('149,-', '395,-', '1.250,-', '79,-', '2.400,-', '49,-', '995,-')[i], 0, 14, 40, BLAEK, 'anton'); T.restore()
    T.restore(); T.ord('REGNINGEN', x, 430, 270, t, 35.20, CREME, 214, 930, 'fald')
# ---------------------------------------------------------------- 13: prisen og færgen over Kattegat
def kattegat(T, t, x):
    X = 17690; k = kl(fj(t - 37.15, 1.3, 5), 0, 1.2); u = max(0, t - 37.3); pris = [49, 79, 99, 149, 199, 249][min(5, int(u / .10))]; vv = 5 * math.sin(5 * t) * math.exp(-.8 * u)
    T.save(); T.flyt(X, 560); T.drej(vv - 6); T.streg(sti((0, -900), (0, 8), luk=False), CREME, 6); T.klip(sti((-190, 90), (0, -30), (190, 90), (190, 560), (-190, 560)), OR, 150, 10); T.klip(rund(0, 40, 24, 24, 10), SORT, 120, 0); T.ordtryk(str(pris), 0, 380, 250 if pris < 100 else 214, CREME); T.ordtryk('KR.', 0, 490, 90, CREME); T.streg(sti((-120, 150), (120, 150), luk=False), CREME, 7); T.restore()
    x0, x1 = 16960, 19000; boelger(T, t, x0, x1, 1290, (92, 90, 90), 96, 20, .8, 1); fx = 17700 + 780 * (1 - math.exp(-1.2 * max(0, t - 37.3))); y = 1370 + 9 * math.sin(3.1 * toer(t)); T.save(); T.flyt(fx, y); T.drej(1.6 * math.sin(2.4 * toer(t)))
    T.klip(sti((-560, -60), (520, -60), (640, -150), (560, 150), (-500, 150)), CREME, 132, 11); T.tryk(sti((-548, 10), (598, 10), (584, 60), (-536, 60)), OR); T.klip(kasse(-460, -190, 800, 134, 4), PAP, 124, 9); T.klip(kasse(-380, -300, 560, 114, 4), CREME, 118, 8); T.klip(sti((60, -400), (230, -390), (262, -298), (60, -298)), PAP, 114, 7); T.klip(kasse(86, -374, 140, 36, 2), SORT, 108, 0)
    [T.klip(kasse(-430 + 74 * i, -152, 42, 44, 2), (250, 170, 90) if i % 3 else BLAEK, 116, 0) for i in range(10)]; [T.glo(kasse(-430 + 74 * i, -152, 42, 44, 2), OR, .4) for i in range(10) if i % 3]; [T.klip(kasse(-350 + 76 * i, -262, 40, 38, 2), BLAEK, 110, 0) for i in range(5)]
    T.klip(sti((-250, -298), (-236, -430), (-110, -430), (-120, -298)), OR, 126, 9); T.klip(kasse(-246, -440, 140, 34, 2), BLAEK, 130, 6)
    for i in range(4): a = -330 + 150 * i; T.save(); T.maske(kasse(-1000, -1000, 3000, 946)); T.restore()
    q = t - 39.41
    if q > 0:
        for i in range(34): r = np.random.default_rng(i + 60); a = -math.pi / 2 + r.uniform(-.75, .75); v = r.uniform(900, 2300); d = (1 - math.exp(-2.6 * q)) / 2.6; bx = -178 + v * d * math.cos(a) - 420 * q * 0; by = -430 + v * d * math.sin(a) + 330 * q * q; T.save(); T.flyt(bx, by); T.drej(r.uniform(-400, 400) * q); T.stor(math.cos(r.uniform(5, 14) * q + i), 1); T.klip(kasse(-20, -13, 40, 26, 3, i), (OR, OR3, CREME)[i % 3], 200 + i % 9, 3); T.restore()
    else:
        for i in range(4): w = (t * .9 + i / 4) % 1; T.klip(rund(-178 - 300 * w, -470 - 210 * w, 34 + 70 * w, 28 + 52 * w, 9, seed=i), LYS, 104, 5)
    T.restore(); boelger(T, t, x0, x1, 1470, (70, 68, 69), 160, 24, 1.2, 2); boelger(T, t, x0, x1, 1590, (52, 50, 51), 196, 26, 1.6, 3)
    maager(T, t - 38.2, 17820, 860, 4, 260, 120, 8, CREME)
    [T.klip(sti((a, 1486), (a + 110, 1486), (a + 110, 2300), (a, 2300)), LYS, 214, 10) for a in (16880, 18970)]; T.ord('KATTEGAT', 18390, 560, 290, t, 38.02, CREME, 150, 890, 'fald')
# ---------------------------------------------------------------- 14: toget fra Valby til Roskilde
def perron(T, x, navn, t, t0, h=170, y=700, sk=1.):
    k = kl(fj(t - t0 + .14, 1.7, 7), 0, 1.12)
    if k <= 0: return
    T.save(); T.flyt(x, y); T.stor(k * sk); b = 800; T.klip(kasse(-b / 2, -250, b, 290, 4), CREME, h, 10); T.klip(kasse(-b / 2 + 16, -234, b - 32, 258, 3), BLAEK, h + 4, 0); st = min(250, 720 / sum(bogstav(c, 400)[1] / 400 for c in navn)); T.ordtryk(navn, 0, -105 + st * .43, st, CREME); T.restore()
    for s in (-1, 1): T.klip(kasse(x + s * 300 * sk - 10, y + 20, 20, 1500 - y, 2), LYS, h - 40, 5)
def domkirke(T, x, k, f=LYS):
    if k <= 0: return
    T.save(); T.flyt(x, GY + 10); T.rejs(0, 0, k)
    T.klip(sti((60, 0), (60, -330), (110, -420), (520, -420), (560, -330), (560, 0)), ton(f, .8), 70, 8); [T.klip(sti((110 + 90 * i, -40), (110 + 90 * i, -240), (134 + 90 * i, -280), (158 + 90 * i, -240), (158 + 90 * i, -40)), (250, 160, 80), 58, 0) for i in range(5)]; [T.glo(kasse(110 + 90 * i, -240, 48, 200, 1), OR, .35) for i in range(5)]
    for a in (-150, 50): T.klip(kasse(a - 72, -520, 144, 520, 3), f, 86, 9); T.klip(sti((a - 80, -518), (a - 22, -660), (a, -1010), (a + 22, -660), (a + 80, -518)), ton(f, .62), 92, 8); [T.klip(sti((a - 40 + 50 * i, -300 - 130 * j), (a - 40 + 50 * i, -370 - 130 * j), (a - 25 + 50 * i, -392 - 130 * j), (a - 10 + 50 * i, -370 - 130 * j), (a - 10 + 50 * i, -300 - 130 * j)), ton(f, .36), 74, 0) for i in range(2) for j in range(2)]
    T.klip(sti((-78, 0), (-78, -400), (-50, -470), (-22, -400), (-22, 0)), ton(f, .9), 80, 6); T.restore()
def tog(T, t, x):
    perron(T, 19900, 'VALBY', t, 40.65, y=640); T.save(); domkirke(T, 21610, kl(fj(t - 41.42, 1.5, 6), 0, 1.1)); T.restore(); perron(T, 21085, 'ROSKILDE', t, 41.30, y=560, sk=.84)
    fx = 20150 + 1080 * blod(d_(t, 40.84, 41.60)) + 1500 * ind(d_(t, 41.75, 42.45)); g = fx * .02
    T.klip(kasse(19080, 1512, 3300, 20, 1), LYS, 120, 5); T.save(); T.flyt(fx, 1500 - 3 * abs(math.sin(11 * t)))
    for v in range(2):
        a = -760 * v; b = 740; T.klip(sti((a - b / 2, -20), (a - b / 2, -380), (a + b / 2 - (150 if v == 0 else 0), -380), (a + b / 2 - (20 if v == 0 else 0), -210), (a + b / 2, -120), (a + b / 2, -20)), CREME, 150, 11); T.tryk(sti((a - b / 2, -120), (a + b / 2, -120), (a + b / 2, -50), (a - b / 2, -50)), OR)
        for i in range(4 if v == 0 else 5): q = kasse(a - b / 2 + 36 + 138 * i, -330, 104, 116, 3); T.klip(q, (252, 170, 92), 136, 0); T.glo(q, OR, .32); T.klip(sti((a - b / 2 + 60 + 138 * i, -214), (a - b / 2 + 60 + 138 * i, -262), (a - b / 2 + 76 + 138 * i, -290), (a - b / 2 + 100 + 138 * i, -290), (a - b / 2 + 116 + 138 * i, -262), (a - b / 2 + 116 + 138 * i, -214)), BLAEK, 138, 0) if (i + v) % 2 else None
        if v == 0: T.klip(sti((b / 2 - 176, -336), (b / 2 - 138, -336), (b / 2 - 34, -200), (b / 2 - 176, -200)), BLAEK, 138, 0); T.klip(rund(b / 2 - 34, -84, 15, 15, 9), PAP, 156, 3); T.glo(rund(b / 2 - 34, -84, 15, 15, 9), (255, 226, 180), 1.)
        for w in (-250, -160, 160, 250): T.klip(rund(a + w, 0, 40, 40, 12, a0=g), BLAEK, 158, 6); T.klip(rund(a + w, 0, 14, 14, 6, a0=g), LYS, 160, 0)
        T.klip(kasse(a - b / 2 - 24, -90, 30, 40, 2), BLAEK, 140, 5) if v < 1 else None; T.logo('dsb', a - 250, -85, 96)
    T.restore()
    if 41.7 < t < 43.55: flyver(T, t)
def flyver(T, t):
    """arket foldet som papirflyver"""
    k = d_(t, 41.70, 43.44); e = blod(k); X = mix(21350, 23180, e); Y = 1260 - 760 * math.sin(math.pi * min(1, k * .92)) + 90 * k; dx = 1; r = -26 * math.cos(math.pi * min(1, k * 1.0)) + 8 * math.sin(7 * t); s = 250 * (.7 + .5 * math.sin(math.pi * k))
    T.save(); T.flyt(X, Y); T.drej(r); T.stor(s / 200); T.klip(sti((230, 0), (-190, -96), (-120, -8)), OR3, 214, 5); T.klip(sti((230, 0), (-120, -8), (-150, 66)), OR2, 206, 5); T.klip(sti((230, 0), (-150, 66), (-80, 10), (-210, 40)), OR, 218, 5); T.restore()
# ---------------------------------------------------------------- 15: Orange Scene
def publikum(T, t, x0, x1, y, s, f, h, seed, op=.6, banner=0):
    p, n = takt(t); r = np.random.default_rng(seed); X = x0
    while X < x1:
        a = r.uniform(.85, 1.15) * s; hop = 26 * s / 100 * abs(math.sin(math.pi * (p / B2) + r.uniform(0, .7))); y_ = y - hop; g = ton(f, r.uniform(.8, 1.25)); T.klip(sti((X - .62 * a, y_ + 5 * a), (X - .6 * a, y_ + .9 * a), (X - .3 * a, y_ + .55 * a), (X + .3 * a, y_ + .55 * a), (X + .6 * a, y_ + .9 * a), (X + .62 * a, y_ + 5 * a)), g, h, 6); T.klip(rund(X, y_, .36 * a, .42 * a, 9, seed=int(X) % 97), g, h + 4, 5)
        if r.random() < op: sd = r.choice((-1, 1)); vf = .16 * math.sin(math.pi * (p / B2 + n) + X); T.klip(lem((X + sd * .5 * a, y_ + 1.0 * a), (X + sd * (.72 + vf) * a, y_ - .9 * a), .15 * a, .11 * a), g, h + 6, 5); T.klip(rund(X + sd * (.74 + vf) * a, y_ - 1.08 * a, .17 * a, .2 * a, 7, seed=int(X) % 31), g, h + 7, 4)
        X += r.uniform(.95, 1.35) * s
def teltet(T, x, k, t, h=96):
    """et stort orange sejl med to toppe. k = hvor foldet ud det er"""
    if k <= 0: return
    b = kl(k * 1.6, 0, 1.06) if k < .62 else 1 + .06 * math.exp(-8 * (k - .62)) * math.cos(20 * (k - .62)); o = kl((k - .18) / .6); o = 1 - (1 - o) ** 2; by = 1330; T.save(); T.flyt(x, by); T.stor(max(.02, b), max(.03, o)); pu = 8 * puls(t, 7)
    T.klip(sti((-470, 0), (-420, -300), (-250, -470), (0, -430), (250, -470), (420, -300), (470, 0)), (30, 22, 19), h - 46, 0)
    F = [((-620, 10), (-540, -330), (-330, -690 - pu), (-250, -480), (-430, -310), (-486, 10)), ((-330, -690 - pu), (-170, -560), (-110, -440), (-250, -480)), ((-170, -560), (0, -520), (0, -424), (-110, -440))]
    for i, q in enumerate(F):
        for s in (-1, 1): T.klip(sti(*[(s * a, c) for a, c in q]), ((OR, OR2) if i == 0 else (OR3, OR) if i == 1 else (OR, OR2))[0 if s < 0 else 1], h + 8 * (3 - i), 9)
    [T.klip(lem((s * 330, -690 - pu), (s * 330, -800 - pu), 8, 5), LYS, h - 6, 4) for s in (-1, 1)]; [T.klip(sti((s * 330, -800 - pu), (s * 330 + 86, -778 - pu + 10 * math.sin(9 * t + s)), (s * 330, -748 - pu)), CREME, h + 6, 4) for s in (-1, 1)]; T.restore()
def straale(T, x, y, a, l, b, k):
    if k <= 0: return
    p = sti((x - 8, y), (x + l * math.sin(a - b), y + l * math.cos(a - b)), (x + l * math.sin(a + b), y + l * math.cos(a + b)), (x + 8, y)); T.glo(p, (255, 190, 120), .20 * k)
def scenen(T, t, x):
    solg = 0; k = (t - 43.36) / .62; teltet(T, x, k, t); T.klip(kasse(x - 700, 1318, 1400, 240, 4), BLAEK, 118, 9); T.klip(kasse(x - 700, 1318, 1400, 26, 2), LYS, 122, 5)
    p, n = takt(t); hop = 26 * abs(math.sin(math.pi * p / B2)) * (t > 43.9); ba = lambda a: kl(fj(t - a, 2, 8), 0, 1.12)
    if t > 43.55:
        o = kl(fj(t - 43.62, 1.7, 7), 0, 1.08); T.save(); T.flyt(0, 420 * (1 - o)); T.maske(kasse(x - 900, 200 - 420 * (1 - o), 1800, 1130)) if o < .97 else None; v = .25 * math.sin(math.pi * (n + p / B2))
        figur(T, x - 150, 1326, 60, 'kasket', (((-.7, -.5), (-1.0, -1.6 - v)), ((.4, .8), (-.35, .1))), .15, MOERK, KUL, 134, bandana=ba(44.49), hop=hop, vend=1); figur(T, x + 150, 1326, 60, 'dreads', (((-.4, .8), (.35, .1)), ((.7, -.5), (1.0, -1.6 + v))), .15, MIDT, KUL, 136, bandana=ba(44.62), hop=hop * .8, vend=1, hud=(134, 110, 94)); T.restore()
    for i, a in enumerate((-300, -100, 100, 300)): straale(T, x + a, 900, .5 * math.sin(2.6 * t + i * 1.3), 760, .085, kl((t - 43.9) / .15) * (.6 + .6 * puls(t)))
    publikum(T, t, x - 900, x + 900, 1500, 78, (112, 104, 97), 176, 3, .7); publikum(T, t, x - 900, x + 900, 1640, 112, (66, 61, 58), 214, 5, .6)
    drys(T, t, 43.95, x, 620, 1500)
    T.ord('ORANGE', x, 500, 360, t, 43.90, OR, 206, 930, 'fald')
# ---------------------------------------------------------------- 16: hætten og leen
def lemanden(T, t, x):
    T.klip(rund(x + 60, 800, 400, 400, 26, sk=.005), CREME2, 40, 10); [T.klip(rund(x + 60 + a, 800 + b, r, r * .86, 9, seed=i), ton(CREME2, .9), 44, 0) for i, (a, b, r) in enumerate(((-150, -120, 60), (120, 140, 84), (190, -140, 40), (-80, 180, 46)))]
    sv = -26 + 60 * (ud(d_(t, 45.78, 45.94)) - ud(d_(t, 46.12, 46.26)) + ud(d_(t, 46.30, 46.44)) - ud(d_(t, 46.60, 46.74))) + 4 * math.sin(2 * toer(t)); K = lambda p, f, h, ty=9: T.klip(p, f, h, ty); f = (30, 28, 27)
    K(sti((x + 10, 1600), (x - 40, 1100), (x + 40, 860), (x + 200, 780), (x + 360, 860), (x + 440, 1100), (x + 430, 1600)), f, 110, 12); K(sti((x + 60, 1600), (x + 120, 1000), (x + 150, 1600)), ton(f, 1.5), 114, 0); K(sti((x + 260, 1600), (x + 300, 1040), (x + 340, 1600)), ton(f, 1.5), 114, 0)
    hh = kl(fj(t - 45.49, 1.5, 6), 0, 1.1); T.save(); T.flyt(x + 200, 900); T.stor(1, max(.1, hh)); K(sti((-150, 30), (-160, -160), (-90, -300), (30, -350), (130, -260), (164, -130), (140, 30)), f, 130, 11); K(sti((-92, 10), (-104, -130), (-56, -226), (24, -250), (90, -196), (104, -110), (84, 10)), (12, 11, 11), 100, 0); T.restore()
    if hh > .5: [T.klip(rund(x + 160 + 74 * s, 800, 17, 12, 7), PAP, 112, 0) for s in (0, 1)]
    T.save(); T.flyt(x + 40, 1230); T.drej(sv); K(lem((0, 420), (0, -640), 17, 14), (150, 124, 96), 168, 8); K(sti((10, -650), (-150, -690), (-330, -640), (-470, -500), (-300, -570), (-140, -590), (4, -560)), (158, 152, 146), 176, 9); T.restore(); K(sti((x + 150, 1080), (x + 60, 1160), (x + 0, 1215), (x + 40, 1280), (x + 110, 1240), (x + 210, 1190)), ton(f, 1.7), 184, 9)
    # den orange ved siden af: samme haette, samme staaende stilling
    figur(T, x - 270, 1600, 88, 'haette', (((-.2, 1.0), (.1, 1.9)), ((.5, .7), (.9, -.1))), .1, OR, KUL, 190, hae=kl(fj(t - 45.49, 1.6, 6), 0, 1.12), hop=8 * puls(t), hovedet=8 * d_(t, 46.2, 46.4))
    T.save(); T.flyt(x - 270 + 88 * 1.76, 1140); T.drej(sv * .5); K(lem((0, 330), (0, -330), 11, 10), LYS, 236, 6); K(sti((8, -340), (-70, -368), (-170, -340), (-230, -270), (-130, -300), (4, -290)), (158, 152, 146), 240, 7); T.restore()
    k = ud(d_(t, 46.36, 46.52)); snit = sti((x - 900, -400), (x + 900, -400), (x + 900, 286), (x - 900, 380))          # leen skaerer ordet midt over
    if k > 0: T.save(); T.flyt(52 * k, -20 * k); T.drej(2.6 * k, x, 330); T.maske(snit); T.ord('HÆTTE', x, 468, 330, t, 45.49, CREME, 214, 880, 'fald'); T.restore(); T.save(); T.flyt(-18 * k, 8 * k); T.maske(snit, ud=True)
    T.ord('HÆTTE', x, 468, 330, t, 45.49, CREME, 214, 880, 'fald'); T.restore() if k > 0 else None
# ---------------------------------------------------------------- 17: papirdukkerne
def dukke(T, x, y, s, hat, f, h, k=1.):
    """een dukke i kaeden, klippet i eet stykke: haenderne moedes i kanten"""
    T.save(); T.flyt(x, y); T.stor(s * k, s); K = lambda p, c, d=0, ty=.05: tyk_(T, p, c, h + d, ty)
    K(sti((-1.75, -4.2), (-1.0, -4.7), (-.55, -5.15), (.55, -5.15), (1.0, -4.7), (1.75, -4.2), (1.75, -3.6), (.92, -3.9), (.86, -2.4), (1.12, -.12), (.18, -.12), (0, -1.7), (-.18, -.12), (-1.12, -.12), (-.86, -2.4), (-.92, -3.9), (-1.75, -3.6)), f); K(rund(0, -5.95, .74, .80, 14), f, 1)
    if hat == 0: K(sti((-.8, -6.2), (-.7, -6.9), (0, -7.15), (.7, -6.9), (.8, -6.2), (1.35, -6.1), (1.3, -5.95), (-.8, -6.02)), ton(f, .8), 5)
    if hat == 1: [K(lem((a, -6.2), (a * 1.3, -4.6), .15, .12), ton(f, .78), 4) for a in (-.74, -.5, .5, .74)]; K(sti((-.8, -6.1), (-.6, -6.8), (0, -7.0), (.6, -6.8), (.8, -6.1), (0, -6.4)), ton(f, .82), 5)
    if hat == 2: K(sti((-.76, -5.9), (.76, -5.9), (.5, -5.2), (0, -4.8), (-.5, -5.2)), CREME, 5)
    if hat == 3: K(rund(0, -6.75, .5, .4, 8), ton(f, .8), 5); K(sti((-.78, -6.05), (-.74, -6.62), (.74, -6.62), (.78, -6.05)), ton(f, .86), 4)
    if hat == 4: K(rund(0, -7.1, .34, .32, 8), CREME, 6); K(sti((-.8, -6.15), (-.66, -6.86), (0, -7.05), (.66, -6.86), (.8, -6.15)), ton(f, .8), 5)
    if hat != 2: K(sti((-.6, -6.12), (.6, -6.12), (.5, -5.78), (.1, -5.78), (0, -5.98), (-.1, -5.78), (-.5, -5.78)), (44, 26, 18), 6, .02)
    T.restore()
def saks(T, x, y, r, a, s):
    T.save(); T.flyt(x, y); T.drej(r); T.stor(s)
    for sd in (-1, 1): T.save(); T.drej(sd * a); T.klip(sti((-10, -14), (10, -14), (12, -360), (sd * -4, -392), (-12, -340)), LYS if sd > 0 else CREME2, 232 + 4 * sd, 5); q = rund(sd * -52, 120, 62, 84, 14); q.addPath(rund(sd * -52, 120, 36, 56, 12)); q.setFillType(skia.PathFillType.kEvenOdd); T.klip(q, BLAEK, 234 + 4 * sd, 6); T.klip(lem((0, -10), (sd * -26, 56), 14, 13), BLAEK, 234 + 4 * sd, 5); T.restore()
    T.klip(rund(0, 0, 15, 15, 9), KUL, 244, 4); T.restore()
KT = [47.91, 48.31, 48.72, 49.12, 49.53]
def dukker(T, t, x):
    s = 104; b = 3.5 * s; x0 = x - 40; p, n = takt(t); hop = 14 * abs(math.sin(math.pi * p / B2))
    for i, a in enumerate(KT):
        k = kl(fj(t - a + .10, 1.4, 7), 0, 1.06) if i else (1. if t > KT[0] - .10 else 0)
        if t < a - .10: break
        X = x0 + b * i - b * .5 * (1 - k) * (1 if i else 0); dukke(T, X, 1560 - (hop if i % 2 else hop * .4), s, i, OR if i % 2 == 0 else OR2, 150 + (i % 2) * 6, max(.03, k))
        c = 'KENNY'[i]; q, w = bogstav(c, 230.); T.save(); T.flyt(X, 1280 - (hop if i % 2 else hop * .4)); T.stor(max(.03, k) * (1 + .5 * math.exp(-9 * max(0, t - a))), 1 + .5 * math.exp(-9 * max(0, t - a))); T.klip(q, CREME, 196, 6); T.restore()
        T.save(); T.stor(1 + .55 * blod(d_(t, 49.2, 49.6)), px=X, py=540); T.ord(c, X, 540, 430, t, a, CREME, 206, 500, 'fald', seed=i); T.restore()
    if t < KT[0] + .10:                                                            # det foldede ark og saksen
        e = ind(d_(t, KT[0] - .16, KT[0] + .02)); T.save(); T.flyt(x0, 0); T.klip(sti((-190, 1570), (-186, 780), (186, 772), (192, 1566)), OR, 160, 9); [T.klip(sti((192 + 8 * i, 1562 - 4 * i), (186 + 8 * i, 776 + 4 * i), (194 + 8 * i, 776 + 4 * i), (200 + 8 * i, 1560 - 4 * i)), ton(OR2, .9 + .1 * (i % 2)), 156 - 6 * i, 2) for i in range(4)]; T.streg(sti((-170, 1100), (-60, 1030), (-70, 900), (0, 850), (70, 900), (60, 1030), (170, 1100), luk=False), CREME, 5, .8); T.restore()
        g = 10 + 16 * abs(math.sin(math.pi * (t - 47.1) / .16)); saks(T, x0 + 250 - 330 * d_(t, 47.2, 47.9), 1480 - 380 * d_(t, 47.2, 47.9), -38, g, .95)
# ---------------------------------------------------------------- 18: slut: publikum holder skiltene
def ikon(T, k, x, y, s):
    if k == 0: T.klip(sti((x, y + .9 * s), (x - .95 * s, y - .05 * s), (x - .9 * s, y - .6 * s), (x - .45 * s, y - .82 * s), (x, y - .42 * s), (x + .45 * s, y - .82 * s), (x + .9 * s, y - .6 * s), (x + .95 * s, y - .05 * s)), OR, 226, 5)
    if k == 1: T.klip(rund(x, y, .9 * s, .9 * s, 16), OR, 226, 5); T.tryk(kasse(x - .5 * s, y - .11 * s, s, .22 * s), CREME); T.tryk(kasse(x - .11 * s, y - .5 * s, .22 * s, s), CREME)
    if k == 2: T.klip(sti((x - .95 * s, y - .7 * s), (x + .95 * s, y - .74 * s), (x + .98 * s, y + .4 * s), (x - .1 * s, y + .44 * s), (x - .5 * s, y + .95 * s), (x - .46 * s, y + .44 * s), (x - .96 * s, y + .4 * s)), OR, 226, 5); [T.tryk(rund(x + a * s, y - .15 * s, .13 * s, .13 * s, 8), CREME) for a in (-.45, 0, .45)]
def slut(T, t, x):
    teltet(T, x, 2., t, 60); T.klip(kasse(x - 700, 1318, 1400, 240, 4), BLAEK, 92, 9); T.klip(kasse(x - 700, 1318, 1400, 26, 2), LYS, 96, 5); p, n = takt(t); hop = 22 * abs(math.sin(math.pi * p / B2)); v = .2 * math.sin(math.pi * (n + p / B2)); se = d_(t, 52.2, 53.0)
    figur(T, x - 120, 1326, 56, 'kasket', (((-.7, -.5), (-1.0, -1.6 - v)), ((.4, .8), (-.35, .1))), .1, MOERK, KUL, 108, bandana=1, hop=hop); figur(T, x + 120, 1326, 56, 'dreads', (((-.4, .8), (.35, .1)), ((.7, -.5), (1.0, -1.6 + v))), .1, MIDT, KUL, 110, bandana=1, hop=hop * .7, hud=(134, 110, 94))
    for i, a in enumerate((-300, -100, 100, 300)): straale(T, x + a, 900, .5 * math.sin(2.6 * t + i * 1.3), 760, .085, (.5 + .5 * puls(t)) * (1 - se))
    publikum(T, t, x - 900, x + 900, 1540, 80, (112, 104, 97), 150, 13, .5)
    if t < 52.9: drys(T, t, 48.9, x, 620, 1500, 34, 160)
    for i, (o, u, a, X, Y) in enumerate((('LIKE', 'hvis den ramte', 50.45, -225, 700), ('FØLG', 'for mere', 50.92, 210, 900), ('SKRIV', 'hvad du synes', 51.40, -150, 1262))):
        k = kl(fj(t - a + .08, 1.5, 6), 0, 1.10)
        if t < a - .08: continue
        T.save(); T.flyt(x + X, 1720 + 600 * (1 - k)); T.drej((-4, 5, -2)[i] + 2.2 * math.sin(3.2 * t + i * 2)); T.klip(kasse(-13, Y - 1720, 26, 1000, 2), (150, 124, 96), 186 + 6 * i, 5); T.klip(kasse(-240, Y - 1720 - 130, 480, 236, 6, i), CREME, 200 + 6 * i, 9); ikon(T, i, -166, Y - 1720 - 40, 50); T.ordtryk(o, 62, Y - 1720 + 12, 142 if i < 2 else 128, BLAEK); T.tekst(u, 10, Y - 1720 + 78, 46, BLAEK, 'barlow-condensed-800'); T.restore()
    publikum(T, t, x - 900, x + 900, 1660, 112, (66, 61, 58), 224, 15, .45)
STED = [(9000, 900, spand), (10400, 1100, kbh), (12000, 900, bitter), (13100, 2100, naese), (14700, 1000, bog), (16200, 1100, maskine), (18200, 1700, kattegat), (20400, 2400, tog), (23200, 1300, scenen), (24900, 1000, lemanden), (26300, 2300, dukker), (29300, 1300, slut)]

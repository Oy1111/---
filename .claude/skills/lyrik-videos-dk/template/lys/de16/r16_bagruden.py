"""16 BAGRUDEN (efter Carmon 47): rapperen som udklip foran bagruden i en bil, og hele historien sker på vejen bag dem. Jamaika - Sugo
Vejen er rigtig perspektiv: alt står på (x, z) i meter og bliver tegnet bagfra. Billede af Jamaika er fra hans egen video, hunden er StockSnap JM6KOTW1NW."""
from f16 import *
import bil, seddel, f16
def til_skia(a): return f16.til_skia(a * 255, True)       # alt her er 0-1 og ganget med alfa
ORD, N, T = laes('r16'); ORD = [q for s, t in ORD for q in ([(s, t)] if ' ' not in s else [(s.split()[0], t), (s.split()[1], t + (.17 if s[0] == 'a' else .24))])]; ORD = [(s, 9.90 if i == 31 else t) for i, (s, t) in enumerate(ORD)]; O_ = [w[1] for w in ORD]; HV = (250, 238, 224); U = ROD + 'ud/'; FL, HY, CX, KH = 640., 812, 540, 1.45; WX0, WY0, WX1, WY1 = 26, 404, 1056, 1236
def ix(s, n=0): return [i for i, w in enumerate(ORD) if w[0].lower().strip(",.'") == s][n]
BLOK, CAS, TASK, STOP1, STOP2, ELLER, GOR, STAD, NARK, SIR, HYL, DER, FART = [O_[i] for i in (ix('blokken'), ix('casino'), ix('task'), ix('stop'), ix('stop', 1), ix('eller'), ix('gøremål'), ix('stadigvæk'), ix('narko'), ix('sirener'), ix('hyler'), ix('der'), ix('fart'))]
SOM, DEM2 = O_[ix('som')], O_[-1]
TX = Fraser(ORD, [(["SATSET LIVET UD'", 'PÅ *BLOKKEN*'], SOM - .05, dict(luft=98)), (['SOM C¤SINO DE', 'GÅR *ALL* *IN*'], TASK - .04, dict(luft=98)), (["TASK FORCE KA' IKK'", '*STOP* *DEM,* *STOP* *DEM*'], ELLER - .04), (['ELLER DERES', '*GØREMÅL*'], STAD - .04, dict(luft=98)), (['STADIGVÆK DE', 'RYKKER *NARKO*'], SIR - .04), (['SIRENER', '*HYLER*'], DER - .04), (["DER' *FART*", 'PÅ DEM'], T + .3, dict(luft=62))], y=262, cap=(76, 124), max=960, luft=30, farver=dict(n=HV, k=HV, i=HV), mellem=.26, ud=.14)
def f3(*a): return np.array(a, f32) / 255
L_ = 72.                                                 # verden gentager sig for hver 72 m
def fart(t): return 12.5 + 15 * ss(FART - .15, FART + .25, t) * (1 - ss(T - .55, T, t))
_G = np.cumsum([fart(i / 300) / 300 for i in range(int(T * 300) + 1)]); _K = round(_G[-1] / L_) * L_ / _G[-1]
def vej(t): return float(np.interp(t, np.arange(len(_G)) / 300, _G) * _K)
def pr(x, y, z): return CX + FL * x / z, HY - FL * (y - KH) / z
# ---------- ting langs vejen (tegnet én gang) ----------
def bill(tegn, w, h): q = flade(tegn, w, h); return til_skia(q)
@lru_cache(None)
def trae(i):
    r = np.random.default_rng(40 + i); w, h = 520, 760
    def g(c):
        c.drawPath(sti([(248, 760), (256, 420), (270, 420), (282, 760)]), P((62, 52, 42))); [c.drawLine(264, 500 - 40 * k, 264 + r.uniform(-120, 120), 380 - 50 * k, P((70, 58, 46), 1, 7)) for k in range(4)]
        P0 = [(260 + r.normal() * 105, 300 + r.normal() * 105, r.uniform(34, 78)) for _ in range(95)]
        for lag, (f, dx, dy, k) in enumerate((((30, 46, 32), 8, 14, 1.12), ((50, 76, 46), 0, 0, 1.), ((78, 108, 62), -9, -13, .74), ((118, 146, 86), -17, -25, .42))):
            for x, y, q in P0:
                p = skia.Path(); n = 9; a0 = r.uniform(0, 6)
                p.addPoly([skia.Point(x + dx + q * k * r.uniform(.72, 1.1) * np.cos(a0 + 6.283 * j / n), y + dy + q * k * r.uniform(.72, 1.1) * np.sin(a0 + 6.283 * j / n)) for j in range(n)], True); c.drawPath(p, P(tuple(int(v * r.uniform(.86, 1.12)) for v in f), .94, sloer=1.6))
    q = flade(g, w, h); n = stoej(50 + i, w, h, 2.2)[..., None]; q[..., :3] *= np.clip(1 + .16 * n, .5, 1.5); return til_skia(q)
@lru_cache(None)
def blok(i):
    """betonblok set lige på: 5 etager, altaner, paraboler, vasketøj"""
    r = np.random.default_rng(70 + i); w, h = 1500, 800; bet = [(158, 154, 146), (170, 160, 146), (146, 146, 146)][i % 3]; acc = [(178, 128, 60), (112, 134, 146), (150, 84, 66)][i % 3]
    def g(c):
        c.drawRect(R(0, 40, w, h), P(bet)); c.drawRect(R(-4, 26, w + 4, 52), P((84, 82, 80)))
        for e in range(5):
            y = 62 + e * 146; c.drawRect(R(0, y + 134, w, y + 146), P((112, 109, 104)))
            for k in range(8):
                x = 14 + k * 186
                if k in (2, 6):
                    c.drawRect(R(x + 26, y, x + 150, y + 134), P(tuple(int(v * .8) for v in bet))); c.drawRect(R(x + 46, y + 18, x + 130, y + 118), P((96, 112, 122))); c.drawLine(x + 88, y + 18, x + 88, y + 118, P((198, 196, 190), 1, 6)); continue
                ly = r.random() < .16; c.drawRect(R(x, y + 8, x + 172, y + 128), P((54, 58, 62))); [c.drawRect(R(x + 8 + 54 * j, y + 14, x + 54 + 54 * j, y + 100), P((236, 206, 142) if ly else tuple(int(v * r.uniform(.8, 1.2)) for v in (94, 110, 120)))) for j in range(3)]; r.random() < .5 and c.drawRect(R(x + 8, y + 14, x + 8 + 54 * int(r.integers(1, 3)) - 8, y + 100), P((206, 200, 188), .8))
                c.drawRect(R(x - 2, y + 78, x + 174, y + 130), P(acc if (k + e) % 3 else tuple(int(v * .84) for v in acc))); c.drawRect(R(x - 2, y + 76, x + 174, y + 83), P((214, 210, 200))); c.drawLine(x, y + 130, x + 172, y + 130, P((30, 30, 30), .4, 5))
                if r.random() < .42: sx = x + r.uniform(30, 140); c.drawCircle(sx, y + 62, 23, P((226, 224, 218))); c.drawCircle(sx + 4, y + 65, 17, P((180, 180, 176))); c.drawLine(sx, y + 62, sx + 17, y + 46, P((90, 90, 90), 1, 4))
                elif r.random() < .35: [c.drawRect(R(x + 20 + 34 * j, y + 52, x + 46 + 34 * j, y + 88 + r.uniform(0, 14)), P([(196, 70, 60), (236, 236, 230), (70, 100, 150), (226, 184, 80)][r.integers(0, 4)])) for j in range(4)]
        for k in (2, 6): x = 14 + k * 186; c.drawRect(R(x + 34, 680, x + 142, h), P((44, 46, 50))); c.drawRect(R(x + 20, 662, x + 156, 680), P((90, 88, 86)))
    q = flade(g, w, h); n = stoej(80 + i, w, h, 2)[..., None] * .05 + stoej(90 + i, w, h, 34)[..., None] * .07; yy = np.linspace(1.05, .82, h, dtype=f32)[:, None, None]; q[..., :3] *= (1 + n) * yy; return til_skia(q)
@lru_cache(None)
def politi(i):
    def g(c):
        bil.tegn(c, 'voks', 300, 520, 520, lak='#eceef0', plade='POLITI', lys=0., gulv=False, px=1200, maerke='mercedes'); F = skrift(34)
        c.drawPath(sti([(150, 262), (450, 262), (462, 276), (138, 276)]), P((20, 60, 150))); c.save(); c.translate(300, 268); c.scale(1.08, .74); txt(c, 'TASK FORCE', 0, 0, 33, (24, 44, 104), 'midt') if 0 else c.drawString('TASK FORCE', -bred('TASK FORCE', 33) / 2, 0, skrift(33), P((18, 40, 110))); c.restore()
        c.drawRRect(RR(190, 116, 410, 146, 10), P((24, 26, 32))); c.drawRRect(RR(194, 119, 268, 143, 8), P((30, 70, 200))); c.drawRRect(RR(332, 119, 406, 143, 8), P((30, 70, 200))); c.drawRect(R(270, 121, 330, 141), P((60, 62, 70)))
    q = flade(g, 600, 560); q[..., :3] *= f32([.88, .90, .93]); return til_skia(q)
def pulse(t, i): return float(np.clip(np.sin(2 * np.pi * (1.35 * t + .5 * i)), 0, 1)) ** .7
def flad(c, im, x, z, br, hb, a=1., dy=0.):               # et billede, der står vinkelret på vejen
    s = FL / z; X, Y = pr(x, 0, z); w = br * s; h = w * im.height() / im.width() if hb is None else hb * s; c.drawImageRect(im, R(X - w / 2, Y - h + dy * s, X + w / 2, Y + dy * s), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), P((0, 0, 0), a))
def facade(c, im, x, z0, z1, h):                          # en facade langs vejen, i strimler
    zc = max(z0, 1.6); n = int(np.clip(260 / zc, 14, 90)); W0, H0 = im.width(), im.height(); so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    e = [1 / (1 / zc + (1 / z1 - 1 / zc) * k / n) for k in range(n + 1)]
    for a, b in zip(e[:-1], e[1:]):
        xa, ya = pr(x, 0, a); xb, yb = pr(x, 0, b); ta, tb = pr(x, h, a)[1], pr(x, h, b)[1]; u0, u1 = W0 * (a - z0) / (z1 - z0), W0 * (b - z0) / (z1 - z0)
        if max(xa, xb) < -40 or min(xa, xb) > W + 40: continue
        c.save(); M = skia.Matrix(); ok = M.setPolyToPoly([skia.Point(u0, 0), skia.Point(u1, 0), skia.Point(u1, H0), skia.Point(u0, H0)], [skia.Point(xa, ta), skia.Point(xb, tb), skia.Point(xb, yb), skia.Point(xa, ya)]); M is not None and c.concat(M); c.clipRect(R(u0 - 1, 0, u1 + 1, H0)); c.drawImageRect(im, R(u0 - 1, 0, u1 + 1, H0), R(u0 - 1, 0, u1 + 1, H0), so, P((0, 0, 0))); c.restore()
@lru_cache(None)
def bund_():
    y, x = np.mgrid[WY0 - 6:WY1 + 6, 0:W].astype(f32); z = np.where(y > HY + 2, FL * KH / np.maximum(y - HY, 2), 1e4); return (x - CX) * z / FL, z, y, x
@lru_cache(None)
def _tex(): return (stoej(5, 256, 1024, 1.3) * .6 + stoej(6, 256, 1024, 6) * .5).astype(f32), (stoej(7, 256, 1024, 2.4)).astype(f32), cv2.resize(stoej(8, 270, 100, 9), (W, WY1 - WY0 + 12), interpolation=cv2.INTER_CUBIC).astype(f32)
def jord(t):
    """himmel og vej"""
    X, z, y, x = bund_(); s = vej(t); Z = z + s * 1.; a, b, sk = _tex(); u = lambda q, k: q[((Z * k).astype(int)) % 1024, ((X * k + 4000).astype(int)) % 256]; m = np.exp(-z / 38); O = np.dstack([ss(HY - 60, WY0, y) * v0 + (1 - ss(HY - 60, WY0, y)) * v1 for v0, v1 in zip((.55, .64, .72), (.86, .88, .87))]).astype(f32); O *= (1 + .05 * sk)[..., None]; j = y > HY
    vv = np.clip(1 + .16 * m * u(a, 24), .6, 1.4)[..., None]; asf = f3(98, 98, 100) * vv; gr = f3(92, 104, 58) * np.clip(1 + .28 * (.3 + .7 * m) * u(b, 14), .5, 1.6)[..., None]; fo = f3(150, 146, 138) * vv * np.where((Z % 1.2) < .05, .8, 1)[..., None]; kan = f3(178, 174, 166); q = np.where(((X > -2.6) & (X < 6.0))[..., None], asf, np.where(((X > -5.2) & (X < 8.6))[..., None], fo, gr)); aa = np.maximum(z / FL * 1.2, .008); ln = lambda c0, w: np.clip((w / 2 - np.abs(X - c0)) / aa + .5, 0, 1); hv = np.maximum(ln(1.75, .13) * ((Z % 6) < 3), np.maximum(ln(-2.25, .11), ln(5.65, .11))); q = q * (1 - hv[..., None]) + f3(232, 230, 222) * hv[..., None]; k2 = np.maximum(ln(-2.7, .16), ln(6.1, .16))[..., None]; q = q * (1 - k2) + kan * k2; dis = np.exp(-z / 95)[..., None]; q = q * dis + f3(196, 202, 198) * (1 - dis); O = np.where(j[..., None], q, O); return O
def verden(c, t):
    s = vej(t); ob = []
    for k in range(-1, 4):
        for i, (zz, side) in enumerate(((0, 0), (24, 0), (48, 0), (10, 1), (34, 1), (58, 1))): z0 = zz + k * L_ - (s % L_) * -1 - L_; ob.append((z0 + 21, 'b', z0, i, side))
        for i, (zz, x) in enumerate(((2, -8), (13, 11.2), (22.6, -8.6), (30, 11.6), (46.4, -8.2), (56, 11.2), (69, -9))): z0 = zz + k * L_ + s % L_ - L_; ob.append((z0, 't', x, i, 0))
        for zz in (6, 30, 54): z0 = zz + k * L_ + s % L_ - L_; ob.append((z0, 'l', 0, 0, 0))
    ob += [(z, 'p', x, i, 0) for x, z, i in biler(t)] + saerting(t)
    for z, ty, a, i, sd in sorted(ob, key=lambda q: -q[0]):
        if ty == 'b':
            if a + 21 < 1.8 or a > 170: continue
            facade(c, blok(i), -11.5 if sd == 0 else 14.5, a, a + 21, 14.5); d = float(1 - np.exp(-max(a, 0) / 150)); 
        elif z < 1.5 or z > 160: continue
        elif ty == 't': X, Y = pr(a, 0, z); q = FL / z; c.drawOval(R(X - 1.6 * q, Y - .12 * q, X + 1.6 * q, Y + .16 * q), P((20, 26, 18), .4, sloer=.16 * q)); flad(c, trae(i % 4), a, z, 4.6, None)
        elif ty == 'l':
            for x, r_ in ((-5.6, 1), (9.0, -1)): (x0, y0), (x1, y1) = pr(x, 0, z), pr(x, 7.2, z); q = FL / z; c.drawLine(x0, y0, x1, y1, P((92, 96, 98), 1, max(1., .13 * q))); x2, y2 = pr(x + r_ * 1.5, 7.5, z); c.drawLine(x1, y1, x2, y2, P((92, 96, 98), 1, max(1., .1 * q))); c.drawOval(R(x2 - .3 * q, y2 - .05 * q, x2 + .3 * q, y2 + .12 * q), P((226, 224, 210)))
        elif ty == 'p':
            q = FL / z; X, Y = pr(a, 0, z); w = 2.15 * q; hh = w * 560 / 600; c.drawOval(R(X - .56 * w, Y - .06 * w, X + .56 * w, Y + .07 * w), P((0, 0, 0), .6, sloer=.03 * w)); so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); hop = 1.2 * np.sin(17 * t + i); c.drawImageRect(politi(0), R(X - .5 * w, Y - hh * .935 + hop, X + .5 * w, Y + hh * .065 + hop), so, P((0, 0, 0)))
            for j, xx in enumerate((-.115, .115)): g = pulse(t, i + j); lx, ly = X + xx * w * 1.0, Y - hh * .70 + hop; c.drawCircle(lx, ly, .34 * w * (.5 + g), P((40, 90, 255), .75 * g, sloer=.14 * w)); c.drawCircle(lx, ly, .062 * w, P((190, 214, 255), g, sloer=.016 * w))
            [c.drawCircle(X + xx * w, Y - hh * .37 + hop, .055 * w, P((255, 250, 226), .9, sloer=.028 * w)) for xx in (-.30, .30)]
        elif ty == 's': saert(c, a, z, i, t)
def biler(t):
    """to patruljevogne: kommer op bagfra på TASK FORCE, falder tilbage på IKK', er helt oppe ved SIRENER og hægtes af på FART"""
    k = float(ss(TASK - .5, TASK + .35, t)); f = float(ss(STOP2 + .15, ELLER + .5, t)); h = float(ss(SIR - .35, SIR + .35, t)); u = float(ss(FART + .05, T - .05, t)) ** 1.5
    if t < TASK - .5: return []
    z = 90 - 84 * k + 17 * f - 17.4 * h + 95 * u; return [(3.42 + .1 * np.sin(1.3 * t), z + .5 + .35 * np.sin(2.1 * t), 0), (-2.95 + .1 * np.sin(1.7 * t), z * 1.05 + .4 + .4 * np.sin(1.7 * t + 2), 1)] if z < 120 else []
def saerting(t):
    ob = []; s = vej(t); s0 = vej(BLOK - .06); z = 7.2 + s - s0
    if 5 < z < 90: ob.append((z, 's', 6.2, 0, 0))
    s1 = vej(FART - .08); z = 6.8 + s - s1 + (_G[-1] * _K if t < 3 else 0)      # skiltet kører videre hen over loopet
    if 5 < z < 120: ob.append((z, 's', 5.9, 1, 0))
    return ob
def saert(c, x, z, i, t):
    q = FL / z; X, Y = pr(x, 0, z); c.save(); c.translate(X, Y); c.scale(q, q); st = P((120, 124, 126), 1, .09)
    if i == 0:      # gadeskilt
        [c.drawLine(d, 0, d, -2.9, st) for d in (-1.1, 1.1)]; c.drawRRect(RR(-1.55, -3.3, 1.55, -2.4, .08), P((246, 246, 242))); c.drawRRect(RR(-1.5, -3.25, 1.5, -2.45, .06), P((22, 62, 140))); _m(c, 'BLOKKEN', 0, -2.66, .40, (255, 255, 255))
    else:           # din fart
        c.drawLine(0, 0, 0, -1.9, P((120, 124, 126), 1, .14)); c.drawRRect(RR(-1.25, -4.3, 1.25, -1.7, .12), P((20, 22, 24))); c.drawRRect(RR(-1.17, -4.22, 1.17, -1.78, .08), P((34, 36, 38))); _m(c, 'DIN FART', 0, -3.62, .40, (246, 246, 240)); c.drawRect(R(-1.0, -3.44, 1.0, -1.98), P((8, 8, 8))); _m(c, '187', 0, -2.16, 1.08, (255, 74, 40), .10)
    c.restore()
def _m(c, s, x, y, cap, f, gl=0.):
    st = 100.; F = skrift(st); k = cap / (st * CAP); c.save(); c.translate(x, y); c.scale(k, k); b = bred(s, st); gl and c.drawString(s, -b / 2, 0, F, P(f, .8, sloer=12)); c.drawString(s, -b / 2, 0, F, P(f)); c.restore()
# ---------- det, der sker på selve ruden ----------
@lru_cache(None)
def sedler():
    r = np.random.default_rng(5); return [(r.uniform(-.2, 1.1), r.uniform(0, 1), r.uniform(.7, 1.5), r.uniform(-60, 60), r.uniform(-260, 260), r.uniform(0, 6)) for _ in range(26)]
@lru_cache(None)
def _sed(): return seddel.billede(1000) if 0 else None
def paa_ruden(c, t):
    if CAS - .1 < t < TASK + .5:
        for i, (x, y, s, r0, vr, f) in enumerate(sedler()):
            u = t - (CAS + .10 + 1.15 * y)
            if u < 0 or u > 1.3: continue
            z = 1.7 + 11 * u ** 1.25; X, Y = pr((x - .45) * 9.0 * (.35 + .1 * z) * .8, 1.5 + (s - .7) * 1.6 + .5 * np.sin(5 * u + f), z); b = 330 / z ** .85; seddelbue(c, X, Y, b, r0 + vr * u, np.sin(7 * u + f), min(1, u * 12) * (1 - ss(1., 1.3, u)))
def seddelbue(c, x, y, b, rot, bue, a):
    c.save(); c.translate(x, y); c.rotate(rot); c.skew(.25 * bue, .12 * bue); c.scale(1, .45 + .55 * abs(np.cos(bue * 1.2))); c.saveLayerAlpha(None, int(255 * float(np.clip(a, 0, 1)))); seddel.en(c, 0, 0, b, rx=24 * np.sin(rot / 40), ry=30 * bue, rz=0, boej=.06 * bue); c.restore(); c.restore()
def liste(c, t):
    a = float(ud(np.clip((t - ELLER + .05) / .26, 0, 1))); b = float(ss(STAD + .02, STAD + .22, t))
    if a <= 0 or b >= 1: return
    c.save(); c.translate(872 + 300 * (1 - a) + 420 * b, 752 - 180 * b); c.rotate(5 - 20 * (1 - a) + 40 * b + 1.2 * np.sin(9 * t)); c.drawRect(R(-146, -178, 158, 206), P((0, 0, 0), .5, sloer=16)); c.drawRect(R(-150, -186, 150, 196), P((250, 226, 110))); c.drawRect(R(-150, -186, 150, -146), P((238, 208, 84))); txt(c, 'GØREMÅL', 0, -92, 58, (36, 30, 26), 'Anton-Regular.ttf' if 0 else 'anton', 1, 'm') if 0 else _m(c, 'GØREMÅL', 0, -92, 40, (40, 32, 28)); F = skia.Font(TTF('Caveat-Bold.ttf') if 0 else haandskrift(), 56)
    for i, s in enumerate(('stå op', 'kør', 'kør igen')):
        y = -24 + 76 * i; c.drawRect(R(-122, y - 34, -84, y + 4), P((60, 50, 44), 1, 4)); c.drawString(s, -66, y, F, P((44, 40, 90))); k = float(np.clip((t - (GOR + .05 + .21 * i)) / .12, 0, 1)); k > 0 and c.drawPath(delsti([(-120, y - 18), (-104, y), (-70, y - 50)], k), P((200, 30, 34), 1, 9))
    c.drawRect(R(-52, -212, 52, -164), P((236, 232, 220), .62)); c.restore()
def delsti(p, k):
    q = skia.Path(); q.moveTo(*p[0]); a = min(1, k * 2); q.lineTo(p[0][0] + (p[1][0] - p[0][0]) * a, p[0][1] + (p[1][1] - p[0][1]) * a); a = max(0, k * 2 - 1); a > 0 and q.lineTo(p[1][0] + (p[2][0] - p[1][0]) * a, p[1][1] + (p[2][1] - p[1][1]) * a); return q
@lru_cache(None)
def haandskrift():
    import glob
    for n in ('Caveat', 'PatrickHand', 'comic-neue', 'Permanent'):
        f = [q for d in (HER, HER + '/..', HER + '/../..') for q in glob.glob(f'{d}/**/*{n}*.ttf', recursive=True)]
        if f: return skia.Typeface.MakeFromFile(f[0])
    return skia.Typeface('serif')
def stopskilt(c, t):
    for i, t0 in enumerate((STOP1, STOP2)):
        u = t - t0 + .07
        if 0 < u < .62:
            k = float(1 - (1 - np.clip(u / .15, 0, 1)) ** 3); o = float(np.clip((u - .34) / .28, 0, 1)); X = (880, 214)[i]; Y = 700 - 60 * o; s = (1.25 - .25 * k) * (1 - .82 * o); c.save(); c.translate(X + (CX - X) * .35 * o, Y + 90 * o); c.scale(s * k, s); c.rotate((8, -8)[i]); c.drawRect(R(-15, 120, 15, 360), P((236, 236, 232))); c.drawCircle(5, 9, 146, P((0, 0, 0), .45, sloer=14)); c.drawCircle(0, 0, 146, P((248, 248, 246))); c.drawCircle(0, 0, 124, P((206, 24, 34), 1, 30)); _m(c, 'STOP', 0, 8, 62, (206, 24, 34)); _m(c, 'POLITI', 0, 54, 30, (24, 40, 110)); c.restore()
@lru_cache(None)
def hund():
    I = cv2.imread(U + 'hund.jpg')[..., ::-1].astype(f32) / 255; M = fri(U + 'hund.jpg'); M = cv2.erode(M, np.ones((3, 3))); A = pust(M, .8); I = I[20:620, 200:600]; A = A[20:620, 200:600]; A[540:] *= np.linspace(1, .0, 60, dtype=f32)[:, None]; I = np.clip(I * f32([.86, .90, .95]), 0, 1); return til_skia(np.dstack([I * A[..., None], A]).astype(f32))
def hunden(c, t):
    k = float(ss(STAD + .12, STAD + .42, t)) * (1 - float(ss(FART + .02, FART + .42, t))); 
    if k <= 0: return
    n = float(ss(NARK - .10, NARK + .06, t) * (1 - ss(NARK + .38, NARK + .56, t))); h = float(ss(HYL - .08, HYL + .10, t)); sn = 5 * np.sin(26 * t) * float(ss(STAD + .4, STAD + .5, t)) * (1 - h); s = .94 + .13 * n + .05 * h * abs(np.sin(9 * t)); c.save(); c.translate(176 + 26 * n, 1250 + 620 * (1 - k) - 12 * n); c.rotate(4 - 15 * h + 2.4 * np.sin(6 * t) * h + sn * .4); c.scale(s, s * (1 + .05 * h * np.sin(9 * t))); c.drawImage(hund(), -200, -560 + sn, skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.restore()
    if n > 0: q = skia.Paint(AntiAlias=True); c.drawCircle(196, 1010, 80 * n, P((232, 238, 240), .30 * n, sloer=34))
    if h > 0:
        for i in range(4): p = (1.6 * (t - HYL) + i / 4) % 1; c.drawArc(R(180 - 60 - 300 * p, 980 - 60 - 300 * p, 180 + 60 + 300 * p, 980 + 60 + 300 * p), 236, 82, False, P((255, 255, 255), .55 * h * k ** 3 * (1 - p) * min(1, p * 6), 9))
# ---------- kabinen ----------
@lru_cache(None)
def rude(): m = flade(lambda c: c.drawRRect(RR(WX0, WY0, WX1, WY1, 74), P((255, 255, 255))))[..., 3]; return m
@lru_cache(None)
def kabine():
    y, x = np.mgrid[0:H, 0:W].astype(f32); n = stoej(12, W, H, 1.2) * .05 + stoej(13, W, H, 60) * .06; a = np.exp(-((y - 1000) / 520) ** 2); O = (f3(12, 9, 10) + f3(52, 28, 32) * a[..., None]) * (1 + n)[..., None]; hy = np.exp(-(((x - 880) / 210) ** 2 + ((y - 1420) / 160) ** 2)) + np.exp(-(((x - 190) / 230) ** 2 + ((y - 1430) / 170) ** 2)); O += hy[..., None] * f3(150, 16, 30) * .62
    def t(c):
        c.drawRRect(RR(WX0 - 24, WY0 - 24, WX1 + 24, WY1 + 24, 94), P((8, 7, 8))); c.drawRRect(RR(WX0 - 24, WY0 - 24, WX1 + 24, WY1 + 24, 94), P((70, 50, 54), .5, 3)); c.drawRect(R(0, WY1 + 6, W, WY1 + 40), P((9, 7, 8))); c.drawLine(0, WY1 + 40, W, WY1 + 40, P((90, 40, 46), .5, 3))
        [c.drawRRect(RR(xx - 170, WY1 + 96, xx + 170, WY1 + 420, 90), P((104, 12, 24), .75, sloer=16)) for xx in (188, 892)]; [c.drawRRect(RR(xx - 150, WY1 + 110, xx + 150, WY1 + 200, 60), P((180, 40, 54), .35, sloer=20)) for xx in (188, 892)]
        c.drawRRect(RR(400, 372, 680, 402, 12), P((18, 10, 12))); c.drawRRect(RR(414, 378, 666, 396, 8), P((92, 16, 22)))
    q = flade(t); O = O * (1 - q[..., 3:]) + q[..., :3]; O *= ss(1800, 1420, y)[..., None] * .95 + .05; return O.astype(f32)
@lru_cache(None)
def glas_():
    def g(c):
        for i in range(13): y = WY0 + 74 + 58 * i; c.drawLine(WX0 + 52, y, WX1 - 52, y, P((40, 30, 30), .34, 2))
        [c.drawLine(x, WY0 + 60, x, WY1 - 30, P((50, 44, 44), .6, 7)) for x in (WX0 + 50, WX1 - 50)]
        for k in range(5):
            r = 6.4 - 1.05 * k
            for x in range(WX0 + 20, WX1, 15): c.drawCircle(x + 7.5 * (k % 2), WY0 + 6 + 11 * k, r, P((8, 7, 8))); c.drawCircle(x + 7.5 * (k % 2), WY1 - 6 - 11 * k, r * .8, P((8, 7, 8)))
            for y in range(WY0 + 20, WY1, 15): c.drawCircle(WX0 + 6 + 11 * k, y + 7.5 * (k % 2), r, P((8, 7, 8))); c.drawCircle(WX1 - 6 - 11 * k, y + 7.5 * (k % 2), r, P((8, 7, 8)))
        c.drawPath(sti([(WX0 + 40, WY1), (WX0 + 330, WY0), (WX0 + 470, WY0), (WX0 + 180, WY1)]), P((255, 255, 255), .055)); c.drawPath(sti([(WX0 + 520, WY1), (WX0 + 810, WY0), (WX0 + 850, WY0), (WX0 + 560, WY1)]), P((255, 255, 255), .045))
    return flade(g)
@lru_cache(None)
def jamaika():
    I = cv2.imread(U + 'jamaika.jpg')[..., ::-1].astype(f32) / 255; M = fri(U + 'jamaika.jpg'); s = 1.16; I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); A = cv2.resize(M, None, fx=s, fy=s); I = np.clip(I + .55 * (I - pust(I, 2.2)), 0, 1); A = pust(np.clip((pust(A, 1.6) - .22) / .7, 0, 1), .7); I = np.clip(I ** .84 * f32([1.02, 1.05, 1.10]) * 1.04, 0, 1); ba = ss(0, 1, 1 - pust(cv2.erode(A, np.ones((13, 13))), 5))[..., None] * ss(.0, .06, I[..., 2:] - I[..., :1]); I = I * (1 - ba) + I.min(2, keepdims=True) * .8 * ba; h = A.shape[0]; A = A * np.linspace(3.2, 0, h, dtype=f32).clip(0, 1)[:, None]; return til_skia(np.dstack([I * A[..., None], A]).astype(f32)), I.shape[1], h
BPM = 140.
def billede(n):
    t = n / 30; O = kabine().copy(); V = np.zeros((H, W, 3), f32); V[WY0 - 6:WY1 + 6] = jord(t); q = flade(lambda c: (c.clipRect(R(0, WY0, W, WY1)), verden(c, t))); V = V * (1 - q[..., 3:]) + q[..., :3]
    fo = np.exp(-(((np.arange(H, dtype=f32) - HY) / 60) ** 2))[:, None, None] * .30 * (1 - q[..., 3:] * .6); V = V * (1 - fo) + f3(206, 212, 206) * fo; g = V.mean(2, keepdims=True); V = (g + (V - g) * .88) * f32([.93, .99, .97])
    fa = float(ss(FART - .1, FART + .25, t) * (1 - ss(T - .5, T - .05, t)))
    if fa > .05: k = int(3 + 6 * fa); A_ = sum(cv2.warpAffine(V, np.float32([[1 + .012 * j * fa, 0, -CX * .012 * j * fa], [0, 1 + .012 * j * fa, -HY * .012 * j * fa]]), (W, H), borderMode=cv2.BORDER_REPLICATE) for j in range(k)) / k; V = A_
    r = flade(lambda c: (c.clipRRect(RR(WX0, WY0, WX1, WY1, 74), True), paa_ruden(c, t), stopskilt(c, t), hunden(c, t))); V = V * (1 - r[..., 3:]) + r[..., :3]; gl = glas_(); V = V * (1 - gl[..., 3:]) + gl[..., :3]; b = biler(t); nz = min([z for _, z, _ in b] or [99]); bl = float(np.clip(1.25 - nz / 14, 0, 1)); pu = [pulse(t, i) for i in (0, 1)]
    if bl > 0: x = np.linspace(0, 1, W, dtype=f32)[None, :, None]; tone = f3(40, 80, 255) * bl * (pu[0] * (1 - x) + pu[1] * x); V = V + tone * .16
    m = rude()[..., None]; O = O * (1 - m) + V * m
    if bl > 0: y = np.exp(-((np.arange(H, dtype=f32) - 900) / 560) ** 2)[:, None, None]; O = O + (1 - m) * tone * .34 * y
    im, iw, ih = jamaika(); sl = 60 / BPM; p = (t / sl) % 1; nik = 7 * np.exp(-p * 5) ; jx, jy = 6 * np.sin(2 * np.pi * t / T * 3), 3 * np.sin(2 * np.pi * t / T * 7) + nik
    def frem(c):
        c.drawImage(im, 540 - iw * .485 - 6 + jx + 0, 560 + jy, skia.SamplingOptions(skia.CubicResampler.Mitchell())); liste(c, t)
    q = flade(frem); O = O * (1 - q[..., 3:]) + q[..., :3]
    if bl > 0: ka = np.clip(q[..., 3] - pust(q[..., 3], 16), 0, 1)[..., None]; O = O + ka * tone * 1.5
    y = np.arange(H, dtype=f32)[:, None, None]; O = O * (1 - .93 * ss(1330, 1640, y)); O = O * (.62 + .38 * ss(0, 420, y))
    def tekst(c):
        for o, k, u in TX.nu(t):
            v = o['st'] == 'k'; st = o['h'] / CAP; F = skrift(st); z = 1 + .20 * (1 - ud(k)) * v; f = o['f'] if 'f' in o and 0 else HV; f = (96, 168, 255) if o['s'] == 'HYLER' else (255, 206, 92) if o['s'] in ('ALL', 'IN') else (255, 86, 60) if o['s'] == 'FART' else HV; a = k * (1 - u); c.save(); c.translate(o['x'] + o['b'] / 2, o['y'] - o['h'] / 2 - 8 * u); c.scale(z, z); c.translate(-o['x'] - o['b'] / 2, -o['y'] + o['h'] / 2); c.drawString(o['s'], o['x'], o['y'], F, P((0, 0, 0), .5 * a, 18, sloer=10)); c.drawString(o['s'], o['x'], o['y'], F, P((14, 10, 10), a, 13)); c.drawString(o['s'], o['x'], o['y'], F, P(f, a)); c.restore()
    def top(c): note(c, t, 'POV: du kigger ud ad bagruden', 'Jamaika – Sugo', y=1500, til=3.6, bund=(30, 22, 24)); vand(c, 1884, HV, .30); slut(c, t, SIR + .1, 300, 1560, HV, (255, 84, 70), .28, 1.02, t1=T - .20)
    O = oven(O, flade(tekst)); O = oven(O, flade(top)); return ud8(korn(vig(O, .20, .5, .48, .6), n, .016))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

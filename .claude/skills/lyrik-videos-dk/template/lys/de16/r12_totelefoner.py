"""12 TO TELEFONER (efter 'De kan få 10 gange'): alt ses lige oppefra på et mørkeblåt bord, og det eneste lys kommer fra skærmene. Kameraet glider mellem telefonerne og ud over sengen, hvor han sover. Rigtig Nokia og iPhone. D1ma - Offline"""
from f16 import *
import skaerme, udklip
ORD, N, T = laes('r12'); O_ = [w[1] for w in ORD]; HV, RD, SO = (240, 236, 226), (206, 30, 36), (6, 8, 16)
A_, B_, C_, D_, E_ = 0., 2.70, 5.46, 6.96, 8.52; OFF, RING, BI, VAAG, FEJL, TRIP, STR, MOD = O_[2], O_[5], O_[7], O_[12], O_[15], O_[19], O_[23], O_[24]
TX = Fraser(ORD, [(['JEG VAR', '*OFFLINE,*', 'DA DU RINGEDE,'], 2.12), (["LIL' *B¤TCH*"], B_), (["JEG VAR IKK'", 'ENGANG', '*VÅGEN*'], 5.1, dict(luft=84, cap=(92, 176))), (["ERKENDER MIN'", '*FEJL,*'], D_), (['DU ERKENDER', 'DIN *TRIP*'], E_), (["LA' DIG IKK'", '*STRIDE MOD*'], T + .3)], y=226, cap=(96, 196), max=930, luft=38, farver=dict(n=HV, k=HV, i=HV), mellem=.26)
r0 = np.random.default_rng(4)
for F in TX.F:
    for o in F[0]: o['j'] = [(r0.uniform(-1.8, 1.8), r0.uniform(-.018, .018)) for _ in o['s']]; o['f'] = RD if o['s'] == 'FEJL,' else HV
def bogstaver(c, o, a, z):
    """hvide papirbogstaver, der ligger lidt skævt, med skygge på bordet"""
    st = o['h'] / CAP; F = skrift(st); c.save(); c.translate(o['x'] + o['b'] / 2, o['y'] - o['h'] / 2); c.scale(z, z); c.translate(-o['b'] / 2, o['h'] / 2); X = 0.
    for lag in (0, 1):
        X = 0.
        for s, (v, d) in zip(o['s'], o['j']):
            b = F.measureText(s); c.save(); c.translate(X + b / 2, d * o['h'] - o['h'] / 2); c.rotate(v); y = o['h'] / 2
            if lag == 0: c.drawString(s, -b / 2 + .05 * o['h'], y + .07 * o['h'], F, P((0, 0, 0), .75 * a, sloer=max(2., .05 * o['h'])))
            else: f = np.array(o['f']); c.drawString(s, -b / 2 + 1.6, y + 2.2, F, P(tuple((f * .55).astype(int)), a)); c.drawString(s, -b / 2, y, F, P(o['f'], a))
            c.restore(); X += b
    c.restore()
# ---------- bordet ----------
BW, BH = 2400, 2400
@lru_cache(None)
def bord():
    s = stoej(1, BW, BH, 1.1) * .07 + stoej(2, BW, BH, 3.2) * .05 + stoej(3, BW, BH, 26) * .04 + stoej(4, BW, BH, 160) * .10
    def r(c):
        q = np.random.default_rng(3)
        for _ in range(150): x, y, l, a = q.uniform(0, BW), q.uniform(0, BH), q.uniform(30, 260), q.uniform(0, 6.3); c.drawPath(blod([(x, y), (x + l * .5 * np.cos(a) + 8, y + l * .5 * np.sin(a)), (x + l * np.cos(a), y + l * np.sin(a))], False), P((255, 255, 255), q.uniform(.05, .20), q.uniform(.8, 2.)))
        c.drawCircle(1720, 700, 92, P((255, 255, 255), .16, 6)); c.drawCircle(1724, 704, 88, P((255, 255, 255), .09, 3))
    k = flade(r, BW, BH)[..., 3]; g = np.clip(1 + s, .5, 1.6) + k; return (np.array((58, 66, 108), f32) / 255 * g[..., None]).astype(f32)
def vaerk(c):                                          # det, der ligger på bordet: oplader, mønter, nøgler
    q = [(1500, 330), (1380, 420), (1470, 560), (1640, 520), (1650, 380), (1520, 300), (1250, 210), (900, 120), (600, -40)]; p = blod(q, False); c.save(); c.translate(9, 13); c.drawPath(p, P((0, 0, 0), .55, 15, sloer=7)); c.restore(); c.drawPath(p, P((206, 208, 214), 1, 13)); c.drawPath(p, P((250, 250, 252), 1, 6))
    c.save(); c.translate(1500, 330); c.rotate(-128); c.drawRRect(RR(-14, -8, 14, 52, 5), P((222, 224, 230))); c.drawRRect(RR(-10, 52, 10, 78, 3), P((158, 162, 172))); c.restore()
    for v, x, y, d, rot in ((20, 470, 1560, 118, 20), (5, 588, 1628, 104, -40), (1, 1770, 1130, 92, 60), (10, 180, 700, 106, 12)): c.drawCircle(x + 7, y + 10, d / 2, P((0, 0, 0), .6, sloer=7)); udklip.moent(c, v, x, y, d, 0, rot)
    c.save(); c.translate(1730, 1660); c.rotate(28); c.drawCircle(6, 10, 62, P((0, 0, 0), .5, 12, sloer=7)); c.drawCircle(0, 0, 62, P((170, 174, 184), 1, 10)); c.drawCircle(0, 0, 62, P((240, 242, 248), 1, 3))
    for a, f in ((20, (190, 194, 204)), (62, (206, 168, 84)), (110, (176, 180, 190))):
        c.save(); c.rotate(a); c.translate(0, 58); n = sti([(-10, 60), (10, 60), (10, 150), (18, 158), (8, 170), (18, 184), (8, 196), (10, 214), (0, 226), (-10, 214)]); c.save(); c.translate(7, 9); c.drawPath(n, P((0, 0, 0), .5, sloer=5)); c.drawCircle(0, 32, 40, P((0, 0, 0), .5, sloer=6)); c.restore(); c.drawPath(n, P(f)); c.drawCircle(0, 32, 40, P(f)); c.drawCircle(0, 32, 33, P((255, 255, 255), .22, 4)); c.drawCircle(0, 8, 9, P((30, 34, 54))); c.drawLine(0, 66, 0, 206, P((0, 0, 0), .3, 4)); c.restore()
    c.restore()
@lru_cache(None)
def bordting(): return flade(vaerk, BW, BH)
def tone(r, g, b): return np.array((r, g, b), f32)
def lyspl(M, cx, cy, vx, vy, st, col, rot=0.):
    """en skærms lys på bordet, regnet i verdens-koordinater"""
    y, x = np.mgrid[0:H // 6, 0:W // 6].astype(f32) * 6; X, Y = M[0, 0] * x + M[0, 1] * y + M[0, 2], M[1, 0] * x + M[1, 1] * y + M[1, 2]; a = np.radians(rot); dx, dy = X - cx, Y - cy; u, v = dx * np.cos(a) + dy * np.sin(a), -dx * np.sin(a) + dy * np.cos(a); d = np.hypot(np.maximum(np.abs(u) - vx, 0), np.maximum(np.abs(v) - vy, 0)); return (st / (1 + (d / 150) ** 1.9))[..., None] * col
NK, IP = (690, 1090, 720), (1210, 1110, 940)             # x, y, højde
def hj(c, x, y, s, f=(74, 156, 255)): c.save(); c.translate(x, y); c.scale(s, s); c.drawPath(hjerte(0, 0, 10) if callable(hjerte) else skia.Path(), P(f)); c.restore()
def sk_iphone(t):
    """hendes skærm: låst -> ringer op -> mislykkedes -> chat"""
    def f(c, w, h):
        s = w / 390.; c.save(); c.scale(s, s); w, h = 390, h / s; q = lambda s_, x, y, st, a=1., n='inter-600', just='m', fv=(255, 255, 255): txt(c, s_, x, y, st, fv, n, a, just)
        if RING - .04 < t < 5.5 or t > E_ + .3 and t < T - .55:
            strid = t > E_; c.drawRect(R(0, 0, w, h), Sh(lin_((0, 0), (0, h), [(70, 126, 232), (38, 74, 184), (24, 44, 130)]))); skaerme.status(c, w, '04:12'); fejl = BI - .05 < t < 5.5
            q('opkald mislykkedes' if fejl else 'ringer op' + '.' * (1 + int(t * 5) % 3), w / 2, 132, 19, .85, 'inter-500'); q('Ham', w / 2 - 14, 190, 50); c.save(); c.translate(w / 2 + 58, 172); c.scale(2., 2.); c.drawPath(blod([(0, 8), (-9, -1), (-7, -8), (0, -5), (7, -8), (9, -1)]), P((120, 200, 255))); c.restore()
            for i, (ik, x, y) in enumerate((('lyd', 92, 520), ('video', 195, 520), ('højttaler', 298, 520), ('tilføj', 92, 630), ('læg på', 195, 630), ('taster', 298, 630))): c.drawCircle(x, y, 36, P((255, 59, 48) if ik == 'læg på' else (255, 255, 255), 1 if ik == 'læg på' else .18)); ik == 'læg på' and skaerme._roer(c, x, y + 2, 1.35, '#ffffff', 180); q(ik, x, y + 56, 13, .9, 'inter-500')
            [c.drawCircle(195, 340, 44 + 120 * ((t * .9 + i / 3) % 1), P((255, 255, 255), .30 * (1 - (t * .9 + i / 3) % 1), 3)) for i in range(3) if not fejl]; c.drawCircle(195, 340, 48, P((255, 255, 255), .2)); q('H', 195, 358, 48)
        elif 5.5 <= t < E_ + .3: skaerme.sms(c, w, h, 'Ham', [(0, 'mig', 'Hvorfor svarer du ikke??'), (0, 'mig', '17 gange har jeg ringet'), (D_ - .02, 'dem', 'Erkender. Min fejl.'), (TRIP - .06, 'mig', 'Ok. Jeg trippede lidt')], t, '09:47')
        else:
            c.drawRect(R(0, 0, w, h), Sh(lin_((0, 0), (0, h), [(28, 46, 136), (64, 62, 190), (104, 78, 214)]))); skaerme.status(c, w, ''); q('torsdag 24. december', w / 2, 122, 20, .95); q('04.12', w / 2, 216, 100, 1, 'inter-700'); c.drawCircle(56, h - 70, 25, P((0, 0, 0), .3)); c.drawCircle(w - 56, h - 70, 25, P((0, 0, 0), .3)); c.drawRRect(RR(49, h - 82, 63, h - 58, 4), P((255, 255, 255))); c.drawRRect(RR(w - 69, h - 79, w - 43, h - 61, 5), P((255, 255, 255), 1, 2.4)); c.drawCircle(w - 56, h - 70, 5, P((255, 255, 255), 1, 2.4)); skaerme._hjem(c, w, h)
        c.restore()
    return f
def lcd_(t):
    if t < OFF - .03 or t > T - .55: return ['  D1MA', 'onlin'[:0] + ' 04:12'], .9, 5
    if t < B_: return ['  INGEN', ' NETVÆRK'] if int((t - OFF) * 4) % 4 < 3 else ['', ''], .42, 0
    if t < C_: k = int(np.clip(1 + (t - 3.55) / 1.45 * 17, 1, 17)) if t > 3.4 else 0; return ([str(k) + ' ubesva-', 'rede opkald'] if k else ['', '']), 1. if k else .15, 0
    if t < E_: s = 'Erkender. ' ; a = udklip.tast_frem('Erkender.', t, O_[13] - .06, .055); b = 'M' * (t > O_[14] - .03) + 'in' * (t > O_[14] + .05) + ' fejl.'[:max(0, int((t - FEJL + .06) / .035))]; return (['  Sendt', '  til Baby'] if t > 6.93 else [a, b]), 1., 5
    return ['  BABY', ' ringer op'], 1., 5
def nokia_(c, x, y, h, rot, t, a=1.):
    L, ly, sg = lcd_(t); udklip.nokia(c, x, y, h, L, '04:12' if t < C_ or t > T - .55 else '09:47', 'Vis' if B_ < t < C_ else 'Send' if t < 6.93 and t > C_ else 'Menu', rot, a, ly)
def ryst(t, a, d, s): return s * np.sin(95 * t) * float(ss(a - .02, a + .02, t) * (1 - ss(d - .06, d, t)))
def tlfpos(t):
    """hvor telefonerne ligger: på STRIDE og MOD støder de sammen"""
    b = lambda t0, s: s * np.exp(-((t - t0) / .055) ** 2) if t < t0 else s * np.exp(-(t - t0) / .16); k = b(STR, 1) + b(MOD, 1.); nx, ix = NK[0] + 78 * k, IP[0] - 78 * k; r = ryst(t, E_ + .1, T - .7, 5); q = ryst(t, RING, BI, 5); return (nx + r, NK[1], -9 + 7 * k), (ix + r * .8 + q, IP[1] + q * .3, 6 - 9 * k)
SKK = [(0., 966, 1010, .98, 0), (1.3, 966, 1012, 1.0, -.6), (2.62, 960, 1020, 1.05, -1.2), (C_ - .01, 690, 1010, 1.28, 6), (6.75, 700, 990, 1.36, 8), (D_ + .14, 1206, 900, 1.26, -5), (8.45, 1206, 905, 1.34, -7), (E_ + .16, 962, 1040, 1.0, 0), (T - .5, 962, 1040, 1.02, 1), (T, 966, 1010, .98, 0)]
def kam(t):
    for (a, *p), (b, *q) in zip(SKK, SKK[1:]):
        if a <= t <= b: k = float(ss(0, 1, (t - a) / (b - a))); return [x + (y - x) * k for x, y in zip(p, q)]
    return list(SKK[0][1:])
def matrix(cx, cy, z, v): a = np.radians(v); c, s = np.cos(a) / z, np.sin(a) / z; return np.array([[c, s, cx - 540 * c - 960 * s], [-s, c, cy + 540 * s - 960 * c]])
def bordet(t):
    cx, cy, z, v = kam(t); M = matrix(cx, cy, z, v); g = lambda I: cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); al = g(bord()); q = g(bordting()); (nx, ny, nr), (ix, iy, ir) = tlfpos(t)
    al = al * (1 - q[..., 3:]) + q[..., :3]; trip = float(ss(TRIP - .04, TRIP + .1, t) * (1 - ss(E_ - .12, E_ + .1, t))); f = 6 * t; blaa = tone(.46, .60, 1.05) if RING - .04 < t < 5.5 or t > E_ + .3 and t < T - .55 else tone(.52, .56, 1.0) if t < C_ or t > E_ else tone(.62, .72, .98); blaa = blaa * (1 - trip) + trip * tone(.85 + .4 * np.sin(f * 2), .42 + .22 * np.sin(f * 2 + 2.6), .95 + .3 * np.sin(f * 2 + 4.2))
    p = 1 + .22 * np.sin(14 * t) * (RING < t < BI or t > E_ + .3 and t < T - .55); s = (1.05 if t < RING - .04 or t > T - .55 else 1.3) * p; L = lyspl(M, ix, iy, 200, 440, s, blaa, ir) + lyspl(M, nx, ny - 130, 100, 60, .95 * lcd_(t)[1], tone(.42, 1.0, .55), nr) + tone(.085, .095, .16); L = cv2.resize(L, (W, H), interpolation=cv2.INTER_LINEAR); O = al * L
    def tl(c):
        c.translate(540, 960); c.rotate(v); c.scale(z, z); c.translate(-cx, -cy); nokia_(c, nx, ny, NK[2], nr, t); udklip.iphone(c, ix, iy, IP[2], sk_iphone(t), ir, skygge=(0, 0, 4, .7))
    q = flade(tl); lk = np.clip(cv2.resize(L.mean(2), (W, H)) * 1.0, 0, 1)[..., None]; sk = _lys_maske(t, cx, cy, z, v, nx, ny, nr, ix, iy, ir); d = sk + (1 - sk) * (.34 + .50 * lk) * tone(.80, .88, 1.12); q3 = q[..., :3] * d; O = O * (1 - q[..., 3:]) + q3
    if trip > 0: x = np.arange(H, dtype=f32)[:, None]; mx, my = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32)); O = cv2.remap(O.astype(f32), mx + 16 * trip * np.sin(my / 62 + 9 * t), my + 12 * trip * np.sin(mx / 70 + 8 * t), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return O
def _lys_maske(t, cx, cy, z, v, nx, ny, nr, ix, iy, ir):
    def m(c):
        c.translate(540, 960); c.rotate(v); c.scale(z, z); c.translate(-cx, -cy); c.save(); c.translate(ix, iy); c.rotate(ir); w = IP[2] * .485; c.drawRRect(RR(-w / 2 + 14, -IP[2] / 2 + 14, w / 2 - 14, IP[2] / 2 - 14, 60), P((255, 255, 255))); c.restore(); c.save(); c.translate(nx, ny); c.rotate(nr); h = NK[2]; c.drawRRect(RR(-h * .152, -h * .245, h * .152, -h * .03, 8), P((255, 255, 255), lcd_(t)[1])); c.restore()
    return flade(m)[..., 3:]
# ---------- sengen, lige oppefra ----------
def _hoejde(b):
    y, x = np.mgrid[0:H // 2, 0:W // 2].astype(f32) * 2; n = lambda s, q: stoej(s, W // 2, H // 2, q); se = lambda cx, cy, a, bb, p: np.clip(1 - (np.abs((x - cx) / a) ** p + np.abs((y - cy) / bb) ** p), 0, 1) ** .45
    lag = 5 * n(1, 22) + 3 * n(2, 7); pude = 95 * se(395, 690, 330, 215, 3.2); pude = pude + (pude > 1) * (9 * n(3, 26) + 5 * n(4, 9)) - 46 * np.exp(-(((x - 420) / 130) ** 2 + ((y - 720) / 120) ** 2)); a = np.radians(12); u = (x - 430) * np.cos(a) + (y - 1300) * np.sin(a); w = -(x - 430) * np.sin(a) + (y - 1300) * np.cos(a); kr = (118 + 8 * b) * np.exp(-((u / 165) ** 2)) * ss(-560, -380, w) * (1 - .35 * ss(60, 700, w)); fo = np.abs(np.sin((x * .9 + y * .35) / 88 + 2.2 * n(5, 90))) ** .55; dy = kr + 34 * (1 - fo) * (.4 + .6 * np.exp(-((u / 330) ** 2))) + 14 * n(6, 40) + 4 * n(7, 12); kant = 880 + 26 * np.sin(x / 130) + 14 * np.sin(x / 47); m = ss(kant - 6, kant + 6, y) * ss(18, 26, x) * (1 - ss(745, 753, x)); fl = 30 * ss(kant - 4, kant + 24, y) * (1 - ss(kant + 96, kant + 122, y)); return x, y, lag + pude, dy + fl + 28, m, ss(kant + 104, kant + 116, y), kant
@lru_cache(4)
def seng(i):
    b = np.sin(i / 3 * np.pi / 1.); x, y, l, d, m, bro, kant = _hoejde(b); h = (l * (1 - m) + d * m).astype(f32); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 16, cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 16; nz = 1 / np.sqrt(1 + gx ** 2 + gy ** 2); def_ = lambda lx, ly, lz: np.clip((-gx * lx - gy * ly + lz) * nz / np.sqrt(lx ** 2 + ly ** 2 + lz ** 2), 0, 1); maane = def_(-.75, -.55, .72); tlf = def_(1.1, .05, .42); ao = np.clip(1 + (h - pust(h, 26)) / 62, .35, 1.15); st = np.abs(((x + y * .02) % 74) - 37) < 2.4; al = np.where(m[..., None] > .5, np.where(bro[..., None] > .5, tone(.30, .36, .54), tone(.70, .74, .84)), tone(.62, .66, .76)); al = al * (1 - .22 * (st & (m > .5) & (bro > .5)))[..., None] * (1 + .05 * stoej(9, W // 2, H // 2, 1.)[..., None]); 
    gu = x > 770; g_ = stoej(11, W // 2, H // 2, 3) * .06 + .10 * (np.abs(((x - 770) % 150) - 75) > 73); al = np.where(gu[..., None], tone(.30, .24, .20) * (1 + g_)[..., None], al); maane, tlf = np.where(gu, .75, maane), np.where(gu, .8, tlf); ao = np.where(gu, .45 + .55 * ss(770, 860, x), ao); f = lambda q: cv2.resize(q.astype(f32), (W, H), interpolation=cv2.INTER_CUBIC); return f(al), f(maane)[..., None], f(tlf)[..., None], f(ao)[..., None]
@lru_cache(None)
def haar():
    w = 330; y, x = np.mgrid[0:w, 0:w].astype(f32); r = np.hypot((x - 165) / 112, (y - 165) / 128); n = np.abs(stoej(21, w, w, 3.4)) + .6 * np.abs(stoej(22, w, w, 1.8)); k = 1 - ss(.90, 1.02, r + .05 * stoej(23, w, w, 5)); z = np.sqrt(np.clip(1 - r ** 2, 0, 1)); L = (.05 + .12 * n * z + .20 * np.clip(-(x - 165) / 112 * .7 - (y - 165) / 128 * .5 + .2, 0, 1) * n) * k; return til_skia(np.dstack([L * .62, L * .66, L * .86, k]) * 255)
def sengen(t):
    u = t - B_; k = float(ss(3.75, 4.75, t)); z = 1.03 + .05 * u + 1.05 * k; cx, cy = 540 + 370 * k, 960 + 50 * k; i = int(t * 6) % 6; al, mn, tl, ao = seng(min(i, 6 - i)); y, x = np.mgrid[0:H // 4, 0:W // 4].astype(f32) * 4; a = np.radians(16); X, Y = (x - 260) * np.cos(a) + (y - 760) * np.sin(a), -(x - 260) * np.sin(a) + (y - 760) * np.cos(a); V = ss(-420, -404, X) * (1 - ss(404, 420, X)) * ss(-560, -544, Y) * (1 - ss(700, 716, Y)) * ss(8, 18, np.abs(X)) * ss(8, 18, np.abs(Y - 40)); V = cv2.resize(pust(V, 2.2), (W, H))[..., None]; on = lcd_(t)[1]; pu = (.55 + .45 * abs(np.sin(9 * t))) if t > 3.4 else .1; d = cv2.resize(1 / (1 + (np.hypot(x - 905, y - 1040) / 210) ** 2.1), (W, H))[..., None]
    B = al * ao * (tone(.055, .065, .12) + mn * V * tone(.40, .50, .86) * 1.15 + tl * d * on * pu * tone(.62, 1.0, .68) * 1.2)
    def ting(c):
        c.save(); c.translate(420, 730); c.rotate(-14); im = haar(); c.drawOval(R(-96, 40, 96, 190), P((74, 52, 44))); c.drawOval(R(86, -26, 126, 42), P((92, 64, 54))); c.drawOval(R(94, -14, 118, 28), P((54, 36, 32))); c.drawImage(im, -165, -165); c.restore()
    def bo(c):
        c.drawRect(R(792 + 14, 760 + 20, 1100, 1420 + 26), P((0, 0, 0), .6, sloer=20)); c.drawRRect(RR(792, 760, 1110, 1420, 8), Sh(lin_((792, 0), (1100, 0), [(96, 74, 58), (120, 94, 72), (92, 70, 54)]))); q = np.random.default_rng(2); [c.drawPath(blod([(q.uniform(792, 1000), y), (900, y + q.uniform(-5, 5)), (1100, y + q.uniform(-7, 7))], False), P((40, 26, 18), .22, 2)) for y in range(776, 1416, 15)]; c.drawCircle(1000 + 8, 840 + 12, 56, P((0, 0, 0), .5, sloer=9)); c.drawCircle(1000, 840, 54, P((168, 186, 214), .55)); c.drawCircle(1000, 840, 54, P((236, 242, 250), .8, 5)); c.drawCircle(1000, 840, 41, P((120, 150, 190), .5)); c.drawOval(R(972, 806, 994, 834), P((255, 255, 255), .5))
    q = flade(ting); l = tone(.10, .12, .20) + V * tone(.60, .72, 1.0) + d * on * pu * tone(.6, .95, .66) * .8; B = B * (1 - q[..., 3:]) + q[..., :3] * l * 1.5
    q = flade(bo); B = B * (1 - q[..., 3:]) + q[..., :3] * (tone(.09, .10, .17) + V * tone(.5, .6, .9) + d * on * pu * tone(.72, 1., .74) * 1.25)
    rr = ryst(t, 3.55, 5.0, 3.5); q = flade(lambda c: nokia_(c, 905 + rr, 1130, 400, 8 + rr * .3, t)); ms = flade(lambda c: (c.translate(905 + rr, 1130), c.rotate(8 + rr * .3), c.drawRRect(RR(-61, -98, 61, -12, 6), P((255, 255, 255), on))))[..., 3:]; B = B * (1 - q[..., 3:]) + q[..., :3] * (ms + (1 - ms) * (.22 + .5 * V * .6 + .3 * on * pu) * tone(.8, .95, 1.))
    if t > 2.95:
        def zz(c):
            for j in range(3): p = ((t - 2.95) * .55 + j / 3) % 1; c.save(); c.translate(560 + 120 * p + 14 * np.sin(6 * p + j), 650 - 210 * p * .4 + 0 * j); c.rotate(-10 + 16 * np.sin(4 * p)); txt(c, 'Z', 0, 0, 44 + 60 * p, HV, 'anton', a=float(ss(0, .2, p) * (1 - ss(.7, 1, p))) * .8); c.restore()
        B = oven(B, flade(zz) * float(1 - k))
    M = np.array([[1 / z, 0, cx - 540 / z], [0, 1 / z, cy - 960 / z]]); return cv2.warpAffine(B.astype(f32), M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def kaste(I, dx, dy):
    if abs(dx) > 2: I = cv2.blur(I, (int(min(420, abs(dx))) | 1, 1))
    if abs(dy) > 2: I = cv2.blur(I, (1, int(min(420, abs(dy))) | 1))
    return I
def billede(n):
    t = n / 30; O = sengen(t) if B_ <= t < C_ else bordet(t); s = 0.
    for tc in (B_, C_):
        u = (t - tc) / .15
        if -1 < u < 1: q = .5 * abs(u + 1) ** 3 if u < 0 else 1 - .5 * abs(1 - u) ** 3; q = q if u < 0 else q - 1; d = 1 if tc == B_ else -1; M = np.float32([[1, 0, -d * q * W * .9], [0, 1, 0]]); O = cv2.warpAffine(O.astype(f32), M, (W, H), borderMode=cv2.BORDER_REFLECT); s = 1.5 * (1 - abs(u)) ** 2 / 30 / .15 * W
    O = kaste(O.astype(f32), s, 0); O = O + pust(np.clip(O - .62, 0, 1), 22) * .45
    if t > E_: a = .66 * float(ss(E_ + .1, E_ + .5, t) * (1 - ss(T - .3, T - .02, t))); y = np.arange(H, dtype=f32)[:, None, None]; O = O * (1 - a * ss(1420, 1600, y))
    def top(c):
        for o, k, u in TX.nu(t): bogstaver(c, o, k * (1 - u), 1 + .22 * (1 - ud(k)) + .02 * u)
        note(c, t, 'POV: 17 ubesvarede opkald,\nog du lå bare og sov', 'D1ma – Offline', y=1510, til=3.6, bund=(8, 10, 20)); vand(c, 1880, HV, .30); slut(c, t, E_ + .30, 300, 1626, HV, (255, 66, 70), .30, 1.02, t1=T - .22)
    O = oven(O, flade(top)); return ud8(korn(vig(O, .34, .5, .5, .5), n, .020))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

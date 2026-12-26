"""tingene på vejrkortet: ZK som papudklip, rigtige skyer, solen, flag med 9°, telefon, ur, termometer, skilte og tegningen. python3 plader.py ark ud.jpg viser dem alle"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from tavle import *
import functools
from scipy import ndimage as ndi
RK = skia.Rect.MakeXYWH; TTF_ = f'{SKILL}/template/ting/ttf'
@functools.lru_cache(None)
def tf(n='anton'): return skia.Typeface.MakeFromFile(f'{TTF_}/{n}.ttf')
def P_(f=(1, 1, 1), a=1., st=0): p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*[float(v) for v in f], a)); (p.setStyle(skia.Paint.kStroke_Style), p.setStrokeWidth(st), p.setStrokeCap(skia.Paint.kRound_Cap), p.setStrokeJoin(skia.Paint.kRound_Join)) if st else None; return p
def tegn(w, h, fn): S = skia.Surface(int(w), int(h)); c = S.getCanvas(); c.clear(0); fn(c); a = S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).astype(f32) / 255; return np.power(a[..., :3], 2.2), a[..., 3]
def hx_(s): return tuple(int(s[i:i + 2], 16) / 255 for i in (1, 3, 5))
def skriv(c, s, x, y, st, f=(0, 0, 0), n='anton', sp=0., midt=True, a=1.):
    fo = skia.Font(tf(n), st); b = sum(fo.measureText(q) for q in s) + sp * (len(s) - 1); x = x - b / 2 if midt else x
    for q in s: c.drawString(q, x, y, fo, P_(f, a)); x += fo.measureText(q) + sp
    return b
def _st(h, w, s, sd): r = np.random.default_rng(sd).standard_normal((int(h / s) + 3, int(w / s) + 3)).astype(f32); q = cv2.resize(r, (w, h), interpolation=cv2.INTER_CUBIC); return q
def emalje(alb, a, tyk=7., r=9., gl=.72, slid=1., sd=1, relief=None):
    """emaljeret stål: rund kant, små skaller i kanten og svag ujævnhed"""
    h, w = a.shape; d = cv2.distanceTransform((np.pad(a, 2) > .5).astype(np.uint8), cv2.DIST_L2, 5)[2:-2, 2:-2]; k = np.clip(d / r, 0, 1); ho = tyk * np.sqrt(np.clip(1 - (1 - k) ** 2, 0, 1)) + .10 * _st(h, w, 26, sd) + .05 * _st(h, w, 5, sd + 1)
    if relief is not None: ho = ho + relief
    sk = ((_st(h, w, 5, sd + 2) + _st(h, w, 13, sd + 3) * .9) > (2.55 - .9 * np.clip(1 - d / 13, 0, 1) * slid)) & (d < 40); sk = cv2.GaussianBlur(sk.astype(f32), (0, 0), .7); alb = alb * (1 + .025 * _st(h, w, 40, sd + 4))[..., None]; alb = alb * (1 - sk[..., None]) + f32((.09, .065, .05)) * sk[..., None]; return Ting(alb, a, ho - 1.3 * sk, gl * (1 - .6 * sk), buk=1.)
# ------------------------------------------------------------ ZK: tre billeder fra musikvideoen, trykt, klippet ud og limet på pap. Alle andre i billederne er klippet væk
VAEK = {3: [[(154, 225), (156, 290), (158, 313), (174, 320), (195, 329), (215, 338), (250, 350), (285, 354), (330, 344), (330, 200)], [(58, 446), (66, 430), (100, 404), (125, 413), (150, 428), (180, 442), (220, 454), (270, 462), (318, 464), (345, 457), (372, 441), (400, 421), (430, 405), (460, 390), (484, 374), (497, 372), (504, 400), (511, 440), (506, 455), (493, 468), (488, 490), (490, 530), (20, 530)]], 2: [[(398, 280), (402, 314), (397, 333), (383, 346), (345, 350), (324, 338), (318, 352), (318, 530), (460, 530), (460, 280)], [(0, 440), (60, 440), (44, 476), (0, 530)]], 1: [[(60, 372), (112, 372), (112, 420), (0, 420), (0, 384)]]}
def zk(n, op=2.2, kant=15, bred=None):
    I = cv2.imread(f'{ROD}/zk/p{n}_fri.png', -1); m = I[..., 3].astype(f32) / 255; v = np.zeros(m.shape, np.uint8)
    for p in VAEK.get(n, []): cv2.fillPoly(v, [np.int32(p)], 255, cv2.LINE_AA)
    m *= 1 - v.astype(f32) / 255; m = np.clip((m - .5) / .35, 0, 1); lab, k = ndi.label(m > .3); st = ndi.sum(m > .3, lab, range(1, k + 1)); m *= lab == 1 + int(np.argmax(st))
    if n == 1: m[372:] = 0
    pad = int(kant * 2.4); w, h = int(I.shape[1] * op), int(I.shape[0] * op); C = cv2.resize(I[..., 2::-1], (w, h), interpolation=cv2.INTER_LANCZOS4).astype(f32) / 255; C = np.clip(C + .55 * (C - cv2.GaussianBlur(C, (0, 0), 2.6)), 0, 1); a = cv2.resize(m, (w, h), interpolation=cv2.INTER_CUBIC); a = np.clip((cv2.GaussianBlur(a, (0, 0), 1.6) - .42) / .2, 0, 1)
    C = cv2.copyMakeBorder(C, pad, 0, pad, pad, cv2.BORDER_REPLICATE); a = cv2.copyMakeBorder(a, pad, 0, pad, pad, cv2.BORDER_CONSTANT); H2, W2 = a.shape
    y, x = np.mgrid[0:H2, 0:W2].astype(f32); g = (C @ f32((.3, .59, .11)))[..., None]; C = g + (C - g) * .92; T = np.power(C, 2.2)                         # trykt: fint raster i fire vinkler
    for c_, v_ in ((0, 15), (1, 75), (2, 0)): q = math.radians(v_); u = (x * math.cos(q) + y * math.sin(q)) * 2 * math.pi / 5.; z = (-x * math.sin(q) + y * math.cos(q)) * 2 * math.pi / 5.; ra = .5 + .25 * (np.cos(u) + np.cos(z)); T[..., c_] = T[..., c_] * (.86 + .28 * ra) + .010
    K = cv2.dilate((a > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * kant + 1,) * 2)); K[-kant:] = np.maximum(K[-kant:], cv2.dilate(K[-kant - 1:-kant], np.ones((1, 3), np.uint8))); cs, _ = cv2.findContours(K, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); K = np.zeros((H2, W2), np.uint8); r = np.random.default_rng(n)   # saksen klipper i små rette stykker
    for c in cs: e = cv2.approxPolyDP(c, 3.4, True); cv2.fillPoly(K, [e], 255, cv2.LINE_AA)
    K = K.astype(f32) / 255; hv = f32((.86, .83, .76)); alb = hv + (T - hv) * a[..., None]; d = cv2.distanceTransform((np.pad(K, ((2, 0), (2, 2))) > .5).astype(np.uint8), cv2.DIST_L2, 5)[2:, 2:-2]; ho = 2.4 * np.clip(d / 3.5, 0, 1) + .16 * _st(H2, W2, 90, n) * 6 + .05 * _st(H2, W2, 3, n + 5); return Ting(alb, K, ho, .16 + .10 * a, buk=1.)
# ------------------------------------------------------------ rigtige skyer, klippet ud af den blå himmel (Poly Haven, CC0)
SKYER = dict(a=(292, 152, 566, 268), b=(588, 256, 812, 358), c=(300, 250, 506, 344), d=(1048, 284, 1214, 366), e=(826, 328, 912, 388), g=(1364, 300, 1620, 392), h=(990, 74, 1704, 240), i=(0, 96, 566, 268))
@functools.lru_cache(2)
def _pano(): return cv2.imread(f'{ROD}/sky/kloofendal_48d_partly_cloudy_puresky.jpg')[:2048, :, ::-1]
def sky(n, moerk=0., px=900):
    x0, y0, x1, y1 = [int(v * 8192 / 1800) for v in SKYER[n]]; I = _pano()[y0:y1, x0:x1].astype(f32) / 255; k = px / I.shape[1]; I = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); h, w = I.shape[:2]; s = (I[..., 2] - I[..., 0]) / np.maximum(I[..., 2], .05)
    lo = cv2.GaussianBlur(np.maximum(cv2.dilate(s, np.ones((9, 9))), 0), (0, 0), 30); hi = np.maximum(lo, .30); a = np.clip((hi * .92 - s) / (hi * .92 - .10), 0, 1); a = a * a * (3 - 2 * a)
    lab, q = ndi.label(a > .22); st = ndi.sum(a, lab, range(1, q + 1)); b = np.isin(lab, 1 + np.where(st > .10 * st.max())[0]).astype(f32); a *= np.clip(cv2.GaussianBlur(cv2.dilate(b, np.ones((25, 25))), (0, 0), 6), 0, 1)
    y, x = np.mgrid[0:h, 0:w].astype(f32); e = np.minimum(np.minimum(x, w - x) / (.05 * w), np.minimum(y, h - y) / (.09 * h)); a *= np.clip(e, 0, 1); L = np.power(I @ f32((.3, .59, .11)), 2.2); m = a > .8; lo, hi = np.percentile(L[m], [3, 97]); L = np.clip((L - lo) / (hi - lo), 0, 1.05); C = (.34 + .62 * L)[..., None] * f32((1.0, .99, .975)); C = C * (1 - moerk) + (.10 + .22 * L)[..., None] * f32((.86, .95, 1.10)) * moerk
    g = cv2.GaussianBlur(L * a, (0, 0), 5) * 9; return Ting(C, a, g, 0., buk=.8)
# ------------------------------------------------------------ solen: gul emalje i en ring af messing. Den lyser selv
def solen(px=620, ansigt=None):
    c0 = px / 2; R = px * .285
    def st(c):
        for i in range(16):
            v = i * math.pi / 8; l = px * (.485 if i % 2 == 0 else .425); b = .092; q = skia.Path(); q.moveTo(c0 + math.cos(v - b) * R * 1.16, c0 + math.sin(v - b) * R * 1.16); q.lineTo(c0 + math.cos(v) * l, c0 + math.sin(v) * l); q.lineTo(c0 + math.cos(v + b) * R * 1.16, c0 + math.sin(v + b) * R * 1.16); q.close(); c.drawPath(q, P_(hx_('#e8920c')))
    A, a = tegn(px, px, st); B, b = tegn(px, px, lambda c: (c.drawCircle(c0, c0, R, P_(hx_('#b07a2a'))), c.drawCircle(c0, c0, R - 13, P_(hx_('#ffab12'))))); d = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5); y, x = np.mgrid[0:px, 0:px].astype(f32); r = np.hypot(x - c0, y - c0); ho = np.minimum(d, 22) * .55; ku = 34 * np.sqrt(np.clip(1 - (r / (R - 10)) ** 2, 0, 1)); ri = 9 * np.sqrt(np.clip(1 - ((r - R + 6) / 7.) ** 2, 0, 1)); ho = np.where(b > .5, np.maximum(ku * .8 + 5, ri + 5), ho); alb = A * (1 - b[..., None]) + B * b[..., None]; em = np.where(b > .5, .9 - .3 * (r / R) ** 2, .55).astype(f32)
    if ansigt:
        F, fa = tegn(px, px, lambda c: ansigt(c, c0, R)); alb = alb * (1 - fa[..., None]) + F * fa[..., None]; em = em * (1 - fa); gl_ = .62 * (1 - .6 * fa); ho = ho - 3 * cv2.GaussianBlur(fa, (0, 0), 1.2)
    return Ting(alb, np.maximum(a, b), ho, .62, em=em * .62, buk=.8)
MO = hx_('#1d130a')
def smil(c, m, R, s=1., oj=0., brille=0., mund=1.):
    for e in (-1, 1):
        if brille < 1: c.drawOval(RK(m + e * R * .34 - R * .085 + oj * R * .10, m - R * .30, R * .17, R * .30), P_(MO))
    if mund > 0: q = skia.Path(); q.moveTo(m - R * .48, m + R * .16); q.cubicTo(m - R * .30, m + R * (.16 + .52 * s), m + R * .30, m + R * (.16 + .52 * s), m + R * .48, m + R * .16); c.drawPath(q, P_(MO, 1, R * .085))
    if brille > 0:
        for e in (-1, 1): q = skia.Path(); x = m + e * R * .38; q.moveTo(x - R * .31, m - R * .30); q.lineTo(x + R * .31, m - R * .30); q.cubicTo(x + R * .30, m + R * .16, x - R * .30, m + R * .16, x - R * .31, m - R * .30); c.drawPath(q, P_((.03, .03, .035))); c.drawRect(RK(x - R * .33, m - R * .34, R * .66, R * .09), P_((.02, .02, .02))); c.drawLine(x - R * .16, m - R * .02, x + R * .04, m - R * .20, P_((1, 1, 1), .35, R * .05))
        c.drawRect(RK(m - R * .1, m - R * .33, R * .2, R * .06), P_(hx_('#8d6a2c')))
# ------------------------------------------------------------ skilte af emalje
CR, SO_, BL, RO, GR = '#ece0c4', '#221d18', '#1f4f74', '#c23a22', '#f2b02c'
def skilt(w, h, fn, bund=CR, r=26, kant=SO_, sd=1, **k):
    def f(c): c.drawRoundRect(RK(3, 3, w - 6, h - 6), r, r, P_(hx_(bund))); c.drawRoundRect(RK(15, 15, w - 30, h - 30), r - 9, r - 9, P_(hx_(kant), 1, 5)) if kant else None; fn(c)
    A, a = tegn(w, h, f); return emalje(A, a, sd=sd, **k)
def flag(n=12, tekst='9°', bund='#e9dcc0', blaek=SO_, w=240, h=150):
    """et lille stofflag på en nål, der vifter. n billeder i en løkke"""
    A, a = tegn(w, h, lambda c: (c.drawRect(RK(0, 0, w, h), P_(hx_(bund))), skriv(c, tekst, w / 2 + 6, h * .80, h * .78, hx_(blaek)))); A = A * (1 + .05 * np.sin(np.arange(w) * 1.9)[None, :, None] * np.sin(np.arange(h) * 1.9)[:, None, None]).astype(f32); U = []; Wd, Hd = w + 40, h + 330
    for i in range(n):
        y, x = np.mgrid[0:Hd, 0:Wd].astype(f32); u = (x - 14) / (w * .93); f = 2 * math.pi * i / n; am = np.clip(u, 0, 1) ** .8; b = np.sin(u * 7.2 - f) * am; mx = u * w + 5 * np.cos(u * 7.2 - f) * am; my = (y - 44) + 17 * b; al = cv2.remap(A, mx, my, cv2.INTER_LINEAR, borderValue=0); aa = cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderValue=0); nx = -.85 * np.cos(u * 7.2 - f) * am; ny = np.full_like(nx, .10)
        S_, sa = tegn(Wd, Hd, lambda c: (c.drawRoundRect(RK(8, 26, 9, Hd - 30), 4, 4, P_(hx_('#8b8f94'))), c.drawCircle(12.5, 24, 15, P_(hx_(GR))))); sn = (x - 12.5) / 5.5; ku = np.hypot(x - 12.5, y - 24) < 15; nx = np.where(sa > .5, np.where(ku, (x - 12.5) / 17, np.clip(sn, -.9, .9)), nx); ny = np.where(sa > .5, np.where(ku, (y - 24) / 17, 0), ny); C = al * (1 - sa[..., None]) + S_ * sa[..., None]; U.append(Ting(C, np.maximum(aa, sa), gl=np.where(sa > .5, .75, .08).astype(f32), n=np.dstack([nx, ny])))
    return U
def seddel_(i, n=8, v=1000, px=560):
    """en rigtig 1000-kr.-seddel, der buer. i vælger buen"""
    I = cv2.imread(f'{SKILL}/assets/penge/udklip/seddel-{v}.png', -1); h0 = int(px * I.shape[0] / I.shape[1]); I = cv2.resize(I, (px, h0), interpolation=cv2.INTER_AREA).astype(f32) / 255; C = np.power(I[..., 2::-1], 2.2); a = I[..., 3]; p = 40; y, x = np.mgrid[0:h0 + 2 * p, 0:px].astype(f32); f = 2 * math.pi * i / n; u = x / px + .25 * (y - p) / h0; bu = np.sin(u * 5.2 + f); my = y - p + 20 * bu; mx = x + 6 * np.cos(u * 5.2 + f); C = cv2.remap(C, mx, my, cv2.INTER_LINEAR); a = cv2.remap(a, mx, my, cv2.INTER_LINEAR); return Ting(C, a, gl=.18, n=np.dstack([-.62 * np.cos(u * 5.2 + f), -.18 * np.cos(u * 5.2 + f)]))
def moent_(n): I = cv2.imread(f'{SKILL}/assets/penge/udklip/moent-{n}.png', -1); I = cv2.resize(I, (300, int(300 * I.shape[0] / I.shape[1])), interpolation=cv2.INTER_AREA).astype(f32) / 255; g = I[..., :3].mean(2); return Ting(np.power(I[..., 2::-1], 2.2) * .62, np.clip((bloed(I[..., 3], .8) - .4) / .4, 0, 1), g * 5, .55, buk=.7)

# ------------------------------------------------------------ barnetegningen i farveblyant og kridt
def voks(w, h, D, papir=True, sd=3):
    """D = [(farve, bredde, sti eller funktion, tryk)]. Farven sætter sig kun på papirets knolde"""
    gr = _st(h, w, 2.1, sd) * .6 + _st(h, w, 4.6, sd + 1) * .5; alb = np.empty((h, w, 3), f32); alb[:] = (.80, .775, .71); alb *= (1 + .012 * gr)[..., None]; T_ = np.zeros((h, w), f32)
    for f, st, p, tr in D:
        _, a = tegn(w, h, lambda c: p(c, P_((1, 1, 1), 1, st)) if callable(p) else c.drawPath(p, P_((1, 1, 1), 1, st))); a = bloed(a, 1.1); k = np.clip((a * (1.25 + tr) + gr * .34 - .62) * 2.6, 0, 1) * min(1., .72 + tr * .3); c_ = f32([v ** 2.2 for v in hx_(f)]); alb += (np.minimum(alb, 1) * c_ * 1.12 - alb) * k[..., None]; T_ = np.maximum(T_, k)
    return alb, T_
def sti_(*p, luk=False):
    q = skia.Path(); q.moveTo(*p[0]); [q.lineTo(*a) if len(a) == 2 else q.cubicTo(*a) for a in p[1:]]; (q.close() if luk else None); return q
def skrab(x0, y0, x1, y1, n, sd, ryk=8):
    """et barn, der farver en flade: frem og tilbage"""
    r = np.random.default_rng(sd); q = skia.Path(); q.moveTo(x0, y0)
    for i in range(1, n + 1): y = y0 + (y1 - y0) * i / n; q.lineTo((x1 if i % 2 else x0) + r.uniform(-ryk, ryk), y + r.uniform(-4, 4))
    return q
def _mand(x, y, s, sd=0):
    r = np.random.default_rng(sd); j = lambda: r.uniform(-3, 3); q = skia.Path(); q.addCircle(x + j(), y, 26 * s); [(q.moveTo(a + j(), b), q.lineTo(c + j(), d)) for a, b, c, d in ((x, y + 26 * s, x, y + 104 * s), (x, y + 104 * s, x - 30 * s, y + 160 * s), (x, y + 104 * s, x + 30 * s, y + 160 * s), (x, y + 54 * s, x - 44 * s, y + 84 * s), (x, y + 54 * s, x + 44 * s, y + 80 * s))]; q.addArc(RK(x - 14 * s, y - 12 * s, 28 * s, 24 * s), 20, 140); q.addCircle(x - 9 * s, y - 6 * s, 2); q.addCircle(x + 9 * s, y - 6 * s, 2); return q
def tegning_(px=820, py=1000):
    D = []; A = lambda f, st, p, tr=.45: D.append((f, st, p, tr)); A('#4f8fcf', 9, skrab(330, 40, 790, 200, 13, 2), .05); A('#4f8fcf', 9, skrab(40, 250, 300, 330, 8, 5), .0); A('#f2a71b', 13, skrab(16, 10, 190, 170, 15, 1, 20), .5)
    for i in range(7): v = i * math.pi / 13 + .06; A('#f2a71b', 11, sti_((30 + 215 * math.cos(v), 20 + 215 * math.sin(v)), (30 + 300 * math.cos(v), 20 + 300 * math.sin(v))), .55)
    A('#e07b12', 8, lambda c, p: c.drawArc(RK(-190, -190, 410, 410), -5, 100, False, p)); A('#3f7a2c', 10, skrab(30, 900, 790, 965, 9, 3, 14), .25); A('#3f7a2c', 12, sti_((24, 884), (200, 872, 420, 896, 796, 880)), .5)
    A('#b5452c', 9, skrab(96, 690, 330, 868, 14, 4), .12); A('#7b2a1c', 9, sti_((90, 878), (92, 680), (336, 676), (334, 880)), .55); A('#7b2a1c', 10, sti_((66, 690), (210, 560), (362, 686), luk=True), .6); A('#2b2622', 8, sti_((190, 876), (190, 780), (244, 778), (246, 876)), .5); A('#2f6fa8', 8, lambda c, p: (c.drawRect(RK(114, 712, 52, 50), p), c.drawRect(RK(266, 712, 52, 50), p)), .45)
    for i, (x, s, f) in enumerate(((440, .92, '#2b2622'), (560, 1.05, '#8a2f6e'), (690, .86, '#1f5a34'))): A(f, 8, _mand(x, 890 - 160 * s, s, i), .6)
    alb, _ = voks(px, py, D); a = np.ones((py, px), f32); d = np.minimum.reduce([*np.broadcast_arrays(np.arange(px)[None], px - 1 - np.arange(px)[None], np.arange(py)[:, None], py - 1 - np.arange(py)[:, None])]).astype(f32); ho = 1.4 * np.clip(d / 3, 0, 1) + .9 * _st(py, px, 210, 8) * 3.5 + .05 * _st(py, px, 3, 9); S_, sa = tegn(px, py, lambda c: [(c.save(), c.translate(x, y), c.rotate(v), c.drawRect(RK(-70, -21, 140, 42), P_(hx_('#d9c790'), .78)), c.restore()) for x, y, v in ((66, 40, -42), (px - 60, 44, 40), (56, py - 46, 41), (px - 66, py - 40, -44))]); alb = alb * (1 - sa[..., None]) + S_ * sa[..., None]; return Ting(alb, a, ho + 1.2 * sa, .06 + .3 * sa, buk=1.)
def boks_(aaben, px=460):
    D = []; A = lambda f, st, p, tr=.5: D.append((f, st, p, tr)); A('#6f757b', 11, skrab(66, 96, 394, 384, 22, 6), .25); A('#22252a', 13, sti_((60, 90), (398, 86), (402, 390), (58, 392), luk=True), .7)
    if aaben:
        A('#17181a', 13, skrab(92, 122, 366, 356, 26, 7, 4), .7); A('#c8452f', 9, skrab(120, 210, 340, 344, 13, 8, 5), .3); A('#8f2417', 8, lambda c, p: [c.drawRect(RK(122 + 8 * (i % 2), 318 - 34 * i, 210, 28), p) for i in range(4)], .6); A('#6f757b', 11, skrab(-6, 70, 58, 410, 20, 9, 3), .4); A('#22252a', 12, sti_((60, 92), (2, 56), (0, 428), (58, 392)), .7)
    else: A('#22252a', 11, lambda c, p: (c.drawRect(RK(92, 122, 276, 234), p), c.drawCircle(228, 238, 54, p), c.drawCircle(228, 238, 13, p), [c.drawLine(228 + 54 * math.cos(v), 238 + 54 * math.sin(v), 228 + 80 * math.cos(v), 238 + 80 * math.sin(v), p) for v in np.arange(0, 6.2, math.pi / 2)]), .7)
    A('#22252a', 13, lambda c, p: (c.drawLine(92, 392, 92, 424, p), c.drawLine(368, 392, 368, 424, p)), .7); alb, _ = voks(px, px, D, sd=12); K = np.zeros((px, px), np.uint8); cv2.fillPoly(K, [np.int32([(-4, 34), (430, 58), (436, 440), (-4, 452)] if aaben else [(30, 60), (430, 58), (436, 440), (28, 446)])], 255, cv2.LINE_AA); K = K.astype(f32) / 255; return Ting(alb, K, 1.6 * np.clip(cv2.distanceTransform((K > .5).astype(np.uint8), cv2.DIST_L2, 5) / 3, 0, 1) + .05 * _st(px, px, 3, 2), .05)
# ------------------------------------------------------------ termometeret, hvor graderne er år
TM = dict(w=300, h=2000, y0=1770, pr=78.)
def termometer():
    w, h, y0, pr = TM['w'], TM['h'], TM['y0'], TM['pr']; xr = 112
    def f(c):
        c.drawRoundRect(RK(3, 3, w - 6, h - 6), 60, 60, P_(hx_(CR))); c.drawRoundRect(RK(16, 16, w - 32, h - 32), 48, 48, P_(hx_(SO_), 1, 5))
        for i in range(21): y = y0 - i * pr; l = 62 if i % 5 == 0 or i == 18 else 30; c.drawLine(xr + 34, y, xr + 34 + l, y, P_(hx_(SO_), 1, 7 if l > 40 else 4)); (skriv(c, str(i), 236, y + 24, 66 if i != 18 else 84, hx_(RO if i == 18 else SO_)) if l > 40 and i < 20 else None)
        skriv(c, 'ÅR', 236, y0 - 20 * pr + 20, 62, hx_(SO_))
    A, a = tegn(w, h, f); G_, g = tegn(w, h, lambda c: (c.drawRoundRect(RK(xr - 23, y0 - 20.7 * pr, 46, 20.7 * pr + 40), 23, 23, P_()), c.drawCircle(xr, y0 + 92, 62, P_()))); A = A * (1 - .72 * g[..., None]); d = cv2.distanceTransform((g > .5).astype(np.uint8), cv2.DIST_L2, 5); ho = 9 * np.sqrt(np.clip(1 - (1 - np.clip(d / 23, 0, 1)) ** 2, 0, 1)); K, k = tegn(w, h, lambda c: c.drawCircle(xr, y0 + 92, 50, P_(hx_('#c41f18')))); A = A * (1 - k[..., None]) + K * k[..., None]; return emalje(A, a, sd=5, relief=ho, gl=.80, em=None) if 0 else emalje(A, a, sd=5, relief=ho, gl=.80)
def spritstribe():
    w, h = 30, 256; x = (np.arange(w) - w / 2 + .5) / (w / 2); a = np.ones((h, w), f32); C = np.empty((h, w, 3), f32); C[:] = [v ** 2.2 for v in hx_('#d3231a')]; return Ting(C, a, gl=.85, n=np.dstack([np.broadcast_to(x * .8, (h, w)), np.zeros((h, w))]).astype(f32), em=np.full((h, w), .22, f32))
# ------------------------------------------------------------ uret, politifronten, fodspor, ugens vejr
def ur_skive(px=760):
    m = px / 2
    def f(c):
        c.drawCircle(m, m, m - 4, P_(hx_('#2a2c30'))); c.drawCircle(m, m, m - 34, P_(hx_('#f1ead9')))
        for i in range(60): v = i * math.pi / 30; l, b = (74, 19) if i % 5 == 0 else (24, 6); r = m - 50; c.drawLine(m + math.sin(v) * r, m - math.cos(v) * r, m + math.sin(v) * (r - l), m - math.cos(v) * (r - l), (lambda q: (q.setStrokeCap(skia.Paint.kButt_Cap), q)[1])(P_(hx_('#17181a'), 1, b)))
    A, a = tegn(px, px, f); y, x = np.mgrid[0:px, 0:px].astype(f32); r = np.hypot(x - m, y - m); ri = 16 * np.sqrt(np.clip(1 - ((r - m + 19) / 17.) ** 2, 0, 1)); return Ting(A, a, ri, np.where(r > m - 36, .8, .35).astype(f32), em=np.where(r < m - 36, .55, 0).astype(f32), buk=.9)
def viser(l, b, f, hale=60, px=760):
    A, a = tegn(px, px, lambda c: (c.drawPath(sti_((px / 2 - b / 2, px / 2 + hale), (px / 2 - b * .36, px / 2 - l), (px / 2 + b * .36, px / 2 - l), (px / 2 + b / 2, px / 2 + hale), luk=True), P_(hx_(f))), c.drawCircle(px / 2, px / 2, b * .9, P_(hx_(f))))); return Ting(A, a, 5 * np.clip(cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5) / 5, 0, 1), .6)
def koldfront(L=2600, w=330, sk=140):
    """en koldfront som på vejrkortet: blå linje med trekanter. Den er lavet af politiets blå blink"""
    x = lambda y: 70 + 34 * math.sin(y / 250.) + 16 * math.sin(y / 97.)
    def f(c):
        q = skia.Path(); q.moveTo(x(0), 0); [q.lineTo(x(y), y) for y in range(10, L, 10)]; c.drawPath(q, P_(hx_('#1657c8'), 1, 34))
        for y in range(70, L - 100, sk * 2): c.drawPath(sti_((x(y), y), (x(y + sk * .5) + 150, y + sk * .5), (x(y + sk), y + sk), luk=True), P_(hx_('#1657c8')))
    A, a = tegn(w, L, f); d = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5); return Ting(A, a, 9 * np.sqrt(np.clip(1 - (1 - np.clip(d / 14, 0, 1)) ** 2, 0, 1)), .85, em=np.full(a.shape, .9, f32))
def saal(px=110):
    A, a = tegn(px, px * 2, lambda c: (c.drawPath(sti_((52, 6), (92, 4, 104, 48, 92, 98), (88, 122, 34, 126, 26, 98), (10, 50, 18, 8, 52, 6), luk=True), P_()), c.drawPath(sti_((32, 138), (52, 134, 70, 134, 86, 138), (94, 170, 88, 212, 60, 212), (34, 212, 26, 170, 32, 138), luk=True), P_()))); y = np.arange(px * 2)[:, None]; m = (np.sin(y * .55 + 2.2 * np.abs(np.arange(px)[None] / px - .5) * 6) > -.35).astype(f32); a = a * bloed(m, .8); C = np.empty((px * 2, px, 3), f32); C[:] = (.86, .84, .78); return Ting(C, a, gl=.05, em=np.full(a.shape, .35, f32))
def dag(navn, sol_, px=300, py=480):
    def f(c): (None if sol_ else c.drawRoundRect(RK(32, 142, px - 64, 186), 12, 12, P_(hx_('#6f93a6')))); skriv(c, navn, px / 2, 118, 96, hx_(SO_)); skriv(c, '25°' if sol_ else '9°', px / 2 + (8 if sol_ else 14), py - 44, 112, hx_(RO if sol_ else SO_))
    T_ = skilt(px, py, f, '#f5d27a' if sol_ else CR, 24, sd=ord(navn[1])); q = solen(230) if sol_ else sky('b', 0, 270); y0, x0 = 132 + (0 if sol_ else 26), (px - q.w) // 2; L_ = lambda A: A; a = q.A[..., 3:].astype(f32) / 255
    for D, E in ((T_.A, q.A), (T_.B, q.B)): U = D[y0:y0 + q.h, x0:x0 + q.w]; e = E.astype(f32); e[..., 3 if D is T_.A else 9:] = e[..., 3 if D is T_.A else 9:]; V = U.astype(f32) * (1 - a) + e; V[..., 3] = np.maximum(V[..., 3], U[..., 3]) if D is T_.A else V[..., 3]; U[:] = np.clip(V, 0, 255).astype(np.uint8)
    T_.mip = [(T_.A, T_.B)]
    while max(T_.mip[-1][0].shape[:2]) > 160 and len(T_.mip) < 4: T_.mip.append(tuple(cv2.resize(z, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for z in T_.mip[-1]))
    return T_
def ikon(c, n, x, y, s, f):
    if n == 'LIKE': c.drawPath(sti_((x, y + s * .9), (x - s * 1.5, y - s * .1, x - s * .95, y - s * 1.1, x, y - s * .38), (x + s * .95, y - s * 1.1, x + s * 1.5, y - s * .1, x, y + s * .9)), P_(f))
    elif n == 'FØLG': c.drawCircle(x, y, s * .86, P_(f)); p = P_(hx_(GR), 1, s * .24); c.drawLine(x - s * .42, y, x + s * .42, y, p); c.drawLine(x, y - s * .42, x, y + s * .42, p)
    else: c.drawRoundRect(RK(x - s, y - s * .8, 2 * s, s * 1.35), s * .4, s * .4, P_(f)); c.drawPath(sti_((x - s * .5, y + s * .4), (x - s * .62, y + s * 1.0), (x + s * .1, y + s * .5), luk=True), P_(f)); [c.drawCircle(x + e * s * .45, y - s * .12, s * .13, P_(hx_(GR))) for e in (-1, 0, 1)]
def slutskilt(n, under): return skilt(480, 420, lambda c: (ikon(c, n, 240, 118, 62, hx_(RO if n == 'LIKE' else SO_)), skriv(c, n, 240, 296, 124, hx_(SO_)), skriv(c, under, 240, 366, 40, hx_(SO_), 'inter-600')), GR, 34, sd=len(n))
def maskesol(k, oj, st, px=760):
    import maske as mk; m = px / 2; S_ = skia.Surface(px, px); c = S_.getCanvas(); c.clear(0); mk.maske(c, m, m - 14, px * .285 * 2 * .985 * .82, k, oejne=oj, stroeg=st); a = S_.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).astype(f32) / 255; return Ting(np.power(a[..., :3], 2.2), a[..., 3], gl=.03, n=np.zeros((px, px, 2), f32))
def telefon(t):
    import udklip as uk, skaerme as sm; h = 900; w = int(h * .52); S_ = skia.Surface(w + 40, h + 40); c = S_.getCanvas(); c.clear(0); uk.iphone(c, (w + 40) / 2, (h + 40) / 2, h, skaerm=lambda c, w, h: sm.opkald(c, w, h, 'Müsteri', t, 'mobil', ('#7a4a1c', '#3b2412', '#140d08')), skygge=None); a = S_.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).astype(f32) / 255; al = a[..., 3]; em = np.zeros(al.shape, f32); em[60:-60, 44:-44] = .85; return Ting(np.power(a[..., :3], 2.2), al, 4 * np.clip(cv2.distanceTransform((al > .5).astype(np.uint8), cv2.DIST_L2, 5) / 14, 0, 1), .75, em=em)
def tekst888():
    W_, HH = 620, 190; S1 = skia.Surface(124, 38); c = S1.getCanvas(); c.clear(0); fo = skia.Font(tf('blok') if os.path.exists(f'{TTF_}/blok.ttf') else tf('inter-600'), 26); fo.setEdging(skia.Font.Edging.kAlias); c.drawString('TEKST-TV', 4, 27, fo, skia.Paint(Color=0xFFFFFFFF)); fo.setSize(26); q = S1.toarray()[..., 3]; A = np.zeros((HH, W_, 3), f32); m = cv2.resize(q, (W_, HH), interpolation=cv2.INTER_NEAREST).astype(f32) / 255; A[:] = (.004, .004, .004); A += m[..., None] * f32((1., .85, .05)); return Ting(A, np.ones((HH, W_), f32), gl=.3, em=m * .9)
# ------------------------------------------------------------ saksen (rigtigt foto, CC0), papiret ZK bliver klippet ud af, politibilen, lynet og dobbeltskiltene
def saks():
    """to halvdele, der drejer om skruen"""
    I = cv2.imread(f'{ROD}/foto/saks.jpg')[:, :, ::-1]; g = I.mean(2); m = (g < 118).astype(np.uint8); l, n = ndi.label(m); s = ndi.sum(m, l, range(1, n + 1)); m = (l == 1 + int(np.argmax(s))).astype(np.uint8) * 255; m[1270:, :463] = 0
    for cx, cy, ax, ay, v in ((356, 268, 90, 97, -14), (584, 270, 88, 97, 14)): cv2.ellipse(m, (cx, cy), (ax, ay), v, 180, 360, 255, 36, cv2.LINE_AA)
    for cx, cy, ax, ay, v in ((361, 284, 72, 94, -10), (577, 286, 70, 94, 10)): cv2.ellipse(m, (cx, cy), (ax, ay), v, 0, 360, 0, -1, cv2.LINE_AA)
    cv2.fillPoly(m, [np.int32([(296, 372), (330, 384), (396, 470), (404, 520), (370, 560), (300, 430)])], 0); cv2.fillPoly(m, [np.int32([(655, 372), (620, 384), (548, 470), (538, 520), (580, 560), (650, 430)])], 0); cv2.fillPoly(m, [np.int32([(300, 350), (380, 370), (440, 380), (440, 690), (412, 690), (410, 540), (398, 480), (360, 410)])], 255, cv2.LINE_AA); cv2.fillPoly(m, [np.int32([(640, 350), (560, 372), (500, 380), (500, 690), (534, 690), (536, 530), (548, 470), (590, 412)])], 255, cv2.LINE_AA)
    for cx, cy, ax, ay, v in ((361, 284, 72, 94, -10), (577, 286, 70, 94, 10)): cv2.ellipse(m, (cx, cy), (ax, ay), v, 0, 360, 0, -1, cv2.LINE_AA)
    for a in ((455, 180, 482, 232),): m[a[1]:a[3], a[0]:a[2]] = 0
    C = np.power(np.minimum(I.astype(f32) / 255, .30), 2.2) * 1.5; C[:, :, :] = np.where((np.abs(np.mgrid[0:I.shape[0], 0:I.shape[1]][0] - 0) < 0)[..., None], C, C); C = np.minimum(C, f32((.045, .050, .062))); m = bloed(m.astype(f32) / 255, 1.); m = np.clip((m - .35) / .4, 0, 1); U = []; y, x = np.mgrid[0:I.shape[0], 0:I.shape[1]]
    for e in (-1, 1): k = m * np.where(y < 690, (x * e > 470 * e), 1); q = np.clip(cv2.distanceTransform((k > .5).astype(np.uint8), cv2.DIST_L2, 5), 0, 17); U.append(Ting(C + np.where(y > 690, .035, 0)[..., None].astype(f32), k.astype(f32), 15 * np.sqrt(np.clip(1 - (1 - q / 17) ** 2, 0, 1)) * np.where(y < 690, 1, .35).astype(f32), np.where(y < 690, .45, .75).astype(f32)))
    return U                                                                          # skruen sidder i (474, 783) af (960, 1439)
def ark_med_hul(z, w=1130, h=1130, yo=70):
    """papiret omkring ZK: stiplet linje og et hul, der passer til ham"""
    K = np.zeros((h, w), f32); a = z.A[..., 3].astype(f32) / 255; x0 = (w - z.w) // 2; hh = min(h - yo, z.h); K[yo:yo + hh, x0:x0 + z.w] = a[:hh]; K[yo + hh - 6:] = np.maximum(K[yo + hh - 6:], K[yo + hh - 7:yo + hh - 6]); alb = np.empty((h, w, 3), f32); alb[:] = (.80, .77, .69); d = cv2.distanceTransform((K < .5).astype(np.uint8), cv2.DIST_L2, 5); cs, _ = cv2.findContours((d > 13).astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE); S_ = np.zeros((h, w), np.uint8)
    for c in cs:
        c = c[:, 0]
        for i in range(0, len(c) - 14, 26): q = c[i:i + 14]; (cv2.polylines(S_, [q], False, 255, 4, cv2.LINE_AA) if 8 < q[:, 0].min() and q[:, 0].max() < w - 8 and 8 < q[:, 1].min() and q[:, 1].max() < h - 8 else None)
    alb = alb * (1 - S_[..., None].astype(f32) / 255 * .86); return Ting(alb, np.clip(1 - K * 1.02, 0, 1), 2 * np.clip(d / 3, 0, 1) + .9 * _st(h, w, 160, 3) * 3 + .05 * _st(h, w, 3, 4), .08)
def politibil(px=900):
    import bil; h = 420; S_ = skia.Surface(px, h); c = S_.getCanvas(); c.clear(0); bil.tegn(c, 'papir', px / 2, h - 40, px * .94, 'side', lak='#f3f4f2', maerke='mercedes', gulv=False); a = S_.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).astype(f32) / 255; return np.power(a[..., :3], 2.2), a[..., 3]
def lynet(px=340):
    k = px / 340.; q = lambda: sti_(*[(a * k, b * k) for a, b in ((190, 16), (60, 280), (156, 280), (104, 494), (286, 214), (184, 214), (262, 16))], luk=True); A, a = tegn(px, int(px * 1.5), lambda c: (c.drawPath(q(), P_(hx_(SO_), 1, 26 * k)), c.drawPath(q(), P_(hx_('#ffb612'))))); return emalje(A, a, r=9 * min(1, k * 1.2), sd=8)
def udsigt(overst, slags, bund, px=560, py=640, nederst=''):
    """stort skilt med et rigtigt vejr i midten"""
    T_ = skilt(px, py, lambda c: ((c.drawRoundRect(RK(44, 160, px - 88, py - 300), 16, 16, P_(hx_('#6f93a6'))) if slags in ('graa', 'regn') else None), skriv(c, overst, px / 2, 146 if 'Å' in overst else 132, 104 if len(overst) < 8 else 96, hx_(CR if bund in (BL, '#3a4149') else SO_)), skriv(c, nederst, px / 2, py - 52, 92, hx_(CR if bund in (BL, '#3a4149') else RO)) if nederst else None), bund, 34, CR if bund in (BL, '#3a4149') else SO_, sd=len(overst)); dele = dict(sol=[(solen(400), 0, 0)], torden=[(lynet(190), 16, 84), (sky('a', .25, 500), 0, -50)], graa=[(sky('b', .0, 430), 10, 10)], regn=[(sky('a', .6, 480), 0, 0)])[slags]
    for q, dx, dy in dele: indsaet(T_, q, px // 2 + dx, 165 + (py - 165 - (130 if nederst else 40)) // 2 + dy)
    return T_
def indsaet(T_, q, cx, cy):
    y0, x0 = int(cy - q.h / 2), int(cx - q.w / 2); ya, xa, yb, xb = max(0, y0), max(0, x0), min(T_.h, y0 + q.h), min(T_.w, x0 + q.w); sl = np.s_[ya - y0:yb - y0, xa - x0:xb - x0]; a = q.A[sl][..., 3:].astype(f32) / 255; sk = cv2.GaussianBlur(a[..., 0], (0, 0), 7); U = T_.A[ya:yb, xa:xb]; sk = np.roll(sk, (10, 8), (0, 1))[..., None]; U[..., :3] = (U[..., :3] * (1 - .35 * sk)).astype(np.uint8)
    V = U.astype(f32); al = V[..., 3:].copy(); V = V * (1 - a) + q.A[sl]; V[..., 3:] = al; U[:] = np.clip(V, 0, 255).astype(np.uint8); U = T_.B[ya:yb, xa:xb]; U[:] = np.clip(U * (1 - a) + q.B[sl], 0, 255).astype(np.uint8); T_.mip = [(T_.A, T_.B)]
    while max(T_.mip[-1][0].shape[:2]) > 160 and len(T_.mip) < 4: T_.mip.append(tuple(cv2.resize(z, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for z in T_.mip[-1]))
def politi_(px=900):
    """dansk patruljevogn: hvid, blå og gule felter og POLITI på døren. Blinket er sit eget lag"""
    A, a = politibil(px); h = a.shape[0]
    def f(c):
        for i in range(12):
            for j in range(2): c.drawRect(RK(238 + 32 * i, 268 + 27 * j, 32, 27), P_(hx_('#1b4fa3' if (i + j) % 2 else '#f2d21a')))
        skriv(c, 'POLITI', 430, 260, 60, hx_('#1b4fa3'), 'archivo-900', 3)
    B, b = tegn(px, h, f); b = b * (a > .9); A = A * (1 - b[..., None]) + B * b[..., None]; L_, l = tegn(px, h, lambda c: c.drawRoundRect(RK(404, 98, 130, 30), 10, 10, P_(hx_('#2f7dff')))); A = A * (1 - l[..., None]) + L_ * l[..., None]; al = np.maximum(a, l); K = cv2.dilate((al > .4).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))).astype(f32); K = np.clip((bloed(K, 1.2) - .3) / .4, 0, 1); hv = f32((.84, .83, .78)); A = hv + (A - hv) * al[..., None]; d = cv2.distanceTransform((K > .5).astype(np.uint8), cv2.DIST_L2, 5); return Ting(A, K, 4 * np.clip(d / 5, 0, 1), .5, em=l * .9)

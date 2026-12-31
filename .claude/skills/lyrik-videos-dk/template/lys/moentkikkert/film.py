"""Møntkikkerten: ZK - Udsigt. En hel sang set gennem en kikkert, der koster 20 kroner. Hjemme er gråt, udsigten har farve, og når tiden er gået, klapper den i."""
import os, sys
HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER, os.path.join(HER, '..', '..', 'ting')]
from kikkert import *
import kikkert as _k
from lys import _tf
FR = 1711; T_ = FR / 30; P = 2.37625; B_ = P / 4; HB = P / 2
KICK = [k * HB + o for k in range(-1, 49) for o in (0, 3 * HB / 8, 6 * HB / 8)]; TAKT = [k * HB for k in range(-1, 49)]
fri = lambda t, fart=1., a=1.: (a * (math.sin(t * .9 * fart + .4) + .5 * math.sin(t * 2.3 * fart + 2)), a * (math.sin(t * .7 * fart + 1.7) + .5 * math.sin(t * 1.9 * fart)))      # hånden, der holder kikkerten
rys = lambda t, t0, a=26., f=11.: (0., 0.) if t < t0 else (a * math.exp(-f * (t - t0)) * math.sin(71 * (t - t0)), a * math.exp(-f * (t - t0)) * math.cos(59 * (t - t0)))
stoed = lambda t: slag(t, KICK, 9.)
hold = lambda t, a, b: blod(d_(t, a, b))
# ================================================================ plader og ting
@functools.lru_cache(None)
def gravur(s, st=80, font='anton'):
    f = skia.Font(_tf(font), st); b = f.measureText(s); w, h = int(b) + 40, int(st * 1.4)
    def g(c): c.drawString(s, 21, st * 1.05 + 2.4, f, skia.Paint(AntiAlias=True, Color=skia.Color(255, 214, 190, 120))); c.drawString(s, 20, st * 1.05, f, skia.Paint(AntiAlias=True, Color=skia.Color(26, 14, 10, 225)))
    return skialag(g, w, h)
@functools.lru_cache(None)
def messing(s, st=150, w=720, h=250, lille=None):
    """fabriksskilt i messing med indgraveret navn"""
    def g(c):
        p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [0xFFB98A4A, 0xFFF0CF8E, 0xFFC29150, 0xFFE8C27C, 0xFF9C6F36], [0, .3, .55, .75, 1])); r = skia.Rect.MakeXYWH(6, 6, w - 12, h - 12); c.drawRoundRect(r, 18, 18, p); c.drawRoundRect(skia.Rect.MakeXYWH(20, 20, w - 40, h - 40), 10, 10, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=0x90402508))
        for x, y in ((38, 38), (w - 38, 38), (38, h - 38), (w - 38, h - 38)): c.drawCircle(x, y, 10, skia.Paint(AntiAlias=True, Color=0xFF7A5426)); c.drawLine(x - 7, y - 4, x + 7, y + 4, skia.Paint(AntiAlias=True, StrokeWidth=3, Color=0xFF2E1C08))
        f = skia.Font(_tf('anton'), st); b = f.measureText(s); y = h / 2 + st * .43 + (18 if lille else 0)
        if lille: q = skia.Font(_tf('inter-600'), 26); c.drawString(lille, w / 2 - q.measureText(lille) / 2, 58, q, skia.Paint(AntiAlias=True, Color=0xE0301C08))
        c.drawString(s, w / 2 - b / 2 + 2, y + 3, f, skia.Paint(AntiAlias=True, Color=0xC0FFF0C8)); c.drawString(s, w / 2 - b / 2, y, f, skia.Paint(AntiAlias=True, Color=0xFF24130A))
    r = skialag(g, w, h); n = np.random.default_rng(4).normal(0, 7, (h, 1, 1)); r[..., :3] = np.clip(r[..., :3] + n, 0, 255).astype(np.uint8); return r
@functools.lru_cache(None)
def bankplade():
    import maerker as mk
    def g(c): c.drawRoundRect(skia.Rect.MakeXYWH(4, 4, 892, 212), 14, 14, skia.Paint(AntiAlias=True, Color=0xFF003755)); mk.logo(c, 'danske-bank', 450, 110, 780, farve='#ffffff', skygge=None)
    return skialag(g, 900, 220)
@functools.lru_cache(None)
def felt(s, taendt):
    w, h = 300, 128; f = skia.Font(_tf('anton'), 84); b = f.measureText(s)
    def g(c): c.drawRoundRect(skia.Rect.MakeXYWH(4, 4, w - 8, h - 8), 16, 16, skia.Paint(AntiAlias=True, Color=0xFFFFC163 if taendt else 0xFFEFE4CC)); c.drawRoundRect(skia.Rect.MakeXYWH(12, 12, w - 24, h - 24), 10, 10, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=0xFF1A1210)); c.drawString(s, w / 2 - b / 2, h / 2 + 35, f, skia.Paint(AntiAlias=True, Color=0xFF1A1210))
    return skialag(g, w, h)
@functools.lru_cache(None)
def webp(n): return cv2.cvtColor(cv2.imread(os.path.join(HER, '..', '..', 'ting', 'maerker', 'foto', n + '.webp'), -1), cv2.COLOR_BGRA2RGBA)
@functools.lru_cache(None)
def dankort():
    import udklip as uk; im = uk.kortbillede(); a = im.toarray(colorType=skia.kRGBA_8888_ColorType); return a.copy()
FLY = lambda: pyr('lag/fly.png')[0]
def moent(L, x, y, d, grad=0., rot=0., lys=1., slor=0.):
    """20-kronen, der drejer om sig selv"""
    c = math.cos(math.radians(grad)); I = webp('moent-20kr' if c >= 0 else 'moent-20kr-dronning'); k = max(.05, abs(c)); return lagpaa(L, I, x, y, d / I.shape[1], rot, lys=lys * (.75 + .5 * k), slor=slor, sx=k)
def sedler(t, lag, vaerdier=(1000,), n=16, b=(150, 560), fart=1.35, seed=4):
    import seddel as sd; return skialag(lambda c: sd.regn(c, t, n, 4., seed, lag, b, fart, vaerdier))
def over(L, rgba, lys=1., slor=0., al=1.): a = rgba[..., 3:].astype(f32) / 255; F = LUT[rgba[..., :3]]; U = np.dstack([F * a, a]) if True else 0; U = bloed(U, slor) if slor else U; return L * (1 - U[..., 3:] * al) + U[..., :3] * lys * al
# ================================================================ kikkerten udefra: tre slags lys
@functools.lru_cache(6)
def _bokeh(i=0): return uskarp(se(klip('nat', .5 + i), 960, 540, 1.8, til=(540, 960)), 26)
def himmel_rosa(x, y, s, s0): k = .66 * (s / s0) ** .4; return bag(998 + (540 - x) / k * .55, 1500 + (1010 - y) / k * .5, k)
def nat_bag(x, y, s, s0): k = .66 * (s / s0) ** .4; L = bag(998 + (540 - x) / k * .4, 1500 + (1010 - y) / k * .5, k) * f32((.10, .11, .20)); return top(L + _bokeh() * f32((1.5, 1.05, .7)) * .8, .55, 250, 900)
ROSA = dict(lys=(1.12, 1., .98)); NAT = dict(lys=(.17, .19, .30), hlys=(.36, .33, .46))
def ude(bagfn, s0, lyskw, plader=(), oejne=None, **kw):
    def tegn(x, y, s, V=None, oeje=1):
        o = list(oejne or ((None, 0, 0), (None, 0, 0)))
        if V is not None: o[oeje] = (V, 1., 0.)
        return kikkert(bagfn(x, y, s, s0), x, y, s, oejne=o, plader=plader, **lyskw, **kw)
    return tegn
KR = lambda: ((gravur('20 KR.', 90), (560, 1168), 150, -3),)
# ================================================================ scenerne
def s_moent(t):
    """0: mønten falder i slidsen. Samme billede slutter og begynder filmen"""
    tt = t if t < 20 else t - T_ if t > 50 else t - 20 * P; s = .60 + .012 * tt; x, y = 442 + 2 * math.sin(tt), 1012 + rys(tt, 0, 9)[1]; g = d_(tt, .06, .22); luk = 1 - ud(g); vis = .85 * ud(d_(tt, .10, .3))
    def foer(L, B):
        if tt > .10 or tt < -.24: return L
        f0 = d_(tt, -.22, 0.); u, v = paa(B, SLIDS); d = 200 * s / .6; I = 0; n = 9 if tt < .02 else 2          # flere billeder i samme eksponering, så faldet er sløret
        for j in range(n):
            q = tt - j / n / 200; f = d_(q, -.22, 0.); yy = v - d / 2 - 1750 * (1 - f ** 1.7) if q < 0 else v - d / 2 + d * 1.05 * q / .075; I = I + moent(L.copy(), u, yy, d, 540 * (1 - f0) ** 1.1, 14 * (1 - f0), 1.15)
        I = I / n; e = np.clip((v - 3 - np.arange(H)) / 3 + .5, 0, 1)[:, None, None].astype(f32); return L * (1 - e) + I * e
    return 'u', x, y, s, ude(himmel_rosa, .60, ROSA, KR(), ((f32((1., .78, .5)), vis, luk), (f32((1., .78, .5)), vis, luk)), rot=rys(tt, .02, 1.6, 9)[0], foer=foer)
def s_blok(t):
    x, y = fri(t, 1., 14); L = graa(se('foto/30079891', 1050 + x, 1900 - 250 * d_(t, .5, 2.) + y, .62)); g = gitter(); q = np.random.default_rng(int(t * 30) // 1); return 'i', top(L, .62) * 1.0, dict(ryst=fri(t, 1, 3))
def s_fly(t):
    """væk herfra: ordet står i himlen, og flyet flyver hen over det"""
    y = gitter()[1] / H; L = ((.16 + .30 * y) * (.70 + .6 * stoej(W, H, 700, 6, 5)))[..., None] * f32((.97, .99, 1.05)); k = d_(t, 2.17, 2.26); L = verdord(L, ordmaske('HERFRA', 540, 1275 - 14 * (t - 2.2), 345), None, (.93, .90, .84), .13 + .87 * k, .06); u = (t - 1.74) / .80; L = lagpaa(L, FLY(), mix(40, 1010, u), mix(1470, 850, u), mix(1.75, 1.0, u), 92 + 3 * u, lys=1., slor=1.5); return 'i', top(L, .5), dict(fok=16 * math.exp(-8 * max(0, t - 1.8)), ryst=rys(t, 2.19, 9))
def s_moelle(t):
    z = 1.28 + .05 * (t - 3); x, y = fri(t, 1., 10); px, py = 1690 + x, 610 + y; L = se('lag/moelle', px, py, z); hm = se_maske('lag/h_moelle.png', px, py, z); L = aften(L, hm, C[1] + (1330 - py) * z, 1.0); L = np.where(hm[..., None] > .98, L, guld(L, .45, .75)); k = ud(d_(t, 3.0, 3.14)); L = verdord(L, ordmaske('HOLLANDA', 540, 600 + 60 * (1 - k) - (py - 640) * z, 262), hm, (1, .93, .80), .12 + .88 * k, .08)
    V = pyr('lag/vinge.png')[0]; nx, ny = C[0] + (1690 - px) * z, C[1] + (607 - py) * z
    for i in range(4): L = lagpaa(L, V, nx, ny, z, 62 * t + 90 * i, lys=f32((.95, .66, .52)) * .8)
    return 'i', top(L, .3), dict(ryst=fri(t, 1, 3))
def s_rotterdam(t):
    z = 1.36 + .05 * (t - 4.2); x, y = fri(t, 1., 8); px, py = 1515 + x + 16 * (t - 4.2), 640 + y; L = se('foto/5402027', px, py, z); m = _rm(px, py, z); hz = C[1] + (712 - py) * z; L = aften(L, m, hz, 1.05); L = np.where(m[..., None] > .98, L, guld(L, .5, .8)); k = ud(d_(t, 4.18, 4.34)); L = verdord(L, ordmaske('ROTTERDAM', 515, hz - 4 + 120 * (1 - k), 218), m, (.075, .022, .035), .12 + .88 * k, .03); return 'i', top(L, .3), dict(ryst=fri(t, 1, 3))
@functools.lru_cache(1)
def _rmp(): m = cv2.imread(ROD + '/lag/h_rotterdam.png', 0); m[365:, 1898:2119] = 0; m[624:, 2006:2207] = 0; return [m, cv2.resize(m, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)]
def _rm(px, py, z): return _k._tag(_rmp(), px, py, z, 0, C).astype(f32) / 255
def _by(t, sek, py, z, st=1.):
    """København fra luften: himlen bliver solnedgang, tårnet står foran"""
    I = klip('raad', sek); x, y = fri(t, 1., 5); L = LUT[_k._tag(I, 640 + x, py + y, z, 0, C)]; g = L @ LUM; hz = C[1] + (152 - py) * z; hm = np.clip((g - .28) / .16, 0, 1) * np.clip((hz - gitter()[1]) / 40 + .5, 0, 1); return aften(guld(L, .35, 1.1), hm, hz + 60, 1.0)
def s_udsigt(t): return 'i', top(_by(t, .4 + (t - 5.1), 330 - 30 * (t - 5.1), 2.6), .35), dict(ryst=fri(t, 1, 3), fok=7 * math.exp(-9 * max(0, t - 5.18)))
def s_skaal(t, bagl=False):
    s = (t - 5.55) * 1.6 + .9 if not bagl else 5.2 - (t - 32.75) * 7.5; z = 1.42; L = LUT[_k._tag(klip('skaal', s), 560, 1240, z, 0, (540, 1180))]
    if bagl: L = rosa(L, .25, 1.05)
    else: L = guld(L, .30, 1.25)
    return 'i', top(L, .35), dict(ryst=fri(t, 1, 3), fok=0)
def s_venner(t): x, y = fri(t, 1., 14); z = .60 + .02 * (t - 6.8); L = se('foto/38375466', 1300 + x, 1750 + y, z); return 'i', top(guld(L, .12, 1.0), .35), dict(ryst=fri(t, 1, 3))
def to_kikkerter(t, x0, x1, s, rot0, rot1, d0, d1, lys=ROSA, ov0=None, ov1=None, hop=1., sort=0.):
    """de to venner ved siden af hinanden. Kameraet følger (x0, y) på den venstre"""
    nik = lambda f: hop * (3.2 * math.sin(2 * math.pi * (t / B_ / 2 + f))); st = stoed(t); glo = f32((1., .74, .45))
    def tegn(x, y, k, V=None, oeje=1, hvem=0):
        r = k / s; X = (x, x + (x1 - x0) * r) if hvem == 0 else (x - (x1 - x0) * r, x); L = himmel_rosa(mix(x, 540, .5), y, k, s)
        for i in (0, 1):
            o = [(glo, .75, 0.), (glo, .75, 0.)]
            if V is not None and i == hvem: o[oeje] = (V, 1., 0.)
            L = kikkert(L, X[i], y + 5 * r * st, k, rot=(rot0, rot1)[i] + nik(.5 * i), drej=(d0, d1)[i], nik=.5 * hop * st, oejne=o, plader=KR(), **lys)
        return L
    return tegn
def s_makker(t):
    s = .335; a = hold(t, 7.95, 8.15) * (1 - hold(t, 8.75, 8.95)) + hold(t, 9.15, 9.35); b = hold(t, 8.0, 8.2) * (1 - hold(t, 8.8, 9.0)) + hold(t, 9.2, 9.4); return 'u', 276., 1270., s, to_kikkerter(t, 276., 790., s, 5 * a, -5 * b, .9 * a, -.9 * b)
def s_makker2(t): u = s_makker(t); return 'u', 790., u[2], u[3], lambda x, y, k, V=None, oeje=1: u[4](x, y, k, V, oeje, 1)
def _penge(t, t0, vaerdier, seed, z=2.0, py=300):
    L = _by(t, 2.5 + (t - t0), py, z); ly = f32((.62, .50, .43)); L = over(L, sedler(t * 1.25 + seed, 'bag', vaerdier, 18, (170, 600), 1.2, seed), ly * .85, 1.2); return over(L, sedler(t * 1.25 + seed, 'foran', vaerdier, 10, (420, 860), 1.2, seed + 3), ly, 2.0)
def s_penge(t): return 'i', top(_penge(t, 10., (1000,), 1), .45), dict(ryst=fri(t, 1, 3))
def _magt(t, t0, z, py): hm = se_maske('lag/h_14677240.png', 1300, py, z); L = se('foto/14677240', 1300, py, z); L = aften(L, hm, C[1] + (2200 - py) * z, 1.0); return np.where(hm[..., None] > .98, L, L * f32((1.15, .86, .74)) * .8)
def s_magt(t): return 'i', top(_magt(t, 10.6, .80 + .5 * (t - 10.6), 1900), .3), dict(ryst=rys(t, 10.64, 16))
def s_bjerg(t):
    """kokaina: et bjerg af sne. På "har" hugger et kort ned i det, og så er det pulver"""
    z = 1.35 + .10 * (t - 10.9); L = LUT[_k._tag(klip('bjerg', t - 10.8), 1150, 560, z, 0, (540, 1080))]; g = (L @ LUM)[..., None]; L = np.clip(g * 2.1 - .03, 0, 3) ** 1.1 * f32((1.04, .97, .95)); L = top(L, .62, 200, 1000); t1 = 11.92
    if t > t1 - .16:
        k = d_(t, t1 - .16, t1); dr = ud(d_(t, t1 + .05, t1 + .5)); X = 800 - 270 * dr; Y = mix(-300, 1105, k ** 2.2) + 6 * math.sin(60 * max(0, t - t1)) * math.exp(-14 * max(0, t - t1)); K = L.copy(); K = lagpaa(K, dankort(), X, Y, 690 / dankort().shape[1], -78 - 7 * dr, lys=.92, slor=14 * (1 - k) if k < 1 else 1.2); e = np.clip((1335 + 34 * stoej(W, H, 120, 8, 4) - gitter()[1]) / 9 + .5, 0, 1)[..., None]; L = L * (1 - e) + K * e
        if t > t1:
            q = np.random.default_rng(3); tt = t - t1; S = np.zeros((H // 2, W // 2), f32); a = q.uniform(-math.pi, 0, 420); v = q.uniform(200, 1500, 420) * (q.random(420) ** .6); x = X - 40 + np.cos(a) * v * tt * .8 - 160 * tt; y = 1335 + np.sin(a) * v * tt + 900 * tt * tt; r = q.uniform(1, 5, 420) * (1 + 2 * tt)
            for i in range(420): cv2.circle(S, (int(x[i] * 4), int(y[i] * 4)), int(r[i] * 4), 1., -1, cv2.LINE_AA, 3)
            S = cv2.resize(cv2.GaussianBlur(S, (0, 0), 1.2) + .9 * bloed(S, 16) + 1.3 * bloed(S, 44), (W, H)); L = L + S[..., None] * .85 * math.exp(-2.2 * tt)
    return 'i', L, dict(ryst=rys(t, t1, 30, 9))
def s_blink(t):
    """du forstår, hvad jeg mener: kikkerten blinker med det ene øje"""
    s = .70 + .02 * (t - 12.5); t1 = 13.80; w = hold(t, t1 - .02, t1 + .10) * (1 - hold(t, t1 + .42, t1 + .56)); b0 = hold(t, 12.72, 12.80) * (1 - hold(t, 12.84, 12.94)); r = -7 * hold(t, t1 - .12, t1 + .1) * (1 - hold(t, 14.45, 14.7)) + 2 * math.sin(t * 2.6); st = stoed(t); V = _bokeh(1) * f32((1.3, 1.05, .8)) * 1.6 + f32((.10, .07, .05))
    return 'u', 545. + 6 * math.sin(t), 1330. + 6 * st, s, ude(nat_bag, .7, NAT, (), ((V, 1., b0), (V, 1., max(b0, w))), rot=r, nik=.35 * st, drej=.15 * math.sin(t * 1.3))
def s_penge2(t): return 'i', top(_penge(t, 14.9, (500, 200, 100), 7, 2.6, 330), .45), dict(ryst=fri(t, 1, 3))
def s_magt2(t): return 'i', top(_magt(t, 15.35, 1.9 + .9 * (t - 15.3), 1560), .3), dict(ryst=rys(t, 15.39, 16))
def s_streg(t):
    """kokaina, anden gang: et fly tegner en hvid streg på himlen. På "har" bliver den suget væk"""
    y = gitter()[1] / H; L = (f32((.34, .19, .24)) * (1 - y[..., None]) + f32((.90, .42, .27)) * y[..., None] ** 1.5) * (.82 + .3 * stoej(W, H, 620, 5, 5)[..., None]); p0, p1 = np.array([-60., 1560.]), np.array([1010., 850.]); a = d_(t, 15.58, 16.55); b = blod(d_(t, 16.62, 17.0)) ** 1.5; h = p0 + (p1 - p0) * a * 1.0; n = 90; S = np.zeros((H // 2, W // 2), f32)
    for i in range(n):
        u = b * a + (a - b * a) * i / (n - 1)
        if b >= .995: break
        q = p0 + (p1 - p0) * u; al = max(0., a - u); r = 5 + 26 * min(1, al * 1.6) ** .8; o = np.array([math.sin(u * 47) + .6 * math.sin(u * 113), math.cos(u * 39)]) * 4 * al * 3; cv2.circle(S, (int((q[0] + o[0]) * 4), int((q[1] + o[1]) * 4)), int(r * 4), 1., -1, cv2.LINE_AA, 3)
    S = cv2.resize(.75 * cv2.GaussianBlur(S, (0, 0), 3) + .4 * bloed(S, 12), (W, H)) * (.72 + .5 * stoej(W, H, 46, 9, 4)); S = np.clip(S, 0, 1.1)[..., None]; L = L * (1 - .9 * np.clip(S, 0, 1)) + S * f32((1.25, 1.16, 1.10)); L = lagpaa(L, FLY(), h[0] + 28, h[1] - 18, .52, 36 + 56.5 + 0, lys=1.); return 'i', top(L, .35), dict(ryst=fri(t, 1, 4))
def s_sejl(t): x, y = fri(t, 1., 10); z = 1.30; L = se('foto/18168023', 1500 + x + 60 * (t - 17.5), 880 + y, z); hz = C[1] + (1155 - 880 - y) * z; hm = np.clip((L[..., 2] - .42) / .16, 0, 1) * np.clip((hz - gitter()[1]) / 6 + .5, 0, 1); L = aften(guld(L, .55, .70), hm, hz, 1.); return 'i', top(L, .4), dict(ryst=fri(t, 1, 3))
def s_yacht(t): x, y = fri(t, 1., 8); k = t - 18.4; z = .95 + .30 * ud(k / .5) + .05 * k; L = se('foto/27628884', 1060 + x, 1360 + y, z, -4 + 2 * k); return 'i', top(guld(L, .55, 1.05), .45), dict(ryst=rys(t, 18.47, 14))
def s_maage(t):
    x, y = fri(t, .8, 8); hop = 10 * slag(t, [19.35, 19.62, 20.29, 20.43, 20.61], 12); L = se('foto/19050681' if os.path.exists(ROD + '/foto/19050681.jpg') else 'foto/28186125', 1180 + x, 1050 + y - hop, .92 + .04 * (t - 19.3)); return 'i', top(graa(L, .8) * .86, .5), dict(ryst=fri(t, 1, 3))
def s_skrig(t):
    t1 = 20.91; k = t - t1; d = math.exp(-1.6 * max(0, k)); f = math.sin(k * 2 * math.pi * 15); z = .74 + .08 * ud(k / .12) + .015 * f * d; L = se('foto/28186125', 1560, 900, z, 2.2 * math.sin(k * 80) * d); return 'i', top(graa(L, .72) * .92, .5), dict(ryst=(16 * d * math.sin(k * 97), 16 * d * math.cos(k * 83)), dobbelt=26 * d * f)
def s_taage(t):
    L = LUT[_k._tag(klip('taage', 1.1 + (t - 21.4) * 2.3), 1080, 560, 1.62, 0, C)]; L = graa(L, .97) * .80; r = R0 * 1.0
    for a, b, m in ((22.60, 22.72, .84), (23.02, 23.12, .66), (23.16, 23.34, .40)): r *= mix(1, m / 1., ud(d_(t, a, b))) if m != .4 else mix(1, .62, ud(d_(t, a, b)))
    return 'i', top(L, .55), dict(r=r, ryst=fri(t, 1, 3))
def s_bank(t):
    """bankens egen kikkert ser tilbage på os"""
    k1 = hold(t, 24.28, 24.42); k2 = hold(t, 25.02, 25.16); s = .40 + .05 * k1 + .07 * k2 + .01 * (t - 23.7); st = stoed(t); bg = uskarp(graa(se('foto/7245551', 1250, 820, 1.25)), 9) * .55; gl = f32((.55, .8, 1.)) ; L = kikkert(bg, 540 + rys(t, 25.05, 8)[0], 1215 - 20 * k2 + 5 * st, s, rot=3 * math.sin(t * 2.1) - 5 * k1 + 5 * k2, drej=.9 * (1 - hold(t, 23.95, 24.15)) - .0, nik=.4 * st, lys=(.52, .64, .78), oejne=((gl, .35 + .9 * k2, .30 * (1 - k2)), (gl, .35 + .9 * k2, .30 * (1 - k2))), plader=((bankplade(), (540, 1075), 420, -3.6),)); return 'i', top(L, .4), dict(ryst=fri(t, 1, 4))
def s_kat(t): x, y = fri(t, .7, 8); k = t - 25.9; L = se('foto/18384349', 1330 + x, 960 + y, .84 + .08 * ud(d_(t, 26.3, 26.6)) + .03 * k, 1.5 * math.sin(k * 2)); return 'i', top(guld(L, .35, .95), .5), dict(ryst=fri(t, .7, 3))
def s_forklar(t): L = LUT[_k._tag(klip('zkrampe', 2.55 + (t - 27.0) * 1.0), 650 + 25 * (t - 27), 335, 2.22, 0, C)]; return 'i', top(guld(L, .35, .80), .5), dict(ryst=fri(t, 1, 4), fok=9 * math.exp(-9 * max(0, t - 27.1)))
def s_skilt(t):
    """fabriksskiltet på soklen: ZAMAN. Så vender det, og bagpå står ZK"""
    s = .92 + .03 * (t - 28.4); g = 180 * blod(d_(t, 30.24, 30.46)); ab = blod(d_(t, 29.12, 29.27)); c = math.cos(math.radians(g)) * math.sin(ab * math.pi / 2); p = messing('ZAMAN', 170, 720, 270, 'NAVN') if g < 90 else messing('ZK', 200, 720, 270); st = stoed(t); u = blod(d_(t, 28.4, 28.75)); pl = ((p, (540, 1068), 350, -3.4, max(.03, abs(c)), 1.05 + .8 * slag(t, [29.22, 30.40], 5)),) if ab > 0 else (); return 'u', 268., 560. + 220 * (1 - u) + 4 * st, s, ude(himmel_rosa, .92, ROSA, pl + KR(), ((f32((1, .74, .45)), .7, 0), (f32((1, .74, .45)), .7, 0)), nik=.8 * hold(t, 28.9, 29.15) * (1 - hold(t, 29.9, 30.1)), rot=2 * math.sin(t * 2.2))
def s_zk(t):
    I = klip('zkse', (t - 30.35) * .95 + .02); z = 2.02 + .10 * (t - 30.4); px, py = 945, 400; L = LUT[_k._tag(I, px, py, z, 0, C)]; hm = (cv2.cvtColor(I[0], cv2.COLOR_RGB2LAB).astype(f32)); m = np.clip((132 - hm[..., 2]) / 7, 0, 1) * np.clip((hm[..., 0] - 88) / 18, 0, 1) * np.clip((560 - np.arange(I[0].shape[0])) / 60, 0, 1)[:, None]; m = cv2.GaussianBlur(cv2.erode(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9))), np.ones((3, 3))), (0, 0), 1.6); m = _k._tag([(m * 255).astype(np.uint8)], px, py, z, 0, C).astype(f32) / 255; L = L * f32((1.2, .93, .82)); L = verdord(L, ordmaske('ZK', 715, 800, 640 + 30 * (t - 30.4)), m, (1.1, .74, .32), .95, .10, .5); return 'i', L, dict(ryst=rys(t, 30.42, 16))
def s_nat(t): L = LUT[_k._tag(klip('nat', t - 31.0), 1180, 560, 1.7 + .05 * (t - 31), 0, C)]; L = np.maximum(L - .022, 0); k = .8 + 2.6 * hold(t, 31.78, 31.84) + 1.2 * stoed(t); return 'i', np.minimum(L * f32((1.25, .92, .62)) * k, 1.1) * .9 + f32((.004, .005, .010)), dict(ryst=fri(t, 1, 4))
def s_sol(t): L = LUT[_k._tag(klip('sol', (t - 31.9) * 1.6), 1000, 420, 1.7, 0, C)]; return 'i', top(guld(L, .30, .9), .3), dict(ryst=fri(t, 1, 3))
def s_aedru(t): return s_skaal(t, True)
RUDER = ((1403, 890, 113, 161), (2365, 718, 95, 135), (1891, 1023, 64, 98), (851, 1757, 53, 70), (1557, 1012, 49, 94), (2006, 1047, 62, 100))
@functools.lru_cache(8)
def _blok(n):
    I = pyr('foto/17572911')[0].copy()
    for x, y, w, h in RUDER[:n]: x0, y0, x1, y1 = x - 26, y - 26, x + w + 26, y + h + 26; q = I[y0:y1, x0:x1].astype(f32); m = cv2.GaussianBlur(np.pad(np.ones((y1 - y0 - 24, x1 - x0 - 24), f32), 12), (0, 0), 5)[..., None]; I[y0:y1, x0:x1] = q * (1 - m) + np.minimum(q * .10 + 5, 22) * m
    return [I, cv2.resize(I, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)]
def s_low(t):
    n = sum(t >= a for a in (33.60, 33.94, 34.26, 34.72, 34.94, 35.36)); ned = ud(d_(t, 35.36, 35.7)); L = se(_blok(n), 1560 + fri(t)[0] * 8, 1420 + 900 * ned, .62); g = L @ LUM; L = L * 5.2 + bloed(np.maximum(L - .12, 0), 40) * 3; L = L * f32((1.0, .86, .80)) * (1 - .55 * ned); return 'i', L, dict(ryst=fri(t, 1, 4))
def s_rolex(t):
    """flasher: uret er på størrelse med linsen. langt fra: det er et glimt på en yacht derude. tæt på: man kan læse kronen"""
    E = lambda a, b: math.log(b / a); z0, z1, z2 = 1.0, .012, 2.6; k1 = blod(d_(t, 36.60, 37.12)); k2 = blod(d_(t, 37.40, 37.86)) ** 1.1; lz = math.log(z0 + .10 * (t - 35.6)) * (1 - k1) + math.log(z1) * k1; z = math.exp(lz * (1 - k2) + math.log(z2) * k2); zy = z / .012 * .78; yx, yy = 1290, 2285
    zz = min(zy, 5.); L = se('foto/34053333', yx, yy, zz, til=(C[0], 1130)); L = guld(L, .4, .85); f = d_(math.log(zy), math.log(1.6), math.log(9)); L = L * (1 - f) + uskarp(L, 20) * .35 * f if f > 0 else L; I = webp('rolex'); b = 980 * z
    dy = 250 * k2 * z; L = lagpaa(L, I, 540, 1130 + dy, b / I.shape[1], -8 * (1 - k2), lys=.95) if b > 14 else L; gl = 1.4 * slag(t, [35.66, 36.18, 36.34], 5) + .9 * k1 * (1 - k2) * (.6 + .4 * math.sin(t * 40)) + 1.0 * slag(t, [37.76], 6); X, Y = gitter(); gx, gy = 540 + 150 * min(1, z), 1130 - 230 * min(1, z) + dy; r = np.hypot(X - gx, Y - gy) + 3; st = np.exp(-np.abs(X - gx) / 9) * np.exp(-np.abs(Y - gy) / 190) + np.exp(-np.abs(Y - gy) / 9) * np.exp(-np.abs(X - gx) / 260) + 26 / r + .8 * np.exp(-(r / 210) ** 2); L = L + (st * gl)[..., None] * f32((1.3, 1.12, .85)); return 'i', top(L, .5), dict(ryst=rys(t, 37.78, 14), fok=0)
def s_suri(t): x, y = fri(t, 1., 8); L = se('foto/33384361', 1440 + x, 830 + y, .82 + .04 * (t - 38)); return 'i', top(graa(L) * .9, .5), dict(ryst=fri(t, 1, 3))
def s_chok(t): k = t - 38.68; L = se('foto/14423668', 1330, 960, .74 + .14 * ud(k / .10) + .03 * k, 1.6 * math.sin(k * 60) * math.exp(-9 * max(0, k))); return 'i', top(graa(L) * .95, .5), dict(ryst=rys(t, 38.68, 22))
def s_hest(t):
    k = t - 39.25; I = klip('zkhest', .02 + k * .55, True); bo = 18 * abs(math.sin(k * 2 * math.pi / HB * 1.0)) * math.exp(-1.2 * max(0, k)); L = LUT[_k._tag(I, 680, 285 + bo * .3, 2.25 + .06 * k, 0, C)]; return 'i', top(L * f32((1.2, .92, .80)) * .95, .35), dict(ryst=rys(t, 39.30, 34, 7))
def s_skin(t):
    """han skinner så meget, at linsen får solbriller på"""
    k = t - 40.4; I = klip('zktag', .5 + k * 1.0); u = ud(d_(t, 41.98, 42.30)); z = 2.35 * (1 + .85 * u + .03 * k); sek = .5 + k; hov = 60 + 33.5 * (sek - 1); fod = 193 + 45.5 * (sek - 1); py = mix(185, hov + 8, u); A = _k._tag(I, 1100, py, z, 0, C, False, cv2.BORDER_REPLICATE); L = guld(LUT[A], .42, .95); X, Y = gitter(); f = hold(t, 41.30, 41.50); X, Y = gitter(); ex = -900 + 1500 * f; m = np.clip((ex + 60 * np.sin(Y / 700) - X * .9 + 440) / 26, 0, 1); L = L * (1 - m[..., None] * (1 - f32((.40, .24, .15)))); s = d_(t, 42.05, 42.18); st = s * (1 + .5 * stoed(t))
    if st > 0: cx, cy = C[0] - 20 * z, C[1] + (hov + 30 - py) * z; r = np.hypot(X - cx, Y - cy) + 1; a = np.arctan2(Y - cy, X - cx); q = (np.abs(np.cos(a * 6 + t * .35)) ** 26) * np.exp(-r / 420) * 1.5 + (.9 * np.exp(-(r / 150) ** 1.5) + .5 * np.exp(-r / 460)) ; L = L + (q * st)[..., None] * f32((1.5, 1.02, .55)); fig = _k._tag([cv2.imread(f'{_k.ROD}/lag/fig_{min(75, max(50, int(sek * 25.026))):04d}.png')], 1100, py, z, 0, C, False, cv2.BORDER_REPLICATE)[..., :1].astype(f32) / 255; L = L * (1 - .93 * min(1, s) * fig)
    return 'i', top(L, .35), dict(ryst=fri(t, 1, 4))
def s_kat2(t): k = t - 42.8; L = se('foto/19046666', 1330 + fri(t, .8)[0] * 6, 930, .97 + .06 * ud(k / .15) + .03 * k, -6 + 5 * math.sin(k * 9) * math.exp(-3 * max(0, k))); return 'i', top(guld(L, .35, .95), .5), dict(ryst=fri(t, .8, 3))
def s_lift(t): k = t - 43.7; I = klip('zklift', .02 + k * .42, True); L = LUT[_k._tag(I, 950, 262, 2.5 + .06 * k, 1.5 * math.sin(k * 5), C)]; return 'i', top(guld(L, .40, .85), .5), dict(ryst=fri(t, 1, 4), dobbelt=0)
def s_ur(t):
    """tiden er smart: viserne løber. tiden er penge: urskiven bliver til en tyver, og linsen lukker"""
    k = t - 45.3; ks = max(0, t - 45.85); I = klip('ur', .3 + min(5.4, k * .8 + 3.6 * ks)); z = 1.62; cx, cy = 1110, 620; L = LUT[_k._tag(I, 1000, 560, z, 0, (540, 1050))] * f32((1.02, .98, .92)); t1 = 46.97; m = blod(d_(t, t1 - .16, t1 + .02)); r = R0 * (1 - .30 * hold(t, 46.0, 46.2) * 1.0) * (1 - .0 * m)
    if m > 0: L = L * (1 - .93 * m); g = 540 * ud(d_(t, t1 - .16, t1 + .55)); L = moent(L, 540, 1090 + rys(t, t1, 14)[1] + 1500 * ind(d_(t, 47.42, 47.9)), 860 * mix(1.3, 1, m), 360 * (1 - ud(d_(t, t1 - .16, t1 + .30))), 8 * math.sin(k), 1.25)
    return 'i', top(L, .4), dict(r=mix(r, R0, m), ryst=rys(t, t1, 14), stoev=1 - m)
STAV = [48.45, 48.59, 48.77, 48.99, 49.12, 49.23, 49.40, 49.67]
def s_snak(t):
    """fortælle dig: øjenlågene går i takt med ordene"""
    b = slag(t, STAV, 13.) * .62; s = .70 + .05 * d_(t, 48., 50.6); u = hold(t, 49.55, 49.8); V = LUT[_k._tag(klip('kael', .2), 960, 480, 1.7, 0, C)] * 3 + f32((.03, .02, .015)); return 'u', 540., 1330. + 5 * stoed(t), s, ude(nat_bag, .7, NAT, (), ((V, 1., b), (V, 1., b)), rot=5 * math.sin(t * 2.4) * (1 - u), nik=.7 * u + .3 * stoed(t), drej=.3 * math.sin(t * 1.7) * (1 - u))
def s_kaelder(t): L = LUT[_k._tag(klip('kael', (t - 50.4) * 1.), 960 + fri(t)[0] * 6, 560 - 120 * (1 - hold(t, 51.1, 51.6)), 1.75 + .10 * (t - 50.5), 0, C)]; fl = 1. if (int(t * 30) * 7919 % 13) > 3 else .35; return 'i', graa(L, .7) * 2.6 * (fl if t < 51.7 else 1.) + f32((.004, .004, .006)), dict(ryst=fri(t, 1, 5))
def s_marbella(t):
    """stiv: linsen ser dobbelt og gynger. Marbella: den finder navnet på agterstavnen"""
    k = blod(d_(t, 53.78, 54.10)); w = hold(t, 53.0, 53.25) * (1 - hold(t, 53.8, 54.15)); px, py, z = mix(1250, 1800, k), mix(1330, 2350, k), mix(.92, 1.95, k); L = se('foto/2405648', px + 30 * w * math.sin(t * 5), py, z + .03 * (t - 52.4), 7 * w * math.sin(t * 6.2)); g = (L @ LUM)[..., None]; L = np.maximum(g + (L - g) * 1.75, 0) * f32((1.14, 1.0, .90)) * .92; return 'i', top(L, .42), dict(dobbelt=80 * w * math.sin(t * 7.4), dsk=26 * w * math.cos(t * 5.1), ryst=fri(t, 1, 4), fok=5 * w + 14 * math.exp(-9 * max(0, t - 54.02)) * k)
SKILT = ((55.57, 'LIKE', 215), (55.88, 'FØLG', 540), (56.19, 'SKRIV', 865))
def s_slut(t):
    """min gahba synger med mig: de to kikkerter vipper i takt, og skiltet på gelænderet lyser felt for felt"""
    s = .335; k = blod(d_(t, 56.44, 56.84)); s2 = s * (.60 / s) ** k; x, y = mix(276, 442, k), mix(1240, 1012, k); T2 = to_kikkerter(t, 276., 790., s, 6 * (1 - k), -6, .35 * (1 - k), -.35, hop=1.5 * (1 - k)); m = s_moent(t)
    def tegn(x, y, z, V=None, oeje=1):
        L = T2(x, y, z, V, oeje); r = z / s
        for t0, o, X in SKILT:
            tt = t >= t0; pop = 1 + .10 * slag(t, [t0], 9) * tt; L = lagpaa(L, felt(o, bool(tt)), x + (X - 276) * r, y + 60 * r, 1.0 * r * pop, 0, lys=1.15 if tt else .62)
        return L
    if t > 56.74:          # samme billede som filmens første: skiltet er væk, og mønten er på vej
        g = m[4]; f = blod(d_(t, 56.76, 56.86))
        def tegn2(x, y, z, V=None, oeje=1): A = tegn(x, y, z); return A * (1 - f) + g(m[1], m[2], m[3]) * f if f > 0 else A
        return 'u', x, y, s2, tegn2
    return 'u', x, y, s2, tegn
SC = [(0., s_moent, 'klip', 0), (.68, s_blok, 'ind:1', .72), (1.84, s_fly, 'sving:0.35,-1', .30), (2.93, s_moelle, 'sving:1,0', .34), (4.12, s_rotterdam, 'sving:1,0', .30), (5.12, s_udsigt, 'fokus', .26), (5.64, s_skaal, 'klap', .22), (6.74, s_venner, 'sving:-1,0.2', .30), (7.66, s_makker, 'ud:0', .62), (9.78, s_penge, 'ind:1', .62), (10.62, s_magt, 'sving:0,-1', .20), (10.91, s_bjerg, 'zoom', .18), (12.42, s_blink, 'hvid', .30), (14.82, s_penge2, 'ind:0', .60), (15.37, s_magt2, 'sving:0,-1', .20), (15.66, s_streg, 'klap', .18),
      (17.14, s_sejl, 'sving:-1,0', .34), (18.42, s_yacht, 'sving:1,0.3', .28), (19.22, s_maage, 'fokus', .28), (20.89, s_skrig, 'zoom', .12), (21.42, s_taage, 'hvid', .34), (23.70, s_bank, 'klap', .22), (25.82, s_kat, 'sving:-1,0', .30), (27.02, s_forklar, 'fokus', .24), (28.40, s_skilt, 'ud:0', .56), (30.42, s_zk, 'ind:1', .30), (31.02, s_nat, 'klap', .22), (32.07, s_sol, 'hvid', .22), (32.78, s_aedru, 'sving:1,0', .26), (33.24, s_low, 'klap', .24), (35.62, s_rolex, 'klip', 0), (38.12, s_suri, 'sving:-1,0', .28), (38.68, s_chok, 'zoom', .10), (39.27, s_hest, 'sving:-1,-0.25', .24), (40.38, s_skin, 'fokus', .26), (42.76, s_kat2, 'hvid', .26), (43.70, s_lift, 'sving:1,0', .26), (45.28, s_ur, 'klap', .22), (47.55, s_moent, 'sort', .14), (48.28, s_snak, 'nat', .34), (50.52, s_kaelder, 'ind:0', .66), (52.40, s_marbella, 'klap', .24), (55.24, s_slut, 'ud:0', .60)]
def _lin(sc, t):
    r = sc(t); return linse(r[1], t, **r[2]) if r[0] == 'i' else r[4](r[1], r[2], r[3])
def verden(t):
    i = max(j for j in range(len(SC)) if SC[j][0] - SC[j][3] / 2 <= t); t0, fn, ov, d = SC[i]
    if d == 0 or t >= t0 + d / 2: return _lin(fn, t)
    k = d_(t, t0 - d / 2, t0 + d / 2); A = SC[i - 1][1]; n, _, a = ov.partition(':')
    if n == 'sving':
        (x, y) = map(float, a.split(',')); ra, rb = A(t), fn(t); kw = rb[2] if k > .5 else ra[2]; return linse(sving(ra[1], rb[1], k, (x, y)), t, **{**kw, 'fok': 7 * d_(k, .5, .7) * (1 - k) * 2})
    if n == 'fokus':
        ra, rb = A(t), fn(t); f = 30 * math.sin(math.pi * k); m = blod(d_(k, .35, .65)); L = ra[1] * (1 - m) + rb[1] * m; kw = rb[2] if k > .5 else ra[2]; return linse(L, t, **{**kw, 'fok': f + kw.get('fok', 0) * .3})
    if n == 'klap':
        r = A(t) if k < .5 else fn(t); return linse(r[1], t, **{**r[2], 'luk': ud(k * 2) if k < .5 else 1 - ud(k * 2 - 1), 'lgrad': 14 if i % 2 else -11})
    if n == 'zoom':
        r = A(t) if k < .5 else fn(t); z = 1 + 1.5 * ind(k * 2) if k < .5 else 1 / (1 + .6 * (1 - ud(k * 2 - 1))) if False else 1 + .5 * (1 - ud(k * 2 - 1)); O = np.zeros_like(r[1]); m = 7; dz = .30 * math.sin(math.pi * k)
        for j in range(m): q = z * (1 + dz * j / m); O += cv2.warpAffine(r[1], f32([[q, 0, C[0] * (1 - q)], [0, q, C[1] * (1 - q)]]), (W, H), borderMode=cv2.BORDER_REFLECT)
        return linse(O / m, t, **r[2])
    if n == 'hvid':
        L = _lin(A, t) if k < .5 else _lin(fn, t); w = math.sin(math.pi * k) ** 1.6; return L * (1 - .6 * w) + f32((1.5, 1.36, 1.22)) * w
    if n in ('sort', 'nat'):
        w = math.sin(math.pi * k) ** .8; return (_lin(A, t) if k < .5 else _lin(fn, t)) * (1 - w) if n == 'sort' else _lin(A, t) * (1 - blod(k)) + _lin(fn, t) * blod(k)
    if n == 'ind':
        ra, rb = A(t), fn(t); V = linse(rb[1], t, **rb[2]); oe = int(a); return gennem(k, ra[1], ra[2], ra[3], oe, lambda x, y, s: ra[4](x, y, s, V, oe), V)
    if n == 'ud':
        ra, rb = A(t), fn(t); V = linse(ra[1], t, **ra[2]); oe = int(a); return gennem(1 - k, rb[1], rb[2], rb[3], oe, lambda x, y, s: rb[4](x, y, s, V, oe), V)
# ================================================================ teksten
def T(til, y, *rk, luft=24, **a):
    """rk = (størrelse, 'ORD@tid ORD@tid'). ~ bliver til mellemrum inde i et ord"""
    L = []
    for r in rk: st, s = r[:2]; e = r[2] if len(r) > 2 else {}; L.append({**a, **e, 'ord': [(w.split('@')[0].replace('~', ' '), float(w.split('@')[1])) for w in s.split()], 'st': st, 'til': til, 'max': e.get('max', 900), 'venter': .20})
    return stak(y, *L, luft=luft)
GULD_ = (1., .80, .46); I_ = dict(ind='slag')
BLOK = [T(2.86, 235, (104, 'VI@.43 DRØMMER@.57 ALLE@1.05'), (104, 'OM@1.35 AT@1.43 KOMME@1.53'), (270, 'VÆK@1.83', I_)),
        T(5.60, 250, (330, 'UDSIGT@5.20', dict(ind='slag', f={'UDSIGT': GULD_}))), T(6.42, 260, (232, 'CHAMPAGNE@5.70', I_)), T(7.42, 260, (104, 'MED@6.56 MIN@6.70'), (300, 'GAHBA@6.86', I_)),
        T(8.80, 250, (104, 'MED@7.75 MIN@7.90'), (300, 'GAHBA@8.06', I_)), T(9.60, 250, (104, 'MED@8.94 MIN@9.08'), (300, 'GAHBA@9.28', I_)),
        T(12.34, 235, (176, 'PENGE,@10.18', I_), (176, 'MAGT,@10.64', I_), (196, 'KOKAINA@10.92', I_), (104, 'HAR@11.92')),
        T(14.56, 240, (112, 'DU@12.52 FORSTÅR@12.74'), (112, 'HVAD@13.28 JEG@13.56'), (290, 'MENER@13.76', I_)),
        T(16.98, 240, (124, 'PENGE,@14.91 MAGT,@15.39', I_), (262, 'KOKAINA@15.67', I_), (124, 'HAR@16.67')),
        T(19.08, 240, (104, 'DE@17.27 VIL@17.51 BARE@17.75'), (104, 'HAVE@17.95 NOGET@18.25'), (290, 'FINERE@18.47', I_)),
        T(21.32, 240, (112, 'KHOYA@19.35 KHOYA@19.62'), (112, 'ALT@20.29 FOR@20.43 MEGET@20.61'), (350, 'LARM@20.91', I_)),
        T(22.52, 250, (112, 'VI@21.57 HAVDE@21.73 IKKE@21.89'), (290, 'NOGET@22.11', I_)), T(23.62, 250, (104, 'TIDERNE@22.63 VAR@23.05'), (246, 'STRAMME@23.19', I_)),
        T(25.74, 240, (190, 'DANSKE@23.79 BANK@24.13', I_), (92, 'SPØRG@24.31 HVOR@24.51 JEG@24.71 HAR@24.83'), (190, 'PENGENE@25.05 FRA@25.44', I_)),
        T(26.95, 250, (112, 'JEG@25.85 SIGER@25.99'), (260, 'SLAP@26.38 AF@26.72', I_)), T(28.22, 1020, (112, 'JEG@27.06 SKAL@27.20 NOK@27.44'), (232, 'FORKLARE@27.66', I_)),
        T(29.60, 250, (200, 'NAVNET@28.68 ER@29.08')), T(30.36, 280, (124, 'BEDRE@29.68 KENDT@30.00 SOM@30.18')),
        T(31.96, 250, (112, 'OM@31.10 NATTEN@31.24 ER@31.58 VI@31.68'), (400, 'PÅ@31.82', I_)), T(33.16, 250, (104, 'OM@32.04 MORGEN@32.20 ER@32.48 VI@32.58'), (300, 'ÆDRU@32.82', I_)),
        T(35.54, 240, (104, 'DER@33.30 HVOR@33.56 JEG@33.76'), (104, 'KOMMER@33.92 FRA@34.24 ER@34.70 ALT@34.90'), (250, 'LAY@35.12 LOW@35.42', I_)),
        T(36.58, 250, (190, 'FLASHER@35.66 DU@36.02', I_), (150, 'FOR@36.18 MEGET@36.34')), T(38.04, 240, (104, 'ER@36.64 DU@36.72 LANGT@36.88 FRA@37.10'), (104, 'AT@37.30 VÆRE@37.46'), (260, 'TÆT@37.62 PÅ@37.76', I_)),
        T(38.93, 240, (112, 'DE@38.18 GÅR@38.40 I@38.58'), (350, 'CHOK@38.68', I_)), T(40.30, 250, (112, 'NÅR@38.96 JEG@39.14'), (232, 'VÆLTER@39.30 IND@39.96', I_)),
        T(42.68, 235, (104, 'DE@40.42 KAN@40.59 IKKE@40.83'), (170, 'TÅLE@41.06 AT@41.31 SE@41.41'), (104, 'EN@41.56 PERKER@41.67'), (270, 'SKINNE@42.09', I_)),
        T(43.66, 240, (112, 'HALLO@42.81'), (260, 'SLAP@43.11 AF@43.55', I_)), T(45.20, 250, (112, 'LAD@43.71 MIG@43.87 GØRE@44.07'), (260, 'MIN@44.31 TING@44.53', I_)),
        T(46.36, 250, (112, 'TIDEN@45.37 ER@45.71'), (310, 'SMART@45.85', I_)), T(47.62, 205, (108, 'TIDEN@46.43 ER@46.75'), (250, 'PENGE@46.97', I_), (100, 'JA@47.36')),
        T(50.30, 250, (104, 'JEG@48.45 VIL@48.59 BARE@48.77 GERNE@48.99'), (212, 'FORTÆLLE@49.23 DIG@49.67', I_)),
        T(52.30, 240, (104, 'OM@50.84 DE@50.98 DAGE@51.18'), (104, 'NEDE@51.44 I@51.66'), (290, 'KÆLDER@51.78', I_)),
        T(53.50, 250, (112, 'NU@52.48 STÅR@52.62 JEG@52.82'), (230, 'HELT@52.98 STIV@53.22', I_)), T(55.12, 250, (112, 'HER@53.56 I@53.82'), (246, 'MARBELLA@53.96', dict(ind='slag', f={'MARBELLA': GULD_}))),
        T(56.92, 205, (108, 'OG@55.57 MIN@55.67 GAHBA@55.81'), (236, 'SYNGER@56.19', I_), (106, 'MED@56.53 MIG@56.73'))]
def _tider():
    """hvert ord skal stå så længe som muligt: en blok bliver stående, til den næste begynder, og de to ligger aldrig oven i hinanden"""
    F = []
    for i, b in enumerate(BLOK):
        sidst = max(l.ord[-1][1] for l in b); n = BLOK[i + 1][0].ord[0][1] if i + 1 < len(BLOK) else T_ - .02; e = b[0].til
        if b[0].ord[0][0] == 'BEDRE': n = 30.52          # ZK står bagved ham fra 30,42
        if e - sidst < .34: e = max(e, min(sidst + .42, n - .07))
        f = min(.30, max(.06, n - .02 - e)); F.append(f)
        for l in b: l.til = e
        if i + 1 < len(BLOK):
            for l in BLOK[i + 1]: l.fra = max(l.fra, e + f * .7)
    return F
FALM = _tider()
def ramme(t):
    t = t % T_; L = verden(t); I = fremkald(L, t, eks=1.02, gloed=.10, korn=.036, vig=.35, sort=.012, tone=((.012, -.002, .010), (.004, 0, -.006))).astype(f32)
    for b, f in zip(BLOK, FALM): I = skrift(I, b, t, falm=f)
    if t < 4.6: I = maerkat(I, 'POV: udsigten koster 20 kr.', t, 4.5, 1535, .55)
    return vandmaerke(I)
if __name__ == '__main__':
    [print('kort', [w for w, _ in l.ord], round(l.til - l.ord[-1][1], 2)) for b in BLOK for l in b if l.til - l.ord[-1][1] < .28]

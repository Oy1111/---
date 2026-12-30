"""scenerne: hver er en rund ting på samme sted. bund(t) = gulvet, ting(L, t, **k) = tingen (k går videre til den store ting, så skiftene kan rulle og vende den). Tider i sekunder fra klippets start"""
import sti, math, functools, numpy as np, cv2, skia, maerker, oppefra
from lys import *; from motor import *
from motor import _boks, _bobler
S_ = sti.ROD; TF = lambda n: skia.Typeface.MakeFromFile(f'{sti.TING}/ttf/{n}.ttf'); P = lambda f, **k: skia.Paint(AntiAlias=True, Color=f, **k); NAVY, GUL, HVID, ROED = 0xFF123B86, 0xFFFFC22E, 0xFFF6F1E3, 0xFFC5162E
def rk(k, **d): d.update(k); return d          # standardværdier, som skiftene kan ændre
def rul_(k): return k.pop('rul', 0.)          # hvor mange grader et skift har rullet tingen
# ---------------------------------------------------------------- 1 spejlet
@functools.lru_cache(4)
def kys(seed=1, w=300):
    """et læbestiftsaftryk"""
    g = np.random.default_rng(seed); S = skia.Surface(w, w); c = S.getCanvas(); c.clear(0); c.translate(w / 2, w / 2); c.scale(w / 300, w / 300); p = P(0xFFFFFFFF); o = skia.Path(); o.moveTo(-128, -6); o.cubicTo(-90, -40, -60, -78, -30, -80); o.cubicTo(-14, -80, -6, -66, 0, -62); o.cubicTo(6, -66, 14, -80, 30, -80); o.cubicTo(60, -78, 90, -40, 128, -6); o.cubicTo(80, -10, 50, -22, 0, -16); o.cubicTo(-50, -22, -80, -10, -128, -6); o.close(); c.drawPath(o, p); u = skia.Path(); u.moveTo(-122, 8); u.cubicTo(-70, 6, -40, 14, 0, 12); u.cubicTo(40, 14, 70, 6, 122, 8); u.cubicTo(90, 60, 45, 88, 0, 88); u.cubicTo(-45, 88, -90, 60, -122, 8); u.close(); c.drawPath(u, p); e = P(0xFF000000, BlendMode=skia.BlendMode.kDstOut, Style=skia.Paint.kStroke_Style)
    for i in range(64): x = g.uniform(-118, 118); s = 1 if g.random() < .5 else -1; e.setStrokeWidth(g.uniform(1., 3.4)); e.setAlpha(int(g.integers(110, 255))); y0 = s * 12; l = g.uniform(20, 72) * (1 - (abs(x) / 150) ** 2); q = skia.Path(); q.moveTo(x, y0); q.quadTo(x * 1.04 + g.normal(0, 3), y0 + s * l / 2, x * 1.10, y0 + s * l); c.drawPath(q, e)
    a = S.toarray()[..., 3].astype(f32) / 255; n = stoej(w, w, 26, seed, 3); a = a * np.clip(.45 + 1.1 * n, 0, 1); F = f32((.56, .010, .030)) * (.75 + .6 * n)[..., None]; return np.dstack([F * 1.5 * a[..., None], a]).astype(f32)
@functools.lru_cache(1)
def himmelfoto(): I = cv2.imread(S_ + '/hent/h/spiaggia_di_mondello.jpg'); h, w = I.shape[:2]; return lin(cv2.resize(I[int(h * .02):int(h * .50), :][..., ::-1], (3000, 1100), interpolation=cv2.INTER_AREA))
def spejl_bund(t): L = bund('fliser', 200 + 40 * t); return palme(vandlys(L, t, .8), t, .5)
KYS = ((.02, -95, -120, -18, .86), (.27, 150, 40, 14, .78), (.44, -140, 170, 9, .92), (.70, 90, -230, -8, .7), (.86, 60, 260, 22, .74))
def spejl_ting(L, t, **k):
    r = k.get('r', R0) * (1 + .012 * math.exp(-9 * (t % .5))); v = -3 + 5 * t; T = rgba('spejl'); L = saet(L, T, **rk(k, r=r, rot=v, z=.12)); x, y = k.get('x', CX), k.get('y', CY); sx = k.get('sx', 1.)
    m = skive(.855 * r, x, y) if sx > .98 else 0
    if sx > .98:
        G = himmelfoto(); X, Y = gitter(); q = ((X - x) / r) ** 2 + ((Y - y) / r) ** 2; u = 900 + 260 * t + (X - x) * (.75 + .25 * q); w = 560 + (Y - y) * (.75 + .25 * q); F = cv2.remap(G, (u % 2999).astype(f32), np.clip(w, 0, 1098).astype(f32), cv2.INTER_LINEAR) * .95; q = np.sqrt(q); F *= (.80 + .25 * np.clip((q - .3) / .5, 0, 1))[..., None]; F *= (1 - .55 * np.clip((q - .78) / .08, 0, 1))[..., None]; L[:] = L * (1 - m[..., None]) + F * m[..., None]
        for i, (t0, dx, dy, a, s) in enumerate(KYS):
            if t >= t0 - .001: b = ud(d_(t, t0 - .03, t0 + .07)); L = saet(L, kys(i + 1), x + dx, y + dy, r=150 * s * (1.28 - .28 * b), px=150, rot=a, skygge=0, alfa=min(1, .3 + b))
    g = ind(d_(t, .62, 1.03)); L = blink(L, x - 150 + 160 * g, y - 210 + 60 * g, 190 + 900 * g ** 2, .10 + 3.2 * g ** 2); return L
# ---------------------------------------------------------------- 2 uret: dagen hopper til DOMINGO
def _vindue(dag, k):
    """dagvinduet kl. 12 og krone og dato, i urskivens pixels (1100 bred)"""
    S = skia.Surface(1100, 1100); c = S.getCanvas(); c.clear(0); c.translate(550, 550); a0, a1, r0, r1 = -127, -53, 238, 304
    for d_v, f in ((7, 0xFF7A5518), (3, 0xFFF4D68C), (0, 0xFFF7F4EC)): p = skia.Path(); p.arcTo(skia.Rect.MakeLTRB(-r1 - d_v, -r1 - d_v, r1 + d_v, r1 + d_v), a0 - d_v * .2, a1 - a0 + d_v * .4, True); p.arcTo(skia.Rect.MakeLTRB(-r0 + d_v, -r0 + d_v, r0 - d_v, r0 - d_v), a1 + d_v * .2, a0 - a1 - d_v * .4, False); p.close(); c.drawPath(p, P(f))
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); F = skia.Font(TF('inter-900'), 56)
    for s, off in ((dag[0], k), (dag[1], k - 1)):
        B = [F.measureText(q) + 4 for q in s]; tot = sum(B) / 251; v = -tot / 2
        for q, b in zip(s, B): c.save(); c.rotate(math.degrees(v + b / 502) + off * 76); c.drawString(q, -b / 2 + 2, -251, F, P(0xFF14161C)); c.restore(); v += b / 251
    c.restore(); maerker.logo(c, 'rolex-krone', 3, -183, 74, farve='#5b3f12', skygge=None); maerker.logo(c, 'rolex-krone', 0, -186, 74, farve='#f7dc97', skygge=None)
    for d_v, f in ((6, 0xFF7A5518), (2, 0xFFF4D68C), (0, 0xFFF7F4EC)): c.drawRoundRect(skia.Rect.MakeXYWH(226 - d_v, -36 - d_v, 84 + 2 * d_v, 72 + 2 * d_v), 6, 6, P(f))
    F = skia.Font(TF('inter-900'), 66); c.drawString('7', 268 - F.measureText('7') / 2, 24, F, P(0xFF14161C)); q = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; a = q[..., 3:]; f = lin(q[..., :3] * 255); y, x = np.mgrid[0:1100, 0:1100].astype(f32); ly = np.clip((y - 292) / 26, .52, 1.12); ly[400:] = 1.12; return np.dstack([f * ly[..., None] * f32((1., .96, .88)) * a, a]).astype(f32)
@functools.lru_cache(16)
def _urT(trin): T = rgba('ur', 1.05, 1.15).copy(); V = _vindue(('SÁBADO', 'DOMINGO'), trin / 12); a = V[..., 3:]; T[:] = T * (1 - a) + V; return T
def ur_bund(t): return palme(bund('blaa', 300 + 30 * t), t, .45, 1)
def ur_ting(L, t, **k):
    z = 1 + .16 * blod(d_(t, 1.75, 2.45)) + .010 * math.exp(-9 * (t % .5)); r = k.get('r', R0) * z; dag = int(round(12 * blod(d_(t, 2.20, 2.40)))); L = saet(L, _urT(dag), **rk(k, r=r, y=k.get('y', CY + 60 * (z - 1) / .16), rot=-4 + 2.2 * (t - 1), z=.17)) if 'r' not in k else saet(L, _urT(dag), **rk(k, z=.17))
    if k.get('sx', 1) > .98: v = (t - 1.03) * 1.5 - 2.3; L = blink(L, CX + r * .90 * math.cos(v), CY + r * .90 * math.sin(v), 130, .55 + .3 * math.sin(t * 9)); g = d_(t, 2.28, 2.36) * (1 - d_(t, 2.4, 2.9)); L = blink(L, CX + 40, CY - .62 * r, 240, 1.0 * g)
    return L
# ---------------------------------------------------------------- 3 parasollerne på stranden
PAR = ((3.31, -575, -330, 300), (3.43, 600, 420, 330), (3.55, 575, -270, 270), (3.68, -590, 390, 300), (3.80, 1640, 560, 330), (4.05, 430, 960, 260))
def sand_dx(t): return 100 + 1040 * blod(d_(t, 3.95, 5.25))
def par_bund(t): return bund('sand', sand_dx(t))
def par_andre(L, t):
    """de blå og hvide parasoller. De bliver liggende, når kameraet kører videre"""
    d = sand_dx(t) - 100
    for i, (t0, dx, dy, r) in enumerate(PAR):
        if t < t0 - .10: continue
        s = 1 + .10 * math.exp(-9 * max(0, t - t0)) * math.cos(26 * (t - t0)) if t > t0 else .15 + .85 * ud(d_(t, t0 - .10, t0)); x = CX + dx - d
        if -500 < x < W + 400: L = saet(L, rgba('parasol'), x, CY + dy, r * s, rot=17 * i + 5 * t, z=.75, loeft=.25)
    return L
def par_ting(L, t, **k):
    d = sand_dx(t) - 100; L = par_andre(L, t); k = rk(k, r=R0 * (1 + .012 * math.exp(-9 * (t % .5))), rot=8 * t + rul_(k), z=.75, loeft=.25); k['x'] = k.get('x', CX) - d; return saet(L, rgba('parasol_gul'), **k) if k['x'] > -620 else L
# ---------------------------------------------------------------- 4 linsen: Suspekt ser ud
@functools.lru_cache(1)
def _trio(): I = cv2.imread(S_ + '/rap/suspekt/foto-01.jpg'); I = lin(cv2.resize(I, (1100, 1100), interpolation=cv2.INTER_AREA)[..., ::-1]) * 1.5; return I
def linse_bund(t): return par_andre(bund('sand', sand_dx(t)), t)
def linse_ting(L, t, **k):
    r = k.get('r', R0 * 1.06); k['x'] = x = CX + 1140 - sand_dx(t); y = k.get('y', CY)
    if t < 5.3: L = saet(L, rgba('parasol_gul'), CX + 100 - sand_dx(t), CY, R0, rot=8 * t, z=.75, loeft=.25) if sand_dx(t) < 1050 else L
    L = saet(L, rgba('linse', 1.1, 1.0), **rk(k, r=r, rot=-28 + 30 * blod(d_(t, 4.75, 5.55)), z=.42))
    X, Y = gitter(); dx, dy = X - x, Y - y; d = np.hypot(dx, dy); ri = .60 * r; aab = .10 + .90 * (.62 * ud(d_(t, 4.98, 5.16)) + .38 * ud(d_(t, 5.46, 5.60))); n = 9; a = np.arctan2(dy, dx) + 1.4 * (1 - aab); p = np.mod(a, 2 * np.pi / n) - np.pi / n; dp = d * np.cos(p) / math.cos(math.pi / n) if aab < .97 else d; hul = np.clip((ri * aab - dp) / 1.6 + .5, 0, 1); m = np.clip((ri - d) / 1.6 + .5, 0, 1)
    if m.max() > 0:
        bl = .030 + .035 * np.mod(a * n / (2 * np.pi) + d / ri * .8, 1.); B = np.dstack([bl] * 3) * f32((1., 1.02, 1.1)); s = 1100 / (2 * ri) * (1.04 - .05 * d_(t, 5.3, 6.)); F = cv2.remap(_trio(), (dx * s * .80 + 578 + 6 * math.sin(t * 3)).astype(f32), (dy * s * .80 + 372).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); F = F if t > 5.34 else bloed(F, 1 + 13 * (1 - d_(t, 5.08, 5.36))); F *= (1 - .75 * np.clip(d / ri - .55, 0, 1) ** 1.2 * 1.6)[..., None].clip(.05, 1); F = B * (1 - hul[..., None]) + F * hul[..., None]
        gl = .85 * np.exp(-(((dx + .36 * ri) / (.34 * ri)) ** 2 + ((dy + .52 * ri) / (.14 * ri)) ** 2)) * (.35 + .1 * np.sin(dx / 30)); gl2 = .30 * np.exp(-((d / ri - .90) / .05) ** 2) * np.clip(dx + dy, 0, ri) / ri; gl3 = .16 * np.exp(-(((dx - .42 * ri) ** 2 + (dy - .46 * ri) ** 2) / (.10 * ri) ** 2)); F += gl[..., None] * f32((.55, .62, 1.)) + gl2[..., None] * f32((.9, .5, 1.)) + gl3[..., None] * f32((.4, 1., .7)); L[:] = L * (1 - m[..., None]) + F * m[..., None]
    g = math.exp(-13 * (t - 5.73)) if t > 5.73 else 0; return blink(L, x - .3 * r, y - .42 * r, 300, 1.5 * g, (1, 1, 1)) if g > .02 else L
# ---------------------------------------------------------------- 5 hatten er et solur, dolken er viseren
DAGE = ['MAN', 'TIR', 'ONS', 'TOR', 'FRE', 'LØR', 'SØN']
def _solur(t):
    """dagene ridset i sandet rundt om hatten: (mørk, lys)"""
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); F = skia.Font(TF('anton'), 84)
    for i, d in enumerate(DAGE):
        k = d_(t, 7.02 + .035 * i, 7.09 + .035 * i)
        if k <= 0: continue
        v = math.radians(-160 + i * 41.6); c.save(); c.translate(CX + 438 * math.cos(v), CY + 438 * math.sin(v)); a = math.degrees(v) + 90; c.rotate(a if -180 < math.degrees(v) < 0 else a + 180); w = F.measureText(d); c.drawString(d, -w / 2, 36, F, P(skia.ColorSetARGB(int(255 * k), 255, 255, 255))); c.restore()
    return S.toarray()[..., 3].astype(f32) / 255
def _solvinkel(t): return -160 + 246 * blod(d_(t, 7.07, 7.52)) + 3.6 * blod(d_(t, 7.5, 7.6))
def hat_bund(t):
    L = par_andre(bund('sand', sand_dx(t)), t)
    if t > 7.0:
        a = _solur(t); o = cv2.warpAffine(a, f32([[1, 0, 4], [0, 1, 4]]), (W, H)); u = cv2.warpAffine(a, f32([[1, 0, -4], [0, 1, -4]]), (W, H)); L *= (1 - .80 * a * (.6 + .4 * cv2.GaussianBlur(1 - o, (0, 0), 2)) + .55 * np.clip(o - a, 0, 1) - .15 * np.clip(u - a, 0, 1))[..., None]
    return L
def dolk_sprite():
    T = rgba('dolk'); return T
def hat_ting(L, t, **k):
    s = 1 - .185 * blod(d_(t, 6.92, 7.12)); r = k.pop('r', R0 * mix(1.10, 1., d_(t, 6.92, 7.12))) * s; hs_, hl_ = fald(t, 6.02, .10, 2.3); r *= hs_; L = linse_ting(L, t) if t < 6.06 else L; st = math.exp(-16 * max(0, t - 6.73)) if t > 6.73 else 0; L = saet(L, rgba('hat', 1.05, 1.1), **rk(k, r=r * (1 - .03 * st), rot=12 + rul_(k) - 70 * (hs_ > 1.1) * (hs_ - 1), z=.40, loeft=hl_)); x, y = k.get('x', CX), k.get('y', CY)
    if t > 6.55:
        T = rgba('dolk', 1.0, 1.35); q = ind(kl((6.73 - t) / .15)); ph = 38 + (5 * math.exp(-9 * (t - 6.73)) * math.sin(58 * (t - 6.73)) if t > 6.73 else 0)
        if t >= 6.73:          # skyggen er viseren på soluret
            v = 45. if t < 7.05 else mix(45., _solvinkel(t), d_(t, 7.05, 7.09)); sr = (.86 if t < 7.05 else 1.02) * r; A = T[..., 3]; M = matrix(1100, 1100, 550, 550, 1.); a = math.radians(v - 270 + 180); al = math.radians(v + 90); R = np.array([[math.cos(al), -math.sin(al)], [math.sin(al), math.cos(al)]]) @ np.diag([1.25, 1.]) * (sr / 800); p0 = np.array([[550.], [850.]]); M = np.hstack([R, np.array([[x], [y]]) - R @ p0]); m = cv2.warpAffine(A, M.astype(f32), (W, H)); X, Y = gitter(); d = np.hypot(X - x, Y - y); m = np.where(d < 10000, cv2.GaussianBlur(m, (0, 0), 3.2), 0); L *= (1 - .74 * m)[..., None] * f32((1., 1., 1.)) + (.74 * m)[..., None] * f32((.0, .01, .05))
        a = math.radians(ph); K = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]) @ np.diag([1., .86]) * (.80 * R0 * s / 550); p0 = np.array([[550.], [850.]]); of = np.array([[.62], [-1.]]) * 900 * q; U = T.copy() if t < 0 else T; U = U * np.clip((868 - np.arange(1100)) / 14, 0, 1).astype(f32)[:, None, None] if t >= 6.70 else U; M = np.hstack([K, np.array([[x], [y]]) + of - K @ p0]); Z = cv2.warpAffine(U, M.astype(f32), (W, H)); Z = slim(Z, -60 * (q > 0), 90 * (q > 0)); al = np.clip(Z[..., 3:], 0, 1); L[:] = L * (1 - al) + Z[..., :3]
    return L
# ---------------------------------------------------------------- 6 vægtskiven
def vaegt_bund(t): return palme(bund('terrazzo', 500 + 30 * t), t, .5, 1)
def vaegt_ting(L, t, **k):
    b = math.exp(-13 * (t - 8.45)) if t > 8.45 else 0; j = d_(t, 9.28, 9.34); u = t - 9.32; u2 = t - 8.47; vip = .16 * math.exp(-5 * u) * abs(math.cos(24 * u)) if u > 0 else .10 * math.exp(-6 * u2) * abs(math.cos(24 * u2)) if u2 > 0 else 0; return saet(L, rgba('vaegt', 1.1, 1.2, (rul_(k0 := dict(k)) + 9 * (t - 8.)) % 360), **rk({q: v for q, v in k.items() if q != 'rul'}, r=R0 * (1 + .05 * b + .06 * vip), rot=k.get('rul', 0) + 9 * (t - 8.), z=.27, sy=1 - vip, akse=30))
# ---------------------------------------------------------------- 7-9 glasset fyldes, ti af hver, ti Nike
def glas_bund(t): return palme(vandlys(bund('fliser', 900 + 35 * (t - 9.8)), t, .55), t, .5)
OEL = (.86, .47, .035)
def glas_ting(L, t, x=CX, y=CY, r=R0, vaesk=None, skum=None, k_=None, **k):
    """et glas set oppefra, og det, der er i"""
    T = rgba('glas', 1., 1.); L = saet(L, np.dstack([T[..., :3] * 0, skive_t()]), x, y, r, z=.9, skygge=.36, alfa=1., svaek=1.) if False else L; A = _glasskygge(); L = saet(L, A, x, y, r, z=.8, skygge=.5, alfa=.999, rot=0) if k.get('sx', 1) > .98 else L
    f = vaesk if vaesk is not None else ud(d_(t, 9.95, 10.80))
    if f > 0: L = vaeske(L, t, (.60 + .325 * f) * r * k.get('sx', 1.), k.get('farve', OEL), .5, x, y, skum=(.12 + .86 * f ** 1.5 if skum is None else skum), kau=.7, uro=1 + 2.5 * (1 - f), seed=2)
    return saet(L, T, x, y, r, rot=20 + rul_(k), skygge=0, sx=k.get('sx', 1.), sy=k.get('sy', 1.), fart=k.get('fart', (0, 0)))
@functools.lru_cache(1)
def skive_t(): y, x = np.mgrid[0:1100, 0:1100].astype(f32); return np.clip((436 - np.hypot(x - 550, y - 550)) / 2, 0, 1)
@functools.lru_cache(1)
def _glasskygge(): a = skive_t(); return np.dstack([a * 0, a * 0, a * 0, a * .0]).astype(f32) if False else np.dstack([a * .0] * 3 + [a * .28]).astype(f32)
def fyld_ting(L, t, **k):
    L = glas_ting(L, t, **k)
    if 10.72 < t < 11.9: L = draaber(L, t, 10.76, 46, (1., .93, .74), 3, r0=.86 * R0, fart=620, st=15, sek=.9, tyk=.95)
    if t > 10.74:          # det løber over
        g = d_(t, 10.76, 11.1); B = _bobler(5); X, Y = gitter(); d = np.hypot(X - CX, Y - CY); a = np.arctan2(Y - CY, X - CX); q = (.90 + .15 * g * (.5 + .5 * np.sin(3 * a + 1)) + .05 * g * np.sin(8 * a + 2)) * R0; m = np.clip((q - d) / 3 + .5, 0, 1) * np.clip((d - .80 * R0) / 30, 0, 1) * g; F = f32((1., .96, .86)) * (.42 + 1.15 * B[(Y.astype(int)) % 1000, (X.astype(int)) % 1000])[..., None]; L[:] = L * (1 - m[..., None]) + F * m[..., None]
    return L
@functools.lru_cache(40)
def opp(n, br, rot=0):
    """en ting fra oppefra.py i solens lys"""
    K, A, Z, ppc = oppefra.lager(n); g = oppefra.vaegte(-SOLX, SOLY, rot); I = sum(K[i] * g[i] for i in range(5)) * f32((1., .94, .85)) * 1.75 + K[5] * f32((.62, .74, 1.)) * .75; T = np.dstack([I, np.clip(A, 0, 1)]).astype(f32); s = br / T.shape[1]; T = cv2.resize(T, (br, int(round(br * T.shape[0] / T.shape[1]))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR); return T
def ring_af(L, t, tider, hvad, rad=325., v0=-90., fart=0., rude=0.):
    """ti ting i en rundkreds, én pr. tid"""
    for i, t0 in enumerate(tider):
        if t < t0 - .06: continue
        v = v0 + 36 * i + fart; a = math.radians(v); s = .3 + .7 * ud(d_(t, t0 - .06, t0 + .02)) + .16 * math.exp(-13 * max(0, t - t0)) * math.cos(30 * (t - t0)) * (t > t0); hvad(L, i, CX + rad * math.cos(a), CY + rad * math.sin(a), s, v)
    return L
DRIK = ['ginglas', 'juiceglas', 'sjus', 'kapsel', 'krus', 'ginglas', 'juiceglas', 'vin', 'askebaeger', 'sjus']
def _drik(n):
    def f(L, i, x, y, s, v):
        q = n(i)
        if q == 'vin': saet(L, rgba('vin', 1.1, 1.3), x, y, 96 * s, z=1.2, skygge=.4)
        else: T = opp(q, 300 if q != 'krus' else 340); saet(L, T, x, y, (142 if q not in ('krus', 'askebaeger', 'kapsel') else 128 if q == 'krus' else 88) * s, px=T.shape[1] / 2, z=.9 if q not in ('kapsel', 'askebaeger') else .2, skygge=.62)
    return f
TI1 = [11.10 + .067 * i for i in range(10)]; TI2 = [13.07 + .067 * i for i in range(10)]; TI3 = [14.77 + .055 * i for i in range(10)]
def _dr(t): return 7 * (t - 11.1) + 36 * sum(blod(d_(t, b, b + .17)) for b in (12., 12.5, 13., 13.5, 14.))          # karrusellen
@functools.lru_cache(1)
def _tal():
    P_ = lambda T: T * np.dstack([(.80 + .26 * stoej(600, 600, 5, 3, 3) + .10 * stoej(600, 600, 60, 4, 2))[..., None].repeat(3, 2), np.ones((600, 600, 1), f32)])          # ølbrikkens pap
    def g(c):
        c.translate(300, 300); c.drawCircle(0, 0, 296, P(GUL)); c.drawCircle(0, 0, 262, P(NAVY, Style=skia.Paint.kStroke_Style, StrokeWidth=9)); F = skia.Font(TF('anton'), 330); w = F.measureText('10'); c.drawString('10', -w / 2, 128, F, P(NAVY))
    return P_(af_skia(g, 600, 600))
@functools.lru_cache(1)
def _nikeair():
    def g(c):
        c.translate(300, 300); c.drawCircle(0, 0, 296, P(GUL)); c.drawCircle(0, 0, 266, P(NAVY, Style=skia.Paint.kStroke_Style, StrokeWidth=7)); maerker.logo(c, 'nike', 0, -62, 380, farve='#123B86', skygge=None); F = skia.Font(TF('anton'), 128); w = F.measureText('AIR MAX'); c.drawString('AIR MAX', -w / 2, 150, F, P(NAVY))
    return af_skia(g, 600, 600)
def ti_bund(t): return palme(vandlys(bund('fliser', 942 + 20 * (t - 11.)), t, .55), t, .5)
def ti_ting(L, t, **k):
    b = 1 + .05 * math.exp(-9 * (t % .5)); s = ud(d_(t, 11.06, 11.20)); L = saet(L, _tal(), CX, CY, 150 * b * s + 1, px=300, z=.06, rot=-8) if s > .02 else L
    if t < TI2[0] - .06: return ring_af(L, t, [0.] + TI1[1:], _drik(lambda i: 'sjus'), fart=_dr(t))
    ring_af(L, t, [(a if i else 0.) if t < TI2[i] - .02 else 99 for i, a in enumerate(TI1)], _drik(lambda i: 'sjus'), fart=_dr(t)); f_ = ind(d_(t, 14.40, 14.76)); return ring_af(L, t, [b_ if t >= b_ - .02 else 99 for b_ in TI2], _drik(lambda i: DRIK[i]), rad=322 + 900 * f_, fart=_dr(t) + 90 * f_)
def _sko(L, i, x, y, s, v): T = opp('sko_h' if i % 2 else 'sko_v', 210, int(round(v / 12) * 12)); saet(L, T, x, y, 62 * s, px=T.shape[1] / 2, rot=v + 90, z=.8, skygge=.7)
def nike_bund(t): return palme(vandlys(bund('fliser', 1019 + 20 * (t - 14.8)), t, .5), t, .5)
def nike_ting(L, t, **k):
    b = 1 + .16 * sum(math.exp(-12 * (t - a)) for a in (15.27, 15.55, 15.79) if t >= a); s = ud(d_(t, 15.10, 15.27)); f = 9 * (t - 14.8) + 36 * sum(blod(d_(t, b_, b_ + .17)) for b_ in (15.5, 16., 16.5)) + 330 * ind(d_(t, 15.9, 17.05)); ring_af(L, t, TI3, _sko, rad=318, fart=f); return saet(L, _nikeair(), CX, CY, 170 * b * s + 1, px=300, z=.08, rot=6) if s > .02 else L
# ---------------------------------------------------------------- 10-12 natten: festabe, diskokugle, måne, lommeur
def disko_lys(L, t, styrke=1.6, n=70):
    r = np.random.default_rng(4); O = np.zeros((H // Q, W // Q, 3), f32); F = ((1., .95, .8), (.35, .55, 1.), (1., .72, .15))
    for i in range(n): a = r.random() * 6.283 + t * .9; q = 120 + 1000 * r.random() ** .7; x, y = (CX + q * math.cos(a) * 1.0) / Q, (CY - 120 + q * 1.35 * math.sin(a)) / Q; s = (9 + q * .02) * (1 + .3 * r.random()); cv2.ellipse(O, (int(x * 8), int(y * 8)), (int(s * 8 * 1.25), int(s * 8 * .9)), math.degrees(a), 0, 360, F[i % 3], -1, cv2.LINE_AA, 3)
    return cv2.resize(cv2.GaussianBlur(O, (0, 0), 1.6), (W, H)) * styrke * (.75 + .25 * math.exp(-6 * (t % .5)))
def nat_bund(t): L = bund('blaa', 500 + 20 * t, styrke=.10); return L * (1 + 9 * disko_lys(L, t, 1.)) if t < 18.70 else L * (1 + 9 * disko_lys(L, t, 1.) * (1 - d_(t, 18.70, 18.85)))
@functools.lru_cache(4)
def udklip_(n):
    I = cv2.imread(f'{sti.HER}/foto/{n}.webp', -1).astype(f32) / 255; T = np.dstack([np.power(I[..., 2::-1], 2.2) * I[..., 3:], I[..., 3:]]).astype(f32); T[..., 1] = np.minimum(T[..., 1], (T[..., 0] + T[..., 2]) * .5 * 1.06); return T
def _snirkel(k):
    """partyhornet: papirrullen folder sig ud (k = 0-1)"""
    def g(c):
        c.translate(60, 330); l = 40 + 420 * k; R = 74 * (1 - .75 * k) + 6
        for i in range(int(l // 20) + 1):
            x = i * 20; b = min(20, l - x)
            if b > 0: c.drawRect(skia.Rect.MakeXYWH(x, -34, b + .5, 68), P((GUL, NAVY, HVID)[i % 3]))
        c.drawRect(skia.Rect.MakeXYWH(0, 14, l, 20), P(0x30000000)); c.drawRect(skia.Rect.MakeXYWH(0, -34, l, 10), P(0x38FFFFFF))
        for j in range(5): q = R - j * 14; q > 0 and c.drawCircle(l, -34 + R, q, P((GUL, NAVY, HVID)[j % 3]))
        c.drawRoundRect(skia.Rect.MakeXYWH(-56, -20, 62, 40), 8, 8, P(0xFFE9E4D6))
    return af_skia(g, 660, 660, .9, .5)
def abe_ting(L, t, **k):
    r = k.get('r', R0 * 1.12); b = 14 * math.exp(-7 * ((t - .0) % .5)); d = disko_lys(L, t, 1.); v = 3.5 * math.sin(t * math.pi * 2); X, Y = gitter(); m = skive(R0 * 1.0)[..., None]; B = L.copy(); M = f32((.004, .008, .028)) + d * f32((.10, .14, .30)); L[:] = L * (1 - m) + M * m; Z = L.copy(); T = udklip_('abe'); Z = saet(Z, T * f32((1.75, 1.7, 1.75, 1.)), CX + 8, CY + 120 + b, 480, px=550, rot=v, skygge=0); Z = Z * (.62 + 1.6 * d); h = ud(d_(t, 16.95, 17.12)) * (1 - .92 * blod(d_(t, 17.25, 17.42))) + .92 * ud(d_(t, 17.45, 17.60)) * (1 - .9 * blod(d_(t, 17.8, 18.0)))
    L[:] = B * (1 - m) + Z * m; ka = np.exp(-((np.hypot(X - CX, Y - CY) - R0) / 5.) ** 2)[..., None]; L += ka * f32((1., .72, .2)) * .55; dq = .75 + .8 * float(d[900:1100, 400:700].mean()); L = saet(L, rgba('hat_fest', 1.0, 1.3) * f32((dq, dq, dq, 1.)), CX + 30 + 5.0 * v, CY - 372 + b, 210, rot=v + 9, z=.1, skygge=.5); return saet(L, _snirkel(kl(round(h * 14) / 14)), CX + 230, CY + 255 + b, 250, px=330, rot=20 + v, skygge=.5, z=.2)
@functools.lru_cache(1)
def _maanekort(): return lin(cv2.resize(cv2.imread(sti.HER + '/foto/maane.webp'), (4096, 2048), interpolation=cv2.INTER_AREA)[..., ::-1])
def maane(L, t, r, a=1., x=CX, y=CY, fase=.0):
    X, Y = gitter(); u, v = (X - x) / r, (Y - y) / r; q = u * u + v * v; m = np.clip((1 - np.sqrt(q)) * r / 2 + .5, 0, 1); z = np.sqrt(np.clip(1 - q, 0, 1)); lon = np.arctan2(u, z) + .22 * (t - 18.5); la = np.arcsin(np.clip(v, -1, 1)); F = cv2.remap(_maanekort(), ((lon / (2 * np.pi) + .5) * 4096).astype(f32) % 4095, ((la / np.pi + .5) * 2047).astype(f32), cv2.INTER_LINEAR); l = np.clip((-.50 * u - .35 * v + .80 * z), 0, 1) ** .7; F = F * l[..., None] * 2.5 * f32((1., .98, .93)); m = (m * a)[..., None]; L[:] = L * (1 - m) + F * m; return L
def kugle_ting(L, t, **k):
    r = k.get('r', R0); q = blod(d_(t, 18.50, 18.66)); z = lager('disko')
    if q < 1:
        f = (t - 18.) * 60 / (360 / 52 / 5); i = int(f) % 5; T = np.dstack([z['him'][i], z['a']]); X, Y = gitter(); ds = disko_lys(L, t + .35, 1.); L = saet(L, T * f32((.95, .97, 1.15, 1.)), **rk(k, r=r, skygge=0)); g = np.random.default_rng(int(t * 15)); m = skive(r)
        L *= (1 + (1.6 * ds.max(2) * m)[..., None])
        for _ in range(3): a = g.random() * 6.28; b = r * .8 * g.random() ** .5; L = blink(L, CX + b * math.cos(a), CY + b * math.sin(a), 90 + 110 * g.random(), .8, (1, .97, .9))
    if q > 0: L = maane(L, t, r, q); X, Y = gitter(W // Q, H // Q); d = np.hypot(X * Q - CX, Y * Q - CY); L += cv2.resize((np.exp(-np.clip(d - r, 0, None) / 90) * (d > r - 20) * .22 * q)[..., None] * f32((.55, .72, 1.)), (W, H))
    return L
def lomme_ting(L, t, **k):
    vv = 8 * math.sin((t - 18.79) * 7) * math.exp(-1.2 * max(0, t - 18.79)); L = maane(L, t, R0) if t < 18.99 else L; e = blod(d_(t, 18.72, 18.98)); u_ = ind(d_(t, 19.42, 19.98)); x = CX + (1 - e) * 1000 - 1150 * u_; return saet(L, rgba('lommeur', .75, .9, tone=(.95, .97, 1.15)), **rk(k, x=x, y=CY - 30, r=R0 * 1.06, rot=vv + (1 - e) * 110 - 170 * u_, z=.2, fart=(90 * (0 < e < 1) + 90 * u_, 0)))
# ---------------------------------------------------------------- 13 fælgen
def faelg_bund(t): return palme(bund('asfalt', 300 + 40 * (t - 20) + 1100 * ind(d_(t, 21.35, 21.85)), styrke=.95), t, .5, 1)
def faelg_ting(L, t, **k):
    v = 125 + 60 * (t - 20) + 520 * ud(d_(t, 20.25, 21.2)) + 1500 * ind(d_(t, 21.2, 21.9)) + rul_(k); sp = 60 / 30 + 520 / 30 / .95 * 3 * (1 - d_(t, 20.25, 21.2)) ** 2 * (t > 20.25) + 150 * d_(t, 21.2, 21.9) ** 2; L = saet(L, rgba('faelg', 1.15, 1.45, v % 360), **rk(k, r=R0 * (1 + .03 * math.exp(-10 * max(0, t - 21.15)) * (t > 21.15)), rot=v, spin=min(26, sp), z=.28)); X, Y = gitter()
    if 20.22 < t < 21.6: L = draaber(L, t, 20.29, 90, (1., .90, .52), 7, fart=1900, st=17, sek=1.15); L = draaber(L, t, 20.45, 60, (1., .92, .60), 9, fart=1500, st=13, sek=1.0)
    if 20.2 < t < 20.62:          # strålen fra flasken
        q = kl((t - 20.2) / .09) * (1 - d_(t, 20.5, 20.62)); y1 = CY - 40; b = 26 + 5 * np.sin(Y / 40 - t * 60); m = np.clip((b - np.abs(X - CX - 30 * np.sin(Y / 300 + t * 9))) / 4, 0, 1) * (Y < y1 + 40 * np.sqrt(np.clip(1 - ((X - CX) / 40) ** 2, 0, 1))) * (Y > 640 - 900 * q + 200); m = cv2.GaussianBlur(m.astype(f32), (0, 0), 1.5) * q; F = f32((1., .86, .42)) * (.8 + .6 * np.exp(-((X - CX + 9) / 6) ** 2))[..., None]; L[:] = L * (1 - .8 * m[..., None]) + F * .8 * m[..., None]
    return L
# ---------------------------------------------------------------- 14 vækkeuret
def lagen_bund(t): return palme(bund('lagen', 200 + 25 * (t - 21.8)), t, .5)
@functools.lru_cache(1)
def _vaekkeur():
    """modellens glas er sort, så urskiven tegnes ind under det: kl. er lidt over 12, og det er søndag. Glassets spejling bliver liggende ovenpå"""
    T = rgba('vaekkeur', 1.05, 1.1).copy()
    def g(c):
        c.translate(549, 657); c.drawCircle(0, 0, 304, P(0xFFF3EEDF)); F = skia.Font(TF('anton'), 84)
        for i in range(60): c.save(); c.rotate(6 * i); c.drawRect(skia.Rect.MakeXYWH(-2.5 if i % 5 else -5, -292, 5 if i % 5 else 10, 14 if i % 5 else 26), P(0xFF14161C)); c.restore()
        for i in range(1, 13): v = math.radians(30 * i - 90); s = str(i); w = F.measureText(s); c.drawString(s, 218 * math.cos(v) - w / 2, 218 * math.sin(v) + 37, F, P(0xFF123B86 if i != 12 else 0xFFC98A00))
        f = skia.Font(TF('inter-900'), 34); w = f.measureText('SØNDAG'); c.drawString('SØNDAG', -w / 2, 104, f, P(0xFF14161C))
        for v, l, b, q in ((130, 150, 5, 0xFFC5162E), (4, 150, 12, 0xFF14161C), (48, 232, 8, 0xFF14161C)): c.save(); c.rotate(v); c.drawRoundRect(skia.Rect.MakeLTRB(-b, -l, b, 40), 5, 5, P(q)); c.restore()
        c.drawCircle(0, 0, 19, P(0xFF14161C))
    D = af_skia(g, 1100, 1100, 1.0, .40); y, x = np.mgrid[0:1100, 0:1100].astype(f32); d = np.hypot(x - 549, y - 657); sk = 1 - .50 * np.clip((np.hypot(x - 549 - 26, y - 657 - 26) - 276) / 26, 0, 1); m = np.clip((303 - d) / 2, 0, 1)[..., None]; sp = np.clip(T[..., :3] - .02, 0, None) * .8; T[..., :3] = T[..., :3] * (1 - m) + (D[..., :3] * sk[..., None] + sp) * m; return T
def vaekke_ting(L, t, **k):
    ring_ = (t < 22.12) or (22.33 < t < 22.60); v = 5.5 * math.sin(t * 95) if ring_ else 5 * math.exp(-8 * (t % .5)) * math.sin(40 * (t % .5)) * .3; L = saet(L, _vaekkeur(), **rk(k, x=CX + (6 * math.sin(t * 120) if ring_ else 0), y=CY - 20, r=R0 * 1.17, rot=v, z=.45))
    for i, (t0, dx, dy, r_, a_) in enumerate(((23.12, -205, -40, 92, -22), (23.38, 190, -70, 104, 18), (23.62, 34, 88, 165, -14))):
        if t > t0 - .04: b = ud(d_(t, t0 - .04, t0 + .06)); L = saet(L, kys(3 + i), CX + dx, CY + dy, r=r_ * (1.35 - .35 * b), px=150, rot=a_, skygge=0, alfa=.92 * min(1, .3 + b))
    return L
# ---------------------------------------------------------------- 15-18 skål, proppen, moppen, Moët
def dug_bund(t): return palme(bund('dug', 300 + 25 * (t - 24.6)), t, .5, 1)
def skaal_ting(L, t, **k):
    u = t - 24.69; q = ind(kl(-u / .20)); a = math.exp(-6 * u) if u > 0 else 0; dx = 262 + 420 * q + (18 * math.sin(30 * u) * a + 10 * (1 - a) if u > 0 else 0)
    for s in (-1, 1): L = saet(L, rgba('vin', 1.1, 1.25), CX + s * dx, CY + s * 24, 268, rot=s * (20 * q + 4 * a * math.sin(22 * u)), z=1.5, skygge=.42, fart=(s * 60 * (q > 0), 0))
    if u > 0: L = draaber(L, t, 24.69, 44, (1., .90, .52), 5, r0=20, fart=1100, st=15, sek=.85); L = blink(L, CX, CY - 10, 260, 1.5 * math.exp(-9 * u), (1, .95, .8))
    return L
def prop_ting(L, t, **k):
    s, l = fald(t, 25.05, .17, 2.4); return saet(skaal_ting(L, t), rgba('prop', 1.05, 1.1), **rk(k, y=CY + 150, r=R0 * .69 * s * (1 + .03 * math.exp(-10 * max(0, t - 25.27)) * (t > 25.27)), rot=-7 + 3 * (t - 25) + rul_(k), z=.55, loeft=l))
@functools.lru_cache(2)
def _slim_maske(): return stoej(W, H, 90, 7, 3)
def marmor_bund(t):
    L = bund('terrazzo', 200 + 760 * d_(t, 26.45, 27.45)); q = d_(t, 26.5, 27.4)
    if q > 0: X, Y = gitter(); n = _slim_maske(); m = np.clip((330 + 60 * n - np.abs(Y - CY - 30 * np.sin(X / 170 + q * 5))) / 40, 0, 1) * np.clip((CX - X) / 60 + 1, 0, 1); gl = np.clip(np.sin((X + Y * .6 + 760 * q) / 90 + 3 * n), 0, 1) ** 6; L[:] = L * (1 + .55 * m[..., None] * f32((1.3, 1.0, .2))) + (gl * m * .30)[..., None] * f32((1., .86, .50))
    return L
def moppe_ting(L, t, **k): v = 900 * (t - 26.28) ** 1.3 if t > 26.28 else 0; v += rul_(k); L = saet(L, rgba('moppe', 1.0, 1.05, v % 360), **rk(k, r=R0 * (1.02 + .03 * math.sin(t * 25)), rot=v, z=.30, spin=min(11, 900 / 30 * d_(t, 26.28, 26.7)), y=CY + 14 * math.sin(t * 17))); return draaber(L, t, 26.62, 40, (1., .92, .66), 11, r0=.9 * R0, fart=700, st=12, sek=.8)
def moet_ting(L, t, **k):
    s, l = fald(t, 27.41, .15, 2.4); L = draaber(L, t, 27.41, 80, (1., .84, .42), 6, r0=.85 * R0, fart=1300, st=17, sek=.7); L = saet(L, rgba('moet', 1.1, 1.3), **rk(k, r=R0 * s, rot=-6 + 4 * (t - 27.4) + rul_(k), z=.20, loeft=l)); return blink(L, CX - 210, CY - 300, 170, 1.1 * math.exp(-5 * (t - 27.41)), (1, .9, .6)) if t > 27.41 and k.get('sx', 1) > .98 else L
# ---------------------------------------------------------------- 19 pladen
@functools.lru_cache(1)
def _etiket():
    I = cv2.imread(S_ + '/link/cover_uden_kant.jpg'); h = I.shape[0]; I = I[int(h * .06):int(h * .94), int(h * .06):int(h * .94)]; return lin(cv2.resize(I, (1100, 1100), interpolation=cv2.INTER_AREA)[..., ::-1])
def plade_bund(t): return palme(bund('blaa', 900 + 30 * t), t, .45)
def plade_ting(L, t, **k):
    r = k.get('r', R0); sx = k.get('sx', 1.); x, y = CX, CY; A = np.zeros((1100, 1100, 4), f32); A[..., 3] = skive_t() ** 1.; L = saet(L, A, r=r, z=.05, sx=sx, akse=k.get('akse', 0)); X, Y = gitter(); dx, dy = (X - x) / max(sx, .02), Y - y; d = np.hypot(dx, dy) / r; a = np.arctan2(dy, dx); v = (t - 28.72) * 170; m = np.clip((1 - d) * r / 1.5 * max(sx, .1) + .5, 0, 1); ri = .5 + .5 * np.sin(d * 620); sk = np.abs(np.cos(a + math.radians(135 - 90 + 2 * math.sin(t * 6)))) ** 34 * 1.05 + .5 * np.abs(np.cos(a - .4)) ** 60; F = (.014 + (.10 + .42 * ri) * sk * (d > .40) * (np.abs(d - .66) > .008) * (np.abs(d - .83) > .008))[..., None] * f32((1., .97, .92)) + .022 * f32((.6, .75, 1.))
    e = d < .385; q = math.radians(-v); u, w = dx / r / .385, dy / r / .385; E = cv2.remap(_etiket(), ((u * math.cos(q) - w * math.sin(q)) * 560 + 550).astype(f32), ((u * math.sin(q) + w * math.cos(q)) * 560 + 550).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * 1.5; F = np.where(e[..., None], E, F); F = np.where((np.abs(d - .385) < .007)[..., None], .5, F); F = np.where((d < .028)[..., None], .75, F); L[:] = L * (1 - m[..., None]) + F * m[..., None]
    if sx > .98:          # det mousserer: bobler stiger op fra rillerne
        g = np.random.default_rng(8); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0)
        for i in range(64):
            f, a0, ph = g.uniform(.5, 1.2), g.random() * 6.283, g.random(); q = (t * f + ph) % 1; rr = r * (.40 + .56 * g.random()); X_, Y_ = CX + rr * math.cos(a0) + 10 * math.sin(9 * q + i), CY + rr * math.sin(a0) - 190 * q; s = (7 + 30 * g.random() ** 2) * (.4 + .9 * q); al = int(230 * math.sin(math.pi * q)); c.drawCircle(X_, Y_, s, P(skia.ColorSetARGB(al // 9, 255, 226, 150))); c.drawCircle(X_, Y_, s, P(skia.ColorSetARGB(al, 255, 236, 190), Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.6, s * .10))); c.drawCircle(X_ - s * .42, Y_ - s * .42, s * .17, P(skia.ColorSetARGB(al, 255, 255, 255)))
        b = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; L[:] = L * (1 - b[..., 3:] * .5) + b[..., :3] * b[..., 3:] * 1.25
    return L
# ---------------------------------------------------------------- 20-23 buketten, NU, rosé
def buket_bund(t): return bund('dug', 600 + 30 * (t - 29))
def straaler(L, t, k, r0=R0, farve=(1., .80, .22)):
    X, Y = gitter(); d = np.hypot(X - CX, Y - CY); a = np.arctan2(Y - CY, X - CX) + .5 * t; s = np.clip(np.sin(a * 9) * 4 + .6, 0, 1); L += (s * np.exp(-np.clip(d - r0, 0, None) / 420) * (d > r0 * .7) * k)[..., None] * f32(farve); return L
def buket_ting(L, t, **k):
    s = .25 + .75 * ud(d_(t, 28.98, 29.16)) + .05 * math.exp(-9 * max(0, t - 29.46)) * (t > 29.46); L = straaler(L, t, .55 * d_(t, 29.05, 29.2)); return saet(L, rgba('buket', 1.15, 1.35), **rk(k, r=R0 * s, rot=-50 * (1 - ud(d_(t, 28.98, 29.3))) + 10 * (t - 29) + rul_(k), z=.6))
def nu_bund(t): return palme(bund('marmor', 900 + 30 * (t - 30)), t, .5, 1)
def nu_ting(L, t, **k):
    L = saet(L, rgba('nuur', 1., 1.2), **rk(k, r=R0, z=.24, rot=0)); q = ud(d_(t, 29.75, 30.60)); v1 = 360 * 5 * q; v2 = 30 + 360 * 1 * q - 30 * q; f = 1800 * (1 - d_(t, 29.75, 30.60)) ** 2 / 26; b = 1 + .05 * math.exp(-10 * max(0, t - 30.6)) * (t > 30.6)
    def vis(l, br, f_):
        S = skia.Surface(1100, 1100); c = S.getCanvas(); c.clear(0); c.translate(550, 550); c.drawRoundRect(skia.Rect.MakeLTRB(-br, -l, br, 70), 6, 6, P(f_)); c.drawCircle(0, 0, br * 1.9, P(f_)); q_ = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; return np.dstack([lin(q_[..., :3] * 255) * 1.3 * q_[..., 3:], q_[..., 3:]]).astype(f32)
    L = saet(L, vis(200, 13, 0xFF11151F), r=R0, rot=v2, z=.05, loeft=.03, spin=f / 4); L = saet(L, vis(300, 9, 0xFF11151F), r=R0, rot=v1, z=.05, loeft=.05, spin=min(40, f)); L = saet(L, vis(322, 3.5, 0xFFE9A400), r=R0, rot=v1 * 1.0 + 0, z=.05, loeft=.07, spin=min(40, f)); g = math.exp(-7 * (t - 30.60)) if t > 30.6 else 0; return blink(L, CX, CY - .70 * R0, 260, 1.2 * g, (1, .85, .4)) if g > .02 else L
PINK = (.98, .27, .30)
def flaske_bund(t): return palme(vandlys(bund('fliser', 300 + 30 * (t - 30.7)), t, .6), t, .5)
@functools.lru_cache(1)
def _kork():
    """proppens ende: kork med mørke porer"""
    T = rgba('propflyver', 1.1, 1.2).copy(); a = stoej(1100, 1100, 26, 3, 3); b = stoej(1100, 1100, 60, 8, 3); c = stoej(1100, 1100, 9, 5, 2); p = np.clip((a - .60) / .05, 0, 1) * np.clip((c - .3) / .2, 0, 1); T[..., :3] *= ((.72 + .55 * b) * (1 - .62 * p))[..., None] * (.85 + .3 * c)[..., None] * f32((1., .93, .84)); return T
def flaske_ting(L, t, **k):
    L = saet(L, rgba('flaske', 1.1, 1.3), **rk(k, r=R0, rot=6 + rul_(k), z=1.0, skygge=.6)); u = t - 31.10; T = _kork()
    if u < 0: return saet(L, T, CX, CY, .285 * R0 * (1 + .05 * math.sin(t * 90) * d_(t, 30.8, 31.1)), z=.8, loeft=.05, rot=20 * t)
    s = .285 * R0 * math.exp(9. * u); L = draaber(L, t, 31.10, 110, PINK, 4, r0=60, fart=2300, st=20, sek=.8, tyk=.6); L = draaber(L, t, 31.20, 90, (1., .72, .70), 14, r0=60, fart=1800, st=16, sek=.8); return saet(L, T, CX + 160 * u, CY - 900 * u, s, rot=20 + 500 * u, z=.6, loeft=1.5 * u, skygge=.4, spin=9) if s < 2200 else L
def rose_ting(L, t, **k): f = .5 + .5 * ud(d_(t, 31.25, 31.7)); L = glas_ting(L, t, vaesk=f, skum=.05 + .30 * math.exp(-1.7 * (t - 31.3)), farve=PINK, **k); return _perler(L, t)
def _perler(L, t, r=.80 * R0, n=80, seed=3):
    g = np.random.default_rng(seed); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0)
    for i in range(n): f, a0, ph = g.uniform(.8, 2.), g.random() * 6.283, g.random(); q = (t * f + ph) % 1; rr = r * g.random() ** .5; x, y = CX + rr * math.cos(a0 + .12 * t) * (1 + .06 * q), CY + rr * math.sin(a0 + .12 * t) * (1 + .06 * q); s = (2 + 7 * g.random()) * (.5 + .7 * q); al = int(255 * min(1, 3 * q) * min(1, 6 * (1 - q))); c.drawCircle(x, y, s, P(skia.ColorSetARGB(al // 2, 255, 250, 240), Style=skia.Paint.kStroke_Style, StrokeWidth=1.8)); c.drawCircle(x - s * .3, y - s * .3, s * .28, P(skia.ColorSetARGB(al, 255, 255, 255)))
    b = S.toarray()[..., 3].astype(f32) / 255; L += b[..., None] * .75; return L
# ---------------------------------------------------------------- 24 døren
def doer_bund(t): return palme(bund('planker', 300), t, .55, 1)
@functools.lru_cache(1)
def _skilt(): I = cv2.imread(S_ + '/tx/skilt.png', -1).astype(f32); a = I[..., 3:] / 255; T = np.zeros((1240, 1240, 4), f32); f = lin(I[..., 2::-1]) * (f32((1., .955, .87)) * 1.3 + f32((.62, .72, .9)) * .4); T[:, 310:930] = np.dstack([f * a, a]); return T
def doer_ting(L, t, **k):
    r = 292; y = CY - 170; dr = sum(16 * math.exp(-9 * (t - a)) * math.sin(24 * (t - a)) for a in (32.80, 33.08, 33.30, 33.55) if t >= a); u = t - 34.04
    if t > 33.84:          # skiltet svinger ind og sætter sig om håndtaget
        q = ind(kl(-u / .20)); v = 17 * math.exp(-3.2 * u) * math.cos(8.5 * u) if u > 0 else 17 + 40 * q; T = _skilt(); s = .84; a = math.radians(v); K = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]) * s; M_ = np.hstack([K, np.array([[CX + 900 * q], [y + 500 * q]]) - K @ np.array([[620.], [290.]])]); h_ = .10; Z = cv2.warpAffine(T, M_.astype(f32), (W, H)); A = cv2.warpAffine(cv2.resize(Z[..., 3], (W // Q, H // Q), interpolation=cv2.INTER_AREA), f32([[1, 0, 8], [0, 1, 8]]), (W // Q, H // Q)); L *= cv2.resize(1 - .72 * cv2.GaussianBlur(A, (0, 0), 3.2), (W, H))[..., None]; Z = slim(Z, 60 * (q > 0), 0); L[:] = L * (1 - Z[..., 3:]) + Z[..., :3]
    return saet(L, rgba('knop', 1.1, 1.35, 0), **rk(k, r=r * (.62 if t > 33.84 and u > -.02 else .62 if t > 33.84 else 1.) if False else r * mix(1., .575, blod(d_(t, 33.70, 33.98))), y=mix(CY, y, blod(d_(t, 33.70, 33.98))), rot=dr, z=1.0, skygge=.6))
# ---------------------------------------------------------------- 25 pandekagerne og siruppen
PT = (34.90, 35.04, 35.54, 36.04)
def pande_bund(t): return palme(bund('blaa', 100 + 25 * (t - 35)), t, .5)
@functools.lru_cache(1)
def _tallerken(): y, x = np.mgrid[0:1100, 0:1100].astype(f32); d = np.hypot(x - 550, y - 550) / 440; a = np.clip((1.0 - d) * 440 / 1.5 + .5, 0, 1); n = (x - 550 + y - 550) / 440 / np.maximum(d, .05); l = .95 + .16 * n * (np.exp(-((d - .72) / .05) ** 2) - np.exp(-((d - .97) / .03) ** 2) * 1.2) * -1; F = np.dstack([l * 1.15, l * 1.13, l * 1.08]) * .80; F = np.where((np.abs(d - .90) < .016)[..., None], f32((.03, .09, .33)) * 1.4, F); return np.dstack([F * a[..., None], a]).astype(f32)
SIR = [(-120, -110), (-112, -190), (-40, -245), (55, -238), (118, -175), (112, -90), (50, -30), (4, 22), (0, 92)]
@functools.lru_cache(40)
def _sirup(trin):
    """spørgsmålstegnet i sirup: højde fra 0 til 1"""
    q = trin / 36; S = skia.Surface(W // 2, H // 2); c = S.getCanvas(); c.clear(0); c.scale(.5, .5); c.translate(CX + 8, CY + 40); p = skia.Path(); p.moveTo(*SIR[0])
    for i in range(1, len(SIR) - 1): p.quadTo(*SIR[i], (SIR[i][0] + SIR[i + 1][0]) / 2, (SIR[i][1] + SIR[i + 1][1]) / 2)
    p.lineTo(*SIR[-1]); m = skia.PathMeasure(p, False); l = m.getLength(); o = skia.Path(); k = min(1, q / .86); m.getSegment(0, l * k, o, True); w = P(0xFFFFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=62); w.setStrokeCap(skia.Paint.kRound_Cap); w.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(o, w)
    if q > .90: c.drawCircle(0, 192, 44 * min(1, (q - .90) / .08), P(0xFFFFFFFF))
    a = S.toarray()[..., 3].astype(f32) / 255; n = stoej(W // 2, H // 2, 50, 4, 2); a = np.clip((cv2.GaussianBlur(a, (0, 0), 6) + .16 * (n - .5) - .42) / .1, 0, 1); h = cv2.GaussianBlur(a, (0, 0), 7); return a, h
def pande_ting(L, t, **k):
    L = saet(L, _tallerken(), **rk({q: v for q, v in k.items()}, r=R0 * 1.08, z=.10)); n = 0
    for i, t0 in enumerate(PT):
        if t < t0 - .20: continue
        s, l = fald(t, t0, .20, 1.5); q = kl((t0 - t) / .20); vend = math.cos(math.pi * 2 * q) if q > 0 else 1.; T = rgba('pande_a' if (i % 2 == 0) == (vend >= 0) else 'pande_b', 1.05, 1.05); ox, oy = ((0, 0), (14, -10), (-12, 8), (4, -4))[i]; L = saet(L, T, CX + ox, CY + oy - 14 * i - 420 * q * (1 - q) * 1.2, R0 * .90 * s, rot=70 * i + 25, sy=max(.05, abs(vend)), akse=15, z=.10, loeft=l)
    if t > 36.50:
        a, h = _sirup(int(36 * d_(t, 36.52, 37.72))); a = cv2.resize(a, (W, H)); h = cv2.resize(h, (W, H)); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3); ly = np.clip((gx + gy) * 9, -1, 1.5); L *= (1 - .5 * cv2.GaussianBlur(cv2.warpAffine(a, f32([[1, 0, 9], [0, 1, 9]]), (W, H)), (0, 0), 5) * (1 - a))[..., None]; F = L * f32((.50, .135, .020)) * (1.0 - .30 * h[..., None]) + np.clip(ly - .62, 0, 1)[..., None] ** 2 * 1.9 + np.clip(-ly, 0, 1)[..., None] * f32((.34, .12, .008)); L[:] = L * (1 - a[..., None]) + F * a[..., None]
        q = d_(t, 36.52, 37.72)
        if 0 < q < .87: i = min(len(SIR) - 1.001, q / .86 * (len(SIR) - 1)); j = int(i); f_ = i - j; x, y = CX + 8 + mix(SIR[j][0], SIR[j + 1][0], f_), CY + 40 + mix(SIR[j][1], SIR[j + 1][1], f_); X, Y = gitter(); yy = np.clip((y - Y) / 700, 0, 1); m = np.clip((13 + 8 * yy - np.abs(X - x - 260 * yy ** 1.4)) / 3, 0, 1) * (Y < y); L[:] = L * (1 - .85 * m[..., None]) + (f32((.55, .20, .03)) * (.8 + 1.2 * np.exp(-((X - x - 260 * yy ** 1.4 + 6) / 4) ** 2))[..., None]) * .85 * m[..., None]
    return L
# ---------------------------------------------------------------- 26 nøglebrikken
def brik_bund(t):
    """solen går ned, og natlampen tændes"""
    n = blod(d_(t, 38.6, 39.25)); L = palme(bund('lagen', 700 + 25 * (t - 38)), t, .55 * (1 - n), 1)
    if n > 0: X, Y = gitter(W // 4, H // 4); g = np.exp(-((X * 4 - CX - 120) ** 2 + ((Y * 4 - CY + 60) * .8) ** 2) / 640. ** 2)[..., None]; L *= cv2.resize(1 - n + n * (f32((.40, .44, .60)) + g * f32((.95, .66, .22))), (W, H))
    return L
def brik_ting(L, t, **k):
    s, l = fald(t, 38.06, .17, 2.2); n = 1 - .25 * blod(d_(t, 38.6, 39.25)); L = saet(L, rgba('ring', 1., 1.2, 40) * f32((n * 1.1, n * .96, n * .78, 1.)), CX + 250, CY - 360, 120 * s, z=.15, loeft=l); L = saet(L, rgba('brik', 1.25, 1.25) * f32((n * 1.12, n * .97, n * .76, 1.)), **rk(k, r=R0 * .96 * s, y=CY + 10, rot=-9 + 3 * (t - 38) + rul_(k), z=.10, loeft=l)); g = math.exp(-5 * (t - 39.2)) if t > 39.2 else 0; return blink(L, CX - 60, CY - 120, 330, 1.4 * g, (1, .85, .5)) if g > .02 else L
# ---------------------------------------------------------------- 27 robotstøvsugeren er stuepigen
def rob_v(t): return 150 * (t - 39.6)
def robot_bund(t, t0=39.6): u = t - t0; a = 2.4 * u; return palme(bund('parket', 340 * math.cos(a), 300 * math.sin(a), 1.001), t, .5)
RO1 = ((40.30, 'prop', 66, 0), (40.62, 'moet', 74, -30), (40.95, 'prop', 58, 40), (41.18, 'moet', 66, -50), (41.42, 'prop', 66, 20), (41.66, 'moet', 74, 0), (41.95, 'prop', 66, 30), (42.2, 'moet', 74, -20)); RO2 = tuple((a + 7.95, n, b * .8, c) for a, n, b, c in RO1)
def rod_(L, t, t0, om, ax, ay, liste, cy=CY, R=R0):
    """propper og kapsler, der ligger på gulvet og bliver kørt over: de følger gulvet og er væk, når robotten har været der"""
    f = lambda q: np.array([ax * math.cos(om * (q - t0)), ay * math.sin(om * (q - t0))]); d0 = f(t)
    for i, (th, n, r, s) in enumerate(liste):
        d = f(th) - d0; v = np.array([-ax * math.sin(om * (th - t0)), ay * math.cos(om * (th - t0))]); v /= np.linalg.norm(v); x, y = CX + d[0] * 1.9 - v[1] * s, cy + d[1] * 1.9 + v[0] * s
        if t < th and math.hypot(x - CX, y - cy) > R * .55: g = .25 + .75 * ud(d_(t, max(t0 + .28, th - .75), max(t0 + .28, th - .75) + .10)); L = saet(L, rgba(n, 1.05, 1.1), x, y, r * g, rot=70 * i, z=.4) if g > .26 else L
    return L
def robot_ting(L, t, t0=39.6, r=R0 * .97, skygge_=.8, **k): L = rod_(L, t, t0, 2.4, 340, 300, RO1) if t > 40.05 else L; u = t - t0; a = math.degrees(2.4 * u) + 180; a += 10 * math.sin(u * 9) + rul_(k); return saet(L, rgba('robot', 1.15, 1.45, a % 360), **rk(k, r=r * (1 + .010 * math.sin(u * 38)), rot=a, z=.24))
# ---------------------------------------------------------------- 28 jacuzzien
def jac_bund(t): return palme(bund('deck', 300 + 15 * (t - 42)), t, .5)
def jac_ting(L, t, t0=41.86, **k):
    r = R0 * 1.10; k.pop('rul', 0); L = saet(L, rgba('jacuzzi', 1.05, 1.15), **rk(k, r=r, z=.10)); X, Y = gitter(); d = np.hypot(X - CX, Y - CY); m = np.clip((.835 * r - d) / 2 + .5, 0, 1); u = t - t0; q = d / r; c = cv2.resize(cv2.GaussianBlur(kaustik(t * 2.2, sk=1.6), (0, 0), .8), (W, H), interpolation=cv2.INTER_CUBIC); wx = 5 * np.sin(Y / 23 + t * 9) + 4 * np.sin(X / 31 - t * 7); B = cv2.remap(L, (X + wx - .5).astype(f32), (Y + wx * .8 - .5).astype(f32), cv2.INTER_LINEAR); a_and = 1.9 * u + 2.6; ax, ay = CX + .40 * r * math.cos(a_and), CY + .40 * r * math.sin(a_and)
    gul_ = ud(d_(t, t0 + .24, t0 + 2.2)); n = stoej(W, H, 210, 5, 3); dg = np.hypot(X - CX - .16 * r * math.cos(a_and - .9), Y - CY - .16 * r * math.sin(a_and - .9)); g = np.clip((1.02 * r * gul_ * (.72 + .56 * n) - dg) / 90, 0, 1) if gul_ > 0 else 0 * d; F = B * (f32((.26, .68, .86)) * (1 - g[..., None]) + f32((1.05, .78, .05)) * g[..., None]) * (.72 + .95 * c)[..., None]; sk = skumflade(t * 3, 6, .9); br = np.zeros_like(d)
    for i in range(10): v = 2 * math.pi * (i + .5) / 10; j = .70 + .05 * math.sin(t * 6 + i); br = np.maximum(br, np.exp(-(((X - CX - j * r * math.cos(v)) ** 2 + (Y - CY + j * r * math.sin(v)) ** 2) / (.105 * r) ** 2)))
    br = np.maximum(br * 1.15, .62 * np.exp(-(q / .30) ** 2)); sg = np.clip((br + .55 * (sk - .5) + .22 * (stoej(W, H, 60, 9, 2) - .5) - .42) / .25, 0, 1)[..., None]; F = F * (1 - .85 * sg) + (f32((1., 1., 1.)) * (1 - .30 * g[..., None]) + f32((.0, -.05, -.6)) * .3 * g[..., None]) * (.55 + .65 * sk[..., None]) * .85 * sg; F += (np.exp(-(((X - CX + .38 * r) / (.26 * r)) ** 2 + ((Y - CY + .44 * r) / (.10 * r)) ** 2)) * .25)[..., None]; L[:] = L * (1 - m[..., None]) + F * m[..., None]; L[:] = L * (1 - (.35 * np.exp(-((q - .825) / .012) ** 2))[..., None])
    c_ = _jaclogo(); L = saet(L, c_, CX, CY + .912 * r, 150, px=300, skygge=0); s = 1 + .05 * math.sin(t * 7); return saet(L, _and(), ax, ay, 185 * s, rot=math.degrees(a_and) + 180 + 12 * math.sin(t * 5), z=.7, skygge=.5)
@functools.lru_cache(1)
def _and(): return rgba('and', 1.1, 1.2) * f32((1.02, 1.32, .85, 1.))
@functools.lru_cache(1)
def _jaclogo(): return af_skia(lambda c: maerker.logo(c, 'jacuzzi', 300, 80, 300, farve='#123B86', skygge=None), 600, 160)
# ---------------------------------------------------------------- 29 grisen i koøjet
def gris_bund(t): return palme(bund('deck', 331), t, .5, 0)
def gris_ting(L, t, t0=44.13, hat=False, **k):
    u = t - t0; r = R0; X, Y = gitter(); m = skive(.90 * r)[..., None]; d = np.hypot(X - CX, Y - CY) / r; sk = np.clip((np.hypot(X - CX - 70, Y - CY - 70) / r - .70) / .30, 0, 1) * np.clip(-(X - CX + Y - CY) / 300 + .6, 0, 1); N_ = f32((.035, .05, .09)) * (1 - .5 * d[..., None]); Z = np.broadcast_to(N_, L.shape).copy(); op = ud(d_(u, -.05, .28)); zo = ud(d_(u, .86, 1.02)); sn = 7 * math.exp(-8 * ((t + .0) % .25)) * (1 if u > .9 else .4); s = 440 + 250 * zo; v = 4 * math.sin(u * 5.2); gx, gy = CX - 60 * zo - 20, CY + 900 * (1 - op) + 30 - 175 * zo * 1.0 + sn; Z = saet(Z, udklip_('gris') * f32((1.95, 1.85, 1.75, 1.)), gx, gy, s, px=550, rot=v, skygge=0)
    if hat: a = math.radians(v); hx, hy = gx + s * (.10 * math.cos(a) + 1.12 * math.sin(a)), gy - s * (1.12 * math.cos(a) - .10 * math.sin(a)); Zh = saet(Z.copy(), rgba('hat_fest', 1.0, 1.3), hx, hy, s * .40, rot=v + 6, skygge=0) if zo < .5 else Z
    Z *= (1 - .72 * sk)[..., None]; L[:] = L * (1 - m) + Z * m; T = rgba('spejl', 1., 1.1).copy() if False else _koeje(); L = saet(L, T, CX, CY, r, rot=8, z=.12, skygge=.0)
    if hat and zo < .5: q = np.clip((CY - 200 - Y) / 30, 0, 1)[..., None] * op; Q_ = saet(L.copy(), rgba('hat_fest', 1.0, 1.3), hx, hy, s * .40, rot=v + 6, z=.1, skygge=.3); L[:] = L * (1 - q) + Q_ * q
    return L
@functools.lru_cache(1)
def _koeje(): T = rgba('spejl', 1., 1.15).copy(); y, x = np.mgrid[0:1100, 0:1100].astype(f32); d = np.hypot(x - 550, y - 550) / 440; T *= np.clip((d - .868) * 440 / 2, 0, 1)[..., None]; return T
# ---------------------------------------------------------------- 30-31 ringen og Treo
def ring_bund(t): return palme(bund('lagen', 1200), t, .5)
def ring_ting(L, t, t0=45.59, r0=R0, **k):
    u = t - t0; kn = u - .51; s, l = fald(u, .02, .15, 2.2); kl_ = 1 - .30 * blod(d_(u, .95, 1.38)) + (.012 * math.sin(90 * u) if .95 < u < 1.45 else 0); a = max(0, 1 - kn / .001) if False else 0; vip = math.cos(u * 21) if u < .51 else 1 - .28 * math.exp(-6 * kn) * abs(math.cos(26 * kn)); vip = max(.10, abs(vip)); L = saet(L, rgba('ring', 1.1, 1.4, 30 + 60 * u), **rk(k, r=r0 * .92 * s * kl_, sx=1., sy=vip, akse=-25 + 70 * u, rot=30 + 60 * u, z=.36 * vip + .10, loeft=l + .35 * (1 - vip))); g = math.exp(-6 * kn) if kn > 0 else 0; return blink(L, CX - 230, CY - 260, 260, 1.3 * g, (1, .92, .7)) if g > .02 else L
VAND = (.55, .80, .92)
def treo_bund(t): return palme(vandlys(bund('fliser', 100 + 20 * (t - 47)), t, .6), t, .5, 1)
def treo_ting(L, t, tider=(47.01, 47.14, 47.27, 47.40), brus=0., **k):
    L = glas_ting(L, t, vaesk=1., skum=.02, farve=VAND, **k); P4 = ((-150, -150), (150, -150), (-150, 150), (150, 150))
    for i, (t0, b) in enumerate(zip(tider, 'TREO')):
        if t < t0 - .14: continue
        s, l = fald(t, t0, .14, 2.6); u = max(0, t - t0); q = min(1, u / 1.4); vp = 5 * math.sin(u * 8 + i); x, y = CX + P4[i][0] * (1 - .05 * q) + vp, CY + P4[i][1] * (1 - .05 * q) + 4 * math.cos(u * 7 + i); L = saet(L, rgba('treo_' + b, 1.05, 1.15), x, y, 138 * s, rot=(-9, 7, 5, -8)[i] + 9 * u, z=.25, loeft=l + .1, skygge=.6)
        if u > 0:
            g = np.random.default_rng(i); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0)
            for j in range(70): f = g.uniform(.9, 2.4); ph = g.random(); w = (u * f + ph); q_ = w % 1; v = g.random() * 6.283
            if u > ph / f * .3:
                for j in range(90): f, ph, v = g.uniform(.9, 2.4), g.random(), g.random() * 6.283; q_ = (u * f + ph) % 1; rr = 128 + 90 * q_ * g.uniform(.4, 1.); sz = (2 + 8 * g.random() ** 2) * (.5 + .8 * q_); al = int(255 * (1 - q_)); c.drawCircle(x + rr * math.cos(v), y + rr * math.sin(v), sz, P(skia.ColorSetARGB(al, 255, 255, 255), Style=skia.Paint.kStroke_Style, StrokeWidth=2.)); c.drawCircle(x + rr * math.cos(v) - sz * .3, y + rr * math.sin(v) - sz * .3, sz * .3, P(skia.ColorSetARGB(al, 255, 255, 255)))
            L += (S.toarray()[..., 3].astype(f32) / 255)[..., None] * .8
    if brus > 0:          # det bruser op, til alt er hvidt
        X, Y = gitter(); d = np.hypot(X - CX, Y - CY); a = np.arctan2(Y - CY, X - CX); B = skumflade(t * 5, 2, 1.); r = R0 * (.30 + 3.4 * brus ** 2.4); m = np.clip((r + 26 * np.sin(5 * a + t * 9) + 18 * np.sin(11 * a - t * 7) + 60 * (B - .5) - d) / 26, 0, 1)[..., None]; L[:] = L * (1 - m) + (f32((1.25, 1.25, 1.22)) * (.66 + .62 * B[..., None] * (1 - .6 * brus) + .4 * brus)) * m
    return L
# ---------------------------------------------------------------- 32 slutningen: robotten kører rundt med anden, og kapslerne kommer
KAP = ((48.02, 'like', -320, 218, -9), (48.96, 'foelg', -32, 236, 5), (49.86, 'skriv', 252, 218, 9)); SY, SR = CY - 208, 262
def slut_bund(t): u = t - 47.62; a = 2.0 * u; return palme(bund('parket', 300 * math.cos(a), 260 * math.sin(a), 1.001), t, .5)
def slut_ting(L, t, **k):
    """først robotten med anden på, og på PI-PISSER vender den sig og er jacuzzien. Kapslerne bliver liggende"""
    u = t - 47.62; a = math.degrees(2.0 * u) + 180 + 10 * math.sin(u * 9) + rul_(k); y = SY; e = blod(d_(t, 49.78, 49.98)); c = math.cos(math.pi * e); sx = max(.03, abs(c)); lo = .5 * math.sin(math.pi * e)
    if c > 0:
        L = rod_(L, t, 47.62, 2.0, 300, 260, [q for q in RO2 if q[0] < 49.8], SY, SR) if t > 48.05 else L; L = saet(L, rgba('robot', 1.15, 1.45, a % 360), CX, y, SR * (1 + .01 * math.sin(u * 38)), rot=a, z=.24, sx=sx, akse=20, loeft=lo); s, l = fald(t, 47.72, .12, 1.9); L = saet(L, _and(), CX, y - 6 * abs(math.sin(u * 2 * math.pi)), 128 * s, rot=a + 12 * math.sin(u * 7) + 90, z=.7, loeft=.25 + l, skygge=.5, sx=sx, akse=20) if t > 47.6 else L
    else:
        A = jac_ting(np.zeros((H, W, 3), f32), t, t0=49.84); q = R0 * 1.10; M = f32([[440 / q, 0, 550 - CX * 440 / q], [0, 440 / q, 550 - CY * 440 / q]]); T = cv2.warpAffine(A, M, (1100, 1100)); al = np.clip((439 - np.hypot(*(np.mgrid[0:1100, 0:1100].astype(f32) - 550))) / 1.5 + .5, 0, 1)[..., None]; L = saet(L, np.dstack([T * al, al]).astype(f32), CX, y, SR * 1.06, sx=sx, akse=20, z=.12, loeft=lo)
    for t0, n, dx, dy, v in KAP:
        if t < t0 - .16: continue
        s, l = fald(t, t0, .16, 2.3); b = 1 + .035 * math.exp(-8 * (t % .5)); L = saet(L, rgba('kap_' + n, 1.1, 1.15), CX + dx, CY + dy, 143 * s * b, rot=v + 3 * math.sin(t * 3 + dx), z=.24, loeft=l)
    return L
# ---------------------------------------------------------------- 34 finalen: ringen om Treo
def fin_bund(t): return treo_bund(t)
def fin_ting(L, t, **k):
    if t < 54.70: return ring_ting(L, t, 53.60, **k)
    return treo_ting(L, t, tider=(55.02, 55.15, 55.28, 55.41), brus=d_(t, 55.35, 55.98), **k)

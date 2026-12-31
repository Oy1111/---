"""SPAR ES: coverets spillekort som hele verdenen. To ark papir, et sort oven på et hvidt, og alt, der krydser stregen, skifter farve.
    m = plan(540)                      masken for det sorte ark (1 = sort). plan(x, vinkel) = linjen gennem (x, 960)
    m = kryds(m, HOVED, 540, 1130, 560)  en form skåret ud: sort på hvidt, hvid på sort
    L = verden(m, t)                   de to ark under lampen, med skygge i kanten
    L = tryk(L, HAM, m, ...)           et foto trykt på arkene: det lyse bliver til hvidt papir, det mørke til sort papir
    L = skriv(L, T, m, t)              teksten: papir i den modsatte farve, og rødt, når det gælder
"""
import os, sys, math, json, functools, numpy as np, cv2, skia
SK = os.path.normpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', '..', '..')); sys.path[:0] = [SK + '/template/lys', SK + '/template/ting']
ROD = os.environ.get('LYS_ROD', os.getcwd()); os.environ.setdefault('LYS_ROD', ROD)
from lys import *
from lys import _tf
WD = ROD + '/w/'; N = 1656; TOTAL = 55.2
ROED = f32((.50, .030, .028)); GRAA = lambda I: cv2.cvtColor(I, cv2.COLOR_BGR2GRAY)
def blod(x): q = np.clip(x, 0., 1.); return q * q * (3 - 2 * q)                            # virker også på billeder
def hop(t, k=1., fald=7.): return k * math.exp(-fald * ((t % .6)))                       # slaget: 0,6 s
def mk(t, *P):
    """bløde nøgletal: (tid, værdi) med blød overgang"""
    if t <= P[0][0]: return P[0][1]
    for (a, u), (b, v) in zip(P, P[1:]):
        if t < b: return mix(u, v, blod((t - a) / (b - a)))
    return P[-1][1]
def fjeder(t, t0, d=.30, over=.12):
    """0 -> 1 med et lille overskud"""
    k = (t - t0) / d
    return 0. if k <= 0 else 1 - math.exp(-5.5 * k) * math.cos(7.5 * k) * (1 + 0 * over) if k < 3 else 1.
def smaek(t, t0, d=.12): k = kl((t - t0) / d); return ud(k)                              # hurtigt ind og stille
# ------------------------------------------------------------ papiret
@functools.lru_cache(1)
def _papir():
    R = {}
    for n, mid in (('hvid', .70), ('sort', .0165)):
        I = lin(cv2.imread(WD + n + '.png', 0)); lav = bloed(I, 90); I = I / (lav * .8 + lav.mean() * .2); I = I / I.mean() * mid; q = np.log(np.maximum(cv2.GaussianBlur(I, (0, 0), .8), 1e-4)); gx, gy = cv2.Sobel(q, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(q, cv2.CV_32F, 0, 1) / 8
        k = .9 / (np.abs(gx).mean() * 6); y0, x0 = 60, 70; s = np.s_[y0:y0 + H, x0:x0 + W]; R[n] = (I[s].copy(), np.clip(gx[s] * k, -.5, .5), np.clip(gy[s] * k, -.5, .5))
    return R
HV, SO = (_papir()[n][0] for n in ('hvid', 'sort'))
def ark_lys(t, x=250., y=300., r=1500., styrke=1.30, bund=.34):
    """lampens lys på papiret (bredt fald), regnet lille og gjort stort. Lampen svajer ganske lidt og er tilbage efter filmen"""
    p = 2 * math.pi / TOTAL; x += 60 * math.sin(p * 9 * t); y += 40 * math.sin(p * 13 * t + 1); X, Y = gitter(W // 8, H // 8); d2 = ((X * 8 - x) ** 2 + (Y * 8 - y) ** 2) / r ** 2; return cv2.resize(bund + (styrke - bund) / (1 + d2 * 1.15) ** 1.15, (W, H), interpolation=cv2.INTER_LINEAR)
def skub(a, dx, dy): return cv2.warpAffine(a, f32([[1, 0, dx], [0, 1, dy]]), (a.shape[1], a.shape[0]), borderMode=cv2.BORDER_REPLICATE)
def kast(a, h=1., st=.62):
    """skyggen af et ark i højden h: en smal og en blød. Giver det lys, der er tilbage"""
    q = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA); u = skub(q, 1.6 * h, 2.2 * h); v = skub(q, 5 * h, 7 * h); s = 1 - st * .62 * cv2.GaussianBlur(u, (0, 0), 1.3 * h + .4) - st * .45 * cv2.GaussianBlur(v, (0, 0), 6.5 * h); return cv2.resize(np.clip(s, .05, 1), (W, H), interpolation=cv2.INTER_LINEAR)
def verden(m, t, h=1., under=None, lys=None):
    """under = (H, W, 3): det, der ligger mellem arkene (på det hvide, under det sorte)"""
    P = _papir(); Q = ark_lys(t) if lys is None else lys; lx, ly = .95, .75; bh = HV * (1 - .55 * (P['hvid'][1] * lx + P['hvid'][2] * ly)); bs = SO * (1 + 1.5 * (P['sort'][1] * lx + P['sort'][2] * ly)); s = kast(m, h)
    B = (bh * s)[..., None] * f32((1., .985, .955)) if under is None else under * s[..., None]
    k = np.clip(m - skub(m, 1.4, 1.6), 0, 1) * .16                                        # arkets lyse kant mod lampen
    m_ = m[..., None]; L = B * (1 - m_) + (bs + k)[..., None] * f32((1., .99, .98)) * m_; return L * Q[..., None]
# ------------------------------------------------------------ former i skia
def _flade(): S_ = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kAlpha_8_ColorType, skia.kPremul_AlphaType)); S_.getCanvas().clear(0); return S_
def tal(S_): return np.frombuffer(S_.makeImageSnapshot().tobytes(), np.uint8).reshape(H, -1)[:, :W].astype(f32) / 255
XOR = lambda a=1.: skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, a), BlendMode=skia.BlendMode.kXor)
FYLD = lambda a=1.: skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, a))
def _sti(fil, midt=None, glat=9):
    a = cv2.imread(WD + fil, 0); K, hi = cv2.findContours((a > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); h, w = a.shape; x0 = w / 2 if midt is None else midt; p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for k in K:
        if len(k) < 60: continue
        q = k[:, 0].astype(f32); q = np.stack([np.convolve(np.r_[q[-glat:, i], q[:, i], q[:glat, i]], np.ones(2 * glat + 1) / (2 * glat + 1), 'same')[glat:-glat] for i in (0, 1)], 1)[::4]; q = (q - (x0, h / 2)) / h; p.addPoly([skia.Point(float(x), float(y)) for x, y in q], True)
    return p
HOVED = _sti('hoved.png', int(open(WD + 'hoved.txt').read().split()[0])); SPAR = _sti('spar.png')
def _hjerte():
    p = skia.Path(); p.moveTo(0, .48); p.cubicTo(-.12, .30, -.52, .08, -.50, -.20); p.cubicTo(-.48, -.50, -.10, -.54, 0, -.24); p.cubicTo(.10, -.54, .48, -.50, .50, -.20); p.cubicTo(.52, .08, .12, .30, 0, .48); p.close(); return p
HJERTE = _hjerte(); RUDER = skia.Path(); RUDER.addPoly([skia.Point(*q) for q in ((0, -.5), (.38, 0), (0, .5), (-.38, 0))], True)
def _kloever():
    p = skia.Path(); [p.addCircle(x, y, .225) for x, y in ((0, -.26), (-.25, .06), (.25, .06))]; p.addRect(skia.Rect.MakeLTRB(-.12, -.2, .12, .15)); q = skia.Path(); q.moveTo(-.05, 0); q.cubicTo(-.05, .25, -.12, .42, -.2, .48); q.lineTo(.2, .48); q.cubicTo(.12, .42, .05, .25, .05, 0); q.close(); p.addPath(q); return p
KLOEVER = _kloever()
def lagt(p, x, y, h, rot=0., sx=1., sy=1.):
    M = skia.Matrix(); M.setTranslate(float(x), float(y)); M.preRotate(float(rot)); M.preScale(float(h * sx), float(h * sy)); q = skia.Path(p); q.transform(M); return q
class Mask:
    """det sorte ark. Tegn med x() = skift mellem sort og hvid, + () = læg sort på"""
    def __init__(s): s.S = _flade(); s.c = s.S.getCanvas()
    def plan(s, x=540., vinkel=0., y=960.):
        c = s.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(vinkel)); c.drawRect(skia.Rect.MakeLTRB(0, -4000, 4000, 4000), FYLD()); c.restore(); return s
    def x(s, p, x=0., y=0., h=1., **k): s.c.drawPath(lagt(p, x, y, h, **k), XOR()); return s
    def tal(s): return tal(s.S)
@functools.lru_cache(512)
def ordsti(o, font='anton'):
    """ordet som form: højde 1 = skriftstørrelsen, midt på x, grundlinjen i 0. Giver (sti, bredde)"""
    f = skia.Font(_tf(font), 200); f.setSubpixel(True); g = f.textToGlyphs(o); b = f.getWidths(g); p = skia.Path(); x = 0.
    for q, w in zip(g, b):
        s = f.getPath(q)
        if s is not None: M = skia.Matrix(); M.setTranslate(x, 0); s = skia.Path(s); s.transform(M); p.addPath(s)
        x += w
    M = skia.Matrix(); M.setScale(1 / 200, 1 / 200); M.preTranslate(-x / 2, 0); p.transform(M); return p, x / 200
# ------------------------------------------------------------ teksten
class Ord:
    def __init__(s, o, t, x, y, st, til, roed=False, ind='smaek'): s.o, s.t, s.x, s.y, s.st, s.til, s.roed, s.ind = o, t, x, y, st, til, roed, ind
def blok(rk, tider, til, y=300., luft=26, x=540., maxb=905.):
    """rk = [(tekst, størrelse, {ekstra})]. Ord med * foran er røde. Tiderne tages i rækkefølge. Giver en liste af Ord"""
    U = []; i = 0
    for n, r in enumerate(rk):
        s, st = r[0], r[1]; k = r[2] if len(r) > 2 else {}; O = s.split(); B = [ordsti(o.lstrip('*'))[1] for o in O]; me = .24; b = sum(B) + me * (len(O) - 1); st = min(st, maxb / b); y += (luft if n else 0) + (.20 * st if n and any(c in 'ÅÁÉÍÓÚ' for c in s) else 0) + KAP * st; xx = k.get('x', x) - b * st / 2
        for o, w in zip(O, B): U.append(Ord(o.lstrip('*'), tider[i], xx + w * st / 2, y, st, k.get('til', til), o[0] == '*', k.get('ind', 'smaek' if st >= 170 else 'op'))); xx += (w + me) * st; i += 1
    assert i == len(tider), (rk, i, len(tider)); return U
def tekstlag(U, t):
    """to masker: den, der skifter farve, og den røde"""
    a, r = None, None
    for q in U:
        if t < q.t - .045 or t > q.til + .10: continue
        k = kl((t - q.t + .045) / .10); e = kl((t - q.til) / .10); sx = sy = 1.; dy = 0.
        if q.ind == 'smaek': sx = sy = 1 + .30 * (1 - ud(k)) ** 1.5; al = min(1., k * 2.5)
        else: sy = ud(k); al = 1.; dy = -.42 * q.st * (1 - sy)                                # vippes op som et kort
        if e > 0: sy *= max(0., 1 - e * e * 1.05); dy -= .42 * q.st * (1 - sy) if q.ind != 'x' else 0
        if sy < .02: continue
        p = lagt(ordsti(q.o)[0], q.x, q.y + dy, q.st, sx=sx, sy=sy)
        if q.roed: r = r or _flade(); r.getCanvas().drawPath(p, FYLD(al))
        else: a = a or _flade(); a.getCanvas().drawPath(p, FYLD(al))
    return (tal(a) if a else None), (tal(r) if r else None)
def paa(L, a, farve, Q, h=.55):
    """et stykke papir (maske a) i en farve oven på L, med skygge"""
    s = kast(a, h, .8); L = L * s[..., None]; k = np.clip(a - skub(a, 1.2, 1.4), 0, 1) * .10; return L * (1 - a[..., None]) + ((farve if farve.ndim == 3 else farve[..., None]) + k[..., None]) * Q[..., None] * a[..., None]
def skriv(L, U, m, t, Q=None):
    a, r = tekstlag(U, t)
    if a is None and r is None: return L
    Q = np.maximum(ark_lys(t), .80) if Q is None else Q
    if a is not None: L = paa(L, a, (HV * m + SO * .8 * (1 - m)) * 1.02, Q)
    if r is not None: L = paa(L, r, (HV / HV.mean())[..., None] * ROED, Q)
    return L
# ------------------------------------------------------------ fotos
class Foto:
    """gråt eller farvet foto med maske. g = 0-1 lineært, a = maske"""
    def __init__(s, fil, g=None, a=None, kurve=(0., 1., 1.), farve=False, alfa=True):
        if g is None:
            I = cv2.imread(fil, -1); I = cv2.cvtColor(I, cv2.COLOR_GRAY2BGR) if I.ndim == 2 else I; a = I[..., 3].astype(f32) / 255 if I.shape[2] == 4 and alfa else np.ones(I.shape[:2], f32) if a is None else a; s.f = lin(I[..., :3])[..., ::-1].copy(); q = I[..., :3].astype(f32) @ f32((.114, .587, .299)) / 255
        else: q = g; s.f = None
        lo, hi, gam = kurve; q = np.clip((q - lo) / (hi - lo), 0, 1) ** gam; s.g = np.power(q, 2.2).astype(f32); s.a = a.astype(f32); s.h, s.w = s.g.shape
def paasaet(F, x, y, s, rot=0., ax=.5, ay=.5, sx=1., sy=1.):
    """matrix: fotoets punkt (ax, ay) lægges i (x, y) med størrelsen s (px pr. fotopixel)"""
    c, n = math.cos(math.radians(rot)) * s, math.sin(math.radians(rot)) * s; A = f32([[c * sx, -n * sy, 0], [n * sx, c * sy, 0]]); A[:, 2] = f32((x, y)) - A[:, :2] @ f32((F.w * ax, F.h * ay)); return A
def _ram(I, M, kant=0):
    fl = cv2.INTER_AREA if False else cv2.INTER_LINEAR; z = math.sqrt(abs(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]))
    if z < .6: k = max(z * 1.2, .05); I = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); M = M.copy(); M[:, :2] /= k
    return cv2.warpAffine(I, M, (W, H), flags=fl, borderMode=cv2.BORDER_CONSTANT, borderValue=kant)
def tryk(L, F, m, M, t, lh=1.25, ls=.80, skygge=.0, h=1.4, a=1., klip=None, farve=None, Q=None, sort=.004):
    """fotoet trykt på papiret. På det hvide ark er lyst = bart papir, på det sorte er mørkt = bart papir. farve = funktion grå -> rgb (guld). klip = maske, der skærer"""
    Q = ark_lys(t) if Q is None else Q; A = _ram(F.a, M) * a; A = A * klip if klip is not None else A; g = _ram(F.g, M)
    if skygge > 0: L = L * (1 - skygge * (1 - kast(A, h, .9)))[..., None]
    if farve is None: hv = HV * np.clip(g * lh + .012, 0, 1.0); so = SO * .55 + sort + g * ls; v = (hv * (1 - m) + so * m)[..., None] * f32((1., .988, .965))
    else: v = farve(g) * (HV / HV.mean())[..., None]
    A = A[..., None]; return L * (1 - A) + v * Q[..., None] * A
_GX = f32((0, .06, .22, .5, .8, 1.)); _GF = f32(((.012, .005, .001), (.10, .040, .008), (.42, .20, .040), (.86, .50, .13), (1.25, .92, .42), (1.7, 1.5, 1.05)))
def guld(g): return np.stack([np.interp(g, _GX, _GF[:, i]) for i in range(3)], -1).astype(f32)
def platin(g): q = np.stack([np.interp(g, _GX, _GF[:, i] * 0 + f32((.012, .07, .27, .62, 1.05, 1.6)) * w) for i, w in enumerate((.95, 1., 1.05))], -1); return q.astype(f32)
@functools.lru_cache(8)
def _polar(n):
    X, Y = gitter(n, n); X = (X - n / 2) / (n / 2); Y = (Y - n / 2) / (n / 2); return np.hypot(X, Y), np.arctan2(Y, X)
@functools.lru_cache(8)
def _riller(n):
    r, _ = _polar(n); rg = np.random.default_rng(4); q = cv2.GaussianBlur(rg.random((1, 900)).astype(f32), (0, 0), .8)[0]; q = (q - q.mean()) / q.std(); R = np.interp(r, np.linspace(0, 1, 900), q); mel = np.zeros_like(r)
    for z in (.52, .64, .755, .87): mel = np.maximum(mel, np.exp(-((r - z) / .0035) ** 2))
    return R.astype(f32), mel.astype(f32)
@functools.lru_cache(4)
def _maerke(n, tekst1='JAMAIKA', tekst2='BANDOLERO'):
    """etiketten midt på pladen: coveret i lille, halvt hvidt og halvt sort, med spar og tekst"""
    S_ = skia.Surface(n, n); c = S_.getCanvas(); c.clear(0); r = n / 2; c.save(); p = skia.Path(); p.addCircle(r, r, r - 1); c.clipPath(p, True); c.drawColor(0xFFE9E7E1); c.drawRect(skia.Rect.MakeLTRB(r, 0, n, n), skia.Paint(Color=0xFF161616)); X = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, BlendMode=skia.BlendMode.kDifference); c.drawPath(lagt(SPAR, r, r * .62, n * .26), X)
    for s, y, st in ((tekst1, 1.50, .15), (tekst2, 1.70, .10)): q, b = ordsti(s); c.drawPath(lagt(q, r, r * y, n * st), X)
    c.restore(); c.drawCircle(r, r, n * .035, skia.Paint(AntiAlias=True, Color=0xFF050505)); q = S_.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; return np.power(q[..., :3], 2.2), q[..., 3]
def skive(n, mat=guld, rot=0., lv=-55.):
    """en guld- eller platinplade på n px set forfra: (rgb, maske). rot = hvor langt den har drejet, lv = lampens retning"""
    r, v = _polar(n); R, mel = _riller(n); a = np.clip((1 - r) * n / 2 + .5, 0, 1); d = v - math.radians(lv); g = np.abs(np.cos(d)) ** 14 * .95 + np.abs(np.cos(d + .55)) ** 40 * .5 + np.abs(np.cos(d * 1. - 1.1)) ** 26 * .30; lab = r < .335; vv = v - math.radians(rot)
    q = (.17 + .60 * g) * (1 + .20 * R) * (1 - .55 * mel) + .03 * np.cos(vv * 3 + r * 9) * g; q = np.where(r > .965, .30 + .75 * np.abs(np.cos(d)) ** 5, q); q = np.where((r > .335) & (r < .39), .22 + .55 * np.abs(np.cos(d)) ** 6, q); I = mat(np.clip(q, 0, 1)); k = int(n * .335) * 2; E, ea = _maerke(480); M = cv2.getRotationMatrix2D((240, 240), -rot, k / 480); M[:, 2] += n / 2 - 240; e = cv2.warpAffine(E, M, (n, n), flags=cv2.INTER_AREA if k < 480 else cv2.INTER_LINEAR); ea = cv2.warpAffine(ea, M, (n, n)); ea = ea[..., None]; return I * (1 - ea) + e * (.8 + .35 * g[..., None]) * ea, a
def ind(L, I, a, x, y, m=None, skygge=.6, h=1.4, klip=None, Q=None, t=0.):
    """et lille farvebillede (I, a) med midten i (x, y) oven på L. klip = maske i hele billedet"""
    hh, ww = a.shape; x0, y0 = int(round(x - ww / 2)), int(round(y - hh / 2)); A = np.zeros((H, W), f32); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + ww), min(H, y0 + hh)
    if X1 <= X0 or Y1 <= Y0: return L
    A[Y0:Y1, X0:X1] = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; A = A * klip if klip is not None else A; Q = ark_lys(t) if Q is None else Q
    if skygge > 0: L = L * (1 - skygge * (1 - kast(A, h, .95)))[..., None]
    q = A[Y0:Y1, X0:X1, None]; L[Y0:Y1, X0:X1] = L[Y0:Y1, X0:X1] * (1 - q) + I[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] * Q[Y0:Y1, X0:X1, None] * q; return L
# ------------------------------------------------------------ hjørnerne
def hjoerner(L, m, t, rang='A', kul='spar', k=1., Q=None):
    """rangen i rødt og kuløren i hvert hjørne som på coveret. k = 0-1 vending"""
    sx = abs(math.cos(math.pi * (1 - k))) if k < 1 else 1.
    if sx < .03: return L
    a, r = _flade(), _flade(); KU = dict(spar=SPAR, hjerte=HJERTE, ruder=RUDER, kloever=KLOEVER)[kul]; roed = kul in ('hjerte', 'ruder')
    for c, b in ((r, 0), (a, 1)):
        for v in (0, 180):
            q = c.getCanvas(); q.save(); q.translate(540, 960); q.rotate(v); q.translate(-540, -960)
            if b == 0: p, br = ordsti(rang); q.drawPath(lagt(p, 92, 216, 108 if len(rang) < 2 else 98, sx=sx * .86), FYLD())
            (q.drawPath(lagt(KU, 92, 280, 84, sx=sx), FYLD()) if b == (0 if roed else 1) else None); q.restore()
    Q = np.maximum(ark_lys(t), .7) if Q is None else Q; A = tal(a)
    if not roed: L = L * (1 - A[..., None]) + ((HV * m + SO * (1 - m)) * Q * A)[..., None]
    R = tal(r)[..., None]; return L * (1 - R) + (HV / HV.mean())[..., None] * ROED * Q[..., None] * R
def zoom(L, z=1., cx=540., cy=960., rot=0., dx=0., dy=0.):
    if abs(z - 1) < 1e-4 and not rot and abs(dx) + abs(dy) < .02: return L
    M = cv2.getRotationMatrix2D((cx, cy), rot, z); M[:, 2] += (dx, dy); return cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def dreje(L, v0, v1, n=9, cx=540., cy=960., z=1.):
    """drejeslør: billedet fra vinkel v0 til v1"""
    if abs(v1 - v0) < .4: return zoom(L, z, cx, cy, v1)
    n = max(3, min(n, int(abs(v1 - v0) / 1.2) + 2)); O = 0
    for i in range(n): O = O + zoom(L, z, cx, cy, mix(v0, v1, (i + .5) / n))
    return O / n
KAM = dict(eks=1.18, gloed=.07, graense=.95, korn=.050, vig=.42, sort=.010)
def faerdig(L, t, **k): return fremkald(L, t, **{**KAM, **k})

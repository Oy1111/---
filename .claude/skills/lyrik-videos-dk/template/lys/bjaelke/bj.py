"""BJAELKEN: coverets sorte bjaelke er hovedpersonen. Alt er klippet i papir under en blitz (motoren papir.py).
    Portraet('hun')     et ansigt klippet i 7 lag papir (moerkt i bunden, lyst oeverst)
    Foto / Film         TopGunn som trykt raster med hvid klippekant, foto eller levende klip
    Form(...)           bjaelken: en polygon, der boejer sig om til den naeste (morf), med sort forside og roed bagside"""
import os, sys
S = os.environ.get('S', os.getcwd() + '/..'); K = os.environ.get('LYRIK') or os.path.abspath(os.path.dirname(os.path.realpath(__file__)) + '/../../..')          # S = arbejdsmappen med b/ og lyd/, K = skillets mappe
os.environ.setdefault('LYS_ROD', S + '/b'); os.environ.setdefault('SK', K + '/template'); sys.path.insert(0, K + '/template/lys/papir')
from papir import *
from papir import _hp, _papirpen, _maling
import glob, json
BEAT = .4316; T0 = 12.965; N = 1657; TOT = N / 30.
NAT, BLAA, BLAA2, BLAA3, SAND, ROED, ROED2, GULD = (22, 41, 57), (52, 82, 103), (80, 113, 135), (128, 158, 174), (171, 160, 147), (186, 36, 40), (138, 22, 30), (214, 170, 92)
SO = (14, 15, 17)                                   # bjaelkens sorte: kun den er helt sort
def takt(t): n = math.floor((t - .00) / BEAT + 1e-6); return t - n * BEAT, n
def puls(t, f=9.): return math.exp(-f * takt(t)[0])
def toer(t): return math.floor(t * 15 + 1e-6) / 15
def fj(k, sv=2.0, br=5.): return 0. if k <= 0 else 1 - math.exp(-br * k) * math.cos(2 * math.pi * sv * k)
def sv(t, a=1., f=1., p=0.): return a * math.sin(2 * math.pi * f * t + p)
# ---------------------------------------------------------------- stier af billeder
def konturer(m, eps=2.2, mindst=90):
    K_, _ = cv2.findContours((m > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); U = []
    for k in K_:
        if cv2.contourArea(k) < mindst: continue
        k = cv2.approxPolyDP(k, eps, True)[:, 0]
        if len(k) >= 3: U.append(k.tolist())
    return U
def sti_af(U, s=1., dx=0., dy=0.):
    q = skia.Path(); q.setFillType(skia.PathFillType.kEvenOdd)
    for k in U: q.addPoly([skia.Point((x + dx) * s, (y + dy) * s) for x, y in k], True)
    return q
def stier(m, eps=2.2, mindst=90, s=1., dx=0., dy=0.):
    """maske (uint8) -> en sti med huller, klippet med faa lige snit"""
    return sti_af(konturer(m, eps, mindst), s, dx, dy)
def skub(p, x=0., y=0., sx=1., sy=None, rot=0.):
    M = skia.Matrix(); M.setScale(sx, sy if sy is not None else sx); M.postRotate(rot); M.postTranslate(x, y); q = skia.Path(); p.transform(M, q); return q
class Portraet:
    """et ansigt i lag: hvert lag er et stykke papir oven paa det forrige. Midt mellem oejnene ligger i (0, 0), afstanden mellem oejnene er 1"""
    def __init__(s, navn): d = json.load(open(f'{S}/b/port/{navn}.json')); s.L = [(sti_af(a, d['s'], d['dx'], d['dy']), tuple(f), h) for a, f, h in d['lag']]
    def tegn(s, T, x, y, st, h=60, rot=0., dz=9, tyk=3.2, lys=1., fra=0, op=9.):
        """st = px mellem oejnene. op = sekunder siden portraettet poppede op (lagene kommer et ad gangen)"""
        T.save(); T.flyt(x, y); T.drej(rot); T.stor(st)
        for i, (q, f, g) in enumerate(s.L):
            if i < fra: continue
            k = op - .035 * i
            if k <= 0: continue
            T.save()
            if k < .2: z = mix(1.10, 1, ud(k / .2)); T.stor(z)
            _lagklip(T, q, f, h + g * dz, tyk / st, lys); T.restore()
        T.restore()
def _lagklip(T, p, f, h, ty, lys=1.):
    """som T.klip, men tykkelsen er i den lokale maalestok"""
    f = ton(f, lys); m = _maling(ton(f, .62)); hp = _hp(h + T.dh)
    for c, u in ((T.a, m), (T.z, hp)): c.save(); c.translate(.62 * ty, ty); c.drawPath(p, u); c.restore()
    T.a.drawPath(p, _maling(f)); T.x.drawPath(p, _papirpen()); T.z.drawPath(p, hp); T.e.drawPath(p, _hp(0))
# ---------------------------------------------------------------- foto med raster og hvid klippekant
@functools.lru_cache(64)
def _foto(f):
    q = cv2.imread(f, -1); return skia.Image.fromarray(np.ascontiguousarray(cv2.cvtColor(q, cv2.COLOR_BGRA2RGBA)), colorType=skia.kRGBA_8888_ColorType)
@functools.lru_cache(64)
def _fotohz(f): q = cv2.imread(f, -1)[..., 3]; return skia.Image.fromarray(np.ascontiguousarray(np.dstack([np.full_like(q, 255)] * 3 + [q])), colorType=skia.kRGBA_8888_ColorType)
_SM = skia.SamplingOptions(skia.CubicResampler.Mitchell())
def foto(T, f, x, y, s, h=120, rot=0., tyk=6, sx=1.):
    """trykt foto klippet ud: (x, y) = billedets anker (midt mellem oejnene), s = skala. Kanten er allerede i filen"""
    a = json.load(open(f[:-4] + '.json')) if os.path.exists(f[:-4] + '.json') else None; im, hz = _foto(f), _fotohz(f); ax, ay = a[:2] if a else (im.width() / 2, im.height() / 2); T.save(); T.flyt(x, y); T.drej(rot); T.stor(s * sx, s); T.flyt(-ax, -ay); R = skia.Rect.MakeWH(im.width(), im.height())
    hh = (h + T.dh) / 255; fl = lambda v: skia.Paint(AntiAlias=True, ColorFilter=skia.ColorFilters.Blend(skia.Color(*[int(255 * q) for q in v]), skia.BlendMode.kSrcIn)); u = tyk / s
    for i in (2, 1): T.a.save(); T.a.translate(.62 * u * i / 2, u * i / 2); T.a.drawImageRect(hz, R, _SM, fl((.50, .48, .46))); T.a.restore(); T.z.save(); T.z.translate(.62 * u * i / 2, u * i / 2); T.z.drawImageRect(hz, R, _SM, fl((hh,) * 3)); T.z.restore()
    T.a.drawImageRect(im, R, _SM); T.x.drawImageRect(hz, R, _SM, fl((.9,) * 3)); T.z.drawImageRect(hz, R, _SM, fl((hh,) * 3)); T.e.drawImageRect(hz, R, _SM, fl((0, 0, 0))); T.restore()
FILM = {n: sorted(glob.glob(f'{S}/b/tryk/{n}[0-9][0-9].png')) for n in 'abc'}
FILM['a'] = FILM['a'][:5]                      # kun dem, hvor hele kasketten er med i billedet
def film(T, n, t, x, y, s, **k):
    """levende klip af ham selv, trykt billede for billede, 12 i sekundet, frem og tilbage"""
    F = FILM[n]; i = int(t * 12) % (2 * len(F) - 2); i = i if i < len(F) else 2 * len(F) - 2 - i; foto(T, F[i], x, y, s, **k)
# ---------------------------------------------------------------- bjaelken
def pol(p, n=200):
    """polygon -> n punkter jaevnt paa kanten, begyndende oeverst til venstre, med uret"""
    p = np.asarray(p, float); a = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
    if a < 0: p = p[::-1]
    q = np.vstack([p, p[:1]]); d = np.hypot(*np.diff(q, axis=0).T); c = np.r_[0, np.cumsum(d)]; u = np.linspace(0, c[-1], n, endpoint=False); r = np.stack([np.interp(u, c, q[:, 0]), np.interp(u, c, q[:, 1])], 1)
    # de skarpe hjoerner skal med
    for v in p: r[np.argmin(np.hypot(*(r - v).T))] = v
    c0 = (p.min(0) + p.max(0)) / 2; return np.roll(r, -int(np.argmin((r - c0) @ np.array([1., .9]))), 0)
def bjaelke(x, y, b, h, rot=0., sk=3, seed=1):
    r = np.random.default_rng(seed).uniform(-sk, sk, (4, 2)); a = math.radians(rot); q = np.array([(-b / 2, -h / 2), (b / 2, -h / 2), (b / 2, h / 2), (-b / 2, h / 2)]) + r; return q @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + (x, y)
def morf(A, B, k, loeft=.0, drej=0.):
    """bjaelken bliver til noget andet: A og B er polygoner. k 0-1. drej = grader undervejs"""
    if len(A) == len(B) == 4:                       # bjaelke til bjaelke: drej og straek, aldrig en skaev rude undervejs
        a, b = np.asarray(A, float), np.asarray(B, float); ca, cb = a.mean(0), b.mean(0); e = blod(k); R = lambda g: np.array([[math.cos(g), math.sin(g)], [-math.sin(g), math.cos(g)]]); nz = lambda q: q / np.abs(q).max(0)
        _, j, th = min((np.sum((nz(a - ca) - nz(np.roll(b - cb, j, 0) @ R(-th))) ** 2) + (.01 * abs(th)) + (4 if (np.ptp(a[:, 0]) > np.ptp(a[:, 1])) != (np.ptp((b @ R(-th))[:, 0]) > np.ptp((b @ R(-th))[:, 1])) else 0), j, th) for j in range(4) for th in (0., math.pi / 2, -math.pi / 2))
        bb = np.roll(b - cb, j, 0) @ R(-th); p = ((a - ca) * (1 - e) + bb * e) * (1 + loeft * math.sin(math.pi * k)); return p @ R(th * e + math.radians(drej * math.sin(math.pi * k))) + ca * (1 - e) + cb * e
    a, b = pol(A), pol(B); d = [np.sum((a - a.mean(0) - np.roll(b - b.mean(0), i, 0)) ** 2) for i in range(0, 200, 4)]; b = np.roll(b, 4 * int(np.argmin(d)), 0); e = blod(k); p = a * (1 - e) + b * e
    if drej or loeft: m = p.mean(0); v = math.radians(drej * math.sin(math.pi * k)); R = np.array([[math.cos(v), math.sin(v)], [-math.sin(v), math.cos(v)]]); p = (p - m) @ R * (1 + loeft * math.sin(math.pi * k)) + m
    return p
def P_(p): return sti(*[tuple(map(float, q)) for q in p])
def sort(T, p, h=215, tyk=6, f=SO, kant=None):
    """sort papir: en lys kant oeverst, saa det kan ses, at det er papir"""
    p = p if isinstance(p, skia.Path) else P_(p); T.klip(p, f, h, tyk, kant=kant or .30)
    T.a.save(); T.a.clipPath(p, skia.ClipOp.kIntersect, True); T.a.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(92, 92, 96, 130), Style=skia.Paint.kStroke_Style, StrokeWidth=3)); T.a.restore()
def flip(T, x, y, k, tegn, rot=0.):
    """et stykke papir vender sig om sin egen akse: tegn(bagside) bliver kaldt med True, naar bagsiden ses. k i halve omgange"""
    c = math.cos(math.pi * k); T.save(); T.flyt(x, y); T.drej(rot); T.stor(1, c if abs(c) > .03 else .03); T.flyt(0, 0); tegn(c < 0); T.restore()
# ---------------------------------------------------------------- titlen med coverets egne bogstaver
def _titel():
    z = cv2.imread(S + '/b/p_titel.png', 0); z = cv2.resize(z, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); n, L, St, _ = cv2.connectedComponentsWithStats((z > 127).astype(np.uint8)); R = []
    for i in range(1, n):
        if St[i, 4] > 9000: R.append((St[i, 0], stier(((L == i) * 255).astype(np.uint8), 2.0, 60, .5)))
    return [q for _, q in sorted(R, key=lambda a: a[0])]
_TI = None
def dejlig(T, t, t0, x=540, y=400, b=900, f=CREME, h=215, til=None, rot=0., tyk=7):
    """DEJLIG i coverets maling, klippet ud: delene smaekker paa en efter en. Coverets ord gaar fra x 103 til 931 og y 322 til 657"""
    global _TI
    if _TI is None: _TI = _titel()
    s = b / 828
    for i, q in enumerate(_TI):
        k = (t - t0 - .035 * i + .06) / .13
        if k <= 0: continue
        r = np.random.default_rng(i); T.save(); T.flyt(x, y); T.drej(rot); e = ud(k)
        if til is not None and t > til + .03 * i: u = t - til - .03 * i; T.flyt(r.uniform(-1, 1) * 300 * u, 2900 * u * u - 300 * u); T.drej(r.uniform(-200, 200) * u)
        else: p, n = takt(t); T.drej(.9 * (-1) ** (i + n) * (1 - 2 * math.exp(-16 * p)) * kl(k - 1))
        T.stor(s * (1 + .55 * (1 - e))); T.flyt(-517, -490); T.klip(q, ton(f, (1, .975, 1.02, .985, 1)[i % 5]), h + (250 - h) * (1 - e), tyk / s); T.restore()
# ---------------------------------------------------------------- tekst: smaa ord foerst, saa noegleordet
def smaat(T, O, y, t, st=104, x=540, f=CREME, til=None, h=205, maks=900):
    """O = [(ord, tid)]: lille linje, et klippet ord ad gangen"""
    B = [sum(bogstav(c, 400)[1] for c in o) / 400 + .012 * (len(o) - 1) for o, _ in O]; g = .24; b = sum(B) + g * (len(O) - 1); st = min(st, maks / b); X = x - b * st / 2
    for (o, a), bb in zip(O, B): T.ord(o, X + bb * st / 2, y, st, t, a, f, h, 9999, til=til, tyk=4, skaev=1.8); X += (bb + g) * st
def stort(T, o, y, t, t0, st=330, x=540, f=CREME, til=None, ind='fald', maks=900, h=215, **k): T.ord(o, x, y, st, t, t0, f, h, maks, ind, til=til, tyk=8, **k)
def censur(T, x, y, b, h, t, t0, rot=-2., til=None, seed=3):
    """bjaelken smaekker ned over et frækt ord"""
    k = (t - t0 + .05) / .12
    if k <= 0: return
    T.save(); T.flyt(x, y)
    if til is not None and t > til: u = t - til; T.flyt(140 * u, 2800 * u * u - 260 * u); T.drej(170 * u)
    e = ud(k); T.stor(1 + .7 * (1 - e)); T.drej(rot + 10 * (1 - e)); sort(T, bjaelke(0, 0, b, h, 0, 4, seed), 232, 8); T.restore()
# ---------------------------------------------------------------- vaeggen: coverets raa beton klippet i store ark med kabler
@functools.lru_cache(8)
def _ark(seed):
    r = np.random.default_rng(seed); U = []; x = -60
    while x < W + 60:
        b = r.uniform(430, 700); y = -60
        while y < H + 60: hh = r.uniform(620, 1050); U.append((kasse(x, y, b + 26, hh + 26, 9, int(r.integers(1e6))), r.uniform(.972, 1.028), int(r.uniform(4, 11)))); y += hh
        x += b
    r.shuffle(U); return U
def vaeg(T, f=BLAA, seed=1, h=0):
    T.klip(kasse(-60, -60, W + 120, H + 120), f, h, 0)
    for q, k, z in _ark(seed): T.klip(q, ton(f, k), h + z, 3, kant=.72)
def kabler(T, t, h=40, f=(16, 24, 32), y=0.):
    for i, (a, b, c, w) in enumerate(((70, 210, 120, 15), (150, 90, 250, 11), (30, 150, 60, 20))):
        s = 6 * math.sin(1.3 * toer(t) + i); P = [(-80, a + y)] + [(x, a + y + (b - a) * x / 1080 + (c + s) * math.sin(math.pi * x / 1080)) for x in range(0, 1081, 90)] + [(1160, b + y)]; P = P + [(x, v + w) for x, v in reversed(P)]; T.klip(sti(*P), f, h + 8 * i, 4)
def snor(T, a, b, w=7, h=70, f=(16, 24, 32)): T.klip(lem(a, b, w, w), f, h, 3)
def blitzlys(T, t, glimt=0., **k):
    d = dict(lampe=(430, 560), farve=(1.0, .975, .93), rum=(.155, .185, .225), styrke=1.16 + .9 * glimt, pulje=.62, moerk=.80); d.update(k); return lys(T, **d)

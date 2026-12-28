"""PLAENEN: hvert straa har sin egen farve, maling, tryk og lys. Alt regnes i lineaert lys.
    f = Felt(); f.tone = ...; f.creme = ...; f.ned_a = ...      felter i laerredets pixels (CW x CH = skaermen + MX/MY i kanten)
    I = plaen(f, sol(t), ting=[...], kam=(x, y, zoom, rot))     -> billede 1080x1920, lineaert
tone: .25 = groen plaene, 0 = moerkegroen, 1 = vissent straa. Saadan groer et foto frem i graesset."""
import os, sys, math, functools, numpy as np, cv2, skia
cv2.setNumThreads(1)
HER = os.path.dirname(os.path.abspath(__file__)); SK = os.environ.get('SKILL', '/home/user/---/.claude/skills/lyrik-videos-dk'); ROD = os.environ.get('ROD', HER)
os.environ.setdefault('LYS_ROD', ROD); sys.path[:0] = [os.path.join(SK, 'template/lys'), os.path.join(SK, 'template/ting')]
f32 = np.float32; W, H, FPS = 1080, 1920, 30; MX, MY = 44, 60; CW, CH = W + 2 * MX, H + 2 * MY; SKALA = float(os.environ.get('SKALA', 1))
kl = lambda x, a=0., b=1.: a if x < a else b if x > b else x
glat = lambda x: (lambda q: q * q * (3 - 2 * q))(np.clip(x, 0, 1))
d_ = lambda t, a, b: kl((t - a) / (b - a))
ud = lambda x: 1 - (1 - kl(x)) ** 3
def fjeder(x, over=.10): return 0. if x <= 0 else 1 - math.exp(-6.5 * x) * math.cos(x * 9.5) * (1 + 0 * over)
X, Y = np.meshgrid(np.arange(CW, dtype=f32), np.arange(CH, dtype=f32))
# ------------------------------------------------------------------ pladerne
@functools.lru_cache(3)
def _pl(s): return np.load(f'{ROD}/m/{s}.npy', mmap_mode='r')
@functools.lru_cache(4)
def udsnit(s, ox, oy):
    p = _pl(s); h, w = p.shape[:2]; r = (np.arange(CH) + oy) % h; c = (np.arange(CW) + ox) % w
    q = np.asarray(p[r])[:, c].astype(f32); Q = [q[..., i].copy() for i in range(8)]
    for i, k in ((0, .30), (1, .30), (2, .25)): Q[i] = Q[i] * (1 - k) + k * cv2.GaussianBlur(Q[i], (0, 0), 7)          # lidt roligere: straaene maa ikke flimre paa en telefon
    return Q
@functools.lru_cache(2)
def pletter():
    """store, bloede forskelle i plaenen: lidt lysere og moerkere omraader"""
    r = np.random.default_rng(5); O = np.zeros((CH, CW), f32)
    for k, a in ((420, .5), (150, .3), (60, .2)): q = r.normal(0, 1, (CH // k + 4, CW // k + 4)).astype(f32); O += a * cv2.resize(q, (CW, CH), interpolation=cv2.INTER_CUBIC)
    return O
@functools.lru_cache(2)
def stoejfelt(stor=70, seed=9):
    r = np.random.default_rng(seed); O = np.zeros((CH, CW), f32); a = 1.
    for i in range(3): k = stor / 2 ** i; O += a * cv2.resize(r.random((int(CH / k) + 4, int(CW / k) + 4)).astype(f32), (CW, CH), interpolation=cv2.INTER_CUBIC); a *= .5
    return (O - O.min()) / (O.max() - O.min())
# ------------------------------------------------------------------ farverne
_R = np.array([[.014, .026, .013], [.066, .098, .038], [.235, .245, .098], [.600, .480, .255], [.84, .73, .48]], f32)     # tone 0, .25, .55, .85, 1
LUT = np.stack([np.interp(np.linspace(0, 1, 256), (0, .25, .55, .85, 1), _R[:, i]) for i in range(3)], 1).astype(f32)
CREME, ROED, JORD = f32((.90, .84, .68)), f32((.80, .105, .040)), f32((.105, .070, .044))
class Felt:
    """tone (0-1), creme/roed (maling 0-1), ned_a/ned_b (traadt ned mod op-hoejre / ned-venstre, 0-1), jord (0-1). None = ingenting"""
    __slots__ = ('tone', 'creme', 'roed', 'ned_a', 'ned_b', 'jord', 'ting', 'lamper', 'skyg', 'ryst')
    def __init__(s): s.tone = s.creme = s.roed = s.ned_a = s.ned_b = s.jord = s.skyg = None; s.ting = []; s.lamper = []; s.ryst = []
NEUTRAL = dict(tone=.25)
def bland(A, B, M):
    """A bliver til B, hvor M gaar fra 0 til 1 (et felt)"""
    F = Felt()
    for k in ('tone', 'creme', 'roed', 'ned_a', 'ned_b', 'jord', 'skyg'):
        a, b, n = getattr(A, k), getattr(B, k), NEUTRAL.get(k, 0.)
        if a is None and b is None: continue
        setattr(F, k, (n if a is None else a) * (1 - M) + (n if b is None else b) * M)
    return F
# ------------------------------------------------------------------ tegning -> felt
def tegn(fn, farve=False):
    """skia-tegning i skaermens koordinater (0-1080, 0-1920) -> felt 0-1"""
    S = skia.Surface(CW, CH); c = S.getCanvas(); c.clear(0); c.translate(MX, MY); fn(c); q = S.toarray(colorType=skia.kRGBA_8888_ColorType)
    return q if farve else q[..., 3].astype(f32) / 255
def pen(a=1., streg=0, slor=0, stiplet=None, fase=0.):
    p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(1, 1, 1, a))
    if streg: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(streg); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if slor: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, slor))
    if stiplet: p.setPathEffect(skia.DashPathEffect.Make(list(stiplet), fase))
    return p
def laeg(felt, x0, y0, stoerrelse=None):
    """et lille felt lagt ind paa laerredet med oeverste venstre hjoerne i skaermens (x0, y0)"""
    O = np.zeros((CH, CW), f32); h, w = felt.shape[:2]; x0 = int(x0 + MX); y0 = int(y0 + MY); a, b, c, d = max(0, y0), min(CH, y0 + h), max(0, x0), min(CW, x0 + w)
    if b > a and d > c: O[a:b, c:d] = felt[a - y0:b - y0, c - x0:d - x0]
    return O
# ------------------------------------------------------------------ lyset
# (vaegt hoej, vaegt lav, solens farve, himlens farve, eksponering)
_LYS = {'dag': (1., 0., (3.5, 3.25, 2.75), (.62, .74, .92), 1.42), 'efter': (.45, .75, (4.6, 3.55, 2.05), (.52, .60, .78), 1.55), 'gylden': (0., 1., (8.2, 4.9, 2.0), (.36, .46, .70), 1.75), 'skumring': (0., .42, (6.6, 3.1, 1.6), (.42, .50, .72), 2.3),
        'blaa': (.10, .12, (2.6, 2.4, 3.0), (.40, .50, .76), 2.5), 'nat': (.62, 0., (1.15, 1.38, 1.80), (.12, .165, .27), 1.95), 'morgen': (.55, .55, (4.6, 3.35, 2.3), (.55, .66, .86), 1.45)}
def sol(t, P):
    """P = [(tid, navn), ...] : lyset glider fra det ene til det andet"""
    L = [(a, *_LYS[n]) for a, n in P]; i = max(0, sum(1 for q in L if q[0] <= t) - 1); a = L[i]; b = L[min(i + 1, len(L) - 1)]; k = float(glat((t - a[0]) / max(1e-6, b[0] - a[0]))) if b is not a else 0.
    m = lambda u, v: tuple(p + (q - p) * k for p, q in zip(u, v)) if isinstance(u, tuple) else u + (v - u) * k
    return [m(a[j], b[j]) for j in range(1, 6)]
HOEJ, LAV = (.616 * .78, .788 * .78), (-.788 * 3.27, .616 * 3.27)      # skyggens laengde pr. pixel hoejde (sol 52 grader fra oeverste venstre, sol 17 grader fra oeverste hoejre)
def flyt(a, dx, dy, s=0.):
    q = cv2.warpAffine(a, f32([[1, 0, dx], [0, 1, dy]]), (a.shape[1], a.shape[0]))
    return bloed(q, s) if s > 0 else q
def bloed(I, s):
    if s <= 0: return I
    if s < 6: return cv2.GaussianBlur(I, (0, 0), s)
    k = max(2, int(s / 3)); h, w = I.shape[:2]; q = cv2.resize(I, (max(2, w // k), max(2, h // k)), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q, (0, 0), s / k), (w, h), interpolation=cv2.INTER_LINEAR)
@functools.lru_cache(1)
def loev():
    """skyggen af traeerne uden for billedet: blade i hjoernerne"""
    b, h = CW + 80, CH + 80; S = skia.Surface(b, h); c = S.getCanvas(); c.clear(0); r = np.random.default_rng(12); p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)
    for cx, cy, R, n in ((40, 0, 520, 900), (b, 60, 330, 380), (b + 40, h - 40, 400, 560), (-20, h - 120, 330, 380), (0, 700, 170, 90)):
        for g in range(n // 9):
            a = r.uniform(0, 6.28); d = R * r.uniform(0, 1) ** .62; gx, gy = cx + d * math.cos(a), cy + d * math.sin(a)
            for i in range(9): c.save(); c.translate(gx + r.normal(0, 26), gy + r.normal(0, 26)); c.rotate(float(r.uniform(0, 360))); q = float(r.uniform(12, 26)); c.drawOval(skia.Rect.MakeXYWH(-q, -q * .42, 2 * q, .84 * q), p); c.restore()
    return bloed(S.toarray()[..., 3].astype(f32) / 255, 7.)
def traeskygge(t, styrke=.62):
    k = loev(); dx = 40 + 11 * math.sin(t * 2 * math.pi / 5.54) + 4 * math.sin(t * 2 * math.pi / 2.77 + 1); dy = 40 + 6 * math.sin(t * 2 * math.pi / 3.693 + 2)
    return 1 - styrke * cv2.warpAffine(k, f32([[1, 0, -dx], [0, 1, -dy]]), (CW, CH), flags=cv2.INTER_LINEAR)
# ------------------------------------------------------------------ ting oven paa plaenen
class Ting:
    """billede = skia-/numpy-RGBA (0-255, ikke forudganget). (x, y) = midten paa skaermen, b = bredde, z = hoejde over graesset i px, lys = lyser selv (skaerm, paere), glans = lidt ekstra"""
    def __init__(s, billede, x, y, b, rot=0., z=6., a=1., lys=0., bid=.6, skygge=1., bold=None): s.im, s.x, s.y, s.b, s.rot, s.z, s.a, s.lys, s.bid, s.sk, s.bold = billede, x, y, b, rot, z, a, lys, bid, skygge, bold
    def lagt(s):
        """(roi, farve lineaert forudganget, alfa)"""
        im = s.im() if callable(s.im) else s.im; h, w = im.shape[:2]; k = s.b / w; r = math.radians(s.rot); co, si = math.cos(r) * k, math.sin(r) * k; cx, cy = s.x + MX, s.y + MY
        M = f32([[co, -si, cx - co * w / 2 + si * h / 2], [si, co, cy - si * w / 2 - co * h / 2]]); hj = M @ f32([[0, w, w, 0], [0, 0, h, h], [1, 1, 1, 1]]); x0, y0 = np.floor(hj.min(1)).astype(int) - 2; x1, y1 = np.ceil(hj.max(1)).astype(int) + 2
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(CW, x1), min(CH, y1)
        if x1 <= x0 or y1 <= y0: return None
        M[:, 2] -= (x0, y0); q = _lin(im) if not isinstance(im, tuple) else im
        if k < .7: f = 1 / max(1, round(.95 / k)); q = _mind(id(im), f, q); M[:, :2] /= f
        q = cv2.warpAffine(q, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); return (y0, y1, x0, x1), q[..., :3] * s.a, q[..., 3] * s.a
_LG = {}; _LM = {}
def _lin(im):
    n = id(im)
    if n not in _LG:
        a = im[..., 3:].astype(f32) / 255; q = np.concatenate([np.power(im[..., :3].astype(f32) / 255, 2.2) * a, a], 2)
        if len(_LG) > 60: _LG.clear(); _LM.clear()
        _LG[n] = (im, q)
    return _LG[n][1]
def _mind(n, f, q):
    if (n, f) not in _LM: _LM[(n, f)] = cv2.resize(q, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
    return _LM[(n, f)]
# ------------------------------------------------------------------ hele billedet
def slaa_op(F, dx, dy, k): return cv2.remap(F, X + dx * k, Y + dy * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
@functools.lru_cache(2)
def _vb(): st = stoejfelt(260, 31); return .0052 * (X * .92 + Y * .38) + 5.5 * st, .0075 * (X * .3 - Y * .9) + 5 * stoejfelt(200, 33), st
def vind(t, T_=55.4):
    """vinden i graesset: to boelger, der gaar op i videoens laengde"""
    a, b, st = _vb(); w = 2 * math.pi / T_; return np.sin(a - w * 31 * t), np.sin(b - w * 23 * t)
def plaen(F, L, t, kam=(0., 0., 1., 0.), org=(0, 0), traer=.62):
    wh, wl, sf, hf, eks = L; ox, oy = org; q = udsnit('op', ox, oy); klar = False
    for s, n, tm in (('a', F.ned_a, .74), ('b', F.ned_b, 1.30)):
        if n is None or n.max() < .02: continue
        ys, xs = np.nonzero(cv2.resize(n, (CW // 8, CH // 8), interpolation=cv2.INTER_AREA) > .01); a, b, c, d = max(0, ys.min() * 8 - 60), min(CH, ys.max() * 8 + 70), max(0, xs.min() * 8 - 60), min(CW, xs.max() * 8 + 70); R = np.s_[a:b, c:d]
        if not klar: q = [v.copy() for v in q]; klar = True
        p = [v[R] for v in udsnit(s, ox, oy)]; v = cv2.remap(n, X[R] + p[3] * .42, Y[R] + p[4] * .42, cv2.INTER_LINEAR); m = v > .12 + .72 * p[6]
        for i in range(8):
            u = q[i][R]; np.copyto(u, p[i] * tm if i < 3 else p[i], where=m)
    h1, l1, hi, dx, dy, lt, rn, jo = q
    # straaenes farve
    tone = np.full((CH, CW), .25, f32) if F.tone is None else slaa_op(F.tone, dx, dy, .30)
    tone = tone + (rn - .5) * (.09 + .12 * np.clip(tone - .25, 0, .5)) + .020 * pletter(); C = LUT[np.clip(tone * 255, 0, 255).astype(np.uint8)] * ((.72 + .42 * lt) * (.86 + .28 * rn))[..., None]
    vis = rn > .972; C[vis] = f32((.42, .34, .17))
    if F.jord is not None:
        m = np.clip(slaa_op(F.jord, dx, dy, .7) * 1.5 - .5 * rn, 0, 1)[..., None]; C = C * (1 - m) + m * JORD * (.75 + .7 * stoejfelt(9, 3))[..., None]; hi = hi * (1 - .25 * m[..., 0])
    C[jo > .5] = JORD * .8
    pa = np.zeros((CH, CW), f32); dk = np.clip(.30 + 1.9 * lt, 0, 1) * (.90 + .10 * rn)
    for n, fa in ((F.creme, CREME), (F.roed, ROED)):
        if n is None or n.max() < .01: continue
        m = np.clip(slaa_op(n, dx, dy, .13) * dk, 0, 1); C = C * (1 - m[..., None]) + fa * m[..., None]; pa = np.maximum(pa, m)
    # skygger: traeer, ting og kanten af det nedtraadte
    vh = traeskygge(t, traer) if traer else np.ones((CH, CW), f32); vl = vh; him = 1.
    if F.skyg is not None: vh = vh * (1 - F.skyg); vl = vl * (1 - F.skyg)
    ned = [n for n in (F.ned_a, F.ned_b) if n is not None and n.max() > .02]
    if ned:
        n = np.clip(sum(ned), 0, 1)
        if wh > .02: vh = vh * (1 - .55 * np.clip(n - flyt(n, 7, 9, 2.2), 0, 1))
        if wl > .02: vl = vl * (1 - .60 * np.clip(n - flyt(n, -15, 11, 3.5), 0, 1))
        him = 1 - .16 * bloed(n, 5) * (1 - np.clip(n - bloed(n, 8), 0, 1))
    vh0, vl0 = vh, vl; VI = vind(t); vh = vh * (1 + .085 * VI[0]); vl = vl * (1 + .10 * VI[0]); lagt = [(g, g.lagt()) for g in F.ting]; lagt = [(g, r) for g, r in lagt if r is not None]
    for g, (R, c_, a) in lagt:
        if not g.sk: continue
        A = np.zeros((CH, CW), f32); A[R[0]:R[1], R[2]:R[3]] = a; z = g.z; s0 = 2.2 + z * .05
        if wh > .02: vh = vh * (1 - .93 * g.sk * flyt(A, HOEJ[0] * z + 2, HOEJ[1] * z + 2, s0))
        if wl > .02: vl = vl * (1 - .93 * g.sk * flyt(A, LAV[0] * min(z, 260) - 2, LAV[1] * min(z, 260) + 2, s0 * 1.4))
        him = him * (1 - .55 * g.sk * bloed(A, 7 + z * .35) / (1 + z / 70))
    v1 = slaa_op(vh, dx, dy, .45) if wh > .02 else 0.; v2 = slaa_op(vl, dx, dy, .45) if wl > .02 else 0.
    m_ = lambda v, mid: v * (1 - .42 * pa) + mid * .42 * pa       # malingen er lidt mere jaevn end graesset
    E = (m_(h1, .23) * wh * v1 + m_(l1, .10) * wl * v2)[..., None] * f32(sf) + (m_(hi, .29) * him)[..., None] * f32(hf)
    ek = (.394 * wh * (.25 + .75 * vh0) + .146 * wl * (.25 + .75 * vl0) if wh > .02 or wl > .02 else np.zeros((CH, CW), f32))[..., None] * f32(sf) + f32(hf) * .5
    for lx, ly, r, fa, st in F.lamper:
        if st <= 0: continue
        w_ = st / (1 + ((X - lx - MX) ** 2 + (Y - ly - MY) ** 2) / r ** 2) ** 1.6; E = E + (w_ * (.35 * hi + .65 * h1))[..., None] * f32(fa); ek = ek + (w_ * .30)[..., None] * f32(fa)
    I = C * E * 2.; I = cv2.remap(I, X + 1.9 * VI[0], Y + 1.4 * VI[1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    for g, (R, c_, a) in lagt:
        s = np.s_[R[0]:R[1], R[2]:R[3]]
        if g.bid:         # graesstraaene staar op om kanten af tingen
            ax = np.zeros((CH, CW), f32); ax[s] = a; b_ = slaa_op(ax, dx, dy, -.55 * g.bid)[s]; k = np.where(lt[s] > .45, np.clip(b_ + .02, 0, 1), 1.) if g.z < 30 else 1.; k = np.maximum(k, glat((bloed(a, 4) - .93) / .06)); c_ = c_ * k[..., None]; a = a * k
        e = ek[s] * (1 - g.lys) + g.lys * f32((1., 1., 1.)) / eks * 1.05
        I[s] = I[s] * (1 - a[..., None]) + c_ * e * .80
    zx, zy, zz, zr = kam; r = math.radians(zr); co, si = math.cos(r) * zz, math.sin(r) * zz; M = f32([[co, -si, W / 2 + zx - co * CW / 2 + si * CH / 2], [si, co, H / 2 + zy - si * CW / 2 - co * CH / 2]])
    return cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def ryst(t, S):
    """[(tid, px)] -> (x, y, drejning): et kort stoed, naar noget lander"""
    x = y = r = 0.
    for i, (a, s) in enumerate(S):
        d = t - a
        if 0 <= d < .5: k = s * math.exp(-9 * d); x += k * math.sin(d * 61 + i); y += k * math.cos(d * 53 + 2 * i); r += k * .018 * math.sin(d * 47 + i)
    return x, y, r

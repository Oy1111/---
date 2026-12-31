"""En møntkikkert på et rigtigt foto, og verden set gennem den. Alt er lineært lys (1080x1920x3), indtil lys.fremkald().

    L = se('raadhus', px, py, z)              et foto, hvor punktet (px, py) ligger midt i linsen. z = skærm-pixels pr. foto-pixel
    L = verdord(L, 'HERFRA', maske, ...)      et kæmpe ord, der står ude i landskabet, bag huse, master og vinger
    L = linse(L, t, r=880, ...)               rund linse med farvekant, støv, dobbeltsyn, uskarphed og den blade, der klapper i, når tiden er gået
    L = kikkert(L, x, y, s, ...)              kikkerten udefra: hovedet nikker og ser sig om, øjnene lyser og blinker hver for sig
    L = gennem(k, udenfor, V, oeje)           kameraet kører ind gennem øjet (k 0 -> 1) eller ud igen
"""
import os, sys
HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [os.path.join(HER, '..')]
from lys import *
ROD = os.environ.get('KIK_ROD', os.path.join(os.environ.get('LYS_ROD', '.'), 'u')); C = (540., 1000.); R0 = 880.
LUT = np.power(np.arange(256) / 255., 2.2).astype(f32); LUM = f32((.2126, .7152, .0722))
# ---------------------------------------------------------------- billeder og klip
@functools.lru_cache(24)
def pyr(n):
    """foto som pyramide (uint8, RGB). n = 'foto/ID' eller 'lag/navn'"""
    f = f'{ROD}/{n}' + ('' if '.' in n else '.jpg'); I = cv2.imread(f, cv2.IMREAD_UNCHANGED); assert I is not None, f
    if I.ndim == 3: I = cv2.cvtColor(I, cv2.COLOR_BGR2RGB if I.shape[2] == 3 else cv2.COLOR_BGRA2RGBA)
    P = [I]
    while min(P[-1].shape[:2]) > 300: P.append(cv2.resize(P[-1], (P[-1].shape[1] // 2, P[-1].shape[0] // 2), interpolation=cv2.INTER_AREA))
    return P
def _tag(P, px, py, z, rot, til, spejl=False, kant=cv2.BORDER_REFLECT_101):
    i = 0
    while i < len(P) - 1 and z * 2 ** (i + 1) <= 1.02: i += 1
    I = P[i]; q = I.shape[1] / P[0].shape[1]; s = z / q; c, d = math.cos(math.radians(rot)) * s, math.sin(math.radians(rot)) * s; x, y = px * q, py * q; e = -1 if spejl else 1
    M = f32([[c * e, -d, til[0] - c * e * x + d * y], [d * e, c, til[1] - d * e * x - c * y]]); return cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_CUBIC if s > 1.25 else cv2.INTER_LINEAR, borderMode=kant)
def se(n, px, py, z, rot=0., til=C, spejl=False): return LUT[_tag(pyr(n) if isinstance(n, str) else n, px, py, z, rot, til, spejl)]
def se_maske(n, px, py, z, rot=0., til=C, spejl=False): return _tag(pyr(n), px, py, z, rot, til, spejl).astype(f32) / 255
@functools.lru_cache(8)
def _bil(n, i): I = cv2.imread(f'{ROD}/k/{n}/{i:04d}.jpg'); return None if I is None else cv2.cvtColor(I, cv2.COLOR_BGR2RGB)
@functools.lru_cache(32)
def _ant(n): return len([f for f in os.listdir(f'{ROD}/k/{n}') if f.endswith('.jpg')]), float(open(f'{ROD}/k/{n}/fps').read())
def klip(n, s, glid=False):
    """billedet i klippet efter s sekunder. glid = blander to billeder, når klippet går langsomt"""
    a, fps = _ant(n); x = min(max(s * fps, 0), a - 1.001); i = int(x)
    if not glid: return [_bil(n, i)]
    k = x - i; return [cv2.addWeighted(_bil(n, i), 1 - k, _bil(n, i + 1), k, 0)]
def lagpaa(L, rgba, x, y, s, rot=0., lys=1., slor=0., sx=1.):
    """et RGBA-billede (uint8) lagt på med midten i (x, y)"""
    h, w = rgba.shape[:2]; c, d = math.cos(math.radians(rot)) * s, math.sin(math.radians(rot)) * s; M = f32([[c * sx, -d, x - c * sx * w / 2 + d * h / 2], [d * sx, c, y - d * sx * w / 2 - c * h / 2]]); r = int(math.hypot(w, h) * s / 2 + 4 * slor + 4); x0, y0, x1, y1 = max(0, int(x - r)), max(0, int(y - r)), min(W, int(x + r)), min(H, int(y + r))
    if x1 <= x0 or y1 <= y0: return L
    M[:, 2] -= (x0, y0); I = rgba
    if s < .5:
        q = 1.
        while s / q < .5 and min(I.shape[:2]) > 24: I = cv2.resize(I, (I.shape[1] // 2, I.shape[0] // 2), interpolation=cv2.INTER_AREA); q *= .5
        M[:, 0] *= w / I.shape[1]; M[:, 1] *= h / I.shape[0]
    a = I[..., 3:].astype(f32) / 255; P = np.dstack([LUT[I[..., :3]] * a, a]); P = cv2.warpAffine(P, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); P = bloed(P, slor) if slor > .4 else P; U = L[y0:y1, x0:x1]; U[:] = U * (1 - P[..., 3:]) + P[..., :3] * lys; return L
def skialag(fn, w=W, h=H):
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); fn(c); return S.toarray(colorType=skia.kRGBA_8888_ColorType).copy()
# ---------------------------------------------------------------- toner: hjemme er gråt, udsigten har farve
def graa(L, k=.94): g = (L @ LUM)[..., None]; return L + (g * f32((.97, .985, 1.04)) - L) * k
def guld(L, k=.34, st=1.): g = (L @ LUM)[..., None]; return (L + (g * f32((1.30, .92, .72)) - L) * k) * st
def rosa(L, k=.4, st=1.): g = (L @ LUM)[..., None]; return (L + (g * f32((1.28, .86, .84)) - L) * k) * st
def top(L, k=.5, y0=250, y1=980): g = gitter()[1][:, :1]; return L * (1 - k * (1 - np.clip((g - y0) / (y1 - y0), 0, 1)) ** 1.3)[..., None]      # mørkere foroven, så teksten har ro
def aften(L, him, hz, st=1., k=1.):
    """himlen bliver til solnedgang: rosa foroven, orange nede ved horisonten hz (skærm-y). him = himmelmaske"""
    y = np.clip((np.arange(H) - (hz - 1250)) / 1250, 0, 1).astype(f32)[:, None, None] ** 1.35; g = (L @ LUM)[..., None]; F = np.array([.30, .17, .20]) * (1 - y) ** 1.2 + np.array([.86, .36, .27]) * (y * (1 - y) * 3.2) * .8 + np.array([1.05, .56, .24]) * y ** 3; m = him[..., None] * k; v = g / max(1e-3, float((g[..., 0] * him).sum() / max(him.sum(), 1))); return L * (1 - m) + f32(F) * (.35 + .65 * v) * st * m
# ---------------------------------------------------------------- ord ude i landskabet
@functools.lru_cache(64)
def _ord(o, font='anton', st=420): a, b, P_, bund = _ordlag(o, float(st), 1, .0, font, .01); return (a * 255).astype(np.uint8), b, P_, bund, st
from lys import _ordlag, _tf
def ordmaske(o, x, y, st, rot=0., font='anton', sx=1.):
    """ordet som maske med grundlinjen midt på (x, y)"""
    a, b, P_, bund, s0 = _ord(o, font); s = st / s0; c, d = math.cos(math.radians(rot)) * s, math.sin(math.radians(rot)) * s; mx, my = P_ + b / 2, bund; I = a
    if s < .5: I = cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); c, d, mx, my = c * 2, d * 2, mx / 2, my / 2
    return cv2.warpAffine(I, f32([[c * sx, -d, x - c * sx * mx + d * my], [d * sx, c, y - d * sx * mx - c * my]]), (W, H), flags=cv2.INTER_LINEAR).astype(f32) / 255
def verdord(L, A, bag=None, farve=(1, .93, .8), styrke=1., dis=.16, top_lys=.25):
    """A = ordmaske, bag = maske for det, der ligger bagest (himlen). dis = hvor meget luft der ligger foran ordet"""
    a = A * (1 if bag is None else bag) * styrke; F = f32(farve) * (1 + top_lys * (.5 - np.linspace(0, 1, H, dtype=f32))[:, None, None]); F = F * (1 - dis) + L * dis; a = a[..., None]; return L * (1 - a) + F * a
# ---------------------------------------------------------------- linsen
def uskarp(L, r):
    """rigtig rund uskarphed"""
    if r < .8: return L
    k = 1 if r < 5 else 2 if r < 12 else 4; I = L if k == 1 else cv2.resize(L, (W // k, H // k), interpolation=cv2.INTER_AREA); q = r / k; n = int(math.ceil(q)) * 2 + 1; y, x = np.mgrid[:n, :n] - n // 2; K = np.clip(q + .5 - np.hypot(x, y), 0, 1).astype(f32); K /= K.sum(); I = cv2.filter2D(I, -1, K, borderType=cv2.BORDER_REFLECT); return I if k == 1 else cv2.resize(I, (W, H), interpolation=cv2.INTER_LINEAR)
def stryg(L, dx, dy):
    """bevægelsessløring på (dx, dy) pixels"""
    n = math.hypot(dx, dy)
    if n < 3: return L
    k = 2 if n < 60 else 4; I = cv2.resize(L, (W // k, H // k), interpolation=cv2.INTER_AREA)
    if abs(dy) < .15 * abs(dx): I = cv2.blur(cv2.blur(I, (max(1, int(n / k * .7)), 1)), (max(1, int(n / k * .4)), 1))
    elif abs(dx) < .15 * abs(dy): I = cv2.blur(cv2.blur(I, (1, max(1, int(n / k * .7)))), (1, max(1, int(n / k * .4))))
    else:
        O = np.zeros_like(I); m = 12
        for i in range(m): u = (i / (m - 1) - .5) / k; O += cv2.warpAffine(I, f32([[1, 0, dx * u], [0, 1, dy * u]]), (I.shape[1], I.shape[0]), borderMode=cv2.BORDER_REFLECT)
        I = O / m
    return cv2.resize(I, (W, H), interpolation=cv2.INTER_LINEAR)
@functools.lru_cache(1)
def _glas():
    """afstand fra midten, fordrejning pr. farve, og støv, fnug og fedtfingre på glasset"""
    x, y = gitter(); dx, dy = x - C[0], y - C[1]; r = np.hypot(dx, dy); n = r / R0; M = []
    for c in (-.0042, 0., .0042): k = 1 - (.020 + c) * n ** 3 * 1.0; M.append((C[0] + dx * k - .5, C[1] + dy * k - .5))
    q = np.random.default_rng(11); S = np.zeros((H, W), f32)
    for _ in range(46):
        a, b = q.uniform(0, 2 * math.pi), R0 * math.sqrt(q.random()); p = (int(C[0] + b * math.cos(a)), int(C[1] + b * math.sin(a))); u = q.uniform(2, 9) * (2.4 if q.random() < .12 else 1); o = np.zeros_like(S); cv2.circle(o, p, int(u), float(q.uniform(.12, .5)), -1); S = np.maximum(S, bloed(o, u * .35 + 1.2)) if 0 <= p[0] < W else S
    for _ in range(4):
        a = np.cumsum(np.cumsum(q.normal(0, .010, 60))) + q.uniform(0, 6); p = np.cumsum(np.stack([np.cos(a), np.sin(a)], 1) * 4, 0) + (q.uniform(150, 930), q.uniform(500, 1600)); o = np.zeros_like(S); cv2.polylines(o, [np.int32(p * 8)], False, .42, 3, cv2.LINE_AA, 3); S = np.maximum(S, cv2.GaussianBlur(o, (0, 0), 1.5))
    F = np.clip(stoej(W, H, 260, 8, 5) - .62, 0, 1) * 1.2; return r, dx / np.maximum(r, 1), dy / np.maximum(r, 1), M, S, F
def linse(L, t, r=R0, fok=0., dobbelt=0., dsk=0., luk=0., lgrad=0., stoev=1., ryst=(0., 0.), kant=1.):
    """L er verdenen. r = blændens radius. dobbelt = de to øjne er ikke samlet (pixels). luk 0-1 = bladet, der falder ned. lgrad = bladets hældning"""
    if fok > .8: L = uskarp(L, fok)
    if dobbelt: a = f32([[1, 0, dobbelt], [0, 1, dsk]]); b = f32([[1, 0, -dobbelt], [0, 1, -dsk]]); L = .5 * (cv2.warpAffine(L, a, (W, H), borderMode=cv2.BORDER_REFLECT) + cv2.warpAffine(L, b, (W, H), borderMode=cv2.BORDER_REFLECT))
    rr, ux, uy, M, S, F = _glas(); O = np.empty_like(L)
    for c in range(3): O[..., c] = cv2.remap(L[..., c], M[c][0] + f32(ryst[0]), M[c][1] + f32(ryst[1]), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    q = np.clip((r - rr) / 34 + .45, 0, 1); q = q * q * (3 - 2 * q); n = np.clip(rr / max(r, 1), 0, 1.4); O *= (q * (1 - .50 * n ** 5))[..., None]
    if stoev: O *= (1 - .5 * stoev * S)[..., None]; O += (F * .018 * stoev)[..., None] * (O.mean((0, 1)) + .02) * 3
    if kant:         # røret udenfor linsen fanger lidt af lyset
        m = L[700:1300:40, 200:880:40].mean((0, 1)); w = np.exp(-((rr - r - 30) / 13) ** 2) * (.35 + .65 * np.clip(uy * .8 - ux * .6, 0, 1)) + .30 * np.exp(-((rr - r - 88) / 20) ** 2) * np.clip(-uy * .7 + ux * .7, 0, 1); O += w[..., None] * m * .20 * kant
        if luk < .5: O *= 1
    if luk > 0:      # bladet er tæt på øjet, så kanten er uskarp
        x, y = gitter(); g = (y - C[1]) * math.cos(math.radians(lgrad)) + (x - C[0]) * math.sin(math.radians(lgrad)); k = np.clip((g - (-R0 - 60 + luk * (2 * R0 + 120))) / 70 + .5, 0, 1); O *= (k * k * (3 - 2 * k))[..., None]
    return O
# ---------------------------------------------------------------- kikkerten udefra
Q = 2.4; HALS = (411 * Q, 700 * Q); OEJE = ((326.5 * Q, 560 * Q), (508 * Q, 558 * Q)); OR = 46 * Q; SLIDS = (568 * Q, 1229 * Q)
@functools.lru_cache(1)
def _kik():
    z = np.load(f'{ROD}/lag/kik.npz'); f = lambda a: cv2.cvtColor(a, cv2.COLOR_BGR2RGB); py = lambda I: [I] + [cv2.resize(I, (I.shape[1] // 2 ** i, I.shape[0] // 2 ** i), interpolation=cv2.INTER_AREA) for i in (1, 2)]; return dict(krop=py(f(z['krop'])), mk=py(z['mk']), hoved=py(f(z['hoved'])), mh=py(z['mh']))
def _lag(P, M):
    s = math.hypot(M[0, 0], M[1, 0]); i = 0
    while i < len(P) - 1 and s * 2 ** (i + 1) <= 1.02: i += 1
    N = M.copy(); N[:, :2] *= P[0].shape[1] / P[i].shape[1]; return cv2.warpAffine(P[i], f32(N), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
def _saml(A, B): A, B = np.vstack([A, [0, 0, 1]]), np.vstack([B, [0, 0, 1]]); return (A @ B)[:2]
def hovedmatrix(x, y, s, rot=0., drej=0., nik=0.):
    """fra foto til skærm for hovedet. drej = ser til siden (-1 til 1), nik = ser ned (+) eller op"""
    a = math.radians(rot); c, d = math.cos(a), math.sin(a); sx, sy = 1 - .10 * abs(drej), 1 - .05 * abs(nik); A = np.float64([[c * sx, -d * sy, 0], [d * sx, c * sy, 0]]); hx, hy = HALS; A[0, 2] = hx + drej * 46 - A[0, 0] * hx - A[0, 1] * hy; A[1, 2] = hy + nik * 26 - A[1, 0] * hx - A[1, 1] * hy; return _saml(np.float64([[s, 0, x - s * hx], [0, s, y - s * hy]]), A)
def paa(M, p): return M[0, 0] * p[0] + M[0, 1] * p[1] + M[0, 2], M[1, 0] * p[0] + M[1, 1] * p[1] + M[1, 2]
def kikkert(L, x, y, s, rot=0., drej=0., nik=0., lys=(1., 1., 1.), oejne=((None, 0., 0.), (None, 0., 0.)), plader=(), hlys=None, foer=None):
    """tegner kikkerten med halsleddet i (x, y). oejne = (billede, styrke, lukket 0-1) for hvert øje. billede = lineært 1080x1920 (linse) eller en farve.
    plader = [(rgba, (px, py) i fotoet/2.4, bredde, rot)] på soklen. foer = noget, der tegnes mellem krop og hoved"""
    k = _kik(); B = np.float64([[s, 0, x - s * HALS[0]], [0, s, y - s * HALS[1]]]); ly = f32(lys)
    a = _lag(k['mk'], B).astype(f32)[..., None] / 255; L = L * (1 - a) + LUT[_lag(k['krop'], B)] * ly * a
    for p, (px, py), b, r, *e in plader:         # e = (vandret klem, lys)
        u, v = paa(B, (px * Q, py * Q)); L = lagpaa(L, p, u, v, b * Q * s / p.shape[1], r, lys=(ly * .9 + .02) * (e[1] if len(e) > 1 else 1), sx=e[0] if e else 1.)
    if foer: L = foer(L, B)
    M = hovedmatrix(x, y, s, rot, drej, nik); a = _lag(k['mh'], M).astype(f32)[..., None] / 255; h = LUT[_lag(k['hoved'], M)] * (f32(hlys) if hlys is not None else ly); L = L * (1 - a) + h * a; X, Y = gitter(); r = OR * s
    for i in (0, 1):
        img, st, luk = oejne[i]; ex, ey = paa(M, OEJE[i]); m = int(r * 1.6 + 6); x0, y0, x1, y1 = max(0, int(ex - m)), max(0, int(ey - m)), min(W, int(ex + m)), min(H, int(ey + m))
        if x1 <= x0 or y1 <= y0: continue
        U = L[y0:y1, x0:x1]; dx, dy = X[y0:y1, x0:x1] - ex, Y[y0:y1, x0:x1] - ey; rr = np.hypot(dx, dy); b = np.clip((r - rr) / max(1.5, .06 * r) + .5, 0, 1)[..., None]
        if img is not None and st > 0:
            if np.ndim(img) == 3:
                q = max(r / R0, min(r / 540 * 1.04, 1.)); I = img          # billedet fylder øjet helt ud, så intet bliver spejlet i siden
                while q < .5: I = cv2.resize(I, (I.shape[1] // 2, I.shape[0] // 2), interpolation=cv2.INTER_AREA); q *= 2
                f = I.shape[1] / W; mm = f32([[q, 0, ex - x0 - q * C[0] * f], [0, q, ey - y0 - q * C[1] * f]]); F = cv2.warpAffine(I, mm, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            else: F = f32(img) * (np.clip(1.15 - rr / r, 0, 1) ** .7)[..., None]
            gl = np.exp(-((dx + .34 * r) ** 2 + (dy + .40 * r) ** 2) / (.16 * r) ** 2)[..., None] * .10; U[:] = U * (1 - b) + (U * .25 + F * st + gl * ly) * b
            U += (np.clip(1 - np.abs(rr - r * 1.12) / (r * .30), 0, 1) ** 2)[..., None] * F.mean((0, 1)) * st * .28          # skær på messingringen
        if luk > 0:              # øjenlåg af metal: en blød bue, der falder ned
            yy = dy / r; kv = yy + .22 * (dx / r) ** 2; e = -1.25 + 2.55 * luk; g = np.clip((e - kv) * r / 2.2 + .5, 0, 1)[..., None] * b; me = (.34 + .20 * np.exp(-((kv - e + .30) / .22) ** 2) - .16 * np.exp(-((kv - e + .02) / .05) ** 2) + .05 * np.sin(dy * 1.1))[..., None] * f32((.62, .44, .37)) * (f32(hlys) if hlys is not None else ly) * .8; sk = np.exp(-np.clip(kv - e, 0, 9) * 9)[..., None] * b; U[:] = U * (1 - .7 * sk * (1 - g)); U[:] = U * (1 - g) + me * g
    return L
def bag(cx, cy, s, tone=None):
    """baggrunden bag kikkerten, set i samme målestok. cx, cy = foto-punktet, der ligger midt på skærmen"""
    L = se('lag/bag', cx, cy, s, til=(540, 960)); return tone(L) if tone else L
def gennem(k, x, y, s, oeje, tegn, V, r1=R0):
    """kører ind gennem et øje. tegn(x, y, s) tegner verden udenfor. V = det færdige linsebillede. k 0 = udenfor, 1 = inde"""
    if k >= 1: return V
    s1 = r1 / OR; ss = s * (s1 / s) ** (k ** 1.15); M = hovedmatrix(x, y, s); ex, ey = paa(M, OEJE[oeje]); g = blod(k ** .8); tx, ty = ex + (C[0] - ex) * g, ey + (C[1] - ey) * g; nx, ny = tx - ss * (OEJE[oeje][0] - HALS[0]), ty - ss * (OEJE[oeje][1] - HALS[1])
    L = tegn(nx, ny, ss); fart = 0 if k <= .02 else 6 * k; a = blod((k - .82) / .18); return L if a <= 0 else L * (1 - a) + V * a
# ---------------------------------------------------------------- overgange inde i linsen
def sving(A, B, k, retn=(1, 0)):
    """kikkerten bliver revet til siden: A kører ud, B kører ind"""
    e = blod(k) * .55 + .45 * (k ** 3 if k < .5 else 1 - (1 - k) ** 3); dx, dy = retn; D = (W * 1.25 * dx, 1500 * dy); f = math.sin(math.pi * k) ** 1.5; I, u = (A, -e) if k < .5 else (B, 1 - e)
    I = cv2.warpAffine(I, f32([[1, 0, D[0] * u * .55], [0, 1, D[1] * u * .55]]), (W, H), borderMode=cv2.BORDER_REFLECT); return stryg(I, D[0] * .34 * f, D[1] * .34 * f)

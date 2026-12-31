"""MODLYS: ét publikum foran ét blændende scenelys i farvet røg. Alt i billedet er lysstyrke (0 = sort, 1 = udbrændt), og coverets egne farver giver det kulør til sidst.
   Derfor hører optagelser, fotos, hænder og ord sammen, uanset hvor de kommer fra."""
import os, sys
SK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__)))) + '/'   # skillets template/
os.environ.setdefault('TING_GEM', '/tmp/ting-gem')
for p in ('ting', 'lys/skygge', 'lys'): sys.path.insert(0, SK + p)
from lys import *
import functools, json
ROD = os.path.abspath(os.environ.get('LYS_ROD', os.environ.get('ROD', '.'))) + '/'   # projektmappen med pex/, mat/, w/, lut.npy og ord.json
lru = functools.lru_cache
X_, Y_ = gitter()
ss = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))
LUM = f32((.299, .587, .114))
# ---------------------------------------------------------------- coverets farver
@lru(1)
def _lut():
    """lysstyrke -> farve, målt på coveret. To rækker: den hvide og røde side (venstre) og den orange (højre)"""
    f = ROD + 'lut.npy'
    if os.path.exists(f): return np.load(f)
    C = cv2.GaussianBlur(cv2.imread(ROD + 'w/cover1000.jpg').astype(f32)[..., ::-1] / 255, (0, 0), 5); g = C @ LUM; O = []
    for a, b in ((0, 560), (600, 1000)):
        q, c = g[:, a:b].ravel(), C[:, a:b].reshape(-1, 3); T = np.zeros((256, 3), f32); w = np.zeros(256, f32)
        for k in range(3): T[:, k] = np.bincount(np.clip(q * 255, 0, 255).astype(int), c[:, k], 256)
        w = np.bincount(np.clip(q * 255, 0, 255).astype(int), minlength=256).astype(f32); T, w = cv2.GaussianBlur(T, (1, 0), 0) if 0 else T, w
        K = np.exp(-(np.arange(-24, 25) / 8.) ** 2 / 2); T = np.stack([np.convolve(T[:, k], K, 'same') for k in range(3)], 1) / np.maximum(np.convolve(w, K, 'same'), 1e-3)[:, None]; ok = np.convolve(w, K, 'same') > 30; i = np.where(ok)[0]
        T = np.stack([np.interp(np.arange(256), i, T[i, k]) for k in range(3)], 1); n0, n1 = i[0], i[-1]; O.append((T, n0, n1))
    np.save(f, np.stack([o[0] for o in O])); print([(o[1], o[2]) for o in O]); return np.stack([o[0] for o in O])
_L = _lut()
V_LUT = np.stack([np.stack([np.interp(np.linspace(0, 255, 1024), np.arange(256), _L[r][:, k]) for k in range(3)], 1) for r in (0, 1)]).astype(f32)
def _maet(T):
    g = (T / 255 if T.max() > 2 else T); l = (g @ LUM)[:, None]; k = 1 + .30 * np.exp(-((l - .33) / .17) ** 2); g = l + (g - l) * k; return np.clip(g, 0, 1).astype(f32)
V_LUT = np.stack([_maet(q) for q in V_LUT])
# det helt lyse skal ud i coverets næsten-hvide, og bunden skal være coveret sorte (ikke grå)
T0, FPS, N = 8.72, 30, 1667
# ---------------------------------------------------------------- røg og scenelys (i kvart størrelse: alt i røg er blødt)
w4, h4 = W // 4, H // 4
X4, Y4 = gitter(w4, h4); X4, Y4 = X4 * 4, Y4 * 4
@lru(6)
def _roeg(seed, p=1.75, lodret=1.5):
    """røg, der går op i sig selv i alle kanter"""
    f = ROD + f'mat/roeg{seed}.npy'
    if os.path.exists(f): return np.load(f)
    r = np.random.default_rng(seed); a, b = 1024, 540; fy = np.fft.fftfreq(a)[:, None] * a / 2 * lodret ** .5; fx = np.fft.fftfreq(b)[None] * b / 1.05 / lodret ** .5; k = np.hypot(fx, fy); k[0, 0] = 1
    q = np.real(np.fft.ifft2(np.fft.fft2(r.standard_normal((a, b))) / k ** p * (k > .9))); q = (q - np.percentile(q, 1.5)) / (np.percentile(q, 98.5) - np.percentile(q, 1.5)); q = np.clip(q, 0, 1).astype(f32); np.save(f, q); return q
def _rul(A, dx, dy, sk=1.): return cv2.warpAffine(A, f32([[sk, 0, dx], [0, sk, dy]]), (w4, h4), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_WRAP)
def roeg4(t, seed=1, fart=1.): a = _rul(_roeg(seed), 40 + 9 * fart * t, 100 * seed + 16 * fart * t, .85); b = _rul(_roeg(seed + 1), 300 - 14 * fart * t, 26 * fart * t, 1.25); return np.clip(.62 * a + .48 * b, 0, 1)
op = lambda q: cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)
ned = lambda q: cv2.resize(q, (w4, h4), interpolation=cv2.INTER_AREA)
class K:
    """ét billede: E = lyset, der rammer kameraet. Lagene males bagfra og frem"""
    def __init__(s, t, bund=.34, kilder=(), straaler=(), roeg=1., seed=1, fart=1., v=None, top=.75):
        s.t = t; n = s.n = roeg4(t, seed, fart); q = (1 - roeg) * .55 + roeg * n; E = bund * (.30 + 1.45 * q) * (top + (1 - top) * ss(100, 900, Y4))
        for k in kilder:
            x, y, rx, ry, st = k[:5]; ru = k[5] if len(k) > 5 else 1.5; bl = k[6] if len(k) > 6 else .20; d = np.sqrt(((X4 - x) / rx) ** 2 + ((Y4 - y) / ry) ** 2) + ru * (n - .5); E = E + st * (.7 + .6 * q) / (1 + np.exp(np.clip((d - 1) / bl, -30, 30))) + st * .11 * np.exp(-d * 1.5)
        for x, y, gr, br, st in straaler:
            a = np.radians(gr); dx, dy = X4 - x, Y4 - y; l = dx * np.sin(a) + dy * np.cos(a); tv = dx * np.cos(a) - dy * np.sin(a); b_ = 12 + np.tan(np.radians(br)) * np.maximum(l, 0); E = E + st * (l > 0) * np.exp(-(tv / b_) ** 2 * 1.6) * (.35 + 1.1 * q) * np.exp(-np.maximum(l, 0) / 1500) * np.clip(l / 60, 0, 1) + st * 1.6 * np.exp(-(dx * dx + dy * dy) / 46. ** 2)
        s.E = op(E.astype(f32)); s.V = np.clip(ss(.42, 1.0, X4 / W) + .7 * (n - .5), 0, 1).astype(f32) if v is None else np.clip(v + .5 * (n - .5), 0, 1).astype(f32); s.over = []; s.eks = 1.
    def dis(s, styrke=.10, gul=1250, bund=1720): q = cv2.GaussianBlur(ned(s.E), (0, 0), 16); return op(np.minimum(q, 3.) * styrke * (1 - ss(gul, bund, Y4)) + .012)
    def bag(s, m, dis=.10, gul=1250, bund=1720):
        """læg noget sort foran: m = hvor meget lys der slipper forbi (1 = intet foran)"""
        d = s.dis(dis, gul, bund); s.E = s.E * m + d * (1 - m); return s
    def ting(s, L, a): s.E = s.E * (1 - a) + L * a if L.ndim == 2 else s.E; return s
    def farve(s, rgb, a): s.over.append((rgb, a)); return s
# ---------------------------------------------------------------- publikum
@lru(12)
def _mm(n): return np.load(ROD + f'mat/{n}.npy', mmap_mode='r')
@lru(12)
def _pf(n, lo=.16, hi=.7):
    from forbered import matte
    I = cv2.imread(ROD + f'pex/{n}.jpg', 0).astype(f32) / 255; I = cv2.resize(I, (1280, int(1280 * I.shape[0] / I.shape[1])), interpolation=cv2.INTER_AREA); return matte(I, lo, hi)
def publikum(k, navn, ts, y=900, sk=1.85, x=.5, top=.2, spejl=False, slor=(0, 5), fart=1., dis=.10, rot=0., dy=0., gul=1250, hop=0., lo=None, vid=60):
    """navn = matte fra mat/ eller pex/. Billedrækken `top` (0-1) lander på y, og alt over den er frit lys. x = hvilken del af bredden der er midt i billedet"""
    if not isinstance(navn, str): M = navn
    elif navn[0] == 'm': A = _mm(navn); q = ts * fart * 30; q = q % (len(A) - 1.01); i = int(q); g = q - i; M = A[i].astype(f32) / 255; M = M * (1 - g) + A[i + 1].astype(f32) / 255 * g if g > .02 else M
    else: M = _pf(navn, *(lo or (.16, .7)))
    h, w = M.shape; Mx = f32([[(-1 if spejl else 1) * sk, 0, 540 - (-1 if spejl else 1) * sk * x * w], [0, sk, y - sk * top * h + dy - hop]])
    if rot: R = cv2.getRotationMatrix2D((540, 1500), rot, 1); Mx = (R @ np.vstack([Mx, [0, 0, 1]])).astype(f32)
    U = cv2.warpAffine(M, Mx, (W, H), flags=cv2.INTER_CUBIC if sk > 1.2 else cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=0); yb = y - sk * top * h + dy - hop + sk * h
    f = 1 - ss(y + dy - hop - vid, y + dy - hop + vid, Y_); U = np.clip(U, 0, 1) * (1 - f) + f
    if slor[0] or slor[1]: U = cv2.GaussianBlur(U, (0, 0), sigmaX=max(.3, slor[0]), sigmaY=max(.3, slor[1]))
    k.bag(U, dis, gul); return U
def haender(k, L, s=2.2, dis=.12, gul=1500, tone=0., kun=False):
    """3D-hænder i silhuet. L = [han(PEG, x, y, st, rx, ry, rz, spejl), ...]. Giver masken tilbage"""
    from mur import skygge
    m = skygge(L, s, s * 1.6, .5, kun=kun); k.bag(m, dis, gul); return 1 - m
# ---------------------------------------------------------------- ordene er selve lyset
@lru(400)
def _ordm(o, st, font='anton', sp=0.):
    f = skia.Font(_tf(font), st); f.setEdging(skia.Font.Edging.kAntiAlias); b = bredde(o, st, font, sp); m = int(st * .12) + 6; S = skia.Surface(int(b) + 2 * m, int(st * 1.34) + 2 * m); c = S.getCanvas(); c.clear(0); x = m; p = skia.Paint(AntiAlias=True, Color=0xffffffff)
    for ch in o: c.drawString(ch, x, m + st * 1.02, f, p); x += f.measureText(ch) + sp * st
    return S.toarray()[..., 3].astype(f32) / 255, m, m + st * 1.02
from lys import _tf
class Rk:
    """en række ord. ord = [(tekst, tændes)], til = slukkes. y = grundlinjen"""
    def __init__(s, y, st, ord_, til, x=540, sort=False, svag=.13, fra=-9, styrke=1., fyld=None, font='anton', maks=960, mellem=.23, straaler=1., sp=0.):
        b = lambda q: sum(bredde(o, q, font, sp) for o, _ in ord_) + mellem * q * (len(ord_) - 1); s.st = st = float(round(min(st, st * maks / b(st)), 1)); s.y, s.ord, s.til, s.sort, s.svag, s.fra, s.styrke, s.fyld, s.font, s.sp, s.str = y, ord_, til, sort, svag, fra, styrke, fyld, font, sp, straaler; s.x0 = x - b(st) / 2; s.pos = []; q = s.x0
        for o, _ in ord_: w = bredde(o, st, font, sp); s.pos.append((q, w)); q += w + mellem * st
def _env(t, t0, til, svag, fra):
    if t < t0 - .05: a = svag * ud(d_(t, fra, fra + .12))
    else: k = d_(t, t0 - .05, t0 + .02); a = mix(svag, 1., k) * (1 + 1.1 * np.exp(-max(0, t - t0) * 9))
    return a if t < til else a * np.exp(-(t - til) * 40) * (1 if t < til + .055 else 0)
def staa(top, *R, luft=30):
    """rækker under hinanden med lige meget luft. Å og É får plads til deres streg"""
    y = top
    for r in R: y += KAP * r.st + (.20 * r.st if any(c in 'ÅÉ' for o, _ in r.ord for c in o) else 0); r.y = y; y += luft
    return list(R)
def ordlys(k, rk, t, px=540, py=None, raek=.55, glod=1., sluk=None):
    """tænd ordene i lyset. px, py = pæren bag bogstaverne: strålerne går væk fra den. sluk(i_række, i_ord) -> 0-1 dæmper ét ord"""
    A = np.zeros((H, W), f32); S = np.zeros((H, W), f32); B4 = np.zeros((h4, w4), f32)
    for r in rk:
        if r.sort: continue
        v = blod(d_(t, r.fra, r.fra + .08)) * (1 - blod(d_(t, r.til, r.til + .12))); dx = np.maximum(np.maximum(r.x0 - X4, X4 - (r.pos[-1][0] + r.pos[-1][1])), 0); dy = np.maximum(np.maximum(r.y - KAP * r.st - Y4, Y4 - r.y), 0); d = np.hypot(dx, dy) + 110 * (k.n - .5); B4 = np.maximum(B4, v * (1 - ss(0, 210, d)))
    if B4.max() > 0: b = op(B4.astype(f32)); k.E = k.E * (1 - b) + b * (.50 * k.E / (k.E + .42))
    for i, r in enumerate(rk):
        for j, ((o, t0), (x, w)) in enumerate(zip(r.ord, r.pos)):
            e = _env(t, t0, r.til, r.svag, r.fra) * r.styrke
            if sluk: e *= sluk(i, j)
            if e < .004: continue
            m, mx, my = _ordm(o, r.st, r.font, r.sp); X0, Y0 = int(round(x - mx)), int(round(r.y - my)); a, b, c, d = max(0, X0), max(0, Y0), min(W, X0 + m.shape[1]), min(H, Y0 + m.shape[0])
            if c <= a or d <= b: continue
            q = m[b - Y0:d - Y0, a - X0:c - X0]
            if r.fyld is not None: q = q * (.10 + .90 * r.fyld(t, X_[b:d, a:c], Y_[b:d, a:c], r))
            (S if r.sort else A)[b:d, a:c] = np.maximum((S if r.sort else A)[b:d, a:c], q * e)
    if S.any(): k.E *= np.exp(-3.4 * S)
    if A.any():
        q = ned(A); g = cv2.GaussianBlur(q, (0, 0), 2.2) * .16 + cv2.GaussianBlur(q, (0, 0), 15) * .30; st = q.copy(); cy = (py if py is not None else np.mean([r.y for r in rk]) - 160) / 4; cx = px / 4; s_ = raek / 32
        for i in range(5): z = 1 / (1 + s_ * 2 ** i); st = .5 * st + .5 * cv2.warpAffine(st, f32([[z, 0, cx * (1 - z)], [0, z, cy * (1 - z)]]), (w4, h4), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP) * (.97 - .05 * i)
        k.E = k.E * (1 - .9 * np.clip(A, 0, 1)) + 3.1 * A + op((g + st * .62) * glod * (.35 + 1.2 * k.n)) * (1 - .8 * np.clip(A, 0, 1)); k.E = np.maximum(k.E, 0)
    return A
# ---------------------------------------------------------------- fotos som lys: kæmpeskærm bag publikum
@lru(16)
def _foto(f): return cv2.imread(ROD + f)[..., ::-1].astype(f32) / 255
@lru(16)
def _fotog(f, lo=.02, hi=.9, gam=1.15): g = _foto(f) @ LUM; return np.clip((g - lo) / (hi - lo), 0, 1) ** gam
def paa_plads(A, x0, y0, sk, kant=0.): return cv2.warpAffine(A, f32([[sk, 0, x0], [0, sk, y0]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=kant)
@lru(8)
def _led(p=9):
    u, v = (X_ % p) / p - .5, (Y_ % p) / p - .5; return (.80 + .44 * np.exp(-(u * u + v * v) / .085)).astype(f32)
def storskaerm(k, foto, sx, sy, sk, r=(0, 380, 1080, 1330), styrke=2.0, p=8, tone=(.03, .9, 1.25), dug=.35, bort=0., kant=240, spejl=False):
    """foto (0-1 lysstyrke) på en LED-væg i røgen. (sx, sy) i fotoet lander midt på feltet r. kant = hvor blødt billedet går over i røgen foroven"""
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2; F = _fotog(foto, *tone); F, sx = (F[:, ::-1], F.shape[1] - sx) if spejl else (F, sx); G = paa_plads(np.ascontiguousarray(F), cx - sx * sk, cy - sy * sk, sk); h, w = F.shape; yt, yb = max(r[1], cy - sy * sk), min(r[3], cy + (h - sy) * sk); xv, xh = cx - sx * sk, cx + (w - sx) * sk
    m = ss(yt, yt + kant, Y_) * (1 - ss(yb - 130, yb, Y_)) * (ss(xv, xv + 160, X_) if xv > -20 else 1) * (1 - ss(xh - 160, xh, X_) if xh < W + 20 else 1); n = op(k.n); m = np.clip(m * (1.15 - .5 * dug * n), 0, 1); G = G * _led(p) if p else G
    k.E = k.E * (1 - m) + m * (G * styrke * (1 - bort) + .03 + k.E * dug * .5); k.E += op(cv2.GaussianBlur(ned(G * m), (0, 0), 22) * .15 * styrke * (1 - bort)); return m
def tegn(fn):
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); fn(c); a = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; return a[..., :3], a[..., 3]
# ---------------------------------------------------------------- fremkald: lys -> coverets farver, slør, korn
@lru(1)
def _vg(): r = np.hypot((X_ - 540) / 1000, (Y_ - 900) / 1420); return (1 - .55 * np.clip(r - .30, 0, 1) ** 1.35).astype(f32)
def fremk(k, ryst=0., slor=1.2, varm=0.):
    E = k.E * k.eks
    if slor or ryst: E = cv2.GaussianBlur(E, (0, 0), sigmaX=max(.4, slor), sigmaY=max(.4, slor + ryst))
    q = ned(np.minimum(E, 4)); E = E * .93 + op(cv2.GaussianBlur(np.maximum(q - .9, 0), (0, 0), 9) * .16 + cv2.GaussianBlur(np.maximum(q - .5, 0), (0, 0), 34) * .13); g = 1 - np.exp(-np.maximum(E, 0) * _vg()); k.g = g
    i = np.clip(g * 1023, 0, 1023).astype(np.int32); v = op(np.clip(k.V + varm, 0, 1))[..., None]; I = np.take(V_LUT[0], i, 0) * (1 - v) + np.take(V_LUT[1], i, 0) * v
    for rgb, a in k.over: I = I * (1 - a[..., None]) + rgb
    return I
@lru(1)
def _korn():
    r = np.random.default_rng(3); A = r.standard_normal((2300, 1400)).astype(f32); A = cv2.GaussianBlur(A, (0, 0), .8) * 2. + cv2.GaussianBlur(r.standard_normal(A.shape).astype(f32), (0, 0), 1.7) * 2.2; return A / A.std()
def korn(I, n, st=.034):
    r = np.random.default_rng(n); a, b = r.integers(0, 370), r.integers(0, 310); g = _korn()[a:a + H, b:b + W]; l = I @ LUM; return np.clip(I + (g * st * (.42 + 1.1 * np.sqrt(np.clip(l, 0, 1)) * (1.25 - l)))[..., None] * f32((1., .92, .88)), 0, 1)

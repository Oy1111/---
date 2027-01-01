"""RIGTIGT LYS PÅ RIGTIGE BILLEDER (brugeren 2026-12-24 kl. 09.48). Alt regnes i lineært lys (float32, 1.0 = hvid) og bliver først til et billede i fremkald().

    M = Mat('asphalt_02', 1.6)                       ægte materiale: farve, normaler, ruhed, højde. 1.6 = hvor mange gange det gentages på tværs af billedet
    B = flade(M, lamper=[Lampe(300, 200, 700, (1, .8, .5), 9)])     fladen set lige oppefra under lamper. (x, y, højde over fladen i pixels, farve, styrke, radius)
    fremkald(B, t, ...)                              kamera: eksponering, glød, filmkurve, korn i de lyse flader, mørke kanter
    skrift(I, linjer, t)                             den rene skrift fra referencerne: Anton, ét ord ad gangen, næste ord svagt gråt, stort nøgleord
    Vand(b, h, draaber)                              rigtige bølger (bølgeligningen) i en bakke, en pyt eller et hav
"""
import os, sys, math, functools, numpy as np, cv2, skia, numba as nb
cv2.setNumThreads(1)
W, H = 1080, 1920; FPS = 30
HENT = os.environ.get('LYS_HENT', os.path.join(os.environ.get('LYS_ROD', os.getcwd()), 'hent'))
f32 = np.float32
kl = lambda x, a=0., b=1.: a if x < a else b if x > b else x
d_ = lambda t, a, b: kl((t - a) / (b - a)) if b != a else float(t >= a)
blod = lambda x: (lambda q: q * q * (3 - 2 * q))(kl(x))
ud = lambda x: 1 - (1 - kl(x)) ** 3
ind = lambda x: kl(x) ** 3
mix = lambda a, b, k: a + (b - a) * k
def slag(t, tider, fald=7.):
    """1 på hvert slag, og så falder det"""
    v = [t - s for s in tider if t >= s]; return math.exp(-fald * min(v)) if v else 0.
def lin(I): return np.power(np.clip(I.astype(f32) / 255., 0, 1), 2.2)
def srgb(L): return np.power(np.clip(L, 0, 1), 1 / 2.2)
def hx(s): s = s.lstrip('#'); return tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4))
def hxl(s): return tuple(v ** 2.2 for v in hx(s))
def bloed(I, s):
    """hurtigt gaussisk slør. Store slør regnes på et mindre billede"""
    if s <= 0: return I
    if s < 7: return cv2.GaussianBlur(I, (0, 0), s)
    k = max(2, int(s / 3.5)); h, w = I.shape[:2]; q = cv2.resize(I, (max(2, w // k), max(2, h // k)), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q, (0, 0), s / k), (w, h), interpolation=cv2.INTER_CUBIC)
@functools.lru_cache(4)
def gitter(w=W, h=H): y, x = np.mgrid[0:h, 0:w].astype(f32); return x + .5, y + .5
# ---------------------------------------------------------------- støj
@functools.lru_cache(32)
def stoej(w, h, stor, seed=1, okt=4):
    """blød støj fra 0 til 1 (gentager sig ikke)"""
    r = np.random.default_rng(seed); O = np.zeros((h, w), f32); a = 1.; s = 0.
    for i in range(okt):
        k = max(2., stor / 2 ** i); q = r.random((int(h / k) + 4, int(w / k) + 4)).astype(f32); O += a * cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[:h, :w]; s += a; a *= .5
    O /= s; lo, hi = np.percentile(O, (1, 99)); return np.clip((O - lo) / (hi - lo), 0, 1).astype(f32)
# ---------------------------------------------------------------- materialer
class Mat:
    """ægte materiale fra Poly Haven. gang = gentagelser på tværs af billedet, dx/dy = forskydning, buk = hvor stærkt overfladen er buet"""
    def __init__(s, navn, gang=1., w=W, h=H, dx=0., dy=0., rot=0., buk=1., farve=None, ruhed=None):
        L = lambda n: cv2.imread(f'{HENT}/t/{navn}_{n}.jpg', cv2.IMREAD_COLOR if n in ('diff', 'nor') else cv2.IMREAD_GRAYSCALE) if os.path.exists(f'{HENT}/t/{navn}_{n}.jpg') else None
        if L('diff') is None or L('nor') is None:
            raise SystemExit(f"\nMaterialet {navn} mangler i {HENT}/t. Hent det først:\n  python3 {os.path.join(os.path.dirname(os.path.realpath(__file__)), 'hent.py')} {HENT} {'acg' if navn[-3:].isdigit() and navn[:1].isupper() else 'tex'}:{navn}\n")
        def laeg(I):
            n = I.shape[0]; z = w / gang / n; M = cv2.getRotationMatrix2D((0, 0), rot, 1 / z); M[:, 2] += (dx * n, dy * n)
            if z < .8: k = 1 / max(1., .8 / z); I = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); M = M * k
            return cv2.warpAffine(I, M.astype(f32), (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_WRAP)
        s.farve = lin(laeg(L('diff')))[..., ::-1].copy(); n = laeg(L('nor')).astype(f32)[..., ::-1] / 127.5 - 1; n[..., 1] *= -1                       # y nedad som i billedet
        if rot: a = math.radians(rot); nx, ny = n[..., 0].copy(), n[..., 1].copy(); n[..., 0], n[..., 1] = math.cos(a) * nx + math.sin(a) * ny, -math.sin(a) * nx + math.cos(a) * ny
        n[..., :2] *= buk; s.n = n / np.linalg.norm(n, axis=2, keepdims=True); r = L('rough'); s.ru = laeg(r).astype(f32) / 255 if r is not None else np.full((h, w), .7, f32); q = L('disp'); s.hoej = laeg(q).astype(f32) / 255 if q is not None else np.full((h, w), .5, f32)
        q = L('ao'); s.ao = laeg(q).astype(f32) / 255 if q is not None else np.ones((h, w), f32)
        if farve is not None: s.farve = s.farve * f32(farve)
        if ruhed is not None: s.ru = np.clip(s.ru * ruhed, .03, 1)
class Lampe:
    def __init__(s, x, y, z, farve=(1, 1, 1), styrke=1., fald=None): s.x, s.y, s.z, s.farve, s.styrke, s.fald = x, y, z, f32(farve), styrke, fald or z
@nb.njit(fastmath=True, cache=True)
def _lys(N, ru, X, Y, lx, ly, lz, fald, oejez, F0, D, S):
    h, w = ru.shape
    for i in range(h):
        for j in range(w):
            dx = lx - X[i, j]; dy = ly - Y[i, j]; r2 = dx * dx + dy * dy + lz * lz; il = 1 / math.sqrt(r2); dx *= il; dy *= il; dz = lz * il; nx = N[i, j, 0]; ny = N[i, j, 1]; nz = N[i, j, 2]
            nl = nx * dx + ny * dy + nz * dz
            if nl <= 0: D[i, j] = 0.; S[i, j] = 0.; continue
            a = fald * fald / r2; vx = 540. - X[i, j]; vy = 960. - Y[i, j]; iv = 1 / math.sqrt(vx * vx + vy * vy + oejez * oejez); vx *= iv; vy *= iv; vz = oejez * iv
            hx = dx + vx; hy = dy + vy; hz = dz + vz; ih = 1 / math.sqrt(hx * hx + hy * hy + hz * hz); nh = max(0., (nx * hx + ny * hy + nz * hz) * ih); vh = max(0., (vx * hx + vy * hy + vz * hz) * ih); nv = max(.05, nx * vx + ny * vy + nz * vz)
            al = max(.03, ru[i, j]) ** 2; a2 = al * al; q = nh * nh * (a2 - 1) + 1; dg = a2 / (math.pi * q * q); k = al * .5; g = 1 / ((nl * (1 - k) + k) * (nv * (1 - k) + k)) * .25; fr = F0 + (1 - F0) * (1 - vh) ** 5
            D[i, j] = nl * a; S[i, j] = dg * g * fr * nl * a
def flade(M, lamper, rum=(.02, .02, .025), blank=1., F0=.04, oeje=2600., skygge=None, xy=None):
    """fladen under lamperne. skygge = 0-1-billede (eller ét pr. lampe), hvor lyset ikke når ned"""
    h, w = M.ru.shape; X, Y = xy or gitter(w, h); O = M.farve * f32(rum) * M.ao[..., None]
    for i, l in enumerate(lamper):
        if l.styrke <= 0: continue
        D, S = np.empty((h, w), f32), np.empty((h, w), f32); _lys(M.n.astype(f32), M.ru.astype(f32), X, Y, float(l.x), float(l.y), float(l.z), float(l.fald), float(oeje), F0, D, S); D *= .5 + .5 * M.ao; k = skygge[i] if isinstance(skygge, (list, tuple)) else skygge
        if k is not None: D *= k; S *= k
        O += (M.farve * D[..., None] + np.minimum(S, 12)[..., None] * blank) * l.farve * l.styrke
    return O
# ---------------------------------------------------------------- vand: bølgeligningen, regnet ud på forhånd for hele klippet
@nb.njit(fastmath=True, cache=True)
def _boelge(u, v, A, c2, brems, n):
    h, w = u.shape
    for _ in range(n):
        for i in range(1, h - 1):
            for j in range(1, w - 1):
                if A[i, j] <= 0: continue
                k = u[i, j]; a = u[i - 1, j] if A[i - 1, j] > 0 else k; b = u[i + 1, j] if A[i + 1, j] > 0 else k; q = u[i, j - 1] if A[i, j - 1] > 0 else k; d = u[i, j + 1] if A[i, j + 1] > 0 else k
                v[i, j] = (v[i, j] + c2 * (a + b + q + d - 4 * k)) * brems
        for i in range(1, h - 1):
            for j in range(1, w - 1):
                if A[i, j] > 0: u[i, j] += v[i, j]
def vand(navn, w, h, sek, draaber, maske=None, fart=.32, brems=.992, trin=6, skala=2, forvarm=0., rute='/tmp'):
    """hele klippets bølger som et arkiv (N, h/skala, w/skala) i pixels højde. draaber = [(tid, x, y, radius, styrke)]"""
    f = f'{rute}/{navn}.npy'
    if os.path.exists(f): return np.load(f, mmap_mode='r')
    hh, ww = h // skala, w // skala; u, v = np.zeros((hh, ww), f32), np.zeros((hh, ww), f32); A = np.ones((hh, ww), f32) if maske is None else cv2.resize(maske.astype(f32), (ww, hh), interpolation=cv2.INTER_AREA) > .5; A = A.astype(f32)
    n = int(round(sek * FPS)); ind_ = int(forvarm * FPS); O = np.lib.format.open_memmap(f + '.tmp.npy', 'w+', np.float16, (n, hh, ww)); y, x = np.mgrid[0:hh, 0:ww].astype(f32)
    for i in range(-ind_, n):
        for s in range(trin):
            ta, tb = (i + s / trin) / FPS, (i + (s + 1) / trin) / FPS
            for (t, dx, dy, r, k) in draaber:
                for tt in ((t, t - sek) if forvarm else (t,)):
                    if ta <= tt < tb: q = ((x - dx / skala) ** 2 + (y - dy / skala) ** 2) / (2 * (r / skala) ** 2); v += -k * (1 - q) * np.exp(-np.minimum(q, 40)) * A          # lige meget op som ned: rene ringe og ingen bule
            _boelge(u, v, A, fart, brems, 1)
        if i >= 0: O[i] = u
    O.flush(); os.replace(f + '.tmp.npy', f); return np.load(f, mmap_mode='r')
def haeld(u, w=W, h=H):
    """hældningen af vandet i fuld størrelse: (dx, dy)"""
    q = cv2.resize(np.asarray(u, f32), (w, h), interpolation=cv2.INTER_CUBIC); q = cv2.GaussianBlur(q, (0, 0), 1.2); return cv2.Sobel(q, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(q, cv2.CV_32F, 0, 1, ksize=3) / 8
# ---------------------------------------------------------------- lag
def laeg(B, I, a, x=0, y=0):
    """I (lineært lys) oven på B med alfa a. x, y = øverste venstre hjørne"""
    h, w = a.shape[:2]; x, y = int(round(x)), int(round(y)); x0, y0, x1, y1 = max(0, x), max(0, y), min(B.shape[1], x + w), min(B.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return B
    q = a[y0 - y:y1 - y, x0 - x:x1 - x, None]; B[y0:y1, x0:x1] = B[y0:y1, x0:x1] * (1 - q) + I[y0 - y:y1 - y, x0 - x:x1 - x] * q; return B
def skygge_af(a, dx, dy, s, moerk=.7):
    """skyggen fra et lag: forskudt og sløret. Giver et 0-1-billede, der ganges på lyset"""
    q = cv2.warpAffine(a.astype(f32), f32([[1, 0, dx], [0, 1, dy]]), (a.shape[1], a.shape[0])); return 1 - moerk * np.clip(bloed(q, s), 0, 1)
def whip(I, k, vandret=True, frem=1.):
    """whip-pan: k = 0-1 hvor hurtigt kameraet slår over (bevægelsessløring)"""
    n = int(3 + 260 * k)
    if n < 5: return I
    return cv2.blur(I, (n, 1) if vandret else (1, n), borderType=cv2.BORDER_REFLECT)
# ---------------------------------------------------------------- kameraet
@functools.lru_cache(2)
def _korn(): r = np.random.default_rng(5); q = r.standard_normal((1200, 1200)).astype(f32); g = .72 * cv2.GaussianBlur(q, (0, 0), .75) * 1.9 + .28 * cv2.GaussianBlur(r.standard_normal((1200, 1200)).astype(f32), (0, 0), 1.8) * 4.; return g / g.std()
@functools.lru_cache(8)
def _vig(w, h, k): x, y = gitter(w, h); r = np.hypot((x - w / 2) / (w * .80), (y - h / 2) / (h * .66)); return (1 - k * np.clip(r - .28, 0, 1) ** 1.6)[..., None].astype(f32)
def film(x):
    """filmkurve: løftet sort, blød top"""
    a, b, c, d, e = 2.51, .03, 2.43, .59, .14; return np.clip(x * (a * x + b) / (x * (c * x + d) + e), 0, 1)
def fremkald(L, t, eks=1., gloed=.10, graense=.75, korn=.045, vig=.75, sort=.012, tone=None, maet=1., stoev=0.):
    """lineært lys -> billede (0-1, sRGB). tone = ((skygger rgb), (lyse rgb)) som små farveskift"""
    korn = korn * .68          # målt: referencerne har mindre korn, end man tror
    h, w = L.shape[:2]; L = L * eks
    if gloed > 0:
        lys = np.maximum(L - graense, 0); lys = np.minimum(lys, 6); q = cv2.resize(lys, (w // 4, h // 4), interpolation=cv2.INTER_AREA); G = .5 * cv2.GaussianBlur(q, (0, 0), 5) + .32 * bloed(q, 18) + .18 * bloed(q, 52); L = L + gloed * 3 * cv2.resize(G, (w, h), interpolation=cv2.INTER_LINEAR)
    L = L * _vig(w, h, vig); I = np.power(film(L * .72), 1 / 2.2)
    if maet != 1: g = (I @ f32((.299, .587, .114)))[..., None]; I = g + (I - g) * maet
    if tone is not None: g = (I @ f32((.299, .587, .114)))[..., None]; I = I + (1 - g) ** 2 * f32(tone[0]) + g * f32(tone[1])
    if korn > 0:
        r = np.random.default_rng(int(round(t * FPS)) * 7919 + 13); K = _korn(); a, b = r.integers(0, 1200, 2); G = np.roll(K, (a, b), (0, 1)); G = np.tile(G, (h // 1200 + 1, w // 1200 + 1))[:h, :w]; g = I @ f32((.299, .587, .114)); I = I + (korn * G * (.16 + 1.6 * np.sqrt(np.clip(g, 0, 1)) * (1.12 - g)))[..., None]
    return np.clip(sort + I * (1 - sort), 0, 1)
def gem(I, f): cv2.imwrite(f, (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8))
# ---------------------------------------------------------------- skriften: Anton, ét ord ad gangen
TTF = os.environ.get('LYS_TTF', os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', 'ting', 'ttf'))
@functools.lru_cache(8)
def _tf(n='anton'): return skia.Typeface.MakeFromFile(f'{TTF}/{n}.ttf')
@functools.lru_cache(2)
def _papir():
    q = stoej(1400, 1500, 5, 3, 3); g = stoej(1400, 1500, 90, 4, 3); return (.89 + .11 * q) * (.92 + .08 * g)
@functools.lru_cache(4096)
def _ordlag(o, st, seed, skaev, font, sp):
    """ét ord som (billede 0-1 med maske, bredde). Hvert bogstav står en anelse skævt"""
    f = skia.Font(_tf(font), st); f.setSubpixel(True); r = np.random.default_rng(abs(hash((o, seed))) % 2 ** 32 if False else sum(ord(c) * (i + 7) for i, c in enumerate(o)) + seed); B = [f.measureText(c) for c in o]; b = sum(B) + sp * st * (len(o) - 1); P_ = int(st * .30) + 4; w, h = int(b + 2 * P_), int(st * 1.42 + 2 * P_); S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); x = P_; p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); bund = P_ + st * 1.12
    for ch, bb in zip(o, B): c.save(); c.translate(x + bb / 2, bund - st * .38); c.rotate(float(r.normal(0, skaev))); c.translate(-bb / 2, st * .38 + float(r.normal(0, st * .006))); c.drawString(ch, 0, 0, f, p); c.restore(); x += bb + sp * st
    a = S.toarray()[..., 3].astype(f32) / 255; return a, b, P_, bund
def bredde(s, st, font='anton', sp=0.): f = skia.Font(_tf(font), st); return sum(f.measureText(c) for c in s) + sp * st * (len(s) - 1)
CREME = (.955, .925, .855)
KAP = .885        # versalernes højde i Anton (af skriftstørrelsen)
def stak(y, *rk, luft=26):
    """linjer under hinanden uden at røre hinanden. y = toppen af den første. rk = Linje-argumenter som dict(ord=, st=, til=, ...)"""
    U = []
    for k in rk: k = dict(k); o_ = k.pop('ord'); st = k.pop('st'); lu = k.pop('luft', luft); q = Linje(o_, 0, st, k.pop('til'), **k); y += ((lu + (.20 * q.st if any(c in 'ÅÁÉÍÓÚ' for o__, _ in o_ for c in o__) else 0)) if U else 0) + KAP * q.st; q.y = y; U.append(q)          # plads til bollen over Å
    return U
class Linje:
    """ord = [(ord, tid)], st = skriftstørrelse, y = grundlinjens plads. farve pr. ord kan sættes med f={'ORD': (r, g, b)}. ind = 'ton' | 'slag'"""
    def __init__(s, ord_, y, st, til, farve=CREME, f=None, x=540, ind='ton', fra=None, sp=0., mellem=.24, max=960, gloed=None, font='anton', venter=.13, skaev=.55, venstre=None):
        s.ord, s.y, s.til, s.farve, s.f, s.x, s.ind, s.sp, s.gl, s.font, s.venter, s.skaev = ord_, y, til, farve, f or {}, x, ind, sp, gloed or {}, font, venter, skaev
        b = lambda q: sum(bredde(o, q, font, sp) for o, _ in ord_) + q * mellem * (len(ord_) - 1); s.st = st = min(st, st * max / b(st)); s.b = b(st); s.mellem = st * mellem; s.fra = fra if fra is not None else ord_[0][1] - .25; s.venstre = venstre
def skrift(I, linjer, t, skygge=.75, papir=.8, lys=None, falm=.30, kast=None):
    """tegner linjerne på I (0-1, sRGB). lys = 0-1-billede eller tal: hvor meget lys der falder på bogstaverne. kast = (dx, dy, slør, styrke): skarp slagskygge, som når bogstaverne ligger i solen"""
    h, w = I.shape[:2]
    for q in linjer:
        if t < q.fra - .02 or t > q.til + falm: continue
        ve = 1 - d_(t, q.til, q.til + falm); x = q.x - q.b / 2 if q.venstre is None else q.venstre
        for i, (o, t0) in enumerate(q.ord):
            b = bredde(o, q.st, q.font, q.sp); k = d_(t, t0 - .035, t0 + (.10 if q.ind == 'ton' else .07)); frem = q.venter * d_(t, q.fra, q.fra + .2) * (1 if q.venter else 0); sk = 1.; vx = 1.; dy = 0.; slor = 0.
            if q.ind == 'ton': dy = (1 - ud(k)) * q.st * .06
            elif q.ind == 'vend': vx = -math.cos(math.pi * blod(d_(t, t0 - .06, t0 + .16)))          # ordet vender vrangen ud
            elif k > 0: sk = 1 + .16 * (1 - ud(k)) ** 2 + .012 * math.sin(9 * (t - t0)) * math.exp(-4 * max(0, t - t0))
            al = mix(frem, 1., k); fv = f32(q.f.get(o, q.farve))
            if k <= 0 and q.ind != 'vend': fv = f32((.62, .62, .62))
            if ve < 1: al *= ve ** 1.3; fv = mix(fv, f32((.5, .5, .5)), min(1, 1.6 * (1 - ve))); slor = 5 * (1 - ve); dy -= 16 * (1 - ve) ** 2 * (q.st / 110)
            if al > .004:
                a, _, P_, bund = _ordlag(o, float(round(q.st, 2)), i, q.skaev, q.font, q.sp); hh, ww = a.shape; cx, cy = x + b / 2, q.y - q.st * .38 + dy
                sx = sk * (vx if abs(vx) > .03 else .03); M = f32([[sx, 0, cx - sx * ww / 2], [0, sk, cy - sk * (bund - q.st * .38)]]); m = int(q.st * .35) + 24; x0, y0, x1, y1 = max(0, int(cx - sk * ww / 2) - m), max(0, int(cy - sk * hh / 2) - m), min(w, int(cx + sk * ww / 2) + m), min(h, int(cy + sk * hh / 2) + m)
                if x1 > x0 and y1 > y0:
                    M[:, 2] -= (x0, y0); A = cv2.warpAffine(a, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); A = cv2.GaussianBlur(A, (0, 0), slor) if slor > .3 else A; U = I[y0:y1, x0:x1]
                    if skygge and k > 0: g = np.clip(bloed(A, max(3, q.st * .055)) * 1.15, 0, 1); g = cv2.warpAffine(g, f32([[1, 0, 0], [0, 1, q.st * .035]]), (g.shape[1], g.shape[0])); U *= (1 - skygge * al * .8 * g)[..., None]
                    if kast and k > 0: g = cv2.warpAffine(A, f32([[1, 0, kast[0]], [0, 1, kast[1]]]), (A.shape[1], A.shape[0])); U *= (1 - kast[3] * al * bloed(g, kast[2]))[..., None]
                    if o in q.gl and k > 0: g = bloed(A, q.st * .16) + .6 * bloed(A, q.st * .42); U += (g * al * .55)[..., None] * f32(q.gl[o])
                    p = 1 - papir * (1 - _papir()[(y0 + 7) % 200:(y0 + 7) % 200 + (y1 - y0), 40:40 + (x1 - x0)]) if papir else 1.
                    F = fv * (np.asarray(p)[..., None] if papir else 1.)
                    if lys is not None: F = F * (lys[y0:y1, x0:x1, None] if isinstance(lys, np.ndarray) and lys.ndim == 2 else lys)
                    q_ = (A * al)[..., None]; I[y0:y1, x0:x1] = U * (1 - q_) + F * q_
            x += b + q.mellem
    return np.clip(I, 0, 1, out=I)
def _rgba(S): a = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; return a
def maerkat(I, s, t, til=4., y=1535, fra=0.):
    """den sorte note de første sekunder"""
    a = d_(t, fra, fra + .25) * (1 - d_(t, til - .3, til))
    if a <= 0: return I
    f = skia.Font(_tf('inter-600'), 40); b = f.measureText(s); S = skia.Surface(int(b) + 88, 96); c = S.getCanvas(); c.clear(0); c.drawRoundRect(skia.Rect.MakeXYWH(4, 6, b + 80, 84), 22, 22, skia.Paint(AntiAlias=True, Color=0xE8101010)); c.drawString(s, 44, 62, f, skia.Paint(AntiAlias=True, Color=0xFFF6F6F6)); q = _rgba(S); x, y = int(W / 2 - q.shape[1] / 2), int(y + 24 * (1 - ud(a))); U = I[y:y + 96, x:x + q.shape[1]]; k = q[..., 3:] * a; U[:] = U * (1 - k) + q[..., :3] / np.maximum(q[..., 3:], 1e-3) * k; return I
def vandmaerke(I, s='RapFraDK', a=.22, y=1445, st=38):
    """lille og gennemsigtigt, samme sted hele vejen (brugeren 2026-12-30: længere nede og ikke alt med stort). y er midten af bogstaverne.
    Målt på brugerens reference (Molo – Udsigt): ren halvfed skrift, midt for, y 1445. Engelske sange: s='MusicFrames'. Hvidt på mørkt og mørkt på lyst"""
    q = _vm(s, st); x, y = int(W / 2 - q.shape[1] / 2), y - 35; U = I[y:y + 70, x:x + q.shape[1]]; g = cv2.GaussianBlur(U.mean(2), (0, 0), 16); m = np.clip((g - .64) / .07, 0, 1)
    # paa mellemgraat (vej, asfalt) forsvandt det foer (Dashcam'et, 2027-01-01): hvidt helt op til .64, lidt kraftigere, og med en svag moerk skygge bag
    h = np.clip(cv2.GaussianBlur(q, (0, 0), 3.5) * 1.5, 0, 1) * .34 * np.clip((g - .30) / .22, 0, 1) * (1 - m); U *= (1 - h)[..., None]
    k = (q * (a + .20 * np.clip((g - .22) / .35, 0, 1) * (1 - m) + .12 * m))[..., None]; U[:] = U * (1 - k) + k * (1 - .92 * m)[..., None]; return I
@functools.lru_cache(4)
def _vm(s, st):
    f = skia.Font(_tf('inter-600'), st); f.setSubpixel(True); S = skia.Surface(int(f.measureText(s)) + 20, 70); c = S.getCanvas(); c.clear(0); c.drawString(s, 10, 35 + st * .365, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); return _rgba(S)[..., 3]
def nummer(I, n, titel, t, y=1742):
    """lille skilt nederst: nummeret på prøven og sangen, på en mørk plade, så det kan læses på alt"""
    f1, f2 = skia.Font(_tf('anton'), 54), skia.Font(_tf('inter-600'), 31); b1, b2 = f1.measureText(str(n)), f2.measureText(titel); b = b1 + b2 + 104; S = skia.Surface(int(b) + 8, 92); c = S.getCanvas(); c.clear(0); c.drawRoundRect(skia.Rect.MakeXYWH(2, 2, b, 88), 44, 44, skia.Paint(AntiAlias=True, Color=0x9E0B0B0C)); c.drawCircle(46, 46, 36, skia.Paint(AntiAlias=True, Color=0xFFF1EBDC)); c.drawString(str(n), 46 - b1 / 2, 67, f1, skia.Paint(AntiAlias=True, Color=0xFF141414)); c.drawString(titel, 98, 57, f2, skia.Paint(AntiAlias=True, Color=0xFFF1ECE2)); q = _rgba(S); x = int(W / 2 - q.shape[1] / 2); U = I[y:y + q.shape[0], x:x + q.shape[1]]; k = q[..., 3:]; U[:] = U * (1 - k) + q[..., :3] / np.maximum(q[..., 3:], 1e-3) * k; return I

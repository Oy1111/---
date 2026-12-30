"""motoren til "En omgang til": runde ting fra fotostudiet på rigtige gulve i den samme sol. Alt i lineært lys til fremkald() i lys.py"""
import sti, os, math, functools, numpy as np, cv2, skia
from lys import *
S_ = sti.ROD; CX, CY, R0 = 540., 1185., 432.; Q = 4
SOLX, SOLY = .795, .77          # hvor langt skyggen rammer pr. højde (solen står foroven til venstre)
# ---------------------------------------------------------------- tingene
@functools.lru_cache(12)
def lager(n):
    """tingen fra studiet i fuld kvalitet, eller fra sprite/, hvis den ikke er renderet her"""
    f = f'{S_}/st/{n}.npz'
    if os.path.exists(f): z = np.load(f); return {k: z[k].astype(f32) for k in z.files}
    I = cv2.imread(f'{sti.HER}/sprite/{n}.webp', -1); p = I.shape[0]; K = [cv2.resize(I[:, i * p:(i + 1) * p], (1100, 1100), interpolation=cv2.INTER_CUBIC).astype(f32) / 255 for i in range(I.shape[1] // p)]; F = [np.power(k[..., 2::-1], 2.2) * 4 * k[..., 3:] for k in K]; return dict(him=np.stack(F) if n == 'disko' else F[0], a=np.clip(K[0][..., 3], 0, 1), **({} if n == 'disko' else {'sol': np.stack(F[1:])}))
@functools.lru_cache(24)
def belyst(n, sol=1., him=1., rot=0, tone=(1., 1., 1.)):
    """tingen med lys på (1100x1100x4, ganget med alfa). rot = tingens drejning, så solen bliver stående"""
    z = lager(n); H_ = z['him']; I = H_ * him
    if sol and 'sol' in z:
        s = z['sol']
        if len(s) == 1: I = I + s[0] * sol
        else: v = (-rot / 90.) % 4; i = int(v) % 4; k = v - int(v); I = I + (s[i] * (1 - k) + s[(i + 1) % 4] * k) * sol
    return np.dstack([I * f32(tone), z['a']]).astype(f32)
def rgba(n, sol=1., him=1., rot=0., tone=(1., 1., 1.)): return belyst(n, round(sol, 2), round(him, 2), round(rot / 6) * 6 % 360 if 'sol' in lager(n) and len(lager(n)['sol']) > 1 else 0, tone)
def _boks(h, w, M):
    P = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], np.float64) @ M.T; x0, y0 = np.floor(P.min(0)).astype(int) - 2; x1, y1 = np.ceil(P.max(0)).astype(int) + 2; return max(0, x0), max(0, y0), min(W, x1), min(H, y1)
def matrix(h, w, x, y, sk, rot=0., sx=1., sy=1., akse=0.):
    """billedets midte til (x, y), skala sk, drejet rot grader. sx/sy klemmer langs aksen akse (en mønt, der vender)"""
    a, b = math.radians(rot), math.radians(akse); R = lambda v: np.array([[math.cos(v), -math.sin(v)], [math.sin(v), math.cos(v)]]); A = R(b) @ np.diag([sx, sy]) @ R(-b) @ R(a) * sk; return np.hstack([A, (np.array([[x], [y]]) - A @ np.array([[w / 2], [h / 2]]))])
def slim(A, vx, vy):
    """fartsløring langs (vx, vy)"""
    n = int(math.hypot(vx, vy))
    if n < 3: return A
    n = min(n, 220) | 1; k = np.zeros((n, n), f32); a = math.atan2(vy, vx); r = n / 2 - .5; cv2.line(k, (int(round(r - r * math.cos(a))), int(round(r - r * math.sin(a)))), (int(round(r + r * math.cos(a))), int(round(r + r * math.sin(a)))), 1., 1, cv2.LINE_AA); return cv2.filter2D(A, -1, k / k.sum(), borderType=cv2.BORDER_CONSTANT)
def saet(L, T, x=CX, y=CY, r=R0, rot=0., z=.2, h=None, sx=1., sy=1., akse=0., alfa=1., skygge=.80, loeft=0., fart=(0, 0), spin=0., bloed_=1., px=440., svaek=1.):
    """T = rgba-billede (ganget med alfa) på billedet L. r = radius i pixel, z = tingens højde i radier (skyggens længde), loeft = hvor højt den svæver i radier, spin = grader pr. billede (drejesløring)"""
    hh, ww = T.shape[:2]; sk = r / px
    if skygge > 0:
        A = cv2.resize(T[..., 3], (ww // Q, hh // Q), interpolation=cv2.INTER_AREA); S = np.zeros((H // Q, W // Q), f32); n = max(2, min(9, int(z * r / 22) + 2))
        for i in range(n):
            q = loeft + z * i / (n - 1) * svaek; M = matrix(hh // Q, ww // Q, (x + SOLX * q * r) / Q, (y + SOLY * q * r) / Q, sk, rot, sx, sy, akse); S = np.maximum(S, cv2.warpAffine(A, M.astype(f32), (W // Q, H // Q), flags=cv2.INTER_LINEAR))
        s1 = (3. + 26 * (loeft + z * .35) * r / 440) * bloed_; S1 = cv2.GaussianBlur(S, (0, 0), max(.6, s1 / Q)); M = matrix(hh // Q, ww // Q, x / Q, (y + .02 * r) / Q, sk * 1.02, rot, sx, sy, akse); S2 = cv2.GaussianBlur(cv2.warpAffine(A, M.astype(f32), (W // Q, H // Q)), (0, 0), (14 + 40 * loeft) / Q * r / 440 + .5); m = (1 - skygge * alfa * S1) * (1 - .45 * alfa * S2 / (1 + 3 * loeft)); L *= np.dstack([m ** 1.0, m ** .97, m ** .90]).astype(f32).repeat(Q, 0).repeat(Q, 1) if False else cv2.resize(np.dstack([m, m ** .97, m ** .90]).astype(f32), (W, H), interpolation=cv2.INTER_LINEAR)
    if abs(spin) > 2:
        n = int(min(9, 3 + abs(spin) / 3)); m = max(1, int(1.6 / sk) if sk < .5 else 1); U = 0
        for i in range(n): U = U + cv2.warpAffine(T, matrix(hh, ww, ww / 2, hh / 2, 1., spin * (i / (n - 1) - .5) * .8).astype(f32), (ww, hh), flags=cv2.INTER_LINEAR)
        T = U / n
    if sk < .55: k = max(2, int(round(1 / sk / 1.1))); T = cv2.resize(T, (ww // k, hh // k), interpolation=cv2.INTER_AREA); sk *= ww / (ww // k); hh, ww = T.shape[:2]
    M = matrix(hh, ww, x, y, sk, rot, sx, sy, akse); x0, y0, x1, y1 = _boks(hh, ww, M); mg = int(abs(fart[0]) + abs(fart[1])) // 2 + 2 if math.hypot(*fart) >= 3 else 0; x0, y0, x1, y1 = max(0, x0 - mg), max(0, y0 - mg), min(W, x1 + mg), min(H, y1 + mg)
    if x1 <= x0 or y1 <= y0: return L
    M[:, 2] -= (x0, y0); U = cv2.warpAffine(T, M.astype(f32), (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); U = slim(U, *fart) if mg else U; a = np.clip(U[..., 3:], 0, 1) * alfa; L[y0:y1, x0:x1] = L[y0:y1, x0:x1] * (1 - a) + U[..., :3] * alfa; return L
def skive(r, x=CX, y=CY, kant=1.5):
    X, Y = gitter(); return np.clip((r - np.hypot(X - x, Y - y)) / kant + .5, 0, 1)
def af_skia(tegn, w, h, sol=1.25, him=.42):
    """en flad ting tegnet i skia, lagt i solen: rgba ganget med alfa"""
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); tegn(c); q = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; a = q[..., 3:]; f = lin(q[..., :3] * 255); return np.dstack([f * (f32((1., .955, .87)) * sol + f32((.62, .72, .9)) * him) * a, a]).astype(f32)
# ---------------------------------------------------------------- gulvene
# (materiale, størrelse, farve, buler, hvor meget af materialets egen farve, hvor meget struktur). Kun coverets to farver: midnatsblå og hvid
BL, HV = (.023, .043, .118), (.80, .775, .72)
GULV = dict(fliser=('POOL', 1., BL, 1., 0, .62), sand=('coast_sand_01', 1.6, HV, .55, .22, .42), asfalt=('asphalt_02', 1.3, (.052, .062, .092), .8, 0., .42), lagen=('waffle_pique_cotton', 1.5, HV, .7, 0., .55), dug=('rough_linen', 2.2, HV, .8, 0., .50), marmor=('marble_01', .8, HV, .6, .12, .40), parket=('herringbone_parquet', 1.1, HV, .8, .20, .42), deck=('wood_floor_deck', 1.0, BL, .9, 0., .42), blaa=('rough_linen', 2.2, BL, .9, 0., .50), planker=('white_planks_clean', .8, HV, 1., .1, .60), terrazzo=('terrazzo_tiles', 1.0, BL, .8, 0., .45))
GB = 2200          # panoramaets bredde
@functools.lru_cache(5)
def gulv(n):
    """gulvet i solen: (H, GB, 3) lineært. Regnes én gang og gemmes"""
    f = f'{S_}/st/gulv_{n}.npy'
    if not os.path.exists(f):
        navn, g, t, buk, me, ro = GULV[n]
        if navn == 'POOL': np.save(f, _pool().astype(np.float16)); return np.load(f, mmap_mode='r')
        M = Mat(navn, g * GB / W, w=GB, h=H, buk=buk); F_ = M.farve; gr = (F_ @ f32((.3, .5, .2)))[..., None]; F_ = gr + (F_ - gr) * me; F_ = F_ / F_.mean((0, 1)); d = np.float32((-.62, -.60, .78)); d /= np.linalg.norm(d); nl = np.clip(M.n @ d, 0, 1); hv = d + f32((0, 0, 1)); hv /= np.linalg.norm(hv); nh = np.clip(M.n @ hv, 0, 1); gl = np.clip(1 - M.ru, .05, 1) ** 2; L = F_ * f32(t) * ((nl * 1.55)[..., None] * f32((1., .955, .87)) + .40 * M.ao[..., None] * f32((.62, .74, 1.))) + (gl * nh ** 60 * .5)[..., None]; B_ = np.pad(L, ((150, 150), (150, 150), (0, 0)), mode='wrap'); B_ = cv2.resize(cv2.GaussianBlur(cv2.resize(B_, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 16), (B_.shape[1], B_.shape[0]))[150:-150, 150:-150]; L = np.clip(B_ + (L - B_) * ro, 0, None); np.save(f + f'.{os.getpid()}.npy', L.astype(np.float16)); os.replace(f + f'.{os.getpid()}.npy', f)
    return np.load(f, mmap_mode='r')
def _pool(w=GB, h=H, f=110):
    """små blanke poolfliser: hver flise hælder en anelse og har sin egen blå. Går op i bredden, så gulvet kan rulle rundt"""
    g = np.random.default_rng(3); X, Y = gitter(w, h); i, j = (X // f).astype(int), (Y // f).astype(int); u, v = np.abs((X % f) / f - .5) * 2, np.abs((Y % f) / f - .5) * 2; fu = 5.5 / f * 2; k = np.maximum(u, v); fl = np.clip((1 - fu - k) * f / 3.2, 0, 1); kv = np.clip((k - (1 - fu - .11)) / .11, 0, 1) * fl; nx = np.where(u > v, np.sign((X % f) - f / 2), 0) * kv * .75; ny = np.where(v >= u, np.sign((Y % f) - f / 2), 0) * kv * .75; ti = g.normal(0, .028, (h // f + 2, w // f + 1, 2)).astype(f32); to = g.random((h // f + 2, w // f + 1)).astype(f32); q = stoej(w, h, 7, 2, 3); s_ = stoej(w, h, 420, 8, 3); nx += ti[j, i, 0]; ny += ti[j, i, 1]
    n = np.dstack([nx, ny, np.ones_like(nx)]); n /= np.linalg.norm(n, axis=2, keepdims=True); d = np.float32((-.62, -.60, .78)); d /= np.linalg.norm(d); hv = d + f32((0, 0, 1)); hv /= np.linalg.norm(hv); c = f32((.020, .044, .104)) * (.80 + .40 * to[j, i])[..., None] * (.90 + .2 * q)[..., None]; c = c * fl[..., None] + f32((.055, .078, .125)) * (.7 + .5 * q)[..., None] * (1 - fl[..., None]); L = c * (np.clip(n @ d, 0, 1)[..., None] * 1.55 * f32((1., .955, .87)) + .42 * f32((.62, .74, 1.))); L += ((np.clip(n @ hv, 0, 1) ** 220) * .30 * fl)[..., None] + (.014 * fl * (n[..., 1] * -2 + .6))[..., None] * f32((.7, .85, 1.)); return L * (.84 + .32 * s_)[..., None]
def bund(n, dx=0., dy=0., zoom=1., styrke=1.):
    """udsnit af gulvet. dx flytter kameraet sidelæns (det ruller rundt)"""
    G = gulv(n)
    if zoom == 1. and dy == 0:
        i = dx % GB; a = int(i); k = i - a; J = np.arange(a, a + W + 1) % GB; q = np.asarray(G[:, J] if a + W + 1 > GB else G[:, a:a + W + 1], f32); q = q[:, :-1] * (1 - k) + q[:, 1:] * k
    else:
        x0 = (GB - W) / 2; M = np.array([[1 / zoom, 0, x0 + CX + dx - CX / zoom], [0, 1 / zoom, CY + dy - CY / zoom]], f32); q = cv2.warpAffine(np.asarray(G, f32), M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    return q * styrke
# ---------------------------------------------------------------- lys, der bevæger sig
@functools.lru_cache(2)
def _palmeblad():
    S = skia.Surface(520, 260); c = S.getCanvas(); c.clear(0); p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); g = np.random.default_rng(2)
    for i in range(34):
        u = i / 33; x, y = 20 + 470 * u, 130 - 46 * math.sin(u * 2.6)
        for s in (-1, 1): l = 128 * math.sin(math.pi * min(1, .18 + .80 * u)) ** .7 + 8; v = math.radians((58 - 34 * u) * s + g.normal(0, 4)); q = skia.Path(); ex, ey = x + l * math.cos(v), y + l * math.sin(v); nx, ny = -math.sin(v) * 5.5, math.cos(v) * 5.5; q.moveTo(x, y); q.quadTo((x + ex) / 2 + nx, (y + ey) / 2 + ny, ex, ey); q.quadTo((x + ex) / 2 - nx, (y + ey) / 2 - ny, x, y); c.drawPath(q, p)
    c.drawLine(10, 130, 480, 122, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, StrokeWidth=5)); return S.toarray()[..., 3].astype(f32) / 255
def palme(L, t, styrke=.55, side=0):
    """skyggen af palmeblade i et hjørne, i takt med vinden"""
    B = _palmeblad(); O = np.zeros((H // Q, W // Q), f32)
    for i, (x, y, r, s) in enumerate((((-30, 500, 14, 1.15), (-60, 1100, -22, 1.0), (120, -40, 62, 1.1)) if side == 0 else ((1110, 420, 168, 1.15), (1130, 1500, 200, 1.05), (960, -60, 118, 1.)))): v = r + 4.5 * math.sin(t * math.pi * (.5 + .07 * i) + i * 2) + 1.5 * math.sin(t * 5.1 + i); a = math.radians(v); M = np.array([[s * math.cos(a), -s * math.sin(a), x / Q], [s * math.sin(a), s * math.cos(a), y / Q]]); M[:, 2] -= M[:, :2] @ np.array([10., 130.]); O = np.maximum(O, cv2.warpAffine(B, M.astype(f32), (W // Q, H // Q)))
    m = 1 - .85 * styrke * cv2.GaussianBlur(O, (0, 0), 5.5); L *= cv2.resize(np.dstack([m, m ** .96, m ** .86]), (W, H)); return L
def kaustik(t, w=W // 4, h=H // 4, sk=1., x0=0., y0=0.):
    """lysnettet på bunden af en pool, 0-1"""
    x, y = np.meshgrid(np.arange(w, dtype=f32) / 70 * sk + x0, np.arange(h, dtype=f32) / 70 * sk + y0); T = 6.2832; px, py = np.mod(x * T / 3, T) - 250, np.mod(y * T / 3, T) - 250; ix, iy = px.copy(), py.copy(); c = np.ones_like(x); q = .005
    for n in range(4): k = t * .55 * (1 - 3.5 / (n + 1)); ix, iy = px + np.cos(k - ix) + np.sin(k + iy), py + np.sin(k - iy) + np.cos(k + ix); c += 1 / np.sqrt((px / (np.sin(ix + k) / q)) ** 2 + (py / (np.cos(iy + k) / q)) ** 2 + 1e-9)
    c = 1.17 - (c / 4) ** 1.4; return np.clip(np.abs(c) ** 8, 0, 1.6)
def vandlys(L, t, k=.7, maske=None):
    c = cv2.resize(cv2.GaussianBlur(kaustik(t), (0, 0), 1.), (W, H), interpolation=cv2.INTER_CUBIC); c = c if maske is None else c * maske; L *= (1 + k * (c - .12))[..., None]; return L
def blink(L, x, y, r, k, farve=(1., .93, .75), kryds=True):
    """solen rammer linsen: glød og stråler"""
    k *= .40
    if k <= 0: return L
    X, Y = gitter(W // 2, H // 2); d = np.hypot(X * 2 - x, Y * 2 - y) / r; g = np.exp(-d * d * 14) * 5 + .5 / (1 + (d * 2.6) ** 2.6)
    if kryds: a = np.arctan2(Y * 2 - y, X * 2 - x); g += np.exp(-d * .9) * 1.6 * (np.abs(np.cos(a * 4 + .3)) ** 60 + .6 * np.abs(np.cos(a * 7 + 1.1)) ** 90)
    L += cv2.resize((g * k)[..., None] * f32(farve), (W, H)).reshape(H, W, 3); return L
# ---------------------------------------------------------------- væsker og skum
@functools.lru_cache(4)
def _bobler(seed=1, w=1000):
    """skum lyst fra venstre foroven: fint, cremet skum med bobler i mange størrelser. 0-1, går op i kanterne"""
    g = np.random.default_rng(seed); h = np.zeros((w, w), f32); y, x = np.mgrid[-40:41, -40:41].astype(f32)
    for n, lo, hi, k in ((5200, 3, 7, .8), (1300, 7, 14, 1.), (170, 14, 26, 1.1)):
        for _ in range(n): r = g.uniform(lo, hi); b = int(r) + 1; X, Y = g.integers(0, w, 2); q = k * np.sqrt(np.clip(r * r - x[40 - b:41 + b, 40 - b:41 + b] ** 2 - y[40 - b:41 + b, 40 - b:41 + b] ** 2, 0, None)); iy, ix = np.arange(Y - b, Y + b + 1) % w, np.arange(X - b, X + b + 1) % w; h[np.ix_(iy, ix)] = np.maximum(h[np.ix_(iy, ix)], q)
    h = np.pad(h, 8, mode='wrap'); h = cv2.GaussianBlur(h, (0, 0), .9); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 8; n = 1 / np.sqrt(1 + .5 * (gx * gx + gy * gy)); l = (.60 * gx + .58 * gy + .80) * n; l = np.clip(l, 0, 1.7); ao = np.clip(h / 7, 0, 1); q = .30 + .42 * l * (.55 + .45 * ao) + .35 * np.clip(l - 1.05, 0, 1); return np.clip(q[8:-8, 8:-8], 0, 1).astype(f32)
def skumflade(t, seed=1, sk=1.): B = _bobler(seed); m = cv2.getRotationMatrix2D((500, 500), 9 * t, sk); m[:, 2] += CX - 500, CY - 500; return cv2.warpAffine(B, m, (W, H), borderMode=cv2.BORDER_WRAP)
def vaeske(L, t, r, farve, dyb=.6, x=CX, y=CY, skum=0., skumfarve=(1., .97, .88), kau=.6, uro=1., seed=1):
    """en rund overflade af vin, øl eller vand med lysnet, bølgekant og en ring af skum (skum = 0-1: hvor meget af fladen den dækker)"""
    if r < 4: return L
    X, Y = gitter(); d = np.hypot(X - x, Y - y); a = np.arctan2(Y - y, X - x); k = uro * (3 * np.sin(5 * a + 7 * t) + 2 * np.sin(9 * a - 11 * t)); m = np.clip((r + k - d) / 2 + .5, 0, 1); c = cv2.resize(kaustik(t * 1.6, sk=1.3, x0=seed), (W, H), interpolation=cv2.INTER_CUBIC); q = d / r; F = f32(farve) ** (.6 + dyb * np.clip(1.15 - q * q * .5, 0, 2))[..., None]; F = F * (.75 + kau * c)[..., None] * 1.15; F += (np.exp(-(((X - x + .42 * r) / (.30 * r)) ** 2 + ((Y - y + .46 * r) / (.12 * r)) ** 2)) * .55)[..., None]          # himlen i overfladen
    F *= (1 - .45 * np.clip((q - .90) / .1, 0, 1))[..., None]
    if skum > 0: B = skumflade(t, seed); g = np.clip((q - (1 - skum) * 1.08 + (.050 * np.sin(3 * a + 2 * t) + .028 * np.sin(7 * a - t) + .012 * np.sin(17 * a + 3 * t)) * (skum > .15) + .05 * (B - .5)) / .035, 0, 1)[..., None]; F = F * (1 - g) + f32(skumfarve) * (.42 + 1.15 * B[..., None]) * g
    m = m[..., None]; L[:] = L * (1 - m) + F * m; return L
def draaber(L, t, t0, n, farve, seed=1, x=CX, y=CY, r0=60., fart=1500., g=0., st=16., sek=.8, zz=1., tyk=.42):
    """et plask set oppefra: dråber, der flyver ud, med skygge"""
    u = t - t0
    if u < 0 or u > sek: return L
    r = np.random.default_rng(seed); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); S2 = skia.Surface(W // Q, H // Q); c2 = S2.getCanvas(); c2.clear(0); c2.scale(1 / Q, 1 / Q)
    for i in range(n):
        v = r.random() * 6.283; f = fart * r.uniform(.25, 1.) ; q = r0 + f * (1 - math.exp(-3.2 * u)) / 3.2; X, Y = x + q * math.cos(v), y + q * math.sin(v) + g * u * u; s = st * r.gamma(2., .5) * (1 - .5 * u / sek); hz = 120 * zz * math.sin(math.pi * min(1, u / sek)); l = f * math.exp(-3.2 * u) * .012; p = skia.Path(); c.save(); c.translate(X, Y); c.rotate(math.degrees(v)); c.drawOval(skia.Rect.MakeLTRB(-s - l, -s * .8, s + l, s * .8), skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); c.drawOval(skia.Rect.MakeLTRB(-s * .1, -s * .45, s * .5, -s * .05), skia.Paint(AntiAlias=True, Color=0xFFFF0000)); c.restore(); c2.drawCircle(X + hz * SOLX, Y + hz * SOLY, s, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF))
    q = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; a = q[..., 3:]; gl = a[..., 0] - q[..., 1]; m = 1 - .42 * cv2.GaussianBlur(S2.toarray()[..., 3].astype(f32) / 255, (0, 0), 1.6); L *= cv2.resize(m, (W, H))[..., None]; b = cv2.GaussianBlur(a[..., 0], (0, 0), 3.2); gx, gy = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3); r_ = np.clip(-(gx + gy) * .55, 0, 1)[..., None]; k_ = np.clip((gx + gy) * .55, 0, 1)[..., None]; F = L * (1 - tyk) * (.35 + .75 * f32(farve)) * (1 - .55 * k_) + f32(farve) * (tyk * (.80 + .30 * b))[..., None] + r_ * f32(farve) * 1.1 + gl[..., None] * 1.7; L[:] = L * (1 - a) + F * a; return L
# ---------------------------------------------------------------- bevægelse
def fald(t, t0, sek=.16, fra=1.9):
    """ting, der falder ned og lander præcis på t0: (skala, loeft)"""
    if t >= t0: u = t - t0; return 1 + .045 * math.exp(-11 * u) * math.cos(34 * u) * (u > 0), 0.
    q = kl((t0 - t) / sek); return 1 + (fra - 1) * q ** 1.4, .9 * q
def ryst(t, slag_, k=14.):
    """kamerarystelser: [(tid, styrke)] -> (dx, dy)"""
    x = y = 0.
    for i, (a, s) in enumerate(slag_):
        u = t - a
        if 0 <= u < .5: e = s * math.exp(-10 * u); x += e * math.sin(71 * u + i * 1.7); y += e * math.cos(63 * u + i)
    return x, y

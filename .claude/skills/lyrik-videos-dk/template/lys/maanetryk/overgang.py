"""Overgange for ark papir under en lampe. a = billedet nu, b = det næste (begge lineært lys, H x W x 3), p = 0-1"""
from mt import *
def bagside(a):
    """papirets bagside: trykket skinner svagt igennem"""
    P, TR, N, G = washi(); g = a @ f32((.3, .6, .1)); g = cv2.GaussianBlur(g, (0, 0), 3); return P * f32((.95, .97, 1.)) * (.40 + .16 * np.clip(g * 1.6, 0, 1))[..., None]
def krol(a, b, p, vinkel=35., r=130.):
    """arket bliver krøllet af fra hjørnet. vinkel = retningen ind mod det hjørne, der løftes først (0 = højre, 90 = nederst)"""
    if p <= 0: return a
    if p >= 1: return b
    x, y = gitter(); n = (math.cos(math.radians(vinkel)), math.sin(math.radians(vinkel))); s = x * n[0] + y * n[1]; hj = [cx * n[0] + cy * n[1] for cx in (0, W) for cy in (0, H)]; c = mix(max(hj), min(hj) - 2.2 * r, p); u = s - c; bag = bagside(a)
    th = np.arcsin(np.clip(u / r, 0, 1)); sf = np.where(u < 0, s, c + r * th); sb = np.where(u < 0, c + math.pi * r - u, c + r * (math.pi - th)); O = b * (1 - .62 * np.exp(-np.maximum(u - r, 0) / 120))[..., None]
    fx, fy = x + n[0] * (sf - s) - .5, y + n[1] * (sf - s) - .5; F = cv2.remap(a, fx.astype(f32), fy.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = (u < r)[..., None]; O = np.where(m, F * (1 - .45 * np.clip(u / r, 0, 1) ** 2)[..., None], O)
    bx, by = x + n[0] * (sb - s) - .5, y + n[1] * (sb - s) - .5; i = ((bx >= 0) & (bx < W) & (by >= 0) & (by < H) & (u < r)).astype(f32); i = cv2.GaussianBlur(i, (0, 0), .8); sk = bloed(i, 26); sk = cv2.warpAffine(sk, f32([[1, 0, -n[0] * 26], [0, 1, -n[1] * 26]]), (W, H)); O = O * (1 - .55 * np.where(u < r, sk, 0) * (1 - i))[..., None]
    Bg = cv2.remap(bag, bx.astype(f32), by.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); q = np.where(u < 0, 1. - .10 * np.exp(u / 60), .90 - .62 * np.clip(u / r, 0, 1) ** 1.5 + .35 * np.exp(-((u / r - .30) / .16) ** 2)); return O * (1 - i[..., None]) + Bg * (q * i)[..., None]
def _kant(seed, l): r = np.random.default_rng(seed); q = np.interp(np.arange(l), np.linspace(0, l, 90), r.normal(0, 1, 90)) + .5 * np.interp(np.arange(l), np.linspace(0, l, 400), r.normal(0, 1, 400)); return q.astype(f32)
def ark_ned(a, b, p, fra=(0, -1), rot=3., seed=2):
    """et nyt ark bliver lagt ned over det gamle. fra = retningen, det kommer fra"""
    if p <= 0: return a
    if p >= 1: return b
    k = ud(p); dx, dy = fra[0] * (1 - k) * 1500, fra[1] * (1 - k) * 2300; M = cv2.getRotationMatrix2D((540, 960), rot * (1 - k), 1 + .05 * (1 - k)); M[:, 2] += (dx, dy); al = np.ones((H, W), f32); K = _kant(seed, H); x, y = gitter(); d = np.minimum(np.minimum(x - 3 - 2 * K[:, None], W - x - 3 - 2 * K[::-1][:, None]), np.minimum(y, H - y)); al = np.clip(d, 0, 1); A = cv2.warpAffine(al, M, (W, H)); Bn = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); h = 20 + 120 * (1 - k); sk = cv2.warpAffine(bloed(A, 10 + 50 * (1 - k)), f32([[1, 0, h * .6], [0, 1, h]]), (W, H)); O = a * (1 - .65 * sk)[..., None]; return O * (1 - A[..., None]) + Bn * A[..., None]
def riv(a, b, p, seed=5):
    """arket bliver revet over på skrå, og de to stykker glider fra hinanden"""
    if p <= 0: return a
    if p >= 1: return b
    x, y = gitter(); K = _kant(seed, W); K2 = _kant(seed + 1, W); linje = 1120 - .42 * np.arange(W) + 15 * K; linje2 = linje + 20 + 9 * np.abs(K2); k = p ** 1.6; lb = d_(p, 0, .35); O = b.copy()
    for side in (0, 1):
        m = np.clip((linje[None] - y) + .5, 0, 1) if side == 0 else np.clip((y - linje2[None]) + .5, 0, 1); hv = np.clip((linje2[None] - y) + .5, 0, 1) - np.clip((linje[None] - y) + .5, 0, 1) if side == 0 else None; al = m if hv is None else np.clip(m + hv, 0, 1); I = a if hv is None else a * (1 - hv[..., None]) + washi()[0] * .8 * hv[..., None]; dx, dy, ro = ((-120, -1350, -5), (160, 1500, 6))[side]; R_ = cv2.getRotationMatrix2D((540, 960), ro * k, 1.); R_[:, 2] += (dx * k, dy * k); aabn = np.clip((np.arange(W) - W * (1 - lb * 1.4)) / 60, 0, 1)[None] if lb < 1 else 1.; A = cv2.warpAffine(al.astype(f32), R_, (W, H)); J = cv2.warpAffine(I, R_, (W, H), borderMode=cv2.BORDER_REPLICATE); sk = cv2.warpAffine(bloed(A, 22), f32([[1, 0, 14], [0, 1, 34]]), (W, H)); O = O * (1 - .6 * sk)[..., None]; O = O * (1 - A[..., None]) + J * A[..., None]
    return O
def vend(a, b, p, lodret=True):
    """arket vender sig om sin egen akse, og på den anden side er det næste tryk"""
    if p <= 0: return a
    if p >= 1: return b
    c = math.cos(math.pi * blod(p)); I = a if c > 0 else b; q = max(abs(c), .012); s = math.sin(math.pi * blod(p)); z = 1 - .10 * s; M = f32([[q * z, 0, 540 * (1 - q * z)], [0, z, 960 * (1 - z)]]) if lodret else f32([[z, 0, 540 * (1 - z)], [0, q * z, 960 * (1 - q * z)]]); A = cv2.warpAffine(np.ones((H, W), f32), M, (W, H)); J = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); bund = np.zeros((H, W, 3), f32) + f32((.006, .009, .018)); return bund * (1 - A[..., None]) + J * (1 - .45 * s) * A[..., None]
def boelgekant(a, b, p, op=True, t=0.):
    """b kommer op som vand (op=True) eller bliver tilbage, når vandet løber ud"""
    if p <= 0: return a
    if p >= 1: return b
    x, y = gitter(); k = p if op else 1 - p; h = mix(H + 160, -200, blod(k)); q = h + 46 * np.sin(x / 118 + 3 * t) + 22 * np.sin(x / 47 - 5 * t) + 10 * np.sin(x / 19 + 4 * t); m = np.clip(y - q + .5, 0, 1); skum = np.exp(-((y - q - 10) / 13) ** 2); v, o = (b, a) if op else (a, b); O = o * (1 - .4 * np.exp(-np.abs(y - q) / 50) * (1 - m))[..., None]; O = O * (1 - m[..., None]) + v * m[..., None]; return O * (1 - skum[..., None] * .85) + washi()[0] * .6 * skum[..., None] * .85
def dyk(a, b, p, om=(540, 560)):
    """ind i månen og ud på den anden side"""
    if p <= 0: return a
    if p >= 1: return b
    if p < .55: I, z = a, math.exp(1.9 * (p / .55) ** 2)
    else: I, z = b, math.exp(1.2 * (1 - (p - .55) / .45) ** 2)
    return cv2.warpAffine(I, f32([[z, 0, om[0] * (1 - z)], [0, z, om[1] * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def ryk(a, b, p, vej=(-1, .12)):
    """arket bliver hevet væk, så det slører"""
    if p <= 0: return a
    if p >= 1: return b
    k = p ** 2; dx, dy = vej[0] * 1250 * k, vej[1] * 1250 * k; n = int(8 + 190 * p); I = cv2.blur(a, (n, 1), borderType=cv2.BORDER_REPLICATE); M = cv2.getRotationMatrix2D((540, 960), -5 * k * vej[0], 1.); M[:, 2] += (dx, dy); A = cv2.warpAffine(np.ones((H, W), f32), M, (W, H)); A = cv2.blur(A, (max(1, n // 3), 1)); J = cv2.warpAffine(I, M, (W, H), borderMode=cv2.BORDER_REPLICATE); sk = cv2.warpAffine(bloed(A, 30), f32([[1, 0, -vej[0] * 30], [0, 1, 20]]), (W, H)); return b * (1 - .55 * sk)[..., None] * (1 - A[..., None]) + J * A[..., None]
def gnides(a, b, p, seed=0, art='baren'):
    """det næste tryk bliver gnedet frem oven i det gamle"""
    if p <= 0: return a
    if p >= 1: return b
    g = gnid(seed, art); m = np.clip((p * 1.14 - g) / .07, 0, 1); k = np.exp(-((p * 1.14 - g - .02) / .035) ** 2); O = a * (1 - m[..., None]) + b * m[..., None]; return O * (1 - .35 * k)[..., None]
# ---------------------------------------------------------------- den udskårne træblok, trykket kom fra
class Blok:
    """E = trykkets mørkhed 0-1 (gem den med tryk(..., ud=[])). Blokken er spejlvendt, det trykte står højt og er vådt af farve, resten er skåret væk med huljern"""
    def __init__(s, E, navn='fine_grained_wood', spejl=True):
        E = cv2.GaussianBlur(E[:, ::-1].copy() if spejl else E, (0, 0), 1.1); hoj = np.clip((E - .30) / .16, 0, 1); hoj = cv2.GaussianBlur(hoj, (0, 0), 1.3); d = cv2.distanceTransform((hoj < .5).astype(np.uint8), cv2.DIST_L2, 5); n = stoej(W, H, 70, 41, 3); n2 = stoej(W, H, 8, 42, 2); rille = .5 + .5 * np.cos(d / 2.9 + 6 * n); ned = 1 - hoj; h = hoj * 3.4 + ned * (.85 * rille * np.clip(d / 9, 0, 1) + .25 * n2) * np.clip(1.3 - d / 420, .5, 1); s.M = M = Mat(navn, 1.15, rot=90, buk=.7); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 8; N = M.n.copy(); N[..., 0] -= gx * 1.9; N[..., 1] -= gy * 1.9; M.n = (N / np.linalg.norm(N, axis=2, keepdims=True)).astype(f32); ao = np.clip(1 - .75 * np.clip(bloed(hoj, 16) * 1.5, 0, 1) * ned, .15, 1); M.ao = ao.astype(f32); ink = hoj[..., None] * (.93 + .07 * n2[..., None]); trae = M.farve * f32((1.25, .86, .56)) * (.75 + .35 * rille[..., None] * ned[..., None] + .25 * hoj[..., None]); M.farve = (trae * (1 - ink) + f32((.006, .010, .024)) * ink).astype(f32); M.ru = (M.ru * ned + (.26 + .16 * n2) * hoj).astype(f32); s.hoj = hoj
    def lys(s, lx, ly, lz=330, styrke=9., farve=(1., .80, .56)):
        # bløde slagskygger fra det høje: skub den høje del væk fra lampen
        vx, vy = 540 - lx, 960 - ly; l = math.hypot(vx, vy) + 1; sk = 0
        for i in (5, 11, 18): sk = np.maximum(sk, cv2.warpAffine(s.hoj, f32([[1, 0, vx / l * i], [0, 1, vy / l * i]]), (W, H)) * (1 - i / 30))
        return flade(s.M, [Lampe(lx, ly, lz, farve, styrke, 620)], rum=(.030, .034, .045), skygge=1 - .75 * np.clip(sk * (1 - s.hoj), 0, 1))

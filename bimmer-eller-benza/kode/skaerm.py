"""Skærmen: en side i rigtige LCD-pixels, filmet tæt på med et kamera, der kan køre, zoome og vippe. Hver pixel er tre lysende striber (rød, grøn, blå) bag et stykke glas med fingeraftryk og støv.
    P = side (h, w, 3) i lineært lys, én celle pr. LCD-pixel        I = film(P, cx, cy, z, ...)   z = hvor mange billedpunkter en LCD-pixel fylder (9 = helt tæt på, 2 = langt væk)"""
import os, sys, cv2, math, functools, numpy as np, numba as nb, skia
HER = os.path.dirname(os.path.realpath(__file__)); SK = HER + '/../../.claude/skills/lyrik-videos-dk/template'; ROD = os.environ['ROD']; os.environ.setdefault('LYS_HENT', ROD + '/hent')
sys.path[:0] = [SK + '/lys', SK + '/ting']; import lys as LY
f32 = np.float32; W, H = 1080, 1920; cv2.setNumThreads(2); nb.set_num_threads(int(os.environ.get('TRAADE', 4)))
@nb.njit(fastmath=True, cache=True, parallel=True)
def _lcd(P, O, A, cx, cy, z, tx, ty, ro):
    """tx, ty = hvor meget skærmen er drejet væk (perspektiv). A får dybden, så resten kan sløres"""
    h, w = O.shape[:2]; ph, pw = P.shape[:2]; co, si = math.cos(ro), math.sin(ro)
    for i in nb.prange(h):
        for j in range(w):
            x = (j - w / 2) / 1000.; y = (i - h / 2) / 1000.; xr = co * x + si * y; yr = -si * x + co * y; d = 1. / max(.2, 1. - tx * xr - ty * yr); u = cx + xr * d * 1000. / z; v = cy + yr * d * 1000. / z; A[i, j] = d
            s = z / (d * d) if d > 1 else z / d; iu = int(math.floor(u)); iv = int(math.floor(v))
            if iu < 1 or iv < 1 or iu >= pw - 1 or iv >= ph - 1: O[i, j, 0] = 0.; O[i, j, 1] = 0.; O[i, j, 2] = 0.; continue
            fu = u - iu; fv = v - iv; so = .55 / s; m = .8 * min(1., max(0., (s - 3.) / 3.))                    # m = hvor meget af selve pixlen, man kan se
            b = min(1., max(0., (.45 - abs(fv - .5)) / so + .5)); q = min(1., max(0., (fu - .5) * s * .5 + .5)); qv = min(1., max(0., (fv - .5) * s * .5 + .5))
            for k in range(3):
                c = (k + .5) / 3.; e = abs(fu - c); a = min(1., max(0., (.135 - e) / so + .5)) * b
                p = P[iv, iu, k]; g = (P[iv, iu - 1, k] * (1 - q) + p * q) if fu < .5 else (p * (1 - max(0., q - .5)) + P[iv, iu + 1, k] * max(0., q - .5)); g = .5 * (p + g)
                O[i, j, k] = p * a * 3.2 * m + (1 - m) * (g * .8 + .2 * (P[iv + 1, iu, k] if fv > .5 else P[iv - 1, iu, k]))
@functools.lru_cache(4)
def _glas(seed=0):
    """fingeraftryk og støv på glasset, 0-1"""
    F = cv2.imread(ROD + '/hent/z/Fingerprints001/Fingerprints001_2K-JPG_Opacity.jpg', 0).astype(f32) / 255; F = cv2.resize(F, None, fx=1.35, fy=1.35, interpolation=cv2.INTER_CUBIC); m = np.zeros_like(F); r = np.random.default_rng(3 + seed)
    hh, ww = F.shape; y, x = np.mgrid[0:hh, 0:ww].astype(f32)
    for _ in range(9): a, b, s = r.uniform(0, ww), r.uniform(0, hh), r.uniform(120, 300); m = np.maximum(m, np.exp(-(((x - a) / s) ** 2 + ((y - b) / (s * 1.3)) ** 2) ** 2) * r.uniform(.4, 1))
    S = np.zeros_like(F)
    for _ in range(620): cv2.circle(S, (int(r.uniform(0, ww) * 8), int(r.uniform(0, hh) * 8)), int(r.uniform(.5, 2.3) ** 1.3 * 8), float(r.uniform(.25, 1)), -1, cv2.LINE_AA, 3)
    for _ in range(26):
        a = r.uniform(0, 6.28); p = np.array([r.uniform(0, ww), r.uniform(0, hh)]); Q = [p.copy()]
        for _ in range(14): a += r.normal(0, .35); p = p + 7 * np.array([np.cos(a), np.sin(a)]); Q.append(p.copy())
        cv2.polylines(S, [(np.array(Q) * 8).astype(np.int32)], False, .55, 1, cv2.LINE_AA, 3)
    return np.clip(F * m, 0, 1), cv2.GaussianBlur(S, (0, 0), .8)
def film(P, cx, cy, z, tx=.0, ty=.0, ro=0., fokus=1., aab=9., vx=0, vy=0, lampe=(.85, .15, 1.), farve=(1., .86, .68), eks=1., fart=(0, 0)):
    """-> lineært lys. (cx, cy) = midten af billedet på siden, (vx, vy) = P's hjørne på siden. fokus = den dybde, der er skarp (1 = midten), aab = hvor hurtigt resten bliver sløret, fart = kameraets fart i px pr. billede"""
    O, A = np.empty((H, W, 3), f32), np.empty((H, W), f32); _lcd(P.astype(f32), O, A, cx - vx, cy - vy, z, tx, ty, ro); O *= eks
    v = math.hypot(*fart) * .55
    if v > 5:                                                                                             # bevægelsessløring: lukkeren er åben halvdelen af tiden
        n = int(min(18, max(4, v / 6))); q = cv2.resize(O, (W // 2, H // 2), interpolation=cv2.INTER_AREA); S = np.zeros_like(q)
        for i in range(n): k = (i / (n - 1) - .5) * .55 / 2; S += cv2.warpAffine(q, f32([[1, 0, fart[0] * k], [0, 1, fart[1] * k]]), (W // 2, H // 2), borderMode=cv2.BORDER_REPLICATE)
        k = min(1., (v - 5) / 9); O = O * (1 - k) + cv2.resize(S / n, (W, H), interpolation=cv2.INTER_LINEAR) * k
    G = cv2.resize(cv2.GaussianBlur(cv2.resize(O, (W // 6, H // 6), interpolation=cv2.INTER_AREA), (0, 0), 16), (W, H), interpolation=cv2.INTER_LINEAR)                     # skærmens eget lys på glasset
    k = np.clip(np.abs(A - fokus) * aab, 0, 1)[..., None]; B1, B2 = cv2.GaussianBlur(O, (0, 0), 3.2), cv2.resize(cv2.GaussianBlur(cv2.resize(O, (W // 3, H // 3), interpolation=cv2.INTER_AREA), (0, 0), 4), (W, H), interpolation=cv2.INTER_LINEAR)
    O = np.where(k < .5, O * (1 - 2 * k) + B1 * 2 * k, B1 * (2 - 2 * k) + B2 * (2 * k - 1))
    F, S = _glas(); q = 4.5 / z; x, y = LY.gitter(W, H); M = f32([[q, 0, cx * 4.5 - W / 2 * q], [0, q, cy * 4.5 - H / 2 * q]]); w = lambda I: cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    Fg, Sg = w(F)[..., None], w(S)[..., None]
    if v > 5: Sg = Sg * max(0., 1 - (v - 5) / 12)
    L = np.exp(-np.hypot((x - lampe[0] * W) / 620, (y - lampe[1] * H) / 900) ** 1.6)[..., None] * lampe[2]
    return O + G * (.10 + .55 * Fg + .9 * Sg) + L * f32(farve) * (.010 + .050 * Fg + .16 * Sg)
# ---------------------------------------------------------------- billedet, der loader
@functools.lru_cache(4)
def foto(n, b=480): I = cv2.imread(f'{ROD}/foto_{n}.png')[..., ::-1]; h = b * I.shape[0] // I.shape[1]; return LY.lin(cv2.resize(I, (b, h), interpolation=cv2.INTER_AREA))
def klodser(I, k):
    """billedet i klodser på k pixels (k behøver ikke gå op)"""
    if k <= 1: return I
    h, w = I.shape[:2]; a, b = max(1, round(w / k)), max(1, round(h / k)); q = cv2.resize(I, (a, b), interpolation=cv2.INTER_AREA); return cv2.resize(q, (w, h), interpolation=cv2.INTER_NEAREST)
def loader(I, grov, fin, linje):
    """rækkerne over linje (0-1) er allerede hentet i den fine udgave. Der, hvor den arbejder, lyser én række klodser"""
    h = I.shape[0]; O = klodser(I, grov).copy(); y = int(round(linje * h / fin) * fin) if fin >= 1 else int(linje * h); y = min(h, y); O[:y] = klodser(I, fin)[:y]; return O, y
# ---------------------------------------------------------------- sidens tekst og knapper: tegnes 4 gange så stort og regnes ned til LCD-pixels
OP = 3; INTER = {q: skia.Typeface('Inter', getattr(skia.FontStyle, q)()) for q in ('Bold', 'Normal')}
def lag(w, h, tegn, vx=0, vy=0): S = skia.Surface(w * OP, h * OP); c = S.getCanvas(); c.clear(0); c.scale(OP, OP); c.translate(-vx, -vy); tegn(c); a = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; a = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA); return a[..., :3], a[..., 3:]
def paa(P, L): f, a = L; P[:] = P * (1 - a) + np.power(np.clip(f / np.maximum(a, 1e-4), 0, 1), 2.2) * a if False else P * (1 - a) + np.power(np.clip(f, 0, 1), 2.2) * a; return P
@functools.lru_cache(256)
def F(st, fed=True): f = skia.Font(INTER['Bold' if fed else 'Normal'], st); f.setSubpixel(True); return f
def farve(f, a=1.): return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(f[0] / 255, f[1] / 255, f[2] / 255, a))
def tx(c, s, x, y, st, f=(236, 240, 246), fed=True, just='v', a=1.): q = F(st, fed); b = q.measureText(s); c.drawString(s, x - b * {'v': 0, 'm': .5, 'h': 1}[just], y, q, farve(f, a)); return b
def rr(c, x0, y0, x1, y1, r, f, a=1., st=None): p = farve(f, a); st and (p.setStyle(skia.Paint.kStroke_Style), p.setStrokeWidth(st)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r), p)
def pil(c, x, y, s=1.):
    q = skia.Path(); P = [(0, 0), (0, 17), (4, 13.2), (6.8, 19.6), (9.6, 18.4), (6.8, 12.2), (12.2, 12.2)]; q.moveTo(x, y); [q.lineTo(x + a * s, y + b * s) for a, b in P[1:]]; q.close(); c.drawPath(q, farve((255, 255, 255))); p = farve((0, 0, 0)); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(1.1 * s); c.drawPath(q, p)
AMB = (255, 164, 28)

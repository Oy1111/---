"""To trykfarver på papir: blå kuglepensblæk og gul overstregning. Alt billedstof regnes som mængde blæk (kb, ky) og bliver til farve ét sted, så fotos, streg og skrift hører sammen"""
import os, sys, functools, numpy as np, cv2
S_ = os.environ.get('SKILL') or os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); sys.path[:0] = [os.path.join(S_, 'template', 'lys'), os.path.join(S_, 'template', 'ting'), os.path.join(S_, 'stile')]
f32 = np.float32; ROD = os.environ.get('ROD', '/tmp/stor'); H = ROD + '/hent/'; Q = 1.4
BLAA = f32((.070, .150, .520)); GUL = f32((1.0, .80, .07)); PAPIR = f32((.955, .935, .870)); DB, DY = -np.log(BLAA), -np.log(GUL)
rgb8 = lambda f: tuple(int(round(255 * v)) for v in f)
def stoej(w, h, stor, seed, okt=3):
    r = np.random.default_rng(seed); U = np.zeros((h, w), f32); a = 1.
    for o in range(okt):
        n = max(2, int(w / stor * 2 ** o) + 2), max(2, int(h / stor * 2 ** o) + 2); U += a * cv2.resize(r.random((n[1], n[0])).astype(f32), (w, h), interpolation=cv2.INTER_CUBIC); a *= .5
    return (U - U.min()) / (U.max() - U.min())
glat = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
def sigm(x, a, b): return glat((x - a) / (b - a))
def blaek(g, kontrast=1., lys=0., maks=1.35, gam=1.1):
    """gråt foto (0-1) -> hvor meget blåt blæk"""
    g = np.clip((g - .5) * kontrast + .5 + lys, 0, 1); return maks * (1 - g) ** gam
def raster(kb, trin=7., styrke=.55, vinkel=45.):
    """trykkeriets prikker"""
    h, w = kb.shape; y, x = np.mgrid[0:h, 0:w].astype(f32) / Q; a = np.radians(vinkel); u, v = (x * np.cos(a) + y * np.sin(a)) * 2 * np.pi / trin, (-x * np.sin(a) + y * np.cos(a)) * 2 * np.pi / trin
    s = (np.cos(u) + np.cos(v)) / 4; k = np.clip(kb / 1.35, 0, 1); return np.clip(kb + styrke * s * 4 * k * (1 - k) * 1.35, 0, 2)
def farv(kb, ky=0., seed=1, papir=PAPIR, forskudt=4, ujaevn=.10):
    h, w = kb.shape; kb = kb * (1 - ujaevn + 2 * ujaevn * stoej(w, h, 26, seed + 5, 3)); fib = stoej(w, h, 5, seed + 1, 2); sky = stoej(w, h, 420, seed + 2, 3); P = papir * (.965 + .05 * fib + .03 * sky)[..., None]
    if not np.isscalar(ky): ky = np.roll(ky, (forskudt, -forskudt), (0, 1)) * (1 - ujaevn * .5 + ujaevn * stoej(w, h, 30, seed + 9, 3))
    return np.clip(P * np.exp(-kb[..., None] * DB) * np.exp(-(np.asarray(ky, f32)[..., None] if not np.isscalar(ky) else ky) * DY), 0, 1)
class Lag:
    """en flade i scenens mål (1080x1920) med kant udenom. kb/ky = blåt/gult blæk"""
    def __init__(s, x0=-60, y0=-60, x1=1140, y1=1980): s.b = (x0, y0, x1, y1); s.w, s.h = int(round((x1 - x0) * Q)), int(round((y1 - y0) * Q)); s.kb = np.zeros((s.h, s.w), f32); s.ky = np.zeros((s.h, s.w), f32)
    def gitter(s): y, x = np.mgrid[0:s.h, 0:s.w].astype(f32); return x / Q + s.b[0], y / Q + s.b[1]
    def M(s, k, ox, oy): return f32([[k * Q, 0, (ox - s.b[0]) * Q], [0, k * Q, (oy - s.b[1]) * Q]])
    def warp(s, a, k, ox, oy, kant=cv2.BORDER_REPLICATE, v=0.): return cv2.warpAffine(a.astype(f32), s.M(k, ox, oy), (s.w, s.h), flags=cv2.INTER_CUBIC if k * Q > 1 else cv2.INTER_AREA, borderMode=kant, borderValue=v)
    def lin(s, afst=54., tyk=1.7, k=.17, x0=0., y0=0.):
        X, Y = s.gitter(); f = lambda q: np.clip(tyk / 2 + .5 - np.abs((q + afst / 2) % afst - afst / 2), 0, 1); s.kb += k * np.maximum(f(X - x0), f(Y - y0)); return s
    def gem(s, navn, seed=1, papir=PAPIR, lys=None, alfa=None, forskudt=4):
        I = farv(s.kb, s.ky, seed, papir, forskudt); I = I if lys is None else np.clip(I * lys, 0, 1); I = (I[..., ::-1] * 255 + .5).astype(np.uint8)
        if alfa is not None: I = np.dstack([I, (np.clip(alfa, 0, 1) * 255 + .5).astype(np.uint8)])
        os.makedirs(ROD + '/pl', exist_ok=True); cv2.imwrite(f'{ROD}/pl/{navn}.png', I, [cv2.IMWRITE_PNG_COMPRESSION, 1]); open(f'{ROD}/pl/{navn}.txt', 'w').write(' '.join(map(str, s.b))); print(navn, I.shape, flush=True)
graa = lambda f: cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2GRAY).astype(f32) / 255
def form(lag, pts, blur=1.):
    """udfyldt polygon i scenens mål som maske"""
    m = np.zeros((lag.h, lag.w), np.uint8); P = [np.round((f32(p) - f32(lag.b[:2])) * Q * 16).astype(np.int32) for p in (pts if isinstance(pts, list) else [pts])]; cv2.fillPoly(m, P, 255, cv2.LINE_AA, 4); m = m.astype(f32) / 255; return cv2.GaussianBlur(m, (0, 0), blur * Q) if blur > 0 else m
def skyg(m, dx, dy, s, k): return 1 - k * cv2.GaussianBlur(cv2.warpAffine(m, f32([[1, 0, dx * Q], [0, 1, dy * Q]]), (m.shape[1], m.shape[0])), (0, 0), s * Q)
def revet(x0, y0, x1, y1, seed=1, dyb=9, trin=14):
    r = np.random.default_rng(seed); P = []; f = lambda n: np.convolve(r.normal(0, dyb, n + 6), np.ones(3) / 3, 'same')[3:3 + n]
    n = int((x1 - x0) / trin); P += [(x0 + (x1 - x0) * i / n, y0 + d) for i, d in enumerate(f(n))]; n = int((y1 - y0) / trin); P += [(x1 + d, y0 + (y1 - y0) * i / n) for i, d in enumerate(f(n))]
    n = int((x1 - x0) / trin); P += [(x1 - (x1 - x0) * i / n, y1 + d) for i, d in enumerate(f(n))]; n = int((y1 - y0) / trin); P += [(x0 + d, y1 - (y1 - y0) * i / n) for i, d in enumerate(f(n))]; return f32(P)

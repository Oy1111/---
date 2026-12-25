"""Tivoli om natten bag posen: to rigtige fotos (StockSnap, CC0) gjort til moerkeblaat med hvide, koralroede og groenne lamper. ROD/fo skal have tiv0.jpg (pariserhjul) og tiv1.jpg (karrusel)."""
import sys, os, math, functools, numpy as np, cv2
sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)) + '/..']
from lys import f32, W, H, lin, bloed, kl, d_, blod, ud, ind, mix, hxl
ROD = os.environ.get('LYS_ROD', os.environ.get('ROD', os.getcwd())); M = 200          # margen om billedet, som linsen kan se
KORAL, GROEN_, VARM, KOLD = f32((1.0, .13, .10)), f32((.10, .55, .25)), f32((1., .72, .42)), f32((.45, .62, 1.))
def skive(I, r):
    """rigtig skiveformet uskarphed: lamper bliver til runde pletter"""
    if r < 1: return I
    k = max(1, int(r / 9)); h, w = I.shape[:2]; q = cv2.resize(I, (w // k, h // k), interpolation=cv2.INTER_AREA) if k > 1 else I; R = r / k; n = int(R) + 1; y, x = np.mgrid[-n:n + 1, -n:n + 1]; d = np.hypot(x, y); K = np.clip(R + .5 - d, 0, 1) * (.8 + .2 * np.clip(d / R, 0, 1) ** 4); K = (K / K.sum()).astype(f32); q = cv2.filter2D(q, -1, K, borderType=cv2.BORDER_REFLECT); return cv2.resize(q, (w, h), interpolation=cv2.INTER_CUBIC) if k > 1 else q
def _hdr(n):
    I = lin(cv2.imread(f'{ROD}/fo/{n}.jpg'))[..., ::-1]; g = I.max(2); return I * (1 + 9 * np.clip((g - .55) / .45, 0, 1) ** 2)[..., None]
def farv(I, varm=1.):
    """bort med orange: lys bliver hvidt, koral eller groent, resten navy"""
    g = I @ f32((.35, .5, .15)); r = I[..., 0] / (g + .02); gn = I[..., 1] / (g + .02); kor = np.clip((r - 1.45) / .9, 0, 1)[..., None]; gr = np.clip((gn - 1.12) / .3, 0, 1)[..., None]; hv = f32((1., .86, .70)); C = g[..., None] * (hv * (1 - kor) + kor * f32((1.9, .42, .34)) * varm); C = C * (1 - gr) + gr * g[..., None] * f32((.35, 1.3, .6)); return C
@functools.lru_cache(4)
def plade(r=0):
    """baggrunden i (H+2M, W+2M), sloeret med en skive paa r px"""
    if r: return skive(plade(0), r)
    h, w = H + 2 * M, W + 2 * M; O = np.zeros((h, w, 3), f32); y = np.linspace(0, 1, h, dtype=f32)[:, None, None]; O += f32((.0035, .0075, .021)) * (1.25 - .8 * np.abs(y - .5) * 2)
    def paa(I, cx, cy, b, st): s = b / I.shape[1]; A = f32([[s, 0, cx - b / 2], [0, s, cy - s * I.shape[0] / 2]]); q = cv2.warpAffine(I, A, (w, h), flags=cv2.INTER_LINEAR); m = cv2.warpAffine(np.ones(I.shape[:2], f32), A, (w, h)); m = cv2.GaussianBlur(m, (0, 0), 60); O[:] += q * (m[..., None] ** 2) * st
    paa(farv(_hdr('tiv0')), 1180, 980, 1500, .30); paa(farv(_hdr('tiv1'))[:560], 330, 1360, 1250, .26)
    r_ = np.random.default_rng(8)          # lampeguirlander
    for (xa, ya, xb, yb, dyb, n, f) in ((-60, 420, 820, 300, 210, 17, VARM), (700, 260, 1560, 520, 190, 15, VARM), (-60, 830, 700, 700, 130, 15, KORAL), (820, 780, 1560, 860, 120, 13, GROEN_)):
        for i in range(n): k = (i + .5) / n; x = xa + (xb - xa) * k; yy = ya + (yb - ya) * k + dyb * 4 * k * (1 - k); cv2.circle(O, (int(x), int(yy)), 6, tuple(float(v) for v in f * r_.uniform(3.4, 7)), -1, cv2.LINE_AA)
    return O
def _boks(E, az, el, b, h, f, bl=6):
    """lampe i rundt-om-billedet: retning i grader (az 0 = bag posen, 180 = bag kameraet), el = op"""
    hh, ww = E.shape[:2]; x, y = (az / 360 + .5) * ww, (90 - el) / 180 * hh; L = np.zeros((hh, ww), f32)
    for o in (-ww, 0, ww): cv2.rectangle(L, (int(x - b / 720 * ww + o), int(y - h / 360 * hh)), (int(x + b / 720 * ww + o), int(y + h / 360 * hh)), 1., -1)
    E += (cv2.GaussianBlur(L, (0, 0), bl))[..., None] * f32(f)
@functools.lru_cache(12)
def rundt(noegle=1., kant=1., lamper=1., farve=(1., 1., 1.)):
    """rundt-om-billedet (equirekt 720 x 1440): himmel i navy, guirlander hele vejen rundt, et vindueslys skraat bag kameraet og to kantlys"""
    hh, ww = 720, 1440; E = np.zeros((hh, ww, 3), f32); y = np.linspace(0, 1, hh, dtype=f32)[:, None, None]; E += f32((.005, .011, .030)) * (1.4 - y); r = np.random.default_rng(3)
    for b in range(5):
        el0 = (16, 30, 5, -4, 44)[b]; f = (VARM, VARM, KORAL, GROEN_, KOLD)[b]; n = (74, 60, 58, 46, 34)[b]
        for i in range(n): az = i / n * ww; el = el0 - 7 * abs(math.sin(math.pi * i / n * 9)); cv2.circle(E, (int(az), int((90 - el) / 180 * hh)), 2 if b < 4 else 1, tuple(float(v) for v in f * lamper * r.uniform(3, 9)), -1, cv2.LINE_AA)
    q = np.zeros_like(E); [_boks(q, 180 + r.uniform(-170, 170), r.uniform(-14, 22), r.uniform(6, 30), r.uniform(3, 14), np.array((VARM, KORAL, KOLD, GROEN_)[r.integers(4)]) * .10, 5) for _ in range(26)]; E += q * lamper
    _boks(E, 180 - 52, 38, 22, 40, np.array((5.2, 5.6, 6.4)) * noegle, 3); _boks(E, 180 - 52, 38, 1.4, 44, np.array((-5.2, -5.6, -6.4)) * noegle * .9, 1.6); _boks(E, 180 - 52, 40, 26, 1.8, np.array((-5.2, -5.6, -6.4)) * noegle * .9, 1.6)          # vinduet med sprosser
    _boks(E, 180 + 78, 12, 7, 70, np.array((1.5, 2.0, 3.0)) * noegle, 5); _boks(E, -78, 10, 9, 90, np.array((2.6, 2.9, 3.6)) * kant, 6); _boks(E, 70, 0, 7, 80, np.array((3.0, .75, .6)) * kant, 6); _boks(E, 0, 82, 360, 9, np.array((.9, 1.0, 1.3)) * kant, 9); _boks(E, 0, -78, 360, 14, np.array((.05, .08, .16)), 12)
    return np.maximum(E, 0) * f32(farve)

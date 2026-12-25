"""det, scenerne deler: klip og fotos i lineært lys, verdener i lag, røg, uskarphed og tegning i skia"""
import os, sys, math, functools, numpy as np, cv2, skia
HER = os.path.dirname(os.path.realpath(__file__)); ROD = os.path.abspath(os.environ.get('ROD', '.')); os.environ.setdefault('LYS_ROD', ROD); os.environ.setdefault('LYS_HENT', ROD)      # ROD = arbejdsmappen: kl/ fo/ rap/ link/ k/ t/ h/
sys.path[:0] = [HER, HER + '/..', os.path.realpath(HER + '/../../ting')]; TING = os.path.realpath(HER + '/../../ting') + '/'
from lys import *; from lys import _rgba, _tf
from briller import *
def bl_(a, b, k): return a + (b - a) * k
def tr(t, a, b): k = min(1., max(0., (t - a) / (b - a))) if b > a else float(t >= a); return k * k * (3 - 2 * k)                    # blød 0-1
def ind(t, a, d=.3): k = min(1., max(0., (t - a) / d)); return 1 - (1 - k) ** 3
def fjeder(t, a, f=3.2, d=7.): u = t - a; return 0. if u <= 0 else 1 - math.exp(-d * u) * math.cos(2 * math.pi * f * u)
@functools.lru_cache(24)
def _kl(navn, i): I = cv2.imread(f'{ROD}/k/{navn}/{i:04d}.jpg'); assert I is not None, (navn, i); return lin(I)[..., ::-1].copy()
@functools.lru_cache(None)
def _nk(navn): return len(os.listdir(f'{ROD}/k/{navn}'))
def klip(navn, sek): return _kl(navn, int(np.clip(round(sek * 30), 0, _nk(navn) - 1)) + 1)
@functools.lru_cache(16)
def foto_(f): I = cv2.imread({'r': f'{ROD}/rap/', 'l': f'{ROD}/link/', 'f': f'{ROD}/fo/'}[f[0]] + f[2:]); assert I is not None, f; return lin(I)[..., ::-1].copy()
def grad(I, eks=1., maet=.82, tint=(.90, 1., 1.13)): g = (I @ f32((.25, .65, .10)))[..., None]; return (g + (I - g) * maet) * f32(tint) * eks
def lay(I, cx, cy, sk, px=.5, py=.5, rot=0., fyld=True):
    """billedet lægges, så punktet (px, py) havner i (cx, cy), forstørret sk. Uden for billedet fortsætter det sløret"""
    h, w = I.shape[:2]
    if sk < .62: k = 1 / max(1, round(.95 / sk)) if sk < .5 else .5; J = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); s = sk / k
    else: J, s = I, sk
    h, w = J.shape[:2]; a = math.radians(rot); c, d = math.cos(a) * s, math.sin(a) * s; X, Y = px * w, py * h; M = f32([[c, -d, cx - c * X + d * Y], [d, c, cy - d * X - c * Y]]); A = np.maximum(cv2.warpAffine(J, M, (W, H), flags=cv2.INTER_CUBIC if s > 1.15 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101), 0)
    if s > 1.25: A = np.maximum(A + (A - cv2.GaussianBlur(A, (0, 0), s * .8)) * .55, 0)
    if not fyld: return A
    m = np.zeros((h // 8 + 2, w // 8 + 2), f32); m[2:-2, 2:-2] = 1; m = cv2.GaussianBlur(m, (0, 0), 1.6); N = M @ np.array([[8, 0, -4], [0, 8, -4], [0, 0, 1]], f32); m = cv2.warpAffine(m, N.astype(f32), (W, H), flags=cv2.INTER_LINEAR)
    if m.min() > .995: return A
    q = cv2.GaussianBlur(cv2.resize(A, (68, 120), interpolation=cv2.INTER_AREA), (0, 0), 7); return A * m[..., None] + cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) * (1 - m[..., None])
_XM = None
def to(A, B, x=540., bl=60.):
    """A til venstre og B til højre, blødt samlet i midten"""
    k = np.clip((np.arange(W, dtype=f32) - x) / bl + .5, 0, 1)[None, :, None]; return A * (1 - k) + B * k
@functools.lru_cache(24)
def _skive(r): n = int(math.ceil(r)); y, x = np.mgrid[-n:n + 1, -n:n + 1]; K = np.clip(r + .5 - np.hypot(x, y), 0, 1).astype(f32); return K / K.sum()
def sloer(I, r):
    """uskarpt som i en linse: runde lyspletter. r i px"""
    if r < .8: return I
    k = 4 if r > 14 else 2 if r > 5 else 1; q = cv2.resize(I, (W // k, H // k), interpolation=cv2.INTER_AREA) if k > 1 else I; q = q + np.minimum(np.maximum(q - .45, 0), 2.5) * 1.6 * min(1, r / 20); q = cv2.filter2D(q, -1, _skive(round(r / k * 2) / 2), borderType=cv2.BORDER_REFLECT_101); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) if k > 1 else q
def tilskia(I): S = skia.Surface(W, H); q = (np.power(np.clip(I, 0, 1), 1 / 2.2) * 255 + .5).astype(np.uint8); c = S.getCanvas(); c.drawImage(skia.Image.fromarray(np.dstack([q, np.full((H, W), 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType, copy=True), 0, 0); return S, c
def fraskia(S): return lin(S.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3])
def lag(fn, w=W, h=H):
    """tegning i et lag: (forudganget lineær farve, alfa)"""
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); fn(c); q = _rgba(S); a = q[..., 3:]; return lin(q[..., :3] / np.maximum(a, 1e-3) * 255) * a, a[..., 0]
def P_(f=0xFFFFFFFF, a=1., streg=0, slor=0, sh=None):
    if isinstance(f, str): f = 0xFF000000 | int(f.lstrip('#'), 16)
    p = skia.Paint(AntiAlias=True, Color=f); p.setAlphaf(a)
    if streg: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(streg); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if slor: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, slor))
    if sh: p.setShader(sh)
    return p
def farv(s): return 0xFF000000 | int(s.lstrip('#'), 16)
def ned(y0, y1, *f, x0=0, x1=0): return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [farv(q) for q in f])
def rad(x, y, r, *f): return skia.GradientShader.MakeRadial(skia.Point(x, y), r, [farv(q) for q in f])
def rr(x, y, b, h, r): return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, b, h), r, r)
def txt(c, s, x, y, st, font='inter-600', f='#ffffff', a=1.):
    q = skia.Font(_tf(font), st); q.setSubpixel(True); c.drawString(s, x - q.measureText(s) / 2, y, q, P_(f, a))
@functools.lru_cache(8)
def bund(farve=(.05, .06, .08), lx=540, ly=1100, styrke=1., seed=3):
    """en rolig mørk flade med lys på"""
    y, x = np.mgrid[0:H, 0:W].astype(f32); r = np.exp(-(((x - lx) / 700) ** 2 + ((y - ly) / 620) ** 2)); n = stoej(W, H, 300, seed); return (f32(farve) * (.25 + 1.5 * r * styrke)[..., None] * (.8 + .4 * n)[..., None]).astype(f32)
def roeg_lag(t, sk=2.75):
    """den store røg: 0-1 i hele billedet. t = sekunder fra den begynder"""
    q = klip('roeg', t)[..., 1]; q = cv2.resize(q, (320, 180), interpolation=cv2.INTER_AREA); A = lay(np.dstack([q] * 3), 540, 1920, 1920 / 180. * .62, .55, 1., fyld=False)[..., 0]; B = lay(np.dstack([q[:, ::-1]] * 3), 540, 1920, 1920 / 180. * .98, .40, 1., fyld=False)[..., 0]; return np.clip(np.power(np.maximum(A, B), .75) * 1.25, 0, 1)
def tynd(t):
    """tynd røg, der altid hænger i luften. Looper hver 9,2 s"""
    u = t % 9.2; f = lambda s: cv2.resize(klip('tynd', s)[..., 1], (480, 270), interpolation=cv2.INTER_AREA); q = f(u); k = np.clip((u - 8.5) / .7, 0, 1); q = q * (1 - k) + f(u - 8.5) * k if k > 0 else q; q = np.maximum(np.power(np.maximum(q - .004, 0), .62), 0); q = q[:, 100:380]; return cv2.GaussianBlur(cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 5)
def ly(I, A, f, x=0, y=0): I *= (1 - A[..., None]); I += f; return I

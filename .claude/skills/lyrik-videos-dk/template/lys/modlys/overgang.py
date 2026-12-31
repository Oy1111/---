"""overgangene: alle er noget lyset, røgen eller hænderne gør. fa, fb = funktioner der laver billederne, p = 0-1"""
from motor import *
from motor import _rul, _roeg
from lys import whip as _whip
from stil import *
import stil
HVID = f32((.925, .855, .845)); ROED = f32((.90, .30, .16))
def glo(I, kerne, halo): h = np.clip(halo, 0, 1)[..., None]; I = 1 - (1 - np.clip(I, 0, 1)) * (1 - h * ROED); return I + (HVID - I) * np.clip(kerne, 0, 1)[..., None]
def _z(I, s, sl=0.):
    U = cv2.warpAffine(I, f32([[s, 0, 540 * (1 - s)], [0, s, 960 * (1 - s)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if sl > .003:
        for z in (1 + sl, 1 + 2 * sl): U = .5 * U + .5 * cv2.warpAffine(U, f32([[z, 0, 540 * (1 - z)], [0, z, 960 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return U
def daemp(I, f): f = np.clip(f, 0, 1); return I * (np.concatenate([f, f ** 1.8, f ** 2.0], -1) if np.ndim(f) == 3 else f32((f, f ** 1.8, f ** 2.0)))   # rødt lys dør ud som gløden i en pære, aldrig gråt
def hvid(a, b, p, t, i): f = np.exp(-((p - .45) / .20) ** 2); I = a() if p < .45 else b(); z = np.ones((H, W), f32); return glo(I, z * f ** 5 * .97, z * f ** 1.6 * .9)
def sort(a, b, p, t, i): f = np.exp(-((p - .5) / .22) ** 2); return daemp(a() if p < .5 else b(), 1 - .97 * f) + f32((.07, .06, .055)) * f
def zoom(a, b, p, t, i): return _z(a(), 1 + 1.4 * p * p, .10 * p) if p < .5 else _z(b(), 1 + .5 * (1 - p) ** 2 * 2, .16 * (1 - p))
def op_(a, b, p, t, i, r=-1):
    q = blod(p); I = a() if p < .5 else b(); d = int(round((q if p < .5 else q - 1) * H * r)); U = np.roll(I, d, 0); s = 4 * q * (1 - q) * 70; return cv2.GaussianBlur(U, (0, 0), sigmaX=.5, sigmaY=max(.5, s))
def whip_(a, b, p, t, i): q = 4 * p * (1 - p); I = a() if p < .5 else b(); d = int((p * 1.3 if p < .5 else (p - 1) * 1.3) * W * (1 if i % 2 else -1)); return cv2.GaussianBlur(np.roll(I, d, 1), (0, 0), sigmaX=max(.5, 75 * q), sigmaY=.5)
def hop(a, b, p, t, i): I = a() if p < .5 else b(); return I * (1 + .5 * np.exp(-((p - .55) / .25) ** 2))
def _bl(a, b, m): m = m[..., None]; return a() * (1 - m) + b() * m
def roeg(a, b, p, t, i): n = op(_rul(_roeg(3), 60 * t, 200 * p + 90 * i, .8)); q = -.25 + 1.5 * p; m = ss(-.16, .16, q - n); I = _bl(a, b, m); return glo(I, .35 * np.exp(-((q - n) / .06) ** 2), .75 * np.exp(-((q - n) / .14) ** 2))
def ild(a, b, p, t, i): n = op(_rul(_roeg(7), 40 * i, 500 * p, .55)); h = (H - Y_) / H; q = -.35 + 1.75 * p; d = q - h - .55 * (n - .5); I = _bl(a, b, ss(-.03, .03, d)); g = np.exp(-(d / .05) ** 2) + .5 * np.exp(-np.maximum(-d, 0) / .10) * (d < 0) + .4 * np.exp(-np.maximum(d, 0) / .12) * (d >= 0); return I + (f32((.96, .72, .50)) - I) * np.clip(g, 0, 1)[..., None]
def straale(a, b, p, t, i): x = X_ + .38 * (Y_ - 960); q = -500 + 2100 * p; d = (q - x); I = _bl(a, b, ss(-30, 30, d)); return glo(I, np.exp(-(d / 95) ** 2), .75 * np.exp(-np.abs(d) / 230))
def iris(a, b, p, t, i): r = 30 + 1350 * p ** 1.7; d = r - np.hypot(X_ - 540, Y_ - 1000); I = _bl(a, b, ss(-20, 20, d)); return glo(I, np.exp(-(d / (24 + 40 * p)) ** 2) * (1 - .5 * p), .7 * np.exp(-np.abs(d) / 120) * (1 - .4 * p))
def dobbelt(a, b, p, t, i): A, B = a(), b(); q = blod(p); return 1 - (1 - daemp(A, 1 - q ** 1.4)) * (1 - daemp(B, 1 - (1 - q) ** 1.4))
def sluk(a, b, p, t, i):
    n = 8; j = np.floor(Y_ / H * n) / n; r = np.random.default_rng(i).permutation(n) / n; o = r[np.clip((Y_ / H * n).astype(int), 0, n - 1)]; k = p * 2.3 - o * 1.1; f = np.clip(np.abs(k - .6) * 3.2, .03, 1)[..., None]; M = (k > .6).astype(f32); return daemp(_bl(a, b, M), f)
def haand(a, b, p, t, i):
    from mur import skygge
    I = a() if p < .5 else b(); y = 3900 - 3300 * p if i % 2 else 3700 - 3000 * p; s = 1 if i % 4 < 2 else -1; m = 1 - skygge([han(FLAD, 540 + s * (260 - 520 * p), y, 2500, 0, 0, s * (-24 + 34 * p), s < 0)], 22, 40, .25); d = np.exp(-((p - .5) / .17) ** 2); m = np.maximum(m, d); return I * (1 - .96 * m[..., None]) + f32((.10, .045, .035)) * (m * .5)[..., None]
OV = dict(hvid=hvid, sort=sort, zoom=zoom, op=op_, ned=lambda *q: op_(*q, r=1), whip=whip_, hop=hop, roeg=roeg, ild=ild, straale=straale, iris=iris, dobbelt=dobbelt, sluk=sluk, haand=haand)

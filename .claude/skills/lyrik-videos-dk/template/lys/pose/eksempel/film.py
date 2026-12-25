"""Emil Stabil - Boom Boom Boom: GULDFISKEPOSEN. Een pose vand, een optagelse. Alt andet skifter omkring den praecis paa ordet.
LYS_ROD=mappe med fo/ og kl/   python3 film.py stil MAPPE/ 0 30 60   |   python3 film.py del 0 136 ud.mp4"""
import sys, os, math, functools, subprocess, numpy as np, cv2
HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER, HER + '/..', HER + '/../..']; cv2.setNumThreads(1)
from lys import f32, W, H, fremkald, maerkat, vandmaerke
from tivoli import plade, rundt, skive, M, KORAL, GROEN_, VARM, KOLD, ROD, _boks
from pose import Pose
from fisk import Fisk
from rekvisit import *
import tekst
N = 1631; T = N / 30.; SL = .46875; B0 = .15          # et slag, foerste taktstreg
P = Pose(); F1, F2 = Fisk(ROD, 'roed'), Fisk(ROD, 'hvid')
sin, cos, pi = math.sin, math.cos, math.pi; f3 = lambda *v: np.array(v, f32)
def ik(k, a, b): return a + (b - a) * k
def fj(t, t0, fr=2.2, d=3.2):          # fjeder: 0 -> 1 med oversving
    u = t - t0; return 0. if u <= 0 else 1 - math.exp(-d * u) * cos(2 * pi * fr * u)
def dir_(t, L, fr, d):          # dirren efter slag
    return sum(a * math.exp(-d * (t - t0)) * sin(2 * pi * fr * (t - t0)) for t0, a in L if 0 < t - t0 < 7 / d)
def noegler(K, t):
    """[(tid, varighed, (vaerdier))] = glid til vaerdierne, fra tid"""
    v = np.array(K[0][2], float)
    for t0, d, w in K[1:]:
        if t < t0: break
        v = v + (np.array(w, float) - v) * tr(t, t0, t0 + d)
    return v
BOOM = [30.15, 30.63, 31.09, 32.02, 32.50, 32.96, 33.90, 34.38, 34.84]
# ------------------------------------------------ kameraet: posens plads og stoerrelse
KAM = [(0, 1, (540, 1190, 372)), (2.02, .62, (335, 1235, 372)), (4.0, .62, (500, 1240, 470)), (5.80, .6, (748, 1300, 385)), (7.62, .5, (540, 1240, 350)), (9.25, .6, (540, 1235, 480)), (11.15, .6, (700, 1290, 365)), (13.05, .6, (612, 1075, 262)), (14.75, .7, (540, 1245, 500)), (18.55, .5, (580, 1410, 690)), (21.42, .4, (540, 1250, 500)), (22.25, .7, (540, 1245, 480)), (23.72, .5, (540, 1245, 520)), (24.7, .6, (540, 1235, 450)), (26.05, .7, (540, 1090, 340)), (28.25, .7, (540, 1225, 430)), (31.75, .4, (540, 1215, 380)), (33.2, .5, (540, 1245, 560)), (35.6, .5, (540, 1200, 430)), (39.3, .6, (540, 1235, 470)), (42.95, .6, (540, 1235, 440)), (45.0, .7, (540, 1245, 520)), (46.62, .5, (300, 1240, 300)), (48.5, .6, (390, 1235, 390)), (50.35, .6, (540, 1235, 470)), (52.3, .9, (540, 1190, 372))]
SLAGB = [(b, .035) for b in BOOM]; STOP, SNAP = 37.99, 37.36
RYST = [(b, 9) for b in BOOM] + [(STOP, 34), (19.84, 8), (20.10, 8), (6.75, 5), (11.75, 5)]
DIRR = [(4.47, .03), (5.29, .035), (6.75, .03), (8.57, .03), (10.40, .035), (10.78, .03), (17.03, .03), (18.44, .03), (19.84, .07), (20.10, .07), (21.68, .03), (23.92, .03), (25.90, .03), (27.33, .02), (29.15, .04), (SNAP, .05), (STOP, .20), (39.91, .04), (42.35, .05), (42.79, .05), (44.24, .02), (44.67, .02), (46.82, .02), (48.90, .02), (51.12, .03)] + [(b, .075) for b in BOOM]
SVING = [(2.21, -3), (5.29, 3), (6.75, -4), (10.78, 3), (11.75, -4), (19.84, -5), (20.10, -4), (25.9, 2.5), (STOP, 5), (42.35, 3), (47.92, -7), (50.60, 3)]
def kamera(t):
    x, y, s = noegler(KAM, t); s *= 1 + .012 * sin(2 * pi * t / T * 4) + sum(a * math.exp(-7 * (t - b)) for b, a in SLAGB if t >= b); dx = dir_(t, RYST, 9., 9.) * .5; dy = dir_(t, RYST, 11., 9.); y += dy
    if SNAP < t: q = tr(t, SNAP, STOP); y += 120 * q * (1 - tr(t, STOP + .1, STOP + .9)) + (130 * math.exp(-6 * (t - STOP)) * cos(2 * pi * 2.6 * (t - STOP)) if t > STOP else 0)
    return x + dx, y, s
# ------------------------------------------------ lyset
#      noegle, kant, lamper, baggrund, (farve)
LY = [(0, 1, (1, 1, 1, 1, 1, 1, 1)), (1.20, .35, (.95, .9, .6, .42, 1, 1, 1)), (2.1, .5, (1.05, 1, .9, .8, 1, 1, 1)), (5.85, .5, (.34, 1.1, .5, .26, .8, .9, 1.15)), (7.62, .4, (.7, .9, .4, .22, .85, .95, 1.15)), (9.2, .5, (1.1, 1, .9, .70, 1, 1, 1)), (11.2, .45, (.22, .75, .35, .14, .75, .9, 1.2)), (12.72, .3, (1.15, .8, .5, .30, 1.08, 1, .88)), (13.1, .5, (.8, 1.1, 1.2, 1.15, 1, 1, 1)), (14.8, .6, (.75, .9, .9, .85, .92, 1, 1.12)), (16.98, .22, (1.35, 1.1, 1.1, .95, 1, 1, 1)), (18.5, .5, (.9, 1, .8, .60, 1, 1, 1)), (21.5, .3, (.8, 1.1, .6, .34, .9, .97, 1.1)), (22.25, .35, (.30, 1.0, .25, .10, .85, .93, 1.15)), (23.80, .25, (1.15, 1.1, 1, .9, 1.22, .92, .82)), (24.1, .5, (1.1, 1, .8, .55, 1, 1, 1)), (26.1, .6, (.22, .55, .4, .20, .8, .9, 1.2)), (28.3, .6, (.8, 1, 1, .7, 1.05, .9, .9)), (30.1, .1, (.75, 1, .9, .42, 1.5, .30, .26)), (35.65, .4, (1, 1, 1, .8, 1, 1, 1)), (39.35, .5, (.85, .9, .7, .42, .9, .97, 1.12)), (42.2, .3, (1.15, 1.1, 1, .7, 1, 1, 1)), (43.0, 1.3, (1.1, 1, .9, .85, 1.18, .98, .78)), (45.0, .9, (1.25, 1, 1.2, 1.35, 1.36, .97, .64)), (46.6, .35, (.35, .8, .35, .16, .85, .93, 1.12)), (48.6, .5, (.9, 1, .7, .45, 1, 1, 1)), (50.4, .6, (1.1, 1, 1, .85, 1.12, .97, .85)), (52.9, .9, (1, 1, 1, 1, 1, 1, 1))]
BLITZ = [(10.40, 2.6), (10.62, 1.4), (10.80, 3.0), (17.03, .9), (44.67, .5), (46.54, .5)]
@functools.lru_cache(None)
def dele_():
    a, b, c = rundt(1, 0, 0), rundt(0, 1, 0), rundt(0, 0, 1); n = rundt(0, 0, 0); v = np.zeros_like(n); _boks(v, 0, -66, 330, 34, np.array((5.0, 1.9, .45)), 16); _boks(v, 170, -40, 80, 26, np.array((3.5, 1.2, .3)), 16); k = np.zeros_like(n); _boks(k, 150, 62, 60, 40, np.array((5.5, 5.0, 3.9)), 8); f = np.zeros_like(n); _boks(f, 205, 10, 20, 20, np.array((14, 14, 15.)), 4); return a - n, b - n, c - n, n, v, k, f
def lys(t):
    v = noegler(LY, t); a, b, c, n, varm, kegle, bl = dele_(); fl = sum(s * math.exp(-13 * (t - q)) for q, s in BLITZ if t >= q); pu = .10 * math.exp(-5 * ((t - B0) % (2 * SL))); bo = sum(math.exp(-6 * (t - q)) for q in BOOM if 0 <= t - q < 1); E = a * (v[0] + .5 * fl) + b * (v[1] * (1 + pu) + .9 * bo) + c * (v[2] * (1 + pu)) + n; E *= f32(v[4:])
    ild = tr(t, 26.35, 26.8) * (1 - tr(t, 28.2, 28.55)) * (.9 + .1 * sin(37 * t) + .07 * sin(23 * t + 1)); tro = tr(t, 12.70, 12.95) * (1 - tr(t, 13.1, 13.5))
    if ild > 0: E += varm * ild
    if tro > 0: E += kegle * tro
    if fl > .05: E += bl * min(fl, 3) * .8
    return E, v, fl, bo, ild, tro
# ------------------------------------------------ baggrunden
@functools.lru_cache(None)
def flader(): return plade(38), plade(64)
def bagtaeppe(t, v, bo):
    A, _ = flader(); x, y, s = kamera(t); z = 1.0 + .06 * (s / 430 - 1) + .03 * sin(2 * pi * t / T); dx = (540 - x) * .10 + 14 * sin(2 * pi * t / T * 2); dy = (1200 - y) * .06; h, w = A.shape[:2]
    if SNAP < t < STOP + .12:          # faldet: verden suser opad
        q = min(t, STOP) - SNAP; vej = 2600 * q ** 1.7; k = int(np.clip(3000 * 1.7 * q ** .7 / 30 * .8, 1, 420)) if t < STOP else 1; Q = cv2.resize(A, (w // 4, h // 4), interpolation=cv2.INTER_AREA); Q = np.concatenate([Q, Q[::-1]], 0); Q = np.roll(Q, -int(vej / 4), 0); Q = cv2.blur(Q, (1, max(1, k // 4))); B = cv2.resize(Q[:h // 4], (w, h), interpolation=cv2.INTER_LINEAR)
        if t > STOP: B = B * (1 - tr(t, STOP, STOP + .12)) + A * tr(t, STOP, STOP + .12)
    else: B = cv2.warpAffine(A, f32([[z, 0, w / 2 * (1 - z) + dx], [0, z, h / 2 * (1 - z) + dy]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    B = B * (v[3] * (1 + .8 * bo) * f32(v[4:])); B += f3(.0022, .0045, .012); return B
def snor(B, x0, y0, x1, y1, b=5., lys=1., farve=(.42, .36, .30)):
    """en snor (to traade), med margenen lagt til"""
    n = max(2, int(abs(y1 - y0) / 30)); L = np.zeros(B.shape[:2], f32); xa, xb = int(max(0, min(x0, x1) + M - 20)), int(min(B.shape[1], max(x0, x1) + M + 20)); L = L[:, xa:xb]; q = np.int32(np.array([(x0 + M - xa, y0 + M), (x1 + M - xa, y1 + M)]) * 16); cv2.line(L, tuple(map(int, q[0])), tuple(map(int, q[1])), 1., max(1, int(b)), cv2.LINE_AA, 4); yy = np.arange(L.shape[0], dtype=f32)[:, None]; L = L[..., None]; B[:, xa:xb] = B[:, xa:xb] * (1 - L) + L * f32(farve) * lys * (.55 + .45 * np.sin(yy * 1.05 + np.arange(xb - xa, dtype=f32)[None] * .7) ** 2)[..., None]
SMAA = [(120, 950, 158, 7, 0), (962, 930, 150, 8, 1), (300, 830, 104, 13, 2), (806, 815, 98, 14, 3), (110, 1430, 172, 6, 2), (985, 1440, 178, 6, 0), (330, 1690, 150, 8, 1), (760, 1705, 146, 8, 3)]
SLUK = [1.17, 1.24, 1.31, 1.38, 1.46, 1.55, 1.61, 1.67]
def smaa(B, t):
    """de andre poser i boden. De snakker (BLA), og de slukkes en for en"""
    q = smaaposer(P, F1)
    pu = 1 + sum(.22 * math.exp(-7 * (t - b)) * (1 - math.exp(-50 * (t - b))) for b in BOOM if 0 < t - b < 1); rr = 31 < t < 35
    for i, (x, y, s, sl, k) in enumerate(SMAA):
        s *= pu
        l = (1 - tr(t, SLUK[i] - .05, SLUK[i] + .10)) if t < 10 else tr(t, 31.8, 32.0) * (1 - tr(t, 33.2, 33.45)) if t < 40 else tr(t, 53.30 + .10 * i, 53.55 + .10 * i)
        if l <= .01: continue
        r = 2.2 * sin(2 * pi * t / T * 14 + i * 1.7) + (3.5 * math.exp(-3 * ((t - B0 + i * .12) % (2 * SL))) * sin(9 * t + i) if t < 2 else 0); yk = y - 1.02 * s; snor(B, x + (y - 1.02 * s) * .0, -M, x, yk, 3, .25 * l); X, Y = x + sin(math.radians(-r)) * -1.02 * s * -1, yk + 1.02 * s * cos(math.radians(r)); I = q[k]; saet(B, I, X + M, Y + M + (320 - 360) * s / 230., I.shape[1] * s / 230., r, l, sl, lys=f3(1.9, .42, .34) if rr else .95, gem=True)
        if t < 3 or t > 53: d = maerke('BLA', 'ÆV', 'BLA BLA') if i % 2 else maerke('BLA|BLA', 'HØR', 'NU HER'); saet(B, d, x + s * .52 + M, yk + s * .62 + M, s * .62, 9 * sin(5 * t + i) - r, l, sl * .45, lys=.8, gem=True)
_ST = None
def stime(B, t):
    """tusindvis af graa fisk i moerket bagved"""
    global _ST
    k = tr(t, 7.75, 8.6) * (1 - tr(t, 9.15, 9.5))
    if k <= 0: return
    if _ST is None: g = lambda q: np.dstack([(q[..., :3] @ f3(.3, .5, .2))[..., None] * f3(.50, .72, 1.05), q[..., 3]]).astype(f32); _ST = [[g(F2.tegn(260, i / 10. / 2.1, y, 1.1)) for i in range(10)] for y in (.12, pi - .12)]
    r = np.random.default_rng(12); n = 330; z = np.sort(r.uniform(.10, 1., n) ** 1.5); x0, y0, fa, v, re = r.uniform(-.1, 1.1, n), r.uniform(0, 1, n), r.integers(0, 10, n), r.uniform(.04, .10, n), r.random(n) < .82
    for i in range(n):
        if r.random() > k * 1.05: continue
        u = (x0[i] + (1 if re[i] else -1) * v[i] * (t - 7.7) * (.5 + z[i])) % 1.2 - .1; b = 40 + 330 * z[i] ** 2.2; x, y = u * (W + 2 * M), 330 + y0[i] * 1500 + 24 * sin(t * 1.3 + i); d = math.hypot((x - M - 540) / 330, (y - M - 1240) / 400); saet(B, _ST[0 if re[i] else 1][int(t * 21 + fa[i]) % 10], x, y, b, 5 * sin(t + i), min(1, .35 + z[i]), 0 if b > 90 and b < 250 else (0 if b < 90 else 3), lys=(.20 + .75 * z[i]) * k * (.5 + .5 * min(1, d)), gem=True)
@functools.lru_cache(None)
def profil():
    """hovedet i profil mod lamperne: sort, med lys i kanten"""
    p = np.array([(640, 1975), (690, 1900), (560, 1800), (470, 1740), (415, 1705), (340, 1708), (268, 1696), (238, 1655), (242, 1610), (226, 1580), (238, 1556), (210, 1536), (216, 1508), (232, 1486), (206, 1462), (160, 1440), (152, 1414), (176, 1370), (208, 1310), (216, 1262), (204, 1216), (206, 1150), (226, 1040), (270, 930), (350, 830), (470, 752), (610, 720), (760, 745), (880, 820), (962, 940), (990, 1080), (970, 1230), (915, 1370), (872, 1480), (860, 1590), (890, 1720), (960, 1810), (1100, 1900), (1400, 1990), (1400, 2200), (400, 2200)], f32)
    n = len(p); O = []
    for i in range(n - 1):
        a, b, c, d = p[max(0, i - 1)], p[i], p[i + 1], p[min(n - 1, i + 2)]
        for u in np.linspace(0, 1, 14, endpoint=False): O.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    m = np.zeros((H + 2 * M, W + 2 * M), f32); cv2.fillPoly(m, [np.int32((np.array(O) + M) * 16)], 1., cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), 2.2); g = cv2.GaussianBlur(m, (0, 0), 16); gx = cv2.Sobel(g, cv2.CV_32F, 1, 0) * 20; kv, kh = np.clip(-gx * -1, 0, None), np.clip(-gx, 0, None); r = np.clip(1.25 - g * 1.35, 0, 1) * m; x = np.linspace(0, 1, m.shape[1], dtype=f32)[None]; K = r[..., None] ** 1.6 * (f3(.42, .55, .90) * (1 - x)[..., None] * 1.2 + f3(1.05, .22, .16) * x[..., None] * 1.1) + f3(.004, .007, .016); return np.dstack([K * m[..., None], m])
def kurve(B, t, bo):
    """lampeguirlanden bliver til en hjertekurve"""
    k = tr(t, 28.3, 29.1) * (1 - tr(t, 35.55, 35.9))
    if k <= 0: return
    n = 62
    for i in range(n):
        x = -60 + (W + 120) * i / (n - 1); y = 745 + 50 * sin(pi * i / (n - 1)); u = 0
        for b in BOOM + [29.15]:
            c = (t - b) * 1500 - 60; d = (x - c) / 46.
            if 0 < t - b < .9: u += (-1.0 * math.exp(-(d) ** 2) + .48 * math.exp(-((d - 1.5) / .7) ** 2) + .30 * math.exp(-((d + 1.6) / .8) ** 2)) * math.exp(-.7 * (t - b))
        y += 120 * u; l = (.5 + 1.1 * min(1.2, abs(u)) + .3 * bo) * k; r = 15 + 5 * min(1, abs(u)); _lampe(B, x + M, y + M, r, f3(1., .20, .13) * 1.0 * l)
@functools.lru_cache(8)
def _skive(r): n = r + 3; y, x = np.mgrid[-n:n + 1, -n:n + 1].astype(f32); d = np.hypot(x, y); return (np.clip(r + .5 - d, 0, 1) * (.72 + .28 * np.clip(d / r, 0, 1) ** 5))[..., None], n
def _lampe(B, x, y, r, f):
    m, n = _skive(int(r)); a, b = int(x), int(y)
    if a - n < 0 or b - n < 0 or a + n >= B.shape[1] or b + n >= B.shape[0]: return
    B[b - n:b + n + 1, a - n:a + n + 1] += m * f
def glorie(B, x, y, r, f):
    """lygte: skarp kerne, bloed glorie og en vandret stribe"""
    n = int(r * 5); x0, y0, x1, y1 = max(0, int(x) - n), max(0, int(y) - n), min(B.shape[1], int(x) + n), min(B.shape[0], int(y) + n)
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(f32); d = np.hypot(xx - x, yy - y) / r; k = np.exp(-(d / .42) ** 2) * 3.2 + .30 * np.exp(-d / .8) + .16 * np.exp(-np.abs(yy - y) / (r * .06)) * np.exp(-np.abs(xx - x) / (r * 1.6)); k *= np.clip((5 - d) / 1.5, 0, 1); B[y0:y1, x0:x1] += k[..., None] * f32(f)
def bag_ved(B, t, v, bo, ild, tro):
    if t < 2.0 or t > 53.2 or 31.7 < t < 33.5: smaa(B, t)
    if 5.85 < t < 7.75:          # katten: foerst oejnene, saa hovedet
        a = tr(t, 6.0, 6.75) * (1 - tr(t, 7.45, 7.72)); o = tr(t, 5.95, 6.25) * (1 - tr(t, 7.5, 7.72)); K, O = kat(); bl = 1 - math.exp(-((t - 6.42) / .06) ** 2); r = 3 * sin(t * 2.2) - 4; b = 790 + 60 * tr(t, 6.6, 7.2); y = 1290 - 60 * tr(t, 6.0, 6.9) ; saet(B, K, 306 + M, y + M, b, r, a, 2.2); saet(B, O, 306 + M, y + M, b, r, o * bl, 2.2, lys=1.5, plus=True)
    stime(B, t)
    if 11.4 < t < 13.4:          # hajen
        q = tr(t, 11.55, 12.35); ud = tr(t, 12.72, 13.3); a = q * (1 - ud); saet(B, haj(), 330 + M + 50 * sin(t * 1.7), 1120 + M - 60 * ud, 560 + 620 * q + 50 * (t - 11.4) - 500 * ud, 4 * sin(t * 2.1), a, 5 - 3.4 * q + 6 * ud, lys=1.0)
    if tro > 0:          # lyset ovenfra
        h, w = B.shape[:2]; y, x = np.mgrid[0:h:4, 0:w:4].astype(f32); yy = y - 40; c = np.exp(-((x - kamera(t)[0] - M) / (90 + .30 * np.maximum(yy, 0))) ** 2 * 1.4) * np.clip(1.15 - yy / 2100, 0, 1); B += cv2.resize(c, (w, h))[..., None] * f3(.40, .35, .25) * tro
    if 13.0 < t < 15.3: a = tr(t, 13.05, 13.5) * (1 - tr(t, 14.8, 15.2)); Q = profil(); z = 1 + .03 * (t - 13); h, w = Q.shape[:2]; Q = cv2.warpAffine(Q, f32([[z, 0, w / 2 * (1 - z) + 260 * (1 - tr(t, 13.05, 13.6))], [0, z, h * .55 * (1 - z)]]), (w, h), borderMode=cv2.BORDER_REPLICATE); B *= 1 - Q[..., 3:] * a * .985; B += Q[..., :3] * a
    kurve(B, t, bo)
    if 46.5 < t < 50.4:          # Mercedes, og bagefter vejen forbi
        q = tr(t, 46.55, 47.5); fr = max(0, t - 47.92); ud = fr ** 2.1; K = mercedes(); b = (640 + 330 * q) * (1 + 1.1 * ud); x, y = 700 + 260 * ud, 1230 - 40 * q + 130 * ud; a = tr(t, 46.55, 47.1) * (1 - tr(t, 48.42, 48.62)); on = tr(t, 46.80, 46.86) * (1 - .45 * math.exp(-((t - 46.98) / .03) ** 2)); s = b / K.shape[1]
        if a > 0: saet(B, K, x + M, y + M, b, 0, a, 1.2 + 9 * min(1, ud * 2), lys=.35 + .85 * on); [glorie(B, x + M + (lx - K.shape[1] / 2) * s, y + M + (ly - K.shape[0] / 2) * s, 62 * s * (1 if g == 1 else .55), f3(1.0, .96, .90) * on * a * g * 1.25) for lx, ly, g in LAMPER]
        r = np.random.default_rng(6); vv = tr(t, 47.8, 48.3) * (1 - tr(t, 49.9, 50.35))
        for i in range(46):          # lygter suser forbi
            if vv <= 0: break
            u = (r.random() + (t - 47.8) * r.uniform(.8, 1.5)) % 1.; an = r.uniform(-.55, .30) + (0 if r.random() < .5 else pi); R = 60 + 1250 * u ** 2.4; f = (VARM, VARM, KORAL, KOLD)[r.integers(4)]; L = 14 + 240 * u ** 2.2; c, q_ = cos(an), sin(an); x0, y0 = 560 + R * c, 1060 + R * q_ * .8; p0, p1 = (int(x0 + M), int(y0 + M)), (int(x0 + L * c + M), int(y0 + L * q_ * .8 + M)); g = np.zeros(3); X0, X1, Y0, Y1 = max(0, min(p0[0], p1[0]) - 24), min(B.shape[1], max(p0[0], p1[0]) + 24), max(0, min(p0[1], p1[1]) - 24), min(B.shape[0], max(p0[1], p1[1]) + 24)
            if X1 - X0 < 4 or Y1 - Y0 < 4: continue
            Z = np.zeros((Y1 - Y0, X1 - X0), f32); cv2.line(Z, (p0[0] - X0, p0[1] - Y0), (p1[0] - X0, p1[1] - Y0), 1., int(3 + 13 * u ** 2), cv2.LINE_AA); B[Y0:Y1, X0:X1] += cv2.GaussianBlur(Z, (0, 0), 1.5 + 4 * u)[..., None] * f * .9 * vv * min(1, u * 4)
        if 48.7 < t < 50.35: q = fj(t, 48.78, 1.9, 5); saet(B, fartskilt(), 850 + M + 5 * q, 1335 + M + 700 * (1 - min(1, q)), 380, 3 * sin(2.3 * t), 1 - tr(t, 49.45, 49.72), 1.6, lys=.75)
# ------------------------------------------------ fiskene (posens enheder, SI = 620 px pr. enhed)
SI = 620.; NF = 1240
def bane(t, f, af, amp=.27, n=8, y0=-.17):
    ph = 2 * pi * (t / T * n + af); x = amp * sin(ph); c = cos(ph); gir = pi / 2 * (1 - math.tanh(8.5 * c)); vend = 1 / math.cosh(8.5 * c) ** 2; return x, y0 + .055 * sin(2 * ph + 1.1 + f) + .02 * sin(3 * ph), gir, vend
TO = [(5.20, 5.75, 1), (12.9, 13.5, 0), (23.80, 24.4, 1), (31.7, 31.9, 1), (39.2, 39.8, 0), (43.35, 44.1, 1), (52.55, 53.7, 0)]
def to(t):
    k = 0.
    for a, b, m in TO: k += (m - k) * tr(t, a, b)
    return k
FREM = 1 - np.linspace(0, 1, 260)
def krop(t, f, af, **k): return np.interp(FREM * .20, np.linspace(0, .20, 12), [bane(t - q, f, af, **k)[2] for q in np.linspace(0, .20, 12)])          # hovedet drejer foerst, halen kommer bagefter
AF2 = lambda t: .56 if t < 41 else -.03
def fisk(I, t, k2, li, fa=1.):
    a = 2.1; st = tr(t, 5.2, 5.8) * (1 - tr(t, 12.9, 13.5)) + tr(t, 23.8, 24.4) * (1 - tr(t, 39.2, 39.8)) + tr(t, 43.3, 44.1) * (1 - tr(t, 52.55, 53.7)); L = 640 - 130 * st; sam = tr(t, 50.55, 51.2) * (1 - tr(t, 52.3, 52.9)); x, y, g, v = bane(t, 0, .06); fast = tr(t, 21.55, 21.75) * (1 - tr(t, 22.15, 22.45)); U = []
    skr = math.exp(-((t - 6.9) / .35) ** 2) + math.exp(-((t - 12.) / .5) ** 2)
    if k2 > .001: x2, y2, g2, v2 = bane(t, 2, AF2(t), .27, 8, -.40 + .02 * sam); y += .11 * st; x2 = x2 * k2 + (1.0 if g2 > 1.5 else -1.0) * (1 - k2) * 1.1; U.append((F2, x2, y2, -krop(t, 2, AF2(t)), v2, 500, cos(2 * pi * (t / T * 8 + .5))))
    U.append((F1, x, y + .05 * skr, -krop(t, 0, .06), v, L, -1))
    for F, x, y, g, v, L, z in U: q = F.tegn(L, t, g, .85 + .5 * v + 1.2 * skr, 0. if F is F1 else 2., 2.13, 0., li); q = cv2.blur(q, (int(5 + 16 * v) | 1, 1)) if v > .12 else q; saet(I, q, NF / 2 + x * SI, NF / 2 - y * SI, q.shape[1], (7 * sin(2 * pi * t / T * 16) - 14 * skr) * cos(g[-1]), fa)
    return U
def synk(t, t0, x0, i, fart=.42, bund=-1.2):
    """tingen falder i vandet ved t0 og synker med slinger"""
    u = t - t0; return x0 + .07 * sin(2.1 * u + i * 2.4), .34 - fart * (u + .25 * (1 - math.exp(-6 * u))), 26 * sin(1.8 * u + i * 1.7) + (i * 47) % 60 - 30
BRUG = [(24.24 + .20 * i, (-.35, .22, .02, .40, -.15, .30, -.42, .10, -.02)[i], i) for i in range(9)]
TING = [('rolex', 42.30, -.30), ('noegle', 42.38, .26), ('sko_h', 42.50, .02), ('iphone', 42.62, -.42), ('moent20', 42.70, .42), ('nokia', 42.80, .16), ('richard_mille', 42.90, -.16), ('moent10', 43.0, .33), ('seddelbundt', 43.08, -.05)]
def indhold(t, li):
    """(foran, bagest) i vandet"""
    A = np.zeros((NF, NF, 4), f32); B = None; k2 = to(t); bo = []; r = np.random.default_rng(9)
    if 21.4 < t < 22.7:          # hovedskallen: fisken sidder fast i oejet
        fa_ = 1 - tr(t, 21.52, 21.66) * (1 - tr(t, 22.42, 22.56)); k = fj(t, 21.45, 1.7, 5.5) * (1 - tr(t, 22.45, 22.68)); Z, hu = kranie(); s = 640 / Z.shape[1]; X, Y = NF / 2, NF / 2 + 190 + 500 * (1 - min(1.05, k)); saet(A, Z, X, Y, 640, 2 * sin(t * 3), min(1, k * 1.3), lys=.9 * li); hx, hy = X + (hu[0][0] - Z.shape[1] / 2) * s, Y + (hu[0][1] - Z.shape[0] / 2) * s; q = F1.tegn(430, t, .10 + .12 * sin(8 * t), 1.5, 0, 3.2, 0, li); h, w = q.shape[:2]; xx = np.arange(w, dtype=f32)[None, :, None]; q = q * np.clip((xx - w * .40) / 14, 0, 1); saet(A, q, hx - w * .42 + w / 2 - 20 + 6 * sin(16 * t), hy, w, -6 + 3 * sin(9 * t), 1 - fa_); bo += [(.42 + .03 * sin(5 * t + i), -.1 + ((t * .5 + i * .23) % .5), .012 + .006 * (i % 3)) for i in range(5)]
    fa = 1 - tr(t, 21.52, 21.66) * (1 - tr(t, 22.42, 22.56))
    if fa > 0: fisk(A, t, k2, li, fa)
    if 24.1 < t < 26.9:          # penge synker
        B = np.zeros((NF, NF, 4), f32)
        for t0, x0, i in BRUG:
            if t < t0: continue
            x, y, g = synk(t, t0, x0, i, .55); u = t - t0; L = A if i in (2, 5) else B; f = 1 - tr(t, 26.2, 26.75)
            if i % 3 == 2: saet(L, ting('moent%d' % (20, 10, 5)[i // 3]), NF / 2 + x * SI, NF / 2 - y * SI, 190, g * 2, f, lys=1.1 * li, sx=max(.16, abs(cos(3.1 * u + i))))
            else: saet(L, seddel(int((34 + 22 * sin(2.0 * u + i)) / 6), int((30 * sin(1.5 * u + 2 * i)) / 6), int(4 * sin(2.6 * u + i)), (1000, 1000, 500, 1000, 200)[i % 5]), NF / 2 + x * SI, NF / 2 - y * SI, 400, g, f, lys=1.05 * li)
            if u < .8: bo += [(x + .05 * cos(j * 2.4), y + .1 + .12 * j * u, .010 + .005 * (j % 3)) for j in range(6)]
    if 39.9 < t < 41.6: x, y, g = synk(t, 39.91, .30, 1, .50); u = t - 39.91; saet(A, ting('moent20'), NF / 2 + x * SI, NF / 2 - y * SI, 250, g, 1., lys=1.25 * li, sx=max(.14, abs(cos(3.6 * u)))); bo += [(x + .06 * cos(j * 2.1), y + .1 + .16 * j * u, .010 + .006 * (j % 3)) for j in range(9)] if u < 1 else []
    if 42.25 < t < 44.6:
        B = np.zeros((NF, NF, 4), f32); f = 1 - tr(t, 43.9, 44.4)
        for i, (n, t0, x0) in enumerate(TING):
            if t < t0: continue
            x, y, g = synk(t, t0, x0, i, .62); u = t - t0; saet(A if i in (1, 4, 7) else B, ting(n), NF / 2 + x * SI, NF / 2 - y * SI, 330 if not n.startswith('moent') else 170, g * 1.3, f, lys=1.1 * li, sx=max(.2, abs(cos(2.6 * u))) if n.startswith('moent') else 1)
            if u < .7: bo += [(x + .06 * cos(j * 2.4), y + .12 + .14 * j * u, .009 + .005 * (j % 3)) for j in range(7)]
    for i in range(7):          # altid et par bobler fra gaellerne
        u = (t / T * 22 + i / 7.) % 1.; bo.append((.30 * sin(i * 2.3) + .015 * sin(9 * u + i), -.35 + .62 * u, (.007 + .005 * (i % 3)) * (1 - .3 * u)))
    if 22.4 < t < 26 or 45.5 < t < 47: k = tr(t, 23.8, 24.2) * (1 - tr(t, 24.6, 25.0)) + tr(t, 45.62, 46.15) * (1 - tr(t, 46.6, 46.8)); bo += [(.30 * sin(a) ** 3 * k, .02 + (.24 * cos(a) - .09 * cos(2 * a) - .035 * cos(3 * a)) * k, .015 * k) for a in np.linspace(0, 2 * pi, 22, endpoint=False)] if k > .02 else []
    if 43.0 < t < 44.4: bo += [(r.uniform(-.5, .5), -.8 + 1.1 * ((t - 43.) * r.uniform(.6, 1.3) + r.random() * .3) % 1.1, r.uniform(.006, .018)) for _ in range(40)] if t > 43.8 else []
    bobler(A, [b for b in bo if b[1] < .27], SI, .8 * li + .15); return A, B
# ------------------------------------------------ prismaerket paa posen: (tid, tekst, hoved, fod, logo)
MRK = [(-1, '10,-', 'GEVINST', 'TIVOLI', None), (2.72, 'ÆGTE', '100 %', 'IKKE SILIKONE', None), (4.47, '1', 'KUN', 'STK.', None), (5.29, '2', 'NU', 'STK.', None), (6.75, 'PAS|PÅ', 'OBS', 'KAT', None), (8.57, '1.000.|000.000.|000.000', '1 UD AF', 'TRILLION', None), (10.40, '', 'STIL', 'IKON', 'louis-vuitton'), (12.79, 'TRO', '100 %', 'PÅ DET', None), (14.67, 'DIG', 'KUN', 'I MIT HOVEDE', None), (17.03, 'KLAR', 'HELT', 'SOM VAND', None), (18.44, '', 'POSE', '4,-', 'netto-sort'), (21.68, 'FAST', 'SIDDER', 'I HOVEDET', None), (23.92, 'DIG', 'JEG HAR', 'OG MIG', None), (25.90, '1.000', 'BRUG', 'KRONER', None), (27.83, 'KAN|IKKE', 'MIG', 'BRÆNDES', None), (29.15, '128', 'PULS', 'BPM', None), (37.99, 'FAST', 'SIDDER', '3M SUPERLIM', '3m'), (40.97, 'MIN', 'DU ER', 'KUN MIN', None), (42.35, '1.000', 'ØNSKER', 'TING', None), (43.79, 'DIG', 'KUN', 'SUPER FINT', None), (46.82, '', 'NÆSTE', 'BENZ', 'mercedes-stjerne'), (48.90, '100', 'MED', 'KM/T', None), (51.12, '2', 'SAMMEN', 'STK.', None), (53.41, '10,-', 'GEVINST', 'TIVOLI', None)]
def haenger(I, t, kx, ky, S, li, krang):
    i = max(j for j, m in enumerate(MRK) if t >= m[0] - .10); m = MRK[i]; u = np.clip((t - m[0] + .10) / .20, 0, 1); a = m if u > .5 else MRK[i - 1]; sx = abs(cos(pi * u)); b = min(S * .46, 260); kick = dir_(t, [(q[0], 13) for q in MRK[1:]] + [(STOP, 24)], 1.7, 2.4); r = -13 + kick + 2.5 * sin(2 * pi * t / T * 13) + krang * .4; ax, ay = kx + S * .03, ky + S * .03; l = min(S * .58, 270); an = math.radians(56 + kick * .8 + 3 * sin(2 * pi * t / T * 13 + 1)); hx, hy = ax + l * sin(an), ay + l * cos(an); d = maerke(*[a[1], a[2], a[3], a[4]]); h = b * 1.4; q = math.radians(r); cx, cy = hx - sin(q) * h * .39, hy + cos(q) * h * .39
    L = np.zeros((int(l) + 60, int(l) + 80), f32); o = (ax - 30, ay - 30); mid = ((ax + hx) / 2 - 6, (ay + hy) / 2 + 14); p = np.array([((1 - w) ** 2 * ax + 2 * w * (1 - w) * mid[0] + w * w * hx - o[0], (1 - w) ** 2 * ay + 2 * w * (1 - w) * mid[1] + w * w * hy - o[1]) for w in np.linspace(0, 1, 12)]); cv2.polylines(L, [np.int32(p * 16)], False, 1., 3, cv2.LINE_AA, 4); x0, y0 = int(o[0]), int(o[1]); Z = np.dstack([L[..., None] * f3(.75, .66, .55) * .8 * li, L]); saet(I, Z, x0 + Z.shape[1] / 2, y0 + Z.shape[0] / 2, Z.shape[1])
    sk_ = np.dstack([np.zeros_like(d[..., :3]), d[..., 3] * .55]); saet(I, sk_, cx + 12, cy + 18, b, r, 1., 9, sx=max(.03, sx)); saet(I, d, cx, cy, b, r, 1., lys=(.30 + .62 * li) * (.8 + .3 * sx), sx=max(.03, sx))
def elastik(I, kx, ky, S, r, li):
    """det koralroede baand om knuden"""
    w, h = int(S * .20) | 1, int(S * .12) | 1; yy, xx = np.mgrid[0:h, 0:w].astype(f32); x, y = (xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2); K = np.zeros((h, w, 4), f32)
    for i in range(4):
        c = -.60 + .40 * i + .14 * (1 - x * x) + .10 * x * (-1) ** i; d = (y - c) / .22; a = np.clip((1 - np.abs(d)) * 4, 0, 1) * np.clip((.94 - np.abs(x)) * 20, 0, 1); s = np.sqrt(np.clip(1 - d * d, 0, 1)) * (.35 + .65 * np.sqrt(np.clip(1 - x * x, 0, 1))); g = np.exp(-(((x + .35) / .13) ** 2 + ((d + .35) / .3) ** 2)); K = K * (1 - a[..., None]) + np.dstack([s * .75 + g * .9, s * .10 + g * .8, s * .07 + g * .75, np.ones_like(a)]) * a[..., None]
    saet(I, K, kx, ky, w, r, 1., lys=.25 + .75 * li)
def foran(I, t, x, y, S, kx, ky, li, ild):
    if 2.05 < t < 4.3:          # silikonefisken paa en krog
        a = fj(t, 2.15, 1.5, 4.2); ud = tr(t, 4.0, 4.28); X, Y = 836, 1275 - 1300 * (1 - min(1.2, a)) - 1300 * ud; g = 9 * math.exp(-3.2 * max(0, t - 2.93)) * sin(2 * pi * 5 * (t - 2.93)) * (t > 2.93); r = 4 * sin(3.1 * t) + g; Q = silikonefisk(F1); w = 470; snor_f(I, X + 168, -20, X + 168, Y - 26, 2.4, .8 * li); q = cv2.resize(Q, None, fx=1 + g * .012, fy=1 - g * .012); saet(I, q, X, Y, w * (1 + g * .012), r, 1., lys=.95 * li, spejl=False); d = maerke('SILI|KONE', '100 %', 'FALSK'); saet(I, d, X + 120, Y - 200, 176, 5 + 1.2 * g + 4 * sin(2.6 * t), 1., lys=.9 * li)
    if 19.3 < t < 20.9:          # fingeren banker paa posen
        Z, sp = finger(); s = 900 / Z.shape[1]; k = tr(t, 19.35, 19.70); n = max(math.exp(-((t - b) / .055) ** 2) for b in (19.84, 20.10)); ud = tr(t, 20.35, 20.8); gx, gy = x - S * .50 - 60 * (1 - n) - 700 * (1 - k) - 800 * ud, y - S * .12 - 46 * (1 - n) - 260 * (1 - k) - 260 * ud; saet(I, Z, gx - 450 + sp[0] * s, gy + Z.shape[0] * s / 2 - sp[1] * s, 900, 0, 1., 0 if n > .5 or .1 < t - 20.12 < .2 else 2.5, lys=1.1 * li + .1, spejl=True)
    if ild > .01:          # flammen under posen
        Z, sp = lighter(); s = 1.45; op = 700 * (1 - tr(t, 26.2, 26.75)) + 700 * tr(t, 28.15, 28.55); fl = .9 + .1 * sin(31 * t) + .06 * sin(19 * t); w, h = Z.shape[1] * s, Z.shape[0] * s; saet(I, Z, x - 10 + w / 2 - sp[0] * s, y + S * 1.0 + 160 + op + h / 2 - sp[1] * s, w, 0, 1., lys=f3(1., .82, .66) * .95 * fl, plus=True); glorie(I, x - 10, y + S + 130 + op, 150, f3(1., .42, .12) * .30 * fl)
    if 38.35 < t < 39.6:          # superlimen
        a = fj(t, 38.40, 2., 5); ud = tr(t, 39.25, 39.55); X, Y = 232 - 500 * ud, 905 - 700 * (1 - min(1.1, a)) - 200 * ud; Z = lim(); saet(I, Z, X, Y, 250, -24 + 4 * sin(4 * t), 1., lys=.9 * li)
    if 49.62 < t < 50.75:          # polaroid af hende
        a = fj(t, 49.66, 1.8, 5.5); ud = tr(t, 50.45, 50.75); saet(I, polaroid_(), 826 + 60 * ud, 1335 + 900 * (1 - min(1.1, a)) + 900 * ud, 400, 8 + 5 * sin(2.6 * t), 1., lys=.9 * li)
def snor_f(I, x0, y0, x1, y1, b, l):
    B = np.zeros((int(max(4, y1 - y0)), 14, 4), f32); yy = np.arange(B.shape[0], dtype=f32)[:, None]; q = np.clip(b / 2 + .5 - np.abs(np.arange(14, dtype=f32)[None] - 7), 0, 1); B[..., 3] = q; B[..., :3] = (q * (.35 + .3 * np.sin(yy * .5) ** 2))[..., None] * l; saet(I, B, (x0 + x1) / 2, (y0 + y1) / 2, 14)
@functools.lru_cache(None)
def polaroid_():
    A = sk(500, 600, lambda c: c.drawRoundRect(skia.Rect.MakeXYWH(4, 4, 492, 592), 7, 7, skia.Paint(AntiAlias=True, Color=skia.Color(238, 233, 222)))); y = np.linspace(1., .84, 600, dtype=f32)[:, None, None]; A[..., :3] *= y * .85; q = plade(20)[900:1330, 420:850] * f3(1.5, 1.3, 1.2) + f3(.03, .05, .09); saet(q, F2.tegn(330, .9, .25, .9), 218, 226, F2.tegn(330, .9, .25, .9).shape[1], -6); q = q / (1 + q) * 1.25; xx, yy = np.meshgrid(np.linspace(-1, 1, 430), np.linspace(-1, 1, 430)); q *= (1 - .35 * (xx * xx + yy * yy))[..., None]; A[34:464, 35:465, :3] = q; Z = sk(500, 600, lambda c: _t(c, "HEND'", 250, 555, 74)); return A * (1 - Z[..., 3:]) + Z * f32((1, 1, 1, 1))
def _t(c, s, x, y, st): f = skia.Font(skia.Typeface.MakeFromFile(f'{HER}/../../../ting/ttf/caveat-700.ttf'), st); c.drawString(s, x - f.measureText(s) / 2, y, f, skia.Paint(AntiAlias=True, Color=skia.Color(30, 44, 96)))
def slut(I, t, li):
    """LIKE, FØLG og SKRIV: tre prismaerker paa snore"""
    for i, (o, h, f) in enumerate((('LIKE', '1', 'GRATIS'), ('FØLG', '2', 'RAPFRADK'), ('SKRIV', '3', 'EN SANG'))):
        t0 = 52.46 + SL / 2 * i
        if t < t0 - .05: continue
        a = fj(t, t0 - .03, 1.7, 4.4); ud = tr(t, 53.92 + .05 * i, 54.28 + .04 * i); x, y = (250, 540, 830)[i], 440 - 760 * (1 - a) - 800 * ud; r = 12 * math.exp(-2.4 * (t - t0)) * sin(2 * pi * 1.4 * (t - t0) + i) + 1.5 * sin(3 * t + i); snor_f(I, x, -40, x, y - 140, 3, .8); d = maerke(o, 'NR. ' + h, f); saet(I, np.dstack([np.zeros_like(d[..., :3]), d[..., 3] * .5]), x + 14, y + 20, 262, r, 1., 10); saet(I, d, x, y, 262, r, 1., lys=.95)
# ------------------------------------------------ hele billedet
def snoren(B, t, kx, ky, S):
    if t < SNAP: snor(B, kx, -M, kx, ky - S * .02, 6, .8); return
    u = t - SNAP; e = 420 - 2600 * u ** 1.3          # den oeverste ende springer op
    if e > -M: snor(B, kx + 40 * sin(26 * u), -M, kx + 90 * sin(20 * u), e, 6, .8)
    if t > STOP:          # limen holder: lange, blanke traade op til loftet
        k = tr(t, STOP, STOP + .08) * (1 - tr(t, 39.5, 40.1)); sm = 1 - tr(t, 39.0, 40.0)
        if k > 0:
            r = np.random.default_rng(5)
            for i in range(5): o = (i - 2) * 30; st = 1 + .3 * dir_(t, [(STOP, 1)], 3, 3); snor(B, kx + (o * 3.4 + r.uniform(-20, 20)) * sm, -M, kx + o * .22 * sm, ky - S * .03, 9 - abs(i - 2) * 2, .62 * k * st, (.72, .78, .84))
        if t > 39.5: snor(B, kx, -M, kx, ky - S * .02, 6, .8 * tr(t, 39.5, 40.1))
def scene(t):
    E, v, fl, bo, ild, tro = lys(t); li = float(np.clip(.22 + .74 * v[0] + .25 * fl + .35 * ild + .5 * tro + .12 * v[1], .2, 1.7)); tone = f32(v[4:]); B = bagtaeppe(t, v, bo); bag_ved(B, t, v, bo, ild, tro); x, y, S = kamera(t)
    krang = 1.6 * sin(2 * pi * t / T * 11) + dir_(t, SVING, .85, 1.3); gir = 20 + 14 * sin(2 * pi * t / T * 3); hj = tr(t, 28.92, 29.22) * (1 - tr(t, 35.62, 36.05)); hj = hj * (1 + .10 * sin(12 * (t - 29.2)) * math.exp(-5 * max(0, t - 29.2))) if t > 29.2 else hj
    a = math.radians(krang); kx, ky = x, y - 1.02 * S * 1.05; snoren(B, t, kx, ky, S)
    if fl > .05: B += f3(.9, .95, 1.) * .016 * fl; B *= 1 + .5 * fl
    tekst.paa(B[M:M + H, M:M + W], t); U = B[M:M + H, M:M + W].copy(); bl = .010 * math.exp(-6 * ((t - B0) % SL)) * cos(2 * pi * 5 * ((t - B0) % SL)); d2, d3 = dir_(t, DIRR, 4.2, 4.), dir_([t][0] - .03, DIRR, 6.1, 5.)
    puls = sum(.10 * math.exp(-7.5 * (t - b)) * (1 - math.exp(-60 * (t - b))) for b in BOOM if 0 < t - b < 1); S_ = S * (1 + puls); y_ = y + 1.02 * 1.05 * (S_ - S)
    straek = .16 * tr(t, STOP, STOP + .06) * math.exp(-5 * max(0, t - STOP)) if t > STOP else -.05 * tr(t, SNAP, STOP) if t > SNAP else 0
    boelge = .0035 + sum(q * math.exp(-1.5 * (t - b)) for b, q in ((5.29, .008), (19.84, .012), (20.10, .012), (24.3, .010), (24.9, .010), (25.5, .008), (STOP, .045), (39.91, .016), (42.35, .022), (42.8, .018), (29.15, .01)) if 0 < t - b < 5) + .010 * bo
    dug = 0.
    if 14.8 < t < 17.6: dug = .93 * tr(t, 14.9, 15.5) * (1 - .35 * tr(t, 15.85, 16.05)) * (1 - tr(t, 16.96, 17.20))
    tk = None
    for n, a0, a1 in (('lv', 10.36, 11.2), ('netto', 18.36, 18.72)):
        if a0 < t < a1 + .3: k = tr(t, a0, a0 + .06) * (1 - tr(t, a1, a1 + .28)); tk = np.roll(tryk(n), -int(math.radians(gir) / 2.6 * 1024), 1) * k
    bul = []
    if 19.7 < t < 20.5: n = sum(math.exp(-((t - b) / .06) ** 2) for b in (19.84, 20.10)); bul.append((1.35, -.72 - math.radians(gir), .13 * n, .22))
    if ild > .1: bul.append((3.0, 0., -.03 * sin(20 * t) * ild, .5))
    A1, A2 = indhold(t, li); A1[..., :3] *= tone; niv = .30 + .20 * hj
    if A2 is not None: A2[..., :3] *= tone
    kn = P.tegn(B, M, E, U, x, y_, S_, gir=gir, krang=krang, hjerte=hj, modes=[(2, 0, .5 * d2 + bl + straek), (3, 1, .45 * d3), (2, 2, .35 * d3), (4, 0, .25 * d2)], niv=niv, bt=boelge, bv=5 * t if False else 2 * pi * t / T * 60, dug=dug, I1=A1, I2=A2, SI=SI, indlys=np.clip(tone * (li * .9), 0, 1.6), tryk=tk, buler=bul, toning=f3(.0025, .008, .014) * li)
    elastik(U, kn[0], kn[1], S_, krang, min(1.2, li)); haenger(U, t, kn[0], kn[1], S_, min(1.15, li), krang); foran(U, t, x, y, S, kn[0], kn[1], min(1.15, li), ild); slut(U, t, li); return U
NOTE = 'POV: du vandt den eneste ene i Tivoli'
def billede(n):
    t = (n % N) / 30.
    if SNAP + .05 < t < STOP - .04: I = sum(scene(t + d / 90.) for d in (0, 1)) / 2
    else: I = scene(t)
    I = fremkald(I, t, 1.14, gloed=.12, graense=.80, korn=.024, vig=.58, maet=1.02); I = maerkat(I, NOTE, t, 4.0, 1500, .15); I = vandmaerke(I); return (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1] == 'stil':
        for n in map(int, sys.argv[3:]): cv2.imwrite(f'{sys.argv[2]}{n:04d}.png', cv2.resize(billede(n), None, fx=float(os.environ.get('SK', .25)), fy=float(os.environ.get('SK', .25)), interpolation=cv2.INTER_AREA))
    elif sys.argv[1] == 'del':
        a, b, u = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-threads', '1', u], stdin=subprocess.PIPE)
        for n in range(a, b): p.stdin.write(billede(n).tobytes())
        p.stdin.close(); p.wait()

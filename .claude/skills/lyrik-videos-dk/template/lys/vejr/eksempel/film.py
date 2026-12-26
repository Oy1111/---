"""VEJRUDSIGTEN (ZK - Solskin). python3 film.py stills MAPPE t ... | del FRA TIL ud.mp4
Ét kamera rejser hen over hele København. Hver linje har sit eget sted og sit eget vejr, og alle venter på solskin."""
import sys, subprocess, json
from plader import *
from scipy.interpolate import PchipInterpolator as PC
HER = os.path.dirname(os.path.abspath(__file__)); NB = 1694; FPS = 30; T = NB / FPS; BEAT = [i * .588235 + .17 for i in range(96)]; ORD = json.load(open(f'{HER}/ord.json')); LI = ORD['linje']
def ot(l, i=0): return ORD['ord'][LI[l] + i][1]
C1 = functools.lru_cache(None)
glat = lambda t, a, b: d_(t, a, b) ** 2 * (3 - 2 * d_(t, a, b))
# ------------------------------------------------------------ kameraets rejse: (tid, x, y, zoom, tip, rul)
KAM = [(0, 2950, 3330, 1.12, .16, 0), (2.15, 2950, 3285, 1.17, .16, .01), (2.72, 2370, 3600, 1.05, .18, -.03), (4.45, 2340, 3570, 1.10, .18, -.02), (5.0, 1930, 3260, 1., .2, .02), (6.85, 1900, 3205, 1.06, .2, .03), (7.45, 2350, 2620, 1.0, .14, 0), (9.2, 2350, 2600, 1.08, .14, 0), (9.85, 2800, 2350, .86, .2, .03), (11.55, 2950, 2270, .80, .2, .04), (12.2, 3480, 3230, .95, .24, -.03), (14.2, 3540, 3320, 1.03, .24, -.05), (15.0, 4000, 2980, .74, .26, 0), (16.35, 4060, 2950, .70, .28, .02), (17.0, 3800, 4180, 1., .16, -.02), (17.6, 3825, 4190, 1.02, .16, -.02), (18.2, 4430, 4220, 1., .16, .03), (19.15, 4440, 4205, 1.04, .16, .03), (19.85, 3260, 4380, .98, .12, -.03), (21.6, 3250, 4345, 1.05, .12, -.02), (22.6, 3260, 4290, 1.10, .12, 0), (23.95, 3260, 4270, 1.15, .12, .01), (24.65, 2700, 4180, .92, .10, 0), (26.2, 2700, 4000, .97, .10, .01), (27.35, 2690, 3330, .97, .10, 0), (28.5, 2680, 3190, 1.03, .10, -.01), (29.2, 2180, 2880, .92, .22, .03), (30.5, 2200, 2830, .97, .22, .04), (31.25, 2950, 2430, .92, .18, 0), (33.0, 2080, 2400, .92, .18, -.02), (33.6, 2650, 2840, .92, .14, 0), (35.05, 2740, 2880, 1.05, .14, .02), (35.8, 3400, 2690, 1.02, .12, 0), (36.75, 3400, 2690, .98, .12, 0), (37.35, 3400, 2700, .60, .12, 0), (38.0, 3380, 2710, .60, .12, .01), (38.75, 2950, 3140, .74, .2, 0), (41.2, 2940, 3170, .70, .2, .01), (41.65, 2940, 3190, .60, .2, .01), (42.7, 2930, 3210, .57, .2, 0), (43.5, 2880, 3240, .345, .2, 0), (47.8, 2900, 3290, .315, .2, -.01), (48.5, 2930, 3300, .42, .18, 0), (50.2, 2930, 3300, .46, .18, 0), (51.0, 2930, 3310, .56, .18, .01), (54.4, 2940, 3330, .74, .17, .01), (56.0, 2950, 3340, 1.02, .16, 0)]
_K = [(k[0], k[1], k[2], math.log(k[3]), k[4], k[5]) for k in KAM]; _K = [(k[0] - T, *k[1:]) for k in _K[-4:]] + _K + [(k[0] + T, *k[1:]) for k in _K[:4]]; _P = PC([k[0] for k in _K], [k[1:] for k in _K]); _O = np.linspace(-.24, .24, 25); _W = np.exp(-(_O / .10) ** 2 / 2); _W /= _W.sum()
def bane(t): return _W @ _P(t + _O)
RYST = [(ot(0, 0), 5), (ot(1), 9), (ot(2, 3) - .27, 8), (ot(3), 12), (ot(4, 8), 13), (ot(5, 2), 8), (ot(7), 11), (ot(7, 3), 11), (ot(8), 6), (ot(9, 4), 9), (ot(11, 3), 14), (ot(12), 9), (ot(14, 4), 9), (ot(15, 4), 13), (ot(18), 5), (ot(21, 3), 10), (ot(23, 5), 14)]
def ryst(t):
    x = y = 0.
    for a, s in RYST:
        for o in (0, T):
            d = t - a + o
            if 0 <= d < .5: k = s * math.exp(-9 * d); x += k * math.sin(d * 71 + a); y += k * math.cos(d * 63 + a * 2)
    return x, y
def kamera(t):
    x, y, lz, tip, rul = bane(t); z = math.exp(lz) * (1 + .007 * slag(t, BEAT, 8)); rx, ry = ryst(t); rul += .004 * math.sin(2 * math.pi * t * 5 / T); return Kam(float(x) + rx / z, float(y) + ry / z, z, tip=float(tip), rul=float(rul))
# ------------------------------------------------------------ vejret: (tid, az, el, r, g, b, styrke, himmel r, g, b, nat, skyer, vand, regn)
SOL_ = (1, .86, .64); GR_ = (.31, .36, .43); NAT = (.058, .080, .145)
V_ = [(0, 140, 34, *SOL_, 2.7, .20, .25, .33, 0, .10, 0, 0), (7, 130, 32, *SOL_, 2.7, .20, .25, .33, 0, .2, 0, 0), (9.6, 125, 30, *SOL_, 2.5, .20, .25, .33, 0, .3, 0, 0), (10.45, 122, 29, 1, .86, .68, 2.0, .20, .25, .33, 0, .5, 0, 0), (11.1, 120, 28, .8, .86, 1, .45, .15, .19, .26, 0, .95, 0, .2), (12, 118, 28, .8, .88, 1, .45, .27, .33, .43, 0, .9, .0, 1), (12.4, 118, 28, .8, .88, 1, .45, .27, .33, .43, 0, .9, .04, 1), (13.2, 118, 28, .8, .88, 1, .45, .27, .33, .43, 0, .9, .22, 1), (13.8, 118, 28, .8, .88, 1, .45, .27, .33, .43, 0, .9, .44, 1), (14.35, 110, 24, .9, .8, .8, .35, .22, .27, .36, 0, .8, .44, .9), (14.8, 12, 4, 1, .46, .18, .5, .10, .13, .22, 0, .3, .34, .3), (15.5, 8, 6, 1, .50, .20, 2.6, .10, .13, .22, 0, .15, .10, 0), (16.35, 14, 10, 1, .60, .28, 3.3, .13, .16, .25, 0, .15, 0, 0), (16.8, 18, 14, .9, .8, .8, .7, .17, .20, .27, 0, .9, 0, .25), (17.6, 22, 17, .9, .8, .8, .6, .17, .20, .27, 0, .95, 0, .5), (18.05, 28, 22, 1, .82, .55, 3.0, .20, .24, .32, 0, .1, 0, 0), (24, 60, 32, *SOL_, 2.6, .20, .25, .33, 0, .22, 0, 0), (28.4, 90, 40, 1, .88, .68, 2.7, .20, .25, .33, 0, .15, 0, 0), (29.2, 112, 34, 1, .9, .76, 1.8, .25, .29, .35, 0, .45, 0, 0), (30.5, 150, 24, 1, .84, .66, 1.5, .22, .26, .33, 0, .4, 0, 0), (31.3, 165, 14, .7, .7, 1, .45, .10, .14, .25, .70, .3, 0, 0), (33.1, 170, 22, .45, .58, 1, .16, *NAT, .95, .2, 0, 0), (37.8, 172, 24, .45, .58, 1, .16, *NAT, 1, .2, 0, 0), (38.7, 60, 27, 1, .93, .84, .65, *GR_, 0, .85, 0, 0), (50.2, 100, 30, 1, .93, .84, .55, *GR_, 0, .9, 0, 0), (50.7, 125, 33, 1, .93, .84, .25, .25, .29, .35, 0, 1, 0, 0), (50.92, 135, 34, *SOL_, 3.4, .20, .25, .33, 0, .05, 0, 0), (53, 140, 34, *SOL_, 2.8, .20, .25, .33, 0, .10, 0, 0), (T, 140, 34, *SOL_, 2.7, .20, .25, .33, 0, .10, 0, 0)]
_V = PC([v[0] for v in V_], [v[1:] for v in V_])
def lynglimt(t): d = t - ot(4, 8); return 0. if d < -.01 else math.exp(-max(d, 0) * 9) * min(1, (d + .01) / .03)
def blaat(t): return glat(t, 31.0, 31.5) * (1 - glat(t, 33.0, 33.5))
def vejr(t, kam):
    v = [float(q) for q in _V(t % T)]; L = []; g = lynglimt(t); f = np.array(v[2:5]); amb = np.array(v[6:9]) + g * np.array((.55, .60, .75))
    if blaat(t) > 0:
        x, y = jagt(t); p = t * 2 * math.pi / (.588235 * 1.5)
        for i, dx in enumerate((-60, 380)): L.append((x + dx, y - 40 + 260 * i, 170, tuple(np.array((.10, .36, 1.7)) * 15 * blaat(t) * (.12 + max(0, math.sin(p + math.pi * i)) ** 1.5)), 330))
    if 34.9 < t < 38.6: k = glat(t, 34.9, 35.4) * (1 - glat(t, 38.0, 38.3)); L.append((3400, 2790, 230, tuple(np.array((1.5, .95, .35)) * 3.2 * k), 330))
    if 33.2 < t < 35.8: k = glat(t, 33.2, 33.6) * (1 - glat(t, 35.3, 35.7)); L.append((2745, 2960, 260, tuple(np.array((1.2, 1.0, .75)) * 1.5 * k), 330))
    return Sol(v[0], v[1], tuple(f), v[5], tuple(amb), v[9], v[10], (t * 9, t * 5), v[11], L, v[12])
# ------------------------------------------------------------ hjælp: ting falder ned på kortet og lander præcis på ordet
def fald(t, t0, h=1000., dur=.24):
    d = t - t0
    if d < -dur: return None
    if d < 0: k = 1 + d / dur; return h * (1 - k * k), min(1., k * 4), 0.
    return min(24, .055 * h) * math.exp(-9 * d) * abs(math.sin(13 * d)), 1., .055 * math.exp(-7 * d) * math.sin(25 * d)
def saet(O, kam, sol, t, T_, x, y, b, t0, t1=99., rot=0., h=1000., z0=0., **k):
    if t > t1: return
    f = fald(t, t0, h)
    if f is None: return
    al = 1 - glat(t, t1 - .15, t1) if t1 < 90 else 1.; laeg_ting(O, kam, sol, T_() if callable(T_) else T_, x, y, b, rot + f[2] * (1 if int(x) % 2 else -1), z0 + f[0], al=f[1] * al, **k)
hop = lambda t: (lambda p: 4 * p * (1 - p))(min(1., ((t - .17) % .588235) / .36))
def figur(O, sol, t, n, x, b, ind, ud_, bund=1935, retning=0., vip=1.):
    """ZK som papudklip på en pind foran kortet. Han hopper i takt"""
    if t < ind - .02 or t > ud_: return
    a = ud(d_(t, ind, ind + .26)); c = glat(t, ud_ - .24, ud_); z = zk_(n); k = b / z.w; slg = int((t - .17) // .588235); y = bund + (1 - a) * z.h * k * 1.05 + c * z.h * k * 1.1 - 16 * hop(t) * vip; r = retning + (.014 if slg % 2 else -.014) * vip * min(1., ((t - .17) % .588235) / .12) - (.10 * (1 - a)) + .02 * math.exp(-8 * max(0, t - ind - .2)) * math.sin(28 * (t - ind)); laeg_ting(O, None, sol, z, x, y, b, r, 0, mid=(.5, 1.), skaerm=True, kast=64., skygge=.8)
zk_ = C1(zk); sky_ = C1(sky); flag_ = C1(flag); saal_ = C1(saal); saks_ = C1(saks); front_ = C1(koldfront); bil_ = C1(politi_); ur_ = C1(ur_skive); tegn_ = C1(tegning_); boks__ = C1(boks_); term_ = C1(termometer); sprit_ = C1(spritstribe); udsigt_ = C1(udsigt); dag_ = C1(dag); lyn_ = C1(lynet); slut_ = C1(slutskilt); sol0_ = C1(solen); sed_ = C1(seddel_); moe_ = C1(moent_); ark_ = C1(lambda: ark_med_hul(zk_(1))); vis_ = C1(viser); arknavn = 0
@functools.lru_cache(24)
def solsmil(s, oj, brille): return solen(620, lambda c, m, R: smil(c, m, R, s, oj, brille))
@functools.lru_cache(40)
def maske_(k, oj, st): return maskesol(k, oj, (st, .42 if 0 < st < 1 else 0.))
@C1
def skolen(i): return skilt(620, 300, lambda c: skriv(c, 'SKOLE', 310, 216, 190, hx_(SO_)), CR, 28, sd=4) if i == 0 else skilt(620, 300, lambda c: (skriv(c, 'HEDEFRI', 310, 196, 164, hx_(SO_)), skriv(c, '27°', 310, 268, 66, hx_(RO))), GR, 28, sd=6)
@C1
def uvskilt(): return skilt(420, 420, lambda c: (skriv(c, 'UV', 210, 118, 100, hx_(SO_)), skriv(c, '7', 210, 306, 214, hx_(RO)), skriv(c, 'HUSK SOLCREME', 210, 372, 44, hx_(SO_))), GR, 30, sd=12)
@C1
def flodskilt(): return skilt(700, 330, lambda c: (skriv(c, 'VARSEL', 350, 104, 74, hx_(GR)), skriv(c, 'SYNDFLOD', 350, 282, 166, hx_(CR))), RO, 30, CR, sd=9)
@C1
def oppe(n):
    I = cv2.imread(f'{SKILL}/template/ting/oppefra/{n}.webp').astype(f32); a = cv2.imread(f'{SKILL}/template/ting/oppefra/{n}-a.webp', 0).astype(f32) / 255; h = a.shape[0]; I = np.mean([I[i * h:(i + 1) * h] for i in range(I.shape[0] // h)], 0) / 255; g = I.mean(2); return Ting(np.power(np.clip(I[..., ::-1] * 1.15, 0, 1), 2.2), a, g * 6, .3)
# ------------------------------------------------------------ fodspor
def spor(O, kam, sol, t, P, t0, dt, b=46, t1=99., al=.95):
    """P = punkter på vejen. Et nyt fodaftryk for hvert dt"""
    P = np.float64(P); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = int(d[-1] / (b * 1.75))
    for i in range(n):
        ti = t0 + i * dt
        if t < ti or t > t1: continue
        s = d[-1] * i / n; x, y = np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1]); x2, y2 = np.interp(s + 20, d, P[:, 0]), np.interp(s + 20, d, P[:, 1]); a = math.atan2(y2 - y, x2 - x); e = 1 if i % 2 else -1; k = ud(d_(t, ti, ti + .09)); laeg_ting(O, kam, sol, saal_(), x - math.sin(a) * e * b * .52, y + math.cos(a) * e * b * .52, b * (1.5 - .5 * k), a + math.pi / 2, 0, al=al * k, skygge=0, lys=.25 + 1.1 * sol.nat)
# ------------------------------------------------------------ scenerne
r_ = np.random.default_rng(5)
MO_ = [(1900 + r_.normal(0, 250), 3330 + r_.normal(0, 260), r_.choice(['20kr', '10kr', '5kr', '2kr', '1kr']), ot(2) + .02 + i * .031, r_.uniform(0, 6.3), r_.uniform(8, 14)) for i in range(46)]
SE_ = [(2190 + r_.uniform(-620, 620), 2900 + r_.uniform(-900, 1000), ot(12) + .02 + i * .062, r_.uniform(-.7, .7), int(r_.integers(0, 8)), r_.uniform(.7, 1.3)) for i in range(30)]
SE_ = [((x + (380 if x > 2185 else -380)) if abs(x - 2185) < 360 and abs(y - 2800) < 380 else x, y, *q) for x, y, *q in SE_]
MB = {'20kr': 118, '10kr': 102, '5kr': 124, '2kr': 106, '1kr': 88}
def jagt(t): x, y = bane(t)[:2]; return x - 20 + 420 * (1 - glat(t, 30.85, 31.55)) - 60 * glat(t, 32.3, 33.0), 2520.
@C1
def flagene():
    """steder på land i byen, hvor der står et flag, med luft imellem"""
    A, B = kortet(2); r = np.random.default_rng(21); P = [(2170, 3040), (3300, 3000), (2320, 3560), (3500, 3560), (2560, 2860), (2900, 3080)]
    for _ in range(9000):
        x, y = r.uniform(700, 4500), r.uniform(900, 5700); a = A[min(int(y / 4), A.shape[0] - 1), min(int(x / 4), A.shape[1] - 1), 3]
        if a < 246 and min(math.hypot(x - p[0], (y - p[1]) * .8) for p in P) > 370: P.append((x, y))
    P = sorted(P[:6], key=lambda p: p[0]) + sorted(P[6:], key=lambda p: math.hypot(p[0] - 2880, p[1] - 3240)); return P
def flagtid(i):
    if i < 6: return ot(17, 7) + (0, .06, .12, .18, .34, .5)[i] - .02
    b = [43.12, 43.71, 44.30, 44.89, 45.47, 46.04, 46.40, 46.67]; k = int((i - 6) / max(1, len(flagene()) - 6) * 8); return b[min(k, 7)] + ((i * 37) % 11) * .018
def uge(O, sol, t):
    N_ = ['MAN', 'TIR', 'ONS', 'TOR', 'FRE', 'LØR', 'SØN']
    for i, n in enumerate(N_):
        t0 = ot(20, i); f = fald(t, t0, 1.3, .16); u_ = 55.42 + .07 * i
        if f is None or t > u_ + .4: continue
        x, y = (158 + 255 * i, 800) if i < 4 else (285 + 255 * (i - 4), 1158); ts = ot(22, i) - .05 if i < 6 else ot(21, 3) - .04; v = blod(d_(t, ts, ts + .24)) * math.pi; s = math.cos(v); g = d_(t, u_, u_ + .4); laeg_ting(O, None, sol, dag_(n, v > math.pi / 2), x, y - 1500 * g * g - (10 * hop(t) if v > 0 else 0), 214 * (1 + f[0]), f[2] + (i - 3) * .006 + g * (.6 if i % 2 else -.6), 0, sx=max(.03, abs(s)), al=f[1], skaerm=True, kast=26 + 120 * f[0] + 40 * abs(math.sin(v)))
    for i, (n, u) in enumerate((('LIKE', 'hvis den ramte'), ('FØLG', 'for mere'), ('SKRIV', 'hvad du synes'))):
        t0 = ot(22, 1 + 2 * i); f = fald(t, t0, 1.3, .16); u_ = 55.66 + .06 * i
        if f is None or t > u_ + .42: continue
        g = d_(t, u_, u_ + .42); laeg_ting(O, None, sol, slut_(n, u), 204 + 336 * i, 1510 + 1100 * g * g - 9 * hop(t), 318 * (1 + f[0]), f[2] + (i - 1) * .02 + g * (.4 if i % 2 else -.4), 0, al=f[1], skaerm=True, kast=28 + 120 * f[0])
SK_L21 = [('a', -500, 640, 1500, .0), ('i', 520, 420, 1500, .06), ('d', 60, 1000, 1500, .1), ('c', -420, 1320, 1500, .04), ('b', 560, 1250, 1600, .12), ('h', 0, 260, 1700, .15), ('g', 300, 1650, 1500, .08), ('a', -200, 1760, 1500, .16)]
def skyer(O, kam, sol, t):
    lk = lambda n, x, y, b, z, al, r=0., **k: laeg_ting(O, kam, sol, sky_(n), x, y, b, r, z, al=al, tyk=20, **k)
    tl = t if t < 30 else t - T
    if .9 < tl < 9.3: a = glat(tl, .9, 1.8); lk('c', 3500 - 90 * tl, 2960, 620, 330, a); lk('a', 1500 + 70 * tl, 3560, 700, 360, a); lk('b', 2800 - 60 * tl, 2250, 640, 350, a * glat(tl, 5.5, 6.5))
    if 8.9 < t < 12.2:                                                           # "hold dig til side": to store skyer viger
        g = blod(d_(t, ot(4, 3) - .22, ot(4, 3) + .30)); i = glat(t, 9.2, 9.75); x, y = 2870, 2400; al = i * (1 - glat(t, 11.7, 12.2)); lk('a', x - 250 - 560 * g - 700 * (1 - i), y - 60, 1500, 420, al); lk('i', x + 260 + 600 * g + 700 * (1 - i), y + 160, 1650, 470, al); lk('d', x - 60 - 700 * g, y + 420, 1150, 440, al); lk('c', x + 120 + 780 * g, y - 330, 1150, 440, al)
    if 14.2 < t < 16.9: a = glat(t, 14.4, 15.1) * (1 - glat(t, 16.5, 16.9)); lk('h', 3700 - 60 * (t - 14), 2560, 1500, 330, a * .95); lk('g', 3560 - 40 * (t - 14), 3420, 1000, 300, a * .95)
    if 17.6 < t < 24.6: a = glat(t, 17.7, 18.3); lk('b', 4900 - 80 * (t - 17), 4480, 560, 330, a); lk('c', 3000 - 60 * (t - 19), 3870, 620, 330, a)
    if 28.4 < t < 31.1: a = glat(t, 28.6, 29.2) * (1 - glat(t, 30.7, 31.1)); lk('a', 1800 + 60 * (t - 29), 2330, 900, 400, a * .95); lk('b', 2640 - 60 * (t - 29), 2360, 800, 430, a * .95); lk('c', 2620 - 40 * (t - 29), 3420, 700, 380, a * .9)
    if 38.2 < t < 50.0: a = glat(t, 38.3, 39.0) * (1 - glat(t, 49.7, 50.0)); lk('i', 2350 + 24 * (t - 38), 2420, 1300, 420, a); lk('a', 3700 - 26 * (t - 38), 2550, 1150, 420, a); lk('d', 1500 + 30 * (t - 38), 4300, 1100, 420, a); lk('c', 4300 - 22 * (t - 38), 4300, 1200, 420, a); lk('g', 2000 + 20 * (t - 38), 1300, 1300, 420, a)
    if 49.4 < t < 51.9:                                                          # "vi venter på": skyerne lukker. "solskin": de ryger væk
        for n, dx, dy, b, f in SK_L21: i = glat(t, 49.45 + f, 50.35 + f); g = d_(t, ot(21, 3) - .05, ot(21, 3) + .85); g = 1 - (1 - g) ** 3; s = 1 if dx > 0 else -1; q = kam.zoom; laeg_ting(O, None, sol, sky_(n), 540 + dx * (1 + 1.6 * (1 - i)) + s * 1500 * g, 100 + dy + (dy - 900) * 1.1 * g, b * (1 + .25 * g), 0, 0, al=i * (1 - glat(t, 51.2, 51.6)), skaerm=True, kast=170, tyk=20)
def regn(I, t, sol):
    """regnen set oppefra: dråberne falder væk fra kameraet og ind mod midten"""
    if sol.regn < .02: return I
    r = np.random.default_rng(3); n = int(460 * sol.regn); X = r.uniform(-1500, 1500, n); Y = r.uniform(-2300, 2300, n); ph = r.uniform(0, 1, n); M_ = np.zeros((H_ // 2, W // 2), np.uint8)
    for x, y, p in zip(X, Y, ph):
        k = (t * 1.9 + p) % 1; z0 = 2300 * (1 - k); s0 = F / (2700 - z0) * .5; s1 = F / (2700 - z0 - 190) * .5; cv2.line(M_, (int((540 + x * s0 * .9) * 8 / 2), int((1000 + y * s0 * .9) * 8 / 2)), (int((540 + x * s1 * .9) * 8 / 2), int((1000 + y * s1 * .9) * 8 / 2)), int(70 + 90 * (1 - k)), 1, cv2.LINE_AA, 3)
    m = cv2.resize(M_, (W, H_)).astype(f32) / 255; return I + m[..., None] * f32((.42, .50, .60)) * (.30 + .7 * float(sol.amb.max()))
def straaler(I, t, cx, cy, k, farve):
    """lysstråler gennem disen"""
    if k < .01: return I
    y, x = np.mgrid[0:H_ // 4, 0:W // 4].astype(f32) * 4; dx, dy = x - cx, y - cy; v = np.arctan2(dy, dx); r = np.hypot(dx, dy); m = sum(a * np.sin(v * n + t * s + n) for n, s, a in ((9, .22, .5), (17, -.3, .32), (31, .4, .2), (53, -.5, .1))); m = np.clip(.38 + m, 0, 1.2) * np.exp(-r / 1250) * np.clip(r / 200, 0, 1); return I + cv2.resize(m, (W, H_))[..., None] * f32(farve) * k
def scener(O, kam, sol, t):
    A = (O, kam, sol, t); tl = t if t < 30 else t - T
    if tl < 3.0 and tl > -.6:                                                     # frisk klippet, dejlig brun: solen er helt fremme
        saet(O, kam, sol, tl, lambda: sol0_(), 2950, 3190, 700, ot(23, 5) - T, 2.95, rot=.05 * tl, lys=.55); saet(O, kam, sol, tl, uvskilt(), 2625, 3530, 300, ot(0, 3), 2.95, rot=-.07) if tl > 0 else None
    if 2.2 < t < 5.1:                                                             # Müsteri tripper på telefon
        P = [(2700, 4080), (2620, 3960), (2660, 3830), (2560, 3800)]; spor(O, kam, sol, t, [(2010, 4150), (2090, 3960), (2020, 3800), (2110, 3640)], 2.6, .12, 60); spor(O, kam, sol, t, [(2760, 4060), (2640, 3920), (2740, 3780), (2600, 3660)], 2.68, .12, 60); hq = [ot(1), ot(1, 1), ot(1, 2), ot(1, 3), 4.05, 4.36]; i = sum(t >= h for h in hq) - 1
        if i < 0: saet(*A, lambda: telefon(t), 2330, 3730, 440, hq[0], 5.05, rot=-.05, lys=.9)
        else: st = [(2330, 3700, -.05), (2390, 3670, .09), (2310, 3650, -.10), (2355, 3680, .03), (2355, 3680, -.02), (2355, 3680, .03)]; a, b = st[max(0, i - 1)], st[i]; g = d_(t, hq[i], hq[i] + .20) if i else 1.; q = [a[j] + (b[j] - a[j]) * ud(g) for j in range(3)]; laeg_ting(O, kam, sol, telefon(t), q[0], q[1] + 30, 440, q[2] + .012 * math.sin(t * 60) * (math.sin(t * 5.2) > 0), 130 * 4 * g * (1 - g) + 2, lys=.9, al=1 - glat(t, 4.85, 5.1))
    if 4.5 < t < 9.4:                                                             # tjen dine skejs, glem skol'
        for x, y, n, t0, v, hz in MO_:
            d = t - t0
            if d < -.32: continue
            s = math.cos((d) * hz * 2) if d < 0 else 1.; laeg_ting(O, kam, sol, moe_(n), x, y, MB[n], v + min(d, 0) * 5, 1500 * (1 - (1 + d / .32) ** 2) if d < 0 else 18 * math.exp(-9 * d) * abs(math.sin(15 * d)), sy=max(.12, abs(s)), al=min(1., (d + .32) * 9) * (1 - glat(t, 7.15, 7.4)))
        g = blod(d_(t, ot(2, 4) - .10, ot(2, 4) + .10)) * math.pi; laf = 160 * math.sin(g); saet(*A, skolen(1 if g > math.pi / 2 else 0), 1905, 3290, 700, ot(2, 3) - .27, 7.35, rot=-.03, sy=max(.03, abs(math.cos(g))), z0=laf)
    if 6.8 < t < 10.6:                                                            # frem med smilet, og ikk' stol på nogen
        s = round(ud(d_(t, ot(3, 2) - .06, ot(3, 2) + .16)) * 6) / 6; oj = -1. * glat(t, 8.05, 8.13) + 2. * glat(t, 8.34, 8.42) - 1. * glat(t, 8.62, 8.70); br = 1 if t > ot(3, 6) + .04 else 0; saet(*A, lambda: solsmil(s, round(oj * 4) / 4, br), 2350, 2680, 860, ot(3), 10.55, rot=.05 * math.sin((t - 7.2) * 5.34), lys=.55); saet(*A, C1b, 2350, 2680, 860, ot(3, 6) + .04, 10.55, rot=.05 * math.sin((t - 7.2) * 5.34), lys=.0) if 0 else None
    if 10.8 < t < 13.0: saet(*A, lyn_(), 2950, 2370, 420, ot(4, 8), rot=.06, lys=.6)      # for det' nu det begynder
    if 12.0 < t < 15.6:                                                           # syndfloden: skiltet og redningskransen flyder
        q = t - 12.3; saet(*A, flodskilt(), 3480 + 26 * q, 3320 + 10 * math.sin(q * 2.1), 800, ot(5, 2), rot=.05 * math.sin(q * 1.9) - .03, lys=.0, ekstra=(.16, .15, .14), z0=8 + 6 * math.sin(q * 3.1)); saet(*A, oppe('redningskrans'), 3700 - 60 * q, 3760 - 20 * q, 400, ot(5, 4), rot=.5 * q, ekstra=(.2, .2, .2), z0=6 + 5 * math.sin(q * 2.7 + 1))
    if 14.5 < t < 17.0: k = ud(d_(t, 14.55, 15.9)); laeg_ting(O, kam, sol, sol0_(), 5250 - 1030 * k, 2990, 860, .06 * t, 10, lys=1.0 * k + .1, al=1 - glat(t, 16.7, 17.0))      # vågn op: solen står op af Øresund
    if 16.3 < t < 20.2:                                                           # fortiden er grim, fremtiden er kønner'
        d = t - ot(7, 2); saet(*A, udsigt_('I GÅR', 'torden', '#3a4149'), 3830, 4290, 650, ot(7), rot=-.03 + (.03 * math.exp(-7 * d) * math.sin(40 * d) if d > 0 else 0)); d = t - ot(7, 5); saet(*A, udsigt_('I MORGEN', 'sol', '#f5d27a'), 4440, 4310, 650 * (1 + (.09 * math.exp(-6 * d) * abs(math.sin(12 * d)) if d > 0 else 0)), ot(7, 3), rot=.03, lys=.35)
    if 19.0 < t < 25.2:                                                           # siden vi var små har vi drømt om boksen
        saet(*A, tegn_(), 3260, 4570, 740, ot(8), rot=-.035 + .01 * math.sin(t * 2.67)); ab = t > ot(9, 5) - .02; d = t - ot(9, 5); saet(*A, boks__(ab), 3390, 4445, 370 * (1 + (.10 * math.exp(-7 * d) * math.sin(20 * d) if d > 0 else 0)), ot(9, 4), rot=.05)
        for i in range(9):
            t0 = ot(9, 5) + .02 + i * .055; d = t - t0
            if 0 < d < 1.6: v = -2.5 + i * .32; k = ud(min(1., d / .5)); laeg_ting(O, kam, sol, sed_(int((t * 11 + i * 3)) % 8), 3400 + math.cos(v) * 470 * k * (.7 + .1 * (i % 4)), 4445 + math.sin(v) * 470 * k * (.7 + .1 * (i % 4)) + 160 * d * d, 230, v + 1.6 + d * (1 if i % 2 else -1), 120 * math.sin(min(1., d / 1.3) * math.pi) + 20, al=1 - glat(d, 1.2, 1.6))
    if 23.7 < t < 29.6:                                                           # siden vi var små, men blev hurtig voksen: termometret måler år
        x, yc = 2690, 3900; saet(*A, term_(), x, yc, 300, ot(10) - .02, 29.55, tyk=16); aar = 3 + 4 * ud(d_(t, ot(10, 3) - .1, ot(10, 3) + .3)) + 2 * ud(d_(t, ot(10, 7) - .1, ot(10, 7) + .3)) + 9 * blod(d_(t, ot(11, 2), ot(11, 3) + .04)) + .35 * math.exp(-5 * max(0, t - ot(11, 3) - .04)) * math.sin(22 * max(0, t - ot(11, 3) - .04)) + 1.0 * ud(d_(t, ot(11, 4), ot(11, 4) + .15)) + 1.1 * ud(d_(t, ot(11, 5), ot(11, 5) + .15))
        if t > ot(10) + .02: hh = aar * TM['pr'] + 60; laeg_ting(O, kam, sol, sprit_(), x - 150 + 112, yc - 1000 + TM['y0'] + 60, 30, 0, 4, sx=1., sy=hh / 256., mid=(.5, 1.), lys=.6, skygge=0, al=1 - glat(t, 29.4, 29.55))
    if 28.5 < t < 31.6:                                                           # hvem vil ikk' være rig: det regner med tusindlapper
        saet(*A, udsigt_('REGN', 'graa', CR, nederst='1000 KR.'), 2185, 2800, 540, ot(12), rot=.03)
    if 30.5 < t < 34.0: politi_scene(O, kam, sol, t)
    if 33.0 < t < 36.4:                                                           # så de mødtes klokken ni
        for P in ([(2130, 2500), (2300, 2640), (2480, 2760)], [(3380, 2540), (3200, 2660), (3010, 2780)], [(2300, 3560), (2430, 3420), (2540, 3250)], [(3280, 3560), (3130, 3400), (2990, 3260)]): spor(O, kam, sol, t, P, ot(14) - .06, .078, 54)
        b = 700; x, y = 2745, 2960; saet(*A, ur_(), x, y, b, 33.35, lys=.55 * glat(t, 33.3, 33.6) + .05, tyk=20); g = d_(t, 33.4, ot(14, 4)); g = 1 - (1 - g) ** 2.2; e = .06 * math.exp(-12 * max(0, t - ot(14, 4))) * math.sin(45 * max(0, t - ot(14, 4)))
        if t > 33.35: mi = -2 * math.pi * 5 * (1 - g) + e; ti = 2 * math.pi * 9 / 12 - 2 * math.pi * 5 / 12 * (1 - g); laeg_ting(O, kam, sol, vis_(205, 40, '#17181a', 56), x, y, b, ti, 14, tyk=6); laeg_ting(O, kam, sol, vis_(300, 28, '#17181a', 70), x, y, b, mi, 20, tyk=6); laeg_ting(O, kam, sol, vis_(8, 34, '#c23a22', 8), x, y, b, 0, 24, tyk=2)
    if 35.0 < t < 39.2: masker(O, kam, sol, t)
    if t > 41.0 and t < 50.0:                                                     # de små fra kvarteret vifter med 9'er
        F_ = flag_(16); hv = 1.5 + .8 * (ot(19, 5) < t < 47.4); ud__ = glat(t, 49.6, 49.95); Z = kam.zoom; b = 330
        for i, (x, y) in sorted(enumerate(flagene()), key=lambda q: q[1][1]):
            t0 = flagtid(i); f = fald(t, t0, 500, .14)
            if f is None: continue
            sx_, sy_, _ = kam.p(x, y)
            if not (-140 < sx_ < W + 60 and -40 < sy_ < H_ + 200): continue
            p = 1 + .22 * math.exp(-10 * max(0, t - t0)) * math.sin(24 * max(0, t - t0)); laeg_ting(O, kam, sol, F_[int((t * 16 * hv + i * 5)) % 16], x, y, b, .10 * math.sin(t * 5.34 + i) + f[2] * 2, f[0], mid=(.045, 1.), sy=p, al=f[1] * (1 - ud__), tyk=16)
def politi_scene(O, kam, sol, t):
    """koldfronten er politiet: blå trekanter, blå blink og en patruljevogn. Fodsporene løber foran"""
    x, y = jagt(t); a = glat(t, 30.75, 31.1) * (1 - glat(t, 33.45, 33.8)); p = t * 2 * math.pi / (.588235 * 1.5); bl = max(0, math.sin(p)) ** 1.2
    spor(O, kam, sol, t, [(2700 - 70 * i, 2540 + 34 * math.sin(i * .9)) for i in range(16)], 30.95, .098, 74, 33.8); laeg_ting(O, kam, sol, front_(), x + 395, 2450, 330, math.pi + .02, 0, al=a, lys=1.1 + 1.4 * bl); h = 10 * abs(math.sin(t * 16)); laeg_ting(O, kam, sol, bil_(), x + 40, y + 10 - h * .4, 600, .015 * math.sin(t * 21) - .02, 16 + h, al=a, lys=.3 + 3. * bl, ekstra=(.20 + .02 * bl, .23 + .10 * bl, .30 + .5 * bl))
def masker(O, kam, sol, t):
    """solen får elefanthue på, og så er de ti"""
    t0 = ot(15); k = blod(d_(t, t0 + .04, ot(15, 1) + .02)); oj = ud(d_(t, ot(15, 1) + .05, ot(15, 1) + .2)); st = round(d_(t, ot(15, 1) + .2, ot(15, 1) + .6) * 12) / 12; ti = ot(15, 4); ja = sum(math.exp(-7 * max(0, t - q)) * math.sin(min(math.pi, 16 * max(0, t - q))) for q in (ot(15, 3), ot(15, 5), ot(15, 6)) if t >= q); P = [(3400, 2790, 700)] + [(3400 + dx, 2790 + dy, 400) for dx, dy in ((-600, -330), (600, -350), (-620, 180), (620, 170), (-590, 670), (590, 660), (0, 720), (-310, 1130), (320, 1120))]
    for i, (x, y, b) in enumerate(P):
        t1 = t0 - .16 if i == 0 else ti + (i - 1) * .035; f = fald(t, t1, 700, .2)
        if f is None: continue
        al = f[1] * (1 - glat(t, 38.12, 38.36)); z = f[0] + 90 * ja; r = f[2] + .04 * math.sin(t * 5.34 + i); laeg_ting(O, kam, sol, solsmil(0., 0., 0), x, y, b, r, z, al=al, lys=.8); laeg_ting(O, kam, sol, maske_(round((k if i == 0 else 1.) * 24) / 24, round((oj if i == 0 else 1.) * 6) / 6, st if i == 0 else 0.), x, y + b * .03, b, r, z + 6, al=al, tyk=4, skygge=.5, ekstra=(1.6, 1.55, 1.6))
def forrest(O, kam, sol, t):
    """det, der er foran kortet: ZK, papiret, saksen, sedlerne og ugens vejr"""
    tl = t if t < 30 else t - T; i0 = ot(23, 5) - T
    if i0 - .3 < tl < 2.75:                                                       # ZK bliver klippet ud af papiret
        z = zk_(1); b = 850.; k = b / z.w; f = fald(tl, i0, .55, .2)
        if f is not None:
            ks = ot(0, 1); d = max(0., tl - ks); ud_ = glat(tl, 2.36, 2.72); fri = tl > ks; y = 1935 - (16 * hop(t) if fri else 0) + 1100 * ud_; g = 1 + f[0]; sp = 1 + .05 * math.exp(-8 * d) * math.sin(24 * d) if fri else 1.; W_ark = ark_().w * k
            if tl < ks + .75: laeg_ting(O, None, sol, ark_(), 540 - 120 * d, 1997 - (z.h + 70 - ark_().h / 2) * k + 1500 * d * d * 1.6, W_ark * g, -.9 * d, 0, al=f[1], skaerm=True, kast=54 + 200 * f[0])
            laeg_ting(O, None, sol, z, 540, y + (z.h - (ark_().h - 70)) * k * 0 + 60 * (0 if fri else 1) * 0 + 62, b * g * sp, ((.014 if int((t - .17) // .588235) % 2 else -.014) * d_(d, 0, .3)), 0, al=f[1], mid=(.5, 1.), skaerm=True, kast=54 + 200 * f[0], skygge=.8 if fri else 0.)
        s = d_(tl, -.10, ks + .05); e = glat(tl, ks + .08, ks + .42); i_ = ud(d_(tl, -.24, -.02)); P = np.float64([(1010, 1890), (985, 1640), (905, 1420), (800, 1290), (735, 1180)]); q = np.array([np.interp(s, np.linspace(0, 1, 5), P[:, j]) for j in (0, 1)]); aab = .30 * abs(math.cos(math.pi * (tl - ot(0)) / .225)) if tl < ks else .02
        if tl > -.24 and e < 1:
            for T_, v in zip(saks_(), (-1, 1)): laeg_ting(O, None, sol, T_, q[0] + 70 + 420 * (1 - i_) + 700 * e, q[1] + 170 + 300 * (1 - i_) + 500 * e, 560, math.pi - .72 + v * aab + .5 * e, 0, mid=(474 / 960, 783 / 1439), skaerm=True, kast=70)
    figur(O, sol, t, 1, 540, 640, 28.95, 30.95)
    figur(O, sol, t, 2, 560, 800, ot(16) - .16, 42.95, retning=.0)
    figur(O, sol, t, 3, 500, 1240, 43.05, 47.95 + .3)
    figur(O, sol, t, 3, 560, 1000, 48.6, 52.35)
    if 28.4 < t < 31.7:
        for x, y, t0, v, i, h in SE_:
            d = t - t0; k = (d + .75) / .95
            if 0 < k < 1 or (k >= 1 and t < 31.6): z = 1750 * (1 - min(1, k)) ** 1.15; laeg_ting(O, kam, sol, sed_(int(t * 13 * h + i) % 8), x + 90 * math.sin(d * 4 + i) * (1 if k < 1 else 0), y, 300, v + (d * 1.1 * (1 if i % 2 else -1) if k < 1 else .22 * (1 if i % 2 else -1)), z + 4, al=min(1, k * 6) * (1 - glat(t, 31.05, 31.4)))
    if 48.0 < t < 56.4: uge(O, sol, t)
# ------------------------------------------------------------ hele billedet
_yy = np.arange(H_, dtype=f32)[:, None]
@functools.lru_cache(8)
def _fok(k): y, x = np.mgrid[0:H_ // 4, 0:W // 4].astype(f32) * 4; r = np.hypot((x - 540) / 1.0, (y - 1020) / 1.25); q = np.clip((r - 330) / 640, 0, 1); q = q * q * (3 - 2 * q); return cv2.resize(1 - k / 100. * q, (W, H_))[..., None]
def fokus(kam): return _fok(int(round(100 * (.30 + .24 * min(1., max(0., (kam.zoom - .35) / .45))))))
def tavl(t):
    kam = kamera(t); sol = vejr(t, kam); O = by(kam, sol, t); fm = fokus(kam); O = (O[0] * fm, O[1] * fm); scener(O, kam, sol, t); skyer(O, kam, sol, t); I = O[0] + O[1]
    a = np.float64(kam.p(kam.x, kam.y)[:2]); k2 = kamera((t + 1 / FPS) % T); b = np.float64(kam.p(k2.x, k2.y)[:2]); v = (b - a) * .5; L = float(np.hypot(*v)); I = dybde(I, 1030, 300 if kam.zoom > .5 else 420, 9.)
    if L > 5:                                                                     # bevægelsesslør i kameraets retning
        for q in (.5, .25, .125, .0625): I = .5 * (I + cv2.warpAffine(I, f32([[1, 0, -v[0] * q * 1.1], [0, 1, -v[1] * q * 1.1]]), (W, H_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
    O = (I, np.zeros_like(I)); O = (O[0] * .45, O[0] * .55); forrest(O, kam, sol, t); I = O[0] + O[1]; I = regn(I, t, sol)
    if 14.7 < t < 17.2: p = kam.p(4300, 2990); I = straaler(I, t, p[0], p[1], .26 * glat(t, 15.3, 16.0) * (1 - glat(t, 16.6, 17.1)) * (1 + .8 * math.exp(-4 * abs(t - ot(6, 5)))), (1., .60, .26))
    if 50.6 < t < 53.2: I = straaler(I, t, 900, -80, .40 * d_(t, 50.72, 50.88) * (1 - glat(t, 51.3, 53.2)), (1., .80, .46))
    return I, kam, sol
exec(open(HER + '/tekst.py').read())
def ramme(t):
    t = t % T; I, kam, sol = tavl(t); m = float((I[120:620:9, 90:-90:9] @ f32((.3, .59, .11))).mean()); k = min(1., max(.24, .115 / max(m, .02))); s = np.clip((_yy - 470) / 380, 0, 1); s = s * s * (3 - 2 * s); I = I * (k + (1 - k) * s)[..., None]            # den øverste tredjedel ligger i skygge, så ordene kan læses
    I = fremkald(np.maximum(I, 0), t, eks=1.12, gloed=.075, korn=.024, vig=.55, tone=((.0, .003, .010), (.008, .0, -.010))); I = skrift(I, LINJER, t, skygge=.85, falm=.07); I = maerkat(I, 'POV: ZK laver vejrudsigten', t); return vandmaerke(I)
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'stills':
        for a in sys.argv[3:]: gem(ramme(float(a)), f'{sys.argv[2]}/s_{float(a):06.2f}.png')
    elif m == 'del':
        a, b, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H_}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write((np.clip(ramme(i / FPS), 0, 1) * 255 + .5).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait()

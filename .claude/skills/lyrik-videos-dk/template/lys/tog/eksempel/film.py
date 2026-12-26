#!/usr/bin/env python3
"""EKSTRATOGET (Kesi – Ekstra): ét kamera kører langs et endeløst nattog, og hvert vindue er et filmklip.
  python3 film.py stills MAPPE t1 t2 …     python3 film.py del FRA TIL ud.mp4     (kontaktark: ark.py)"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scene import *; from tog import _LUT, _tf_; from scene import _f2, _foto, _krat; import json, vogne, subprocess, bisect
from scipy.interpolate import PchipInterpolator
from vogne import hent
HER = os.path.dirname(os.path.abspath(__file__)); ORD = json.load(open(HER + '/ord.json')); NB = int(round(T * FPS)); U = [w[1] for w in ORD['ord']]; LI = ORD['linje']
def ot(l, i=0): return U[LI[l] + i]                                     # tiden på ord i i linje l
RAEK = vogne.RAEK; LAENGDE = {n: hent(n)['L'] for n in RAEK}; X0 = {}; x = 0.
for n in RAEK: X0[n] = x; x += LAENGDE[n]
LT = x
wrap = lambda t, c: (t - c + T / 2) % T - T / 2 + c
# ------------------------------------------------------------ farten: toget holder ved stationen og for rødt
NEJ, OK_ = ot(12), ot(12, 4); BY = ot(9, 8)
_ft = np.arange(0, T + 1e-6, 1 / 240); _v = np.interp(_ft, [0, BY - 2.4, BY + .02, BY + .30, BY + 2.2, NEJ - 1.35, NEJ + .05, OK_ + .05, OK_ + 1.5, T], [1, 1, 0, 0, 1, 1, 0, 0, 1, 1]); _v = blod_ = _v * _v * (3 - 2 * _v)
_d = np.concatenate([[0], np.cumsum((_v[1:] + _v[:-1]) / 2 / 240 * V)]); NS = round((_d[-1] + LT) / SP); _k = (NS * SP - LT) / _d[-1]; _d *= _k; _v = _v * V * _k; TOT = NS * SP
def dist(t): return float(np.interp(t % T, _ft, _d))
def fart(t): return float(np.interp(t % T, _ft, _v))
def vej(t, X): return X + dist(t)                                          # hvor langt kameraet er nået hen over jorden: går op i TOT
# ------------------------------------------------------------ kameraets rejse: (tid, vogn, x i vognen, størrelse, tagkantens y på skærmen, drejning)
N_ = [
 (0.00, 'venner', 860, .80, 652, .00), (1.45, 'venner', 1120, .80, 652, .0), (1.95, 'venner', 1790, .80, 652, .0), (3.05, 'venner', 2010, .80, 652, .0),
 (3.40, 'sove', 700, .86, 640, .0), (4.55, 'sove', 860, .86, 640, .0), (4.92, 'sove', 1540, .90, 632, .0), (5.52, 'sove', 1700, .92, 630, .0),
 (5.88, 'oejne', 660, .84, 640, .0), (7.30, 'oejne', 720, .90, 625, .0), (7.95, 'oejne', 1640, 1.02, 590, .0), (9.20, 'oejne', 1960, 1.10, 565, .0),
 (9.62, 'spise', 640, .80, 652, .0), (10.45, 'spise', 860, .80, 652, .0), (11.30, 'spise', 1700, .84, 645, .0), (11.72, 'spise', 1800, .84, 645, .0), (12.05, 'spise', 1830, .47, 930, .0), (12.40, 'spise', 1880, .47, 930, .0),
 (12.88, 'doer', 1200, .98, 600, .0), (13.50, 'doer', 1250, 1.00, 595, .0), (14.18, 'doer', 1262, 1.20, 568, .0), (14.80, 'doer', 1290, 1.22, 568, .0), (15.38, 'doer', 2080, .86, 640, .0),
 (15.90, 'fragt', 600, .84, 640, .0), (16.95, 'fragt', 720, .84, 640, .0), (17.42, 'fragt', 1790, .84, 640, .0), (18.00, 'fragt', 1880, .86, 640, .0), (18.45, 'fragt', 2960, .86, 640, .0), (19.02, 'fragt', 3060, .88, 640, .0),
 (19.50, 'mund', 620, .84, 640, .0), (20.55, 'mund', 800, .84, 640, .0), (21.30, 'mund', 1900, .80, 650, .0), (22.42, 'mund', 2120, .76, 665, .0),
 (22.95, 'snak', 620, .92, 625, .0), (24.10, 'snak', 800, .92, 625, .0), (24.62, 'snak', 1610, 1.20, 612, .0), (25.42, 'snak', 1680, 1.24, 600, .0),
 (25.95, 'designer', 640, .84, 640, .0), (26.95, 'designer', 860, .84, 640, .0), (27.60, 'designer', 1650, .84, 640, .0), (29.05, 'designer', 2250, .84, 640, .0),
 (29.60, 'by', 500, .74, 670, .0), (31.40, 'by', 1300, .74, 670, .0), (31.90, 'by', 1400, .74, 670, .0),
 (32.40, 'alt', 700, .74, 672, .0), (33.40, 'alt', 1100, .72, 680, .0), (34.10, 'alt', 1900, .72, 680, .0), (35.20, 'alt', 2150, .72, 680, .0),
 (35.72, 'spejl', 640, .82, 645, .0), (36.85, 'spejl', 780, .82, 645, .0), (37.35, 'spejl', 1980, .90, 640, .0), (38.25, 'spejl', 2030, .94, 632, .0),
 (38.60, 'signal', 1060, .66, 700, .0), (40.60, 'signal', 1150, .66, 700, .0),
 (41.30, 'nat', 700, .60, 740, .0), (43.35, 'nat', 1700, .60, 740, .0),
 (43.95, 'damer', 680, .84, 640, .0), (44.60, 'damer', 800, .84, 640, .0), (45.05, 'damer', 1760, .84, 640, .0), (46.75, 'damer', 2180, .84, 640, .0),
 (47.35, 'ur', 740, .84, 640, .0), (48.38, 'ur', 860, .84, 640, .0), (48.92, 'ur', 2170, .78, 655, .0), (50.10, 'ur', 2190, .80, 655, .0),
 (50.62, 'slut', 1215, .575, 828, .0), (52.92, 'slut', 1285, .575, 828, .0)]
_t = np.array([k[0] for k in N_]); _K = np.array([[X0[k[1]] + k[2], math.log(k[3]), k[4], k[5]] for k in N_]); assert (np.diff(_t) > 0).all() and (np.diff(_K[:, 0]) > 0).all(), [N_[i + 1] for i in np.where(np.diff(_K[:, 0]) <= 0)[0]]
_tt = np.concatenate([_t - T, _t, _t + T]); _KK = np.concatenate([_K - [LT, 0, 0, 0], _K, _K + [LT, 0, 0, 0]]); _P = PchipInterpolator(_tt, _KK); _Pd = _P.derivative()
BEAT = np.arange(0, T, SLAG_)
_o1 = np.arange(-8, 9) / 80.; _w1 = np.exp(-(_o1 / .036) ** 2 / 2); _w1 /= _w1.sum(); _o2 = np.arange(-12, 13) / 60.; _w2 = np.exp(-(_o2 / .070) ** 2 / 2); _w2 /= _w2.sum()
def kamera(t):                                                               # banen er glattet, og drejningen følger en blød fart: ellers hopper billedet 60 px tilbage ved hver landing
    X, ls, top, yaw = _w1 @ _P(t + _o1); vx = float(_w1 @ _Pd(t + _o1)[:, 0]); vy_ = float(_w2 @ _Pd(t + _o2)[:, 0]); s = math.exp(ls); p = slag(t, list(BEAT) + [T], 9); s *= 1 + .010 * p; ry = .0035 * math.sin(2 * math.pi * t * 32 / T) + .002 * math.sin(2 * math.pi * t * 77 / T); ro = .0030 * math.sin(2 * math.pi * t * 24 / T + 1) * (.3 + .7 * fart(t) / V); yaw = float(np.clip(vy_ * s / 21000., -.32, .32)); ry_ = 5 * math.sin(2 * math.pi * t * 96 / T) * (fart(t) / V) ** 2
    return Kam(float(X), (960 - top - ry_) / s, F / s, yaw=yaw * .8, roll=ro, pitch=0.), s, vx
# ------------------------------------------------------------ hvad der er i vinduerne: {vogn: {vindue: [(tændes, klip, fra, farvning, valg)]}}
L_ = lambda l, i=0: ot(l, i) - .06
VIN = dict(
 venner={0: [(-9, 'bus', 1.0, 'ren', {})], 1: [(-9, 'fest', .5, 'varm', dict(fokus=(.5, .42)))], 2: [(-9, 'kram', .5, 'kold', dict(fokus=(.62, .45)))], 3: [(-9, 'veninder', .5, 'ren', {})]},
 sove={0: [(-9, 'and', 1., 'ren', dict(fokus=(.5, .5)))], 1: [(-9, 'sol', 1., 'varm', dict(fokus=(.55, .5)))], 2: [(-9, 'griner', 0., 'varm', dict(fokus=(.35, .5)))]},
 oejne={0: [(-9, None, 0, 0, {}), (L_(2, 0), 'oeje', 0, 'ren', dict(zoom=1.05, spejl=True, ved=(ot(2), 1.90)))], 1: [(-9, None, 0, 0, {}), (L_(2, 0), 'oeje', 0, 'ren', dict(zoom=1.05, ved=(ot(2), 1.90)))], 2: [(-9, None, 0, 0, {}), (L_(2, 1), 'kat', 2.6, (.25, (.62, .58, .46), 1.), dict(fokus=(.62, .33), zoom=1.0, spejl=True))], 3: [(-9, None, 0, 0, {}), (L_(2, 1), 'kat', 2.6, (.25, (.62, .58, .46), 1.), dict(fokus=(.62, .33), zoom=1.0))]},
 spise={0: [(-9, 'prop', 0, 'varm', dict(fokus=(.60, .72), zoom=1.12, ved=(ot(3, 2), 4.93)))], 1: [(-9, 'glimmer', 1., 'varm', {})], 2: [(-9, 'stjernekast', 1., 'varm', {})], 3: [(-9, 'dame', 2.2, 'varm', dict(fokus=(.62, .5)))]},
 doer={0: [(-9, 'dans', 4., 'ren', {})], 1: [(-9, 'stjerner2', 3., 'varm', {})], 2: [(-9, 'neon', 0, 'ren', dict(fokus=(.50, .42), ved=(ot(4, 2), 9.95))), (L_(4, 7), 'dans', 0, 'ren', dict(fokus=(.55, .5), ved=(ot(4, 7), 7.9)))]},
 fragt={0: [(-9, 'tom', 0, 0, {})], 1: [(-9, 'sedler', 0, 0, {})], 2: [(-9, 'bokser', 0, 'ren', dict(fokus=(.5, .17), ved=(ot(5, 12), 5.9)))]},
 mund={0: [(-9, 'gade', 0, 'kold', {})], 1: [(-9, None, 0, 0, {}), (L_(6, 6), 'mik', 3., 'varm', {})], 2: [(-9, None, 0, 0, {}), (L_(6, 3), 'headset', 0., 'ren', {})], 3: [(-9, None, 0, 0, {}), (L_(6, 7), 'smil', 2., 'kold', dict(fokus=(.5, .75), zoom=1.5))], 4: [(-9, None, 0, 0, {}), (L_(6, 8), 'laeber', 0., 'ren', {})], 5: [(-9, None, 0, 0, {}), (L_(6, 8), 'studie', 1., 'varm', dict(fokus=(.5, .5), zoom=1.2))], 6: [(-9, None, 0, 0, {}), (L_(6, 9), 'mik', 6., 'varm', dict(spejl=True))], 7: [(-9, None, 0, 0, {}), (L_(6, 9), 'headset2', 0., 'ren', {})], 8: [(-9, None, 0, 0, {}), (L_(6, 10), 'headset', 3., 'ren', dict(spejl=True))], 9: [(-9, None, 0, 0, {}), (L_(6, 10), 'laeber', 3., 'ren', {})]},
 snak={0: [(-9, 'mik', 8., 'varm', {})], 1: [(-9, 'smil', 3., 'kold', dict(fokus=(.5, .75), zoom=1.5))], 2: [(-9, 'laeber', 2., 'ren', {})], 3: [(-9, 'telefon', 2., 'kold', {})], 4: [(-9, 'hoere', 0, 'ren', dict(fokus=(.55, .42), ved=(ot(7, 9), 6.25)))], 5: [(-9, 'studie', 4., 'varm', {})], 6: [(-9, 'mik', 4., 'varm', dict(spejl=True))], 7: [(-9, 'headset2', 1., 'ren', {})]},
 designer={0: [(-9, 'klip_', 0, 'varm', dict(ved=(ot(8), 4.7)))], 1: [(-9, 'maal', 0, 'varm', dict(ved=(ot(8), .3)))], 2: [(-9, 'sy1', 0, 'varm', dict(ved=(ot(8, 6), 1.5)))], 3: [(-9, 'sy2', 0, 'varm', dict(ved=(ot(8, 6), 3.3)))]},
 by={0: [(-9, 'nyhavn', 0, 'ren', dict(fokus=(.35, .5)))], 1: [(-9, 'nyhavn', 0, 'ren', dict(fokus=(.5, .5)))], 2: [(-9, 'nyhavn', 0, 'ren', dict(fokus=(.65, .5)))]},
 alt={i: [(-9, None, 0, 0, {}), (a, n, f, g, {})] for i, (a, n, f, g) in enumerate([(L_(10, 0), 'paraglider', 2., 'ren'), (L_(10, 1), 'dj', .2, 'ren'), (L_(10, 2), 'balloner', 9., 'ren'), (L_(10, 2) + .2, 'bil', .5, 'ren'), (L_(10, 3), 'pool', 1., 'ren'), (L_(10, 3) + .16, 'yacht', 0., 'ren'), (L_(10, 3) + .32, 'pladevender', 1.5, 'ren'), (L_(10, 3) + .45, 'stjernekast', 8., 'varm'), (L_(10, 3) + .45, 'cykler', 1., 'ren'), (L_(10, 3) + .45, 'dans', 4., 'ren')])},
 spejl={0: [(-9, 'spejl', .4, 'graa', dict(fokus=(.5, .32)))], 1: [(-9, 'spejl', .4, 'graa', dict(fokus=(.5, .32), spejl=True))]},
 signal={0: [(-9, 'natgade', 0, 'moerk', {})], 1: [(-9, 'fest', 6, 'moerk', {})], 2: [(-9, 'natgade', 1, 'moerk', {})]},
 nat={0: [(-9, 'natgade', 0, 'ren', {})], 1: [(-9, 'neon', 1, 'ren', {})], 2: [(-9, 'klub', 1, 'ren', {})]},
 damer={0: [(-9, 'dame', 1.6, 'varm', dict(fokus=(.62, .5)))], 1: [(-9, 'veninder', 3.5, 'ren', {})], 2: [(-9, 'bus', 5., 'ren', {})], 3: [(-9, 'fodbold', 2., 'kold', dict(fokus=(.5, .35)))]},
 ur={0: [(-9, 'ur', 0, 0, {})], 1: [(-9, 'ur', 1, 0, {})]},
 slut={i: [(-9, 'aftryk', i, 0, {})] for i in range(3)})
MIDT = {}
for n in RAEK: q = [k[0] for k in N_ if k[1] == n]; MIDT[n] = (q[0] + q[-1]) / 2 if n != 'venner' else 1.6
def flimmer(d): return 0. if d < 0 else (.55 if d < .05 else .25 if d < .09 else 1.) if d < .16 else 1. + .5 * math.exp(-(d - .16) * 9)
exec(open(HER + '/ting.py').read())                                                # tingene i vinduerne og foran toget
def vindue(O, M, ru, kam, n, i, q, t, d, lamper):
    x, y, w, h = X0[n] + q['x'], q['y'], q['w'], q['h']; ta = None
    for s in VIN[n][i]:
        if t >= s[0]: ta = s
    t1, na, fra, g, v = ta; sl = q['slags']; ly = 1. if t1 < 0 else (0. if t < t1 else min(1., (t - t1) / .07) * (1 + .35 * math.exp(-(t - t1) * 8))) if n == 'alt' else flimmer(t - t1)
    if na is None or ly == 0: I = np.broadcast_to(f32((.0035, .0048, .0075)), (40, 40, 3)).copy(); lysk = .0
    elif na in SAERLIG: I, v2 = SAERLIG[na](t, fra, q, n, i); v = {**v2, **v}; lysk = 1.
    elif na == 'nyhavn': I = _nyhavn(); lysk = 1.; v = dict(v, zoom=1.12 + .02 * (t - 29))
    else: I = farvet(klip(na, v['ved'][1] + t - v['ved'][0] if 'ved' in v else (t - max(t1, MIDT[n] - 3.2)) + fra), g); lysk = 1.
    I, v = aendr(n, i, t, I, v); I = I * (ly if lysk else 1.) if ly != 1 else I; r = film_i(O, kam, x, y, w, h, I, q['d'], spejl=v.get('spejl', False), fokus=v.get('fokus', (.5, .5)), zoom=v.get('zoom', 1.), luft=v.get('luft', 1.2))
    if r is None: return
    if sl in ('salon', 'mørk', 'dd') : plan(O, kam, x + w / 2, y + h / 2, w * 1.10, indre(w, h, 'mørk' if v.get('ingen_lampe') else sl), 55)
    bag_ruden(O, kam, n, i, q, x, y, w, h, t); glas(O, r, t, d, 0, kam, lamper); xa, ya, xb, yb, m = r; M[ya:yb, xa:xb] = np.maximum(M[ya:yb, xa:xb], m / f32(255)); lampe = f32((.11, .055, .017)) if sl == 'salon' and not v.get('ingen_lampe') else 0
    ru.append((x + w / 2, YB - y - h / 2, w * h, np.minimum(I[::9, ::9].mean((0, 1)), .6) * .8 + lampe))
def billede(t):
    t = t % T; kam, s, vx = kamera(t); X = float(kam.C[0]); d = dist(t); fa = fart(t); u = vej(t, X); tun = tunnel(t); O = bagved(t, u, TOT, kam, by=byen(t), tunnel=tun); fyrvaerkeri(O, t, kam)
    R_ = None; w_ = 0.
    if RING[0] < t < RING[1]:
        w_ = float(blod(min(1., (t - RING[0]) / .15, (RING[1] - t) / .15))); R_ = ring(O if w_ >= 1 else O.copy(), t, kam, s, d)
        if w_ >= 1: return R_
    n0 = round((X + d) / SP); lamper = [((n0 + k) * SP - d, -260. if not tun else -150., 950. if not tun else 520., (1.35, 1.65, 2.15) if not tun else (2.6, 1.75, .95), 720. if not tun else 520.) for k in (-1, 0, 1)]
    M = np.zeros((H_, W), f32); ru = []; halv = 640 / s + 60; synlig = []
    for n in RAEK:
        for om in (-1, 0, 1):
            a = X0[n] + om * LT
            if a < X + halv and a + LAENGDE[n] > X - halv: synlig.append((n, om))
    kams = {}
    for n, om in synlig:
        k = kams.setdefault(om, kam if om == 0 else Kam_flyt(kam, -om * LT)); tl = wrap(t, MIDT[n]); lam = [(l[0] - om * LT, *l[1:]) for l in lamper]
        for i, q in enumerate(hent(n)['rd']):
            if X0[n] + q['x'] < k.C[0] + halv and X0[n] + q['x'] + q['w'] > k.C[0] - halv: a = len(ru); vindue(O, M, ru, k, n, i, q, tl, d, lam); ru[a:] = [(z[0] + om * LT, *z[1:]) for z in ru[a:]]
    G = O * M[..., None]; G = bloed(G, 26) * 1.1 + bloed(G, 90) * .9; B = O.copy(); jord(B, kam, d, fa, ru, [(l[0], l[1], l[2], tuple(.30 * c for c in l[3]), l[4]) for l in lamper]); vis = np.zeros((H_, W), bool); O = B
    him = (.10, .15, .24) if not tun else (.02, .02, .025); him = tuple(a + b for a, b in zip(him, himmellys(t)))
    for n, om in synlig: k = kams[om]; lam = [(l[0] - om * LT, *l[1:]) for l in lamper]; togside(O, hent(n), X0[n], k, G, lam, himmel=him); paa_toget(O, k, n, wrap(t, MIDT[n]), G)
    foran(O, kam, t, d, G, fa)
    if not tun: snefald(O, t, kam, d, fa, G)
    p = abs(vx) * s / FPS
    if p > 22: k = int((p - 14) * .62); O = cv2.blur(O, (max(1, k), 1), borderType=cv2.BORDER_REFLECT)
    return O if R_ is None else O * (1 - w_) + R_ * w_
def Kam_flyt(k, dx): q = Kam.__new__(Kam); q.__dict__.update(k.__dict__); q.C = k.C + np.float64([dx, 0, 0]); return q
exec(open(HER + '/tekst.py').read())
def ramme(t):
    t = t % T; O = billede(t); O = np.maximum(O, 0); I = fremkald(O, t, eks=1.35, gloed=.10, korn=.024, vig=.50, tone=((.0, .003, .013), (.010, .0, -.010))); I = skrift(I, LINJER, t, skygge=.85, falm=.07); I = maerkat(I, 'POV: dine venner står aldrig af', t); return vandmaerke(I)
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'stills':
        for a in sys.argv[3:]: gem(ramme(float(a)), f'{sys.argv[2]}/s_{float(a):06.2f}.png')
    elif m == 'del':
        a, b, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H_}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write((np.clip(ramme(i / FPS), 0, 1) * 255 + .5).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait()

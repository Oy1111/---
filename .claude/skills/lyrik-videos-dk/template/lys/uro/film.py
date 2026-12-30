"""UROEN (Noah Carter – Vis dit hjerte). Ét ur i én tagning: skiven er ham, de to visere er DIG og MIG, hjertet sidder bag lågen, og tælleren går ned, til hun vågner.

    ROD=mappe python3 film.py stil MAPPE/ n1 n2 ...      små prøvebilleder (halv størrelse)
    ROD=mappe python3 film.py stor ud.png n              ét billede i fuld størrelse
    ROD=mappe python3 film.py del a b ud.mp4             billederne a til b"""
import os, sys, math, json, functools, subprocess, numpy as np, cv2
from motor import *
from motor import _over
import lys as Y
from lys import kl, d_, blod, ud, ind, mix, slag
from smed import HJ, AAB, TAEL, R0
from tekst import tekster, S0, P, FPS, N, BEAT, note, slutkort
HENT = os.path.join(ROD, 'hent'); Y.HENT = HENT
# ---------------------------------------------------------------- bevægelse
def fjed(x): return 0. if x <= 0 else 1 - math.exp(-5.5 * x) * math.cos(8.5 * x)          # svinger lidt over og falder til ro
def pend(x): return 0. if x <= 0 else 1 - math.exp(-1.5 * x) * math.cos(6.2 * x)          # et pendul, der falder
E_ = {'b': blod, 'u': ud, 'i': lambda x: kl(x) ** 2.2, 'f': fjed, 'p': pend, 'l': kl}
def vej(t, start, *h):
    """h = (tid, mål, varighed, slags). Hver bevægelse begynder dér, hvor den forrige er nået til"""
    v = start
    for a, m, d, s in h:
        if t > a: v = mix(v, m, E_[s]((t - a) / d))
    return v
bank = lambda t, st=1.: st * math.exp(-7 * ((t / P) % 1.) * P)          # et lille pust på hvert slag
def puls(t):
    """hjertet: bump-bump hvert andet slag"""
    q = (t / P) % 2.; g = lambda x: math.exp(-((x) / .085) ** 2) if x > -1 else 0; return g(q - .04) + .62 * g(q - .42) + g(q - 2.04)
# ---------------------------------------------------------------- koreografien (sekunder i filmen)
O = 2 * math.pi * FPS / N                    # én omgang på hele filmen: alt, der svajer, går op i loopet
MY = 1286.                                   # urets midte på skærmen: ruden ved kl. 6 kommer under vandmærket
REV = (11.36, 12.52, 12.88, 13.44)          # tilbage, pause, frem igen
def spol(t): return blod(d_(t, REV[0], REV[1])) - blod(d_(t, REV[2], REV[3]))
SLUT = 53.55                                 # her begynder alting at spole tilbage til billede 0
def mig(t): return vej(t, 58, (1.22, 0, .42, 'i'), (2.12, 60, 1.05, 'b'), (6.30, 126, .5, 'f'), (8.42, 38, .55, 'b'), (9.50, 124, .75, 'f'), (14.45, 60, .5, 'b'), (17.30, 50, .5, 'f'), (19.30, 128, .55, 'f'), (21.10, 0, .35, 'i'), (21.46, 17, .9, 'f'), (24.0, 47, .5, 'b'), (25.2, 122, .5, 'b'), (26.62, 214, .5, 'b'), (62, 0, 1, 'l')) - 720 * spol(t)
def dig(t): return vej(t, -58, (1.22, 0, .42, 'i'), (2.12, -60, 1.05, 'b'), (6.30, -54, .5, 'f'), (7.2, -120, .45, 'b'), (8.42, -38, .55, 'b'), (9.50, -124, .75, 'f'), (13.75, -62, .5, 'b'), (14.56, 0, .32, 'f'), (15.62, 180, 1.15, 'p'), (17.30, 310, .55, 'b'), (19.30, 232, .55, 'f'), (21.10, 360, .35, 'i'), (21.46, 343, .9, 'f'), (22.7, 432, .5, 'b'), (24.0, 313, .5, 'b'), (25.2, 238, .5, 'b')) - 360 * spol(t)
def anden(t, hvem):
    """(vinkel, højde, synlig) for HAM og HENDE: de lander oppefra ved siden af"""
    s = 1 if hvem == 'hende' else -1; ind_ = 17.62 if hvem == 'hende' else 18.10; v = (mig(t) if s > 0 else dig(t)) + 13 * s; z = 420 * (1 - ud(d_(t, ind_, ind_ + .26))); al = d_(t, ind_, ind_ + .10)
    if t > 21.44: k = t - 21.44; v = (125 if s > 0 else 235) + s * 330 * k; z = 900 * k * k * 3 + 260 * k; al = 1 - d_(k, .18, .34)
    if t > 23.9: b = 24.02 if s > 0 else 24.26; v = 61 * s; z = 420 * (1 - ud(d_(t, b, b + .26))); al = d_(t, b, b + .1)
    if t > 25.55: k = t - 25.55; v = 61 * s + s * 60 * k; z = 1000 * k * k + 200 * k; al = 1 - d_(k, .15, .42)
    return v, z, al
def billedhjul(t): return vej(t, 0, (7.36, -90, .55, 'f'), (25.42, -180, .55, 'f'), (47.9, -270, .01, 'l'), (SLUT, -360, .85, 'b'))
def minutter(t):
    """tælleren: minutter, til hun vågner"""
    m = vej(t, 428, (.4, 421, 3.2, 'l'), (3.8, 402, 3.4, 'l'), (7.4, 371, 3.3, 'l'), (13.5, 340, 3., 'l'), (17., 296, 3.5, 'l'), (20.7, 251, 3., 'l'), (24., 188, 3., 'l'), (27., 142, 5.5, 'l'), (32.62, 7, .75, 'b'), (33.3, 1, 1.6, 'l'), (35.0, 0, .33, 'i'), (SLUT, 428, .85, 'b')); return m + 171 * spol(t)
def cifre(m):
    """timer, tiere og enere som rullende tal (et ciffer drejer, når det næste passerer 9)"""
    e = m % 10; q = max(0., e - 9); d1 = (m // 10) % 6 + q; d1 = d1 if d1 <= 5 else 5 + q if q < 1 else 0; d2 = (m // 60) % 10 + (max(0., (m % 60) - 59)); return d2, d1, e
def aaben(t): return kl(fjed((t - 27.16) / .62), 0, 1.08) * (1 - blod(d_(t, SLUT + .05, SLUT + .55)))
def morgen(t): return blod(d_(t, 35.26, 35.75)) * (1 - blod(d_(t, 36.75, 37.5))) + blod(d_(t, 48.1, 48.7)) * (1 - blod(d_(t, SLUT, SLUT + .8)))
def revnet(t): return 0. if t < 21.45 else ud(d_(t, 21.45, 21.62)) * (1 - blod(d_(t, SLUT, SLUT + .6)))
def aftryk(t): return blod(d_(t, 23.08, 23.24)) * (1 - blod(d_(t, 51.55, 52.65)))
RYST = [(1.63, 5), (4.19, 9), (7.52, 5), (10.2, 4), (13.44, 9), (14.84, 6), (15.66, 5), (17.86, 7), (18.36, 7), (21.45, 24), (24.2, 4), (24.5, 4), (26.5, 5), (27.21, 10), (33.55, 6), (35.32, 16), (35.73, 12), (36.14, 9), (38.38, 8), (41.32, 12), (44.06, 8), (44.69, 20), (47.25, 8)]
def ryst(t):
    x = y = 0.
    for a, s in RYST:
        k = t - a
        if 0 <= k < .6: e = s * math.exp(-8 * k); x += e * math.sin(61 * k + a); y += e * math.cos(53 * k + 2 * a)
    return x, y
# ---------------------------------------------------------------- lyset
@functools.lru_cache(2)
def _him(n):
    if n == 'nat': return himmel([(-.40, -.42, .62, .34, 28, .030, (3.4, 2.75, 2.0)), (.62, .05, .11, 1.1, 12, .022, (.95, 1.1, 1.5)), (-.05, .74, .9, .10, -6, .03, (.50, .58, .82)), (.18, -.80, .34, .10, 0, .03, (1.3, 1.1, .85))])
    return himmel([(-.30, -.30, .30, .50, 14, .020, (3.4, 3.7, 4.2)), (.12, -.38, .30, .50, 14, .020, (3.4, 3.7, 4.2)), (.70, .25, .10, .9, 8, .03, (1.2, 1.1, 1.0)), (0, .8, 1.2, .16, 0, .05, (.9, .95, 1.1))])
def himlen(t): m = morgen(t); return _him('nat') if m < .01 else _him('dag') if m > .99 else _him('nat') * f32(1 - m) + _him('dag') * f32(m)
VARM, KOLD, DAG = (1., .82, .60), (.58, .69, .95), (.86, .94, 1.08)
def lamper(t, k=1.):
    m = morgen(t); x = 250 + 60 * math.sin(5 * O * t) + 420 * blod(d_(t, 9.4, 10.2)) * (1 - blod(d_(t, 13.4, 14.2))); s = 1.55 * k
    s *= 1 - .93 * d_(t, 4.17, 4.21) * (1 - d_(t, 4.72, 4.80))          # alt går i stå på "dø"
    s *= 1 + .35 * math.exp(-5 * max(0, t - 10.98)) * (t > 10.98)       # "Gud ved"
    c = tuple(mix(a, b, m) for a, b in zip(VARM, DAG)); L = [(x, 420, 1150, c, s * mix(1, 1.15, m), 1300, 1), (1010, 1500, 900, KOLD, .42, 1000, 0)]
    b = d_(t, 19.3, 19.7) * (1 - d_(t, 21.2, 21.45))
    if b > 0: L[0] = (*L[0][:4], L[0][4] * (1 - .8 * b), *L[0][5:]); L += [(270, 1080, 420, VARM, 1.35 * b, 430, 0), (810, 1080, 420, VARM, 1.35 * b, 430, 0)]          # to bedre steder: to lyspletter
    return L
@functools.lru_cache(1)
def _bord():
    q = Y.Mat('fabric_leather_02', 1., 2048, 2048, buk=.9); f = q.farve.mean(2, keepdims=True); f = f / f.mean() * f32((.020, .030, .062)); return (np.dstack([f, q.ao]).astype(f32), np.dstack([q.n[..., 0], q.n[..., 1], np.clip(q.ru * 1.05, .52, 1), q.ru * 0]).astype(f32)), 1.45
# ---------------------------------------------------------------- skiven
def rundmaske(k, x, y, r, z):
    px, py = k.pkt(x, y, z); q = r * k.sk(z); return lambda X, Y_: np.clip(q - np.hypot(X - px, Y_ - py) + .5, 0, 1)
def kassemaske(k, x, y, b, h, z):
    a = math.radians(-k.rot); px, py = k.pkt(x, y, z); s = k.sk(z); return lambda X, Y_: np.clip(b / 2 * s - np.abs((X - px) * math.cos(a) - (Y_ - py) * math.sin(a)) + .5, 0, 1) * np.clip(h / 2 * s - np.abs((X - px) * math.sin(a) + (Y_ - py) * math.cos(a)) + .5, 0, 1)
def fejemaske(k, a0, del_):
    """den del af skiven, viseren har fejet hen over (mod uret fra a0)"""
    px, py = k.pkt(0, 0, 0); return lambda X, Y_: np.clip((del_ * 360 - ((a0 + k.rot - np.degrees(np.arctan2(X - px, py - Y_))) % 360)) * .6, 0, 1)
def tidstal(R, x, y, z, m, s, b, h):
    """timer . minutter på tre ruller med et punktum imellem"""
    M = kassemaske(R.k, x, y, b, h, z); D = Del.hent('tal'); W_ = 42 * s; x0 = x - (3 * W_ + 12 * s) / 2; xs = (x0, x0 + W_ + 12 * s, x0 + 2 * W_ + 12 * s); R.tegn('rul', x, y, 0, z - 1, sx=b / 230, sy=h / 230, maske=M)
    for d, xx in zip(cifre(m), xs): R.tegn(D, xx, y - (d * 62 + 31) * s, 0, z, sx=s, sy=s, maske=M)
    R.tegn('prik', x0 + W_ + 6 * s, y + 17 * s, 0, z + 1, sx=s, sy=s, maske=M)
def spiral(R, x, y, z, r0, r1, sk, fase, bredde=1.15, farve=(.10, .16, .42)):
    """spiralfjederen: ånder, når uroen svinger"""
    k = R.k.sk(z); px, py = R.k.pkt(x, y, z); q = r1 * k + 4; x0, y0, x1, y1 = max(0, int(px - q)), max(0, int(py - q)), min(R.w, int(px + q)), min(R.h, int(py + q))
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(f32); u, w = (xx - px) / k, (yy - py) / k; r = np.hypot(u, w); th = np.arctan2(w, u); g = (r - r0) / sk - (th + fase) / (2 * math.pi); e = (g - np.round(g)) * sk; b = bredde / 2; a = np.clip((b - np.abs(e)) * k + .5, 0, 1) * (r > r0) * (r < r1); n = np.clip(e / b, -1, 1) * .8; o = np.ones_like(a); c = np.dstack([o * farve[0], o * farve[1], o * farve[2], o]) * a[..., None]; N_ = np.dstack([n * u / np.maximum(r, 1), n * w / np.maximum(r, 1), o * .14, o]) * a[..., None]; T_ = np.dstack([o * 0, o * 0, o, o * 0]) * a[..., None]
    s = cv2.GaussianBlur(a, (0, 0), 2.2 * k / 2); d = int(5 * k / 2); s = np.roll(np.roll(s, d, 0), int(d * .5), 1); R.V[y0:y1, x0:x1] *= 1 - .5 * s; _over(R.C, R.N, R.T, R.Z, R.V, c.astype(f32), N_.astype(f32), T_.astype(f32), float(z), 1., 0., 1., 0., x0, y0, 1., 1., 1., 1., 1.)
def skiven(R, t, al=1., blur=0., ekstra=1.):
    k = R.k; aa = aaben(t); R.lampe = LAMPE[0]
    if al > .99:
        R.skyg(Del.hent('kasse'), k.mat(Del.hent('kasse'), 0, 0, 0, -40), 70, 26, .75); R.skyg(Del.hent('bundplade'), k.mat(Del.hent('bundplade'), 0, 0, 0, -40, 1.06, 1.06), 26, 10, .85)
    if aa > .001 or al < .99: vaerk(R, t, True)
    fl = dict(al=al, blur=blur)
    R.tegn('billedskive', AAB[0], AAB[1] + 190, billedhjul(t), -16, maske=rundmaske(k, AAB[0], AAB[1], AAB[2] + 6, -8), **fl); tidstal(R, TAEL[0], TAEL[1], -14, minutter(t), .80, TAEL[2] + 8, TAEL[3] + 8)
    R.skyg(Del.hent('skive_hul'), k.mat(Del.hent('skive_hul'), 0, 0, 0, 0), 15, 7, .8, al=al); R.tegn('kasse', 0, 0, 0, -10, **fl)
    R.tegn('skive_hul', z=0, **fl)
    if aa < 1.2:
        g = kl(aa, 0, 1.1)
        for n, s in (('laag_v', -1), ('laag_h', 1)):
            D = Del.hent(n); ox, oy = HJ; R.tegn(D, ox + s * 40 * g, oy + 3 * g, s * 13 * g, 1 + 26 * g, (3 + 26 * g, 2 + 8 * g, .7 * kl(g * 4)), sx=max(.04, 1 - .97 * g), al=al * (1 - d_(g, .88, 1.)), blur=blur) if g < .999 else None
    s = spol(t)
    if s > .001: a0 = mig(t) + 720 * s; R.tegn('skive2', z=0, maske=fejemaske(k, a0, kl(s * 2))); R.tegn('skive3', z=0, maske=fejemaske(k, a0, kl(s * 2 - 1))) if s > .5 else None
    R.tegn('hjerteramme', HJ[0], HJ[1], 0, 2, (5, 2, .6), **fl); R.tegn('aabring', AAB[0], AAB[1], 0, 2, (5, 2, .6), **fl); R.tegn('vinduesramme', TAEL[0], TAEL[1], 0, 2, (5, 2, .6), **fl)
    R.tegn('indeks', z=3, skygge=(8, 2.5, .65), **fl); R.tegn('rehaut', z=8, skygge=(16, 7, .55), **fl); R.tegn('lynette', z=20, **fl)
    if al < .99: return
    # viserne
    dt = 1 / 60; vis = []
    if t < 47.2 or t > SLUT + .3: vis.append(('dig', dig(t), abs(dig(t + dt) - dig(t - dt)), 128, 1 if t < 47.2 else d_(t, SLUT + .3, SLUT + .7)))
    vm = mig(t)
    if t > 47.2: vm = vej(t, 214, (49.9, 218, 3, 'l'), (SLUT, 58 + 360, .9, 'b')); vis = [] if t < SLUT + .3 else [('dig', vej(t, 200, (SLUT + .3, 302, .62, 'u')), 0, 128, d_(t, SLUT + .3, SLUT + .55))]
    gl = lambda v: min(26., v) if v > 1.6 else 0.
    for h in ('ham', 'hende'):
        if 17.5 < t < 26.1: v, z, a = anden(t, h); vis.insert(0, (h, v, 0, 200 if h == 'ham' else 296, a, z))
    vis.append(('mig', vm, abs(mig(t + dt) - mig(t - dt)) if t < 47 else 0, 352, 1.))
    for i, q in enumerate(vis):
        h, v, fart, pr, a = q[:5]; z = 14 + 6 * i + (q[5] if len(q) > 5 else 0); bl = min(14., (z - 40) * .03) if z > 60 else 0; R.tegn('v_' + h, 0, 0, v, z, (z + 2, 3 + z * .10, .6 / (1 + z * .004)), slor=gl(fart), al=a, blur=bl)
    sv = 6 * (math.floor(t / P) + fjed(((t / P) % 1) * P / .20)) - 90 if not (4.19 < t < 4.77) else 6 * math.floor(4.19 / P) - 90; sv = sv + 360 * 2 * spol(t) * -1
    if not (SLUT < t) : R.tegn('v_sek', 0, 0, sv, 44, (40, 6, .42), slor=gl(abs(spol(t + dt) - spol(t - dt)) * 720))
    else: sv0 = 6 * math.floor(SLUT / P) - 90; R.tegn('v_sek', 0, 0, mix(sv0, -90 + 360 * round((sv0 + 90) / 360), blod(d_(t, SLUT, SLUT + .95))), 44, (40, 6, .42))
    R.tegn('navskrue', 0, 0, 0, 48, (6, 3, .6))
    for i, q in enumerate(vis):
        h, v, fart, pr, a = q[:5]; z = 18 + 6 * i + (q[5] if len(q) > 5 else 0); w = math.radians(v); gx, gy = pr * math.sin(w), -pr * math.cos(w); bl = min(14., (z - 40) * .03) if z > 60 else 0
        if fart > 9: continue
        R.tegn('p_' + h, gx, gy, -k.rot * .7, z + 4, (z, 3 + z * .1, .6 / (1 + z * .004)), al=a, blur=bl, farve=(1, 1, 1) if not (h == 'dig' and 15.66 < t < 17.2) else (mix(1, .25, d_(t, 15.7, 16.1) * (1 - d_(t, 16.9, 17.2))),) * 3)
LAMPE = [(300., 330., 1500.)]
# ---------------------------------------------------------------- glasset over skiven
@functools.lru_cache(2)
def _g(n): return np.load(f'{DELE}/{n}.npy')
def glasset(L, R, t):
    k = R.k; z = 60; s = k.sk(z); px, py = k.pkt(0, 0, z); a = math.radians(k.rot); m = morgen(t); xx, yy = Y.gitter(); u, w = (xx - px) / s, (yy - py) / s; r = np.hypot(u, w); inde = np.clip((470 - r) * s * .5, 0, 1)
    f = np.exp(-((u + .55 * w + 150 + 30 * math.sin(4 * O * t)) / 60) ** 2) * .5 + np.exp(-((u + .55 * w + 300 + 30 * math.sin(4 * O * t)) / 26) ** 2) * .35; f *= np.clip((r - 60) / 380, 0, 1); L = L + (inde * f)[..., None] * f32(mix(f32((.060, .055, .050)), f32((.11, .12, .14)), m))
    q = revnet(t)
    if q > .001:
        K = _g('revner'); o = K.shape[0] / 940.; A = f32([[s / o * math.cos(a), -s / o * math.sin(a), px], [s / o * math.sin(a), s / o * math.cos(a), py]]); A[:, 2] -= A[:, :2] @ f32([K.shape[1] / 2, K.shape[0] / 2]); W_ = cv2.warpAffine(K, A, (R.w, R.h), flags=cv2.INTER_LINEAR); v = W_[..., 0] * np.clip((q * 1150 - W_[..., 1]) / 30, 0, 1) * inde; mk = np.roll(v, (3, 2), (0, 1)); L = L * (1 - .55 * cv2.GaussianBlur(mk, (0, 0), 1.2) * min(1, q * 2))[..., None]; b = v * (.30 + .9 * np.clip(np.sin(xx * .021 - yy * .017 + 2 * math.sin(4 * O * t)), 0, 1) ** 2); L = L + b[..., None] * f32((.95, .97, 1.05)) * (1 + 2.2 * math.exp(-9 * max(0, t - 21.45)) * (t < 23))
    q = aftryk(t)
    if q > .001:
        K = _g('aftryk'); o = 2.15; fx, fy = k.pkt(-190, 150, z); A = cv2.getRotationMatrix2D((K.shape[1] / 2, K.shape[0] / 2), 24 - k.rot, s / o); A[:, 2] += (fx - K.shape[1] / 2, fy - K.shape[0] / 2); W_ = cv2.warpAffine(K, A.astype(f32), (R.w, R.h), flags=cv2.INTER_LINEAR); fo = 1.
        if t > 50: fo = np.clip((1 - d_(t, 51.5, 52.6)) * 1.5 - .5 * Y.stoej(R.w, R.h, 90, 21), 0, 1); q = 1.
        L = L * (1 - .30 * W_[..., 1] * q * fo)[..., None] + (W_[..., 0] * q * fo)[..., None] * f32(mix(f32((.34, .29, .23)), f32((.34, .37, .42)), m)) + (W_[..., 1] * q * fo * .05)[..., None]
    return L
# ---------------------------------------------------------------- værket
ZP, ZH, ZB, ZU, ZT = -345., -330., -314., -298., -284.
TB, MD, KL, RS, HD = (100., 366.), (-128., 212.), (-300., 330.), (-352., 128.), (-268., -200.)
V1 = math.radians(20); HM = (HD[0] + 209.2 * math.cos(V1), HD[1] + 209.2 * math.sin(V1)); V2 = math.radians(-62); HC = (HM[0] + 155.6 * math.cos(V2), HM[1] + 155.6 * math.sin(V2)); V3 = math.radians(-78); HE = (HD[0] + 160.9 * math.cos(V3), HD[1] + 160.9 * math.sin(V3))
def usving(t): return math.cos(math.pi * t / P)          # uroen svinger én gang frem og tilbage på to slag
def sammen(t): return ud(d_(t, 41.06, 41.32))
def drev(t):
    """hvor langt MIG er drejet (grader). Går i stå på KAMP"""
    a = 24 * (t - 30) if t < 39.6 else 230 + 24 * (t - 39.6) * 1.; b = max(0., t - 41.32); a += 150 * b * b * .9 if b < 1.1 else 150 * 1.21 * .9 + 297 * (b - 1.1); st = 44.69
    if t > st: a = drev(st - 1e-4) + 3.2 * math.exp(-9 * (t - st)) * math.sin(40 * (t - st))
    return a
def indgreb(R1, n1, a1, n2, v):
    """vinklen, så hjul 2 går i indgreb med hjul 1 (centerlinje i retningen v, radianer)"""
    g = math.degrees(v) + 90; return -(a1 - g) * n1 / n2 + g + 180 + 180 / n2
def vaerk(R, t, kun_hjerte=False):
    k = R.k; T = lambda n, x, y, rot, z, sk=None, **q: R.tegn(n, x, y, rot, z, sk, **q); T('bundplade', 0, 0, 0, ZP)
    hx, hy = HJ; sw = usving(t); q = drev(t); dt = 1 / 60; fart = abs(drev(t + dt) - drev(t - dt)); gl = fart if fart > 1.4 else 0.
    if not kun_hjerte:
        s = sammen(t); vk = ud(d_(t, 47.22, 47.62)); dx, dy = -58 * (1 - s), -30 * (1 - s)
        am = q; ad = indgreb(91.2, 34, am, 44, V1 + math.pi); ac = indgreb(91.2, 34, am, 24, V2); ae = indgreb(118, 44, ad, 16, V3)
        for x, y in (HD, HM, HC, HE): T('sten_l', x, y, 0, ZP + 4)
        T('h_c', *HC, ac, ZH, (12, 5, .7), slor=gl * 34 / 24); T('h_d', HE[0] + dx * .6, HE[1] + dy * .6, ae if s > .99 else 40 * t, ZH, (12, 5, .7), slor=gl * 34 / 16)
        if vk < 1: z = ZH + 6 + 520 * vk ** 2; T('h_dig', HD[0] + dx - 60 * vk, HD[1] + dy - 120 * vk, (ad if s > .99 else ad - 34 * (1 - s)) + 40 * vk, z, (14 + 300 * vk, 6 + 40 * vk, .72 * (1 - .6 * vk)), slor=gl * 34 / 44, al=1 - d_(vk, .55, .95), blur=16 * vk); T('navskrue', HD[0] + dx - 60 * vk, HD[1] + dy - 120 * vk, ad, z + 9, (4, 2, .6), al=1 - d_(vk, .5, .9), blur=16 * vk); T('p_dig', HD[0] + dx - 60 * vk, HD[1] + dy - 120 * vk - 60, 0, z + 14, (9, 3, .6), al=1 - d_(vk, .5, .9), blur=16 * vk, sx=.86, sy=.86)
        T('h_mig', *HM, am, ZH + 3, (14, 6, .72), slor=gl); T('navskrue', *HM, am, ZH + 12, (4, 2, .6)); T('p_mig', HM[0], HM[1] - 48, 0, ZH + 16, (9, 3, .6), sx=.80, sy=.80)
        T('stor_b', 268, -238, -28, ZB - 6, (24, 9, .75)); T('s_stor', 176, -190, 30, ZB + 2, (5, 2, .6)); T('s_stor', 360, -290, 80, ZB + 2, (5, 2, .6)); T('sten_s', 222, -170, 0, ZB)
        # tandstumpen, der knækker af på KAMP, og gnisterne
        if 44.69 < t < 45.9:
            b = t - 44.69; cx, cy = HD[0] + 118 * math.cos(V1), HD[1] + 118 * math.sin(V1); rg = np.random.default_rng(3)
            for i in range(26): v = rg.uniform(-2.7, -.4); f = rg.uniform(60, 330); g = b * f * (1 - .35 * b); a = 1 - d_(b, .12 + .5 * rg.random(), .35 + .75 * rg.random()); T('s_lille', cx + g * math.cos(v), cy + g * math.sin(v) + 90 * b * b, 0, ZH + 20 + 120 * b * rg.random(), sx=.10 + .10 * rg.random(), sy=.10 + .1 * rg.random(), farve=(60, 24, 5), al=a, em=0) if a > 0 else None
            T('h_g', cx + 95 * b, cy - 170 * b + 260 * b * b, 900 * b, ZH + 40 + 260 * b, (40, 10, .5), sx=.20, sy=.32, farve=(1.6, .9, .55), blur=5 * b, al=1 - d_(b, .7, 1.1))
        # gangreserven
        T('reserve', *RS, 0, ZB, (26, 10, .8)); nv = vej(t, 74, (37.0, 40, 1.0, 'l'), (38.30, -78, .24, 'i'), (38.54, -73, .5, 'f')); T('reservenaal', *RS, nv, ZB + 12, (12, 3, .65)); T('s_lille', *RS, 20, ZB + 18, (4, 2, .5))
        for x, y in ((-104, -22), (104, -22)): T('s_lille', RS[0] + x, RS[1] + y + 60, x, ZB + 3, (4, 2, .5))
        # klokken og hammeren
        r = max(0, t - 35.32); ri = 0.; ham = -30. - 26 * blod(d_(t, 34.55, 35.05))
        for j in range(4): a = 35.32 + .2067 * j; ham += 26 * (d_(t, a - .07, a) - (d_(t, a + .02, a + .13) if j < 3 else 0)); ri += (t > a) * math.exp(-3.2 * max(0, t - a))
        jx = 1.6 * min(1.5, ri) * math.sin(t * 190); T('klokke', KL[0] + jx, KL[1], 0, ZH + 6, (22, 8, .75), sx=1.25, sy=1.25); T('s_guld', KL[0] + jx, KL[1], 40, ZH + 34, (5, 2, .6)); T('hammer', KL[0] + 176, KL[1] + 68, ham - 38, ZB, (18, 6, .7), sx=.62, sy=.62)
        # medaljonen med ham: vender på VÆK
        w = blod(d_(t, 33.53, 34.0)); c = math.cos(math.pi * w); n = 'med_for' if c > 0 else 'med_bag'; T(n, *MD, 0, ZB + 10 + 60 * math.sin(math.pi * w), (22 + 60 * math.sin(math.pi * w), 8, .75), sx=max(.03, abs(c)) * 1.08, sy=1.08)
        # tælleren, vi har set i skiven, og pladen HUSK MIG, der bliver slebet væk
        T('taellerbro', *TB, 0, ZB + 2, (26, 10, .8)); tidstal(R, TB[0], TB[1], ZB - 1, minutter(t), 1.02, 190, 72); T('taelramme', *TB, 0, ZB + 5, (8, 3, .7)); T('husk', TB[0], TB[1] - 92, 0, ZB + 8, (6, 3, .6))
        e = d_(t, 30.45, 31.75); px, py = k.pkt(TB[0], TB[1] - 92, ZB + 8); sk = k.sk(ZB + 8); T('huskmig', TB[0], TB[1] - 92, 0, ZB + 8.5, maske=(lambda X, Y_: np.clip((X - px) / (26 * sk) + 5 - e * 10.4 + .5 * np.sin(Y_ * .07), 0, 1)))
        for x in (-104, 104):
            for y in (-118, 56): T('s_lille', TB[0] + x, TB[1] + y + 6, 50 + x + y, ZB + 6, (4, 2, .5))
    # uroen med hjertet
    T('h_f', hx - 118, hy - 96, -q * .22, ZH - 4, (10, 5, .7)); T('h_g', hx - 38, hy - 62, q * .8, ZH + 2, (8, 4, .7)) if not kun_hjerte else None
    T('urobro', hx, hy, -72, ZB + 6, (22, 9, .75)); spiral(R, hx, hy, ZU - 8, 16, 78, 5.6 + .55 * sw, 1.9 * sw + 1); svag = d_(t, 43.95, 44.1) * (1 - d_(t, 47, 47.1)); T('uro', hx, hy, 62 * sw, ZU, (22, 8, .62), slor=min(24, abs(62 * math.pi / P * math.sin(math.pi * t / P)) / 60)); p = puls(t); b = 1 + .075 * p; T('hjerte', hx, hy - 2, 7 * sw, ZT, (17, 7, .72), sx=b, sy=b)
def hjertelampe(R, t, st=1.): x, y = R.k.pkt(HJ[0], HJ[1] + 6, ZT + 26); s = R.k.sk(ZT); return (x, y, 34 * s, (1., .42, .20), st * (.62 + .75 * puls(t)), 62 * s, 0)
# ---------------------------------------------------------------- kameraet
SK = [  # (begynder, varighed, (x, y, skala, drejning, midt y) når det er fremme, og samme sted lige før det næste)
    (0, .01, (0, 0, .93, -2.5, MY), (0, -10, 1.03, 1, MY)),
    (1.27, .36, (0, -215, 1.95, -5, 1190), (0, -220, 2.0, -6, 1190)),             # HØJT: viserne mødes
    (1.96, .55, (0, -50, 1.22, 7, MY), (0, -40, 1.32, 2, MY)),
    (3.74, .42, (-14, -45, 2.16, -12, 1265), (-14, -45, 2.3, -9, 1265)),         # DØ: alt går i stå
    (5.22, .55, (0, 0, .97, 0, MY), (0, 0, 1.0, -4, MY)),                         # BARE VENNER
    (7.18, .42, (0, 262, 2.35, 9, 1150), (0, 258, 2.55, 2, 1150)),                # VERDEN
    (8.48, .5, (0, -20, 1.10, 0, MY), (0, -20, 1.19, 0, MY)),                     # MINE ARM'
    (10.62, .55, (0, -40, 1.3, 14, MY), (0, -30, 1.02, -26, MY)),                 # TILBAGE
    (12.72, .34, (0, -150, 1.9, 4, 1200), (0, -155, 2.0, 1, 1200)),               # BARE KU'
    (13.80, .45, (-62, -92, 2.0, -10, 1180), (0, -112, 2.15, 3, 1180)),           # HØJT igen: vi følger DIG
    (15.56, .85, (4, 112, 1.95, 7, 1130), (0, 118, 2.1, -3, 1130)),               # DØR: vi falder med
    (16.98, .5, (0, -30, 1.12, -7, MY), (0, -30, 1.2, 5, MY)),                    # SAMMEN MED ANDRE
    (18.6, .4, (0, 0, 1.0, 0, MY), (0, 0, 1.0, 0, MY)),                           # TO BEDRE STEDER (delt skærm)
    (20.72, .4, (0, -170, 1.5, -8, 1230), (0, -170, 1.62, -6, 1230)),             # HR. OG FRU
    (21.45, .12, (0, -110, 1.34, 7, MY), (-24, -20, 1.2, 1, MY)),                 # HOV
    (22.88, .4, (-175, 135, 2.15, -12, 1130), (-170, 130, 2.35, -7, 1130)),       # MENNESKER: fingeraftrykket
    (23.86, .5, (0, -40, 1.14, 9, MY), (0, -30, 1.22, -4, MY)),                   # LIGEGLADE
    (25.18, .42, (0, 262, 2.25, -10, 1150), (0, 258, 2.5, -3, 1150)),             # HJEM
    (26.6, .5, (HJ[0] - 34, HJ[1] - 12, 1.58, 7, 1290), (HJ[0] - 14, HJ[1] - 4, 1.74, 1, 1290)),       # HJERTE
    (27.95, .01, (HJ[0] - 14, HJ[1] - 4, 1.74, 1, 1290), (HJ[0] - 14, HJ[1] - 4, 1.74, 1, 1290)),
    (49.0, .01, (0, 0, .98, 2, MY), (0, 0, 1.03, -1, MY)),                        # morgen
    (50.42, .6, (-175, 135, 2.0, 9, 1130), (-170, 130, 2.3, 4, 1130)),            # VAR DU NOGENSINDE HER
    (52.62, .6, (0, 0, .99, 2, MY), (0, 0, 1.02, 0, MY)),
    (SLUT, .98, (0, 0, .93, -2.5, MY), (0, 0, .93, -2.5, MY))]
def paa_skiven(t):
    i = max(j for j in range(len(SK)) if SK[j][0] <= max(0, t))
    def p(j, t): a, d, u, w = SK[j]; e = kl((t - a) / max(.3, (SK[j + 1][0] if j + 1 < len(SK) else a + 1) - a)); return [math.exp(mix(math.log(q), math.log(z), e)) if n == 2 else mix(q, z, e) for n, (q, z) in enumerate(zip(u, w))]
    if i == 0: return p(0, t)
    e = blod(d_(t, SK[i][0], SK[i][0] + SK[i][1])); a, b = p(i - 1, min(t, SK[i][0])), p(i, t); return [math.exp(mix(math.log(q), math.log(z), e)) if n == 2 else mix(q, z, e) for n, (q, z) in enumerate(zip(a, b))]
def delt(t): return blod(d_(t, 18.98, 19.46)) * (1 - blod(d_(t, 20.52, 20.86)))          # hvor meget skærmen er delt i to
def kam(t, side=0):
    sx, sy = ryst(t); b = bank(t); x, y, s, rot, my = paa_skiven(t); hc = F / (s * (1 + .006 * b)); mx = 540.
    if side: q = delt(t); e = kl((t - 19.4) / 1.2); x, y, hc, rot, mx, my = mix(x, -112 if side < 0 else 236, q), mix(y, 112 if side < 0 else 214, q), F / math.exp(mix(math.log(F / hc), math.log(2.0 + .15 * e), q)), mix(rot, 7 * side, q), mix(mx, 540 + 270 * side, q), mix(my, 1130, q)
    if t > 27.7:
        # ned gennem hullet, rundt i værket og op igen
        Q = [(27.95, HJ[0], HJ[1], None, 0, 1290), (28.95, HJ[0], HJ[1] + 4, 3.55, 5, 1170), (29.55, HJ[0], HJ[1] + 4, 3.9, 3, 1170), (30.05, TB[0], TB[1] - 26, 3.7, -2, 1205), (31.8, TB[0], TB[1] - 18, 3.85, -1, 1205), (32.45, TB[0], TB[1] - 4, 4.1, 0, 1262), (33.05, TB[0] - 4, TB[1], 4.2, 1, 1262), (33.34, MD[0], MD[1] + 4, 3.9, -5, 1090), (34.45, MD[0], MD[1] + 6, 4.1, -2, 1090), (35.0, KL[0] + 38, KL[1] + 6, 3.3, 68, 1130), (36.5, KL[0] + 34, KL[1] + 6, 3.5, 74, 1130), (37.15, RS[0] + 4, RS[1] - 62, 3.7, -3, 1120), (39.35, RS[0] + 2, RS[1] - 60, 3.95, -1, 1120), (40.15, HM[0] - 92, HM[1] - 22, 2.55, 5, 1160), (41.3, HM[0] - 96, HM[1] - 26, 2.75, 2, 1160), (42.4, HM[0] - 94, HM[1] - 40, 2.2, -4, 1160), (43.5, HM[0] - 86, HM[1] - 30, 3.2, 3, 1230), (44.65, HM[0] - 78, HM[1] - 30, 3.75, -4, 1330), (46.2, HM[0] - 82, HM[1] - 28, 3.55, -7, 1330), (47.2, HD[0] + 6, HD[1] + 2, 3.5, -2, 1290), (47.95, HD[0] + 6, HD[1] + 2, 3.6, 0, 1290), (48.42, HJ[0], HJ[1], 3.5, 0, 1190), (49.35, 0, 0, None, 2, MY)]
        q = [list(u) for u in Q]; q[0][3] = F / (hc + 345); q[-1][3] = F / (F / .98 + 345)
        if t < Q[-1][0]:
            i = max(0, max([j for j in range(len(q)) if q[j][0] <= t], default=0)); u, w = q[i], q[min(i + 1, len(q) - 1)]
            if t >= Q[0][0]:
                e = blod((t - u[0]) / (w[0] - u[0]));
                if i == 0: x0, y0, r0 = x, y, rot; ex = ud(kl((t - u[0]) / .55)); x, y = mix(x0, w[1], ex), mix(y0, w[2], ex); e = kl((t - u[0]) / (w[0] - u[0])) ** 1.5; e = e * e * (3 - 2 * e); sv = math.exp(mix(math.log(u[3]), math.log(w[3]), e)); rot = mix(r0, w[4], e); my = mix(u[5], w[5], e)
                elif i == len(q) - 2: x, y = mix(u[1], w[1], blod(kl((e - .35) / .65))), mix(u[2], w[2], blod(kl((e - .35) / .65))); sv = math.exp(mix(math.log(u[3]), math.log(w[3]), e)); rot = mix(u[4], w[4], e); my = mix(u[5], w[5], e)
                else: x, y = mix(u[1], w[1], e), mix(u[2], w[2], e); sv = math.exp(mix(math.log(u[3]), math.log(w[3]), e)); rot = mix(u[4], w[4], e); my = mix(u[5], w[5], e)
                hc = F / (sv * (1 + .008 * b)) - 345
    return Kam(x, y, hc, rot, (mx + sx, my + sy))
def fart(t, side=0):
    """kameraets fart på skærmen i pixels pr. billede (til sløret)"""
    a, b = kam(t - .5 / FPS, side), kam(t + .5 / FPS, side); z = ZH if 28.6 < t < 48.4 else 0; k = kam(t, side); p, q = a.pkt(k.x, k.y, z), b.pkt(k.x, k.y, z); return q[0] - p[0], q[1] - p[1], a.sk(z) / b.sk(z)
def sloer(L, t, side=0):
    """bevægelsessløring fra kameraet: streg i kørselsretningen eller zoom"""
    vx, vy, z = fart(t, side); v = math.hypot(vx, vy) * .55
    if v > 5:
        n = int(min(90, v)) | 1; K = np.zeros((n, n), f32); c = n // 2; a = math.atan2(vy, vx); cv2.line(K, (int(round(c - c * math.cos(a))), int(round(c - c * math.sin(a)))), (int(round(c + c * math.cos(a))), int(round(c + c * math.sin(a)))), 1., 1, cv2.LINE_AA); K /= K.sum(); L = cv2.filter2D(L, -1, K, borderType=cv2.BORDER_REFLECT)
    g = abs(math.log(z)) * .6
    if g > .012:
        my = kam(t).midt[1]; m = 5
        for d in (g / 2, g / 2 / m): S = sum(cv2.warpAffine(L, f32([[u, 0, 540 * (1 - u)], [0, u, my * (1 - u)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) for u in [1 + d * (2 * (i + .5) / m - 1) for i in range(m)]) / m; L = S
    return L
# ---------------------------------------------------------------- billedet
@functools.lru_cache(1)
def _top(): y = np.linspace(0, 1, H)[:, None]; return (1 - .62 * (1 - np.clip((y - .20) / .20, 0, 1) ** 1.3 * (3 - 2 * np.clip((y - .20) / .20, 0, 1) ** 1.3 * 1.)))[..., None].astype(f32)
def scene(t):
    q = delt(t)
    if q < .004: return halvdel(t)
    A, B_ = halvdel(t, -1), halvdel(t, 1); xx, yy = Y.gitter(); d = xx - 540 + (yy - 1000) * .085; m = np.clip(d + .5, 0, 1)[..., None]; L = A * (1 - m) + B_ * m; w = 7 * q; g = np.clip(w - np.abs(d) + .5, 0, 1)[..., None]
    L = L * (1 - .75 * q * np.exp(-(np.abs(d) / 20) ** 1.5))[..., None]; return L * (1 - g) + g * f32((1., .66, .28)) * (.35 + 1.5 * np.exp(-((d + 2) / 3.) ** 2) * (.6 + .4 * np.sin(yy * .006 + t * 5)))[..., None]          # guldkanten mellem de to steder
def halvdel(t, side=0):
    k = kam(t, side); R = Ramme(k); inde = 28.72 < t < 48.62; m = morgen(t); La = lamper(t); LAMPE[0] = (La[0][0], La[0][1], 1500.)
    if not inde:
        R.bund(*[_bord()]) ; sdl = vej(t, 1, (20.62, 0, .30, 'u'), (23.75, 1, .5, 'i'))
        if sdl < .999: R.tegn('seddel', -40 + 700 * sdl, 318 + 40 * sdl, -5 + 14 * sdl, 70, (60, 14, .5))
        al = 1.
        if 27.9 < t < 49: al = blod(d_(k.hc, 95, 330))
        skiven(R, t, al, 0 if al > .99 else 10 * (1 - al) + 2)
        if sdl < .999: s_ = 1; R.tegn('seddel', -30 + 760 * sdl, 300 + 40 * sdl, -4 + 14 * sdl, 66, (60, 14, .6))
    else: R.lampe = (LAMPE[0][0] + 200, 200., 1100.); vaerk(R, t)
    lp = list(La); aa = aaben(t)
    if inde:
        mm = m; lp = [(700 + 60 * math.sin(6 * O * t), 520, 760, tuple(mix(a, b, mm) for a, b in zip(VARM, DAG)), 1.25 * mix(1, 1.5, mm), 900, 1), (80, 1500, 620, KOLD, .5, 700, 0), (330, 940, 520, VARM, .42 * (1 - .7 * mm), 620, 0)]
        if 43.9 < t < 48: lp[0] = (*lp[0][:4], lp[0][4] * (1 - .35 * blod(d_(t, 43.9, 44.7))), *lp[0][5:])
        q = 44.69
        if q < t < q + 1: v = V1; gx, gy = k.pkt(HD[0] + 118 * math.cos(v), HD[1] + 118 * math.sin(v), ZH + 30); lp.append((gx, gy, 90, (1., .55, .2), 5 * math.exp(-7 * (t - q)), 260, 0))
    if aa > .01 or inde: lp.append(hjertelampe(R, t, kl(aa) if not inde else 1.))
    L = R.lys(lp, himlen(t), .10 * math.sin(3 * O * t) + .0012 * (k.x), .06 * math.cos(2 * O * t) + .0012 * k.y, mix(f32((.030, .040, .075)), f32((.13, .15, .19)), m))
    if not inde: L = glasset(L, R, t)
    if aa > .01 and not inde:          # lyset fra hjertet vælter ud af hullet
        x, y = k.pkt(*HJ, 0); s = k.sk(0); xx, yy = Y.gitter(); r = np.hypot(xx - x, yy - y) / s; L = L + (np.exp(-(r / 90) ** 1.4) * .16 * kl(aa) * (1 + .7 * puls(t)))[..., None] * f32((1., .40, .16))
    fok = 2. if not inde else ZH + 10 if 39.5 < t < 48 else ZB if 29.7 < t < 39.5 else ZT; L = dybde(L, R.Z, fok, .010 * k.sk(0) if not inde else .040 * k.sk(fok) / 4 * 1.0, 12.); L = sloer(L, t, side)
    return L
def billede(n, ren=False):
    t = n / FPS; L = scene(t); m = morgen(t); L = L * (_top() if not ren else 1.)
    I = Y.fremkald(L, t, eks=1.12, gloed=.10, graense=.9, vig=.80, korn=.034, tone=((.004, .008, .022), (.012, .002, -.012)) if m < .5 else ((.004, .010, .022), (-.006, .0, .010)), maet=.80); I = I.astype(f32)
    if not ren: I = tekster(I, t); I = note(I, t); I = slutkort(I, t); I = Y.vandmaerke(I)
    return (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'stil':
        for n in a[3:]: cv2.imwrite(f'{a[2]}/{int(n):04d}.png', cv2.resize(billede(int(n)), (270, 480), interpolation=cv2.INTER_AREA))
    elif a[1] == 'stor': cv2.imwrite(a[2], billede(int(a[3]), 'ren' in a))
    elif a[1] == 'del':
        x, y, f = int(a[2]), int(a[3]), a[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-threads', '1', f], stdin=subprocess.PIPE)
        for n in range(x, y): p.stdin.write(billede(n).tobytes())
        p.stdin.close(); p.wait()

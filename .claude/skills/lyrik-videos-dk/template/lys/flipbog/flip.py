"""FLIPBOGEN: rigtig film og rigtige fotos tegnet om med blyant, side for side, og huller i papiret, som lyset kommer ind igennem.

    D = moerke(graa, lo, hi, g)                 et graat billede -> hvor moerkt der skal tegnes (0-1)
    ink = blyant(D, p)                          ny tegning for hver side p: skravering i tre lag, konturer og papirets korn
    Side(D, hul, rk, ...)                       siden: papir, blyant, tekst og hul. Giver (A, B): koldt lys og varmt lys hver for sig
    blad(L0, L1, k, vinkel)                     siden bliver vendt om en rulle (k 0-1)
Alt er lineaert lys. lys.fremkald laver billedet til sidst."""
import os, sys, math, functools, numpy as np, cv2, skia
LYS = os.environ.get('LYS_KODE', os.path.dirname(os.path.dirname(os.path.realpath(__file__)))); sys.path.insert(0, LYS)
from lys import W, H, f32, kl, d_, blod, ud, ind, mix, stoej, bloed, gitter, fremkald, vandmaerke, maerkat, gem, lin, _tf, _rgba
def d_(t, a, b): return np.clip((t - a) / (b - a), 0, 1) if isinstance(t, np.ndarray) else (min(1., max(0., (t - a) / (b - a))) if b != a else float(t >= a))
ROD = os.environ.get('LYS_ROD', os.getcwd())
S16 = .096775; NP = 576; NF = 1672; FPS = 30
side = lambda f: int(f * NP // NF)
ptid = lambda p: p * S16
KOLD = f32((.300, .365, .455)); VARM = f32((1.0, .50, .15)); KERNE = f32((1.0, .74, .36)); GRAFIT = f32((.020, .024, .034))
rnd = lambda p, s=0: np.random.default_rng((int(p) % NP) * 7919 + s * 104729 + 11)
# ------------------------------------------------------------------ skravering
@functools.lru_cache(8)
def _skrav(i):
    """streger i een retning som jaevnt fordelt stoej (0-1), 1500 x 2400"""
    vink, lang, tyk, seed = ((-38, 74, 1.05, 1), (-63, 58, 1.0, 2), (-14, 64, 1.2, 3), (-38, 130, 2.2, 4))[i]
    r = np.random.default_rng(seed); n = 3000; q = r.standard_normal((n, n)).astype(f32); q = cv2.GaussianBlur(q, (0, 0), tyk); q = cv2.blur(q, (lang, 1)); q = cv2.blur(q, (lang // 2, 1)); q += .35 * cv2.blur(cv2.GaussianBlur(r.standard_normal((n, n)).astype(f32), (0, 0), 3), (lang * 2, 1)) * 2
    x, y = gitter(n, n); b = 26 * np.sin(x / 260 + 2 * np.sin(y / 400)); q = cv2.remap(q, x, y + b, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)          # haandens bue
    M = cv2.getRotationMatrix2D((n / 2, n / 2), -vink, 1); M[:, 2] -= ((n - 1500) / 2, (n - 2400) / 2); q = cv2.warpAffine(q, M, (1500, 2400), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    q = (q - q.mean()) / q.std(); return np.clip(.5 + .5 * np.tanh(q * .80), 0, 1).astype(f32)
def skrav(i, p, w=W, h=H): a, b = rnd(p, 20 + i).integers(0, 400, 2); return _skrav(i)[b:b + h, a:a + w]
@functools.lru_cache(2)
def _tand():
    """papirets korn, som blyanten fanger"""
    r = np.random.default_rng(9); q = cv2.GaussianBlur(r.standard_normal((H + 200, W + 200)).astype(f32), (0, 0), 1.0); q += .8 * cv2.GaussianBlur(r.standard_normal((H + 200, W + 200)).astype(f32), (0, 0), 2.1) * 2; return np.clip(.5 + q / q.std() * .26, 0, 1)
@functools.lru_cache(2)
def _papir():
    """rigtigt papir: farve og relief fra ambientCG Paper001 (CC0)"""
    f = f'{ROD}/hent/t/Paper001_nor.jpg'; F = .955 + .045 * stoej(W, H, 420, 5, 3) + .02 * (stoej(W, H, 7, 6, 2) - .5)
    if os.path.exists(f):
        n = cv2.resize(cv2.imread(f), (1300, 1300), interpolation=cv2.INTER_AREA).astype(f32)[..., ::-1] / 127.5 - 1; n = np.tile(n, (2, 1, 1))[:H, :W]; F = F * (1 + .55 * (-n[..., 0] * .7 + n[..., 1] * .7))
    return F.astype(f32)
def boelg(I, p, st=3., seed=0, stor=150):
    """haanden ryster: billedet forskydes lidt paa hver side"""
    r = rnd(p, 40 + seed); hh, ww = H // stor + 3, W // stor + 3; a, b = (cv2.resize(r.uniform(-1, 1, (hh, ww)).astype(f32), (W, H), interpolation=cv2.INTER_CUBIC) for _ in (0, 1)); x, y = gitter(); return cv2.remap(I, x - .5 + a * st, y - .5 + b * st, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def moerke(g, lo=.05, hi=.85, gam=1.): return np.clip((hi - g) / (hi - lo), 0, 1) ** gam
s_ = lambda x: 1 / (1 + np.exp(-np.clip(x, -30, 30)))
def kontur(g, s=1.7, k=9., gr=.10):
    """tuschede konturer: den moerke side af hver kant"""
    a = cv2.GaussianBlur(g, (0, 0), s); b = cv2.GaussianBlur(g, (0, 0), s * 2.4); return np.clip((b - a) * k - gr, 0, 1)
def blyant(D, p, g=None, kant=1., styrke=1., tegn=1., km=None):
    """D = moerke 0-1. tegn 0-1: hvor meget af tegningen der er naaet at blive tegnet (konturer foerst, saa lyse lag, saa de moerke)"""
    D = boelg(D, p, 2.2, 0); D = D * np.clip((D - .05) / .13, 0, 1)          # helt lyst papir faar ingen streger: ro
    N1, N2, N3, N4 = (skrav(i, p) for i in (0, 1, 2, 3))
    q1, q2, q3 = (d_(tegn, a, b) for a, b in ((.25, .6), (.5, .85), (.65, 1.)))
    a1 = s_((D * 1.32 - N1 * .92 - .10) * 9) * q1; a2 = s_(((D - .26) * 1.55 - N2 * .95) * 8) * q2; a3 = s_(((D - .50) * 1.9 - N3 * .85) * 7) * q3; a4 = np.clip((D - .74) * 3.2, 0, 1) * (.72 + .28 * N4) * q3
    T = (1 - .46 * a1) * (1 - .50 * a2) * (1 - .52 * a3) * (1 - .72 * a4)
    if kant and g is not None:
        K = kontur(boelg(g, p, 2.6, 1)); K2 = kontur(boelg(g, p, 4.5, 2), 2.3, 7., .12); r = d_(tegn, 0, .45) * (1 if km is None else km); K = np.clip(K * 1.5, 0, 1) * (.62 + .38 * N4) * r; T = T * (1 - .85 * kant * K) * (1 - .40 * kant * np.clip(K2 * 1.3, 0, 1) * r)
    ink = (1 - T) * (.60 + .40 * s_((_tand()[:H, :W] - .5 + (1 - T) * .75 - .18) * 9)); return np.clip(ink * styrke, 0, .97)
# ------------------------------------------------------------------ huller
HW, HH = W // 2, H // 2
def sdf(m):
    """maske i halv stoerrelse (0/1) -> afstand til kanten i px (minus indenfor)"""
    m = (m > .5).astype(np.uint8)
    if not m.any(): return np.full(m.shape, 900., f32)
    if m.all(): return np.full(m.shape, -900., f32)
    return cv2.distanceTransform(1 - m, cv2.DIST_L2, 3) - cv2.distanceTransform(m, cv2.DIST_L2, 3)
@functools.lru_cache(2)
def _hg(): y, x = np.mgrid[0:HH, 0:HW].astype(f32); return x * 2 + 1, y * 2 + 1
def rund(x, y, r): X, Y = _hg(); return (np.hypot(X - x, Y - y) - r) / 2
def tegn(fn, w=HW, h=HH, sk=.5):
    """skia-tegning som maske (0-1)"""
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); c.scale(sk, sk); fn(c); return S.toarray()[..., 3].astype(f32) / 255
def P(tyk=0, a=1., cap=True):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, a))
    if tyk: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(tyk); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap)
    return p
def sti(pts, luk=False):
    s = skia.Path(); s.moveTo(*map(float, pts[0])); [s.lineTo(*map(float, q)) for q in pts[1:]]
    if luk: s.close()
    return s
def hjerte(x, y, s):
    a = np.linspace(0, 2 * np.pi, 60, endpoint=False); return sti(np.stack([x + s * 16 * np.sin(a) ** 3 / 16, y - s * (13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)) / 16], 1), True)
flet = lambda a, b, k: a if k <= 0 else b if k >= 1 else a * (1 - k) + b * k
smin = np.minimum
def ryst(s, p, st=1.4):
    r = rnd(p, 70); return s + cv2.resize(r.uniform(-1, 1, (26, 15)).astype(f32), (HW, HH), interpolation=cv2.INTER_CUBIC) * st
# ------------------------------------------------------------------ tekst
KAP = .885
bredde = lambda s, st: skia.Font(_tf('anton'), st).measureText(s)
class Rk:
    """en raekke: [(ord, tid)] paa grundlinjen y. slags 'b' = blyant, 'h' = hul med lys. til = tid, hvor den er vaek"""
    def __init__(s, ord_, y, st, til=1e9, slags='b', x=536, max=920, mel=.23, vend=False):
        b = lambda q: sum(bredde(o, q) for o, _ in ord_) + q * mel * (len(ord_) - 1); s.ord, s.y, s.til, s.slags, s.x, s.vend = ord_, y, til, slags, x, vend; s.st = min(st, st * max / b(st)); s.b = b(s.st); s.mel = s.st * mel
@functools.lru_cache(256)
def _ord(o, st, x, y, fv=0):
    f = skia.Font(_tf('anton'), st); f.setSubpixel(True); return tegn(lambda c: c.drawString(o, x, y, f, P()), W, H, 1.).astype(np.float16)
def tekstlag(rk, t):
    """(blyantsbogstaver 0-1, hul-bogstaver 0-1). Ordet staar der helt paa den side, det bliver sunget paa, og som svag kladde een side foer"""
    b = h = None; rk = [q for q in rk or () if t + S16 <= q.til + .012]          # en raekke forsvinder paa den side, hvor den naeste begynder
    fremme = [(q.y - KAP * q.st, q.y, q) for q in rk if any(t + S16 > t0 + .012 for _, t0 in q.ord)]
    for q in rk:
        x = q.x - q.b / 2; ledig = not any(r is not q and lo < q.y + 8 and hi > q.y - KAP * q.st - 8 for lo, hi, r in fremme)          # kladden maa ikke ligge oven i et ord
        for o, t0 in q.ord:
            br = bredde(o, q.st); k = 1. if t + S16 > t0 + .012 else .22 if t + 2 * S16 > t0 + .012 and q.slags == 'b' and ledig else 0.
            if k:
                a = _ord(o, round(q.st, 2), round(x, 2), round(q.y, 2)).astype(f32)
                if q.vend: a = a[::-1, ::-1]
                if q.slags == 'b': b = a * k if b is None else np.maximum(b, a * k)
                else: h = a if h is None else np.maximum(h, a)
            x += br + q.mel
    return b, h
# ------------------------------------------------------------------ siden
@functools.lru_cache(1)
def _amb():
    """koldt morgenlys fra venstre, skygge i ryggen og siderne nedenunder i kanten"""
    x, y = gitter(); g = 1.06 - .26 * (x / W) - .16 * np.abs(y / H - .36); g *= 1 - .42 * np.exp(-x / 34.) - .16 * np.exp(-x / 130.); return g.astype(f32)[..., None]
def stak_kant(A, p):
    """de andre sider ses som tynde lag i hoejre kant"""
    r = rnd(p, 90); x0 = W - 17; n = 17; s = np.repeat(r.uniform(.45, 1., n // 2 + 1), 2)[:n].astype(f32); s[0] *= .35; s[1] *= .7; w = cv2.resize(r.uniform(.8, 1.1, (40, 1)).astype(f32), (1, H), interpolation=cv2.INTER_CUBIC); A[:, x0:] = (KOLD * .62)[None, None] * s[None, :, None] * w[..., None]; A[:, x0 - 6:x0] *= np.linspace(1, .72, 6)[None, :, None]; return A
@functools.lru_cache(1)
def _vmro(): y, x = np.mgrid[0:120, 0:420].astype(f32); return .68 * np.clip((1 - np.maximum(np.abs(x - 210) / 210, 0) ** 2.4) * (1 - (np.abs(y - 60) / 60) ** 2.4) * 1.5, 0, 1)
def Side(p, D=None, g=None, hul=None, rk=None, t=None, kant=1., tegn_=1., amb=1., lys=1., ro=.80, ink=None, kerne=1., spred=1., hultone=None, ryst_=1.4, kant_=True, dyb=None, km=None):
    """giver (A, B): siden i koldt lys og det varme lys, der kommer gennem hullet"""
    t = ptid(p) if t is None else t; b, h = tekstlag(rk, t)
    if ink is None: ink = blyant(D, p, g, kant, tegn=tegn_, km=km) if D is not None else np.zeros((H, W), f32)
    m = b if h is None else h if b is None else np.maximum(b, h)
    if m is not None and ro: ink = ink * (1 - ro * np.clip(bloed(m, 26) * 2.1, 0, 1))
    v = ink[1385:1505, 330:750]; v += (cv2.blur(cv2.blur(v, (91, 61)), (91, 61)) - v) * _vmro()          # gnedet glat bag vandmaerket
    if b is not None: ink = np.maximum(ink, b * (.86 + .12 * skrav(3, p)) * (.93 + .07 * _tand()[:H, :W]))
    a = None
    if hul is not None: a = cv2.resize(np.clip(.5 - ryst(hul, p, ryst_) * 1.3, 0, 1), (W, H), interpolation=cv2.INTER_LINEAR)
    if a is not None and b is not None: a = a * (1 - np.clip(bloed(b, 7) * 2.6 - .1, 0, 1))          # aldrig hul bag et ord
    if h is not None: a = h if a is None else np.maximum(a, h)
    pap = _papir(); F = pap[..., None] * (1 - ink[..., None]) + GRAFIT * ink[..., None]; A = F * KOLD * _amb() * amb
    if kant_: A = stak_kant(A, p)
    B = None
    if a is not None and lys > 0:
        q = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA); n = lambda s: cv2.GaussianBlur(q, (0, 0), s)
        G = (.55 * n(3) + .50 * n(11) + .62 * n(34) + .8 * cv2.resize(cv2.GaussianBlur(cv2.resize(q, (W // 16, H // 16), interpolation=cv2.INTER_AREA), (0, 0), 22), (W // 4, H // 4), interpolation=cv2.INTER_CUBIC)) * spred; G = cv2.resize(G, (W, H), interpolation=cv2.INTER_CUBIC)
        c = np.clip(cv2.resize(n(5), (W, H), interpolation=cv2.INTER_CUBIC), 0, 1); K = (KERNE * (.75 + 1.25 * c[..., None]) + f32((.10, .16, .16)) * (c[..., None] ** 2)) * 1.55 * kerne
        if hultone is not None: K = K * hultone[..., None]
        B = (F * VARM * np.maximum(G, 0)[..., None] * 1.05 * (1 - a[..., None]) + K * a[..., None]) * lys; A = A * (1 - a[..., None])
        if dyb is not None: B = B * (1 - .90 * dyb[..., None])
    elif a is not None: A = A * (1 - a[..., None]) + f32((.006, .007, .010)) * a[..., None]          # et hul uden lys bag
    return A, B
def saml(S, fl=1.): A, B = S; return A if B is None else A + B * fl
# ------------------------------------------------------------------ bladet vender
def blad(L0, L1, k, vinkel=0., R=120., bag=None):
    """L0 bliver loeftet og rullet vaek over L1. vinkel 0 = mod venstre, 90 = opad. k 0-1"""
    if k <= 0: return L0
    if k >= 1: return L1
    a = math.radians(vinkel); nx, ny = math.cos(a), math.sin(a); x, y = gitter(); d = (x - W / 2) * nx + (y - H / 2) * ny; far = abs(W / 2 * nx) + abs(H / 2 * ny); c = far - k * (2 * far + math.pi * R * .5 + 40)
    s = d - c; O = L1 * (1 - .62 * np.exp(-np.clip(s - R, 0, None) / (R * .75)))[..., None]          # skyggen paa den nye side
    th = np.arcsin(np.clip(s / R, 0, 1)); forside = s <= 0; rulle = (s > 0) & (s < R)
    def prov(u, spejl):          # u = laengde langs siden fra folden
        mx = x + (u - s) * nx; my = y + (u - s) * ny; ok = (mx >= 0) & (mx < W) & (my >= 0) & (my < H); I = cv2.remap(L0, mx.astype(f32) - .5, my.astype(f32) - .5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return I, ok
    I, ok = prov(np.where(forside, s, R * th), 0); m = (forside | rulle) & ok; sh = np.where(forside, 1 - .30 * np.exp(np.clip(s, -400, 0) / (R * .5)), .72 + .5 * np.cos(th)); O = np.where(m[..., None], I * sh[..., None], O)
    u2 = np.where(rulle, R * (math.pi - th), math.pi * R - s); I2, ok2 = prov(u2, 1); m2 = (s < R) & ok2; blank = KOLD * .80; B2 = blank * (.55 + .60 * np.where(rulle, np.sin(th) * .35 + .65 * np.sqrt(np.clip(np.cos(th), 0, 1)), 1.))[..., None] + I2 * .13
    kant_ = cv2.GaussianBlur(m2.astype(f32), (0, 0), 16); O = np.where((~m2)[..., None], O * (1 - .55 * kant_ * (s < R))[..., None], B2); return O.astype(f32)
def kamera(L, z=1., x=0., y=0., rot=0., cx=540., cy=960.):
    if abs(z - 1) < 1e-4 and not rot and not x and not y: return L
    M = cv2.getRotationMatrix2D((cx, cy), rot, z); M[:, 2] += (x, y); return cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_LINEAR if z < 1.6 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
# ------------------------------------------------------------------ kilder
@functools.lru_cache(12)
def _cap(n): v = cv2.VideoCapture(f'{ROD}/{n}'); return v, v.get(5), int(v.get(7))
@functools.lru_cache(48)
def ramme(n, i): v, fps, N = _cap(n); v.set(1, int(np.clip(i, 0, N - 2))); ok, I = v.read(); return cv2.cvtColor(I, cv2.COLOR_BGR2GRAY) if ok else np.zeros((1080, 1920), np.uint8)
@functools.lru_cache(40)
def foto(n, gr=True): I = cv2.imread(f'{ROD}/fo/{n}', cv2.IMREAD_GRAYSCALE if gr else cv2.IMREAD_UNCHANGED); return I
def saet(I, sx, sy, z, tx=540, ty=960, rot=0., kant=None, fyld=None, flip=False):
    """laeg billedet, saa kildens punkt (sx, sy) staar i (tx, ty) med z gange stoerrelsen. fyld = tal: tomt papir udenfor. ellers fortsaetter kanten"""
    if flip: I = I[:, ::-1]; sx = I.shape[1] - sx
    if z < .75: k = max(.12, z * 1.3); I = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); sx *= k; sy *= k; z /= k
    M = cv2.getRotationMatrix2D((sx, sy), rot, z); M[:, 2] += (tx - sx, ty - sy); G = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_CUBIC if z > 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT if fyld is not None else cv2.BORDER_REPLICATE, borderValue=fyld if fyld is not None else 0)
    if kant:          # nederst spejles billedet, saa det ikke bliver til lange streger
        yb = int(ty + (I.shape[0] - sy) * z - 2)
        if 0 < yb < H: n = min(H - yb, yb); G[yb:yb + n] = G[yb - n:yb][::-1]
    return np.clip(G.astype(f32) / (255. if I.dtype == np.uint8 else 1.), 0, 1)
def film(n, sek, *a, **k): v, fps, N = _cap(n); return saet(ramme(n, int(sek * fps)), *a, **k)

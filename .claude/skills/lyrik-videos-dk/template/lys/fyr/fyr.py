"""FYRVÆRKERI I MØRKE: gnister med rigtig fysik (fart, luftmodstand, tyngde) over våd asfalt eller vand, og rigtige fotos, som skuddene lyser op.
    k = Kam(x, y, z, hor)                        kameraet: y = højde, z = hvor langt inde, hor = horisontens plads på skærmen. 1 enhed = batteriets bredde
    P = np.vstack([skal(1.2, (0, 7, 14), 4, ROED), form(3., (0, 6, 12), punkter('👎'...), 3)])       alle gnister regnes én gang
    B = Billede(k, t, lys(LYS, t)); B.himmel('nat'); B.gnister(P); B.roeg(...); B.jord('asfalt'); B.ting(plade, x, z, b); B.gnister(P2); B.ud()
Alt regnes i lineært lys. Genskinnet i asfalten er tegnet som rigtige spejlbilleder (y -> -y) i halv størrelse."""
import os, sys
ROD = os.environ['ROD']; SKILL = os.environ.get('SKILL') or os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..'); os.environ.setdefault('LYS_HENT', f'{ROD}/mat'); sys.path[:0] = [f'{SKILL}/template/lys', f'{SKILL}/template/ting']
from lys import *
import json
HV, ROED, GUL, BLAA, CREMEL = (1., .93, .80), (1., .055, .035), (1., .62, .25), (.10, .25, 1.), (1., .80, .55)
C1 = functools.lru_cache(None)
glat = lambda t, a, b: blod(d_(t, a, b))
class Kam:
    def __init__(s, x=0., y=.8, z=-2.3, hor=1180., F=1300., rul=0.): s.x, s.y, s.z, s.hor, s.F, s.rul = x, y, z, hor, F, rul
    def p(s, X, Y, Z): k = s.F / max(.05, Z - s.z); return 540 + (X - s.x) * k, s.hor - (Y - s.y) * k, k
# ------------------------------------------------------------ gnister. søjler: 0 t, 1-3 sted, 4-6 fart, 7 liv, 8 luftmodstand, 9 tyngde, 10 halens længde i s, 11 tykkelse, 12-14 farve i spidsen, 15-17 farve bagud, 18 styrke, 19 blink pr. sekund, 20 falmer
def _tab(n, t0, pos, v, liv, k, g, hale, w, f0, f1, I, blink=0., falm=1.4):
    A = np.zeros((n, 21), f32); A[:, 0] = t0; A[:, 1:4] = pos; A[:, 4:7] = v; A[:, 7] = liv; A[:, 8] = k; A[:, 9] = g; A[:, 10] = hale; A[:, 11] = w; A[:, 12:15] = f0; A[:, 15:18] = f1 if f1 is not None else f0; A[:, 18] = I; A[:, 19] = blink; A[:, 20] = falm; return A
def skal(t0, pos, R, f, f2=None, n=200, k=2.0, g=1.1, liv=1.7, hale=.42, w=.016, I=1.6, slags='kugle', sd=0, blink=0., falm=1.3, kerne=True):
    """en bombe. R = hvor langt stjernerne når ud. slags: kugle | ring | palme | pil (hængende guld)"""
    r = np.random.default_rng(abs(sd + int(t0 * 100))); u = r.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True)
    if slags == 'ring': a = np.linspace(0, 2 * np.pi, n, False); u = np.stack([np.cos(a), np.sin(a) * .92, np.sin(a) * .38], 1)
    if slags == 'palme': m = 13; a = np.repeat(np.linspace(0, 2 * np.pi, m, False) + r.normal(0, .1, m), n // m + 1)[:n]; e = np.repeat(r.uniform(.15, .9, m), n // m + 1)[:n]; u = np.stack([np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)], 1) + r.normal(0, .035, (n, 3))
    fart = r.normal(1, .05 if slags == 'ring' else .10, (n, 1)); T_ = [_tab(n, t0, pos, u * fart * R * k, liv * r.uniform(.75, 1.1, n), k, g, hale, w, f, f2, I * r.uniform(.6, 1.3, n), blink, falm)]
    if kerne: m = n // 3; u = r.normal(size=(m, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True); T_.append(_tab(m, t0, pos, u * R * .42 * k * r.uniform(.6, 1.1, (m, 1)), liv * .55, k, g, hale * .7, w * .8, HV, f, I * .9, 0, falm)); T_.append(_tab(1, t0, pos, 0, .22, 1, 0, .02, w * 9, HV, HV, 16, 0, 1.2))
    return np.vstack(T_)
def form(t0, pos, P, R, f, f2=None, k=6., g=.10, liv=1.7, hale=.07, w=.024, I=2.9, sd=0, blink=0., skaelv=.011, falm=.55, dyb=0.):
    """en mønsterbombe: stjernerne flyver ud og danner figuren P (n x 2, y opad, -1 til 1). Den kan læses 0,2 s efter t0"""
    r = np.random.default_rng(abs(sd + int(t0 * 100))); n = len(P); v = np.zeros((n, 3)); v[:, :2] = P * R * k * (1 + r.normal(0, skaelv, (n, 1))) + r.normal(0, skaelv * R * k * .5, (n, 2)); v[:, 2] = r.normal(0, dyb, n)
    return np.vstack([_tab(n, t0, pos, v, liv * r.uniform(.85, 1.1, n), k, g, hale, w, f, f2, I * r.uniform(.75, 1.25, n), blink, falm), _tab(1, t0, pos, 0, .20, 1, 0, .02, w * 6, HV, HV, 14, 0, 1.2)])
def spor(t0, t1, bane, f, f2=None, n=None, w=.020, I=2.2, liv=.55, spred=.35, g=1.6, sd=0, hoved=9., glimt=True):
    """en komet, der følger bane(tid) -> (x, y, z), med en hale af gnister, der falder. t0-t1 = mens den brænder"""
    r = np.random.default_rng(abs(sd + int(t0 * 100))); n = n or int((t1 - t0) * 620); te = np.linspace(t0, t1, n); p = np.array([bane(q) for q in te]); T_ = [_tab(n, te, p, r.normal(0, spred * .25, (n, 3)), .16, 2, 0, .02, w * 1.15, HV, f, I * .75, 0, 1.)]
    if glimt: T_.append(_tab(n, te, p, r.normal(0, spred, (n, 3)), liv * r.uniform(.3, 1.25, n), 2.2, g, .05, w * .55, f, f2 or f, I * .8 * r.uniform(.4, 1.6, n), 0, 1.5))
    m = max(2, int((t1 - t0) * 120)); te = np.linspace(t0, t1, m); T_.append(_tab(m, te, np.array([bane(q) for q in te]), 0, .034, 1, 0, .02, w * 2.6, HV, HV, hoved * .55, 0, .2)); return np.vstack(T_)
def spring(t0, t1, pos, ret, spred, fart, f, f2=None, pr=420, liv=.6, k=1.2, g=5., w=.009, I=1.7, hale=.035, sd=0, bane=None):
    """springvand af gnister: lunte, svejsning, vinkelsliber. ret = retning (x, y, z), pr = gnister i sekundet"""
    r = np.random.default_rng(abs(sd + int(t0 * 100))); n = max(1, int((t1 - t0) * pr)); te = np.sort(r.uniform(t0, t1, n)); d = np.array(ret, float); v = (d[None] + r.normal(0, spred, (n, 3))) * fart * r.uniform(.35, 1.15, (n, 1)); p = np.array([bane(q) for q in te]) if bane else np.array(pos, float)
    return _tab(n, te, p, v, liv * r.uniform(.3, 1.2, n), k, g, hale, w, HV, f2 or f, I * r.uniform(.4, 1.4, n), 0, 1.1)
@nb.njit(fastmath=True, cache=True)
def _gnist(B, P, t, cx, cy, cz, hor, F, mx, sg, q):
    H_, W_ = B.shape[0], B.shape[1]
    for i in range(P.shape[0]):
        a = t - P[i, 0]; liv = P[i, 7]; hl = P[i, 10]
        if a <= 0 or a > liv + hl: continue
        a1 = min(a, liv); a0 = max(0., a - hl)
        if a0 >= a1: continue
        k = P[i, 8]; g = P[i, 9]
        if P[i, 19] > 0:
            h = math.sin((i * 12.9898 + math.floor(t * P[i, 19]) * 78.233)) * 43758.5453; h -= math.floor(h)
            if h > .55: continue
        X = np.empty(2); Y = np.empty(2); S = 0.
        for j in range(2):
            e = a0 if j == 0 else a1; ex = 1 - math.exp(-k * e); d = P[i, 3] + P[i, 6] * ex / k - cz
            if d < .15: d = .15
            s = F / d; X[j] = mx + (P[i, 1] + P[i, 4] * ex / k - cx) * s; Y[j] = hor - (sg * (P[i, 2] + (P[i, 5] + g / k) * ex / k - g * e / k) - cy) * s; S = s
        ln = math.hypot(X[1] - X[0], Y[1] - Y[0])
        if max(X[0], X[1]) < -40 or min(X[0], X[1]) > W_ + 40 or max(Y[0], Y[1]) < -40 or min(Y[0], Y[1]) > H_ + 40: continue
        n = int(min(420., ln * 1.15 + 1)) + 1; st = max(ln / n, 1. / n); r = min(11. * q * 4, max(.72, P[i, 11] * S)); lav = min(1., P[i, 11] * S / .72 + .25); m = int(2.3 * r) + 1
        for j in range(n):
            u = (j + .5) / n; e = a0 + (a1 - a0) * u; ex = 1 - math.exp(-k * e); d = max(.15, P[i, 3] + P[i, 6] * ex / k - cz); s = F / d; x = mx + (P[i, 1] + P[i, 4] * ex / k - cx) * s; wy = P[i, 2] + (P[i, 5] + g / k) * ex / k - g * e / k
            if wy < 0: continue
            y = hor - (sg * wy - cy) * s; f = max(0., 1 - e / liv) ** P[i, 20] * P[i, 18] * st * lav * (.16 + .84 * u ** 1.5); z = u * u * max(0., 1 - 1.15 * e / liv); c0 = f * (P[i, 12] * z + P[i, 15] * (1 - z)); c1 = f * (P[i, 13] * z + P[i, 16] * (1 - z)); c2 = f * (P[i, 14] * z + P[i, 17] * (1 - z)); ix = int(math.floor(x)); iy = int(math.floor(y)); no = 1 / (2.507 * r)
            for yy in range(max(0, iy - m + 1), min(H_, iy + m + 1)):
                gy = (yy + .5 - y); gy = math.exp(-gy * gy / (2 * r * r)) * no
                for xx in range(max(0, ix - m + 1), min(W_, ix + m + 1)): gx = (xx + .5 - x); w = gy * math.exp(-gx * gx / (2 * r * r)); B[yy, xx, 0] += c0 * w; B[yy, xx, 1] += c1 * w; B[yy, xx, 2] += c2 * w
def fyldt(q, n=300, sd=1):
    """n punkter jævnt fordelt inde i en skia.Path"""
    b = q.getBounds(); r = np.random.default_rng(sd); g = math.sqrt(b.width() * b.height() / n * .62); U = [(x + r.normal(0, g * .12), y + r.normal(0, g * .12)) for y in np.arange(b.top(), b.bottom(), g) for x in np.arange(b.left(), b.right(), g) if q.contains(float(x), float(y))]; U = np.array(U); return np.column_stack([U[:, 0] - (b.left() + b.right()) / 2, (b.top() + b.bottom()) / 2 - U[:, 1]]) / (b.height() / 2)
def punkter(s, n=150, font='anton', fyld=False, cjk=None):
    """n punkter langs omridset af et tegn eller en skia.Path: (x, y) med y opad, højden er 2"""
    if isinstance(s, str): f = skia.Font(_tf(font), 400); g = f.textToGlyphs(s); q = skia.Path(); x = 0.; [q.addPath(p_, float(x_), 0) for p_, x_ in zip([f.getPath(i) for i in g], np.cumsum([0] + list(f.getWidths(g)))[:-1])]
    else: q = s
    U = []; m = skia.PathMeasure(q, False); L = []
    while True:
        L.append(m.getLength())
        if not m.nextContour(): break
    tot = sum(L); m = skia.PathMeasure(q, False)
    for l in L:
        k = max(3, int(round(n * l / tot))); [U.append(tuple(m.getPosTan((i + .5) * l / k)[0])) for i in range(k)]; m.nextContour()
    U = np.array(U); lo, hi = U.min(0), U.max(0); U = (U - (lo + hi) / 2) / ((hi[1] - lo[1]) / 2); U[:, 1] *= -1; return U
from lys import _tf, _rgba
# ------------------------------------------------------------ lys: (t0, sted, farve, styrke, fald) -> hvad der lyser lige nu
def lysene(L, t):
    U = []
    for t0, pos, f, st, fa in L:
        a = t - t0
        if a <= 0 or a > 7 / fa: continue
        e = min(1., a / .045) * math.exp(-fa * max(0, a - .045)) * st
        if e > .004: U.append((*pos, f[0] * e, f[1] * e, f[2] * e))
    return np.array(U, f32).reshape(-1, 6)
# ------------------------------------------------------------ jorden
@C1
def _asf(navn='asphalt_02', n=1024, rep=1.6):
    L = lambda k, m=1: cv2.resize(cv2.imread(f'{HENT}/t/{navn}_{k}.jpg', m), (n, n), interpolation=cv2.INTER_AREA); D = lin(L('diff')).mean(2); N = L('nor').astype(f32)[..., ::-1] / 127.5 - 1; H_ = L('disp', 0).astype(f32) / 255; T_ = np.dstack([D / D.mean(), N[..., 0], N[..., 1], (H_ - H_.mean()) / H_.std()]).astype(f32); U = [T_]
    while U[-1].shape[0] > 32: U.append(cv2.resize(U[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    return tuple(np.ascontiguousarray(u) for u in U)
@C1
def _pyt(): q = stoej(1024, 1024, 260, 11, 4); w = np.linspace(0, 1, 128)[None]; q = q.copy(); q[:, -128:] = q[:, -128:] * (1 - w) + q[:, :128] * w; q[-128:] = q[-128:] * (1 - w.T) + q[:128] * w.T; return np.ascontiguousarray(q.astype(f32))
@nb.njit(fastmath=True, cache=True)
def _jorden(O, R0, R1, MIP, PY, LX, amb, AO, cx, cy, cz, hor, F, t, vand, ringe, vaad, tone):
    H_, W_ = O.shape[0], O.shape[1]; h2, w2 = R0.shape[0], R0.shape[1]; nm = len(MIP); n0 = MIP[0].shape[0]; np_ = PY.shape[0]
    for y in range(max(0, int(hor)), H_):
        dy = y + .5 - hor
        if dy < .6: dy = .6
        d = F * cy / dy; Z = cz + d; px = d / F; tag = math.exp(-d / 46.); fo = px * n0 / 1.6 * math.sqrt(max(1., d / cy) * .5); m = 0
        while m < nm - 1 and fo > 1.: fo *= .5; m += 1
        T = MIP[m]; n = T.shape[0]; c = cy / math.sqrt(d * d + cy * cy); fr = .045 + .955 * (1 - c) ** 5
        for x in range(W_):
            X = cx + (x + .5 - 540) * px; u = X / 1.6 * n; v = Z / 1.6 * n; ui = math.floor(u); vi = math.floor(v); fu = u - ui; fv = v - vi; a = int(ui) % n; b = int(vi) % n; a2 = (a + 1) % n; b2 = (b + 1) % n; w0 = (1 - fu) * (1 - fv); w1 = fu * (1 - fv); w2_ = (1 - fu) * fv; w3 = fu * fv
            rx = 0.; rz = 0.
            for i in range(ringe.shape[0]):
                qx = X - ringe[i, 0]; qz = Z - ringe[i, 1]; r = math.sqrt(qx * qx + qz * qz) + 1e-4; al = t - ringe[i, 2]
                if al > 0: e = (r - ringe[i, 3] * al) / ringe[i, 5]; am = ringe[i, 4] * math.exp(-e * e - al * ringe[i, 6]) * math.sin(e * 3.1); rx += am * qx / r; rz += am * qz / r
            if vand:
                nx = 0.; nz = 0.
                for i in range(9): an = i * 2.4 + .3; kx = math.cos(an) * (1.3 + i * 1.15); kz = math.sin(an) * (1.3 + i * 1.15); ph = kx * X + kz * Z - t * math.sqrt(9.8 * (1.3 + i * 1.15)) * .42 + i * 1.7; am = .055 / (1 + i * .42) / (1 + px * (1.3 + i * 1.15) * 55); s_ = math.cos(ph) * am; nx += s_ * math.cos(an); nz += s_ * math.sin(an)
                nx += rx; nz += rz; sx = x + nx * 900 * (.35 + min(1., 2.2 / d)); sy = y + nz * 1500 * (.25 + min(1., 2.0 / d)) - abs(nz) * 60; bl = .25; k = min(1., fr * 1.5 + .30) * (.86 + 1.2 * nz); al_ = 0.
            else:
                nx = T[b, a, 1] * w0 + T[b, a2, 1] * w1 + T[b2, a, 1] * w2_ + T[b2, a2, 1] * w3; nz = T[b, a, 2] * w0 + T[b, a2, 2] * w1 + T[b2, a, 2] * w2_ + T[b2, a2, 2] * w3; al_ = T[b, a, 0] * w0 + T[b, a2, 0] * w1 + T[b2, a, 0] * w2_ + T[b2, a2, 0] * w3; hh = T[b, a, 3] * w0 + T[b, a2, 3] * w1 + T[b2, a, 3] * w2_ + T[b2, a2, 3] * w3
                pu = PY[int(math.floor(Z * 62.)) % np_, int(math.floor(X * 62.)) % np_] - .05 * hh; p = min(1., max(0., (pu - (1 - vaad)) / .055)); q = 1 - p; sx = x + (nx * 34 * q + rx * 900 * p) * min(1.5, 3 / d + .3); sy = y + (nz * 74 * q + rz * 1300 * p) * min(1.5, 3 / d + .3); bl = q; k = (min(1., fr * 1.75 + .06) * p + q * min(1., fr * 1.15 + .035) * (.55 + .45 * min(2., max(0., 1 + .5 * hh)))); al_ *= (1 - .75 * p)
            sx = min(w2 - 1.01, max(0., sx * .5)); sy = min(h2 - 1.01, max(0., sy * .5)); i0 = int(sy); j0 = int(sx); fy = sy - i0; fx = sx - j0; ao = AO[y >> 2, x >> 2]
            e0 = amb[0]; e1 = amb[1]; e2 = amb[2]
            if not vand:
                for i in range(LX.shape[0]): qx = LX[i, 0] - X; qy = LX[i, 1]; qz = LX[i, 2] - Z; r2 = qx * qx + qy * qy + qz * qz + .02; l = max(0., (qy - nx * qx * .8 - nz * qz * .8)) / math.sqrt(r2) * 150. / (r2 + 90.) if qy > 1.2 else max(0., (qy + .05 - nx * qx * .6 - nz * qz * .6)) / math.sqrt(r2) * .55 / (r2 + .05); e0 += LX[i, 3] * l; e1 += LX[i, 4] * l; e2 += LX[i, 5] * l
            for ch in range(3):
                g0 = (R0[i0, j0, ch] * (1 - fx) + R0[i0, j0 + 1, ch] * fx) * (1 - fy) + (R0[i0 + 1, j0, ch] * (1 - fx) + R0[i0 + 1, j0 + 1, ch] * fx) * fy; g1 = (R1[i0, j0, ch] * (1 - fx) + R1[i0, j0 + 1, ch] * fx) * (1 - fy) + (R1[i0 + 1, j0, ch] * (1 - fx) + R1[i0 + 1, j0 + 1, ch] * fx) * fy
                O[y, x, ch] = ((g0 * (1 - bl) + g1 * bl) * k + al_ * tone[ch] * (e0 if ch == 0 else e1 if ch == 1 else e2)) * ao
# ------------------------------------------------------------ plader: rigtige fotos, der står i mørket
class Plade:
    """rgb (lineært) og alfa. m = pixels pr. enhed er b/bredde. bund = y på pladen, hvor den står på jorden"""
    def __init__(s, rgb, a, bund=None, midt=None, lyser=None):
        s.M = [(rgb.astype(f32), a.astype(f32), None if lyser is None else lyser.astype(f32))]; s.h, s.w = a.shape; s.bund = s.h if bund is None else bund; s.midt = s.w / 2 if midt is None else midt
        while min(s.M[-1][1].shape) > 60: h = lambda I: cv2.resize(I, (I.shape[1] // 2, I.shape[0] // 2), interpolation=cv2.INTER_AREA); s.M.append(tuple(None if q is None else h(q) for q in s.M[-1]))
    def niv(s, k):
        i = 0
        while i < len(s.M) - 1 and k < .56: k *= 2; i += 1
        return s.M[i], 2 ** i
def foto(f, bred=None, op=1., skaer=None, bund=None, gamma=2.2, kant=0., gul=None):
    I = cv2.imread(f'{ROD}/foto/{f}' if '/' not in f else f, -1)
    if skaer: x0, y0, x1, y1 = skaer; I = I[y0:y1, x0:x1]
    if bred: I = cv2.resize(I, (bred, int(I.shape[0] * bred / I.shape[1])), interpolation=cv2.INTER_AREA if bred < I.shape[1] else cv2.INTER_CUBIC)
    I = I.astype(f32) / 255; C = np.power(np.clip(I[..., 2::-1], 0, 1), gamma) * op; a = I[..., 3] if I.shape[2] == 4 else np.ones(I.shape[:2], f32)
    if kant: a = np.clip((bloed(a, .8) - .5 + kant / 2) / kant - .15, 0, 1)
    return Plade(C, a, bund)
@C1
def bagtaeppe(n):
    """et rigtigt natfoto: (facader, vinduer der lyser, himmelmaske). Facaderne er det, skuddene lyser op"""
    I = lin(cv2.imread(f'{ROD}/foto/{n}.jpg'))[..., ::-1]; g = I.mean(2); h, w = g.shape
    if n == 'nat':
        s = cv2.imread(f'{ROD}/foto/nat.jpg').astype(f32); q = cv2.GaussianBlur(s, (0, 0), 1.2); d = np.abs(s - cv2.GaussianBlur(s, (0, 0), 3)).mean(2); m = (cv2.GaussianBlur(d, (0, 0), 4) > 1.5) | (q[..., 2] > 62); m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); k, L, S, _ = cv2.connectedComponentsWithStats(m); m = np.isin(L, [i for i in range(1, k) if S[i, 4] > 5000]).astype(np.uint8); H_ = (np.cumsum(m, 0) > 0).astype(f32); m = cv2.GaussianBlur(cv2.erode(H_, np.ones((11, 11), np.uint8)), (0, 0), 1.0); vin = np.clip((g - .10) / .10, 0, 1)[..., None] * I * 3.2; fac = I / (bloed(g, 30)[..., None] * .75 + .006) * .16; fac = fac.mean(2, keepdims=True) * f32((1.03, 1., .96)) * .75 + .25 * fac; vin = vin.mean(2, keepdims=True) * f32((1.15, .98, .72)) * .6 + .4 * vin; return np.clip(fac, 0, .8) * m[..., None], vin * m[..., None], 1 - m
    s = 330; m = np.zeros((h, w), f32); q = cv2.imread(f'{ROD}/foto/havn.jpg').astype(f32); blaa = q[..., 0] - q[..., 2]; m[:] = ((blaa < 62) | (q.max(2) > 150)); m[:s - 62] = 0; m = cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 9))), (0, 0), .9); y = np.arange(h)[:, None]; m = np.clip(np.maximum(m, np.clip((y - (s + 42)) / 6., 0, 1)), 0, 1).astype(f32); vin = np.clip((g - .10) / .12, 0, 1)[..., None] * I * 2.4; return np.clip(I / (bloed(g, 20)[..., None] + .01) * .05, 0, .5) * m[..., None], vin * m[..., None], 1 - m
@C1
def _puf(i, n=300):
    y, x = np.mgrid[0:n, 0:n].astype(f32) / (n / 2) - 1; q = stoej(n, n, n * .42, 40 + i, 5); r = np.hypot(x, y) + (q - .5) * .75; return (np.clip(1 - r, 0, 1) ** 1.3 * np.clip((1 - np.hypot(x, y)) * 3, 0, 1) * (.35 + .65 * stoej(n, n, n * .16, 70 + i, 4))).astype(f32)
class Billede:
    def __init__(s, k, t, L, amb=(.010, .012, .020)):
        s.k, s.t, s.L, s.amb = k, t, L, f32(amb); s.O = np.zeros((H, W, 3), f32); s.R = np.zeros((H // 2, W // 2, 3), f32); s.AO = np.ones((H // 4, W // 4), f32); s.D = np.zeros((H // 4, W // 4), f32); s.ringe = np.zeros((0, 7), f32)
        yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(f32); s.Q = np.zeros((H // 4, W // 4, 3), f32)                                   # lyset i luften, som røg og dis fanger
        for l in L: x, y, q = k.p(*l[:3]); r2 = ((xx * 4 - x) ** 2 + (yy * 4 - y) ** 2) / (2.1 * min(q, 900)) ** 2; s.Q += (1 / (1 + r2 * (1 + .35 * r2)))[..., None] * l[3:6]
    def e(s, X, Y, Z, bag=.55):
        """lyset på en ting på et sted. Lys langt bagfra tæller kun halvt"""
        u = s.amb.copy() * 6
        for l in s.L: d = l[:3] - f32((X, Y, Z)); r2 = float(d @ d); u += l[3:6] * (60. / (r2 + 60.) if l[1] > 1.2 or l[2] > Z + 3 else .5 / (r2 + .25)) * (bag if d[2] > .5 else 1.)
        return u
    def himmel(s, n='nat', sk=2.05, midt=480, par=26., dis=.030, stj=0., op=1., loft=0, vin=1., fac=1.):
        k = s.k; f, v, m = bagtaeppe(n); h, w = m.shape; hb = {'nat': h, 'havn': 372}[n]; yy = np.arange(H, dtype=f32)[:, None, None]; G = np.clip((k.hor - yy) / 1100, 0, 1); O = f32((.0050, .0062, .0115)) * (1.5 - G) + f32((.016, .012, .010)) * np.exp(-G * 6); O = np.repeat(O, W, 1)
        if stj: O += _stjerner()[..., None] * stj
        s.O[:] = O * op + cv2.resize(s.Q, (W, H), interpolation=cv2.INTER_LINEAR) * dis; E = sum((l[3:6] * 11. / (abs(l[2] - 26) ** 2 * .25 + 34.) for l in s.L), np.zeros(3, f32)); z = s.k.F / 1300 * sk; A = f32([[z, 0, 540 - midt * z - k.x * par], [0, z, k.hor - hb * z + 3 + loft]]); wa = lambda I, bv=0: cv2.warpAffine(I, A, (W, H), flags=cv2.INTER_CUBIC if z > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=bv); a = np.clip(1 - wa(m, 1.), 0, 1)[..., None]; s.O[:] = s.O * (1 - a) + (np.maximum(wa(f), 0) * ((E * .30 + cv2.resize(s.Q, (W, H), interpolation=cv2.INTER_LINEAR) * .34) * fac + s.amb * 5) * f32((1., .97, .95)) + np.maximum(wa(v), 0) * vin); s._spejl()
    def _spejl(s):
        """genskinnet af himmel og bagtæppe: vendt om horisonten"""
        y0 = int(s.k.hor); q = s.O[max(0, 2 * y0 - H):y0][::-1]; h = min(q.shape[0], H - y0); s.R[y0 // 2:y0 // 2 + h // 2] = cv2.resize(q[:h // 2 * 2], (W // 2, h // 2), interpolation=cv2.INTER_AREA)[:s.R.shape[0] - y0 // 2]
    def gnister(s, P, spejl=True, t=None, op=1.):
        t = s.t if t is None else t; k = s.k; A = P[(P[:, 0] < t) & (P[:, 0] + P[:, 7] + P[:, 10] > t)]
        if not len(A): return
        if op != 1: A = A.copy(); A[:, 18] *= op
        _gnist(s.O, A, t, k.x, k.y, k.z, k.hor, k.F, 540., 1., 1.)
        if spejl: _gnist(s.R, A, t, k.x, k.y, k.z, k.hor / 2, k.F / 2, 270., -1., .5)
    def roeg(s, X, Y, Z, r, ta, i=0, rot=0.):
        x, y, q = s.k.p(X, Y, Z); b = r * q / 4 * 2 / 300
        if b < .02 or ta < .004: return
        c, q_ = math.cos(rot) * b, math.sin(rot) * b; A = f32([[c, -q_, x / 4 - c * 150 + q_ * 150], [q_, c, y / 4 - q_ * 150 - c * 150]]); s.D = 1 - (1 - s.D) * (1 - np.clip(cv2.warpAffine(_puf(i % 5), A, (W // 4, H // 4)) * ta, 0, 1))
    def roeg_ud(s, hvid=.62, amb=2.2):
        D = cv2.resize(s.D, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]; Q = cv2.resize(s.Q, (W, H), interpolation=cv2.INTER_LINEAR); s.O[:] = s.O * (1 - .8 * D) + D * (Q * hvid * .55 + s.amb * amb); s.D[:] = 0
    def ring(s, X, Z, t0, fart=1.6, amp=.10, bred=.22, fald=1.6): s.ringe = np.vstack([s.ringe, f32([[X, Z, t0, fart, amp, bred, fald]])])
    def fodskygge(s, X, Z, b, dyb, k=.75):
        x, y, q = s.k.p(X, 0, Z); a, c = b * q / 8 * 1.05, max(2., (s.k.p(X, 0, Z - dyb)[1] - s.k.p(X, 0, Z + dyb)[1]) / 8); m = np.zeros_like(s.AO); cv2.ellipse(m, (int(x / 4), int(y / 4)), (max(1, int(a)), max(1, int(c))), 0, 0, 360, 1., -1); s.AO *= 1 - k * cv2.GaussianBlur(m, (0, 0), max(1.2, c * .55))
    def jord(s, slags='asfalt', vaad=.42, tone=(.050, .050, .054)):
        k = s.k; R1 = cv2.GaussianBlur(cv2.resize(s.R, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), sigmaX=2.6, sigmaY=15); R1 = cv2.resize(R1, (W // 2, H // 2), interpolation=cv2.INTER_LINEAR); _jorden(s.O, s.R, R1, _asf(), _pyt(), s.L if len(s.L) else np.zeros((1, 6), f32), s.amb * 3, s.AO, k.x, k.y, k.z, k.hor, k.F, s.t, slags == 'vand', s.ringe, vaad, f32(tone))
    def ting(s, P, X, Z, b, Y=0., rot=0., op=1., lys=1., E=None, spejl=True, kun_spejl=False, vend=False, fald=.55, midt=None, rand=0., E0=None, klip=None, sx=1., sy=1., glo=1., kun_foran=False, blur=0.):
        """P stående på jorden i (X, Z) med bredden b. rot = hældning om bunden. fald = hvor meget mørkere den er for neden. rand = lys i kanten fra skuddene bagved"""
        k = s.k; x, y, q = k.p(X, Y, Z); z = b * q / P.w
        if Z - k.z < .2 or z * P.w < 3 or op <= 0: return
        if E is None: E = s.e(X, Y + b * P.h / P.w * .5, Z)
        E = f32(E) * lys; (C, a, ly), n = P.niv(z); zz = z * n; mx, my = P.midt / n if midt is None else midt[0] * C.shape[1], P.bund / n if midt is None else midt[1] * C.shape[0]
        for m in (([1] if spejl else []) + ([] if kun_spejl else [0])):
            f = .5 if m else 1.; sg = -1 if m else 1; ya = (k.hor + (Y + k.y) * q) if m else y; co, si = math.cos(rot) * zz * f, math.sin(rot) * zz * f; vx = (-1 if vend else 1) * sx; A = f32([[co * vx, -si * sy, x * f - co * vx * mx + si * sy * my], [sg * si * vx, sg * co * sy, ya * f - sg * (si * vx * mx + co * sy * my)]]); B = s.R if m else s.O; h, w = B.shape[:2]; c4 = (A @ np.float64([[0, C.shape[1], 0, C.shape[1]], [0, 0, C.shape[0], C.shape[0]], [1, 1, 1, 1]])); x0, y0, x1, y1 = max(0, int(c4[0].min()) - 2), max(0, int(c4[1].min()) - 2), min(w, int(c4[0].max()) + 3), min(h, int(c4[1].max()) + 3)
            if x1 <= x0 or y1 <= y0: continue
            A = A.copy(); A[:, 2] -= (x0, y0); wa = lambda I: cv2.warpAffine(I, A, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); aa = wa(a) * op; U = B[y0:y1, x0:x1]; g = np.linspace(1, 1 - fald, y1 - y0, dtype=f32)[:, None] if not m else np.linspace(1 - fald, 1, y1 - y0, dtype=f32)[:, None]; L = wa(C) * g[..., None] * E
            if ly is not None: L += wa(ly) * glo
            if rand and not m: kr = np.clip(aa - cv2.warpAffine(aa, f32([[1, 0, 0], [0, 1, 3]]), (aa.shape[1], aa.shape[0])) * 1., 0, 1) + .5 * np.clip(aa - bloed(aa, 3.5), 0, 1); L += (kr * g)[..., None] * E * rand
            if blur: aa = bloed(aa, blur * f); L = bloed(L * wa(a)[..., None], blur * f); U[:] = U * (1 - aa[..., None]) + L * op; continue
            U[:] = U * (1 - aa[..., None]) + L * aa[..., None]
    def ud(s): return s.O
@C1
def _stjerner(): r = np.random.default_rng(8); S = np.zeros((H, W), f32); [S.__setitem__((int(r.uniform(0, 1100)), int(r.uniform(0, W))), r.exponential(.5)) for _ in range(420)]; return cv2.GaussianBlur(S, (0, 0), .75) * 2.2
# ------------------------------------------------------------ batteriet (den ene ting fra Blender, renderet med seks lys hver for sig)
GR = ('mund', 'top', 'for', 'ven', 'hoj', 'lunte')
@C1
def _kasse(n, halv): d = np.load(f'{ROD}/bl/{n}.npz'); j = json.load(open(f'{ROD}/bl/{n}.json')); f = lambda I: cv2.resize(I.astype(f32), (I.shape[1] // halv, I.shape[0] // halv), interpolation=cv2.INTER_AREA) if halv > 1 else I.astype(f32); a = np.clip(f(d['alfa']), 0, 1); return {g: f(d[g]) / np.maximum(a, .03)[..., None] for g in GR}, a, j
def kasse(n='kasse', halv=1, lys=None):
    """batteriet i lyset lys = {gruppe: (r, g, b)} som Plade. Bredden er forsidens bredde (b i ting(...) skal ganges med .v)"""
    D, a, j = _kasse(n, halv); C = np.zeros((*a.shape, 3), f32)
    for g, v in (lys or {}).items():
        if max(v) > .003: C += D[g] * f32(v)
    P = Plade(C, a, j['jord'] / halv, j['midt'] / halv); P.v = j['PX'] / j['bredde']; P.j = j; return P

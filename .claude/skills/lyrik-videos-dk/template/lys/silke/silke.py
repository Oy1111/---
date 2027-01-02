"""SILKEKLÆDET: stof regnet ud som et net af punkter (XPBD) og lyst op som rigtig satin: glans paa langs af traadene, folder med skygge, lys gennem stoffet og skygge paa bordet.
    P = sim('navn', P0, n, pins, kol)            (n, r, k, 3) i cm. y op, bordet er y = 0. Gemmes i sim/navn.npy
    a, L, Z = tegn(P[i], K, lampe)               alfa, lineaert lys og dybde i billedet
    s = bordskygge(P[i], K, lampe)               0-1: hvor meget lys klaedet tager fra bordet"""
import os, math, functools, numpy as np, cv2, numba as nb
f32 = np.float32; W, H = 1080, 1920
ROD = os.path.dirname(os.path.abspath(__file__))
GUL = f32((.86, .575, .006))          # coverets gule #edca16 i lineaert lys, lidt dybere
class Kam:
    def __init__(s, oeje=(0, 44, 170), mod=(0, 17, 0), fov=25., w=W, h=H, rul=0.):
        s.o = f32(oeje); s.w, s.h = w, h; f = f32(mod) - s.o; f /= np.linalg.norm(f); r = np.cross(f, f32((0, 1, 0))); r /= np.linalg.norm(r); u = np.cross(r, f); a = math.radians(rul); r, u = math.cos(a) * r + math.sin(a) * u, -math.sin(a) * r + math.cos(a) * u
        s.R = np.stack([r, u, f]).astype(f32); s.f = h / 2 / math.tan(math.radians(fov) / 2)
    def px(s, P): q = (np.asarray(P, f32) - s.o) @ s.R.T; z = np.maximum(q[..., 2], 1.); return np.stack([s.w / 2 + s.f * q[..., 0] / z, s.h / 2 - s.f * q[..., 1] / z, z], -1).astype(f32)
    def straale(s, x, y): d = np.stack([(x - s.w / 2) / s.f, -(y - s.h / 2) / s.f, np.ones_like(x)], -1).astype(f32) @ s.R; return d
    def plan(s, x, y, hoej=0.): d = s.straale(x, y); k = (hoej - s.o[1]) / np.minimum(d[..., 1], -1e-4); return s.o + d * k[..., None], d[..., 1] < -1e-3
# ---------------------------------------------------------------- stoffet
@nb.njit(fastmath=True, cache=True)
def _trin(P, V, w, L0, n_sub, dt, g, luft, vind, kug, kn, gulv, frik, bled):
    R, K, _ = P.shape; h = dt / n_sub; Q = P.copy(); al = bled / (h * h)
    for s in range(n_sub):
        for i in range(R):
            for j in range(K):
                if w[i, j] == 0: Q[i, j] = P[i, j]; continue
                for a in range(3): V[i, j, a] = V[i, j, a] * (1 - luft * h) + vind[a] * luft * h
                V[i, j, 1] -= g * h
                for a in range(3): Q[i, j, a] = P[i, j, a]; P[i, j, a] += V[i, j, a] * h
        for (di, dj, st) in ((0, 1, 0.), (1, 0, 0.), (1, 1, .25), (1, -1, .25), (0, 2, 1.), (2, 0, 1.)):
            l0 = L0 * math.sqrt(di * di + dj * dj); c = al * st
            for i in range(R - di):
                for j in range(max(0, -dj), K - max(0, dj)):
                    a, b = P[i, j], P[i + di, j + dj]; wa, wb = w[i, j], w[i + di, j + dj]
                    if wa + wb == 0: continue
                    dx, dy, dz = b[0] - a[0], b[1] - a[1], b[2] - a[2]; l = math.sqrt(dx * dx + dy * dy + dz * dz) + 1e-9
                    if st == 1. and l > l0: continue
                    q = (l - l0) / l / (wa + wb + c); a[0] += wa * q * dx; a[1] += wa * q * dy; a[2] += wa * q * dz; b[0] -= wb * q * dx; b[1] -= wb * q * dy; b[2] -= wb * q * dz
        for i in range(R):
            for j in range(K):
                if w[i, j] == 0: continue
                p = P[i, j]
                for k in range(kn):
                    cx, cy, cz, rx, ry, rz, mu = kug[k]; x, y, z = (p[0] - cx) / rx, (p[1] - cy) / ry, (p[2] - cz) / rz; d = math.sqrt(x * x + y * y + z * z)
                    if d < 1. and d > 1e-6:
                        e = 1 / d; p[0] = cx + x * e * rx; p[1] = cy + y * e * ry; p[2] = cz + z * e * rz
                        for a in range(3): p[a] -= (p[a] - Q[i, j, a]) * mu
                if p[1] < gulv:
                    p[1] = gulv; p[0] -= (p[0] - Q[i, j, 0]) * frik; p[2] -= (p[2] - Q[i, j, 2]) * frik
                for a in range(3): V[i, j, a] = (p[a] - Q[i, j, a]) / h
def sim(navn, P0, n, pins=None, kol=None, side=60., dt=1 / 30, sub=22, g=620., luft=1.6, vind=None, gulv=.15, frik=.35, bled=2e-7, forud=0, gem=True, vaegt=None):
    """pins(t, P) -> [(i, j, (x, y, z))] holdes fast. kol(t) -> [(cx, cy, cz, rx, ry, rz, friktion)]. vind(t) -> (x, y, z) cm/s"""
    f = f'{ROD}/sim/{navn}.npy'
    if gem and os.path.exists(f): return np.load(f, mmap_mode='r')
    P = P0.astype(np.float64).copy(); V = np.zeros_like(P); R, K = P.shape[:2]; L0 = side / (K - 1); O = np.empty((n, R, K, 3), f32)
    for q in range(-forud, n):
        t = q * dt; w = np.ones((R, K)); A = pins(t, P) if pins else []
        for i, j, p in A: w[i, j] = 0; V[i, j] = (np.asarray(p) - P[i, j]) / dt; P[i, j] = p
        c = kol(t) if kol else []; C = np.array(c if len(c) else [(0, -999, 0, 1, 1, 1, 0)], np.float64)
        _trin(P, V, w, L0, sub, dt, g, luft, np.asarray(vind(t) if vind else (0, 0, 0), np.float64), C, len(c), gulv, frik, bled); V = np.clip(V, -1500, 1500)
        if q >= 0: O[q] = P
    if gem: os.makedirs(ROD + '/sim', exist_ok=True); np.save(f, O)
    return O
def ark(n=110, side=60., y=40., x=0., z=0., drej=0., seed=1, ru=.25, forhold=1.):
    """et fladt klaede i luften, en anelse ujaevnt, saa folderne finder sted"""
    r = np.random.default_rng(seed); m = int(n * forhold); u, v = np.meshgrid(np.linspace(-.5, .5, n) * side, np.linspace(-.5, .5, m) * side * forhold); a = math.radians(drej); q = cv2.resize(r.normal(0, ru, (8, 8)).astype(f32), (n, m), interpolation=cv2.INTER_CUBIC)
    return np.stack([x + u * math.cos(a) - v * math.sin(a), y + q, z + u * math.sin(a) + v * math.cos(a)], -1)
# ---------------------------------------------------------------- billedet
@nb.njit(fastmath=True, cache=True)
def _raster(S, w, h, Z, U, VV):
    R, K, _ = S.shape
    for i in range(R - 1):
        for j in range(K - 1):
            for q in range(2):
                if q == 0: a, b, c = S[i, j], S[i, j + 1], S[i + 1, j]; ua, va, ub, vb, uc, vc = j, i, j + 1, i, j, i + 1
                else: a, b, c = S[i, j + 1], S[i + 1, j + 1], S[i + 1, j]; ua, va, ub, vb, uc, vc = j + 1, i, j + 1, i + 1, j, i + 1
                if a[2] < 2 or b[2] < 2 or c[2] < 2: continue
                x0 = max(0, int(math.floor(min(a[0], b[0], c[0])))); x1 = min(w - 1, int(math.ceil(max(a[0], b[0], c[0])))); y0 = max(0, int(math.floor(min(a[1], b[1], c[1])))); y1 = min(h - 1, int(math.ceil(max(a[1], b[1], c[1]))))
                if x1 < x0 or y1 < y0: continue
                D = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
                if abs(D) < 1e-9: continue
                iD = 1 / D; ia, ib, ic = 1 / a[2], 1 / b[2], 1 / c[2]
                for y in range(y0, y1 + 1):
                    for x in range(x0, x1 + 1):
                        px, py = x + .5, y + .5; l1 = ((px - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (py - a[1])) * iD; l2 = ((b[0] - a[0]) * (py - a[1]) - (px - a[0]) * (b[1] - a[1])) * iD; l0 = 1 - l1 - l2
                        if l0 < -1e-4 or l1 < -1e-4 or l2 < -1e-4: continue
                        iz = l0 * ia + l1 * ib + l2 * ic
                        if iz > Z[y, x]: Z[y, x] = iz; U[y, x] = (l0 * ua * ia + l1 * ub * ib + l2 * uc * ic) / iz; VV[y, x] = (l0 * va * ia + l1 * vb * ib + l2 * vc * ic) / iz
def raster(S, w, h): Z = np.zeros((h, w), f32); U = np.zeros((h, w), f32); V = np.zeros((h, w), f32); _raster(S, w, h, Z, U, V); return Z, U, V
def fint(P, k=3):
    """finere net: blod kurve mellem punkterne"""
    R, K = P.shape[:2]; M = f32([[1 / k, 0, 0], [0, 1 / k, 0]]); return cv2.warpAffine(np.ascontiguousarray(P, f32), M, ((K - 1) * k + 1, (R - 1) * k + 1), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def _norm(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
@functools.lru_cache(4)
def _krus(n, seed=3):
    """smaa krøller i stoffet, mest paa skraa"""
    r = np.random.default_rng(seed); O = np.zeros((n, n), f32)
    for a, sx, sy, k in ((25, 26, 5, 1.), (-38, 18, 4, .7), (70, 12, 3, .45)):
        q = r.standard_normal((n * 2, n * 2)).astype(f32); q = cv2.GaussianBlur(q, (0, 0), sigmaX=sx * n / 500, sigmaY=max(.8, sy * n / 500)); M = cv2.getRotationMatrix2D((n, n), a, 1); q = cv2.warpAffine(q, M, (2 * n, 2 * n))[n // 2:n // 2 + n, n // 2:n // 2 + n]; O += k * q / q.std()
    return O
class Lys:
    def __init__(s, pos=(-95, 170, 120), styrke=1., farve=(1., .93, .80), rum=(.055, .062, .10), kant=(.16, .22, .42), blod=1.6): s.p, s.st, s.f, s.rum, s.kant, s.blod = f32(pos), styrke, f32(farve), f32(rum), f32(kant), blod
def _lyskort(Q, l, mod, n=900):
    d = np.linalg.norm(Q.reshape(-1, 3) - mod, axis=1).max() * 1.08; a = np.linalg.norm(l.p - mod); K = Kam(l.p, mod, 2 * math.degrees(math.atan(d / a)), n, n); Z, _, _ = raster(K.px(Q), n, n); return K, Z
def _skygge(K, Z, X, blod, bias):
    """hvor meget lys der naar frem til punkterne X (h, w, 3)"""
    q = K.px(X); z = np.where(Z > 0, 1 / np.maximum(Z, 1e-9), 1e9).astype(f32); O = np.zeros(X.shape[:2], f32); r = np.random.default_rng(2); T = [(0, 0)] + [(blod * m * math.cos(a), blod * m * math.sin(a)) for m, n in ((.5, 5), (1., 8)) for a in np.arange(n) * 2 * math.pi / n + m]
    for dx, dy in T: d = cv2.remap(z, q[..., 0] + dx - .5, q[..., 1] + dy - .5, cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=1e9); O += q[..., 2] < d + bias
    return O / len(T)
def tegn(P, K, l=None, farve=GUL, farve2=None, tryk=None, fin=3, krus=.05, glans=1., kast=None, blank=1.):
    """-> (alfa, lineaert lys, 1/dybde). tryk = (h, w, 4) RGBA lineaert paa stoffet. kast = skygge fra noget andet (h, w)"""
    l = l or Lys(); Q = fint(P, fin); S = K.px(Q); Z, U, V = raster(S, K.w, K.h); m = Z > 0
    if not m.any(): return np.zeros((K.h, K.w), f32), np.zeros((K.h, K.w, 3), f32), Z
    y, x = np.where(m); y0, y1, x0, x1 = y.min(), y.max() + 1, x.min(), x.max() + 1; u, v, mm = U[y0:y1, x0:x1], V[y0:y1, x0:x1], m[y0:y1, x0:x1]
    dx = np.gradient(Q, axis=1); dy = np.gradient(Q, axis=0); N = _norm(np.cross(dx, dy)); T = _norm(dx)
    lap = cv2.Laplacian(cv2.GaussianBlur(Q, (0, 0), 2.5 * fin), cv2.CV_32F); hul = (lap * N).sum(-1); hul = hul / max(1e-6, np.percentile(np.abs(hul), 92))
    kr = cv2.resize(_krus(600), (Q.shape[1], Q.shape[0]), interpolation=cv2.INTER_AREA); N = _norm(N + krus * (np.gradient(kr, axis=1)[..., None] * T + np.gradient(kr, axis=0)[..., None] * _norm(dy)) * 2)
    G = lambda A: cv2.remap(A, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    X, n, tt, hu = G(Q), _norm(G(N)), _norm(G(T)), G(hul.astype(f32)); vv = _norm(K.o - X); nv = (n * vv).sum(-1); fl = np.where(nv < 0, -1., 1.).astype(f32); n = n * fl[..., None]; nv = np.abs(nv); ao = np.clip(1 - .42 * np.clip(hu * fl, -.3, 1.6), .25, 1.15)
    L = l.p - X; r2 = (L * L).sum(-1); L /= np.sqrt(r2)[..., None]; fald = float(np.sum(l.p ** 2)) / r2; nl0 = (n * L).sum(-1); nl = np.maximum(nl0, 0); KL, ZL = _lyskort(Q, l, Q.reshape(-1, 3).mean(0)); sk = _skygge(KL, ZL, X, 2.2 * l.blod, .9)
    if kast is not None: sk = sk * kast[y0:y1, x0:x1]
    h = _norm(L + vv); nh = np.maximum((n * h).sum(-1), 1e-3); th = (tt * h).sum(-1); bt = np.cross(n, tt); bh = (bt * h).sum(-1); ward = lambda ax, ay: np.exp(-((th / ax) ** 2 + (bh / ay) ** 2) / nh ** 2) / (4 * math.pi * ax * ay * np.sqrt(np.maximum(nl * nv, .02))) * nl
    sp = .30 * ward(.16, .42) + .10 * ward(.09, .12); R = 2 * (n * vv).sum(-1)[..., None] * n - vv; boks = np.exp(-(((R[..., 0] + .55) / .30) ** 2 + ((R[..., 1] - .55) / .34) ** 2)) * (R[..., 2] > -.3); rim = np.exp(-(((R[..., 0] - .85) / .22) ** 2 + ((R[..., 1] - .15) / .6) ** 2))
    f = np.broadcast_to(farve, X.shape).astype(f32)
    if farve2 is not None: f = np.where((fl < 0)[..., None], f32(farve2), f)
    if tryk is not None: q = cv2.remap(tryk, u / (Q.shape[1] - 1) * (tryk.shape[1] - 1), v / (Q.shape[0] - 1) * (tryk.shape[0] - 1), cv2.INTER_LINEAR); f = f * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:]
    lysf = l.f * l.st; gs = (.35 + .65 * f / np.maximum(f.max(-1, keepdims=True), .05))
    O = f * (lysf * ((.80 * nl + .10 * np.maximum(nl0 + .35, 0)) * sk * fald)[..., None] * 1.25 + l.rum * (ao * (.55 + .45 * np.maximum(n[..., 1], -.2) + .2))[..., None] * 2.2 + lysf * (np.maximum(-nl0, 0) * .30 * (.4 + .6 * sk))[..., None] * f32((1., .72, .30)))
    O += gs * lysf * ((np.minimum(sp, 3.) * .62 * sk * fald + boks * .10 * (.25 + .75 * sk)) * ao)[..., None] * glans; O += (l.kant * .35 + f * l.kant.max() * .9) * (rim * .22 * ao * blank)[..., None]; O *= np.clip(ao, .3, 1.05)[..., None] * .62
    q = np.clip(O @ f32((.4, .6, 0.)) / max(1e-4, float(np.max(farve)) * .42), 0, 1)[..., None]; O = O * (f32((1.06, .80, .60)) * (1 - q) + q)          # skyggerne i gult er orange, ikke groenne
    A = np.zeros((K.h, K.w), f32); I = np.zeros((K.h, K.w, 3), f32); I[y0:y1, x0:x1] = O * mm[..., None]; A[y0:y1, x0:x1] = mm; a = cv2.GaussianBlur(A, (0, 0), .65); J = cv2.GaussianBlur(I, (0, 0), .65); return a, J / np.maximum(a, 1e-3)[..., None], Z
@functools.lru_cache(4)
def _g(w, h): y, x = np.mgrid[0:h, 0:w].astype(f32); return x, y
def bordskygge(P, K, l=None, hoej=0., blod=5., k=2, staerk=.82):
    """0-1: lyset paa det vandrette bord under klaedet (1 = frit). Regnet i 1/k stoerrelse"""
    l = l or Lys(); Q = fint(P, 2); w, h = K.w // k, K.h // k; x, y = _g(w, h); X, ok = K.plan(x * k + k / 2, y * k + k / 2, hoej); ok &= (np.abs(X).max(-1) < 400)
    KL, ZL = _lyskort(Q, l, Q.reshape(-1, 3).mean(0)); s = _skygge(KL, ZL, X, blod * l.blod, 1.5); s = np.where(ok, s, 1.).astype(f32); s = cv2.GaussianBlur(s, (0, 0), 3); return 1 - staerk * (1 - cv2.resize(s, (K.w, K.h), interpolation=cv2.INTER_LINEAR))

"""PILOTBRILLER: en rigtig guldbrille i rummet, og glas, der gør den slørede verden skarp.

    P = dict(x=540, y=1010, s=7.6, yaw=0, pitch=0, roll=0)      midten på skærmen, pixels pr. mm (7.6 = hele brillen i bredden), grader
    I = saet(skarp, sloer, P, t, tone=GROEN, sol=.3)            skarp og sloer: samme verden i lineært lys, 1920 x 1080. Glasset viser den skarpe, forstørret og farvet
Brillen er 132 mm bred. Glassene sidder ved x = -36 og +36 mm, broen i midten. y er opad. HDRI'en giver guldet sine genskin, og sol drejer lyset rundt."""
import os, math, functools, numpy as np, cv2, numba as nb
cv2.setNumThreads(1); f32 = np.float32; W, H = 1080, 1920
HD = os.environ.get('LYS_ROD', '.') + '/h/'
GROEN = ((.30, .62, .56), (.80, .97, .90)); ROSA = ((1., .16, .26), (1., .50, .55)); KLAR = ((.93, .97, .96), (1., 1., 1.)); ROED = ((1., .05, .04), (1., .16, .12))
AFS = 540.                                                                                     # øjets afstand i mm: lidt perspektiv, som en 85 mm linse
# ---------------------------------------------------------------- formen
def _kurve(p, n):
    """lukket blød kurve gennem punkterne, med lige lange stykker"""
    p = np.array(p, float); m = len(p); u = np.linspace(0, m, 4000, endpoint=False); i = u.astype(int); f = (u - i)[:, None]; a, b, c, d = p[(i - 1) % m], p[i % m], p[(i + 1) % m], p[(i + 2) % m]
    q = .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3); l = np.r_[0, np.cumsum(np.linalg.norm(np.roll(q, -1, 0) - q, axis=1))]
    return np.stack([np.interp(np.linspace(0, l[-1], n, endpoint=False), l, np.r_[q[:, k], q[0, k]]) for k in range(p.shape[1])], 1)
GLAS = _kurve([(-23.5, 15.5), (-12, 21.5), (3, 23.2), (17, 21.5), (27, 15), (30.2, 3.5), (27.5, -10), (19.5, -21), (7, -26.2), (-6, -23.8), (-16.5, -15), (-23.2, -3), (-25.6, 7.5)], 240)    # højre glas set forfra: bredt foroven, dråbe udad
RB = 118.                                                                                      # glassets krumning
def _z(x, y): return -(x * x + y * y) / (2 * RB)
def _placer(q, side):
    """glas-mm -> brille-mm: 36 mm ud til siden og 6 graders bue rundt om ansigtet"""
    x, y, z = q[:, 0], q[:, 1], q[:, 2]; a = math.radians(6.); return np.stack([side * (36 + x * math.cos(a) + z * math.sin(a)), y, z * math.cos(a) - (x + 26) * math.sin(a)], 1)
def _roer(c, r, m=14, lukket=False, flad=1.):
    """rør langs kurven c. r = tykkelse (tal eller én pr. punkt)"""
    n = len(c); r = np.broadcast_to(np.asarray(r, float), (n,)); T = np.roll(c, -1, 0) - np.roll(c, 1, 0)
    if not lukket: T[0], T[-1] = c[1] - c[0], c[-1] - c[-2]
    T /= np.linalg.norm(T, axis=1, keepdims=True); U = np.array([0, 0, 1.]) - T * T[:, 2:3]; k = np.linalg.norm(U, axis=1, keepdims=True); U = np.where(k > .2, U / np.maximum(k, 1e-6), np.array([0, 1., 0]) - T * T[:, 1:2]); U /= np.linalg.norm(U, axis=1, keepdims=True); B = np.cross(T, U)
    a = np.arange(m) / m * 2 * np.pi; N = U[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None] * flad; V = c[:, None] + N * r[:, None, None]; N = U[:, None] * np.cos(a)[None, :, None] * flad + B[:, None] * np.sin(a)[None, :, None]; N /= np.linalg.norm(N, axis=2, keepdims=True)
    I = np.arange(n if lukket else n - 1); J = np.arange(m); i, j = np.meshgrid(I, J, indexing='ij'); i2, j2 = (i + 1) % n, (j + 1) % m; A = np.stack([i * m + j, i2 * m + j, i2 * m + j2], -1).reshape(-1, 3); C = np.stack([i * m + j, i2 * m + j2, i * m + j2], -1).reshape(-1, 3)
    return V.reshape(-1, 3), N.reshape(-1, 3), np.r_[A, C]
def _bez(P, n): t = np.linspace(0, 1, n)[:, None]; a, b, c, d = map(np.array, P); return (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d
def _kugle(c, r, rot=0., n=14):
    u, v = np.meshgrid(np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, 2 * n, endpoint=False), indexing='ij'); q = np.stack([np.sin(u) * np.cos(v), np.cos(u), np.sin(u) * np.sin(v)], -1).reshape(-1, 3); r = np.array(r, float); N = q / r; N /= np.linalg.norm(N, axis=1, keepdims=True); V = q * r
    R = np.array([[math.cos(rot), -math.sin(rot), 0], [math.sin(rot), math.cos(rot), 0], [0, 0, 1]]); m = 2 * n; i, j = np.meshgrid(np.arange(n - 1), np.arange(m), indexing='ij'); j2 = (j + 1) % m; T = np.r_[np.stack([i * m + j, (i + 1) * m + j, (i + 1) * m + j2], -1).reshape(-1, 3), np.stack([i * m + j, (i + 1) * m + j2, i * m + j2], -1).reshape(-1, 3)]
    return V @ R.T + np.array(c, float), N @ R.T, T
def _saml(L):
    V, N, T, M, o = [], [], [], [], 0
    for (v, n, t), m in L: V.append(v); N.append(n); T.append(t + o); M.append(np.full(len(t), m)); o += len(v)
    return np.concatenate(V).astype(np.float64), np.concatenate(N).astype(np.float64), np.concatenate(T).astype(np.int64), np.concatenate(M).astype(np.int64)
@functools.lru_cache(1)
def form():
    """(for, bag, glas): stellet, stængerne og de to glas. materiale 0 = guld, 1 = silikone"""
    F, B, G = [], [], []
    for s in (-1, 1):
        k = np.c_[GLAS, _z(GLAS[:, 0], GLAS[:, 1])]; F.append((_roer(_placer(k, s), 1.02, 16, True, 1.25), 0))
        p = lambda x, y, z=0.: tuple(_placer(np.array([[x, y, z]]), s)[0])
        F.append((_roer(_bez([p(28.6, 11.5, -3.6), p(31.5, 12.6, -3.4), p(35.5, 12.4, -5), p(36., 12., -11.)], 24), np.linspace(1.5, 1.7, 24), 12, flad=1.5), 0)); F.append((_kugle(p(33.6, 12.4, -3.1), (1.15, 1.15, .6), n=8), 0))
        F.append((_roer(_bez([p(-22.5, -4, -2.), p(-26, -6, -3), p(-27.5, -5, -9), p(-25.2, -4.6, -11)], 20), .55, 8), 0)); F.append((_kugle(p(-25.2, -6., -11.5), (2.3, 6.2, 1.6), s * -.32, 12), 1))
        b = np.r_[_bez([p(36., 12., -10.), p(36.6, 11.8, -30.), p(36., 11., -62.), p(35., 10., -92.)], 40), _bez([p(35., 10., -92.), p(34.5, 9., -112.), p(33.5, -6., -126.), p(32., -26., -138.)], 26)[1:]]; B.append((_roer(b, np.r_[np.linspace(1.55, 1.15, 40), np.linspace(1.6, 2.3, 25)], 12, flad=1.4), 0))
        r = np.linspace(0, 1, 15)[:, None, None]; g = GLAS[::3][None] * r; n = g.shape[1]; g = g.reshape(-1, 2); z = _z(g[:, 0], g[:, 1]); N = np.c_[g / RB, np.ones(len(g))]; N /= np.linalg.norm(N, axis=1, keepdims=True); a = math.radians(6.); N = np.stack([s * (N[:, 0] * math.cos(a) + N[:, 2] * math.sin(a)), N[:, 1], N[:, 2] * math.cos(a) - N[:, 0] * math.sin(a)], 1)
        i, j = np.meshgrid(np.arange(14), np.arange(n), indexing='ij'); j2 = (j + 1) % n; T = np.r_[np.stack([i * n + j, (i + 1) * n + j, (i + 1) * n + j2], -1).reshape(-1, 3), np.stack([i * n + j, (i + 1) * n + j2, i * n + j2], -1).reshape(-1, 3)]
        G.append((_placer(np.c_[g, z], s).astype(np.float64), N.astype(np.float64), T.astype(np.int64), np.c_[g[:, 0] * s, g[:, 1], np.repeat(np.linspace(0, 1, 15), n)].astype(np.float64)))
    q = lambda y: tuple(_placer(np.array([[-23.5, y, _z(-23.5, y)]]), 1)[0]); a = q(8.); F.append((_roer(_bez([a, (6, 13.2, a[2] + 2.6), (-6, 13.2, a[2] + 2.6), (-a[0], a[1], a[2])], 40), .98, 12, flad=1.3), 0))                       # broen
    a = tuple(_placer(np.array([[-13., 21.2, _z(-13, 21.2)]]), 1)[0]); F.append((_roer(_bez([a, (9, 21.9, a[2] + 2.2), (-9, 21.9, a[2] + 2.2), (-a[0], a[1], a[2])], 40), .95, 12, flad=1.3), 0))                                     # svedbøjlen
    return _saml(F), _saml(B), G
# ---------------------------------------------------------------- trekanter til billede
@nb.njit(fastmath=True, cache=True)
def _raster(X, A, T, M, w, h, Z, O, D, side):
    """X = (n,3) skærm x, y og dybde (større = nærmere). A = (n,k) det, der skal fordeles ud over trekanten"""
    k = A.shape[1]
    for q in range(T.shape[0]):
        a, b, c = T[q, 0], T[q, 1], T[q, 2]; ax, ay, bx, by, cx, cy = X[a, 0], X[a, 1], X[b, 0], X[b, 1], X[c, 0], X[c, 1]; d = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
        if abs(d) < 1e-9: continue
        x0, x1, y0, y1 = max(0, int(min(ax, bx, cx) - .5)), min(w - 1, int(max(ax, bx, cx) + .5)), max(0, int(min(ay, by, cy) - .5)), min(h - 1, int(max(ay, by, cy) + .5)); d = 1 / d
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                px, py = x + .5, y + .5; v = ((px - ax) * (cy - ay) - (py - ay) * (cx - ax)) * d; u = ((bx - ax) * (py - ay) - (by - ay) * (px - ax)) * d; e = 1 - u - v
                if e < -1e-6 or u < -1e-6 or v < -1e-6: continue
                z = e * X[a, 2] + v * X[b, 2] + u * X[c, 2]
                if z <= Z[y, x]: continue
                Z[y, x] = z; D[y, x] = M[q] + 1
                for i in range(k): O[y, x, i] = e * A[a, i] + v * A[b, i] + u * A[c, i]
def drej(P):
    """brille-mm -> kamera"""
    a, b, c = (math.radians(P.get(k, 0.)) for k in ('yaw', 'pitch', 'roll')); Y = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); X = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]]); Z = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]]); return Z @ X @ Y
def ud(V, P, R):
    q = V @ R.T; f = AFS / np.maximum(AFS - q[:, 2], 40); return np.stack([P['x'] + P['s'] * q[:, 0] * f, P['y'] - P['s'] * q[:, 1] * f, q[:, 2]], 1)
# ---------------------------------------------------------------- lyset
@functools.lru_cache(6)
def rum(navn, slor):
    """HDRI til genskin, sløret så guldet er børstet"""
    I = cv2.imread(HD + navn + '.hdr', cv2.IMREAD_UNCHANGED); assert I is not None, HD + navn; I = cv2.resize(I[..., ::-1].astype(f32), (512, 256), interpolation=cv2.INTER_AREA); I = np.minimum(I, np.percentile(I, 99.7)); q = np.concatenate([I[:, -64:], I, I[:, :64]], 1); q = cv2.GaussianBlur(q, (0, 0), slor); I = q[:, 64:-64]; return (I / np.percentile(I, 92)).astype(f32)
@nb.njit(fastmath=True, cache=True)
def _guld(N, D, X, Y, E, dreje, S, tone, F, w0, h0, fl):
    """genskin i metal: retningen ud i rummet, og den nære verden (S) bagved i kanterne"""
    h, w = D.shape; eh, ew = E.shape[:2]; sh, sw = S.shape[:2]
    for i in range(h):
        for j in range(w):
            if D[i, j] == 0: continue
            nx, ny, nz = N[i, j, 0], N[i, j, 1], N[i, j, 2]; l = 1 / math.sqrt(nx * nx + ny * ny + nz * nz + 1e-12); nx *= l; ny *= l; nz *= l
            if nz < 0: nx, ny, nz = -nx, -ny, -nz
            vx, vy = (X[j] - w0) / 2600., (h0 - Y[i]) / 2600.; vz = 1 / math.sqrt(1 + vx * vx + vy * vy); vx *= -vz; vy *= -vz; d = nx * vx + ny * vy + nz * vz; rx, ry, rz = 2 * d * nx - vx, 2 * d * ny - vy, 2 * d * nz - vz
            u = (math.atan2(rx, rz) / (2 * math.pi) + .5 + dreje) % 1. * ew; v = (.5 - math.asin(max(-1., min(1., ry))) / math.pi) * (eh - 1); a = int(u) % ew; b = min(eh - 1, int(v)); a2 = (a + 1) % ew; b2 = min(eh - 1, b + 1); fu = u - int(u); fv = v - int(v)
            fr = (1 - max(0., d)) ** 5; sx = min(sw - 1, max(0, int((X[j] + rx * 700) * sw / 1080.))); sy = min(sh - 1, max(0, int((Y[i] - ry * 700) * sh / 1920.))); k = .30 + .5 * max(0., -rz)
            for c in range(3):
                e = (E[b, a, c] * (1 - fu) + E[b, a2, c] * fu) * (1 - fv) + (E[b2, a, c] * (1 - fu) + E[b2, a2, c] * fu) * fv
                if D[i, j] == 1: g = fl[c] + (1 - fl[c]) * fr; F[i, j, c] = g * (e * tone[c] * (1 - k * .6) + 1.7 * k * S[sy, sx, c])
                else: F[i, j, c] = .16 * e * tone[c] + .75 * S[sy, sx, c] * (.6 + .4 * d) + fr * .5 * e * tone[c]                                 # silikonen lader lyset gå igennem
GULDF = f32((1.0, .74, .36))
def metal(V, N, T, M, P, R, S, tone, sol, navn, ss=2, guld=GULDF):
    """stellet som (lineær farve forudganget, alfa) i et udsnit: F, A, x0, y0"""
    X = ud(V, P, R); m = 3; x0, y0 = max(0, int(X[:, 0].min()) - m), max(0, int(X[:, 1].min()) - m); x1, y1 = min(W, int(X[:, 0].max()) + m), min(H, int(X[:, 1].max()) + m)
    if x1 <= x0 + 1 or y1 <= y0 + 1: return None
    w, h = (x1 - x0) * ss, (y1 - y0) * ss; Q = X.copy(); Q[:, 0] = (Q[:, 0] - x0) * ss; Q[:, 1] = (Q[:, 1] - y0) * ss; Z = np.full((h, w), -1e9); O = np.zeros((h, w, 3)); D = np.zeros((h, w), np.int64); _raster(Q, (N @ R.T).astype(np.float64), T, M, w, h, Z, O, D, 0)
    F = np.zeros((h, w, 3), f32); _guld(O.astype(f32), D, (np.arange(w) + .5) / ss + x0, (np.arange(h) + .5) / ss + y0, rum(navn, 1.6), sol, S, f32(tone), F, 540., 960., guld); A = (D > 0).astype(f32)
    if ss > 1: F = cv2.resize(F, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); A = cv2.resize(A, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    return F, A, x0, y0
@functools.lru_cache(1)
def _snavs():
    """fedtede fingre og støv på glasset"""
    r = np.random.default_rng(4); Q = np.zeros((600, 1400), f32)
    for _ in range(420): cv2.circle(Q, (int(r.integers(0, 1400)), int(r.integers(0, 600))), int(r.choice([1, 1, 1, 2])), float(r.uniform(.2, .9)), -1, cv2.LINE_AA)
    for _ in range(26): x, y = r.integers(0, 1400), r.integers(0, 600); a = r.uniform(0, 3.1); l = r.uniform(20, 70); cv2.line(Q, (int(x), int(y)), (int(x + l * math.cos(a)), int(y + l * math.sin(a))), float(r.uniform(.05, .2)), 1, cv2.LINE_AA)
    return cv2.GaussianBlur(Q, (0, 0), .8)
def glas(I, skarp, S, P, R, tone, sol, navn, styrke=1., spejl=1., tone2=None, spec=1., dug=None, x_=None):
    """de to glas lægges på I. skarp = et billede eller (venstre, højre). styrke = forstørrelsen, dug = 0-1 hvor dugget hvert glas er"""
    for k, (V, N, T, U) in enumerate(form()[2]):
        X = ud(V, P, R); x0, y0 = max(0, int(X[:, 0].min()) - 1), max(0, int(X[:, 1].min()) - 1); x1, y1 = min(W, int(X[:, 0].max()) + 2), min(H, int(X[:, 1].max()) + 2)
        if x1 <= x0 + 1 or y1 <= y0 + 1: continue
        w, h = x1 - x0, y1 - y0; Q = X.copy(); Q[:, 0] -= x0; Q[:, 1] -= y0; Z = np.full((h, w), -1e9); O = np.zeros((h, w, 6)); D = np.zeros((h, w), np.int64); _raster(Q, np.c_[U, (N @ R.T)], T, np.zeros(len(T), np.int64), w, h, Z, O, D, 0); O = O.astype(f32); a = (D > 0).astype(f32)
        if not a.any(): continue
        a = cv2.GaussianBlur(a, (0, 0), .6); u, v, ro = O[..., 0], O[..., 1], O[..., 2]; c = ud(np.array([[36. * (-1 if k == 0 else 1), -1., -2.]]), P, R)[0]; yy, xx = np.mgrid[y0:y1, x0:x1].astype(f32); xx += .5; yy += .5
        W_ = skarp[k] if isinstance(skarp, (tuple, list)) else skarp; f = 1 - .07 * styrke - .05 * styrke * ro ** 4; mx, my = c[0] + (xx - c[0]) * f, c[1] + (yy - c[1]) * f; C = np.empty((h, w, 3), f32); sk = W_.shape[1] / W
        for q in range(3): e = 1 + (q - 1) * .006 * ro ** 3; C[..., q] = cv2.remap(W_[..., q], ((c[0] + (mx - c[0]) * e) * sk - .5).astype(f32), ((c[1] + (my - c[1]) * e) * sk - .5).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        tt = tone2 if tone2 is not None and k == 1 else tone; g = np.clip((v + 24) / 46, 0, 1)[..., None]; T_ = f32(tt[1]) * (1 - g) + f32(tt[0]) * g; C = C * T_ * (1 - .34 * np.clip(ro - .90, 0, .1)[..., None] / .1)
        if dug is not None and dug[k] > 0: m = bl(S, w, h, x0, y0); d = dug[k]; C = C * (1 - .92 * d) + (m * .7 + .10) * .92 * d
        n = O[..., 3:6]; n = n / np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-6); E = rum(navn, 1.); rx, ry, rz = 2 * n[..., 2] * n[..., 0], 2 * n[..., 2] * n[..., 1], 2 * n[..., 2] ** 2 - 1; eu = ((np.arctan2(rx, rz) * 1.7 / (2 * np.pi) + .5 + sol) % 1. * 512).astype(f32); ev = ((.5 - np.arcsin(np.clip(ry * 1.3, -1, 1)) / np.pi) * 255).astype(f32)
        re = cv2.remap(E, eu, ev, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); fr = (.030 + .5 * (1 - np.clip(n[..., 2], 0, 1)) ** 4)[..., None]; off = 34 * math.sin(2 * math.pi * sol * 1.0) + P.get('yaw', 0) * .9 - 6; d1 = u * .82 + v * .57 - off; gb = np.clip((v + 20) / 34, 0, 1) * (.058 * np.clip((8.5 - np.abs(d1)) / 4.5, 0, 1) + .045 * np.clip((2.2 - np.abs(d1 + 13.5)) / 1.6, 0, 1)); C = C + spec * (.16 * fr * np.minimum(re, 6) + gb[..., None] * (.45 + 1.1 * float(S.mean()))) * f32((.80, 1., .94))
        sn = cv2.remap(_snavs(), ((u + 33 + 68 * k) * 10).astype(f32), ((30 - v) * 10).astype(f32), cv2.INTER_LINEAR); C = C + (sn * .05 * (.15 + C.mean(2)))[..., None]
        kant = np.exp(-((ro - .985) / .012) ** 2)[..., None]; C = C + kant * (.10 + .8 * bl(S, w, h, x0, y0)) * f32((.6, 1., .85)) * .5
        I[y0:y1, x0:x1] = I[y0:y1, x0:x1] * (1 - a[..., None]) + C * a[..., None]
    return I
def bl(S, w, h, x0, y0): sh, sw = S.shape[:2]; M = f32([[sw / W, 0, x0 * sw / W], [0, sh / H, y0 * sh / H]]); return cv2.warpAffine(S, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def over(I, q, k=1.):
    if q is None: return I
    F, A, x, y = q; h, w = A.shape; I[y:y + h, x:x + w] = I[y:y + h, x:x + w] * (1 - A[..., None] * k) + F * k; return I
def _bloed(q, s):
    if q is None or s < .4: return q
    F, A, x, y = q; m = int(s * 3) + 2; F = cv2.copyMakeBorder(F, m, m, m, m, cv2.BORDER_CONSTANT); A = cv2.copyMakeBorder(A, m, m, m, m, cv2.BORDER_CONSTANT); F, A = cv2.GaussianBlur(F, (0, 0), s), cv2.GaussianBlur(A, (0, 0), s); a, b = max(0, -(x - m)), max(0, -(y - m)); x2, y2 = x - m + a, y - m + b; F, A = F[b:, a:], A[b:, a:]; return F[:H - y2, :W - x2], A[:H - y2, :W - x2], x2, y2
def saet(I, skarp, P, t=0., tone=GROEN, sol=0., rumtone=(1., .95, .88), rumlys=.85, navn='studio_small_09', S=None, glasP=None, **k):
    """I = den slørede verden (bliver ændret), skarp = den skarpe. Giver billedet med brillen på"""
    R = drej(P); S = cv2.resize(I, (54, 96), interpolation=cv2.INTER_AREA) if S is None else S; S = cv2.GaussianBlur(S, (0, 0), 2.2); fo, ba, _ = form(); rt = f32(rumtone) * rumlys; ss = 2 if P['s'] < 15 else 1
    over(I, _bloed(metal(*ba, P, R, S, rt * .8, sol, navn, 1), max(.8, P['s'] * .42)))
    glas(I, skarp, S, P, R, tone, sol, navn, **k); return over(I, metal(*fo, P, R, S, rt, sol, navn, 2 if P['s'] < 24 else 1))

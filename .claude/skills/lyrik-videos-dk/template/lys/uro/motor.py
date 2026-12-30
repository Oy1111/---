"""URET: rigtigt metal i kode. Hver del har farve, form (normaler), ruhed, børstning og højde, og hele billedet får lys til sidst.

    D = Del.hent('viser_mig')                       en del fra smed.py (ligger som .npy i ROD/dele, deles af alle processer)
    R = Ramme(kam)                                  et tomt billede. kam = Kam(x, y, hc, rot, midt=(540, 1180)): kameraet i urets mål
    R.tegn(D, x, y, rot, z, skygge=(højde, blødhed, styrke))
    L = R.lys(lamper, himmel)                       lineært lys -> lys.fremkald()

Kameraet er et rigtigt perspektiv: en ting i højden z bliver F / (hc - z) gange så stor. Derfor kan man køre ned gennem hullet i skiven uden klip."""
import os, sys, math, functools, numpy as np, cv2, numba as nb
HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [os.path.join(HER, '..')]
ROD = os.environ.get('ROD', os.getcwd()); DELE = os.path.join(ROD, 'dele')
cv2.setNumThreads(1); f32 = np.float32; W, H = 1080, 1920; F = 1800.


class Del:
    """C = farve·alfa + alfa · N = nx, ny, ruhed, metal · T = børstning (cos2, sin2), luft, eget lys. Alt er ganget med alfa. o = pixel pr. mål"""
    def __init__(s, P, o, ax, ay): s.P, s.o, s.ax, s.ay = P, o, ax, ay
    @staticmethod
    def gem(navn, C, N, T, o, ax, ay):
        os.makedirs(DELE, exist_ok=True); n = 0
        while True:
            for k, q in zip('CNT', (C, N, T)): np.save(f'{DELE}/{navn}_{k}{n}.npy', np.ascontiguousarray(q.astype(f32)))
            np.save(f'{DELE}/{navn}_A{n}.npy', np.ascontiguousarray(C[..., 3].astype(f32))); n += 1
            if min(C.shape[:2]) < 24 or n > 5: break
            z = (max(1, C.shape[1] // 2), max(1, C.shape[0] // 2)); C, N, T = [cv2.resize(q, z, interpolation=cv2.INTER_AREA) for q in (C, N, T)]
        np.save(f'{DELE}/{navn}_i.npy', np.array([n, o, ax, ay], float))
    @staticmethod
    @functools.lru_cache(200)
    def hent(navn):
        n, o, ax, ay = np.load(f'{DELE}/{navn}_i.npy'); P = [[np.load(f'{DELE}/{navn}_{k}{i}.npy', mmap_mode='r') for k in 'CNTA'] for i in range(int(n))]; return Del(P, o, ax, ay)


class Kam:
    """x, y = det sted i urets mål, der ligger i midt på skærmen. hc = kameraets højde over skiven (z = 0). rot i grader"""
    def __init__(s, x, y, hc, rot=0., midt=(540., 1180.)): s.x, s.y, s.hc, s.rot, s.midt = x, y, hc, rot, midt
    def sk(s, z=0.): return F / max(1., s.hc - z)
    def pkt(s, x, y, z=0.): k = s.sk(z); a = math.radians(s.rot); c, q = math.cos(a), math.sin(a); dx, dy = (x - s.x) * k, (y - s.y) * k; return s.midt[0] + c * dx - q * dy, s.midt[1] + q * dx + c * dy
    def mat(s, D, x, y, rot, z, sx=1., sy=1.):
        """pixel i delen -> pixel på skærmen"""
        k = s.sk(z) / D.o; a, b = math.radians(rot), math.radians(s.rot); R = np.array([[math.cos(b), -math.sin(b)], [math.sin(b), math.cos(b)]]) @ np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]) @ np.diag([sx, sy]) * k
        px, py = s.pkt(x, y, z); return np.hstack([R, np.array([[px], [py]]) - R @ np.array([[D.ax], [D.ay]])])


@nb.njit(fastmath=True, cache=True)
def _over(C, N, T, Z, V, c, n, t, z, co, si, c2, s2, x0, y0, fr, fg, fb, al, em):
    h, w = c.shape[:2]
    for i in range(h):
        for j in range(w):
            a = c[i, j, 3] * al
            if a <= .002: continue
            k = 1 - a; y = i + y0; x = j + x0
            C[y, x, 0] = C[y, x, 0] * k + c[i, j, 0] * al * fr; C[y, x, 1] = C[y, x, 1] * k + c[i, j, 1] * al * fg; C[y, x, 2] = C[y, x, 2] * k + c[i, j, 2] * al * fb
            nx = n[i, j, 0] * al; ny = n[i, j, 1] * al
            N[y, x, 0] = N[y, x, 0] * k + co * nx - si * ny; N[y, x, 1] = N[y, x, 1] * k + si * nx + co * ny; N[y, x, 2] = N[y, x, 2] * k + n[i, j, 2] * al; N[y, x, 3] = N[y, x, 3] * k + n[i, j, 3] * al
            tx = t[i, j, 0] * al; ty = t[i, j, 1] * al
            T[y, x, 0] = T[y, x, 0] * k + c2 * tx - s2 * ty; T[y, x, 1] = T[y, x, 1] * k + s2 * tx + c2 * ty; T[y, x, 2] = T[y, x, 2] * k + t[i, j, 2] * al; T[y, x, 3] = T[y, x, 3] * k + t[i, j, 3] * al * em
            Z[y, x] = Z[y, x] * k + z * a; V[y, x] = V[y, x] * k + a


@nb.njit(fastmath=True, cache=True)
def _env(E, l, rx, ry):
    m = E.shape[1] - 1; r2 = rx * rx + ry * ry
    if r2 > .98: q = math.sqrt(.98 / r2); rx *= q; ry *= q
    fx = (rx * .5 + .5) * m; fy = (ry * .5 + .5) * m; x = int(fx); y = int(fy); x = min(max(x, 0), m - 1); y = min(max(y, 0), m - 1); a = fx - x; b = fy - y; fl = min(max(l, 0.), E.shape[0] - 1.001); q = int(fl); g = fl - q
    r0 = 0.; r1 = 0.; r2_ = 0.
    for u in range(2):
        gu = g if u else 1 - g
        for v in range(4):
            yy = y + (v >> 1); xx = x + (v & 1); wv = (a if v & 1 else 1 - a) * (b if v >> 1 else 1 - b) * gu
            r0 += E[q + u, yy, xx, 0] * wv; r1 += E[q + u, yy, xx, 1] * wv; r2_ += E[q + u, yy, xx, 2] * wv
    return r0, r1, r2_


@nb.njit(fastmath=True, cache=True)
def _lys(C, N, T, V, LA, E, ex, ey, amb, cx, cy, O):
    h, w = V.shape; nl_ = LA.shape[0]
    for i in range(h):
        for j in range(w):
            nx = N[i, j, 0]; ny = N[i, j, 1]; q = nx * nx + ny * ny
            if q > .96: k = math.sqrt(.96 / q); nx *= k; ny *= k; q = .96
            nz = math.sqrt(1 - q); ru = min(max(N[i, j, 2], .04), 1.); me = N[i, j, 3]; r = C[i, j, 0]; g = C[i, j, 1]; b = C[i, j, 2]; sh = V[i, j]; ao = T[i, j, 2] * (.45 + .55 * sh); em = T[i, j, 3]
            vx = (cx - j) / 2600.; vy = (cy - i) / 2600.; iv = 1 / math.sqrt(vx * vx + vy * vy + 1); vx *= iv; vy *= iv; vz = iv
            tx2 = T[i, j, 0]; ty2 = T[i, j, 1]; an = math.sqrt(tx2 * tx2 + ty2 * ty2)
            if an > .02: ph = .5 * math.atan2(ty2, tx2); tx = math.cos(ph); ty = math.sin(ph)
            else: tx = 1.; ty = 0.
            bx = -ty; by = tx; nv = nx * vx + ny * vy + nz * vz; nv = max(nv, .05)
            fr0 = .04 * (1 - me) + r * me; fg0 = .04 * (1 - me) + g * me; fb0 = .04 * (1 - me) + b * me; fs = (1 - nv) ** 5 * (1 - ru) * .6
            o0 = 0.; o1 = 0.; o2 = 0.
            # himlen over bordet, spejlet i metallet
            if me > .02 or ru < .5:
                if an > .1:
                    s0 = 0.; s1 = 0.; s2 = 0.; ws = 0.
                    for u in range(-3, 4):
                        d = u * .11 * an; ww = math.exp(-u * u * .16); mx = nx + bx * d; my = ny + by * d; mz = nz; im = 1 / math.sqrt(mx * mx + my * my + mz * mz); mx *= im; my *= im; mz *= im
                        e = 2 * (mx * vx + my * vy + mz * vz); a0, a1, a2 = _env(E, ru * 6., e * mx - vx + ex, e * my - vy + ey); s0 += a0 * ww; s1 += a1 * ww; s2 += a2 * ww; ws += ww
                    s0 /= ws; s1 /= ws; s2 /= ws
                else:
                    e = 2 * nv; s0, s1, s2 = _env(E, ru * 6., e * nx - vx + ex, e * ny - vy + ey)
                o0 += s0 * (fr0 + (1 - fr0) * fs) * ao; o1 += s1 * (fg0 + (1 - fg0) * fs) * ao; o2 += s2 * (fb0 + (1 - fb0) * fs) * ao
            df = 1 - me; up = .55 + .45 * nz
            o0 += r * df * amb[0] * ao * up; o1 += g * df * amb[1] * ao * up; o2 += b * df * amb[2] * ao * up
            for l in range(nl_):
                dx = LA[l, 0] - j; dy = LA[l, 1] - i; dz = LA[l, 2]; r2 = dx * dx + dy * dy + dz * dz; il = 1 / math.sqrt(r2); dx *= il; dy *= il; dz *= il; nl = nx * dx + ny * dy + nz * dz
                if nl <= 0: continue
                fa = LA[l, 6]; at = fa * fa / (r2 + .15 * fa * fa) * (sh if LA[l, 7] > 0 else .6 + .4 * sh)
                hx = dx + vx; hy = dy + vy; hz = dz + vz; ih = 1 / math.sqrt(hx * hx + hy * hy + hz * hz); hx *= ih; hy *= ih; hz *= ih; nh = nx * hx + ny * hy + nz * hz
                al = max(ru, .13) ** 2; ax = al * (1 - .85 * an) + .002; ay = al * (1 + 5 * an); th = tx * hx + ty * hy; bh = bx * hx + by * hy; q = (th / ax) ** 2 + (bh / ay) ** 2 + nh * nh; D = 1 / (3.1416 * ax * ay * q * q); sp = min(D * .25 / max(nv, .25), 14.) * nl * at; df_ = nl * at * df
                o0 += LA[l, 3] * (r * df_ + sp * fr0); o1 += LA[l, 4] * (g * df_ + sp * fg0); o2 += LA[l, 5] * (b * df_ + sp * fb0)
            O[i, j, 0] = o0 + r * em; O[i, j, 1] = o1 + g * em; O[i, j, 2] = o2 + b * em


class Ramme:
    def __init__(s, kam, w=W, h=H):
        s.k, s.w, s.h = kam, w, h; s.C = np.zeros((h, w, 4), f32); s.N = np.zeros((h, w, 4), f32); s.T = np.zeros((h, w, 4), f32); s.Z = np.full((h, w), -2000., f32); s.V = np.ones((h, w), f32); s.N[..., 2] = .8; s.T[..., 2] = 1; s.lampe = (300., 500., 1500.)
    def bund(s, M, z=-140.):
        """et ægte materiale som bund (lys.Mat, der allerede er lagt ud på en stor flade): følger kameraet"""
        D, o = M; k = s.k.sk(z) / o; a = math.radians(s.k.rot); px, py = s.k.pkt(0, 0, z); A = f32([[k * math.cos(a), -k * math.sin(a), px], [k * math.sin(a), k * math.cos(a), py]]); g = lambda q: cv2.warpAffine(q, A, (s.w, s.h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        c, n = g(D[0]), g(D[1]); s.C[..., :3] = c[..., :3]; s.N[..., 0] = math.cos(a) * n[..., 0] - math.sin(a) * n[..., 1]; s.N[..., 1] = math.sin(a) * n[..., 0] + math.cos(a) * n[..., 1]; s.N[..., 2] = n[..., 2]; s.N[..., 3] = 0; s.T[..., :2] = 0; s.T[..., 2] = c[..., 3]; s.Z[:] = z
    def skyg(s, D, M, hoej, blod, st, al=1., sx=0., sy=0.):
        """skyggen, delen kaster på alt, der allerede ligger der. hoej = hvor højt den svæver over det (i urets mål)"""
        k = abs(np.linalg.det(M[:, :2])) ** .5 * D.o; px, py = M[:, :2] @ np.array([D.ax, D.ay]) + M[:, 2]; lx, ly, lz = s.lampe; dx, dy = [(q - l) / lz * hoej * k + e for q, l, e in ((px, lx, sx), (py, ly, sy))]; q = 4; A = np.vstack([M, [0, 0, 1]]); A = np.diag([1 / q, 1 / q, 1]) @ np.array([[1, 0, dx], [0, 1, dy], [0, 0, 1.]]) @ A
        e = abs(np.linalg.det(A[:2, :2])) ** .5; n = min(len(D.P) - 1, max(0, int(math.floor(math.log2(1 / max(e, 1e-6)) + .3)))); u = 2. ** n; A = A @ np.array([[u, 0, u / 2 - .5], [0, u, u / 2 - .5], [0, 0, 1.]]); a = cv2.warpAffine(D.P[n][3], A[:2].astype(f32), (s.w // q, s.h // q), flags=cv2.INTER_LINEAR); b = blod * k / q
        if b > .4: a = cv2.GaussianBlur(a, (0, 0), b)
        s.V *= 1 - st * al * cv2.resize(a, (s.w, s.h), interpolation=cv2.INTER_LINEAR)
    def tegn(s, D, x=0., y=0., rot=0., z=0., skygge=None, sx=1., sy=1., al=1., farve=(1., 1., 1.), em=1., maske=None, slor=0., blur=0., ekstra=1.):
        """slor = grader, delen drejer i løbet af billedet (bevægelsessløring). maske = funktion(x-gitter, y-gitter) -> 0-1. blur = uskarp i px. ekstra = større end perspektivet"""
        if isinstance(D, str): D = Del.hent(D)
        if al <= .003: return
        M = s.k.mat(D, x, y, rot, z, sx, sy)
        if ekstra != 1: c = M[:, :2] @ np.array([D.ax, D.ay]) + M[:, 2]; M[:, :2] *= ekstra; M[:, 2] = c - M[:, :2] @ np.array([D.ax, D.ay])
        if skygge: s.skyg(D, M, *skygge, al=al)
        h0, w0 = D.P[0][0].shape[:2]; Q = M[:, :2] @ np.array([[0, w0, 0, w0], [0, 0, h0, h0]]) + M[:, 2:]; m = 3 + int(3 * blur)
        if slor: r = max(np.hypot(*(np.array([[0, w0, 0, w0], [0, 0, h0, h0]]) - np.array([[D.ax], [D.ay]])))) * abs(np.linalg.det(M[:, :2])) ** .5; c = M[:, :2] @ np.array([D.ax, D.ay]) + M[:, 2]; Q = np.array([[c[0] - r, c[0] + r], [c[1] - r, c[1] + r]])
        x0, y0, x1, y1 = max(0, int(Q[0].min()) - m), max(0, int(Q[1].min()) - m), min(s.w, int(Q[0].max()) + m + 1), min(s.h, int(Q[1].max()) + m + 1)
        if x1 <= x0 or y1 <= y0: return
        n_ = 1 if not slor else int(min(24, max(2, math.ceil(abs(slor) / 1.0)))); S = None
        for i in range(n_):
            d = 0. if n_ == 1 else slor * ((i + .5) / n_ - .5); Mi = s.k.mat(D, x, y, rot + d, z, sx, sy) if n_ > 1 else M; e = abs(np.linalg.det(Mi[:, :2])) ** .5; n = min(len(D.P) - 1, max(0, int(math.floor(math.log2(1 / max(e, 1e-6)) + .35)))); u = 2. ** n; A = np.vstack([Mi, [0, 0, 1]]) @ np.array([[u, 0, u / 2 - .5], [0, u, u / 2 - .5], [0, 0, 1.]]); A[0, 2] -= x0; A[1, 2] -= y0; R = [cv2.warpAffine(q, A[:2].astype(f32), (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR) for q in D.P[n][:3]]
            if n_ > 1: v = math.radians(d); c, q = math.cos(v), math.sin(v); a, b = R[1][..., 0].copy(), R[1][..., 1].copy(); R[1][..., 0], R[1][..., 1] = c * a - q * b, q * a + c * b; S = R if S is None else [a_ + b_ for a_, b_ in zip(S, R)]
            else: S = R
        if n_ > 1: S = [q / n_ for q in S]
        if blur > .4: S = [cv2.GaussianBlur(q, (0, 0), blur) for q in S]
        if maske is not None: yy, xx = np.mgrid[y0:y1, x0:x1].astype(f32); g = maske(xx, yy)[..., None]; S = [q * g for q in S]
        a = math.radians(rot + s.k.rot); sg = -1. if sx * sy < 0 else 1.; _over(s.C, s.N, s.T, s.Z, s.V, S[0], S[1] if sg > 0 else S[1] * f32([-1, 1, 1, 1]), S[2], float(z), math.cos(a), math.sin(a), math.cos(2 * a), math.sin(2 * a), x0, y0, *[float(q) for q in farve], float(al), float(em))
    def lys(s, lamper, E, ex=0., ey=0., amb=(.03, .04, .07)):
        """lamper = [(x, y, højde, (r, g, b), styrke, rækkevidde, skygge)]"""
        LA = f32([[l[0], l[1], l[2], *[c * l[4] for c in l[3]], l[5], l[6]] for l in lamper if l[4] > .001] or [[0, 0, 1, 0, 0, 0, 1, 0]]); O = np.empty((s.h, s.w, 3), f32); _lys(s.C, s.N, s.T, s.V, LA, E, ex, ey, f32(amb), s.w / 2, s.h / 2, O); return O


def dybde(L, Z, fok, k, maks=14.):
    """dybdesløring: alt, der ikke ligger i højden fok, bliver blødt"""
    c = np.minimum(np.abs(Z - fok) * k, maks); c = cv2.GaussianBlur(c, (0, 0), 3)
    if c.max() < .7: return L
    h, w = L.shape[:2]; q = cv2.resize(L, (w // 2, h // 2), interpolation=cv2.INTER_AREA); b1 = cv2.GaussianBlur(L, (0, 0), 2.2); b2 = cv2.resize(cv2.GaussianBlur(q, (0, 0), 3.), (w, h), interpolation=cv2.INTER_LINEAR); b3 = cv2.resize(cv2.GaussianBlur(q, (0, 0), 7.), (w, h), interpolation=cv2.INTER_LINEAR)
    a = np.clip(c / 2.2, 0, 1)[..., None]; b = np.clip((c - 2.2) / 3.8, 0, 1)[..., None]; d = np.clip((c - 6) / 8, 0, 1)[..., None]; O = L + (b1 - L) * a; O += (b2 - O) * b; O += (b3 - O) * d; return O


def himmel(bl):
    """det, metallet spejler: loftet over bordet som en rund skive (midten = lige op). bl = [(x, y, b, h, grader, blødhed, (r, g, b))]. Giver syv grader af uskarphed"""
    n = 129; y, x = np.mgrid[0:n, 0:n].astype(f32) / (n - 1) * 2 - 1; r = np.hypot(x, y); E = np.zeros((n, n, 3), f32) + f32((.012, .016, .028)) + (.05 * np.clip(r, 0, 1) ** 3)[..., None] * f32((.6, .75, 1.1))
    for px, py, b, h, g, s, c in bl:
        a = math.radians(g); u = (x - px) * math.cos(a) + (y - py) * math.sin(a); v = -(x - px) * math.sin(a) + (y - py) * math.cos(a); q = lambda z, m: 1 / (1 + np.exp(np.clip((np.abs(z) - m) / s, -40, 40))); E += (q(u, b / 2) * q(v, h / 2))[..., None] * f32(c)
    return np.stack([E if i == 0 else cv2.GaussianBlur(E, (0, 0), (0, 1.6, 4, 8, 14, 22, 32)[i], borderType=cv2.BORDER_REPLICATE) for i in range(7)]).astype(f32)

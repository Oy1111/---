"""LEDNINGEN: ét langt hvidt kabel hen over rigtigt denim, set lige oppefra. Kablet er en rund ledning (normaler, glans, kontaktskygge, kryds over og under),
der kan stramme sig fra slapt til enhver figur. Broderi og stikninger lægges tråd for tråd. Fotos og film kan bleges ned i stoffet. Ting fra fotostudiet ligger over eller under kablet.
Bygger på motoren i kuffert/kode/motor.py (ting i seks lys, lampe, kamera, filmkurve). Mål i enheder: 100 = 1 cm, og billedet er 1080 x 1920 ved zoom 1. SK=.5 giver hurtige prøvebilleder.
    G = Scene(t, Kam(x, y, z, r), lampe)     G.kabel(P, z=0)     G.traade(T, p=1)     G.bleg(billede, x, y, b)     G.saet('ipod', x, y, sk, under=False)     I = G.lys()"""
import os, sys, math, functools, numpy as np, cv2
HER = os.path.dirname(os.path.realpath(__file__)); os.environ.setdefault('SKI', os.path.join(HER, '..', '..', 'ting')); sys.path.insert(0, os.path.join(HER, '..', 'kuffert', 'kode'))
from motor import *
import motor as mo
from numba import njit
HENT = os.environ.get('LYS_HENT', os.path.join(ROD, '..', 'hent')); FLISE = 1651.; FOLD = 6604.          # denim: én flise er 1651 enheder, og folderne gentager sig for hver 6604. Verden gentager sig, når D er et helt antal gange FOLD
# ---------------------------------------------------------------- stoffet
@functools.lru_cache(4)
def _stof(navn):
    """[(farve+ruhed uint8, normal+ao+højde uint8), ...] i halverede størrelser"""
    f = os.path.join(ROD, f'stof_{navn}.npz')
    if not os.path.exists(f):
        L = lambda k, m: cv2.resize(cv2.imread(f'{HENT}/t/{navn}_{k}.jpg', m), (4096, 4096), interpolation=cv2.INTER_AREA); A = np.dstack([L('diff', 1)[..., ::-1], L('rough', 0)]); n = L('nor', 1)[..., ::-1]; B = np.dstack([n[..., 0], 255 - n[..., 1], L('ao', 0), L('disp', 0)]); D = {}
        for m in range(5): D[f'A{m}'], D[f'B{m}'] = A, B; A, B = (cv2.resize(q, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for q in (A, B))
        np.savez(f + '.%d.npz' % os.getpid(), **D); os.replace(f + '.%d.npz' % os.getpid(), f)
    d = np.load(f); return [(d[f'A{m}'], d[f'B{m}']) for m in range(5)]
@functools.lru_cache(2)
def _folder(n=1024):
    """store bløde folder i tøjet: (hældning x, y, højde). Gentager sig for hver FOLD enheder"""
    h = stoej(n, 21, 4, 3) ** 1.2; r = stoej(n, 5, 3, 2); y, x = np.mgrid[0:n, 0:n].astype(f32) / n; w = .5 + .5 * np.sin(2 * pi * (2 * x + 3 * y) + 5.5 * r); h = .62 * h + .38 * w ** 3; h = cv2.GaussianBlur(np.tile(h, (3, 3)), (0, 0), 7)[n:2 * n, n:2 * n]; q = np.tile(h, (3, 3)); gx = cv2.Sobel(q, cv2.CV_32F, 1, 0, ksize=3)[n:2 * n, n:2 * n]; gy = cv2.Sobel(q, cv2.CV_32F, 0, 1, ksize=3)[n:2 * n, n:2 * n]; s = np.std(gx); return np.dstack([gx / s, gy / s, h]).astype(f32)
LUT = til_lin(np.arange(256, dtype=f32) / 255)
# ---------------------------------------------------------------- numba: kabel, tråd, lys
@njit(cache=True, fastmath=True)
def _kabel(P, R, U, BR, EM, ox, oy, naer, A, N2, UU, DD, SH, SC, EB):
    h, w = A.shape
    for i in range(len(P) - 1):
        if BR[i]: continue
        x0 = P[i, 0]; y0 = P[i, 1]; dx = P[i + 1, 0] - x0; dy = P[i + 1, 1] - y0; L2 = dx * dx + dy * dy
        if L2 < 1e-6: continue
        r = R[i]; RR = 2.5 * r; u = U[i]; il = 1 / math.sqrt(L2); a0 = max(0, int(min(x0, x0 + dx) - RR - r)); a1 = min(w, int(max(x0, x0 + dx) + RR + r) + 2); b0 = max(0, int(min(y0, y0 + dy) - RR - r)); b1 = min(h, int(max(y0, y0 + dy) + RR + r) + 2)
        for y in range(b0, b1):
            for x in range(a0, a1):
                px = x + .5 - x0; py = y + .5 - y0; t = (px * dx + py * dy) / L2; t = 0. if t < 0 else 1. if t > 1 else t; ex = px - t * dx; ey = py - t * dy; d = math.sqrt(ex * ex + ey * ey); egen = abs(UU[y, x] - u) < naer
                qx = px - ox * r; qy = py - oy * r; t2 = (qx * dx + qy * dy) / L2; t2 = 0. if t2 < 0 else 1. if t2 > 1 else t2; fx = qx - t2 * dx; fy = qy - t2 * dy; d2 = math.sqrt(fx * fx + fy * fy)
                if d2 < RR:
                    k = 1 - d2 / RR; k = 1 - .80 * k * math.sqrt(k) * 1.25
                    if k < .12: k = .12
                    if A[y, x] > 0 and not egen and k < SH[y, x]: SH[y, x] = k
                    if k < SC[y, x]: SC[y, x] = k
                if d < r + .5:
                    c = r - d + .5; c = 1. if c > 1 else c; v = (ex * -dy + ey * dx) * il / r; v = -.995 if v < -.995 else .995 if v > .995 else v
                    if A[y, x] <= 0 or egen:
                        if d < DD[y, x] or not egen: DD[y, x] = d; N2[y, x, 0] = -dy * il * v; N2[y, x, 1] = dx * il * v; UU[y, x] = u; EB[y, x] = EM[i]
                        if c > A[y, x]: A[y, x] = c
                    elif c > .5: A[y, x] = 1.; DD[y, x] = d; N2[y, x, 0] = -dy * il * v; N2[y, x, 1] = dx * il * v; UU[y, x] = u; SH[y, x] = 1.; EB[y, x] = EM[i]
@njit(cache=True, fastmath=True)
def _traad(S, R, C, alb, n, ru, sp, SC, ox, oy, dyb):
    """tråde: S (n,4) i pixel. Hver tråd er et lille rør med snoning"""
    h, w = ru.shape
    for i in range(len(S)):
        x0, y0, x1, y1 = S[i]; dx = x1 - x0; dy = y1 - y0; L2 = dx * dx + dy * dy
        if L2 < .01: continue
        r = R[i]; il = 1 / math.sqrt(L2); L = L2 * il; m = r * 1.6 + 1.5; a0 = max(0, int(min(x0, x1) - m)); a1 = min(w, int(max(x0, x1) + m) + 1); b0 = max(0, int(min(y0, y1) - m)); b1 = min(h, int(max(y0, y1) + m) + 1); g = .88 + .24 * ((i * 7919) % 97) / 97.
        for y in range(b0, b1):
            for x in range(a0, a1):
                px = x + .5 - x0; py = y + .5 - y0; t = (px * dx + py * dy) / L2; t = 0. if t < 0 else 1. if t > 1 else t; ex = px - t * dx; ey = py - t * dy; d = math.sqrt(ex * ex + ey * ey)
                if dyb > 0:
                    qx = ex - ox * r; qy = ey - oy * r; q = 1 - math.sqrt(qx * qx + qy * qy) / (r * 1.6 + 1.5)
                    if q > 0 and d >= r: k = 1 - dyb * q; SC[y, x] = min(SC[y, x], k)
                c = r - d + .5
                if c <= 0: continue
                c = 1. if c > 1 else c; v = (ex * -dy + ey * dx) * il / max(r, .7); v = -.94 if v < -.94 else .94 if v > .94 else v; tw = math.sin((t * L + 1.6 * v * r) / max(r, .8) * 1.5); e = 4 * t * (1 - t); nx = -dy * il * v + dx * il * ((t - .5) * .55 + .10 * tw); ny = dx * il * v + dy * il * ((t - .5) * .55 + .10 * tw); f = g * (.80 + .12 * tw + .20 * min(1., e * 3))
                for j in range(3): alb[y, x, j] = alb[y, x, j] * (1 - c) + C[i, j] * f * c
                n[y, x, 0] = n[y, x, 0] * (1 - c) + nx * c * .92; n[y, x, 1] = n[y, x, 1] * (1 - c) + ny * c * .92; ru[y, x] = ru[y, x] * (1 - c) + .40 * c; sp[y, x] = sp[y, x] * (1 - c) + 1.25 * c; SC[y, x] = SC[y, x] * (1 - c) + c
@njit(cache=True, fastmath=True)
def _afst(P, bred_, D, V):
    """afstand med fortegn til en polylinje (kun tæt på)"""
    h, w = D.shape
    for i in range(len(P) - 1):
        x0 = P[i, 0]; y0 = P[i, 1]; dx = P[i + 1, 0] - x0; dy = P[i + 1, 1] - y0; L2 = dx * dx + dy * dy
        if L2 < 1e-6: continue
        il = 1 / math.sqrt(L2); a0 = max(0, int(min(x0, x0 + dx) - bred_)); a1 = min(w, int(max(x0, x0 + dx) + bred_) + 1); b0 = max(0, int(min(y0, y0 + dy) - bred_)); b1 = min(h, int(max(y0, y0 + dy) + bred_) + 1)
        for y in range(b0, b1):
            for x in range(a0, a1):
                px = x + .5 - x0; py = y + .5 - y0; t = (px * dx + py * dy) / L2; t = 0. if t < 0 else 1. if t > 1 else t; ex = px - t * dx; ey = py - t * dy; d = math.sqrt(ex * ex + ey * ey)
                if d < abs(D[y, x]): s = ex * -dy + ey * dx; D[y, x] = d if s >= 0 else -d; V[y, x, 0] = -dy * il; V[y, x, 1] = dx * il
@njit(cache=True, fastmath=True)
def _belys(alb, n, ru, sp, emi, S, SK_, key, KL, KC, kx, ky, PT, SPOT, fald, x0, dx, out):
    """key = (x, y, h), KL farve. PT (m,8) = x, y, h, r, g, b, rækkevidde, glans: farvede lamper uden skygge. SPOT = lyspletter (h,w,3)"""
    h, w = ru.shape; lx, ly, lh = key
    for y in range(h):
        Y = x0 + (y + .5) * dx
        for x in range(w):
            X = x0 + (x + .5) * dx; nx = n[y, x, 0]; ny = n[y, x, 1]; q = 1 - nx * nx - ny * ny; nz = math.sqrt(q) if q > .01 else .1; ax = lx - X; ay = ly - Y; r2 = ax * ax + ay * ay + lh * lh; ir = 1 / math.sqrt(r2); a = (lh * lh / r2) ** fald; nd = (nx * ax + ny * ay + nz * lh) * ir; nd = 0. if nd < 0 else nd
            r = ru[y, x]; r = r * r; r = r * r + .0012; hx = ax * ir; hy = ay * ir; hz = lh * ir + 1; hl = 1 / math.sqrt(hx * hx + hy * hy + hz * hz); nh = (nx * hx + ny * hy + nz * hz) * hl; d = nh * nh * (r - 1) + 1; s = r / (d * d) * .0127 * sp[y, x] if nh > 0 else 0.
            s = min(s, 6.); sh = S[y, x] * SK_[y, x]; kd = (.60 * nz + .55 * max(0., nx * kx + ny * ky + nz * .55)) * (.30 + .70 * SK_[y, x]); c0 = c1 = c2 = 0.; g0 = g1 = g2 = 0.
            for i in range(len(PT)):
                bx = PT[i, 0] - X; by = PT[i, 1] - Y; bh = PT[i, 2]; b2 = bx * bx + by * by + bh * bh; ib = 1 / math.sqrt(b2); m = (nx * bx + ny * by + nz * bh) * ib
                if m <= 0: continue
                rk = PT[i, 6]; f = rk * rk / (b2 + rk * rk * .15); f = f * f if f < 1 else f; gx = bx * ib; gy = by * ib; gz = bh * ib + 1; gl = 1 / math.sqrt(gx * gx + gy * gy + gz * gz); gh = (nx * gx + ny * gy + nz * gz) * gl; e = gh * gh * (r - 1) + 1; z = min(4., r / (e * e) * .0127 * sp[y, x]) * PT[i, 7]; o = f * (.35 + .65 * SK_[y, x])
                c0 += PT[i, 3] * m * o; c1 += PT[i, 4] * m * o; c2 += PT[i, 5] * m * o; g0 += PT[i, 3] * z * o; g1 += PT[i, 4] * z * o; g2 += PT[i, 5] * z * o
            pz = nz * (.4 + .6 * SK_[y, x])
            out[y, x, 0] = alb[y, x, 0] * (KL[0] * a * sh * nd + KC[0] * kd + c0 + SPOT[y, x, 0] * pz) + KL[0] * a * sh * s + g0 + emi[y, x, 0]
            out[y, x, 1] = alb[y, x, 1] * (KL[1] * a * sh * nd + KC[1] * kd + c1 + SPOT[y, x, 1] * pz) + KL[1] * a * sh * s + g1 + emi[y, x, 1]
            out[y, x, 2] = alb[y, x, 2] * (KL[2] * a * sh * nd + KC[2] * kd + c2 + SPOT[y, x, 2] * pz) + KL[2] * a * sh * s + g2 + emi[y, x, 2]
@njit(cache=True, fastmath=True)
def _boelger(n, B, x0, dx):
    """ringe gennem stoffet. B (m,6) = x, y, radius nu, bredde, styrke, inderst"""
    h, w = n.shape[:2]
    for i in range(len(B)):
        cx, cy, R, b, s, _ = B[i]; a0 = max(0, int((cy - R - 3 * b - x0) / dx)); a1 = min(h, int((cy + R + 3 * b - x0) / dx) + 1)
        for y in range(a0, a1):
            Y = x0 + (y + .5) * dx - cy
            for x in range(w):
                X = x0 + (x + .5) * dx - cx; r = math.sqrt(X * X + Y * Y) + 1e-3; q = (r - R) / b
                if -3 < q < 3: g = s * q * math.exp(-q * q) * 1.9; n[y, x, 0] += g * X / r; n[y, x, 1] += g * Y / r
# ---------------------------------------------------------------- former
def cr(P, luk=False, tr=6.):
    """blød kurve gennem punkterne (Catmull-Rom), jævnt fordelt med tr enheder mellem hvert punkt"""
    P = np.asarray(P, np.float64); n = len(P); Q = np.vstack([P[-1], P, P[0], P[1]]) if luk else np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); U = []
    for i in range(n if luk else n - 1):
        a, b, c, d = Q[i:i + 4]; t0 = 0.; t1 = t0 + max(1e-6, np.hypot(*(b - a))) ** .5; t2 = t1 + max(1e-6, np.hypot(*(c - b))) ** .5; t3 = t2 + max(1e-6, np.hypot(*(d - c))) ** .5; t = np.linspace(t1, t2, 24, endpoint=False)[:, None]
        A1 = (t1 - t) / (t1 - t0) * a + (t - t0) / (t1 - t0) * b; A2 = (t2 - t) / (t2 - t1) * b + (t - t1) / (t2 - t1) * c; A3 = (t3 - t) / (t3 - t2) * c + (t - t2) / (t3 - t2) * d; B1 = (t2 - t) / (t2 - t0) * A1 + (t - t0) / (t2 - t0) * A2; B2 = (t3 - t) / (t3 - t1) * A2 + (t - t1) / (t3 - t1) * A3; U.append((t2 - t) / (t2 - t1) * B1 + (t - t1) / (t2 - t1) * B2)
    U.append(P[:1] if luk else P[-1:]); return jaevn(np.vstack(U), tr)
def jaevn(P, tr=6., n=None):
    P = np.asarray(P, np.float64); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); n = n or max(2, int(round(s[-1] / tr)) + 1); u = np.linspace(0, s[-1], n); return np.column_stack([np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1])])
def kantet(P, r=22., tr=6.):
    """polylinje med små runde hjørner (hus, nøgle, bil)"""
    P = np.asarray(P, np.float64); U = [P[0]]
    for a, b, c in zip(P, P[1:], P[2:]):
        k = min(r, .45 * np.hypot(*(b - a)), .45 * np.hypot(*(c - b))); p = b + (a - b) / np.hypot(*(a - b)) * k; q = b + (c - b) / np.hypot(*(c - b)) * k; U += [(1 - s) ** 2 * p + 2 * s * (1 - s) * b + s * s * q for s in np.linspace(0, 1, 7)]
    U.append(P[-1]); return jaevn(U, tr)
def blur1(P, s):
    from scipy.ndimage import gaussian_filter1d as g
    return g(P, s, axis=0, mode='nearest')
@functools.lru_cache(256)
def _slapcache(k): return None
def slap(P, seed=0, amp=70., grad=.16, skrump=.86):
    """den slappe udgave af en figur: samme ledning, men løsnet, med et par løse bugter. Enderne sidder fast"""
    n = len(P); r = np.random.default_rng(seed + 11); u = np.linspace(0, 1, n)[:, None]; bas = P[0] + (P[-1] - P[0]) * u; S = blur1(P, max(4, n * grad / 3)); w = np.zeros((n, 2)); L = n * 6.
    for k in range(3): f = max(1.5, L / r.uniform(520, 900)) * (k * .7 + .6); a = r.uniform(0, 2 * pi, 2); w += np.column_stack([np.sin(2 * pi * f * u[:, 0] + a[0]), np.cos(2 * pi * f * u[:, 0] * .9 + a[1])]) * amp / (k + 1)
    e = np.clip(np.minimum(u, 1 - u) * 7, 0, 1); e = e * e * (3 - 2 * e); m = S.mean(0); Q = m + (S - m) * skrump + w; return P * (1 - e) + Q * e
def morf(A, B, k, stag=.45):
    """fra A til B. k 0-1 (gerne lidt over 1 med fjeder), og forenden er først: strammet løber hen langs ledningen"""
    n = max(len(A), len(B)); A = jaevn(A, n=n) if len(A) != n else A; B = jaevn(B, n=n) if len(B) != n else B
    if k <= 0: return A
    if k >= 1 + stag: return B
    u = np.linspace(0, stag, n); q = np.clip((k * (1 + stag) - u), 0, 1); q = 1 - (1 - q) ** 3; q = q + .10 * np.sin(np.clip(q, 0, 1) * pi) * (q > 0); return A + (B - A) * q[:, None]
_TIL = np.random.default_rng(5).random((8192, 4))
def satin(poly, vinkel=0., afst=5.2, col=(.8, .3, .05), r=3.1, laeng=120., seed=1, jit=2.):
    """broderi: parallelle tråde, der fylder en form (eller flere, som en liste: lige-ulige, så en form inden i en anden er et hul). Rækkerne ligger fast i stoffet,
    så trådene ikke svømmer, når formen bevæger sig. col = farve eller funktion(x, y) -> (n,3). Giver stykker i syrækkefølge, farver og radier"""
    L = poly if isinstance(poly, list) else [poly]; a = math.radians(vinkel); c, s = math.cos(a), math.sin(a); A, B = [], []
    for P in L: P = np.asarray(P, np.float64); Q = np.column_stack([P[:, 0] * c + P[:, 1] * s, -P[:, 0] * s + P[:, 1] * c]); A.append(Q); B.append(np.roll(Q, -1, 0))
    A, B = np.vstack(A), np.vstack(B); U = []
    for k in range(int(math.ceil(A[:, 1].min() / afst)), int(math.floor(A[:, 1].max() / afst)) + 1):
        y = k * afst + 1e-4; m = (A[:, 1] <= y) != (B[:, 1] <= y); X = np.sort(A[m, 0] + (y - A[m, 1]) / (B[m, 1] - A[m, 1]) * (B[m, 0] - A[m, 0])); R = _TIL[(k * 37 + seed * 911) % 8192]
        for x0, x1 in zip(X[::2], X[1::2]):
            x0, x1 = x0 - R[0] * jit, x1 + R[1] * jit
            if x1 - x0 < 3: continue
            f = laeng * ((k * .382 + R[2] * .12) % 1); q = np.arange(math.ceil((x0 + 12 - f) / laeng), math.floor((x1 - 12 - f) / laeng) + 1) * laeng + f; sn = [x0, *q, x1]; W_ = list(zip(sn[:-1], sn[1:])); U += [(p, y, q_, y) for p, q_ in (W_ if k % 2 == 0 else [(b_, a_) for a_, b_ in W_[::-1]])]
    U = np.array(U).reshape(-1, 4); S = np.column_stack([U[:, 0] * c - U[:, 1] * s, U[:, 0] * s + U[:, 1] * c, U[:, 2] * c - U[:, 3] * s, U[:, 2] * s + U[:, 3] * c]); C = np.asarray(col((S[:, 0] + S[:, 2]) / 2, (S[:, 1] + S[:, 3]) / 2), f32) if callable(col) else np.tile(np.array(col, f32), (len(S), 1)); return S, C, np.full(len(S), r, f32)
def billedbroderi(L, M, x, y, sk, palet, afst=8., r=4.6, laeng=26., vinkel=-8., hvid=None):
    """et billede (gråt L og maske M, 0-1) syet med korte tråde. Trådene ligger fast i stoffet og skifter kun farve, så en film kan køre i broderiet. (x, y) = billedets midte, sk = enheder pr. pixel, palet = [(0-1, farve), ...]"""
    h, w = L.shape; bx, by = w * sk / 2, h * sk / 2; a = math.radians(vinkel); c, s = math.cos(a), math.sin(a); R_ = math.hypot(bx, by); k = np.arange(int(-R_ / afst), int(R_ / afst) + 1); i = np.arange(int(-R_ / laeng) - 1, int(R_ / laeng) + 2); K, I_ = np.meshgrid(k, i, indexing='ij'); T_ = _TIL[(K * 37 + 5) % 8192, 0]; u0 = (I_ + (K * .382) % 1) * laeng; u1 = u0 + laeng * (.98 + .10 * T_); v = K * afst; um = (u0 + u1) / 2; X = um * c - v * s; Y = um * s + v * c
    px, py = ((X + bx) / sk).astype(int), ((Y + by) / sk).astype(int); ok = (px >= 0) & (px < w) & (py >= 0) & (py < h); ok[ok] = M[py[ok], px[ok]] > .5; l = L[py[ok], px[ok]]; ps = [p for p, _ in palet]; C = np.column_stack([np.interp(l, ps, [f[j] for _, f in palet]) for j in range(3)]).astype(f32); u0, u1, v = u0[ok], u1[ok], v[ok]
    return np.column_stack([u0 * c - v * s + x, u0 * s + v * c + y, u1 * c - v * s + x, u1 * s + v * c + y]), C, np.full(len(v), r, f32)
def sting(P, col=(.62, .24, .055), l=27., hul=9., r=4.4):
    """stikning langs en kurve: korte tråde med mellemrum"""
    P = jaevn(P, 2.); k = int((l + hul) / 2); m = int(l / 2); i = np.arange(0, len(P) - m, k); S = np.column_stack([P[i], P[i + m]]); return S, np.tile(np.array(col, f32), (len(S), 1)), np.full(len(S), r, f32)
def saml(*T): return tuple(np.concatenate([q[i] for q in T]) for i in range(3))
def flyt_t(T, dx=0., dy=0., sk=1., rot=0.): S, C, R = T; a = math.radians(rot); c, s = math.cos(a) * sk, math.sin(a) * sk; return np.column_stack([S[:, 0] * c - S[:, 1] * s + dx, S[:, 0] * s + S[:, 1] * c + dy, S[:, 2] * c - S[:, 3] * s + dx, S[:, 2] * s + S[:, 3] * c + dy]), C, R * sk
def flyt_p(P, dx=0., dy=0., sk=1., rot=0.): a = math.radians(rot); c, s = math.cos(a) * sk, math.sin(a) * sk; P = np.asarray(P); return np.column_stack([P[:, 0] * c - P[:, 1] * s + dx, P[:, 0] * s + P[:, 1] * c + dy])
def cirkel(x, y, r, n=60, ry=None): a = np.linspace(0, 2 * pi, n, endpoint=False); return np.column_stack([x + r * np.cos(a), y + (ry or r) * np.sin(a)])
def parallel(P, d): t = np.gradient(P, axis=0); t /= np.hypot(*t.T)[:, None] + 1e-9; return P + np.column_stack([-t[:, 1], t[:, 0]]) * d
# ---------------------------------------------------------------- scenen
KABEL = np.array((.80, .785, .75), f32); RAD = 12.5
class Scene(Billede):
    def __init__(s, t, kam, lampe, stof='denmin_fabric_02', ton=(.036, .066, .150), kontrast=.74, fold=.13):
        super().__init__(t, kam, lampe); s.tr = []; s.kb = []; s.ble = []; s.pt = []; s.over = []; s.under = []; s.bo = []; s.som = []; s.efter = []; s.spot = None; s.navn, s.ton_, s.kon, s.fold = stof, ton, kontrast, fold; s.krog_g = []
    def kabel(s, P, z=0., r=RAD, emi=0., u0=0.):
        """P (n,2) i verden. z = løft over stoffet (tal eller (n,)), emi = lyser selv (tal eller (n,))"""
        s.kb.append((np.asarray(P, np.float64), np.broadcast_to(np.asarray(z, np.float64), len(P)), np.broadcast_to(np.asarray(r, np.float64), len(P)), np.broadcast_to(np.asarray(emi, f32), len(P)), u0))
    def traade(s, T, p=1., x=0., y=0., sk=1., rot=0.):
        if p <= 0: return
        S, C, R = flyt_t(T, x, y, sk, rot) if (x or y or sk != 1 or rot) else T; n = len(S) * min(1., p); k = int(n)
        if p < 1 and k < len(S): S = S[:k + 1].copy(); f = n - k; S[k, 2:] = S[k, :2] + (S[k, 2:] - S[k, :2]) * f; C, R = C[:k + 1], R[:k + 1]
        s.tr.append((S, C, R))
    def bleg(s, L, x, y, b, a=1., rot=0., lys=(.62, .72, .80), moerk=.55):
        """bleger et gråt billede (0-1, evt. (h,w,2) med maske) ned i stoffet. (x, y) er midten, b bredden"""
        if a > .003: s.ble.append((L, x, y, b, a, rot, lys, moerk))
    def saet(s, T, x, y, sk=1., rot=0., z=0., under=False, **k): n = len(s.ting); super().saet(T, x, y, sk, rot, z, **k); (s.under if under else s.over).extend(range(n, len(s.ting)))
    def punkt(s, x, y, h, farve, rk, glans=1.): X, Y = s.kam.til(x, y); z = s.kam.z; s.pt.append((X, Y, h * z, *farve, rk * z, glans))
    def boelge(s, x, y, R, b=60., k=.4): X, Y = s.kam.til(x, y); z = s.kam.z; s.bo.append((X, Y, R * z, b * z, k, 0))
    def soem(s, P, bredde=52., k=.5, T=None): s.som.append((np.asarray(P, np.float64), bredde, k)); (T is not None) and s.tr.insert(0, T)
    def _w(s, P): M = s.kam.M; P = np.asarray(P, np.float64); return np.column_stack([(P[:, 0] * M[0, 0] + P[:, 1] * M[0, 1] + M[0, 2]) * SK, (P[:, 0] * M[1, 0] + P[:, 1] * M[1, 1] + M[1, 2]) * SK])
    def _inv(s): M = np.vstack([s.kam.M * SK, [0, 0, 1]]); return np.linalg.inv(M)[:2]
    def _bord(s, S):
        kam = s.kam; z = kam.z * SK; Q = _stof(s.navn); tex = 4096 / FLISE; m = int(np.clip(round(math.log2(max(1e-3, tex / z)) - .15), 0, 4)); A, B = Q[m]; n_ = A.shape[0]; I_ = s._inv(); I_ = I_ + np.array([[0, 0, .5 * (I_[0, 0] + I_[0, 1])], [0, 0, .5 * (I_[1, 0] + I_[1, 1])]])
        def wa(q, per):
            k = q.shape[0] / per; M = I_ * k; M[:, 2] = np.mod(M[:, 2], q.shape[0]); return cv2.warpAffine(q, M, (BW, BH), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_WRAP)
        a, b = wa(A, FLISE), wa(B, FLISE); F = wa(_folder(), FOLD); g = LUT[a[..., :3]]; g *= np.array(s.ton_, f32) / np.array((.075, .14, .235), f32); g = np.maximum(g, 1e-5); mi = np.array(s.ton_, f32); g = mi * (g / mi) ** s.kon * (.70 + .62 * F[..., 2:]); alb = g * (.55 + .45 * (b[..., 2:3].astype(f32) / 255)); n = (b[..., :2].astype(f32) / 127.5 - 1) * .92 - F[..., :2] * s.fold; c, d = math.cos(math.radians(kam.r)), math.sin(math.radians(kam.r)); n = np.dstack([n[..., 0] * c - n[..., 1] * d, n[..., 0] * d + n[..., 1] * c]); ru = .72 + .25 * a[..., 3].astype(f32) / 255; sp = np.full((BH, BW), .5, f32); SC = np.ones((BH, BW), f32); emi = np.zeros((BH, BW, 3), f32)
        ox, oy = s._skygret()
        for P, br, k in s.som:                                                     # foldet kant: et bånd, der ligger højere
            P = s._w(P); b_ = br * z; D = np.full((BH, BW), 1e6, f32); V = np.zeros((BH, BW, 2), f32); _afst(P, b_ * .5 + 26 * z + 2, D, V); e = 7 * z + .6; ad = np.abs(D); pr = np.exp(-((ad - b_ * .5) / e) ** 2) * np.sign(D); n += V * (pr * k)[..., None]; alb *= (1 + .34 * np.exp(-((ad - b_ * .5 + 3 * z) / (5 * z + .5)) ** 2) - .20 * np.exp(-((ad - b_ * .5 - 5 * z) / (6 * z + .5)) ** 2))[..., None]; SC *= 1 - .45 * np.exp(-(np.maximum(0, ad - b_ * .5) / (9 * z + .5)) ** 2) * (ad > b_ * .5)
        for L, x, y, b_, al, rot, ly, mk in s.ble:
            L = np.asarray(L, f32); h_, w_ = L.shape[:2]; sx, sy = kam.til(x, y); k = b_ / w_ * z; r = math.radians(rot + kam.r); c, d = math.cos(r) * k, math.sin(r) * k; q = L
            while k < .6: q = cv2.resize(q, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k *= 2; c *= 2; d *= 2
            h_, w_ = q.shape[:2]; M = np.array([[c, -d, sx * SK - (c * w_ / 2 - d * h_ / 2)], [d, c, sy * SK - (d * w_ / 2 + c * h_ / 2)]]); v = cv2.warpAffine(q, M, (BW, BH), flags=cv2.INTER_LINEAR); l, ma = (v[..., 0:1], v[..., 1:2] * al) if v.ndim == 3 else (v[..., None], (v[..., None] > 0) * al); vaev = np.clip(g.mean(2, keepdims=True) / float(mi.mean()), .35, 1.9) ** .55; alb = alb * (1 - ma) + ma * vaev * (alb * mk * (1 - l) + np.array(ly, f32) * l ** 1.15)
        for S_, C, R in s.tr:
            P0, P1 = s._w(S_[:, :2]), s._w(S_[:, 2:]); Q_ = np.column_stack([P0, P1]).astype(f32); lo, hi = np.minimum(P0, P1).min(1), np.maximum(P0, P1).max(1); ok = (np.maximum(P0[:, 0], P1[:, 0]) > -9) & (np.minimum(P0[:, 0], P1[:, 0]) < BW + 9) & (np.maximum(P0[:, 1], P1[:, 1]) > -9) & (np.minimum(P0[:, 1], P1[:, 1]) < BH + 9)
            if ok.any(): _traad(np.ascontiguousarray(Q_[ok]), (R[ok] * z).astype(f32), np.ascontiguousarray(C[ok]).astype(f32), alb, n, ru, sp, SC, ox, oy, .5)
        for q in s.krog_g: q(alb, n, ru, sp, SC, emi)
        if s.bo: _boelger(n, np.array(s.bo, f32), 0., 1 / SK)
        # kablet
        A = np.zeros((BH, BW), f32); N2 = np.zeros((BH, BW, 2), f32); UU = np.full((BH, BW), -1e9, f32); DD = np.full((BH, BW), 1e9, f32); SH = np.ones((BH, BW), f32); EB = np.zeros((BH, BW), f32); SL = np.ones((BH, BW), f32); q = .5; mask = np.zeros((int(BH * q), int(BW * q)), np.uint8); mask2 = np.zeros_like(mask); lx, ly = kam.til(s.l.x, s.l.y); lh = s.l.h * kam.z; u0 = 0.
        for P, zz, R, E, uu in s.kb:
            W_ = s._w(P); u = u0 + np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); u0 = u[-1] + 5000.; pad = 60; ind_ = (W_[:, 0] > -pad) & (W_[:, 0] < BW + pad) & (W_[:, 1] > -pad) & (W_[:, 1] < BH + pad)
            if not ind_.any(): continue
            br = ~(ind_[:-1] | ind_[1:]); br = np.append(br, True); hz = zz * z; X = W_ + (W_ - np.array((lx, ly)) * SK) * (zz * kam.z / max(200., lh))[:, None] * 1.0 + np.column_stack([hz * ox * .5, hz * oy * .5]); d = s.kb_loeft(zz); X_ = X * q
            for mk, vil in ((mask, d < .5), (mask2, d >= .5)):
                i = np.where(vil & ~br)[0]
                for g_ in np.split(i, np.where(np.diff(i) > 1)[0] + 1):
                    if len(g_): cv2.polylines(mk, [np.round(X_[g_[0]:g_[-1] + 2] * 16).astype(np.int32)], False, 255, max(1, int(round(2 * R[g_[0]] * z * q))), cv2.LINE_AA, 4)
            _kabel((W_ * 1.).astype(np.float64), (R * z * (1 + zz / 900.)).astype(np.float64), u.astype(np.float64), br, np.asarray(E, f32), ox, oy, 3.4 * float(R.max()) + 12, A, N2, UU, DD, SH, SC, EB)
        up = lambda g_: cv2.resize(g_, (BW, BH), interpolation=cv2.INTER_LINEAR)
        if mask.any(): SL *= 1 - .42 * up(cv2.GaussianBlur(mask, (0, 0), max(.6, 9 * z * q))).astype(f32) / 255
        if mask2.any(): SL *= 1 - .55 * up(cv2.GaussianBlur(mask2, (0, 0), max(.6, 7 * z * q))).astype(f32) / 255
        a_ = A[..., None]; alb = alb * (1 - a_) + KABEL * a_; n = n * (1 - a_) + N2 * a_ * .97; ru = ru * (1 - A) + .36 * A; sp = sp * (1 - A) + 1.15 * A; s.SC = SC; Sk = SC * (1 - A) + SH * A; Sl = SL * (1 - A) + A * (.5 + .5 * SL); emi += (EB * A)[..., None] * np.array((1., .42, .10), f32); SP_ = s.spot if s.spot is not None else np.zeros((BH, BW, 3), f32); l = s.l; out = np.empty((BH, BW, 3), f32); s.cA = A; PT = np.array(s.pt, f32).reshape(-1, 8) if s.pt else np.zeros((0, 8), f32); nl = np.sqrt((n * n).sum(2, keepdims=True)); n = n / np.maximum(1., nl / .96)
        _belys(alb.astype(f32), n.astype(f32), ru.astype(f32), sp.astype(f32), emi, (S.mean(2) * Sl).astype(f32), Sk.astype(f32), (lx, ly, lh), np.array(l.f, f32) * l.i, np.array(l.kold, f32), l.kr[0], l.kr[1], PT, SP_.astype(f32), l.fald, 0., 1 / SK, out); return out
    @staticmethod
    def kb_loeft(z): return (z > 12).astype(f32)
    def _skygret(s):
        """retningen, kontaktskyggen falder i"""
        lx, ly = s.kam.til(s.l.x, s.l.y); x, y = W / 2 - lx, H * .58 - ly; q = math.hypot(x, y, s.l.h * s.kam.z); return .75 * x / q, .75 * y / q
    def lys(s):
        S = s._skygger(); I = s._bord(S); I0 = I.copy() if (s.under or s.efter) else None
        if s.under:
            s.AL = np.zeros((BH, BW), f32)
            for i in s.under: s._tegn(I, s.ting[i])
            I *= (1 - s.AL * (1 - s.SC) * .9)[..., None]; a = s.cA[..., None]; I = I * (1 - a) + I0 * a; s.AL = None
        for i in s.over: s._tegn(I, s.ting[i])
        for q in s.efter: I = q(I, I0)
        return I

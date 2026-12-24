"""OPSLAG: rigtige papirark på en rigtig væg. Hvert ark er et net i rummet (bøjer, blafrer, bliver smækket på, revet af, krøllet, brændt), får lys fra hver lampe for sig og kaster skygge.

    V = Vaeg('wood_peeling_paint_weathered', 1.0, lapper=...)      væggen, regnet ud én gang pr. lampe
    S = Scene(V)                                                   ét billede: S.L[0] = gadelampen, S.L[1] = himlen, S.L[2] = den flytbare lampe (billygter, ild)
    S.ark(tex, P)                                                  tegner et ark. P = net(...) = punkter i rummet (x, y, z over væggen)
    S.lys(farver)                                                  lægger lamperne sammen i de farver, de har lige nu
"""
import os, sys, math, functools, numpy as np, cv2, skia, numba as nb
HER = os.path.dirname(os.path.realpath(__file__))
for q in (os.path.join(HER, '..', '..', 'look'), os.path.join(HER, '..', '..', 'ting'), os.path.join(HER, '..')):
    if q not in sys.path: sys.path.insert(0, q)
from lys import *
import lys as _lysmodul
CAM = (540., 960., 2600.)
LAMPE = (170., -260., 900., 1750.)           # gadelampen: x, y, afstand fra væggen, rækkevidde
GEM = os.environ.get('OPSLAG_GEM', '/tmp/opslag-gem'); os.makedirs(GEM, exist_ok=True)
def husk(navn, f):
    """regnes ud én gang og deles af alle render-processer"""
    p = f'{GEM}/{navn}.npy'
    if not os.path.exists(p): t = f'{p}.{os.getpid()}.npy'; np.save(t, f()); os.replace(t, p)
    return np.load(p, mmap_mode='r')
# ---------------------------------------------------------------- tegneren
@nb.njit(fastmath=True, cache=True)
def _ark(L, LA, P, N, T0, T1, F, ordn, ox, oy):
    """L (lamper, h, w, 3). LA (lamper, 4): x, y, z, fald. fald < 0 = himmellys. P, N = punkter og retninger. T0/T1 = for- og bagside (rgb lineært + alfa). F = folder (dx, dy)"""
    K, BH, BW = L.shape[0], L.shape[1], L.shape[2]; ny, nx = P.shape[0] - 1, P.shape[1] - 1; th, tw = T0.shape[0], T0.shape[1]; fh, fw = F.shape[0], F.shape[1]
    for c in ordn:
        j = c // nx; i = c - j * nx
        for k in range(2):
            if k == 0: a0, a1, b0, b1, c0, c1 = j, i, j, i + 1, j + 1, i
            else: a0, a1, b0, b1, c0, c1 = j, i + 1, j + 1, i + 1, j + 1, i
            fa = CAM[2] / (CAM[2] - min(P[a0, a1, 2], 2300.)); fb = CAM[2] / (CAM[2] - min(P[b0, b1, 2], 2300.)); fc = CAM[2] / (CAM[2] - min(P[c0, c1, 2], 2300.))
            x0 = CAM[0] + (P[a0, a1, 0] - CAM[0]) * fa - ox; y0 = CAM[1] + (P[a0, a1, 1] - CAM[1]) * fa - oy; x1 = CAM[0] + (P[b0, b1, 0] - CAM[0]) * fb - ox; y1 = CAM[1] + (P[b0, b1, 1] - CAM[1]) * fb - oy; x2 = CAM[0] + (P[c0, c1, 0] - CAM[0]) * fc - ox; y2 = CAM[1] + (P[c0, c1, 1] - CAM[1]) * fc - oy
            d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
            if abs(d) < 1e-4: continue
            front = d > 0; T = T0 if front else T1; s = 1. if front else -1.
            lx = max(0, int(math.floor(min(x0, x1, x2)))); hx = min(BW - 1, int(math.ceil(max(x0, x1, x2)))); ly = max(0, int(math.floor(min(y0, y1, y2)))); hy = min(BH - 1, int(math.ceil(max(y0, y1, y2))))
            for y in range(ly, hy + 1):
                for x in range(lx, hx + 1):
                    X = x + .5; Y = y + .5; w1 = ((X - x0) * (y2 - y0) - (x2 - x0) * (Y - y0)) / d; w2 = ((x1 - x0) * (Y - y0) - (X - x0) * (y1 - y0)) / d; w0 = 1 - w1 - w2
                    if w0 < -.001 or w1 < -.001 or w2 < -.001: continue
                    u = (w0 * a1 + w1 * b1 + w2 * c1) / nx; v = (w0 * a0 + w1 * b0 + w2 * c0) / ny; uu = u if front else 1 - u
                    fu = min(max(uu * tw - .5, 0.), tw - 1.001); fv = min(max(v * th - .5, 0.), th - 1.001); iu = int(fu); iv = int(fv); fu -= iu; fv -= iv; m0 = (1 - fu) * (1 - fv); m1 = fu * (1 - fv); m2 = (1 - fu) * fv; m3 = fu * fv
                    al = T[iv, iu, 3] * m0 + T[iv, iu + 1, 3] * m1 + T[iv + 1, iu, 3] * m2 + T[iv + 1, iu + 1, 3] * m3
                    if al < .004: continue
                    r = T[iv, iu, 0] * m0 + T[iv, iu + 1, 0] * m1 + T[iv + 1, iu, 0] * m2 + T[iv + 1, iu + 1, 0] * m3; g = T[iv, iu, 1] * m0 + T[iv, iu + 1, 1] * m1 + T[iv + 1, iu, 1] * m2 + T[iv + 1, iu + 1, 1] * m3; b = T[iv, iu, 2] * m0 + T[iv, iu + 1, 2] * m1 + T[iv + 1, iu, 2] * m2 + T[iv + 1, iu + 1, 2] * m3
                    pf = F[min(fh - 1, int(v * fh)) if v < 1 else fh - 1, min(fw - 1, int(u * fw)) if u < 1 else fw - 1]
                    n0 = (w0 * N[a0, a1, 0] + w1 * N[b0, b1, 0] + w2 * N[c0, c1, 0]) * s + pf[0] * s; n1 = (w0 * N[a0, a1, 1] + w1 * N[b0, b1, 1] + w2 * N[c0, c1, 1]) * s + pf[1]; n2 = (w0 * N[a0, a1, 2] + w1 * N[b0, b1, 2] + w2 * N[c0, c1, 2]) * s; q = 1 / math.sqrt(n0 * n0 + n1 * n1 + n2 * n2 + 1e-9); n0 *= q; n1 *= q; n2 *= q
                    px = w0 * P[a0, a1, 0] + w1 * P[b0, b1, 0] + w2 * P[c0, c1, 0]; py = w0 * P[a0, a1, 1] + w1 * P[b0, b1, 1] + w2 * P[c0, c1, 1]; pz = w0 * P[a0, a1, 2] + w1 * P[b0, b1, 2] + w2 * P[c0, c1, 2]
                    for l in range(K):
                        if LA[l, 3] < 0: e = .55 + .45 * n2 - .18 * n1
                        elif LA[l, 3] == 0: continue
                        else:
                            dx = LA[l, 0] - px; dy = LA[l, 1] - py; dz = LA[l, 2] - pz; r2 = dx * dx + dy * dy + dz * dz + 1.; nl = (n0 * dx + n1 * dy + n2 * dz) / math.sqrt(r2); e = max(nl, 0.) + .22 * max(-nl, 0.); e = e * LA[l, 3] * LA[l, 3] / r2          # .22 = lyset, der skinner igennem papiret
                        L[l, y, x, 0] = L[l, y, x, 0] * (1 - al) + r * e * al; L[l, y, x, 1] = L[l, y, x, 1] * (1 - al) + g * e * al; L[l, y, x, 2] = L[l, y, x, 2] * (1 - al) + b * e * al
@nb.njit(fastmath=True, cache=True)
def _maske(M, SX, SY, A):
    """arkets form (alfa) ned i en maske, bruges til skyggen"""
    BH, BW = M.shape; ny, nx = SX.shape[0] - 1, SX.shape[1] - 1; th, tw = A.shape
    for j in range(ny):
        for i in range(nx):
            for k in range(2):
                if k == 0: a0, a1, b0, b1, c0, c1 = j, i, j, i + 1, j + 1, i
                else: a0, a1, b0, b1, c0, c1 = j, i + 1, j + 1, i + 1, j + 1, i
                x0, y0, x1, y1, x2, y2 = SX[a0, a1], SY[a0, a1], SX[b0, b1], SY[b0, b1], SX[c0, c1], SY[c0, c1]; d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
                if abs(d) < 1e-4: continue
                lx = max(0, int(math.floor(min(x0, x1, x2)))); hx = min(BW - 1, int(math.ceil(max(x0, x1, x2)))); ly = max(0, int(math.floor(min(y0, y1, y2)))); hy = min(BH - 1, int(math.ceil(max(y0, y1, y2))))
                for y in range(ly, hy + 1):
                    for x in range(lx, hx + 1):
                        w1 = ((x + .5 - x0) * (y2 - y0) - (x2 - x0) * (y + .5 - y0)) / d; w2 = ((x1 - x0) * (y + .5 - y0) - (x + .5 - x0) * (y1 - y0)) / d; w0 = 1 - w1 - w2
                        if w0 < -.002 or w1 < -.002 or w2 < -.002: continue
                        u = (w0 * a1 + w1 * b1 + w2 * c1) / nx; v = (w0 * a0 + w1 * b0 + w2 * c0) / ny; M[y, x] = max(M[y, x], A[min(th - 1, max(0, int(v * th))), min(tw - 1, max(0, int(u * tw)))])
def retning(P):
    a = np.gradient(P, axis=1); b = np.gradient(P, axis=0); n = np.cross(a, b); return (n / (np.linalg.norm(n, axis=2, keepdims=True) + 1e-6)).astype(f32)
# ---------------------------------------------------------------- papiret
@functools.lru_cache(64)
def folder(seed=1, styrke=1., w=420, h=520):
    """små folder og bløde buler i papiret som hældning (dx, dy). Klistrede ark har mest"""
    r = np.random.default_rng(seed); y, x = np.mgrid[0:h, 0:w].astype(f32); z = 5 * stoej(w, h, 150, seed, 3) + 1.3 * stoej(w, h, 26, seed + 9, 3) + .35 * stoej(w, h, 5, seed + 5, 2)
    for i in range(9):
        v = r.uniform(0, math.pi); d = (x - r.uniform(0, w)) * math.cos(v) + (y - r.uniform(0, h)) * math.sin(v); l = (x - r.uniform(0, w)) * -math.sin(v) + (y - r.uniform(0, h)) * math.cos(v); d = d + 5 * np.sin(l / r.uniform(30, 80)); z += r.uniform(.5, 1.5) * np.exp(-np.abs(d) / r.uniform(3, 9)) * np.exp(-(l / r.uniform(60, 260)) ** 2)
    z = cv2.GaussianBlur(z.astype(f32), (0, 0), .8); return (np.dstack([-cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3) / 8, -cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3) / 8]) * 1.15 * styrke).astype(f32)
HVID = (.80, .79, .755); GUL = (.80, .82, .035); SORT = (.018, .018, .021); GRAA = (.46, .46, .45)
def ark_tex(w, h, tegn=None, toner=None, farve=HVID, seed=1, ekstra=(), kant=1.2, hul=None, slid=.5, bg=None):
    """et trykt ark: w x h punkter. tegn(c) tegner med sort (alfa = toner), toner = færdig maske 0-1 lagt til, ekstra = [(maske, farve)] over papiret og under toneren, bg = farvebillede (lineært)"""
    m = np.zeros((h, w), f32)
    if tegn: S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); tegn(c); m = S_.toarray()[..., 3].astype(f32) / 255
    if toner is not None: m = np.maximum(m, toner)
    r = np.random.default_rng(seed); g = cv2.GaussianBlur(r.random((h, w)).astype(f32), (0, 0), .9); g = (g - g.mean()) / g.std(); st = stoej(w, h, 60, seed + 3, 3)
    m = np.clip(m * (1 - slid * .16 * np.clip(g - 1.1, 0, 1) - slid * .14 * np.clip(st - .62, 0, 1)), 0, 1); m = np.maximum(m, (g > 4.1) * .5 * slid)          # toneren slipper lidt, og der er prikker fra glasset
    F = np.ones((h, w, 3), f32) * f32(farve) if bg is None else bg.copy(); F *= (1 - .035 * np.clip(g, -2, 2) * .5 - .07 * (stoej(w, h, 190, seed + 1, 3) - .4))[..., None]
    for a, f in ekstra: F = F * (1 - a[..., None]) + f32(f) * a[..., None]
    F = F * (1 - m[..., None]) + f32(SORT) * m[..., None]; A = np.ones((h, w), f32); k = 2
    e = np.minimum(np.minimum(np.arange(w), np.arange(w)[::-1])[None], np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]).astype(f32); A = np.clip((e - .5) / kant, 0, 1)
    if hul is not None: A = A * (1 - hul)
    return np.dstack([F, A]).astype(f32)
def bagside(T, farve=None, gennem=.10):
    """arkets bagside: blankt papir, hvor trykket lige kan anes igennem (spejlvendt)"""
    q = T[..., :3].mean(2, keepdims=True); l = q.max(); f = f32(farve) if farve is not None else np.median(T[..., :3].reshape(-1, 3), 0) if l > 0 else f32(HVID); f = f if f.mean() > .3 else f32(HVID); o = np.ones_like(T); o[..., :3] = f * .95 * (1 - gennem + gennem * np.clip(q / .75, 0, 1)); o[..., 3] = T[..., 3]; return o[:, ::-1].copy()
def flosset(n, seed=1, amp=6., fin=1.4):
    """en revet kant som n tal"""
    r = np.random.default_rng(seed); q = np.cumsum(r.normal(0, 1, n)); q -= np.linspace(q[0], q[-1], n); q = q / (np.abs(q).max() + 1e-6) * amp; return (q + cv2.GaussianBlur(r.normal(0, fin, (n, 1)).astype(f32), (1, 5), 1.)[:, 0]).astype(f32)
# ---------------------------------------------------------------- nettet
def net(w, h, x, y, rot=0., z=None, nx=12, ny=14, rx=0., ry=0., z0=1.5, sk=1.):
    """arket (w x h punkter på skærmen) med midten i (x, y). z(U, V) = højden over væggen, U og V fra 0 til 1. rx, ry = drejning ud i rummet"""
    U, V = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, ny + 1)); X = (U - .5) * w * sk; Y = (V - .5) * h * sk; Z = np.asarray(z(U, V) if z else 0. * U, float) + np.zeros_like(U)
    a, b, g = math.radians(rx), math.radians(ry), math.radians(rot)
    if a: Y, Z = Y * math.cos(a) - Z * math.sin(a), Y * math.sin(a) + Z * math.cos(a)
    if b: X, Z = X * math.cos(b) + Z * math.sin(b), -X * math.sin(b) + Z * math.cos(b)
    X, Y = X * math.cos(g) - Y * math.sin(g), X * math.sin(g) + Y * math.cos(g); return np.dstack([X + x, Y + y, Z + z0]).astype(f32)
def vind(t, seed=0): return .55 + .25 * math.sin(1.9 * t + seed) + .20 * math.sin(4.3 * t + 1.7 * seed + 1)
def blafre(t, a=1., seed=0, hj=1., fri=2.):
    """et ark, der er sat fast foroven og blafrer forneden: hjørnerne krøller ud fra væggen"""
    k = vind(t, seed)
    def f(U, V):
        s = np.sin(2 * math.pi * (.8 * U + .5 * V - 1.15 * t) + seed); return a * (V ** fri * (10 + 15 * k * (1 + s)) + hj * 46 * (.6 + .5 * k) * (np.clip(V - .62, 0, 1) / .38) ** 2 * (np.clip(np.abs(U - .5) * 2 - .45 - .1 * math.sin(t * 2 + seed), 0, 1) / .55) ** 2)
    return f
def smaek(t, t0, dur=.13, fra=430., rot=9., seed=0):
    """bliver smækket på væggen præcis på t0. Giver None før, ellers dict(z0, rot, z)"""
    if t < t0 - dur: return None
    k = d_(t, t0 - dur, t0); dt = max(0., t - t0); r = 17 * math.exp(-8.5 * dt)
    return dict(z0=2 + fra * (1 - k) ** 1.4, rot=rot * (1 - k), rx=-16 * (1 - k), z=lambda U, V: r * (1 + np.sin(9 * np.hypot(U - .5, V - .5) * 2 - 26 * dt + seed)) * (.3 + V))
def flyv(t, t0, ret=(1., -.35), dur=.42, seed=0, sving=1.):
    """rives af på t0 og flyver ud af billedet. Giver None, når den er væk"""
    q = (t - t0) / dur
    if q >= 1.05: return None
    if q <= 0: return dict(dx=0., dy=0., z0=0., rot=0., rx=0., ry=0., z=lambda U, V: 0 * U)
    e = q ** 1.75; return dict(dx=1750 * ret[0] * e, dy=1750 * ret[1] * e + 260 * q * q, z0=520 * math.sin(min(q, 1) * math.pi * .55), rot=sving * 46 * q * (1 if ret[0] > 0 else -1), rx=sving * 55 * q, ry=-sving * 70 * q * (1 if ret[0] > 0 else -1), z=lambda U, V: 95 * math.sin(min(1, q * 2.2) * math.pi * .5) * np.sin(math.pi * (1.35 * U + .5 * V) + 6 * q + seed))
def kroel(P, q, x, y, r=135., seed=1):
    """krøller nettet P sammen til en kugle (q = 0-1) med midten i (x, y)"""
    ny, nx = P.shape[:2]; g = np.random.default_rng(seed); u = g.normal(size=(ny, nx, 3)); u = .62 * u + .38 * cv2.GaussianBlur(u.astype(f32), (0, 0), 1.3) * 3; u /= np.linalg.norm(u, axis=2, keepdims=True); u *= r * g.uniform(.72, 1.05, (ny, nx, 1)); B = u + f32((x, y, r * 1.05)); k = blod(q); i = P * (1 - k) + B * k; i[..., 2] += 70 * math.sin(math.pi * k) * g.random((ny, nx)); return i.astype(f32)
# ---------------------------------------------------------------- væggen og billedet
class Vaeg:
    def __init__(s, navn, gang=1., lapper=None, dx=0., dy=0., rot=0., moerk=1., farve=None, ver='a'):
        def lav():
            M = Mat(navn, gang, dx=dx, dy=dy, rot=rot, buk=.9, farve=farve); F = M.farve * moerk; F = bloed(F, 1.1); N = M.n.copy()
            if lapper: F, N = lapper(F, N)
            M.farve, M.n = F, N; o = np.zeros((2, H, W, 3), f32); o[0] = flade(M, [Lampe(*LAMPE[:3], (1, 1, 1), 1., LAMPE[3])], rum=(0, 0, 0), blank=.35); o[1] = F * (M.ao * (.55 + .45 * N[..., 2] - .18 * N[..., 1]))[..., None]; return np.concatenate([o, F[None], N[None]]).astype(f32)
        s.D = husk(f'vaeg-{navn}-{ver}', lav)
@nb.njit(fastmath=True, cache=True)
def _vlys(O, F, N, lx, ly, lz, fald):
    for y in range(O.shape[0]):
        for x in range(O.shape[1]):
            dx = lx - x; dy = ly - y; r2 = dx * dx + dy * dy + lz * lz; e = max(0., (N[y, x, 0] * dx + N[y, x, 1] * dy + N[y, x, 2] * lz) / math.sqrt(r2)) * fald * fald / r2
            O[y, x, 0] = F[y, x, 0] * e; O[y, x, 1] = F[y, x, 1] * e; O[y, x, 2] = F[y, x, 2] * e
class Scene:
    """ét billede. ekstra = (x, y, z, fald) for den flytbare lampe"""
    def __init__(s, V, ekstra=None):
        s.L = np.zeros((3, H, W, 3), f32); s.L[:2] = V.D[:2]; s.E = None; s.LA = f32([[*LAMPE], [0, 0, 0, -1], ekstra or (0, 0, 0, 0)])
        if ekstra: _vlys(s.L[2], np.asarray(V.D[2]), np.asarray(V.D[3]), *[float(q) for q in ekstra])
    def skygge(s, dele, styrke=.93):
        """skyggen fra en gruppe ark: dele = [(alfa, P)]. Hver lampe for sig, og lidt mørke tæt på arket"""
        for l in (0, 2):
            lx, ly, lz, fald = [float(q) for q in s.LA[l]]
            if fald <= 0: continue
            D = []; zm = 0.
            for A, P in dele: z = np.clip(P[..., 2], 0, lz * .8); f = lz / (lz - z); D.append((A, lx + (P[..., 0] - lx) * f, ly + (P[..., 1] - ly) * f)); zm = max(zm, float(np.percentile(z, 80)))
            sg = 1.6 + .055 * zm; m = int(3 * sg) + 6; x0 = max(0, int(min(q[1].min() for q in D)) - m); y0 = max(0, int(min(q[2].min() for q in D)) - m); x1 = min(W, int(max(q[1].max() for q in D)) + m); y1 = min(H, int(max(q[2].max() for q in D)) + m)
            if x1 - x0 < 4 or y1 - y0 < 4: continue
            h2, w2 = (y1 - y0 + 1) // 2, (x1 - x0 + 1) // 2; M = np.zeros((h2, w2), f32)
            for A, X, Y in D: _maske(M, ((X - x0) / 2).astype(f32), ((Y - y0) / 2).astype(f32), A)
            M = cv2.resize(bloed(M, sg / 2), (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR); k = styrke * (1 - .45 * min(1, zm / 600)); s.L[l, y0:y1, x0:x1] *= (1 - k * np.clip(M, 0, 1))[..., None]
            if l == 0:
                B = bloed(M, 15); s.L[1, y0:y1, x0:x1] *= (1 - .42 * np.clip(B, 0, 1) * (1 - .8 * min(1, zm / 400)))[..., None]
    def ark(s, T, P, bag=None, fold=None, skygge=True, orden=None):
        s.gruppe([(T, P, bag, fold)], skygge)
    def gruppe(s, dele, skygge=True, styrke=.93):
        """flere ark på én gang (fx 17 strimler), så de deler skygge. dele = [(T, P, bagside, folder)]"""
        dele = [q for q in dele if q is not None]
        if not dele: return
        if skygge: s.skygge([(np.ascontiguousarray(q[0][::4, ::4, 3]) if min(q[0].shape[:2]) > 200 else np.ascontiguousarray(q[0][..., 3]), q[1].astype(np.float64)) for q in dele], styrke)
        for T, P, bag, fold in dele:
            zc = (P[:-1, :-1, 2] + P[1:, 1:, 2]).ravel(); o = np.argsort(zc, kind='stable') if zc.max() - zc.min() > 60 else np.arange(zc.size); _ark(s.L, s.LA, P.astype(f32), retning(P), np.ascontiguousarray(T), np.ascontiguousarray(bag if bag is not None else T), folder(1) if fold is None else fold, o, 0., 0.)
    def relief(s, F, A, N, x, y, z=6., rot=0., sk=1., skygge=True, dy=None):
        """en ting med egen form (gave, pære, hæfteklamme): farve, alfa og hældning som billeder, sat på væggen med midten i (x, y)"""
        h, w = A.shape; c, q = math.cos(math.radians(rot)) * sk, math.sin(math.radians(rot)) * sk; r = int(math.hypot(w, h) / 2 * sk) + 4; x0, y0, x1, y1 = max(0, int(x - r)), max(0, int(y - r)), min(W, int(x + r)), min(H, int(y + r))
        if x1 <= x0 or y1 <= y0: return
        M = f32([[c, -q, x - x0 - c * w / 2 + q * h / 2], [q, c, y - y0 - q * w / 2 - c * h / 2]]); S_ = (x1 - x0, y1 - y0); f = lambda I: cv2.warpAffine(I, M, S_, flags=cv2.INTER_LINEAR if sk > .6 else cv2.INTER_AREA); a = f(A); C = f(F); n = f(N); n0 = n[..., 0] * math.cos(math.radians(rot)) - n[..., 1] * math.sin(math.radians(rot)); n1 = n[..., 0] * math.sin(math.radians(rot)) + n[..., 1] * math.cos(math.radians(rot)); X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        if skygge: g = np.zeros_like(a); P = np.zeros((2, 2, 3)); s.skygge([(A, np.array([[[x + c * (u - w / 2) - q * (v - h / 2), y + q * (u - w / 2) + c * (v - h / 2), z] for u in (0, w)] for v in (0, h)]))])
        i = 1 / np.sqrt(n0 ** 2 + n1 ** 2 + 1)
        for l in range(3):
            lx, ly, lz, fald = [float(v) for v in s.LA[l]]
            if fald == 0: continue
            if fald < 0: e = .55 + .45 * i - .18 * n1 * i
            else: dx, dy_, r2 = lx - X, ly - Y, (lx - X) ** 2 + (ly - Y) ** 2 + (lz - z) ** 2; e = np.maximum(0, (n0 * dx + n1 * dy_ + (lz - z)) * i / np.sqrt(r2)) * fald * fald / r2
            U = s.L[l, y0:y1, x0:x1]; U[:] = U * (1 - a[..., None]) + C * (e * a).astype(f32)[..., None]
    def glod(s, I, a=1.):
        """lys, tingen selv sender ud (ild, pærer, skærme)"""
        s.E = I * a if s.E is None else s.E + I * a
    def lys(s, lampe=(1.18, .80, .46), himmel=(.085, .125, .215), ekstra=(0, 0, 0), kegle=None):
        O = s.L[0] * f32(lampe) + s.L[1] * f32(himmel)
        if s.LA[2, 3] > 0: O += s.L[2] * (f32(ekstra) * (kegle[..., None] if kegle is not None else 1.))
        if s.E is not None: O += s.E
        return O
def lygter(x, y=1180., b=330., r=(330., 250.), hale=1.):
    """to billygters kegler på væggen med midten i (x, y): 0-1"""
    X, Y = gitter(); o = np.zeros((H, W), f32)
    for s in (-1, 1): q = ((X - x - s * b) / r[0]) ** 2 + ((Y - y) / r[1]) ** 2; o += np.exp(-q ** 1.6) + .28 * hale * np.exp(-q / 6)
    return np.clip(o, 0, 1.3)

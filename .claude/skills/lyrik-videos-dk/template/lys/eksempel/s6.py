"""6 SØGELYSET (Ukendt Kunstner - Mand over bord). Sort hav om natten set fra dækket, og en lyskegle leder. "SORGER" flyder på vandet og synker. Redningskransen bliver kastet på "MAND OVER BORD", og matroshuen lander på "MATROS"."""
import sti, sys; from lys import *; from lys import _rgba, _tf
BEAT = 60 / 110; SEK, START, SANG = 8 * BEAT, 52.365, 'mand-over-bord'; o = lambda s, t: (s, t - START); T_ = lambda t: t - START
R = os.path.dirname(HENT); KOLD = (.72, .93, .95); ORANGE = (1., .42, .20)
L_ = stak(196, dict(ord=[o('JEG', 52.41), o("PRØVER'", 52.60)], st=112, til=T_(53.80), fra=0), dict(ord=[o('DRUKNE', 52.96), o('MINE', 53.32)], st=236, til=T_(53.80), fra=.35)) \
   + stak(196, dict(ord=[o('SÅ', 53.86), o('DE', 54.07), o('RÅBER', 54.24)], st=112, til=T_(55.27), fra=T_(53.90)), dict(ord=[o('"MAND', 54.58), o('OVER', 54.80)], st=232, til=T_(55.27), ind='slag', fra=T_(54.35)), dict(ord=[o('BORD"', 55.13)], st=330, til=T_(55.27), ind='slag', fra=T_(54.75), f={'BORD"': ORANGE}, venter=.10)) \
   + stak(196, dict(ord=[o('MEN', 55.34), o("JEG'", 55.52), o('IKKE', 55.76), o('EN', 55.96)], st=112, til=99, fra=T_(55.36)), dict(ord=[o('MATROS', 56.09)], st=330, til=99, ind='slag', fra=T_(55.7), venter=.10))
POV, TITEL, NR = 'POV: skibet sejler uden dig', 'Ukendt Kunstner – Mand over bord', 6
CH, PIT, FOV = 2.45, math.radians(39.5), 58.; F = 960 / math.tan(math.radians(FOV / 2))
class Hav:
    """et hav af rigtige bølger (FFT). flis = metre, der gentages"""
    def __init__(s, n, flis, amp, vind, seed, kort):
        r = np.random.default_rng(seed); k = 2 * np.pi * np.fft.fftfreq(n, flis / n); s.kx, s.ky = np.meshgrid(k, k); K = np.hypot(s.kx, s.ky); K[0, 0] = 1; a = math.radians(vind); c = (s.kx * math.cos(a) + s.ky * math.sin(a)) / K; LL = flis * .22; P = np.exp(-1 / (K * LL) ** 2) / K ** 4 * (.18 + .82 * c ** 2) * np.where(c < 0, .25, 1) * np.exp(-(K * kort) ** 2); P[0, 0] = 0
        s.h0 = (r.standard_normal((n, n)) + 1j * r.standard_normal((n, n))) * np.sqrt(P); s.w = np.sqrt(9.81 * K); s.K = K; s.n, s.flis = n, flis; h = np.fft.ifft2(s.h0 + np.conj(np.roll(s.h0[::-1, ::-1], (1, 1), (0, 1)))).real; s.g = amp / h.std()
    def paa(s, t, lod=(0., 1.6, 4.)):
        A = s.h0 * np.exp(1j * s.w * t); A = A + np.conj(np.roll(s.h0[::-1, ::-1], (1, 1), (0, 1))) * np.exp(-1j * s.w * t); f = lambda q: (np.fft.ifft2(q).real * s.g).astype(f32); d = s.flis / s.n; H_ = f(A); U = []
        for l in lod: q = A * np.exp(-(s.K * d * l) ** 2 / 2); U.append(np.stack([f(1j * s.kx * q), f(1j * s.ky * q), H_], 2))
        return H_, U, np.stack([f(-1j * s.kx / s.K * A), f(-1j * s.ky / s.K * A)], 2)
H1, H2 = Hav(512, 15.7, .095, 62, 3, .035), Hav(512, 3.1, .0165, 30, 4, .007)
def tag(I, x, y, flis): n = I.shape[0]; return cv2.remap(I, ((x / flis * n) % n).astype(f32), ((y / flis * n) % n).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
def kam(t): """kameraet står på et dæk, der gynger""" ; return CH + .05 * math.sin(1.5 * t), PIT + .010 * math.sin(1.5 * t + .8), .018 * math.sin(1.05 * t + .3)
def ned(P, t):
    """verden (x, y, z) -> billedet (px, py, dybde)"""
    ch, p, ru = kam(t); x, y, z = P[..., 0], P[..., 1], P[..., 2] - ch; f = y * math.cos(p) - z * math.sin(p); u = y * math.sin(p) + z * math.cos(p); X_, Y_ = F * x / f, -F * u / f; c, s = math.cos(ru), math.sin(ru); return 540 + X_ * c - Y_ * s, 960 + X_ * s + Y_ * c, f
def ordflade(s, st=300):
    f = skia.Font(_tf('anton'), st); b = f.measureText(s); S = skia.Surface(int(b) + 80, int(st * 1.1)); c = S.getCanvas(); c.clear(0); c.drawString(s, 40, st * .98, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); return S.toarray()[..., 3].astype(f32) / 255
SORG = ordflade('SORGER'); SG = T_(53.48); MB, LA = T_(54.58), T_(55.13); MAT = T_(56.09)
MAAL = [(-.30, (-1.6, 5.2)), (.30, (.25, 3.6)), (.95, (.02, 2.95)), (1.75, (.05, 2.95)), (2.15, (-.9, 4.3)), (2.62, (.02, 3.0)), (4.6, (.10, 3.02))]
def sigte(t):
    for (a, p), (b, q) in zip(MAAL, MAAL[1:]):
        if a <= t <= b: k = blod((t - a) / (b - a)); return mix(p[0], q[0], k) + .03 * math.sin(2.3 * t), mix(p[1], q[1], k) + .03 * math.cos(1.9 * t)
    return MAAL[-1][1]
LP = np.array((-3.4, 7.6, 6.6)); KEG = math.radians(7.8)
def _skum(n=1024, seed=7):
    """skum: hvidt med runde huller i flere størrelser (gentager sig uden kant)"""
    from scipy.spatial import cKDTree
    r = np.random.default_rng(seed); y, x = np.mgrid[0:n, 0:n].astype(np.float64); lav = lambda k: (lambda q: (q - q.min()) / (q.max() - q.min()))(np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * np.exp(-((np.fft.fftfreq(n)[:, None] ** 2 + np.fft.fftfreq(n)[None] ** 2) * (2 * np.pi * k) ** 2) / 2)).real)
    wx, wy = (lav(16) - .5) * 60 + (lav(5) - .5) * 14, (lav(16) - .5) * 60 + (lav(5) - .5) * 14; P = np.stack([((x + wx) % n).ravel(), ((y + wy) % n).ravel()], 1); O = np.ones((n, n))
    for m, a in ((420, .62), (1700, .60), (6500, .52)): q = r.uniform(0, n, (m, 2)); D, I = cKDTree(q, boxsize=n).query(P); R_ = a * n / np.sqrt(m) * r.uniform(.35, 1.05, m); O *= np.clip((D - R_[I]) / 2.2 + .5, .06, 1).reshape(n, n)
    return np.clip(O * np.clip((lav(30) - .34) * 3.4, 0, 1) ** .8, 0, 1).astype(f32)
FOAM = _skum()
def bag(rute): return None
def plask(t):
    """dråberne, når kransen rammer"""
    r = np.random.default_rng(12); n = 1500; a = r.uniform(0, 2 * np.pi, n); v = r.uniform(.3, 2.3, n) * (.6 + .4 * r.random(n)); vz = r.uniform(.8, 4.4, n) * r.random(n) ** 1.1; d = t - LA; P0 = np.stack([.02 + .42 * np.cos(a), 3.0 + .42 * np.sin(a), np.zeros(n)], 1); V = np.stack([v * np.cos(a) * .7, v * np.sin(a) * .7, vz], 1); st = .35 + 1.5 * r.random(n) ** 5; f = lambda q: P0 + V * q + np.array((0, 0, -4.9)) * q * q; return f(d), f(max(0, d - .016)), st
def frame(t, KR=None):
    ch, p, ru = kam(t); X, Y = gitter(); px, py = (X - 540) / F, (Y - 960) / F; c, s = math.cos(ru), math.sin(ru); px, py = px * c + py * s, -px * s + py * c; sp, cp = math.sin(p), math.cos(p); d = np.stack([px, cp - py * sp * 1. - 0 * px, -sp - py * cp], 2); d /= np.linalg.norm(d, axis=2, keepdims=True); h1, S1, C1 = H1.paa(t + 40); h2, S2, _ = H2.paa(t + 40)
    ri = 0.
    s_ = ch / -d[..., 2]
    for _ in range(4): x, y = d[..., 0] * s_, d[..., 1] * s_; cc = tag(C1, x, y, H1.flis); z = tag(h1, x - .8 * cc[..., 0], y - .8 * cc[..., 1], H1.flis) + tag(h2, x, y, H2.flis); s_ = (ch - z) / -d[..., 2]
    x, y = d[..., 0] * s_, d[..., 1] * s_; xx, yy = x - .8 * cc[..., 0], y - .8 * cc[..., 1]; fod = s_ / F / np.maximum(-d[..., 2], .08)
    def lod(U, flis): e = np.clip(np.log2(np.maximum(fod / (flis / 512), .01)) * .8 + .5, 0, 2); return sum(np.clip(1 - np.abs(e - i), 0, 1)[..., None] * tag(U[i], xx if flis > 9 else x, yy if flis > 9 else y, flis) for i in range(3))
    g = lod(S1, H1.flis); g2 = lod(S2, H2.flis); sx, sy = 1.15 * g[..., 0] + 1.5 * g2[..., 0], 1.15 * g[..., 1] + 1.5 * g2[..., 1]; hoej = g[..., 2]
    # ringene fra plasket
    skum = np.zeros((H, W), f32)
    if t > LA:
        q = t - LA; rx, ry = x - .02, y - 3.0; r = np.hypot(rx, ry) + 1e-4; R0 = .42 + 1.15 * q; bw = .10 + .10 * q; a = .55 * math.exp(-1.5 * q) * np.exp(-((r - R0) / bw) ** 2) * np.cos((r - R0) * 34); sx += a * rx / r; sy += a * ry / r; skum += np.clip(1.5 * math.exp(-1.1 * q) * np.exp(-((r - R0 * .80) / (.17 + .16 * q)) ** 2), 0, 1) * np.clip((tag(FOAM, x, y, 1.9) * 1.9 - .10), 0, 1)
    N = np.stack([-sx, -sy, np.ones_like(sx)], 2); N /= np.linalg.norm(N, axis=2, keepdims=True); v = -d; nv = np.clip((N * v).sum(2), .02, 1); fr = .02 + .98 * (1 - nv) ** 5; rz = np.clip(2 * nv * N[..., 2] - v[..., 2], 0, 1); O = (fr * (.016 + .13 * (1 - rz) ** 3))[..., None] * f32((.55, .82, 1.)) + f32((.0009, .0024, .0032))
    # søgelyset
    tx, ty = sigte(t); T = np.array((tx, ty, 0.)); ax = (T - LP) / np.linalg.norm(T - LP); P3 = np.stack([x, y, z], 2); q = P3 - LP.astype(f32); r2 = (q * q).sum(2); L = -q / np.sqrt(r2)[..., None]; ca = np.arccos(np.clip(-(L @ ax.astype(f32)), -1, 1)); fl = 1 + .03 * math.sin(41 * t) + .02 * math.sin(67 * t); I = np.clip((KEG - ca) / (KEG * .16), 0, 1); I = I * I * (3 - 2 * I) * (.62 + .38 * np.clip(1 - ca / KEG, 0, 1)) * 46 / r2 * fl; I = I + 46 / r2 * .012 * np.exp(-(ca / (KEG * 2.6)) ** 2)
    nl = np.clip((N * L).sum(2), 0, 1); h = L + v; h /= np.linalg.norm(h, axis=2, keepdims=True); nh = np.clip((N * h).sum(2), 0, 1); al = .075; D = al ** 2 / (np.pi * ((nh * nh) * (al ** 2 - 1) + 1) ** 2); sp_ = np.minimum(D, 48) * (.02 + .98 * (1 - np.clip((h * v).sum(2), 0, 1)) ** 5) / np.maximum(4 * nv, .3)
    krop = np.clip(.34 + 2.6 * hoej + 1.1 * (sx * .5 - sy * .9), .03, 2.2); O += (I * krop * .30)[..., None] * f32((.06, .56, .54)) + (I * nl * sp_ * 1.5)[..., None] * f32((1., .97, .88)); sk0 = np.clip((hoej - .10) * 9, 0, 1) * tag(FOAM, xx, yy, 2.6); skum = np.clip(skum + sk0 * .8, 0, 1); O = O * (1 - .8 * skum[..., None]) + (skum * (I * nl * .62 + .006))[..., None] * f32((.92, 1., .98))
    # ordet på vandet, der synker
    k = d_(t, SG - .28, SG + .02)
    if k > 0 and t < SG + 1.35:
        dyb = max(0, t - SG - .16) ** 1.7 * 1.25; b = 1.62 * (1 - .10 * min(1, dyb)); hh = b * SORG.shape[0] / SORG.shape[1]; br = .06 + .40 * dyb; wx, wy = x - sx * br + .05 * math.sin(2 * t), y - sy * br; u = (wx - .02) / b + .5; w_ = .5 - (wy - 2.98) / hh * .62; A = cv2.remap(SORG, (u * SORG.shape[1]).astype(f32), (w_ * SORG.shape[0]).astype(f32), cv2.INTER_LINEAR, borderValue=0); A = bloed(A, 1 + 16 * dyb) if dyb > .02 else A; A = A * blod(k) * math.exp(-2.1 * dyb) * (1 - .75 * np.clip(skum, 0, 1)); fv = mix(f32((.93, .90, .80)), f32((.16, .66, .60)), min(1, dyb * 1.9)); O = O * (1 - A[..., None] * .96) + (A * (I * .62 + .05) * (.72 + .28 * nl))[..., None] * fv + (A * I * nl * sp_ * .5)[..., None]
    # krans og hue fra Blender, sat ind i den rigtige dybde
    if KR is not None: O = KR(O, t, s_ * (d[..., 1] * math.cos(p) - d[..., 2] * math.sin(p)), I)
    if LA < t < LA + 1.1:
        A_, B_, st = plask(t); a, b = ned(A_, t), ned(B_, t); m = np.zeros((H, W), f32)
        for i in range(len(st)):
            if A_[i, 2] > -.02: cv2.line(m, (int(a[0][i] * 8), int(a[1][i] * 8)), (int(b[0][i] * 8), int(b[1][i] * 8)), 1., max(1, int(st[i] * 9 / a[2][i])), cv2.LINE_AA, 3)
        O += (cv2.GaussianBlur(m, (0, 0), .9) * .85 * math.exp(-1.6 * (t - LA)))[..., None] * f32((.9, 1., .98)) * .9
    # lyskeglen i disen
    qx, qy = cv2.resize(d, (W // 6, H // 6), interpolation=cv2.INTER_AREA), cv2.resize(s_, (W // 6, H // 6), interpolation=cv2.INTER_AREA); G = np.zeros(qy.shape, f32); m = 22
    for i in range(m): w = qy * (i + .5) / m; P = qx * w[..., None] + f32((0, 0, ch)); q = P - LP.astype(f32); rr = np.sqrt((q * q).sum(2)); ca = np.arccos(np.clip((q / rr[..., None]) @ ax.astype(f32), -1, 1)); G += np.clip((KEG - ca) / (KEG * .5), 0, 1) ** 1.3 / (rr ** 2 + .3) * qy / m
    G = cv2.resize(G, (W, H), interpolation=cv2.INTER_CUBIC); dis = .75 + .5 * stoej(W + 400, H, 260, 77, 3)[:, int(60 * t):int(60 * t) + W]; O += (np.maximum(G, 0) * dis * .55)[..., None] * f32((.62, .92, .95)); return O
KRANS = None
def krans():
    global KRANS
    if KRANS is None and os.path.exists(R + '/ring/klar'): import ringlag; KRANS = ringlag.laeg
    return KRANS
def billede(t, V=None, ren=False):
    O = frame(t, krans()); st = 0 if t < LA else 9 * math.exp(-9 * (t - LA)) * math.sin(52 * (t - LA)); z = 1.02 + .02 * t / SEK; O = cv2.warpAffine(O, f32([[z, 0, 540 * (1 - z)], [0, z, 1000 * (1 - z) + st]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    I = fremkald(O, t, eks=1.55, gloed=.18, graense=.9, korn=.030, vig=.8, tone=((0, .008, .012), (0, 0, 0)))
    if ren: return I
    I = skrift(I, L_, t, falm=.13); vandmaerke(I); maerkat(I, POV, t, 3.6); return nummer(I, NR, TITEL, t)

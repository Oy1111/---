"""de ting, verdenerne er bygget af. Alt er fotos: lagt sammen, belyst og klippet i lag"""
import sys, os; HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER + '/..', HER + '/../..', HER + '/../../../ting']
from udenfor import *
from lys import _tf, _rgba
FO, FR = ROD + '/../foto/', ROD + '/../fri/'
def foto(n, s=1., crop=None, spejl=False):
    I = cv2.imread(f'{FO}{n}.jpg')
    if crop: h, w = I.shape[:2]; x0, y0, x1, y1 = crop; I = I[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
    if spejl: I = I[:, ::-1]
    if s != 1: I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    return lin(I)[..., ::-1].copy()
def fri(n, b=None, crop=None, spejl=False, beskaer=True):
    """et udklip som forudganget RGBA, skåret til og skaleret til bredden b"""
    A = cv2.imread(f'{FR}{n}.png', -1)
    if crop: h, w = A.shape[:2]; x0, y0, x1, y1 = crop; A = A[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
    if beskaer: ys, xs = np.where(A[..., 3] > 20); A = A[max(0, ys.min() - 3):ys.max() + 4, max(0, xs.min() - 3):xs.max() + 4]
    if spejl: A = A[:, ::-1]
    a = A[..., 3:].astype(f32) / 255; Q = np.dstack([lin(A[..., :3])[..., ::-1] * a, a]).astype(f32)
    if b: s = b / Q.shape[1]; Q = cv2.resize(Q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    return np.clip(Q, 0, None)
def paa(B, Q, x, y, sk=(18, 26, 22, .6), lys=1., rot=0.):
    """læg et udklip på baggrunden B (lineært lys) med øverste venstre hjørne i x, y og en skygge (dx, dy, slør, styrke)"""
    if rot: h, w = Q.shape[:2]; m = int(abs(math.sin(rot)) * max(h, w) * .6) + 4; Q = cv2.copyMakeBorder(Q, m, m, m, m, cv2.BORDER_CONSTANT); h, w = Q.shape[:2]; Q = cv2.warpAffine(Q, cv2.getRotationMatrix2D((w / 2, h / 2), math.degrees(-rot), 1), (w, h)); x -= m; y -= m
    if sk: m = int(sk[2] * 3 + max(abs(sk[0]), abs(sk[1]))); a = cv2.copyMakeBorder(Q[..., 3], m, m, m, m, cv2.BORDER_CONSTANT); a = bloed(a, sk[2]) * sk[3]; laeg(B, np.zeros(a.shape + (3,), f32), a, x - m + sk[0], y - m + sk[1])
    h, w = Q.shape[:2]; x, y = int(round(x)), int(round(y)); x0, y0, x1, y1 = max(0, x), max(0, y), min(B.shape[1], x + w), min(B.shape[0], y + h)
    if x1 > x0 and y1 > y0: U, q = B[y0:y1, x0:x1], Q[y0 - y:y1 - y, x0 - x:x1 - x]; U *= 1 - q[..., 3:]; U += q[..., :3] * f32(lys)
    return B
def tape(b=190, h=62, seed=1):
    """et stykke malertape med takkede ender"""
    r = np.random.default_rng(seed); S = np.zeros((h * 2, b * 2, 4), f32); a = np.zeros((h * 2, b * 2), np.uint8); L_ = [(int(6 + r.integers(0, 9)), y) for y in range(0, h * 2 + 1, 9)]; R_ = [(int(b * 2 - 6 - r.integers(0, 9)), y) for y in range(h * 2, -1, -9)]; cv2.fillPoly(a, [np.int32(L_ + R_)], 255); a = cv2.resize(a, (b, h), interpolation=cv2.INTER_AREA).astype(f32) / 255; q = .82 + .18 * stoej(b, h, 40, seed, 3); return np.dstack([(q[..., None] * f32((.62, .53, .34))) * a[..., None], a]) * .93
def papir(I, kant=0, buk=.10, seed=1, hvid=.82):
    """et foto som print på papir: hvid kant, bløde buler og genskin"""
    h, w = I.shape[:2]; J = np.full((h + 2 * kant, w + 2 * kant, 3), hvid, f32); J[kant:kant + h, kant:kant + w] = np.minimum(I, 1.) * .80 + .012; b = stoej(w + 2 * kant, h + 2 * kant, w * .55, seed, 3); J = J * (1 - buk + 2 * buk * b)[..., None] + (.05 * np.clip(b - .62, 0, 1) ** 1.2)[..., None]; return np.dstack([J, np.ones(J.shape[:2], f32)])
def skarp(I, s=1.6, k=.5): return np.clip(I + k * (I - cv2.GaussianBlur(I, (0, 0), s)), 0, None)
def op(B, n, fra=280):
    """den tomme væg øverst i fotoet strækkes n px op"""
    T_ = cv2.resize(cv2.GaussianBlur(B[:fra], (0, 0), 3), (B.shape[1], fra + n), interpolation=cv2.INTER_LINEAR); r = np.random.default_rng(1).normal(0, .012, (fra + n, B.shape[1], 1)).astype(f32); return np.vstack([T_ * (1 + r), B[fra:]])
def bred(B, n, vb=0, hb=0, vf=60, hf=60):
    """stræk de yderste søjler: vb px ud til venstre og hb px ud til højre"""
    h = B.shape[0]; D_ = [B]
    if vb: D_.insert(0, cv2.resize(cv2.GaussianBlur(B[:, :vf], (0, 0), 5), (vb, h), interpolation=cv2.INTER_LINEAR)[:, ::-1])
    if hb: D_.append(cv2.resize(cv2.GaussianBlur(B[:, -hf:], (0, 0), 5), (hb, h), interpolation=cv2.INTER_LINEAR)[:, ::-1])
    return np.hstack(D_)
def daekke(I, b, h, cx=.5, cy=.5):
    """skær og skaler et billede, så det dækker b x h"""
    s = max(b / I.shape[1], h / I.shape[0]); J = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); x, y = int((J.shape[1] - b) * cx), int((J.shape[0] - h) * cy); return J[y:y + int(h), x:x + int(b)].copy()
# ---------------------------------------------------------------- 1: toilettet er flyets vindue
@functools.lru_cache(1)
def toilet():
    B = foto('toilet'); A = cv2.imread(FR + 'toilet.png', -1); X0, Y0 = int(.1 * 1726), int(.22 * 2590); s = 1080 / 452.; cx, cy = 624., 1118.
    # sædet: ringen formes hel som et flyvindue, og plastikkens egne farver og gummipuder fra fotoet lægges på
    h, w = A.shape[:2]; I = B[Y0:Y0 + h, X0:X0 + w]; g = I @ LU; y, x = np.mgrid[0:h, 0:w].astype(f32); x0, y0 = 452., 548.; hul = (np.abs(x - x0) / 207) ** 2.35 + (np.abs(y - y0) / 306) ** 2.35; ydre = (np.abs(x - x0) / 348) ** 2.25 + (np.abs(y - y0) / 462) ** 2.25; d1 = (hul ** (1 / 2.35) - 1) * 230; d2 = (1 - ydre ** (1 / 2.25)) * 380
    ok = ((A[..., 3] > 200) & (g > .13) & (I[..., 0] < 1.35 * I[..., 2] + .05) & (y > 250) & (y < 985)).astype(np.uint8); ok = cv2.erode(ok, np.ones((13, 13), np.uint8)).astype(f32); n_ = cv2.GaussianBlur(ok, (0, 0), 46) + 1e-5; F = np.dstack([cv2.GaussianBlur(I[..., i] * ok, (0, 0), 46) / n_ for i in range(3)]); n2 = cv2.GaussianBlur(ok, (0, 0), 9) + 1e-5; F2 = np.dstack([cv2.GaussianBlur(I[..., i] * ok, (0, 0), 9) / n2 for i in range(3)]); det = (I - F) * cv2.GaussianBlur(cv2.erode(ok, np.ones((9, 9), np.uint8)), (0, 0), 4)[..., None]; low = float(np.median(F[600:950, 150:750])); F = .45 * F + .55 * low
    P0 = F.copy(); P0 *= (.84 + .30 * (1 - y / h))[..., None]; kant = np.exp(-np.clip(np.minimum(d1, 1e3), 0, None) / 9.); P0 *= (1 - .42 * kant * (.5 + .5 * np.clip((y0 - y) / 200, -1, 1)))[..., None]; P0 += (.16 * np.exp(-((d1 - 15) / 6) ** 2) * np.clip((y - y0) / 220 + .35, 0, 1))[..., None]; P0 *= (1 - .45 * np.exp(-np.clip(d2, 0, None) / 13.))[..., None]; m = np.clip(d1 + .5, 0, 1) * np.clip(d2 + .5, 0, 1); T_ = np.dstack([np.clip(P0, 0, None) * m[..., None], m]).astype(f32)
    S = cv2.resize(T_, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); S = np.clip(S, 0, None); S[..., 3] = np.clip(S[..., 3], 0, 1); S[..., :3] *= f32((1.0, .98, .95)) * 1.45
    G = foto('vinge'); G = skarp(cv2.resize(G, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC), 2, .6); P_ = papir(G[60:2330, 60:1860], 26, .07, 3); W_ = cv2.resize(B, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); u = lambda X, Y: ((X - cx) * s, (Y - cy) * s); ph, pw = P_.shape[:2]; bx, by = cx * s - pw / 2, cy * s - ph / 2 - 40; hj = cv2.resize(cv2.imread(FR + 'toilet.png', -1)[..., 3], None, fx=s, fy=s).astype(f32) / 255
    paa(W_, P_, bx, by, (14, 26, 26, .75))
    for i, (tx, ty, r) in enumerate(((bx - 60, by + 10, -.7), (bx + pw - 120, by + 4, .72), (bx - 70, by + ph - 90, .66), (bx + pw - 130, by + ph - 88, -.7))): paa(W_, tape(200, 66, i), tx, ty, (3, 6, 6, .5), 1., r)
    # kummen foran printet
    k = np.dstack([W_ * 0, np.zeros(W_.shape[:2], f32)]); O_ = cv2.resize(B, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); a = np.zeros(W_.shape[:2], f32); yy, xx = int(Y0 * s), int(X0 * s); a[yy:yy + hj.shape[0], xx:xx + hj.shape[1]] = hj; a[:int((Y0 + 985) * s)] = 0; a[int((Y0 + 985) * s):int((Y0 + 1010) * s)] *= np.linspace(0, 1, int((Y0 + 1010) * s) - int((Y0 + 985) * s), dtype=f32)[:, None]; W_ = W_ * (1 - a[..., None]) + O_ * a[..., None]
    H_, B_ = W_.shape[:2]; sx, sy = u(X0 + w / 2, Y0 + h / 2)
    return Verden(Lag(W_, B_ / 2 - cx * s, H_ / 2 - cy * s), Lag(skygge_lag(S, 26), sx + 14, sy + 24, navn='sk'), Lag(S, sx, sy, d=.05))
def skygge_lag(Q, s, k=.75): m = int(3 * s); a = bloed(cv2.copyMakeBorder(Q[..., 3], m, m, m, m, cv2.BORDER_CONSTANT), s) * k; return np.dstack([np.zeros(a.shape + (3,), f32), a]).astype(f32)

# ---------------------------------------------------------------- 2: pizzeriaet på hjørnet
@functools.lru_cache(1)
def napoli():
    B = foto('bokse'); h, w = B.shape[:2]; G = daekke(foto('napoli'), 1372, 2100, .55, .62); up = 1500; B = np.vstack([B[1:up + 1][::-1], B]); x0, y0, x1, y1 = 0, up - 560, 1358, up + 1546          # plakaten i den sorte ramme fortsætter op
    R_ = B[y0:y1, x0:x1].copy(); P_ = cv2.resize(G, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); gl = np.clip(bloed(R_, 9) - .02, 0, .5) * np.linspace(1., .25, y1 - y0, dtype=f32)[:, None, None]; B[y0:y1, x0:x1] = P_ * .80 + gl * .16; B[y0 - 46:y0, 0:x1 + 40] = np.linspace(.16, .45, 46, dtype=f32)[:, None, None] * f32((.9, .95, 1)); B[y0 - 46:up, x1:x1 + 46] = np.linspace(.42, .2, 46, dtype=f32)[None, :, None]; cx, cy = 690., up + 700.; s = 1080 / 760.; B[:y0 - 46] *= np.linspace(.10, .55, y0 - 46, dtype=f32)[:, None, None]; W_ = cv2.resize(B, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); H_, B_ = W_.shape[:2]
    sk, gl_ = neonskilt('NAPOLI', 'PIZZA & GRILL', 2150); return Verden(Lag(W_, B_ / 2 - cx * s, H_ / 2 - cy * s), Lag(sk, 320, -1700, d=.03), Lag(gl_, 320, -1700, d=.03, plus=True, navn='neon', lys=lambda t: NEON(t)))
NEON = lambda t: 1.
def neonskilt(a, b, br, h=640):
    """en lyskasse med udskårne bogstaver: (kassen slukket, lyset for sig)"""
    H2 = h; S = skia.Surface(br, H2); c = S.getCanvas(); c.clear(0); f = skia.Font(_tf('anton'), 430); f2 = skia.Font(_tf('inter-900'), 86); ba, bb = sum(f.measureText(q) + 22 for q in a) - 22, sum(f2.measureText(q) + 20 for q in b) - 20; x = (br - ba) / 2
    for q in a: c.drawString(q, x, 412, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); x += f.measureText(q) + 22
    A = _rgba(S)[..., 3].copy(); c.clear(0); x = (br - bb) / 2
    for q in b: c.drawString(q, x, 560, f2, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); x += f2.measureText(q) + 20
    A2 = _rgba(S)[..., 3].copy(); K = np.zeros((H2, br, 4), f32); y, x = np.mgrid[0:H2, 0:br].astype(f32); K[..., :3] = (.018 + .02 * (1 - y / H2) + .006 * stoej(br, H2, 60, 9))[..., None]; K[..., 3] = 1; K[:9, :, :3] = .12; K[-9:, :, :3] = .01; T_ = np.maximum(A, A2); K[..., :3] = K[..., :3] * (1 - T_[..., None]) + T_[..., None] * f32((.10, .035, .032)); m = 260
    P_ = lambda q: cv2.copyMakeBorder(q, m, m, m, m, cv2.BORDER_CONSTANT); r = P_(A); g = P_(A2); L = r[..., None] * f32((2.3, .16, .11)) + (.55 * bloed(r, 26) + .50 * bloed(r, 90))[..., None] * f32((1.25, .07, .045)) + g[..., None] * f32((1.5, 1.4, 1.2)) + (.4 * bloed(g, 20))[..., None] * f32((.7, .62, .5)); L[m:-m, m:-m] += (cv2.erode(A, np.ones((21, 21), np.uint8)))[..., None] * f32((.5, .34, .25)); return P_4(K, m), L.astype(f32)
def P_4(K, m): return cv2.copyMakeBorder(K, m, m, m, m, cv2.BORDER_CONSTANT)
RYK = lambda t: 1.
# ---------------------------------------------------------------- 10: det perfekte hjørne, og alt det, der er skubbet ud af billedet
@functools.lru_cache(1)
def perfekt():
    B = foto('palme', .9, spejl=True); h, w = B.shape[:2]; cx, cy = w * (1 - (1585 - 1286) / 429.) + 60, h * .59; s = 1080 / 1150.; W_ = cv2.resize(B, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); m = 1500; W_ = bred(W_, 0, m, m, 200, 90); W_ = op(W_, 900, 700); fl = W_[-60:]; W_ = np.vstack([W_, cv2.resize(cv2.GaussianBlur(fl, (0, 0), 4), (W_.shape[1], 700), interpolation=cv2.INTER_LINEAR)]); X, Y = cx * s + m, cy * s + 900
    C = lin(cv2.imread(ROD + '/../link/cover_uden_kant.jpg'))[..., ::-1]; C = cv2.resize(C, (430, 430), interpolation=cv2.INTER_AREA); r = 26; K = np.full((430 + 2 * r, 430 + 2 * r, 3), .012, f32); K[:7] = .05; K[r:-r, r:-r] = C * .86; ky, kx, kn = int(Y - 560), int(X - 1260), K.shape[0]; pl = W_[ky - 60:ky + kn + 60, kx - 60:kx + kn + 60]; vg = np.percentile(pl, 80, axis=(0, 1)); mt = np.clip(1.12 - (pl / vg).min(2), 0, 1); mt = np.clip((mt - .22) / .3, 0, 1)[..., None]; ny = pl.copy(); a_ = np.zeros(pl.shape[:2], f32); a_[60 + 26:60 + 26 + kn, 60 + 16:60 + 16 + kn] = 1; ny *= 1 - .55 * bloed(a_, 16)[..., None]; ny[60:-60, 60:-60] = K; pl[:] = ny * (1 - mt) + pl * mt
    # solen gennem vinduet på væggen
    y, x = gitter(W_.shape[1], W_.shape[0]); u, v = (x - X) / 1080 + .22 * (y - Y) / 1080, (y - Y) / 1080; f = np.zeros_like(u)
    for i in range(2):
        for j in range(3): f = np.maximum(f, np.clip((.17 - np.abs(u + .02 - (i - .5) * .37)) * 60, 0, 1) * np.clip((.19 - np.abs(v + .26 - (j - 1) * .41)) * 60, 0, 1))
    f = bloed(f.astype(f32), 9); W_ *= (.60 + 1.0 * f)[..., None] * (f[..., None] * f32((1.10, .98, .78)) + (1 - f[..., None]) * f32((.86, .92, 1.0)))
    H_, B_ = W_.shape[:2]; bg = Lag(W_, B_ / 2 - X, H_ / 2 - Y); V = [bg]; gulv = 700
    def bunke(L):
        for n, b, x, y, sp, ly in L: Q = fri(n, b, spejl=sp); h_ = Q.shape[0]; i_ = len(V); bv = (lambda sg, i_: lambda t: dict(x=-sg * (900 + 40 * (i_ % 5)) * (1 - RYK(t - .012 * (i_ % 7))), y=26 * abs(math.sin(9 * RYK(t))) * (1 - RYK(t)), v=.10 * sg * (1 - RYK(t)) * math.sin(i_)))(1 if x > 0 else -1, i_); V.append(Lag(skygge_lag(Q, 22, .7), x + 10, y - h_ / 2 + 22, d=.03, bev=bv)); V.append(Lag(Q * f32((ly, ly, ly, 1)), x, y - h_ / 2, d=.03, bev=bv))
    bunke([('tv', 760, -960, 640, False, .85), ('toej', 1700, -1400, 860, False, .62), ('pizza', 960, -1080, 1090, True, .62), ('cola2', 900, -1010, 1330, False, .8), ('toej', 1750, 1430, 700, True, .55), ('pizza', 820, 1110, 640, False, .6), ('toej', 1500, 1330, 1080, False, .66), ('cola', 560, 880, 1130, False, .85)])
    return Verden(*V)

# ---------------------------------------------------------------- 3: rig, gift og Paris
def rgba(S): a = S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).astype(f32) / 255; return np.dstack([np.power(a[..., :3], 2.2) * a[..., 3:], a[..., 3]]).astype(f32)
@functools.lru_cache(1)
def rig():
    import seddel; G = daekke(foto('spritz', crop=(0, 0, 1, .5)), 1300, 2200, .5, .5); G = bloed(G, 22) * .8; V = [Lag(G, 0, 0, 1.)]; S = skia.Surface(1700, 1500); c = S.getCanvas()
    def vif(k): c.clear(0); seddel.vifte(c, 850, 1130, 9, k, b=760, vinkel=96); return rgba(S)
    q = [vif(.15 + .85 * i / 9) for i in range(10)]
    for i, Q in enumerate(q): V.append(Lag(skygge_lag(Q, 30, .6), 30, 170, navn='v', vis=(lambda i: lambda t: float(VIFTE(t) == i))(i))); V.append(Lag(Q, 0, 120, vis=(lambda i: lambda t: float(VIFTE(t) == i))(i), bev=lambda t: dict(v=.05 * math.sin(3.4 * t), y=14 * math.sin(4.1 * t))))
    return Verden(*V)
VIFTE = lambda t: 9
@functools.lru_cache(1)
def ring(): return Verden(Lag(skarp(foto('ring')), 0, -60, 1080 / 1320.))
@functools.lru_cache(1)
def paris():
    B = foto('jakker'); s = 1080 / 400.; cx, cy = 1345., 1022.; h, w = B.shape[:2]; B2 = op(B, 1200)[:, ::2][::2]; V = [Lag(B2, (w / 2 - cx) * s, ((h - 1200) / 2 - cy) * s, s * 2)]; G = daekke(foto('paris', crop=(.52, 0, 1, .40)), 1190, 2150, .5, .5); G = np.clip(bloed(G, 9), 0, 1); P_ = papir(np.clip(G * 1.25, 0, 1), 24, .06, 5); bx, by = 0, (1325 - cy) * s - 2150 / 2 - 90; V += [Lag(skygge_lag(P_, 24), bx + 16, by + 26), Lag(P_, bx, by)]
    for i, (dx, dy, r) in enumerate(((-1, -1, -.7), (1, -1, .7), (-1, 1, .7), (1, 1, -.7))): V.append(Lag(tape(210, 70, i + 3), bx + dx * 600, by + dy * 1085, bev=(lambda r: lambda t: dict(v=r))(r)))
    # radiatoren, røret og koppen står foran printet
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32([(200, 1400), (215, 1322), (640, 1322), (700, 1290), (740, 1300), (690, 1120), (740, 1100), (1060, 1100), (1072, 1130), (1060, 1200), (1010, 1285), (1180, 1290), (1150, 1322), (1500, 1330), (1700, 1360), (1700, 2752), (200, 2752)])], 255); m[1330:, 230:1640] = 255
    K = cv2.imread(FO + 'jakker.jpg'); T_ = kop(K); a = np.maximum(T_, 0); V.append(Lag(np.dstack([B * a[..., None], a]).astype(f32), (w / 2 - cx) * s, (h / 2 - cy) * s, s, navn='rad'))
    A = fri('mini', 640); hh = A.shape[0]; A[..., :3] *= f32((1.18, 1.0, .82)); fod = (1338 - cy) * s; xx = (560 - cx) * s; Z = 1.; V += [Lag(skygge_lag(A, 16, .5), 18, fod - hh / 2 + 10, d=.03), Lag(A, 0, fod - hh / 2, d=.03)]
    return Verden(*V)
def kop(K):
    """radiator og kop som maske: GrabCut fra to firkanter"""
    f = os.path.join(HER, 'kop.png')
    if os.path.exists(f): return cv2.imread(f, 0).astype(f32) / 255
    J = cv2.resize(K, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); h, w = J.shape[:2]; m = np.full((h, w), cv2.GC_BGD, np.uint8); m[328:, 58:425] = cv2.GC_PR_FGD; m[345:, 75:400] = cv2.GC_FGD; m[268:334, 160:300] = cv2.GC_PR_FGD; m[285:310, 190:258] = cv2.GC_FGD; m[318:326, 185:270] = cv2.GC_FGD; cv2.grabCut(J, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); a = ((m == 1) | (m == 3)).astype(np.uint8) * 255; a = cv2.resize(a, (K.shape[1], K.shape[0]), interpolation=cv2.INTER_CUBIC); a = cv2.GaussianBlur(a, (0, 0), 3); a = np.clip((a.astype(f32) - 90) / 75, 0, 1); cv2.imwrite(f, (a * 255).astype(np.uint8)); return a
# ---------------------------------------------------------------- 4: hjemme i lejligheden
@functools.lru_cache(1)
def lejlighed():
    B = foto('rum'); s = 1080 / 940.; cx, cy = 1500., 2170.; h, w = B.shape[:2]; V = [Lag(op(B, 1200, 260), (w / 2 - cx) * s, ((h - 1200) / 2 - cy) * s, s)]; u = lambda x, y: ((x - cx) * s, (y - cy) * s)
    for n, b, x, y, sp, ly in [('pizza', 1050, 2620, 4180, False, .85), ('cola2', 1250, 560, 4560, False, .95)]: Q = fri(n, b, spejl=sp); X, Y = u(x, y); V += [Lag(skygge_lag(Q, 24, .7), X + 12, Y - Q.shape[0] / 2 + 24, d=.02), Lag(Q * f32((ly, ly, ly, 1)), X, Y - Q.shape[0] / 2, d=.02)]
    return Verden(*V)
# ---------------------------------------------------------------- 5: hotellet
@functools.lru_cache(1)
def hotel():
    B = foto('seng'); s = 1080 / 800.; cx, cy = 900., 1500.; h, w = B.shape[:2]; V = [Lag(skarp(B), (w / 2 - cx) * s, (h / 2 - cy) * s, s)]; u = lambda x, y: ((x - cx) * s, (y - cy) * s)
    for n, b, x, y, sp, ly in [('jakker', 640, 330, 1420, False, .55), ('toej', 1700, 560, 2900, False, .62), ('pizza', 900, 1640, 2330, False, .7), ('toej', 1300, 1700, 2900, True, .5), ('cola', 520, 1180, 2820, False, .8)]: Q = fri(n, b, spejl=sp); X, Y = u(x, y); V += [Lag(skygge_lag(Q, 24, .7), X + 12, Y - Q.shape[0] / 2 + 24, d=.03), Lag(Q * f32((ly, ly, ly, 1)), X, Y - Q.shape[0] / 2, d=.03)]
    return Verden(*V)
# ---------------------------------------------------------------- 6: solnedgangen i køkkenet
@functools.lru_cache(1)
def koekken():
    B = foto('koekken2'); s = 2.35; V = [Lag(bloed(B, 2.2) * .85, 200, -500, s, d=-.02)]; G = foto('spritz'); h, w = G.shape[:2]; q = 1080 / 1520.; cx, cy = 1395., 1850.; u = lambda x, y: ((x - cx) * q, (y - cy) * q); top = 2530
    D_ = G[top - 14:].copy(); D_ = cv2.copyMakeBorder(D_, 0, 0, 1500, 1500, cv2.BORDER_REFLECT_101); D_[-420:] *= np.linspace(1, .4, 420, dtype=f32)[:, None, None]; X, Y = u(w / 2, top - 14 + D_.shape[0] / 2); D_ = np.vstack([D_, np.full((900, D_.shape[1], 3), .010, f32)]); D_ = np.dstack([D_, np.ones(D_.shape[:2], f32)]); V.append(Lag(D_, X, Y + 450 * q, q))
    x0, y0 = 330, 330; P_ = papir(G[y0:top, x0:2330], 0, .03, 4); P_[..., :3] = G[y0:top, x0:2330]; X, Y = u((x0 + 2330) / 2, (y0 + top) / 2); K = np.zeros((P_.shape[0] + 40, P_.shape[1] + 40, 4), f32); K[..., :3] = .62; K[..., 3] = 1; K[20:20 + P_.shape[0], 20:-20] = P_; K = K[:-20]; V += [Lag(skygge_lag(K, 40, .8), X + 30, Y - 6, q, d=0), Lag(K, X, Y - 7, q)]
    A = cv2.imread(FR + 'spritz.png', -1); a = A[..., 3:].astype(f32) / 255; Q = np.dstack([lin(A[..., :3])[..., ::-1] * a, a]).astype(f32); X, Y = u(w / 2, .1 * h + A.shape[0] / 2); V.append(Lag(Q, X, Y, q)); return Verden(*V)
# ---------------------------------------------------------------- 7: fremtiden er en samlevejledning
def vejledning():
    """samlevejledningen til fremtiden: papiret og de fire tegninger hver for sig, så de kan komme på ordene. Foroven er der plads til titlen"""
    import maerker; f = lambda n, st: skia.Font(_tf(n), st); P0 = skia.Paint(AntiAlias=True, Color=0xFF1B1B1B); p = lambda b=7: skia.Paint(AntiAlias=True, Color=0xFF1B1B1B, Style=skia.Paint.kStroke_Style, StrokeWidth=b, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join); U = []
    def ny(): S = skia.Surface(1120, 1800); c = S.getCanvas(); c.clear(0); return S, c
    def l(c, *q, b=7): a = skia.Path(); a.moveTo(*q[0]); [a.lineTo(*r) for r in q[1:]]; c.drawPath(a, p(b))
    def tal(c, n, x, y): c.drawString(str(n), x, y, f('inter-900', 74), P0)
    S, c = ny(); c.clear(0xFFF3EFE6); [c.drawLine(80, y, 1040, y, p(5)) for y in (690, 1090, 1490)]; maerker.logo(c, 'ikea', 915, 1662, 250); c.drawString('214 dele mangler', 86, 1690, f('inter-900', 58), P0); U.append(rgba(S))
    S, c = ny(); y = 370; c.translate(0, y); tal(c, 1, 80, 420); l(c, (150, 660), (150, 530), (330, 430), (510, 530), (510, 660), (150, 660)); l(c, (120, 546), (330, 418), (540, 546)); l(c, (290, 660), (290, 570), (370, 570), (370, 660)); l(c, (190, 555), (250, 555), (250, 610), (190, 610), (190, 555)); l(c, (410, 555), (470, 555), (470, 610), (410, 610), (410, 555)); U.append(rgba(S))
    S, c = ny(); c.translate(0, y + 100); tal(c, 2, 620, 320); l(c, (650, 540), (650, 480), (740, 465), (800, 400), (930, 400), (985, 470), (1030, 485), (1030, 540), (650, 540)); l(c, (770, 465), (815, 420), (865, 420), (865, 465), (770, 465)); l(c, (885, 465), (885, 420), (925, 420), (960, 465), (885, 465)); [c.drawCircle(x, 545, 36, p()) for x in (745, 945)]; [c.drawCircle(x, 545, 12, p(5)) for x in (745, 945)]; U.append(rgba(S))
    S, c = ny(); c.translate(0, 450); tal(c, 3, 80, 735); l(c, (110, 900), (560, 900), (500, 985), (170, 985), (110, 900)); l(c, (190, 900), (215, 845), (400, 845), (440, 900)); l(c, (250, 845), (270, 800), (360, 800), (385, 845)); l(c, (330, 800), (330, 740), (380, 760), (330, 775)); [l(c, *[(90 + 60 * i + 12 * j, 1012 + (10 if j % 2 else 0)) for j in range(6)], b=5) for i in range(8)]; U.append(rgba(S))
    S, c = ny(); c.translate(0, 450); tal(c, 4, 620, 735); c.drawCircle(790, 905, 78, p(9)); c.drawCircle(890, 905, 78, p(9)); l(c, (760, 810), (790, 770), (820, 810), (790, 837), (760, 810)); l(c, (745, 795), (720, 780)); l(c, (835, 795), (860, 780)); l(c, (790, 755), (790, 727)); U.append(rgba(S))
    S, c = ny(); q = f('anton', 292); s_ = 'FREMTID'; c.drawString(s_, 560 - q.measureText(s_) / 2, 640, q, P0); U.append(rgba(S)); return U
@functools.lru_cache(1)
def plan():
    B = foto('plan'); s = 1080 / 660.; cx, cy = 2204., 1806.; h, w = B.shape[:2]; V = [Lag(B * .92, (w / 2 - cx) * s, (h / 2 - cy) * s, s)]; JJ = vejledning(); J = JJ[0]; b = stoej(J.shape[1], J.shape[0], 500, 4, 3); J[..., :3] = J[..., :3] * f32((1.0, .80, .60)) * (.60 + .16 * b)[..., None]; Q = J; rot = lambda t: dict(v=-.006); V += [Lag(skygge_lag(Q, 14, .6), 10, 16, .97, bev=rot), Lag(Q, 0, 0, .97, bev=rot)] + [Lag(q, 0, 0, .97, bev=rot, vis=(lambda i: lambda t: TRIN(t, i))(i)) for i, q in enumerate(JJ[1:])]
    P_ = B[int(545 * 4 - 20):int(640 * 4), int(36 * 4):int(345 * 4)]; return Verden(*V)
TRIN = lambda t, i: 1.
# ---------------------------------------------------------------- 8: palmen er en stueplante
def ramme(I, b=34, farve=(.23, .13, .06)): h, w = I.shape[:2]; K = np.zeros((h + 2 * b, w + 2 * b, 3), f32); K[:] = f32(farve) * .8; K[:b] = f32(farve) * 1.25; K[:, :b] = f32(farve) * 1.05; K[-b:] = f32(farve) * .55; K[b:-b, b:-b] = I; K[b:b + 14, b:-b] *= .5; K[b:-b, b:b + 10] *= .65; return np.dstack([K, np.ones(K.shape[:2], f32)])
def broderi(linjer, w=900, h=760):
    import materialer; M = lin(cv2.imread(HENT + '/t/Fabric048_diff.jpg'))[..., ::-1]; I = cv2.resize(M, (900, 900), interpolation=cv2.INTER_AREA)[:h, :w] * f32((1., .93, .80)) * 1.05; r = np.random.default_rng(2); st = 9; S = skia.Surface(w // st, h // st); c = S.getCanvas(); c.clear(0); y = 22
    for s_, px, f in linjer: fo = skia.Font(_tf('inter-900'), px); fo.setEdging(skia.Font.Edging.kAlias); c.drawString(s_, (w / st - fo.measureText(s_)) / 2, y, fo, skia.Paint(Color=f)); y += int(px * 1.12)
    m = S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType); u = np.zeros((h, w, 4), f32); kr = np.zeros((st, st), f32); [cv2.line(kr, p, q, 1., 2, cv2.LINE_AA) for p, q in (((0, 0), (st - 1, st - 1)), ((st - 1, 0), (0, st - 1)))]; kr = np.clip(kr, 0, 1)
    for i in (4, 5, m.shape[0] - 6, m.shape[0] - 5): m[i, 4:-4] = (170, 24, 26, 255) if i % 2 else (40, 60, 110, 255)
    for i in (4, 5, m.shape[1] - 6, m.shape[1] - 5): m[4:-4, i] = (170, 24, 26, 255) if i % 2 else (40, 60, 110, 255)
    for j in range(m.shape[0]):
        for i in range(m.shape[1]):
            if m[j, i, 3] > 120: k = r.uniform(.8, 1.15); u[j * st:j * st + st, i * st:i * st + st, :3] = lin(m[j, i, :3][None, None])[0, 0] * k; u[j * st:j * st + st, i * st:i * st + st, 3] = kr
    a = u[..., 3]; I *= (1 - .45 * np.clip(cv2.GaussianBlur(cv2.warpAffine(a, f32([[1, 0, 2], [0, 1, 3]]), (w, h)), (0, 0), 2), 0, 1))[..., None]; return I * (1 - a[..., None]) + u[..., :3] * (.75 + .5 * cv2.GaussianBlur(a, (0, 0), 1))[..., None] * a[..., None]
@functools.lru_cache(1)
def palme():
    B = foto('palme'); s = 1080 / 1300.; cx, cy = 2020., 2270.; h, w = B.shape[:2]; V = []; u = lambda x, y: ((x - cx) * s, (y - cy) * s); x0, y0, x1, y1 = 1270, 1060, 2790, 3440; U = B[y0:y1, x0:x1].copy(); vg = np.percentile(U, 85, axis=(0, 1)); r = np.clip(U / vg, 0, 1); G = daekke(foto('hav2'), x1 - x0, y1 - y0, .5, .35); P_ = papir(np.clip(G * 1.02, 0, 1), 34, .05, 8)[34 - 34:y1 - y0, :x1 - x0]; m = np.clip((r.min(2) - .12) / .72, 0, 1)[..., None]; m = np.clip((m - .1) / .75, 0, 1)
    sk = np.zeros(B.shape[:2], f32); sk[y0 + 34:y1 + 34, x0 + 20:x1 + 20] = 1; B *= (1 - .42 * bloed(sk, 22))[..., None]; B[y0:y1, x0:x1] = U * (1 - m) + (P_[..., :3] * .92) * m
    for i, (X, Y, v) in enumerate(((x0 - 60, y0 - 10, -.7), (x1 - 150, y0 - 14, .7), (x0 - 70, y1 - 70, .7))): paa(B, tape(220, 76, i + 11), X, Y, (4, 8, 8, .45), 1., v)
    br = ramme(broderi([('UDE GODT', 15, 0xFF28406E), ('HJEMME', 17, 0xFFAA181A), ('BEDST', 20, 0xFFAA181A)], 900, 640)); X, Y = u(640, 1770); B = op(bred(B, 0, 0, 1000, 60, 120), 1200, 700); V = [Lag(B * .86, ((w + 1000) / 2 - cx) * s, ((h - 1200) / 2 - cy) * s, s), Lag(skygge_lag(br, 18, .6), X + 14, Y + 24, .80), Lag(br, X, Y, .80)]; return Verden(*V)

# ---------------------------------------------------------------- 9: stjernen på gulvet
def stjernesti(cx, cy, r, rot=0.): return np.float32([(cx + (r if i % 2 == 0 else r * .40) * math.sin(math.pi * i / 5 + rot), cy - (r if i % 2 == 0 else r * .40) * math.cos(math.pi * i / 5 + rot)) for i in range(10)])
def polymaske(P, w, h): m = np.zeros((h * 2, w * 2), np.uint8); cv2.fillPoly(m, [np.int32(P * 2 * 16)], 255, cv2.LINE_AA, 4); return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(f32) / 255
@functools.lru_cache(1)
def stjerne():
    w, h = 1500, 2420; X, Y = gitter(w, h); X = X - w / 2 + 540; Y = Y - h / 2 + 960; L_ = [Lampe(260, 200, 900, (1, .93, .82), 1.45, 1000), Lampe(900, 1500, 900, (.55, .7, 1.), .35, 900)]
    M = Mat('Terrazzo003', 1.5, w, h); K = Mat('Terrazzo003', 2.4, w, h, rot=30); cx, cy = w / 2, h / 2 + 60; P = stjernesti(cx, cy, 560); a = polymaske(P, w, h); a2 = polymaske(stjernesti(cx, cy, 592), w, h); g = (K.farve @ LU)[..., None]; M.farve = M.farve * (1 - a[..., None]) + (f32((.52, .070, .055)) * (.72 + 2.2 * g)) * a[..., None]; M.ru = np.clip(M.ru * .55, .1, 1); I = flade(M, L_, rum=(.06, .06, .07), blank=.8, xy=(X, Y))
    # messing: kanten, navnet og et kamera
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); f = skia.Font(_tf('anton'), 178); t = 'MIG'; b = sum(f.measureText(q) + 14 for q in t) - 14; x = cx - b / 2; p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)
    for q in t: c.drawString(q, x, cy - 66, f, p); x += f.measureText(q) + 14
    r = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=9); c.drawCircle(cx, cy + 122, 92, r); c.drawRoundRect(skia.Rect.MakeXYWH(cx - 52, cy + 88, 104, 74), 12, 12, p); c.drawRect(skia.Rect.MakeXYWH(cx - 20, cy + 74, 40, 18), p); k = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kClear); c.drawCircle(cx, cy + 125, 25, k); c.drawCircle(cx, cy + 125, 15, p); e = _rgba(S)[..., 3]; ms = np.clip(np.maximum(e, a2 - a), 0, 1); n = cv2.GaussianBlur(ms, (0, 0), 1.6); gx, gy = cv2.Sobel(n, cv2.CV_32F, 1, 0) / 4, cv2.Sobel(n, cv2.CV_32F, 0, 1) / 4; sk = stoej(w, h, 7, 5, 2); G = f32((.80, .50, .17)) * (.50 + .45 * np.clip(1 - np.hypot(X - 330, Y - 420) / 1500, 0, 1) + .22 * sk + 1.6 * (gx * -.5 + gy * -.8))[..., None]; I = I * (1 - ms[..., None]) + np.clip(G, 0, None) * ms[..., None]
    # selve arket: tynd vinyl på et trægulv, kanterne bøjer op
    d = np.minimum(np.minimum(np.arange(w), w - 1 - np.arange(w))[None, :], np.minimum(np.arange(h), h - 1 - np.arange(h))[:, None]).astype(f32); I *= (1 + .8 * np.exp(-((d - 26) / 12) ** 2) - .35 * np.exp(-((d - 60) / 26) ** 2))[..., None]; ark = np.dstack([I, np.ones((h, w), f32)]); ark[-190:, -230:] = hjoerne(ark[-190:, -230:])
    q = 2.2; gw, gh = 1700, 2700; GX, GY = gitter(gw, gh); GM = Mat('WoodFloor051', .62, gw, gh, rot=90); gulv = flade(GM, [Lampe(700, 700, 900, (1, .92, .80), .95, 1100)], rum=(.05, .055, .065), blank=.5, xy=((GX - gw / 2) * .9 + 540, (GY - gh / 2) * .9 + 960)); V = [Lag(gulv, 0, 60, q), Lag(skygge_lag(ark[::2, ::2], 16, .8), 22, 34, 2.), Lag(ark, 0, 0)]
    import oppefra
    for n, x, y, b, r in (('sko_h', -330, 1700, 560, 172), ('sko_v', 170, 1660, 560, 187)):
        S = skia.Surface(1000, 1000); c = S.getCanvas(); c.clear(0); oppefra.tegn(c, n, 500, 500, b, rot=r, lampe=(300, 200, 900), skygge=0.); Q = rgba(S); V += [Lag(skygge_lag(Q, 22, .75), x + 20, y + 30), Lag(Q * f32((1.1, 1.1, 1.1, 1)), x, y)]
    return Verden(*V)
def hjoerne(K):
    """hjørnet er bukket om: bagsiden er hvid papir"""
    h, w = K.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(f32); u = (x / w + y / h) - 1.; m = np.clip(u * 90 + .5, 0, 1); K = K.copy(); K[..., 3] *= 1 - m; K[..., :3] *= (1 - m)[..., None]; b = np.clip((u + .42) * 90, 0, 1) * (1 - m) * np.clip((1 - np.abs(x / w - y / h) - .02) * 40, 0, 1); f = (.42 + .75 * np.clip((u + .42) / .42, 0, 1) ** .7 - .5 * np.exp(-(u / .05) ** 2)); K[..., :3] = K[..., :3] * (1 - b[..., None]) + (f32((.80, .78, .72)) * f[..., None]) * b[..., None]; return K
# ---------------------------------------------------------------- 12: de tre byer er postkort på køleskabet
def magnet(d, farve): y, x = np.mgrid[0:d, 0:d].astype(f32); r = np.hypot(x - d / 2, y - d / 2) / (d / 2 - 1.5); a = np.clip((1 - r) * d / 2, 0, 1); z = np.sqrt(np.clip(1 - np.clip(r, 0, 1) ** 4, 0, 1)); I = f32(farve) * (.35 + .8 * z * (.7 + .5 * (1 - y / d)))[..., None] + (.65 * np.exp(-(((x - d * .36) / (d * .13)) ** 2 + ((y - d * .30) / (d * .09)) ** 2)))[..., None]; return np.dstack([I * a[..., None], a]).astype(f32)
def skilt_papir(w, h, tegn, papir_=(.80, .77, .68), seed=1): S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); tegn(c); q = rgba(S); I = f32(papir_) * (.90 + .12 * stoej(w, h, 240, seed, 3))[..., None]; I = I * (1 - q[..., 3:]) + q[..., :3]; return np.dstack([I, np.ones((h, w), f32)]).astype(f32)
def menukort(c):
    f = lambda n, st: skia.Font(_tf(n), st); R, B_ = skia.Paint(AntiAlias=True, Color=0xFFB3161A), skia.Paint(AntiAlias=True, Color=0xFF1A1A1A); c.drawRect(skia.Rect.MakeWH(900, 250), R); q = f('anton', 170); c.drawString('NAPOLI', 450 - q.measureText('NAPOLI') / 2, 180, q, skia.Paint(AntiAlias=True, Color=0xFFF6EFDF)); q = f('inter-900', 34); c.drawString('PIZZA & GRILL', 450 - q.measureText('PIZZA & GRILL') / 2, 228, q, skia.Paint(AntiAlias=True, Color=0xFFF6EFDF))
    for i, (n, p) in enumerate((('17  Paris', '75,-'), ('18  Venedig', '75,-'), ('19  Milano', '80,-'), ('20  Napoli', '85,-'), ('21  Børnepizza', '55,-'))): y = 360 + 105 * i; c.drawString(n, 60, y, f('inter-900', 58), B_); c.drawString(p, 700, y, f('inter-900', 58), R)
def seddel_mor(c):
    f = skia.Font(_tf('reenie'), 150); p = skia.Paint(AntiAlias=True, Color=0xFF1D2C66); [c.drawLine(0, 130 + 112 * i, 900, 130 + 112 * i, skia.Paint(AntiAlias=True, Color=0x553A5AA8, StrokeWidth=3)) for i in range(7)]
    for i, s in enumerate(('Kommer du', 'hjem og spiser?', '', 'Kh. mor')): c.drawString(s, 50 if i < 3 else 420, 205 + 112 * i, f, p)
@functools.lru_cache(1)
def koel():
    w, h = 2000, 2700; X, Y = gitter(w, h); st = stoej(w, h, 900, 3, 2); L_ = .50 + .20 * np.exp(-((X - 640) / 420) ** 2) + .10 * st - .10 * (Y / h); L_ *= 1 + .012 * (stoej(w, h, 9, 5, 2) - .5); D_ = np.repeat(L_[..., None], 3, 2) * f32((1., .99, .95)); sp = 640; D_[sp - 9:sp + 9] = .02; D_[sp + 9:sp + 16] *= 1.35; D_[sp - 26:sp - 9] *= np.linspace(1, .6, 17, dtype=f32)[:, None, None]; V = [Lag(D_, 0, 240, 2.4)]
    B_ = [('paris', dict(), 0, .5), ('venedig', dict(), 0, .5), ('milano', dict(), .0, .5)]
    for i, ((n, k, a, b), (x, y, r)) in enumerate(zip(B_, KORT)):
        G = daekke(foto(n, **k), 1090, 1938, .5, .55 if n != 'milano' else .8); P_ = papir(np.clip(G, 0, 1), 22, .05, i + 5); rr = (lambda r: lambda t: dict(v=r))(r); V += [Lag(skygge_lag(P_[::2, ::2], 13, .7), x + 20, y + 30, 2., bev=rr), Lag(P_, x, y, bev=rr), Lag(skygge_lag(magnet(150, (0, 0, 0)), 10, .6), x + 12, y - 1000 + 22), Lag(magnet(150, ((.62, .03, .03), (.03, .03, .035), (.62, .03, .03))[i]), x, y - 1000)]
    for q, x, y, r, s, m in ((skilt_papir(900, 880, menukort, seed=3), -780, 1760, .03, 1.25, (.03, .03, .035)), (skilt_papir(900, 760, seddel_mor, (.82, .74, .34), 4), 640, 1700, -.045, 1.1, (.62, .03, .03))): rr = (lambda r: lambda t: dict(v=r))(r); V += [Lag(skygge_lag(q, 18, .7), x + 18, y + 28, s, bev=rr), Lag(q, x, y, s, bev=rr), Lag(magnet(130, m), x, y - q.shape[0] * s / 2 + 34)]
    return Verden(*V)
KORT = [(-1330, 40, -.028), (0, 0, .0), (1330, 60, .03)]
# ---------------------------------------------------------------- 13: vennerne er skygger af overtøj
def person(c, x, y, s, slags):
    p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); c.save(); c.translate(x, y); c.scale(s, s); c.drawOval(skia.Rect.MakeXYWH(-62, -330, 124, 152), p); a = skia.Path(); a.moveTo(-34, -200); a.lineTo(34, -200); a.lineTo(40, -150); a.cubicTo(120, -130, 168, -100, 182, 10); a.lineTo(205, 420); a.lineTo(230, 1100); a.lineTo(-230, 1100); a.lineTo(-205, 420); a.lineTo(-182, 10); a.cubicTo(-168, -100, -120, -130, -40, -150); a.close(); c.drawPath(a, p)
    if slags == 'kasket': c.drawArc(skia.Rect.MakeXYWH(-70, -345, 140, 130), 180, 180, True, p); c.drawRoundRect(skia.Rect.MakeXYWH(20, -286, 110, 18), 9, 9, p)
    if slags == 'hat': c.drawOval(skia.Rect.MakeXYWH(-130, -308, 260, 42), p); c.drawRoundRect(skia.Rect.MakeXYWH(-66, -392, 132, 110), 30, 30, p)
    if slags == 'knold': c.drawCircle(18, -352, 40, p); c.drawOval(skia.Rect.MakeXYWH(-76, -326, 152, 170), p)
    c.restore()
@functools.lru_cache(1)
def venner():
    B = foto('jakker'); s = 1080 / 760.; cx, cy = 3420., 1330.; h, w = B.shape[:2]; V = [Lag(op(B, 1400), (w / 2 - cx) * s, ((h - 1400) / 2 - cy) * s, s)]; S = skia.Surface(1500, 2300); c = S.getCanvas(); c.clear(0)
    for x, y, k, sl in ((430, 1010, 1.02, 'hat'), (780, 900, 1.12, 'knold'), (1120, 1060, .98, 'kasket')): person(c, x, y, k, sl)
    m = _rgba(S)[..., 3]; m = cv2.warpAffine(m, f32([[1, -.06, 60], [0, 1, 0]]), (1500, 2300)); m = .25 * bloed(m, 26) + .75 * bloed(m, 8); f = np.zeros((2300, 1500), f32); y, x = np.mgrid[0:2300, 0:1500].astype(f32); f = np.clip((x - 40 + .05 * y) / 60, 0, 1) * np.clip((1470 - x) / 60, 0, 1) * np.clip((y - 60) / 60, 0, 1) * np.clip((2260 - y) / 60, 0, 1); f = bloed(f, 14); L_ = f * (1 - .80 * m); V.append(Lag(np.dstack([L_ * 1.05, L_ * .62, L_ * .26]).astype(f32), 0, 60, 1., plus=True, navn='sol', lys=lambda t: SOL(t))); V.append(Lag(np.dstack([np.zeros(L_.shape + (3,), f32), .55 * m * f]), 0, 60, vis=lambda t: min(1., SOL(t))))
    A = fri('hat', 330); X, Y = (2960 - cx) * s, (430 - cy) * s; V += [Lag(skygge_lag(A, 12, .6), X + 12, Y + 20, d=.03), Lag(A * f32((.9, .9, .9, 1)), X, Y, d=.03)]; return Verden(*V)
SOL = lambda t: 1.
# ---------------------------------------------------------------- 14: natklubben er på badeværelset
@functools.lru_cache(1)
def klub():
    B = foto('tinsel'); h, w = B.shape[:2]; q = 1080 / 1560.; cx, cy = 1215., 1830.; fl = 2130; M = Mat('Tiles074', 1.0, 1700, 2700); X, Y = gitter(1700, 2700); W_ = flade(M, [Lampe(300, 300, 700, (1, 1, 1), .62, 900)], rum=(.05, .055, .06), blank=.10, xy=(X * .8, Y * .8)); V = [Lag(W_, 0, 0, 2.)]; u = lambda x, y: ((x - cx) * q, (y - cy) * q)
    # folieforhænget hænger på badeforhængets stang, og bordet er vaskemaskinen med en dug
    G = B[:fl].copy(); up = 260; G = np.vstack([G[1:up + 1][::-1], G]); r = np.random.default_rng(3); a = np.ones(G.shape[:2], f32); e1 = np.cumsum(r.normal(0, 1.2, G.shape[0])); k1 = 40 + 26 * np.sin(np.arange(G.shape[0]) / 170.) + e1 * .5; k2 = w - 44 - 22 * np.sin(np.arange(G.shape[0]) / 140. + 1); xx = np.arange(w, dtype=f32)[None]; a *= np.clip((xx - k1[:, None]) / 2, 0, 1) * np.clip((k2[:, None] - xx) / 2, 0, 1); Q = np.dstack([G * a[..., None], a]).astype(f32); X, Y = u(w / 2, fl - G.shape[0] / 2); V += [Lag(skygge_lag(Q[::3, ::3], 14, .7), X + 34, Y + 26, q * 3), Lag(Q, X, Y, q)]
    st = np.zeros((40, 2400, 4), f32); z = np.sin(np.linspace(.1, 3.04, 40)); st[..., :3] = (.10 + .75 * z ** 3)[:, None, None] * f32((.9, .95, 1)); st[..., 3] = 1; V += [Lag(st, X, Y - G.shape[0] * q / 2 + 6, 1.4)]
    D_ = B[fl:].copy(); n = D_.shape[0]; xx = np.arange(w, dtype=f32)[None]; yy = np.arange(n, dtype=f32)[:, None]; a = np.clip((xx - (60 - .03 * yy)) / 2, 0, 1) * np.clip((w - 60 + .03 * yy - xx) / 2, 0, 1); D_ = np.dstack([D_ * a[..., None], a]).astype(f32); X2, Y2 = u(w / 2, fl + n / 2); vm = vaskemaskine(1900, 1500); V += [Lag(vm, X2, Y2 + n * q / 2 + 700), Lag(skygge_lag(D_[::3, ::3], 9, .6), X2, Y2 + 22, q * 3), Lag(D_, X2, Y2, q)]
    for nn, b, x, y, sp in (('cola2', 900, 2650, 3420, False), ('cola', 420, 10, 3090, False)): A = fri(nn, b, spejl=sp); X, Y = u(x, y); V += [Lag(skygge_lag(A, 16, .6), X + 10, Y - A.shape[0] / 2 + 18, d=.03), Lag(A, X, Y - A.shape[0] / 2, d=.03)]
    return Verden(*V)
def vaskemaskine(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(f32); I = np.full((h, w, 3), .55, f32) * (1.05 - .5 * y / h)[..., None]; I[190:198] *= .4; cx, cy, r = w / 2, 720., 430.; d = np.hypot(x - cx, y - cy); rg = np.clip((r - d) / 2, 0, 1); ri = np.clip((r * .72 - d) / 2, 0, 1); an = np.arctan2(y - cy, x - cx); K = (.30 + .42 * np.sin((d - r * .72) / (r * .28) * 3.1) * (.7 + .3 * np.cos(an + 2.2)))[..., None] * f32((.92, .96, 1.)); I = I * (1 - rg[..., None]) + K * rg[..., None]; g = (.012 + .10 * np.exp(-(((x - cx + 120) / 90) ** 2 + ((y - cy + 150) / 60) ** 2)))[..., None] * f32((1, 1.05, 1.1)); I = I * (1 - ri[..., None]) + g * ri[..., None]; cv2.circle(I, (w - 260, 95), 58, (.16, .17, .18), -1, cv2.LINE_AA); cv2.circle(I, (w - 260, 95), 46, (.62, .64, .66), -1, cv2.LINE_AA); cv2.rectangle(I, (240, 60), (620, 130), (.20, .21, .22), -1); return np.dstack([I, np.ones((h, w), f32)]).astype(f32)
# ---------------------------------------------------------------- 15: løbebåndet
def ben(n, haeld_, frem=1700):
    """et ben fra fotoet, der fortsætter op ud af billedet"""
    A = cv2.imread(FR + n + '.png', -1); h, w = A.shape[:2]; a = A[..., 3].astype(f32) / 255; a = np.clip((cv2.GaussianBlur(a, (0, 0), 3) - .55) / .35, 0, 1); I = lin(A[..., :3])[..., ::-1] * 1.55; r = a[2].copy(); O = np.zeros((frem, w), f32); g = np.zeros((frem, w), f32)
    for k in range(frem): O[k] = np.interp(np.arange(w) + haeld_ * (frem - k), np.arange(w), r, 0, 0)
    U = np.repeat((.0035 + .002 * stoej(w, frem, 30, 3, 2))[..., None], 3, 2); a = np.vstack([O, a]); return np.dstack([np.vstack([U, I]) * a[..., None], a]).astype(f32)
@functools.lru_cache(1)
def loeb():
    """(hjemme, storyen): de samme ben to steder. Benene svinger om hoften i takt"""
    q = 1080 / 1760.; cx, cy = 2100., 700.; V, U = [], []; h, w = 2144, 3600; u = lambda x, y: ((x - cx) * q, (y - cy) * q); G = foto('lob1')[440:, 1000:2900:1][::2, ::2] * 1.5; G = np.hstack([G[:, ::-1], G, G[:, ::-1]]); v = G[:240]; op_ = np.vstack([v, v[::-1], v, v[::-1], v, v[::-1]]); T_ = np.vstack([op_, G, np.full((400, G.shape[1], 3), .006, f32)]); T_[:1440] *= (np.clip((np.arange(1440) - 330) / 900., 0, 1) ** 1.3)[:, None, None]; X, Y = u(2000, 480 + (T_.shape[0] / 2 - 1440) * 2); V.append(Lag(T_, X, Y, q * 2))
    hv = daekke(foto('hav'), 2600, 2100, .55, .3); U.append(Lag(hv, 0, -640, 1.)); vj = asfalt(); U.append(Lag(vj, 0, 1010, 1., bev=lambda t: dict(x=VEJ(t))))
    hx, hy = u(1500, -1500)
    for i, (n, hl) in enumerate((('ben1', .42), ('ben2', .22))):
        Q = ben(n, hl); X, Y = u(w / 2, h / 2 - 850); bv = (lambda i, X, Y: lambda t: sving(X - hx, Y - hy, *BEN(t, i)))(i, X, Y); L_ = Lag(Q[::2, ::2], X, Y, q * 2, bev=bv); sk = np.zeros((60, 240, 4), f32); yy, xx = np.mgrid[0:60, 0:240]; sk[..., 3] = .75 * np.exp(-(((xx - 120) / 62) ** 2 + ((yy - 30) / 12) ** 2)); SX, SY = u((1640, 2440)[i], 1600); S_ = Lag(sk, SX, SY, 4., bev=(lambda i: lambda t: dict(x=-1500 * BEN(t, i)[0], s=1.)) (i)); V += [S_, L_]; U += [S_, L_]
    return Verden(*V), Verden(*U)
def sving(rx, ry, v, dy): c, s = math.cos(v), math.sin(v); return dict(x=rx * c - ry * s - rx, y=rx * s + ry * c - ry + dy, v=v)
BEN = lambda t, i: (0., 0.)
def asfalt(): w, h = 3400, 1300; G = Mat('white_plaster_02', 2.2, w, h).farve; g = (G @ LU)[..., None]; g = g / g.mean(); r = stoej(w, h, 4, 3, 2)[..., None]; I = (.20 * g * (.8 + .4 * r)) * f32((1.05, .98, .88)) * np.linspace(1.25, .7, h, dtype=f32)[:, None, None]; I[:26] = .55; I[26:40] = .10; return np.dstack([I, np.ones((h, w), f32)]).astype(f32)
VEJ = lambda t: 0.

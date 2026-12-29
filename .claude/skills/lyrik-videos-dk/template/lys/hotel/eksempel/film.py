"""Kundo - Shen Mao: Hotel Shen Mao. 28 takter = 56,5 s.   ROD=arbejdsmappe python3 film.py stil MAPPE/ n1 n2 ... | del a b ud.mp4"""
import sys, os, math, json, subprocess, functools
HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER, HER + '/..', HER + '/../..', HER + '/../../../ting']
from lys import *; from hotel import Hotel, Kam, NC, NR, G
import tekst, oppefra, skilte
ROD = os.environ['ROD']; T, N = 56.5, 1695; O_ = tekst.O; SLAG = O_['slag']; TAKT = 2.01753
FOLK = ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8', 'p9']
HO = Hotel(ROD + '/st', ROD + '/fo', ROD + '/fri', [(f'r{i}', .5) for i in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)], FOLK, [('r4', .5), ('r8', .6), ('r11', .4), ('r1', .3), ('r9', .5)])
HOV = (lambda q: (q.permuted(np.tile(np.arange(9), (NR, 8))[:, :NC], axis=1), q.uniform(-.09, .09, (NR, NC)), q.uniform(.60, .80, (NR, NC))))(np.random.default_rng(11))          # hvem der bor hvor
NET = np.load(ROD + '/net.npz'); Y, X = HO.y, HO.x; R1, R2, R3 = HO.r1, HO.r2, HO.r3; c3 = f32
s_ = lambda t, a, b: blod(d_(t, a, b))                                   # bloedt fra a til b
def sm(q): q = np.clip(q, 0, 1); return q * q * (3 - 2 * q)
def boelge(t, t0, dur, vej, i=.10):
    """hvert vindue skifter paa sit eget tidspunkt. vej = 0-1-billede: hvornaar i boelgen"""
    return sm((t - t0 - vej * dur) / i)
NED, OP = Y / NR, 1 - Y / NR; HOEJ, VEN = X / NC, 1 - X / NC
def fra(u, v): r = np.hypot(X - u, Y - v); return r / r.max()
def over(S, m, E=None, O=None, B=None, glat=None):
    if E is not None: S.E = S.E * (1 - m[..., None]) + np.asarray(E, f32) * m[..., None]
    if O is not None: S.O = S.O * (1 - m) + O * m
    if B is not None: S.B = S.B * (1 - m) + B * m
    if glat is not None: S.glat = max(S.glat, glat * float(m.mean() > .5))
ORANGE, ROED, GUL, VARM, HVID, BLAA = f32((1., .36, .07)), f32((1., .10, .035)), f32((1.05, .64, .15)), f32((1.25, .86, .52)), f32((1.15, 1.05, .92)), f32((.30, .58, 1.3))
# ---------------------------------------------------------------- kameraet: (fra, til, start, slut) og en blid vej imellem
GADE = (51.5, 101.30, 11., .285); GADE2 = (41.4, 101.30, 11., .285)
STED = [(0., 3.70, GADE, (51.75, 101.24, 9.3, .325)), (4.30, 5.25, (53.2, 82, 33, .05), (52.6, 80, 34, .04)), (5.95, 7.86, (31.5, 55, 85, 0), (31.5, 56, 79, 0)), (8.30, 9.70, (32, 3.6, 43, .05), (32, 4.2, 40.5, .05)), (10.02, 11.35, (32, 25.6, 42.5, 0), (32, 25, 40.5, 0)),
        (12.08, 15.34, (30.5, 41.35, 6.7, 0), (30.7, 41.7, 6.2, 0)), (15.95, 18.35, (32, 57, 84, 0), (32, 58, 74, 0)), (18.66, 20.35, (32, 57, 84, 0), (32, 58, 80, 0)), (20.95, 22.36, (28, 42, 32, 0), (29, 42.5, 28, 0)), (22.86, 24.08, (30.2, 42.6, 12.8, 0), (30, 42.4, 11.8, 0)),
        (24.55, 25.75, (34, 30, 64, 0), (33, 33, 60, 0)), (26.56, 27.10, (32, 81, 46, .03), (32, 79, 48, .03)), (27.65, 28.52, (32, 57, 84, 0), (32, 57, 80, 0)), (28.95, 29.90, (31.5, 50, 15, 0), (31.5, 50.3, 14.2, 0)), (30.24, 30.52, (32, 58, 76, 0), (32, 58, 74, 0)),
        (30.95, 31.25, (30.5, 88, 25, .02), (30.5, 84, 25, .02)), (32.72, 33.02, (30.5, 12, 25, 0), (30.5, 11, 25, 0)), (33.30, 34.62, (35.5, 37.2, 5.3, -.04), (35.4, 38.2, 5.8, -.06)), (35.05, 36.90, (34, 41.2, 11, -.03), (34, 46, 12.2, -.03)), (37.25, 38.50, (32, 55, 84, 0), (32, 56, 76, 0)),
        (38.72, 39.92, (32, 56, 78, 0), (32, 56, 74, 0)), (40.16, 40.98, (30.5, 51.4, 9.2, 0), (30.5, 51.6, 8.4, 0)), (41.30, 42.10, (30.5, 52.26, 1.85, 0), (30.5, 52.27, 1.72, 0)), (42.55, 42.70, (30.5, 51, 27, 0), (30.5, 51, 28, 0)), (43.00, 44.95, (32, 55, 86, 0), (32, 55, 80, 0)),
        (45.10, 46.62, (32, 55, 84, 0), (32, 56, 79, 0)), (46.95, 47.12, (32, 88, 30, .02), (32, 86, 30, .02)), (48.22, 48.62, (32, -9, 44, .22), (32, -10, 44, .24)), (49.12, 52.20, GADE2, (41.1, 101.24, 9.5, .32)), (52.90, 55.62, (44.0, 81.6, 56, 0), (44.0, 81.4, 54, 0)), (56.40, 56.5, GADE, GADE)]
def kam_raa(t):
    t = t % T
    for i, (a, b, p, q) in enumerate(STED):
        if t < a:
            _, b0, _, p0 = STED[i - 1]; k = (t - b0) / (a - b0); k = k * k * k * (k * (6 * k - 15) + 10); r = list(zip(p0, p)); D = math.exp(mix(math.log(r[2][0]), math.log(r[2][1]), k)); return [mix(*r[0], k), mix(*r[1], k), D, mix(*r[3], k)]
        if t <= b: k = (t - a) / (b - a); return [mix(x, y, k) for x, y in zip(p, q)]
    return list(GADE)
STOED = [(8.32, .35), (8.91, .35), (26.57, 2.2), (28.60, 1.3), (33.19, .5), (38.14, .8), (40.14, .5)]
def kam(t):
    cx, cv, D, p = kam_raa(t); w = 2 * math.pi / T; k = min(D, 40) * .0011; cx += k * (math.sin(w * 23 * t) + .6 * math.sin(w * 41 * t + 1)); cv += k * (.8 * math.sin(w * 29 * t + 2) + .5 * math.sin(w * 47 * t)); rol = .0022 * math.sin(w * 19 * t + .7)
    # øllet: kameraet foelger skummet op
    if 31.25 < t < 32.72: k_ = d_(t, 31.25, 32.72); cv = mix(84, 12, .5 * blod(k_) + .5 * k_)
    for a, st in STOED:
        if t >= a: q = st * math.exp(-7 * (t - a)) * D * .0065; cx += q * math.sin(61 * (t - a) + 1); cv += q * math.sin(73 * (t - a)); rol += .004 * st * math.exp(-7 * (t - a)) * math.sin(50 * (t - a))
    return Kam(cx, cv, D, p, rol)
# ---------------------------------------------------------------- billeder i vinduerne
def foto_net(fil, x0, y0, b, gamma=.8, maet=1.25, hvid=97, r=(0, 100)):
    I = lin(cv2.imread(f'{ROD}/fo/{fil}.jpg'))[..., ::-1].astype(f32); k = b / 64; Q = cv2.warpAffine(cv2.GaussianBlur(I, (0, 0), max(.4, k * .45)), f32([[1 / k, 0, -x0 / k], [0, 1 / k, -y0 / k]]), (NC, NR)); g = Q.mean(2, keepdims=True); Q = np.clip(g + (Q - g) * maet, 0, None); h = np.percentile(g[g > 0], hvid); Q = (Q / h) * (np.clip(g / h, 1e-4, None) ** (gamma - 1)); return np.clip(Q + .5 * (Q - cv2.GaussianBlur(Q, (0, 0), 2)), 0, 1.4)
TIGER = foto_net('tiger', 285, 28, 365, .85, 1.35)
SKRIFT = {k: v.split() for k, v in dict(L='1000 1000 1000 1000 1000 1000 1111', I='1 1 1 1 1 1 1', K='1001 1001 1010 1100 1010 1001 1001', E='1111 1000 1000 1110 1000 1000 1111', F='1111 1000 1000 1110 1000 1000 1000', G='0110 1001 1000 1011 1001 1001 0110', S='0111 1000 1000 0110 0001 0001 1110', R='1110 1001 1001 1110 1010 1001 1001', V='10001 10001 10001 10001 01010 01010 00100', **{'Ø': '01101 10010 10110 10110 11010 10010 11100', 'h': '0110110 1111111 1111111 1111111 0111110 0011100 0001000', '+': '0011100 0011100 1111111 1111111 1111111 0011100 0011100', 't': '0111110 1111111 1111111 1111111 0111110 0011000 0010000', '0': '01110 10001 10001 10001 10001 10001 01110', '1': '00100 01100 00100 00100 00100 00100 01110', '3': '11110 00001 00001 01110 00001 00001 11110', '4': '10010 10010 10010 11111 00010 00010 00010', '5': '11111 10000 11110 00001 00001 10001 01110', ':': '0 0 1 0 1 0 0'}).items()}
def bogst(s, u, v, z=1):
    M = np.zeros((NR, NC), f32)
    for ch in s:
        if ch == ' ': u += 2 * z; continue
        q = f32([[int(a) for a in r] for r in SKRIFT[ch]]); q = np.repeat(np.repeat(q, z, 0), z, 1); a, b = q.shape; c = min(NC, u + b) - u; M[v:v + a, u:u + c] = np.maximum(M[v:v + a, u:u + c], q[:, :c]); u += b + z
    return M
def lagr(n, vx=.35, vy=.5, v=(1.5, 1.3, 1.1), him=.55):
    """en fotograferet ting som forudganget RGBA i lineaert lys"""
    K, A, _, _ = oppefra.lager(n); w = oppefra.vaegte(vx, vy); I = sum(K[i] * w[i] for i in range(5)) * f32(v) + K[5] * him; return np.dstack([I, A]).astype(f32)
def plade(n): I = cv2.imread(f'{ROD}/st/{n}.png', -1).astype(f32)[..., [2, 1, 0, 3]] / 65535; I[..., :3] *= I[..., 3:]; return I
def frit(f, st=None): I = cv2.imread(f, -1).astype(f32); a = I[..., 3:] / 255; I = np.dstack([lin(I[..., :3])[..., ::-1] * a, a]); return I if st is None else cv2.resize(I, None, fx=st / I.shape[1], fy=st / I.shape[1], interpolation=cv2.INTER_AREA)
@functools.lru_cache(40)
def ting(n):
    if n == 'gondol':          # manden staar i kurven: rækværket er foran ham
        G = plade('gondol'); A = frit(f'{ROD}/fri/arbejder.png', 330); A[..., :3] *= .9; Q = np.zeros_like(G); h, w = A.shape[:2]; x, y = 300, 905 - h; Q[y:y + h, x:x + w] = A; return Q * (1 - G[..., 3:]) + G
    if n in ('tv', 'stol', 'sten'): return plade(n)
    if n == 'telefon': return frit(f'{ROD}/fri/telefon.png')
    if n in ('mercedes', 'bmw', 'nokia'): return frit(f'{HER}/../../../ting/maerker/foto/{n}.webp')
    if n == 'vej': q = skilte.vejskilt('E45', 'Vejle'); I = (q if isinstance(q, np.ndarray) else q.toarray(colorType=skia.kRGBA_8888_ColorType)).astype(f32) / 255; I = I[..., :4]; a = I[..., 3:]; return np.dstack([np.power(np.clip(I[..., :3] / np.maximum(a, 1e-3), 0, 1), 2.2) * a, a]).astype(f32)
    if n == 'maane': I = lin(cv2.imread(f'{ROD}/fo/maane.jpg'))[..., ::-1].astype(f32); I = np.maximum(I - .012, 0) * 2.6; h, w = I.shape[:2]; y, x = np.mgrid[0:h, 0:w]; g = cv2.GaussianBlur(I.mean(2), (0, 0), 3); a = np.clip((g - .02) * 11, 0, 1); I = I * a[..., None]; return np.dstack([I, a]).astype(f32)
    return lagr(n)
@functools.lru_cache(1)
def jord():
    from global_land_mask import globe; la = np.linspace(89.9, -89.9, 512); lo = np.linspace(-179.9, 179.9, 1024); G = globe.is_land(la[:, None] * np.ones((1, 1024)), lo[None] * np.ones((512, 1))).astype(f32); return cv2.GaussianBlur(G, (0, 0), 1.2)
@functools.lru_cache(1)
def skyer(): return np.roll(stoej(1024, 512, 120, 33, 5) * .6 + stoej(1024, 512, 40, 34, 4) * .4, 200, 1)
def klode(t, u0=32., v0=61., r=27.):
    """jordkloden i vinduerne med rigtige kyster, drejer. Danmark er vendt mod os"""
    x, y = (X - u0) / r, (Y - v0) / r; d = x * x + y * y; z = np.sqrt(np.clip(1 - d, 0, 1)); m = np.clip((1 - np.sqrt(d)) * r * .9, 0, 1); hl = math.radians(38); a, b = -y * math.cos(hl) + z * math.sin(hl), z * math.cos(hl) + y * math.sin(hl); la = np.arcsin(np.clip(a, -1, 1)); lo = np.arctan2(x, b) + math.radians(16) - .55 * (t - 28.1); mx, my = ((lo / (2 * np.pi) + .5) % 1 * 1023).astype(f32), ((.5 - la / np.pi) * 511).astype(f32); L = np.clip(cv2.remap(jord(), mx, my, cv2.INTER_LINEAR), 0, 1); sky = np.clip(cv2.remap(skyer(), mx, my, cv2.INTER_LINEAR) * 2.6 - 1.55, 0, .85)[..., None]; ly = np.clip(.10 + 1.05 * (z * .66 - x * .52 - y * .42), .02, 1.3); gr = np.degrees(np.abs(la)); oe = np.exp(-((gr - 24) / 8.) ** 2)[..., None]
    C = (1 - L)[..., None] * f32((.012, .10, .52)) + L[..., None] * (f32((.10, .36, .07)) * (1 - oe) + f32((.92, .56, .22)) * oe); C = C * (1 - sky) + sky * f32((1., 1.02, 1.05)); g = np.exp(-np.clip(np.sqrt(d) - 1, 0, 9) * 8) * (1 - m) * np.clip(.35 - x * .5 - y * .4, .05, 1); return C * (ly * m)[..., None] * 1.7 + g[..., None] * f32((.10, .42, 1.2))
def motorvej(t):
    """hvide forlygter imod os og roede baglygter foran, langt ud i horisonten"""
    z = 6; I = np.zeros((NR * z, NC * z, 3), f32); vx, vy = 32 * z, 40 * z; f = 62 * z; P = lambda x, d: (int((vx + x / d * f)), int(vy + f * .98 / d)); s = 1.8 * t
    for x in (-1.02, -.06, .06, 1.02): cv2.line(I, P(x, 40), P(x, 1.), (.16, .12, .07), max(1, z // 2), cv2.LINE_AA)
    for x in (-.54, .54):
        for i in range(26):
            a = (i * .9 - s * 2.4) % 23.4 + .75; b = a + .38; cv2.fillConvexPoly(I, np.int32([P(x - .022, a), P(x + .022, a), P(x + .022, b), P(x - .022, b)]), (.95, .9, .8), cv2.LINE_AA)
    for i in range(16):          # lysmaster i siden
        a = (i * 1.5 - s * 2.4) % 24 + .8
        for sd in (-1, 1): x, y = P(sd * 1.22, a); y2 = int(vy - f * .62 / a); cv2.line(I, (x, y), (x, y2), (.05, .04, .03), max(1, int(z * .5 / a + .6))); cv2.circle(I, (x - int(sd * .1 * f / a), y2), max(1, int(2.4 * z / a)), (1.5, .8, .28), -1, cv2.LINE_AA)
    r = np.random.default_rng(6)
    for i in range(15):
        ba, fa, o = r.integers(0, 2), r.uniform(.5, .95), r.uniform(0, 24)
        for sd, fart, c in ((-1, -5.2, (1.5, 1.4, 1.2)), (1, 1.5, (1.5, .09, .04))):
            a = (o + i * 1.6 + fart * fa * t) % 24 + .85; x = sd * (.30 + .50 * ba)
            for k in (-.075, .075):
                p, q = P(x + k, a), P(x + k, a * 1.16); p, q = (p[0], p[1] - int(f * .13 / a)), (q[0], q[1] - int(f * .13 / a)); cv2.line(I, p, q, tuple(v * .55 for v in c), max(1, int(2.5 * z / a))); cv2.circle(I, p, max(1, int(3.1 * z / a)), c, -1, cv2.LINE_AA)
    Q = cv2.resize(I, (NC, NR), interpolation=cv2.INTER_AREA); h = np.exp(-np.abs(Y - 40) / 3.2)[..., None] * f32((.30, .12, .05)); return Q * 1.25 + h
@functools.lru_cache(1)
def spektrum():
    """sangens rigtige lyd: 64 toner fra bas til diskant for hvert billede"""
    import soundfile as sf; x, sr = sf.read(ROD + '/lyd/loop.wav'); x = x.mean(1) if x.ndim > 1 else x; n = 4096; w = np.hanning(n); f = np.fft.rfftfreq(n, 1 / sr); g = np.geomspace(45, 9000, 65); U = np.zeros((N, 64), f32); x = np.concatenate([x[-n:], x, x[:n]])
    for i in range(N):
        a = int(n + i / 30 * sr - n * .4); S = np.abs(np.fft.rfft(x[a:a + n] * w))
        for b in range(64): m = (f >= g[b]) & (f < max(g[b + 1], g[b] + sr / n * 1.1)); U[i, b] = S[m].max() * (g[b] / 200) ** .35 if m.any() else 0
    U = np.log1p(U * 1.2); lo, hi = np.percentile(U, 25, axis=0), np.percentile(U, 98, axis=0); U = np.clip((U - lo) / (hi - lo + 1e-6), 0, 1.15); return U
def mand(t):
    """en, der staar med armene ud: krop, sjael og arme hver for sig"""
    z = 8
    def lag(f): Sk = skia.Surface(NC * z, NR * z); c = Sk.getCanvas(); c.clear(0); c.scale(z, z); f(c, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, Style=skia.Paint.kStrokeAndFill_Style, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)); return cv2.resize(cv2.GaussianBlur(Sk.toarray()[..., 3].astype(f32) / 255, (0, 0), 3), (NC, NR), interpolation=cv2.INTER_AREA)
    def krop(c, p): c.drawOval(skia.Rect.MakeLTRB(27.2, 37.4, 36.8, 49.2), p); p.setStrokeWidth(4.2); q = skia.Path(); q.moveTo(26, 55); q.lineTo(38, 55); q.lineTo(36.4, 71); q.lineTo(37, 76); q.lineTo(27, 76); q.lineTo(27.6, 71); q.close(); c.drawPath(q, p); p.setStrokeWidth(4.6); c.drawLine(32, 48, 32, 54, p); p.setStrokeWidth(5.0); c.drawLine(28.9, 75, 27.4, 97, p); c.drawLine(35.1, 75, 36.6, 97, p)
    def arme(c, p):
        p.setStrokeWidth(4.6)
        for s in (-1, 1): c.drawLine(32 + s * 9.2, 55.6, 32 + s * 19, 62.6, p); p.setStrokeWidth(3.9); c.drawLine(32 + s * 19, 62.6, 32 + s * 28, 55.6, p); c.drawCircle(32 + s * 29, 54.6, 1.1, p); p.setStrokeWidth(4.6)
    K, A = lag(krop), lag(arme); h = np.maximum(K, A); h = np.sqrt(np.clip(cv2.GaussianBlur(cv2.distanceTransform((cv2.resize(h, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC) > .45).astype(np.uint8), 2, 5), (0, 0), 3) / 4, 0, 4)); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=5) / 128 * 4, cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=5) / 128 * 4; n = 1 / np.sqrt(gx * gx + gy * gy + .5); l = np.clip((.62 * gx + .45 * gy + .64 * .7) * n, .06, 1.2); l = cv2.resize(l, (NC, NR), interpolation=cv2.INTER_AREA); return K, A, l
@functools.lru_cache(1)
def manden(): return mand(0)
@functools.lru_cache(1)
def haand():
    """langefingeren op mod penthousen, 22 vinduer bred"""
    from PIL import Image, ImageDraw, ImageFont; I = Image.new('RGBA', (136, 136)); ImageDraw.Draw(I).text((0, 0), '\U0001F595', font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), embedded_color=True); a = np.array(I).astype(f32) / 255; y, x = np.where(a[..., 3] > .3); a = a[y.min():y.max() + 1, x.min():x.max() + 1]; h, w = a.shape[:2]; k = 27 / h; q = cv2.resize(a, (int(round(w * k)), 27), interpolation=cv2.INTER_AREA); g0 = a[..., :3].mean(2) + (1 - a[..., 3]) * .7; g0 = g0 + 2.2 * np.minimum(0, g0 - cv2.GaussianBlur(g0, (0, 0), 5)); mo = cv2.resize(cv2.erode(g0, np.ones((3, 3), np.uint8)), (q.shape[1], 27), interpolation=cv2.INTER_AREA); Q = np.zeros((NR, NC, 5), f32); u = 32 - q.shape[1] // 2; Q[17:44, u:u + q.shape[1]] = np.dstack([q, mo]); g = Q[..., 4]; lo, hi = np.percentile(g[Q[..., 3] > .8], (6, 80)); return np.clip((g - lo) / (hi - lo), .10, 1.1) * Q[..., 3], Q[..., 3]
def blind(s, v):
    P = dict(B='12', L='123', I='24', N='1345', D='145', E='15', O='135', R='1235'); M = np.zeros((NR, NC), f32); u = int(32 - (len(s) * 8 - 3) / 2)
    for ch in s:
        for d in P[ch]: k = int(d) - 1; a, b = u + (k // 3) * 3, v + (k % 3) * 3; M[b:b + 2, a:a + 2] = 1
        u += 8
    return M
# ---------------------------------------------------------------- filmen
LYG = [(37.5, 0), (45.9, 0), (49.45, 2.87 - .0), (54.6, 2.22), (62.5, 0)]
GADELYS = [(24.0, 2.0), (31., 2.35), (39.0, 2.6), (43.35, 2.871), (49.55, 2.87), (53.9, 2.22), (60., 3.05)]          # (vindue, taendt)
def paa(t, t0, t1=1e9): return (d_(t, t0, t0 + .07) * (1 - .35 * math.exp(-9 * max(0, t - t0)) * (math.sin(47 * (t - t0)) > 0)) if t >= t0 else 0.) * (1 - d_(t, t1, t1 + .12))
FLIP = [5.87, 6.33, 6.90]
def dag(t): return s_(t, 20.45, 21.75) * (1 - s_(t, 24.05, 24.5)), s_(t, 24.05, 24.5) * (1 - s_(t, 26.7, 27.6))          # (dag, skumring)
def scene(t):
    S = HO.tom(t); n = int(round(t * 30)) % N; Z = lambda: np.zeros((NR, NC, 3), f32); dg, sk = dag(t); bas = next((math.exp(-6 * (t - b)) for b in reversed(SLAG) if b <= t), 0.)
    # himmel og dagslys
    if dg > 0 or sk > 0:
        S.sky = HO.himmel_mix('nat', 'dag', dg) if t < 24 else (HO.himmel_mix('dag', 'skumring', s_(t, 24.05, 24.5)) if t < 26 else HO.himmel_mix('skumring', 'nat', s_(t, 26.7, 27.6)))
        S.A[..., 5, :] += f32((.8, 1., 1.3)) * 1.5 * dg + f32((.42, .32, .62)) * .8 * sk; S.A[..., 2, :] += f32((1.4, .72, .32)) * 1.15 * dg + f32((.42, .15, .07)) * sk * .5; S.A[..., 0, :] += f32((1.4, .75, .35)) * .45 * dg; S.E *= 1 - .72 * dg
        b = s_(t, 20.9, 22.05); S.sol[:] = (mix(-.30, -.075, b) + .02 * (t - 22), mix(.34, .105, b), .055, 1.7, .92, .42, 6.5 * dg * b, .10 * dg)
    ud_ = boelge(t, .42, .55, fra(51.5, 101)) * (1 - boelge(t, 3.55, .7, fra(57, 80), .2)) + boelge(t, 48.75, .4, fra(41, 100)) * (1 - boelge(t, 55.75, .6, fra(46, 86), .15)); S.E *= (1 - .90 * ud_)[..., None]
    # gadelygterne
    for u, t0 in GADELYS:
        k = paa(t, t0, 12.) if t < 40 else paa(t, {2.0: 51.45, 2.35: 51.10, 2.6: 50.67, 2.871: 51.29, 2.87: 51.35, 2.22: 51.40, 3.05: 51.50}[t0], 55.95)
        if t < 12.4 or t > 48.5:
            S.lygter.append((u, k)) if hasattr(S, 'lygter') else setattr(S, 'lygter', [(u, k)])
            if k > 0: HO.lampe(S, u + .30, 4.2, 3.05, (1., .60, .26), 1.5 * k); HO.punkt(S, u + .3, 99., 3.6, (1., .60, .26), 4.2 * k); pass
    # en bil koerer forbi bag os: lyset glider hen over huset og den vaade gade
    for t0, u0, u1 in ((.95, 38., 66.), (49.35, 54., 28.)):
        p = (t - t0) / 1.25
        if 0 < p < 1: u = mix(u0, u1, p); st = math.sin(math.pi * p) ** .6; HO.punkt(S, u, 100.6, 4.5, (1., .93, .80), 13 * st); HO.lampe(S, u, 7.6, .5, (1., .92, .78), .55 * st); HO.lampe(S, u + 1.0, 7.6, .5, (1., .92, .78), .55 * st)
    # rolige vinduer bag de ting, der falder, saa tingene er det lyseste
    if 34.7 < t < 37.2: S.E = S.E * (1 - .62 * d_(t, 34.75, 35.0) * (1 - d_(t, 36.95, 37.15)))
    # HOTEL-skiltet og taget
    S.hotel = (paa(t, 4.35, 12.) if t < 40 else paa(t, 52.80, 55.95)); hk = S.hotel
    S.tag = (paa(t, 8.32, 55.95), paa(t, 8.91, 55.95))
    if hk > 0:
        for v in (73, 80, 87): HO.punkt(S, 58.3, v, 1.3, (1., .42, .20), 2.6 * hk)
        S.ekstra.append(('hotel', 61, 80, 3.68, 18.4, tuple(f32((1.3, .75, .42)) * hk)))
    if t < 20.4 or t > 45:
        for u, k in ((22, S.tag[0]), (41, S.tag[1])):
            if k > 0: HO.punkt(S, u, -3.4, 4.5, (1., .36, .10), 22 * k)
    # kom og se mig: portraettet
    if 5.5 < t < 8.6:
        a = boelge(t, 5.50, .35, fra(40, 62)); ko = .55 * R1 + .45 * OP; tn = sm((t - 5.80 - ko * .95) / .10); q = NET['smil'][..., None] * VARM; kant = np.exp(-((t - 5.86 - ko * .95) / .09) ** 2) * (t < 7.1); over(S, a * (1 - boelge(t, 7.80, .42, OP)), q * tn[..., None] * (1 + .06 * math.exp(-5 * max(0, t - 6.90)) * (t > 6.9)) + (kant * .5 * (NET['smil'] > .02))[..., None] * GUL, 0., 0., .55 * d_(t, 6.6, 6.9))
    # SHEN MAO: coverets farver loeber ned over hele huset
    if 8.2 < t < 11.9:
        for t0, sd in ((8.32, 0), (8.91, 1)):
            r = (t - t0) * 62; m = np.exp(-((Y - r) / 6.) ** 2) * (t > t0) * (1 - d_(t, t0 + .9, t0 + 1.3)); g = np.clip(Y / 34, 0, 1)[..., None]; c = ROED * g + GUL * (1 - g) if sd else ORANGE * g + ROED * (1 - g); hv = (X < 33) if not sd else (X >= 31); over(S, np.clip(m, 0, 1) * hv * .95, c * 1.5, 0., 0.)
        if t > 9.7:
            q, a = haand(); m = boelge(t, 9.82, .20, np.clip((44 - Y) / 27, 0, 1), .07); m2 = boelge(t, 11.35, .4, R2, .1); ud2 = 1 - m2; over(S, boelge(t, 9.75, .15, R1) * ud2 * .93 * (Y > 5), 0 * S.E); over(S, a * m * ud2, q[..., None] * f32((1.35, .80, .34)), 0., 0., .3)
            ph = (Y < 4) * boelge(t, 10.38, .18, np.abs(X - 32) / 32, .05); sl = boelge(t, 10.92, .34, np.abs(X - 32) / 32, .04); over(S, (Y < 4) * ud2 * d_(t, 9.7, 9.8), 0 * S.E); over(S, ph * (1 - sl) * (Y < 4), GUL * (1.55 + .2 * R1[..., None]), .75 * (R2 > .4), 0.)
    # allesammen: folk i alle vinduer. ansvar: gardinet for
    if 11.4 < t < 16.4:
        r = HOV
        m = boelge(t, 11.45, .5, fra(30.5, 41)); S.P = r[0].astype(np.int64); op = np.where((R2 > .72) | (np.abs(X - 30.5) + np.abs(Y - 41.5) < 1), 1., 0.); op = np.maximum(op * d_(t, 11.7, 12.0), boelge(t, 12.55, .16, fra(30.5, 41) * 4, .06)); gyn = .03 * np.sin(2 * np.pi * (t / (TAKT / 4) + R1)); S.Pd[..., 0] = r[1] + gyn * .6; S.Pd[..., 1] = r[2] + np.abs(gyn) * .5; S.Pd[..., 2] = 1.15
        c9 = (np.floor(X) == 30) & (np.floor(Y) == 42); S.P[c9] = 8; S.Pd[c9, 1] = .80; S.Pd[c9, 0] = 0
        vej = R3 * .9; vej = np.where(c9, 1.62, vej); luk = sm((t - 13.86 - vej * .75) / .13); sluk = sm((t - 14.02 - vej * .75) / .06); E = HO.varm * (1.05 * op + .10 * (1 - op))[..., None]; E = E * (1 - .985 * sluk)[..., None]; bl = (R1 < .34) & ~c9; over(S, m * (1 - boelge(t, 15.35, .5, OP)), E, np.where(bl, 1., 1 - luk) * np.clip(op * 1.0, 0, 1), np.where(bl, luk, 0.))
        if t > 15.6: S.P = np.full((NR, NC), -1, np.int64)
    # ud ad motorvejen
    if 15.3 < t < 18.8: m = boelge(t, 15.40, .5, OP) * (1 - boelge(t, 18.36, .3, NED)); over(S, m, motorvej(t), 0., 0., .75)
    # overgearet: sangens egen lyd. borderline: den roede streg
    if 18.3 < t < 20.95:
        U = spektrum(); h = np.maximum(U[n], U[max(0, n - 1)] * .9); h = np.maximum(h, U[max(0, n - 2)] * .8); top = 99 - 58 * h * mix(.72, 1.06, s_(t, 19.2, 19.7)); m = np.clip(Y - top[None], 0, 1); g = np.clip((99 - Y) / 58, 0, 1)[..., None]; C = np.where(g < .5, mix(GUL, ORANGE, g * 2), mix(ORANGE, ROED, g * 2 - 1)) * 1.35; ov = (Y < 54)[..., None] * s_(t, 19.4, 19.6); C = C * (1 - ov) + ov * f32((1.9, .22, .12)); E = C * m[..., None] + .012; st = np.exp(-((Y - 54.5) / .75) ** 2)[..., None] * boelge(t, 19.45, .22, np.abs(X - 32) / 32, .05)[..., None]; E = E * (1 - st) + st * f32((2.6, .16, .09)); over(S, boelge(t, 18.36, .3, NED) * (1 - boelge(t, 20.40, .5, OP)), E, 0., 0.)
    # solen: gardinerne traekkes fra
    if 20.4 < t < 24.6: m = boelge(t, 21.05, .8, fra(20, 60), .3) * (1 - s_(t, 24.1, 24.5)); S.O = S.O * (1 - m) + np.maximum(S.O, .35 + .65 * R1) * m; S.B *= 1 - m
    # jorden
    if 26.5 < t < 28.95:
        r = 78 * (1 - math.exp(-2.6 * (t - 26.57))) * (t >= 26.57); d = np.hypot(X - 32, Y - G); E = Z()
        for i, (o, st) in enumerate(((0, 1.), (9, .75), (17, .5))): q = r - o; E += (np.exp(-((d - q) / 2.6) ** 2) * st * (q > 0))[..., None] * mix(f32((1.7, 1.3, .8)), ORANGE * 1.3, d_(t, 26.6, 27.1))
        fd = 1 - d_(t, 27.15, 27.75); over(S, np.full((NR, NC), d_(t, 26.55, 26.62), f32) * (1 - boelge(t, 28.52, .3, fra(32, 50))), E * fd + S.E * .22 * fd, 0., 0.); m = boelge(t, 27.45, .38, fra(32, 104)); over(S, m * (1 - boelge(t, 28.60, .22, fra(32, 45), .06)), klode(t), 0., 0., .5)
    # ramt med blinde ord: stoedet, persiennerne og blindskrift
    if 28.5 < t < 31.0:
        ud3 = 1 - boelge(t, 30.55, .3, OP); r = 95 * (t - 28.60); d = np.hypot(X - 31.5, Y - 50); m = boelge(t, 28.60, .30, fra(31.5, 50), .05) * ud3; E = HO.varm * (1.25 + .4 * R3)[..., None] + np.exp(-((d - r) / 3.) ** 2)[..., None] * f32((1.6, 1.4, 1.1)) * (t > 28.6); b = boelge(t, 29.50, .20, np.clip((Y - 38) / 24, 0, 1) * .5 + .3 * R2, .10); M = np.maximum(blind('BLINDE', 50), blind('ORD', 62)); o = boelge(t, 30.16, .12, fra(32, 56) * 2, .05); E = E * mix(1., .30, d_(t, 29.98, 30.1)) * (1 - .55 * o[..., None]) + (M * o)[..., None] * HVID * 1.5; over(S, m, E, np.maximum(.8 * (R1 > .3), b) * (1 - M * o), b * (1 - M * o))
    # øllet stiger etage for etage
    if 30.6 < t < 33.5:
        k = d_(t, 30.75, 32.80); lev = mix(103., 8., .5 * blod(k) + .5 * k) if t < 32.98 else mix(8., 112., d_(t, 32.98, 33.30) ** 1.5); u = np.arange(NC); S.lv[:, 0] = lev + .55 * np.sin(u * .33 + t * 5) + .3 * np.sin(u * .81 - t * 7.3); S.lv[:, 1] = 2.0 + .7 * np.sin(u * .5 + t * 2.2) + 1.6 * s_(t, 32.2, 32.8); S.oel[3] = 1.; S.O = np.where(Y > S.lv[:, 0] - 4, np.maximum(S.O, .999), S.O).astype(f32); S.B = np.where(Y > S.lv[:, 0] - 4, 0, S.B).astype(f32); S.A[..., 4, :] += (f32((.9, .40, .06)) * .22) * np.clip((Y - S.lv[:, 0]) * .3, 0, 1)[..., None]; S.E = S.E * 1.1
    # uforsvarlig: fjernsynet ud ad vinduet, og saa alt det andet
    if 33.0 < t < 37.4:
        m = boelge(t, 33.05, .2, fra(35, 37)) * (1 - boelge(t, 36.92, .35, fra(32, 57))); c = (np.floor(X) == 35) & (np.floor(Y) == 36); E = S.E * .55; S.P = np.full((NR, NC), -1, np.int64); fl = [(36, 37, 1, 33.55), (34, 36, 1, 33.75), (34, 38, 3, 33.95), (36, 39, 8, 34.15), (33, 37, 2, 34.3), (37, 36, 0, 34.45)]; O = np.where(R2 > .5, .85, 0.); E = np.where(c[..., None], f32((1.5, 1.05, .6)), E); O = np.where(c, 1., O)
        for u, v, p, t0 in fl: E[v, u] = E[v, u] * (1 - d_(t, t0 - .12, t0)) + f32((1.15, .82, .50)) * d_(t, t0 - .12, t0); O[v, u] = d_(t, t0, t0 + .2); S.P[v, u] = p; S.Pd[v, u] = (.02 * math.sin(9 * t + u), .72, 1.2)
        if t > 34.7:
            for u, v, _, t0, *_ in TING:
                q = d_(t, t0 - .1, t0); E[int(v), int(u)] = E[int(v), int(u)] * (1 - q) + f32((1.4, .95, .55)) * q; O[int(v), int(u)] = max(O[int(v), int(u)], q)
            fk = (R1 > .60) & (S.P < 0); S.P = np.where(fk, (R3 * 8.99).astype(np.int64), S.P); q = boelge(t, 34.8, 1.1, R2, .12) * fk; E = E * (1 - q[..., None]) + HO.varm * q[..., None]; O = O * (1 - q) + q; S.Pd[fk] = np.stack([.03 * np.sin(7 * t + 9 * R2[fk]), .66 + 0 * R2[fk], 1.1 + 0 * R2[fk]], 1)
        over(S, m, E, O, 0.)
    # farlige
    if 36.9 < t < 39.0:
        a = boelge(t, 36.95, .32, fra(32, 57)); fr_ = d_(t, 38.10, 38.2); q = TIGER * mix(.55, 1.15, d_(t, 37.05, 37.5)); g = q.mean(2, keepdims=True); q = q * (1 - .62 * fr_) + g * ROED * 1.1 * fr_; oj = np.maximum(np.exp(-(np.hypot(X - 23.7, (Y - 47.3) * 1.15) / 2.1) ** 4), np.exp(-(np.hypot(X - 44.4, (Y - 47.3) * 1.15) / 2.1) ** 4)); q = q + (oj * fr_)[..., None] * f32((1.9, 1.35, .25)); kl_ = np.zeros((NR, NC), f32)
        for i in range(4):          # fire kloer: en flaenge ad gangen, taettest paa hinanden
            w = Y - 41 - 1.6 * abs(i - 1.3); ln = 46 - 5 * abs(i - 1.4); xc = 17 + 11.5 * i + .24 * w + .0035 * w * w; br = 1.75 * np.maximum(np.sin(np.pi * np.clip(w / ln, 0, 1)), 0) ** .55; ned_ = 41 + 1.6 * abs(i - 1.3) + ln * d_(t, 38.12 + .018 * i, 38.25 + .018 * i); kl_ = np.maximum(kl_, np.clip(br - np.abs(X - xc) + .4, 0, 1) * (Y < ned_) * (w > 0) * (w < ln))
        q = q * (1 - kl_[..., None]) + kl_[..., None] * f32((2.3, .75, .20)) * (1 + .5 * math.exp(-5 * max(0, t - 38.25))); over(S, a * (1 - boelge(t, 38.56, .25, NED)), q, 0., 0., .5)
    # sidste timer: uret loeber
    if 38.5 < t < 41.6:
        kl_ = '03:00' if t < 39.13 else '04:00' if t < 39.86 else '05:00'; M = bogst(kl_, 6, 55, 2); m = boelge(t, 38.58, .25, NED); over(S, m * (1 - boelge(t, 39.95, .25, fra(30.5, 51))), M[..., None] * f32((1.9, .16, .06)) * (1 - .25 * (1 - bas)) + S.E * .10 * (1 - M[..., None]), np.where(M > .5, 0., S.O), 0.)
        if t > 39.9:          # poppin': farver og folk, der danser
            m = boelge(t, 39.95, .25, fra(30.5, 51)) * (1 - boelge(t, 41.02, .25, fra(30.5, 52))); F_ = f32([(1.4, .10, .50), (.12, .55, 1.5), (1.4, .42, .05), (.45, .16, 1.5), (.10, 1.1, .55), (1.4, 1.0, .15)]); i = ((R1 * 6).astype(int) + (np.floor(X).astype(int) + int((t - 39.6) / (TAKT / 4) * 1) * 2)) % 6; r = HOV; hop = np.abs(np.sin(math.pi * (t / (TAKT / 4) + .5 * (R2 > .5)))); S.P = np.where(R3 > .12, r[0], -1).astype(np.int64); S.Pd[..., 0] = r[1] + .05 * np.sin(2 * math.pi * (t / (TAKT / 2) + R1)); S.Pd[..., 1] = .68 + .10 * hop; S.Pd[..., 2] = 1.35; pp = boelge(t, 40.06, .14, fra(30.5, 51) * 6, .04); over(S, m, F_[i] * (.55 + .75 * pp)[..., None], np.maximum(pp, .0), 0.)
    # telefonen: ringer hele huset op
    if 41.0 < t < 43.2:
        m = boelge(t, 41.02, .25, fra(30.5, 52)) * (1 - boelge(t, 42.72, .3, NED)); d = np.hypot(X - 30.5, Y - 52.5); S.P = HOV[0].astype(np.int64); S.Pd[..., 0] = HOV[1]; S.Pd[..., 1] = .7; S.Pd[..., 2] = 1.1; E = S.E * .06; c = d < .6; E = np.where(c[..., None], f32((.80, .52, .29)), E); O = np.where(c, 1., 0.); S.P[c] = -1; S.K = np.where(c, 4, S.K).astype(np.int64)
        for i, t0 in enumerate((42.19, 42.40)): r = 62 * (t - t0); q = sm((r - d) / 2.5) * (t > t0) * (R1 > (.45 if i == 0 else .1)); E = np.maximum(E, HO.varm * (q * .95)[..., None] * (~c)[..., None]); O = np.maximum(O, np.clip((r - d - 2) / 7, 0, 1) * (R2 > .35) * (q > .3)); E += (np.exp(-((d - r) / 1.6) ** 2) * (t > t0))[..., None] * f32((1.5, 1.1, .6))
        over(S, m, E, O, 0.)
    # sjael og arme
    if 42.6 < t < 45.3:
        K, A, lf = manden(); m = boelge(t, 42.72, .3, NED) * (1 - boelge(t, 45.0, .3, OP)); sj = d_(t, 43.60, 44.9); tm = d_(t, 43.62, 43.8); ry = 62 * ind(sj) + 3 * d_(t, 43.6, 43.9); SJ = np.zeros((NR, NC), f32); Q = np.clip(K + .75 * A, 0, 1); sh = int(round(ry)); SJ[:NR - sh] = (Q * (.35 + .75 * lf))[sh:]; SJ = cv2.GaussianBlur(SJ, (0, 0), .6 + 1.4 * sj); aw = 1 - sm((d_(t, 44.30, 44.62) * 30 - (29 - np.abs(X - 32))) / 5); br = mix(1., .22, d_(t, 43.7, 44.5)); E = (K * br * lf)[..., None] * VARM * 1.35 + (A * aw * mix(1., .6, tm) * (1 - K) * lf)[..., None] * VARM * 1.35 + (SJ * tm * (1 - .3 * sj))[..., None] * f32((.45, .95, 1.7)) * 1.05 + .006; over(S, m, E, 0., 0., .45)
    # du vil gerne ha' mig / hele vejen
    if 44.9 < t < 48.9:
        S.E *= 1 - .80 * d_(t, 44.95, 45.2) * (1 - d_(t, 46.7, 47.0)); [HO.punkt(S, u, 99, 7, (1., .72, .42), 60 * d_(t, 45.0, 45.3) * (1 - d_(t, 46.7, 46.9))) for u in (18, 46)]; kv = ELEV(t); el = (np.abs(X - 32) < 2); m = d_(t, 46.75, 46.95); E = S.E * mix(1., .35, m); hale = np.clip((Y - kv) / 40, 0, 1); sp = el * (Y > kv - 2) * m; over(S, sp * 1., (ORANGE * 1.3)[None, None] * (1.15 - hale)[..., None] + GUL * np.exp(-np.abs(Y - kv)[..., None] / 5) * 1.6, 0., 0.); S.E = np.where((el & (np.abs(Y - kv) < 2.2))[..., None] & (m > 0), f32((3.2, 2.7, 1.9)), S.E); HO.punkt(S, 32, min(kv, 100), 2.2, (1., .66, .32), 24 * m * (kv > -12))
        for sd in (-1, 1): dl = np.abs(np.abs(X - 32) - 2.5) < .6; S.E += (dl * np.exp(-np.abs(Y - kv) / 7) * m)[..., None] * ORANGE * .8
    # slut: LIKE FØLG SKRIV
    if t > 50.4:
        for j, (s, c, t0) in enumerate((('h LIKE', f32((1.7, .10, .09)), 52.90), ('+ FØLG', ORANGE * 1.5, 53.55), ('t SKRIV', f32((.35, .85, 1.7)), 54.20))):
            M = bogst(s, 25, 71 + 9 * j); I = np.where(X < 32.5, 1., 0.)[..., None]; q = M[..., None] * (c * I + HVID * 1.35 * (1 - I)); m = boelge(t, t0, .35, np.clip((X - 24) / 32, 0, 1), .08) * (1 - boelge(t, 55.62, .25, np.clip((X - 24) / 32, 0, 1), .1)); puls = 1 + .22 * bas * (I * 1.); boks = (Y > 70.4 + 9 * j) & (Y < 78.6 + 9 * j) & (X > 24.) & (X < 57.4); over(S, m * boks, q * puls + .004, 0., 0.)
    return S
def ELEV(t): return mix(97., -30., (lambda k: k * k * (1.9 - .9 * k))(d_(t, 47.05, 48.35)))
TING = [(33.5, 37.5, 'kuffert_lukket', 34.86, -1.1, 1.0, .95, 90), (36.5, 38.5, 'jd', 35.02, .9, .9, .62, 210), (31.5, 40.5, 'stol', 35.20, -.7, 1.2, 1.15, -120), (37.5, 41.5, 'troeje', 35.36, .5, .8, .95, 60), (34.5, 41.5, 'sko_h', 35.52, -.4, 1.4, .62, 260), (30.5, 38.5, 'cola', 35.66, -.9, 1.1, .5, -240), (35.5, 43.5, 'lampe', 35.80, 1.0, 1.1, .9, 150), (38.5, 39.5, 'gin', 35.95, 1.1, .9, .62, -190), (32.5, 44.5, 'nokia', 36.10, -.2, 1.5, .5, 220), (36.5, 45.5, 'kuffert_lukket', 36.24, .5, 1.3, .9, -80), (33.5, 46.5, 'sko_v', 36.38, -.8, 1.2, .6, 180), (34.5, 39.5, 'seddelbundt', 36.50, .3, 1.5, .8, 200)]
def konf(L, k, t, t0, u, v, n=170, fart=5., seed=3, z0=.3):
    """papirstumper i luften foran vinduerne"""
    r = np.random.default_rng(seed); tau = t - t0
    if tau < 0: return
    F_ = f32([(1.2, .12, .10), (1.2, .55, .08), (1.1, .9, .3), (.2, .6, 1.2), (1.1, 1.05, 1.), (1.1, .2, .6)])
    for i in range(n):
        a, f, w, o, c, du, dv = r.uniform(0, 2 * np.pi), fart * r.uniform(.25, 1.), r.uniform(5, 13), r.uniform(0, 6.3), F_[r.integers(6)], r.uniform(-3.2, 3.2), r.uniform(-4, 1.5); kv = (1 - math.exp(-2.2 * tau)) / 2.2; x, y, z = u + du * .5 + math.cos(a) * f * kv, v + dv * .4 - abs(math.sin(a)) * f * 1.25 * kv + 1.7 * max(0, tau - .1) ** 1.4 + .1 * math.sin(5 * tau + o), z0 + r.uniform(.3, 1.) * f * .8 * kv
        px, py, s = k.pkt(x, y, z)
        if z > k.D - .6 or not (-40 < px < W + 40 and -40 < py < H + 40): continue
        h, b = .085 * s, .055 * s * abs(math.cos(w * tau + o)) + 1; an = o + 2.2 * tau * (1 if i % 2 else -1); ca, sa = math.cos(an), math.sin(an); P = np.int32([(px + ca * p * b - sa * q * h, py + sa * p * b + ca * q * h) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); lys_ = .35 + .75 * abs(math.sin(w * tau + o)); cv2.fillConvexPoly(L, P, tuple(float(v_) * lys_ for v_ in c), cv2.LINE_AA)
@functools.lru_cache(1)
def ildstoej(): return stoej(512, 2048, 70, 9, 5), stoej(512, 2048, 26, 12, 4)
def flamme(t):
    """halen efter meteoren: stoej, der blaeser bagud"""
    a, b = ildstoej(); h, w = 640, 220; y = np.linspace(0, 1, h)[:, None]; x = np.linspace(-1, 1, w)[None]; o = int(t * 2600) % 1300; p = int(t * 3900) % 1300; q = .6 * cv2.resize(a[1300 - o:1300 - o + 700], (w, h)) + .4 * cv2.resize(b[1300 - p:1300 - p + 700], (w, h)); br = .34 + .42 * y ** .7; k = np.clip(1 - np.abs(x + .25 * (q - .5) * y) / br, 0, 1); m = np.clip(k * 1.6 * (1.25 - y) ** 1.6 - (1 - q) * y * 1.5, 0, 1.4); return np.dstack([m * 3.2, m ** 1.7 * 1.5, m ** 3.2 * .8, np.clip(m * .75, 0, .85)]).astype(f32)
@functools.lru_cache(1)
def roeg(): q = stoej(512, 512, 150, 21, 5); y, x = np.mgrid[0:512, 0:512] / 255.5 - 1; a = np.clip(1 - np.hypot(x, y), 0, 1) ** 1.2 * np.clip(q * 1.8 - .4, 0, 1); return a.astype(f32), q
METEOR = lambda t: (lambda p: (mix(55., 32.4, p ** .9), mix(-9., 101.4, p), mix(15., 4., p)))(d_(t, 24.42, 26.57) ** 1.45)
def foran(L, S, k, t):
    """det, der er i luften foran vinduerne"""
    dg, sk = dag(t); omg = f32((.10, .10, .14)) + dg * f32((1.1, .95, .8)) + sk * f32((.35, .22, .22)); A = HO.foran
    if k.pkt(32, -3)[1] > -900 or k.cv < 40: HO.stjerner(L, k, max(0., 1 - dg - .75 * sk) * .9)
    if 46.9 < t < 49.2 or 7.9 < t < 10.1:
        yt = int(np.clip(k.pkt(32, -1.2)[1], 0, H))
        if yt > 4: M_ = L[:yt].copy(); Q = np.zeros_like(L); Q[:yt] = M_; A(Q, k, ting('maane'), 32 + 150, -400 if t < 20 else -345, 215 if t < 20 else 250, -950, lys=.62); L[:yt] = Q[:yt]
    # skiltene
    if k.pkt(32, -1.2)[1] > -40:
        a, b = S.tag; I0, I1 = HO.skiltet('tag'); w = I0.shape[1]; x = np.arange(w) / w; g = np.where(x < .555, a, b)[None, :, None].astype(f32); I = I0.copy(); I[..., :3] = I0[..., :3] * (omg * .9 + .02) + I1[..., :3] * f32((1.75, .82, .30)) * g; HO.laeg(L, I, HO.hom(k, 17, -8.7, 47, -1.2, 0, w, I0.shape[0]))
    x, y, z = k.pkt(61, 80)
    if -60 < x < W + 160 and z > 6: HO.skilt(L, S, k, 'hotel', 61, 80, 3.68, 18.4, tuple(f32((1.5, .92, .56)) * S.hotel), z=1.1, omg=tuple(omg))
    # gaden: en Mercedes ved kantstenen og lygterne
    if k.pkt(50, G, 3)[1] < H + 500 and (t < 5.6 or t > 48.8):
      for bil, um, ma in (('mercedes', 51.3, 51.), ('bmw', 41.2, 41.)):
        M = ting(bil); lp = sum(kk * math.exp(-((u + .3 - ma) / 3.) ** 2) for u, kk in getattr(S, 'lygter', [])); q = f32((.20, .16, .15)) + f32((1., .66, .36)) * .75 * min(1.4, lp); bb = 1.72 if ma > 45 else 1.95; hh = bb * M.shape[0] / M.shape[1]; zb = 3.0
        A(L, k, M[::-1], um, G + hh / 2 - .10, bb, zb, lys=q * .30, alfa=.62, bl=max(1., .012 * k.pkt(um, G, zb)[2])); sh = np.zeros((40, 160, 4), f32); sh[10:30, 12:148, 3] = 1; A(L, k, cv2.GaussianBlur(sh, (0, 0), 6), um, G - .015, bb * 1.02, zb, lys=0, alfa=.95, hoej=.13); A(L, k, M, um, G - hh / 2, bb, zb, lys=q)
    for u, kk in getattr(S, 'lygter', []):
        if k.D - 4.2 > .8 and k.pkt(u, G - 2, 4.2)[2] > 9:
            fv = tuple(f32((2.6, 1.6, .80)) * kk); s_1 = k.pkt(u, G, 4.2)[2]
            if s_1 > 40: a0, b0 = HO.skiltet('lygte'); I = b0[::-1].copy(); I[..., :3] *= f32(fv) * .30; I[..., 3] = a0[::-1, :, 3] * .55; I[1040:, :, 3] *= .3; I = cv2.GaussianBlur(I, (0, 0), 7, sigmaY=38); A(L, k, I, u, G + 1.75, 1.25, 4.2)
            HO.skilt(L, S, k, 'lygte', u, G - 1.75, 1.25, 3.5, fv, z=4.2, omg=(.10, .12, .17))
    # motorvejsskiltet
    if 16.75 < t < 18.5:
        q = d_(t, 16.75, 18.60); z = 1.5 + 74 * q ** 4.2; h = ting('vej'); bb = 14.; u, v = 32 + 6.5, 48 - 0 * q
        if z < k.D - 5: A(L, k, h, mix(32, 40, q ** 2), mix(66, 63, q), bb * 1.25 * d_(t, 16.75, 17.05), z, lys=f32((1.0, 1.0, 1.)) * mix(.5, 1.5, q), skygge=.6 * (1 - q))
    # haardt arbejde: gondolen kommer ned i ryk
    if 22.3 < t < 24.7:
        v = 35.2
        for t0, d in ((22.50, 4.0), (23.04, 1.1), (23.56, 1.2), (23.88, .9)): p = max(0, t - t0); v += d * (1 - math.exp(-9 * p) * math.cos(13 * p)) if p > 0 else 0
        v -= 14 * d_(t, 24.12, 24.5) ** 2; A(L, k, ting('gondol'), 30.3 + .05 * math.sin(3 * t), v - 2.2, 7.2, 1.0, vink=.010 * math.sin(4.1 * t), lys=f32((1.35, 1.15, .95)) * (.25 + .75 * dg) + sk * .2, skygge=.62)
    # meteoren
    if 24.42 < t < 26.60:
        u, v, z = METEOR(t); u1, v1, z1 = METEOR(t - .02); an = math.atan2(v - v1, u - u1) - math.pi / 2; ln = 31; Fl = flamme(t)[::-1]; x0, y0, s0 = k.pkt(u, v, z); x1, y1, _ = k.pkt(u1, v1, z1); an = math.atan2(y0 - y1, x0 - x1) - math.pi / 2; cu, cv_ = u - math.sin(-an) * ln * .44, v - math.cos(an) * ln * .44; A(L, k, Fl, cu, cv_, 9.5, z, vink=an, hoej=ln, lys=1.25); A(L, k, ting('sten'), u, v, 3.9, z + .1, vink=5 * t, lys=1.7)
        r = np.random.default_rng(8)
        for i in range(70): p = r.uniform(0, .55); tt = t - p; uu, vv, zz = METEOR(tt); uu += r.normal(0, 1) * p * 5; vv += r.normal(0, 1) * p * 3; x, y, s = k.pkt(uu, vv, zz); i_ = max(0, 1 - p / .55) if tt > 24.42 else 0; cv2.circle(L, (int(x), int(y)), max(1, int(s * .085 * (.4 + i_))), tuple(float(q) * i_ * 2.6 for q in (1., .42, .10)), -1, cv2.LINE_AA) if i_ > 0 else None
    if 26.55 < t < 28.6:          # nedslaget
        p = t - 26.57; a, q = roeg(); r = np.random.default_rng(2); gl = math.exp(-3.2 * p)
        for i in range(12): an, f = r.uniform(-1.25, 1.25), r.uniform(.5, 1.); kv = (1 - math.exp(-3.1 * p)); I = np.dstack([a[..., None] * (f32((.022, .019, .022)) + f32((1.5, .48, .11)) * gl * gl * (.3 + q[..., None])), a * .8]); A(L, k, I.astype(f32), 32.4 + math.sin(an) * 26 * f * kv, G - .5 - math.cos(an) * 5 * f * kv, 6 + 11 * kv, 5, vink=r.uniform(0, 6) + .5 * p, alfa=.75 * (1 - d_(t, 26.95, 27.9)))
        for i in range(90): an, f = r.uniform(-1.45, 1.45), r.uniform(12, 46); x, y, s = k.pkt(32.4 + math.sin(an) * f * p, G - .4 - math.cos(an) * f * p + 24 * p * p, 5); g = max(0, 1 - p / r.uniform(.4, 1.3)); cv2.circle(L, (int(x), int(y)), max(1, int(s * .10 * g + .5)), (2.8 * g, 1.15 * g, .3 * g), -1, cv2.LINE_AA) if g > 0 and y < H else None
    # fjernsynet
    if 33.15 < t < 35.2:
        p = t - 33.19
        if p > 0:
            A(L, k, ting('tv'), 35.5 - .55 * p, 36.55 - 1.0 * p + 3.0 * p * p, 1.12, .15 + 1.75 * p, vink=-.35 - 2.3 * p, lys=1.25, skygge=.55); r = np.random.default_rng(5)
            for i in range(80): an, f = r.uniform(0, 2 * np.pi), r.uniform(.4, 2.6); x, y, s = k.pkt(35.5 + r.uniform(-.35, .35) + math.cos(an) * f * p, 36.5 + r.uniform(-.3, .3) + math.sin(an) * f * p * .7 + 3.6 * p * p, .1 + 2.2 * f * p * .7); a = r.uniform(0, 6) + 9 * p; b = s * r.uniform(.012, .045); P = np.int32([(x + math.cos(a + j * 2.1) * b * (1 + .6 * (j == 0)), y + math.sin(a + j * 2.1) * b) for j in range(3)]); g = .10 + 1.5 * max(0, math.sin(a * 3)) ** 6; cv2.fillConvexPoly(L, P, (g * .9, g, g * 1.1), cv2.LINE_AA) if z_ok(k, .1 + 1.5 * f * p) else None
    if 34.8 < t < 36.98:
        for i, (u, v, n, t0, du, dz, bb, rot) in sorted(enumerate(TING), key=lambda q: q[1][5]):
            p = t - t0
            if p > 0 and dz * p * 2.2 < k.D - 1.2: A(L, k, ting(n), u + du * p, v - .75 * p + 4.2 * p * p, bb * 1.55, .12 + 2.2 * dz * p, vink=math.radians(rot) * p + .3 * i, lys=.85, skygge=.5)
    if 44.98 < t < 47.0: banner(L, k, t)
    if 40.0 < t < 41.02: konf(L, k, t, 40.10, 30.5, 52.5, 240, 9.)
    if 41.05 < t < 43.05:          # telefonen paa saalbaenken
        rn = (1 if (t * 1.0) % 1 >= 0 else 0) * (.5 + .5 * (math.sin(2 * math.pi * 2.0 * (t - 41.18)) > -.3)) * (t > 41.16); I = ting('telefon'); st = .56; j = .011 * rn; hh = st * I.shape[0] / I.shape[1]; A(L, k, I, 30.5 + j * math.sin(140 * t), 52.838 - hh / 2 - abs(j * math.sin(173 * t)), st, .06, vink=.05 * rn * math.sin(121 * t), lys=f32((1.2, .9, .72)) * .85, skygge=.55)
@functools.lru_cache(1)
def bannerfoto(): I = lin(cv2.imread(f'{ROD}/kundo/knh8b-SxulA-maxresdefault.jpg'))[:, 424:884, ::-1]; I = cv2.resize(I, (920, 1440), interpolation=cv2.INTER_CUBIC); return np.clip(I + .5 * (I - cv2.GaussianBlur(I, (0, 0), 3)), 0, 1).astype(f32)
def banner(L, k, t):
    """et stort trykt banner med fotoet af ham, der ruller ned fra 34. etage og blafrer i vinden"""
    f = ud(d_(t, 44.98, 45.40)); lo = d_(t, 46.60, 46.98) ** 2; I = bannerfoto(); h, w = I.shape[:2]; ph = max(40, int(h * f)); y, x = np.mgrid[0:h, 0:w].astype(f32); yn, xn = y / h, x / w; a1 = 7 * xn + 2.4 * yn - 5.2 * t; a2 = 15 * xn - 3.1 * yn - 7.4 * t + 1.; am = (.25 + .75 * yn) * (1 + 1.4 * math.exp(-4 * max(0, t - 45.38)) * (t > 45.3)); sk = 1 + am * (.20 * np.cos(a1) + .11 * np.cos(a2)); lyk = .55 + .75 * yn ** 1.4
    J = cv2.remap(I, x + am * 5 * np.sin(a1), y + am * 4 * np.sin(a2), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * f32((1.0, .90, .76)) * (sk * lyk)[..., None] * 1.25; J += .012; A_ = np.ones((h, w), f32); A_[ph:] = 0; Q = np.dstack([J, A_]); Q[..., :3] *= A_[..., None]
    v0, v1, b = 34.2, 34.2 + 62.6, 40.; dv = 95 * lo; HO.foran(L, k, Q, 31.6, (v0 + v1) / 2 + dv, b, .7 + 6 * lo, vink=.10 * lo, hoej=v1 - v0, skygge=.75)
    yy = v0 + (v1 - v0) * f + dv          # roeret, det er rullet om, og stangen foroven
    for vv, rr in ((v0 + dv, .55), (yy, 1.9 - 1.1 * f)): R_ = np.zeros((24, 200, 4), f32); q = np.sin(np.linspace(.12, math.pi - .12, 24)) ** .7; R_[..., :3] = q[:, None, None] * f32((.42, .38, .34)); R_[..., 3] = 1; HO.foran(L, k, R_, 31.6, vv, b + .8, 1. + 6 * lo, hoej=rr, skygge=.5)
def z_ok(k, z): return z < k.D - .7
MAERK = [(3.75, 4.3), (5.3, 5.9), (7.9, 8.28), (9.72, 10.02), (11.4, 12.05)]
def eks(t):
    dg, sk = dag(t); return mix(1.02, .74, dg) * (1 + .5 * math.exp(-9 * abs(t - 28.60)) * (t >= 28.60) * .5)
def skygge_oeverst(I, t):
    """vinduerne bag teksten daempes, som naar man blaender lidt ned foroven"""
    a = 0.
    for q in tekst.UD: a = max(a, d_(t, q.fra, q.fra + .22) * (1 - d_(t, q.til, q.til + .2)))
    if a <= 0: return I
    dg, sk = dag(t); y = (np.arange(H, dtype=f32) + .5); m = np.clip((760 - y) / 200, 0, 1); m = m * m * (3 - 2 * m); return I * (1 - a * mix(.60, .64, dg) * m)[:, None, None]
def billede(n):
    t = (n % N) / 30.; k = kam(t); S = scene(t)
    if 24.4 < t < 26.6: u, v, z = METEOR(t); HO.punkt(S, u, v, max(z, 3.), (1., .45, .14), 150 * d_(t, 24.42, 24.8)); HO.lampe(S, u, 4.5, max(1., G - v), (1., .45, .14), 5.) if v > 75 else None
    if 26.55 < t < 28.3: g = math.exp(-3.6 * (t - 26.57)); HO.punkt(S, 32.4, 100, 5, (1., .50, .18), 300 * g); HO.lampe(S, 32.4, 4.5, 2.5, (1., .5, .18), 9 * g)
    L = HO.tag(S, k); foran(L, S, k, t); L = HO.roert(L, kam(t - 1 / 140), kam(t + 1 / 140)); L = skygge_oeverst(L, t)
    I = fremkald(L, t, eks=eks(t), gloed=.115, korn=.042, vig=.62, sort=.014); I = skrift(I, tekst.UD, t, skygge=.8, papir=.35, falm=.20); maerkat(I, 'POV: du har booket et værelse på Hotel Shen Mao', t, 4.0, 1560); vandmaerke(I, y=1010); return (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1]:
    if sys.argv[1] == 'stil':
        b = int(os.environ.get('B', '270'))
        for n in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}{int(n):04d}.png', cv2.resize(billede(int(n)), (b, b * 16 // 9), interpolation=cv2.INTER_AREA))
    else:
        a, b, u = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; P = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', u], stdin=subprocess.PIPE)
        for n in range(a, b): P.stdin.write(billede(n).tobytes())
        P.stdin.close(); P.wait()

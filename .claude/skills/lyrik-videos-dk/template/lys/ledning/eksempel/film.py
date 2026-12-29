"""LEDNINGEN - Finn Askew: Music All Over Her Body. Ét langt hvidt høretelefonkabel fra en iPod hen over hendes jeans, set lige oppefra i én tagning. På hvert ord strammer kablet sig til det, der bliver sunget.
python3 film.py stil MAPPE/ n1 n2 ...   |   python3 film.py del a b ud.mp4       (SK=.5 giver hurtige prøver, B=540 bredden på stil-billederne)
ROD skal have ud/ (fotostudiet), danser.npz, lyd.wav, hdri.npy og foto/ (cover.jpg, finn.jpg). LYS_HENT = mappen med h/ og t/ (denim)."""
import os, sys, math, functools, numpy as np, cv2, skia
HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER, os.path.join(HER, '..'), os.path.join(HER, '..', '..'), os.path.join(HER, '..', '..', '..', 'ting')]
from disko import *
import figurer as F, lys as LY, tekst as TX
N = 1672; DUR = N / 30.; SL = DUR / 72; D = 33020.; T0 = .30
A_ = np.array; d_ = LY.d_; blod = LY.blod
def io(x): x = kl(x); return x * x * x * (x * (6 * x - 15) + 10)
def pif(t, t0, f=3.4, d=6.5): return fjed(t - t0, f, d)                                      # hopper på plads med lidt fjeder
@functools.lru_cache(1)
def _bas():
    f = os.path.join(ROD, 'bas.npy')
    if os.path.exists(f): return np.load(f)
    import soundfile as sf; from scipy.signal import butter, sosfiltfilt
    y, sr = sf.read(os.path.join(ROD, 'lyd.wav')); y = sosfiltfilt(butter(4, 130, 'low', fs=sr, output='sos'), y.mean(1)); h = sr // 30; q = np.array([np.sqrt(np.mean(y[i * h:(i + 1) * h] ** 2)) for i in range(N)]); q = np.clip(q / np.percentile(q, 96), 0, 1.2); np.save(f, q); return q
def bas(t): q = _bas(); x = (t % DUR) * 30; i = int(x) % N; return float(q[i] + (q[(i + 1) % N] - q[i]) * (x % 1))
def slag_(t, d=5.5): return math.exp(-d * ((t / SL) % 1.) * SL)
# ---------------------------------------------------------------- stationerne
XK = [0, 240, -260, 220, -300, 200, -240, 260, -200, 280, -260, 180, -280, 240, -220, 260, -180]; YK = [0.] + [-4000. - 1813.75 * k for k in range(16)]
def sted_xy(j): return XK[j % 17] * 1., YK[j % 17] - D * (j // 17)
@functools.lru_cache(None)
def fig(n, *a): return getattr(F, n)(*a)
@functools.lru_cache(None)
def slapfig(n, a, seed, amp): return slap(fig(n, *a), seed, amp)
def stram(s, *R, seed=0, amp=80.):
    """R = (tid, varighed, figur eller navn). Ledningen ligger slapt til første tid og strammer sig så til den ene figur efter den anden"""
    n = R[0][2]; P = slapfig(n, (), seed, amp) if isinstance(n, str) else slap(n, seed, amp)
    for t, v, n in R:
        if s <= t: break
        P = morf(P, fig(n) if isinstance(n, str) else n, (s - t) / v * 1.45)
    return P
# --- pæren
def gloed(s): return 0. if s < 1.44 else (.8 + .25 * math.sin(61 * s) * math.exp(-5 * (s - 1.44))) * pif(s, 1.44, 4, 7) + 1.0 * pif(s, 2.22, 4, 7) * (s > 2.22) + 1.9 * pif(s, 2.60, 4, 7) * (s > 2.60) + 5 * d_(s, 3.2, 3.6) ** 2
@functools.lru_cache(1)
def traadmaske(): P = fig('paere'); m = ((P[:, 1] < -84) & (np.abs(P[:, 0]) < 135)).astype(float); return blur1(m[:, None], 4)[:, 0]
def k1(s): P = stram(s, (.80, .62, 'paere'), seed=1); m = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(traadmaske())), traadmaske()) * d_(s, 1.1, 1.4); return P, m * gloed(s) * 6., 12.5 - 5. * m
def flammestr(s): return .30 + .70 * pif(s, 4.52, 3, 5) - .52 * (d_(s, 5.74, 5.9) - d_(s, 6.18, 6.26)) + .22 * pif(s, 6.2, 3, 5) * (s > 6.2)
def k2(s): return morf(slapfig('flamme', (), 2, 60.), F.flamme(s, flammestr(s)), (s - 3.55) / .5 * 1.45), 0., 12.5
def k3(s): return fig('bugt') + A_([[0, 16 * math.sin(5 * s) * math.exp(-1.2 * max(0, s - 7.9))]]) * np.exp(-(fig('bugt')[:, :1] / 330) ** 2), 0., 12.5
def k4(s): return stram(s, (9.95, .75, F.spiral(bas(s) * .8 * d_(s, 10.7, 10.8), 9 * s)), seed=4, amp=60.), 0., 12.5
def k5(s): return fig('bundlinje'), 0., 12.5
def k6(s): return stram(s, (17.95, .75, 'gnoegle'), seed=6, amp=60.), 0., 12.5
@functools.lru_cache(8)
def _knude(k): return F.knude(k)
def k7(s): k = 1.28 - .42 * pif(s, 22.78, 3, 6) - .34 * pif(s, 24.33, 3, 6) * (s > 24.33); P = _knude(1.); i = np.linspace(0, 1, len(P)); w = np.clip(np.minimum(i, 1 - i) * 14, 0, 1)[:, None]; return P * (1 - w) + P * k * w, 0., 12.5
def snub(s): return pif(s, 25.33, 3, 6) * (1 - d_(s, 26.55, 26.7)) - (.30 * math.sin(38 * (s - 26.62)) * math.exp(-6 * (s - 26.62)) if s > 26.62 else 0)
def k8(s): p = snub(s); P = F.snublesnor(max(p, .021), 40.) if s < 26.66 else F.snublesnor(.021) + A_([[0, 1.]]) * (60 * math.sin(38 * (s - 26.62)) * math.exp(-6 * (s - 26.62)) * np.cos(np.linspace(-pi / 2, pi / 2, len(F.snublesnor(.021))))[:, None]); return morf(P, fig('svamp'), (s - 27.16) / .42 * 1.45), 0., 12.5
def k9(s): return stram(s, (28.55, .55, 'spejl'), (30.42, .4, fig('spejl', 1)), seed=9, amp=60.), 0., 12.5
def k10(s): return fig('bundlinje'), 0., 12.5
@functools.lru_cache(1)
def dans(): d = np.load(os.path.join(ROD, 'danser.npz')); return d['P'].astype(np.float64), d['G']
def omrids(i): P = dans()[0]; i = kl(i, 0, len(P) - 1.001); a = int(i); return P[a if i % 1 < .5 else a + 1]
def i11(s): return kl((s - 35.0) * 30, 0, 100)
def k11(s):
    O = omrids(round(i11(s))) * 1.40 + (0, 520); Q = np.vstack([cr([(-640, 610), (-430, 650), (-250, 620), O[0] + (-14, 40), O[0]]), O, cr([O[-1], O[-1] + (14, 40), (250, 620), (430, 650), (640, 610)])]); Q = jaevn(Q, 5.); return morf(slapfig('bundlinje', (), 11, 70.) - (0, 60), Q, (s - 34.80) / .5 * 1.45), 0., 12.5
def k12(s): return stram(s, (38.28, .5, 'loeve'), (39.52, .42, 'hus'), seed=12), 0., 12.5
def k13(s): return fig('bundlinje'), 0., 12.5
def bilx(s): return 0. if s < 46.0 else 1250 * d_(s, 46.0, 47.0) ** 2.4
def k14(s):
    P = stram(s, (43.92, .4, 'basnoegle'), (45.02, .5, F.bil(5 * math.sin(30 * s) * d_(s, 45.6, 45.7))), seed=14); b = bilx(s)
    if b: w = np.clip(1.6 - np.abs(P[:, :1]) / 420, 0, 1); w = np.clip(w * 2, 0, 1); P = np.column_stack([P[:, 0] + b * w[:, 0], P[:, 1]])
    return P, 0., 12.5
def k15(s): return stram(s, (46.75, .3, 'noegleoeje'), (47.96, .5, 'guitar'), seed=15, amp=50.), 0., 12.5
def k16(s): a = np.linspace(.62 * pi, 2.38 * pi, 90); r = 408 + 14 * bas(s) * np.sin(6 * a + 8 * s); return blur1(jaevn(np.vstack([cr([(-640, 520), (-420, 560), (-230, 500), (r[0] * math.cos(a[0]), 60 + r[0] * math.sin(a[0]))]), np.column_stack([r * np.cos(a), 60 + r * np.sin(a)]), cr([(r[-1] * math.cos(a[-1]), 60 + r[-1] * math.sin(a[-1])), (230, 500), (420, 560), (640, 520)])])), 7), 0., 12.5
HS = 1.8; HY = -905.
def i0(s): return kl(124 + (s - 53.7) * 30, 118, 215)
@functools.lru_cache(1)
def _slap0(): return slap(cr([(200, -735), (240, -800), (420, -800), (640, -850), (820, -1000), (880, -1300), (780, -1560), (690, -1330), (640, -1000)]), 21, 26.)
def k0(s):
    O = omrids(round(i0(s))) * HS + (0, HY); Q = jaevn(np.vstack([cr([(200, -735), (196, -800), (110, -842), (-60, -836), O[0] + (-6, 36), O[0]]), O, cr([O[-1], O[-1] + (8, 40), (330, -850), (480, -890), (640, -1000)])]), 6.); P = morf(_slap0(), Q, (s - 53.62) / .55 * 1.45); u = np.clip(np.arange(len(P)) / 60., 0, 1); return P, 0., 12.5 + 5 * u * np.clip((len(P) - np.arange(len(P))) / 60., 0, 1)
KAB = [k0, k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16]
# ---------------------------------------------------------------- kameraet
#         til k+1: (fra, til, slags, sving)
TR = [(.30, .74, 'pan', 5), (3.36, 3.74, 'dyk', 0), (6.54, 6.92, 'pan', -7), (9.44, 9.84, 'pan', 6), (12.26, 12.62, 'spin', 0), (17.02, 17.48, 'pan', 6), (21.72, 22.20, 'ud', -5), (24.84, 25.28, 'pan', 7), (28.18, 28.62, 'hvirvel', 0), (31.34, 31.86, 'dyk', 0), (34.56, 35.06, 'pan', 8), (37.42, 37.90, 'pan', -8), (40.38, 40.86, 'ud', 4), (43.62, 44.02, 'pan', -7), (46.62, 47.10, 'pan', -6), (49.98, 50.44, 'spin', 0), (52.22, 52.62, 'pan', 6)]
FOK = {1: ((0, -135), (0, 270)), 9: ((0, 30), (120, -20))}                                    # dyk: ind i punktet på det ene sted og ud af punktet på det næste
def stedtid(j): return (0. if j == 0 else TR[j - 1][1]), (TR[j][0] if j < 17 else T0 + DUR)
def lpos(s):
    """L-proppen på festen: (x, y, drejning)"""
    a = io(d_(s, 32.02, 32.5)); b = io(d_(s, 32.95, 33.5)); x, y, r = -70 + 190 * a - 140 * b, 190 - 130 * a + 60 * b, 12 + 22 * a + 2 * b; return x + 16 * math.sin(9 * s) * a, y + 14 * math.sin(11 * s) * a, r + 9 * math.sin(8 * s) * a
def pose(j, s):
    k = j % 17; x, y = sted_xy(j); a, b = stedtid(j); u = d_(s, a - .3, b + .3) if k else 0.; sg = 1 if k % 2 else -1; z = 1. + .045 * u; r = sg * (1.6 - 2.4 * u); dx = sg * (14 - 28 * u); dy = 0.
    if k == 0:
        q = io(d_(s, 53.56, 54.10)); u = d_(s, 52.4, 53.7); v = d_(s, 53.9, 56.1); z = math.exp(ln(math.log(1.0 + .03 * u), math.log(.565 + .03 * v), q)); return x + 6 * (1 - u) * (1 - q), y + ln(-247, -1650, q), z, ln(-1.2 + u, .8 - 1.4 * v, q)
    if k == 1: z *= 1 + .05 * io(d_(s, 2.5, 2.8))
    if k == 6: z = 1.0 + .05 * u; dx += -30 + 90 * io(d_(s, 19.2, 21.4))
    if k == 10: dx += 60 * io(d_(s, 32.0, 32.6)); z *= 1 - .03 * u
    if k == 12: z *= 1 + .05 * io(d_(s, 39.5, 39.9))
    if k == 13: q = io(d_(s, 42.86, 43.36)); z = math.exp(ln(math.log(z), math.log(.50), q)); dy = 150 * q; r += 3 * q
    if k == 14: dx += .42 * bilx(s)
    if k == 16: r = 7 - 14 * u; z = .97 + .05 * u
    return x + dx, y - 190 / z + dy, z, r
def hvor(t):
    for j, (a, b, ty, sv) in enumerate(TR):
        if t < a: return j, 0., None
        if t < b: return j, (t - a) / (b - a), ty
    return 17, 0., None
def kam(t):
    j, u, ty = hvor(t)
    if ty is None: x, y, z, r = pose(j, t + (DUR if j == 0 else 0))
    else:
        A, B = pose(j, t + (DUR if j == 0 else 0)), pose(j + 1, t); sv = TR[j][3]; e = io(u); sd = 1 if j % 2 == 0 else -1
        if ty == 'dyk':
            (fx, fy), (gx, gy) = FOK[j]; q = (u / .5) ** 2.6 if u < .5 else ((1 - u) / .5) ** 2.6; P, (qx, qy), jj = (A, (fx, fy), j) if u < .5 else (B, (gx, gy), j + 1); sx, sy = sted_xy(jj); z = P[2] * math.exp(math.log(5.2) * q); w = 1 - (1 - q) ** 1.5; x, y, r = ln(P[0], sx + qx, w), ln(P[1], sy + qy, w), P[3] + (-14 if u < .5 else 14) * q
        else:
            m = math.sin(pi * e); dz = dict(pan=.24, spin=.20, ud=.95, hvirvel=.35)[ty]; x = ln(A[0], B[0], e) + sd * m * (330 if ty != 'ud' else 120); y = ln(A[1], B[1], e); z = math.exp(ln(math.log(A[2]), math.log(B[2]), e) - dz * m); r = ln(A[3], B[3], e) + sv * m + (360 * e if ty == 'spin' else 0.)
    b = .010 * slag_(t) * (0 if ty else 1); z *= 1 + b; return x, y, z, r + .25 * math.sin(2 * pi * t * 9 / DUR)
def ryst(t): return sum(math.exp(-11 * (t - b)) * math.sin(66 * (t - b)) * a for b, a in ((4.55, 7), (10.82, 9), (22.82, 12), (24.37, 14), (25.38, 13), (33.36, 8), (44.08, 9), (47.58, 7)) if 0 <= t - b < .5)
# ---------------------------------------------------------------- lyset på hvert sted: dx, dy, højde, styrke, farve, kold
VARM, KOLD = (1., .80, .58), (.20, .30, .52)
def lysk(j, s):
    k = j % 17; L = lambda dx=-260, dy=-510, h=1000, i=2.4, f=VARM, c=KOLD: A_([dx, dy, h, i, *f, *c], np.float64)
    if k == 1: g = min(1., gloed(s) * .5); return L(i=2.3 - 1.5 * g, c=(.20 - .10 * g, .30 - .14 * g, .52 - .22 * g))
    if k == 2: return L(i=1.0, c=(.13, .20, .40))
    if k == 3: return L(dx=ln(-460, 460, io(d_(s, 8.3, 9.1))), i=2.6, h=900, f=(1., .94, .86))
    if k == 4: return L(dx=-560, dy=-300, h=560, i=2.7, f=(1., .74, .50), c=(.13, .20, .38))
    if k == 5: q = io(d_(s, 15.4, 15.9)); return L(i=2.3 - .5 * q, f=(1., .80 - .10 * q, .58 + .02 * q))
    if k == 6: return L(dx=-120, i=2.7, h=1200, f=(1., .92, .80))
    if k == 7: return L(dx=420, dy=-420, h=760, i=2.5, f=(1., .84, .68), c=(.16, .24, .44))
    if k == 8: q = io(d_(s, 27.4, 27.8)); return L(i=2.4 - 1.3 * q)
    if k == 9: return L(dx=160, i=2.2, h=1150, f=(.92, .96, 1.), c=(.18, .28, .50))
    if k == 10: q = io(d_(s, 32.9, 33.4)); return L(i=1.6 - .9 * q, c=(.12, .18, .38))
    if k == 11: return L(i=1.5, h=1200, f=(1., .86, .72), c=(.16, .22, .42))
    if k == 12: q = io(d_(s, 39.6, 40.0)); return L(dx=-480, dy=-340, h=760, i=2.6 - 1.6 * q, f=(1., .68, .38), c=(.14, .20, .40))
    if k == 13: return L(dx=200, i=1.7, h=1000, f=(.62, .76, 1.), c=(.08, .13, .30))
    if k == 14: return L(dx=-200, i=1.25, f=(.80, .86, 1.), c=(.11, .17, .36))
    if k == 15: q = io(d_(s, 48.6, 49.0)); return L(dx=240, i=2.3, f=(1., .88 - .12 * q, .74 - .26 * q))
    if k == 16: return L(i=.62, c=(.09, .13, .32))
    q = io(d_(s, 53.6, 54.1)); return L(dx=-200, dy=-420, h=1200 - 100 * q, i=1.6 - .1 * q, f=(1., .86, .70), c=(.18, .26, .46))
# ---------------------------------------------------------------- ting
@functools.lru_cache(None)
def halv(navn, side): T = ting(navn); h, w = T.A.shape; m = np.clip((np.arange(w) - w / 2) * (-1 if side < 0 else 1) + .5, 0, 1).astype(f32)[None]; return Ting(T.K.astype(f32) * m[None, ..., None], T.A * m, T.Z * m, T.ppc)
@functools.lru_cache(None)
def hoved(navn): T = ting(navn); r = int(.90 * T.ppc); cy, cx = int(T.h / 2 - 1.55 * T.ppc), T.w // 2; K, A, Z = T.K[:, cy - r:cy + r, cx - r:cx + r], T.A[cy - r:cy + r, cx - r:cx + r], T.Z[cy - r:cy + r, cx - r:cx + r]; y, x = np.mgrid[-r:r, -r:r] + .5; m = np.clip(.875 * T.ppc - np.hypot(x, y), 0, 1).astype(f32); return Ting(K.astype(f32) * m[None, ..., None], A * m, Z * m, T.ppc)
@functools.lru_cache(1)
def glaspaere():
    """pæren med rigtigt klart glas: det grå rum bag glasset bliver trukket fra, så kun genskin, kant og sokkel er tilbage, og ledningen kan ses indeni"""
    T = ting('paere'); K = T.K.astype(f32); A = T.A.copy(); h, w = A.shape; y = np.mgrid[0:h, 0:w][0] / h; gl = np.clip((.705 - y) / .012, 0, 1).astype(f32); U = []
    for q in K: l = q.mean(2); b = cv2.GaussianBlur(cv2.morphologyEx(l, cv2.MORPH_OPEN, np.ones((41, 41), np.uint8)), (0, 0), 9); g = np.maximum(0, l - b * 1.12)[..., None] * A_((1., 1., 1.), f32) * 1.6 + q * .10; U.append(q * (1 - gl[..., None]) + g * gl[..., None])
    d = cv2.distanceTransform((A > .5).astype(np.uint8), cv2.DIST_L2, 5) / T.ppc; kant = np.exp(-d / .10) * .42 + np.exp(-d / .5) * .16; a = np.clip(.05 + kant, 0, 1); A = A * (1 - gl) + A * a * gl; U = [q + (kant * gl * A * .5)[..., None] * A_((.75, .85, 1.), f32) for q in U]; return Ting(np.stack(U), A.astype(f32), T.Z, T.ppc, .35)
@functools.lru_cache(None)
def klem(navn, f): T = ting(navn); n = max(4, int(T.w * f)); rs = lambda q: cv2.resize(np.asarray(q, f32), (n, T.h), interpolation=cv2.INTER_AREA); return Ting(np.stack([rs(q) for q in T.K]), rs(T.A), rs(T.Z), T.ppc)
def rgba(b, h, fn, k=1.6): S = skia.Surface(int(b * k), int(h * k)); c = S.getCanvas(); c.clear(0); c.scale(k, k); fn(c); return S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).astype(f32) / 255
def foto(n): return cv2.imread(os.path.join(ROD, 'foto', n))[..., ::-1].copy()
def skf(n, s): f = skia.Font(skr(n), s); f.setSubpixel(True); f.setLinearMetrics(True); return f
@functools.lru_cache(64)
def skaerm(valg, frem=0, op=0):
    """iPod'ens skærm. valg 0-2: menuen LIKE / FOLLOW / COMMENT. valg 9: Now Playing med coveret"""
    def tegn(c):
        P = lambda f, **k: skia.Paint(AntiAlias=True, Color=f, **k); c.drawRect(skia.Rect.MakeWH(500, 372), P(0xFFFDFDFD)); g = skia.GradientShader.MakeLinear([(0, 0), (0, 46)], [0xFFF2F4F6, 0xFFB4BAC2]); c.drawRect(skia.Rect.MakeWH(500, 46), skia.Paint(Shader=g)); c.drawRect(skia.Rect.MakeXYWH(0, 45, 500, 2), P(0xFF8A9098))
        t = 'Now Playing' if valg == 9 else 'Her iPod'; f = skf('inter-900', 27); c.drawString(t, 250 - f.measureText(t) / 2, 33, f, P(0xFF14161A)); c.drawRect(skia.Rect.MakeXYWH(440, 14, 40, 19), P(0xFF5A6068, Style=skia.Paint.kStroke_Style, StrokeWidth=2.5)); c.drawRect(skia.Rect.MakeXYWH(480, 19, 4, 9), P(0xFF5A6068)); c.drawRect(skia.Rect.MakeXYWH(443, 17, 26, 13), P(0xFF55B53A)); q = skia.Path(); q.moveTo(18, 12); q.lineTo(18, 35); q.lineTo(38, 23.5); q.close(); c.drawPath(q, P(0xFF2E7BD6))
        if valg == 9:
            im = skia.Image.fromarray(np.dstack([cv2.resize(foto('cover.jpg'), (420, 420), interpolation=cv2.INTER_AREA), np.full((420, 420), 255, np.uint8)]).copy(), colorType=skia.kRGBA_8888_ColorType); c.drawImageRect(im, skia.Rect.MakeXYWH(22, 74, 200, 200), skia.SamplingOptions(skia.FilterMode.kLinear)); c.drawRect(skia.Rect.MakeXYWH(22, 74, 200, 200), P(0xFFB8BCC2, Style=skia.Paint.kStroke_Style, StrokeWidth=2))
            for i, (s, fn, fa) in enumerate((('1 of 1', 'inter-600', 0xFF6A7078), ('Music All Over', 'inter-900', 0xFF14161A), ('Her Body', 'inter-900', 0xFF14161A), ('Finn Askew', 'inter-600', 0xFF30343A))): c.drawString(s, 244, 100 + i * 40 + (8 if i == 3 else 0), skf(fn, 30 if i else 22), P(fa))
            u = frem / 60.; c.drawRect(skia.Rect.MakeXYWH(92, 312, 316, 22), P(0xFFD6DADF)); c.drawRect(skia.Rect.MakeXYWH(92, 312, 316 * u, 22), P(0xFF2E7BD6)); f = skf('inter-600', 24); s = int(150 * u); c.drawString('%d:%02d' % (s // 60, s % 60), 22, 332, f, P(0xFF14161A)); c.drawString('-%d:%02d' % ((150 - s) // 60, (150 - s) % 60), 420, 332, f, P(0xFF14161A)); return
        for i, s in enumerate(('Like', 'Follow', 'Comment')):
            y = 66 + i * 92
            if i == valg: g = skia.GradientShader.MakeLinear([(0, y), (0, y + 82)], [0xFF6DB2F2, 0xFF1D63C4]); c.drawRect(skia.Rect.MakeXYWH(0, y, 500, 82), skia.Paint(Shader=g))
            fa = 0xFFFFFFFF if i == valg else 0xFF14161A; c.drawString(s, 26, y + 59, skf('inter-900', 54), P(fa)); q = skia.Path(); q.moveTo(456, y + 25); q.lineTo(472, y + 41); q.lineTo(456, y + 57); c.drawPath(q, P(fa, Style=skia.Paint.kStroke_Style, StrokeWidth=6))
    return papir(rgba(500, 372, tegn), 100., None, .02, skygge=0.)
@functools.lru_cache(1)
def levis():
    import maerker as M
    def tegn(c): c.drawRect(skia.Rect.MakeXYWH(2, 2, 56, 106), skia.Paint(AntiAlias=True, Color=0xFFA3131B)); c.save(); c.translate(30, 55); c.rotate(-90); M.logo(c, 'levis', 0, 0, 100, skygge=None); c.restore()
    try: q = rgba(60, 110, tegn, 2.)
    except Exception as e: print('levis', e); q = rgba(60, 110, lambda c: c.drawRect(skia.Rect.MakeXYWH(2, 2, 56, 106), skia.Paint(AntiAlias=True, Color=0xFFA3131B)), 2.)
    n = LY.stoej(q.shape[1], q.shape[0], 40, 3, 4) if False else 1.; return papir(q, 200., None, .12)
@functools.lru_cache(4)
def spejlglas(dug):
    """Finns foto som spejlbillede (uændret) bag glas. dug = 1: med dug på"""
    P = fig('spejl'); P = P[(P[:, 1] < 430) & (np.abs(P[:, 0]) < 310)]; I = foto('finn.jpg').astype(f32) / 255; h, w = I.shape[:2]; m = min(h, w); I = I[:, (w - m) // 2:(w + m) // 2]; I = cv2.copyMakeBorder(cv2.resize(I, (720, 720 * I.shape[0] // m), interpolation=cv2.INTER_AREA), 0, max(0, 750 - 720 * I.shape[0] // m), 0, 0, cv2.BORDER_REPLICATE)[:750, 40:680][:, ::-1]; A = np.zeros((750, 640), np.uint8); cv2.fillPoly(A, [np.round((P + (320, 310)) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); y, x = np.mgrid[0:750, 0:640].astype(f32)
    if dug: I = .45 * cv2.GaussianBlur(I, (0, 0), 22) + .55 * A_((.62, .68, .74), f32); I = I * (.93 + .10 * stoej(1024, 7, 6, 8)[:750, :640, None])
    v = (x + y * .55); st = np.exp(-((v - 300) / 46) ** 2) * .20 + np.exp(-((v - 395) / 14) ** 2) * .15 + np.exp(-((v - 720) / 80) ** 2) * .10; I = I * A_((.94, .98, 1.02), f32) + st[..., None]; k = cv2.GaussianBlur(cv2.erode(A, np.ones((13, 13), np.uint8)), (0, 0), 7).astype(f32) / 255; I = I * (.45 + .55 * k[..., None]); return papir(np.dstack([np.clip(I, 0, 1), A.astype(f32) / 255]), 100., None, .03)
def prop(S, hv, x, y, rot, q=1.4, **k):
    """øreproppen med hovedets midte i (x, y). Giver enden af skaftet og retningen, ledningen skal gå i"""
    a = math.radians(rot); R = lambda u, v: (u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)); dx, dy = R(0, 155 * q); S.ting('prop_' + hv, x + dx, y + dy, 100 / 170 * q, rot, **k); e = R(0, 396 * q); return A_((x + e[0], y + e[1])), A_(R(0, 1))
def ben(S, spl, e, r, bug=0., r0=12.5):
    """ledningen fra splitteren til proppens skaft"""
    spl = A_(spl, float); m = (spl + e + r * 150) / 2; n = A_((-(e - spl)[1], (e - spl)[0])); n = n / max(1., np.hypot(*n)); S.kabel(cr([spl, spl + (0, -60), m + n * bug, e + r * 110, e + r * 40, e - r * 14]), r=r0)
def splitter(S, x, y): S.G.traade(satin(kantet([(x - 15, y - 26), (x + 15, y - 26), (x + 17, y + 26), (x - 17, y + 26), (x - 15, y - 26)], 5), 90, 5, (.7, .7, .68), 3.4), 1, S.x, S.y)
def glimt(x, y, st, farve=(1., .97, .90)):
    """et lille stjerneglimt"""
    def f(kam):
        def g(I, I0):
            if st < .02: return I
            X, Y = (v * SK for v in kam.til(x, y)); R = int(150 * SK * kam.z); x0, y0, x1, y1 = max(0, int(X - R)), max(0, int(Y - R)), min(BW, int(X + R)), min(BH, int(Y + R))
            if x1 <= x0 or y1 <= y0: return I
            u, v = np.meshgrid(np.arange(x0, x1) + .5 - X, np.arange(y0, y1) + .5 - Y); u, v = u / (SK * kam.z), v / (SK * kam.z); q = np.exp(-(np.abs(u) / 1.9) - (np.abs(v) / 26)) + np.exp(-(np.abs(v) / 1.9) - (np.abs(u) / 26)) + 1.1 * np.exp(-(u * u + v * v) / 40) + .10 * np.exp(-(u * u + v * v) / 1700); I[y0:y1, x0:x1] += (q * st * 3.2)[..., None].astype(f32) * A_(farve, f32); return I
        return g
    return f
class Sted:
    """et sted i verden: samme kald som scenen, men i stedets egne mål"""
    def __init__(s, G, x, y): s.G, s.x, s.y = G, x, y
    def kabel(s, P, **k): s.G.kabel(np.asarray(P) + (s.x, s.y), **k)
    def traade(s, T, p=1., x=0., y=0., sk=1., rot=0.): s.G.traade(T, p, s.x + x, s.y + y, sk, rot)
    def ting(s, T, x, y, sk=1., rot=0., z=0., under=False, **k): s.G.saet(T, s.x + x, s.y + y, sk, rot, z, under, **k)
    def punkt(s, x, y, h, f, rk, g=1.): s.G.punkt(s.x + x, s.y + y, h, f, rk, g)
    def glimt(s, x, y, st, **k): s.G.efter.append(glimt(s.x + x, s.y + y, st, **k)(s.G.kam))
    def soem(s, P, b, k): s.G.soem(np.asarray(P, float) + (s.x, s.y), b, k)
TRAAD = (.60, .235, .05)
@functools.lru_cache(None)
def dobbeltsoem(i):
    """tøjets egne syninger på nogle af stederne"""
    P = {7: [(-900, 640), (0, 600), (900, 660)], 12: [(-900, -440), (0, -466), (900, -430)], 13: [(420, -1500), (440, 0), (420, 1500)], 14: [(-900, -480), (0, -455), (900, -500)], 9: [(-900, 640), (0, 600), (900, 650)]}[i]; P = cr(P); return P, saml(*[sting(parallel(P, d), TRAAD) for d in (-17, 17)])
def syning(S, i): P, T = dobbeltsoem(i); S.soem(P, 62, .5); S.traade(T)
def nodelinjer(S, ys, p=1., x0=-760, x1=760, boelge=None):
    for i, y in enumerate(ys):
        x = np.linspace(x0, x1, 254); S.traade(sting(np.column_stack([x, y + (boelge(x, i) if boelge else 0 * x)]), TRAAD, 40, 11, 4.6), kl(p * 1.3 - i * .06))
LINJER = [-130, -50, 30, 110, 190]
# ---------------------------------------------------------------- hvert sted
def s1(S, s):
    g = gloed(s); S.ting(glaspaere(), 0, 60, 100 / 93.5, 0, 0., ton=(1., .97, .92))
    if g > 0: S.punkt(0, -135, 230, A_((5.4, 1.5, .38)) * g, 430, .3); S.punkt(0, -135, 700, A_((1.9, .52, .13)) * g * .5, 900, .2)
def s2(S, s):
    if s < 3.4: return
    f = flammestr(s); S.ting('lighter', -166, 560, 1.36, 0, under=True); T = satin(F.flamme_fyld(s, f, .82), 78, 5.4, lambda x, y: np.column_stack([np.interp(y, [-420 * f, 20, 300], c) for c in ((.62, .86, .92), (.085, .33, .66), (.020, .045, .24))]), 3.2, 90); S.traade(T, 1.)
    w = .85 + .12 * math.sin(23 * s) + .08 * math.sin(37 * s + 1); S.punkt(0, 100 - 160 * f, 330, A_((3.6, 1.25, .25)) * f * w, 520, .5)
def ringsted(S, navn, u, s, sving_, sk):
    P = k3(s)[0]; i = int(kl(u) * (len(P) - 1)); p = P[i]; t = P[min(i + 6, len(P) - 1)] - P[max(0, i - 6)]; a = math.degrees(math.atan2(t[1], t[0])); r = a * .55 + sving_; q = math.radians(r); hy = 40 * sk; x, y = p[0] - math.sin(q) * hy, p[1] + math.cos(q) * hy; S.ting(halv(navn, -1), x, y, sk, r, under=True); S.ting(halv(navn, 1), x, y, sk, r, skygge=0.); return x, y, q
def s3(S, s):
    e1, e2 = pif(s, 6.72, 1.6, 3.6), pif(s, 7.20, 1.6, 3.6); 
    for navn, u, sv, sk, ts in (('ring_b', .02 + .405 * e1, 26 * math.sin(7 * (s - 6.9)) * math.exp(-1.5 * max(0, s - 7.1)), 1.0, 7.15), ('ring_a', .98 - .395 * e2, -24 * math.sin(7 * (s - 7.3)) * math.exp(-1.5 * max(0, s - 7.6)), 1.08, 7.62)):
        x, y, q = ringsted(S, navn, u, s, sv, sk)
        for t0 in (7.70, 8.50, 8.90): S.glimt(x + (30 if navn == 'ring_a' else -70) - math.sin(q) * 90, y + math.cos(q) * 96, puls(s, t0 + (.0 if navn == 'ring_a' else .08), .16) * d_(s, t0, t0 + .04))
def s4(S, s):
    S.ting('knap', 0, 0, .86 * (1 + .05 * bas(s) * d_(s, 10.7, 10.8)), 8 * math.sin(s), 6.)
    for b in range(13, 17):
        t = s - b * SL + .02
        if 0 < t < .9 and s > 10.75: S.G.boelge(S.x, S.y, 180 + 1150 * t, 90, .40 * math.exp(-2.2 * t))
def s5(S, s):
    if s < 12.30: return
    a, b, h = pif(s, 12.36, 2.6, 5.5), pif(s, 13.26, 2.6, 5.5), io(d_(s, 15.25, 15.85)); g = 1.12; w = 5 * math.sin(2 * pi * s / SL / 2)
    if h > 0: PL = np.vstack([fig('ben_hjerte', -1), fig('ben_hjerte', 1)[::-1]]); S.traade(_hjerte(), d_(s, 15.50, 16.5) * 1.02)
    for hv, sd, k in (('l', -1, a), ('r', 1, b)):
        x, y, r = sd * 210, ln(900, -130, k), -sd * (10 + 60 * (1 - k)) + w * sd; X, Y, R = sd * 88, 236, 180 - sd * 7; x, y, r = ln(x, X, h) + sd * 120 * math.sin(pi * h), ln(y, Y, h) - 60 * math.sin(pi * h), ln(r, R if sd > 0 else R - 360, h); e, d = prop(S, hv, x, y, r, ln(g, 1.0, h))
        if h <= 0: ben(S, (0, 600), e, d, sd * 26)
        else:
            P = fig('ben_hjerte', sd).copy(); P[-1] = e; P = np.vstack([P[:-19], e + d * 24, e - d * 12]); spl = A_((0., 600.)); m = (spl + e + d * 150) / 2; n = A_((-(e - spl)[1], (e - spl)[0])); n = n / np.hypot(*n); Q = cr([spl, spl + (0, -60), m + n * sd * 26, e + d * 110, e + d * 40, e - d * 14]); S.kabel(morf(Q, cr(np.vstack([[(0, 600)], P[2:-2:8], P[-2:]])), h * 1.45))
    splitter(S, 0, 590)
    if h > 0: S.punkt(0, 40, 420, A_((2.6, .55, .30)) * h * (.5 + .4 * slag_(s)), 560, .4)
@functools.lru_cache(1)
def _hjerte(): return satin(np.vstack([fig('ben_hjerte', -1)[4:-8] * .97, fig('ben_hjerte', 1)[4:-8][::-1] * .97]), 28, 5.6, F.RUST, 3.3, 120)
def s6(S, s):
    nodelinjer(S, LINJER, d_(s, 17.55, 18.55)); q = pif(s, 18.55, 3, 6)
    for i, (x, y) in enumerate(F.noder()):
        t = (24 + [0, 1, 1.5, 2.5, 3][i]) * SL + .02; k = d_(s, t, t + .12)
        if k <= 0: continue
        up = y > 60; st = A_([(x + (42 if up else -42), y), (x + (42 if up else -42), y + (-230 if up else 230))], float); S.traade(satin(kantet([(st[0, 0] - 7, st[0, 1]), (st[0, 0] + 7, st[0, 1]), (st[1, 0] + 7, st[1, 1]), (st[1, 0] - 7, st[1, 1]), (st[0, 0] - 7, st[0, 1])], 2), 0, 5., F.CREME_, 3.1), d_(s, t + .06, t + .22)); z = 260 * (1 - ud3(k)); S.ting('nitte', x, y, .80 * (1 + z / 900), 20 * i, z); S.glimt(x + 14, y - 18, .55 * puls(s, t + .12, .12))
def s7(S, s):
    syning(S, 7); r = 6 * math.sin(20 * s) * (puls(s, 22.82, .3) + puls(s, 24.37, .4)); e, d = prop(S, 'r', 0, -90 + 10 * bas(s), 14 + r, 1.35, under=True)
def s8(S, s):
    if not 24.95 < s < 27.3: a = None
    else: a = io(d_(s, 25.05, 25.36))
    b = d_(s, 26.45, 27.0)
    if a is not None: y = ln(1150, 214, a) - 235 * snub(s) * (s < 26.6) + 238 + 1500 * b * b; S.ting('sko_h', 40 - 60 * b, y, .92, -10 * pif(s, 25.4, 2, 4) - 46 * b, 10 * a, under=True)
    p = d_(s, 27.42, 27.86)
    if p > 0: S.traade(F.hat(), p); S.traade(F.hat_prikker(), d_(s, 27.62, 28.0))
    if s > 27.4: q = d_(s, 27.4, 27.7); w = 5 * s; S.punkt(420 * math.cos(w), -60 + 420 * math.sin(w), 330, A_((2.4, .25, 1.7)) * q, 480, .6); S.punkt(-420 * math.cos(w), -60 - 420 * math.sin(w), 330, A_((.15, 1.7, 1.3)) * q, 480, .6)
def s9(S, s):
    syning(S, 9); a = d_(s, 28.75, 28.95); k = blod(d_(s, 29.10, 29.42)); S.ting(spejlglas(1), 0, 65, 1., 0, a=a * (1 - k) if k < 1 else 0, under=True, skygge=0.); S.ting(spejlglas(0), 0, 65, 1., 0, a=k, under=True, skygge=0.)
    if s > 30.45:
        S.traade(F.narrehat(), d_(s, 30.62, 31.05))
        for i, (x, y) in enumerate(((-404, -88), (0, -448), (404, -88))): t = 30.62 + .07 * i; q = pif(s, t, 4, 5); w = 14 * math.sin(22 * (s - t)) * math.exp(-3 * max(0, s - t)) * (s > t); S.ting('nitte', x + w, y + 14, .72 * max(.02, q), w * 2, 8., a=float(s > t)); S.glimt(x + w + 10, y, .6 * puls(s, t + .05, .15))
KG = {10: (230, 0, 215), 16: (0, 60, 300)}
def disko_(S, x, y, r, ang, a, kugle=True, pl=1.):
    if a <= 0: return
    K = Kugle(S.x + x, S.y + y, r, ang, [(d, tuple(np.array(f) * a)) for d, f in LAMPER]); 
    if kugle: K.skygge(S.G); S.G.efter.append(K.tegn(S.G.kam))
    P = K.pletter(S.G.kam, 1.9 * pl); S.G.spot = P if S.G.spot is None else S.G.spot + P
def s10(S, s):
    if s < 31.4: return
    e, d = prop(S, 'r', -330, 150 + 3 * math.sin(6 * s), -14 + 4 * math.sin(3 * s), 1.2); ben(S, (-60, 960), e, d, -30); x, y, r = lpos(s); e, d = prop(S, 'l', x, y - 40, r, 1.2, z=16.); ben(S, (-20, 960), e, d, 30 + 40 * math.sin(7 * s) * d_(s, 32, 32.4))
    q = pif(s, 33.0, 1.6, 4.5); 
    if s > 32.9: X = 265 + 900 * (1 - q); disko_(S, X, -150, 205, 1.1 * s - X / 200, d_(s, 33.1, 33.4) * (.85 + .35 * slag_(s)))
def boelge11(s, a=1.):
    def f(x, i): return a * (26 * np.sin(x / 170 + 6.2 * s + i * .35) * (.5 + .8 * bas(s)) + 14 * np.sin(x / 70 - 9 * s + i)) * np.exp(-(x / 620) ** 4)
    return f
@functools.lru_cache(8)
def _dansbillede(i): g = dans()[1][i].astype(f32) / 255; m = g[..., 1] * np.clip((718 - np.mgrid[0:720, 0:920][0]) / 70., 0, 1).astype(f32); return np.dstack([g[..., 0], m])
def s11(S, s):
    i = int(round(i11(s))); a = d_(s, 34.95, 35.3); S.G.bleg(_dansbillede(i), S.x, S.y + 520 - 360 * 1.40, 920 * 1.40, a=.96 * a, lys=(.70, .77, .80), moerk=.30)
    ys = [-120, -10, 100, 210, 320]; w = boelge11(s, d_(s, 35.1, 35.4)); nodelinjer(S, ys, d_(s, 34.95, 35.55), boelge=w)
    for j, (x, li, t) in enumerate(((-420, 3, 35.18), (-265, 1, 35.68), (262, 2, 35.90), (330, 4, 36.18), (430, 1, 36.40))):
        k = d_(s, t - .06, t + .08)
        if k <= 0: continue
        X = x + 34 * (s - t); y = ys[li] + float(w(A_([X * 1.]), li)[0]); S.ting('nitte', X, y, .74, 0, 200 * (1 - ud3(k))); st = kantet([(X + 33, y), (X + 45, y), (X + 45, y - 190), (X + 33, y - 190), (X + 33, y)], 2); S.traade(satin(st, 0, 5., F.CREME_, 3.1), d_(s, t + .02, t + .16))
    disko_(S, 760, -420, 250, .9 * s, 1., False, .75)
def s12(S, s):
    syning(S, 12); h = d_(s, 39.50, 39.68)
    if s < 39.7: L_ = F.loeve_ansigt(); S.traade(F.loeve_man(), d_(s, 38.55, 38.95) if h <= 0 else 1 - h); S.traade(L_, d_(s, 38.42, 38.72) if h <= 0 else 1 - h)
    if s > 39.72:
        S.traade(F.hus_doer(), d_(s, 39.80, 40.0)); S.traade(F.hus_vindue(), d_(s, 39.85, 40.05)); S.traade(F.hus_sprosser(), d_(s, 40.0, 40.2)); S.traade(F.roeg(s), d_(s, 39.95, 40.3)); g = d_(s, 39.95, 40.1) * (1 + .06 * math.sin(19 * s))
        for x in (-180, 180): S.punkt(x, 140, 150, A_((3.6, 1.8, .50)) * g, 210, .3)
        S.punkt(0, -130, 150, A_((3.0, 1.5, .42)) * g, 170, .3); S.punkt(0, 60, 500, A_((1.0, .5, .15)) * g, 700, .2)
def s13(S, s): u = d_(s, 41.6, 42.2); r = 64 + 26 * pif(s, 41.62, 1.4, 2.6); syning(S, 13); e, d = prop(S, 'r', 90 - 40 * u, 40 + 90 * io(u), r, 1.4); ben(S, (0, 600), e, d, -90)
def s14(S, s):
    syning(S, 14); a = 1 - d_(s, 45.0, 45.12); b = bilx(s)
    for y, t in ((-108, 44.10), (24, 44.54)): k = d_(s, t - .05, t + .06); S.ting('nitte', 268, y, .80, 0, 240 * (1 - ud3(k)), a=a * (k > 0), under=False)
    if s > 45.3:
        k = d_(s, 45.45, 45.7); S.traade(F.bil_ruder(), k, b); q = pif(s, 45.62, 3, 6); h = 5 * math.sin(30 * s)
        for hv, x in (('prop_l', -112), ('prop_r', 92)): S.ting(hoved(hv), x + b, ln(60, -40, q) + h + 5 * math.sin(2 * pi * s / SL), .36, 9 * math.sin(2 * pi * s / SL / 2), a=float(s > 45.6))
        for x in (-252, 258): S.ting('knap', x + b, 226, .52, 40 * (s - 45.6) + b * 1.1, a=k)
        S.punkt(640 + b, 150, 170, A_((3.4, 2.4, 1.1)) * k, 420, .4); S.punkt(-500 + b, 120, 110, A_((2.2, .10, .05)) * k, 130, .4)
def s15(S, s):
    if s < 48.45:
        V = [('noegle', 47.0), ('n_bmw', 47.52), ('n_porsche', 47.74)]; i = max([q for q, (_, t) in enumerate(V) if s >= t] or [0]); navn = V[i][0]; f = 1.
        for _, t in V[1:]:
            if abs(s - t) < .11: f = max(.08, abs(s - t) / .11)
        sv = 17 * math.sin(5.6 * (s - 46.95)) * math.exp(-.7 * max(0, s - 46.95)) + 9 * math.sin(14 * (s - 47.56)) * puls(s, 47.56, .3); fa = d_(s, 47.96, 48.4); a = math.radians(sv - 30 * fa); T = ting(navn); sk = 1.25 if navn != 'noegle' else .87; l = (.5 - .09) * T.h * sk; S.ting(klem(navn, round(f, 2)) if f < 1 else navn, -math.sin(a) * l, -272 + math.cos(a) * l - 14 + 1700 * fa * fa, sk, math.degrees(a), 20.)
    if s > 48.3:
        S.traade(F.guitar_satin(), d_(s, 48.46, 48.95)); S.traade(F.guitar_bro(), d_(s, 48.7, 48.8)); S.traade(F.guitar_strenge(s, puls(s, 48.80, .5) + .5 * puls(s, 65 * SL * .75 + .0, .3)), d_(s, 48.6, 48.85))
        for b, t0 in ((0, 48.80), (1, 49.58)):
            if 0 < s - t0 < .8: S.G.boelge(S.x - 100, S.y + 70, 120 + 900 * (s - t0), 80, .34 * math.exp(-2.4 * (s - t0)))
        S.punkt(-60, 40, 460, A_((1.6, .75, .25)) * d_(s, 48.6, 49.0) * (.7 + .4 * slag_(s)), 620, .4)
def s16(S, s):
    x, y, r = KG[16]; disko_(S, x, y, r, 1.25 * s, .95 + .35 * slag_(s)); w = 2.25 + 2.15 * (s - 50.3); prop(S, 'l', x + 408 * math.cos(w), y + 408 * math.sin(w), math.degrees(w) + 180, .92, z=14.)          # L løber rundt om kuglen på ledningen
    e, d = prop(S, 'r', -395, 575, -68, .95)
    if s > 49.95: ben(S, (260, 980), e, d, 60)
@functools.lru_cache(1)
def _lomme():
    P = cr([(-470, 424), (0, 438), (470, 424)]); U = kantet([(-470, 420), (-462, 640), (0, 760), (462, 640), (470, 420)], 30); return P, saml(*[sting(parallel(P, d), TRAAD) for d in (26, 60)], *[sting(parallel(U, -d), TRAAD) for d in (4, 34)]), U
PAL = [(0., (.10, .014, .018)), (.30, (.34, .050, .022)), (.55, (.66, .19, .035)), (.78, (.82, .47, .16)), (1., (.86, .76, .58))]
def s0(S, s):
    G = S.G; kam = G.kam; P, T, v = _lomme(); S.soem(parallel(v, -17), 50, .5); S.traade(T); M = G._inv()
    X, Y = np.meshgrid(np.arange(BW, dtype=f32) + .5, np.arange(BH, dtype=f32) + .5); wx, wy = M[0, 0] * X + M[0, 1] * Y + M[0, 2] - S.x, M[1, 0] * X + M[1, 1] * Y + M[1, 2] - S.y; ky = 424 + 14 * (1 - (wx / 470) ** 2); dl = wy - ky; ind = np.clip((470 - np.abs(wx)) / 6, 0, 1)
    def aab(alb, n, ru, sp, SC, emi): k = np.exp(-np.maximum(0, -dl) / 20) * (dl < 0) * ind; SC *= 1 - .80 * k; alb *= (1 - .45 * k)[..., None]; kt = np.exp(-((dl - 5) / 6) ** 2) * ind; n[..., 1] -= .8 * kt; alb *= (1 + .35 * kt)[..., None]
    G.krog_g.append(aab); S.ting('jack', 200, -517 - 88, 100 / 144.5, 180, ton=(.6, .6, .6)); S.ting('ipod', 0, 0, 100 / 102., 0, ton=(.30, .305, .31), skygge=1.)
    v_ = 0 if s < 52.98 else 1 if s < 53.34 else 2; pl = s > 53.66; T_ = skaerm(9, int(60 * d_(s, 53.4, 57.))) if pl else skaerm(v_); S.ting(T_, 0, -262, 1 / 1.6, 0, 0., emi=.40, lys=.12, skygge=0.)
    m = np.clip(dl / 2.5 + .5, 0, 1) * ind * np.clip((190 - dl) / 20, 0, 1); G.efter.append(lambda I, I0: I * (1 - m[..., None]) + I0 * m[..., None]); S.ting(levis(), -470 - 19, 545, .40, 2, skygge=.8)
    if s > 53.6:
        i = int(round(i0(s))); g = _dansbillede(i); S.traade(billedbroderi(g[..., 0], g[..., 1], 0, HY - 360 * HS, HS, PAL, 6.2, 3.8, 18.), d_(s, 53.80, 54.45)); disko_(S, 820, -2350, 300, .9 * s, d_(s, 53.7, 54.0), False, .8)
STED = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16]
# ---------------------------------------------------------------- samler billedet
def forbind(P, Q, sd):
    """ledningen ude i siden, fra det ene sted op til det næste"""
    a, b = P[-1], Q[0]; m = (a[0] + b[0]) / 2 + sd * 120; h = b[1] - a[1]; return cr([P[-9], a, (a[0] + sd * 90, a[1] - 40), (m + sd * 40, a[1] + h * .30), (m - sd * 60, a[1] + h * .55), (m + sd * 20, a[1] + h * .78), (b[0] + sd * 90, b[1] + 40), b, Q[8]])[3:-3]
def ledning(G, t, lo, hi):
    """samler alle figurer i syne til én ledning"""
    js = [j for j in range(-1, 19) if sted_xy(j)[1] > lo - 1500 and sted_xy(j)[1] < hi + (3300 if j % 17 == 0 else 1500)]; V = []
    if not js: return
    vib = bas(t)
    def saml_():
        if not V: return
        P = np.vstack([v[0] for v in V]); E = np.concatenate([v[1] for v in V]); R = np.concatenate([v[2] for v in V]); n = np.gradient(P, axis=0); n /= np.hypot(*n.T)[:, None] + 1e-6; u = np.arange(len(P)); P = P + np.column_stack([-n[:, 1], n[:, 0]]) * (1.7 * vib * np.sin(u * .115 + 2 * pi * 355 * t / DUR))[:, None]; G.kabel(P, r=R, emi=E); V.clear()
    sidst = None
    for j in js:
        s = t + (DUR if j <= 0 else -DUR if j > 17 else 0); k = j % 17; P, E, R = KAB[k](s); P = np.asarray(P, float); 
        if k % 2: P = P[::-1]; E = E[::-1] if np.ndim(E) else E; R = R[::-1] if np.ndim(R) else R
        P = P + sted_xy(j)
        if k == 0 and sidst is not None: a = sidst; x0, y0 = sted_xy(j); C = cr([a[-9], a[-1], a[-1] + (70, -60), (x0 + 420, y0 + 1050), (x0 + 330, y0 + 760), (x0 + 352, y0 + 560), (x0 + 340, y0 + 436)])[3:]; V.append((C, np.zeros(len(C)), np.full(len(C), 12.5)))
        if k == 0: saml_()
        elif sidst is not None: C = forbind(sidst, P, 1 if (k - 1) % 2 == 0 else -1); V.append((C, np.zeros(len(C)), np.full(len(C), 12.5)))
        V.append((P, np.broadcast_to(np.asarray(E, float), len(P)), np.broadcast_to(np.asarray(R, float), len(P)))); sidst = P
    saml_()
def scene(t):
    x, y, z, r = kam(t); K = Kam(x, y + ryst(t) / z, z, r); j, u, ty = hvor(t); dt = DUR if j == 0 else 0
    if ty is None: q = lysk(j, t + dt)
    else: e = io(u) if ty != 'dyk' else float(u >= .5); q = lysk(j, t + dt) * (1 - e) + lysk(j + 1, t) * e
    G = Scene(t, K, Lampe(x + q[0] / z, y + q[1] / z, q[2] / z, q[3], tuple(q[4:7]), tuple(q[7:10]), 1.6)); G.skarp = z
    c = abs(math.cos(math.radians(r))); s_ = abs(math.sin(math.radians(r))); h = (960 * c + 540 * s_) / z; lo, hi = y - h, y + h
    if ty == 'dyk': js = [j if u < .5 else j + 1]
    else: js = [i for i in range(-1, 19) if (sted_xy(i)[1] + 800 > lo and sted_xy(i)[1] - (2700 if i % 17 == 0 else 700) < hi)]
    for i in js: sx, sy = sted_xy(i); STED[i % 17](Sted(G, sx, sy), t + (DUR if i <= 0 else -DUR if i > 17 else 0))
    ledning(G, t, lo, hi); I = G.lys()
    if ty == 'dyk' and j == 1: k = math.exp(-((u - .5) / .20) ** 2); I = I * (1 + .5 * k) + A_((1.2, .46, .11), f32) * k * .55
    if ty == 'dyk' and j == 9: k = math.exp(-((u - .5) / .13) ** 2); I = I * (1 - .75 * k)
    if ty == 'hvirvel' or 27.42 < t < 28.62: I = psyk(I, t, d_(t, 27.42, 27.8) * (1 - d_(t, 28.40, 28.62)), math.sin(pi * io(u)) if ty else 0.)
    return I
def psyk(I, t, a, h):
    """svampen virker: billedet bølger, og til sidst suges det rundt"""
    X, Y = np.meshgrid(np.arange(BW, dtype=f32) / SK, np.arange(BH, dtype=f32) / SK); dx, dy = X - 540, Y - 1060; r = np.hypot(dx, dy) + 1e-3; v = np.arctan2(dy, dx) + h * 2.4 * np.exp(-r / 600) + a * .055 * np.sin(r / 62 - 8 * t); k = r * (1 + a * .035 * np.sin(r / 48 - 11 * t)); return cv2.remap(I, ((540 + np.cos(v) * k) * SK).astype(f32), ((1060 + np.sin(v) * k) * SK).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def slor(I, t):
    """bevægelsessløring: billedet flyttes langs kameraets egen bevægelse, mens lukkeren er åben"""
    d = .25 / 30; j, u, ty = hvor(t); a, b = (hvor(t + e)[1] for e in (-d, d))
    if ty == 'dyk' and (a < .5) != (b < .5): return I
    M = [np.vstack([Kam(*kam(t + e)).M, [0, 0, 1]]) for e in (-d, d)]; Q = M[1] @ np.linalg.inv(M[0]); P = A_([[0, 0, 1], [1080, 0, 1], [0, 1920, 1], [1080, 1920, 1]], float).T; f = np.abs((Q @ P - P)[:2]).max()
    if f < 2.: return I
    n = min(7, max(2, int(math.ceil(math.log2(f * SK / 1.6))))); w = np.linalg.eig(Q); lg = lambda p: np.real(w[1] @ np.diag(w[0].astype(complex) ** p) @ np.linalg.inv(w[1]))
    from scipy.linalg import logm, expm
    L = np.real(logm(Q)); S_ = np.diag([SK, SK, 1.])
    for i in range(1, n + 1): B = S_ @ expm(L * .5 ** i) @ np.linalg.inv(S_); I = .5 * (I + cv2.warpAffine(I, B[:2], (BW, BH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))
    B = S_ @ expm(-L * .5) @ np.linalg.inv(S_); return cv2.warpAffine(I, B[:2], (BW, BH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
LIN = TX.linjer(LY.stak, LY.CREME)
def skriv_(I, t):
    L = [q for a, b, U in LIN for q in U if a - .05 <= t <= b + .3]
    if not L: return I
    U = I[60:900]; g = cv2.GaussianBlur(U.mean(2), (0, 0), .7); v = g / (cv2.GaussianBlur(g, (0, 0), 7) + .04); q = np.ones(I.shape[:2], f32); q[60:900] = np.clip(.78 + .22 * v, .70, 1.10); return LY.skrift(I, L, t, skygge=.85, papir=.25, lys=q, falm=.10)
def billede(n):
    t = (n % N) / 30.; t = t + DUR if t < T0 else t; I = scene(t); I = slor(I, t); q = ton(I, (n % N) / 30., glod=.09).astype(f32) / 255; t = t % DUR if t >= DUR else t
    if SK != 1: q = cv2.resize(q, (1080, 1920), interpolation=cv2.INTER_LINEAR)
    q = skriv_(q, t); 
    if t < .4: q = skriv_(q, t + DUR)
    LY.vandmaerke(q, 'MUSICFRAMES'); LY.maerkat(q, TX.NOTE, t, 4.0); return (np.clip(q[..., ::-1], 0, 1) * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'stil':
        b = int(os.environ.get('B', 270))
        for n in map(int, sys.argv[3:]): cv2.imwrite(f'{sys.argv[2]}{n:04d}.png', cv2.resize(billede(n), (b, b * 16 // 9), interpolation=cv2.INTER_AREA))
    if m == 'del':
        import subprocess; a, b, ud = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-threads', '2', '-pix_fmt', 'yuv420p', ud], stdin=subprocess.PIPE)
        for n in range(a, b): p.stdin.write(billede(n).tobytes())
        p.stdin.close(); p.wait()

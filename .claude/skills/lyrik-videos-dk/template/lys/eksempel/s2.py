"""2 KØLESKABET (Benny Jamz - Kold Sport). Et iskoldt køleskab med elleve ægte Faxe Kondi som holdfoto, anfører og bold. Døren går op, rimen kravler op på "KOLD", anføreren bryder ud af isen på "TOPFORM", B-holdet ligger på hylden nedenunder, og døren kan ikke lukkes: bolden ligger i vejen på "STOP'"."""
import sti, sys; from lys import *; from lys import _rgba, _tf, _ordlag
from exr import laes
import maerker
BEAT = 1657 / 30 / 26 / 4; SEK, START, SANG = 12 * BEAT, 12.859, 'kold-sport'; o = lambda s, t: (s, t - START); T_ = lambda t: t - START
R = os.path.dirname(HENT); GUL, GRON = (1., .90, .02), (.035, .235, .165)
def linjer(farve, f):
    k = dict(farve=farve); g = lambda *n: {q: f for q in n}
    return stak(196, dict(ord=[o('OG', 13.0), o("DET'", 13.12), o('EN', 13.31)], st=150, til=T_(13.79), fra=0, **k), dict(ord=[o('HOLDSPORT', 13.43)], st=330, til=T_(13.79), ind='slag', f=g('HOLDSPORT'), venter=0, **k)) \
         + stak(196, dict(ord=[o("DET'", 13.93), o('EN', 14.11)], st=150, til=T_(14.61), fra=T_(13.90), **k), dict(ord=[o('KOLD', 14.21), o('SPORT', 14.41)], st=330, til=T_(14.61), ind='slag', f=g('KOLD'), venter=0, **k)) \
         + stak(196, dict(ord=[o('JA,', 14.75), o("VI'", 14.87), o('I', 14.97)], st=150, til=T_(15.43), fra=T_(14.72), **k), dict(ord=[o('TOPFORM', 15.05)], st=330, til=T_(15.43), ind='slag', f=g('TOPFORM'), venter=0, **k)) \
         + stak(196, dict(ord=[o('OG', 15.57), o("VI'", 15.69), o('I', 15.79), o('VORES', 15.87)], st=150, til=T_(16.72), fra=T_(15.54), **k), dict(ord=[o('EGEN', 16.09), o('LIGA', 16.35)], st=330, til=T_(16.72), ind='slag', f=g('LIGA'), venter=0, **k)) \
         + stak(196, dict(ord=[o('DE', 16.86), o('KAN', 17.1), o("IKK'", 17.42)], st=170, til=9., fra=T_(16.83), **k), dict(ord=[o("STOP'", 17.67), o('OS', 17.97), o('NU', 18.25)], st=330, til=9., ind='slag', f=g("STOP'"), venter=0, **k))
L_LYS, L_MORK = linjer((.045, .060, .060), GRON), linjer(CREME, GUL)
POV, TITEL, NR = 'POV: dit hold er iskoldt', 'Benny Jamz – Kold Sport', 2
PW, PH, KH = 1188, 3040, 2112
def plade(n, h):
    I = laes(sti.plade('koel', n)); return cv2.resize(I, (PW, h), interpolation=cv2.INTER_CUBIC if I.shape[0] < h else cv2.INTER_AREA).clip(0, 12)
HOLD, RIM, KAP, KAPR = plade('hold', PH), plade('rim', PH), plade('kap', KH), plade('kaprim', KH)
def _felt(h, seed, bund):
    """hvornår rimen når frem: nedefra og fra kanterne, med is-takker"""
    n = stoej(PW, h, 210, seed, 6); a = np.abs(stoej(PW, h, 74, seed + 5, 6) - .5) * 2; y, x = np.mgrid[0:h, 0:PW].astype(f32); return np.clip(.40 * n + .26 * a + .34 * np.clip((bund - y) / 620, 0, 1) - .16 * np.clip(np.abs(x - PW / 2) / (PW / 2), 0, 1) ** 2, 0, 1)
FH, FK = _felt(PH, 3, 1880), _felt(KH, 8, 2050)
FH = np.where(np.arange(PH)[:, None] > 1900, np.clip(.25 + .5 * stoej(PW, PH, 160, 31, 5), 0, 1), FH).astype(f32)
def frys(a, b, F, g): m = np.clip((g - F) / .07, 0, 1); m = m * m * (3 - 2 * m); return a + (b - a) * m[..., None]
def vindue(I, z, cx, cy, rot=0.): c, s = math.cos(rot) * z, math.sin(rot) * z; return cv2.warpAffine(I, f32([[c, -s, 540 - c * cx + s * cy], [s, c, 960 - s * cx - c * cy]]), (W, H), flags=cv2.INTER_LINEAR if z > .95 else cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
# ------------------------------------------------------------ døren
DW, DH, PM = .53, .95, 2640.; TW, TH = int(DW * PM), int(DH * PM); HX, FF, DD, TYK = .275, 3055., 1.16, .052
def _doer():
    S = skia.Surface(TW, TH); c = S.getCanvas(); c.clear(0); Pi = lambda **k: skia.Paint(AntiAlias=True, **k)
    def kort(im, x, y, b, h, rot, kant=22):
        c.save(); c.translate(x, y); c.rotate(rot)
        for sl, dx, dy, a in ((26, 14, 24, .55), (5, 3, 5, .5)): c.drawRect(skia.Rect.MakeXYWH(-b / 2 + dx, -h / 2 + dy, b, h), Pi(Color=skia.Color4f(0, 0, 0, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sl)))
        c.drawRect(skia.Rect.MakeXYWH(-b / 2, -h / 2, b, h), Pi(Color=0xFFF1EFE8))
        if im is not None: c.drawImageRect(im, skia.Rect.MakeXYWH(-b / 2 + kant, -h / 2 + kant, b - 2 * kant, h - 2 * kant), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        return c
    B = skia.Image.open(R + '/rap/benny/cover-01.jpg'); my = TH / 2 + 40; kort(B, 470, my, 590, 590, -4.5); c.restore()
    F = skia.Font(_tf('caveat-700'), 88); kort(None, 1055, my + 40, 400, 470, 3.5)
    for i, s in enumerate(('HUSK:', '11 x Faxe', '      Kondi', '1 bold', 'ikke lukke!')): c.drawString(s, -168, -128 + i * 78, F, Pi(Color=0xFF1B2A6B if i else 0xFFC4122E))
    c.restore()
    def magnet(x, y, r, navn=None, f=0xFFC8102E):
        c.drawCircle(x + 7, y + 12, r, Pi(Color=skia.Color4f(0, 0, 0, .6), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))); c.drawCircle(x, y, r, Pi(Shader=skia.GradientShader.MakeRadial((x - r * .35, y - r * .4), r * 1.7, [f, 0xFF20040A if f == 0xFFC8102E else 0xFF08261B])))
        if navn: maerker.logo(c, navn, x, y, r * 1.5, skygge=None)
        c.drawOval(skia.Rect.MakeXYWH(x - r * .62, y - r * .78, r * .9, r * .42), Pi(Color=0x55FFFFFF, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4)))
    magnet(462, my - 268, 52, 'faxe-kondi-ikon', 0xFF17503D); magnet(1070, my - 172, 34)
    maerker.logo(c, 'samsung', TW / 2, 1775, 270, skygge=None, farve=(.62, .66, .70))
    q = _rgba(S); a = q[..., 3:]; fv = np.power(np.clip(q[..., :3] / np.maximum(a, 1e-3), 0, 1), 2.2); y, x = np.mgrid[0:TH, 0:TW].astype(f32)
    st = cv2.GaussianBlur(np.random.default_rng(4).random((TH, TW)).astype(f32), (0, 0), sigmaX=.6, sigmaY=60); st = (st - st.mean()) / st.std(); br = .20 * (1 + .05 * st) * (.62 + .55 * np.exp(-((x - TW * .30) / 330) ** 2) + .22 * np.exp(-((x - TW * .80) / 120) ** 2))          # børstet stål: lodrette spejlinger
    D = np.repeat(br[..., None], 3, 2) * f32((.90, .97, 1.08)); D = D * (1 - a) + fv * a * .62; g = 58          # håndtaget ved den frie kant
    for dx, k in ((26, .45),): m = np.clip(1 - np.abs(x - 92 - dx) / 60, 0, 1) * ((y > 300) & (y < TH - 300)); D *= (1 - k * m * (1 - a[..., 0]))[..., None]
    h = np.clip(1 - np.abs(x - 78) / 26, 0, 1) * ((y > 340) & (y < TH - 340)); hv = .10 + .62 * np.exp(-((x - 70) / 7) ** 2) + .12 * np.exp(-((x - 92) / 5) ** 2); m = np.clip(h * 14, 0, 1)[..., None]; D = D * (1 - m) + np.repeat(hv[..., None], 3, 2) * f32((.92, .97, 1.)) * m
    L = .34 + .95 * np.exp(-(((x - TW * .36) / 620) ** 2 + ((y - TH * .50) / 760) ** 2)); return (D * L[..., None]).astype(f32)
DOER = _doer()
def prik(X, Y, Z): d = DD - Z; return 540 + FF * X / d, 960 + FF * Y / d
def doer(I, th, lys=1.):
    """døren er hængslet i højre side og svinger ud mod kameraet. th i grader (0 = lukket)"""
    if th > 74: return I
    a = math.radians(th); c, s = math.cos(a), math.sin(a); fri, hg = (HX - DW * c, DW * s), (HX, 0.); y0, y1 = -DH / 2, DH / 2; P = f32([prik(fri[0], y0, fri[1]), prik(hg[0], y0, 0), prik(hg[0], y1, 0), prik(fri[0], y1, fri[1])]); Q = f32([(0, 0), (TW, 0), (TW, TH), (0, TH)]); M = cv2.getPerspectiveTransform(Q, P)
    D = cv2.warpPerspective(DOER, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0)); m = cv2.warpPerspective(np.ones((TH, TW), f32), M, (W, H), flags=cv2.INTER_LINEAR)
    ind_ = (fri[0] - TYK * s, fri[1] - TYK * c); E = f32([prik(ind_[0], y0, ind_[1]), prik(fri[0], y0, fri[1]), prik(fri[0], y1, fri[1]), prik(ind_[0], y1, ind_[1])]); xi, xf = E[0][0], E[1][0]
    y = np.arange(H, dtype=f32)[:, None]
    if xf - xi > .5:
        X_ = np.arange(W, dtype=f32)[None]; k = np.clip((X_ - xi) / (xf - xi), 0, 1); e = np.clip(X_ - xi, 0, 1) * np.clip(xf - X_ + 1, 0, 1); hv = (.20 + .95 * (1 - k) ** 1.5) * np.where((k > .10) & (k < .24), .12, 1.) * lys; I = I * (1 - e[..., None]) + (hv * e)[..., None] * f32((.86, .95, 1.))
    sk = np.clip(1 - (xi - np.arange(W, dtype=f32)[None]) / 90, 0, 1) * (np.arange(W)[None] < xi); I = I * (1 - .30 * sk[..., None]); return I * (1 - m[..., None]) + D * (.92 + .5 * lys * np.clip(1 - np.abs(np.arange(W)[None] - xf) / 70, 0, 1))[..., None] * m[..., None]
BO = None
def bold(I, x, y, r, rot=0., kl_=1.):
    """bolden fra nærbilledet, klippet ud, i døråbningen"""
    global BO
    if BO is None:
        import json; b = json.load(open(R + '/koel/bold.json')) if os.path.exists(R + '/koel/bold.json') else dict(x=884, y=1846, r=236); n = 2 * b['r'] + 16; J = cv2.getRectSubPix(KAP, (n, n), (float(b['x']), float(b['y']))); yy, xx = np.mgrid[0:n, 0:n] - n / 2 + .5; BO = (J, np.clip(b['r'] - 5 - np.hypot(xx, yy), 0, 1).astype(f32), b['r'])
    J, m, r0 = BO; k = r / r0; c, s = math.cos(rot) * k, math.sin(rot) * k; n = J.shape[0] / 2; M = f32([[c, -s, x - c * n + s * n], [s, c, y - s * n - c * n]]); M[0] = M[0]; q = cv2.warpAffine(J * m[..., None], M, (W, H), flags=cv2.INTER_AREA if k < .8 else cv2.INTER_LINEAR); a = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR); Xg, Yg = gitter(); sk = np.exp(-(((Xg - x - 14) / (r * .95)) ** 2 + ((Yg - y - r * .94) / (r * .17)) ** 2)); I = I * (1 - .75 * sk)[..., None]; return I * (1 - a[..., None]) + q * .92
VT = [(0., 2.), (.08, 5.), (.22, 34.), (.36, 62.), (.50, 90.), (T_(16.86), 90.), (T_(17.35), 72.), (T_(17.58), 60.), (T_(17.67), 50.5), (T_(17.72), 52.), (T_(17.85), 62.), (T_(18.05), 90.)]
def vinkel(t):
    for (a, x), (b, y) in zip(VT, VT[1:]):
        if t < b: k = (t - a) / (b - a); return mix(x, y, k if b < T_(17.5) else (k * k if y < x else ud(k)))
    return 90.
TAAGE = [stoej(W, H + 1200, 520, 41, 6), stoej(W, H + 1200, 330, 42, 6)]
ISK = None
def linseis(g):
    """rim på linsen: hvide krystaller fra billedets kanter"""
    global ISK
    if ISK is None: X, Y = gitter(); d = np.minimum(np.minimum(X, W - X) / 300, np.minimum(Y, H - Y) / 420); a = np.abs(stoej(W, H, 60, 51, 6) - .5) * 2; b = np.abs(stoej(W, H, 22, 52, 5) - .5) * 2; ISK = (np.clip(d, 0, 2) + .85 * a + .22 * b, .55 + .75 * (1 - b) * (1 - .5 * a))
    F, tx = ISK; return np.clip((g - F) / .22, 0, 1) ** 1.3 * .86, tx
RNG = np.random.default_rng(9); FL = [(RNG.uniform(0, 6.28), RNG.uniform(260, 1250), RNG.uniform(-1, 1), RNG.uniform(4, 17), RNG.uniform(0, 6.28), RNG.uniform(-14, 14), RNG.uniform(330, 750), RNG.uniform(950, 1750)) for _ in range(170)]
def flager(I, t, t0):
    """isen, der springer af"""
    q = t - t0
    if not 0 <= q < 1.1: return I
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0)
    for a, v, u, r, ph, w, x0, y0 in FL:
        x, y = x0 + math.cos(a) * v * q * (1 - .3 * q), y0 + math.sin(a) * v * q * .8 - 260 * q + 1500 * q * q; f = abs(math.cos(ph + w * q)); p = skia.Path(); n = 5; [(p.moveTo if j == 0 else p.lineTo)(x + r * (1 + .35 * math.sin(j * 2.3 + ph)) * math.cos(j * 2 * math.pi / n + ph + .4 * w * q), y + r * (.25 + .75 * f) * math.sin(j * 2 * math.pi / n + ph + .4 * w * q)) for j in range(n)]; p.close(); c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color4f(.80 + .2 * f, .92 + .08 * f, 1, (.55 + .45 * f) * max(0, 1 - q / 1.1))))
    a = _rgba(S); return I * (1 - a[..., 3:]) + np.power(np.maximum(a[..., :3], 0), 2.2) * 1.5
def bag(rute): return None
K0, K1, K2, K3 = 1.862, T_(15.545), T_(16.80), SEK
def frame(t):
    P = slag(t, [i * BEAT for i in range(13)], 8); lys = 1. if t > .42 else (0 if t < .05 else (.35 if t < .11 else (.12 if t < .16 else mix(.5, 1, d_(t, .16, .36)))))
    if t < K0: z = 1.07 + .035 * t + .012 * P + .05 * math.exp(-max(0, t - T_(13.43)) * 9) * (t > T_(13.43)); g = 1.02 * ud(d_(t, T_(14.18), T_(14.62))) - .02; I = vindue(frys(HOLD, RIM, FH, g) if g > .01 else HOLD, z, PW / 2, 1322 - 26 * t, .004 * math.sin(t))
    elif t < K1: q = t - K0; g = 1.05 - .80 * ud(d_(t, T_(15.04), T_(15.26))); z = 1.0 + .05 * q + .02 * P + .10 * math.exp(-max(0, t - T_(15.05)) * 8) * (t > T_(15.05)); I = flager(vindue(frys(KAP, KAPR, FK, g), z, 606, 1056 + 8 * q, -.012 + .010 * q), t, T_(15.04))
    elif t < K2: q = d_(t, T_(15.80), T_(16.14)); k = blod(q); z = mix(1.62, .925, k) + .012 * P; I = vindue(HOLD * (1 - (.50 * k * (np.arange(PH) > 1912))[:, None, None]), z, PW / 2 + mix(-70, 0, k), mix(2330, 1556, k), mix(.03, 0, k))
    else: q = t - K2; z = 1.07 + .030 * q + .012 * P + .06 * math.exp(-max(0, t - T_(18.25)) * 8) * (t > T_(18.25)); I = vindue(HOLD, z, PW / 2, 1322 - 14 * q)
    I = I * lys * (1 + .10 * P)
    ta = .40 * d_(t, .16, .40) * math.exp(-max(0, t - .40) * 2.2) + (.55 * d_(t, T_(14.15), T_(14.4)) * math.exp(-max(0, t - T_(14.4)) * 1.2) if t < K0 else 0) + (.45 * d_(t, K0 - .1, K0) * math.exp(-(t - K0) * 1.3) if t >= K0 and t < K1 else 0) + (.50 * d_(t, T_(17.80), T_(18.05)) * math.exp(-max(0, t - T_(18.05)) * 1.1) if t > K2 else 0) + .06
    dy = int((t * 210) % 1100); dy2 = int((t * 330 + 300) % 1100); n = np.clip(TAAGE[0][1150 - dy:1150 - dy + H] * TAAGE[1][1150 - dy2:1150 - dy2 + H] * 3.1 - .42, 0, 1); gr = np.clip(np.arange(H, dtype=f32) / 1500 + .18, 0, 1)[:, None]; n = (n * gr * ta)[..., None]; I = I * (1 - .75 * n) + n * f32((.80, .92, 1.)) * 1.05 * lys
    if t >= K2 and T_(17.30) < t < T_(18.7):
        st = T_(17.67); ro = d_(t, T_(17.30), T_(17.58)); x = mix(-190, 128, ud(ro)) - 26 * math.exp(-max(0, t - st) * 9) * (t > st) - 520 * ind(d_(t, T_(17.98), T_(18.6))); I = bold(I, x, 1468, 132, (x - 128) / 132)
    v = vinkel(t); n_ = 4 if abs(vinkel(t + .008) - vinkel(t - .008)) > .6 else 1
    if v < 74 or vinkel(t - .008) < 74: I = sum(doer(I, vinkel(t + (j - (n_ - 1) / 2) * .0055), lys) for j in range(n_)) / n_
    fl = math.exp(-max(0, t - T_(13.43)) * 11) * (t >= T_(13.43)) * .95 + .45 * math.exp(-max(0, t - T_(18.0)) * 7) * (t >= T_(18.0)); I = I * (1 + 1.6 * fl) + fl * .55 * f32((.92, .97, 1.))
    return I
def billede(t, V=None, ren=False):
    I = frame(t); st = T_(17.67); ry = 15 * math.exp(-max(0, t - st) * 9) * math.sin(62 * (t - st)) * (t > st); g = 0.
    if t < K0 and t > T_(14.2): g = .62 * ud(d_(t, T_(14.2), T_(14.6)))
    elif K0 <= t < K1: g = .62 * (1 - ud(d_(t, T_(15.02), T_(15.3))))
    if g > .01: m, tx = linseis(g); I = I * (1 - m[..., None]) + (m * tx)[..., None] * f32((.80, .92, 1.)) * .95
    if abs(ry) > .3: I = cv2.warpAffine(I, f32([[1, 0, ry], [0, 1, -.4 * ry]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    I = fremkald(I, t, eks=1.42, gloed=.10, graense=.80, korn=.026, vig=.42, tone=((-.004, .001, .008), (0, .002, .004)))
    if ren: return I
    lu = cv2.resize(cv2.GaussianBlur(cv2.resize(I.mean(2), (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 2.2), (W, H), interpolation=cv2.INTER_LINEAR); m = np.clip((lu - .50) / .10, 0, 1); m = (m * m * (3 - 2 * m))[..., None]
    I = skrift(I.copy(), L_LYS, t, skygge=.10, papir=.35, falm=.10) * m + skrift(I.copy(), L_MORK, t, falm=.10) * (1 - m); vandmaerke(I); maerkat(I, POV, t, 3.9); return nummer(I, NR, TITEL, t)

# Læses ind af film.py. Tingene bag ruderne, på vognene og foran toget
import maerker
blodt = lambda t, a, b: blod(d_(t, a, b))
def fjeder(d, w=17., z=5.5): return 0. if d <= 0 else 1 - math.exp(-z * d) * math.cos(w * d)          # lander og giver lidt efter
RING = (ot(13) - .16, ot(14) - .06)
# ------------------------------------------------------------ himmel og lys
def tunnel(t): return blodt(t, ot(7) - .10, ot(7) + .02) * (1 - blodt(t, ot(8) - .12, ot(8) + .0))
_BY = PchipInterpolator([0, 5.4, 6.0, 9.2, 9.8, 15.4, 16.2, 28.8, 30.2, 35.2, 36.2, 46.5, 47.5, T], [.55, .55, .0, .0, .5, .5, .0, .0, .9, .9, .15, .15, .55, .55])
def byen(t): return float(_BY(t))
def fyrvaerkeri(O, t, kam):                                                      # klippets billede 10, 18 og 29 er hvide blink: de springes over
    a = ot(3, 8)
    if a - .02 < t < 13.2: k = min(1, (t - a + .02) / .05) * (1 - blodt(t, 12.36, 12.66)); tk = .15 + (t - a); tk -= 1.5 / 30 if min(abs(tk * 30 - q) for q in (10, 18, 29)) < 1.01 else 0.; I = farvet(klip('fyr', tk), 'ren'); I = np.maximum(I - max(0., float(np.median(I)) - .02), 0); I = I * min(1., .085 / max(1e-4, float(I.mean()))); I = cv2.resize(I, (1500, 844), interpolation=cv2.INTER_LINEAR)[:, 210:1290]; O[0:844] += np.maximum(I - .01, 0) * 1.35 * k * np.clip((820 - np.arange(0, 844)) / 200, 0, 1)[:, None, None]
def himmellys(t): a = ot(3, 8); k = d_(t, a, a + .05) * math.exp(-max(0, t - a) * 1.6) if a < t < 13.2 else 0.; return (.55 * k, .36 * k, .20 * k)
# ------------------------------------------------------------ særlige billeder bag ruderne
@functools.lru_cache(1)
def _nyhavn(): I = _foto('CWQTH6Q5O9'); I = cv2.resize(I, (1500, 844), interpolation=cv2.INTER_CUBIC); return np.clip(np.maximum(I, 0) ** 1.15 * f32((.60, .70, .92)) * .66, 0, 1)
from scene import _foto
@functools.lru_cache(1)
def _tomrum():
    """en tom container indefra: bagvæg, sider, gulv"""
    w, h = 1200, 800; M = lin(cv2.imread(f'{ROD}/hent/t/container_side_diff.jpg'))[..., ::-1].mean(2); M = M / M.mean(); q = cv2.resize(M, (900, 900), interpolation=cv2.INTER_AREA); A = np.zeros((h, w), f32); b = np.float32([[250, 150], [950, 150], [950, 600], [250, 600]]); f = lambda I, d: cv2.warpPerspective(I, cv2.getPerspectiveTransform(np.float32([[0, 0], [900, 0], [900, 900], [0, 900]]), np.float32(d)), (w, h))
    A = np.maximum(A, f(q, b) * .55); A = np.maximum(A, f(q, [[0, 0], b[0], b[3], [0, h]]) * .38); A = np.maximum(A, f(q, [b[1], [w, 0], [w, h], b[2]]) * .38); g = cv2.GaussianBlur(stoej(900, 900, 30, 4, 3), (0, 0), 1.); A = np.maximum(A, f(.6 + .6 * g, [b[3], b[2], [w, h], [0, h]]) * .42); A = np.maximum(A, f(np.full((900, 900), .5, f32), [[0, 0], [w, 0], b[1], b[0]]) * .2); return A
def s_tom(t, k, q, n, i):
    w, h = 1200, 800; a = .30 * math.sin(2 * math.pi * t * 34 / T); x, y = 600 + 230 * math.sin(a), 60 + 230 * math.cos(a); X, Y = gitter(w, h); r2 = (X - x) ** 2 + (Y - y) ** 2; E = 1.15 * 200 ** 2 / (r2 + 200 ** 2); I = _tomrum()[..., None] * E[..., None] * f32((1., .66, .34)) * .55; U = tegn(w, h, lambda c: (c.drawLine(600, 0, x, y - 18, skia.Paint(AntiAlias=True, Color=0xFF1A1512, StrokeWidth=5)), c.drawRect(RK(x - 9, y - 30, 18, 20), skia.Paint(AntiAlias=True, Color=0xFF4A3B2A))), 1.); I = I * (1 - U[..., 3:]) + U[..., :3]; I += f32((3.2, 2.1, 1.0)) * np.exp(-r2 / 17 ** 2)[..., None] + f32((.5, .27, .1)) * np.exp(-r2 / 70 ** 2)[..., None]; return I, {}
def s_ur(t, k, q, n, i):
    """stationsur: hvid lysende skive. Viserne raser frem og står stille, når planen kommer"""
    a = ot(15); e = ot(15, 10); m = 60 * (20 + 4.6 * k) + (900 + 420 * k) * (1 - (1 - d_(t, a - .5, e)) ** 2) + .2 * t; w = 700
    def g(c):
        c.clear(0xFFF3EFE4); p = lambda f, b=0: skia.Paint(AntiAlias=True, Color=f, StrokeWidth=b)
        for z in range(60):
            c.save(); c.translate(w / 2, w / 2); c.rotate(z * 6); lang = z % 5 == 0; c.drawRect(RK(-(11 if lang else 4), -w * .455, 22 if lang else 8, w * (.115 if lang else .042)), p(0xFF15161A)); c.restore()
        for v, l, b, fa, ba in ((m / 720 * 360, .29, 32, 0xFF15161A, .07), (m / 60 * 360, .425, 22, 0xFF15161A, .09), ((t * 6 * (24 if t < e else 1)) % 360, .40, 8, 0xFFC02418, .12)): c.save(); c.translate(w / 2, w / 2); c.rotate(v); c.drawRect(RK(-b / 2, -w * l, b, w * (l + ba)), p(fa)); c.restore()
        c.drawCircle(w / 2, w / 2, 19, p(0xFFC02418)); f = _f2('inter-900', 34); s = 'DSB'; c.drawString(s, w / 2 - f.measureText(s) / 2, w * .69, f, p(0xFF8A1410))
    x, y = gitter(w, w); I = tegn(w, w, g, 1.)[..., :3]; r = np.hypot(x - w / 2, y - w / 2) / (w / 2); return I * (1.02 - .45 * r ** 3)[..., None] * f32((1., .97, .88)) * .80, dict(luft=1.0)
from scene import _f2
def s_aftryk(t, k, q, n, i):
    I = farvet(klip(('fest', 'bus', 'kram')[k], 2 + (t - 48) * .5), 'moerk'); I = cv2.GaussianBlur(cv2.resize(I, (450, 253)), (0, 0), 9) * f32((1.0, .8, .62)) * .55 + f32((.006, .008, .013)); return I, dict(ingen_lampe=True, zoom=1.05)
import seddel
@functools.lru_cache(1)
def _bunke():
    """containeren fyldt til kanten med brugerens egne sedler: bagest øverst, forrest nederst"""
    r = np.random.default_rng(21); w, h = 1200, 800
    def g(c):
        N = 150
        for i in range(N):
            u = i / (N - 1); y = 150 + 640 * u ** .85 + r.uniform(-34, 34); x = r.uniform(-40, w + 40); b = 250 + 190 * u; seddel.en(c, x, y, b, 1000 if r.random() < .72 else 500, skygge=(3, 9, 9, .55), rx=r.uniform(24, 58), ry=r.uniform(-26, 26), rz=r.uniform(-75, 75), boej=r.uniform(.03, .085), fase=r.uniform(0, 6), vrid=r.uniform(-.2, .2), amb=.45, n=(14, 3))
    return tegn(w, h, g, 1.)
def s_sedler(t, k, q, n, i):
    w, h = 1200, 800; a = ot(5, 8); X, Y = gitter(w, h); r2 = (X - 600) ** 2 + (Y - 40) ** 2; E = .16 + 1.10 * 330 ** 2 / (r2 + 330 ** 2); I = _tomrum()[..., None] * E[..., None] * f32((1., .66, .34)) * .5; B = _bunke(); O = I * (1 - B[..., 3:]) + B[..., :3] * E[..., None] * f32((1.12, .92, .74)) * 1.25; return O, dict(luft=1.06, fokus=(.5, .5))
@functools.lru_cache(64)
def _sf(v, j):
    """en seddel, der tumler: 24 stillinger rundt"""
    w = 2 * math.pi * j / 24; return tegn(620, 620, lambda c: seddel.en(c, 310, 310, 520, v, rx=34 * math.sin(w) + 18, ry=360 * j / 24, rz=24 * math.sin(w + 1.), boej=.075, fase=w * 2, vrid=.16 * math.cos(w), amb=.42, n=(18, 4)), 1.)
def sedler_ud(O, kam, t):
    """porten går op på 'fik', og vinden trækker sedlerne ud forbi kameraet"""
    a = ot(5, 8) + .02
    if not a < t < a + 1.5: return
    x0 = X0['fragt'] + 1250 + 575; r = np.random.default_rng(77)
    for i in range(26):
        ta = a + .05 + .022 * i; X, Y, vx, vy, vz, f0, om, v = x0 + r.uniform(-330, 330), r.uniform(330, 700), r.uniform(-1250, 250), r.uniform(-560, 260), r.uniform(-2700, -900), r.uniform(0, 24), r.choice([-1, 1]) * r.uniform(22, 38), 1000 if r.random() < .75 else 500; d = t - ta
        if d <= 0: continue
        z = vz * d - 6
        if z < -1500: continue
        y = Y + vy * d + 620 * d * d + 26 * math.sin(9 * d + i); l = f32((.88, .78, .70, 1.)) * (1, 1, 1, 1); plan(O, kam, X + vx * d, y, 250, _sf(v, int(f0 + om * d) % 24) * l, z, a=min(1, d / .05, (z + 1500) / 260))
SAERLIG = dict(tom=s_tom, ur=s_ur, aftryk=s_aftryk, sedler=s_sedler)
def aendr(n, i, t, I, v):
    if n == 'alt':                                                              # aldrig nyt: farven og lyset går ud af det hele
        k = blodt(t, ot(10, 6) - .05, ot(10, 7) + .12) * (.25 + .75 * d_(t, ot(10, 6), ot(10, 6) + .9 - .07 * i))
        if k > 0: g = (I @ f32((.3, .59, .11)))[..., None] * f32((.75, .88, 1.05)); I = (I + (g - I) * k) * (1 - .62 * k)
    if n == 'snak' and i != 4: k = blodt(t, ot(7, 7), ot(7, 9)); I = I * (1 - .8 * k)                    # de andre bliver mørke, når han tager hørebøffer på
    if n == 'signal': I = I * .9
    return I, v
# ------------------------------------------------------------ mellem ruden og filmen
@functools.lru_cache(4)
def _jalousi(w, h):
    I = lin(cv2.imread(f'{ROD}/hent/t/painted_metal_shutter_diff.jpg'))[..., ::-1]; I = cv2.resize(I, (int(h * 1.05), int(h * 1.05)), interpolation=cv2.INTER_AREA); I = np.concatenate([I, I[:, ::-1]], 1)[:, :int(w * 1.04)]; g = I.mean(2, keepdims=True); I = g / g.mean() * f32((.09, .13, .17)) * np.linspace(.6, 1.15, I.shape[0])[:, None, None]; I[-26:] = f32((.30, .31, .32)); I[-26:-20] = .02; return np.dstack([I, np.ones(I.shape[:2])]).astype(f32)
@functools.lru_cache(2)
def _doer(side):
    """en dørfløj: blå plade, høj rude, messinggreb"""
    w, h = 410, 850
    def g(c):
        c.clear(0); p = lambda f: skia.Paint(AntiAlias=True, Color=f); sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, 0)], [0xFF16233F, 0xFF24375C, 0xFF14203A] if side == 0 else [0xFF14203A, 0xFF24375C, 0xFF16233F]); q = p(0xFFFFFFFF); q.setShader(sh); c.drawRect(RK(0, 0, w, h), q); c.drawRoundRect(RK(66, 86, w - 132, 430), 40, 40, p(0xFFB98236)); c.drawRoundRect(RK(80, 100, w - 160, 402), 30, 30, p(0xFF05070B)); q = p(0xFFFFFFFF); q.setShader(skia.GradientShader.MakeLinear([skia.Point(80, 100), skia.Point(300, 500)], [0xFF2B2114, 0xFF6E4A22, 0xFF201810])); c.drawRoundRect(RK(86, 106, w - 172, 390), 26, 26, q)
        c.drawRoundRect(RK(60, 570, w - 120, 210), 14, 14, p(0xFF101B33)); c.drawRoundRect(RK(66, 577, w - 132, 197), 10, 10, p(0xFF1D2D4E)); X = w - 40 if side == 0 else 18; c.drawRoundRect(RK(X, 300, 20, 250), 10, 10, p(0xFFE0A94E)); c.drawRect(RK(w - 9 if side == 0 else 0, 0, 9, h), p(0xFF07090D))
    return tegn(w, h, g, 1.2)
AFT = (('hjerte', 'LIKE', 'hvis den ramte'), ('plus', 'FØLG', 'for mere'), ('boble', 'SKRIV', 'hvad du synes'))
@functools.lru_cache(4)
def _aftryk(i):
    """klistermærke på ruden i matteret hvidt, som skiltene i en stillekupé"""
    ik, a, b = AFT[i]; w, h = 600, 520; hv = 0xFFF6F1E6
    def g(c):
        p = skia.Paint(AntiAlias=True, Color=hv); c.save(); c.translate(w / 2, 120); s = skia.Path()
        if ik == 'hjerte': s.moveTo(0, 74); s.cubicTo(-120, -6, -74, -92, 0, -38); s.cubicTo(74, -92, 120, -6, 0, 74); c.drawPath(s, skia.Paint(AntiAlias=True, Color=0xFFFFB647))
        elif ik == 'plus': c.drawCircle(0, 0, 74, p); q = skia.Paint(AntiAlias=True, Color=0xFF14100B); c.drawRoundRect(RK(-40, -9, 80, 18), 6, 6, q); c.drawRoundRect(RK(-9, -40, 18, 80), 6, 6, q)
        else: c.drawRoundRect(RK(-88, -62, 176, 112), 34, 34, p); s.moveTo(-40, 40); s.lineTo(-54, 88); s.lineTo(8, 46); c.drawPath(s, p); q = skia.Paint(AntiAlias=True, Color=0xFF14100B); [c.drawCircle(x, -6, 11, q) for x in (-42, 0, 42)]
        c.restore(); f = _f2('anton', 176); c.drawString(a, w / 2 - f.measureText(a) / 2, 392, f, p); f = _f2('inter-600', 62); c.drawString(b, w / 2 - f.measureText(b) / 2, 482, f, p)
    return tegn(w, h, g, 1.2) * f32((1.15, 1.15, 1.15, 1.))
def bag_ruden(O, kam, n, i, q, x, y, w, h, t):
    if n == 'sove' and i in (1, 2):                                               # rullegardinet ryger ned: du ska' ikk' tænk' på mig
        a = ot(1, 10) if i == 1 else ot(1, 8); d = fjeder(t - a + .05, 21, 7) * (h + 8)
        if d > 3: R = rullegardin(int(w), int(h), 'Forstyr|ikke' if i == 2 else ''); u = min(R.shape[0], int(d)); plan(O, kam, x + w / 2, y - 6 + d - u / 2 + (R.shape[0] - u) * 0, w * 1.06, R[R.shape[0] - u:], 12)
    if n == 'fragt' and i in (1, 2):                                              # containerens port ruller op
        a = ot(5, 8) if i == 1 else ot(5, 12); k = 1 - ud(d_(t, a - .06, a + .30)); R = _jalousi(int(w), int(h)); u = int(R.shape[0] * k)
        if u > 3: plan(O, kam, x + w / 2, y - 4 + u / 2, w * 1.04, R[R.shape[0] - u:], 14)
    if q['slags'] == 'doer':
        a = ot(4, 2); k = ud(d_(t, a - .06, a + .34)) * (1 - 0) * 385
        for z, X in ((0, x + w / 2 - 205 - k), (1, x + w / 2 + 205 + k)): plan(O, kam, X, y + h / 2, 410, _doer(z), 16)
    if n == 'slut': a = (ot(16, 2), ot(16, 2) + .42, ot(16, 2) + .84)[i]; k = d_(t, a, a + .10); plan(O, kam, x + w / 2, y + h / 2 + 10, 556 * (1 + .10 * (1 - ud(k))), _aftryk(i), 2, a=k)
# ------------------------------------------------------------ på vognens side
def tavle(O, k, x, y, b, felter, bred=118, lys=1.): plan(O, k, x, y, b, lystavle(felter, bred, styrke=2.4 * lys), -4)
def skift(t, a, g, n): e = blodt(t, a - .05, a + .16) * 24; return [(g, 0, -e), (n, 0, 24 - e)]
@functools.lru_cache(64)
def _baand(n):
    def g(c):
        q = skia.Paint(AntiAlias=True, Color=0xFFE9B422); c.drawRect(RK(0, 0, 600, 62), q); s = skia.Paint(AntiAlias=True, Color=0xFF15120C); f = _f2('inter-900', 27); c.drawRect(RK(0, 0, 600, 3), s); c.drawRect(RK(0, 59, 600, 3), s)
        for i in range(60): c.drawRect(RK(i * 10, 0, 2, 27 if i % 10 == 0 else 19 if i % 5 == 0 else 12), s)
        for i in range(10): z = str(n * 10 + i + 1); c.drawString(z, i * 60 + 56 - f.measureText(z), 50, f, skia.Paint(AntiAlias=True, Color=0xFFB3201A) if (n * 10 + i + 1) % 10 == 0 else s)
    return tegn(600, 62, g, 1.5) * f32((.62, .60, .58, 1))
@functools.lru_cache(1)
def _sting(): return tegn(34, 12, lambda c: (c.drawRoundRect(RK(1, 4, 32, 8), 4, 4, skia.Paint(AntiAlias=True, Color=0x90000000)), c.drawRoundRect(RK(0, 1, 33, 8), 4, 4, skia.Paint(AntiAlias=True, Color=0xFFEFE8D8))), 2.)
@functools.lru_cache(1)
def _stander():
    """rejsekortstanderen: blå plade, skærm og den lyse prik, man holder kortet hen til"""
    w, h = 520, 760
    def g(c):
        p = lambda f: skia.Paint(AntiAlias=True, Color=f); c.drawRoundRect(RK(0, 0, w, h), 46, 46, p(0xFF0B1420)); q = p(0xFFFFFFFF); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [0xFF1E74C8, 0xFF0E4F96, 0xFF0A3B73])); c.drawRoundRect(RK(10, 10, w - 20, h - 20), 38, 38, q); c.drawRoundRect(RK(48, 48, w - 96, 214), 14, 14, p(0xFF05080C)); b = 330; c.save(); c.translate(w / 2 - b / 2, 668); c.scale(b / 1000., b / 1000.); [c.drawPath(maerker.svgsti(z[0], len(z) > 2), p(0xFFF4F7FA)) for z in maerker.BIB['rejsekort']['lag']]; c.restore()
    return tegn(w, h, g, 1.5) * f32((.62, .66, .74, 1))
def _skaerm(ok):
    def g(c):
        f = _f2('inter-900', 62 if ok else 46); G_ = _f2('inter-600', 34); s, u = ('OK', 'God rejse') if ok else ('Check ind', 'Hold kortet her'); p = skia.Paint(AntiAlias=True, Color=0xFF9BF0A8 if ok else 0xFFBFE3FF); c.drawString(s, 212 - f.measureText(s) / 2, 98, f, p); c.drawString(u, 212 - G_.measureText(u) / 2, 160, G_, p)
    return tegn(424, 214, g, 1.5)
_skaerm = functools.lru_cache(2)(_skaerm)
@functools.lru_cache(1)
def _kort():
    def g(c):
        p = lambda f: skia.Paint(AntiAlias=True, Color=f); q = p(0xFFFFFFFF); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(480, 300)], [0xFF2C8AE0, 0xFF1764AE, 0xFF0F4B8C])); c.drawRoundRect(RK(0, 0, 480, 304), 22, 22, q); c.drawCircle(392, 210, 130, p(0x2EFFFFFF)); c.drawCircle(392, 210, 76, p(0x38FFFFFF)); b = 300; c.save(); c.translate(36, 44); c.scale(b / 1000., b / 1000.); [c.drawPath(maerker.svgsti(z[0], len(z) > 2), p(0xFFFFFFFF)) for z in maerker.BIB['rejsekort']['lag']]; c.restore(); f = _f2('inter-600', 26); c.drawString('308430 012 345 678 9', 36, 266, f, p(0xE6FFFFFF))
    return tegn(480, 304, g, 1.5) * f32((.85, .85, .85, 1))
def glo(O, kam, x, y, z, r, farve, k=1.):
    """blødt lys i luften om en lampe"""
    a = kam.p(x, y, z); R = r * a[2]
    if a[2] <= 0 or R < 2: return
    n = 3.; xa, xb, ya, yb = max(0, int(a[0] - n * R)), min(W, int(a[0] + n * R)), max(0, int(a[1] - n * R)), min(H_, int(a[1] + n * R))
    if xb <= xa or yb <= ya: return
    X = (np.arange(xa, xb) - a[0]) / R; Y = (np.arange(ya, yb) - a[1]) / R; O[ya:yb, xa:xb] += (np.exp(-X * X)[None] * np.exp(-Y * Y)[:, None])[..., None].astype(f32) * f32(farve) * k
def paa_toget(O, k, n, t, G):
    x0 = X0[n]
    if n == 'venner': tavle(O, k, x0 + 1105, 106, 470, [('EKSTRATOG', 0, 0)]); tavle(O, k, x0 + 1795, 106, 470, skift(t, ot(0, 6), 'EKSTRATOG', 'HELE VEJEN')); tavle(O, k, x0 + 415, 106, 470, [('EKSTRATOG', 0, 0)]); tavle(O, k, x0 + 2485, 106, 470, skift(t, ot(0, 6) + .06, 'EKSTRATOG', 'HELE VEJEN'))
    if n == 'spise': [tavle(O, k, x0 + 450 + 700 * i, 106, 470, skift(t, ot(3, 8), 'SPISEVOGN', 'EKSTRA'), 118, 1. if t < ot(3, 8) else 1.5) for i in range(4)]
    if n == 'signal' and t > OK_ + .8: tavle(O, k, x0 + 1200, 106, 470, skift(t, ot(12, 4), 'VENT', 'KØR'), 118)
    if n == 'damer': tavle(O, k, x0 + 1850, 106, 470, skift(t, ot(14, 8), 'INGEN KLAGER', 'KLAGER: 0') if False else skift(t, ot(14, 8), 'SALON', 'KLAGER: 0')); tavle(O, k, x0 + 1150, 106, 470, [('SALON', 0, 0)])
    if n == 'alt': [tavle(O, k, x0 + 170 + 260 + 600 * i, 507, 290, skift(t, ot(10, 7) + .42, 'EKSTRATOG', 'KEDELIGT') if i > 1 else [('EKSTRATOG', 0, 0)], 104) for i in range(5)]
    if n == 'designer':
        a = ot(8, 6); e = 300 + 3000 * blodt(t, a - .35, a + 1.35)                       # målebåndet løber langs vognen, og stingene følger efter
        if e > 320:
            for j in range(int(e // 600) + 1):
                x = 20 + 600 * j; b = min(600., e - x)
                if b > 4 and x < 2960: b = min(b, 2960 - x); R = _baand(j); u = int(b * 1.5); plan(O, k, x0 + x + b / 2 + 4, 896, b, R[:, :u] * f32((0, 0, 0, .55)), -2); plan(O, k, x0 + x + b / 2, 888, b, R[:, :u], -9)
            if e < 2960: plan(O, k, x0 + 20 + e - 20 + 8, 888, 22, np.full((70, 22, 4), 1, f32) * f32((.45, .46, .48, 1)), -10)
            for j in range(64):
                x = 70 + 45 * j
                if x < e - 160: plan(O, k, x0 + x, 790 + (4 if j % 2 else -4), 34, _sting(), -3)
    if n == 'spejl':
        x, y = x0 + 2030, 520; ok = t >= ot(11, 9); R = _stander(); plan(O, k, x + 14, y + 26, 560, np.dstack([np.zeros(R.shape[:2] + (3,), f32), bloed(R[..., 3], 16) * .7]), -2); plan(O, k, x, y, 520, R, -40); plan(O, k, x, y - 380 + 48 + 107, 424, _skaerm(ok), -42, lysende=True); gr = f32((.10, .95, .28)) if ok else f32((.35, .75, 1.3)); p = 1 + .8 * math.exp(-max(0, t - ot(11, 9)) * 5) if ok else .55 + .18 * math.sin(t * 7)
        P_ = _prikskive(); plan(O, k, x, y + 74, 236, np.dstack([P_[..., None] * gr * p * 1.1, P_]), -42); glo(O, k, x, y + 74, -44, 170, gr, .22 * p)
        a = d_(t, ot(11, 9) - .42, ot(11, 9) - .01); u = ud(a); v = blodt(t, ot(11, 9) + .16, ot(11, 9) + .52)
        if 0 < a and v < 1: K = _kort(); xx, yy, zz = x + 30 + (1 - u) * 900 + v * 500, y + 96 + (1 - u) * 620 + v * 520, -70 - (1 - u) * 520 - v * 200; plan(O, k, xx + 16, yy + 24, 430, np.dstack([np.zeros(K.shape[:2] + (3,), f32), K[..., 3] * .45 * u]), -44); plan(O, k, xx, yy, 400, K, zz)
@functools.lru_cache(1)
def _prikskive(): x, y = gitter(300, 300); r = np.hypot(x - 150, y - 150) / 150; return (np.clip((.97 - r) * 60, 0, 1) * (np.clip((r - .74) * 60, 0, 1) + np.clip((.60 - r) * 60, 0, 1) * .75)).astype(f32)
# ------------------------------------------------------------ foran toget
@functools.lru_cache(1)
def _mast():
    def g(c): p = lambda f: skia.Paint(AntiAlias=True, Color=f); c.drawRect(RK(88, 400, 24, 900), p(0xFF3A3F45)); c.drawRect(RK(88, 400, 7, 900), p(0xFF5E656C)); c.drawRoundRect(RK(0, 0, 200, 440), 100, 100, p(0xFFD8DCDD)); c.drawRoundRect(RK(11, 11, 178, 418), 89, 89, p(0xFF0A0B0D)); [(c.drawCircle(100, y, 50, p(0xFF24272B)), c.drawCircle(100, y + 3, 42, p(0xFF060708))) for y in (104, 220, 336)]
    return tegn(200, 1300, g, 1.2) * f32((.40, .44, .52, 1))
@functools.lru_cache(8)
def _linse(k): x, y = gitter(160, 160); r = np.hypot(x - 80, y - 80) / 80; return (np.clip((.95 - r) * 30, 0, 1) * (.62 + .5 * np.exp(-(r / .5) ** 2) + .10 * np.cos(r * 34))).astype(f32)
@functools.lru_cache(1)
def _stationsskilt():
    im = skilte.station('MIN EGEN BY'); a = im.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; al = a[..., 3:]; return np.dstack([np.power(np.clip(a[..., :3] / np.maximum(al, 1e-3), 0, 1), 2.2) * al, al]).astype(f32)
SX = X0['signal'] + 1100
def foran(O, kam, t, d, G, fa):
    sedler_ud(O, kam, t)
    if ot(12) - 1.1 < t < ot(13) + .1:                                              # fire signaler: nej, nej, nej, nej – okay
        ds = float(np.interp(OK_, _ft, _d)); ok = t >= OK_
        for i in range(4):
            x = SX + (i - 1.5) * 305 + ds - d; a = kam.p(x, 300, -420)
            if a[2] <= 0 or not -300 < a[0] < W + 300: continue
            plan(O, kam, x, 700, 200, _mast(), -420); on = t >= ot(12, i) - .03; L_i = _linse(0)
            if ok: p = 1 + .9 * math.exp(-(t - OK_) * 6); plan(O, kam, x, 50 + 104, 100, np.dstack([L_i[..., None] * f32((.10, 1.7, .55)) * p, L_i]), -424); glo(O, kam, x, 154, -426, 165, (.02, .55, .18), .62 * p)
            elif on: p = 1 + 1.1 * math.exp(-(t - ot(12, i)) * 7); plan(O, kam, x, 50 + 336, 100, np.dstack([L_i[..., None] * f32((2.3, .10, .04)) * p, L_i]), -424); glo(O, kam, x, 386, -426, 165, (.75, .03, .012), .62 * p)
    if ot(9) - 1.5 < t < ot(10) + 1.2:                                              # stationsskiltet kører ind og holder på "by"
        ds = float(np.interp(BY + .1, _ft, _d)); R = _stationsskilt(); hw = R.shape[0] / R.shape[1]
        for j in (-2, -1, 0, 1):
            x = X0['by'] + 1352 + 3400 * j + ds - d; a = kam.p(x, 900, -420)
            if a[2] <= 0 or not -900 < a[0] < W + 900: continue
            st = np.full((40, 6, 4), 1, f32) * f32((.05, .055, .065, 1)); [plan(O, kam, x + q, 1000 + 160, 26, np.full((int(500 / 26 * 12), 12, 4), 1, f32) * f32((.06, .065, .075, 1)), -416) for q in (-390, 390)]; plan(O, kam, x, 1000, 900, R * f32((.80, .80, .84, 1)), -420); glo(O, kam, x, 850, -430, 330, (.30, .26, .20), .10)
# ------------------------------------------------------------ mine nætter kører i ring: toget bøjer sig rundt om månen
R0 = 330.; RV = ['alt', 'spejl', 'signal', 'nat', 'damer', 'ur']; RX = X0['alt']; RL = sum(LAENGDE[n] for n in RV); QA = .42
@functools.lru_cache(1)
def _ringplade():
    w, h = int(RL * QA), int((YB - Y0) * QA); A = np.zeros((h, w, 4), f32); G = np.zeros((h, w, 3), f32); B0 = np.zeros((h, w, 3), f32); k0 = Kam(0, 0, F / QA)
    for n in RV:
        P = hent(n); a = int((X0[n] - RX) * QA); b = int(LAENGDE[n] * QA); m, C, D = P['mip'][1]; z = (b, h); C = cv2.resize(np.asarray(C), z, interpolation=cv2.INTER_AREA); D = cv2.resize(np.asarray(D), z, interpolation=cv2.INTER_AREA); c = _LUT[C[..., :3]]; ny = D[..., 1] / 127.5 - 1; nx = D[..., 0] / 127.5 - 1; me = D[..., 3:4] / 255.
        l = .20 + .75 * np.clip(-ny, 0, 1) + .28 * np.clip(.6 - .8 * nx - .6 * ny, 0, 1); e = c * l[..., None] * f32((.55, .75, 1.10)) * (1 + 1.4 * me) + c * me * f32((.55, .40, .2)); A[:, a:a + b, :3] = e; A[:, a:a + b, 3] = C[..., 3] / 255.
    return A
from scene import _krat
@functools.lru_cache(1)
def _maane():
    g = lin(cv2.imread(f'{ROD}/fo/JQG2VEJN6M.jpg'))[..., ::-1].mean(2); g = np.maximum(g - np.median(g[:40]), 0); return (g / np.percentile(g[200:700, 200:760], 96)).astype(f32), 476., 508., 393.      # målt: kanten rører 80, 872 og 114
def ring(O, t, kam, s0, d):
    a, b = RING; k = blodt(t, a, a + .42) * (1 - blodt(t, b - .42, b)); e = float(blod(d_(t, a + .10, b - .10))) * RL; s = math.exp(mix(math.log(s0), math.log(2 * math.pi * R0 / RL), k)); Xc = float(kam.C[0]) + e; y_ = 960 + (YB - kam.C[1]) * s0; by = mix(y_, 1132 - R0, k); Rk = R0 / max(k, 1e-3) if k > .02 else 5e4; cy = by + Rk; X, Y = gitter(); r = np.hypot(X - 540, Y - cy); an = np.arctan2(X - 540, -(Y - cy)); wx = Xc + an * Rk / s; wy = YB - (r - Rk) / s
    A = _ringplade(); L = A.copy(); V_ = np.zeros(A.shape[:2] + (3,), f32); mk = np.zeros(A.shape[:2], f32)
    for n in RV:
        for i, q in enumerate(hent(n)['rd']):
            z = VIN[n][i][-1]; w, h = max(2, int(q['w'] * QA)), max(2, int(q['h'] * QA)); x, y = int((X0[n] - RX + q['x']) * QA), int((q['y'] - Y0) * QA); na = z[1]
            I = farvet(klip(na, t - 40 + (z[2] or 0)), 'varm' if (i + len(n)) % 3 else 'ren') if na not in SAERLIG and na else SAERLIG[na](t, z[2], q, n, i)[0] if na else np.zeros((9, 16, 3), f32); ih, iw = I.shape[:2]; c = max(w / iw, h / ih); I = cv2.resize(I, (max(w, int(iw * c + .5)), max(h, int(ih * c + .5))), interpolation=cv2.INTER_AREA); u, v = (I.shape[1] - w) // 2, (I.shape[0] - h) // 2; V_[y:y + h, x:x + w] = I[v:v + h, u:u + w] * 1.5 + f32((.10, .05, .015)); mk[y:y + h, x:x + w] = 1
    F_ = V_ * (1 - A[..., 3:]) + A[..., :3] * A[..., 3:] + bloed(V_, 12) * A[..., 3:] * f32((.10, .08, .06)); al = np.maximum(A[..., 3], mk); T_ = np.dstack([F_, al]); T_ = np.concatenate([T_[:, -40:], T_, T_[:, :40]], 1); mx = (((wx - RX) % RL) * QA + 40).astype(f32); my = ((wy - Y0) * QA).astype(f32); D = cv2.remap(T_, mx, my, cv2.INTER_LINEAR if s > .3 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); D[np.abs(an) > math.pi - 1e-4] *= 1; D[my < 1] = 0; D[my > A.shape[0] - 2] = 0
    if k > .05: D[(wx - Xc > RL / 2) | (wx - Xc < -RL / 2)] = 0
    g, mxc, myc, mr = _maane(); ro = -e / RL * 2 * math.pi * .35; dx, dy = (X - 540) / Rk, (Y - cy) / Rk; c, q = math.cos(ro), math.sin(ro); u = ((c * dx - q * dy) * mr * .985 + mxc).astype(f32); v = ((q * dx + c * dy) * mr * .985 + myc).astype(f32); M_ = cv2.remap(g, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); inde = np.clip((Rk - r) / 1.5, 0, 1); kant = np.exp(-(Rk - r) / (mix(300, 70, k))) * inde; ly = V_[mk > 0].mean(0); lys = (.10 + .22 * k) * f32((.62, .78, 1.05)) + kant[..., None] * (ly * .35 + ly.mean() * .65 * f32((.80, .95, 1.22))) * 2.0; O = O * (1 - inde[..., None]) + ((M_ * .93 + .07)[..., None] * lys) * inde[..., None]
    kr = np.exp(-np.maximum(0, r - Rk) / (60 + 150 * (1 - k))) * (r > Rk); O = O + kr[..., None] * ly * .05; sk = ((r > Rk - 5) & (r < Rk + 1)).astype(f32)[..., None]; O = O * (1 - sk * .8) + sk * f32((.35, .33, .30)) * .8
    O = O * (1 - D[..., 3:]) + D[..., :3]; G = bloed(O * (D[..., 3:] > 0), 30); O = O + G * .18; snefald(O, t, kam, d, fart(t) * .4, G); v = abs(math.sin(math.pi * k)) * 60
    return O

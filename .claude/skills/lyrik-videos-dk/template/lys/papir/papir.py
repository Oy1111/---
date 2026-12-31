"""PAPIRVERDENEN: alt er klippet i karton og ligger i lag under en lampe.
Hver form bliver tegnet to gange: farven og HOEJDEN over bordet (0-255). Lyset regner skygger mellem lagene ud fra hoejden, saa alt kaster skygge paa det, det ligger over.
    T = Teg(); T.klip(sti, farve, h, tyk=4)     et stykke karton i hoejden h med synlig tykkelse
    T.ord('STRØGET', x, y, st, t, t0)           bogstaver klippet ud et for et, med faa lige snit
    T.ark(P, farve, h)                          et loest ark, der boejer i vinden (gitter af punkter med lys)
    I = lys(T, t, ...)                          skygge, kant, lampe, gloed -> lineaert billede"""
import os, sys, math, functools, numpy as np, cv2, skia, numba as nb
SK = os.environ.get('SK', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
sys.path[:0] = [SK + '/lys', SK + '/ting']
from lys import W, H, FPS, f32, kl, d_, blod, ud, ind, mix, lin, bloed, stoej, fremkald, gem, maerkat, vandmaerke, HENT
import maerker
SORT, CREME, CREME2, LYS, MIDT, MOERK, KUL = (27, 25, 23), (236, 230, 219), (206, 199, 188), (180, 174, 165), (134, 128, 121), (84, 79, 75), (48, 45, 43)
OR, OR2, OR3 = (236, 104, 24), (202, 80, 14), (250, 140, 58)
TTF = SK + '/ting/ttf/'
# ---------------------------------------------------------------- papiret: rigtigt papir, lyst fra oven til venstre
@functools.lru_cache(None)
def _tex():
    n = cv2.imread(HENT + '/t/Paper001_nor.jpg')[:1200, :1200, ::-1].astype(f32) / 127.5 - 1; q = n @ f32((-.52, .62, .58)); q = (q - q.mean()) / q.std()
    m = cv2.resize(cv2.imread(HENT + '/t/Paper003_nor.jpg'), (1200, 1200))[..., ::-1].astype(f32) / 127.5 - 1; r = m @ f32((-.52, .62, .58)); r = (r - r.mean()) / r.std()
    g = cv2.cvtColor(cv2.imread(HENT + '/t/Paper002_diff.jpg')[:1200, :1200], cv2.COLOR_BGR2GRAY).astype(f32); g = (g - g.mean()) / g.std()
    I = np.clip((.90 + .030 * q + .020 * np.clip(r, -3, 3) + .013 * np.clip(g, -5, 3)) * 255, 0, 255).astype(np.uint8)
    # soemloest: bland kanterne
    k = 90; w = np.linspace(0, 1, k, dtype=f32)[None]; J = I.astype(f32); J[:, :k] = J[:, :k] * w + J[:, -k:] * (1 - w); J = J[:, :-k]; w = w.T; J[:k] = J[:k] * w + J[-k:] * (1 - w); J = J[:-k].astype(np.uint8)
    return skia.Image.fromarray(np.dstack([J, J, J, np.full_like(J, 255)]).copy(), colorType=skia.kRGBA_8888_ColorType)
@functools.lru_cache(4096)
def _maling(f, a=1.): return skia.Paint(AntiAlias=True, Color=skia.Color(*f, int(255 * a)))
@functools.lru_cache(None)
def _papirpen():
    """EEN faelles pensel med papiret paa. (En tekstur pr. farve kostede 50 ms hver gang, der kom en ny farve)"""
    J = _tex().toarray(); n = int(J.shape[0] * .8); J = np.ascontiguousarray(cv2.resize(J, (n, n), interpolation=cv2.INTER_AREA)); p = skia.Paint(AntiAlias=True); p.setShader(skia.Image.fromarray(J, colorType=skia.kRGBA_8888_ColorType).makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kNearest))); return p
@functools.lru_cache(512)
def _hp(h): h = int(kl(h, 0, 255)); return skia.Paint(AntiAlias=True, Color=skia.Color(h, h, h))
def ton(f, k): return tuple(int(kl(v * k, 0, 255)) for v in f)
def sti(*p, luk=True):
    q = skia.Path(); q.moveTo(*p[0]); [q.lineTo(*a) if len(a) == 2 else q.quadTo(*a) for a in p[1:]]; luk and q.close(); return q
def kasse(x, y, w, h, sk=0., seed=1):
    """firkant klippet i haanden: hjoernerne er sk px skaeve"""
    r = np.random.default_rng(int(abs(x) * 7 + abs(y) * 13 + w + seed)).uniform(-sk, sk, 8) if sk else np.zeros(8); return sti((x + r[0], y + r[1]), (x + w + r[2], y + r[3]), (x + w + r[4], y + h + r[5]), (x + r[6], y + h + r[7]))
def rund(x, y, rx, ry=None, n=16, a0=0., sk=.012, seed=1):
    ry = ry or rx; r = np.random.default_rng(seed); return sti(*[(x + rx * (1 + r.uniform(-sk, sk)) * math.cos(a), y + ry * (1 + r.uniform(-sk, sk)) * math.sin(a)) for a in a0 + np.arange(n) * 2 * math.pi / n])
def lem(a, b, w0, w1):
    (x0, y0), (x1, y1) = a, b; l = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / l, (x1 - x0) / l; ux, uy = (x1 - x0) / l, (y1 - y0) / l
    return sti((x0 + nx * w0, y0 + ny * w0), (x0 - ux * w0 * .6, y0 - uy * w0 * .6), (x0 - nx * w0, y0 - ny * w0), (x1 - nx * w1, y1 - ny * w1), (x1 + ux * w1 * .6, y1 + uy * w1 * .6), (x1 + nx * w1, y1 + ny * w1))
def bue(x, y, r, a, b, n=10): return [(x + r * math.cos(q), y + r * math.sin(q)) for q in np.linspace(a, b, n)]
@functools.lru_cache(8)
def tf(n): return skia.Typeface.MakeFromFile(TTF + n + '.ttf')
@functools.lru_cache(2048)
def bogstav(ch, st, font='anton'):
    """bogstavet klippet med faa lige snit, midten i (0, grundlinjen). -> (sti, bredde)"""
    f = skia.Font(tf(font), 400); b = f.measureText(ch); g = f.unicharToGlyph(ord(ch)); p = f.getPath(g); s = st / 400
    if p is None or p.isEmpty(): return skia.Path(), b * s
    S = skia.Surface(520, 760); c = S.getCanvas(); c.clear(0xFF000000); c.translate(60, 560); c.drawPath(p, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); a = S.toarray()[..., 0]
    K, _ = cv2.findContours((a > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); q = skia.Path(); q.setFillType(skia.PathFillType.kEvenOdd)
    for k in K:
        if cv2.contourArea(k) < 30: continue
        k = cv2.approxPolyDP(k, 3.4, True)[:, 0]
        for i, (x, y) in enumerate(k): (q.lineTo if i else q.moveTo)((x - 60 - b / 2) * s, (y - 560) * s)
        q.close()
    return q, b * s
# ---------------------------------------------------------------- tegneren: farve, hoejde og lys paa een gang
class Teg:
    slag = (9., 0)          # (sekunder siden slaget, slagets nummer): bogstaverne vipper hver sin vej paa hvert slag
    def __init__(s):
        s.S = [skia.Surface(W, H), skia.Surface(W, H), skia.Surface(W // 2, H // 2), skia.Surface(W, H)]; s.a, s.z, s.e, s.x = [q.getCanvas() for q in s.S]; s.C = (s.a, s.z, s.e, s.x); s.x.clear(0xFFE6E6E6); s.a.clear(0xFF000000); s.z.clear(0xFF000000); s.e.clear(0xFF000000); s.e.scale(.5, .5); s.dh = 0
    def save(s): [c.save() for c in s.C]
    def restore(s): [c.restore() for c in s.C]
    def flyt(s, x, y): [c.translate(x, y) for c in s.C]
    def drej(s, g, x=0, y=0): [c.rotate(g, x, y) for c in s.C]
    def stor(s, x, y=None, px=0, py=0): y = x if y is None else y; x = x if abs(x) > .004 else .004; y = y if abs(y) > .004 else .004; [(c.translate(px, py), c.scale(x, y), c.translate(-px, -py)) for c in s.C]
    def skaev(s, x, y): [c.skew(x, y) for c in s.C]
    def matrix(s, M): [c.concat(M) for c in s.C]
    def maske(s, p, ud=False): [c.clipPath(p, skia.ClipOp.kDifference if ud else skia.ClipOp.kIntersect, True) for c in s.C]
    def rejs(s, x, y, k, skub=0.):
        """klap op om en vandret kant i (x, y): k 0 = ligger ned, 1 = staar. En anelse perspektiv"""
        a = (1 - k) * math.pi / 2; q = skia.Matrix(); sy = max(.01, math.cos(a)); pe = .00045 * math.sin(a); q.setAll(1, 0, 0, skub * math.sin(a), sy, 0, 0, pe, 1); s.flyt(x, y); s.matrix(q); s.flyt(-x, -y)
    def klip(s, p, f, h, tyk=4., lys=1., kant=.60, boelge=None):
        f = ton(f, lys) if lys != 1 else f; h = h + s.dh
        if tyk > 0:
            m = _maling(ton(f, kant)); n = max(1, int(tyk / 2)); hp = _hp(h)
            for i in range(n, 0, -1): dx, dy = .62 * tyk * i / n, tyk * i / n; s.a.save(); s.a.translate(dx, dy); s.a.drawPath(p, m); s.a.restore(); s.z.save(); s.z.translate(dx, dy); s.z.drawPath(p, hp); s.z.restore(); s.e.save(); s.e.translate(dx, dy); s.e.drawPath(p, _hp(0)); s.e.restore()
        s.a.drawPath(p, _maling(f)); s.x.drawPath(p, _papirpen()); s.z.drawPath(p, _hp(h)); s.e.drawPath(p, _hp(0))
    def streg(s, p, f, b, a=1.):
        """tryk eller tusch paa papiret (ingen hoejde)"""
        s.a.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(*f, int(255 * a)), Style=skia.Paint.kStroke_Style, StrokeWidth=b, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap))
    def tryk(s, p, f, a=1.): s.a.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(*f, int(255 * a))))
    def glo(s, p, f, k=1.): s.e.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(kl(v * k, 0, 255)) for v in f])))
    def tekst(s, o, x, y, st, f, font='anton', just='m', a=1.): q = skia.Font(tf(font), st); q.setSubpixel(True); b = q.measureText(o); s.a.drawString(o, x - (b / 2 if just == 'm' else b if just == 'h' else 0), y, q, skia.Paint(AntiAlias=True, Color=skia.Color(*f, int(255 * a)))); return b
    def logo(s, navn, x, y, b, f=None): s.a.save(); s.a.translate(x - b / 2, y - b * maerker.hoejde(navn) / 2); s.a.scale(b / 1000, b / 1000); maerker._flad(s.a, navn, '#%02x%02x%02x' % f if f else None); s.a.restore()
    def ord(s, o, x, y, st, t, t0, f=CREME, h=190, maks=930, ind='fald', tid=None, til=None, sp=.012, seed=0, tyk=7, skaev=2.6, font='anton'):
        """et ord klippet ud bogstav for bogstav, midt paa x med grundlinjen y. ind: fald | klap | side. tid = egen tid pr. bogstav. til = falder af igen"""
        B = [bogstav(c, 400, font)[1] / 400 for c in o]; b = sum(B) + sp * (len(o) - 1); st = min(st, min(maks, 870) / b); X = x - b * st / 2; r = np.random.default_rng(sum(map(ord_, o)) + seed)
        for i, c in enumerate(o):
            v, dy, tn = r.uniform(-skaev, skaev), r.uniform(-.012, .012) * st, r.uniform(.965, 1.03); bb = B[i] * st; xm = X + bb / 2; X += bb + sp * st; tt = (tid[i] if tid else t0 + .018 * i) - .07; k = (t - tt) / .13
            if c == ' ' or k <= 0: continue
            q, _ = bogstav(c, round(st, 1), font); s.save(); s.flyt(xm, y + dy)
            if til is not None and t > til + .03 * i: u = t - til - .03 * i; s.flyt((r.uniform(-1, 1)) * 260 * u, 2600 * u * u - 260 * u); s.drej(r.uniform(-240, 240) * u)
            if ind == 'fald': e = ud(k); z = 1 + .55 * (1 - e); s.flyt(0, -st * .38); s.stor(z); s.drej(v + (1 - e) * 14 * (-1) ** i); s.flyt(0, st * .38); hh = h + (250 - h) * (1 - e)
            elif ind == 'klap': e = kl(k * .55); e = 1 - (1 - e) ** 2 * math.cos(e * 7); s.rejs(0, 0, kl(e, 0, 1.12) if e < 1 else 1); s.drej(v); hh = h
            else: e = ud(k * .7); s.flyt(-(1 - e) * 900, 0); s.drej(v - 8 * (1 - e)); hh = h
            if til is None or t < til: g = (-1) ** (i + s.slag[1]) * (1 - 2 * math.exp(-16 * s.slag[0])); s.flyt(0, -.018 * st * math.exp(-10 * s.slag[0])); s.drej(1.5 * g * kl(k - 1, 0, 1), 0, -st * .4)
            s.klip(q, ton(f, tn), hh, tyk); s.restore()
        return st
    def ark(s, P, f, h, ry=None, bag=None):
        """loest ark som gitter P (n, m, 3): x, y, z. Lyses efter haeldningen, og hoejden foelger z"""
        n, m = P.shape[:2]; dx = np.gradient(P, axis=1); dy = np.gradient(P, axis=0); N = np.cross(dx, dy); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-6; fw = N[..., 2] > 0; N = np.where(fw[..., None], N, -N)
        L = np.clip(.42 + .80 * np.clip(N @ f32((-.45, -.55, .70)), 0, 1), 0, 1.22); I = []; 
        for i in range(n - 1):
            for j in range(m - 1): a = i * m + j; I += [(P[i, j, 2] + P[i + 1, j + 1, 2], (a, a + 1, a + m)), (P[i, j, 2] + P[i + 1, j + 1, 2], (a + 1, a + m + 1, a + m))]
        I.sort(key=lambda q: q[0]); I = [int(v) for _, q in I for v in q]; pos = [skia.Point(float(x), float(y)) for x, y in P[..., :2].reshape(-1, 2)]
        tx = [skia.Point(float(j) / (m - 1) * 420, float(i) / (n - 1) * 420) for i in range(n) for j in range(m)]; F = np.array(f, f32); G = np.array(bag or ton(f, .84), f32); C = np.where(fw[..., None], F, G) * L[..., None]; cl = [skia.Color(*[int(v) for v in q]) for q in np.clip(C, 0, 255).reshape(-1, 3)]
        zz = np.clip(h + P[..., 2] * .35, 0, 250).reshape(-1); cz = [skia.Color(int(v), int(v), int(v)) for v in zz]
        V = skia.Vertices(skia.Vertices.kTriangles_VertexMode, pos, tx, cl, I); s.a.drawVertices(V, skia.Paint(), skia.BlendMode.kDst); s.x.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode, pos, tx, None, I), _papirpen(), skia.BlendMode.kSrc)
        VZ = skia.Vertices(skia.Vertices.kTriangles_VertexMode, pos, tx, cz, I); s.z.drawVertices(VZ, skia.Paint(), skia.BlendMode.kDst if False else skia.BlendMode.kDst); VE = skia.Vertices(skia.Vertices.kTriangles_VertexMode, pos, tx, [skia.ColorBLACK] * len(cz), I); s.e.drawVertices(VE, skia.Paint(), skia.BlendMode.kDst)
    def billede(s, im, x, y, b, h, rot=0., tyk=0): k = b / im.width(); s.save(); s.flyt(x, y); s.drej(rot); s.a.drawImageRect(im, skia.Rect.MakeXYWH(-b / 2, -im.height() * k / 2, b, im.height() * k), skia.SamplingOptions(skia.CubicResampler.Mitchell())); s.z.drawRect(skia.Rect.MakeXYWH(-b / 2, -im.height() * k / 2, b, im.height() * k), _hp(h)); s.e.drawRect(skia.Rect.MakeXYWH(-b / 2, -im.height() * k / 2, b, im.height() * k), _hp(0)); s.restore()
ord_ = ord
# ---------------------------------------------------------------- lyset
@nb.njit(fastmath=True, cache=True)
def _skygge(Z, D, sl, m):
    h, w = Z.shape; O = np.ones((h, w), np.float32); n = len(D)
    for i in range(h):
        for j in range(w):
            z0 = Z[i, j] * .5; o = 0.
            for q in range(n):
                d = D[q]; y = i - int(d * .80 + .5); x = j - int(d * .60 + .5)
                if y < 0 or x < 0: break
                g = Z[y, x] * .5 - z0 - d * sl
                if g > -.45 * d * sl: v = (g + .45 * d * sl) / (.9 * d * sl + .6); o = max(o, min(1., v) * (1 - .0052 * d))
            O[i, j] = 1 - m * o
    return O
_LUT = np.power(np.arange(256) / 255, 2.2).astype(f32)
_LUTX = np.power(np.arange(256) / 230, 2.2).astype(f32)
_D = f32([1.5, 3, 4.5, 6.5, 9, 12, 16, 20, 25, 31, 38, 46, 55, 66, 78])
@functools.lru_cache(2)
def _xy(): y, x = np.mgrid[0:H, 0:W].astype(f32); return x, y
def lys(T, lampe=(300, 330), farve=(1.0, .965, .90), rum=(.20, .20, .215), styrke=1.06, pulje=.42, moerk=.80, sl=.62, gloed=1.0):
    """farve og hoejde -> lineaert lys. pulje = hvor meget lampen falder af mod kanterne"""
    A = _LUT[T.S[0].toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]] * _LUTX[T.S[3].toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0]][..., None]; Z = T.S[1].toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0].astype(f32)
    s = _skygge(Z, _D, sl, moerk); s = cv2.GaussianBlur(s, (0, 0), 1.1); q = cv2.resize(Z, (W // 6, H // 6), interpolation=cv2.INTER_AREA); ao = 1 - .30 * np.clip((cv2.resize(cv2.GaussianBlur(q, (0, 0), 5), (W, H), interpolation=cv2.INTER_LINEAR) - Z) / 110, 0, 1)
    M = f32([[1, 0, 1.4], [0, 1, 1.8]]); rim = np.clip((Z - cv2.warpAffine(Z, M, (W, H), borderMode=cv2.BORDER_REPLICATE)) / 60, 0, 1) * .20          # kanten, der vender mod lampen, fanger lyset
    x, y = _xy(); r = np.hypot((x - lampe[0]) / 1150, (y - lampe[1]) / 1500); P = 1 - pulje * np.clip(r, 0, 1.25) ** 1.5; K = (s * P * styrke * (1 + rim))[..., None] * f32(farve); L = A * (K + f32(rum) * ao[..., None])
    E = _LUT[T.S[2].toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]]
    if E.max() > .01: g = .55 * cv2.GaussianBlur(E, (0, 0), 7) + .45 * bloed(E, 34); L = L + cv2.resize(E, (W, H), interpolation=cv2.INTER_LINEAR) * .95 + gloed * cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR) * .55
    return L

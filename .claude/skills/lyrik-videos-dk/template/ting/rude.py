"""Glasruden (R9-R11): dug, ord skrevet med en finger, en rigtig hånd der tørrer, dråber, dryp, vand der stiger og ringe i takt.

    r = Rude(bag)                                             bag = billedet bag ruden, RGB 0-1, (H, W, 3)
    a = r.tegn(t, [Skriv('HVOR ER DU', 540, 760, 200, t0, t1), Toer([(120, 1300), (900, 1180)], 330, t0, t0 + .15)])
    a = vand(a, t, y=900)     a = ringe(a, 540, 1200, t - slag)
    haand(c, x, y, 900, rot)                                  hånden ligger i billeder/. Den er lavet ud fra en 3D-krop (CC0) og er ikke et foto af nogen
    x, y, rot = haandsted(Toer(...), t)                       hvor hånden skal være, så den følger den tørre stribe
Bag ruden må gerne være en film: r.tegn(t, ting, bag=billede)."""
from faelles import *
from dataclasses import dataclass
import streg
@dataclass(frozen=True)
class Skriv: tekst_: str; x: float; y: float; st: float; t0: float; t1: float; tyk: float = .15; dryp: int = 5; seed: int = 1          # y = grundlinjen, st = bogstavernes højde
@dataclass(frozen=True)
class Toer: pkt: tuple; b: float; t0: float; t1: float
@dataclass(frozen=True)
class Streg: pkt: tuple; b: float; t0: float; t1: float                                                # fingerstreg, fx et hjerte
def _bane(pkt):
    """blød kurve gennem punkterne"""
    p = skia.Path(); p.moveTo(*pkt[0]); n = len(pkt)
    if n == 2: p.lineTo(*pkt[1]); return p
    for i in range(n - 1): a, b, d, e = pkt[max(0, i - 1)], pkt[i], pkt[i + 1], pkt[min(n - 1, i + 2)]; p.cubicTo(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, *d)
    return p
def _del_af(p, k):
    q = skia.Path(); m = skia.PathMeasure(p, False)
    while True:
        m.getSegment(0, m.getLength() * k, q, True)
        if not m.nextContour(): return q
@functools.lru_cache(8)
def _draaber(w, h, seed, n, rmin, rmax):
    """felt af dråber: forskydning (dx, dy), dækning og genskin"""
    r = R_(seed); D = np.zeros((h, w, 2), np.float32); A = np.zeros((h, w), np.float32); G = np.zeros((h, w), np.float32)
    for _ in range(n):
        R = rmin + (rmax - rmin) * r.uniform(0, 1) ** 3.2; x, y = r.uniform(0, w), r.uniform(0, h); s = int(R + 2); X0, Y0, X1, Y1 = max(0, int(x) - s), max(0, int(y) - s), min(w, int(x) + s + 1), min(h, int(y) + s + 1)
        if X1 <= X0 or Y1 <= Y0: continue
        gx, gy = np.meshgrid(np.arange(X0, X1) + .5 - x, np.arange(Y0, Y1) + .5 - y); gy = gy * r.uniform(.82, 1.0); d = np.hypot(gx, gy) / R; a = np.clip((1 - d) * R * .9, 0, 1); u = np.s_[Y0:Y1, X0:X1]; m = a > A[u]; D[u][m] = np.dstack([gx / R * (.4 + d), gy / R * (.4 + d)])[m]; A[u] = np.maximum(A[u], a); g = np.exp(-(((gx + R * .34) ** 2 + (gy + R * .42) ** 2) / (R * .20) ** 2)) + .45 * np.exp(-((d - .84) / .10) ** 2) * (gy > 0); G[u] = np.where(m, g * a, G[u])
    return D, A, G
class Rude:
    def __init__(s, bag=None, dug=1., farve='#c6d0d8', seed=1, h=H, w=W):
        s.w, s.h, s.dug, s.farve, s.seed = w, h, dug, rgb(farve).astype(np.float32), seed; s.n1 = stoej(w, h, seed, 5, 2); s.n2 = stoej(w, h, seed + 1, 210, 3); s.X, s.Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); s.kant = None; s.bag = None
        if bag is not None: s.saet(bag)
    def saet(s, bag):
        """regn det slørede billede og dråbernes spejlbillede ud (0,1 s). Kaldes kun igen, når billedet bag ruden skifter"""
        b = np.asarray(bag, np.float32); l = cv2.resize(b, (s.w // 6, s.h // 6), interpolation=cv2.INTER_AREA); sl = cv2.resize(cv2.GaussianBlur(l, (0, 0), 4.6), (s.w, s.h), interpolation=cv2.INTER_CUBIC); t = np.clip(.46 + .16 * (s.n2 - .5) + .05 * (s.n1 - .5), 0, 1)[..., None] * s.dug
        s.bag = b; s.taage = np.clip(sl * (1 - t) + s.farve * t * (.72 + .55 * sl.mean(-1, keepdims=True)), 0, 1); s.taage *= (1 + (s.n1 - .5) * .10)[..., None]; D, A, G = _draaber(s.w, s.h, s.seed, 5200, 2.2, 15); q = cv2.resize(b, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
        s.spejl = cv2.remap(q, (s.X - D[..., 0] * 210) / 4, (s.Y - D[..., 1] * 210) / 4, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * .92 + (G * .75)[..., None]; s.drA = A; s.drS = A * np.clip(np.hypot(D[..., 0], D[..., 1]) - .55, 0, 1); return s
    @functools.lru_cache(16)
    def _dryp(s, q):
        S = skia.Surface(s.w, s.h); c = S.getCanvas(); c.clear(0); streg.skriv(c, q.tekst_, q.x, q.y, q.st, 1, P((1, 1, 1), streg=q.st * q.tyk), seed=q.seed); m = til_np(S)[..., 3] > .5; xs = np.where(m.any(0))[0]; r = R_(q.seed)
        if len(xs) < 5: return []
        return [(float(x), float(np.where(m[:, x])[0].max()), r.uniform(.15, 1.6), r.uniform(90, 430), r.uniform(3.6, 6.4), (x - xs[0]) / (xs[-1] - xs[0])) for x in np.sort(r.choice(xs, q.dryp))]
    def klar(s, t, ting):
        """hvor ruden er tørret: 0 = dug, 1 = klar. Dråberne, der løber ned, kommer i listen loeb"""
        S = skia.Surface(s.w // 2, s.h // 2); c = S.getCanvas(); c.clear(0); c.scale(.5, .5); loeb = []
        for q in ting:
            k = del_(t, q.t0, q.t1)
            if k <= 0: continue
            if isinstance(q, Skriv):                                                                       # rød = skrevet med fingeren, hvid = tørret
                streg.skriv(c, q.tekst_, q.x, q.y, q.st, k, P((1, 0, 0), streg=q.st * q.tyk), seed=q.seed)
                for x, y, vent, L, br, f in s._dryp(q):
                    u = (t - (q.t0 + (q.t1 - q.t0) * f) - vent) / 1.5
                    if u > 0: l = L * (1 - math.exp(-1.6 * u)); pp = skia.Path(); pp.moveTo(x, y - 6); pp.cubicTo(x + 3, y + l * .33, x - 4, y + l * .66, x + 2, y + l); c.drawPath(pp, P((1, 1, 1), .92, streg=br * 1.7)); loeb.append((x + 2, y + l, br * 1.9))
            elif isinstance(q, Streg): c.drawPath(_del_af(_bane(q.pkt), ud(k, 2)), P((1, 1, 1), streg=q.b))
            else:                                                                                          # håndfladen: fem fingerspor ved siden af hinanden, med lidt dug imellem
                g = _bane(q.pkt); m = skia.PathMeasure(g, False); L = m.getLength(); N = 40; K = blod(k); pos = [m.getPosTan(L * i / N) for i in range(N + 1) if i / N <= K + .02]
                for j in range(6):
                    o = (j - 2.5) / 5.2 * q.b; pp = skia.Path(); [(pp.moveTo if i == 0 else pp.lineTo)(a.x() - v.y() * o + 7 * math.sin(i * .5 + j * 2), a.y() + v.x() * o + 7 * math.cos(i * .4 + j)) for i, (a, v) in enumerate(pos)]
                    if len(pos) > 1: c.drawPath(pp, P((1, 1, 1), .86, streg=q.b * (.205 if j % 2 else .19)))
                if len(pos) > 1: pp = skia.Path(); [(pp.moveTo if i == 0 else pp.lineTo)(a.x(), a.y()) for i, (a, v) in enumerate(pos)]; pn = P((1, 1, 1), .62, streg=q.b * .92); c.drawPath(pp, pn)
        q = til_np(S); s.skrift = cv2.resize(cv2.GaussianBlur(q[..., 3] * (1 - q[..., 1]), (0, 0), 1.5), (s.w, s.h), interpolation=cv2.INTER_LINEAR); return cv2.resize(cv2.GaussianBlur(q[..., 3], (0, 0), 1.5), (s.w, s.h), interpolation=cv2.INTER_LINEAR), loeb
    def tegn(s, t, ting=(), bag=None, draaber=1., mork=.55):
        """mork = hvor meget mørkere der er inde i skriften, så ordene kan læses, også når der er lys bag ruden"""
        if bag is not None: s.saet(bag)
        k, loeb = s.klar(t, ting); m = np.clip((k - .5 + (s.n1 - .5) * .34) * 3.4 + .5, 0, 1); sk = np.clip(s.skrift, 0, 1); a = s.taage * (1 - m[..., None]) + s.bag * (1 - mork * sk)[..., None] * m[..., None]
        f = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (s.w // 6, s.h // 6), interpolation=cv2.INTER_AREA), (0, 0), 4.0), (s.w, s.h)); kant = np.clip(f * (1 - f) * 4.6 - .25, 0, 1) * (1 - m * .35) * (1 - .6 * sk); v = np.clip(kant * .62 + .24 * m * (s.n2 > .56) + .12 * (1 - m) * (s.n2 > .60), 0, 1) * draaber; al = (s.drA * (v > s.n1 * .9))[..., None]; a = a * (1 - al) + s.spejl * al; a *= (1 - .35 * s.drS * (v > .3))[..., None]
        if loeb:
            S = skia.Image.fromarray(np.ascontiguousarray((np.dstack([np.clip(a, 0, 1), np.ones(a.shape[:2], np.float32)]) * 255).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType); F = skia.Surface(s.w, s.h); c = F.getCanvas(); c.drawImage(S, 0, 0)
            for x, y, R in loeb: c.drawOval(rekt(x - R * .8, y - R * 1.3, R * 1.6, R * 2.5), forloeb((x, y - R), (x, y + R * 1.2), [(.05, .07, .10, .55), (.85, .92, 1., .55)])); c.drawCircle(x - R * .28, y - R * .5, R * .26, P((1, 1, 1), .9))
            a = til_np(F)[..., :3]
        return a
def haandsted(q, t):
    """x, y og vinkel, så håndfladen ligger midt i striben, mens den tørrer. Sig 0 for vinkel, hvis hånden skal stå lodret"""
    m = skia.PathMeasure(_bane(q.pkt), False); a, v = m.getPosTan(m.getLength() * blod(del_(t, q.t0, q.t1))); return a.x(), a.y(), 8 * v.x()
@functools.lru_cache(4)
def _haand(side): return fra_np(cv2.cvtColor(cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'billeder', 'haand-%s.png' % side), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA))
def haand(c, x, y, b, rot=0., side='ryg', spejlvend=False, a=1., spor=(0, 0)):
    """x, y = midt i håndfladen, b = håndens bredde med tommel. side 'ryg' = vi er på samme side som hånden, 'flade' = hånden er på den anden side af glasset. spor = fart i pixels, slører"""
    im = _haand(side); br, hx, hy = HAAND[side]; s = b / br; L = math.hypot(*spor); S = c
    if L > 6: G = skia.Surface(W // 2, H // 2); S = G.getCanvas(); S.clear(0); S.scale(.5, .5)
    S.save(); S.translate(x, y); S.rotate(rot); S.scale(-s if spejlvend else s, s); p = P((1, 1, 1), a)
    if side == 'ryg': p.setImageFilter(skia.ImageFilters.DropShadow(26, 40, 26, 26, skia.Color4f(0, 0, 0, .5).toColor()))
    S.drawImage(im, -hx, -hy, LIN, p); S.restore()
    if L > 6:                                                                                           # blød sløring i den retning, hånden bevæger sig
        n = int(min(151, L / 2)) | 1; K = np.zeros((n, n), np.float32); v = math.atan2(spor[1], spor[0]); r = n // 2; cv2.line(K, (int(round(r - r * math.cos(v))), int(round(r - r * math.sin(v)))), (int(round(r + r * math.cos(v))), int(round(r + r * math.sin(v)))), 1, 1, cv2.LINE_AA); q = G.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType) if False else til_np(G); q = q.copy(); q[..., :3] *= q[..., 3:]; q = cv2.filter2D(q, -1, K / K.sum()); q[..., :3] /= np.maximum(q[..., 3:], 1e-4); c.save(); c.scale(2, 2); c.drawImage(fra_np(np.clip(q, 0, 1)), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()
HAAND = dict(ryg=(405., 235., 470.), flade=(450., 235., 490.))                                                 # målt på billederne: håndens bredde og håndfladens midte (x, y)
def vand(a, t, y, farve='#0e4a63', styrke=.62, seed=2):
    """vandet står op til y (R10: stiger på ca. 0,4 s): alt under fladen bølger, er farvet og har bobler"""
    h, w = a.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); yy = y + 9 * np.sin(X / 95 + t * 5) + 5 * np.sin(X / 41 - t * 7.3) + 14 * np.sin(X / 420 + t * 2.1); d = Y - yy; u = np.clip(d, 0, 1)[..., None]
    if u.max() <= 0: return a
    q = cv2.remap(a.astype(np.float32), X + 13 * np.sin(Y / 46 + t * 3.1) + 6 * np.sin(Y / 17 + X / 90 - t * 4), Y + 8 * np.sin(X / 60 + t * 2.4) - 10, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); dyb = np.clip(d / h * 1.1, 0, 1)[..., None]; f = rgb(farve).astype(np.float32); q = q * (1 - styrke * (.55 + .45 * dyb)) + f * styrke * (.75 + .25 * dyb) * (.55 + .6 * q.mean(-1, keepdims=True)); ka = (np.sin(X / 33 + 3 * np.sin(Y / 57 + t * 1.3) + t * 2) * np.sin(Y / 29 + 3 * np.sin(X / 71 - t * 1.7) - t)) ** 2; q += (np.clip(ka - .62, 0, 1) * .5 * np.exp(-np.clip(d, 0, None) / 420))[..., None] * np.float32([.7, .95, 1.])
    o = a * (1 - u) + q * u; o += (np.exp(-(d / 3.2) ** 2) * .75 + np.exp(-((d - 12) / 9) ** 2) * .14)[..., None] * np.float32([.8, .95, 1.]); S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); r = R_(seed)
    for i in range(34):
        bx, by, R, f_, sv = r.uniform(0, w), r.uniform(0, 1), r.uniform(3, 15), r.uniform(150, 420), r.uniform(0, 6); L = h - y + 60; yb = h + 30 - ((by * L + t * f_) % L)
        if yb > y + 20: xb = bx + 16 * math.sin(t * 3 + sv); c.drawCircle(xb, yb, R, P((.85, .97, 1.), .55, streg=2)); c.drawCircle(xb - R * .35, yb - R * .35, R * .24, P((1, 1, 1), .9))
    B = til_np(S); return np.clip(o * (1 - B[..., 3:]) + B[..., :3] * B[..., 3:], 0, 1).astype(np.float32)
def ringe(a, x, y, dt, styrke=26., fart=1500., bredde_=90.):
    """én ring breder sig fra (x, y) efter et slag: billedet bølger (R11)"""
    if not 0 <= dt < 1.1: return a
    h, w = a.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); dx, dy = X - x, (Y - y) * 1.0; r = np.sqrt(dx * dx + dy * dy) + 1e-3; q = r - fart * dt; v = styrke * math.exp(-3.4 * dt) * np.exp(-(q / bredde_) ** 2) * np.sin(q / bredde_ * 4.2); o = cv2.remap(a.astype(np.float32), X + dx / r * v, Y + dy / r * v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); return np.clip(o * (1 + v / styrke * .22)[..., None] if styrke else o, 0, 1)

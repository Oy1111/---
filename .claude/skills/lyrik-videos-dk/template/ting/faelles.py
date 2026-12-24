"""Det, alle tingene deler: tid, farver, skrift, flader, skygge, buet papir, korn.
Alle ting tegnes paa et skia-laerred i 1080 x 1920 og er rene funktioner af tiden t (sekunder), saa de kan bruges i enhver scene.
Koordinater er pixels, vinkler er grader, farver er (r, g, b) fra 0 til 1 eller '#rrggbb'."""
import math, os, functools
import numpy as np, cv2, skia, numba as nb
D = os.path.dirname(os.path.abspath(__file__)); TTF = D + '/ttf/'; PENGE = os.path.normpath(D + '/../../assets/penge/udklip') + '/'
W, H = 1080, 1920
BM = skia.BlendMode

# ---------- tid ----------
kl = lambda x, a=0., b=1.: a if x < a else b if x > b else x
del_ = lambda t, a, b: kl((t - a) / (b - a)) if b != a else float(t >= a)      # 0 til 1 mellem a og b
ud = lambda x: 1 - (1 - kl(x)) ** 3                                            # hurtig start, blød landing
ind = lambda x: kl(x) ** 3
blod = lambda x: (lambda q: q * q * (3 - 2 * q))(kl(x))
def fjeder(x, over=.12, sving=2.2, brems=5.):
    """0 til 1 med et lille overslag (x er tid i forhold til landingen)"""
    return 0. if x <= 0 else 1 - math.exp(-brems * x) * math.cos(sving * math.pi * x) * (1 if over else 0) if x < 6 else 1.
def sving(dt, grader=5., hz=2.4, brems=4.):
    """udsving efter et stød: starter ved dt = 0 og dør ud"""
    return 0. if dt <= 0 else grader * math.exp(-brems * dt) * math.sin(2 * math.pi * hz * dt)
def lin(a, b, k): return a + (b - a) * k
def R_(s): return np.random.default_rng(s)

# ---------- farve og pensel ----------
def far(f, a=1.):
    if isinstance(f, str): f = f.lstrip('#'); f = ''.join(q * 2 for q in f) if len(f) == 3 else f; f = tuple(int(f[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return skia.Color4f(*[float(v) for v in f[:3]], float(f[3] if len(f) > 3 else a))
def rgb(f): q = far(f); return np.array([q.fR, q.fG, q.fB], np.float32)
def lum(f): q = far(f); return .299 * q.fR + .587 * q.fG + .114 * q.fB
def P(f=(0, 0, 0), a=1., streg=0, slor=0, rund=True, bm=None):
    """pensel: farve, alfa, stregbredde (0 = fyld), slør"""
    p = skia.Paint(AntiAlias=True); p.setColor4f(far(f, a), None)
    if streg: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(streg)
    if streg and rund: p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if slor: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, slor))
    if bm is not None: p.setBlendMode(bm)
    return p
def forloeb(p0, p1, farver, pos=None):
    p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([p0, p1], [far(f).toColor() for f in farver], pos)); return p
def rundt(c, r, farver, pos=None):
    p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial(c, r, [far(f).toColor() for f in farver], pos)); return p
def rekt(x, y, w, h): return skia.Rect.MakeXYWH(x, y, w, h)
def sti(*pkt, luk=True):
    """[(x, y)] = linje, (x1, y1, x2, y2, x3, y3) = blød kurve"""
    p = skia.Path(); p.moveTo(*pkt[0])
    for q in pkt[1:]: p.lineTo(*q) if len(q) == 2 else p.quadTo(*q) if len(q) == 4 else p.cubicTo(*q)
    if luk: p.close()
    return p
@functools.lru_cache(8192)
def svgsti(d, eo=False):
    """svg-sti med store bogstaver (M L C Q Z) til skia. eo = huller efter lige/ulige-reglen"""
    import re
    q = skia.Path()
    for k, z in re.findall('([MLCQZ])([^MLCQZ]*)', d):
        v = [float(n) for n in re.findall(r'-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?', z)]
        if k == 'M': q.moveTo(*v[:2]); [q.lineTo(*v[i:i + 2]) for i in range(2, len(v), 2)]
        elif k == 'L': [q.lineTo(*v[i:i + 2]) for i in range(0, len(v), 2)]
        elif k == 'C': [q.cubicTo(*v[i:i + 6]) for i in range(0, len(v), 6)]
        elif k == 'Q': [q.quadTo(*v[i:i + 4]) for i in range(0, len(v), 4)]
        else: q.close()
    if eo: q.setFillType(skia.PathFillType.kEvenOdd)
    return q
def rund(x, y, w, h, r): p = skia.Path(); p.addRoundRect(rekt(x, y, w, h), r, r); return p
def cirkel(x, y, r): p = skia.Path(); p.addCircle(x, y, r); return p

# ---------- skrift ----------
SKRIFT = dict(smal='sofia-sans-extra-condensed-900', fed='anton', halvsmal='barlow-condensed-800', skilt='barlow-condensed-600', blok='archivo-900', sans='inter-900', let='inter-600',
              serif='playfair-italic', haand='caveat-700', finger='reenie', bon='share-tech-mono-400', maskine='courier-prime-700', tal='dseg7', tusch='permanent-marker-400')
@functools.lru_cache(None)
def _tf(n):
    f = TTF + SKRIFT.get(n, n) + '.ttf'; t = skia.Typeface.MakeFromFile(f); assert t, 'mangler skriften ' + f; return t
@functools.lru_cache(512)
def font(n, s): f = skia.Font(_tf(n), s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
def bredde(s, n, st, sp=0.): f = font(n, st); return sum(f.measureText(q) for q in s) + sp * st * max(0, len(s) - 1) if sp else f.measureText(s)
def tekst(c, s, x, y, n, st, p, sp=0., just='m'):
    """skriver s med grundlinje y. just: m = midt, v = venstre, h = højre. sp = spatiering i andel af størrelsen"""
    b = bredde(s, n, st, sp); x -= b / 2 if just == 'm' else b if just == 'h' else 0; f = font(n, st)
    if not sp: c.drawString(s, x, y, f, p); return b
    for q in s: c.drawString(q, x, y, f, p); x += f.measureText(q) + sp * st
    return b
def tekststi(s, x, y, n, st, just='m'):
    """bogstaverne som en form, så de kan laves i et materiale eller klippes med"""
    f = font(n, st); x -= f.measureText(s) / 2 if just == 'm' else f.measureText(s) if just == 'h' else 0; ud_ = skia.Path()
    for g, b in zip(f.textToGlyphs(s), np.cumsum([0] + list(f.getWidths(f.textToGlyphs(s))))[:-1]):
        q = f.getPath(g)
        if q: q = skia.Path(q); q.offset(x + float(b), y); ud_.addPath(q)
    return ud_
def pas(s, n, maks, st): b = bredde(s, n, st); return st * min(1, maks / b)     # skriftstørrelse, der passer i bredden

# ---------- flader ----------
def flade(w, h, f, s=2.):
    """tegner f(c) i w x h med s gange oplosning og giver et skia-billede tilbage"""
    S = skia.Surface(int(round(w * s)), int(round(h * s))); c = S.getCanvas(); c.clear(0); c.scale(s, s); f(c); return S.makeImageSnapshot()
def fra_np(a):
    """RGB(A) i 0-1 (ikke ganget med alfa) eller uint8 -> skia-billede"""
    a = np.asarray(a); a = a if a.dtype == np.uint8 else np.clip(a * 255 + .5, 0, 255).astype(np.uint8)
    if a.shape[2] == 3: a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
    b = a.astype(np.uint16); b[..., :3] = (b[..., :3] * b[..., 3:] + 127) // 255
    return skia.Image.fromarray(np.ascontiguousarray(b.astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType, copy=True)
def til_np(q):
    """skia-billede eller -flade -> RGBA float 0-1 (ikke ganget med alfa)"""
    q = q.makeImageSnapshot() if isinstance(q, skia.Surface) else q; a = q.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255; return a
LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def laeg(c, im, x, y, b, rot=0., sx=1., a=1., slor=0, skygge=None, midt=(.5, .5), bm=None):
    """lægger et billede med bredden b og midten i (x, y). sx = cos(vinkel) giver et vend om den lodrette akse. skygge = (dx, dy, slør, alfa)"""
    h = b * im.height() / im.width(); p = skia.Paint(AntiAlias=True, Alphaf=float(kl(a)))
    fl = None
    if skygge: fl = skia.ImageFilters.DropShadow(skygge[0], skygge[1], skygge[2], skygge[2], far((0, 0, 0), skygge[3]).toColor())
    if slor: fl = skia.ImageFilters.Blur(slor, slor, input=fl)
    if fl: p.setImageFilter(fl)
    if bm is not None: p.setBlendMode(bm)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sx if abs(sx) > .012 else .012, 1); c.drawImageRect(im, rekt(-b * midt[0], -h * midt[1], b, h), LIN, p); c.restore()
def stoej(w, h, s=0, skala=8, okt=4):
    """blød støj 0-1, som ikke afhænger af tiden"""
    r = R_(s); o = np.zeros((h, w), np.float32); a = 1.; n = 0
    for i in range(okt):
        k = max(1, skala / 2 ** i); g = r.random((int(h / k) + 3, int(w / k) + 3), np.float32); o += a * cv2.resize(g, (int(g.shape[1] * k), int(g.shape[0] * k)), interpolation=cv2.INTER_CUBIC)[:h, :w]; n += a; a *= .5
    return np.clip(o / n, 0, 1)
def omrids(im, kant=10, farve=(1, 1, 1), glat=2.):
    """klistermærke- eller sakse-kant rundt om et udklip"""
    a = til_np(im); m = cv2.copyMakeBorder(a, kant + 4, kant + 4, kant + 4, kant + 4, cv2.BORDER_CONSTANT); al = m[..., 3]
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * kant + 1,) * 2); y = cv2.GaussianBlur(cv2.dilate(al, k), (0, 0), glat); y = np.clip((y - .5) * 3 + .5, 0, 1)
    o = np.zeros_like(m); o[..., :3] = rgb(farve) * (1 - al[..., None]) + m[..., :3] * al[..., None]; o[..., 3] = np.maximum(y, al); return fra_np(o)

# ---------- buet papir (sedler, skilte, breve) ----------
def ark(iw, ih, x, y, b, rx=0., ry=0., rz=0., boej=0., fase=0., boelger=1., vrid=0., lys=(-.35, -.55, .76), amb=.60, afst=3.2, n=(26, 6), **_):
    """formen af et ark, der bøjer og drejer i rummet: skærmpunkter, lys og dybde for hvert gitterpunkt"""
    h = b * ih / iw; nx, ny = n; u = np.linspace(-.5, .5, nx + 1); v = np.linspace(-.5, .5, ny + 1); U, V = np.meshgrid(u, v)
    z = boej * b * np.sin(2 * math.pi * boelger * u + fase); dz = np.gradient(z, u * b); dx = np.sqrt(np.clip(1 - np.clip(dz, -.96, .96) ** 2, .06, 1)); xs = np.concatenate([[0], np.cumsum((dx[1:] + dx[:-1]) / 2 * np.diff(u * b))]); xs -= xs.mean()
    X = np.broadcast_to(xs, U.shape).copy(); Y = V * h; Z = np.broadcast_to(z, U.shape) + vrid * b * U * V * 2; ax, ay, az = [math.radians(q) for q in (rx, ry, rz)]
    Y, Z = Y * math.cos(ax) - Z * math.sin(ax), Y * math.sin(ax) + Z * math.cos(ax); X, Z = X * math.cos(ay) + Z * math.sin(ay), -X * math.sin(ay) + Z * math.cos(ay); X, Y = X * math.cos(az) - Y * math.sin(az), X * math.sin(az) + Y * math.cos(az)
    Q = np.dstack([X, Y, Z]); N = np.cross(np.gradient(Q, axis=1), np.gradient(Q, axis=0)); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9; L = np.array(lys, float); L /= np.linalg.norm(L); f = afst * b / (afst * b + Z)
    return x + X * f, y + Y * f, np.clip(amb + (1 - amb) * np.abs(N @ L) * 1.22, .25, 1), Z, (U + .5) * iw, (V + .5) * ih
@nb.njit(fastmath=True, cache=True)
def _mal(buf, px, py, li, tx, ty, orden, frem, F0, F1, vaegt):
    """tegner gitteret celle for celle (fjerneste først) med billedet F0 på forsiden og F1 på bagsiden"""
    BH, BW = buf.shape[0], buf.shape[1]; ny, nx = px.shape[0] - 1, px.shape[1] - 1
    for i in orden:
        T = F0 if frem[i] else F1; th, tw = T.shape[0], T.shape[1]; dm = 1. if frem[i] else .93
        for j in range(ny):
            for k in range(2):
                if k == 0: a0, a1, b0, b1, c0, c1 = j, i, j, i + 1, j + 1, i
                else: a0, a1, b0, b1, c0, c1 = j, i + 1, j + 1, i + 1, j + 1, i
                x0, y0, x1, y1, x2, y2 = px[a0, a1], py[a0, a1], px[b0, b1], py[b0, b1], px[c0, c1], py[c0, c1]; d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
                if abs(d) < 1e-6: continue
                lx, hx = max(0, int(math.floor(min(x0, x1, x2)))), min(BW - 1, int(math.ceil(max(x0, x1, x2)))); ly, hy = max(0, int(math.floor(min(y0, y1, y2)))), min(BH - 1, int(math.ceil(max(y0, y1, y2))))
                for y in range(ly, hy + 1):
                    for x in range(lx, hx + 1):
                        X, Y = x + .5, y + .5; w1 = ((X - x0) * (y2 - y0) - (x2 - x0) * (Y - y0)) / d; w2 = ((x1 - x0) * (Y - y0) - (X - x0) * (y1 - y0)) / d; w0 = 1 - w1 - w2
                        if w0 < -.002 or w1 < -.002 or w2 < -.002: continue
                        u = (w0 * tx[a0, a1] + w1 * tx[b0, b1] + w2 * tx[c0, c1]); v = (w0 * ty[a0, a1] + w1 * ty[b0, b1] + w2 * ty[c0, c1]); u = u if frem[i] else 1 - u; q = (w0 * li[a0, a1] + w1 * li[b0, b1] + w2 * li[c0, c1]) * dm
                        fu, fv = min(max(u * tw - .5, 0.), tw - 1.001), min(max(v * th - .5, 0.), th - 1.001); iu, iv = int(fu), int(fv); fu -= iu; fv -= iv; m0, m1, m2, m3 = (1 - fu) * (1 - fv), fu * (1 - fv), (1 - fu) * fv, fu * fv
                        al = (T[iv, iu, 3] * m0 + T[iv, iu + 1, 3] * m1 + T[iv + 1, iu, 3] * m2 + T[iv + 1, iu + 1, 3] * m3)
                        for h in range(3): buf[y, x, h] = buf[y, x, h] * (1 - al) + (T[iv, iu, h] * m0 + T[iv, iu + 1, h] * m1 + T[iv + 1, iu, h] * m2 + T[iv + 1, iu + 1, h] * m3) * q
                        buf[y, x, 3] = buf[y, x, 3] * (1 - al) + al
_TRIN = {}
def _trin(im, skala):
    """billedet som tal, ganget med alfa, i den opløsning der passer til størrelsen på skærmen"""
    n = int(kl(math.floor(-math.log2(max(1e-6, skala)) + .15), 0, 6)); k = (im.uniqueID(), n)
    if k not in _TRIN:
        a = til_np(im)
        a = a.copy(); a[..., :3] *= a[..., 3:] ; _TRIN[(im.uniqueID(), 0)] = a.astype(np.float32); b = a
        for i in range(1, 7): b = cv2.resize(b, (max(4, b.shape[1] // 2), max(4, b.shape[0] // 2)), interpolation=cv2.INTER_AREA).astype(np.float32); _TRIN[(im.uniqueID(), i)] = b
        _TRIN[('hold', im.uniqueID())] = im
    return _TRIN[k]
def buet(c, im, x=0., y=0., b=100., bag=None, a=1., spor=None, ss=None, **k):
    """tegner billedet som et buet ark med lys efter fladens retning. bag = billedet på bagsiden.
    rx, ry, rz = drejning, boej = bølgehøjde i andel af bredden, boelger og fase = hvor bølgen er, vrid = hjørnerne vrides, amb = hvor lyst skyggesiden er, n = gitter.
    spor = liste af stillinger (dict med x, y, b, rx ...) inden for samme billede: giver ægte bevægelsessløring"""
    iw, ih = im.width(), im.height(); L = [ark(iw, ih, **{**dict(x=x, y=y, b=b), **k, **q}) for q in (spor or [{}])]; ss = ss or (2 if len(L) < 3 else 1); M = c.getTotalMatrix(); sk = math.hypot(M.getScaleX(), M.getSkewY()) or 1.; ss = ss * kl(sk, .25, 3.)
    x0, x1 = min(q[0].min() for q in L), max(q[0].max() for q in L); y0, y1 = min(q[1].min() for q in L), max(q[1].max() for q in L); q = c.getLocalClipBounds(); x0, y0, x1, y1 = [math.floor(max(x0, q.left())) - 2, math.floor(max(y0, q.top())) - 2, math.ceil(min(x1, q.right())) + 2, math.ceil(min(y1, q.bottom())) + 2]
    if x1 - x0 < 5 or y1 - y0 < 5: return L[0][:2]
    bw, bh = int((x1 - x0) * ss), int((y1 - y0) * ss); S_ = np.zeros((bh, bw, 4), np.float32); T0 = _trin(im, b / iw * ss); T1 = _trin(bag, b / bag.width() * ss) if bag else T0
    for px, py, li, Z, tx, ty in L:
        fr = ((px[:-1, 1:] - px[:-1, :-1]) * (py[1:, :-1] - py[:-1, :-1]) - (py[:-1, 1:] - py[:-1, :-1]) * (px[1:, :-1] - px[:-1, :-1])).mean(0) > 0; B = np.zeros_like(S_) if len(L) > 1 else S_
        _mal(B, (px - x0) * ss, (py - y0) * ss, li, tx / iw, ty / ih, np.argsort(-((Z[:-1, :-1] + Z[1:, 1:]) / 2).mean(0)), fr, T0, T1, 1.)
        if len(L) > 1: S_ += B / len(L)
    p = skia.Paint(AntiAlias=True, Alphaf=float(kl(a))); g = skia.Image.fromarray(np.ascontiguousarray((np.clip(S_, 0, 1) * 255 + .5).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType, copy=True); c.drawImageRect(g, rekt(x0, y0, x1 - x0, y1 - y0), LIN if ss > 1 else skia.SamplingOptions(skia.FilterMode.kLinear), p); return L[0][:2]
def gemt(f):
    """husker billedet, både i hukommelsen og på disken (TING_GEM, ellers /tmp/ting-gem), så flere render-processer deler det. Ændres koden, laves det igen"""
    import hashlib, tempfile, glob
    kode = hashlib.md5(b''.join(open(q, 'rb').read() for q in sorted(glob.glob(D + '/*.py')))).hexdigest()[:8]; mappe = os.environ.get('TING_GEM', os.path.join(tempfile.gettempdir(), 'ting-gem')); husk = {}
    @functools.wraps(f)
    def g(*a, **k):
        n = (a, tuple(sorted(k.items())))
        if n not in husk:
            fil = os.path.join(mappe, '%s-%s-%s.npy' % (f.__name__, kode, hashlib.md5(repr(n).encode()).hexdigest()[:12]))
            if os.path.exists(fil): husk[n] = fra_np(np.load(fil))
            else:
                husk[n] = im = f(*a, **k); os.makedirs(mappe, exist_ok=True); t = '%s.%d.npy' % (fil[:-4], os.getpid()); np.save(t, (np.clip(til_np(im), 0, 1) * 255 + .5).astype(np.uint8)); os.replace(t, fil)
        return husk[n]
    return g
def kontaktskygge(c, px, py, dx, dy, slor, a):
    """skygge af et buet ark: samme omrids, forskudt og sløret"""
    k = [(px[0, i], py[0, i]) for i in range(px.shape[1])] + [(px[j, -1], py[j, -1]) for j in range(1, px.shape[0])] + [(px[-1, i], py[-1, i]) for i in range(px.shape[1] - 2, -1, -1)] + [(px[j, 0], py[j, 0]) for j in range(px.shape[0] - 2, 0, -1)]
    q = skia.Path(); q.moveTo(float(k[0][0]) + dx, float(k[0][1]) + dy)
    for u in k[1:]: q.lineTo(float(u[0]) + dx, float(u[1]) + dy)
    q.close(); c.drawPath(q, P((0, 0, 0), a, slor=slor))

# ---------- lys og finish ----------
def glimt(c, x, y, r, a=1., rot=0., farve=(1, .97, .86)):
    """firetakket glimt som på guld og krom"""
    if a <= 0 or r <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot)
    for k in range(2):
        q = sti((0, -r), (r * .045, -r * .045), (r, 0), (r * .045, r * .045), (0, r), (-r * .045, r * .045), (-r, 0), (-r * .045, -r * .045)) if k == 0 else sti((0, -r * .5), (r * .03, -r * .03), (r * .5, 0), (r * .03, r * .03), (0, r * .5), (-r * .03, r * .03), (-r * .5, 0), (-r * .03, -r * .03))
        c.drawPath(q, P(farve, a, bm=BM.kPlus)); c.rotate(45)
    c.restore(); c.drawCircle(x, y, r * .34, P(farve, a * .55, slor=r * .16, bm=BM.kPlus)); c.drawCircle(x, y, r * .07, P((1, 1, 1), a, slor=r * .02, bm=BM.kPlus))
def finish(a, t, korn=.035, vignet=.22, varm=0.):
    """sidste lag på et helt billede (RGB 0-1): korn, vignet og en anelse løftet sort"""
    h, w = a.shape[:2]; r = R_(int(t * 30) * 7919 % 100003); g = r.standard_normal((h // 2 + 1, w // 2 + 1), np.float32); g = cv2.resize(cv2.GaussianBlur(g, (0, 0), .7), (w, h), interpolation=cv2.INTER_LINEAR) * 1.5
    y, x = np.ogrid[-1:1:h * 1j, -1:1:w * 1j]; v = 1 - vignet * np.clip((x * x * .8 + y * y * .75) - .35, 0, 1.2).astype(np.float32)
    o = (a * .975 + .018) * v[..., None] + g[..., None] * korn * (1 - .5 * a.mean(2, keepdims=True)); 
    if varm: o = o * np.array([1 + varm, 1, 1 - varm], np.float32)
    return np.clip(o, 0, 1)

"""FOTOKOPIEN: rigtige billeder kørt gennem en slidt kopimaskine, klippet ud med saks og klistret på papir (efter brugerens reference R14, Top Boy-videoen).
Et billede laves i to lag:
    K = Side()                       K.c er et skia-lærred i GRÅT. Alt på det bliver til raster (prikker), hvidt bliver til papir
    K.o                              lærredet ovenpå i FARVE: laps med ord, gul tape, tusch. Bliver ikke til raster
    billede = K.faerdig(t, n)        BGR 0-1"""
import cv2, numpy as np, skia, os, functools
W, H = 1080, 1920; f32 = np.float32; M_ = os.path.dirname(os.path.realpath(__file__)); TTF = M_ + '/../../ting/ttf/'
PAPIR = np.array([214, 219, 223], f32) / 255; BLAEK = np.array([21, 21, 22], f32) / 255; GUL = (214, 236, 28); HVID, SORT = (226, 223, 220), (21, 20, 20)
def ss(a, b, x): x = np.clip((x - a) / (b - a + 1e-9), 0, 1); return x * x * (3 - 2 * x)
def ud(k): k = np.clip(k, 0, 1); return 1 - (1 - k) ** 3
def tilbage(k, o=1.6): k = np.clip(k, 0, 1) - 1; return 1 + (o + 1) * k ** 3 + o * k * k
def P(f, a=1., st=None, **k): p = skia.Paint(Color4f=skia.Color4f(f[0] / 255, f[1] / 255, f[2] / 255, float(np.clip(a, 0, 1))), AntiAlias=True, **k); (st and (p.setStyle(skia.Paint.kStroke_Style), p.setStrokeWidth(st), p.setStrokeCap(skia.Paint.kRound_Cap), p.setStrokeJoin(skia.Paint.kRound_Join))); return p
def G(v, a=1., st=None, **k): v = float(np.clip(v, 0, 1)) * 255; return P((v, v, v), a, st, **k)
def sti(p, luk=True):
    q = skia.Path(); q.moveTo(float(p[0][0]), float(p[0][1])); [q.lineTo(float(x), float(y)) for x, y in p[1:]]; luk and q.close(); return q
def stoej(seed, w, h, s): r = np.random.default_rng(seed).normal(0, 1, (h, w)).astype(f32); q = cv2.GaussianBlur(r, (0, 0), s); return q / (q.std() + 1e-9)
def til_skia(a): a = np.ascontiguousarray(a.astype(np.uint8)); return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType, copy=True)
# ---------- papir, raster og korn (regnes én gang) ----------
@functools.lru_cache(2)
def _papir():
    """varmt gråt kopipapir: lysest på midten, folder, prikker fra snavs på glasset, og en revet sort kant til højre og for neden"""
    y, x = np.mgrid[0:H, 0:W].astype(f32); b = 1.035 - .16 * ss(.35, 1.1, np.hypot((x - 540) / 900, (y - 1010) / 1150)) - .055 * ss(420, 0, y); b += .007 * cv2.resize(stoej(1, W // 8, H // 8, 5), (W, H)) + .010 * stoej(2, W, H, .9); f = np.zeros((H, W), f32)
    for q in (150, 612, 1012): f -= .045 * np.exp(-((x - q) / 1.6) ** 2); f += .03 * np.exp(-((x - q - 5) / 3.) ** 2)
    for q in (760, 1400): f -= .022 * np.exp(-((y - q) / 1.8) ** 2)
    O = PAPIR * (b + f)[..., None]; r = np.random.default_rng(4); S = np.zeros((H, W), f32); [cv2.circle(S, (int(r.uniform(0, W) * 8), int(r.uniform(0, H) * 8)), int(r.uniform(.6, 1.7) * 8), 1., -1, cv2.LINE_AA, 3) for _ in range(210)]
    for _ in range(26): p = np.cumsum(np.r_[[[r.uniform(0, W), r.uniform(0, H)]], r.normal(0, 7, (7, 2))], 0); cv2.polylines(S, [np.round(p * 8).astype(np.int32)], False, .55, 1, cv2.LINE_AA, 3)
    O = O * (1 - .86 * np.clip(S, 0, 1))[..., None]; kx = 1061 + 4 * stoej(6, 1, H, 1)[..., 0].repeat(1) * .35 + 5 * np.interp(np.arange(H), np.linspace(0, H, 90), np.random.default_rng(7).normal(0, .8, 90)); ky = 1898 + 4 * np.interp(np.arange(W), np.linspace(0, W, 60), np.random.default_rng(8).normal(0, .8, 60)); m = ss(-1.2, 1.2, x - kx[:, None].astype(f32)); m = np.maximum(m, ss(-1.2, 1.2, y - ky[None].astype(f32))); s = np.maximum(ss(-10, 1, x - kx[:, None]), ss(-10, 1, y - ky[None])).astype(f32)
    O = O * (1 - .30 * s * (1 - m))[..., None] * (1 - m)[..., None] + (BLAEK * (1 + .35 * stoej(9, W, H, 1.2))[..., None]) * m[..., None]; return O.astype(f32), m.astype(f32)
@functools.lru_cache(4)
def _raster(p=8.6): y, x = np.mgrid[0:H, 0:W].astype(f32); u, v = (x + y) / 2 ** .5, (x - y) / 2 ** .5; k = 2 * np.pi / p; return (.5 + .25 * (np.cos(k * u) + np.cos(k * v))).astype(f32)
@functools.lru_cache(2)
def _korn(n=6): return [stoej(40 + i, W, H, .8) for i in range(n)]
@functools.lru_cache(2)
def _ru(n=4): return [.6 * stoej(60 + i, W, H, 1.3) + .4 * stoej(70 + i, W, H, .7) for i in range(n)]
def tryk(g, n=0, p=8.6):
    """gråt billede 0-1 -> hvor meget sværte der er (0-1). Mørkt får små hvide prikker, lyst bliver til rent papir"""
    s = _raster(p) * .955 + .045 * _ru()[(n // 4) % 4]; q = .055 + .945 * np.clip(g, 0, 1.2); return np.clip((s - q) * 5.2 + .5, 0, 1)
class Side:
    def __init__(s, bund=1.): s.S = skia.Surface(W, H); s.c = s.S.getCanvas(); s.c.clear(skia.Color4f(bund, bund, bund, 1)); s.O = skia.Surface(W, H); s.o = s.O.getCanvas(); s.o.clear(0); s.moerk = 0.
    def faerdig(s, t=0., n=0, scan=None, korn=1., tryk_=True, udtvaer=0.):
        pa, kant = _papir(); g = s.S.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0].astype(f32) / 255
        if udtvaer: g = smoer(g, udtvaer)
        k = tryk(g, n) if tryk_ else 1 - g; k = k * (1 - kant); O = pa * (1 - k)[..., None] + (BLAEK * (1 + .20 * _korn()[n % 6])[..., None]) * k[..., None]; a = s.O.toarray(colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(f32) / 255; O = O * (1 - a[..., 3:]) + a[..., :3]
        O = O + (.013 * _korn()[(n * 5 + 2) % 6] * korn)[..., None]
        if scan is not None: O = lampe(O, scan)
        return O
def smoer(g, k):
    """kopien bliver trukket, mens lampen kører: lodrette striber"""
    r = np.random.default_rng(12); d = (np.interp(np.arange(W), np.linspace(0, W, 150), np.abs(r.normal(0, 1, 150))) * 90 * k).astype(f32); y, x = np.mgrid[0:H, 0:W].astype(f32); return cv2.remap(g, x, y - d[None] * (1 + .5 * np.sin(y / 60)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def lampe(O, y0, st=1.):
    """kopimaskinens lysbånd hen over siden i højden y0"""
    y = np.arange(H, dtype=f32)[:, None]; b = (.95 * np.exp(-((y - y0) / 26) ** 2) + .34 * np.exp(-np.abs(y - y0) / 150)) * st; return 1 - (1 - np.clip(O, 0, 1)) * (1 - np.clip(b, 0, 1))[..., None] * np.array([1., 1., 1.], f32)
# ---------- fotos klippet ud ----------
def graa(I, lav=2., hoej=97.5, gamma=1., klahe=2.2, skarp=.8, haard=.9):
    """hårdt kopieret sort-hvid: ansigtet skal stå klart, skyggerne lukke"""
    g = cv2.cvtColor(I, cv2.COLOR_BGR2GRAY) if I.ndim == 3 else I; g = cv2.addWeighted(g, .4, cv2.createCLAHE(klahe, (4, 4)).apply(g), .6, 0) if klahe else g; x = g.astype(f32) / 255; u = x[x > .02]; a, b = np.percentile(u, lav), np.percentile(u, hoej); x = np.clip((x - a) / (b - a), 0, 1) ** gamma; x = x + haard * (x * x * (3 - 2 * x) - x); s = max(1.5, I.shape[1] / 260); x = x + skarp * (x - cv2.GaussianBlur(x, (0, 0), s)) + .4 * skarp * (x - cv2.GaussianBlur(x, (0, 0), s * 5)); return np.clip(x, 0, 1)
def klip(g, a, kant=13, ru=2.2, seed=1, top=True):
    """gråt billede + omrids -> RGBA med hvid, lidt skæv saksekant. Billedet skal have luft rundt om"""
    h, w = a.shape; a = np.clip(a, 0, 1).astype(f32); d = cv2.distanceTransform((a < .5).astype(np.uint8), cv2.DIST_L2, 5); q = cv2.resize(stoej(seed, w // 14 + 2, h // 14 + 2, 1.3), (w, h), interpolation=cv2.INTER_CUBIC); ud_ = np.clip(kant + ru * q - d + .5, 0, 1); G_ = g * a + 1.0 * (1 - a); U = np.dstack([G_ * 255] * 3 + [ud_ * 255]); return til_skia(np.clip(U, 0, 255))
def sprite(tegn, w, h, kant=12, seed=1):
    """en ting tegnet i gråt (tegn(c) på et w x h lærred), klippet ud med hvid saksekant"""
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); tegn(c); a = S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType); return klip(a[..., 0].astype(f32) / 255, a[..., 3].astype(f32) / 255, kant, seed=seed)
def toning(p0, p1, f, a=1.): c4 = lambda v: skia.Color4f(v, v, v, a).toColor(); return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [c4(q) for q in f]))
def kugle(x, y, r, f, pos=None, a=1.): c4 = lambda v: skia.Color4f(v, v, v, a).toColor(); return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [c4(q) for q in f], pos))
def silhuet(a, st=None): h, w = a.shape; return til_skia(np.dstack([np.zeros((h, w, 3)), np.clip(a, 0, 1) * 255]))
def saet(c, im, x, y, s=1., rot=0., sx=1., a=1., skygge=None, midte=(.5, .5), forb=None):
    """sætter et udklip med midten i (x,y). skygge = (dx, dy, mørke): en rasteret skygge på papiret"""
    c.save(); c.translate(float(x), float(y)); c.rotate(float(rot)); c.scale(float(s * sx), float(s)); w, h = im.width(), im.height(); p = skia.Paint(AntiAlias=True, Alphaf=float(np.clip(a, 0, 1))); sm = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    if skygge: q = skia.Paint(AntiAlias=True, Alphaf=float(skygge[2])); q.setColorFilter(skia.ColorFilters.Blend(0xFF000000, skia.BlendMode.kSrcIn)); c.drawImage(im, -w * midte[0] + skygge[0] / s, -h * midte[1] + skygge[1] / s, sm, q)
    c.drawImage(im, -w * midte[0], -h * midte[1], sm, p); c.restore()
def ru_kant(x0, y0, x1, y1, seed=1, r=5., n=70, sider='thbv'):
    """et rektangel med revet kant (punkter hele vejen rundt)"""
    q = np.random.default_rng(seed); f = lambda m, k: np.interp(np.arange(m), np.linspace(0, m, 14), q.normal(0, r * .9, 14)) * k + q.normal(0, r * .55, m) * k; m = max(12, int(n * (y1 - y0) / (x1 - x0))); T_ = [(x, y0 + d) for x, d in zip(np.linspace(x0, x1, n), f(n, 't' in sider))]; H_ = [(x1 + d, y) for y, d in zip(np.linspace(y0, y1, m), f(m, 'h' in sider))]; B_ = [(x, y1 + d) for x, d in zip(np.linspace(x1, x0, n), f(n, 'b' in sider))]; V_ = [(x0 + d, y) for y, d in zip(np.linspace(y1, y0, m), f(m, 'v' in sider))]; return T_ + H_ + B_ + V_
def hjoerne(c, x, y, sx, st=92, seed=1):
    """gammel tape i hjørnet: snavset, halvt gennemsigtig"""
    r = np.random.default_rng(seed); c.save(); c.translate(x, y); c.scale(sx, 1); p = sti([(-14, -12), (st, -10), (st * .55, st * .32), (st * .1, st * .72), (-14, st * .95)]); c.drawPath(p, G(1., .78)); c.clipPath(p, True)
    for _ in range(230): c.drawCircle(float(r.uniform(-14, st)), float(r.uniform(-12, st)), float(r.uniform(.8, 2.8)), G(.0, .8))
    c.restore()
    for _ in range(4): a, l = r.uniform(-.6, 1.6), r.uniform(26, 70); x1, y1 = x + sx * r.uniform(-10, 60), y + r.uniform(-34, 30); c.drawLine(x1, y1, x1 + sx * l * np.cos(a), y1 - l * np.sin(a), G(.05, .55, 1.6))
@functools.lru_cache(8)
def vaeg(seed=1, lys=1., x0=.75, y0=.45):
    """studiets skumvæg i dybden: en flade af slørede prikker, lysest i den ene side"""
    h, w = H // 2, W // 2; A = np.zeros((h, w), f32); r = np.random.default_rng(seed); st = 43
    for j in range(-1, h // st + 2):
        for i in range(-1, w // st + 2): cv2.ellipse(A, (int(i * st + (j % 2) * 5 + r.normal(0, 1.5)), int(j * st + r.normal(0, 1.5))), (12, 13), 0, 0, 360, float(np.clip(r.normal(.72, .16), .3, 1.1)), -1, cv2.LINE_AA)
    A = cv2.GaussianBlur(A, (0, 0), 4.6); y, x = np.mgrid[0:h, 0:w].astype(f32); l = np.exp(-(((x / w - x0) / .62) ** 2 + ((y / h - y0) / .40) ** 2)); A = .07 + A * (.10 + .95 * l) * lys + .06 * l; q = cv2.resize(np.clip(A, 0, 1), (W, H), interpolation=cv2.INTER_CUBIC) * 255; return til_skia(np.dstack([q, q, q, np.full_like(q, 255)]))
def blok(K, tegn, y0=470, y1=1262, x0=34, x1=1046, seed=1, skygge=True):
    """et kopieret billede med revne kanter, klistret midt på papiret. tegn(c) tegner det i gråt"""
    c = K.c; p = sti(ru_kant(x0, y0, x1, y1, seed)); p2 = sti(ru_kant(x0 + 13, y0 + 16, x1 + 13, y1 + 16, seed + 5, 7)); skygge and c.drawPath(p2, G(.42)); c.save(); c.clipPath(p, True); c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), G(.1)); tegn(c); c.restore(); hjoerne(c, x0, y0, 1, seed=seed); hjoerne(c, x1, y0, -1, seed=seed + 1)
def fuld(K, tegn, y0=186, seed=2):
    """billedet fylder hele siden under en revet papirstrimmel"""
    c = K.c; q = ru_kant(-20, y0, W + 20, H + 40, seed, 7, 110, 't'); p = sti(q); c.save(); c.clipPath(p, True); c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), G(.1)); tegn(c); c.restore(); n = 110; kant = q[:n]; c.drawPath(sti(kant, False), G(1., 1, 13)); r = np.random.default_rng(seed + 3); c.drawPath(sti([(x, y - 9 + r.normal(0, 2.4)) for x, y in kant], False), G(.0, 1, 3.4)); hjoerne(c, 0, y0 + 16, 1, 120, seed); hjoerne(c, W - 16, y0 + 16, -1, 120, seed + 1)
def fotolag(c, g, x, y, b, a=1., rot=0.):
    """et gråt numpy-billede (0-1) lagt ind med midten i (x,y) og bredden b"""
    im = g if isinstance(g, skia.Image) else til_skia(np.dstack([g * 255] * 3 + [np.full(g.shape, 255.)])); saet(c, im, x, y, b / im.width(), rot, a=a)
# ---------- laps med ord ----------
@functools.lru_cache(20)
def _tf(n): return skia.Typeface.MakeFromFile(TTF + n + '.ttf')
def skrift(st, n='anton'): f = skia.Font(_tf(n), st); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f
STILE = {'hvid': (HVID, SORT), 'sort': (SORT, HVID), 'gul': (GUL, SORT), 'blot': (None, SORT), 'blot_hvid': (None, HVID)}
CAP = 0.859      # Antons store bogstaver i forhold til skriftstørrelsen
def ordbredde(o, h, n='anton'): return skrift(h / CAP, n).measureText(o)
@functools.lru_cache(600)
def _lap(o, h, stil, seed, font):
    F = skrift(h / CAP, font); b = F.measureText(o); px, py = h * .20, h * .17; BW, BH = int(b + 2 * px + 40), int(h + 2 * py + 40); S = skia.Surface(BW, BH); c = S.getCanvas(); c.clear(0); r = np.random.default_rng(seed); f, t = STILE[stil]; j = lambda: float(r.uniform(-h * .035, h * .035)); q = sti([(20 + j(), 20 + j()), (BW - 20 + j(), 20 + j()), (BW - 20 + j(), BH - 20 + j()), (20 + j(), BH - 20 + j())])
    if f is not None: c.drawPath(q, P((0, 0, 0), .55, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2.6))) if False else None; c.save(); c.translate(4.5, 6); c.drawPath(q, P((0, 0, 0), .62, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2.2))); c.restore(); c.drawPath(q, P(f))
    c.drawString(o, 20 + px, 20 + py + h, F, P(t)); a = S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(f32); m = cv2.GaussianBlur(np.random.default_rng(seed + 1).normal(0, 1, (BH, BW)).astype(f32), (0, 0), .8); a[..., :3] *= (1 + .045 * m)[..., None]; a[..., :3] = np.minimum(a[..., :3], a[..., 3:]); return skia.Image.fromarray(np.ascontiguousarray(np.clip(a, 0, 255).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), b + 2 * px, h + 2 * py
def lap(c, o, x, y, h, stil, k=1., rot=0., seed=1, font='anton', s=1.):
    """én lap med midten i (x,y). k 0-1 = hvor langt den er kommet: sløret og halvt gennemsigtig, så skarp"""
    if k <= 0: return
    im, b, hh = _lap(o, h, stil, seed, font); p = skia.Paint(AntiAlias=True, Alphaf=float(min(1, .30 + .7 * k)))
    if k < 1: p.setImageFilter(skia.ImageFilters.Blur(11 * (1 - k) + .01, 5 * (1 - k) + .01))
    c.save(); c.translate(x + 10 * (1 - k), y - 5 * (1 - k)); c.rotate(rot); c.scale(s * (1 + .05 * (1 - k)), s * (1 + .05 * (1 - k))); c.drawImage(im, -im.width() / 2, -im.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p); c.restore()
KLIP = (('anton', 1., 'sort'), ('archivo-900', .86, 'hvid'), ('anton', 1.04, 'gul'), ('playfair-italic', 1.02, 'blot'), ('archivo-900', .80, 'gul'), ('anton', .92, 'hvid'), ('courier-prime-700', 1.0, 'sort'))
def raekke(c, ord_, t, y, h=92, x=520, luft=.20, til=None, seed=1):
    """en linje ord. ord_ = [(tekst, tid, stil)], stil = hvid, sort, gul, blot, blot_hvid eller klip (løsesumsbogstaver, hvert sin lap)"""
    if til is not None and t >= til: return
    B = []; r = np.random.default_rng(seed)
    for o, t0, st in ord_: B.append(sum(ordbredde(q, h * .92) + h * .30 for q in o) if st.startswith('klip') else ordbredde(o, h) + h * .40)
    s = min(1., 960 / (sum(B) + luft * h * (len(B) - 1))); X = x - (sum(B) + luft * h * (len(B) - 1)) * s / 2
    for i, ((o, t0, st), b) in enumerate(zip(ord_, B)):
        k = np.clip((t - t0 + .034) / .115, 0, 1); rot = float(r.uniform(-1.7, 1.7)); dy = float(r.uniform(-4, 4))
        if st.startswith('klip'):
            q0 = X
            for j, q in enumerate(o):
                fo, sk, s2 = KLIP[(j * 3 + seed + (2 if st == 'klip2' else 0)) % len(KLIP)]; s2 = 'blot_hvid' if s2 == 'blot' and st == 'klip2' else s2; bb = (ordbredde(q, h * .92) + h * .30) * s; kk = np.clip((t - t0 + .034 - .018 * j) / .10, 0, 1); lap(c, q, q0 + bb / 2, y + float(r.uniform(-9, 9)), int(h * .92 * sk), s2, kk, float(r.uniform(-6, 6)), seed * 31 + j, fo, s); q0 += bb
        else: lap(c, o, X + b * s / 2, y + dy, int(h), st, k, rot, seed * 17 + i, 'anton', s)
        X += (b + luft * h) * s
def tusch(c, p, k=1., st=9., f=SORT, seed=1, ryst=1.6, n=0):
    """en tuschstreg, der bliver tegnet. p = punkter, k = hvor langt. Bølger lidt hver gang siden bliver kopieret igen"""
    p = np.asarray(p, float); 
    if k <= 0: return
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; m = max(3, int(d[-1] / 9)); s = np.linspace(0, d[-1] * min(1, k), m); q = np.stack([np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])], 1); r = np.random.default_rng(seed + 100 * (n // 4 % 3)); q += np.stack([np.interp(np.arange(m), np.linspace(0, m, m // 5 + 2), r.normal(0, ryst, m // 5 + 2)) for _ in range(2)], 1); c.drawPath(sti(q, False), P(f, 1, st))
def cirkel(x, y, rx, ry, a0=-100, om=390, n=60): a = np.radians(np.linspace(a0, a0 + om, n)); f = 1 + .05 * np.linspace(-1, 1, n); return np.stack([x + rx * f * np.cos(a), y + ry * f * np.sin(a)], 1)
def pil(x0, y0, x1, y1, bue=60, l=44):
    u = np.linspace(0, 1, 30); d = np.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / d, (x1 - x0) / d; p = np.stack([x0 + (x1 - x0) * u + nx * bue * np.sin(np.pi * u), y0 + (y1 - y0) * u + ny * bue * np.sin(np.pi * u)], 1); a = np.arctan2(*(p[-1] - p[-4])[::-1]); h = lambda s: p[-1] + l * np.array([np.cos(a + s), np.sin(a + s)]); return p, np.array([h(2.55), p[-1], h(-2.55)])
def tape(c, tekst, y0, y1, k=1., h=94, stil='gul', fart=0., x0=-60, x1=1140):
    """et langt bånd med gentaget tekst, trukket hen over siden"""
    if k <= 0: return
    a = np.degrees(np.arctan2(y1 - y0, x1 - x0)); L = np.hypot(x1 - x0, y1 - y0); F = skrift(h * .62 / CAP); f, tf = STILE[stil]; b = F.measureText(tekst); per = b + 150; c.save(); c.translate(x0, y0); c.rotate(float(a)); c.save(); c.translate(4, 9); c.drawRect(skia.Rect.MakeXYWH(0, -h / 2, L * k, h), P((0, 0, 0), .5, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3))); c.restore(); c.clipRect(skia.Rect.MakeXYWH(0, -h / 2, L * k, h)); c.drawRect(skia.Rect.MakeXYWH(0, -h / 2, L, h), P(f)); [c.drawRect(skia.Rect.MakeXYWH(0, q, L, 5), P(tf)) for q in (-h / 2 + 5, h / 2 - 10)]
    for i in range(-2, int(L / per) + 2):
        x = i * per + (fart % per); c.drawString(tekst, x, h * .31, F, P(tf))
        for j in range(3): c.drawPath(sti([(x + b + 34 + j * 28, h * .31), (x + b + 48 + j * 28, h * .31), (x + b + 66 + j * 28, -h * .31), (x + b + 52 + j * 28, -h * .31)]), P(tf))
    c.restore()
# ---------- overgange (to færdige billeder, k 0-1) ----------
def scan(A, B, k): y = -140 + (H + 280) * k; m = ss(-22, 22, y - np.arange(H, dtype=f32))[:, None, None]; return lampe(B * m + A * (1 - m), y, 1.)
def glid(A, B, k, vej=1, seed=3):
    """en ny side bliver skubbet ind over den gamle, med revet kant"""
    k = ud(k); x = np.interp(np.arange(H), np.linspace(0, H, 40), np.random.default_rng(seed).normal(0, 11, 40)) + (1 - k) * (W + 40) - 20; X = np.arange(W, dtype=f32)[None] if vej > 0 else np.arange(W, dtype=f32)[None, ::-1]; m = ss(-1.5, 1.5, X - x[:, None]).astype(f32)[..., None]; hv = (ss(-1.5, 1.5, X - x[:, None] + 15) - m[..., 0])[..., None]; s = (ss(-60, 0, X - x[:, None]))[..., None]; d = int((1 - k) * W) * vej; C = np.roll(B, d, 1); return (A * (1 - .45 * s * (k < 1)) * (1 - m) + C * m) * (1 - hv) + hv * .9
def riv(A, B, k, x=560, seed=4):
    """siden bliver revet over på midten, og den nye ligger nedenunder"""
    k = float(np.clip(k, 0, 1)) ** 1.6; z = x + np.interp(np.arange(H), np.linspace(0, H, 46), np.random.default_rng(seed).normal(0, 30, 46)); X = np.arange(W, dtype=f32)[None]; d = 720 * k; ud_ = B.copy(); Y = np.mgrid[0:H, 0:W][0].astype(f32)
    for vej in (-1, 1):
        a = vej * k * .22; M = np.float32([[np.cos(a), np.sin(a), vej * d + (1 - np.cos(a)) * W / 2 - np.sin(a) * H], [-np.sin(a), np.cos(a), np.sin(a) * W / 2 + (1 - np.cos(a)) * H]]); m = ss(-1.5, 1.5, vej * (X - z[:, None])).astype(f32); hv = ss(-1.5, 1.5, vej * (X - z[:, None]) + 14).astype(f32); q = A * m[..., None] + .93 * (hv - m)[..., None]; q = cv2.warpAffine(np.dstack([q, hv]), M, (W, H)); s = cv2.GaussianBlur(cv2.resize(q[..., 3], (W // 4, H // 4)), (0, 0), 6); ud_ = ud_ * (1 - .5 * np.roll(cv2.resize(s, (W, H)), 12, 0)[..., None]); ud_ = ud_ * (1 - q[..., 3:]) + q[..., :3]
    return ud_
def ryst(O, dx, dy, rot=0., s=1.): M = cv2.getRotationMatrix2D((W / 2, H / 2), rot, s); M[:, 2] += (dx, dy); return cv2.warpAffine(O, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
def ud8(O): return (np.clip(O, 0, 1) * 255 + .5).astype(np.uint8)

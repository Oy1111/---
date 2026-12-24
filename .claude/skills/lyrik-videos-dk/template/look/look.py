"""FLADE UDSEENDER (brugeren 2026-12-24: "du laver bare 3D hele tiden ... lav forskellige nye ideer og stile ligesom de her").
Otte maader at faa et foto, et filmklip eller et ord til at fylde hele skaermen, uden 3D. Alt er rene funktioner af t.
Billeder er RGB i 0-1 (float32) i 1080 x 1920, medmindre andet staar. Ting og logoer hentes i ../ting/ (maerker, skilte, seddel ...).

Vejledningen staar i README.md, og eksemplet i eksempel/otte.py. Navnene er dem, brugeren kan sige:

  1 Blaekfilm     rotoskop, trykt, kontur, kog              rigtig film eller et foto som levende blaektegning
  2 Doerspion     gennem, glasring, bankering               et foto set gennem et hul i en sort flade
  3 Kaempeprikker moerke, prikker                           fotoet er kun prikker, som pulserer og skifter motiv
  4 En farve      taeller, boble, fartstriber, straaler     flad plakat i tingens egen farve
  5 Afgangstavle  tavlelinje, klapbrik                      bogstaver, der klapper om og lander paa ordet
  6 Telenovela    Klip, udsnit, spring, undertekst, farvefilm   rigtig film med zoom og gule undertekster
  7 Fotokopi      kopi, kopilys, neonstreg, tape            grov fotokopi paa hvidt og neonpapir
  8 Kontaktark    filmstribe, fedtstift, firkantom, rundtom fotografens ark, hvor en fedtstift vaelger
  til dem alle    ind_, saet, over, bland, farve, tegn, papir, korn, ordrad, delsti, ryk

  python3 look.py ark.jpg     tegner de otte med det, der ligger i skillet (bilen fra ../ting/maerker/foto/)
"""
import sys, os, math, functools, numpy as np, cv2, skia
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', 'ting'))
from faelles import *

F32 = np.float32
@functools.lru_cache(4)
def _xy(w=W, h=H): return tuple(np.meshgrid(np.arange(w, dtype=F32), np.arange(h, dtype=F32)))
def graa(a): return a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114
def slør(a, s): return cv2.GaussianBlur(a, (0, 0), s)
def bland(a, b, m): m = m[..., None] if m.ndim == 2 else m; return a * (1 - m) + b * m
def farve(f, w=W, h=H): return np.broadcast_to(rgb(f), (h, w, 3)).astype(F32).copy()
def ind_(f, maks=None):
    """billedfil -> RGB(A) float 0-1"""
    a = cv2.imread(f, cv2.IMREAD_UNCHANGED); assert a is not None, 'kan ikke laese ' + f
    if a.ndim == 2: a = cv2.cvtColor(a, cv2.COLOR_GRAY2BGR)
    if maks and max(a.shape[:2]) > maks: k = maks / max(a.shape[:2]); a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    a = a.astype(F32) / 255; return a[..., [2, 1, 0, 3]] if a.shape[2] == 4 else a[..., ::-1].copy()
def saet(a, x, y, s, fx=.5, fy=.5, rot=0., w=W, h=H, kant=0.):
    """laegger billedet a (RGB eller RGBA) paa et tomt laerred: punktet (fx, fy) i a havner i (x, y), skala s. Giver RGBA (ikke ganget)"""
    if a.shape[2] == 3: a = np.dstack([a, np.ones(a.shape[:2], F32)])
    ih, iw = a.shape[:2]; r = math.radians(rot); co, si = math.cos(r) * s, math.sin(r) * s; px, py = fx * iw, fy * ih
    M = np.array([[co, -si, x - co * px + si * py], [si, co, y - si * px - co * py]], F32); k = max(0., math.log2(max(1e-3, 1 / s)))
    b = slør(a, .42 * 2 ** k) if k > .25 else a
    p = b.copy(); p[..., :3] *= b[..., 3:]; q = cv2.warpAffine(p, M, (w, h), flags=cv2.INTER_CUBIC if s > 1.05 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); q[..., 3] = np.clip(q[..., 3], 0, 1); q[..., :3] = np.clip(q[..., :3] / np.maximum(q[..., 3:], 1e-3), 0, 1); return q
def ryk(a, dx, dy):
    """ryster hele billedet (dx, dy pixels) uden sorte kanter"""
    return a if abs(dx) + abs(dy) < .3 else cv2.warpAffine(a, np.array([[1, 0, dx], [0, 1, dy]], F32), (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def over(bund, q, a=1.): return bland(bund, q[..., :3], q[..., 3] * a)
def tegn(a, f, a_=1.):
    """tegner f(c) i skia oven paa RGB-billedet a. Giver et nyt RGB-billede"""
    h, w = a.shape[:2]; b = np.dstack([np.clip(a * 255 + .5, 0, 255).astype(np.uint8), np.full((h, w), 255, np.uint8)]); b = np.ascontiguousarray(b); S = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), b, w * 4); f(S.getCanvas()); del S
    return b[..., :3].astype(F32) / 255
def maske_af(f, w=W, h=H):
    """f(c) tegner i sort -> maske 0-1"""
    b = np.zeros((h, w, 4), np.uint8); S = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), b, w * 4); f(S.getCanvas()); del S; return b[..., 3].astype(F32) / 255

# ---------- papir, korn og tekst ----------
@functools.lru_cache(8)
def _papir(f, seed, st, w, h): n = stoej(w, h, seed, 260, 3) * .55 + stoej(w, h, seed + 1, 3, 2) * .45; n = (n - n.mean()) / (n.std() + 1e-6); return np.clip(farve(f, w, h) * (1 + st * n[..., None]), 0, 1).astype(F32)
def papir(f='#f1ead9', seed=1, styrke=.022, w=W, h=H): return _papir(f, seed, styrke, w, h).copy()
@functools.lru_cache(8)
def _kornfelt(i): g = R_(900 + i).normal(0, 1, (H, W)).astype(F32); return g * .6 + slør(g, .9) * 1.1
def korn(a, t, s=.03, fps=12): return np.clip(a + _kornfelt(int(t * fps + 1e-4) % 6)[:a.shape[0], :a.shape[1], None] * s, 0, 1)
def ordrad(c, O, t, y, n, st, f, svag=.16, maks=960, x=W / 2, pop=.12, just='m', rot=0., sp=1., kant=None, kb=10, sket=0.):
    """en raekke ord: O = [(ord, tid), ...]. Det kommende ord staar svagt og er helt fremme praecis paa tiden. Giver skriftstoerrelsen"""
    st = pas(' '.join(o for o, _ in O), n, maks, st); m = bredde(' ', n, st) * sp; B = [bredde(o, n, st) for o, _ in O]; tot = sum(B) + m * (len(O) - 1); x0 = x - (tot / 2 if just == 'm' else tot if just == 'h' else 0)
    for (o, t0), b in zip(O, B):
        k = 1 + pop * (1 - ud((t - t0) / .12)) if t >= t0 else 1.; a = 1. if t >= t0 - 1e-3 else svag
        if a > .004:
            c.save(); c.translate(x0 + b / 2, y - st * .36); c.rotate(rot); c.skew(sket, 0); c.scale(k, k)
            if kant and a > .5: tekst(c, o, 0, st * .36, n, st, P(kant, 1, streg=kb))
            tekst(c, o, 0, st * .36, n, st, P(f, a)); c.restore()
        x0 += b + m
    return st
def delsti(p, k):
    """de foerste k (0-1) af en sti, saa den kan tegnes frem"""
    if k >= 1: return p
    m = skia.PathMeasure(p, False); q = skia.Path(); m.getSegment(0, m.getLength() * max(0., k), q, True); return q

# ---------- 1. streg: film og fotos som levende blaektegning ----------
def kontur(g, s=1.5, tau=.985, tykk=1., L=6, foelsom=.012):
    """sammenhaengende blaeklinjer af et graat billede (0-1). s = stregens bredde. Giver maske 0-1"""
    gx, gy = cv2.Sobel(slør(g, .8), cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(slør(g, .8), cv2.CV_32F, 0, 1, ksize=3); E, F, G = slør(gx * gx, 3.2), slør(gx * gy, 3.2), slør(gy * gy, 3.2)
    th = .5 * np.arctan2(2 * F, E - G); tx, ty = -np.sin(th), np.cos(th); d = slør(g, s) - tau * slør(g, s * 1.65); h, w = g.shape; X, Y = _xy(w, h); ac = d.copy()
    for sg in (1., -1.):
        x, y, ux, uy = X.copy(), Y.copy(), tx * sg, ty * sg
        for i in range(L):
            x += ux * 1.3; y += uy * 1.3; vx, vy = cv2.remap(tx, x, y, cv2.INTER_LINEAR), cv2.remap(ty, x, y, cv2.INTER_LINEAR); q = np.sign(vx * ux + vy * uy); q[q == 0] = 1; ux, uy = vx * q, vy * q; ac += cv2.remap(d, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    d = ac / (2 * L + 1); lo = (1 - tau) * slør(g, 6); return np.clip((lo * .5 + .003 * tykk - foelsom - (d - lo * .5)) * 160 + .5, 0, 1)
@functools.lru_cache(16)
def _kog(i, w, h, a): return tuple((slør(R_(70 + i * 2 + j).normal(0, 1, (h // 8, w // 8)).astype(F32), 5) * 11 * a) for j in (0, 1))
def kog(m, i, a=2.):
    """stregen lever: samme tegning, lidt forskudt for hvert nyt billede"""
    h, w = m.shape[:2]; X, Y = _xy(w, h); dx, dy = (cv2.resize(q, (w, h), interpolation=cv2.INTER_LINEAR) for q in _kog(i % 5, w, h, a)); return cv2.remap(m, X + dx, Y + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def rotoskop(q, i=0, sort=.17, skrav=.34, s=1.7, lys=1.7, uro=1.8):
    """q = RGBA (personen klippet fri og lagt paa plads med saet). Giver (blaek, form): to masker 0-1, som farves med trykt().
    i = tegningens nummer (skift 12 gange i sekundet). sort = hvor moerkt et sted skal vaere for at blive helt sort. skrav = graensen for skravering"""
    g = np.clip(graa(q) * lys, 0, 1); al = q[..., 3]; u = cv2.bilateralFilter((g * 255).astype(np.uint8), 7, 34, 7).astype(F32) / 255; u = u * al + (1 - al)
    st = kontur(u, s); m = slør(u, 2.4); X, Y = _xy(q.shape[1], q.shape[0]); sk = np.clip(1.2 - np.abs(((X + Y * .92) % 13) - 6.5) / 1.5, 0, 1) * np.clip((skrav - m) * 22, 0, 1); so = np.clip((sort - m) * 34 + .5, 0, 1)
    kant = np.clip(1.6 - np.abs(slør(al, 1.6) - .5) * 5, 0, 1); b = np.maximum.reduce([st * np.clip(al * 1.4 - .1, 0, 1), sk * .92 * al, so * al, kant]); return kog(b, i, uro), kog(al, i, uro)
def trykt(bund, b, form, blaek='#17151a', hud='#fbf7ec'):
    """farver tegningen: formen i én flad farve, stregerne i en anden"""
    a = bland(bund, rgb(hud), form) if hud else bund; return bland(a, rgb(blaek), b)

# ---------- 2. prikker: kaempe raster, der skifter motiv prik for prik ----------
def moerke(q, gamma=1., lys=1., kontrast=1.25, bund=0.):
    """foto (RGBA) -> hvor moerkt hvert sted er (0-1), med god kontrast i ansigtet. Uden for personen: bund"""
    al = q[..., 3] if q.shape[2] == 4 else np.ones(q.shape[:2], F32); g = np.clip(graa(q) * lys, 0, 1); g = cv2.createCLAHE(2.4, (6, 8)).apply((g * 255).astype(np.uint8)).astype(F32) / 255
    d = np.clip((1 - g ** gamma - .5) * kontrast + .5, 0, 1); return d * al + bund * (1 - al)
def prikker(c, d, s=40., vinkel=45., f='#111111', maks=.74, k=None, mindst=1.2):
    """rasterprikker med afstanden s. Prikkens areal foelger moerket d (h x w, 0-1). k(X, Y) = ekstra stoerrelse pr. prik, fx en boelge"""
    h, w = d.shape; r = math.radians(vinkel); co, si = math.cos(r), math.sin(r); n = int(math.hypot(w, h) / s / 2) + 2; iy, ix = np.mgrid[-n:n + 1, -n:n + 1] * s; X, Y = w / 2 + ix * co - iy * si, h / 2 + ix * si + iy * co
    ok = (X > -s) & (X < w + s) & (Y > -s) & (Y < h + s); X, Y = X[ok], Y[ok]; b = slør(d, s * .30); D = b[np.clip(Y, 0, h - 1).astype(int), np.clip(X, 0, w - 1).astype(int)]; R = s * maks * np.sqrt(np.clip(D, 0, 1))
    if k is not None: R = R * np.clip(k(X, Y), 0, 3)
    p = P(f)
    for x, y, q in zip(X.tolist(), Y.tolist(), R.tolist()):
        if q > mindst: c.drawCircle(x, y, q, p)

# ---------- 3. fotokopi: toner, stoev, striber og lyset, der koerer ----------
@functools.lru_cache(12)
def _toner(seed, w, h): r = R_(300 + seed); a = slør(r.normal(0, 1, (h, w)).astype(F32), 1.15) * 2.6; b = cv2.resize(slør(r.normal(0, 1, (h // 4, w // 4)).astype(F32), 1.3) * 3., (w, h), interpolation=cv2.INTER_CUBIC); st = cv2.GaussianBlur(r.normal(0, 1, (1, w)).astype(F32), (0, 0), 2.) * 3.; return a * .75 + b * .45, st
def kopi(q, graense=.50, gain=7., korn=.13, seed=0, lys=1., skarp=1.5):
    """foto (RGBA) -> toner paa papiret (maske 0-1): haard kontrast, korn og svage striber som fra en gammel kopimaskine"""
    al = q[..., 3] if q.shape[2] == 4 else np.ones(q.shape[:2], F32); g = np.clip(graa(q) * lys, 0, 1); g = cv2.createCLAHE(2.6, (6, 8)).apply((g * 255).astype(np.uint8)).astype(F32) / 255; h, w = g.shape
    g = g + skarp * (g - slør(g, 7)) + .7 * (g - slør(g, 1.6)); n, st = _toner(seed, w, h); m = np.clip((graense - g - n * korn - st * .02) * gain + .5, 0, 1); m = m * np.clip(al * 1.3 - .15, 0, 1)
    stoev = (n > 3.55) & (al < .5); return np.maximum(m, stoev * .55)
def kopilys(a, y, styrke=1., f=(.80, 1., .93), br=70.):
    """kopimaskinens lys, der koerer ned over glasset"""
    Y = _xy(a.shape[1], a.shape[0])[1]; k = np.exp(-((Y - y) / br) ** 2) + .35 * np.exp(-((Y - y) / (br * 3.4)) ** 2); return np.clip(a + k[..., None] * np.array(f, F32) * styrke, 0, 1)
def tape(c, x, y, b, h, rot=0., f='#e9dfae', a=.62, seed=1):
    """et stykke tape med revet ende"""
    r = R_(seed); c.save(); c.translate(x, y); c.rotate(rot); L = [(-b / 2 + r.uniform(-4, 4), -h / 2 + i * h / 7) for i in range(8)]; R = [(b / 2 + r.uniform(-4, 4), h / 2 - i * h / 7) for i in range(8)]; p = sti(*(L + R)); c.drawPath(p, P((0, 0, 0), .16, slor=5)); c.drawPath(p, P(f, a)); c.drawRect(rekt(-b / 2, -h * .16, b, 3), P((1, 1, 1), .20)); c.restore()
def neonstreg(c, x0, y0, x1, y1, h, k, f='#f7f02c', a=1., seed=0, bm=skia.BlendMode.kMultiply):
    """neonmaerkat, der bliver trukket hen over papiret: et bredt strøg med skraa ender (k = 0-1)"""
    if k <= 0: return
    r = R_(seed + 40); v = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0) * min(1., k); n = 26; o = [(L * i / n, -h / 2 + r.uniform(-.03, .03) * h) for i in range(n + 1)]; u = [(L * i / n - h * .22, h / 2 + r.uniform(-.03, .03) * h) for i in range(n, -1, -1)]
    c.save(); c.translate(x0, y0); c.rotate(math.degrees(v)); c.drawPath(sti(*(o + u)), P(f, a, bm=bm)); c.drawPath(sti(*[(q[0], q[1] + h * .10) for q in o] + [(q[0], q[1] - h * .10) for q in u]), P(f, a * .35, bm=bm)); c.restore()

# ---------- 4. hul: et foto set gennem et hul i en sort flade ----------
def gennem(a, b, x, y, r, form='rund', bloed=1.2):
    """viser billedet b inde i et hul i billedet a. form = 'rund' (doerspion, kikkert) eller 'noegle' (noeglehul)"""
    X, Y = _xy(a.shape[1], a.shape[0]); d = r - np.hypot(X - x, Y - y)
    if form == 'noegle': k = np.clip((Y - y) / (2.3 * r), 0, 1); d = np.maximum(np.minimum(np.minimum(r * (.42 + .42 * k) - np.abs(X - x), Y - y), y + 2.3 * r - Y), d)
    return bland(a, b, np.clip(d / bloed + .5, 0, 1))
def glasring(c, x, y, r, f='#c9a24a', m='#6d5420', t=.10):
    """den flade messingring om en doerspion: to toner og et blankt punkt"""
    c.drawCircle(x, y, r * (1 + t), P(f, streg=r * t * 2, rund=False)); c.drawCircle(x, y, r * (1 + t * .10), P(m, streg=r * t * .5, rund=False)); c.drawArc(skia.Rect.MakeLTRB(x - r * (1 + t * 1.35), y - r * (1 + t * 1.35), x + r * (1 + t * 1.35), y + r * (1 + t * 1.35)), 200, 62, False, P('#fff3cf', .9, streg=r * t * .26))
def bankering(c, x, y, r, dt, f='#ffffff', n=3, varer=.42, tyk=9.):
    """ringe, der gaar ud, naar der bliver banket (dt = tid siden slaget)"""
    for i in range(n):
        k = (dt - i * .055) / varer
        if 0 < k < 1: c.drawCircle(x, y, r * (1.08 + .75 * ud(k) + .16 * i), P(f, (1 - k) ** 1.4, streg=tyk * (1 - k) + 1.5))

# ---------- 5. afgangstavle: bogstaver, der klapper om ----------
ABC = ' ABCDEFGHIJKLMNOPQRSTUVWXYZÆØÅ0123456789:'
def _brik(c, z, w, h, n, st, plade, f, op):
    """en halv brik (op = den oeverste halvdel) med bogstavet z, midt i (0, 0)"""
    c.save(); c.clipRect(rekt(-w / 2, -h / 2 if op else 1.5, w, h / 2 - 1.5)); c.drawPath(rund(-w / 2, -h / 2, w, h, w * .09), P(plade)); z != ' ' and tekst(c, z, 0, st * .36, n, st, P(f)); c.restore()
def klapbrik(c, x, y, w, h, z, t, t0, n='halvsmal', f='#f4f1e6', plade='#1d1e21', skygge=.55, foer=.50, takt=.056, seed=0, fra=' '):
    """én brik i tavlen: klapper gennem tilfaeldige bogstaver fra t0 - foer og lander paa z praecis ved t0"""
    st = h * .80; r = R_(seed * 7 + 3); m = max(1, int(round(foer / takt))); rk = [fra] + [ABC[int(q)] for q in r.integers(1, 30, m - 1)] + [z]; u = (t - (t0 - m * takt)) / takt; i = int(math.floor(u)); k = u - i
    if i < 0: i, k = 0, 0.
    if i >= m: a = b = rk[m]; k = 0.
    else: a, b = rk[i], rk[i + 1]
    c.save(); c.translate(x, y); lys = rgb(plade); _brik(c, b, w, h, n, st, plade, f, True); _brik(c, a if k < 1 else b, w, h, n, st, plade, f, False)
    if 0 < k < .5: q = 1 - k * 2; c.save(); c.scale(1, max(.02, q)); _brik(c, a, w, h, n, st, tuple(np.clip(lys * (1 + .5 * (1 - q)), 0, 1)), f, True); c.restore()
    elif k <= 0: _brik(c, a, w, h, n, st, plade, f, True)
    elif k >= .5: q = k * 2 - 1; c.save(); c.scale(1, max(.02, q)); _brik(c, b, w, h, n, st, tuple(np.clip(lys * (.55 + .45 * q), 0, 1)), f, False); c.restore()
    c.drawRect(rekt(-w / 2, -1.5, w, 3), P((0, 0, 0), .9)); [c.drawRect(rekt(s * (w / 2 - w * .035) - w * .03, -h * .055, w * .06, h * .11), P((.03, .03, .035))) for s in (-1, 1)]; c.restore()
def tavlelinje(c, s, x, y, w, h, t, t0, felter=8, luft=6., forskyd=.022, seed=0, **k):
    """en linje i tavlen. Bogstaverne lander fra venstre mod hoejre, og det foerste staar praecis paa t0"""
    s = s.ljust(felter)[:felter]
    for i, z in enumerate(s): klapbrik(c, x + w / 2 + i * (w + luft), y, w, h, z, t, t0 + i * forskyd, seed=seed * 31 + i, **k)

# ---------- 6. film: rigtige filmklip med gule undertekster og dramatisk zoom ----------
class Klip:
    """filmbilleder i en mappe (00000.jpg ...), saa film(t) giver det rigtige billede"""
    def __init__(s, mappe, fps=24., spring=0): s.m, s.fps, s.s = mappe, fps, spring; s.n = len([q for q in os.listdir(mappe) if q[:1].isdigit() and q.endswith('.jpg')])
    @functools.lru_cache(6)
    def nr(s, i): return ind_(os.path.join(s.m, '%05d.jpg' % max(0, min(s.n - 1, i))))
    def __call__(s, t): return s.nr(int(s.s + t * s.fps + 1e-4))
def udsnit(a, x, y, z=1., w=W, h=H):
    """fylder skaermen med filmbilledet: punktet (x, y) (andele) i midten, z = 1 fylder lige netop hoejden. Holder sig inden for billedet"""
    ih, iw = a.shape[:2]; s = max(h / ih, w / iw) * z; cx, cy = np.clip(x * iw, w / 2 / s, iw - w / 2 / s), np.clip(y * ih, h / 2 / s, ih - h / 2 / s); M = np.array([[s, 0, w / 2 - cx * s], [0, s, h / 2 - cy * s]], F32); return np.clip(cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), 0, 1)
def spring(t, slag, k=.30, varer=.16):
    """dramatisk zoom: et ryk ind paa hvert slag. Giver zoom (1 + k for hvert slag)"""
    return 1 + sum(k * ud((t - q) / varer) for q in slag)
def undertekst(c, linjer, y, st=74, f='#ffe11a', kb=12, sket=-.16, n='let'):
    """gule undertekster som i en telenovela: skraa, med sort kant"""
    for i, s in enumerate(linjer): q = pas(s, n, 930, st); c.save(); c.translate(W / 2, y + i * st * 1.16); c.skew(sket, 0); tekst(c, s, 0, 0, n, q, P('#0a0a0a', 1, streg=kb)); tekst(c, s, 0, 0, n, q, P(f)); c.restore()
def farvefilm(a, styrke=1.):
    """gammel farvefilm: varm roed, dybe skygger, lidt bloedt lys om det lyse"""
    l = graa(a)[..., None]; b = l + (a - l) * (1 + .22 * styrke); b = b * np.array([1.05, .99, .93], F32); b = np.clip(b, 0, 1); b = b * b * (3 - 2 * b) * .45 * styrke + b * (1 - .45 * styrke); g = cv2.resize(slør(cv2.resize(np.clip(b - .62, 0, 1), (W // 4, H // 4), interpolation=cv2.INTER_AREA), 9), (W, H)); return np.clip(b + g * .7 * styrke, 0, 1)

# ---------- 7. kontaktark: fotografens film, en roed fedtstift og en lup ----------
def filmstribe(c, x, y, w, h, n, t0='1', kant=38., navn='KODAK TRI-X 400', logo_=None, hul=18):
    """lodret filmstrimmel paa sort: huller i begge sider og fabrikkens lyse skrift langs kanten"""
    c.drawRect(rekt(x, y, w, h), P('#161514')); a = h / round(h / 58.)
    for s in (0, 1):
        for i in range(int(round(h / a))): c.drawPath(rund(x + (kant * .22 if not s else w - kant * .22 - hul), y + a * (i + .5) - 13, hul, 26, 5), P('#000000'))
def fedtstift(c, p, k, f='#e8291c', b=15., seed=0):
    """voksagtig streg langs en sti. k = hvor langt den er tegnet (0-1)"""
    if k <= 0: return
    q = delsti(p, k); r = R_(seed)
    for i in range(5):
        z = P(f, .62 if i else .95, streg=b * (.92 if not i else .34)); z.setPathEffect(skia.DiscretePathEffect.Make(7 + i, b * (.10 if not i else .17), seed * 9 + i)); c.save(); i and c.translate(r.uniform(-.34, .34) * b, r.uniform(-.34, .34) * b); c.drawPath(q, z); c.restore()
def rundtom(x, y, bx, by, seed=0, omgange=1.12):
    """en haandtegnet ring om noget, som med en fedtstift"""
    r = R_(seed); f0 = r.uniform(-2.6, -2.0); n = 46; o = []
    for i in range(n + 1): v = f0 + omgange * 2 * math.pi * i / n; d = 1 + .05 * math.sin(v * 2 + 1) + .07 * (i / n - .5); o.append((x + bx * d * math.cos(v), y + by * d * math.sin(v)))
    p = skia.Path(); p.moveTo(*o[0]); [p.quadTo(*o[i], (o[i][0] + o[i + 1][0]) / 2, (o[i][1] + o[i + 1][1]) / 2) for i in range(1, n)]; p.lineTo(*o[-1]); return p

def firkantom(x0, y0, x1, y1, seed=0, over=16.):
    """en haandtegnet firkant uden om et billede. Slutter med et lille overlap i hjoernet"""
    r = R_(seed); d = lambda s=5.: r.uniform(-s, s); p = skia.Path(); p.moveTo(x0 + d(), y0 - over); H_ = [((x0 + d(), y0 + (y1 - y0) * k) for k in (.33, .66)), ((x0 + (x1 - x0) * k, y1 + d()) for k in (.33, .66)), ((x1 + d(), y1 - (y1 - y0) * k) for k in (.33, .66)), ((x1 - (x1 - x0) * k, y0 + d()) for k in (.33, .66))]
    for h_, e in zip(H_, ((x0 + d(), y1 + d()), (x1 + d(), y1 + d()), (x1 + d(), y0 + d()), (x0 - over, y0 + d()))): a, b = list(h_); p.cubicTo(*a, *b, *e)
    return p

# ---------- 8. plakat: flade former ----------
def straaler(c, x, y, f, n=18, v0=0., r=2400., andel=.5):
    p = skia.Path()
    for i in range(n): a, b = v0 + 2 * math.pi * i / n, v0 + 2 * math.pi * (i + andel) / n; p.moveTo(x, y); p.lineTo(x + r * math.cos(a), y + r * math.sin(a)); p.lineTo(x + r * math.cos(b), y + r * math.sin(b)); p.close()
    c.drawPath(p, P(f))
def fartstriber(c, t, f='#ffffff', n=26, seed=4, fart=5200., y0=0., y1=H, tyk=(5, 22), a=1.):
    """vandrette striber, der farer forbi"""
    r = R_(seed)
    for i in range(n): L, y, b, q, v = r.uniform(260, 900), r.uniform(y0, y1), r.uniform(*tyk), r.uniform(0, 1), r.uniform(.75, 1.3); x = (q * 2600 + t * fart * v) % 2600 - 900; c.drawPath(rund(x, y, L, b, b / 2), P(f, a))
def taeller(c, n, x, y, r, k=1., f='#ff3b30', skrift_='#ffffff'):
    """den roede taeller paa en app. n = tal eller '99+'"""
    s = str(n); st = r * (1.16 if len(s) < 3 else .98); b = max(2 * r, bredde(s, 'sans', st) + r * .95); c.save(); c.translate(x, y); c.scale(k, k); c.drawPath(rund(-b / 2, -r, b, 2 * r, r), P(f)); tekst(c, s, 0, st * .36, 'sans', st, P(skrift_)); c.restore()
def boble(c, x, y, b, h, r=46., f='#ffffff', hale='v', k=1., rot=0.):
    """flad taleboble som i en chat. (x, y) = det hjoerne, halen sidder i"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k if hale == 'v' else -k, k); p = rund(0, -h, b, h, r); q = skia.Path(); q.moveTo(-30, 6); q.cubicTo(4, 2, 14, -18, 14, -50); q.lineTo(60, -20); q.cubicTo(36, 4, 0, 14, -30, 6); q.close(); c.drawPath(p, P(f)); c.drawPath(q, P(f)); c.restore()

# ---------- proev alt uden andet end det, der ligger i skillet ----------
if __name__ == '__main__':
    import maerker
    ud_ = sys.argv[1] if len(sys.argv) > 1 else 'look.jpg'; FO = os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', 'ting', 'maerker', 'foto') + '/'; q = saet(ind_(FO + 'mercedes.webp', 1000), 540, 1150, 1., .5, .5); u = []
    b, al = rotoskop(q, 3); u.append(tegn(trykt(farve('#e6321f'), b, al), lambda c: ordrad(c, [('STREG', 0.)], 1, 420, 'smal', 400, '#f8f0dd')))
    a = gennem(farve('#0c0b0d'), over(farve('#f3e4c6'), q), 540, 1150, 420); u.append(tegn(a, lambda c: (glasring(c, 540, 1150, 420, '#d9d2c4', '#77706a'), bankering(c, 540, 1150, 420, .16, '#ff7a1c'), ordrad(c, [('HUL', 0.)], 1, 420, 'smal', 400, '#ff7a1c'))))
    u.append(tegn(farve('#ffd21a'), lambda c: (prikker(c, moerke(q), 26, 45, '#141115'), ordrad(c, [('PRIKKER', 0.)], 1, 420, 'smal', 400, '#141115'))))
    u.append(tegn(farve('#25d366'), lambda c: (fartstriber(c, .3), maerker.logo(c, 'whatsapp', 540, 1100, 720, skygge=None), taeller(c, '99+', 850, 800, 100), ordrad(c, [('ÉN', 0.), ('FARVE', 0.)], 1, 420, 'smal', 400, '#ffffff'))))
    u.append(tegn(farve('#0c0c0e'), lambda c: [tavlelinje(c, s, 66, 500 + i * 262, 130, 226, 1.45 - i * .13, 1.2, 7, 6.4, seed=i) for i, s in enumerate(('TAVLE', 'KLAPPER', 'OM', 'NU'))] and None))
    u.append(tegn(korn(farvefilm(over(farve('#203040'), q)), 0, .04), lambda c: undertekst(c, ['Gule undertekster'], 1500, 110)))
    a = bland(papir('#e9e6dc', 5, .012), rgb('#17151a'), kopi(q)); a = kopilys(a, 700); u.append(tegn(a, lambda c: (neonstreg(c, 90, 1560, 990, 1530, 260, 1.), tape(c, 540, 640, 260, 70, -4), ordrad(c, [('KOPI', 0.)], 1, 1650, 'smal', 340, '#141115'))))
    u.append(tegn(farve('#050505'), lambda c: (filmstribe(c, 300, 0, 480, H, 4, kant=70), [c.drawImageRect(fra_np(over(farve('#d9d7d2'), q)), rekt(370, 60 + i * 640, 340, 604), LIN) for i in range(3)], fedtstift(c, firkantom(345, 680, 735, 1326, 2), 1., b=18), fedtstift(c, rundtom(540, 1640, 210, 230, 3), .8, '#ffffff', 14))))
    k = [cv2.resize(np.clip(z[..., ::-1] * 255, 0, 255).astype(np.uint8), (360, 640), interpolation=cv2.INTER_AREA) for z in u]; cv2.imwrite(ud_, np.vstack([np.hstack(k[:4]), np.hstack(k[4:])]), [1, 88]); print('skrevet', ud_)

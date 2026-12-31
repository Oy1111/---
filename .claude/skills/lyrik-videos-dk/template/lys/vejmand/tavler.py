"""Alle skiltene i "Hele Dagen", bygget over de ægte danske tavler: A39 vejarbejde, C41 vognbredde, B13 stop, A75 jernbane, E-tavler, P-skive, D12 rundkørsel, B11 hold tilbage, C11,3 u-vending, A46 stigning, omkørsel, rasteplads, motorvej, D22 gangsti, B16 hovedvej.
Tiden t er videoens tid. Ordtiderne står i film.py og gives med som O."""
import json
from skilt import *
from mand import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', '..', 'ting'))
BEAT = 54.3 / 76
fase = lambda t, n=1.: (t / (BEAT * n)) % 1
hop = lambda k: max(0., min(1.12, 1 - math.exp(-6.5 * k) * math.cos(11 * k))) if k > 0 else 0.
def advarsel(gul=False):
    """trekant med rød kant og lys yderkant"""
    a, b, d = trekant(860), trekant(860, ind_=7), trekant(860, ind_=76, r=30)
    def g(c, t, **k): c.drawPath(a, P(HVID)); c.drawPath(b, P(ROED)); c.drawPath(d, P(GUL if gul else HVID))
    return g
def _T(navn, bund, fig, op=1, **k):
    h = 860 * math.sqrt(3) / 2; return Plade(navn, 860, h, trekant(860, op), bund, fig, **k)
def _F(navn, b, h, farve, fig, r=34, ekstra=None, **k):
    a, i = firkant(b, h, r), firkant(b - 18, h - 18, r - 8)
    def g(c, t, **kk):
        c.drawPath(a, P(HVID)); c.drawPath(i, P(farve))
        if ekstra: ekstra(c, t)
    return Plade(navn, b, h, a, g, fig, **k)
def under(s, b=560, farve=HVID, blaek=SORT, st=96):
    """undertavlen: det er her, skiltet kommenterer linjen"""
    a, i, j = firkant(b, 128, 16), firkant(b - 10, 118, 12), firkant(b - 22, 106, 9)
    def g(c, t, **k): c.drawPath(a, P(farve)); c.drawPath(i, P(blaek)); c.drawPath(j, P(farve)); tekst(c, s, 0, st * .36, st, blaek, bmax=b - 70)
    return Plade('under' + s, b, 128, a, g, None, seed=5, snavs=.30, tyk=6)
# ------------------------------------------------------------ A39: han graver
def bunke(c, x, y, b, h, farve=SORT, sten=0):
    s = skia.Path(); s.moveTo(x - b / 2, y + 6); s.cubicTo(x - b * .34, y - h * .28, x - b * .20, y - h * 1.02, x + b * .02, y - h); s.cubicTo(x + b * .2, y - h * .98, x + b * .32, y - h * .22, x + b / 2, y + 6); s.close(); c.drawPath(s, P(farve)); c.drawPath(s, P(farve, 1, 6))
def jord(c, t, x0, y0, x1, y1, hoej, n=8, per=1., farve=SORT, seed=0):
    """jorden i luften: slippes, når skovlen er oppe (fase .6), og lander på næste slag"""
    f = fase(t, per); k = (f - .60) / .40
    if not 0 < k < 1: return
    r = np.random.default_rng(int(t / (BEAT * per)) + seed)
    for i in range(n): a, b, q = r.normal(0, 15), r.normal(0, 13), min(1, k * r.uniform(.9, 1.15)); c.drawCircle(x0 + (x1 + a * 2.4 - x0) * q + a * (1 - q), y0 + (y1 - y0) * q - hoej * 4 * q * (1 - q) + b, r.uniform(4, 10), P(farve))
def graver(c, t, x=-62, y=262, h=290, bx=128, bb=190, bh=70, per=1., spejl=1, farve=SORT, stop=None):
    """manden med skovlen og bunken. per = slag pr. spadestik"""
    f = 0. if stop is not None and t > stop else fase(t, per); bunke(c, bx, y, bb, bh, farve); mand(c, x, y, h, grav(f), spejl, farve, bag=skovl(farve)); k = h / 100.
    jord(c, t, x + 26 * k, y - 78 * k, bx, y - bh, 34, per=per, farve=farve)
def a39(navn, fig, seed=1, snavs=.34, **k): return _T(navn, advarsel(True), fig, seed=seed, snavs=snavs, **k)
# ------------------------------------------------------------ blå tavler
def hvidfelt(b, h, r=18): 
    q = firkant(b, h, r); return lambda c, t: c.drawPath(q, P(HVID))
def hus(c, x, y, b, f=HVID):
    s = mm._sti((x - b * .62, y - b * .62), (x, y - b * 1.12), (x + b * .62, y - b * .62)); s.close(); c.drawPath(s, P(f)); c.drawPath(s, P(f, 1, 10)); c.drawRect(skia.Rect.MakeLTRB(x - b * .46, y - b * .66, x + b * .46, y), P(f)); c.drawRect(skia.Rect.MakeXYWH(x + b * .24, y - b * 1.12, b * .13, b * .3), P(f))
def bil(c, x, y, b, f=HVID):
    s = skia.Path(); s.addRoundRect(skia.Rect.MakeXYWH(x - b / 2, y - b * .30, b, b * .20), 14, 14); c.drawPath(s, P(f)); q = mm._sti((x - b * .32, y - b * .28), (x - b * .20, y - b * .47), (x + b * .16, y - b * .47), (x + b * .30, y - b * .28)); q.close(); c.drawPath(q, P(f)); c.drawPath(q, P(f, 1, 8)); [(c.drawCircle(x + u * b, y - b * .09, b * .105, P(BLAA)), c.drawCircle(x + u * b, y - b * .09, b * .082, P(f))) for u in (-.27, .27)]
def seng(c, x, y, b, f=SORT):
    c.drawLine(x - b / 2, y - b * .46, x - b / 2, y, P(f, 1, 20)); c.drawLine(x + b / 2, y - b * .24, x + b / 2, y, P(f, 1, 20)); c.drawLine(x - b / 2, y - b * .13, x + b / 2, y - b * .13, P(f, 1, 30)); c.drawRoundRect(skia.Rect.MakeXYWH(x - b * .455, y - b * .285, b * .2, b * .11), 14, 14, P(f))
# ------------------------------------------------------------ billeder som ting
@functools.lru_cache(16)
def billede(f):
    a = cv2.imread(f, cv2.IMREAD_UNCHANGED); assert a is not None, f; a = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA if a.shape[2] == 4 else cv2.COLOR_BGR2RGBA); return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType)
def saet(c, f, x, y, b, rot=0., a=1.):
    im = billede(f); h = b * im.height() / im.width(); c.save(); c.translate(x, y); c.rotate(rot); c.drawImageRect(im, skia.Rect.MakeXYWH(-b / 2, -h / 2, b, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), P((1, 1, 1), a)); c.restore()
class Ting:
    """et rigtigt produktfoto, lyst op af scenens lys: ting = Ting(fil, bredde)"""
    def __init__(s, f, b): im = cv2.imread(f, cv2.IMREAD_UNCHANGED); s.b, s.h = b, b * im.shape[0] / im.shape[1]; s.w, s.H = im.shape[1], im.shape[0]; s.a = im[..., 3].astype(f32) / 255; s.I = lin(im[..., 2::-1]); s.q = b / im.shape[1]
    def tegn(s, L, ly, K, x, y, rot=0., sk=1., sx=1., a=1., skygge=(16, 26, 18, .45)):
        c, q = math.cos(math.radians(rot)) * s.q * sk, math.sin(math.radians(rot)) * s.q * sk; M = np.array([[c * sx, -q, x - c * sx * s.w / 2 + q * s.H / 2], [q * sx, c, y - q * sx * s.w / 2 - c * s.H / 2], [0, 0, 1.]])
        if skygge: 
            A = cv2.warpPerspective(s.a, K.m() @ np.array([[1, 0, skygge[0]], [0, 1, skygge[1]], [0, 0, 1.]]) @ M, (W, H)); L *= (1 - skygge[3] * a * bloed(A, skygge[2]))[..., None]
        _ram_(L, s.I * (ly.himmel * .95 + ly.sol * .55 + (.35 * sum(l[3] for l in ly.lygte) if isinstance(ly.lygte, list) else .35 * ly.lygte[3] if ly.lygte else 0)), s.a * a, K.m() @ M); return L
from skilt import _ram as _ram_
@functools.lru_cache(2)
def danmark():
    g = json.load(open(f'{ROD}/dk.json'))['coordinates']; k = math.cos(math.radians(56.2)); s = 560 / 3.3; pl = lambda lo, la: ((lo - 10.35) * k * s, (56.2 - la) * s); p = skia.Path()
    for po in g:
        r = np.array(po[0])
        if r[:, 0].min() > 14 or r[:, 1].min() > 60 or len(r) < 12: continue
        p.addPoly([skia.Point(*pl(a, b)) for a, b in r[::2]], True)
    return p, pl

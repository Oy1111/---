"""Kuglepennen: streger der koger, skravering, de to små mænd og ordene, der ligger på papiret som omrids, til de bliver sunget"""
import math, functools, numpy as np, skia
from tryk import BLAA, GUL, PAPIR, rgb8, S_
TTF = S_ + '/template/ting/ttf/'; d_ = lambda x, a, b: min(1., max(0., (x - a) / (b - a))); ud = lambda x: 1 - (1 - x) ** 3; blod = lambda x: x * x * (3 - 2 * x); io = lambda x: 4 * x ** 3 if x < .5 else 1 - (2 - 2 * x) ** 3 / 2
def F(f, a=1.): r, g, b = (rgb8(f) if not isinstance(f[0], int) else f); return skia.Color(r, g, b, int(255 * a))
MB = np.float32((.050, .095, .400)); CR = np.float32((.970, .950, .890)); GU = np.float32((1., .83, .12)); PA = np.float32((.955, .935, .870))
def P(f=MB, b=None, a=1., rund=True, bl=None):
    p = skia.Paint(AntiAlias=True, Color=F(f, a))
    if b: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(b); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if bl: p.setBlendMode(bl)
    return p
GANGE = skia.BlendMode.kMultiply
KOG = lambda t: int(math.floor(t * 7.3)) % 3
@functools.lru_cache(20000)
def _sti(key, rys, seed, lukket): pts = np.frombuffer(key, np.float32).reshape(-1, 2); return _byg(pts, rys, seed, lukket)
def _byg(p, rys, seed, lukket):
    r = np.random.default_rng(abs(int(seed))); q = p + (r.normal(0, rys, p.shape) if rys else 0); s = skia.Path(); n = len(q)
    if n == 2: m = (q[0] + q[1]) / 2 + r.normal(0, rys * .7, 2); s.moveTo(*map(float, q[0])); s.quadTo(float(m[0]), float(m[1]), *map(float, q[1])); return s
    if lukket: m = (q[-1] + q[0]) / 2; s.moveTo(float(m[0]), float(m[1])); [s.quadTo(float(q[i][0]), float(q[i][1]), float((q[i][0] + q[(i + 1) % n][0]) / 2), float((q[i][1] + q[(i + 1) % n][1]) / 2)) for i in range(n)]; s.close(); return s
    s.moveTo(*map(float, q[0])); [s.quadTo(float(q[i][0]), float(q[i][1]), *(map(float, (q[i] + q[i + 1]) / 2) if i < n - 2 else map(float, q[-1]))) for i in range(1, n - 1)]; return s
def sti(pts, rys=1.2, seed=0, lukket=False): return _sti(np.float32(pts).tobytes(), rys, seed, lukket)
def kant(pts, rys=1.2, seed=0, lukket=True):
    """rette kanter (huse, skilte): hjørnerne står"""
    r = np.random.default_rng(abs(int(seed))); q = np.float32(pts) + r.normal(0, rys, (len(pts), 2)); s = skia.Path(); s.moveTo(*map(float, q[0])); [s.lineTo(*map(float, v)) for v in q[1:]]; lukket and s.close(); return s
def streg(c, pts, b=4., f=MB, a=.92, rys=1.2, seed=0, t=0., k=1., lukket=False, dob=False):
    """en kuglepensstreg. k = hvor langt den er tegnet (0-1)"""
    if k <= 0: return
    s = pts if isinstance(pts, skia.Path) else sti(pts, rys, seed * 3 + KOG(t), lukket)
    if k < 1: m = skia.PathMeasure(s, False); q = skia.Path(); m.getSegment(0, m.getLength() * k, q, True); s = q
    c.drawPath(s, P(f, b, a))
    if dob: c.save(); c.translate(b * .35, -b * .3); c.drawPath(s, P(f, b * .5, a * .7)); c.restore()
def skravl(c, sti_, boks, afst=9., vin=-32., b=4.5, f=MB, a=.9, k=1., seed=0, t=0., rys=1.6):
    """skravering inde i en form. k = hvor meget er fyldt"""
    if k <= 0: return
    x0, y0, x1, y1 = boks; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R = math.hypot(x1 - x0, y1 - y0) / 2; n = int(2 * R / afst); r = np.random.default_rng(abs(int(seed)) * 3 + KOG(t)); q = skia.Path(); u = r.normal(0, rys, (n + 1, 4)); q.moveTo(-R, -R)
    for i in range(int(n * k) + 1):
        y = -R + i * afst
        if i % 2: q.lineTo(float(R + u[i, 0]), float(y + u[i, 1]))
        else: q.lineTo(float(-R + u[i, 0]), float(y + u[i, 1]))
    c.save(); sti_ is not None and c.clipPath(sti_, skia.ClipOp.kIntersect, True); c.translate(cx, cy); c.rotate(vin); c.drawPath(q, P(f, b, a)); c.restore()
def cirkel(x, y, r, n=22, ry=None): return [(x + r * math.cos(a), y + (ry or r) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
# ---------------------------------------------------------------- skrift
@functools.lru_cache(16)
def tf(n): return skia.Typeface.MakeFromFile(TTF + n + '.ttf')
@functools.lru_cache(600)
def glyf(s, st, font='anton', sp=0.):
    f = skia.Font(tf(font), st); f.setSubpixel(True); x = 0.; U = skia.Path()
    for ch in s:
        g = f.textToGlyphs(ch)[0]; p = f.getPath(g)
        if p is not None: p.offset(x, 0); U.addPath(p)
        x += f.getWidths([g])[0] + sp * st
    return U, x - sp * st
def bredde(s, st, font='anton', sp=0.): return glyf(s, st, font, sp)[1]
def haand(c, s, x, y, st, f=MB, a=.92, font='caveat-700', midt=True, k=1., rot=0.):
    """håndskrift"""
    if k <= 0: return
    p, b = glyf(s, st, font); c.save(); c.translate(x, y); rot and c.rotate(rot); c.translate(-b / 2 if midt else 0, 0); k < 1 and c.clipRect(skia.Rect.MakeLTRB(-20, -st * 1.2, b * k, st * .5)); c.drawPath(p, P(f, None, a)); c.restore()
class Tekst:
    """rækker af ord i scenens mål. rk = [(top, størrelse, [(ord, nr)], {valg})]. Ordene ligger som omrids fra start og bliver fyldt med blæk, når de bliver sunget.
    f = 'b' blåt på lyst, 'c' creme på mørkt. gul = numre, der får gul overstregning (på lyst) eller gult blæk (på mørkt)"""
    def __init__(s, T, *rk, f='b', gul=(), maks=880, venstre=None, x=540):
        s.T, s.f, s.gul, s.R = T, f, gul, []
        for r in rk:
            top, st, O = r[:3]; sp = .24; g_ = [0. if o.endswith('-') else sp for o, _ in O]; b = lambda q: sum(bredde(o, q) for o, _ in O) + q * sum(g_[:-1]); st = min(st, st * maks / b(st)); B = b(st); xx = x - B / 2 if venstre is None else venstre; y = top + .865 * st
            for (o, i), g in zip(O, g_): s.R.append((o, i, xx, y, st, bredde(o, st))); xx += bredde(o, st) + g * st
    def tegn(s, c, t, sk=None):
        lys = s.f == 'c'
        for o, i, x, y, st, b in s.R:
            t0 = s.T[i]; k = d_(t, t0 - .05, t0 + .11); p, _ = glyf(o, st); g = i in s.gul; c.save(); c.translate(x, y)
            if k < 1: c.drawPath(p, P(CR if lys else MB, max(2.6, st * .020), .62 if lys else .55))
            if g and not lys and k > 0:
                r = np.random.default_rng(i); h = st * .98; q = skia.Path(); q.moveTo(-st * .10, -h + r.normal(0, 4)); q.lineTo((b + st * .10) * k, -h + r.normal(0, 5)); q.lineTo((b + st * .10) * k + st * .03, -h * .45); q.lineTo((b + st * .12) * k, st * .10 + r.normal(0, 4)); q.lineTo(-st * .12, st * .09 + r.normal(0, 4)); q.close(); c.drawPath(q, P(GU, None, 1., bl=GANGE))
            if k > 0:
                z = 1 + .07 * math.sin(math.pi * min(1, (t - t0 + .05) / .22)) if t - t0 < .17 else 1.; c.translate(b / 2, -st * .43); c.scale(z, z); c.translate(-b / 2, st * .43)
                if k < 1: c.clipRect(skia.Rect.MakeLTRB(-st, -st * 2, b * k, st))
                if lys: c.save(); c.translate(st * .018, st * .035); c.drawPath(p, P((.02, .04, .20), None, .55)); c.restore()
                c.drawPath(p, P((GU if g else CR) if lys else MB, None, .985))
            c.restore()
# ---------------------------------------------------------------- de to små mænd
def roer(c, pts, b, f, st, seed, t):
    """arm eller ben: et rør med pennestreg om"""
    s = sti(pts, st * .22, seed * 3 + KOG(t)); c.drawPath(s, P(MB, b + 2 * st, 1.)); c.drawPath(s, P(f, b, 1.))
def led(x, y, L, a1, a2, l2=1.): x1, y1 = x + L * math.sin(a1), y + L * math.cos(a1); return [(x, y), (x1, y1), (x1 + L * l2 * math.sin(a2), y1 + L * l2 * math.cos(a2))]
def mand(c, x, y, h, stor=False, t=0., ben=(.12, .12, -.12, -.12), arm=(.5, .3, -.5, -.3), hop=0., vip=0., vend=1, streg_=None, seed=1, hat=None):
    """x, y = mellem fødderne. ben/arm = vinkler (lår, skinneben) for højre og venstre, 0 = lige ned. stor = den høje med mørkt hår"""
    c.save(); c.translate(x, y - hop); c.scale(vend, 1); c.rotate(vip); st = streg_ or max(2., h * .013); L = h * .235; bk = h * .085; hy = -2 * L * .985
    for i, s in ((1, -1), (0, 1)):
        q = led(s * h * .048, hy, L, ben[2 * i], ben[2 * i + 1]); roer(c, q, bk, PA, st, seed + i, t); fx, fy = q[2]; c.drawPath(sti([(fx - h * .03, fy - h * .018), (fx + h * .055, fy - h * .020), (fx + h * .075, fy + h * .012), (fx - h * .035, fy + h * .014)], st * .2, seed + 7 + i + KOG(t), True), P(MB))
    sk = hy - h * .285; T_ = [(-h * .115, sk), (h * .115, sk), (h * .098, hy + h * .02), (-h * .098, hy + h * .02)]; am = lambda i, s: led(s * h * .115, sk + h * .03, h * .150, arm[2 * i], arm[2 * i + 1], 1.05)
    roer(c, am(1, -1), h * .052, PA, st, seed + 4, t); q = kant(T_, st * .3, seed + 11 + KOG(t)); c.drawPath(q, P(GU)); c.drawPath(q, P(MB, st)); q = am(0, 1); roer(c, q, h * .052, PA, st, seed + 3, t)
    for i, s in ((0, 1), (1, -1)): a = am(i, s); m = np.float32(a); e = m[0] + (m[1] - m[0]) * .55; c.drawPath(sti([m[0], e], 0, 0), P(MB, h * .078 + 2 * st)); c.drawPath(sti([m[0], e], 0, 0), P(GU, h * .078))
    c.drawPath(kant([(-h * .09, sk + st), (h * .09, sk + st), (h * .08, sk + h * .1), (-h * .08, sk + h * .1)], 0, 0), P(GU)); c.drawLine(0, sk + st, 0, sk + h * .1, P(MB, st * .7))
    ky = sk - h * .115; r = h * .082; c.drawPath(sti([(0, sk + st), (0, ky)], 0, 0), P(MB, h * .05 + 2 * st)); c.drawPath(sti([(0, sk + st), (0, ky)], 0, 0), P(PA, h * .05)); q = sti(cirkel(0, ky, r, 14, r * 1.18), st * .25, seed + 20 + KOG(t), True); c.drawPath(q, P(PA)); c.drawPath(q, P(MB, st))
    haar = sti([(-r * 1.08, ky - r * .1), (-r * 1.05, ky - r * 1.05), (-r * .2, ky - r * 1.62), (r * .9, ky - r * 1.35), (r * 1.1, ky - r * .35), (r * .3, ky - r * .72)], st * .3, seed + 30 + KOG(t), True); c.drawPath(haar, P(MB if stor else GU)); c.drawPath(haar, P(MB, st))
    for s in (-.42, .52): c.drawRoundRect(skia.Rect.MakeXYWH(r * s - r * .36, ky - r * .28, r * .74, r * .50), r * .16, r * .16, P(MB))
    c.drawLine(-r * .9, ky - r * .1, r * 1., ky - r * .1, P(MB, st * .8)); c.drawPath(sti([(-r * .25, ky + r * .62), (r * .15, ky + r * .78), (r * .5, ky + r * .55)], 0, 0), P(MB, st * .8)); c.restore()
def gang(f, a=.42): s = math.sin(2 * math.pi * f); q = math.cos(2 * math.pi * f); return (a * s, a * s - .5 * max(0, q), -a * s, -a * s - .5 * max(0, -q)), (-.5 * s + .1, -.5 * s + .5, .5 * s - .1, .5 * s + .3)

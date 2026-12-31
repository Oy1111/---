"""MANDEN PÅ SKILTET: en lille pictogram-mand med led, som på vejarbejde-skiltet (A39). Alt tegnes i skia som løftede stykker.

    mand(c, x, y, h, stil, spejl=1, farve=SORT)      x, y = hvor fødderne står, h = hans højde i px, stil = dict fra en af funktionerne herunder
    gaa(f), loeb(f), grav(f), boks(f), staa(), syng(f), haenge(), sidde(), ligge(), bor(f), kast(f) ...   f = fase 0-1
Kroppen er 100 høj, fødderne i (0, 0), op er minus. Hænder og fødder er steder, og led regnes ud (to-leds IK)."""
import math, skia
SORT = (.035, .036, .04)
def P(f, a=1., streg=0, rund=True):
    p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*f[:3], a))
    if streg: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(streg); p.setStrokeCap(skia.Paint.kRound_Cap if rund else skia.Paint.kButt_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def V(): p = P((0, 0, 0), 1, 1); p.setBlendMode(skia.BlendMode.kClear); return p
def led(a, b, l1, l2, s):
    """albuen eller knæet mellem a og b"""
    dx, dy = b[0] - a[0], b[1] - a[1]; d = max(1e-3, math.hypot(dx, dy)); m = min(d, l1 + l2 - .01); ux, uy = dx / d, dy / d; q = (l1 * l1 - l2 * l2 + m * m) / (2 * m); h = math.sqrt(max(0, l1 * l1 - q * q)); return (a[0] + ux * q - uy * h * s, a[1] + uy * q + ux * h * s), (a[0] + ux * m, a[1] + uy * m)
def _sti(*p):
    s = skia.Path(); s.moveTo(*p[0]); [s.lineTo(*q) for q in p[1:]]; return s
def _lem(c, p, w, f, luft=0):
    s = _sti(*p)
    if luft: q = V(); q.setStrokeWidth(w + luft); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join); q.setStyle(skia.Paint.kStroke_Style); c.drawPath(s, q)
    c.drawPath(s, P(f, 1, w))
def mand(c, x, y, h, S, spejl=1, farve=SORT, bag=None, for_=None):
    """bag(c, hænder) tegner redskabet bag armen, for_(c, hænder) foran"""
    k = h / 100.; c.save(); c.translate(x, y); c.scale(k * spejl, k); c.rotate(S.get('rot', 0))
    H = S.get('h', (0, -47)); a = math.radians(S.get('t', 0)); L = 31; sk = (H[0] + L * math.sin(a), H[1] - L * math.cos(a)); na = a + math.radians(S.get('n', 0)); ho = (sk[0] + 14.6 * math.sin(na), sk[1] - 14.6 * math.cos(na))
    fl, fr = S.get('fl', (-7, 0)), S.get('fr', (7, 0)); hl, hr = S.get('hl', (-9, -44)), S.get('hr', (9, -44)); kl_, kr = S.get('kl', -1), S.get('kr', -1); al, ar = S.get('al', 1), S.get('ar', 1)
    q = {}
    for n, f, kn in (('l', fl, kl_), ('r', fr, kr)):
        kne, f2 = led(H, (f[0], f[1] - 4.5), 22.5, 22.5, kn); q['f' + n] = f2; _lem(c, [(H[0] + (-1.5 if n == 'l' else 1.5), H[1]), kne, f2], 11.2, farve); v = math.radians(S.get('v' + n, 0)); _lem(c, [f2, (f2[0] + 7.5 * math.cos(v), f2[1] + .6 + 7.5 * math.sin(v))], 8.4, farve)
    sb = S.get('sb', 0); ar_l = (sk[0] - sb, sk[1] + (2 if sb else 0)); ar_r = (sk[0] + sb, sk[1] + (2 if sb else 3)); e, h2 = led(ar_l, hl, 17.5, 16.5, al); q['hl'] = h2; _lem(c, [(ar_l[0], ar_l[1] + (0 if sb else 3)), e, h2], 8.6, farve)          # sb = halv skulderbredde: set forfra
    if S.get('kjole'):
        u = skia.Path(); u.moveTo(sk[0] - 8, sk[1] - 1); u.lineTo(sk[0] + 8, sk[1] - 1); u.lineTo(H[0] + 7, H[1] - 8); u.lineTo(H[0] + 19, H[1] + 22); u.lineTo(H[0] - 19, H[1] + 22); u.lineTo(H[0] - 7, H[1] - 8); u.close(); c.drawPath(u, P(farve)); c.drawPath(u, P(farve, 1, 5))
    else:
        nx, ny = math.cos(a), math.sin(a); u = _sti((sk[0] - 7.4 * nx, sk[1] - 7.4 * ny), (sk[0] + 7.4 * nx, sk[1] + 7.4 * ny), (H[0] + 5 * nx, H[1] + 5 * ny), (H[0] - 5 * nx, H[1] - 5 * ny)); u.close(); c.drawPath(u, P(farve)); c.drawPath(u, P(farve, 1, 7.4))
    c.drawCircle(*ho, 8.3, P(farve))
    if S.get('haar'): c.drawPath(_sti((ho[0] - 5, ho[1] - 3), (ho[0] - 12, ho[1] + 4), (ho[0] - 13, ho[1] + 14)), P(farve, 1, 6))
    if S.get('hjelm'): r = skia.Rect.MakeLTRB(ho[0] - 9.6, ho[1] - 10.2, ho[0] + 9.6, ho[1] + 9); c.save(); c.translate(*ho); c.rotate(math.degrees(na)); c.translate(-ho[0], -ho[1]); c.drawArc(r, 180, 180, True, P(S['hjelm'])); c.drawLine(ho[0] - 9, ho[1] - 1, ho[0] + 14, ho[1] - 1, P(S['hjelm'], 1, 2.6)); c.restore()
    e, h2 = led(ar_r, hr, 17.5, 16.5, ar); q['hr'] = h2; q['ho'] = ho; q['sk'] = sk
    if bag: bag(c, q)
    _lem(c, [ar_r, e, h2], 8.6, farve, 0 if sb else 4.6)
    c.drawCircle(sk[0], sk[1] + 3, 4.3, P(farve))
    if for_: for_(c, q)
    c.restore(); return q
B = lambda q: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, q)))
def bland(A, B_, k):
    """fra en stilling til en anden"""
    o = {}
    for n in set(A) | set(B_):
        u, v = A.get(n), B_.get(n)
        if u is None or v is None: u = u if u is not None else D0.get(n, v); v = v if v is not None else D0.get(n, u)
        o[n] = tuple(i + (j - i) * k for i, j in zip(u, v)) if isinstance(u, tuple) and isinstance(v, tuple) and n not in ('hjelm',) else (u if n in ('kl', 'kr', 'al', 'ar', 'kjole', 'haar', 'hjelm') and k < .5 else v if n in ('kl', 'kr', 'al', 'ar', 'kjole', 'haar', 'hjelm') else u + (v - u) * k)
    return o
D0 = dict(h=(0, -49), t=0, n=0, sb=0, fl=(-5.5, 0), fr=(5.5, 0), hl=(-9, -44), hr=(9, -44), vl=0, vr=0, rot=0, kl=-1, kr=-1, al=1, ar=1)
def noegler(f, *N):
    """f = 0-1, N = [(tid, stilling), …]: glider fra den ene til den næste"""
    for (a, A), (b, B_) in zip(N, N[1:]):
        if f <= b: return bland(A, B_, B((f - a) / max(1e-6, b - a)))
    return N[-1][1]
staa = lambda: dict(D0)
def forfra(hl=(-15, -46), hr=(15, -46), op=0., bred=6.5):
    """set lige forfra, som på gangsti-skiltet: skuldrene ud, benene lige"""
    return dict(D0, h=(0, -49 - op), sb=8.6, fl=(-bred, -op), fr=(bred, -op), hl=hl, hr=hr, vl=172, vr=8, al=1, ar=-1)
def gaa(f, l=15, op=5, t=3):
    """gang: f = 0-1 er to skridt"""
    w = 2 * math.pi * f; g = lambda p: (l * math.cos(p), -op * max(0, -math.sin(p)) * 1.4); a = g(w); b = g(w + math.pi); return dict(h=(0, -46.5 - 1.2 * abs(math.sin(w))), t=t, fl=b, fr=a, hl=(11 * math.cos(w) + 2, -45), hr=(-11 * math.cos(w) + 2, -45), kl=-1, kr=-1, al=1, ar=1, vl=0, vr=0)
def loeb(f):
    w = 2 * math.pi * f; g = lambda p: (22 * math.cos(p) - 3, -15 * max(0, -math.sin(p)) - 3); a, b = g(w), g(w + math.pi); return dict(h=(0, -45 - 3 * abs(math.cos(w))), t=16, fl=b, fr=a, hl=(15 * math.cos(w) + 6, -58 - 4 * math.cos(w)), hr=(-15 * math.cos(w) + 6, -58 + 4 * math.cos(w)), kl=-1, kr=-1, al=1, ar=1, vl=20, vr=20)
_g0 = dict(h=(-3, -41), t=44, n=6, fl=(-15, 0), fr=(13, 0), hl=(33, -31), hr=(17, -47), kl=-1, kr=-1, al=1, ar=1)       # skovlen i bunken
_g1 = dict(h=(-6, -44), t=22, n=8, fl=(-15, 0), fr=(12, 0), hl=(29, -48), hr=(9, -46), kl=-1, kr=-1, al=1, ar=1)        # løfter
_g2 = dict(h=(-7, -46), t=2, n=-6, fl=(-15, 0), fr=(11, 0), hl=(13, -72), hr=(-5, -52), kl=-1, kr=-1, al=1, ar=1)       # kaster
def grav(f):
    """et spadestik. f = 0 er nede i jorden (på slaget)"""
    return noegler(f % 1, (0, _g0), (.14, _g0), (.42, _g1), (.60, _g2), (.70, _g2), (1, _g0))
def skovl(farve=SORT, bl=(1, 1, 1)):
    def g(c, q):
        (x1, y1), (x2, y2) = q['hr'], q['hl']; d = max(1., math.hypot(x2 - x1, y2 - y1)); ux, uy = (x2 - x1) / d, (y2 - y1) / d; a = (x1 - 9 * ux, y1 - 9 * uy); b = (x2 + 15 * ux, y2 + 15 * uy); c.drawLine(*a, *b, P(farve, 1, 3.6)); c.drawLine(a[0] - 4 * uy, a[1] + 4 * ux, a[0] + 4 * uy, a[1] - 4 * ux, P(farve, 1, 3.4))
        s = _sti((b[0] - 5.4 * uy, b[1] + 5.4 * ux), (b[0] + 5.4 * uy, b[1] - 5.4 * ux), (b[0] + 4.6 * uy + 13 * ux, b[1] - 4.6 * ux + 13 * uy), (b[0] + 18 * ux, b[1] + 18 * uy), (b[0] - 4.6 * uy + 13 * ux, b[1] + 4.6 * ux + 13 * uy)); s.close(); c.drawPath(s, P(farve)); c.drawPath(s, P(farve, 1, 2)); g.spids = (b[0] + 16 * ux, b[1] + 16 * uy)
    g.spids = (0, 0); return g
def boks(f, arm=0):
    """et slag: f = 0 er træfferen. arm = hvilken arm"""
    k = math.exp(-7 * f) if f < .8 else math.exp(-7 * .8) + (1 - math.exp(-5.6)) * B((f - .8) / .2) ** 3; g = (11, -66); u = (15, -73); st = (41, -73); fr = lambda a, b: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); return dict(h=(-2 + 3 * k, -43), t=10 + 9 * k, n=-4, fl=(-17, 0), fr=(14, 0), hl=fr(g, st) if arm else g, hr=u if arm else fr(u, st), kl=-1, kr=-1, al=1, ar=1)
def syng(f): s = math.sin(2 * math.pi * f); return dict(h=(0, -45 + 1.3 * s), t=-3 + 3 * s, n=8 + 5 * s, fl=(-9, 0), fr=(9, 0), hl=(14 + 3 * s, -52 - 6 * s), hr=(13.5, -83 + 1.2 * s), kl=-1, kr=-1, al=1, ar=1)
def bor(r=0.): return dict(h=(-6 + r * .3, -43), t=20, n=14, fl=(-16, 0), fr=(8, 0), hl=(23 + r, -48 + r), hr=(15 + r, -49 + r), kl=-1, kr=-1, al=1, ar=1)
sidde = lambda: dict(h=(0, -24), t=-14, n=10, fl=(24, -2), fr=(30, 0), hl=(18, -36), hr=(-14, -26), kl=-1, kr=-1, al=1, ar=1)
knae = lambda r=0: dict(h=(-2, -28), t=4, n=-10, fl=(-20, -1), fr=(15, 0), hl=(20, -62 - r), hr=(23, -58 - r), kl=-1, kr=-1, al=1, ar=1, vl=50)
jubel = lambda f=0: forfra((-24, -110), (24, -110), 5 * abs(math.sin(math.pi * f)), 9)

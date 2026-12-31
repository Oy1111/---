"""HELE DAGEN (Ukendt Kunstner): manden på vejarbejde-skiltet har gravet hele dagen, og i hver linje er han på arbejde i et nyt vejskilt. ramme(t) giver et færdigt billede (0-1, sRGB)."""
from tavler import *
from tavler import _T, _F
TOTAL = 54.3; N = 1629; b_ = lambda n: n * BEAT
A = lambda t, a, b: d_(t, a, b); g_ = lambda t, a, b: blod(d_(t, a, b))
G = type('G', (), dict(yaw=0., slor=0., rul=0., dy=0.))
# ------------------------------------------------------------ baggrund og kamera
@functools.lru_cache(4)
def _film(n): return np.load(f'{ROD}/w/bag_{n}.npy', mmap_mode='r')
def bag(n, u, K, eks=1., tone=None):
    F_ = _film(n); I = F_[int(kl(round(u * 30), 0, len(F_) - 1))]; z = 3 * (1.07 + .40 * (K.z - 1)); M = f32([[z, 0, 540 - z * 180 - K.x * .40], [0, z, 960 - z * 320 - K.y * .40]]); L = lin(cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)) * eks
    if tone is not None: L = L * f32(tone)
    if G.slor > .5: L = cv2.blur(L, (int(G.slor) | 1, 1), borderType=cv2.BORDER_REFLECT)
    return L
def kam(t, z0=1.02, z1=1.06, a=0., b=1., x=0., y=0., rot=0., stoed=(), hop_=.006):
    """håndholdt kamera: glider ind, ånder på slaget, og stoed = [(tid, styrke)]"""
    z = 1 + .55 * (mix(z0, z1, blod(A(t, a, b))) - 1) * (1 + hop_ * math.exp(-7 * fase(t) * BEAT)); q = 2 * math.pi * t / TOTAL; x += 5 * math.sin(11 * q) + 3 * math.sin(29 * q + 1); y += 4 * math.sin(13 * q + 2) + 3 * math.sin(31 * q); rot += .22 * math.sin(9 * q)
    for (s, k) in stoed:
        if t >= s: e = k * math.exp(-9 * (t - s)); x += 16 * e * math.sin(70 * (t - s) + 1); y += 20 * e * math.sin(62 * (t - s)); rot += .5 * e * math.sin(50 * (t - s))
    return Kam(x, y, z, rot)
FOD = 1402.                       # alle skilte står med underkanten her: over vandmærket (1445), under ordene
maal = lambda p: min(.94, 705. / p.h)
midt = lambda p: FOD - p.h * maal(p) / 2
def hovedskilt(L, p, t, ly, K, dy=0., yaw=0., pitch=0., rul=0., s=None, x=540, st=True, top=0., **k):
    """stolpen og pladen, med det, overgangen lægger til. dy = flyttet op eller ned"""
    s = maal(p) if s is None else s; y = midt(p) + dy
    if st: stolpe(L, ly, K, 540, y - p.h / 2 * s + 30 - top, 2300)
    return tegn(L, p, t, ly, K, x, y + G.dy, yaw + G.yaw, pitch, rul + G.rul, s, **k)
def undertavle(L, s, t, t0, ly, K, b=560, y=1556, farve=HVID, blaek=SORT, fra='ned', **k):
    """smækkes på stolpen på ordet"""
    if t < t0 - .07: return
    q = d_(t, t0 - .07, t0 + .02); e = math.exp(-8 * max(0, t - t0)) * math.sin(38 * max(0, t - t0)); p = _under(s, b, farve, blaek)
    if fra == 'ned': tegn(L, p, t, ly, K, 540, y + 420 * (1 - q) ** 2, G.yaw, 0, 2.2 * e, 1.)
    else: tegn(L, p, t, ly, K, 540, y, G.yaw + 88 * (1 - q), 0, 2.2 * e, 1.)
@functools.lru_cache(16)
def _under(s, b, farve, blaek): return under(s, b, farve, blaek)
TAVLE = {}
def tavle(fn):
    @functools.wraps(fn)
    def g():
        if fn.__name__ not in TAVLE: TAVLE[fn.__name__] = fn()
        return TAVLE[fn.__name__]
    return g
NAT = Lys((.050, .058, .078), (.34, .24, .10), (-.6, -.25, .75), glans=.04, bund=(.03, .025, .02)); DIS = Lys((.62, .68, .76), (.25, .25, .24), (-.35, -.7, .6), bund=(.12, .12, .12)); DAG = Lys((.40, .46, .54), (1.25, 1.12, .90), (-.55, -.55, .63), blad=.55, bund=(.13, .11, .07)); AFT = Lys((.30, .28, .36), (.55, .34, .30), (.6, -.1, .7), bund=(.10, .08, .09)); KOLD = Lys((.055, .066, .090), (.10, .11, .14), (.3, -.6, .74), glans=.05, bund=(.03, .03, .035))
lyg = lambda x, y, r, s, f=(1., .96, .86): (x, y, r, s, f)
inde = trekant(860, ind_=78, r=28)
def klippet(fn):
    """tegningen bliver inden for den røde kant"""
    def g(c, t, **k): c.save(); c.clipPath(inde, True); fn(c, t, **k); c.restore()
    return g
# ============================================================ 1. TILBAGE
@tavle
def T1():
    def f(c, t):
        t = t if t < 40 else t - TOTAL; bx = 128
        if t < 1.30:
            u = A(t, .12, 1.25); bunke(c, bx, 262, 190, 66)
            if u > 0: x = mix(-330, -62, u); mand(c, x, 262, 290, gaa(u * 2.0 + .1), bag=lambda c, q: (c.drawLine(q['hr'][0] + 2, q['hr'][1] - 4, q['sk'][0] - 20, q['sk'][1] - 22, P(SORT, 1, 3.6)), c.drawCircle(q['sk'][0] - 24, q['sk'][1] - 26, 7, P(SORT))))
        elif t < 1.43: bunke(c, bx, 262, 190, 66); mand(c, -62, 262, 290, bland(gaa(.1), mm._g0, A(t, 1.30, 1.43)), bag=skovl())
        else: graver(c, t, bh=66 + 7 * (t / BEAT - 2))
    return a39('t1', klippet(f), seed=2)
def s1(t):
    u = t if t < 40 else t - TOTAL; K = kam(t, 1.00, 1.07, 0, 3.1) if u >= 0 else kam(t, 1.0, 1.0); L = bag('nat', max(0, u + .10), K); s = .85 + 1.5 * math.exp(-((u - .10) / .42) ** 2) + 2.6 * A(u, 2.2, 3.0) ** 2 * (1 - A(u, 3.05, 3.2)); ly = NAT.med(lygte=lyg(mix(-420, 160, A(u, -.3, 1.2)) if u < 1.6 else mix(-500, 150, A(u, 2.1, 3.0)), 60, 520, s * .62)); return hovedskilt(L, T1(), t, ly, K, yaw=-5 + 3 * A(u, 0, 3))
# ============================================================ 2. KLAUS- / BOKSEN
@tavle
def T2():
    def b(c, t): c.drawPath(rund(385), P(HVID)); c.drawPath(rund(378), P(ROED)); c.drawPath(rund(300), P(HVID))
    def f(c, t):
        k = max(ud(A(t, 3.35, 3.9)) * .35, .35 + .65 * ind(A(t, 4.0, 4.30))) if t > 3.9 else ud(A(t, 3.35, 3.9)) * .35; w = mix(250, 62, k); r = 3 * math.sin(60 * t) * A(t, 4.25, 4.35)
        mand(c, r, 172, 330, forfra((-mix(16, 11, k), -46), (mix(16, 11, k), -46), 0, mix(6.5, 5, k)), spejl=mix(1, .56, k))
        for s in (-1, 1): q = mm._sti((s * w, 0), (s * (w + 88), -74), (s * (w + 88), 74)); q.close(); c.drawPath(q, P(SORT)); c.drawPath(q, P(SORT, 1, 6)); c.drawLine(s * (w + 80), 0, s * (w + 150), 0, P(SORT, 1, 34, False)) if w + 120 < 300 else None
        tekst(c, ('%.1f m' % mix(2., .4, k)).replace('.', ','), 0, 262, 92)
    return Plade('c41', 770, 770, rund(385), b, f, seed=3, snavs=.30)
@tavle
def T2b():
    def f(c, t):
        c.save(); c.translate(0, 20); s = .5 + .5 * math.sin(2 * math.pi * fase(t)); mand(c, -30, 262, 480, syng(fase(t, 2)), for_=lambda c, q: (c.drawArc(skia.Rect.MakeLTRB(q['ho'][0] - 11, q['ho'][1] - 12, q['ho'][0] + 11, q['ho'][1] + 10), 190, 170, False, P(SORT, 1, 3)), c.drawRoundRect(skia.Rect.MakeXYWH(q['ho'][0] - 5, q['ho'][1] - 6, 9, 13), 4, 4, P(HVID)), c.drawRoundRect(skia.Rect.MakeXYWH(q['ho'][0] - 3.6, q['ho'][1] - 4.6, 6.2, 10.2), 3, 3, P(SORT))))
        c.drawLine(118, -230, 60, -128, P(SORT, 1, 12)); c.drawLine(118, -330, 118, -230, P(SORT, 1, 12)); c.save(); c.translate(52, -118); c.rotate(28); c.drawRoundRect(skia.Rect.MakeXYWH(-24, -40, 48, 78), 23, 23, P(SORT)); c.restore()
        for i in range(3): a = .35 + .65 * (fase(t, .5) > i * .25); c.drawArc(skia.Rect.MakeLTRB(120 - 0 - 40 * i, -120 - 50 - 40 * i, 210 + 40 * i - 40, -120 + 50 + 40 * i), -42, 84, False, P(SORT, 1 if a > .9 else .0, 12))
        c.restore()
    return _F('boks', 720, 740, BLAA, f, ekstra=hvidfelt(590, 610), seed=6)
def s2(t): K = kam(t, 1.0, 1.05, 3, 4.7, stoed=[(4.29, .8)]); ly = DIS; return hovedskilt(bag('hede', t - 2.9, K), T2(), t, ly, K, yaw=4)
def s2b(t): K = kam(t, 1.05, 1.13, 4.7, 6.0, y=10); L = hovedskilt(bag('hede', t - 2.9, K), T2b(), t, DIS, K, yaw=-3); undertavle(L, 'HELE DAGEN', t, 5.44, DIS, K); return L
# ============================================================ 3. BOKSER
SL = [6.44, b_(10), b_(11), b_(12)]                              # de tunge slag, der laver buler
ALLE = sorted(SL + [6.79, 7.50, 7.68, 8.19, 8.38, 8.76])          # og de små imellem
@tavle
def T3():
    def f(c, t):
        n = max([i for i, s in enumerate(ALLE) if t >= s - .10], default=-1); x = -40
        if n < 0: p = boks_vent(t)
        else: s = ALLE[n]; f0 = boks_vent(t) if n == 0 or s - ALLE[n - 1] > .5 else boks(min(.75, (s - .10 - ALLE[n - 1]) / .5), (n - 1) % 2); p = bland(f0, boks(0, n % 2), ind(A(t, s - .10, s))) if t < s else boks(min(.75, (t - s) / .5), n % 2)
        mand(c, x, 262, 300, p, for_=lambda c, q: c.drawCircle(*q['hr'], 8.2, P(ROED)), bag=lambda c, q: c.drawCircle(*q['hl'], 8.2, P(ROED)))
    p = _T('box', advarsel(False), f, seed=7, snavs=.36)
    p.bule = lambda t: [((60, 150, 96, 70)[i], (30, 120, -60, 60)[i], (44, 50, 54, 96)[i], (.8, .9, 1., 1.5)[i] * min(1, (t - s) / .04)) for i, s in enumerate(SL) if t >= s]
    return p
boks_vent = lambda t: dict(h=(-2, -43 + 1.6 * math.sin(2 * math.pi * fase(t, .5))), t=9, n=-4, fl=(-17, 0), fr=(14, 0), hl=(17, -70), hr=(12, -62), kl=-1, kr=-1, al=1, ar=1)
def s3(t):
    st = [(s, .8 + .4 * (i == 3)) for i, s in enumerate(SL)]; K = kam(t, 1.03, 1.10, 6, 8.6, stoed=st); L = bag('vej', t - 5.8, K); p = sum(-9 * (1 + .6 * (i == 3)) * math.exp(-6 * (t - s)) * math.cos(20 * (t - s)) for i, s in enumerate(SL) if t >= s); y = sum(7 * (-1) ** i * math.exp(-5 * (t - s)) * math.sin(16 * (t - s)) for i, s in enumerate(SL) if t >= s); hovedskilt(L, T3(), t, DAG, K, pitch=p, yaw=3 + y); undertavle(L, '50 - 0', t, 8.19, DAG, K, b=420); return L
# ============================================================ 4. STOPPER IKKE / KNOKLET
@tavle
def T4():
    o1, o2, o3 = ottekant(405), ottekant(392), None
    def b(c, t): c.drawPath(o1, P(HVID)); c.drawPath(o2, P(ROED))
    def f(c, t):
        x0 = mix(-560, 330, A(t, 9.28, 10.42) ** 1.15); lb = [142, 150, 170, 146]; X = -sum(lb) / 2
        for i, (ch, w) in enumerate(zip('STOP', lb)):
            x = X + w / 2; X += w; sk = x0 + 128 + sum(lb[:i]) + w / 2 - 0; x = max(x, sk); fald = max(0., x - 372); y = fald ** 1.35 * 1.1; c.save(); c.translate(x, y); c.rotate(fald * .55); tekst(c, ch, 0, 112, 312, HVID, 'barlow-condensed-800'); c.restore()
        if x0 > -500: p = loeb(t * 1.5); p.update(t=30, hl=(30, -52), hr=(30, -62), al=1, ar=1); mand(c, x0 + 28, 112, 262, p, farve=HVID)
    return Plade('stop', 810, 810, o1, b, f, seed=8, snavs=.30, rand=260)
@tavle
def T4b(): return a39('t4b', klippet(lambda c, t: graver(c, t, bx=132, bb=214, bh=108 + 10 * max(0, t - 10.7))), seed=9, snavs=.46)
def s4(t): K = kam(t, 1.02, 1.06, 8.8, 10.4, stoed=[(8.95, .5)]); return hovedskilt(bag('vej', t - 5.8, K), T4(), t, DAG, K, yaw=-4)
def s4b(t):
    K = kam(t, 1.06, 1.12, 10.4, 11.7, stoed=[(10.71, 1.)]); L = bag('vej', t - 5.8, K); k = ind(A(t, 10.45, 10.71)); 
    if t < 10.71: hovedskilt(L, T4(), t, DAG, K, dy=700 * ind(A(t, 10.56, 10.71)), yaw=-4)
    hovedskilt(L, T4b(), t, DAG, K, dy=mix(-1500, 0, k), yaw=3, rul=3 * math.exp(-7 * max(0, t - 10.71)) * math.sin(30 * max(0, t - 10.71)), st=t >= 10.71); undertavle(L, 'HELE DAGEN', t, 11.18, DAG, K); return L
# ============================================================ 5. TOG
def lokomotiv(c, x, y, k, t, f=SORT):
    """det gamle damplokomotiv fra A75"""
    c.save(); c.translate(x, y); c.scale(k, k); p = P(f); c.drawRoundRect(skia.Rect.MakeXYWH(-60, -118, 170, 62), 14, 14, p); c.drawRect(skia.Rect.MakeXYWH(-128, -150, 74, 100), p); c.drawRect(skia.Rect.MakeXYWH(-138, -164, 94, 16), p); c.drawRect(skia.Rect.MakeXYWH(-128, -60, 240, 22), p); q = mm._sti((112, -60), (150, -14), (108, -14)); q.close(); c.drawPath(q, p); c.drawRect(skia.Rect.MakeXYWH(70, -158, 24, 44), p); q = mm._sti((60, -178), (104, -178), (94, -154), (70, -154)); q.close(); c.drawPath(q, p); c.drawCircle(24, -118, 14, p)
    w = P(HVID); c.drawRect(skia.Rect.MakeXYWH(-112, -136, 42, 40), w)
    for u, r in ((-96, 30), (-30, 30), (40, 22), (88, 22)):
        c.drawCircle(u, -r + 4, r + 4, w); c.drawCircle(u, -r + 4, r, p); c.drawCircle(u, -r + 4, r * .52, w); a = x / 34.
        for i in range(3): b = a + i * math.pi / 3; c.drawLine(u - r * .6 * math.cos(b), -r + 4 - r * .6 * math.sin(b), u + r * .6 * math.cos(b), -r + 4 + r * .6 * math.sin(b), P(f, 1, 5))
    c.drawCircle(-90, -114, 13, p); c.drawLine(-90, -102, -90, -92, P(f, 1, 16)); c.restore()
def togx(t): return mix(-560, 40, ud(A(t, 11.85, 12.93))) if t < 13.2 else mix(40, -420, blod(A(t, 13.25, 14.5)))
@tavle
def T5():
    def f(c, t):
        x = togx(t); r = np.random.default_rng(4)
        for i in range(26):
            s0 = 11.9 + i * .1; a = t - s0
            if a > 0 and a < 1.1: xs = togx(s0) + 128; c.drawCircle(xs + r.normal(0, 8) - 22 * a, 262 - 262 - 130 * a - 20, 12 + 34 * a, P(SORT, max(0, 1 - a / 1.1) if a > .5 else 1))
            else: r.normal(0, 8)
        lokomotiv(c, x, 262, 1.55, t)
    return _T('tog', advarsel(False), klippet(f), seed=10, snavs=.36)
def s5(t):
    K = kam(t, 1.02, 1.08, 11.7, 14.5, x=20 * math.sin((t - 11.7) * 1.2)); bl = .5 + .5 * math.sin(2 * math.pi * t / BEAT); L = bag('tog', t - 11.6, K); ly = DAG.med(himmel=(.46, .50, .52), sol=(.55, .54, .48), blad=.4); hovedskilt(L, T5(), t, ly, K, yaw=-4 + 3 * math.sin(t * 1.3)); undertavle(L, 'JOB  →' if t < 13.55 else '←  HJEM', t, 12.93 if t < 13.55 else 13.59, ly, K, fra='drej' if t > 13.3 else 'ned'); return L
# ============================================================ 6. IPREN / KANEN
@tavle
def T6():
    def f(c, t):
        hus(c, 196, 214, 250); c.drawCircle(-150, -170, 0, P(HVID)); bil(c, -214, 214, 200)
        x = mix(-470, 8, A(t, 14.3, 15.35)); u = A(t, 14.3, 15.35); p = gaa(u * 3.2) if u < 1 else staa()
        if t > 15.4: k = blod(A(t, 15.4, 15.6)); p = bland(staa(), dict(staa(), hr=(8, -96), n=-34, ar=1, t=-6), k)
        mand(c, x, 214, 300, p, farve=HVID, bag=(lambda c, q: c.drawLine(q['hr'][0] + 3, q['hr'][1] - 6, q['sk'][0] - 20, q['sk'][1] - 24, P(HVID, 1, 3.6))) if t < 15.4 else None)
        if t > 15.62: 
            for i in range(3):
                a = A(t, 15.62 + .10 * i, 15.92 + .10 * i)
                if 0 < a < 1: c.save(); c.translate(mix(250, x + 4, a), mix(330, -88, a) - 210 * math.sin(math.pi * a)); c.rotate(500 * a + 60 * i); c.drawOval(skia.Rect.MakeXYWH(-26, -17, 52, 34), P((1, 1, 1))); c.restore()
    return _F('hjem', 820, 600, BLAA, f, seed=11, rand=220)
@tavle
def T6b():
    def f(c, t):
        y = 190; u = A(t, 16.42, 17.17); e = math.exp(-7 * max(0, t - 17.17)) * math.cos(26 * max(0, t - 17.17)) if t > 17.17 else 0; seng(c, 0, y + 12 * e, 500)
        x = mix(-420, -30, u); yy = mix(-60, y - 112, u) - 300 * math.sin(math.pi * min(1, u * 1.02)) * .9; rot = mix(0, 270, blod(u)); 
        if u > 0:
            if u < 1: c.save(); c.translate(x, yy); c.rotate(rot); mand(c, 0, 105, 230, dict(loeb(.2), t=20)); c.restore()
            else: c.save(); c.translate(176, y - 92 + 16 * e); c.rotate(-90); mand(c, 0, 0, 300, dict(staa(), hl=(-6, -40), hr=(6, -44), fl=(-3, 0), fr=(3, 0))); c.restore()
        if t > 17.17: tekst(c, 'Z', 40 + 60 * (t - 17.2), -120 - 160 * (t - 17.2), 110)
    return _F('hotel', 760, 640, BLAA, f, ekstra=hvidfelt(630, 510), seed=12, rand=260)
def lys6(t): m = 1 - .96 * g_(t, 17.28, 17.38); return Lys(f32((.13, .13, .17)) * m, f32((.34, .28, .22)) * m, (-.5, -.3, .8), lygte=lyg(-120, -40, 620, .34 * m), glans=.05, bund=(.05, .04, .03)), m
def s6(t):
    K = kam(t, 1.0, 1.06, 14.5, 16.3, stoed=[(15.61, .9)]); ly, m = lys6(t); L = bag('by', t - 14.4, K); hovedskilt(L, T6(), t, ly, K, yaw=5)
    if t > 15.5: k = A(t, 15.50, 15.61); e = math.exp(-6 * max(0, t - 15.61)) * math.sin(22 * max(0, t - 15.61)); _ipren().tegn(L, ly.med(himmel=(.42, .40, .46)), K, 600, mix(2150, 1350, ud(k)), rot=-7 + 5 * e, sk=1.)
    return L
@functools.lru_cache(1)
def _ipren(): return Ting(f'{ROD}/ting/ipren.png', 640)
@functools.lru_cache(1)
def _cillit(): return Ting(f'{ROD}/ting/cillit.png', 430)
def s6b(t):
    K = kam(t, 1.06, 1.12, 16.3, 17.4, stoed=[(17.17, .9)]); ly, m = lys6(t); L = bag('by', t - 14.4, K, m); hovedskilt(L, T6b(), t, ly, K, yaw=-4)
    if t < 16.62: k = ind(A(t, 16.3, 16.62)); _ipren().tegn(L, ly.med(himmel=(.42, .40, .46)), K, 600, mix(1350, 2300, k), rot=-7 + 30 * k)
    return L
# ============================================================ 7. KLOKKEN
def klok(t):
    """hvad P-skiven står på: 4 på ordet FIRE, og så løber dagen til 2:57"""
    return mix(2.6, 4., ud(A(t, 17.9, 18.6))) if t < 18.75 else 4 + 10.95 * blod(A(t, 18.95, 20.03))
@tavle
def T7():
    def b(c, t):
        c.drawPath(firkant(760, 760, 36), P(HVID)); c.drawPath(firkant(742, 742, 28), P(BLAA)); c.drawPath(rund(318), P(HVID)); h = klok(t)
        for i in range(48): a = math.radians(i * 7.5 - 90); r0 = 300 if i % 4 else 288; c.drawLine(r0 * math.cos(a), r0 * math.sin(a), 312 * math.cos(a), 312 * math.sin(a), P(BLAA, 1, 4 if i % 4 else 8, False))
        for i in range(1, 13): a = math.radians(i * 30 - 90); paa = abs((h - i + 6) % 12 - 6) < .5; tekst(c, str(i), 246 * math.cos(a), 246 * math.sin(a) + 27, 76, ROED if paa else BLAA)
    def f(c, t):
        h = klok(t); a = h * 30; c.save(); c.rotate(a); q = mm._sti((0, -196), (-40, -128), (-15, -128), (-15, 44), (15, 44), (15, -128), (40, -128)); q.close(); c.drawPath(q, P(ROED)); c.drawPath(q, P(ROED, 1, 6)); c.restore(); c.drawCircle(0, 0, 26, P(SORT)); v = math.radians(a - 90); fart = 1. if 18.95 < t < 20.05 or 17.9 < t < 18.6 else 0.; r = 150
        x, y = r * math.cos(v), r * math.sin(v); c.save(); c.translate(x, y); c.rotate(a + 90); p = loeb(t * 2.6) if fart else dict(boks_vent(t), t=14); p.update(hl=(20, -56), hr=(22, -50)); c.restore(); c.save(); c.translate(-math.cos(v) * 8, 0); mand(c, x - 60 * math.cos(v + .5) * 0 - 58, y + 78, 190, p); c.restore()
    return Plade('pskive', 760, 760, firkant(760, 760, 36), b, f, seed=13, snavs=.26)
def s7(t):
    dag = blod(A(t, 18.95, 19.9)); v = mix(-1.25, .75, A(t, 18.95, 20.2)); K = kam(t, 1.02, 1.08, 17.4, 20.3, stoed=[(18.62, .7), (20.03, .7)]); L = bag('mark', (t - 17.4) * (1. if t < 18.95 else 1.25), K, mix(.045, 1., dag), mix(f32((.75, .85, 1.25)), f32((1, 1, 1)), dag)); op = blod(A(t, 17.42, 17.62)); ly = lysmix(KOLD.med(lygte=lyg(mix(-500, 0, A(t, 17.4, 18.2)), 0, 560, 1.0 * op)), DAG.med(retning=None, blad=0.), dag) if False else None
    n = KOLD; d = DAG; ly = Lys(mix(n.himmel, d.himmel, dag), mix(n.sol, d.sol, dag), (math.sin(v), -.62, max(.25, math.cos(v))), lygte=lyg(mix(-520, 0, A(t, 17.4, 18.1)), 0, 560, .95 * op * (1 - dag)), bund=(.08, .07, .05), glans=.05); return hovedskilt(L, T7(), t, ly, K, yaw=mix(6, -5, A(t, 17.4, 20.3)))
# ============================================================ 8. DET SAMME / TJENE
@tavle
def T8():
    def b(c, t): c.drawPath(rund(385), P(HVID)); c.drawPath(rund(372), P(BLAA))
    def f(c, t):
        rot = (t - 20.3) * 330
        for i in range(3):
            c.save(); c.rotate(rot * .34 + i * 120); s = skia.Path(); s.addArc(skia.Rect.MakeLTRB(-268, -268, 268, 268), -86, 66); c.drawPath(s, P(HVID, 1, 58, False)); v = math.radians(-20); q = [(268 + 66, 0), (268 - 66, 0), (268, 92)]; w = mm._sti(*[(x * math.cos(v) - y * math.sin(v), x * math.sin(v) + y * math.cos(v)) for x, y in q]); w.close(); c.drawPath(w, P(HVID)); c.restore()
        c.save(); c.rotate(-90 + 24 * math.sin(t * 2)) if False else None; mand(c, -4, 134, 262, loeb(t * 2.1), farve=HVID); c.restore()
    return Plade('d12', 770, 770, rund(385), b, f, seed=14, snavs=.30)
@tavle
def T8b():
    f_ = '%s/../../ting/maerker/foto/moent-20kr.webp' % os.path.dirname(os.path.realpath(__file__))
    return Plade('moent', 720, 720, rund(356), lambda c, t: (c.drawPath(rund(360), P(hx('#b8923a'))), saet(c, f_, 0, 0, 722)), None, seed=15, snavs=.06, folie=0., tyk=26, bagside=False)
def s8(t): K = kam(t, 1.04, 1.08, 20.3, 21.8); return hovedskilt(bag('rund', t - 20.2, K), T8(), t, DAG.med(himmel=(.5, .54, .6), sol=(.75, .72, .65), blad=0.), K, yaw=3)
MOENT = Lys((.42, .40, .38), (1.5, 1.25, .9), (-.45, -.5, .74), glans=.10, bund=(.20, .14, .06))
def s8b(t):
    K = kam(t, 1.06, 1.10, 21.8, 23.1, stoed=[(22.20, .5), (22.88, .9)]); L = bag('rund', t - 20.2, K); y = 1040; g = 0.; yaw = (1 - ud(A(t, 21.85, 22.88))) * -720; stolpe(L, MOENT, K, 540, 900, 2300)
    for i in range(9):          # småmønter, der falder bagved
        r = np.random.default_rng(i + 5); s0 = 22.0 + i * .11; u = t - s0
        if u > 0: tegn(L, T8b(), t, MOENT, K, 120 + 105 * i + r.normal(0, 20), -80 + 900 * u + 900 * u * u, yaw=u * 620 + 50 * i, pitch=20 * math.sin(u * 7 + i), rul=40 * i, s=.17 + .05 * (i % 3))
    e = math.exp(-6 * max(0, t - 22.88)) * math.sin(24 * max(0, t - 22.88)); return hovedskilt(L, T8b(), t, MOENT, K, yaw=yaw, pitch=8 * e, st=False)
# ============================================================ 9. DOKTOR / HOLDE TILBAGE
def doktor(c, x, y, h, p, f=SORT, spejl=1):
    def g(c, q): c.drawArc(skia.Rect.MakeLTRB(q['sk'][0] - 6, q['sk'][1] - 8, q['sk'][0] + 7, q['sk'][1] + 17), -20, 220, False, P(HVID, 1, 2.2)); c.drawCircle(q['sk'][0] + 5, q['sk'][1] + 17, 3.2, P(HVID)); c.drawCircle(q['ho'][0] + 3, q['ho'][1] - 8, 4.2, P(HVID)); c.drawCircle(q['ho'][0] + 3, q['ho'][1] - 8, 2., P(f))
    k = skia.Path(); mand(c, x, y, h, p, spejl, f, for_=g); s = h / 100.; q = mm._sti((x - 11 * s, y - 50 * s), (x + 11 * s, y - 50 * s), (x + 14 * s, y - 22 * s), (x - 14 * s, y - 22 * s)); q.close(); c.drawPath(q, P(f)); c.drawPath(q, P(f, 1, 5))
@tavle
def T9():
    def f(c, t):
        tal = math.sin(2 * math.pi * fase(t, .5)); seng(c, 122, 250, 300); c.save(); mand(c, 60, 224 + 60, 300, dict(sidde(), h=(0, -42), fl=(24, -4), fr=(28, -2), t=-6, n=12 + 4 * tal, hl=(16, -50), hr=(12, -48))) ; c.restore()
        doktor(c, -168, 250, 330, dict(staa(), hr=(26, -66 - 4 * tal), hl=(8, -48), al=1, ar=1, n=4 + 3 * tal, t=3)); tekst(c, 'H', -170, -150, 160, ROED) if False else None
    def e(c, t): hvidfelt(640, 500)(c, t)
    def b(c, t): c.drawPath(firkant(770, 800, 34), P(HVID)); c.drawPath(firkant(752, 782, 26), P(BLAA)); c.save(); c.translate(0, 98); c.drawPath(firkant(650, 520, 16), P(HVID)); c.restore(); tekst(c, 'LÆGE', 0, -222, 170, HVID)
    return Plade('laege', 770, 800, firkant(770, 800, 34), b, lambda c, t: (c.save(), c.translate(0, 82), f(c, t), c.restore()), seed=16, snavs=.28)
@tavle
def T9b():
    a, b_2, d = trekant(880, -1), trekant(880, -1, ind_=7), trekant(880, -1, ind_=80, r=30)
    def b(c, t): c.drawPath(a, P(HVID)); c.drawPath(b_2, P(ROED)); c.drawPath(d, P(HVID))
    def f(c, t):
        k = blod(A(t, 25.05, 25.5)); r = 4 * math.sin(34 * t) * (1 - k); x = mix(118, 20, k) + r; mand(c, x, 60, 262, dict(loeb(t * 2.0 * (1 - k) + .1), t=mix(34, -16, k), hl=(26, -60), hr=(-22, -66), ar=1)); doktor(c, x - 172 + 20 * k, 60, 262, dict(staa(), h=(-6, -43), t=-18, fl=(12, 0), fr=(20, 0), hl=(24, -68), hr=(26, -62), al=1, ar=1))
        c.drawLine(x - 118 + 20 * k, 60 - 2.62 * 63, x - 52, 60 - 2.62 * 66, P(SORT, 1, 8))
    return Plade('b11', 880, 880 * math.sqrt(3) / 2, a, b, f, seed=17, snavs=.36)
def s9(t): K = kam(t, 1.03, 1.08, 23.1, 24.6); ly = AFT; return hovedskilt(bag('aften', t - 23.0, K), T9(), t, ly, K, yaw=5)
def s9b(t): K = kam(t, 1.06, 1.11, 24.6, 25.8); L = hovedskilt(bag('aften', t - 23.0, K), T9b(), t, AFT, K, yaw=-4 - 5 * blod(A(t, 25.1, 25.5))); undertavle(L, '12 TIMERS HVILE', t, 25.10, AFT, K, b=620); return L
# ============================================================ 10. BAKSPEJL / SE TILBAGE
@tavle
def T10():
    def b(c, t):
        c.drawPath(rund(385), P(HVID))
        for i in range(16): s = skia.Path(); s.addArc(skia.Rect.MakeLTRB(-352, -352, 352, 352), i * 22.5, 11.25); c.drawPath(s, P(ROED, 1, 66, False))
        c.drawPath(rund(314), P((.12, .12, .13)))
    return Plade('spejl', 770, 770, rund(385), b, None, seed=18, snavs=.30, tyk=40)
@functools.lru_cache(1)
def _duo(): a = cv2.imread(f'{ROD}/rap/duo.png', cv2.IMREAD_UNCHANGED); a = a[:-5, 5:-5]; return a[..., :3].astype(f32)[..., ::-1] / 255, a[..., 3].astype(f32) / 255
@functools.lru_cache(1)
def _kugle():
    """det runde trafikspejl krummer billedet: hvor hvert punkt i spejlet kigger hen"""
    n = 640; y, x = np.mgrid[0:n, 0:n].astype(f32); x, y = (x - n / 2) / (n / 2), (y - n / 2) / (n / 2); r = np.hypot(x, y); k = np.where(r < 1, (np.tan(np.clip(r, 0, .999) * 1.02) / 1.62), 0) / np.maximum(r, 1e-3); return x * k, y * k, np.clip((1 - r) * n / 2, 0, 1).astype(f32), r
def spejlbillede(t):
    X, Y, a, r = _kugle(); F_ = _film('natvej'); B_ = lin(F_[int(kl(round((t - 25.7) * 45), 0, len(F_) - 1))]) * 1.5 + f32((.012, .014, .02)); h, w = B_.shape[:2]; L = cv2.remap(B_, (w / 2 - X * w * .72).astype(f32), (h * .50 + Y * w * .72).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    D, da = _duo(); dh, dw = da.shape; z = mix(1.62, 1.22, blod(A(t, 25.8, 27.5))); mx, my = (.5 - X * .5 * 1.0 * z) * dw, (.47 + Y * .5 * dw / dh * z) * dh; q = cv2.remap(D, mx.astype(f32), my.astype(f32), cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); qa = cv2.remap(da, mx.astype(f32), my.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); L = L * (1 - qa[..., None]) + (q ** 2.2) * f32((.92, .98, 1.08)) * 1.65 * qa[..., None]
    g = np.exp(-(((X + .42) / .20) ** 2 + ((Y + .40) / .09) ** 2)) * .16; return L * (1 - .45 * r ** 4)[..., None] + g[..., None] * f32((.8, .9, 1.1)), a
class _S:                       # spejlglasset som en plade, så det følger rammen
    w = H = 640
def glas(L, t, K, x, y, yaw, pitch, rul, s): I, a = spejlbillede(t); p = _S(); M = _hom_(p, x, y, yaw, pitch, rul, s * (628 / 640) * Q, -4, K); _ram_(L, I, a, M)
from skilt import _hom as _hom_, _ram as _ram_
def s10(t):
    K = kam(t, 1.02, 1.12, 25.8, 27.5); ly = KOLD.med(himmel=(.085, .095, .12), lygte=lyg(120, 80, 520, .75 + .25 * math.sin(t * 5))); L = bag('lygter', t - 25.7, K, .8); f = ind(A(t, 27.06, 27.5)); y, rul = midt(T10()) + 1500 * f, 70 * f; sk = maal(T10()); yaw = -8 + 10 * A(t, 25.8, 27.0); stolpe(L, ly, K, 540, 800, 2300); tegn(L, T10(), t, ly, K, 540, y, yaw + G.yaw, 0, rul, sk); 
    if abs(yaw + G.yaw) < 88: glas(L, t, K, 540, y, yaw + G.yaw, 0, rul, sk)
    return L
@tavle
def T10b():
    def b(c, t): c.drawPath(rund(385), P(HVID)); c.drawPath(rund(378), P(ROED)); c.drawPath(rund(306), P(HVID))
    def f(c, t):
        k = blod(A(t, 27.55, 28.05)); s = skia.Path(); s.moveTo(108, 218); s.lineTo(108, -60); s.arcTo(skia.Rect.MakeLTRB(-108, -176, 108, 40), 0, -180, False); s.lineTo(-108, 60); m = skia.PathMeasure(s, False); u = skia.Path(); ln = m.getLength() * k; m.getSegment(0, ln, u, True); c.drawPath(u, P(SORT, 1, 62, False)); po = m.getPosTan(ln)
        if po and k > .05: (px, py), (tx, ty) = (po[0].fX, po[0].fY), (po[1].fX, po[1].fY); q = mm._sti((px - ty * 84, py + tx * 84), (px + ty * 84, py - tx * 84), (px + tx * 104, py + ty * 104)); q.close(); c.drawPath(q, P(SORT))
        z = ud(A(t, 28.33, 28.45))
        if z > 0: a = 272; c.drawLine(-a * .72, -a * .72, -a * .72 + 2 * a * .72 * z, -a * .72 + 2 * a * .72 * z, P(ROED, 1, 60, False))
    return Plade('uvend', 770, 770, rund(385), b, f, seed=19, snavs=.36)
def s10b(t): K = kam(t, 1.04, 1.10, 27.4, 28.7, stoed=[(28.45, 1.)]); ly = KOLD.med(lygte=lyg(120, 80, 560, 1.05)); k = A(t, 27.42, 27.62); return hovedskilt(bag('lygter', t - 25.7, K, .8), T10b(), t, ly, K, yaw=4 + 86 * (1 - ud(k)), st=True)
# ============================================================ 11. KNOKLE / 'PAGNEN
@tavle
def T11():
    def f(c, t):
        o = 31.47; per = .5 if t < 30.75 else 1.; bh = 150 + 8 * (t - 28.7); y = 262
        if t < 31.05: graver(c, t, bx=138, bb=226, bh=bh, per=per, stop=30.74)
        else:
            k = blod(A(t, 31.05, 31.4)); bunke(c, 138, y, 226, bh); mand(c, -62, y, 290, bland(mm._g0, jubel(fase(t)), k))
        r = np.random.default_rng(3); n = 34
        if t > 30.60:          # boblerne op af jorden
            for i in range(n):
                s0 = 30.62 + r.random() * 1.5; u = t - s0; x = 120 + r.normal(0, 60); q = r.uniform(9, 28)
                if u > 0: c.drawCircle(x + 18 * math.sin(u * 5 + i), y - bh * .8 - 330 * u, q, P(HVID)); c.drawCircle(x + 18 * math.sin(u * 5 + i), y - bh * .8 - 330 * u, q, P(SORT, 1, 5))
        if t > 31.22:          # flasken skyder op
            k = min(1.08, hop((t - 31.22) * 1.6)); c.save(); c.translate(120, y - bh * .55 - 215 * k); c.rotate(8 + 3 * math.sin(t * 9)); s = skia.Path(); s.moveTo(-17, -150); s.lineTo(17, -150); s.cubicTo(17, -90, 50, -70, 50, -20); s.lineTo(50, 150); s.lineTo(-50, 150); s.lineTo(-50, -20); s.cubicTo(-50, -70, -17, -90, -17, -150); s.close(); c.drawPath(s, P((1, 1, 1), 1, 12)); c.drawPath(s, P(hx('#12351f'))); c.drawRect(skia.Rect.MakeXYWH(-19, -152, 38, 62), P(hx('#d8a93a'))); c.drawRect(skia.Rect.MakeXYWH(-50, 16, 100, 84), P(hx('#f3ead2'))); _moet(c, 0, 58, 84); c.restore()
    return a39('t11', f, seed=20, snavs=.42, rand=260)
def _moet(c, x, y, b):
    import maerker; maerker.logo(c, 'moet', x, y, b, skygge=None)
def skum(L, t, t0, x, y, ly, K, n=150, seed=1, farve=(1, .96, .86)):
    """dråber, der sprøjter op og ud mod kameraet"""
    u = t - t0
    if not 0 < u < 1.3: return L
    r = np.random.default_rng(seed); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); M = K.m()
    for i in range(n):
        d = r.random() * .22; q = u - d; a = r.normal(-math.pi / 2, .42); v = r.uniform(500, 1500); s = r.uniform(3, 13)
        if q > 0: px, py = x + v * math.cos(a) * q, y + v * math.sin(a) * q + 1500 * q * q; px, py = M[0] @ (px, py, 1), M[1] @ (px, py, 1); c.drawLine(px, py, px - v * math.cos(a) * .02, py - (v * math.sin(a) + 3000 * q) * .02, P(farve, .85, s * (1 + q)))
    q = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; al = cv2.GaussianBlur(q[..., 3], (0, 0), 1.4); return L * (1 - al[..., None]) + al[..., None] * f32(farve) * (ly.himmel * 1.2 + ly.sol + (ly.lygte[3] * .8 if ly.lygte else 0))
def s11(t):
    K = kam(t, 1.03, 1.12, 28.7, 31.8, stoed=[(30.74, .6), (31.47, 1.)]); f = 1.2 + .5 * math.sin(t * 2.1); ly = KOLD.med(lygte=lyg(mix(-500, 60, A(t, 28.6, 29.5)), 90, 520, f)); L = hovedskilt(bag('natvej', t - 28.6, K), T11(), t, ly, K, yaw=4 - 6 * A(t, 28.7, 31.7)); undertavle(L, '0 - 24', t, 30.01, ly, K, b=400); return skum(L, t, 31.45, 675, 830, ly, K)
# ============================================================ 12. SPAEN
@tavle
def T12():
    def b(c, t): c.drawPath(firkant(800, 760, 36), P(HVID)); c.drawPath(firkant(782, 742, 28), P(BLAA))
    def f(c, t):
        y0 = 40; sp = t < 33.05; tal = math.sin(2 * math.pi * fase(t, .5))
        for x, s, taler in ((-178, 1, sp), (178, -1, not sp)):
            mand(c, x, 262, 400, dict(sidde(), h=(0, -24), t=-10, n=8 + (5 * tal if taler else 0), hr=(30, -66) if taler else (24, -58), hl=(-20, -52), al=1, ar=1), s, HVID)
        for x, taler, s in ((-178, sp, 1), (178, not sp, -1)):          # glas i hånden
            gx, gy = x + s * 4 * (30 if taler else 24), 262 - 4 * (66 if taler else 58) - 6; q = mm._sti((gx - 15, gy - 62), (gx + 15, gy - 62), (gx + 5, gy - 10), (gx - 5, gy - 10)); q.close(); c.drawPath(q, P(HVID)); c.drawLine(gx, gy - 10, gx, gy + 22, P(HVID, 1, 6))
        if t < 33.1: tekst(c, '?', 0, -150 + 6 * tal, 260 * min(1, hop((t - 32.86) * 1.5)) if t > 32.86 else 1, HVID)
        # karret og vandet
        s = skia.Path(); s.moveTo(-330, y0 + 30)
        for i in range(61): x = -330 + i * 11; s.lineTo(x, y0 + 34 + 9 * math.sin(i * .5 + t * 6) + 5 * math.sin(i * .9 - t * 8))
        s.lineTo(330, 230); s.lineTo(300, 296); s.lineTo(-300, 296); s.lineTo(-330, 230); s.close(); c.drawPath(s, P(hx('#5fb4ea'))); c.drawPath(s, P(HVID, 1, 14)); r = np.random.default_rng(2)
        for i in range(46):
            f_ = (t * r.uniform(.6, 1.3) + r.random()) % 1; x = r.uniform(-300, 300); q = r.uniform(5, 17); y = mix(276, y0 + 10 - (120 if t > 33.5 and i % 2 else 0), f_)
            if t < 31.9 or t > 33.4 or i % 3 == 0: c.drawCircle(x + 6 * math.sin(f_ * 12 + i), y, q, P(HVID, .95, 5))
    return Plade('spa', 800, 760, firkant(800, 760, 36), b, f, seed=21, snavs=.22)
@functools.lru_cache(4)
def _dampen(z, i):
    T_ = stoej(270, 900, z / 2, 40 + i, 4); u = (.5 - .5 * np.cos(2 * np.pi * np.arange(900) / 900)).astype(f32)[:, None]; return T_ * u + np.roll(T_, 450, 0) * (1 - u)          # ingen søm, når den ruller rundt
def damp(L, t, st=.20, y0=900):
    """varm damp, der driver op"""
    a = np.zeros((480, 270), f32)
    for i, (z, v) in enumerate(((190, 60), (120, 95))): T_ = _dampen(z, i); q = int((t * v) % 900); a += np.roll(T_, -q, 0)[:480] * .5
    y = np.linspace(0, 1, 480)[:, None]; a = np.clip(a - .42, 0, 1) * 2.4 * np.exp(-((y - .62) / .24) ** 2); return L + (cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC) * st)[..., None] * f32((.85, .93, 1.))
def s12(t):
    K = kam(t, 1.03, 1.09, 31.7, 34.4, stoed=[(33.57, .5)]); v = 1. + .35 * math.exp(-5 * fase(t) * BEAT); ly = KOLD.med(himmel=(.07, .085, .12), sol=(.16, .20, .26), lygte=lyg(0, 120, 520, .95 * v, (.85, .97, 1.1))); L = hovedskilt(bag('bokeh', t - 31.7, K), T12(), t, ly, K, yaw=-4 + 5 * A(t, 31.7, 34.4)); return damp(L, t, .15)
# ============================================================ 13. TOPPEN / PLANEN
@tavle
def T13():
    def f(c, t):
        s = mm._sti((-252, 268), (252, 268), (252, 20)); s.close(); c.save(); c.clipPath(inde, True); c.drawPath(s, P(SORT)); c.restore(); tekst(c, '10%', -62, 92, 150, SORT)
        top = (0, -372 + 4); q = ud(A(t, 34.62, 35.02))
        if t < 35.50: p = bland(loeb(t * 2.2), jubel(fase(t)), A(t, 34.98, 35.10)); x, y = mix(-330, 0, q), mix(180, top[1], q); mand(c, x, y, 250, p)
        else: u = ind(A(t, 35.50, 35.95)); mand(c, mix(0, 300, u), mix(top[1], 150, u), 250, dict(sidde(), h=(-6, -14), t=-24, fl=(24, 4), fr=(30, 4), hl=(-22, -40), hr=(-26, -52)) if u > .02 else jubel(0))
    return _T('stigning', advarsel(False), f, seed=22, snavs=.34, rand=330)
@tavle
def T13b():
    def b(c, t): c.drawPath(firkant(800, 800, 34), P(SORT)); c.drawPath(firkant(786, 786, 28), P(GUL)); c.drawPath(firkant(762, 762, 20), P(SORT, 1, 8)); tekst(c, 'PLAN', 0, -238, 150, SORT)
    def f(c, t):
        c.drawLine(-190, 316, -190, 150, P(SORT, 1, 46, False)); c.drawLine(-190, 60, -190, -190, P((.35, .27, .02), 1, 46, False)); [c.drawLine(-240, y, -140, y + 60, P(ROED, 1, 22, False)) for y in (70,)]; c.drawLine(-240, 130, -140, 70, P(ROED, 1, 22, False)); k = blod(A(t, 36.3, 37.25)); s = skia.Path(); s.moveTo(-190, 190); s.lineTo(60, 190); s.arcTo(skia.Rect.MakeLTRB(-20, 30, 140, 190), 90, -180, False); s.lineTo(-20, 30); s.arcTo(skia.Rect.MakeLTRB(-90, -130, 70, 30), 90, 180, False); s.lineTo(230, -130); s.lineTo(230, 130); m = skia.PathMeasure(s, False); u = skia.Path(); l = m.getLength() * k; m.getSegment(0, l, u, True); c.drawPath(u, P(SORT, 1, 46)); po = m.getPosTan(l)
        if po: (px, py), (tx, ty) = (po[0].fX, po[0].fY), (po[1].fX, po[1].fY); q = mm._sti((px - ty * 58, py + tx * 58), (px + ty * 58, py - tx * 58), (px + tx * 78, py + ty * 78)); q.close(); c.drawPath(q, P(SORT))
    return Plade('plan', 800, 800, firkant(800, 800, 34), b, f, seed=23, snavs=.40)
SOL = Lys((.46, .36, .36), (1.35, .80, .42), (.42, .05, .75), glans=.07, bund=(.16, .11, .07))
def s13(t): z = blod(A(t, 34.4, 35.1)); K = kam(t, 1.0, 1.05, 34.3, 36, y=mix(150, -60, z) if t < 35.4 else mix(-60, 20, blod(A(t, 35.4, 36))), stoed=[(35.05, .8)]); return hovedskilt(bag('sol', t - 34.3, K), T13(), t, SOL, K, dy=(maal(T13()) - .69) * T13().h / 2, yaw=4, s=.69)
def s13b(t): K = kam(t, 1.04, 1.09, 36, 37.4, stoed=[(37.20, .5)]); return hovedskilt(bag('sol', t - 34.3, K), T13b(), t, SOL, K, yaw=-5)
# ============================================================ 14. RENT BORD / CILLIT BANG
@functools.lru_cache(1)
def _mudder():
    p = T14(); w, h = p.w, p.H; a = np.clip((stoej(w, h, 230, 61, 5) - .30) * 2.6, 0, 1) * (.55 + .45 * stoej(w, h, 26, 62, 3)); a = np.maximum(a, np.clip((stoej(w, h, 60, 63, 3) - .58) * 6, 0, 1) * .8); return (a * .95).astype(f32)
def rent(t, w, h):
    """hvor meget snavs der er tilbage: først det, armen når på bordet, og så det hele i ét strøg"""
    X, Y = _xy_(w, h); bo = np.clip(1 - np.abs(Y - 34) / 74, 0, 1) ** .4 * (X < mix(-420, 330, blod(A(t, 38.5, 39.0)))); k = 1 - .85 * bo * (t > 38.5); r = np.hypot(X - 330, Y + 160); return k * np.clip((r - 1500 * ud(A(t, 39.98, 40.20))) / 70 + (t < 39.98) * 5, 0, 1)
from skilt import _xy as _xy_
@tavle
def T14():
    def f(c, t):
        c.save(); c.translate(0, 26); w = P(HVID); q = mm._sti((-330, -64), (-245, -296), (-160, -64)); q.close(); 
        for y, b in ((-250, 74), (-190, 104), (-122, 136)): q = mm._sti((-238, y - 92), (-238 + b, y + 12), (-238 - b, y + 12)); q.close(); c.drawPath(q, w); c.drawPath(q, P(HVID, 1, 10))
        c.drawRect(skia.Rect.MakeXYWH(-254, -110, 32, 270), w); c.drawLine(-190, 8, 336, 8, P(HVID, 1, 34)); c.drawLine(-108, 14, -176, 214, P(HVID, 1, 30)); c.drawLine(236, 14, 304, 214, P(HVID, 1, 30)); c.drawLine(-210, 112, -80, 112, P(HVID, 1, 26)); c.drawLine(210, 112, 340, 112, P(HVID, 1, 26)); u = blod(A(t, 38.5, 39.0)); hx_ = mix(-150, 300, u)
        r = np.random.default_rng(6)          # alt det, der står på bordet, ryger ud over kanten
        for i, x in enumerate((-110, -30, 50, 130, 215)):
            fri_ = max(0., hx_ + 26 - x); v = max(0., t - (38.5 + .5 * (x + 150) / 450)); xx = x + fri_ if v <= 0 or fri_ < 1 else x + fri_ + 500 * v * (.5 + .1 * i); yy = -10 - 260 * v + 1500 * v * v if v > .12 else -10; c.save(); c.translate(xx, yy); c.rotate(v * 500 * (1 if i % 2 else -1)); [lambda: (c.drawRoundRect(skia.Rect.MakeXYWH(-15, -74, 30, 72), 6, 6, w), c.drawRect(skia.Rect.MakeXYWH(-7, -100, 14, 30), w)), lambda: (c.drawRoundRect(skia.Rect.MakeXYWH(-22, -50, 44, 48), 6, 6, w), c.drawCircle(26, -28, 13, P(HVID, 1, 7))), lambda: c.drawRoundRect(skia.Rect.MakeXYWH(-34, -26, 68, 24), 5, 5, w)][i % 3](); c.restore()
        mand(c, mix(-190, 214, u), 6, 262, dict(knae(), h=(-4, -26), t=mix(20, 34, u), hr=(34, -5), hl=(-16, -24), al=1, ar=1), farve=HVID) if False else None
        x = mix(-178, 40, u) if t < 39.1 else 40; p = dict(staa(), h=(-4, -46), t=mix(16, 40, math.sin(math.pi * A(t, 38.5, 39.05))), hr=(max(12, min(33, (hx_ - x) / 2.5)), -58 + 20 * 0), hl=(-10, -48), al=1, ar=1); c.restore(); c.save(); c.translate(0, 26)
        if t > 39.2: p = jubel(fase(t)) if t > 40.0 else staa()
        mand(c, x, 214, 330, p, farve=HVID); c.restore()
    p = _F('rast', 840, 700, BLAA, f, seed=24, snavs=.2, rand=240); p.ekstra = lambda t: _mudder() * rent(t, p.w, p.H); return p
def s14(t):
    K = kam(t, 1.02, 1.09, 37.4, 40.2, stoed=[(38.66, .4), (40.01, 1.3)]); ly = DAG.med(himmel=(.36, .42, .40), sol=(1.05, 1.0, .82)); L = bag('park', t - 37.3, K); hovedskilt(L, T14(), t, ly, K, yaw=-4 + 3 * A(t, 37.4, 40)); undertavle(L, 'RENT BORD', t, 38.66, ly, K, b=520)
    if t > 39.35: k = ud(A(t, 39.38, 39.66)); e = math.exp(-8 * max(0, t - 40.0)) * math.sin(30 * max(0, t - 40.0)) if t > 40 else 0; _cillit().tegn(L, ly.med(himmel=(.5, .54, .54)), K, mix(1400, 850, k) + 40 * e, 1205, rot=-12 - 9 * e, sk=1.05)
    if t > 39.66: L = spray(L, t, 39.70, 665, 860, ly); 
    if t > 39.98: L = L * (1 + 1.6 * math.exp(-11 * (t - 39.98)))
    return L
def spray(L, t, t0, x, y, ly):
    """fin tåge ud af dysen mod venstre"""
    u = t - t0
    if not 0 < u < .75: return L
    r = np.random.default_rng(int(t * 30)); a = np.zeros((H // 4, W // 4), f32); n = 900; v = r.random(n) ** .6; an = r.normal(math.pi, .24, n); R_ = v * 700 * min(1, u / .12); xs, ys = (x + R_ * np.cos(an)) / 4, (y + R_ * np.sin(an) + 60 * v) / 4
    for i, j, q in zip(xs, ys, v): cv2.circle(a, (int(i), int(j)), 1 + int(2 * q), .5, -1)
    a = cv2.GaussianBlur(a, (0, 0), 2.2) * .9 * (1 - A(u, .35, .75)); a = cv2.resize(a, (W, H)); return L * (1 - .55 * np.clip(a, 0, 1))[..., None] + np.clip(a, 0, 1)[..., None] * .62 * (ly.himmel + ly.sol * .6)
# ============================================================ 15. KAGEN
TR = [40.52, b_(58), b_(59), 42.62]
def lag(t): return 1 + sum(k * min(1.06, hop((t - s) * 1.7)) for s, k in zip(TR[1:], (1, 2, 4)) if t >= s)
@tavle
def T15():
    def f(c, t):
        n = lag(t); y0, hh, b = 250, 92, 500; m = int(math.ceil(n - 1e-3)); r = np.random.default_rng(1)
        for i in range(m):
            k = min(1, n - i); y = y0 - (i + 1) * hh + (1 - k) * hh * .8; bb = b * (1 - .012 * i); c.save(); c.translate(0, y); c.drawRoundRect(skia.Rect.MakeXYWH(-bb / 2, 0, bb, hh - 6), 16, 16, P(hx('#e9b763'))); c.drawRect(skia.Rect.MakeXYWH(-bb / 2 + 2, hh * .36, bb - 4, hh * .17), P(hx('#b3202b'))); s = skia.Path(); s.moveTo(-bb / 2, 26)
            s.lineTo(-bb / 2, 6)
            s.lineTo(bb / 2, 6)
            for j in range(9): x = bb / 2 - j * bb / 9; s.quadTo(x - bb / 36, 44 + 12 * ((i * 7 + j * 5) % 3), x - bb / 18, 24); s.quadTo(x - bb / 12, 14, x - bb / 9, 26)
            s.close(); c.drawPath(s, P(hx('#fbf6ea'))); tekst(c, '%d.' % (i + 1), 0, hh - 16, 46, SORT); c.restore()
        y = y0 - n * hh; mand(c, 0, y, 230, jubel(fase(t)) if t > 42.3 else forfra((-40, -76 - 5 * math.sin(t * 9)), (40, -76 + 5 * math.sin(t * 9))))
    return _F('kage', 720, 640, BLAA, f, ekstra=hvidfelt(610, 530), seed=25, rand=560)
def s15(t):
    n = lag(t); op = -max(0, (n - 3.4) * 92 * .92); K = kam(t, 1.0, 1.0, 40.2, 43, y=op, stoed=[(s, .5) for s in TR[1:]] + [(42.77, .8)]); ly = DIS.med(himmel=(.55, .60, .68), sol=(.42, .42, .42)); L = bag('blok', t - 40.1, K); hovedskilt(L, T15(), t, ly, K, yaw=4 - 6 * A(t, 40.2, 43.1)); 
    if t > 41.4: undertavle(L, '1000 KR. PR. LAG', t, 41.47, ly, K, b=600)
    return L
# ============================================================ 16. LOLLAND -> SKAGEN / KNOKLET
@tavle
def T16():
    p_, pl = danmark(); rt = [(11.35, 54.72), (11.75, 54.85), (11.95, 55.10), (11.9, 55.45), (11.15, 55.35), (10.8, 55.33), (10.3, 55.42), (9.75, 55.52), (9.6, 55.85), (9.9, 56.15), (10.0, 56.5), (9.9, 57.0), (10.25, 57.35), (10.58, 57.72)]
    s = skia.Path(); q = [pl(*r) for r in rt]; s.moveTo(*q[0]); 
    for a, b in zip(q[1:], q[2:] + [q[-1]]): s.quadTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    me = skia.PathMeasure(s, False)
    def b(c, t):
        c.drawPath(firkant(900, 800, 34), P(HVID)); c.drawPath(firkant(882, 782, 26), P(BLAA)); c.save(); c.translate(-96, 10); c.drawPath(p_, P(HVID)); c.restore()
        for i, (e, n, y) in enumerate((('E45', 'Skagen', -250), ('E47', 'Lolland', 246))): c.drawRoundRect(skia.Rect.MakeXYWH(196, y - 92, 136, 66), 9, 9, P(HVID)); c.drawRoundRect(skia.Rect.MakeXYWH(201, y - 87, 126, 56), 7, 7, P(GROEN)); tekst(c, e, 264, y - 42, 52, HVID); tekst(c, n, 272, y + 50, 86, HVID)
    def f(c, t):
        k = blod(A(t, 43.60, 44.36)); c.save(); c.translate(-96, 10); u = skia.Path(); l = me.getLength() * k; me.getSegment(0, l, u, True); c.drawPath(u, P(ROED, 1, 17)); po = me.getPosTan(l); c.drawCircle(*q[0], 15, P(ROED)); (x, y), tx = (po[0].fX, po[0].fY), po[1].fX; mand(c, x, y + 4, 128, loeb(t * 2.6) if 0 < k < 1 else jubel(fase(t)) if k == 1 else staa(), 1 if tx > -.1 or k in (0, 1) else -1); c.restore()
    return Plade('e47', 900, 800, firkant(900, 800, 34), b, f, seed=26, snavs=.24)
@tavle
def T16b():
    def f(c, t):
        for bx, bb, bh in ((166, 330, 470), (262, 170, 210), (50, 230, 170)): bunke(c, bx, 262, bb, bh)
        mand(c, -128, 262, 270, grav(fase(t, .5)), bag=skovl()); jord(c, t, -60, 60, 190, -120, 40, per=.5)
    return a39('t16', f, seed=27, snavs=.56, rand=300)
def s16(t): K = kam(t, 1.0, 1.05, 43.1, 44.7, stoed=[(44.36, .6)]); ly = DAG.med(blad=0., himmel=(.44, .48, .54)); L = bag('motorvej', t - 43.0, K); stolpe(L, ly, K, 250, 900, 2300); stolpe(L, ly, K, 830, 900, 2300); return hovedskilt(L, T16(), t, ly, K, yaw=-4, st=False)
def s16b(t): K = kam(t, 1.04, 1.12, 44.7, 45.7, stoed=[(44.80, .8)]); ly = SOL.med(himmel=(.40, .38, .33), retning=None) if False else Lys((.40, .38, .33), (1.1, .85, .55), (-.6, -.2, .7), bund=(.12, .09, .05), glans=.06); L = bag('alle', t - 44.6, K); hovedskilt(L, T16b(), t, ly, K, yaw=4); undertavle(L, 'HELE DAGEN', t, 45.27, ly, K); return L
# ============================================================ 17. GULD OG DIAMANTER
@tavle
def T17():
    def b(c, t): c.drawPath(rund(385), P(HVID)); c.drawPath(rund(372), P(BLAA))
    def f(c, t):
        kv = dict(forfra((-17, -48), (17, -48) if t < 47.5 else (30, -68)), kjole=1, haar=1); g = A(t, 47.45, 47.62); mand(c, 128, 236, 400, kv, -1, HVID); u = A(t, 46.0, 46.75); x = mix(-420, -138, ud(u)); p = gaa(u * 2.4) if u < 1 else bland(forfra(), knae(8), blod(A(t, 46.9, 47.4))) if t > 46.9 else forfra(); mand(c, x, 236, 400, p, 1, HVID)
        if g > 0: k = min(1.05, hop((t - 47.45) * 1.8)); r = 34 * k; X, Y = x + 104, 236 - 296; q = mm._sti((X, Y - r), (X + r, Y), (X, Y + r), (X - r, Y)); q.close(); c.drawPath(q, P(HVID)); c.save(); c.translate(X, Y); c.scale(.74, .74); c.translate(-X, -Y); c.drawPath(q, P(GUL)); c.restore()
    return Plade('d22', 770, 770, rund(385), b, f, seed=28, snavs=.26)
@tavle
def T17d():
    a, i, d = rude(430, 46), rude(414, 40), rude(300, 28)
    return Plade('b16', 860, 860, a, lambda c, t: (c.drawPath(a, P(SORT)), c.drawPath(i, P(HVID)), c.drawPath(d, P(SORT, 1, 10)), c.drawPath(d, P(GUL))), None, seed=29, snavs=.12, tyk=14)
def glimt(L, x, y, r, a, rot=0.):
    """stjerneglimt som i en linse"""
    if a <= 0: return L
    S_ = skia.Surface(int(2 * r), int(2 * r)); c = S_.getCanvas(); c.clear(0); c.translate(r, r); c.rotate(rot)
    for v, l, w in ((0, 1, .030), (90, 1, .030), (45, .45, .02), (135, .45, .02)): c.save(); c.rotate(v); q = mm._sti((-r * l, 0), (0, -r * w), (r * l, 0), (0, r * w)); q.close(); c.drawPath(q, P((1, 1, 1))); c.restore()
    q = S_.toarray()[..., 3].astype(f32) / 255; q = q + .8 * cv2.GaussianBlur(q, (0, 0), r * .05) + 1.2 * cv2.GaussianBlur(q, (0, 0), r * .14); h, w = q.shape; x0, y0 = int(x - w / 2), int(y - h / 2); u0, v0, u1, v1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if u1 > u0 and v1 > v0: L[v0:v1, u0:u1] += (q[v0 - y0:v1 - y0, u0 - x0:u1 - x0] * a)[..., None] * f32((1.6, 1.45, 1.1))
    return L
HOOK = KOLD.med(himmel=(.075, .080, .10), lygte=lyg(40, 40, 560, 1.15))
def s17(t):
    st = [(45.74, 1.2), (47.92, 1.)]; K = kam(t, 1.02, 1.08, 45.7, 48.6, stoed=st); L = bag('natvej', t - 42.4, K); d = A(t, 47.70, 47.95); ly = HOOK.med(lygte=lyg(40, 40, 560, 1.1 + 1.2 * math.exp(-5 * max(0, t - 45.73)))); hovedskilt(L, T17(), t, ly, K, yaw=-4)
    if d > 0:
        e = max(0, t - 47.95); sk = min(1.03, mix(.12, 1., ind(d) if d < 1 else 1)); tegn(L, T17d(), t, HOOK.med(sol=(.9, .7, .35), lygte=lyg(300 * math.sin(e * 3), -60, 460, 2.0)), K, mix(500, 540, d), mix(960, 1040, d), yaw=(1 - ud(d)) * -300 + 14 * math.sin(e * 5) * math.exp(-1.5 * e), rul=0, s=sk * .87)
        for i, (x, y) in enumerate(((330, 860), (740, 1200), (560, 720))): s0 = 47.98 + .16 * i; L = glimt(L, x, y, 330, math.exp(-((t - s0 - .08) / .09) ** 2), 20 * i + 40 * e)
    return L
GU = [50.08 + .1786 * i for i in range(7)]
@tavle
def T17b():
    r = np.random.default_rng(12); K_ = [(r.uniform(60, 240), r.uniform(150, 262), r.uniform(16, 40)) for _ in range(40)]
    def f(c, t):
        n = sum(t >= s for s in GU); el = [math.exp(-14 * (t - s)) for s in GU if t >= s]; v = 7 * math.sin(150 * t) * (max(el) if el else 0) if t > 49.9 else 2.5 * math.sin(120 * t) * (t > 49.3); x = -58
        def b(c, q): X, Y = (q['hl'][0] + q['hr'][0]) / 2, q['hr'][1]; c.drawLine(X - 13, Y, X + 13, Y, P(SORT, 1, 4.6)); c.drawRoundRect(skia.Rect.MakeXYWH(X - 7, Y - 2, 14, 27), 3, 3, P(SORT)); c.drawLine(X, Y + 22, X, Y + 47 - v * .15, P(SORT, 1, 4.4, False))
        bunke(c, 150, 262, 250, 118 + 9 * n); g = P(hx('#f0a818'))
        for i in range(n * 5): x_, y_, s = K_[i % 40]; s0 = GU[i // 5]; u = min(1, (t - s0) / .16); c.drawPath(_klump(mix(20, x_, u), mix(240, 262 - (262 - y_) * (1 - abs(x_ - 150) / 150), u) - 210 * math.sin(math.pi * u), s, i), g); c.drawPath(_klump(mix(20, x_, u), mix(240, 262 - (262 - y_) * (1 - abs(x_ - 150) / 150), u) - 210 * math.sin(math.pi * u), s, i), P(hx('#8a5c06'), 1, 4))
        mand(c, x, 262, 296, bor(v * .5), bag=b); [c.drawCircle(-58 + 62 + 40 * (i - 3) * (1 + 3 * (max(el) if el else 0)), 258 - abs(30 * math.sin(i * 7 + t * 40)), 6, P(SORT)) for i in range(7) if t > 49.3]
    return a39('t17b', f, seed=30, snavs=.40, rand=240)
def _klump(x, y, s, i): r = np.random.default_rng(i); return runding([(x + s * r.uniform(.75, 1.1) * math.cos(a), y + s * .8 * r.uniform(.75, 1.1) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]], s * .25)
def s17b(t):
    el = max([math.exp(-12 * (t - s)) for s in GU if t >= s] or [0]); K = kam(t, 1.04, 1.14, 48.6, 51.4, stoed=[(48.59, .8)] + [(s, .55) for s in GU]); L = bag('natvej', t - 42.4, K); gul = max(0, math.sin(2 * math.pi * (t / BEAT))) ** 3; ly = HOOK.med(himmel=f32((.07, .075, .09)) + f32((.55, .30, .03)) * gul * .5, lygte=[lyg(40, 60, 520, 1.0), lyg(100, 170, 210, 1.6 * el, (1., .8, .3))]); return hovedskilt(L, T17b(), t, ly, K, yaw=4 - 5 * A(t, 48.6, 51.4), rul=1.2 * el * math.sin(90 * t))
# ============================================================ 18. LIKE / FØLG / SKRIV
def _knap(navn, fig, seed, b=760, h=216):
    def bu(c, t): c.drawPath(firkant(b, h, 24), P(HVID)); c.drawPath(firkant(b - 16, h - 16, 18), P(BLAA)); c.save(); c.translate(-b / 2 + 128, 0); c.drawPath(firkant(172, 172, 14), P(HVID)); c.restore(); tekst(c, navn, 108, 57, 160, HVID)
    return Plade('knap' + navn, b, h, firkant(b, h, 24), bu, lambda c, t: (c.save(), c.translate(-b / 2 + 128, 0), fig(c, t), c.restore()), seed=seed, snavs=.22)
def tommel(c, t):
    c.save(); c.rotate(-10 * math.exp(-5 * fase(t) * BEAT)); c.drawRoundRect(skia.Rect.MakeXYWH(-64, -8, 28, 72), 6, 6, P(SORT)); s = skia.Path(); s.moveTo(-28, -4); s.lineTo(-4, -52); s.cubicTo(-2, -78, 28, -76, 24, -48); s.lineTo(18, -22); s.lineTo(52, -22); s.cubicTo(70, -20, 68, -2, 58, 2); s.cubicTo(68, 10, 64, 24, 54, 26); s.cubicTo(60, 36, 54, 46, 46, 47); s.cubicTo(48, 58, 40, 64, 30, 64); s.lineTo(-28, 64); s.close(); c.drawPath(s, P(SORT)); c.restore()
def foelg(c, t): mand(c, -22, 74, 150, gaa(t * 1.4)); k = 1 + .18 * math.exp(-6 * fase(t) * BEAT); c.save(); c.translate(52, -34); c.scale(k, k); c.drawCircle(0, 0, 27, P(ROED)); c.drawLine(-14, 0, 14, 0, P(HVID, 1, 8)); c.drawLine(0, -14, 0, 14, P(HVID, 1, 8)); c.restore()
def skriv(c, t):
    c.drawRoundRect(skia.Rect.MakeXYWH(-70, -58, 140, 88), 22, 22, P(SORT)); q = mm._sti((-34, 20), (-46, 66), (8, 24)); q.close(); c.drawPath(q, P(SORT)); [c.drawCircle(-34 + 34 * i, -14 - 10 * max(0, math.sin(t * 9 - i * .9)), 10, P(HVID)) for i in range(3)]
KN = {}
def knapper():
    if not KN: KN.update(a=_knap('LIKE', tommel, 31), b=_knap('FØLG', foelg, 32), c=_knap('SKRIV', skriv, 33))
    return KN['a'], KN['b'], KN['c']
def s18(t):
    K = kam(t, 1.02, 1.05, 51.4, 54.2, stoed=[(b_(72), 1.), (b_(73), .5), (b_(74), .5)]); L = bag('by', t - 48.6, K, .8); ly = Lys((.10, .10, .13), (.24, .20, .16), (-.5, -.3, .8), lygte=lyg(0, 0, 620, .95), glans=.05, bund=(.05, .04, .03)); stolpe(L, ly, K, 540, 676, 2300)
    for i, (p, y) in enumerate(zip(knapper(), (800, 1034, 1268))): s0 = b_(72 + i) - .02; k = d_(t, s0 - .10, s0 + .02); e = math.exp(-6 * max(0, t - s0)) * math.sin(26 * max(0, t - s0)); (tegn(L, p, t, ly, K, 540, y, yaw=88 * (1 - k) * (1 if i % 2 else -1) + 9 * e + G.yaw) if k > 0 else None)
    return L
# ============================================================ overgange
SC = [(-1, s1), (3.02, s2), (4.72, s2b), (5.95, s3), (8.86, s4), (10.45, s4b), (11.68, s5), (14.50, s6), (16.30, s6b), (17.40, s7), (20.30, s8), (21.85, s8b), (23.10, s9), (24.64, s9b), (25.82, s10), (27.42, s10b), (28.72, s11), (31.74, s12), (34.42, s13), (36.05, s13b), (37.42, s14), (40.26, s15), (43.10, s16), (44.68, s16b), (45.73, s17), (48.58, s17b), (51.36, s18), (54.12, s1), (99, None)]
OV = {3.02: ('drej', .17, 90), 4.72: ('drej', .13, 0), 5.95: ('lastbil', .26, 'netto'), 8.86: ('snur', .15, 0), 11.68: ('whip', .13, 1), 14.50: ('whip', .13, -1), 16.30: ('drej', .12, 0), 20.30: ('snur', .12, 0), 21.85: ('drej', .10, 0), 23.10: ('ned', .13, 1), 24.64: ('drej', .12, 0), 25.82: ('lastbil', .24, 'dsb'), 28.72: ('drej', .14, 120), 31.74: ('bobler', .24, 0), 34.42: ('ned', .15, -1), 36.05: ('drej', .12, 0), 37.42: ('mudder', .17, 0), 40.26: ('blank', .16, 0), 43.10: ('ned', .13, -1), 44.68: ('zoom', .11, 0), 45.73: ('blitz', .10, 0), 48.58: ('drej', .13, 60), 51.36: ('whip', .12, 1), 54.12: ('drej', .16, 90)}
@functools.lru_cache(4)
def _trailer(m):
    """siden af en lastbil, kørt forbi tæt på"""
    import maerker
    w, h = 2300, 1920; S_ = skia.Surface(w // 2, h // 2); c = S_.getCanvas(); f, l, b = dict(netto=('#f7c60a', 'netto-ord', 1500), dsb=('#d6d9db', 'dsb', 860))[m]; c.scale(.5, .5); c.clear(0); c.drawRect(skia.Rect.MakeXYWH(0, -10, w, h - 260), P(hx(f))); [c.drawLine(x, 0, x, h - 270, P((0, 0, 0), .16, 5)) for x in range(60, w, 190)]; maerker.logo(c, l, w / 2, 1080, b, skygge=None, farve=None if m == 'dsb' else '#111111'); c.drawRect(skia.Rect.MakeXYWH(0, h - 280, w, 60), P((.05, .05, .055))); [c.drawCircle(x, h - 80, 170, P((.03, .03, .032))) or c.drawCircle(x, h - 80, 90, P((.32, .33, .34))) for x in (420, 830, 1700)]
    q = S_.toarray(colorType=skia.kRGBA_8888_ColorType); return lin(q[..., :3]), q[..., 3].astype(f32) / 255
def _bobler(L, k):
    """champagnen stiger op gennem billedet: gylden væske med perler og skumkant, og bag den kommer næste scene. k = 0-2, fuldt dækket ved 1"""
    h, w = H // 2, W // 2; y, x = np.mgrid[0:h, 0:w].astype(f32); bo = 10 * np.sin(x * .021 + k * 9) + 6 * np.sin(x * .05 - k * 14); top = h * 1.10 - (h * 1.32) * min(1., k * 1.02) ** .9 + bo; bund = (h * 1.12 - (h * 1.34) * max(0., k - 1.) ** 1.15 - bo) if k > 1 else np.full_like(bo, h * 9)
    a = np.clip((y - top) / 2, 0, 1) * np.clip((bund - y) / 2, 0, 1); v = np.clip((y - top) / h, 0, 1)[..., None]; I = f32((.95, .66, .22)) * (1 - v) + f32((.50, .25, .045)) * v; I = I * (.82 + .36 * stoej(w, h, 200, 81, 3)[..., None])
    r = np.random.default_rng(3); S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0)
    for i in range(520):
        q = r.uniform(2, 9) if i % 9 else r.uniform(12, 30); X = r.uniform(0, w) + 5 * math.sin(k * 12 + i); Y = (r.uniform(0, h * 1.4) - k * h * r.uniform(.5, .9)) % (h * 1.15); c.drawCircle(X, Y, q, P((1, .9, .6), .13)); c.drawCircle(X, Y, q, P((1, .95, .78), .75, max(1., q * .10))); c.drawCircle(X - q * .34, Y - q * .38, q * .17, P((1, 1, 1), .95))
    q = S_.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; I = I * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:] * 1.05
    sk = np.clip(1 - np.abs(y - top - 13) / 26, 0, 1) + (np.clip(1 - np.abs(bund - 13 - y) / 26, 0, 1) if k > 1 else 0); g = stoej(w, h, 13, 82, 2); f_ = np.clip((sk * 1.5 + g - 1.05) * 5, 0, 1); I = I * (1 - f_[..., None]) + f_[..., None] * f32((1.05, 1., .88)) * (.8 + .35 * g[..., None]); a = np.maximum(a, f_ * np.clip(sk * 3, 0, 1)); U = cv2.resize(np.dstack([I, a]).astype(f32), (W, H), interpolation=cv2.INTER_LINEAR); return L * (1 - U[..., 3:]) + U[..., :3] * U[..., 3:] * .62
def scene(t):
    for (a, f), (b, _) in zip(SC, SC[1:]):
        if a <= t < b: return f(t)
def ramme_L(t):
    G.yaw = G.slor = G.rul = G.dy = 0.; ov = None
    for tc, (n, w, v) in OV.items():
        if abs(t - tc) < w: ov = (n, (t - tc) / w, v, tc); break
    if ov is None: return scene(t)
    n, k, v, tc = ov; q = 1 - abs(k); e = q * q
    if n == 'drej': G.yaw = 90 * (ind(1 + k) if k < 0 else -ind(1 - k)) * .985; G.slor = v * 3.2 * e; return scene(t)
    if n == 'snur': G.rul = 200 * (ind(1 + k) if k < 0 else -ind(1 - k)); return scene(t)
    L = scene(t)
    if n == 'whip': dx = int(v * W * .9 * (ind(1 + k) if k < 0 else -ind(1 - k))); L = np.roll(L, -dx, 1) if dx else L; return cv2.blur(L, (int(3 + 520 * e) | 1, 1), borderType=cv2.BORDER_REFLECT)
    if n == 'ned': dy = int(v * H * .7 * (ind(1 + k) if k < 0 else -ind(1 - k))); L = np.roll(L, -dy, 0) if dy else L; return cv2.blur(L, (1, int(3 + 620 * e) | 1), borderType=cv2.BORDER_REFLECT)
    if n == 'zoom':
        l = cv2.resize(L, (W // 2, H // 2), interpolation=cv2.INTER_AREA); u = np.zeros_like(l); n_ = 14
        for i in range(n_): u += cv2.warpAffine(l, cv2.getRotationMatrix2D((270, 500), 0, 1 + .42 * e * i / n_), (W // 2, H // 2), borderMode=cv2.BORDER_REFLECT)
        m = min(1, 4 * e); return (L * (1 - m) + m * cv2.resize(u / n_, (W, H))) * (1 + 1.2 * e)
    if n == 'blitz': return L * (1 + 2.2 * e) + .25 * e
    if n == 'lastbil':
        T_, a = _trailer(v); w = 2300; x = W + 60 - (k + 1) / 2 * (w + W + 120); M = f32([[2, 0, x], [0, 2, 0]]); n_ = 71; I = cv2.warpAffine(cv2.blur(T_ * a[..., None], (n_ // 2 | 1, 1)), M, (W, H)); a = cv2.warpAffine(cv2.blur(a, (n_ // 2 | 1, 1)), M, (W, H)); ly = .62 if v == 'netto' else .42; return L * (1 - a[..., None]) + I * ly
    if n == 'bobler': return _bobler(L, k + 1)
    if n == 'mudder':
        m = np.clip((stoej(W, H, 210, 71, 5) - (1.05 - 1.35 * ud(1 + k) if k < 0 else 1.05 - 1.35 * (1 - k) ** 1.5)) * 9, 0, 1); g = stoej(W, H, 150, 72, 5); g_u = cv2.GaussianBlur(g, (0, 0), 5); gx, gy = cv2.Sobel(g_u, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(g_u, cv2.CV_32F, 0, 1, ksize=5); ly_ = np.clip(.5 - .55 * gx - .8 * gy, 0, 1.6); return L * (1 - m[..., None]) + m[..., None] * (f32((.075, .050, .028)) * (.35 + .9 * ly_[..., None]) + f32((.5, .52, .5)) * (np.clip(ly_ - 1.05, 0, 1) ** 2)[..., None])          # vådt mudder
    if n == 'blank':
        x = np.linspace(0, 1, W)[None] + np.linspace(0, .5, H)[:, None]; b = np.exp(-((x - mix(-.2, 1.7, (k + 1) / 2)) / .13) ** 2); return L * (1 + .4 * e) + (b * .85)[..., None] * f32((.95, 1., 1.05))
    return L
# ============================================================ teksten
GF = (.98, .80, .16)
def _s(*rk, y=232, luft=24): return stak(y, *rk, luft=luft)
BLOK = []
def T_(til, *rk): BLOK.append((til, rk)); return []
def _linjer():
    """blokkene rører aldrig hinanden: den gamle er væk, før de næste ord anes"""
    U = []; f = [min(x for r in rk for _, x in r['ord']) for _, rk in BLOK] + [1e9]; slut = -1.
    for i, (til, rk) in enumerate(BLOK):
        sidst = max(x for r in rk for _, x in r['ord']); ny = min(til, f[i + 1] - .15); kort = ny - sidst < .22; ny = min(til, f[i + 1] - .07) if kort else ny; tre = len(rk) > 2; R = [dict(r, til=ny, fra=max(min(x for _, x in r['ord']) - (.35 if j else .25), slut + .13)) for j, r in enumerate(rk)]
        if tre: R = [dict(r, st=min(r['st'], 226)) for r in R]
        q = stak(166 if tre else 218, *R, luft=20 if tre else 22); [setattr(x, 'falm', .05 if kort else .13) for x in q]; U += q; slut = ny - (.08 if kort else 0)          # korte linjer klippes i stedet for at tone ud
    return U
o = lambda s, st=112, **k: dict(ord=[(a.replace('_', ' '), float(b)) for a, b in (q.split('@') for q in s.split())], st=st, **k)
n_ = lambda s, st=300, **k: o(s, st, ind='slag', venter=0, **k)
sum([
 T_(1.70, o("UH,@.44 DET'@.58 GODT@.80 AT@1.0 VÆRE@1.10"), n_('TILBAGE@1.30')),
 T_(3.10, o("KA'@1.78 IKK'@2.0 BROK@2.14 MIG,@2.34 KA'@2.50 IKK'@2.64", 104), n_('KLAGE@2.86')),
 T_(4.62, o("MEN@3.24 DET'@3.40 GODT,@3.61 JEG@3.83 IKK'@4.02 HAR@4.18", 104), n_('KLAUS-@4.30')),
 T_(5.92, o("JEG'@4.70 I@4.89"), n_('BOKSEN@5.03'), o('HELE@5.44 DAGEN@5.78', 118)),
 T_(7.32, o('OG@6.13 JEG@6.25'), n_('BOKSER@6.44'), o('MED@6.79 DE@6.97 ORD@7.19', 118)),
 T_(8.90, o("LIG'SOM@7.36 JEG'@7.70 FUCKIN'@7.84"), n_('FLOYD@8.19 MAY@8.62', 270)),
 T_(10.36, o('OG@8.98 JEG@9.10'), n_('STOPPER@9.25'), o("IKK'@9.73 I@9.95 DAG@10.09", 130)),
 T_(11.72, o('JEG@10.43 HAR@10.57'), n_('KNOKLET@10.71'), o('HELE@11.18 DAGEN@11.51', 118)),
 T_(13.18, o('SELV@11.80 I@12.04 GÅR@12.19'), n_('TOG@12.36', 330), o('JEG@12.56 PÅ@12.73 JOB@12.93', 118)),
 T_(14.58, o('TOG@13.23 FRA@13.42 JOB@13.59 OG@13.80 SÅ@13.94'), n_('TILBAGE@14.15')),
 T_(16.08, o("HJEM@14.66 OG@14.91 POPPED'@15.05 EN@15.45"), n_('IPREN@15.61')),
 T_(17.50, o("OG@16.15 SÅ@16.27 HOPPED'@16.48 JEG@16.85 I@17.05"), n_('KANEN@17.17')),
 T_(18.92, o('JEG@17.59 VAR@17.74 OPPE@17.95 KLOKKEN@18.25'), n_('FIRE@18.62')),
 T_(20.38, o('NU@19.0 ER@19.18 KLOKKEN@19.32 LIDT@19.68 I@19.90'), n_('TRE@20.03')),
 T_(21.78, o('OG@20.46 I@20.62 MORGEN@20.76 ER@21.07 DET@21.18 DET@21.32'), n_("SAM'@21.48")),
 T_(23.14, o('JA,@21.84 DET@22.0 KOSTER@22.20 JO@22.57 AT@22.74'), n_('TJENE@22.88')),
 T_(24.60, o('SELV@23.25 MIN@23.46'), n_('DOKTOR@23.63'), o('HAN@24.05 SAGDE@24.29', 118)),
 T_(25.88, o("DU@24.68 BURD'@24.82 HOLDE@25.10 LIDT@25.40"), n_('TILBAGE@25.58')),
 T_(27.44, o("MEN@25.95 KØRER@26.10 IKK'@26.49 MED@26.67"), n_('BAKSPEJL@26.83')),
 T_(28.86, o("KA'@27.51 IKK'@27.69 STOP'@27.87 OG@28.13 SE@28.21"), n_('TILBAGE@28.45')),
 T_(30.33, o('STOPPER@28.94 IKKE@29.40 MED@29.69 AT@29.89'), n_('KNOKLE@30.01')),
 T_(31.78, o("TIL@30.40 DER'@30.55 BOBLER@30.74 NEDE@31.13 I@31.34"), n_("'PAGNEN@31.47")),
 T_(33.08, o("TIL@31.85 DER'@31.97 BOBLER@32.15 NEDE@32.53 I@32.73"), n_("'PAGNEN?@32.86")),
 T_(34.56, o("JA,@33.14 TIL@33.24 DER'@33.39 BOBLER@33.57 NEDE@33.97 I@34.15"), n_('SPAEN@34.25')),
 T_(36.08, o('STÅR@34.65 PÅ@34.87'), n_('TOPPEN@35.05', 290), o('KOM@35.40 TILBAGE@35.62', 118)),
 T_(37.46, o("DET@36.15 VAR@36.31 IKK'@36.52 EN@36.72 DEL@36.86 AF@37.06"), n_('PLANEN@37.20')),
 T_(39.28, o('MEN@37.55 VI@37.71 KOM@37.90 OG@38.14 GJORDE@38.26'), n_('RENT@38.66 BORD@38.96')),
 T_(40.29, o("LIG'SOM@39.34"), n_('CILLIT@39.68 BANG@40.02')),
 T_(41.80, o('SÅ@40.35 FORDOBLER@40.52 JEG@41.10 MIN@41.25'), n_('KAGE@41.47')),
 T_(43.14, o('OP@41.87 TIL@42.01'), n_('OTTENDE@42.27', 270), o('ETAGE@42.77', 130)),
 T_(44.62, o('NEDE@43.26 FRA@43.42 LOLLAND@43.62 OP@44.02 TIL@44.14'), n_('SKAGEN@44.28')),
 T_(45.74, o('JEG@44.70 HAR@44.84 KNOKLET@45.01'), n_('HELE@45.27 DAGEN@45.41')),
 T_(48.58, o("HUN@45.82 VIL@46.02 HA'@46.22 EN@46.38 MAND,@46.45 DER@46.63 GI'R@46.83 HENDE@47.21", 100), n_('GULD@47.55'), o('OG@47.82 DIAMANTER@47.92', 124)),
 T_(51.40, o("HUN@48.67 VIL@48.88 HA'@49.08 EN@49.24 MAND,@49.31 DER@49.49 GI'R@49.69 HENDE@49.90", 100), n_(' '.join('GU-@%.3f' % s for s in GU[:4]), 300), n_('GU-@%.3f GU-@%.3f GULD@%.3f' % tuple(GU[4:7]), 300)),
 T_(54.02, o("HUN@51.53 VIL@51.73 HA'@51.93 EN@52.09 MAND,@52.16 DER@52.34 GI'R@52.54 HENDE@52.92", 100), n_('GULD@53.26 OG@53.53', 190), n_('DIAMANTER@53.63', 190)),
], [])
LIN = _linjer()
def ramme(t):
    t = t % TOTAL; L = np.ascontiguousarray(ramme_L(t)).astype(f32)
    y = np.linspace(0, 1, H)[:, None, None]; L = L * (1 - .42 * np.exp(-((y - .20) / .17) ** 2)).astype(f32)          # lidt mørkere bag teksten
    I = fremkald(L, t, eks=1.12, gloed=.10, graense=.80, korn=.027, vig=.70, tone=((-.006, .002, .016), (.012, .004, -.010))); I = np.ascontiguousarray(I.astype(f32)); I = skrift(I, [q for q in LIN if q.falm > .1], t, skygge=.85, papir=.7, falm=.13); I = skrift(I, [q for q in LIN if q.falm < .1], t, skygge=.85, papir=.7, falm=.05); I = vandmaerke(I); return maerkat(I, 'POV: du er manden på skiltet', t, til=3.9, y=1530, fra=.0) if t < 4 else I

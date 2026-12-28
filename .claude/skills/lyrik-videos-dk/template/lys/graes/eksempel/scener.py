"""alle scenerne i plaenen. Hver er en funktion af t (sekunder i videoen) og giver et Felt"""
from plaen import *
import tingene as G, tekst as TX, json
SLAG = 60 / 104 * 55.4 / 55.384615; S0 = .015
def puls(t, f=6.): return math.exp(-f * ((t - S0) % SLAG))
def slagnr(t): return int(math.floor((t - S0) / SLAG))
lru = functools.lru_cache
Q = lambda n: G.cv2.imread(f'{G.KL}/{n}.jpg')
# ------------------------------------------------------------------ fotos, der gror i graesset
@lru(None)
def portraet(navn, x, y, b, u=None, klar=1.7, lys=1., klip=None, bag=.25, gulv=.05, loft=.95):
    """et foto som tone i graesset. u = udsnit (x, y, b, h) i fotoet, (x, y) = oeverste venstre hjoerne paa skaermen, b = bredde"""
    I = cv2.imread(f'{G.KL}/{navn}.jpg', 0); m = cv2.imread(f'{G.KL}/{navn}_a.png', 0); h, w = I.shape
    if navn == 'cover-05':        # titlen paa coveret er skrevet hen over ham: den skal ikke gro med
        z = np.zeros_like(I); z[440:640, 600:905] = ((I[440:640, 600:905] > 176) * 255).astype(np.uint8); I = cv2.inpaint(I, cv2.dilate(z, np.ones((7, 7))), 7, cv2.INPAINT_TELEA); m[:470] = 0; m[:790, :628] = 0; m[:790, 892:] = 0
    if u: I, m = (q[u[1]:u[1] + u[3], u[0]:u[0] + u[2]] for q in (I, m))
    k = b / I.shape[1]; s = (b, round(I.shape[0] * k)); ip = cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC; I = cv2.resize(I, s, interpolation=ip); m = cv2.resize(m, s, interpolation=ip).astype(f32) / 255; m = glat((m - .35) / .4)
    I = cv2.GaussianBlur(cv2.createCLAHE(klar, (6, 6)).apply(I), (0, 0), 2.2).astype(f32) / 255; p = np.percentile(I[m > .8], (3, 93)); T = np.clip((I - p[0]) / (p[1] - p[0]), 0, 1) ** (1 / lys); T = gulv + (loft - gulv) * T
    A = laeg(m, x, y); return bag * (1 - A) + laeg(T, x, y) * A, A
# ------------------------------------------------------------------ former
@lru(None)
def danmark():
    """Danmark uden Bornholm. (sti, funktion fra laengde/bredde til skaerm)"""
    d = json.load(open(f'{G.ROD}/../hent/ne.json')); g = [f for f in d['features'] if f['properties'].get('ADMIN') == 'Denmark'][0]['geometry']['coordinates']; k = math.cos(math.radians(56.2)); s = 1010 / 3.25
    pl = lambda lo, la: (540 + (lo - 10.35) * k * s * 1.02, 655 + (57.78 - la) * s); p = skia.Path()
    for po in g:
        r = np.array(po[0]); 
        if r[:, 0].min() > 14 or r[:, 0].max() < 7.5 or r[:, 1].min() > 60: continue
        q = [skia.Point(*pl(a, b)) for a, b in r]; p.addPoly(q, True)
    return p, pl
@lru(None)
def hjerte(cx, cy, b):
    p = skia.Path(); k = b / 32.; n = 120
    for i in range(n): a = i / n * 2 * math.pi; x = 16 * math.sin(a) ** 3; y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)); (p.lineTo if i else p.moveTo)(cx + x * k, cy + y * k)
    p.close(); return p
def saal(l=1., side=1):
    """en skosaal: laengde l px, spidsen opad, midten i (0, 0). side = 1 hoejre, -1 venstre"""
    P_ = [(-.02, -.50), (.12, -.47), (.185, -.33), (.17, -.12), (.115, .06), (.125, .26), (.12, .40), (.04, .495), (-.06, .49), (-.125, .38), (-.115, .20), (-.12, .02), (-.17, -.14), (-.175, -.30), (-.12, -.44)]; n = len(P_); p = skia.Path(); K = [(x * l * side, y * l) for x, y in P_]
    m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); p.moveTo(*m(K[-1], K[0]))
    for i in range(n): p.quadTo(*K[i], *m(K[i], K[(i + 1) % n]))
    p.close(); return p
def trin(c, x, y, rot, l, side, p, riller=None):
    c.save(); c.translate(x, y); c.rotate(rot); q = saal(l, side); c.drawPath(q, p)
    if riller:
        c.clipPath(q, True)
        for i in range(9): c.drawRect(skia.Rect.MakeXYWH(-l * .3, -l * .46 + i * l * .108, l * .6, l * .042), riller)
    c.restore()
def _rund(p, r): q = skia.Path(); skia.Paint(PathEffect=skia.CornerPathEffect.Make(r)).getFillPath(p, q); return q
def _samlet(*P):
    q = P[0]
    for p in P[1:]: q = skia.Op(q, p, skia.kUnion_PathOp)
    return q
def _poly(k, r=0):
    p = skia.Path(); p.addPoly([skia.Point(*q) for q in k], True); return _rund(p, r) if r else p
def _kreds(x, y, r, ry=None): p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(x - r, y - (ry or r), 2 * r, 2 * (ry or r))); return p
@lru(None)
def mand():
    """silhuet, 600 hoej, foedderne i (0, 0), op er -y: kasket, haenderne i lommen"""
    kr = _poly([(-20, -500), (-22, -540), (22, -540), (20, -500), (66, -482), (84, -455), (104, -360), (100, -318), (62, -268), (60, -240), (62, -130), (56, -20), (72, -4), (72, 4), (18, 4), (16, -20), (12, -130), (0, -222), (-12, -130), (-16, -20), (-18, 4), (-72, 4), (-72, -4), (-56, -20), (-62, -130), (-60, -240), (-62, -268), (-100, -318), (-104, -360), (-84, -455), (-66, -482)], 16)
    hul = [_poly([(s * 62, -410), (s * 78, -345), (s * 58, -300)], 6) for s in (-1, 1)]; q = _samlet(kr, _kreds(0, -558, 33, 40), _poly([(-34, -566), (-30, -592), (0, -604), (30, -592), (36, -572), (72, -562), (70, -552), (30, -556)], 6))
    for h in hul: q = skia.Op(q, h, skia.kDifference_PathOp)
    return q
@lru(None)
def kvinde():
    kr = _poly([(-13, -470), (-15, -500), (15, -500), (13, -470), (46, -456), (60, -436), (74, -340), (76, -262), (70, -246), (60, -254), (70, -190), (90, -150), (30, -144), (28, -60), (24, -12), (34, 4), (3, 4), (0, -140), (-3, 4), (-34, 4), (-24, -12), (-28, -60), (-30, -144), (-90, -150), (-70, -190), (-60, -254), (-70, -246), (-76, -262), (-74, -340), (-60, -436), (-46, -456)], 14); return _samlet(kr, _kreds(0, -522, 31, 36), _kreds(20, -570, 22))
def skyggesti(sti, x, y, hoej, retning, bred_=1.):
    """en staaende figur bliver til dens skygge paa graesset. retning = enhedsvektor * laengde i forhold til hoejden"""
    k = hoej / 600.; l = math.hypot(*retning); px, py = -retning[1] / l, retning[0] / l; M = skia.Matrix(); M.setAll(-px * k * bred_, -retning[0] * k, x, -py * k * bred_, -retning[1] * k, y, 0, 0, 1); q = skia.Path(); sti.transform(M, q); return q
def udsn(sti, q):
    """de foerste q (0-1) af en sti"""
    U = skia.Path(); m = skia.PathMeasure(sti, False); L = m.getLength(); m.getSegment(0, L * kl(q), U, True); return U
def punkt(sti, q): m = skia.PathMeasure(sti, False); p, v = m.getPosTan(m.getLength() * kl(q)); return p.x(), p.y(), math.degrees(math.atan2(v.y(), v.x()))
_SM = {}
def saml(sti, afstand, seed=1, inde=True):
    """punkter i eller langs en sti til blomster"""
    k = (afstand, seed, inde, round(sti.getBounds().left()), round(sti.getBounds().top()))
    if k not in _SM: _SM[k] = _saml(sti, afstand, seed, inde)
    return _SM[k]
def _saml(sti, afstand, seed, inde):
    r = np.random.default_rng(seed)
    if not inde: m = skia.PathMeasure(sti, True); L = m.getLength(); n = int(L / afstand); return [(*(lambda p: (p.x() + r.normal(0, 4), p.y() + r.normal(0, 4)))(m.getPosTan(L * i / n)[0]), r.uniform(0, 360), r.uniform(.8, 1.2), i / n) for i in range(n)]
    b = sti.getBounds(); U = []
    for _ in range(9000):
        x, y = r.uniform(b.left(), b.right()), r.uniform(b.top(), b.bottom())
        if sti.contains(x, y) and all((x - u[0]) ** 2 + (y - u[1]) ** 2 > afstand ** 2 for u in U): U.append((x, y, r.uniform(0, 360), r.uniform(.8, 1.2), r.random()))
    return U
def blomster(t, L, t0, t1, b=62, a=1.):
    U = []
    for x, y, ro, s, q in L:
        k = t - (t0 + (t1 - t0) * q)
        if k > 0: U.append(G_Ting(G.blomst, x, y, max(2., b * s * fjeder(k / .32)), ro, z=7, bid=.25, skygge=.8, a=a))
    return U
G_Ting = Ting
def fald(t, t0, h=900, d=.20):
    """hoejden over graesset, mens tingen falder og lander praecis paa t0"""
    k = (t0 - t) / d; return h * kl(k) ** 1.6 if k > 0 else 0.
def lagt(im, x, y, b, rot, t, t0, z=6, tv=7., **k):
    """en ting, der lander paa t0 (og ikke findes foer)"""
    if t < t0 - .20: return []
    h = fald(t, t0); e = 1 + h / 1500.; dr = rot + tv * h / 300.; hop = 9 * math.exp(-9 * (t - t0)) * abs(math.sin((t - t0) * 16)) if t > t0 else 0; return [Ting(im, x - h * .10, y - h * .14, b * e, dr, z=z + h + hop, **k)]
def blaes(t, t1, U, vx=1., vy=-.35, fart=2600):
    """vinden loefter tingene og tager dem med fra t1"""
    if t <= t1: return U
    q = t - t1; V = []
    for i, g in enumerate(U): g.x += vx * fart * q ** 1.7 * (1 + .15 * i); g.y += vy * fart * q ** 1.7; g.z += 500 * q; g.rot += 160 * q * (1 if i % 2 else -1); g.b *= 1 + .5 * q; V.append(g)
    return V
# ================================================================== scenerne
@lru(None)
def _kort():
    p, pl = danmark(); m = tegn(lambda c: c.drawPath(p, pen())); r = stoejfelt(120, 4); return .25 + m * (.52 + .16 * (r - .5) * 2), tegn(lambda c: c.drawPath(p, pen(streg=5)))
def s_kort(t):
    F = Felt(); T_, k = _kort(); p, pl = danmark(); F.tone = T_; F.ned_b = None; AA, KH = pl(10.21, 56.157), pl(12.50, 55.68); s = skia.Path(); s.moveTo(*AA); s.quadTo((AA[0] + KH[0]) / 2 + 20, min(AA[1], KH[1]) - 90, *KH); q = d_(t, .78, 2.80)
    def g(c):
        if q > 0: c.save(); u = udsn(s, q); c.drawPath(u, pen(streg=13, stiplet=(34, 30))); c.restore()
        if t > 2.9: TX.skriv(c, '157 KM', 655, 1020, 62, pen(d_(t, 2.9, 3.05)))
    F.creme = tegn(g) if q > 0 else None; F.ryst = [(.686, 9), (2.839, 9)]; U = []
    if t < 40: U += lagt(G.print_('hende'), 262, 960, 300, -7, t, .686, z=5) + lagt(G.print_('ham'), 914, 1090, 250, 6, t, 2.839, z=5); U += lagt(G.naal(), AA[0] + 8, AA[1] - 22, 92, 0, t, .686, z=14, tv=0, bid=0) + lagt(G.naal(), KH[0] + 8, KH[1] - 22, 92, 0, t, 2.839, z=14, tv=0, bid=0)
    F.ting = blaes(t, 4.28, U); return F
def s_portraet(t):
    F = Felt(); T_, A = portraet('cover-06', 30, 772, 1020, u=(545, 48, 520, 600), klar=2.6, lys=.98); F.tone = T_; q = ud(d_(t, 4.94, 5.52)); s = skia.Path(); s.addArc(skia.Rect.MakeXYWH(214, 752, 640, 850), 250, 359)
    def g(c):
        if q > 0:
            c.drawPath(udsn(s, q), pen(.95, streg=26)); c.drawPath(udsn(s, q), pen(.30, streg=46, slor=9)); a = ud(d_(t, 5.38, 5.60))
            if a > 0: x0, y0, x1, y1 = 1006, 716, 850, 858; c.drawLine(x0, y0, x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, pen(.95, streg=24))
            if a > .95: c.drawLine(x1, y1, x1 + 12, y1 - 74, pen(.95, streg=24)); c.drawLine(x1, y1, x1 + 78, y1 - 6, pen(.95, streg=24))
    F.roed = tegn(g) if q > 0 else None; F.ting = blaes(t, 8.86, lagt(G.navneskilt(), 540, 1600, 500, -5, t, 8.235, z=5)); F.ryst = [(8.235, 12)]
    if 5.95 < t < 7.75:          # lang tid: skyerne jager hen over plaenen, som naar en dag bliver spolet frem
        st = stoejfelt(330, 41); p = (X * .95 + Y * .30) / CW + .55 * st - (t - 5.95) * 2.6; F.skyg = (.74 * glat((np.sin(p * 5.2) - .05) / .5) * d_(t, 5.95, 6.15) * (1 - d_(t, 7.5, 7.75))).astype(f32)
    return F
@lru(None)
def _kram():
    I = cv2.cvtColor(cv2.cvtColor(G.rgb(f'{G.LI}/v1.jpg')[92:630, 560:1280], cv2.COLOR_RGB2BGR), cv2.COLOR_BGR2GRAY); I = cv2.resize(I, (1120, 837), interpolation=cv2.INTER_CUBIC); I = cv2.GaussianBlur(cv2.createCLAHE(2.4, (5, 5)).apply(I), (0, 0), 1.6).astype(f32) / 255; return laeg(np.clip(.06 + .95 * (I - .08) / .74, .06, .97), -20, 790)
HJ = (540, 1190, 880)
def s_kreds(t):
    F = Felt(); r = 262; k = float(glat(d_(t, 11.42, 12.00))); m = float(glat(d_(t, 11.80, 12.06))); xa, xb = 540 - 232 * (1 - k) - 60 * k, 540 + 232 * (1 - k) + 60 * k; y = 1210
    a, b = tegn(lambda c: c.drawCircle(xa, y, r, pen())), tegn(lambda c: c.drawCircle(xb, y, r, pen())); fa = ud(d_(t, 9.0, 9.45)); hj = tegn(lambda c: c.drawPath(hjerte(*HJ), pen())); dis = 1 - m
    T_ = .25 + dis * (.20 * a + .16 * b * (1 - .3 * a)); F.tone = T_ * (1 - hj * m) + _kram() * hj * m
    def g(c):
        if dis > 0:
            for x, d in ((xa, 0), (xb, .22)):
                q = ud(d_(t, 9.12 + d, 9.75 + d)); s = skia.Path(); s.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -90, 359.9); c.drawPath(udsn(s, q), pen(dis, streg=20))
            TX.skriv(c, 'HENDE', xa - 58, y + 38, 108, pen(dis * d_(t, 9.6, 9.7) * (1 - d_(t, 11.4, 11.55)))); TX.skriv(c, 'MIG', xb + 58, y + 38, 108, pen(dis * d_(t, 9.85, 9.95) * (1 - d_(t, 11.4, 11.55))))
    F.creme = tegn(g); U = []
    if t < 11.7: U += blaes(t, 11.36, lagt(G.opp('kapsel'), 540, y + 4, 104, 14, t, 10.307, z=7), 0, 1.)
    if t < 15.6: bl = saml(hjerte(HJ[0], HJ[1], HJ[2] * 1.05), 74, 3, False); U += blomster(t, bl, 12.029, 13.0, 66 * (1 - glat(d_(t, 15.24, 15.60))))
    F.ryst = [(10.307, 8), (12.029, 12)]
    # nogen spiller bold: skyggen vokser, og bolden lander midt i hjertet paa "komme"
    if t > 14.18:
        z = 2500 * (1 - d_(t, 14.18, 14.932)) ** 1.15 if t < 14.932 else 720 * math.sin(math.pi * kl((t - 14.932) / .72)); bx = 540 + (0 if t < 14.932 else 1150 * (t - 14.932) / .72 * .95); by = 1190 - (0 if t < 14.932 else 380 * (t - 14.932)); i = int((t * 20) % 12)
        if t < 15.70: U.append(Ting(G.bold(i), bx, by, 350 * (1 + z / 1700), 0, z=z * .52 + 60, bid=0, skygge=.95))
        F.ryst.append((14.932, 34))
        if t > 14.90: F.ned_a = tegn(lambda c: c.drawCircle(540, 1190, 170, pen(slor=10)))
    F.ting = U; return F
PAR = [(-40, 1700), (180, 1560), (400, 1450), (620, 1330), (830, 1190), (1010, 1030), (1160, 850)]
def spor(c, t, L, t0, dt, l, p, ril=None, bred_=.30, forskudt=0.):
    """fodspor langs punkterne L, ét for hver dt fra t0"""
    s = skia.Path(); s.moveTo(*L[0])
    for q in L[1:]: s.lineTo(*q)
    s = skia.Path(); s.moveTo(*L[0]); [s.quadTo(*L[i], (L[i][0] + L[i + 1][0]) / 2, (L[i][1] + L[i + 1][1]) / 2) for i in range(1, len(L) - 1)]; s.lineTo(*L[-1]); n = int(skia.PathMeasure(s, False).getLength() / (l * .82))
    for i in range(n):
        if t < t0 + i * dt: break
        x, y, v = punkt(s, (i + .5) / n); sd = 1 if i % 2 else -1; a = math.radians(v); x += -math.sin(a) * sd * l * bred_; y += math.cos(a) * sd * l * bred_; trin(c, x, y, v + 90 + sd * 6, l, sd, p, ril)
def s_druk(t):
    F = Felt(); hj = tegn(lambda c: c.drawPath(hjerte(*HJ), pen())); v = d_(t, 16.7, 17.4); F.tone = .25 + hj * (_kram() - .25) * .0 + hj * .34 * (1 - v); F.ned_a = tegn(lambda c: c.drawCircle(540, 1190, 170, pen(1 - d_(t, 15.6, 16.6), slor=10))) if t < 16.6 else None
    U = lagt(G.opp('jd'), 470, 1210, 270, -68, t, 15.913, z=20, tv=34) if t < 17.3 else []
    for i, (x, y, r, tt) in enumerate(((820, 930, 20, 16.02), (250, 990, -40, 16.12), (760, 1530, 80, 16.264), (300, 1580, 10, 16.264), (900, 1290, 150, 16.40))): U += lagt(G.opp('kapsel'), x, y, 112, r, t, tt, z=7, tv=40)
    F.ting = blaes(t, 16.74, U, -.6, .9) if t < 17.4 else []; F.ryst = [(15.913, 20), (16.264, 10)]
    if t > 16.8:
        o = lambda d: [(x + d * .5, y + d) for x, y in PAR]; ab = tegn(lambda c: (spor(c, t, o(-95), 16.84, .115, 205, pen()), spor(c, t, o(95), 16.90, .115, 160, pen()))); ri = tegn(lambda c: (spor(c, t, o(-95), 16.84, .115, 205, pen(0), pen()), spor(c, t, o(95), 16.90, .115, 160, pen(0), pen()))); F.ned_b = np.clip(ab - ri, 0, 1); F.ned_a = ri; F.tone = np.maximum(F.tone, .25 + .42 * np.clip(ab - .55 * ri, 0, 1))
        F.ting = F.ting + blaes(t, 18.22, lagt(G.billet(), 690, 1610, 520, -7, t, 17.415, z=5)); F.ryst.append((17.415, 9))
    return F
def s_mor(t):
    F = Felt(); ud_ = d_(t, 22.86, 23.16) ** 2; x, b, y = 540, 790, 1610 + 1900 * ud_; ring = 3 * math.sin(t * 74) if (18.96 < t < 20.6 and (t - 18.96) % .86 < .5) else 0; U = []
    if ud_ < 1:
        U += lagt(lambda: G.telefon(t), x + ring, y, b, -3 + ring * .2 - 14 * ud_, t, 18.72, z=12 + 300 * ud_, tv=4)
        for g in U: g.lys = .34 if t < 20.75 else .62
        F.lamper = [(540, 1200, 420, (.75, .85, 1.), .35 * d_(t, 18.7, 18.9) * (1 - ud_))]
        if t > 18.72: F.ned_a = tegn(lambda c: (c.rotate(-3, x, y), c.drawRoundRect(skia.Rect.MakeXYWH(x - b / 2 - 14, y - b * 1.03 - 12, b + 28, 2.1 * b), 130, 130, pen(1 - ud_, slor=8))))
    if t > 22.8: U += lagt(G.rose(), 330, 1590, 460, 14, t, 23.046, z=22) + lagt(G.planteskilt(), 600, 1376, 790, 3, t, 23.30, z=26)
    F.ting = blaes(t, 24.06, U, 1., .2); F.ryst = [(18.72, 16), (21.564, 9), (22.35, 7), (23.046, 8), (23.30, 14)]; return F
@lru(None)
def _loeve():
    T_, A = portraet('loevinde', -241, 690, 1700, u=(0, 0, 860, 640), klar=2.2, bag=.60, gulv=.0, loft=.99); r = stoejfelt(160, 8); return np.where(A > .02, T_ * A + (1 - A) * (.60 + .16 * (r - .5) * 2), .60 + .16 * (r - .5) * 2).astype(f32)
def s_loeve(t):
    F = Felt(); F.tone = _loeve(); g = d_(t, 27.10, 27.26) * (1 - d_(t, 27.6, 27.8)); F.lamper = [(LO[0], LO[1], 24, (1., .55, .06), 9 * g), (LO[2], LO[3], 24, (1., .55, .06), 9 * g)]; return F
LO = (346, 1109, 813, 1155)
def s_tror(t):
    F = Felt(); F.tone, A = portraet('cover-05', -10, 700, 1100, u=(375, 470, 740, 830), klar=2.4, lys=1., klip=482); return F
KAB = [(-60, 1500), (160, 1380), (120, 1120), (330, 1010), (470, 1180), (330, 1400), (520, 1560), (700, 1470)]
def glatsti(L):
    s = skia.Path(); s.moveTo(*L[0])
    for i in range(len(L) - 1):
        p0, p1, p2, p3 = L[max(0, i - 1)], L[i], L[i + 1], L[min(len(L) - 1, i + 2)]; s.cubicTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    return s
LYSK = [(-60, 940), (140, 1030), (330, 960), (540, 1050), (760, 960), (960, 1040), (1150, 930)]
def kabel(sti, farver, streg):
    x = lambda f, w, a=1., dx=0: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, Color4f=skia.Color4f(*f, a))
    def g(c): c.drawPath(sti, x(farver[1], streg)); c.save(); c.translate(-streg * .14, -streg * .18); c.drawPath(sti, x(farver[0], streg * .62)); c.translate(-streg * .06, -streg * .08); c.drawPath(sti, x((1, 1, 1), streg * .14, .45)); c.restore()
    S = skia.Surface(CW, CH); c = S.getCanvas(); c.clear(0); c.translate(MX, MY); g(c); return S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
@lru(4)
def _kab(n): return np.ascontiguousarray(kabel(glatsti(KAB2[n]), ((.93, .22, .08), (.52, .08, .02)), 24))
@lru(1)
def _lysk(): return np.ascontiguousarray(kabel(glatsti(LYSK), ((.16, .17, .16), (.04, .04, .04)), 12))
@lru(None)
def paere(t):
    def g(c):
        c.drawPath(skia.Path().addRoundRect(skia.Rect.MakeXYWH(52, 0, 36, 44), 8, 8), G.FP('#1b1b1a')); f = [0xFFFFFBE8, 0xFFFFD98A, 0xFFF0A63A] if t else [0xFFF2F2EC, 0xFFC9CBC2, 0xFF8C9086]; c.drawCircle(70, 96, 58, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((56, 78), 84, f, [0, .45, 1])))
        if not t: c.drawOval(skia.Rect.MakeXYWH(38, 58, 26, 18), G.FP('#ffffff', .8))
    return G.flade_(140, 160, g)
KAB2 = [KAB]
def s_kontakt(t):
    F = Felt(); i = 32.327; k = kl((t - 30.0) / .5); on = t >= i and t < 34.05; bl = 1. if not on else (1 if t > i + .16 or int((t - i) * 30) % 2 == 0 else .3)
    # stikket hopper taettere paa for hvert slag og rammer hullet paa "kontakt"
    H_ = (620 - 300 * 0 + 0, 1545); maal = (536, 1400)
    n = [30.2, 30.78, 31.36, 31.94, i - .02]; st = [(120, 1700), (190, 1625), (290, 1560), (380, 1470), (470, 1440), maal]; j = sum(1 for q in n if t >= q); p = np.array(st[max(0, j - 1)], float) if j else np.array(st[0], float)
    if j: d = fjeder((t - n[j - 1]) / .22) if j < 5 else ud((t - n[4]) / .03); p = np.array(st[j - 1]) + (np.array(st[j]) - np.array(st[j - 1])) * d
    yk = max(0., t - 34.02); p = p + np.array((-1500, 1000)) * yk * 2.6; end = (p[0] - 20, p[1] + 60); s = glatsti([(-120, 1840), (p[0] * .25, 1800 - 60 * math.sin(t * 2)), (p[0] * .55 - 20, p[1] + 190), (p[0] - 24, p[1] + 130), end]) if yk < .4 else None
    L = glatsti(LYSK); U = [Ting(_lysk(), 540, 960, CW, 0, z=5, bid=.5)]
    for a in range(9):
        x, y, v = punkt(L, (a + .5) / 9); U.append(Ting(paere(on), x, y + 46, 84, 6 * math.sin(a * 2.3), z=9, bid=.35, lys=.97 * bl if on else 0))
        if on: F.lamper.append((x, y + 58, 150, (1., .60, .22), 1.55 * bl * (1 + .12 * puls(t))))
    U += [Ting(G.stikdaase(), 740, 1400, 610, 0, z=16, bid=.4)]
    s2 = glatsti([(1050, 1400), (1130, 1330), (1090, 1180), (1140, 1050), (1150, 930)]); U.insert(1, Ting(np.ascontiguousarray(kabel(s2, ((.16, .17, .16), (.04, .04, .04)), 12)), 540, 960, CW, 0, z=4, bid=.4))
    if s: U += [Ting(np.ascontiguousarray(kabel(s, ((.93, .22, .08), (.52, .08, .02)), 24)), 540, 960, CW, 0, z=9, bid=.35), Ting(G.stik(), p[0], p[1], 172, 18 * (1 - ud(d_(t, i - .25, i))), z=26 if t < i - .02 else 20, bid=0)]
    if t > 34.05: U = blaes(t, 34.30, U, -1., .5)
    F.ting = U; F.ryst = [(i, 13)] ; return F
BANE = [(1240, 1900), (980, 1700), (560, 1560), (330, 1330), (470, 1080), (820, 930), (1060, 760), (1330, 420)]
def cykel():
    """en cykel med to paa, fra siden: 600 hoej, hjulene paa y = 0"""
    c_ = skia.Path()
    def st(*p, w=16): q = skia.Path(); q.moveTo(*p[0]); [q.lineTo(*z) for z in p[1:]]; u = skia.Path(); pa = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join); pa.getFillPath(q, u); c_.addPath(u)
    for x in (-190, 190): q = skia.Path(); q.addCircle(x, -118, 106); u = skia.Path(); skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=17).getFillPath(q, u); c_.addPath(u)
    st((-190, -118), (-60, -250), (110, -250), (20, -112), (-60, -250), (20, -112), (-190, -118)); st((190, -118), (120, -296), (150, -320)); st((-60, -250), (-72, -300)); st((-250, -246), (-90, -246), w=14)
    c_.addCircle(20, -566, 38); st((0, -510), (-50, -330), w=74); st((10, -480), (90, -400), (148, -324), w=26); st((-40, -310), (70, -260), (40, -110), w=42); c_.addCircle(-150, -510, 35); c_.addCircle(-182, -538, 20); st((-160, -460), (-168, -290), w=66); st((-150, -440), (-60, -410), w=24); st((-168, -276), (-110, -220), (-130, -100), w=36); return c_
def s_skred(t):
    F = Felt(); s = glatsti(BANE); q = ud(d_(t, 34.02, 34.62)) * .0 + d_(t, 34.00, 34.60) ** .8; u = udsn(s, q); r = stoejfelt(26, 5); j = tegn(lambda c: c.drawPath(u, pen(streg=84))) - tegn(lambda c: c.drawPath(u, pen(streg=22, stiplet=(22, 18)))) * .55; v = d_(t, 34.72, 34.98)
    F.jord = np.clip(j * (.62 + .9 * r), 0, 1) * (1 - v); F.ned_a = tegn(lambda c: c.drawPath(u, pen(streg=104, slor=8))) * (1 - v)
    if q < 1.: x, y, a = punkt(s, q); F.skyg = tegn(lambda c: c.drawPath(skyggesti(cykel(), x + 30, y - 10, 620, (LAV[0] * .30, LAV[1] * .30), 1.), pen(.86, slor=4))) if t > 33.98 else None
    if q < 1: F.lamper = [(x + 150 * math.cos(math.radians(a)), y + 150 * math.sin(math.radians(a)), 190, (1., .90, .66), 2.4)]
    F.ryst = [(34.099, 26)]; return F
def s_valg(t):
    F = Felt(); B = ((1010, 'HAM', 35.321), (1370, 'MIG', 36.161))
    def g(c):
        for y, o, tt in B:
            a = d_(t, 34.90, 35.05); q = skia.Path(); q.addRect(skia.Rect.MakeXYWH(140, y - 130, 250, 250)); c.drawPath(udsn(q, d_(t, 34.86, 35.2)), pen(streg=24))
            if t > tt - .06: TX.skriv(c, o, 470, y + 108, 268, pen(d_(t, tt - .06, tt)), just='v')
    F.creme = tegn(g)
    def h(c):
        y = B[0][0]; a, b = d_(t, 35.40, 35.50), d_(t, 35.52, 35.62)
        if a > 0: c.drawLine(120, y - 160, 120 + 290 * a, y - 160 + 310 * a, pen(streg=40))
        if b > 0: c.drawLine(410, y - 160, 410 - 290 * b, y - 160 + 310 * b, pen(streg=40))
    F.roed = tegn(h) if t > 35.38 else None; F.ryst = [(35.52, 12), (36.161, 5)]; return F
MSP = [(330, 1990), (340, 1760), (330, 1500), (345, 1250), (335, 1020), (338, 880)]
def _to(t, t0, blom=None):
    """hans rigtige fodspor og hendes, som mangler (stiplet), ét skridt pr. halve slag"""
    F = Felt(); L = MSP; L2 = [(x + 400, y + 40) for x, y in MSP]; dt = SLAG / 2; ab = tegn(lambda c: spor(c, t, L, t0, dt, 270, pen())); ri = tegn(lambda c: spor(c, t, L, t0, dt, 270, pen(0), pen())); F.ned_b = np.clip(ab - ri, 0, 1); F.ned_a = ri; F.tone = .25 + .42 * np.clip(ab - .55 * ri, 0, 1)
    F.creme = tegn(lambda c: spor(c, t, L2, t0 + dt * .5, dt, 218, pen(.96, streg=9, stiplet=(22, 17)))); return F, L2, dt
def s_gaaet(t): return _to(t, 37.10)[0]
RL = (LAV[0] * .335, LAV[1] * .335)
SK_M, SK_K = (860, 905), (985, 1185)
def s_staaet(t, nat=False):
    F = Felt(); R = (HOEJ[0] * 1.15, HOEJ[1] * 1.15) if nat else RL; a = d_(t, 39.45, 39.86) if not nat else 1.
    if nat: pm, pk = (185, 890), (505, 890)
    else: pm, pk = SK_M, SK_K
    m = skyggesti(mand(), pm[0], pm[1], 930 if not nat else 810, R, 1.0 if not nat else -1.); k = skyggesti(kvinde(), pk[0], pk[1], 930 if not nat else 810, R, 1.0 if not nat else -1.); vind = 1.5 * math.sin(t * 2.2)
    F.skyg = tegn(lambda c: c.drawPath(m, pen(.88, slor=3.5))) * float(glat(a)); F.ned_a = tegn(lambda c: [trin(c, pm[0] + s * 44, pm[1] - 6, 8 * s + (180 if nat else 215), 150, s, pen()) for s in (-1, 1)]) * float(a > .3)
    q = ud(d_(t, 39.85, 40.55)) if not nat else 1.; F.creme = tegn(lambda c: c.drawPath(k, pen(.95 * min(1, q * 1.5), streg=10, stiplet=(26, 20), fase=0))) if q > 0 else None; return F, k
def s_staaet1(t): return s_staaet(t)[0]
BC = (540, 1210, 790)
def s_alene(t):
    F = Felt(); U = []; bl, mid, (cx, cy, w, h) = G.blade(); k = BC[2] / w; n = len(bl); dt = SLAG / 2; t0 = 45.386 - dt * (n - 1); o = [q % n for q in (0, 5, 9, 2, 11, 7, 3, 12, 6, 1, 10, 4, 8)] if n == 13 else [(i * 5) % n for i in range(n)]; ind_ = fjeder((t - 41.55) / .5) if t > 41.55 else 0
    if ind_ > 0:
        kx, ky = BC[0] - (cx - w / 2) * k, BC[1] - (cy - h / 2) * k
        for j, i in enumerate(o):
            im, v = bl[i]; tt = t0 + j * dt; d = t - tt; a = math.radians(v)
            if d <= 0: U.append(Ting(im, BC[0] + (kx - BC[0]) * ind_, BC[1] + (ky - BC[1]) * ind_, BC[2] * ind_, 0, z=34, bid=0))
            else:
                e = ud(d / .62); R = 330 * e; hh = 170 * math.sin(math.pi * kl(d / .62)); dr = (70 if j % 2 else -60) * e; x, y = BC[0] + (300 + R) * math.cos(a) * 1.02, BC[1] + (300 + R * .45) * math.sin(a) + 14 * e; sx, sy = (w / 2 - cx) * k, (h / 2 - cy) * k; r_ = .40 * BC[2]; bx, by = r_ * math.cos(a), r_ * math.sin(a); r = math.radians(dr); vx, vy = sx - bx, sy - by; x0 = BC[0] + bx + (x - BC[0] - bx) * e * .8; y0 = BC[1] + by + (y - BC[1] - by) * e * .8
                U.append(Ting(im, x0 + math.cos(r) * vx - math.sin(r) * vy, y0 + math.sin(r) * vx + math.cos(r) * vy, BC[2], dr, z=8 + hh + 26 * (1 - e), bid=.5 if d > .62 else 0))
        U.append(Ting(mid, BC[0] + (kx - BC[0]) * ind_, BC[1] + (ky - BC[1]) * ind_, BC[2] * ind_, 0, z=40, bid=0))
    F.ting = blaes(t, 46.02, U, -.7, -.5); j = min(n - 1, int((t - t0) / dt + 1e-3)) if t >= t0 else -1; s = 'ELSKER MIG' if (n - 1 - j) % 2 else 'ELSKER MIG IKKE'
    if j >= 0 and t < 46.1: F.creme = tegn(lambda c: TX.skriv(c, s, 540, 1800, 116, pen(min(1, .4 + (t - t0 - j * dt) / .06))))
    F.ryst = [(43.284, 6), (45.386, 12)]; return F
def ildfluer(t, n=14, a=1.):
    r = np.random.default_rng(3); L = []
    for i in range(n): p, q = r.uniform(80, 1000), r.uniform(760, 1850); f, g = r.uniform(.4, .9), r.uniform(0, 6.28); L.append((p + 60 * math.sin(t * f + g), q + 40 * math.cos(t * f * 1.3 + g), 26, (.75, 1., .25), 2.6 * a * max(0, math.sin(t * f * 2.2 + g * 2)) ** 2))
    return L
def s_gaaet2(t):
    F, L2, dt = _to(t, 46.32); U = []; s = skia.Path(); s.moveTo(*L2[0]); [s.quadTo(*L2[i], (L2[i][0] + L2[i + 1][0]) / 2, (L2[i][1] + L2[i + 1][1]) / 2) for i in range(1, len(L2) - 1)]; s.lineTo(*L2[-1]); n = int(skia.PathMeasure(s, False).getLength() / (218 * .82))
    for i in range(n):
        x, y, v = punkt(s, (i + .5) / n); sd = 1 if i % 2 else -1; a = math.radians(v); x += -math.sin(a) * sd * 218 * .3; y += math.cos(a) * sd * 218 * .3; q = saal(218, sd); M = skia.Matrix(); M.setRotate(v + 90 + sd * 6); M.postTranslate(x, y); z = skia.Path(); q.transform(M, z); U += blomster(t, saml_(i, z), 46.32 + dt * (i + .9), 46.32 + dt * (i + 2.1), 46)
    F.ting = U; F.lamper = ildfluer(t, a=d_(t, 46.3, 47)); return F
_SA = {}
def saml_(i, z):
    if i not in _SA: _SA[i] = saml(z, 37, 20 + i)
    return _SA[i]
def s_staaet2(t):
    F, k = s_staaet(t, True)
    if 'k' not in _SA: _SA['k'] = sorted(saml(k, 50, 7), key=lambda u: u[1]); n = len(_SA['k']); _SA['k'] = [(*u[:4], i / n) for i, u in enumerate(_SA['k'])]
    F.ting = blomster(t, _SA['k'], 48.75, 49.75, 60); F.lamper = ildfluer(t); return F
def s_liste(t):
    # sedlen glider ind nedefra: kom den fra kameraet, blev skaermen hvid paa ét billede
    F = Felt(); q = kl((50.872 - t) / .30) ** 1.5; U = [Ting(lambda: G.liste(t), 540 + 260 * q, 1262 + 1500 * q, 800 * (1 + .10 * q), -2.5 + 16 * q, z=8 + 130 * q, bid=.5)] if t > 50.58 else []; F.ting = blaes(t, 55.02, U, 1., .45, 8200); F.ryst = [(50.872, 18), (51.19, 6), (51.77, 6), (52.35, 6)]; return F

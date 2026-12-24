"""Danske sedler, der ligner rigtige i rummet: de bøjer, drejer, flyver, lander og bliver talt.
Billederne er brugerens egne (assets/penge). Aldrig som en flad 1:1-kopi: altid i bevægelse, skrå, buet eller delvist dækket.

    seddel.en(c, x, y, 420, rx=30, ry=40, rz=-12, boej=.05)        én seddel i rummet
    seddel.regn(c, t, 26, T=4., lag='bag')                         regn i lag: 'bag' tegnes før personen, 'foran' efter (U1). Looper efter T sekunder
    seddel.bue(c, t, t0, (-300, 900), (560, 300), (1400, 1200))     forbi kameraet på 0,4 s med sløring (R12)
    seddel.bunke(c, t, tider, 540, 1100)                           én seddel lander på hvert tidspunkt, set oppefra (T1)
    seddel.vifte(c, 540, 1200, 7, k)                               foldes ud som en vifte, k = 0 til 1
    seddel.skilt(c, 540, 420, 'LAPPER', n)                          "42 LAPPER | 42.000 kr." """
from faelles import *

FOTO = os.path.join(D, 'maerker', 'foto')
@functools.lru_cache(None)
def billede(v=1000):
    """forsiden: 1000 fra 2009-serien, 500, 200 og 100 med den brede farvestribe (de nyeste), 50 den ældre"""
    f = os.path.join(FOTO, 'seddel-%d.webp' % v)
    if os.path.exists(f): return fra_np(cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGBA))
    a = cv2.imread(PENGE + 'seddel-%d.png' % v, cv2.IMREAD_UNCHANGED); assert a is not None, PENGE; a = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA)
    if a.shape[1] < 500: a = cv2.resize(a, None, fx=2.5, fy=2.5, interpolation=cv2.INTER_CUBIC)
    return fra_np(a)
BR = {1000: 1., 500: .939, 200: .879, 100: .818, 50: .758}                                              # bredden i forhold til tusindlappen
FARVE = {1000: '#c8242c', 500: '#1f55a8', 200: '#3f9b45', 100: '#e08a1e', 50: '#7b5aa6'}
@functools.lru_cache(None)
def bagside(v=1000):
    """vores egen bagside i sedlens farver: bølger, stort tal og en solvogn. Ikke en kopi"""
    w, h = 1082, 460; f = rgb(FARVE[v])
    def g(c):
        c.drawRect(rekt(0, 0, w, h), forloeb((0, 0), (w, h), [.90 + .10 * f, .80 + .18 * f, .93 + .06 * f]))
        for i in range(46):
            q = skia.Path(); [(q.moveTo if x == 0 else q.lineTo)(x * 12., h * (i / 45) + 15 * math.sin(x * .17 + i * .34) + 8 * math.sin(x * .05 - i * .2)) for x in range(92)]; c.drawPath(q, P(f, .16, streg=1.6))
        for r in range(34, 190, 13): c.drawCircle(700, 232, r, P(f, .20, streg=2.2))
        c.drawCircle(700, 232, 118, P(f, .22)); [c.drawLine(700 + 122 * math.cos(a), 232 + 122 * math.sin(a), 700 + 176 * math.cos(a), 232 + 176 * math.sin(a), P(f, .34, streg=3)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
        B = P(f * .55, .72); c.drawCircle(600, 352, 34, P(f * .55, .72, streg=8)); c.drawCircle(806, 352, 34, P(f * .55, .72, streg=8)); c.drawLine(560, 316, 900, 316, P(f * .55, .72, streg=8)); c.drawPath(sti((866, 300), (850, 250, 884, 236, 912, 232), (922, 204), (936, 228), (960, 246), (948, 260), (926, 256), (924, 300), (936, 350), (918, 350), (906, 312), (884, 312), (876, 350), (858, 350)), B)
        tekst(c, str(v), 54, 158, 'halvsmal', 150, P(f * .8), just='v'); tekst(c, 'KRONER', 60, 214, 'halvsmal', 52, P(f * .8), just='v'); c.drawRect(rekt(0, 0, 44, h), P(f)); c.drawRect(rekt(300, 0, 26, h), P(f * .7, .35))
    return flade(w, h, g, 1)
def en(c, x, y, b, v=1000, skygge=None, **k):
    """én seddel. b = tusindlappens bredde, de andre bliver smallere som i virkeligheden. skygge = (dx, dy, slør, alfa) på fladen bagved. Resten går til faelles.buet (rx, ry, rz, boej, fase, vrid, lys, a)"""
    b = b * BR.get(v, 1.)
    if skygge:                                                                                       # skyggen skal ligge under
        px, py = ark(int(1082 * BR.get(v, 1.)), 460, x, y, b, **{**k, 'n': (10, 2)})[:2]; kontaktskygge(c, px, py, *skygge)
    return buet(c, billede(v), x, y, b, bag=bagside(v), **k)
def _flyv(i, seed):
    r = R_(seed * 1000 + i); return dict(x=r.uniform(0, 1), z=r.uniform(0, 1), f=r.uniform(0, 1), ry=r.integers(1, 4) * r.choice([-1, 1]), rx=r.integers(0, 3) * r.choice([-1, 1]), a0=r.uniform(0, 360), b0=r.uniform(0, 360), rz=r.uniform(-50, 50), sv=r.uniform(30, 120), fs=r.uniform(0, 6.28), bo=r.uniform(.03, .085), v=r.uniform(0, 1), vr=r.uniform(-.25, .25))
def regn(c, t, n=24, T=4., seed=1, lag='alt', bredde_=(150, 620), fart=1., vaerdier=(1000,), styrke=1., vind=0., omr=(-120, W + 120)):
    """sedler der falder. z = 0 er langt væk (lille, langsom), 1 er tæt på (stor, hurtig, sløret). Looper sømløst efter T sekunder"""
    q = sorted([_flyv(i, seed) for i in range(n)], key=lambda d: d['z'])
    for i, d in enumerate(q):
        z = d['z']
        if (lag == 'bag' and z > .6) or (lag == 'foran' and z <= .6) or i / n > styrke: continue
        runder = 1 + int(round(2 * z * fart)); u = (t / T * runder + d['f']) % 1; b = lin(bredde_[0], bredde_[1], z ** 1.6); y = lin(-b, H + b, u); w = 2 * math.pi * t / T
        x = lin(omr[0], omr[1], d['x']) + d['sv'] * math.sin(w * runder + d['fs']) + vind * (u - .5); v = vaerdier[int(d['v'] * len(vaerdier))]; k = dict(ry=d['b0'] + 360 * d['ry'] * t / T, rx=25 * math.sin(w + d['fs']) + 360 * d['rx'] * t / T + d['a0'] * .1, rz=d['rz'] + 14 * math.sin(w * 2 + d['fs']), boej=d['bo'], fase=w * 2 + d['fs'], vrid=d['vr'], amb=.52)
        if z > .72:                                                                                  # tæt på: bevægelsessløring i faldretningen
            dy = (H + 2 * b) * runder / T / 30 * .55
            en(c, x, y, b, v, spor=[dict(y=y + (j / 15 - .5) * dy * 2) for j in range(16)], ss=.5, n=(14, 3), **k)
        else: en(c, x, y, b, v, n=(16, 3), **k)
def bue(c, t, t0, p0, p1, p2, hv=.42, b=(260, 720), v=1000, seed=0):
    """flyver forbi kameraet i en bue og drejer om sig selv, med sløring og lys kant"""
    r = R_(seed + 5); f = [r.uniform(0, 360), r.choice([-1, 1]) * r.uniform(300, 560), r.uniform(-40, 40)]; L = []
    for j in range(18):
        u = (t - t0 - j / 17 / 30 * .7) / hv
        if 0 < u < 1: L.append(dict(x=(1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0], y=(1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1], b=lin(b[0], b[1], u), ry=f[0] + f[1] * u, rx=30 + 60 * u, rz=f[2] + 60 * u, fase=9 * u))
    if L: buet(c, billede(v), b=b[1], bag=bagside(v), spor=L, ss=.6, boej=.07, n=(16, 3))
def bunke(c, t, tider, x=540, y=1050, spred=(270, 210), b=470, v=(1000,), seed=3, vis=None):
    """set oppefra: en seddel smækkes ned på hvert tidspunkt (0,10 s fald, lille hop), drejet op til 30 grader og med skygge"""
    n = 0
    for i, t0 in enumerate(tider):
        if t < t0 - .10: break
        n += t >= t0; r = R_(seed * 977 + i); a = r.uniform(0, 6.28); q = math.sqrt(r.uniform(0, 1)); xx, yy = x + spred[0] * q * math.cos(a), y + spred[1] * q * math.sin(a); k = ind(del_(t, t0 - .10, t0)); op = 1 - k; h = .05 * math.exp(-16 * max(0, t - t0)) * (t >= t0)
        en(c, xx, yy - 340 * op, b * (1 + .75 * op + h), v[i % len(v)], rz=r.uniform(-32, 32) + 24 * op, rx=26 * op, boej=.014 + .05 * op, fase=r.uniform(0, 6), a=min(1, k * 3 + .25), skygge=(7 + 60 * op, 9 + 90 * op, 6 + 26 * op, .36 * (1 - .6 * op)), n=(12, 2), amb=.72)
    return n
def vifte(c, x, y, n=7, k=1., b=520, v=(1000,), vinkel=74, radius=.62):
    """foldes ud fra et punkt under hånden eller lommen"""
    for i in range(n):
        a = (i / max(1, n - 1) - .5) * vinkel * ud(k) * 2 * .5; r = b * radius; en(c, x + r * math.sin(math.radians(a)) * 1.0, y - r * math.cos(math.radians(a)), b, v[i % len(v)], rz=a - 90, boej=.02, fase=i, skygge=(4, 6, 8, .35), n=(12, 2), amb=.70, ry=6)
def _tus(n): return f'{int(n):,}'.replace(',', '.')
def skilt(c, x, y, ord_, n, enhed=1000, b=820, bund='#efe6d2', blaek='#151515', roed='#c8242c', k=1.):
    """tælleskiltet: '42 LAPPER | 42.000 kr.' Skriv det samme tal, som sangen siger"""
    h = b * .19; c.save(); c.translate(x, y); c.scale(k, k); c.drawRoundRect(rekt(-b / 2 + 8, -h / 2 + 10, b, h), 14, 14, P((0, 0, 0), .4, slor=12)); c.drawRoundRect(rekt(-b / 2, -h / 2, b, h), 14, 14, P(bund)); c.drawRoundRect(rekt(-b / 2 + 9, -h / 2 + 9, b - 18, h - 18), 8, 8, P(roed, streg=4))
    st = h * .62; o = '%d %s' % (n, ord_); kr = _tus(n * enhed) + ' kr.'; tekst(c, o, -b / 2 + b * .285, st * .35, 'smal', pas(o, 'smal', b * .48, st), P(blaek)); c.drawLine(b * .05, -h * .30, b * .05, h * .30, P(roed, streg=4)); tekst(c, kr, b * .275, st * .35, 'smal', pas(kr, 'smal', b * .38, st), P(roed)); c.restore()
if __name__ == '__main__':
    S = skia.Surface(2200, 1500); c = S.getCanvas(); c.clear(far('#26402f').toColor()); M = [(330, 260, dict(ry=30, rx=20, rz=-10, boej=.05)), (980, 240, dict(ry=-55, rx=-20, rz=14, boej=.07, fase=2)), (1500, 250, dict(ry=170, rx=20, rz=8, boej=.05)), (1950, 260, dict(ry=80, rx=10, rz=12, boej=.06, fase=1))]
    for x, y, k in M: en(c, x, y, 520, skygge=(26, 34, 18, .35), **k)
    en(c, 260, 620, 360, 500, rz=-14, ry=30, boej=.06, skygge=(14, 18, 10, .35)); en(c, 640, 640, 360, 200, rz=12, ry=-34, boej=.06, skygge=(14, 18, 10, .35)); en(c, 1000, 620, 360, 100, rz=-6, ry=200, boej=.06, skygge=(14, 18, 10, .35))
    bunke(c, 9, np.arange(18) * .1, 1640, 800, (330, 200), 430); vifte(c, 520, 1380, 7, 1, 430); skilt(c, 1640, 1240, 'LAPPER', 42); bue(c, .22, 0, (900, 1300), (1100, 700), (1400, 1300)); import sys; ud_ = sys.argv[1] if len(sys.argv) > 1 else 'seddel.png'; S.makeImageSnapshot().save(ud_)
    import time; S = skia.Surface(W, H); c = S.getCanvas(); c.clear(far('#171a26').toColor()); a = time.time(); regn(c, 1.3, 30); print('regn %.2f s' % (time.time() - a)); S.makeImageSnapshot().save(ud_.replace('.png', '-regn.png'))

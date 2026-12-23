"""Seddeltælleren (T2): sedlerne flimrer igennem, og tallet løber op til det, sangen siger.

    seddeltaeller.tegn(c, 540, 1150, 820, t, t0, t1, 42)            tæller fra t0 til t1. vis='kr' viser 42.000 i stedet for 42"""
from seddel import *
from seddel import _tus
@functools.lru_cache(4)
def _krop(farve, px=1000):
    f = rgb(farve); l = np.clip(f * 1.25 + .06, 0, 1); S = skia.Surface(px, 980); c = S.getCanvas(); c.clear(0)
    c.drawRoundRect(rekt(90, 120, 820, 800), 60, 60, forloeb((0, 120), (0, 920), [l, f, f * .62], [0, .35, 1])); c.drawPath(sti((150, 130), (190, 20), (810, 20), (850, 130)), forloeb((0, 20), (0, 130), [f * .5, f * .85])); c.drawRoundRect(rekt(170, 96, 660, 44), 20, 20, P((.03, .03, .04))); c.drawRoundRect(rekt(90, 120, 820, 800), 60, 60, P(np.clip(l + .12, 0, 1), .55, streg=5))
    c.drawRoundRect(rekt(150, 210, 700, 210), 26, 26, P((.02, .02, .025))); c.drawRoundRect(rekt(150, 210, 700, 210), 26, 26, P((0, 0, 0), .6, streg=8)); c.drawRoundRect(rekt(162, 222, 676, 90), 20, 20, forloeb((0, 222), (0, 312), [(1, 1, 1, .13), (1, 1, 1, .02)]))
    for i, (n, q) in enumerate((('START', '#2f9e58'), ('NUL', '#c8242c'), ('+', '#e0b23a'), ('BUNDT', '#7d858d'))): x = 235 + i * 177; c.drawRoundRect(rekt(x - 66, 452, 132, 62), 18, 18, P(rgb(q) * .55)); c.drawRoundRect(rekt(x - 66, 446, 132, 60), 18, 18, P(q)); tekst(c, n, x, 488, 'halvsmal', 34, P('#ffffff'))
    c.drawPath(sti((130, 560), (870, 560), (850, 850), (150, 850)), P((.025, .025, .03))); c.drawPath(sti((130, 560), (870, 560), (862, 600), (138, 600)), P((0, 0, 0))); [c.drawRoundRect(rekt(x, 852, 90, 26), 10, 10, P(f * .4)) for x in (190, 720)]; return S.makeImageSnapshot()
def tegn(c, x, y, b, t, t0, t1, n, enhed=1000, vis='antal', farve='#c9ccd2', cifre=None, v=1000):
    """x = midten, y = bunden, b = maskinens bredde"""
    s = b / 820; k = del_(t, t0, t1); tal = int(round(n * k)); ko = 0 < k < 1; ryst = 2.2 * math.sin(t * 190) * ko; c.save(); c.translate(x + ryst, y); c.scale(s, s); c.translate(-500, -920); c.drawOval(rekt(60, 880, 880, 80), P((0, 0, 0), .5, slor=22))
    for i in range(int(lin(14, 1, k))): en(c, 500 + (i * 37 % 9) - 4, 70 - i * 6.5, 600, v, rx=66, boej=.004, n=(8, 2), amb=.80)      # stakken, der skal tælles
    c.drawImage(_krop(farve), 0, 0, LIN); antal = min(22, max(0, tal))
    c.save(); c.clipPath(sti((130, 560), (870, 560), (850, 850), (150, 850)), doAntiAlias=True)
    for i in range(antal): en(c, 500 + (i * 53 % 13) - 6, 826 - i * 5.2, 600, v, rx=62, rz=(i * 29 % 5) - 2, boej=.004, n=(8, 2), amb=.76)
    if ko:                                                                                              # flimrer ned, to stillinger pr. billede
        f = (t * 15) % 1
        for q in ((f) % 1, (f + .5) % 1): en(c, 500, lin(590, 826 - antal * 5.2, q), 600, v, rx=lin(20, 62, q), boej=.02, fase=q * 6, n=(10, 2), amb=.72, spor=[dict(y=lin(590, 826 - antal * 5.2, min(1, max(0, q + (j - 3) * .05)))) for j in range(7)])
    c.restore(); m = tal * enhed if vis == 'kr' else tal; o = _tus(m).replace('.', '') ; cf = cifre or len(str(n * enhed if vis == 'kr' else n)); st = min(150, 640 / max(1, cf) / .82); slukket = '8' * cf; bl = 1. if k < 1 or (t - t1) > .8 or int((t - t1) / .10) % 2 == 0 else .35
    tekst(c, slukket, 812, 372 if st > 120 else 355, 'tal', st, P((.35, .03, .03), .35), just='h'); [tekst(c, o, 812, 372 if st > 120 else 355, 'tal', st, P((1., .16, .10), a * bl, slor=q), just='h') for q, a in ((18, .8), (0, 1))]; c.restore(); return tal

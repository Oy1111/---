"""6 BILLEDBOGEN (efter 'Han var 10, da han gik ind ad den forkerte dør'): papirklip i sort, creme og ét rødt, lyskegler, en dreng der ser det hele, og ord der er delt i sort og hvidt over lyskanten. Dramaet i gården er et rigtigt teater med rødt tæppe. ZK - Drama i gården"""
from f16 import *
import maerker, r01_plakaten as pk
ORD, N, T = laes('r06'); O_ = [w[1] for w in ORD]
SO, CR, SK, GR, MO = (17, 15, 14), (233, 226, 208), (178, 168, 150), (112, 106, 98), (52, 49, 46); RO, RM = (200, 32, 28), (134, 18, 20); HU, HS = (216, 196, 162), (160, 136, 104)
A_, B_, C_, D_, E_ = 0., 1.12, 2.62, 3.82, 6.24; D2 = 4.94
TX = Fraser(ORD, [(["DER' *DRAMA*", "_i_ GÅRDEN"], B_), (["DER' *DRAMA*", "_i_ GÅRDEN"], C_ + .12), (['*ZK*', 'HAHA'], D2, dict(cap=(150, 300), y=230)), (["_han_ DRØMT'", "OM _at_ RUL' _i_ _en_"], E_), (['*LAMBORGHINI*'], T + .3)], y=230, cap=(112, 178), max=900, luft=48, mellem=.26)
for i, F in enumerate(TX.F):
    for j, o in enumerate(F[0]): o['roed'] = o['st'] == 'k'; o['v'] = (-1.4, 1.1, -.6, 1.6, .5)[(i * 2 + j) % 5]
# ---------- papir: flader med skygge og kornet halvskygge ----------
def flad(c, q, f, sk=0, dx=10, dy=14, a=.42): sk and (c.save(), c.translate(dx * sk, dy * sk), c.drawPath(q, P((0, 0, 0), a, sloer=5 * sk)), c.restore()); c.drawPath(q, P(f) if isinstance(f, tuple) else f)
def halv(c, q, tegn): c.save(); c.clipPath(q, True); tegn(); c.restore()
@lru_cache(None)
def _papir(): return 1 + (stoej(71, W, H, 1.1) * .030 + stoej(72, W, H, 2.6) * .022 + stoej(73, W, H, 60) * .020)[..., None]
@lru_cache(None)
def _stip(k): return stoej(80 + k, W, H, .75)[..., None]
def rul(c, x, y, r, f): c.drawCircle(x, y, r, P(f))
# ---------- drengen ----------
def dreng(c, x, y, s, blik=(0., 0.), luk=0., mund=0., hat=True, arm=True):
    """hovedet er 2*s bredt; (x, y) er midten af ansigtet"""
    q = lambda *p: blod([(x + a * s, y + b * s) for a, b in p]); h = q((-.80, -.30), (-.78, .30), (-.52, .82), (0, 1.06), (.52, .82), (.78, .30), (.80, -.30), (.5, -.86), (-.5, -.86)); hals = sti([(x - .30 * s, y + .8 * s), (x + .30 * s, y + .8 * s), (x + .36 * s, y + 1.45 * s), (x - .36 * s, y + 1.45 * s)])
    kr = q((-.36, 1.26), (-.95, 1.44), (-1.38, 1.74), (-1.52, 2.4), (-1.5, 3.4), (1.5, 3.4), (1.52, 2.4), (1.38, 1.74), (.95, 1.44), (.36, 1.26)); flad(c, kr, CR, 1.4); halv(c, kr, lambda: [c.drawPath(blod([(x - 1.7 * s, y + (1.50 + .34 * i) * s), (x, y + (1.62 + .34 * i) * s), (x + 1.7 * s, y + (1.50 + .34 * i) * s), (x + 1.7 * s, y + (1.67 + .34 * i) * s), (x, y + (1.79 + .34 * i) * s), (x - 1.7 * s, y + (1.67 + .34 * i) * s)]), P(SO)) for i in range(7)] + [c.drawRect(R(x + .55 * s, y + s, x + 2 * s, y + 4 * s), P((0, 0, 0), .22))]); c.drawPath(q((-.42, 1.26), (0, 1.52), (.42, 1.26), (.36, 1.18), (-.36, 1.18)), P(RO))
    c.drawPath(hals, P(HS)); [flad(c, q((sd * .76, -.12), (sd * .96, -.20), (sd * 1.0, .08), (sd * .88, .30), (sd * .74, .24)), HU if sd < 0 else HS, .5) for sd in (-1, 1)]; flad(c, h, HU, 1.); halv(c, h, lambda: c.drawPath(q((.30, -1.1), (.52, -.3), (.44, .3), (.10, .8), (.0, 1.2), (1.1, 1.2), (1.1, -1.1)), P(HS, .62)))
    for sd in (-1, 1):
        ex, ey = x + sd * .36 * s, y + .06 * s; oe = q((sd * .36 - .25, .06), (sd * .36 - .16, -.17), (sd * .36, -.24), (sd * .36 + .16, -.17), (sd * .36 + .25, .06), (sd * .36 + .14, .25), (sd * .36, .30), (sd * .36 - .14, .25))
        if luk < .5: c.drawPath(oe, P((246, 242, 232))); halv(c, oe, lambda: (rul(c, ex + blik[0] * .11 * s, ey + (.03 + blik[1] * .09) * s, .165 * s, (30, 22, 18)), rul(c, ex + blik[0] * .11 * s + .05 * s, ey + (-.04 + blik[1] * .09) * s, .05 * s, (255, 255, 255)))); c.drawPath(q((sd * .36 - .25, .04), (sd * .36 - .16, -.17), (sd * .36, -.24), (sd * .36 + .16, -.17), (sd * .36 + .25, .04)), P(SO, 1, .045 * s)) if 0 else c.drawPath(blod([(ex - .25 * s, ey), (ex - .15 * s, ey - .22 * s), (ex, ey - .29 * s), (ex + .15 * s, ey - .22 * s), (ex + .25 * s, ey)], False), P(SO, 1, .05 * s))
        else: c.drawPath(blod([(ex - .22 * s, ey + .02 * s), (ex, ey + .12 * s), (ex + .22 * s, ey + .02 * s)], False), P(SO, 1, .05 * s)); [c.drawLine(ex + k * .16 * s, ey + (.10 - .03 * abs(k)) * s, ex + k * .20 * s, ey + .19 * s, P(SO, 1, .03 * s)) for k in (-1, 0, 1)]
        c.drawPath(blod([(ex - sd * -.20 * s, ey - .40 * s), (ex, ey - .46 * s), (ex + sd * -.20 * s, ey - .36 * s)], False), P(SO, 1, .06 * s))
    c.drawPath(blod([(x + .02 * s, y + .26 * s), (x + .09 * s, y + .44 * s), (x - .02 * s, y + .48 * s)], False), P((122, 96, 70), 1, .04 * s)); [rul(c, x + a * s, y + b * s, .016 * s, (150, 104, 74)) for a, b in ((-.56, .40), (-.48, .47), (-.62, .50), (.56, .40), (.48, .47), (.63, .49))]
    if mund: c.drawOval(R(x - .10 * s, y + (.70 - .09 * mund) * s, x + .10 * s, y + (.70 + .09 * mund) * s), P((92, 24, 22)))
    else: c.drawPath(blod([(x - .13 * s, y + .70 * s), (x, y + .735 * s), (x + .13 * s, y + .69 * s)], False), P((140, 62, 50), 1, .045 * s))
    if hat: k = q((-.86, -.28), (-.90, -.70), (-.62, -1.16), (0, -1.34), (.62, -1.16), (.90, -.70), (.86, -.28), (0, -.46)); flad(c, k, RO, .8); halv(c, k, lambda: (c.drawPath(q((.2, -1.4), (.42, -.8), (.36, -.2), (1.1, -.2), (1.1, -1.4)), P(RM, .75)), c.drawPath(blod([(x, y - 1.36 * s), (x - .06 * s, y - .9 * s), (x, y - .4 * s)], False), P(RM, .9, .03 * s)))); br = q((-.92, -.30), (-1.36, -.12), (-1.42, .02), (-1.02, .0), (-.5, -.24), (0, -.36), (.1, -.44), (-.5, -.42)); flad(c, br, RM, .6); rul(c, x, y - 1.33 * s, .07 * s, RM)
# ---------- 1: teatret i gården ----------
def facade(c, p, nx, ny, taendt, sk=1.):
    """husmur mellem fire hjørner med vinduer; p = (ø.v., ø.h., n.h., n.v.)"""
    a, b, d, e = (np.array(z, float) for z in p); f = lambda u, v: tuple((a * (1 - u) + b * u) * (1 - v) + (e * (1 - u) + d * u) * v); c.drawPath(sti([a, b, d, e]), P(tuple(int(z * sk) for z in GR))); [c.drawLine(*f(0, v), *f(1, v), P((78, 73, 67), .8, 2.5)) for v in np.linspace(.02, .98, 26)]
    for i in range(nx):
        for j in range(ny): u0, v0 = (i + .24) / nx, (j + .22) / ny; u1, v1 = (i + .76) / nx, (j + .80) / ny; on = taendt(i, j); r = [f(u0, v0), f(u1, v0), f(u1, v1), f(u0, v1)]; c.drawPath(sti(r), P(CR if on else SO)); c.drawPath(sti(r), P(CR if not on else SO, 1 if on else .55, 4)); c.drawLine(*f((u0 + u1) / 2, v0), *f((u0 + u1) / 2, v1), P(SO if on else CR, 1 if on else .5, 4)); c.drawLine(*f(u0, v0 * .62 + v1 * .38), *f(u1, v0 * .62 + v1 * .38), P(SO if on else CR, 1 if on else .5, 4))
def raab(c, x, y, h, sd, f):
    """en silhuet, der råber med armen strakt frem mod den anden"""
    q = lambda a, b: (x + sd * a * h, y - b * h); p = P(SO); k = pk.kap; v = .02 * np.sin(f)
    for g, z in ((.10, 1), (-.12, 0)): k(c, q(0, .48), q(g * .7, .25), .062 * h, .046 * h, p); k(c, q(g * .7, .25), q(g * 1.2, .03), .046 * h, .030 * h, p); c.drawPath(blod([q(g * 1.2 - .04, .045), q(g * 1.2 + .03, .05), q(g * 1.2 + .10, .0), q(g * 1.2 - .05, .0)]), p)
    c.drawPath(blod([q(-.09, .84), q(.08, .85), q(.12, .70), q(.09, .46), q(-.10, .46), q(-.13, .66)]), p); k(c, q(.06, .79), q(.22, .74 + v), .044 * h, .034 * h, p); k(c, q(.22, .74 + v), q(.38, .82 + 2 * v), .034 * h, .024 * h, p); c.drawLine(*q(.38, .82 + 2 * v), *q(.44, .845 + 2 * v), P(SO, 1, .022 * h)); k(c, q(-.07, .79), q(-.16, .62), .044 * h, .034 * h, p); k(c, q(-.16, .62), q(-.06, .52), .034 * h, .026 * h, p); k(c, q(.02, .84), q(.03, .90), .036 * h, .036 * h, p); c.drawOval(R(min(q(-.035, 0)[0], q(.085, 0)[0]), y - 1.0 * h, max(q(-.035, 0)[0], q(.085, 0)[0]), y - .865 * h), p); c.drawPath(sti([q(-.05, .945), q(-.02, 1.015), q(.07, 1.01), q(.095, .955), q(.17, .945), q(.17, .935)]), p); c.drawPath(sti([q(.09, .905), q(.055, .895), q(.085, .88)]), P(CR))
def sc_gaard(c, t):
    c.drawPaint(P(SO)); z = 1 + .07 * t; c.save(); c.translate(540, 1150); c.scale(z, z); c.translate(-540, -1150); r = np.random.default_rng(3); ta = r.random((3, 9, 9)) < .36
    facade(c, [(300, 560), (780, 560), (780, 1150), (300, 1150)], 4, 4, lambda i, j: ta[0, i, j], .8); facade(c, [(-120, 120), (300, 560), (300, 1150), (-120, 1500)], 3, 4, lambda i, j: ta[1, i, j], 1.0); facade(c, [(780, 560), (1200, 120), (1200, 1500), (780, 1150)], 3, 4, lambda i, j: ta[2, i, j], .62)
    c.drawPath(sti([(-120, 1500), (300, 1150), (780, 1150), (1200, 1500), (1200, 2100), (-120, 2100)]), P((34, 31, 29))); c.drawPath(sti([(486, -40), (594, -40), (1010, 1500), (70, 1500)]), P(CR, .34)); c.drawPath(sti([(510, -40), (570, -40), (880, 1500), (200, 1500)]), P(CR, .40)); c.drawOval(R(60, 1330, 1020, 1660), P(SK)); c.drawOval(R(150, 1360, 930, 1625), P(CR))
    for x, sd in ((330, 1), (750, -1)): c.save(); c.translate(x, 1510); c.scale(1, -.42); c.skew(sd * -.5, 0); raab(c, 0, 0, 0.001, sd, 0); c.restore(); c.drawOval(R(x - 120, 1490, x + 120, 1535), P((0, 0, 0), .35, sloer=8)); raab(c, x, 1512 - 10 * abs(np.sin(5.81 * t + (sd > 0))), 520, sd, 12 * t + sd)
    for i in range(7): a = -2.5 + i * .33; l = 1 if (t * 7) % 2 < 1 else .7; c.drawLine(540 + 60 * np.cos(a), 1040 + 60 * np.sin(a), 540 + 130 * l * np.cos(a), 1040 + 130 * l * np.sin(a), P(RO, 1, 11))
    c.restore()
@lru_cache(None)
def _taeppe():
    x = np.arange(620, dtype=f32)[None, :]; y = np.arange(H + 80, dtype=f32)[:, None]; f = x / 620 * 7 + .25 * np.sin(y / 420) ; v = .5 + .5 * np.cos(2 * np.pi * f); L = np.where(v > .74, 1.10, np.where(v > .30, .84, .50)).astype(f32); L = pust(L, 1.6); L = L * (1 + stoej(9, 620, H + 80, .8) * .05); O = np.array(RO, f32) / 255 * L[..., None]; k = H + 40 + 26 * np.cos(2 * np.pi * f); A = (y < k).astype(f32); g = ((y > k - 70) & (y < k)).astype(f32)[..., None]; O = O * (1 - g) + np.array(CR, f32) / 255 * (.7 + .3 * v[..., None]) * g; return til_skia(np.dstack([O, A]) * 255)
def taeppe(c, k):
    """k = 0 lukket, 1 helt til side"""
    if k >= 1: return
    im = _taeppe(); b = 600 * (1 - .93 * k)
    for sd in (-1, 1): c.save(); c.translate(540, 0); c.scale(sd, 1); x0 = 560 + 90 * k - b; q = R(x0, -60 - 30 * np.sin(np.pi * k), 560 + 90 * k, H - 0); c.drawRect(R(x0 - 26, 0, x0 + 40, H), P((0, 0, 0), .5, sloer=16)); c.drawImageRect(im, q, skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.restore()
    c.drawRect(R(0, 0, W, 120 - 240 * k), P(RM))
def masker(c, x, y, s, glad=True, rot=0., f=CR):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); q = blod([(-100, -110), (0, -92), (100, -110), (112, 10), (70, 110), (0, 150), (-70, 110), (-112, 10)]); flad(c, q, f, 1.2); halv(c, q, lambda: c.drawPath(sti([(20, -140), (30, 40), (0, 160), (140, 160), (140, -140)]), P((0, 0, 0), .16)))
    for sd in (-1, 1): c.drawPath(blod([(sd * 20, -24), (sd * 46, -52 if glad else -30), (sd * 78, -28 if glad else -44), (sd * 48, -14)]) if glad else blod([(sd * 20, -36), (sd * 52, -40), (sd * 78, -8), (sd * 44, -12)]), P(SO)); c.drawPath(blod([(sd * 14, -62), (sd * 46, -80), (sd * 84, -60)] if glad else [(sd * 14, -76), (sd * 48, -66), (sd * 84, -42)], False), P(SO, 1, 8))
    c.drawPath(blod([(-62, 24), (0, 44), (62, 24), (44, 84), (0, 104), (-44, 84)]) if glad else blod([(-56, 98), (-40, 56), (0, 42), (40, 56), (56, 98), (0, 70)]), P(SO)); glad and c.drawPath(blod([(-24, 84), (0, 72), (24, 84), (0, 98)]), P(RO)); c.drawPath(blod([(0, -30), (12, 10), (-2, 16)], False), P((120, 108, 92), 1, 6)); c.restore()
# ---------- 2: drengen i vinduet, og hele opgangen kigger med ----------
def mur(c, f, g): c.drawPaint(P(f)); [c.drawRect(R(x + (62 if j % 2 else 0) - 130, 60 * j, x + (62 if j % 2 else 0) - 10, 60 * j + 54), P(tuple(int(q * (.94 + .1 * ((i * 7 + j * 3) % 5) / 5)) for q in g))) for j in range(33) for i, x in enumerate(range(0, 1400, 126))]
def sc_vindue(c, t):
    u = t - B_; mur(c, MO, (74, 70, 65)); z = 1.04 + .05 * u; c.save(); c.translate(540, 1100); c.scale(z, z); c.translate(-540, -1100); c.drawRect(R(128, 636, 984, 1662), P((0, 0, 0), .5, sloer=14)); c.drawRect(R(110, 610, 970, 1640), P(CR)); c.drawRect(R(162, 662, 918, 1600), P(SO)); [c.drawRect(R(162 + 84 * i, 662, 204 + 84 * i, 1600), P((30, 27, 25))) for i in range(9)]; c.save(); c.clipRect(R(162, 662, 918, 1600)); b = np.sin(np.pi * 1.85 * u); bl = 1. if .95 < u < 1.05 else 0
    c.drawPath(sti([(162, 662), (560, 662), (330, 1600), (162, 1600)]), P(CR, .07)); dreng(c, 540, 1190 + 8 * abs(np.sin(5.8 * u)), 262, (1.0 * np.sign(b) * min(1, abs(b) * 2.4), .25), bl, .0 if u < .75 else 1.); 
    for sd in (-1, 1): g = blod([(540 + sd * 390, 640), (540 + sd * 220, 640), (540 + sd * 262, 1000), (540 + sd * 330, 1240), (540 + sd * 300, 1620), (540 + sd * 390, 1620)]); flad(c, g, SK, 1.); halv(c, g, lambda: [c.drawPath(blod([(540 + sd * (250 + 34 * i), 640), (540 + sd * (290 + 28 * i), 1000), (540 + sd * (345 + 10 * i), 1240), (540 + sd * (318 + 22 * i), 1620)], False), P(GR, .7, 7)) for i in range(4)])
    c.restore(); c.drawRect(R(162, 662, 918, 690), P((0, 0, 0), .35)); flad(c, sti([(70, 1600), (1010, 1600), (1040, 1700), (40, 1700)]), CR, 1.6); c.drawRect(R(40, 1700, 1040, 1730), P(SK)); 
    for sd in (-1, 1): [flad(c, blod([(540 + sd * 250 + 40 * i - 60, 1622), (540 + sd * 250 + 40 * i - 62, 1566), (540 + sd * 250 + 40 * i - 40, 1548), (540 + sd * 250 + 40 * i - 20, 1566), (540 + sd * 250 + 40 * i - 22, 1622)]), HU, .5) for i in range(4)]
    c.restore()
def sc_opgang(c, t):
    u = t - C_; mur(c, SO, (34, 31, 29)); z = 1.10 - .06 * u; c.save(); c.translate(540, 1050); c.scale(z, z); c.translate(-540, -1050); BE = .1 + np.arange(6) * .16
    for i in range(6):
        x, y = 90 + 330 * (i % 3), 560 + 620 * (i // 3); on = u > BE[(i * 5 + 1) % 6]; c.drawRect(R(x - 20, y - 20, x + 260, y + 500), P(CR if on else GR)); c.drawRect(R(x, y, x + 240, y + 470), P((240, 232, 212) if on else (22, 20, 19)))
        if on:
            c.save(); c.clipRect(R(x, y, x + 240, y + 470)); k = t * 9 + i; X, Y = x + 120, y + 480; c.drawPath(sti([(x + 60, y), (x + 180, y), (x + 260, y + 470), (x - 20, y + 470)]), P((255, 250, 236))); p = P(SO); kr = lambda dx=0: (c.drawPath(blod([(X - 92 + dx, Y), (X - 82 + dx, Y - 170), (X - 30 + dx, Y - 216), (X + 30 + dx, Y - 216), (X + 82 + dx, Y - 170), (X + 92 + dx, Y)]), p), c.drawOval(R(X - 44 + dx, Y - 330, X + 44 + dx, Y - 212), p))
            if i == 0: kr(); [c.drawOval(R(X - 62 + 66 * j, Y - 302, X - 4 + 66 * j, Y - 246), p) for j in (0, 1)]; [c.drawCircle(X - 33 + 66 * j, Y - 274, 17, P(RO)) for j in (0, 1)]; [pk.kap(c, (X + s * 80, Y - 150), (X + s * 38, Y - 246), 22, 17, p) for s in (-1, 1)]     # kikkert
            if i == 1: kr(-20 + 8 * np.sin(k)); [pk.kap(c, (X - 20 + s * 74, Y - 150), (X - 20 + s * 96, Y - 290 - 26 * abs(np.sin(k))), 22, 15, p) for s in (-1, 1)]; [c.drawCircle(X - 20 + 40 * np.cos(a), Y - 318 + 26 * np.sin(a), 25, p) for a in np.linspace(2.8, 6.6, 7)]                       # hænderne i vejret
            if i == 2: kr(); c.drawRRect(RR(X - 116, Y - 318, X - 58, Y - 212, 9), p); c.drawRect(R(X - 109, Y - 308, X - 65, Y - 226), P(RO)); pk.kap(c, (X - 74, Y - 140), (X - 88, Y - 216), 22, 16, p)                                        # filmer
            if i == 3: q = blod([(X - 70, Y - 40), (X - 74, Y - 170), (X - 40, Y - 214), (X + 10, Y - 180), (X + 66, Y - 120), (X + 74, Y - 40)]); c.drawPath(q, p); c.drawPath(sti([(X - 78, Y - 200), (X - 82, Y - 270), (X - 54, Y - 246), (X - 26, Y - 246), (X + 2, Y - 270), (X - 4, Y - 196), (X - 40, Y - 172)]), p); [c.drawCircle(X - 56 + 30 * j, Y - 216, 7, P(RO)) for j in (0, 1)]; c.drawPath(blod([(X + 60, Y - 60), (X + 110, Y - 110), (X + 92, Y - 190 + 16 * np.sin(k))], False), P(SO, 1, 17)); c.drawRect(R(x, Y - 60, x + 240, Y), P(SO))          # katten
            if i == 4: kr(-34); c.save(); c.translate(X + 78, Y); c.scale(-1, 1); c.restore(); pk.kap(c, (X + 40, Y - 150), (X + 96, Y - 250 + 10 * np.sin(k)), 20, 15, p); c.drawCircle(X + 92, Y - 300 + 14 * np.sin(k), 38, P(SO, 1, 12)); c.drawLine(X + 92, Y - 262, X + 96, Y - 200, P(SO, 1, 14))      # panden
            if i == 5: kr(-50); c.save(); c.translate(50, 60); kr(4); c.restore(); c.drawPath(blod([(X - 10, Y - 272), (X + 8, Y - 262), (X - 8, Y - 250)]), P(RO))   # hviskerne
            c.restore()
        else: pass
        c.drawLine(x + 120, y, x + 120, y + 470, P(SO if on else GR, 1, 9)); c.drawRect(R(x - 34, y + 486, x + 274, y + 516), P(CR if on else GR))
    c.restore()
# ---------- 3: ZK og masken i lyset ----------
def haand(c, x, y, s, rot=0., luk=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ae = sti([(-62, 120), (62, 120), (96, 640), (-96, 640)]); flad(c, ae, CR, 1.6); halv(c, ae, lambda: [c.drawRect(R(-120, 180 + 74 * i, 120, 216 + 74 * i), P(SO)) for i in range(7)]); flad(c, sti([(-70, 96), (70, 96), (72, 146), (-72, 146)]), RO, .6)
    for i, x0 in enumerate((-58, -20, 18, 56)): c.drawRRect(RR(x0 - 18, -96 + (8 if i in (0, 3) else 0), x0 + 18, 20, 18), P(HS)); c.drawRRect(RR(x0 - 18, -96 + (8 if i in (0, 3) else 0), x0 + 10, 16, 16), P(HU))
    flad(c, blod([(-78, -20), (-66, 90), (0, 112), (66, 90), (78, -20), (0, -30)]), HU, .4); c.drawPath(blod([(-84, 60), (-40, 4), (22, -8), (40, 14), (0, 32), (-50, 88)]), P(HU)); c.drawPath(blod([(-40, 8), (20, -6), (40, 14), (0, 32)], False), P(HS, 1, 6)); c.restore()
def sc_zk(c, t):
    u = t - D_; c.drawPaint(P(SO)); s = 10 * np.sin(1.7 * u); c.drawPath(sti([(470 + s, -20), (670 + s, -20), (1090, 1560), (60, 1560)]), P(SK)); c.drawPath(sti([(520 + s, -20), (620 + s, -20), (930, 1560), (220, 1560)]), P(CR)); c.drawOval(R(60, 1330, 1090, 1730), P(SK)); c.drawOval(R(150, 1370, 1000, 1690), P(CR))
    g = tilbage(u / .22, 1.); h = t - O_[9]; v = -8 + (14 * np.sin(h * 24) * np.exp(-h * 2.2) if h > 0 else 0); y = 1250 + 900 * (1 - g); c.save(); c.translate(640, y + 330); c.rotate(v); c.drawRect(R(-11, -260, 11, 40), P(RM)); masker(c, 0, -330, 1.55, h > -.03, 0.); haand(c, 0, 60, 1.05, 0); c.restore()
    if h > 0: [c.drawLine(640 + (250 + 50 * k) * np.cos(a), y - 10 + (250 + 50 * k) * np.sin(a), 640 + (310 + 60 * k) * np.cos(a), y - 10 + (310 + 60 * k) * np.sin(a), P(RO, 1, 10)) for a in np.arange(3.5, 6.0, .32) for k in ((t * 7.4) % 2 < 1,)]
# ---------- 4: drømmen ----------
def lambo(c, x, y, b, hjul=0., doer=0., foerer=True):
    """en rød Lamborghini fra siden, klippet i papir. Fronten til venstre, y = vejen"""
    s = b / 900; c.save(); c.translate(x - b / 2, y); c.scale(s, -s); L = lambda *p: sti([(a, q) for a, q in p])
    c.save(); c.translate(0, 0); c.drawPath(L((20, 6), (890, 6), (900, 22), (0, 22)), P((0, 0, 0), .5, sloer=9)); c.restore()
    kr = L((0, 74), (6, 100), (70, 122), (170, 146), (300, 160), (432, 232), (520, 238), (640, 214), (760, 196), (884, 190), (900, 176), (890, 130), (898, 96), (870, 58), (740, 40), (180, 38), (40, 46), (4, 58)); c.drawPath(kr, P(RO)); halv(c, kr, lambda: (c.drawPath(L((0, 30), (0, 74), (170, 96), (330, 70), (560, 70), (690, 100), (900, 96), (900, 30)), P(RM)), c.drawPath(L((300, 160), (640, 176), (884, 190), (640, 214), (520, 238), (432, 232)), P((222, 62, 50)))))
    c.drawPath(L((322, 164), (436, 224), (516, 228), (604, 206), (566, 168)), P(SO)); 
    if foerer: c.save(); c.translate(452, 188); c.scale(1, -1); c.drawCircle(0, -2, 21, P(HU)); c.drawPath(blod([(-22, -4), (-22, -20), (0, -30), (22, -18), (22, -6)]), P(RO)); c.drawPath(blod([(-20, -10), (-42, -5), (-20, -3)]), P(RM)); c.drawRect(R(-26, 18, 26, 44), P(CR)); [c.drawRect(R(-26, 20 + 9 * i, 26, 24 + 9 * i), P(SO)) for i in range(3)]; c.restore()
    c.drawPath(L((596, 90), (664, 168), (708, 158), (690, 96), (640, 74)), P(SO)); c.drawPath(L((24, 98), (112, 128), (128, 118), (60, 98)), P((250, 246, 232))); c.drawPath(L((872, 170), (898, 170), (894, 150), (868, 152)), P((255, 120, 90))); c.drawPath(L((700, 200), (880, 226), (892, 238), (860, 236), (690, 206)), P(SO)); [c.drawPath(L((640 + 40 * i, 208 - 5 * i), (668 + 40 * i, 204 - 5 * i), (660 + 40 * i, 198 - 5 * i), (632 + 40 * i, 202 - 5 * i)), P(SO)) for i in range(3)]
    for hx_ in (168, 734):
        c.drawCircle(hx_, 62, 74, P(SO)); c.drawCircle(hx_, 62, 62, P((34, 31, 29))); c.drawCircle(hx_, 62, 46, P(SK)); [c.drawPath(sti([(hx_ + 8 * np.cos(a - 1.2), 62 + 8 * np.sin(a - 1.2)), (hx_ + 44 * np.cos(a - .20), 62 + 44 * np.sin(a - .20)), (hx_ + 44 * np.cos(a + .20), 62 + 44 * np.sin(a + .20)), (hx_ + 8 * np.cos(a + 1.2), 62 + 8 * np.sin(a + 1.2))]), P(SO)) for a in np.arange(5) * 1.2566 + hjul]; c.drawCircle(hx_, 62, 9, P(RO))
    c.save(); c.translate(336, 118); c.rotate(62 * doer); c.translate(-336, -118); d = L((330, 160), (438, 226), (520, 230), (590, 168), (584, 82), (560, 62), (372, 62), (322, 104)); c.drawPath(d, P((212, 40, 34))); halv(c, d, lambda: c.drawPath(L((300, 60), (322, 112), (590, 96), (600, 50)), P(RM))); c.drawPath(d, P((110, 12, 14), 1, 5)); (c.drawPath(L((346, 166), (440, 216), (514, 220), (566, 172)), P(SO if doer > .05 else SO, 1 if doer > .05 else .0)), c.drawPath(L((346, 166), (440, 216), (514, 220), (566, 172)), P(CR, .16))); c.drawRect(R(520, 140, 560, 148), P(SO)); c.restore()
    c.save(); c.translate(250, 122); c.scale(1, -1); im = maerker; c.restore(); c.restore()
def soev(c, t):
    c.drawPaint(P(SO)); [c.drawRect(R(90 * i, 0, 90 * i + 45, H), P((26, 23, 22))) for i in range(13)]; u = t - D2; y = 1390 + 10 * np.sin(2.4 * u); flad(c, blod([(-60, 1330), (200, 1250), (760, 1240), (1140, 1330), (1140, 1760), (-60, 1760)]), CR, 1.5); [c.drawPath(blod([(120 + 200 * i, 1262), (160 + 190 * i, 1400), (110 + 200 * i, 1700)], False), P(SK, .8, 8)) for i in range(5)]; c.save(); c.translate(470, y); c.rotate(-15); dreng(c, 0, 0, 215, luk=1.); c.restore(); tp = blod([(-60, 1660 + 10 * np.sin(2.4 * u)), (300, 1610), (700, 1650), (1140, 1590), (1140, 2000), (-60, 2000)]); flad(c, tp, RO, 1.6, 0, -14); halv(c, tp, lambda: ([c.drawPath(blod([(-60, 1740 + 90 * i), (300, 1690 + 90 * i), (700, 1730 + 90 * i), (1140, 1670 + 90 * i)], False), P(RM, 1, 16)) for i in range(4)]))
def verden(c, t):
    """drømmen: en vej i solen"""
    u = t - D2; c.drawPaint(P(CR)); c.drawCircle(760, 700, 210, P(RO)); [c.drawPath(sti([(760, 700), (760 + 1500 * np.cos(a), 700 + 1500 * np.sin(a)), (760 + 1500 * np.cos(a + .10), 700 + 1500 * np.sin(a + .10))]), P(SK, .5)) for a in np.arange(0, 6.28, .35) + .12 * u]; c.drawCircle(760, 700, 210, P(RO)); v = -760 * u
    for i in range(12): x = (i * 190 - 200 + v * -.25) % 2280 - 560; h = (260, 410, 330, 500, 290, 380)[i % 6]; c.drawRect(R(x, 1240 - h, x + 176, 1240), P((66, 62, 57) if i % 2 else GR)); [c.drawRect(R(x + 24 + 48 * a, 1240 - h + 34 + 74 * b, x + 50 + 48 * a, 1240 - h + 74 + 74 * b), P(CR if (a * 3 + b * 5 + i) % 4 else SO)) for a in range(3) for b in range(int(h / 80))]
    c.drawRect(R(-1600, 1240, 2700, 3400), P(SO)); c.drawRect(R(-1600, 1232, 2700, 1250), P(CR)); [c.drawPath(sti([(x, 1560), (x + 170, 1560), (x + 150, 1586), (x - 20, 1586)]), P(CR)) for x in [(i * 330 + 1500 * u) % 2640 - 760 for i in range(8)]]
def sc_droem(c, t):
    u = t - D2; k = ss(.18, .5, u); g = ss(E_ - .20, E_ + .06, t); soev(c, t); w = 74 * u * 10 % 6.28; dv = tilbage((t - 6.72) / .3, 1.2) if t > 6.72 else 0
    def bil(cc, sm=0): b = 560 + 420 * g; hop = 6 * abs(np.sin(11.6 * t)); lambo(cc, 540, 1180 + 330 * g - hop, b, 26 * u, 0)
    if k > 0:
        rx, ry = 372 * k + 1500 * g, 292 * k + 1700 * g; cx, cy = 560 - 20 * g, 850 + 110 * g; B = [(cx + rx * (1 + .07 * np.cos(9 * a)) * np.cos(a), cy + ry * (1 + .07 * np.cos(9 * a)) * np.sin(a)) for a in np.linspace(0, 6.283, 54)[:-1]]; q = blod(B); [flad(c, blod([(xx + r * np.cos(a), yy + r * .85 * np.sin(a)) for a in np.linspace(0, 6.283, 14)[:-1]]), CR, .7) for xx, yy, r in ((470, 1190, 26), (520, 1150, 40)) if u > .08 and g < .6]; flad(c, q, CR, 1.4); c.save(); c.clipPath(q, True); z = .62 + .38 * g; c.save(); c.translate(560 - 20 * g, 850 + 110 * g); c.scale(z, z); c.translate(-540, -1010 - 10 * g); verden(c, t); lambo(c, 540, 1500 - 6 * abs(np.sin(11.6 * t)), 940, 30 * u, dv); c.restore(); c.restore(); g < .95 and c.drawPath(q, P(SO, 1 - g, 7))
    if t > E_: a = tilbage((t - E_ - .02) / .2); c.save(); c.translate(540, 700); c.scale(max(a, 0), max(a, 0)); flad(c, blod([(-104, -124), (0, -136), (104, -124), (100, 40), (0, 144), (-100, 40)]), SO, 1.); c.drawPath(blod([(-92, -112), (0, -123), (92, -112), (88, 36), (0, 129), (-88, 36)]), P((206, 164, 74), 1, 7)); maerker.logo(c, 'lamborghini', 0, 0, 168, skygge=None); c.restore()
SCN = [(A_, sc_gaard), (B_, sc_vindue), (C_, sc_opgang), (D_, sc_zk), (D2, sc_droem)]
def tegn_scene(c, t):
    i = max(j for j in range(5) if t >= SCN[j][0] - 1e-6); SCN[i][1](c, t)
    for j, a in enumerate((B_, C_, D_, D2)):                                          # sideskift som i en bog: den nye side skubbes ind over den gamle
        u = (a - t) / .16
        if 0 < u < 1: k = ss(1, 0, u); c.save(); (c.translate(W * (1 - k), 0) if j % 2 == 0 else c.translate(0, H * (1 - k))); c.drawRect(R(-40, -40, W + 40, H + 40), P((0, 0, 0), .7, sloer=30)); c.clipRect(R(0, 0, W, H)); SCN[j + 1][1](c, a); c.restore()
    k = ss(.10, .62, t) - ss(T - .52, T - .04, t); k < 1 and taeppe(c, float(np.clip(k, 0, 1)))
def billede(n):
    t = n / 30; tb = min(int(n / 2) * 2 / 30 if n % 2 and not any(a - .2 < t < a + .1 for a in (B_, C_, D_, D2, .4, T - .3)) else t, T); by = .006 * np.exp(-((t * 1.85) % 1) * 5)
    def bund(c): c.translate(540, 960); c.scale(1 + by, 1 + by); c.translate(-540, -960); tegn_scene(c, tb)
    O = flade(bund)[..., :3]; L = (O @ np.array((.3, .6, .1), f32)); O = O * _papir() * (1 + _stip(n // 2 % 4) * (.035 + .05 * (1 - ss(.0, .5, np.abs(L - .45)))[..., None])); O = np.maximum(O, .055)
    ly = ss(.44, .54, pust(L, 3))[..., None]; al = [w for w in TX.nu(t)]
    if al:                                          # ordene er sorte på det lyse og creme på det mørke
        def lag(foo): return flade(foo)[..., 3:]
        def ord_(c, vil, **k):
            for o, i, u in al:
                if vil(o): st = o['h'] / CAP * (1.16 if o['st'] == 'i' else 1); nn = 'playfair-italic' if o['st'] == 'i' else 'anton'; z = 1 + (.22 if o['roed'] else .06) * (1 - ud(i)); c.save(); c.translate(o['x'] + o['b'] / 2, o['y'] - o['h'] / 2); c.rotate(o['v']); c.scale(z, z); c.drawString(o['s'], -o['b'] / 2 + k.get('dx', 0), o['h'] / 2 + k.get('dy', 0), skrift(st, nn), P((255, 255, 255), min(1, i * 1.6) * (1 - u), k.get('st'), sloer=k.get('sl', 0))); c.restore()
        N_ = lambda o: not o['roed']; Rr = lambda o: o['roed']; m, s1, s2 = lag(lambda c: ord_(c, N_)), lag(lambda c: ord_(c, N_, dx=6, dy=8)), lag(lambda c: ord_(c, N_, st=9)); so, cr = np.array(SO, f32) / 255, np.array(CR, f32) / 255; O = O * (1 - s1 * (.9 - .55 * ly)) + (so * (1 - ly) + np.array(SK, f32) / 255 * ly) * s1 * (.9 - .55 * ly); O = O * (1 - s2 * .8) + (so * (1 - ly) + cr * ly) * s2 * .8; O = O * (1 - m) + (cr * (1 - ly) + so * ly) * m
        if any(o['roed'] for o, *_ in al): k2, k1, k0 = lag(lambda c: ord_(c, Rr, dx=11, dy=13, st=4)), lag(lambda c: ord_(c, Rr, st=15)), lag(lambda c: ord_(c, Rr)); O = O * (1 - k2) + so * k2; O = O * (1 - k1) + cr * k1; O = O * (1 - k0) + np.array(RO, f32) / 255 * k0 * _papir()
    def top(c):
        note(c, t, 'POV: hele opgangen kigger med', 'ZK – Drama i gården', y=1290 if t < 1.1 else 1500, til=3.5) if 0 else note(c, t, 'POV: hele opgangen kigger med', 'ZK – Drama i gården', y=1740 - 170, til=3.5); slut(c, t, 6.62, 330, 1650, CR, RO, .24, .92, t1=T - .30); vand(c, 1470 if 0 else 1888, CR, .30)
    O = oven(vig(O, .34, .5, .5, .5), flade(top)); return ud8(korn(O, n, .016))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

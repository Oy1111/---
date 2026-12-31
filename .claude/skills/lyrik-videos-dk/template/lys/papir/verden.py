"""Faelles for alle steder: tider, takt, himmel, huse, jord, figurer og det orange ark"""
from papir import *
import json
TOT = 1615 / 30; RING = 31000.
B1, B2, SKIFT = .4444, .40268, 28.161
def takt(t):
    """(sekunder siden sidste slag, slagets nummer)"""
    if t < SKIFT: n = math.floor((t - .111) / B1); return t - .111 - n * B1, n
    n = math.floor((t - SKIFT) / B2); return t - SKIFT - n * B2, 100 + n
def puls(t, f=9.): return math.exp(-f * takt(t)[0])
def toer(t): return math.floor(t * 15 + 1e-6) / 15          # stop-motion paa 2'ere
def fj(k, sv=2.0, br=5.): return 0. if k <= 0 else 1 - math.exp(-br * k) * math.cos(2 * math.pi * sv * k)          # fjeder: popper forbi og falder til ro (k i sekunder)
def nat(t): return kl(max(0, 1) * ((d_(t, 26.9, 27.15) * .30 + d_(t, 27.55, 27.75) * .30 + d_(t, 28.1, 28.32) * .40) if t < 40 else 1 - blod(d_(t, 52.45, 53.45))))
def lampe_nat(t): return nat(t)
def himmel(T, t, cx, uw):
    n = nat(t); T.klip(kasse(-60, -60, W + 120, H + 120), (222, 214, 201), 0, 0); off = -(cx * 7800 / RING) % 2600
    if n < 1:
        for i, (x, y, s) in enumerate(((200, 300, 1.), (900, 760, .8), (1500, 210, 1.25), (2150, 640, .9))):
            X = (x + off) % 2600 - 500; sk = lambda dx, dy, r: T.klip(rund(X + dx * s, y + dy * s, r * s, r * .72 * s, 11, seed=i), CREME, 12, 5)
            sk(-110, 26, 92); sk(118, 30, 84); sk(0, -10, 128)
    if n > 0:
        y = -2050 + 2090 * n; z = [(-80, y - 200)] + [(-80 + 95 * i, y + H + (26 if i % 2 else -20)) for i in range(14)] + [(W + 120, y - 200)]; T.save(); T.klip(sti(*z), (34, 32, 31), 22, 8); T.maske(sti(*z)); off = -(cx * 3000 / RING) % 1500; r = np.random.default_rng(9)
        for i in range(46): x, yy, s = (r.uniform(0, 1500) + off) % 1500 - 200, r.uniform(20, 1300), r.uniform(4, 11); tw = 1 + .35 * math.sin(3 * t + i); T.klip(sti(*[(x + s * tw * (1 if k % 2 == 0 else .38) * math.cos(k * math.pi / 4 + i), y + yy + s * tw * (1 if k % 2 == 0 else .38) * math.sin(k * math.pi / 4 + i)) for k in range(8)]), (222, 214, 200), 27, 2)
        T.restore()
def huse(T, t, cx, antal, y0, seed, f, h, hoej=(330, 620)):
    """raekke af huse med gavle bagved. par = hvor hurtigt laget flytter sig"""
    off = cx * antal * 300 / RING; i0 = int((off - 1400) // 300); n = nat(t)          # antal huse paa hele ringen: saa passer loopet
    for i in range(i0, i0 + 12):
        r = np.random.default_rng((i % antal) * 31 + seed); w, hh = r.uniform(250, 300), r.uniform(*hoej); x = i * 300 - off + 540; k = r.integers(0, 4); F = ton(f, r.uniform(.90, 1.06)); top = y0 - hh
        if x > W + 560 or x + w < -560: continue
        g = {0: [(x, top), (x + w * .5, top - 120), (x + w, top)], 1: [(x, top), (x + w * .22, top), (x + w * .22, top - 50), (x + w * .38, top - 50), (x + w * .38, top - 100), (x + w * .62, top - 100), (x + w * .62, top - 50), (x + w * .78, top - 50), (x + w * .78, top), (x + w, top)], 2: [(x, top), (x + w * .12, top - 90), (x + w * .88, top - 90), (x + w, top)], 3: [(x, top), (x + w, top - 6)]}[int(k)]
        T.klip(sti((x, y0 + 40), *g, (x + w, y0 + 40)), F, h, 6)
        for a in range(3):
            for b in range(int(hh // 118)):
                X, Y = x + w * (.13 + .28 * a), top + 34 + b * 112; q = kasse(X, Y, w * .18, 66, 2, a + b * 3); on = n > .55 and r.random() < .5; T.klip(q, (250, 150, 66) if on else ton(F, .46), h - 12, 0)
                if on: T.glo(q, OR, .62)
def jord(T, t, cx, wx):
    T.klip(sti((-660, 1500), *[(-660 + 200 * i, 1500 + 5 * math.sin(i * 2.1)) for i in range(1, 12)], (W + 680, 1500), (W + 680, H + 900), (-660, H + 900)), MIDT, 46, 6); g = RING / 131; off = -(cx) % g
    for i in range(-4, 9): x = i * g + off; T.streg(sti((x, 1508), (x - 60, 1690), luk=False), MOERK, 4, .55)
    T.streg(sti((-660, 1590), (W + 660, 1590), luk=False), MOERK, 4, .45); T.klip(sti((-660, 1692), (300, 1686), (760, 1696), (W + 680, 1688), (W + 680, H + 900), (-660, H + 900)), MOERK, 74, 9); g = RING / 60; off = -cx % g
    for i in range(-3, 5): x = i * g + off; T.klip(kasse(x, 1770, 250, 30, 4, 3), CREME2, 77, 2)
# ---------------------------------------------------------------- figurer
HUD, HUD2 = (158, 138, 122), (116, 98, 86)
def figur(T, x, y, s, hoved='kasket', arme=None, ben=0., jakke=KUL, buks=MOERK, h=120, hae=1., bandana=0., vend=1, hud=HUD, hop=0., hovedet=0., foran=True):
    """papirmand: foedderne i (x, y), ca. 7 s hoej. arme = ((albue, haand) venstre, (albue, haand) hoejre) i enheder fra skulderen"""
    T.save(); T.flyt(x, y - hop); T.stor(vend * s, s); K = lambda p, f, dh=0, ty=.045: T.klip(p, f, h + dh, 0) if ty == 0 else _ty(T, p, f, h + dh, ty)
    def _ty(T, p, f, hh, ty): T.klip(p, f, hh, 0) if False else _tyk(T, p, f, hh, ty)
    arme = arme or (((-.35, 1.05), (-.15, 2.05)), ((.35, 1.05), (.15, 2.05)))
    for i, sd in enumerate((-1, 1)):
        g = ben * sd; K(lem((sd * .34, -3.0), (sd * .42 + g * .25, -1.55), .36, .29), ton(buks, .92 if i else 1), 0); K(lem((sd * .42 + g * .25, -1.55), (sd * .44 + g * .7, -.22), .29, .24), ton(buks, .92 if i else 1), 1); K(sti((sd * .44 + g * .7 - .27, -.34), (sd * .44 + g * .7 + .20, -.36), (sd * .44 + g * .7 + .62, -.12), (sd * .44 + g * .7 + .60, 0), (sd * .44 + g * .7 - .28, 0)), CREME, 4)
    def arm(i):
        sd = (-1, 1)[i]; (ax, ay), (bx, by) = arme[i]; s0 = (sd * .84, -4.72); e = (s0[0] + ax, s0[1] + ay); q = (s0[0] + bx, s0[1] + by); K(lem(s0, e, .33, .27), ton(jakke, .93), 9); K(lem(e, q, .27, .21), jakke, 11); K(rund(*q, .24, .24, 9, seed=i + 3), hud, 13)
    arm(0)
    K(sti((-.98, -5.02), (-.42, -5.34), (.42, -5.34), (.98, -5.02), (.86, -2.75), (-.86, -2.75)), jakke, 6); T.streg(sti((0, -5.2), (.02, -2.85), luk=False), ton(jakke, .6), .05)
    T.save(); T.flyt(0, -5.35); T.drej(hovedet)
    if hoved == 'haette' or hoved == 'dreads':
        if hoved == 'dreads': [K(lem((a, -.7), (a * 1.25 + .06 * math.sin(i * 2), 1.35 + .1 * (i % 2)), .13, .10), (44, 38, 35), 7 + i % 2) for i, a in enumerate((-.62, -.42, .40, .60))]
        if hae > 0 and hoved == 'haette': T.save(); T.stor(1, max(.05, hae), py=.1); K(sti((-.86, .20), (-.90, -.7), (-.52, -1.52), (.05, -1.80), (.60, -1.46), (.90, -.7), (.82, .20)), OR if jakke == OR else jakke, 8); T.restore()
    K(sti((-.26, -.1), (.26, -.1), (.3, .3), (-.3, .3)), ton(hud, .8), 7); K(sti((-.52, -.95), (-.46, -.35), (-.2, .02), (.2, .02), (.46, -.35), (.52, -.95), (.3, -1.28), (-.3, -1.28)), hud, 11); T.tryk(sti((.12, -1.28), (.3, -1.28), (.52, -.95), (.46, -.35), (.2, .02), (.05, .02), (.2, -.5)), HUD2, .5)
    K(sti((-.48, -.86), (-.06, -.86), (-.1, -.62), (-.42, -.62)), (22, 20, 19), 13, .02); K(sti((.06, -.86), (.48, -.86), (.42, -.62), (.1, -.62)), (22, 20, 19), 13, .02); T.tryk(sti((-.1, -.84), (.1, -.84), (.1, -.78), (-.1, -.78)), (22, 20, 19))
    if hoved == 'kasket': K(sti((-.47, -.42), (-.2, -.26), (0, -.32), (.2, -.26), (.47, -.42), (.26, .08), (-.26, .08)), (52, 42, 38), 12, .02); T.tryk(sti((-.12, -.18), (.12, -.18), (.1, -.13), (-.1, -.13)), HUD2); K(sti((-.58, -.86), (-.52, -1.42), (-.2, -1.62), (.25, -1.6), (.55, -1.36), (.58, -.86)), KUL if jakke != KUL else MOERK, 15); K(sti((-.62, -.90), (.62, -.90), (.92, -.78), (.3, -.74), (-.5, -.80)), KUL if jakke != KUL else MOERK, 18)
    else: T.tryk(sti((-.14, -.24), (.14, -.24), (.08, -.17), (-.08, -.17)), HUD2)
    if hoved == 'dreads': K(sti((-.6, -.80), (-.58, -1.3), (-.2, -1.58), (.25, -1.56), (.58, -1.26), (.6, -.80), (0, -1.0)), (50, 43, 39), 14)
    if hoved == 'haette' and hae > 0: T.save(); T.stor(1, max(.05, hae), py=.1); q = sti((-.86, .20), (-.90, -.7), (-.52, -1.52), (.05, -1.80), (.60, -1.46), (.90, -.7), (.82, .20), (.5, .16), (.56, -.7), (.32, -1.16), (-.30, -1.16), (-.56, -.7), (-.5, .16)); K(q, ton(jakke, 1.04), 19); T.restore()
    if bandana > 0: T.save(); T.stor(max(.05, min(1.15, bandana)), px=0, py=-.5); K(sti((-.60, -.60), (.60, -.60), (.44, -.12), (0, .46), (-.44, -.12)), OR, 21); [T.tryk(rund(a, b, .055, n=6), CREME) for a, b in ((-.3, -.42), (0, -.42), (.3, -.42), (-.16, -.16), (.16, -.16), (0, .1))]; T.restore()
    T.restore(); arm(1); T.restore()
def _tyk(T, p, f, hh, ty):
    m = ton(f, .60); T.klip(_fly(p, ty * .62, ty), m, hh, 0); T.klip(p, f, hh, 0)
def _fly(p, dx, dy): q = skia.Path(); M = skia.Matrix(); M.setTranslate(dx, dy); p.transform(M, q); return q
def haand(T, x, y, s, rot=0, f=HUD, aerme=OR, h=200, l=9.):
    """stor haand med aerme set fra siden: fladen skubber mod hoejre"""
    T.save(); T.flyt(x, y); T.drej(rot); T.stor(s); ty = .05
    _tyk(T, sti((-l, -1.05), (-1.6, -.86), (-1.5, .92), (-l, 1.15)), aerme, h - 14, ty); _tyk(T, sti((-1.95, -1.0), (-1.45, -1.0), (-1.4, 1.02), (-1.95, 1.04)), ton(aerme, .86), h - 8, ty)
    _tyk(T, sti((-1.5, -.62), (-.3, -.98), (.2, -.9), (.26, .86), (-.2, 1.02), (-1.5, .66)), f, h - 4, ty)
    [_tyk(T, sti((-.1, a), (.42, a - .04), (.56, a + .2), (.42, a + .42), (-.1, a + .42)), ton(f, 1 - .03 * i), h + 2 * i, ty) for i, a in enumerate((-1.62, -1.02, -.46, .12, .66))] if False else None
    [_tyk(T, sti((-.35, a), (.34, a - .05), (.50, a + .22), (.36, a + .46), (-.35, a + .42)), ton(f, 1.05 - .035 * i), h + 1 + i, ty) for i, a in enumerate((-.98, -.50, -.02, .46))]
    _tyk(T, sti((-1.1, -.5), (-.75, -1.35), (-.42, -1.62), (-.16, -1.42), (-.42, -.7)), ton(f, 1.02), h + 6, ty); T.restore()
def gaaende(T, t, x, y, s, vend=1, fart=1., hoved='kasket', jakke=MIDT, pose=None, h=170, fase=0.):
    """en, der gaar forbi: benene og armene svinger, paa 2'ere. pose = farven paa en baerepose"""
    u = math.sin(9.2 * toer(t) * fart + fase); T.save(); T.flyt(x, y - 9 * abs(math.cos(9.2 * toer(t) * fart + fase))); T.stor(vend, 1)
    for sd in (-1, 1): a = sd * u * .62; T.klip(lem((0, -3.0 * s), (math.sin(a) * 1.5 * s, -3.0 * s + math.cos(a) * 1.5 * s), .36 * s, .29 * s), ton(KUL, .9 if sd < 0 else 1.1), h - 4 + sd, 4); T.klip(lem((math.sin(a) * 1.5 * s, -3.0 * s + math.cos(a) * 1.5 * s), (math.sin(a) * 1.5 * s + math.sin(a - .35) * 1.45 * s, -3.0 * s + math.cos(a) * 1.5 * s + math.cos(a - .35) * 1.45 * s), .29 * s, .22 * s), ton(KUL, .9 if sd < 0 else 1.1), h - 4 + sd, 4)
    if pose: g = 5 * u; T.save(); T.drej(g, .5 * s, -2.8 * s); T.streg(sti((.2 * s, -2.3 * s), (.5 * s, -2.9 * s), (.8 * s, -2.3 * s), luk=False), KUL, 4); T.klip(kasse(-.15 * s, -2.3 * s, 1.35 * s, 1.35 * s, 2), pose, h + 12, 5); T.restore()
    T.save(); T.maske(kasse(-3 * s, -9 * s, 6 * s, 6.25 * s)); figur(T, 0, 0, s, hoved, (((-.2 - .5 * u, 1.0), (-.1 - .9 * u, 1.9)), ((.1 + .3 * u, 1.0), (.0 + .5 * u, 2.0))), 0, jakke, KUL, h); T.restore(); T.restore()
def drys(T, t, t0, x, b, y1, n=46, h=226):
    """klippet papir drysser ned over publikum"""
    for i in range(n):
        r = np.random.default_rng(i + 400); q = t - t0 - r.uniform(0, 1.1); fart = r.uniform(300, 520)
        if q < 0: continue
        y = -120 + (fart * q) % (y1 + 200); T.save(); T.flyt(x + r.uniform(-b, b) + 46 * math.sin(2.3 * q + i), y); T.drej(r.uniform(-260, 260) * q); T.stor(math.cos(r.uniform(4, 9) * q + i), 1); T.klip(kasse(-19, -12, 38, 24, 3, i), (OR, CREME, OR3)[i % 3], h, 3); T.restore()
def maager(T, t, x0, y0, n, fart, h=70, seed=3, farve=KUL):
    r = np.random.default_rng(seed)
    for i in range(n): X, Y, s = x0 + 130 * i + r.uniform(-40, 40) + fart * t, y0 + r.uniform(-70, 70) + 14 * math.sin(3 * t + i), r.uniform(26, 42); f = .30 + .62 * math.sin(10 * toer(t) + 1.7 * i); T.klip(sti((X - .5 * s, Y + .10 * s), (X - 1.0 * s, Y - .75 * s * f), (X - 2.1 * s, Y - .55 * s * f + .35 * s * (f < 0)), (X - .95 * s, Y - .75 * s * f + .42 * s), (X - .25 * s, Y + .5 * s), (X + .25 * s, Y + .5 * s), (X + .95 * s, Y - .75 * s * f + .42 * s), (X + 2.1 * s, Y - .55 * s * f + .35 * s * (f < 0)), (X + 1.0 * s, Y - .75 * s * f), (X + .5 * s, Y + .10 * s), (X, Y - .12 * s)), farve, h, 5)
def bus(T, x, y, t, linje='5C', h=206):
    """bybus fra siden med linjenummeret i ruden"""
    T.save(); T.flyt(x, y - 4 * abs(math.sin(13 * t))); T.klip(sti((-420, -40), (-420, -290), (-404, -312), (396, -312), (420, -280), (424, -40)), CREME, h, 10); T.klip(kasse(-420, -92, 844, 34, 1), (118, 112, 106), h + 1, 0); [T.klip(kasse(-396 + 128 * i, -250, 114, 112, 2), (52, 49, 46), h - 8, 0) for i in range(6)]; [T.klip(rund(-339 + 128 * i, -160, 24, 28, 8), ton(MIDT, .8 + .1 * (i % 3)), h - 6, 0) for i in (0, 1, 3, 4)]
    T.klip(kasse(364, -262, 52, 150, 2), (52, 49, 46), h - 8, 0); T.klip(kasse(-160, -306, 300, 48, 1), SORT, h + 2, 0); T.ordtryk(linje + ' NØRREBRO', -10, -268, 40, CREME); g = .02 * x
    for w in (-270, 260): T.klip(rund(w, -40, 50, 50, 14, a0=g), SORT, h + 8, 6); T.klip(rund(w, -40, 20, 20, 6, a0=g), LYS, h + 10, 0)
    T.restore()
# ---------------------------------------------------------------- det orange ark
def orange_ark(T, t, x, y, st, rx=0., ry=0., rz=0., vift=1., h=205, n=13, f=OR, forhold=1.):
    v = np.linspace(-1, 1, n, dtype=f32); u, w = np.meshgrid(v, v); z = vift * st * (.20 * np.sin(2.6 * u + 1.2 * w - 9 * t) + .10 * np.sin(4.2 * w + 7 * t + u)); X = np.stack([u * st, w * st * forhold, z], -1)
    a, b, c = math.radians(rx), math.radians(ry), math.radians(rz); Rx = f32([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]); Ry = f32([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]]); Rz = f32([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]]); X = X @ (Rz @ Ry @ Rx).T; k = 1 + X[..., 2:] / 1800; X[..., :2] *= k; X[..., 0] += x; X[..., 1] += y; T.ark(X, f, h)
def flugt(T, t, t0, t1, p0, p1, s0=150, s1=150, bue_=-380, ture=1.):
    """arket flyver fra p0 til p1 (verdens-koordinater)"""
    if not t0 <= t <= t1: return
    k = (t - t0) / (t1 - t0); e = blod(k); x = mix(p0[0], p1[0], e); y = mix(p0[1], p1[1], e) + bue_ * math.sin(math.pi * k) + 46 * math.sin(k * 9); s = mix(s0, s1, e) * (.55 + .45 * math.sin(math.pi * kl(k * 1.0, .12, .88))); orange_ark(T, t, x, y, s, 50 * math.sin(k * 7) , 360 * ture * k + 20, 60 * math.sin(k * 5), 1.)

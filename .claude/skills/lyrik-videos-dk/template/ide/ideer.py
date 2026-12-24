"""De 12 nye ideer til rigtige danske sange (brugeren har set dem med nummer, 2026-12-24). Hver er en funktion af tiden: i7(t) giver billedet 1080 x 1920 som float RGB.

    python3 ideer.py mappe 7 9 12        tegner nr. 7, 9 og 12 som i07.png ...

Ideen er lavet ud fra titlen. Skal den bruges til en hel video, saa laes sangteksten foerst, og ret den til. Materialet til 8 og 9 hentes med hent.py."""
from faelles12 import *
HAAND = T + 'ting/billeder/'
NOEGLE = svgsti(open(HER + 'noegle.txt').read())          # g-noeglen: Noto Music (OFL)
# ---------- 1. MOZART: de fem nodelinjer er ledninger. Fuglene og et par sko er noderne ----------
def fugl(c, x, y, s, f, vend=1, flyv=0., slag=1.):
    c.save(); c.translate(x, y); c.scale(s * vend, s)
    if flyv: c.drawPath(sti((-70, -26), (-40, -52, 0, -56), (40, -64, 58, -44), (50, -30, 30, -22), (0, -6, -70, -26)), P(f)); c.translate(0, -46); c.scale(1, slag); c.translate(0, 46); c.drawPath(sti((-14, -46), (-60, -150, -118, -168), (-70, -120, -52, -92), (-30, -60, 22, -46)), P(f)); c.drawPath(sti((4, -48), (30, -140, 96, -172), (60, -110, 46, -40)), P(f))
    else:
        c.drawPath(sti((-92, -6), (-50, -46, -18, -66, 6, -72), (10, -98, 44, -106, 58, -84), (84, -78), (60, -66), (58, -30, 30, -8, 0, -8), (-30, -6, -50, -14, -92, -6)), P(f)); [c.drawLine(q, -10, q + 3, 4, P(f, streg=5)) for q in (2, 16)]
    c.restore()
def sko(c, x, y, s, rot, f='#e2231a', saal='#ffffff', kant='#171412', vend=1, mrk='nike'):
    """et par sko i flad profil. (x, y) = der, hvor snoeren sidder"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * vend, s); c.translate(-104, -8)
    o = sti((8, 18), (0, 46, 0, 66, 6, 86), (194, 86), (200, 66, 186, 56, 160, 48), (138, 40, 124, 26, 114, 6), (96, 0), (90, 16, 66, 24, 44, 14), (32, 8, 18, 8, 8, 18)); b = rund(0, 82, 200, 24, 11)
    [c.drawPath(q, P(kant, streg=9)) for q in (o, b)]; c.drawPath(o, P(f)); c.drawPath(b, P(saal)); [c.drawLine(106 + i * 13, 12 + i * 10, 88 + i * 13, 24 + i * 9, P(saal, streg=6)) for i in range(4)]
    maerker.logo(c, mrk, 74, 58, 78, farve=saal, skygge=None); c.restore()
def lander(c, x, y, s, f, vend, t, t0, dx=300):
    u = fra(t, t0, .30)
    if 0 < u < 1: fugl(c, x - vend * dx * (1 - blid(u)), y - 170 * (1 - u) ** 1.5, s, f, vend, 1., .35 + .65 * abs(math.sin(t * 24)))
    elif u >= 1: fugl(c, x, y + 9 * math.exp(-14 * (t - t0 - .30)) * math.cos(34 * (t - t0 - .30)), s, f, vend)
def i1(t=0.):
    a = papir('#f3ead6', 3, .016); bl, rd = '#171412', '#e2231a'; Y0, D = 960, 84; mx = 868
    def ly(i, x): return Y0 + i * D + (10 + 5 * i) * math.sin(math.pi * kl(x / mx)) if x < mx else Y0 + i * D + 60 * ((x - mx) / 212) ** .8 * (.4 + i * .22)
    def f(c):
        lille(c, 'BENNY JAMZ · GILLI', 236, bl); stor(c, 'MOZART', 590, bl, 470)
        for i in range(5):                                                                    # de fem linjer
            p = skia.Path(); p.moveTo(-10, ly(i, 0)); [p.lineTo(x, ly(i, x)) for x in range(0, mx + 1, 12)]; p.lineTo(mx, ly(i, mx)); [p.lineTo(x, ly(i, x)) for x in range(mx + 6, 1100, 6)]; c.drawPath(p, P(bl, streg=7))
        c.drawRect(rekt(mx - 13, Y0 - 90, 26, 1200), P(bl)); [(c.drawRect(rekt(mx - 44, Y0 + i * D - 9, 88, 14), P(bl)), [c.drawCircle(mx + q, Y0 + i * D - 6, 13, P(bl)) for q in (-40, 40)]) for i in range(5)]
        c.save(); c.translate(30, ly(3, 130) + 2); c.scale(.36, .36); c.drawPath(NOEGLE, P(bl)); c.restore()
        [lander(c, x, ly(i, x), q, bl, v, t, t0, dx) for x, i, q, v, t0, dx in ((372, 1, .92, 1, .20, 60), (520, 3, 1.05, -1, .45, 420), (596, 0, .86, 1, .70, 120), (744, 0, .78, -1, .95, 300), (988, 2, .9, -1, 1.20, 260))]; [fugl(c, x + 46 * (t - 1.9), y - 10 * (t - 1.9), q, bl, 1, 1., .55 + .45 * math.cos(t * 13 + w)) for x, y, q, w in ((432, 838, .8, .4), (306, 770, .52, 1.9))]
        x, y = 640, ly(4, 640); c.save(); om(c, x, y, 7 * sving(t, 2., .06)); [c.drawPath(sti((x + q, y), (x + r * .4 + q, y + 80, x + r, y + 150), luk=False), P(bl, streg=6)) for q, r in ((-8, -118), (8, 98))]; c.drawPath(rund(x - 22, y - 12, 44, 24, 10), P(bl))
        sko(c, x - 118, y + 146, 1.02, 14, vend=-1); sko(c, x + 98, y + 146, 1.02, 10); c.restore()
        g = [(-10, 1920), (-10, 1700), (240, 1700), (240, 1640), (470, 1640), (470, 1760), (700, 1760), (700, 1690), (1090, 1690), (1090, 1920)]; c.drawPath(sti(*g), P(bl)); r = R_(5)
        [c.drawRect(rekt(X, Yy, 26, 34), P('#f3ead6' if r.random() > .16 else rd)) for X in range(24, 1060, 62) for Yy in (1800, 1860) if r.random() > .42]
        # dirigenten paa taget
        c.save(); c.translate(330, 1640); led(c, [(-24, 0), (-18, -66), (0, -124)], 30, bl); led(c, [(26, 0), (20, -66), (0, -124)], 30, bl); c.drawPath(sti((-36, -112), (-46, -190, -34, -236), (0, -250, 34, -236), (46, -190, 36, -112)), P(bl)); c.save(); om(c, -28, -222, -12 * sving(t, 1., .15)); led(c, [(-28, -222), (-86, -262), (-104, -340)], 24, bl); c.restore(); c.drawCircle(0, -278, 31, P(bl)); c.save(); om(c, 28, -222, 20 * sving(t, 1., .15)); led(c, [(28, -222), (90, -246), (132, -306)], 24, bl); c.drawLine(132, -306, 214, -386, P(rd, streg=8)); c.restore(); c.restore()
    return korn(tegn(a, f), t, .022)
# ---------- 2. HVIS VAEGGENE KUNNE TALE: de danske stikkontakter er ansigter ----------
def stik(c, x, y, s, mund=.0, oejne=(0, 0), tape_=False, tunge=True, ring='#d2d8d3'):
    c.drawPath(rund(x - s * .5 + s * .035, y - s * .5 + s * .05, s, s, s * .06), P('#8fb0a6')); c.drawPath(rund(x - s * .5, y - s * .5, s, s, s * .06), P('#fbfbf7')); c.drawPath(rund(x - s * .455, y - s * .455, s * .91, s * .91, s * .03), P(ring, streg=max(1.5, s * .006)))
    r = s * .355; c.drawCircle(x, y, r, P('#eceeea')); c.drawArc(rekt(x - r, y - r, 2 * r, 2 * r), 168, 160, False, P('#c3cac5', streg=s * .016)); c.drawCircle(x, y, r, P(ring, streg=max(1.5, s * .005)))
    for q in (-1, 1): ex, ey = x + q * s * .135, y - s * .07; c.drawCircle(ex, ey, s * .05, P('#1c1f1e')); c.drawCircle(ex + (oejne[0] - .3) * s * .022, ey + (oejne[1] - .3) * s * .022, s * .014, P('#ffffff'))
    b, h, my = s * (.082 + .05 * mund), s * (.075 + .125 * mund), y + s * .085; m = sti((x - b, my), (x + b, my), (x + b * 1.02, my + h * .75, x + b * .55, my + h, x, my + h), (x - b * .55, my + h, x - b * 1.02, my + h * .75, x - b, my)); c.drawPath(m, P('#1c1f1e'))
    if mund > .35 and tunge: c.save(); klipom(c, m); c.drawOval(rekt(x - b * .62, my + h * .52, b * 1.24, h * .8), P('#ff5a36')); c.restore()
    if tape_: tape(c, x + s * .01, my + h * .45, s * .52, s * .17, -7, '#2b2d2c', 1., 4)
def i2(t=0.):
    v, gulv = '#c5ddd5', '#e0a468'; a = farve(v); m = .10 + .90 * abs(sving(t, 1., .08)) ** .8; ry = 5 * math.sin(t * 70) * (fra(t, 1.0, .05) - fra(t, 1.5, .05))
    def f(c):
        [c.drawRect(rekt(x, 0, 34, 1640), P('#bcd6cd')) for x in range(20, 1080, 96)]
        lille(c, 'ARTIGEARDIT', 226, '#17211e'); stor(c, 'HVIS VÆGGENE KUNNE', 388, '#17211e', 190); stor(c, 'TALE', 700, '#ff4a26', 420)
        c.drawRect(rekt(0, 1610, W, 310), P(gulv)); [c.drawRect(rekt(0, y, W, 5), P('#c4864c')) for y in (1786, 1860)]; [c.drawRect(rekt(x, y, 5, h), P('#c4864c')) for x, y, h in ((260, 1750, 38), (720, 1750, 38), (480, 1790, 72), (940, 1790, 72), (180, 1864, 60), (640, 1864, 60))]
        c.drawRect(rekt(0, 1590, W, 160), P('#8fb0a6')); c.drawRect(rekt(0, 1580, W, 160), P('#f7f8f3')); c.drawRect(rekt(0, 1604, W, 5), P('#dbe1da'))
        stik(c, 402, 1160, 640, m, (.9 * sving(t, 4., .1), .3)); stik(c, 902 + ry, 1330, 256, 0., (-.9, -.7), True)
        stik(c, 902, 990, 256, .12 + .30 * abs(sving(t, 1., .33)), (-1., .1), tunge=False)
    return korn(tegn(a, f), t, .016)
# ---------- 3. DANSER MED DIABLO: et skema over dansetrin. Det ene par er sko, det andet er klove ----------
FOR = sti((-50, -18), (-70, -80, -62, -156, -12, -170), (40, -180, 66, -128, 58, -70), (54, -36, 44, -10, 36, 14), (-34, 14), (-40, 2, -46, -8, -50, -18)); HAEL = sti((-36, 42), (36, 42), (44, 92, 34, 128, 0, 130), (-34, 128, -44, 92, -36, 42))
def saal(c, x, y, v, s, hoejre, f, bund):
    """aftryk af en sneaker: striber og et swoosh i saalen"""
    c.save(); c.translate(x, y); c.rotate(v); c.scale(s * (1 if hoejre else -1), s); q = skia.Path(FOR); q.addPath(HAEL); c.drawPath(q, P(f)); klipom(c, q); [c.drawRect(rekt(-90, yy, 180, 6), P(bund)) for yy in (-150, -132, -114, -26, -8, 60, 78, 96, 114)]; c.scale(1 if hoejre else -1, 1); maerker.logo(c, 'nike', 2, -70, 92, farve=bund, skygge=None); c.restore()
KLOV = begge(sti((-7, -98), (-44, -92, -70, -28, -62, 36), (-58, 74, -30, 88, -7, 82), (0, 34, 0, -46, -7, -98)))
def klov(c, x, y, v, s, f): c.save(); c.translate(x, y); c.rotate(v); c.scale(s, s); c.drawPath(KLOV, P(f)); [c.drawOval(rekt(q * 34 - 13, 104, 26, 36), P(f)) for q in (-1, 1)]; c.restore()
def i3(t=0.):
    rd, cr, bl = '#d3241b', '#f8ecd2', '#15100e'; a = papir(rd, 7, .02)
    def nr(c, x, y, n, f=cr, g=rd): c.drawCircle(x, y, 33, P(f)); tekst(c, str(n), x, y + 17, 'smal', 52, P(g))
    def f(c):
        lille(c, 'CARMON', 212, cr); stor(c, 'DANSER MED', 372, cr, 190); stor(c, 'DIABLO', 660, bl, 420)
        # vejen: herren (creme) og fanden (sort)
        p = sti((235, 1800), (200, 1560, 330, 1420), (520, 1200, 800, 1230), (1010, 1260, 985, 1050), luk=False); stiplet(c, sti((150, 1830), (60, 1480, 330, 1290), (560, 1120, 740, 1010), luk=False), cr, 8, (2, 26), .9); stiplet(c, sti((520, 1850), (520, 1640, 690, 1520), (880, 1400, 910, 1200), luk=False), bl, 8, (2, 26))
        T3 = [(saal, 170, 1640, 8, False), (klov, 520, 1640, 194), (saal, 318, 1688, 14, True), (klov, 676, 1690, 186), (saal, 380, 1236, 38, False), (klov, 716, 1220, 236), (saal, 492, 1340, 44, True), (klov, 834, 1330, 230), (saal, 742, 930, 72, False), (klov, 884, 1034, 258)]
        N3 = {0: (96, 1500, 1), 2: (418, 1780, 2), 4: (286, 1096, 3), 6: (596, 1448, 4), 8: (610, 852, 5), 1: (800, 1590, 1), 5: (930, 1440, 2), 9: (1004, 906, 3)}
        for i, q in enumerate(T3):                                                             # et trin pr. 1/8 slag, det sidste paa 1,5 s
            u = fra(t, .16 + i * .125, .09)
            if u <= 0: continue
            k3 = 1.30 - .30 * u; saal(c, q[1], q[2], q[3], .92 * k3, q[4], cr, rd) if q[0] is saal else klov(c, q[1], q[2], q[3], (.98 if i == 9 else 1.02) * k3, bl)
            if i in N3: nr(c, *N3[i], *((cr, rd) if q[0] is saal else (bl, cr)))
        if t > 1.44: v3 = -26 * (1 - hop(fra(t, 1.44, .22))); c.save(); om(c, 900, 1690, v3); pil(c, sti((880, 1800), (1010, 1790, 1010, 1680), (1010, 1590, 916, 1560), luk=False), bl, 10, 30); c.restore(); tekst(c, 'OG VEND', 960, 1870, 'halvsmal', 54, P(bl), sp=.05, just='m')
    return korn(tegn(a, f), t, .024)
# ---------- 4. LIGESOM MIG: find fem fejl ----------
def fyr(c, x, y, s, kasket=True, kaede=True, troeje='#ffcf24', O='#151515'):
    """flad fyr med sort streg. (x, y) = foedderne"""
    c.save(); c.translate(x, y); c.scale(s, s); k = lambda p, f, b=9: (c.drawPath(p, P(O, streg=b * 2)), c.drawPath(p, P(f)))
    for q in (-1, 1): k(rund(q * 52 - 62 + (6 if q > 0 else 0), -34, 118, 38, 18), '#ffffff'); k(sti((q * 52 - 40, -26), (q * 30 - 36, -240), (q * 30 + 40, -240), (q * 52 + 40, -26)), '#3f6fd8')
    k(sti((-96, -200), (-116, -330, -102, -430), (-60, -470, 0, -470), (60, -470, 102, -430), (116, -330, 96, -200)), troeje)
    for q in (-1, 1): k(sti((q * 98, -434), (q * 150, -380, q * 146, -290), (q * 142, -228, q * 104, -206), (q * 78, -222), (q * 100, -262, q * 100, -320), (q * 98, -380, q * 76, -420)), troeje)
    k(rund(-58, -286, 116, 74, 20), troeje, 7); c.drawPath(sti((-46, -466), (0, -420, 46, -466), luk=False), P(O, streg=9)); [c.drawLine(q * 16, -440, q * 18, -388, P(O, streg=7)) for q in (-1, 1)]
    k(rund(-27, -510, 54, 60, 20), '#c98a5e'); k(rund(-66, -640, 132, 150, 58), '#c98a5e'); [c.drawCircle(q * 26, -560, 8, P(O)) for q in (-1, 1)]; c.drawPath(sti((-20, -522), (0, -508, 22, -524), luk=False), P(O, streg=7)); c.drawLine(2, -552, 6, -538, P(O, streg=6))
    if kasket: k(sti((-72, -590), (-76, -676, 0, -680), (76, -676, 72, -590)), '#e2332b'); k(rund(-24, -606, 126, 22, 10), '#e2332b'); maerker.logo(c, 'nike', 0, -636, 58, farve='#ffffff', skygge=None)
    else: k(sti((-70, -580), (-84, -668, -10, -668), (86, -672, 70, -580), (60, -622, 0, -622), (-54, -622, -70, -580)), '#2b1b12')
    if kaede: c.drawPath(sti((-48, -462), (-30, -356, 0, -352), (30, -356, 48, -462), luk=False), P(O, streg=18)); c.drawPath(sti((-48, -462), (-30, -356, 0, -352), (30, -356, 48, -462), luk=False), P('#ffb400', streg=9)); c.drawCircle(0, -340, 24, P(O)); c.drawCircle(0, -340, 16, P('#ffb400'))
    c.restore()
def fladbil(c, x, y, s, f, mrk, O='#151515'):
    c.save(); c.translate(x, y); c.scale(s, s); k = lambda p, q, b=8: (c.drawPath(p, P(O, streg=b * 2)), c.drawPath(p, P(q)))
    for q in (-1, 1): k(rund(q * 140 - 31, -66, 62, 72, 12), '#2a2c31'); k(rund(q * 186 - 24, -218, 48, 34, 14), f, 7)
    k(sti((-136, -196), (-112, -292, -96, -300), (0, -318, 96, -300), (112, -292, 136, -196)), f); k(sti((-112, -200), (-94, -274, -84, -280), (0, -294, 84, -280), (94, -274, 112, -200)), '#bfe3f0', 6); c.drawPath(sti((-60, -208), (-20, -276), (12, -276), (-28, -208)), P('#ffffff', .7))
    k(sti((-176, -50), (-190, -150, -160, -190), (-90, -206, 0, -206), (90, -206, 160, -190), (190, -150, 176, -50), (100, -36, 0, -36), (-100, -36, -176, -50)), f)
    for q in (-1, 1): k(rund(q * 126 - 38, -164, 76, 38, 16), '#fff6c9', 6)
    k(rund(-66, -170, 132, 66, 24), '#2a2c31', 6); [c.drawLine(-50 + i * 14, -160, -50 + i * 14, -114, P('#7b8088', streg=4)) for i in range(8)]; c.drawCircle(0, -137, 33, P('#2a2c31')); maerker.logo(c, mrk, 0, -137, 56, farve='#ffffff' if mrk != 'bmw' else None, skygge=None)
    k(rund(-58, -84, 116, 32, 5), '#ffffff', 5); tekst(c, 'KESI 47', 0, -58, 'smal', 33, P(O), sp=.04); c.restore()
def gadebillede(c, x, y, b, h, v, O='#151515'):
    """samme gade to gange. v = 0 eller 1: fem ting er anderledes"""
    c.save(); c.translate(x, y); klipom(c, rund(0, 0, b, h, 14)); c.drawRect(rekt(0, 0, b, h), P('#8fd0ec')); c.drawCircle(b * .84, 118, 58, P('#fff3b0' if not v else '#fff3b0')); v and c.drawCircle(b * .84 + 26, 100, 50, P('#8fd0ec'))
    k = lambda p, f, w=8: (c.drawPath(p, P(O, streg=w * 2)), c.drawPath(p, P(f)))
    k(sti((300, h), (300, 60), (760, 60), (760, h)), '#e9d9c2')
    for i in range(3):
        for j in range(4): k(rund(334 + j * 104, 96 + i * 92, 66, 62, 4), '#ffd84a' if (i, j) == ((1, 2) if v else (1, 1)) else '#3c5a78', 5)
    k(rund(322, 370, 214, 118, 6), '#ffd400' if v else '#0050aa', 7); (maerker.logo(c, 'netto-ord', 429, 429, 184, farve='#111111', skygge=None) if v else (maerker.logo(c, 'lidl', 429, 429, 116, skygge=None), [c.drawRect(rekt(q, 370, 48, 118), P('#0050aa')) for q in (324, 486)]))
    k(sti((-20, h - 86), (b + 20, h - 86), (b + 20, h + 20), (-20, h + 20)), '#6d7580'); [c.drawRect(rekt(q, h - 40, 90, 12), P('#ffffff')) for q in range(20, 1000, 190)]
    fladbil(c, 762, h - 30, 1., '#e2332b', 'bmw' if v else 'mercedes-stjerne')
    fyr(c, 178, h - 34, .86, not v, True if not v else True, '#ffcf24'); c.restore(); c.drawPath(rund(x, y, b, h, 14), P(O, streg=10))
def i4(t=0.):
    a = papir('#fffaf0', 9, .010); O = '#151515'
    def f(c):
        lille(c, 'KESI', 150, O, 56, 70, 'v'); stor(c, 'LIGESOM MIG', 340, O, 260, 66, 'v', 700); c.save(); c.translate(906, 236); c.rotate(-9 + 5 * puls(t)); c.scale(1 + .07 * puls(t), 1 + .07 * puls(t)); c.drawPath(sti(*[(math.cos(i * math.pi / 14) * (142 if i % 2 else 118), math.sin(i * math.pi / 14) * (142 if i % 2 else 118)) for i in range(28)]), P('#e2332b')); tekst(c, 'FIND', 0, -36, 'smal', 74, P('#ffffff')); tekst(c, '5 FEJL', 0, 44, 'smal', 98, P('#ffffff')); c.restore()
        gadebillede(c, 56, 400, 968, 690, 0); gadebillede(c, 56, 1140, 968, 690, 1)
        for q, t0 in (((234, 1262, 118, 92, 2), .22), ((485, 1569, 142, 92, 6), .72), ((818, 1663, 84, 66, 4), 1.22)): (t > t0) and fedtstift(c, rundtom(*q), blid(fra(t, t0, .28)), '#e2121a', 13, q[4])
        tekst(c, '%d/5' % sum(t > q for q in (.5, 1., 1.5)), 996, 1220, 'smal', 92, P('#e2121a'), just='h')
    return korn(tegn(a, f), t, .012)
# ---------- 5. HJERTE TIL SALG: hjertet er sat til salg paa Vinted ----------
HJ = sti((0, 300), (-120, 200, -330, 40, -330, -120), (-330, -250, -240, -320, -150, -320), (-80, -320, -26, -280, 0, -220), (26, -280, 80, -320, 150, -320), (240, -320, 330, -250, 330, -120), (330, 40, 120, 200, 0, 300))
def plaster(c, x, y, v, s=1.):
    c.save(); c.translate(x, y); c.rotate(v); c.scale(s, s); c.drawPath(rund(-112, -34, 224, 68, 34), P('#f2c79b')); c.drawPath(rund(-40, -34, 80, 68, 6), P('#fbe3c6')); [c.drawCircle(q * a, b, 4.5, P('#dba877')) for q in (-1, 1) for a in (62, 84) for b in (-14, 0, 14)]; c.restore()
def stjernelinje(c, x, y, n, f, s=15):
    for i in range(5): c.drawPath(sti(*[(x + i * s * 2.4 + (s if k % 2 == 0 else s * .42) * math.sin(k * math.pi / 5), y - (s if k % 2 == 0 else s * .42) * math.cos(k * math.pi / 5)) for k in range(10)]), P(f if i < n else '#d9dfe0'))
def i5(t=0.):
    a = farve('#efe9e1'); g, bl, gr = '#007782', '#151a1b', '#6d7678'; k = 1 + .055 * puls(t, 7) + .03 * puls(t - .16, 9); pris = 300 - 75 * sum(t > q for q in (.5, 1., 1.5)); ny = max(0, 1 - 7 * min([t - q for q in (.5, 1., 1.5) if t > q] or [9]))
    def f(c):
        c.drawRect(rekt(0, 1180, W, 740), P('#e4dbcf')); c.drawOval(rekt(230, 1160, 620, 74), P('#b9ab99', .8))
        lille(c, 'THOR FARLOV · KESI', 160, bl, 56, 64, 'v'); [tekst(c, s, 60, y, 'smal', 232, P(bl), just='v') for s, y in (('HJERTE', 350), ('TIL SALG', 584))]
        c.save(); c.translate(500, 922); c.rotate(-5); c.scale(.90 * k, .90 * k); c.drawPath(HJ, P('#e01e2f')); klipom(c, HJ); c.drawPath(sti((330, -330), (120, -300, 200, 160, -90, 330), (400, 330)), P('#bd1424')); [c.drawPath(sti(*q, luk=False), P('#8d0b18', streg=b)) for q, b in ((((-20, -226), (24, -150), (-30, -96), (22, -22), (-14, 40)), 13), (((-228, 0), (-168, 42)), 8), (((-214, -30), (-150, 14)), 8))]; plaster(c, 150, -160, -28, 1.02); c.restore()
        # prismaerket i snor
        c.save(); c.translate(736, 800); c.rotate(13 + 5 * sving(t, 2.) + 9 * ny); c.drawPath(sti((-66, -46), (-10, -76, 20, -40), luk=False), P(bl, streg=5)); c.drawPath(sti((0, -60), (60, -100), (300, -100), (300, 90), (60, 90), (0, 50)), P('#ffffff')); c.drawCircle(48, -4, 15, P('#efe9e1')); c.drawCircle(48, -4, 15, P(bl, streg=4)); tekst(c, '%d kr.' % pris, 186, 26, 'smal', 92 - 14 * (pris > 99), P('#e01e2f')); c.restore()
        # appen
        c.drawPath(rund(0, 1262, W, 760, 44), P('#ffffff')); maerker.logo(c, 'vinted', 968, 1352, 84, farve=g, skygge=None)
        tekst(c, 'Hjerte, brugt', 60, 1362, 'sans', 58, P(bl), just='v'); tekst(c, 'God stand · enkelte ridser · rødt', 60, 1424, 'let', 38, P(gr), just='v')
        tekst(c, '%d,00 kr.' % pris, 60, 1520, 'sans', 62 + 8 * ny, P(g), just='v'); x5 = 60 + bredde('%d,00 kr.' % pris, 'sans', 62) + 34; (pris < 300) and (tekst(c, '300,00 kr.', x5, 1520, 'let', 42, P(gr), just='v'), c.drawLine(x5 - 4, 1505, x5 + 218, 1505, P(gr, streg=4)))
        c.drawRect(rekt(60, 1560, 960, 3), P('#e3e8e8')); c.drawCircle(104, 1626, 40, P('#dfeef0')); tekst(c, 'K', 104, 1644, 'sans', 46, P(g)); u5 = fra(t, .75, .15); (u5 > 0) and tekst(c, 'Hej, er det stadig til salg?', 166 + 60 * (1 - blid(u5)), 1640, 'let', 38, P(bl, u5), just='v'); stjernelinje(c, 846, 1627, 4, '#ffb400', 15)
        c.drawPath(rund(60, 1708, 462, 118, 14), P(g, streg=5)); tekst(c, 'Giv et bud', 291, 1784, 'sans', 46, P(g)); c.drawPath(rund(558, 1708, 462, 118, 14), P(g)); tekst(c, 'Køb nu', 789, 1784, 'sans', 46, P('#ffffff'))
    return korn(tegn(a, f), t, .010)
# ---------- 6. A.P. MOELLER: containerne paa skibet staver navnet ----------
FONT = {'A': '01110 10001 10001 11111 10001 10001 10001', 'P': '11110 10001 10001 11110 10000 10000 10000', '.': '0 0 0 0 0 0 1', 'M': '10001 11011 10101 10101 10001 10001 10001', 'Ø': '00001 01110 10011 10101 11001 01110 10000', 'L': '100 100 100 100 100 100 111', 'E': '111 100 100 110 100 100 111', 'R': '1110 1001 1001 1110 1010 1001 1001'}
def ordnet(s):
    R = [''] * 7
    for ch in s: q = FONT[ch].split(); R = [a + (('0' if a else '') + b) for a, b in zip(R, q)]
    return R
def maersk(c, x, y, b, ordf='#ffffff', kasse=None, stj='#ffffff', kun=False):
    """logoet i dele: bogstaver, kasse og den syvtakkede stjerne. kun = stjernen alene med bredden b"""
    L = maerker.BIB['maersk']['lag']; h = 1000 * maerker.BIB['maersk']['h']; c.save()
    if kun: q = svgsti(L[2][0]); B = q.computeTightBounds(); c.translate(x, y); c.scale(b / B.width(), b / B.width()); c.translate(-B.centerX(), -B.centerY()); c.drawPath(q, P(stj)); c.restore(); return
    c.translate(x - b / 2, y - b * h / 2000); c.scale(b / 1000, b / 1000); kasse and c.drawPath(svgsti(L[1][0]), P(kasse)); c.drawPath(svgsti(L[2][0]), P(stj)); c.drawPath(svgsti(L[0][0]), P(ordf)); c.restore()
def cont(c, x, y, b, h, f, m, doere=True):
    c.drawRect(rekt(x, y, b - 3, h - 3), P(f)); [c.drawRect(rekt(x + b * q, y + 5, max(2, b * .05), h - 13), P(m)) for q in (.17, .36, .56, .75)]
def i6(t=0.):
    hv, bl, na, rd = '#f4f6f5', '#42b0d5', '#00243d', '#e4322b'; a = farve('#f2efe6'); L = ordnet('MØLLER'); n = len(L[0]); b = 1000 / n; h = b * 1.12; x0, y1 = 40, 1430
    def f(c):
        lille(c, 'MELLEMFINGAMUZIK · GILLI', 230, na, 56, 40, 'v')
        # solen er stjernen
        c.drawCircle(800, 560, 210, P(bl)); maersk(c, 800, 560, 300, kun=True)
        K = {(i, j) for i in range(7) for j in range(n)}; A = ordnet('A.P.'); na_ = len(A[0]); r = R_(4); y0 = y1 - 7 * h
        for i, j in K:
            on = L[i][j] == '1'; u = fra(t, .06 + .60 * (6 - i) / 7 + .13 * ((i * 7 + j * 13) % 11) / 11, .20); (u > 0) and cont(c, x0 + j * b, y0 + i * h - 620 * (1 - u) ** 2, b, h, na if on else '#a9dbec', na if on else '#9bd2e6')
        for i in range(7):
            for j in range(na_):
                on = A[i][j] == '1'; u = fra(t, .80 + .50 * (6 - i) / 7 + .10 * ((i * 5 + j * 11) % 7) / 7, .20); (u > 0) and cont(c, x0 + j * b, y0 - (7 - i) * h - 620 * (1 - u) ** 2, b, h, na if on else '#a9dbec', na if on else '#9bd2e6')
        # kranen med den sidste (roede) container
        kx = x0 + 21.5 * b; c.save(); om(c, kx + b, -400, 2.2 * sving(t, 4., .1)); c.translate(0, -230 * (1 - blid(fra(t, .1, 1.2)))); c.drawRect(rekt(kx + b - 4, -300, 6, 1106), P(na)); c.drawPath(sti((kx + b - 2, 800), (kx, 850), (kx + 2 * b, 850)), P(na, streg=6)); c.save(); c.translate(kx + b, 850); c.rotate(3); cont(c, -b * 1.5, 0, b * 3, h * 1.5, rd, '#b81f1a'); c.restore(); c.restore()
        # skroget
        c.drawPath(sti((-10, 1432), (1000, 1432), (1010, 1400), (1100, 1392), (1100, 1700), (-10, 1700)), P(na)); maersk(c, 350, 1548, 540, '#ffffff', bl, '#ffffff'); [c.drawCircle(700 + i * 74, 1540, 15, P(bl)) for i in range(5)]; c.drawRect(rekt(-10, 1652, W + 20, 60), P(rd))
        for i, (y, q) in enumerate(((1702, bl), (1772, '#2f95ba'), (1846, '#1f7fa3'))):
            p = skia.Path(); p.moveTo(-60, 1930); p.lineTo(-60, y); [p.quadTo(x + 30, y - 34, x + 60, y) for x in range(-60, 1200, 60)]; p.lineTo(1200, 1930); c.save(); c.translate((i * 22 + t * (60 if i % 2 else -45)) % 60 - 60, 0); c.drawPath(p, P(q)); c.restore()
    return korn(tegn(a, f), t, .014)
# ---------- 7. KOBRA: alt, der er langt, er slangen. Her er den slipset ----------
def i7(t=0.):
    gu, bl, hv, rd = '#ffc81e', '#14110e', '#fbf6e6', '#e3241c'; a = papir(gu, 11, .014)
    def f(c):
        lille(c, 'ICEKIID', 210, bl); st = 430; w = [bredde(q, 'smal', st) for q in ('K', 'BRA')]; o = 236; tot = w[0] + o + w[1] + 18; x = 540 - tot / 2; tekst(c, 'K', x, 590, 'smal', st, P(bl), just='v')
        # O'et er slangen, der bider sig selv i halen
        ox, oy = x + w[0] + 12 + o / 2, 590 - 150; r1, r2 = 88, 128; p = skia.Path(); N = 90; rul = 360 * blid(fra(t, 0, 1.25))
        for i in range(N + 1):
            v = math.radians(-58 + 338 * i / N + rul); d = 27 * (1 - (i / N) ** 6 * .80); X, Y = ox + r1 * math.sin(v) * (1), oy - r2 * math.cos(v); p.addCircle(X, Y, d)
        c.drawPath(p, P(bl)); [c.drawCircle(ox + r1 * math.sin(math.radians(v)), oy - r2 * math.cos(math.radians(v)), 7, P(gu)) for v in [q + rul for q in range(-30, 236, 24)]]
        v = math.radians(-58 + rul); c.save(); c.translate(ox + r1 * math.sin(v), oy - r2 * math.cos(v)); c.rotate(-128 + rul); c.drawPath(sti((-14, 40), (-52, 20, -44, -34, 0, -50), (44, -34, 52, 20, 14, 40)), P(bl)); [c.drawCircle(q * 17, -14, 7.5, P(rd)) for q in (-1, 1)]; c.restore()
        tekst(c, 'BRA', x + w[0] + o + 20, 590, 'smal', st, P(bl), just='v')
        # jakkesaettet
        c.drawPath(sti((-20, 1940), (-20, 1420), (60, 1220, 330, 1150), (440, 1110, 462, 1040), (618, 1040), (640, 1110, 750, 1150), (1020, 1220, 1100, 1420), (1100, 1940)), P(bl))
        c.drawPath(sti((404, 1120), (540, 1930), (676, 1120), (620, 1040), (460, 1040)), P(hv)); [c.drawPath(sti((540 + q * 4, 1190), (540 + q * 136, 1042), (540 + q * 192, 1150), (540 + q * 96, 1282)), P(hv)) for q in (-1, 1)]; [c.drawPath(sti((540 + q * 4, 1190), (540 + q * 136, 1042), (540 + q * 192, 1150), (540 + q * 96, 1282)), P(bl, streg=6)) for q in (-1, 1)]
        for q in (-1, 1): p = sti((540 + q * 150, 1090), (540 + q * 300, 1290), (540 + q * 214, 1340), (540 + q * 276, 1396), (540 + q * 10, 1930), (540, 1800)); c.drawPath(p, P('#2a2520')); c.drawPath(sti((540 + q * 150, 1090), (540 + q * 300, 1290), (540 + q * 214, 1340), (540 + q * 276, 1396), (540 + q * 10, 1930), luk=False), P(gu, streg=4))
        # slipset er kobraen, og den rejser sig, hvor hovedet skulle sidde
        k = begge(sti((0, 1200), (34, 1240), (64, 1500), (92, 1700), (0, 1812))); c.save(); c.translate(540, 0); c.drawPath(k, P(rd)); c.save(); klipom(c, k)
        for i in range(15):
            for j in range(-3, 4): X, Y = j * 44 + (i % 2) * 22, 1262 + i * 40; c.drawPath(sti((X, Y - 17), (X + 19, Y), (X, Y + 17), (X - 19, Y)), P('#a3130e'))
        c.restore(); c.drawPath(sti((-46, 1190), (46, 1190), (34, 1292), (-34, 1292)), P(bl, streg=12)); c.drawPath(sti((-46, 1190), (46, 1190), (34, 1292), (-34, 1292)), P(rd)); u7 = fra(t, .16, .34); op = hop(u7); vid = .45 + .55 * hop(fra(t, .32, .34)); c.save(); om(c, 0, 1290, 2.2 * sving(t, 2., .1) * u7, max(.001, op * vid), max(.001, op)); hood = begge(sti((0, 1290), (52, 1268, 74, 1200, 92, 1136), (150, 1070, 246, 1010, 238, 890), (232, 800, 150, 752, 0, 742))); c.drawPath(hood, P(bl, streg=18)); c.drawPath(hood, P(rd))
        mave = begge(sti((0, 1282), (30, 1262, 44, 1190, 54, 1130), (84, 1050, 128, 1010, 124, 920), (118, 850, 70, 820, 0, 820))); c.drawPath(mave, P('#ffd95a')); c.save(); klipom(c, mave); [c.drawPath(sti((-140, 868 + i * 38), (0, 900 + i * 38), (140, 868 + i * 38), luk=False), P(bl, streg=5)) for i in range(12)]; c.restore()
        for q in (-1, 1): c.drawOval(rekt(q * 176 - 30, 872, 60, 84), P(bl)); c.drawOval(rekt(q * 176 - 14, 892, 28, 44), P(gu))
        hov = begge(sti((0, 868), (78, 862, 122, 806, 112, 742), (104, 680, 62, 650, 0, 648))); c.drawPath(hov, P(bl, streg=16)); c.drawPath(hov, P(rd))
        for q in (-1, 1): c.drawPath(sti((q * 26, 758), (q * 86, 712), (q * 92, 756, q * 62, 784, q * 26, 758)), P(gu)); c.drawOval(rekt(q * 60 - 6, 730, 12, 38), P(bl)); c.drawLine(q * 18, 744, q * 94, 696, P(bl, streg=9)); c.drawOval(rekt(q * 17 - 4, 800, 8, 12), P(bl))
        c.drawPath(sti((-66, 824), (-20, 842, 20, 842, 66, 824), luk=False), P(bl, streg=7)); tu = 1. if t > 1.5 else max(.0, math.sin((t - .62) * 14)) if t > .62 else 0.; y7 = 836 + 82 * tu; (tu > .05) and (c.drawPath(sti((0, 836), (0, y7), (-30 * tu, y7 + 46 * tu), luk=False), P(bl, streg=9)), c.drawPath(sti((0, y7), (30 * tu, y7 + 46 * tu), luk=False), P(bl, streg=9))); c.restore(); c.restore()
    return korn(tegn(a, f), t, .020)
# ---------- 8. STOR MAND: han er saa stor, at smaa folk skal passe ham som et monument ----------
def arb(c, x, y, s, arme=((-1, 1), (1, -1)), f='#ff5a00', ben=0):
    """lille arbejder i orange. arme = (vandret, lodret) for venstre og hoejre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if ben: led(c, [(-6, -34), (18, -30), (20, 0)], 11, f); led(c, [(4, -34), (30, -30), (34, 0)], 11, f)
    else: led(c, [(-7, 0), (-6, -36)], 11, f); led(c, [(7, 0), (6, -36)], 11, f)
    c.drawPath(rund(-14, -76, 28, 46, 10), P(f)); [led(c, [(q * 11, -68), (q * 11 + a * 22, -68 - b * 6), (q * 11 + a * 36, -68 - b * 26)], 9, f) for q, (a, b) in zip((-1, 1), arme)]; c.drawCircle(0, -92, 12, P('#e8b98f')); c.drawPath(sti((-15, -92), (-15, -110, 15, -110), (15, -92)), P('#ffffff')); c.restore()
def stillads(c, x, y0, y1, b, f='#ff5a00', trin=130):
    for q in (0, b): c.drawRect(rekt(x + q - 4, y0, 8, y1 - y0), P(f))
    y = y1 - trin
    while y > y0: c.drawRect(rekt(x - 14, y, b + 28, 10), P(f)); c.drawLine(x, y, x + b, y + trin, P(f, streg=4)); y -= trin
def i8(t=0.):
    a = farve('#e9e7e1'); F = cv2.imread(MAT + 'stormand.png', -1).astype(np.float32) / 255; m = F[..., 3]; g = (F[..., 2] * .42 + F[..., 1] * .42 + F[..., 0] * .16); g = np.clip((g - .035) / .80, 0, 1) ** .86; g = g * .94 + .03
    o, bl = '#ff5a00', '#121212'; op8 = blid(fra(t, 0, .72)); mal = blid(fra(t, .92, .50)); ned = blid(fra(t, 1.5, .3)); ry8 = 842 - 230 * mal * (1 - ned); B = 1290; hh = int(B * F.shape[0] / F.shape[1]); im = cv2.resize(np.dstack([g, g, g, m]), (B, hh), interpolation=cv2.INTER_AREA); x0, y0 = -86, 1920 - hh + 20
    def bag(c):
        lille(c, 'TOBIAS RAHIM · ANDREAS ODBJERG', 122, bl, 50); stor(c, 'STOR', 632, bl, 560, n='fed', maks=1000); q = pas('MAND', 'fed', 300, 260); b = bredde('MAN', 'fed', q); X = 1038 - bredde('MAND', 'fed', q); tekst(c, 'MAN', X, 856, 'fed', q, P(bl), just='v'); tekst(c, 'D', 1038, 856, 'fed', q, P(bl), just='h'); c.save(); klipom(c, rekt(0, 866 - 250 * mal, W, 400)) if False else c.clipRect(rekt(0, 866 - 250 * mal, W, 400)); tekst(c, 'D', 1038, 856, 'fed', q, P(o), just='h'); c.restore()
    a = tegn(a, bag); X0, Y0 = max(0, x0), max(0, y0); q = im[Y0 - y0:H - y0, X0 - x0:W - x0]; al = q[..., 3:]; a = a.copy(); a[Y0:Y0 + q.shape[0], X0:X0 + q.shape[1]] = a[Y0:Y0 + q.shape[0], X0:X0 + q.shape[1]] * (1 - al) + q[..., :3] * al
    def f(c):
        stillads(c, 34, 1000, 1920, 150, o, 184); v8 = lambda h, w: .55 + .55 * sving(t, 1.5 / h, w); [arb(c, x, y, 1.35, q) for x, y, q in ((96, 1000, ((-1, .3), (1, v8(1.5, .1)))), (146, 1368, ((1, .2), (1, v8(3, .3)))), (74, 1736, ((-.6, -1), (1, v8(1.5, .6)))))]
        # stigen staar paa skulderen, og D'et bliver malet
        c.save(); c.translate(1000, 1662); c.rotate(-3.4); [c.drawRect(rekt(q, -800, 8, 800), P(o)) for q in (-34, 26)]; [c.drawRect(rekt(-34, -y, 68, 7), P(o)) for y in range(30, 800, 46)]; c.restore(); yk = 1010 + 560 * (1 - op8); kr = 14 * math.sin(t * 26) * (op8 < 1); arb(c, 962 + 34 * (1 - op8), yk + kr * .4, 1.35, ((-.2, 1 - .5 * (kr > 0)), (.6, 1 if op8 == 1 else .5 + .5 * (kr > 0)))); y8 = ry8 if op8 == 1 else yk - 168; c.drawLine(1004 + 34 * (1 - op8), yk - 86, 1010, y8 + 26, P(bl, streg=6)); c.drawPath(rund(962, y8, 92, 30, 8), P(o)); c.drawPath(rund(962, y8, 92, 30, 8), P(bl, streg=4))
        # paa skyggen af kasketten, og ved halskaeden
        arb(c, 392, 640, 1.35, ((-1, v8(1.5, .2)), (1, v8(1.5, .45)))); stillads(c, 566, 1738, 1920, 250, o, 184); arb(c, 604, 1738, 1.35, ((-1, .4 + v8(3, 0)), (-.4, .6 + v8(3, .5)))); arb(c, 746, 1738, 1.35, ((-1, v8(3, .25)), (1, -.6)))
    return korn(tegn(a, f), t, .016)
# ---------- 9. HUN ER VARM: en gammel film set gennem et varmekamera. Hun gloeder, han er kold ----------
IRON = [(0, '#05010f'), (.14, '#1d0b52'), (.32, '#5a1191'), (.48, '#a81583'), (.62, '#e23a43'), (.75, '#fb7d1a'), (.88, '#ffc92e'), (1, '#fffbe6')]
def ironbow(T_):
    p = [q[0] for q in IRON]; F = np.float32([bland(q[1], q[1], 0) if False else farve_rgb(q[1]) for q in IRON]); return np.dstack([np.interp(T_, p, F[:, k]) for k in range(3)]).astype(np.float32)
def farve_rgb(h): return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def i9(t=0.):
    n = min(104, 60 + int(44 * t / 1.2)); u9 = blid(min(1., max(0., (n - 70) / 20))); varme = blid(fra(t, 1.0, .55)); han = .46 + .16 * u9 + .26 * varme
    F = cv2.imread(MAT + 'par/%05d.jpg' % n).astype(np.float32) / 255; F = F[20:1060, 540:1125]; h, w = F.shape[:2]; R, G, B = F[..., 2], F[..., 1], F[..., 0]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); gx = (312 * (1 - u9) + u9 * np.interp(yy[:, 0], [0, 400, 470, 540, 620, 700, h], [262, 262, 272, 296, 290, 262, 262]))[:, None]; hun = np.clip((gx - xx) / 16 + .5, 0, 1); hud = np.clip((R * .82 + G * .30 - B * .34 - .05) * 1.32, 0, 1) * np.clip((R * 1.35 - B) * 6, 0, 1); hud = np.clip(hud + 1.3 * (hud - cv2.GaussianBlur(hud, (0, 0), 14)), 0, 1); hud = cv2.GaussianBlur(hud, (0, 0), 1.6)
    krop = cv2.GaussianBlur(np.clip((R * 1.5 - B) * 3.2, 0, 1), (0, 0), 16); lum_ = (R + G + B) / 3; T_ = .10 + .16 * cv2.GaussianBlur(lum_, (0, 0), 5) + hun * (.74 * hud + .20 * krop) + (1 - hun) * han * (.70 * hud + .16 * krop)
    T_ = cv2.resize(T_, (432, 768), interpolation=cv2.INTER_AREA); T_ = np.clip(T_ + np.random.default_rng(int(t * 30)).normal(0, .010, T_.shape), 0, 1).astype(np.float32); T_ = cv2.resize(T_, (W, H), interpolation=cv2.INTER_CUBIC); a = np.clip(ironbow(np.clip(T_, 0, 1)), 0, 1).astype(np.float32)
    hv = '#ffffff'
    def kryds(c, x, y, s, tx, ty, just):
        for f_, b in (('#12052e', 13), (hv, 5)): c.drawCircle(x, y, 24, P(f_, .9, streg=b)); [c.drawLine(x + a_ * 24, y + b_ * 24, x + a_ * 48, y + b_ * 48, P(f_, .9, streg=b)) for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        tekst(c, s, tx, ty, 'sans', 92, P(hv), just=just); X = tx + (bredde(s, 'sans', 92) / 2 if just == 'v' else -bredde(s, 'sans', 92) / 2); v = math.atan2(ty + 26 - (y - 0), X - x); c.drawLine(X, ty + 26, x + 56 * math.cos(v), y + 56 * math.sin(v), P(hv, streg=5))
    def f(c):
        lille(c, 'CARMON · ICEKIID', 206, hv, 58); stor(c, 'HUN ER VARM', 470, hv, 330, maks=980)
        g9 = lambda v: ('%.1f°' % v).replace('.', ','); kryds(c, 295 + 77 * u9, 978 + 7 * u9, g9(41.3 + .5 * u9), 62, 690, 'v'); kryds(c, 775 - 75 * u9, 923 - 18 * u9, g9(19.2 + 17.9 * varme), 1018, 690, 'h')
        for i in range(180): y = 1240 + i * 2.6; c.drawRect(rekt(984, y, 34, 3.4), P(tuple(float(q) for q in ironbow(np.float32([[1 - i / 179.]]))[0, 0])))
        c.drawRect(rekt(984, 1240, 34, 470), P(hv, streg=4)); tekst(c, '42°', 966, 1268, 'sans', 40, P(hv), just='h'); tekst(c, '18°', 966, 1710, 'sans', 40, P(hv), just='h')
        (t % 1. < .6) and c.drawCircle(76, 1692, 14, P('#ff2d2d')); tekst(c, 'REC', 104, 1708, 'sans', 40, P(hv), just='v')
        for q, z in ((60, 1), (1020, -1)): [c.drawPath(sti((q + z * 70, y), (q, y), (q, y + d * 70), luk=False), P(hv, .9, streg=5)) for y, d in ((90, 1), (1830, -1))]
    return korn(tegn(a, f), t, .012)
# ---------- 10. BLOD PAA MINE HAENDER: roede haandtryk bliver til vinger ----------
@functools.lru_cache(8)
def tryk(n, spejlet):
    """et haandaftryk i maling: kun haanden, med huller hvor huden ikke roerte papiret. Hvid maske 460 x 830"""
    a = cv2.imread(HAAND + 'haand-flade.png', -1).astype(np.float32) / 255; a = a[4:800, :]; m = a[..., 3]; m[700:] *= np.clip(1 - np.arange(96) / 70, 0, 1)[:, None]; h, w = m.shape; r = np.random.default_rng(n); g = cv2.GaussianBlur(m, (0, 0), 9)
    N = sum(cv2.resize(r.random((max(2, int(h / q)), max(2, int(w / q))), dtype=np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * k for q, k in ((90, .45), (22, .3), (5, .25))); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); hul = np.exp(-((xx - 215) / 74) ** 2 - ((yy - 490) / 84) ** 2) * .30
    m = np.clip((g - .42) / .2, 0, 1) * np.clip((N - hul - .19) / .10, 0, 1); return m[:, ::-1] if spejlet else m
def stempel(a, x, y, v, s, n, f, spejlet=False, k=.94):
    """saet et tryk med haandleddet i (x, y) og fingrene i retningen v (0 = op)"""
    m = tryk(n, spejlet); h, w = m.shape; M = cv2.getRotationMatrix2D((w / 2, h * .93), -v, s); M[:, 2] += (x - w / 2, y - h * .93); q = cv2.warpAffine(m, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR)[..., None] * k; return a * (1 - q) + np.float32(farve_rgb(f)) * q
@functools.lru_cache(4)
def vinger(k, slaa=0.):
    """de foerste k af 22 haandtryk. slaa = grader, vingerne er loeftet eller saenket"""
    if k and not slaa: a = vinger(k - 1).copy()                                              # det nye tryk oven paa dem, der allerede er der
    else: a = papir('#f6f2ea', 21, .014).copy()
    cx, cy = 540, 1262; L = [(q, R, s, f, v, (q > 0) * 11 + i + 1 + 6 * (R == 70)) for R, s, V, f in ((118, .60, (14, 40, 66, 92, 118, 144), '#c8101c'), (70, .42, (28, 58, 88, 118, 148), '#a50b16')) for i, v in enumerate(V) for q in (-1, 1)]
    for q, R, s, f, v, n in L[:k] if slaa else L[k - 1:k] if k else []: w_ = q * (v - 1 + slaa * v / 144); rr = R * (1.25 if v < 100 else 1.); a = stempel(a, cx + q * 46 + rr * math.sin(math.radians(w_)), cy - rr * math.cos(math.radians(w_)), w_, s * (.94 if v < 30 else 1.08 if v < 80 else .9 if v > 110 else 1.), n, f, q > 0)
    return a
def i10(t=0.):
    rd, rm, bl = '#c8101c', '#a50b16', '#16110f'; k10 = min(22, int(max(0, t - .02) / .043) + 1) if t > .02 else 0; slaa = -20 * (math.sin(math.pi * fra(t, 1.0, .34)) + math.sin(math.pi * fra(t, 1.5, .34))); a = vinger(k10) if slaa == 0 else vinger.__wrapped__(22, slaa)
    def f(c):
        lille(c, 'SIVAS', 170, bl); stor(c, 'BLOD', 470, rd, 400, n='tusch', maks=900); stor(c, 'PÅ MINE HÆNDER', 640, bl, 190, n='tusch', maks=900)
        # manden bagfra, sort
        c.save(); c.translate(540, 1744); [led(c, [(q * 34, 0), (q * 40, -190), (q * 24, -330)], 66, bl) for q in (-1, 1)]; [c.drawPath(rund(q * 44 - 46, -22, 92, 38, 16), P(bl)) for q in (-1, 1)]
        c.drawPath(sti((-84, -300), (-104, -470, -120, -560), (-112, -622, -40, -634), (40, -634), (112, -622, 120, -560), (104, -470, 84, -300)), P(bl)); [led(c, [(q * 98, -580), (q * 136, -440), (q * 126, -312)], 50, bl) for q in (-1, 1)]
        c.drawPath(sti((-58, -622), (-78, -740, 0, -752), (78, -740, 58, -622)), P(bl)); c.restore(); c.drawOval(rekt(400, 1734, 280, 34), P(bl))
        r = R_(8); [c.drawCircle(200 + r.random() * 680, 1796 + r.random() * 90, 3 + 9 * r.random() ** 2, P(rd)) for _ in range(16)]
    return korn(tegn(a.astype(np.float32), f), t, .018)
# ---------- 11. TRYLLERI: kun to hvide handsker paa sort og en roed ting ----------
@functools.lru_cache(4)
def handske(n):
    """haanden som hvid handske i fire flade toner (haard skygge), med soem og kant. BGR-fri RGBA"""
    a = cv2.imread(HAAND + n, -1).astype(np.float32) / 255; a = a[:872]; m = a[..., 3].copy(); g = a[..., :3] @ np.float32([.1, .3, .6]); g = cv2.GaussianBlur(g, (0, 0), 2.2); g = (g - .38) / .42; h, w = m.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    q = g[m > .9]; lo, hi = np.percentile(q, 5), np.percentile(q, 92); lys = cv2.GaussianBlur((g - lo) / (hi - lo), (0, 0), 6); lys = np.where(yy > 640, np.maximum(lys, .6 - .35 * np.clip((yy - 640) / 160, 0, 1)), lys); P_ = np.select([lys > .34, lys > .12], [1., .76], .55).astype(np.float32)
    if 'ryg' in n: [cv2.line(P_, (x0, 372), (x1, 610), .07, 8, cv2.LINE_AA) for x0, x1 in ((178, 196), (243, 240), (306, 284))]
    cv2.line(P_, (60, 806), (400, 806), .30, 5, cv2.LINE_AA); P_ = cv2.GaussianBlur(P_.astype(np.float32), (0, 0), 1.1); m *= (yy < 842).astype(np.float32); kant = cv2.erode(m, np.ones((5, 5))); return np.dstack([P_ * .985, P_ * .97, P_ * .94, np.clip(m, 0, 1)]).astype(np.float32)
def saethaand(a, n, x, y, v, s, spejlet=False):
    q = handske(n); q = q[:, ::-1] if spejlet else q; h, w = q.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h * .5), -v, s); M[:, 2] += (x - w / 2, y - h * .5); q = cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); return a * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:]
def i11(t=0.):
    a = farve('#050505'); rd, rm = '#e3121f', '#8f0713'; u11 = .55 * hop(fra(t, .18, .32), 1.3) + .45 * hop(fra(t, .68, .32), 1.3); d = 1 - u11; vip = 9 * sving(t, 2., .1); HO, VE = (912 - 250 * d, 850 + 330 * d + vip), (196 + 250 * d, 1600 - 300 * d - vip)
    A0, B0 = (363, 1521), (716, 963); A1, B1 = (A0[0] + VE[0] - 196, A0[1] + VE[1] - 1600), (B0[0] + HO[0] - 912, B0[1] + HO[1] - 850); M11 = skia.Matrix(); z = complex(B1[0] - A1[0], B1[1] - A1[1]) / complex(B0[0] - A0[0], B0[1] - A0[1]); M11.setAll(z.real, -z.imag, A1[0] - z.real * A0[0] + z.imag * A0[1], z.imag, z.real, A1[1] - z.imag * A0[0] - z.real * A0[1], 0, 0, 1)
    def toer(c):
        # det roede toerklaede: et baand med for- og bagside
        c.save(); c.concat(M11)
        c.drawPath(sti((330, 1476), (420, 1330, 560, 1520, 640, 1330), (700, 1190, 560, 1130, 660, 1000), (700, 950, 742, 930, 776, 926), (822, 1000), (760, 1010, 730, 1060, 760, 1140), (820, 1290, 780, 1440, 650, 1500), (520, 1560, 470, 1470, 396, 1566)), P(rd))
        c.drawPath(sti((640, 1330), (700, 1190, 560, 1130, 660, 1000), (640, 1120, 740, 1180, 716, 1320), (700, 1420, 600, 1470, 500, 1440), (570, 1440, 612, 1400, 640, 1330)), P(rm)); c.drawPath(sti((396, 1566), (440, 1500, 500, 1478, 540, 1530), (470, 1508, 430, 1530, 396, 1566)), P(rm)); c.restore()
    def f(c): lille(c, 'DANI M · ICEKIID', 236, '#ffffff', 50, n='let', sp=.34); stor(c, 'Trylleri', 520, '#ffffff', 330, n='serif', maks=900)
    a = tegn(a, f); a = tegn(a, toer); a = saethaand(a, 'haand-ryg.png', *HO, -128 + 10 * d, .92); a = saethaand(a, 'haand-flade.png', *VE, 42 - 10 * d, .92, True)
    def g(c): [c.drawPath(sti(*[(X + (S if k % 2 == 0 else S * .16) * math.sin(k * math.pi / 4), Y - (S if k % 2 == 0 else S * .16) * math.cos(k * math.pi / 4)) for k in range(8)]), P('#ffffff')) for X, Y, S in ((470, 1110, 40 * abs(sving(t, 2., .1)) * u11), (884, 1290, 30 * abs(sving(t, 2., .32)) * u11), (560, 930, 26 * abs(sving(t, 2., .22)) * u11))]
    return korn(tegn(a, g), t, .014)
# ---------- 12. FALDER FRA MAANEN: hele turen paa ét billede ----------
def i12(t=0.):
    ram = 1.50; fald = lambda q: (850 - 340 * blid(min(1., q / ram * 1.32)), 430 + 1190 * (q / ram) ** 1.5) if q < ram else (510 + 60 * (q - ram), 1620 - 3500 * (q - ram) + 1500 * (q - ram) ** 2); mx, my = fald(t); rot = 28 + 300 * (t / ram - .76); dyk = max(0., 1 - abs(t - ram) / .13)
    a = farve('#0b0f2a'); B = [(0, '#0b0f2a'), (760, '#141c4a'), (1010, '#20317a'), (1200, '#2f56b0'), (1370, '#4f8fd8'), (1520, '#8cc4ea'), (1650, '#ffd9a0')]; hv, gu, rd = '#ffffff', '#ffe08a', '#ff4b3a'
    def f(c):
        [c.drawRect(rekt(0, y, W, H - y), P(q)) for y, q in B]; r = R_(12); [c.drawCircle(r.random() * W, r.random() * 960, 1.5 + 3 * r.random() ** 3, P(hv, .5 + .5 * r.random())) for _ in range(110)]; c.drawRect(rekt(44, 96, 620, 660), P('#0b0f2a'))      # ingen stjerner bag titlen: de ligner accenter
        c.drawCircle(930, 190, 250, P(gu)); [c.drawCircle(x, y, q, P('#eec56a')) for x, y, q in ((850, 130, 46), (980, 270, 62), (1020, 90, 32), (812, 300, 28), (744, 196, 18))]
        lille(c, 'GILLI · D1MA', 150, hv, 56, 60, 'v'); [tekst(c, s, 60, y, 'smal', st, P(hv), just='v') for s, y, st in (('FALDER', 352, 236), ('FRA', 552, 236), ('MÅNEN', 752, 236))]
        # skalaen
        c.drawRect(rekt(96, 860, 6, 880), P(hv, .85))
        for y, s in ((900, '384.400 km'), (1098, '408 km'), (1286, '80 km'), (1452, '10 km'), (1600, '30 m'), (1738, '0')): c.drawRect(rekt(80, y - 3, 38, 6), P(hv)); tekst(c, s, 136, y + 17, 'halvsmal', 50, P(hv if y < 1590 else '#16224e'), just='v', sp=.02)
        # rumstationen
        c.save(); c.translate(842, 1098); c.rotate(-10); c.drawRect(rekt(-150, -5, 300, 10), P('#dfe6f5')); [c.drawRect(rekt(q, -64, 44, 56), P('#f2b63c')) or c.drawRect(rekt(q, 8, 44, 56), P('#f2b63c')) for q in (-150, -98, 54, 106)]; c.drawPath(rund(-38, -22, 76, 44, 18), P(hv)); c.drawCircle(0, 0, 9, P('#20317a')); c.restore()
        # stjerneskuddet
        c.drawPath(sti((560, 1330), (760, 1236), (566, 1318)), P(hv, .9)); c.drawPath(sti((770, 1212), (560, 1336), (778, 1250)), P(hv, .85)); c.drawCircle(776, 1230, 19, P(hv))
        # flyet med SAS paa halen
        c.save(); c.translate(800, 1470); c.rotate(-6); c.drawPath(sti((-190, 10), (-196, -10, -170, -26, -140, -26), (120, -26), (170, -96), (206, -96), (190, -20), (196, 0, 180, 14, 150, 16), (-150, 24, -184, 22, -190, 10)), P(hv)); c.drawPath(sti((-30, 6), (60, 6), (116, 78), (84, 78)), P('#c6d3ea')); [c.drawCircle(q, -8, 5, P('#20317a')) for q in range(-130, 110, 22)]; maerker.logo(c, 'sas', -60, -3, 0.1, skygge=None) if False else None; c.drawPath(sti((124, -26), (170, -96), (206, -96), (190, -22)), P('#0a1ea0')); c.save(); c.translate(172, -56); c.rotate(-0); maerker.logo(c, 'sas', 0, 0, 46, farve='#ffffff', skygge=None); c.restore(); c.restore()
        # fuglene, byen og trampolinen
        [c.drawPath(sti((x - 24, y - 12), (x - 10, y - 18, x, y), (x + 10, y - 18, x + 24, y - 12), luk=False), P('#16224e', streg=7)) for x, y in ((700, 1588), (766, 1566), (640, 1556))]
        by = '#16224e'; [c.drawRect(rekt(x, y, b, H - y), P(by)) for x, y, b in ((0, 1800, 1080), (0, 1770, 60), (760, 1716, 150), (910, 1660, 110), (1020, 1740, 80))]; [c.drawRect(rekt(X, Y, 16, 22), P(gu)) for X in range(782, 1000, 38) for Y in range(1742 if X < 900 else 1690, 1880, 46) if r.random() > .4]
        c.drawPath(sti((330, 1800), (360, 1742), luk=False), P(rd, streg=9)); c.drawPath(sti((690, 1800), (660, 1742), luk=False), P(rd, streg=9)); c.drawPath(sti((330, 1738), (510, 1776 + 120 * dyk, 690, 1738), luk=False), P(rd, streg=14))
        # manden, der falder: stiplet bane og silhuet
        t > .1 and stiplet(c, sti(*[fald(q * min(t, ram) / 40) for q in range(38)], luk=False), gu, 8, (2, 24), .95)
        c.drawPath(sti((58, my - 22), (92, my), (58, my + 22)), P(rd)) if my > 860 else None; c.save(); c.translate(mx, my); c.rotate(rot); vf = 13 * math.sin(t * 21); m = '#ffffff'; c.drawPath(sti((-46, -80), (-10, -100, 46, -80), (56, 0, 36, 70), (-30, 70), (-56, 0, -46, -80)), P(rd)); c.drawCircle(4, -134, 38, P('#c98a5e')); c.drawPath(sti((-36, -138), (-34, -184, 8, -182), (48, -180, 44, -136)), P('#151515')); 
        for led_, b, f_, ende, v_, akse in ((((-36, -66), (-110, -112), (-140, -190)), 32, rd, (-142, -200), vf, (-36, -66)), (((42, -66), (110, -120), (170, -150)), 32, rd, (182, -156), -vf, (42, -66)), (((-16, 66), (-70, 140), (-44, 220)), 38, '#101630', None, -vf, (-16, 66)), (((24, 66), (70, 142), (134, 180)), 38, '#101630', None, vf, (24, 66))):
            c.save(); om(c, *akse, v_); led(c, list(led_), b, f_); c.drawCircle(*ende, 17, P('#c98a5e')) if ende else c.drawPath(rund(led_[2][0] - 32 + (18 if led_[2][0] > 0 else 0), led_[2][1] - 10, 70, 32, 14), P(m)); c.restore()
        c.restore()
    return korn(tegn(a, f), t, .014)
STILLE = {n: 1.95 for n in range(1, 13)} | {9: .98, 12: 1.14}                                                # hvilket tidspunkt billedet paa arket er fra
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for n in sys.argv[2:]: gem(globals()['i' + n](STILLE.get(int(n), .12)), sys.argv[1] + '/i%02d.png' % int(n))

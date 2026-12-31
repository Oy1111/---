"""Stederne paa Strøget og i havnen (dag). Hver funktion tegner i verdens-koordinater, t = tid i filmen"""
from verden import *
from verden import _tyk as tyk_
import seddel, faelles
GY = 1500
def lygte(T, x, h=128, hoej=880):
    T.klip(lem((x, GY + 60), (x, GY - hoej), 13, 9), KUL, h, 5); T.klip(kasse(x - 34, GY + 30, 68, 40, 3), KUL, h + 4, 5); T.klip(sti((x - 40, GY - hoej - 86), (x + 40, GY - hoej - 86), (x + 28, GY - hoej), (x - 28, GY - hoej)), CREME, h + 3, 5); T.klip(sti((x - 52, GY - hoej - 84), (x, GY - hoej - 130), (x + 52, GY - hoej - 84)), KUL, h + 6, 5)
def facade(T, x, w, top, f, h, vin=3, seed=1, et=3):
    T.klip(sti((x, GY + 6), (x, top), (x + w, top), (x + w, GY + 6)), f, h, 8); T.klip(kasse(x - 18, top - 30, w + 36, 44, 3), ton(f, 1.08), h + 14, 7); T.klip(kasse(x - 8, top + 30, w + 16, 14, 2), ton(f, .92), h + 6, 4)
    dy = (980 - top - 90) / et
    for a in range(vin):
        for b in range(et):
            b_ = w / vin; X, Y = x + b_ * (a + .5), top + 78 + b * dy; ww, hh = b_ * .46, dy * .72; q = sti((X - ww / 2, Y + hh), (X - ww / 2, Y + hh * .16), (X - ww * .3, Y), (X + ww * .3, Y), (X + ww / 2, Y + hh * .16), (X + ww / 2, Y + hh)); T.klip(q, ton(f, .62), h - 26, 0); T.klip(sti((X - ww * .5, Y + hh), (X - ww * .5, Y + hh * .5), (X - ww * .1, Y + hh * .3), (X + ww * .2, Y + hh)), ton(f, .72), h - 24, 0)
            T.klip(kasse(X - 4, Y, 8, hh, 1), ton(f, 1.1), h - 8, 3); T.klip(kasse(X - ww / 2, Y + hh * .42, ww, 8, 1), ton(f, 1.1), h - 8, 3); T.klip(kasse(X - ww * .62, Y + hh, ww * 1.24, 18, 2), ton(f, 1.08), h + 12, 5)
# ---------------------------------------------------------------- 1: butikken paa Strøget
def aeske(T, x, y, k, sving=0.):
    """orange skoaeske med laag, skomaerkat og et par sko, der stikker op"""
    if k <= 0: return
    b, hh = 330, 122; T.save(); T.flyt(x, y); T.drej(sving); T.stor(1 + .10 * (1 - kl(k * 6)))
    T.klip(kasse(-b / 2, -hh, b, hh, 4), OR, 168, 7); T.klip(kasse(-b / 2 - 10, -hh - 12, b + 20, 44, 4), OR2, 180, 7); T.logo('nike', 0, -40, 150, CREME); T.restore()
def butik(T, t):
    facade(T, -1130, 470, 420, LYS, 78, 3, 2); facade(T, 650, 560, 520, MIDT, 78, 3, 5)
    facade(T, -600, 1200, 330, CREME2, 96, 4, 3)
    T.klip(kasse(-570, 985, 1140, 120, 3), KUL, 122, 8); T.logo('louis-vuitton-ord', 0, 1046, 760, CREME)
    for x in (-545, 185): T.klip(kasse(x, 1140, 360, 330, 3), (58, 54, 50), 70, 0); T.klip(kasse(x + 20, 1400, 320, 70, 3), CREME, 82, 5)
    for x, s in ((-470, 1.), (-330, .8), (285, .85), (440, 1.05)): T.klip(sti((x - 60 * s, 1404), (x - 52 * s, 1404 - 104 * s), (x + 52 * s, 1404 - 104 * s), (x + 60 * s, 1404)), LYS, 92, 5); T.streg(sti((x - 28 * s, 1404 - 100 * s), (x - 20 * s, 1404 - 158 * s), (x + 20 * s, 1404 - 158 * s), (x + 28 * s, 1404 - 100 * s), luk=False), KUL, 7)
    for i in range(9): x = -570 + i * 380 / 3; T.klip(sti((x, 1096), (x + 380 / 3 + 1, 1096), (x + 380 / 3 - 6 + 18, 1186), (x + 8, 1186)), CREME if i % 2 else KUL, 146, 6) if not 3 <= i <= 5 else None
    T.klip(kasse(-150, 1130, 300, 376, 2), (44, 41, 38), 66, 0); T.klip(sti((-150, 1506), (-150, 1130), (-96, 1150), (-96, 1506)), CREME2, 104, 5); T.klip(sti((150, 1506), (150, 1130), (96, 1150), (96, 1506)), CREME2, 104, 5)
    lygte(T, -690, 134); lygte(T, 760, 134)
    u = toer(t); s0 = 2.6 * math.sin(4.7 * u) * d_(t, 2.3, 2.6); s1 = 5 * math.exp(-4 * max(0, t - 2.81)) * math.sin(22 * (t - 2.81)) if t > 2.81 else 0
    pr = puls(t); figur(T, 0, 1602, 78, 'kasket', (((-.10, 1.0), (.10, 1.95)), ((.10, 1.0), (-.10, 1.95))) if t > 1.9 else (((-.10, 1.0), (.10, 1.95)), ((.5 + .1 * math.sin(9 * u), .5), (.75 + .3 * math.sin(9 * u), -.7))), ben=.12, jakke=MOERK, buks=KUL, h=150, hop=9 * pr, hovedet=(-7 if t > 2.4 else 3) + s0)
    for i, a in enumerate((2.22, 2.44, 2.81)):
        k = t - a + .07; fald = (1 - kl(k / .10)) ** 1.6 * 620; top = 1398 - 134 * i
        if k > 0 and t < 3.75: aeske(T, (s0 + s1) * 5 * i, top - fald, k, (s0 + s1) * (.5 + .4 * i))
    gaaende(T, t, -900 + 660 * (t + .2), 1668, 66, 1, 1., 'dreads', LYS, CREME, 176) if t > -.2 else None; gaaende(T, t, 1000 - 560 * t, 1700, 72, -1, 1.1, 'haette', MIDT, KUL, 182, 1.) if t > -.4 else None
    T.ord('STRØGET', 0, 520, 300, t, .50, KUL if 0 else (40, 37, 35), 200, 900, 'fald', til=2.12)
    T.ord('3 PAR', 0, 520, 330, t, 2.44, (40, 37, 35), 212, 860, 'fald', tid=[2.44, 2.44, 2.81, 2.84, 2.87])
# ---------------------------------------------------------------- 2: brevet
def brev(T, t, x):
    T.save(); T.flyt(x, 0); u = toer(t); op = fj(t - 4.72, 1.6, 5.5) if t > 4.72 else 0; ry = 1.2 * math.sin(2.2 * u)
    T.drej(ry, 0, 1500); T.klip(sti((-450, 960), (0, 700), (450, 960)), CREME2, 92, 7)
    T.save(); T.maske(kasse(-700, -900, 1400, 2230)); T.flyt(0, 760 * (1 - op)); T.klip(kasse(-375, 640, 750, 800, 4), (243, 239, 231), 120, 6); T.logo('skat', -250, 738, 130)
    T.streg(sti((-320, 830), (320, 830), luk=False), KUL, 5); r = np.random.default_rng(5)
    T.tekst('ANSØGNING OM FRADRAG', -320, 890, 44, KUL, 'barlow-condensed-800', 'v')
    for i, (a, b) in enumerate((('Sko, 3 par', 'arbejdstøj?'), ('Taske', 'kørsel?'), ('Solbriller', 'udsigt?'))): y = 950 + 58 * i; T.tekst(a, -320, y, 38, KUL, 'courier-prime-700', 'v'); T.tekst(b, 320, y, 38, MOERK, 'courier-prime-700', 'h'); T.streg(sti((-320, y + 14), (320, y + 14), luk=False), MIDT, 2); kk = kl((t - (5.44, 5.666, 5.888)[i]) / .12); kk > 0 and T.streg(sti((-330, y - 8), (-330 + 660 * kk, y - 16 + 6 * (i % 2)), luk=False), OR, 9)
    k = kl((t - 6.24) / .10)
    if k > 0: z = 1 + 1.1 * (1 - ud(k)); T.save(); T.flyt(20, 1030); T.drej(-13 + 10 * (1 - k)); T.stor(z); q = kasse(-300, -92, 600, 184, 8, 4); T.klip(q, OR, int(mix(245, 150, k)), 7); T.streg(kasse(-276, -70, 552, 140, 3), CREME, 8); T.ordtryk('AFVIST', 0, 50, 140, CREME); T.restore()
    T.restore()
    T.klip(sti((-450, 960), (0, 1270), (450, 960), (450, 1470), (-450, 1470)), CREME, 150, 8); T.klip(sti((-450, 1470), (-60, 1200), (60, 1200), (450, 1470)), ton(CREME, .96), 158, 6)
    if k > 0 and t < 6.7: T.tekst('', 0, 0, 10, KUL)
    T.restore(); T.ord('SKAT', x, 560, 360, t, 5.38, (40, 37, 35), 196, 780, 'klap')
def ordtryk(s, o, x, y, st, f):
    B = [bogstav(c, 400)[1] / 400 for c in o]; X = x - sum(B) * st / 2
    for c, b in zip(o, B): q, _ = bogstav(c, round(st, 1)); s.save(); s.flyt(X + b * st / 2, y); s.tryk(q, f); s.restore(); X += b * st
Teg.ordtryk = ordtryk
# ---------------------------------------------------------------- 3: larmen
def boble(T, x, y, s, o, f=CREME, h=170, pil=1, rot=0.):
    T.save(); T.flyt(x, y); T.drej(rot); T.stor(s); T.klip(sti((-150, -80), (-90, -104), (100, -100), (152, -60), (148, 40), (96, 74), (pil * 40 + 30, 78), (pil * 96, 142), (pil * 40 - 34, 80), (-100, 74), (-154, 34)), f, h, 6); T.ordtryk(o, 0, 28, 104 if len(o) < 4 else 78, (40, 37, 35)); T.restore()
def snakker(T, x, y, s, vend, mund, f, h=120, rot=0., hat=0):
    """hoved i profil, underkaeben klapper i"""
    T.save(); T.flyt(x, y); T.drej(rot); T.stor(s * vend, s); T.klip(sti((-190, 420), (-150, 200), (60, 200), (150, 420)), ton(f, .72), h - 8, 8)
    T.save(); T.drej(17 * mund, -40, 60); T.klip(sti((-110, 40), (110, 54), (134, 84), (96, 150), (-20, 190), (-120, 120)), ton(f, .93), h, 7); T.restore(); T.klip(sti((-60, 46), (112, 50), (100, 50 + 60 * mund), (-40, 60 + 20 * mund)), (30, 27, 25), h - 4, 0) if mund > .1 else None
    T.klip(sti((-160, -150), (-60, -216), (70, -200), (120, -120), (122, -60), (186, 10), (130, 30), (134, 50), (-70, 54), (-120, 120), (-176, 20)), f, h + 4, 8); T.klip(rund(58, -62, 22, 26, 8), CREME, h + 6, 0); T.klip(rund(68, -58, 10, 12, 6), SORT, h + 7, 0); T.klip(rund(-70, -20, 30, 42, 8), ton(f, .86), h + 9, 4)
    if hat: T.klip(sti((-176, -110), (-170, -210), (-60, -276), (80, -250), (130, -140)), KUL, h + 14, 7); T.klip(sti((60, -160), (226, -124), (220, -104), (60, -128)), KUL, h + 18, 5)
    else: T.klip(sti((-190, 0), (-200, -170), (-80, -260), (70, -240), (126, -150), (40, -160), (-80, -120), (-110, -20)), KUL, h + 12, 7)
    T.restore()
def larm(T, t, x):
    s = 9.10; k = ind(d_(t, s, s + .20)) * .25 + d_(t, s + .1, s + .75); sk = 1050 * k; g = 40 * d_(t, s + .06, s + .5); ned = 2400 * ind(d_(t, 9.42, 10.2)); u = toer(t); m = lambda i: abs(math.sin(math.pi * (t - .111) / B1 * (1 if i % 2 else 2) + i)) ** .7 * d_(t, 7.2, 7.4)
    if t > 10.75: return
    P = [(-330, 1190, 1.12, 1, LYS, 1), (330, 1230, 1.08, -1, MIDT, 0), (-130, 860, .80, 1, MOERK, 0), (270, 830, .78, -1, CREME2, 1)]
    for i in (3, 2, 1, 0): a, b, ss, v, f, h = P[i]; T.save(); T.flyt(x + a + sk * (1 + .12 * i), b + 40 * k * i + ned); T.drej(g * (1 + .25 * i), 0, 200); snakker(T, 0, 0, ss, v, m(i), f, 110 + 12 * (3 - i), 3 * math.sin(6 * u + i), h); T.restore()
    for i, (a, b, ss, o, t0, pil) in enumerate(((-90, 960, 1.0, 'BLA', 7.55, -1), (110, 1080, .92, 'BLA', 7.95, 1), (120, 690, .9, 'PSST', 8.09, -1), (-280, 720, .86, 'BLA', 8.5, 1), (340, 640, .8, 'BLA BLA', 8.97, 1))):
        q = t - t0
        if q > 0: z = fj(q, 2.2, 9); T.save(); T.flyt(x + a + sk * (1.15 + .1 * i), b - 60 * k + ned); boble(T, 0, 0, ss * z, o, CREME, 176 + 4 * i, pil, 4 * math.sin(7 * u + 2 * i) + g * .8); T.restore()
    hx = mix(-1500, -620, ud(d_(t, 8.7, 9.08))) + 860 * k - 1900 * blod(d_(t, 10.05, 10.6))
    if t > 8.7: haand(T, x + hx, 1120 + 10 * math.sin(9 * toer(t)), 190, 0, HUD, OR, 214, 12)
    T.ord('LARM', x, 500, 360, t, 9.52, (40, 37, 35), 190, 800, 'fald', til=10.12)
# ---------------------------------------------------------------- 4: byen og solen
def spir(T, x, k, f, h):
    """de tårne, alle kender: 0 raadhus, 1 snoet spir, 2 rundt taarn, 3 kuppel, 4 kran"""
    G = GY + 20
    if k == 0: T.klip(kasse(x - 62, G - 720, 124, 720, 3), f, h, 8); T.klip(kasse(x - 76, G - 740, 152, 34, 2), ton(f, 1.08), h + 8, 6); T.klip(sti((x - 52, G - 738), (x - 30, G - 830), (x - 10, G - 940), (x, G - 1010), (x + 10, G - 940), (x + 30, G - 830), (x + 52, G - 738)), ton(f, .8), h + 5, 7); T.klip(rund(x, G - 640, 40, 40, 14), CREME, h + 10, 3); T.streg(sti((x, G - 640), (x, G - 668), luk=False), SORT, 6); T.streg(sti((x, G - 640), (x + 18, G - 630), luk=False), SORT, 6); [T.klip(kasse(x - 40 + 32 * a, G - 540 + 90 * b, 16, 46, 1), ton(f, .42), h - 14, 0) for a in range(3) for b in range(5)]
    if k == 1:
        T.klip(kasse(x - 74, G - 520, 148, 520, 3), f, h, 8); T.klip(kasse(x - 54, G - 640, 108, 126, 2), ton(f, .92), h + 3, 7)
        for i in range(8): w, y = 58 - 6.6 * i, G - 640 - 46 * i; T.klip(sti((x - w - 8, y + 4), (x + w, y - 20), (x + w + 8, y - 34), (x + w - 8, y - 52), (x - w + 4, y - 30)), ton(f, .74 if i % 2 else 1.06), h + 6 + i, 5)
        T.klip(rund(x, G - 1030, 15, 15, 9), CREME, h + 16, 4); T.klip(rund(x, G - 560, 28, 28, 12), CREME, h + 10, 3)
    if k == 2: T.klip(kasse(x - 105, G - 560, 210, 560, 3), f, h, 8); [T.klip(sti((x - 80 + 64 * a - 13, G - 480 + 130 * b + 12 * a), (x - 80 + 64 * a, G - 500 + 130 * b + 12 * a), (x - 80 + 64 * a + 13, G - 480 + 130 * b + 12 * a), (x - 80 + 64 * a + 13, G - 420 + 130 * b + 12 * a), (x - 80 + 64 * a - 13, G - 420 + 130 * b + 12 * a)), ton(f, .4), h - 14, 0) for a in range(3) for b in range(4)]; T.klip(kasse(x - 118, G - 586, 236, 30, 2), ton(f, 1.08), h + 8, 6); T.klip(kasse(x - 40, G - 680, 80, 96, 2), ton(f, .9), h + 3, 6); T.klip(rund(x, G - 680, 44, 40, 14), ton(f, .7), h + 6, 5)
    if k == 3: T.klip(kasse(x - 170, G - 380, 340, 380, 3), f, h, 8); T.klip(kasse(x - 130, G - 470, 260, 96, 2), ton(f, .94), h + 4, 6); T.klip(sti((x - 140, G - 466), (x - 132, G - 580), (x - 84, G - 676), (x, G - 712), (x + 84, G - 676), (x + 132, G - 580), (x + 140, G - 466)), ton(f, .72), h + 7, 8); [T.streg(sti((x + 34 * a, G - 470), (x + 24 * a, G - 690), luk=False), ton(f, .5), 5) for a in (-3, -2, -1, 0, 1, 2, 3)]; T.klip(kasse(x - 22, G - 790, 44, 84, 2), ton(f, 1.05), h + 10, 5); T.klip(sti((x - 26, G - 788), (x, G - 860), (x + 26, G - 788)), ton(f, .7), h + 12, 5); [T.klip(kasse(x - 140 + 52 * a, G - 330, 22, 200, 1), ton(f, .45), h - 12, 0) for a in range(6)]
    if k == 4: T.klip(lem((x, G), (x, G - 760), 14, 12), f, h, 5); T.klip(lem((x - 90, G - 730), (x + 330, G - 770), 12, 8), f, h + 4, 5); T.klip(kasse(x - 110, G - 734, 60, 70, 2), ton(f, .7), h + 6, 6); T.klip(kasse(x - 26, G - 760, 52, 60, 2), ton(f, 1.1), h + 8, 5); T.streg(sti((x + 230, G - 758), (x + 230, G - 560), luk=False), KUL, 4)
def solen(T, x, y, r, t, k=1., h=26, slag=0.):
    for i in range(18):
        a = i * math.pi / 9 + .10 * toer(t); l = r * (1.32 + .16 * (i % 2) + .55 * slag) * k; b = .075
        T.klip(sti((x + r * 1.10 * math.cos(a - b), y + r * 1.10 * math.sin(a - b)), (x + l * 1.16 * math.cos(a), y + l * 1.16 * math.sin(a)), (x + r * 1.10 * math.cos(a + b), y + r * 1.10 * math.sin(a + b))), OR3 if i % 2 else OR, h - 4, 6)
    T.klip(rund(x, y, r, r, 22, sk=.006), OR, h + 12, 9)
def by(T, t, x):
    op = ud(d_(t, 11.0, 12.2)); sl = max(math.exp(-5 * (t - a)) if t >= a else 0 for a in (13.02, 14.0)); T.save(); T.maske(kasse(x - 1200, -600, 2400, 2104)); solen(T, x - 20, 1420 - 640 * op, 235 + 30 * sl, t, ud(d_(t, 11.6, 12.4)), 26, sl); T.restore()
    for i, (a, k, f, t0) in enumerate(((-430, 4, MIDT, 10.75), (-250, 0, LYS, 10.95), (430, 3, LYS, 11.10), (60, 2, MIDT, 11.28), (240, 1, CREME2, 11.42), (-430, 3, MIDT, 11.6))): T.save(); T.rejs(x + a, GY + 20, kl(fj(t - t0 + .1, 1.7, 6), 0, 1.10), .0); spir(T, x + a, k, f, 60 + 10 * i); T.restore()
    r = np.random.default_rng(4)
    for i in range(7): X = x - 620 + 178 * i; hh = (250, 190, 290, 220, 260, 180, 240)[i]; T.save(); T.rejs(X, GY + 20, kl(fj(t - 11.2 - .07 * i, 1.8, 7), 0, 1.1)); F = (MOERK, KUL, MIDT)[i % 3]; T.klip(sti((X, GY + 20), (X, GY - hh), (X + 82, GY - hh - 90), (X + 164, GY - hh), (X + 164, GY + 20)), F, 128, 7); [T.klip(kasse(X + 24 + 44 * a, GY - hh + 30 + 74 * b, 26, 42, 1), ton(F, 1.9) if (a + b + i) % 3 else CREME, 118, 0) for a in range(3) for b in range(int(hh // 86))]; T.restore()
    maager(T, t - 11.6, x - 900, 620, 4, 400) if t > 11.2 else None; bus(T, x - 1150 + 1150 * (t - 11.9), 1790, t) if 11.5 < t < 14.4 else None
    T.ord('KØBENHAVN', x, 400, 300, t, 11.67, (40, 37, 35), 200, 930, 'klap')
# ---------------------------------------------------------------- 5: varmen
def termometer(T, t, x):
    top = 560; n = kl(d_(t, 14.7, 16.56) * .92 + .08); n = math.floor(n * 12) / 12 + .02 * puls(t); bang = t - 16.56; ry = 1.4 * math.sin(26 * t) * d_(t, 15.6, 16.5) * (t < 16.6)
    T.save(); T.drej(ry, x, 1500); T.klip(sti((x - 112, 1380), (x - 104, top + 60), (x - 50, top), (x + 50, top), (x + 104, top + 60), (x + 112, 1380), (x + 160, 1470), (x + 96, 1580), (x - 96, 1580), (x - 160, 1470)), CREME, 120, 9); T.klip(sti((x - 36, 1400), (x - 36, top + 70), (x, top + 46), (x + 36, top + 70), (x + 36, 1400)), ton(CREME, .66), 104, 0); T.klip(rund(x, 1470, 92, 90, 16), OR, 132, 7); y = mix(1400, top + 66, n); T.klip(sti((x - 30, 1440), (x - 30, y), (x + 30, y - 6), (x + 30, 1440)), OR, 116, 3)
    for i in range(9): yy = 1360 - i * 88; T.tryk(kasse(x + 44, yy, 40 if i % 2 == 0 else 24, 7), KUL)
    for i in range(5): T.tekst(str(10 * i), x - 66, 1376 - i * 176, 44, KUL, 'anton')
    T.restore()
    if bang > 0:
        for i in range(16): r = np.random.default_rng(i); a = -math.pi / 2 + r.uniform(-1.1, 1.1); v = r.uniform(700, 1500); X = x + v * bang * math.cos(a); Y = top + 40 + v * bang * math.sin(a) + 1500 * bang * bang; T.save(); T.flyt(X, Y); T.drej(r.uniform(-500, 500) * bang); T.klip(rund(0, 0, r.uniform(18, 44), r.uniform(14, 34), 7, seed=i), OR if i % 3 else OR3, 220, 5); T.restore()
def isen(T, t, x):
    s = kl((t - 15.2) / 2.4); y0 = 830; T.save(); T.drej(7 + 1.2 * math.sin(3 * toer(t)), x, 1500); T.klip(kasse(x - 34, 1220, 68, 300, 3), (212, 190, 156), 108, 6)
    b = 160 - 14 * s; bund = [(x + b, 1240)] + [(x + b - (2 * b) * i / 8, 1240 + (26 + 60 * s * (1 + math.sin(i * 2.2)) if i % 2 else -10)) for i in range(1, 8)] + [(x - b, 1240)]; T.klip(sti((x - b, y0 + 90 + 40 * s), (x - b + 40, y0 + 24 + 50 * s), (x - 40, y0 + 50 * s), (x + 50, y0 + 6 + 40 * s), (x + b - 34, y0 + 36 + 50 * s), (x + b, y0 + 100 + 44 * s), *bund), OR, 134, 10); [T.klip(kasse(x + a, y0 + 130 + 40 * s, 34, 270 - 30 * s, 4), OR2, 126, 0) for a in (-88, -17, 54)]; T.restore()
    for i in range(3): q = (t * 1.25 + i / 3) % 1; T.klip(rund(x - 90 + 86 * i, 1290 + 330 * q * q, 13, 20, 8), OR, 140, 4) if t > 15.0 and q < .95 else None
    T.klip(rund(x - 10, 1640, 60 + 190 * s, 14 + 22 * s, 14), OR, 90, 4) if s > .05 else None
def varme(T, t, x):
    termometer(T, t, x - 210); isen(T, t, x + 230); [(T.save(), T.flyt(x + (30, 330, 140)[i], (640, 600, 760)[i]), boble(T, 0, 0, .62 * fj(t - a, 2.2, 9), 'HA', CREME, 186 + 4 * i, (-1, 1, 1)[i], 5 * math.sin(9 * toer(t) + i)), T.restore()) for i, a in enumerate((14.72, 15.04, 15.36)) if a < t < 16.5]; T.ord('VARMT', x, 440, 330, t, 16.56, (40, 37, 35), 200, 820, 'fald')
# ---------------------------------------------------------------- 6: havnebadet
def boelger(T, t, x0, x1, y, f, h, amp=22, fart=1., seed=0):
    p = [(x0, y + 700)]; n = int((x1 - x0) // 46); u = toer(t)
    for i in range(n + 1): p.append((x0 + 46 * i, y + amp * (1 if i % 2 else -1) * (.7 + .3 * math.sin(i * 1.7 + seed)) + 8 * math.sin(2.2 * u * fart + i * .5 + seed)))
    T.save(); T.flyt(18 * math.sin(1.6 * u * fart + seed), 0); T.klip(sti(*p, (x1, y + 700)), f, h, 8); T.restore()
def springer(T, x, y, s, rot, f, form=0, h=170):
    T.save(); T.flyt(x, y); T.drej(rot); T.stor(s); K = lambda p, c, d=0: tyk_(T, p, c, h + d, .05)
    if form == 0: K(lem((0, -.2), (.05, -2.6), .20, .13), HUD, 2); K(lem((.1, -.2), (.2, -2.6), .20, .13), HUD2, 0); K(sti((-.4, -.6), (.42, -.6), (.36, .2), (-.34, .2)), OR, 6); K(lem((0, .1), (0, 1.4), .42, .50), HUD, 4); K(lem((-.4, 1.4), (-.1, 2.9), .17, .12), HUD, 6); K(lem((.4, 1.4), (.1, 2.9), .17, .12), HUD, 6); K(rund(0, 1.95, .38, .44, 10), f, 8)
    else: K(rund(0, 0, .85, .8, 12), HUD, 2); K(rund(.62, -.72, .40, .42, 10), f, 8); K(lem((-.2, .5), (.8, .35), .25, .20), HUD2, 6); K(lem((.75, .4), (.1, .95), .2, .15), HUD, 8); K(sti((-.8, -.1), (-.1, .1), (-.2, .8), (-.75, .55)), OR, 7)
    T.restore()
def sproejt(T, x, y, q, s=1., f=CREME):
    if not 0 <= q <= .75: return
    k = ud(q / .30) * (1 - ind(d_(q, .30, .75)))
    for i in range(9): a = -math.pi / 2 + (i - 4) * .27; l = (330 - 34 * abs(i - 4)) * s * k; w = 26 * s; bx = x + (i - 4) * 30 * s; T.klip(sti((bx - w, y + 30), (bx + l * .55 * math.cos(a) - w * .5, y + l * .7 * math.sin(a)), (bx + l * math.cos(a), y + l * math.sin(a)), (bx + l * .55 * math.cos(a) + w * .5, y + l * .7 * math.sin(a)), (bx + w, y + 30)), f if i % 2 else LYS, 182 - abs(i - 4) * 3, 6)
def havnebad(T, t, x):
    solen(T, x + 290, 640, 150, t, 1., 24, .3 * puls(t)); T.klip(kasse(x - 480, 640, 40, 900, 3), CREME2, 92, 7); T.klip(kasse(x - 260, 640, 40, 900, 3), CREME2, 92, 7)
    for i, y in enumerate((700, 960, 1220)): T.klip(kasse(x - 520, y, 330 + 70 * (2 - i) * 0 + 60, 34, 3), CREME, 116 + 4 * i, 8); [T.klip(kasse(x - 510 + 62 * a, y - 92, 10, 94, 1), LYS, 104, 3) for a in range(5)]; T.klip(kasse(x - 516, y - 96, 270, 12, 1), LYS, 106, 4)
    for i in range(10): T.klip(kasse(x - 440 + 180 * ((i % 2)) * 0 + 0, 1440 - 74 * i, 182, 13, 1), LYS, 96, 3)
    boelger(T, t, x - 720, x + 760, 1400, LYS, 100, 20, 1., 1)
    H_ = [(17.95, 940, -140, 0), (18.62, 680, -110, 1), (19.30, 1200, -140, 0), (20.12, 680, -90, 1)]; F = (KUL, (90, 70, 60), CREME2, KUL)
    for i, (t1, y0, x0, form) in enumerate(H_):
        q = t - (t1 - .62); X1 = x + (60, 250, -10, 180)[i]
        if q < -.05 and t > 16.9: figur(T, x - 330 + 40 * i, (960, 700, 1220, 700)[i] + 2, 27, 'kasket' if i % 2 else 'haette', None, .1, (KUL, MIDT, MOERK, KUL)[i], KUL, 124 + i, hop=5 * puls(t))
        elif 0 <= q < .62 or -.05 <= q < 0: k = kl(q / .62); springer(T, mix(x + x0, X1, k), mix(y0, 1430, k * k) - 230 * math.sin(math.pi * k) * (1 - .3 * k), 52, (170 * k - 10) if form == 0 else 560 * k, F[i], form)
    boelger(T, t, x - 720, x + 760, 1490, MIDT, 150, 22, 1.3, 2)
    for i, (t1, *_z) in enumerate(H_): sproejt(T, x + (60, 250, -10, 180)[i], 1500, t - t1, 1.0 + .5 * (i == 3), CREME)
    for i, (t1, *_z) in enumerate(H_):
        if t > t1 + .7: X = x + (60, 250, -10, 180)[i] + 14 * math.sin(3 * t + i); T.klip(rund(X, 1522, 34, 40, 10), F[i], 176, 5); T.klip(rund(X + 4, 1534, 24, 22, 8), HUD, 178, 0)
    q = 15 * math.sin(2 * toer(t)); T.save(); T.flyt(x + 400, 1560 + .4 * q); T.drej(-10 + .4 * q); p = rund(0, 0, 96, 52, 18); p.addPath(rund(0, -4, 48, 22, 14)); p.setFillType(skia.PathFillType.kEvenOdd); T.klip(p, OR, 184, 9); T.restore()
    boelger(T, t, x - 720, x + 760, 1590, MOERK, 200, 24, 1.7, 3); [T.klip(sti((x + a, 1486), (x + b, 1486), (x + b, 2300), (x + a, 2300)), LYS, 214, 10) for a, b in ((-800, -690), (720, 830))]
    T.ord('35 GRADER', x, 400, 260, t, 18.62, (40, 37, 35), 200, 900, 'fald', tid=[18.62, 18.64, 18.66] + [19.3 + .02 * i for i in range(6)])

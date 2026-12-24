"""7 MUREN (efter Jamaikas 'Hele blokken kunne den udenad'): en rigtig murstensmur nederst, en sløret gade bagved, og rapperen som sort-hvide papirklip med hvid kant, der popper op bag muren sammen med skilte på pinde. Benny Jamz - Outside
Fotos (hentes med stile/soeg_foto.py): StockSnap UVSNXMW1SY (mur), LLR7GN4RIT (gade), 5NLKT00MVB (hjerne), Burst red-umbrella-walk-in-the-rain (paraply)"""
from f16 import *
import skilte
ORD, N, T = laes('r07'); O_ = [w[1] for w in ORD]; U = ROD + 'ud/'; FO = ROD + 'fo/'; MY = 1440; SO, HV, RO = (18, 17, 17), (250, 248, 243), (200, 28, 32)
A_, B_, C_, D_, E_ = 0., 1.77, 5.40, 7.16, 8.42; SOL_ = O_[11]; RE = O_[9]
TX = Fraser(ORD, [(["PÅ DET HJØRN',", 'HVOR VI STOD', '*LÆNGE*'], B_), (["OM DET'", '*REGNVEJR*'], 2.68), (['ELLER', '*SOLSKIN,*', 'YEAH YEAH, YEAH'], C_), (["HVOR' DERES *HJERN',*", "HVOR' DERES HOVED", 'HENNE?', '*HVOR?*'][:2] + ['HENNE? *HVOR?*'], D_), (["DET' SVÆRT FOR", 'DEM, AT FORSTÅ', '*TING*'], E_), (["DE' IKK' UDENFOR;", "DE' INDENFOR,", "LIGESOM *FODLÆNK',*"], T + .3)], y=172, cap=(82, 132), max=900, luft=34, farver=dict(n=SO, k=RO, i=SO), mellem=.26)
r0 = np.random.default_rng(5)
for F in TX.F:
    for o in F[0]: o['v'] = r0.uniform(-1.6, 1.6)
PO = dict(blod_1=[(10, 900), (140, 690), (300, 530), (470, 470), (700, 420), (1060, 430), (1150, 560), (1190, 900)], blod_0=[(260, 900), (330, 690), (500, 575), (690, 480), (800, 430), (1040, 440), (1300, 510), (1440, 620), (1490, 900)])
UDS = dict(balou_0=(470, 1500), balou_1=(470, 1500), blod_0=(230, 1520), blod_1=(0, 1203), spark_2=(0, 9999))
@lru_cache(None)
def klister(fil, b, sh=True, kant=12):
    """foto -> papirklip: fri, sort-hvidt og kornet, med hvid kant. Giver (billede, skygge)"""
    n = U + (fil if os.path.exists(U + fil + '.jpg') else 'be_' + fil) + '.jpg'
    if not os.path.exists(n) and fil == 'balou_1': n = U + 'be_balou_0.jpg'
    I = cv2.imread(n)[..., ::-1].astype(f32) / 255; M = fri(n).copy()
    if fil in PO: p = np.zeros(M.shape, np.uint8); cv2.fillPoly(p, [np.array(PO[fil], np.int32)], 255); M = np.maximum(M, pust(p.astype(f32) / 255, 3))
    x0, x1 = UDS.get(fil, (0, 9999)); I, M = I[:, x0:x1], M[:, x0:x1]; h = int(b * I.shape[0] / I.shape[1]); I = cv2.resize(I, (b, h), interpolation=cv2.INTER_AREA if b < I.shape[1] else cv2.INTER_CUBIC); M = ss(.35, .7, cv2.resize(M, (b, h), interpolation=cv2.INTER_CUBIC))
    if sh: G = I @ np.array((.42, .42, .16), f32); m = M > .5; lo, hi = np.percentile(G[m], (3, 99)); G = np.clip((G - lo) / (hi - lo), 0, 1) ** .82; G = np.clip(G + .7 * (G - pust(G, 3)), 0, 1); G = G * .80 + .07 + stoej(7, b, h, .8) * .035; I = np.dstack([G * .97, G, G * 1.05])
    k = 40; I = cv2.copyMakeBorder(I, k, 0, k, k, cv2.BORDER_REPLICATE); M = cv2.copyMakeBorder(M, k, 0, k, k, cv2.BORDER_CONSTANT); D = cv2.dilate(M, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * kant + 1,) * 2)); K = ss(.25, .6, pust(D, 1.6)); O = I * M[..., None] + np.array(HV, f32) / 255 * (1 - M[..., None]); s = pust(K, 11); return til_skia(np.dstack([O, K]) * 255), til_skia(np.dstack([np.zeros_like(O), s * .5]) * 255)
SM = skia.SamplingOptions(skia.CubicResampler.Mitchell())
def op(c, fil, b, x, y, k=1., rot=0., sh=True, s=1.):
    """klippet står med underkanten i (x, y). k = 0 er gemt bag muren"""
    if k <= 0: return
    im, sk = klister(fil, b, sh); w, h = im.width(), im.height(); c.save(); c.translate(x, y + (h + 60) * (1 - k)); c.rotate(rot); c.scale(s, s); c.drawImage(sk, -w / 2 + 14, -h + 16, SM); c.drawImage(im, -w / 2, -h, SM); c.restore()
@lru_cache(None)
def gade():
    I = cv2.imread(FO + 'LLR7GN4RIT.jpg'); s = 1240 / I.shape[0]; I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)[..., ::-1].astype(f32) / 255; x = int(I.shape[1] * .36); I = I[:, x:x + 1240]; I = pust(I, 26); G = np.zeros((H, W, 3), f32); I = I[-1130:, 80:1160]; G[MY + 90 - 1130 + 0:MY + 90] = I; top = I[:40].mean((0, 1)); G[:MY + 90 - 1130] = top; a = np.linspace(0, 1, 420, dtype=f32)[:, None, None]; y0 = MY + 90 - 1130; G[y0:y0 + 420] = top * (1 - a) + G[y0:y0 + 420] * a; return pust(G, 18)
def toner(I, f, m): g = I.mean(2, keepdims=True); I = g + (I - g) * m; return I * np.array(f, f32)
@lru_cache(None)
def bagg(): G = gade(); y = np.arange(H, dtype=f32)[:, None, None]; h = ss(980, 560, y); g = toner(G, (.86, .98, 1.02), .7) * 1.12; himmel = np.array((.76, .85, .89), f32); A = g * (1 - h) + himmel * h; R_ = toner(G, (.60, .72, .86), .45) * .62 * (1 - h) + np.array((.42, .48, .55), f32) * h; S = toner(G, (1.22, 1.06, .78), 1.25) * 1.25 * (1 - h) + np.array((.62, .84, .97), f32) * h; return A, R_, S
@lru_cache(None)
def mur():
    I = cv2.imread(FO + 'UVSNXMW1SY.jpg')[..., ::-1].astype(f32) / 255; h, w = I.shape[:2]; I = I[int(.22 * h):int(.62 * h), int(.30 * w):int(.62 * w)]; hh = H - MY; s = max(W / I.shape[1], hh / I.shape[0]); I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)[:hh, :W]; I = np.clip(I + .8 * (I - pust(I, 2.5)), 0, 1); return I * np.array((1.12, .98, .92), f32)
def pind(c, x, y, h): c.drawRect(R(x - 11, y, x + 11, y + h), Sh(lin_((x - 11, 0), (x + 11, 0), [(120, 82, 48), (206, 156, 100), (140, 96, 56)]))); c.drawRect(R(x - 11, y, x + 11, y + h), P(HV, .0, 3))
def skilt(c, x, y, b, h, k, rot, tegn, f=HV):
    """papskilt på en pind bag muren, med hvid klippekant"""
    if k <= 0: return
    c.save(); c.translate(x, MY + 30 + (h + 320) * (1 - k)); c.rotate(rot); yy = y - MY - 30; pind(c, 0, yy + h - 20, 900); c.drawRRect(RR(-b / 2 - 10 + 12, yy - 10 + 16, b / 2 + 10 + 12, yy + h + 10 + 16, 10), P((0, 0, 0), .45, sloer=14)); c.drawRRect(RR(-b / 2 - 10, yy - 10, b / 2 + 10, yy + h + 10, 8), P(HV)); c.drawRect(R(-b / 2, yy, b / 2, yy + h), P(f)); c.save(); c.translate(0, yy); tegn(c); c.restore(); c.restore()
def vip(t, t0, t1=99., d=.20): return float(tilbage((t - t0) / d, 1.3)) * float(1 - ss(t1 - .14, t1, t)) if t > t0 else 0.
def hop(t, f=0.): return abs(np.sin(np.pi * 2.25 * t + f)) ** 1.5
def ur(c, t):
    c.drawCircle(0, 130, 118, P((244, 240, 228))); c.drawCircle(0, 130, 118, P(SO, 1, 12)); [c.drawLine(96 * np.sin(a), 130 - 96 * np.cos(a), 108 * np.sin(a), 130 - 108 * np.cos(a), P(SO, 1, 7)) for a in np.arange(12) * np.pi / 6]; v = 1.2 + 17 * ss(O_[6] - .1, O_[6] + .40, t); c.save(); c.translate(0, 130); c.save(); c.rotate(np.degrees(v)); c.drawLine(0, 12, 0, -86, P(SO, 1, 9)); c.restore(); c.save(); c.rotate(np.degrees(v / 12) + 200); c.drawLine(0, 10, 0, -56, P(SO, 1, 13)); c.restore(); c.drawCircle(0, 0, 10, P(RO)); c.restore()
def solen(c, x, y, r, rot):
    q = sti([(x + (r * (1.42 if i % 2 else 1.06)) * np.cos(i * np.pi / 14 + rot), y + (r * (1.42 if i % 2 else 1.06)) * np.sin(i * np.pi / 14 + rot)) for i in range(28)]); c.save(); c.translate(12, 18); c.drawPath(q, P((0, 0, 0), .35, 24, sloer=14)); c.restore(); c.drawPath(q, P(HV, 1, 26)); c.drawPath(q, P((246, 178, 34))); c.drawCircle(x, y, r, Sh(rad_(x - r * .3, y - r * .3, r * 1.5, [(255, 238, 130), (252, 202, 48), (240, 150, 24)]))); c.drawCircle(x, y, r, P((206, 116, 16), .7, 5))
def fodlaenke(c, x, y, s, t):
    """en fodlænke på et søm i muren: sort gummirem og boks med rød lampe"""
    c.save(); c.translate(x, y); c.rotate(5 * np.sin(5 * (t - O_[-1])) * np.exp(-(t - O_[-1]) * 1.6)); c.scale(s, s); o = skia.Path(); o.addOval(R(-128, 6, 128, 262)); c.save(); c.translate(16, 22); c.drawPath(o, P((0, 0, 0), .6, 50, sloer=13)); c.restore(); c.drawPath(o, P(HV, 1, 62)); c.drawPath(o, P((24, 24, 27), 1, 42)); c.drawArc(R(-140, -6, 140, 274), 195, 120, False, P((120, 122, 130), .8, 5)); [c.drawCircle(128 * np.cos(a), 134 + 128 * np.sin(a), 5, P((78, 80, 86))) for a in np.arange(-.3, 3.5, .28)]
    c.drawRRect(RR(-96, 176, 96, 318, 26), P(HV, 1, 22)); c.drawRRect(RR(-96, 176, 96, 318, 26), Sh(lin_((0, 176), (0, 318), [(66, 68, 74), (34, 35, 39), (20, 20, 23)]))); c.drawRRect(RR(-80, 190, 80, 302, 16), P((92, 94, 102), .7, 3)); on = (t * 4.5) % 2 < 1; c.drawCircle(44, 222, 13, P((255, 40, 40) if on else (90, 14, 16))); on and c.drawCircle(44, 222, 46, P((255, 40, 40), .55, sloer=20)); txt(c, 'GPS', -36, 236, 36, (176, 178, 186), 'inter-900'); c.drawRRect(RR(-66, 256, 66, 284, 6), P((14, 14, 16))); txt(c, 'HJEMME 20-06', 0, 277, 17, (240, 90, 70), 'share-tech-mono-400'); c.drawCircle(0, -2, 13, P((190, 194, 202))); c.drawCircle(-4, -6, 4, P(HV)); c.restore()
def celle(c, t):
    c.drawRect(R(-150, 0, 150, 380), Sh(lin_((0, 0), (0, 380), [(20, 21, 25), (44, 45, 52)]))); p = P((8, 8, 10))
    for dx in (-52, 60): c.drawOval(R(dx - 44, 96, dx + 44, 210), p); c.drawPath(blod([(dx - 96, 390), (dx - 80, 260), (dx - 30, 216), (dx + 30, 216), (dx + 80, 260), (dx + 96, 390)]), p)
    for i in range(6): x = -125 + 50 * i; c.drawRect(R(x - 8, 0, x + 8, 380), Sh(lin_((x - 8, 0), (x + 8, 0), [(84, 88, 96), (206, 210, 218), (90, 94, 104)])))
    for y in (70, 310): c.drawRect(R(-150, y - 8, 150, y + 8), Sh(lin_((0, y - 8), (0, y + 8), [(206, 210, 218), (90, 94, 104)])))
    for x in (-75, 25): [c.drawRRect(RR(x - 28, 190 + 17 * i, x + 28, 206 + 17 * i, 8), P((150, 152, 158))) for i in range(4)]
def tavle(c, t):
    c.drawRect(R(-165, 0, 165, 250), P((38, 60, 50))); c.drawRect(R(-165, 0, 165, 250), P((150, 106, 62), 1, 14)); s = '1 + 1 = ?'; k = np.clip((t - D_ - .1) / .45, 0, 1); txt(c, s[:int(round(k * len(s)))], -118, 118, 74, (236, 238, 232), 'permanent-marker-400', just='v'); txt(c, '1 + 1 = 3', -118, 212, 58, (236, 238, 232), 'permanent-marker-400', a=float(ss(O_[-9] - .1, O_[-9], t)), just='v'); t > O_[-9] and c.drawLine(-126, 196, 132, 188, P((230, 60, 60), 1, 8))
def scene(c, t):
    b = hop(t); v = 1.6 * np.sin(np.pi * 2.25 * t)
    # siderne: ham selv fra andre år, så hjørnet er fyldt
    s1, s2 = vip(t, .82, B_ + .9), vip(t, .98, B_ + .9)
    op(c, 'balou_0', 560, 150, MY + 40 + 12 * hop(t, 1.2), s1, -4 - v); op(c, 'blod_0', 700, 950, MY + 50 + 12 * hop(t, 2.1), s2, 4 + v)
    skilt(c, 172, 800, 300, 96, vip(t, .36, B_), -5, lambda q: (q.drawRect(R(-150, 0, 150, 96), P((20, 62, 148))), q.drawRect(R(-140, 10, 140, 86), P(HV, 1, 4)), txt(q, 'HJØRNET', 0, 72, 64, HV, 'barlow-condensed-600')))
    skilt(c, 860, 900, 260, 260, vip(t, 1.02, B_ + .05), 5, lambda q: ur(q, t))
    # hovedpersonen skifter klip på slaget
    a = max(vip(t, -1, B_ + .02), vip(t, D_ - .02, E_ + .02), vip(t, T - .20)); op(c, 'spark_2', 730, 560, MY + 70 - 16 * b, a, v)
    if B_ - .05 < t < C_ + .1: f = int((t - B_) * 2.25) % 2; k = vip(t, B_ - .04, C_ + .02); op(c, ('blod_1', 'blod_0')[f], (900, 1060)[f], (500, 540)[f], MY + 60 - 14 * b, k, v)
    if C_ - .05 < t < D_ + .1: k = vip(t, C_ - .04, D_ + .02); op(c, 'balou_0', 860, 540, MY + 70 - 14 * b, k, v)
    if E_ - .05 < t < T: k = vip(t, E_ - .04, T - .06); op(c, 'blod_0', 1060, 540, MY + 60 - 14 * b, k, v)
    if RE - .1 < t < SOL_ + .5: k = float(tilbage((t - RE + .08) / .22)); g = ss(SOL_ - .05, SOL_ + .35, t); op(c, 'paraply', 900, 560 + 900 * g, 1010 - 900 * g + 30 * np.sin(9 * t) * .3, 1, 8 + 70 * g + 3 * np.sin(6 * t), False, max(.05, k))
    if t > SOL_ - .05 and t < C_ + .2: k = float(tilbage((t - SOL_ + .04) / .24)) * float(1 - ss(C_ - .05, C_ + .15, t)); k > 0 and solen(c, 925, 735 + 500 * (1 - k), 104 * (1 + .06 * b), .8 * t)
    k = vip(t, O_[17] - .08, D_ + .04); k > 0 and (op(c, 'hjerne', 400, 850, 1010 + 14 * hop(t, .6) + 700 * (1 - k), 1, 8 * np.sin(7 * t), False))
    skilt(c, 196, 930, 300, 390, vip(t, O_[20] - .06, D_ + .04), -6, lambda q: (txt(q, 'EFTERLYST', 0, 66, 66, RO), q.drawRect(R(-110, 90, 110, 300), P((214, 210, 200))), q.drawOval(R(-52, 114, 52, 238), P(HV, 1, 6, PathEffect=skia.DashPathEffect.Make([16, 12], 60 * t))), q.drawPath(blod([(-90, 298), (-66, 256), (0, 240), (66, 256), (90, 298)], False), P(HV, 1, 6, PathEffect=skia.DashPathEffect.Make([16, 12], 60 * t))), txt(q, '?', 0, 212, 96, SO), txt(q, '1 HOVED', 0, 364, 58, SO)), (240, 234, 218))
    skilt(c, 860, 940, 330, 250, vip(t, D_ + .02, E_ + .04), 5, lambda q: tavle(q, t))
    skilt(c, 190, 930, 300, 380, vip(t, O_[34] - .06, T - .04), -4, lambda q: celle(q, t))
    skilt(c, 880, 1010, 300, 110, vip(t, O_[32] - .05, T - .04), 5, lambda q: (txt(q, 'UDENFOR', 0, 88, 84, SO), q.drawLine(-140, 96, 140 * (2 * ss(O_[32] + .1, O_[32] + .28, t) - 1), 96 - 80 * ss(O_[32] + .1, O_[32] + .28, t), P(RO, 1, 13))))
def billede(n):
    t = n / 30; A, G_, S_ = bagg(); r = float(ss(B_, B_ + .4, t) * (1 - ss(SOL_ - .05, SOL_ + .25, t))); s = float(ss(SOL_ - .05, SOL_ + .25, t) * (1 - ss(C_ - .1, C_ + .4, t))); O = A * (1 - r - s) + G_ * r + S_ * s; O = flyt(O, 14 * np.sin(2 * np.pi * t / T), 0, 0, 1.05)
    ta = int(n / 2) * 2 / 30 if not any(-.05 < t - q < .3 for q in (.36, .82, .98, B_, RE, SOL_, C_, D_, E_, O_[17], O_[20], O_[32], O_[34], T - .2)) else t
    O = oven(O, flade(lambda c: scene(c, ta))); M = mur() * (1 - .42 * r + .14 * s); sk = np.exp(-np.arange(H - MY, dtype=f32) / 26)[:, None, None]; O[MY:] = M; O[MY - 26:MY] *= (1 - .35 * np.linspace(0, 1, 26, dtype=f32) ** 2)[:, None, None]; O[MY:MY + 9] = O[MY:MY + 9] * .4 + .55 * (1 - .4 * r)
    if r > 0:
        def regn(c):
            g = np.random.default_rng(8)
            for _ in range(170): x, l = g.uniform(-60, 1140), g.uniform(50, 130); y = (g.uniform(0, 2200) + 2600 * t * g.uniform(.8, 1.2)) % 2200 - 150; c.drawLine(x, y, x - 10, y + l, P((226, 236, 246), .34 * r, g.uniform(1.6, 3.4)))
            for _ in range(26): x = g.uniform(0, W); q = (t * 3 + g.random()) % 1; c.drawArc(R(x - 26 * q, MY - 22 * q, x + 26 * q, MY + 10 * q), 190, 160, False, P((236, 242, 250), .7 * r * (1 - q), 3))
        O = oven(O, flade(regn))
    def top(c):
        for o, i, u in TX.nu(t):
            a = min(1, i * 1.5) * (1 - u); st = o['h'] / CAP; z = 1 + (.28 if o['st'] == 'k' else .10) * (1 - ud(i)); F = skrift(st); c.save(); c.translate(o['x'] + o['b'] / 2, o['y'] - o['h'] / 2); c.rotate(o['v']); c.scale(z, z); x, y = -o['b'] / 2, o['h'] / 2; c.drawString(o['s'], x + 6, y + 9, F, P((0, 0, 0), .5 * a, 20, sloer=7)); c.drawString(o['s'], x, y, F, P(HV, a, 22 if o['st'] == 'k' else 17)); c.drawString(o['s'], x, y, F, P(RO if o['st'] == 'k' else SO, a)); c.restore()
        t > O_[-1] - .05 and fodlaenke(c, 850, 1512 - 60 * (1 - float(tilbage((t - O_[-1] + .05) / .2))), .98, t); note(c, t, 'POV: I har stået på det\nsamme hjørne siden skolen', 'Benny Jamz – Outside', y=1500, til=3.7); vand(c, 1886, HV, .34)
        c.drawRect(R(0, MY + 10, 700, H), Sh(lin_((0, 0), (700, 0), [(10, 6, 4, .55 * float(ss(8.4, 8.7, t) * (1 - ss(T - .15, T, t)))), (10, 6, 4, 0.)]))); slut(c, t, 8.52, 120, 1590, HV, (240, 50, 50), .28, 1.02, t1=T - .02)
    q = flade(top); O = oven(O, q * 1.); return ud8(korn(vig(O, .20, .5, .5, .5), n, .026))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

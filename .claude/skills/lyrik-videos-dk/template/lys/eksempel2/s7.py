"""7 FOTOAUTOMATEN (Branco - Ingen introduktion, 4x4). "Fire brødre" er de fire billeder på strimlen, og fire strimler giver 4x4. "15 hurtig' skud" er automatens blitz. Tælleren følger tallene i teksten."""
from faelles2 import *
SEK, START, SANG = 14 * .4353, .48, 'branco'
o = lambda s, t: (s, t - START); ROED = (.93, .20, .15); TA, TB = 2.93 - START, 4.16 - START
L_ = stak(190, dict(ord=[o('HOPPER', .93), o('UD', 1.22), o('AF', 1.32)], st=112, til=TA, fra=0), dict(ord=[o('FIRE', 1.57), o("GANG'", 1.82)], st=236, til=TA, ind='slag', fra=.5, venter=0), dict(ord=[o("FIRE'N", 2.08), o('FIRE', 2.42), o('BRØDRE', 2.67)], st=122, til=TA, fra=1.3)) \
   + stak(190, dict(ord=[o('FIRE', 3.08), o('F*CKING', 3.27)], st=108, til=TB, fra=TA + .08), dict(ord=[o("9'ERE", 3.55)], st=262, til=TB, ind='slag', fra=TA + .1, venter=0, f={"9'ERE": ROED}), dict(ord=[o('MED', 3.79), o('MIG', 3.90)], st=108, til=TB, fra=3.3 - START)) \
   + stak(192, dict(ord=[o("KA'", 4.24), o("TA'", 4.40), o('15', 4.62), o('LANGE', 4.94), o('ÅR,', 5.42)], st=108, til=99, fra=4.14 - START), dict(ord=[o('15', 5.71), o("HURTIG'", 5.82)], st=150, til=99, fra=5.3 - START, luft=24), dict(ord=[o('SKUD', 6.224)], st=214, til=99, ind='slag', fra=5.5 - START, venter=0, f={'SKUD': ROED}))
POV, TITEL, NR = 'POV: I kunne aldrig nøjes med ét billede', 'Branco – Ingen introduktion', 7
# automatens front: mørkt børstet stål med en lomme, hvor strimlerne falder ned
LX, LY, LB, LH, LR = 540, 1262, 872, 900, 34; _s = sdf(X, Y, LX, LY, LB, LH, LR); _d = sdf(X, Y, 836, 742, 210, 108, 12)
_h = np.interp(_s, (-70, -22, -8, 8, 24, 34), (0, 0, 40, 46, 40, 34)).astype(f32); _h = np.where(_d < 14, np.interp(_d, (-4, 0, 7, 13), (24, 36, 40, 34)), _h).astype(f32)
STAAL = Mat('Metal009', 1.5, buk=.6); STAAL.farve = STAAL.farve * .30 * f32((.86, .95, 1.08)) * (.75 + .5 * stoej(W, H, 380, 5)[..., None]); STAAL.ru = np.clip(STAAL.ru * .8 + .16, .2, 1)
FORM = Form(cv2.GaussianBlur(_h, (0, 0), 2.2) + .4 * stoej(W, H, 7, 6), (.30, .32, .34), .26); KANT_ = np.clip(1 - np.abs(_s - 12) / 26, 0, 1); KANT_ = np.maximum(KANT_, np.clip(1 - np.abs(_d - 5) / 9, 0, 1)); FLADE = bland(STAAL, FORM, np.clip(KANT_ * 3, 0, 1)); INDE = np.clip(-_s / 3, 0, 1).astype(f32)
LOM = Form(1.2 * stoej(W, H, 9, 7), .05 * (1 + .5 * stoej(W, H, 200, 8)[..., None]) * np.ones(3, f32), .55)
for sx, sy in ((70, 1262), (1010, 1262), (70, 1790), (1010, 1790)):          # skruer
    q = np.hypot(X - sx, Y - sy); FLADE = bland(FLADE, Form(np.clip(17 - q, 0, 6) - 5 * (np.abs((X - sx) * .8 + (Y - sy) * .6) < 2.6) * (q < 15), (.34, .35, .36), .3), np.clip(18 - q, 0, 1).astype(f32))
def _skilt(c): ord_(c, '4 BILLEDER', 104, 768, 60, 'archivo-900', 0xFFE9E4D6, False, 1.)
SK_, SKa = tegn(W, H, _skilt)
# strimlen: rigtige billeder af ham i sort-hvid. Kun fotos, hvor kilden selv siger, at det er ham: pressefoto, solo-covers og et cover med navnet under personen
BIL = [foto('branco/foto-01.jpg', .40, .235, .235, ud=(348, 410)), foto('x/branco4x4.jpg', .435, .035, .30, ud=(348, 410)), foto('branco/cover-09.jpg', .545, .10, .27, ud=(348, 410)), foto('branco/cover-25.jpg', .295, .215, .25, ud=(348, 410)), foto('branco/cover-35.jpg', .485, .375, .20, ud=(348, 410))]
def _toner(I): q = I.astype(f32) / 255; a, b = np.percentile(q, (2, 98)); q = np.clip((q - a) / (b - a), 0, 1); q = q ** (math.log(.46) / math.log(max(.05, float(np.median(q))))) if np.median(q) < .30 else q; return q ** 1.75 * .84 + .012
BIL = [_toner(I) for I in BIL]; SB, SH = 380, 1716
def _strimmel(nr):
    P = np.full((SH, SB), .84, f32)
    for i, n in enumerate(nr): y = 16 + i * 425; P[y:y + 410, 16:364] = BIL[n]
    a = np.clip(-sdf(*np.meshgrid(np.arange(SB) + .5, np.arange(SH) + .5), SB / 2, SH / 2, SB, SH, 7) + .5, 0, 1).astype(f32); return P, a
ST = [_strimmel(n) for n in ((0, 1, 2, 3), (4, 3, 0, 1), (2, 0, 3, 4), (1, 2, 4, 0))]; Z = .447
FALD = [1.57 - START, 2.08 - START, 2.42 - START, 2.67 - START]; PLADS = [(-309, 5, -1.6), (-103, -7, 1.1), (103, 8, -.7), (309, -3, 1.9)]
# fire messinghylstre: "9'ere"
def _hylster():
    b, h = 230, 104; y, x = np.mgrid[0:h, 0:b].astype(f32); r = np.where(x < 14, 44., np.where(x < 22, 35., np.where(x < 206, 43. - .012 * (x - 22), 40.))); v = (y - h / 2) / r; a = np.clip((1 - np.abs(v)) * r, 0, 1) * np.clip(x - 3, 0, 1) * np.clip(212 - x, 0, 1); nz = np.sqrt(np.clip(1 - v * v, 0, 1)); g = .10 + .52 * nz + 1.9 * np.exp(-((v + .42) / .10) ** 2) + .55 * np.exp(-((v - .62) / .10) ** 2); g = g * (.86 + .14 * stoej(b, h, 30, 3)) * np.where(x < 24, .82, 1.); I = g[..., None] * f32((.80, .50, .17)); m = np.exp(-(((x - 206) / 9) ** 2)) * (np.abs(v) < .86); return (I * (1 - .85 * m[..., None])).astype(f32), a.astype(f32)
HY, HYa = _hylster(); HT = 3.548 - START; HP = [(232, 1672, 5, 0.), (440, 1674, -4, .07), (646, 1670, 176, .12), (852, 1673, -7, .19)]
SKUD = [5.708 - START, 5.90 - START, 6.06 - START, 6.224 - START]
def tal(t):
    if t < FALD[0]: return '0'
    if t < HT: return str(sum(t >= f for f in FALD))
    if t < 4.62 - START: return '9'
    if t < SKUD[0]: return '15'
    return str(int(mix(1, 15.99, d_(t, SKUD[0], SKUD[3]))))
def blitz(t): return sum(k * math.exp(-max(0, t - f) * 13) * d_(t, f - .034, f) for f, k in [(FALD[0], .9), (FALD[1], .16), (FALD[2], .16), (FALD[3], .7), (SKUD[0], .7), (SKUD[1], .12), (SKUD[2], .12), (SKUD[3], .85)]) + 1.3 * math.exp(-t * 11)
def bag(rute): return None
def billede(t, V, ren=False):
    b = blitz(t); z = mix(1.62, 1., blod(d_(t, FALD[1] - .25, FALD[3] + .25))) * (1 + .02 * t / SEK); r = .012 * sum(math.exp(-9 * max(0, t - f)) * (t >= f) for f in FALD + [HT] + SKUD)
    cx, cy = mix(LX + PLADS[0][0] + 60, LX, blod(d_(t, FALD[1] - .25, FALD[3] + .25))), LY; z += r; K = lambda x, y: (540 + (x - cx) * z, mix(1262, cy, 1) + (y - cy) * z)
    LA = [Lampe(150, 250, 620, (1., .70, .42), .95, 700), Lampe(1120, 1500, 900, (.35, .55, 1.), .30, 900), Lampe(540, 560, 1000, (.88, .95, 1.), 1.9 * b, 1500)]
    F = flade(FLADE, LA, rum=(.03, .035, .045), blank=.55, F0=.35); I_ = flade(LOM, [Lampe(540, 760, 300, (1., .86, .64), 1.5, 620), Lampe(540, 900, 900, (.9, .95, 1.), 1.2 * b, 1300)], rum=(.02, .02, .02), blank=.25)
    ind_ = np.clip(np.minimum(np.minimum(Y - LY + LH / 2, LY + LH / 2 - Y), np.minimum(X - LX + LB / 2, LX + LB / 2 - X)) / 60, 0, 1); I_ *= (.28 + .72 * ind_)[..., None]; L = F * (1 - INDE[..., None]) + I_ * INDE[..., None]; sk = d_(z, 1.25, 1.08); L = L * (1 - SKa[..., None] * .9 * sk) + SK_ * SKa[..., None] * (.38 + .6 * b) * sk
    # tælleren
    _di = np.clip(-_d / 2, 0, 1)[..., None]; s_ = tal(t); q, a = tegn(W, H, lambda c: (ord_(c, '88', 836, 778, 84, 'dseg7', 0x0EFF2A18), ord_(c, s_.rjust(2, '!') if len(s_) < 2 else s_, 836, 778, 84, 'dseg7', 0xFFFF3A22)))
    L = L * (1 - _di) + _di * f32((.006, .004, .004)); g = bloed(a * (a > .5), 16); L = L + (q * a[..., None]) * 1.7 + g[..., None] * f32((1.2, .10, .05)) * .45
    if abs(z - 1) > .004 or cx != 540: M = f32([[z, 0, 540 - z * cx], [0, z, 1262 - z * cy]]); L = cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); INDz = cv2.warpAffine(INDE, M, (W, H))
    else: INDz = INDE
    # strimlerne falder ned i lommen
    for i, (P, a) in enumerate(ST):
        dt = t - FALD[i] + .11
        if dt <= 0: continue
        px, py, ro = PLADS[i]; f = min(1., dt / .11); yy = -(1 - f * f) * 1080 - (16 * math.exp(-9 * (dt - .11)) * abs(math.sin(22 * (dt - .11))) if dt > .11 else 0); ro = ro + 3.2 * math.exp(-6 * max(0, dt - .11)) * math.sin(17 * max(0, dt - .11)) + .5 * math.sin(t * 2.1 + i); x_, y_ = K(LX + px, LY + py + yy - 26); u = np.linspace(-1, 1, SB)[None]; bue = .80 + .20 * np.cos(u * 1.25 + .3); gl = np.exp(-(((np.linspace(0, 1, SH)[:, None] - .16 - .05 * i) * 1.2 + u * .10) / .10) ** 2)
        lys_ = (1.02 - .42 * np.linspace(0, 1, SH)[:, None]) * bue; C = P[..., None] * (lys_[..., None] * f32((1.12, .99, .80)) + b * 1.5 * f32((.92, .97, 1.))) + (gl * (.035 + .30 * b))[..., None]; Mx = sted(x_, y_, SB, SH, Z * z, ro)
        if f < 1: C = cv2.blur(C, (1, 141)); a = cv2.blur(np.pad(a, ((70, 70), (0, 0))), (1, 141))[70:-70]
        q, m = flyt(C.astype(f32), a.astype(f32), Mx); m = m * INDz; q = q * INDz[..., None]; L *= (skygge_af(m, 5 * z, 9 * z, 6 * z, .55) * skygge_af(m, 16 * z, 30 * z, 24 * z, .55))[..., None] * INDz[..., None] + (1 - INDz[..., None]); L = over(L, q, m)
    for i, (hx_, hy_, ro, ud_) in enumerate(HP):
        dt = t - HT - ud_ + .10
        if dt <= 0: continue
        f = min(1., dt / .10); e = max(0, dt - .10); yy = -(1 - f * f) * 700 - 42 * math.exp(-8 * e) * abs(math.sin(13 * e)); q, m = flyt(HY * (.9 + 1.4 * b), HYa, sted(*K(hx_, hy_ + yy), 230, 104,   .56 * z, ro + 46 * math.exp(-6 * e) * math.cos(12 * e) * (e < .8))); m *= INDz; q *= INDz[..., None]; L *= skygge_af(m, 7, 12, 7, .72)[..., None]; L = over(L, q, m)
    I = fremkald(L, t, eks=1.12, gloed=.12, graense=.85, vig=.92, tone=((.0, .004, .016), (.012, .004, -.016)))
    if ren: return I
    I = skrift(I, L_, t); vandmaerke(I); maerkat(I, POV, t, 3.0, y=1600); return nummer(I, NR, TITEL, t)

"""5 SANDET (Gilli, Kesi, Sivas - Rica). Rigtigt sand i skarp sol, palmeskygger der vifter, polaroids af de tre. Et flys skygge suser hen over stranden på "fart på", og et boardingkort lander for hver by. "Como te llamas?" bliver et navneskilt."""
import sti, sys
from lys import *; from lys import _rgba, _tf
import maerker
BEAT = 60 / 96; SEK, START, SANG = 10 * BEAT, 8.86, 'rica'; o = lambda s, t: (s, t - START); T_ = lambda t: t - START
R = os.path.dirname(HENT); GUL, KORAL, TURKIS = (1., .80, .26), (1., .42, .30), (.36, .90, .86)
CR = (.985, .955, .88)
L_ = stak(196, dict(ord=[o('SIGER', 8.90), o('TIL', 9.07), o('MIG,', 9.21), o('DER', 9.35), o('SKAL', 9.47)], st=112, til=T_(10.52), fra=0, farve=CR, venter=0), dict(ord=[o('FART', 9.69), o('PÅ', 9.97)], st=330, til=T_(10.52), ind='slag', farve=CR, fra=.4, venter=0)) \
   + stak(196, dict(ord=[o('HUN', 12.83), o('SIGER,', 12.96)], st=112, til=T_(13.84), farve=CR, venter=0), dict(ord=[o('"¿COMO', 13.14), o('TE', 13.43)], st=200, til=T_(13.84), farve=CR, venter=0), dict(ord=[o('LLAMAS?"', 13.52)], st=250, til=T_(13.84), ind='slag', farve=CR, venter=0)) \
   + stak(196, dict(ord=[o('SIGER,', 13.88), o('"SI,', 14.03)], st=112, til=99, farve=CR, venter=0), dict(ord=[o('KIKO', 14.19), o('HARERRA"', 14.52)], st=260, til=99, ind='slag', farve=CR, venter=0))
BYER = (('BOGOTÁ', 'BOG', 10.62, 'avianca', 'AV 084', (198, 32, 38), '10A'), ('MEXICO', 'MEX', 11.10, 'aeromexico', 'AM 030', (10, 42, 98), '22F'), ('FIJI', 'NAN', 11.59, None, 'FJ 811', (96, 58, 36), '7K'), ('PARIKIA', 'PAS', 11.89, None, 'OA 066', (28, 82, 150), '3C'))
for by, kode, tb, *_ in BYER: i = [b[0] for b in BYER].index(by); L_ += stak(196, dict(ord=[o(by, tb)], st=360, til=T_(BYER[i + 1][2] - .06 if i < 3 else 12.74), ind='slag', farve=CR, fra=tb - START - .02, venter=0))
POV, TITEL, NR = 'POV: chaufføren kører mod lufthavnen', 'Gilli, Kesi, Sivas – Rica', 5
MRG = 180; SB, SH = W + 2 * MRG, H + 2 * MRG          # større end billedet, så kameraet kan køre
S_ = Mat('aerial_beach_01', .62, w=SB, h=SH, buk=1.15, rot=14); _g = S_.farve.mean(2); _g = _g / _g.mean(); _r = np.random.default_rng(6); _k = cv2.GaussianBlur(_r.standard_normal((SH, SB)).astype(f32), (0, 0), .8) * 1.9; S_.farve = np.clip((_g * (1 + .13 * _k) * (.90 + .20 * stoej(SB, SH, 300, 12)))[..., None] * f32((.80, .575, .345)), .02, 1.0); S_.n[..., :2] += .09 * np.stack([_k, np.roll(_k, 7, 0)], 2); S_.n /= np.linalg.norm(S_.n, axis=2, keepdims=True); S_.ru = np.full((SH, SB), .85, f32)
XY = gitter(SB, SH); SOL = Lampe(-2900, -2300, 2300, (1., .93, .78), 1.35, 4350)
SOLSAND = flade(S_, [SOL], rum=(0, 0, 0), blank=.35, oeje=4000, xy=XY); RUM = S_.farve * f32((.20, .25, .33)) * S_.ao[..., None]          # sol og himmel hver for sig: skyggen fjerner kun solen
def palme(seed, n=15, st=900):
    """et palmeblad set nedefra som skygge (alfa)"""
    r = np.random.default_rng(seed); S = skia.Surface(2 * st, 2 * st); c = S.getCanvas(); c.clear(0); p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); c.translate(st, st)
    for i in range(n):
        a = i * 360 / n + r.normal(0, 7); l = st * r.uniform(.72, .97); c.save(); c.rotate(a); q = skia.Path(); buk = r.uniform(-.16, .16) * l
        def punkt(k): return k * l, buk * k * k * 2.2
        for j in range(46):
            k = .10 + .90 * j / 45; x, y = punkt(k); lb = l * .34 * math.sin(math.pi * min(1, .12 + k * .92)) ** .8 * r.uniform(.8, 1.08); 
            for sd in (-1, 1):
                v = math.radians(52 - 24 * k + r.normal(0, 4)) * sd; ex, ey = x + lb * math.cos(v), y + lb * math.sin(v) + .06 * lb; nx, ny = -math.sin(v), math.cos(v); b = 6.5 * (1 - .4 * k); q.moveTo(x - nx * b, y - ny * b); q.quadTo((x + ex) / 2 - nx * b * 1.5, (y + ey) / 2 - ny * b * 1.5, ex, ey); q.quadTo((x + ex) / 2 + nx * b * 1.5, (y + ey) / 2 + ny * b * 1.5, x + nx * b, y + ny * b); q.close()
        c.drawPath(q, p); st_ = skia.Path(); st_.moveTo(0, 0); st_.quadTo(l * .5, buk * .25, l, buk * 2.2); c.drawPath(st_, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=13)); c.restore()
    return S.toarray()[..., 3].astype(f32) / 255
PALM = [palme(3), palme(8, 13)]
def fly(st=1500):
    """et rutefly set oppefra (skyggen)"""
    S = skia.Surface(st, st); c = S.getCanvas(); c.clear(0); p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); k = st / 1000; c.scale(k, k); q = skia.Path(); q.moveTo(500, 30); q.cubicTo(535, 60, 543, 130, 543, 200); q.lineTo(545, 380); q.lineTo(960, 640); q.lineTo(972, 700); q.lineTo(948, 700); q.lineTo(545, 575); q.lineTo(536, 800); q.lineTo(680, 905); q.lineTo(684, 945); q.lineTo(515, 900); q.lineTo(500, 965); q.lineTo(485, 900); q.lineTo(316, 945); q.lineTo(320, 905); q.lineTo(464, 800); q.lineTo(455, 575); q.lineTo(52, 700); q.lineTo(28, 700); q.lineTo(40, 640); q.lineTo(455, 380); q.lineTo(457, 200); q.cubicTo(457, 130, 465, 60, 500, 30); q.close(); c.drawPath(q, p)
    for x, y in ((335, 420), (665, 420)): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 24, y, 48, 120), 22, 22), p)
    return S.toarray()[..., 3].astype(f32) / 255
FLY = fly()
def saet(A, x, y, rot, sk, ud=None):
    """lægger en alfa ned på sandet"""
    h, w = A.shape[:2]; a = math.radians(rot); c, s = math.cos(a) * sk, math.sin(a) * sk; M = f32([[c, -s, x - c * w / 2 + s * h / 2], [s, c, y - s * w / 2 - c * h / 2]]); return cv2.warpAffine(A, M, (SB, SH), flags=cv2.INTER_AREA if sk < .7 else cv2.INTER_LINEAR)
def kort(S): a = _rgba(S); return np.power(a[..., :3], 2.2), a[..., 3]
def polaroid(f, y0=0., y1=1., x=.5, navn='', eks=1.):
    I = cv2.cvtColor(cv2.imread(R + '/rap/' + f), cv2.COLOR_BGR2RGB); h, w = I.shape[:2]; I = I[int(y0 * h):int(y1 * h)]; h = I.shape[0]; b = min(w, h); a = int((w - b) * x); I = np.clip(I[:b, a:a + b].astype(f32) * eks, 0, 255).astype(np.uint8); I = cv2.resize(I, (500, 500), interpolation=cv2.INTER_AREA); P = np.ones((680, 560, 3), f32) * f32((.86, .84, .79)) * (.97 + .03 * stoej(560, 680, 3, 9, 2))[..., None]; q = np.power(I.astype(f32) / 255, 2.2); q = q * f32((1.02, .97, .86)) * .90 + f32((.022, .018, .014)); P[30:530, 30:530] = q; r = np.exp(-np.minimum(np.minimum(*np.meshgrid(np.r_[0:250, 249:-1:-1], np.r_[0:250, 249:-1:-1])), 60) / 5.); P[30:530, 30:530] *= (1 - .5 * r)[..., None]
    S = skia.Surface(560, 680); c = S.getCanvas(); c.clear(0); ff = skia.Font(_tf('permanent-marker-400'), 62); c.drawString(navn, 280 - ff.measureText(navn) / 2, 632, ff, skia.Paint(AntiAlias=True, Color=0xE61A1C28)); k = S.toarray()[..., 3].astype(f32)[..., None] / 255; P = P * (1 - k) + f32((.012, .014, .03)) * k; return P, np.ones((680, 560), f32)
def boarding(by, kode, fnr, farve, saede, logo, st=1.):
    """et boardingkort i pap med ægte flyselskab, hvor vi har logoet"""
    b, h = 900, 380; S = skia.Surface(b, h); c = S.getCanvas(); c.clear(0); fv = skia.Color(*farve); p = lambda f: skia.Paint(AntiAlias=True, Color=f); r = skia.RRect.MakeRectXY(skia.Rect.MakeWH(b, h), 24, 24); c.save(); c.clipRRect(r, True); c.drawPaint(p(0xFFF7F4EC)); c.drawRect(skia.Rect.MakeWH(b, 84), p(fv)); f1, f2, f3, f4 = skia.Font(_tf('inter-600'), 24), skia.Font(_tf('anton'), 170), skia.Font(_tf('inter-900'), 34), skia.Font(_tf('inter-600'), 40)
    if logo:
        maerker.logo(c, logo, 62, 42, 62 if logo == 'avianca' else 74, farve='#ffffff', skygge=(0, 0, .1, 0)); c.drawString(logo if logo == 'avianca' else 'AEROMEXICO', 116, 58, skia.Font(_tf('inter-900'), 42), p(0xFFFFFFFF))
    else: c.drawString('BOARDING PASS', 28, 56, f4, p(0xFFFFFFFF))
    c.drawString(fnr, 716, 56, f4, p(0xFFFFFFFF)); c.drawString('CPH', 28, 232, skia.Font(_tf('anton'), 118), p(0xFF8E8A80)); q = skia.Path(); x, y = 268, 190; [q.moveTo(x, y - 7)]; q.lineTo(x + 40, y - 7); q.lineTo(x + 26, y - 38); q.lineTo(x + 40, y - 38); q.lineTo(x + 68, y - 7); q.lineTo(x + 96, y - 7); q.quadTo(x + 110, y, x + 96, y + 7); q.lineTo(x + 68, y + 7); q.lineTo(x + 40, y + 38); q.lineTo(x + 26, y + 38); q.lineTo(x + 40, y + 7); q.lineTo(x, y + 7); q.close(); c.drawPath(q, p(fv)); c.drawString(kode, 400, 250, f2, p(0xFF16161A)); c.drawString(by, 400, 292, f1, p(0xFF55524A))
    for i, (a, v) in enumerate((('GATE', 'B7'), ('SEAT', saede), ('BOARDING', '09:40'))): c.drawString(a, 28 + i * 118 + (12 if i == 2 else 0), 318, skia.Font(_tf('inter-600'), 19), p(0xFF8A867C)); c.drawString(v, 28 + i * 118 + (12 if i == 2 else 0), 354, f3, p(0xFF16161A))
    rr = np.random.default_rng(sum(map(ord, kode))); x = 716
    while x < b - 28: w = int(rr.integers(2, 9)); c.drawRect(skia.Rect.MakeXYWH(x, 112, w, 236), p(0xFF111111)); x += w + int(rr.integers(3, 9))
    c.drawLine(690, 84, 690, h, skia.Paint(AntiAlias=True, Color=0xFFB8B2A4, StrokeWidth=4, PathEffect=skia.DashPathEffect.Make([4, 12], 0))); c.restore(); I, A = kort(S); return I * (.90 + .10 * stoej(b, h, 4, 5, 3))[..., None] * .92, A
def skilt(t):
    """navneskiltet: HOLA me llamo ... navnet skrives med tusch, mens det bliver sagt"""
    b, h = 860, 560; S = skia.Surface(b, h); c = S.getCanvas(); c.clear(0); p = lambda f: skia.Paint(AntiAlias=True, Color=f); r = skia.RRect.MakeRectXY(skia.Rect.MakeWH(b, h), 46, 46); c.save(); c.clipRRect(r, True); c.drawPaint(p(0xFFD8281F)); c.drawRect(skia.Rect.MakeXYWH(0, 196, b, 282), p(0xFFF8F5EE)); f = skia.Font(_tf('anton'), 118); c.drawString('HOLA', b / 2 - f.measureText('HOLA') / 2, 124, f, p(0xFFFFFFFF)); f = skia.Font(_tf('inter-600'), 40); c.drawString('me llamo', b / 2 - f.measureText('me llamo') / 2, 174, f, p(0xFFFFFFFF)); f = skia.Font(_tf('permanent-marker-400'), 118); s = 'Kiko Harerra'; n = f.measureText(s); x = b / 2 - n / 2; k1, k2 = d_(t, T_(14.17), T_(14.44)), d_(t, T_(14.50), T_(15.00)); w1 = f.measureText('Kiko '); c.clipRect(skia.Rect.MakeXYWH(x - 20, 190, 20 + w1 * k1 + (n - w1 + 40) * k2, 300)); c.drawString(s, x, 402, f, skia.Paint(AntiAlias=True, Color=0xFF14182E, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=4)); c.restore(); I, A = kort(S); return I * .92, A
POL = [polaroid('kesi/foto-01.jpg', 0, 1, .5, 'Kesi'), polaroid('gilli/foto-01.jpg', .02, .82, .5, 'Gilli', 1.1), polaroid('sivas/foto-01.jpg', .03, 1, .5, 'Sivas')]
BOA = [boarding(b, k, n, f, s, l) for b, k, _, l, n, f, s in BYER]
# (billede, start, x, y, vinkel, skala, fra-retning)
TING = [(POL[0], -9, 300, 1150, -11, .80, 0), (POL[2], -9, 1110, 1200, 9, .80, 0), (POL[1], -9, 716, 1420, -3, .88, 0)] + [(BOA[i], BYER[i][2] - START, *q) for i, q in enumerate(((560, 1010, -9, .80, 1), (890, 1210, 7, .80, -1), (560, 1420, -4, .82, 1), (870, 1640, 5, .84, -1)))]
def bag(rute): return None
def sand_kant(A, seed, k=.5):
    """lidt sand over kanten af det, der ligger der"""
    n = stoej(A.shape[1], A.shape[0], 7, seed, 3); h, w = A.shape; y, x = np.mgrid[0:h, 0:w]; e = np.minimum(np.minimum(x, w - 1 - x), np.minimum(y, h - 1 - y)) / 26.; return A * np.clip((n * 1.25 + e * .9 - k) * 9, 0, 1)
SK = [T[0][1] for T in TING]
def frame(t):
    dr = t / SEK; sol = np.ones((SH, SB), f32); v = 2.6 * math.sin(t * 1.05) + 1.2 * math.sin(t * 2.3 + 1); vv = 1.9 * math.sin(t * .9 + 2)
    P1, P2 = saet(PALM[0], 1270 + 12 * math.sin(t), 330, 20 + v, 1.05), saet(PALM[1], 60, 2060 + 9 * math.sin(t * 1.2), 200 + vv, 1.0); sol *= (1 - .93 * bloed(P1, 3.6)) * (1 - .93 * bloed(P2, 6.5))
    f0 = T_(9.62)
    if f0 - .3 < t < f0 + 1.1: k = (t - f0) / .80; sol *= 1 - .92 * bloed(saet(FLY, mix(-420, 1800, k), mix(2150, 60, k), 46.7, .60), 5)
    B = [(I, SK[i], x, y, r, s, t0, d) for i, ((I, A), t0, x, y, r, s, d) in enumerate(TING) if t > t0 - .13]
    if t > T_(13.10): B.append((*skilt(t), 720, 1250, -5, 1.06, T_(13.14), 1))
    lag = []
    for (I, A, x, y, r, s, t0, d) in B:
        k = d_(t, t0 - .13, t0) if t0 > -5 else 1; hj = (1 - k) ** 1.4; q = 1 + .30 * hj; vip = 0 if t0 < -5 else 3.2 * math.exp(-9 * max(0, t - t0)) * math.sin(38 * max(0, t - t0)); a = math.radians(r + d * 16 * hj + vip); c, sn = math.cos(a) * s * q, math.sin(a) * s * q; h, w = A.shape; X0, Y0 = x + d * -420 * hj, y - 260 * hj; M = f32([[c, -sn, X0 - c * w / 2 + sn * h / 2], [sn, c, Y0 - sn * w / 2 - c * h / 2]]); lag.append((cv2.warpAffine(I, M, (SB, SH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(A, M, (SB, SH), flags=cv2.INTER_AREA), hj))
    O = None
    # skyggen fra hver ting: kort og skarp, når den ligger ned, lang og blød i luften
    F, L = SOLSAND, sol.copy(); O = None; Bund = RUM.copy(); acc = np.zeros((SH, SB), f32); U = None
    G = [(F, Bund)]; I_ = F * 1.; R_ = Bund * 1.
    for (I, A, hj) in lag:
        n = 9 + 210 * hj; sh = cv2.warpAffine(A, f32([[1, 0, n * 1.0], [0, 1, n * .80]]), (SB, SH)); sh = bloed(sh, 2.2 + 26 * hj); I_ *= (1 - .95 * sh * (1 - A * 0))[..., None]; R_ *= (1 - .42 * bloed(A, 16 + 40 * hj))[..., None]; q = A[..., None]; I_ = I_ * (1 - q) + I * 1.02 * SOL.farve * q; R_ = R_ * (1 - q) + I * f32((.20, .26, .34)) * q
    return I_ * sol[..., None] + R_
def billede(t, V=None, ren=False):
    O = frame(t); z = 1.055 - .05 * blod(t / SEK) + .010 * slag(t, [i * BEAT + .02 for i in range(11)], 9); st = sum(8 * math.exp(-14 * (t - a)) * math.sin(70 * (t - a)) for a in [b[2] - START for b in BYER] + [T_(13.14)] if t >= a); cx, cy = SB / 2 + 10 * math.sin(t * .8), SH / 2 + 26 * (t / SEK - .5) + st
    M = f32([[z, 0, 540 - z * cx], [0, z, 960 - z * cy]]); O = cv2.warpAffine(O, M, (W, H), flags=cv2.INTER_LINEAR); k = d_(t, T_(9.60), T_(9.60) + .1) * (1 - d_(t, T_(9.95), T_(10.25)))
    I = fremkald(O, t, eks=1.62, gloed=.05, graense=1.1, korn=.020, vig=.50, tone=((.026, .010, 0), (.014, .002, -.022)), maet=1.14)
    if ren: return I
    I = skrift(I, L_, t, skygge=.35, kast=(15, 12, 2.2, .72)); vandmaerke(I, a=.34); maerkat(I, POV, t, 4.); return nummer(I, NR, TITEL, t)

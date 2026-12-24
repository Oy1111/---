"""5 YOUTUBE 2012 (efter Ukendt Kunstner-videoen): hele billedet er en gammel YouTube-side. I afspilleren kører en hjemmelavet lyrik-video med WordArt, klistermærker, gule bokse og en alt for stor musemarkør. TopGunn - Nik & Jay"""
from f16 import *
import bil
ORD, N, T = laes('r05'); V = os.environ.get('FOTO', ROD + '../v'); U = ROD + 'ud/'; O_ = [w[1] for w in ORD]; LIB = '/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf'
import f16
_gl = f16._tf
@lru_cache(None)
def _tf(n): return skia.Typeface.MakeFromFile(LIB % {'arial': 'Regular', 'arialb': 'Bold'}[n]) if n in ('arial', 'arialb') else _gl(n)
f16._tf = _tf; f16.skrift.cache_clear()
A_, B_, C_, D_, E_ = 0., 2.70, 5.66, 7.24, 8.54
SO, HV = (17, 17, 17), (255, 255, 255)
TX = Fraser(ORD, [(["PIGERNE VIL HA'", '*VORES* *AUTO,*', 'JA'], B_), (['FOR MIG OG', '*BENNY,*'], 3.58), (["VI' DE NYE", '*NIK* *&* *JAY*'], C_), (['NYE', '*NIK* *&* *JAY*'], D_, dict(y=520, cap=(80, 150), max=700)), (['SE', '*SOLNEDGANGEN*'], E_), (["VI' DE NYE", '*NIK* *&* *JAY,*'], T + .3)], y=352, cap=(94, 158), max=880, luft=40, mellem=.24)
REGN = [(255, 60, 50), (255, 160, 20), (255, 232, 40), (70, 210, 70), (50, 150, 255), (150, 70, 230)]; BLAA = [(255, 255, 255), (150, 214, 255), (36, 122, 232), (20, 74, 190)]; SOL = [(255, 246, 150), (255, 190, 50), (246, 92, 40), (176, 30, 70)]
def impact(c, o, a, z=1.): F = skrift(o['h'] / CAP); c.drawString(o['s'], o['x'], o['y'] + 7, F, P((0, 0, 0), .5 * a, o['h'] * .24, sloer=6)); c.drawString(o['s'], o['x'], o['y'], F, P((0, 0, 0), a, o['h'] * .20)); c.drawString(o['s'], o['x'], o['y'], F, P(HV, a))
def wordart(c, o, a, f, dyb=(16, 44, 120), vandret=False, spor=0, rad=None):
    h = o['h']; F = skrift(h / CAP); x, y, b = o['x'], o['y'], o['b']; g = lambda dx=0, dy=0: Sh(lin_((x + dx, 0), (x + dx + b, 0), f) if vandret else lin_((0, y - h + dy), (0, y + dy), f))
    for j in range(spor, 0, -1): dx, dy = rad(j); c.drawString(o['s'], x + dx, y + dy, F, P((255, 255, 255), a, h * .16)); c.drawString(o['s'], x + dx, y + dy, F, P((60, 10, 110), a, h * .10)); c.drawString(o['s'], x + dx, y + dy, F, g(dx, dy))
    for j in range(12, 0, -2): c.drawString(o['s'], x + j * .7, y + j, F, P(dyb, a, h * .13))
    c.drawString(o['s'], x, y, F, P(HV, a, h * .13)); c.drawString(o['s'], x, y, F, P(dyb, a, h * .05)); p = g(); p.setAlphaf(a); c.drawString(o['s'], x, y, F, p); c.save(); c.clipRect(R(x - 20, y - h * 1.1, x + b + 20, y - h * .52)); c.drawString(o['s'], x, y, F, P(HV, .26 * a)); c.restore()
@lru_cache(None)
def klister(fil, b, kant=11, y1=1.):
    """personen klippet ud med en tyk hvid kant, som i de gamle videoer"""
    I = cv2.imread(U + fil + '.jpg')[..., ::-1]; M = fri(U + fil + '.jpg'); h = int(b * I.shape[0] / I.shape[1]); I = cv2.resize(I, (b, h), interpolation=cv2.INTER_CUBIC).astype(f32) / 255; M = ss(.35, .75, cv2.resize(M, (b, h), interpolation=cv2.INTER_CUBIC)); I = np.clip(I + .6 * (I - pust(I, 2)), 0, 1); m = 30; I = cv2.copyMakeBorder(I, m, 0, m, m, cv2.BORDER_REPLICATE); M = cv2.copyMakeBorder(M, m, 0, m, m, cv2.BORDER_CONSTANT); K = ss(.2, .6, pust(cv2.dilate(M, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * kant + 1,) * 2)), 1.5)); A = K[..., None]; return til_skia(np.dstack([I * M[..., None] + (1 - M[..., None]), A]) * 255)
@lru_cache(None)
def foto(fil, x0=0, y0=0, x1=1, y1=1): I = cv2.imread(f'{V}/{fil}.jpg'); h, w = I.shape[:2]; I = I[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w), ::-1]; return til_skia(np.dstack([np.clip(I.astype(f32) * 1.12, 0, 255), np.full(I.shape[:2], 255, f32)]))
SM = skia.SamplingOptions(skia.CubicResampler.Mitchell())
def straaler(c, t, f0, f1, m=(540, 720)): c.drawPaint(P(f0)); [c.drawPath(sti([m, (m[0] + 1500 * np.cos(a), m[1] + 1500 * np.sin(a)), (m[0] + 1500 * np.cos(a + .17), m[1] + 1500 * np.sin(a + .17))]), P(f1)) for a in np.arange(0, 6.28, .349) + t * .35]; c.drawPaint(Sh(rad_(m[0], m[1], 620, [(255, 255, 255, .55), (255, 255, 255, 0.)])))
def gul(c, s, x, y, st, k=1., rot=0.):
    if k <= 0: return
    b = bred(s, st, 'arialb') + st * .9; h = st * 1.7; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.drawRect(R(-b / 2 + 6, -h / 2 + 8, b / 2 + 6, h / 2 + 8), P((0, 0, 0), .35, sloer=6)); c.drawRect(R(-b / 2, -h / 2, b / 2, h / 2), Sh(lin_((0, -h / 2), (0, h / 2), [(255, 250, 120), (250, 228, 40)]))); c.drawRect(R(-b / 2, -h / 2, b / 2, h / 2), P((206, 178, 20), 1, 3)); txt(c, s, 0, st * .36, st, SO, 'arialb'); c.drawCircle(b / 2 - 4, -h / 2 + 4, 15, P(SO)); txt(c, '×', b / 2 - 4, -h / 2 + 13, 27, HV, 'arialb'); c.restore()
def msn(c, x, y, s, f, a=1.):
    d = tuple(int(q * .7) for q in f)
    for q, g in ((9, HV), (0, None)):
        c.drawPath(blod([(x - s * .62 - q, y + q), (x - s * .56 - q, y - s * .62), (x, y - s * .86 - q), (x + s * .56 + q, y - s * .62), (x + s * .62 + q, y + q)]), P(g, a) if g else Sh(lin_((0, y - s * .9), (0, y), [tuple(min(255, z + 50) for z in f), f, d]))); c.drawCircle(x, y - s * 1.12, s * .40 + q, P(g, a) if g else Sh(rad_(x - s * .12, y - s * 1.26, s * .62, [tuple(min(255, z + 90) for z in f), f, d])))
def haand(c, x, y, s=1., greb=False, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); q = skia.Path()
    for x0, y0, x1, y1 in (((-16, -8, 8, 80), (8, 26 if not greb else 6, 32, 90), (30, 30 if not greb else 8, 54, 90), (52, 38 if not greb else 14, 74, 96)) if not greb else ((-16, 4, 10, 80), (8, 0, 34, 90), (32, 2, 56, 90), (54, 10, 76, 96))): q.addRRect(RR(x0, y0, x1, y1, 12))
    q.addRRect(RR(-18, 56, 76, 132, 22)); q.addPath(blod([(-14, 60), (-40, 46), (-52, 62), (-34, 92), (-6, 122)])); q = skia.Simplify(q) or q; c.drawPath(q, P((0, 0, 0), .35, 16, sloer=5)); c.drawPath(q, P(SO, 1, 12)); c.drawPath(q, P(HV)); [c.drawLine(x, 62, x, 92, P(SO, 1, 4)) for x in (9, 32, 54)]; c.restore()
def pil(c, x, y, s=1.): q = sti([(0, 0), (0, 92), (21, 72), (37, 108), (55, 100), (39, 65), (68, 63)]); c.save(); c.translate(x, y); c.scale(s, s); c.drawPath(q, P((0, 0, 0), .35, 14, sloer=5)); c.drawPath(q, P(SO, 1, 11)); c.drawPath(q, P(HV)); c.restore()
# ---------- det, der sker i afspilleren (0..1080, 300..1095) ----------
def sc_a(c, t):
    straaler(c, t, (92, 190, 246), (150, 218, 255)); c.drawRect(R(0, 960, 1080, 1100), Sh(lin_((0, 960), (0, 1100), [(110, 116, 126), (60, 64, 72)]))); [c.drawRect(R(x - (t * 0) % 200, 1030, x + 90, 1042), P((250, 240, 160))) for x in range(20, 1200, 190)]
    for i, (x, f) in enumerate(((120, (246, 96, 178)), (300, (255, 140, 200)), (800, (236, 80, 160)), (968, (255, 120, 190)))): k = tilbage((t - .02 - .11 * i + (.5 if i < 2 else 0)) / .22); h = 24 * abs(np.sin(np.pi * 1.583 * t + i)); k > 0 and msn(c, x, 985 + 260 * (1 - k) - h, 150, f)
    k = ud((t - O_[3] + .16) / .34); x = 540 + 1300 * (1 - k); s = (t - O_[3]) > .1; k > 0 and bil.tegn(c, 'papir', x, 1062 - (5 * abs(np.sin(9.95 * t)) if s else 0), 760, 'side', lak='#d42222', maerke='bmw', hjul=-x)
    r = np.random.default_rng(1)
    for j in range(22):
        u = t - 1.45 - j * .045
        if u > 0: v = u * r.uniform(.7, 1.2); x, y = r.uniform(40, 1040), 1050 - 700 * v; f = REGN[j % 6]; c.drawPath(_hj(x + 24 * np.sin(5 * v + j), y, 26 + 14 * r.random()), P(HV, 1, 9)); c.drawPath(_hj(x + 24 * np.sin(5 * v + j), y, 26 + 14 * r.random()), P((240, 40, 90)))
    t > 2.26 and gul(c, 'JA!!!', 846, 640, 66, float(tilbage((t - 2.28) / .16)), 7)
def _hj(x, y, r): q = skia.Path(); q.moveTo(x, y + r * .9); q.cubicTo(x - r * 1.7, y - r * .1, x - r * .95, y - r * 1.25, x, y - r * .4); q.cubicTo(x + r * .95, y - r * 1.25, x + r * 1.7, y - r * .1, x, y + r * .9); q.close(); return q
def eng(c, t):
    c.drawPaint(Sh(lin_((0, 300), (0, 900), [(60, 130, 232), (130, 190, 250), (206, 232, 255)]))); [c.drawOval(R(x + 30 * t - w, y - w * .22, x + 30 * t + w, y + w * .22), P(HV, .85, sloer=22)) for x, y, w in ((150, 420, 190), (620, 380, 240), (900, 520, 180), (330, 560, 150))]
    c.drawPath(blod([(-60, 960), (240, 850), (560, 800), (900, 870), (1150, 830), (1150, 1200), (-60, 1200)]), Sh(lin_((0, 800), (0, 1100), [(130, 200, 60), (70, 150, 30)])))
def to(c, t, t0, b=560, y=1100, h=0):
    k = tilbage((t - t0) / .28, 1.1); hop = 16 * abs(np.sin(np.pi * 1.583 * t)); a, d = klister('tg_a', b), klister('tg_b', b)
    if k > 0: c.drawImageRect(d, R(1080 - b * .94 + 700 * (1 - k), y - hop - b * d.height() / d.width() + 34, 1080 + b * .06 + 700 * (1 - k), y - hop + 34), SM); c.drawImageRect(a, R(-b * .06 - 700 * (1 - k), y - 16 + hop - b * a.height() / a.width() + 34, b * .94 - 700 * (1 - k), y - 16 + hop + 34), SM)
def stjerne(c, x, y, r, t, s, f=(230, 30, 40)): q = sti([(x + (r if i % 2 else r * .80) * np.cos(i * np.pi / 14 + t), y + (r if i % 2 else r * .80) * np.sin(i * np.pi / 14 + t)) for i in range(28)]); c.drawPath(q, P(HV, 1, 12)); c.drawPath(q, P(f)); c.save(); c.translate(x, y); c.rotate(-12); txt(c, s, 0, r * .16, r * .46, (255, 240, 60), 'arialb'); c.restore()
def sc_b(c, t):
    eng(c, t); to(c, t, 2.74); k = tilbage((t - O_[12] + .06) / .16)
    if k > 0: stjerne(c, 540, 1000, 104 * k, .6 * t, 'NYHED!')
def sc_d(c, t):
    k = ss(D_, E_, t); c.drawPaint(Sh(lin_((0, 300), (0, 880), [(52, 24, 84), (190, 56, 84), (255, 130, 50), (255, 214, 110)]))); y = 690 + 190 * k; c.drawCircle(540, y, 300, P((255, 220, 130), .5, sloer=70)); c.drawCircle(540, y, 138, P((255, 246, 190))); c.drawRect(R(0, 868, 1080, 1100), Sh(lin_((0, 868), (0, 1100), [(214, 92, 60), (110, 34, 72), (50, 16, 54)]))); r = np.random.default_rng(3)
    for j in range(42): yy = 876 + 215 * (j / 42) ** 1.2; b = (40 + 150 * j / 42) * r.uniform(.4, 1); x = 540 + r.uniform(-1, 1) * (40 + 3.2 * j) + 8 * np.sin(9 * t + j); c.drawRRect(RR(x - b / 2, yy, x + b / 2, yy + 5, 3), P((255, 226, 140), .8 * (.5 + .5 * np.sin(11 * t + 2 * j))))
    [c.drawPath(sti([(x + 260 * (t - D_) - 30, yy - 12 * np.sin(12 * t + x)), (x + 260 * (t - D_), yy), (x + 260 * (t - D_) + 30, yy - 12 * np.sin(12 * t + x))], False), P((40, 12, 30), 1, 6)) for x, yy in ((60, 640), (150, 600), (210, 660))]
    c.save(); c.saveLayer(); to(c, t, D_ - 1, 430, 1100); c.drawRect(R(0, 300, 1080, 1100), skia.Paint(Color4f=skia.Color4f(1, .42, .16, .30), BlendMode=skia.BlendMode.kSrcATop)); c.restore(); c.restore(); txt(c, 'optaget med min mors kamera', 560, 1078, 27, (0, 0, 0), 'arialb', p=P((0, 0, 0), 1, 7)); txt(c, 'optaget med min mors kamera', 560, 1078, 27, (255, 240, 50), 'arialb')
def sc_e(c, t): straaler(c, t, (255, 196, 40), (255, 226, 110)); to(c, t, E_ - .05, 520)
def spiller(c, t):
    c.save(); c.clipRect(R(0, 300, 1080, 1095)); L = [(A_, sc_a), (B_, sc_b), (D_, sc_d), (E_, sc_e)]; i = max(j for j in range(4) if t >= L[j][0] - 1e-6 or j == 0); (sc_b if C_ <= t < D_ else L[i][1])(c, t)
    for a, f in L[1:] + [(T, sc_a)]:                 # Movie Maker-overgange: stjerne, viskeren, cirkel, stjerne
        u = (t - a + .20) / .20
        if 0 < u < 1:
            r = 1150 * u ** 1.3; c.save()
            if f in (sc_b, sc_a): q = sti([(540 + (r if j % 2 == 0 else r * .42) * np.sin(j * np.pi / 5), 700 - (r if j % 2 == 0 else r * .42) * np.cos(j * np.pi / 5)) for j in range(10)])
            else: q = skia.Path(); q.addCircle(540, 700, r)
            c.drawPath(q, P(HV, 1, 26)); c.clipPath(q, True); f(c, t if f is not sc_a else t - T); c.restore()
    c.restore()
def tekst_(c, t):
    for o, k, u in TX.nu(t):
        a = 1 - u; i = next(j for j, F in enumerate(TX.F) if o in F[0]); z = 1 + .35 * (1 - float(ud(k))) if o['st'] == 'k' else 1; a *= min(1, k * 2); c.save(); c.translate(o['x'] + o['b'] / 2, o['y'] - o['h'] / 2); c.scale(z, z); c.translate(-o['x'] - o['b'] / 2, -o['y'] + o['h'] / 2)
        if i == 3: c.drawString(o['s'], o['x'], o['y'], skrift(o['h'] / CAP * (.92 if o['st'] == 'k' else 1), 'comic-neue-700'), P((210, 20, 30) if o['st'] == 'k' else SO, a))
        elif o['st'] == 'n': impact(c, o, a)
        elif i == 2: q = t - O_[13]; n = int(np.clip(q / .55, 0, 1) * 12); wordart(c, o, a, REGN[::-1], (70, 20, 130), False, n, lambda j: (90 * np.sin(j * .42 + 2.2 * q) * min(1, j / 5), -j * 0 + 26 * j - 9 * j * np.cos(q)))
        elif i == 4: wordart(c, o, a, SOL, (110, 20, 60))
        else: wordart(c, o, a, BLAA if i in (0, 1) else REGN, (16, 44, 120) if i in (0, 1) else (120, 20, 90), i == 5)
        c.restore()
# ---------- siden ----------
def side(c, t):
    c.drawRect(R(-200, -200, 1700, 2500), P((238, 238, 238))); c.drawRect(R(-200, -200, 1700, 6), Sh(lin_((0, -140), (0, 6), [(30, 92, 214), (70, 140, 240), (198, 218, 246)]))); c.drawRRect(RR(-60, 14, 500, 90, 12), P((246, 248, 252))); c.drawRRect(RR(-60, 14, 500, 90, 12), P((130, 150, 190), 1, 3)); txt(c, 'TopGunn - Nik & Jay (LYRICS)', 24, 62, 30, (60, 60, 60), 'arial', just='v'); txt(c, '×', 472, 62, 36, (90, 90, 90), 'arialb'); c.drawRect(R(-200, 76, 1700, 160), Sh(lin_((0, 76), (0, 160), [(255, 255, 255), (238, 238, 238)]))); txt(c, 'You', 16, 132, 50, SO, 'archivo-900', just='v'); c.drawRRect(RR(112, 88, 236, 144, 14), Sh(lin_((0, 88), (0, 144), [(230, 60, 50), (180, 20, 20)]))); txt(c, 'Tube', 174, 131, 46, HV, 'archivo-900')
    c.drawRect(R(268, 92, 640, 142), P(HV)); c.drawRect(R(268, 92, 640, 142), P((190, 190, 190), 1, 3)); c.drawRect(R(640, 92, 720, 142), Sh(lin_((0, 92), (0, 142), [(250, 250, 250), (216, 216, 216)]))); c.drawCircle(676, 113, 12, P((90, 90, 90), 1, 5)); c.drawLine(685, 122, 696, 134, P((90, 90, 90), 1, 6)); [txt(c, s, x, 128, 30, (80, 80, 80), 'arial', just='v') for s, x in (('Gennemse', 750), ('Film', 910), ('Upload', 986))]
    txt(c, 'TopGunn - Nik & Jay (TEKST / LYRICS) HD', 14, 206, 42, (34, 34, 34), 'arialb', just='v'); txt(c, 'rapfradk', 14, 268, 32, (30, 80, 180), 'arialb', just='v'); fo = ss(9.02, 9.10, t) * (t < T - .06); c.drawRRect(RR(170, 230, 400, 286, 8), Sh(lin_((0, 230), (0, 286), [(255, 224, 110), (246, 180, 30)] if fo < .5 else [(236, 236, 236), (206, 206, 206)]))); c.drawRRect(RR(170, 230, 400, 286, 8), P((196, 140, 20) if fo < .5 else (150, 150, 150), 1, 2.5)); txt(c, '✓' if 0 else ('+  Abonner' if fo < .5 else 'Abonnerer'), 285, 269, 31, (60, 40, 0), 'arialb'); c.drawRRect(RR(414, 230, 610, 286, 8), P((248, 248, 248))); c.drawRRect(RR(414, 230, 610, 286, 8), P((190, 190, 190), 1, 2.5)); txt(c, '47 videoer', 512, 268, 29, (60, 60, 60), 'arial')
    k = t / T; y = 1095; c.drawRect(R(0, y, 1080, y + 78), Sh(lin_((0, y), (0, y + 78), [(52, 52, 52), (14, 14, 14)]))); c.drawRect(R(0, y, 1080, y + 12), P((90, 90, 90))); c.drawRect(R(0, y, min(1080, 1080 * (k + .25)), y + 12), P((150, 150, 150))); c.drawRect(R(0, y, 1080 * k, y + 12), P((222, 20, 20))); c.drawCircle(1080 * k, y + 6, 15, P((236, 236, 236))); [c.drawRect(R(x, y + 30, x + 9, y + 62), P((226, 226, 226))) for x in (36, 54)]; c.drawPath(sti([(112, y + 38), (124, y + 38), (140, y + 26), (140, y + 66), (124, y + 54), (112, y + 54)]), P((210, 210, 210))); [c.drawArc(R(130 - q, y + 46 - q, 150 + q, y + 46 + q), -45, 90, False, P((210, 210, 210), 1, 4)) for q in (4, 12)]; txt(c, f'0:{int(t):02d} / 0:10', 200, y + 57, 30, (220, 220, 220), 'arialb', just='v'); txt(c, '360p' if t < C_ else '240p', 800, y + 57, 30, (220, 220, 220), 'arialb'); [c.drawRect(R(x, y + 30, x + b, y + 60), P((210, 210, 210), 1, 4)) for x, b in ((870, 34), (936, 46), (1012, 40))]
    li = ss(8.72, 8.80, t) * (t < T - .06); c.drawRRect(RR(10, 1190, 262, 1246, 7), P((250, 250, 250) if li < .5 else (214, 236, 206))); c.drawRRect(RR(10, 1190, 262, 1246, 7), P((190, 190, 190) if li < .5 else (90, 170, 60), 1, 3)); tom(c, 38, 1220, 1., (90, 90, 90) if li < .5 else (50, 140, 30)); txt(c, 'Synes godt om', 62, 1229, 28, (60, 60, 60), 'arialb', just='v')
    for x0, x1, s in ((276, 336, ''), (354, 470, 'Føj til'), (486, 580, 'Del'), (596, 656, '')): c.drawRRect(RR(x0, 1190, x1, 1246, 7), P((250, 250, 250))); c.drawRRect(RR(x0, 1190, x1, 1246, 7), P((190, 190, 190), 1, 3)); s and txt(c, s, (x0 + x1) / 2, 1229, 28, (60, 60, 60), 'arialb')
    tom(c, 306, 1218, -1, (90, 90, 90)); c.drawPath(sti([(616, 1236), (616, 1204), (640, 1204), (634, 1212), (640, 1220), (616, 1220)]), P((90, 90, 90))); v = 301 if t < O_[13] else 301 + (5499699 + (li > .5)) * float(ss(O_[13], O_[13] + .9, t)); s = '301+' if v < 302 else f'{int(v):,}'.replace(',', '.'); z = 1 + .35 * float(ss(O_[13] - .05, O_[13] + .1, t) * (1 - ss(5.0, 5.3, t))); txt(c, s, 1062, 1234, 48 * z, (60, 60, 60), 'arialb' if z > 1.05 else 'arial', just='h'); c.drawRect(R(800, 1256, 1062, 1263), P((60, 160, 40))); c.drawRect(R(1056, 1256, 1062, 1263), P((200, 40, 30))); txt(c, '2.014 synes godt om, 3 synes ikke om', 1062, 1290, 23, (120, 120, 120), 'arial', just='h')
    txt(c, 'Uploadet af ', 14, 1330, 28, (110, 110, 110), 'arial', just='v'); txt(c, 'rapfradk', 162, 1330, 28, (30, 80, 180), 'arial', just='v'); txt(c, 'den 24/12/2012', 276, 1330, 28, (110, 110, 110), 'arial', just='v'); [txt(c, s, 14, 1378 + 42 * i, 31, (50, 50, 50), 'arial', just='v') for i, s in enumerate(('TopGunn - Nik & Jay (tekst / lyrics)', 'ENDELIG FÆRDIG!!! lavet i Movie Maker :D', 'husk at synes godt om og abonnere <3'))]; txt(c, 'Vis mere', 540, 1530, 28, (80, 80, 80), 'arialb'); c.drawLine(10, 1550, 1070, 1550, P((210, 210, 210), 1, 3)); txt(c, 'Bedste kommentarer', 14, 1602, 30, (120, 120, 120), 'arial', just='v')
    for i, (s, n, u) in enumerate((('tommel op hvis du stadig hører den', 'skaterdrengen_97', '5.012'), ('301+ lol', 'xX_mie_Xx', '88'), ('de nye nik og jay er da dem her :D', 'mors_kamera', '41'), ('first!!', 'dj_kasper', '3'))): txt(c, s, 24, 1658 + 104 * i, 32, (34, 34, 34), 'arial', just='v'); txt(c, n, 24, 1698 + 104 * i, 26, (30, 80, 180), 'arial', just='v'); b = 40 + bred(n, 26, 'arial'); txt(c, '1 time siden', b, 1698 + 104 * i, 26, (130, 130, 130), 'arial', just='v'); txt(c, u, b + 170, 1698 + 104 * i, 26, (50, 150, 40), 'arial', just='v')
    for i, (f, a, b, u, x0, x1) in enumerate((('yt_nikjay/hot_3', 'Nik & Jay - Hot', '2:58', '1.204.118', .3, .92), ('yt_nikjay/boing_2', 'Nik & Jay - Boing!', '3:21', '987.402', .3, .95), ('yt_topgunn/tilbud_2', 'TopGunn - Tilbud', '3:40', '612.009', .1, .9), ('yt_nikjay/laekker_3', 'Nik & Jay - Lækker', '3:12', '845.771', .25, .95), ('yt_nikjay/love_1', 'Nik & Jay', '3:33', '502.119', .2, .95))): yy = 300 + 176 * i; c.save(); c.clipRect(R(1100, yy, 1330, yy + 150)); q = foto(f, x0, .14, x1, .86); c.drawImageRect(q, R(1100, yy, 1330, yy + 150), SM); c.restore(); c.drawRect(R(1268, yy + 118, 1326, yy + 146), P((0, 0, 0), .8)); txt(c, b, 1297, yy + 140, 22, HV, 'arialb'); txt(c, a, 1344, yy + 34, 27, (30, 80, 180), 'arialb', just='v')
def tom(c, x, y, s, f): c.save(); c.translate(x, y); c.scale(abs(s), s); c.drawRRect(RR(-18, -4, -9, 16, 2), P(f)); c.drawPath(blod([(-5, 14), (-5, -4), (3, -18), (9, -16), (7, -4), (18, -3), (15, 15), (2, 16)]), P(f)); c.restore()
def paint_(c, t):
    k = tilbage((t - C_) / .20, .9) * (1 - ss(D_ - .16, D_, t))
    if k <= 0: return
    c.save(); c.translate(540, 860); c.scale(k, k); c.translate(-540, -860); x0, y0, x1, y1 = 60, 380, 1020, 1440; c.drawRect(R(x0 + 14, y0 + 22, x1 + 14, y1 + 22), P((0, 0, 0), .5, sloer=20)); c.drawRRect(RR(x0, y0, x1, y1, 12), P((20, 78, 210))); c.drawRRect(RR(x0, y0, x1, y0 + 64, 12), Sh(lin_((0, y0), (0, y0 + 64), [(90, 160, 255), (24, 92, 226), (18, 76, 206)]))); txt(c, 'nik_og_jay_ny.bmp - Paint', x0 + 24, y0 + 44, 31, HV, 'arialb', just='v')
    for i, s in enumerate(('_', '□', '×')): c.drawRRect(RR(x1 - 156 + 50 * i, y0 + 10, x1 - 112 + 50 * i, y0 + 54, 7), P((226, 70, 40) if i == 2 else (60, 120, 236))); c.drawRRect(RR(x1 - 156 + 50 * i, y0 + 10, x1 - 112 + 50 * i, y0 + 54, 7), P(HV, .9, 2.5)); txt(c, s, x1 - 134 + 50 * i, y0 + 44, 32, HV, 'arialb')
    c.drawRect(R(x0 + 8, y0 + 64, x1 - 8, y1 - 8), P((236, 233, 216))); [txt(c, s, x0 + 24 + 106 * i, y0 + 98, 27, SO, 'arial', just='v') for i, s in enumerate(('Filer', 'Rediger', 'Vis', 'Billede', 'Farver', 'Hjælp'))]; c.drawRect(R(x0 + 100, y0 + 114, x1 - 24, y1 - 140), P(HV)); c.drawRect(R(x0 + 100, y0 + 114, x1 - 24, y1 - 140), P((130, 130, 130), 1, 3)); TG = '⬚'
    for i in range(16): xx, yy = x0 + 16 + 40 * (i % 2), y0 + 120 + 42 * (i // 2); c.drawRect(R(xx, yy, xx + 37, yy + 38), P((250, 248, 240) if i == 7 else (228, 225, 208))); c.drawRect(R(xx, yy, xx + 37, yy + 38), P((160, 158, 146), 1, 2)); c.drawPath(sti([(xx + 9, yy + 28), (xx + 26, yy + 10), (xx + 30, yy + 14), (xx + 13, yy + 31)]), P(((60, 90, 200), (210, 60, 50), (60, 150, 70), (240, 180, 40))[i % 4]))
    F = [(0, 0, 0), (128, 128, 128), (128, 0, 0), (128, 128, 0), (0, 128, 0), (0, 128, 128), (0, 0, 128), (128, 0, 128), (255, 128, 64), (0, 128, 255), (255, 255, 255), (192, 192, 192), (255, 0, 0), (255, 255, 0), (0, 255, 0), (0, 255, 255), (0, 0, 255), (255, 0, 255), (255, 255, 128), (128, 255, 255)]; [(c.drawRect(R(x0 + 110 + 46 * (i % 10), y1 - 126 + 46 * (i // 10), x0 + 150 + 46 * (i % 10), y1 - 86 + 46 * (i // 10)), P(f)), c.drawRect(R(x0 + 110 + 46 * (i % 10), y1 - 126 + 46 * (i // 10), x0 + 150 + 46 * (i % 10), y1 - 86 + 46 * (i // 10)), P((120, 120, 120), 1, 2))) for i, f in enumerate(F)]
    c.save(); c.clipRect(R(x0 + 102, y0 + 116, x1 - 26, y1 - 142)); q = foto('yt_nikjay/hot_1', .0, .13, 1., .87); c.save(); c.translate(330, 1000); c.rotate(-4); c.drawRect(R(-150, -100, 150, 100), P((90, 90, 90), 1, 3)); c.drawImageRect(q, R(-148, -98, 148, 98), SM); c.restore(); txt(c, 'dem fra dengang', 330, 1150, 32, SO, 'comic-neue-700')
    for f, x, u in (('tg_a', 640, 0), ('tg_b', 830, .07)): im = klister(f, 330); k2 = tilbage((t - O_[16] + .1 - u) / .2); h = 330 * im.height() / im.width(); k2 > 0 and c.drawImageRect(im, R(x - 165, 1300 - h * k2, x + 165, 1300 - h * k2 + h), SM)
    k3 = np.clip((t - O_[18] + .02) / .30, 0, 1); q = blod([(470, 900), (520, 850), (580, 846), (640, 880)], False); m = skia.PathMeasure(q, False); z = skia.Path(); m.getSegment(0, m.getLength() * k3, z, True); c.drawPath(z, P((220, 20, 30), 1, 12)); pt = m.getPosTan(m.getLength() * k3)[0]
    if k3 >= 1: c.drawPath(sti([(604, 896), (646, 884), (636, 840)], False), P((220, 20, 30), 1, 12)); kk = np.clip((t - O_[18] - .32) / .36, 0, 1); q = blod([(560, 1010), (640, 900), (780, 880), (920, 930), (960, 1060), (900, 1220), (720, 1270), (590, 1200), (556, 1060), (600, 930)], False); m = skia.PathMeasure(q, False); z = skia.Path(); m.getSegment(0, m.getLength() * kk, z, True); c.drawPath(z, P((220, 20, 30), 1, 10)); pt = m.getPosTan(m.getLength() * kk)[0]
    if k3 > 0: c.save(); c.translate(pt.x(), pt.y()); c.rotate(38); c.drawRect(R(-13, -128, 13, -26), P(SO, 1, 8)); c.drawPath(sti([(-13, -26), (13, -26), (0, 0)]), P(SO, 1, 8)); c.drawPath(sti([(-13, -26), (13, -26), (0, 0)]), P((246, 214, 160))); c.drawRect(R(-13, -128, 13, -26), P((250, 200, 40))); c.drawRect(R(-13, -140, 13, -118), P((240, 120, 130))); c.restore()
    c.restore(); c.restore()
# ---------- musen: (tid, x, y, klik) ----------
MU = [(0., 690, 1010, 0), (.85, 700, 930, 0), (1.42, 760, 760, 1), (2.25, 880, 700, 1), (2.9, 560, 980, 0), (3.84, 560, 1010, 1), (4.3, 830, 640, 1), (5.4, 900, 1210, 0), (5.72, 980, 420, 0), (7.2, 600, 1180, 0), (7.7, 540, 1090, 1), (8.35, 300, 1230, 0), (8.72, 160, 1226, 1), (9.02, 280, 262, 1), (9.36, 400, 1420, 1), (T, 690, 1010, 0)]
def mus(t):
    i = max(j for j in range(len(MU)) if t >= MU[j][0] - 1e-6); a, b = MU[i], MU[min(i + 1, len(MU) - 1)]; k = ss(b[0] - min(.34, b[0] - a[0]), b[0] - .03, t) if b[0] > a[0] else 0; return a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k, next((t - m[0] for m in MU if m[3] and 0 <= t - m[0] < .24), None)
KAM = [(0., 1.03, 524, 930), (2.6, 1.0, 540, 960), (2.8, 1.04, 540, 930), (4.1, 1.04, 540, 930), (4.35, .90, 600, 1000), (5.3, .90, 600, 1000), (5.6, 1.0, 540, 940), (7.2, 1.03, 540, 940), (7.5, 1.13, 540, 830), (8.4, 1.16, 540, 830), (8.62, .98, 546, 965), (9.9, .98, 546, 965), (T, 1.03, 524, 930)]
def kam(t): i = max(j for j in range(len(KAM)) if t >= KAM[j][0] - 1e-6); a, b = np.array(KAM[i]), np.array(KAM[min(i + 1, len(KAM) - 1)]); k = ss(a[0], b[0], t) if b[0] > a[0] else 0; return (a + (b - a) * k)[1:]
def billede(n):
    t = n / 30; z, cx, cy = kam(t); b = .008 * np.exp(-((t * 1.5833) % 1) * 5)
    def tegn(c):
        c.translate(540, 960); c.scale(z + b, z + b); c.translate(-cx, -cy); side(c, t); spiller(c, t); not (C_ - .02 <= t < D_ - .1) and tekst_(c, t)
        if E_ <= t: k = ss(E_ + .02, E_ + .2, t) * (1 - ss(T - .12, T, t)); c.drawRRect(RR(30, 1330 + 60 * (1 - k), 1050, 1760 + 60 * (1 - k), 14), P(HV, .96 * k)); c.drawRRect(RR(30, 1330 + 60 * (1 - k), 1050, 1760 + 60 * (1 - k), 14), P((170, 190, 220), k, 4)); slut(c, t, 8.72, 170, 1450, SO, (214, 30, 40), .30, 1.25, t1=T - .02)
        if C_ - .1 < t < D_: c.drawRect(R(-200, -200, 1700, 2500), P((20, 40, 80), .55 * float(ss(C_, C_ + .15, t) * (1 - ss(D_ - .16, D_, t))))); paint_(c, t); tekst_(c, t)
        x, y, kl = mus(t); kl is not None and (c.drawCircle(x, y, 26 + 150 * kl, P((255, 226, 40), .85 * (1 - kl / .24), 9)), c.drawCircle(x, y, 40, P((255, 236, 90), .5)))
        pege = (8.4 < t < 9.75) or t > 1.3 and t < 2.5 or 3.7 < t < 4.7; C_ + .1 < t < D_ - .1 or (haand(c, x + 4, y + 6, 1.05, False) if pege else pil(c, x, y, 1.1))
    O = flade(tegn)[..., :3]
    def top(c): note(c, t, 'POV: du finder den på\nYouTube i 2012', 'TopGunn – Nik & Jay', y=1360, til=3.5); vand(c, 1835, (20, 20, 20), .26)
    O = oven(O, flade(top)); u = t - O_[13]; O = O + .10 * np.exp(-u / .06) * (0 <= u < .3); O = O + stoej(3, W, H, .8)[..., None] * .004; q = pust(O, .9); return ud8(O + .35 * (O - q))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

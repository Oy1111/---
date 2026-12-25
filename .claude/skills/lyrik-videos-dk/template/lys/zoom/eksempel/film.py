"""Stor Mand: ét kamera, der trækker sig ud hele vejen. Hvert billede viser sig at være en lille ting i det næste, og til sidst sidder det hele på én stor mand, som selv står på kortet, filmen begyndte med.
python3 film.py ark ud.jpg kolonner n…  |  python3 film.py video ud.mp4 fra til"""
import os, sys, json, math, functools, numpy as np, cv2, skia
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from tryk import S_, ROD
from pen import *
import lys as LY
HER = os.path.dirname(os.path.abspath(__file__)); W, HH, FPS = 1080, 1920, 30; J = json.load(open(HER + '/ord.json')); T = [o[1] for o in J['ord']]; LI = J['linje']; TOT = J['T']; N = round(TOT * FPS); SLAG = TOT / 136; S0 = .10          # et slag i klippet
np.seterr(all='ignore'); pi = math.pi; R_ = skia.Rect.MakeLTRB; SAM = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
@functools.lru_cache(None)
def pl(n):
    a = cv2.imread(f'{ROD}/pl/{n}.png', -1); b = tuple(map(float, open(f'{ROD}/pl/{n}.txt').read().split())); a = cv2.cvtColor(a, cv2.COLOR_BGR2RGBA if a.shape[2] == 3 else cv2.COLOR_BGRA2RGBA)
    q = skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType); S = skia.Surface(a.shape[1], a.shape[0]); S.getCanvas().clear(0); S.getCanvas().drawImage(q, 0, 0); return S.makeImageSnapshot(), b          # lagt om til forganget alfa, så kanterne er rene, når billedet bliver lille
def vis(c, n, a=1., bl=None, b=None):
    im, q = pl(n); p = skia.Paint(AntiAlias=True, Alphaf=a); bl and p.setBlendMode(bl); c.drawImageRect(im, R_(0, 0, im.width(), im.height()), R_(*(b or q)), SAM, p)
def slag(t, fald=7.): x = ((t - S0) / SLAG) % 1.; return math.exp(-fald * x * SLAG)
def takt(t): return (t - S0) / SLAG
def ind(t, a, l=.25): return ud(d_(t, a, a + l))
def fjed(t, a, st=1., f=3.2, d=6.):
    """fjeder: 0 før a, lander på 1 med et lille overskud"""
    x = t - a; return 0. if x <= 0 else 1 - math.exp(-d * x) * math.cos(2 * pi * f * x) * (1 if st else 1)
def skygge(c, p, dx=8, dy=14, s=14, a=.40): c.save(); c.translate(dx, dy); q = P((.03, .05, .22), None, a); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s)); c.drawPath(p, q) if isinstance(p, skia.Path) else c.drawRect(p, q); c.restore()
A_ = lambda cx, cy, s, rot=0.: (complex(cx, cy), s * complex(math.cos(math.radians(rot)), math.sin(math.radians(rot))))
MID = complex(540, 960)
def saet(c, A): z, a = A; q = z - a * MID; c.concat(skia.Matrix.MakeAll(a.real, -a.imag, q.real, a.imag, a.real, q.imag, 0, 0, 1))
RAM = R_(-46, -46, 1126, 1966); RUND = skia.Path(); RUND.addCircle(540, 960, 1116)
class Niv:
    """et niveau: A = hvor det forrige billede sidder (midte, størrelse, drej), maske = formen, det er klippet i"""
    A = None; maske = RAM; hul = False; foelg = False
    def barn(s, t): return s.A
    def bund(s, c, t): pass
    def over(s, c, t, u): pass
def tid(k, i): return T[LI[k] + i]
OR = lambda k: [(o[0], i) for i, o in enumerate(J['ord']) if LI[k] <= i < LI[k + 1]]
# ---------------------------------------------------------------- 0 Jylland
class Kort(Niv):
    A = A_(560, 1090, .064, -5); tx = Tekst(T, (240, 185, [("JEG'", 0), ('I', 2), ('JYLLAND', 3)]), (412, 185, [('BRÆNDER', 4), ('CALI-', 5), ('WEED', 6)]), gul=(3, 5, 6))
    def bund(s, c, t):
        vis(c, 'kort')
        for n, x, y, d in (('Aalborg', 535, 817, (-128, 8)), ('Esbjerg', 375, 1319, (-6, 52)), ('Skagen', 622, 554, (-128, 22)), ('Århus', 560, 1090, (0, 128))): (n not in ('Århus', 'Sønderjylland')) and c.drawPath(sti(cirkel(x, y, 7, 8), 1, 3, True), P(MB)); n != 'Århus' and haand(c, n, x + d[0], y + d[1], 46, rot=-3)
        c.save(); saet(c, s.A); r = R_(-105, -105, 1185, 2025); skygge(c, r, 60, 110, 90, .55); c.drawRect(r, P(PA)); c.restore()
    def over(s, c, t, u):
        c.save(); saet(c, s.A); c.drawCircle(540, -150, 108, P(MB)); c.drawCircle(540, -160, 94, P(GU)); c.drawCircle(505, -195, 24, P(CR)); c.restore()
        haand(c, 'Århus', 700, 1128, 58, rot=-4); streg(c, [(640, 1118), (622, 1110), (606, 1100)], 4, t=t)
        k = ind(t, .72, .30); p = slag(t); g = d_(t, T[4] - .05, T[4] + .2)          # jointen lægges på kortet og brænder på ordet
        c.save(); c.translate(905 + 420 * (1 - k), 1130 + 330 * (1 - k)); c.rotate(-108 + 30 * (1 - k)); im, b = pl('joint'); w, h = b[2], b[3]; c.translate(-w / 2, -h / 2); skygge(c, R_(10, h * .3, w - 30, h * .72), 4, -14, 12, .4); vis(c, 'joint')
        if g > 0: q = P(GU, None, .85 * g * (.6 + .4 * p)); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)); q.setBlendMode(skia.BlendMode.kScreen); c.drawCircle(w - 40, h * .5, 58 + 10 * p, q); c.drawPath(sti(cirkel(w - 46, h * .5, 36, 9, 32), 5, int(t * 12) % 7, True), P((1., .62, .05), None, .95 * g)); [c.drawCircle(w - 46 + 26 * math.cos(i * 2.4 + t), h * .5 + 20 * math.sin(i * 3.1 + 2 * t), 3.5, P((1., .93, .55), None, g)) for i in range(6)]
        c.restore()
        if g > 0:
            ex, ey = 838, 800
            for i, v in enumerate(np.linspace(-pi * .95, -pi * .05, 7)): r0 = 40 + 8 * p; streg(c, [(866 + r0 * math.cos(v), 868 + r0 * math.sin(v)), (866 + (r0 + 16 + 22 * p) * math.cos(v), 868 + (r0 + 16 + 22 * p) * math.sin(v))], 6, a=g, t=t, seed=i)
            for i in range(4):
                Z = [(ex + 14 * i + (18 + 5 * j) * math.sin(j * .75 - 3.4 * t + i * 1.9) - 7 * j, ey - 25 * j) for j in range(12)]; k2 = d_(t, T[4] + .1 * i, T[4] + .8 + .2 * i); streg(c, Z, 5.5 - i, a=.75, t=t, seed=i, rys=1.6, k=k2)
        s.tx.tegn(c, t)
# ---------------------------------------------------------------- 1 pladen: tanker kører om en Evergreen
class Plade(Niv):
    A = A_(540, 1150, .1655); maske = RUND; tx = Tekst(T, (225, 176, [("MIN'", 7), ('TANKER', 8), ('KØRER', 9)]), (392, 176, [('OM', 10), ('EN', 11), ('EVERGREEN', 12)]), gul=())
    def drej(s, t): x = max(0., t - (T[7] - .1)); return 360 * .5555 * (x - .35 * (1 - math.exp(-x / .35)))          # 33 omdrejninger i minuttet, starter blødt
    def barn(s, t): return A_(540, 1150, .1655, s.drej(t))
    def bund(s, c, t): vis(c, 'plade'); c.drawCircle(540, 1150, 188, P(PA))
    def over(s, c, t, u):
        c.drawCircle(540, 1150, 186, P(MB, 5)); c.save(); q = skia.Path(); q.addCircle(540, 1150, 472); h = skia.Path(); h.addCircle(540, 1150, 189); c.clipPath(h, skia.ClipOp.kDifference, True); c.clipPath(q, skia.ClipOp.kIntersect, True)
        cs = [skia.Color(255, 250, 225, a) for a in (0, 0, 92, 0, 0, 0, 70, 0, 0)]; sh = skia.GradientShader.MakeSweep(540, 1150, cs, [0, .03, .085, .15, .3, .53, .585, .65, 1.]); c.drawCircle(540, 1150, 480, skia.Paint(AntiAlias=True, Shader=sh)); c.rotate(s.drej(t), 540, 1150)
        for i in range(5): a = i * 1.4; c.drawArc(R_(540 - 214 - 48 * i, 1150 - 214 - 48 * i, 540 + 214 + 48 * i, 1150 + 214 + 48 * i), math.degrees(a), 24, False, P(CR, 2.2, .35))
        c.restore(); f = -78 + 200 * max(0, t - T[7] + .25) / 2.9 * 1.05          # skibet sejler rundt i kanten af pladen
        c.save(); c.translate(540, 1150); c.rotate(f); c.translate(0, -302); c.rotate(2.2 * math.sin(2 * pi * takt(t) / 2)); s.skib(c, t); c.restore(); s.tx.tegn(c, t)
    def skib(s, c, t):
        c.scale(1.02, 1.02); K = [(-196, -58), (-172, 6), (150, 6), (196, -66), (150, -58)]; q = kant(K, 1., 2 + KOG(t)); skygge(c, q, 5, 9, 7, .45)
        r = np.random.default_rng(4)
        for i in range(8):
            for j in range(2 + (i in (1, 2, 4, 5))): x, y = -128 + i * 32, -58 - 26 * (j + 1); c.drawRect(R_(x, y, x + 30, y + 24), P((GU, PA, (.10, .22, .62), GU, PA)[(i * 2 + j * 3) % 5])); c.drawRect(R_(x, y, x + 30, y + 24), P(MB, 2.6)); [c.drawLine(x + v, y + 4, x + v, y + 20, P(MB, 1.3, .8)) for v in (8, 15, 22)]
        b = kant([(-186, -58), (-186, -150), (-138, -150), (-138, -58)], 1., 5 + KOG(t)); c.drawPath(b, P(PA)); c.drawPath(b, P(MB, 3.4)); [c.drawRect(R_(-180 + 14 * i, -142, -170 + 14 * i, -130), P(MB)) for i in range(3)]; c.drawRect(R_(-176, -176, -156, -150), P(GU)); c.drawRect(R_(-176, -176, -156, -150), P(MB, 3))
        c.drawPath(q, P((.02, .44, .24))); c.drawPath(q, P(MB, 4)); import maerker; maerker.logo(c, 'evergreen-line', -6, -26, 268, skygge=None)
        for i in range(3): streg(c, [(-180 + 120 * i + 20 * math.sin(3 * t), 16), (-150 + 120 * i, 9), (-120 + 120 * i, 17), (-90 + 120 * i, 10)], 4, CR, .9, t=t, seed=i)
# ---------------------------------------------------------------- 2 uret: halvanden time
class Ur(Niv):
    A = A_(540, 1196, .2545); maske = RUND; tx = Tekst(T, (225, 176, [('VI', 13), ('TEAMER', 14), ('OP', 15), ('OM', 16)]), (392, 176, [('GODT', 17), ('HALVANDEN', 18), ('TIME', 19)]), gul=(18, 19))
    def bund(s, c, t): vis(c, 'ur')
    def over(s, c, t, u):
        x, y = 540, 1196; g = skia.GradientShader.MakeRadial(skia.Point(x, y), 288, [skia.Color(10, 24, 90, 0), skia.Color(10, 24, 90, 0), skia.Color(10, 24, 90, 150)], [0, .86, 1]); c.drawCircle(x, y, 287, skia.Paint(AntiAlias=True, Shader=g))
        for i in range(12): a = i * pi / 6; p, b = glyf(str(i or 12), 62); r = 232; c.drawCircle(x + r * math.sin(a), y - r * math.cos(a), 38, P(PA)); c.save(); c.translate(x + r * math.sin(a) - b / 2, y - r * math.cos(a) + 27); c.drawPath(p, P(MB)); c.restore()
        k = blod(d_(t, T[18] - .02, T[19] + .28)); m = 22.5 * 60 + 90 * k; am, ah = 2 * pi * m / 60, 2 * pi * m / 720
        if k > 0: q = skia.Path(); q.moveTo(x, y); q.arcTo(R_(x - 190, y - 190, x + 190, y + 190), math.degrees(2 * pi * 22.5 / 12) - 90, 45 * k, False); q.close(); c.drawPath(q, P(GU, None, .9, bl=GANGE)); streg(c, [(x + 205 * math.sin(v), y - 205 * math.cos(v)) for v in np.linspace(pi, pi + 3 * pi * k, 40)], 6, t=t, rys=1.)
        v_ = ud(d_(u, .04, .42))
        for a, l, b in (((ah, 128 * v_, 22), (am, 196 * v_, 14)) if v_ > .1 else ()): c.drawLine(x - 26 * math.sin(a), y + 26 * math.cos(a), x + l * math.sin(a), y - l * math.cos(a), P(MB, b)); c.drawLine(x, y, x + (l - 14) * math.sin(a), y - (l - 14) * math.cos(a), P(GU, b * .32))
        v_ > 0 and (c.drawCircle(x, y, 22 * v_, P(MB)), c.drawCircle(x, y, 9 * v_, P(GU))); f = (t * 2.2) % 1; a = ind(t, T[13] - .35, T[15] - T[13] + .3); hop = 34 * math.sin(pi * d_(t, T[15] - .10, T[15] + .24)); op = d_(t, T[15] - .16, T[15]) * (1 - .55 * d_(t, T[15] + .35, T[15] + .7)); g_ = 1 - d_(a, .86, 1)
        for st, sx in ((False, -1), (True, 1)):
            B, Ar = gang(f + .2 * st, .42 * g_); v = pi * .93 * op + (1 - op) * Ar[0]; mand(c, 540 + sx * (128 + 560 * (1 - a)), 1858, 372 if st else 318, st, t, B, (v * .93, v * (.90 if st else 1.02), Ar[2], Ar[3]), hop=hop * (.6 if st else 1.2), vend=-sx, seed=3 + 9 * st)
        e = t - T[15]
        if 0 < e < .45: [streg(c, [(540 + (50 + 60 * e / .45) * math.cos(v), 1470 + (50 + 60 * e / .45) * math.sin(v)), (540 + (92 + 90 * e / .45) * math.cos(v), 1470 + (92 + 90 * e / .45) * math.sin(v))], 8, a=1 - e / .45, t=t) for v in np.linspace(0, 2 * pi, 11)[:-1]]
        s.tx.tegn(c, t)
# ---------------------------------------------------------------- 3 Grønnegade med et dollargrin
class Dollar(Niv):
    A = A_(884, 1196, .1150, 9); maske = RUND; tx = Tekst(T, (225, 205, [('PÅ', 20), ('GRØNNEGADE', 21)]), (424, 160, [('MED', 22), ('ET', 23), ('DOLLARGRIN', 24)]), f='c', gul=(24,))
    def bund(s, c, t):
        vis(c, 'dollar'); q = [(884 + (150 + 12 * (i % 2)) * math.cos(i * pi / 30), 1196 + (150 + 12 * (i % 2)) * math.sin(i * pi / 30)) for i in range(60)]; c.drawPath(kant(q, .8, KOG(t)), P((.02, .36, .26))); c.drawCircle(884, 1196, 134, P(PA))
    @functools.lru_cache(1)
    def skilt(s): import skilte; return skilte.gadeskilt('Grønnegade')
    def over(s, c, t, u):
        c.drawCircle(884, 1196, 130, P(MB, 6)); im = s.skilt(); im = im[0] if isinstance(im, tuple) else im; w = 720.; h = w * im.height() / im.width(); k = fjed(t, T[21] - .10, d=5.5, f=2.1); c.save(); c.translate(540, 612); c.rotate(-24 * (1 - k)); y0 = -260 * (1 - d_(t, T[21] - .30, T[21] - .02) ** .6); c.translate(0, y0); skygge(c, R_(-w / 2 + 8, 10, w / 2 - 8, h - 4), 10, 18, 14, .6)
        if t > T[21] - .34 or t < T[20] - 2: c.drawImageRect(im, R_(-w / 2, 0, w / 2, h), SAM, skia.Paint(AntiAlias=True))
        c.restore(); k = d_(t, T[24] - .08, T[24] + .26)
        for i, (x, y, r) in enumerate(((322, 1064, 66), (556, 1108, 66))):          # dollartegn i øjnene
            z = ud(d_(t, T[24] - .20 + .12 * i, T[24] + .0 + .12 * i))
            if z > 0: q = sti(cirkel(x, y, r * z, 16), 2.2, i * 4 + KOG(t), True); c.drawPath(q, P(GU)); c.drawPath(q, P(MB, 6)); p, b = glyf('$', 104 * z); c.save(); c.translate(x - b / 2, y + 43 * z); c.drawPath(p, P(MB)); c.restore()
        if k > 0:
            c.save(); c.translate(412, 1322); c.rotate(9); m = [(-196, -52), (-100, 6), (0, 20), (100, 6), (196, -52), (150, 78), (60, 132), (-60, 132), (-150, 78)]; q = sti(m, 2., 5 + KOG(t), True); c.save(); c.clipRect(R_(-230, -90, -230 + 460 * k, 190)); c.drawPath(q, P(PA)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
            for i in range(-3, 3): i == 0 and c.drawRect(R_(i * 58, -90, i * 58 + 58, 200), P(GU)); c.drawLine(i * 58, -90, i * 58 + 2, 200, P(MB, 5))
            c.drawPath(sti([(-190, 24), (0, 82), (190, 24)], 1.5, KOG(t)), P(MB, 5)); p, b = glyf('$', 62); c.translate(29 - b / 2, 76); c.drawPath(p, P(MB)); c.restore(); c.drawPath(q, P(MB, 9)); c.restore(); gl = t - T[24] - .3
            if 0 < gl < .5: z = math.sin(pi * gl / .5); [c.drawLine(40 - 52 * z * math.cos(a), 18 - 52 * z * math.sin(a), 40 + 52 * z * math.cos(a), 18 + 52 * z * math.sin(a), P(CR, 8)) for a in (.3, .3 + pi / 2)]
            streg(c, [(-196, -52), (-226, -76), (-214, -98)], 8, t=t, k=k); streg(c, [(196, -52), (228, -72), (218, -100)], 8, t=t, k=max(0, 2 * k - 1)); c.restore()
        s.tx.tegn(c, t)
# ---------------------------------------------------------------- 4 rister
class Rister(Niv):
    maske = skia.Path(); maske.addRoundRect(R_(-420, -90, 1500, 2010), 300, 300)
    r1 = Tekst(T, (225, 168, [('DU', 25), ('SIGER,', 26), ('DU', 27), ('RULLER', 28), ('OP,', 29)]), (384, 215, [('HVIS', 30), ('JEG', 31), ('RISTER', 32)]), maks=900)
    def dy(s, t): return 178 * blod(d_(t, T[29] + .30, T[30] - .05)) * (1 - d_(t, T[32] - .04, T[32] + .05)) - 170 * math.sin(pi * d_(t, T[32] - .02, T[32] + .52)) * (t > T[32] - .02)
    def rot(s, t): x = t - T[32]; return 9 * math.sin(pi * d_(x, 0, .52)) if x > 0 else 0
    A = A_(560, 1078, .166)
    def barn(s, t): return A_(560, 1078 + s.dy(t), .166, s.rot(t))
    def bund(s, c, t): vis(c, 'rister'); c.save(); c.translate(560, 1078 + s.dy(t)); c.rotate(s.rot(t)); vis(c, 'broed', b=(-215, -240, 215, 240)); c.restore()
    def over(s, c, t, u):
        k = blod(d_(u, .10, .75)); c.save(); c.translate(560, 1078 + s.dy(t)); c.rotate(s.rot(t))
        if k > 0: im, b = pl('broed'); c.save(); q = skia.Path(); q.addRoundRect(R_(-162, -178, 162, 178), 50, 50); c.clipPath(q, skia.ClipOp.kIntersect, True); vis(c, 'broed', .62 * k, GANGE, (-215, -240, 215, 240)); c.restore()
        c.restore(); vis(c, 'rister_for'); g = d_(t, T[29] + .55, T[30]) * (1 - d_(t, T[32], T[32] + .5))
        if g > 0: q = P((1., .72, .10), None, .75 * g * (.7 + .3 * slag(t))); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)); q.setBlendMode(skia.BlendMode.kScreen); c.drawOval(R_(330, 1262, 800, 1312), q)
        for i in range(3):
            k2 = d_(t, T[29] + .7 + .2 * i, T[30] + .5 + .2 * i); xx = 400 + 160 * i; k2 > 0 and t < T[32] and streg(c, [(xx + (16 + 4 * j) * math.sin(j * .8 - 4 * t + i), 1245 - 32 * j) for j in range(9)], 6, a=.8, t=t, seed=i, k=k2)
        e = t - T[32]
        if 0 < e < 1.1: r = np.random.default_rng(3); [c.drawPath(sti(cirkel(560 + v[0] * 420 * e, 1010 - 620 * e * v[1] + 1500 * e * e, 5 + 9 * v[2], 6), 2, i, True), P((MB, GU)[i % 2])) for i, v in enumerate(np.c_[r.uniform(-1, 1, 26), r.uniform(.4, 1.5, 26), r.random(26)])]
        s.rul(c, t); s.r1.tegn(c, t)
    def rul(s, c, t):
        """kladdepapiret ruller op, og den lille skubber"""
        k = d_(t, T[28] - .12, T[29] + .50); k = blod(k); y0, y1 = 1500, 1748; xr = 1210 - 960 * k; r = 26 + 66 * math.sqrt(k); c.save(); c.rotate(-1.5, 540, 1620)
        if xr > -50: q = R_(-120, y0, xr, y1); skygge(c, q, 4, 12, 10, .35); c.drawRect(q, P(PA)); [c.drawLine(x, y0, x, y1, P((.35, .45, .75), 1.8, .5)) for x in range(-120, int(xr), 40)]; [c.drawLine(-120, y, xr, y, P((.35, .45, .75), 1.8, .5)) for y in range(y0 + 8, y1, 40)]; c.save(); c.clipRect(q); p, b = glyf('RULLER OP', 190); c.translate(40, y1 - 42); c.drawPath(p, P(MB, 4, .8)); skravl(c, p, (0, -170, b, 0), 11, -30, 5, t=t); c.restore()
        q = R_(xr - r, y0 - 8, xr + r, y1 + 8); skygge(c, q, 16, 12, 16, .5); sh = skia.GradientShader.MakeLinear([skia.Point(xr - r, 0), skia.Point(xr + r, 0)], [F((.62, .66, .80)), F(PA), F(CR), F((.70, .73, .84)), F((.36, .42, .68))], [0, .25, .45, .8, 1.]); c.drawRect(q, skia.Paint(AntiAlias=True, Shader=sh)); f = (1210 - xr) / 40
        for j in range(9): a = (j / 9 + (1210 - xr) / (2 * pi * r)) % 1 * 2 * pi; math.cos(a) > 0 and c.drawLine(xr + r * math.sin(a), y0 - 8, xr + r * math.sin(a), y1 + 8, P((.35, .45, .75), 1.8, .5))
        c.drawRect(q, P(MB, 4)); sp = [(xr + r * (1 - i / 34) * math.cos(i * .62 + (1210 - xr) / r), y1 + 8 + .34 * r * (1 - i / 34) * math.sin(i * .62 + (1210 - xr) / r)) for i in range(34)]; o = skia.Path(); o.addOval(R_(xr - r, y1 + 8 - .34 * r, xr + r, y1 + 8 + .34 * r)); c.drawPath(o, P(PA)); c.drawPath(o, P(MB, 4)); streg(c, sp, 3.2, rys=.5, t=t); c.restore()
        g = 1 - d_(k, .93, 1.); B, _ = gang((1210 - xr) / 190, .50 * (g if k > 0 else 0)); mand(c, xr + r + 118, 1800 - 1.5 * (xr - 540) * .0175, 330, False, t, B, (-1.35, -1.5, -1.2, -1.45), vip=-9 * g - 2, vend=1, seed=5)
# ---------------------------------------------------------------- 5 morgenerne bliver til nætter
class Hus(Niv):
    A = A_(540, 1350, .2015); o = [('IMENS', 33), ('MORGENERNE', 34)], [("BLI'R", 35), ('TIL', 36), ('NÆTTER', 37)]; tb = Tekst(T, (225, 190, o[0]), (404, 190, o[1]), gul=(34,)); tc = Tekst(T, (225, 190, o[0]), (404, 190, o[1]), f='c', gul=(34, 37))
    def nat(s, t): return .02 * 0 + blod(d_(t, T[34] + .12, T[37] + .12))
    def flade(s, k): L = 1560.; m = skia.Matrix(); m.setRotate(-24, 540, 700); q = skia.Path(); q.addRect(R_(540 - L, 700 - 1130, 540 + L, 700 - 1130 + 1900 * k)); q.transform(m); return q
    def bund(s, c, t):
        vis(c, 'hus'); k = s.nat(t)
        if k > 0: c.save(); skravl(c, None, (540 - 1100, -430, 540 + 1100, 1830), 11, -24, 14, a=.96, k=k * .80, seed=2, t=t, rys=5); c.restore(); r = np.random.default_rng(8); [c.drawCircle(float(x), float(y), 2.2 + 2.4 * float(z), P(CR, None, .9 * d_(k, .5 + .4 * z, .7 + .3 * z) * (.7 + .3 * math.sin(6 * t + 9 * z)))) for x, y, z in np.c_[r.uniform(20, 1060, 34), r.uniform(130, 980, 34), r.random(34)]]
        a = d_(t, T[33] - .3, T[37] + .1); b = pi * (.62 - .62 * a); x, y = 540 + 640 * math.cos(b) * 1., 1160 - 520 * math.sin(b); z = 1 - d_(a, .93, 1)
        if z > 0: q = sti(cirkel(x, y, 96, 20), 3, KOG(t), True); [streg(c, [(x + 122 * math.cos(v), y + 122 * math.sin(v)), (x + (160 + 16 * slag(t)) * math.cos(v), y + (160 + 16 * slag(t)) * math.sin(v))], 9, t=t, seed=i) for i, v in enumerate(np.linspace(0, 2 * pi, 13)[:-1] + .3 * t)]; c.drawPath(q, P(GU)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True); skravl(c, q, (x - 96, y - 96, x + 96, y + 96), 16, 40, 4, a=.35, t=t); c.restore(); c.drawPath(q, P(MB, 7))
        m = ud(d_(t, T[35] - .1, T[37] + .35)); c.save(); c.translate(236, 742 + 640 * (1 - m)); c.rotate(-20 * (1 - m)); m > 0 and vis(c, 'maaneskive', b=(-118, -118, 118, 118)); c.restore(); vis(c, 'hus_for'); r = R_(540 - 146, 1350 - 232, 540 + 146, 1350 + 232); skygge(c, r, 8, 12, 12, .7); c.drawRect(r, P(PA)); c.drawRect(r, P(MB, 4)); c.drawRect(R_(540 - 118, 1350 - 204, 540 + 118, 1350 + 204), P(MB))
        for st, x_, y_ in ((True, 742, 868), (False, 850, 916)): mand(c, x_, y_ + 60, 300 if st else 250, st, t, (1.35, .35, 1.15, .2), (.5, .9 + .2 * math.sin(pi * takt(t)), -.7, -.3), vip=2.5 * math.sin(pi * takt(t) / 2 + st), vend=-1, seed=12 + st)          # de to sidder på taget og ser på
        g = d_(k, .55, .8)
        if g > 0: q = P((1., .80, .22), None, .50 * g); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)); q.setBlendMode(skia.BlendMode.kScreen); c.drawRect(R_(540 - 200, 1350 - 290, 540 + 200, 1350 + 290), q)
    def over(s, c, t, u):
        a = d_(u, .15, .5); c.drawRect(R_(540 - 114, 1350 - 200, 540 + 114, 1350 + 200), P(PA, 14, 1)); a > 0 and (c.drawLine(540, 1150, 540, 1550, P(PA, 9, a)), c.drawLine(428, 1290, 652, 1290, P(PA, 9, a))); k = s.nat(t); n = s.flade(k * .80 * 1.19); c.save(); c.clipPath(n, skia.ClipOp.kDifference, True); k < 1 and s.tb.tegn(c, t); c.restore()
        if k > 0: c.save(); c.clipPath(n, skia.ClipOp.kIntersect, True); s.tc.tegn(c, t); c.restore()
# ---------------------------------------------------------------- 6 blå silhuetter
class Silhuet(Niv):
    A = A_(540, 1075, .150); maske = R_(-70, -70, 1150, 1990); tx = Tekst(T, (225, 178, [('ALLE', 38), ('ER', 39), ('BLÅ,', 40), ('BLÅ', 41)]), (393, 178, [('SILHUETTER', 42)]))
    FIG = (('slips', 196, 800, 1.0, 40, 1), ('krop', 900, 812, 1.08, 40, 1), ('stor', 540, 660, 2.6, -1, 1), ('kasket', 96, 1330, .92, 41, 1), ('lille', 968, 1290, 3.3, 41, 1))
    @functools.lru_cache(8)
    def form(s, i): n, x, y, k, o, v = s.FIG[i]; K = np.load(ROD + '/kontur.npz')[n]; K = (K - np.float32((K[:, 0].mean(), K[:, 1].min()))) * k * np.float32((v, 1)) + np.float32((x, y)); return K
    def bund(s, c, t):
        vis(c, 'vaeg')
        for i, (n, x, y, k, o, v) in enumerate(s.FIG):
            K = s.form(i); dy = 10 * math.sin(pi * takt(t) + i * 1.7) * .6; c.save(); c.translate(0, dy); q = sti(K, .8, i * 5 + KOG(t), True); skygge(c, q, 10, 12, 16, .30); c.drawPath(q, P(PA)); b = q.getBounds(); f = 1. if o < 0 else d_(t, T[o] - .04 + .10 * (i % 2), T[o] + .34 + .10 * (i % 2)); skravl(c, q, (b.left(), b.top(), b.right(), min(b.bottom(), 2050)), 13, -28 + 11 * i, 14.5, (.055 + .02 * (i % 3), .12 + .03 * (i % 3), .46 + .05 * (i % 3)), 1., f, i, t, 4); c.drawPath(q, P(MB, 6)); c.restore()
    def over(s, c, t, u): s.tx.tegn(c, t)
# ---------------------------------------------------------------- 7 endnu længere
class Vej(Niv):
    A = A_(540, 1010, .148, -7); tx = Tekst(T, (225, 168, [('JEG', 43), ('VIL', 44), ("BAR'", 45), ('GÅ', 46)]), (384, 168, [('ENDNU', 47), ('LÆNGERE', 48)]), (543, 168, [('MED', 49), ('DIG', 50)]), f='c', gul=(48,))
    def bund(s, c, t):
        vis(c, 'vej'); c.save(); saet(c, s.A); r = R_(-105, -105, 1185, 2025); skygge(c, r, 45, 70, 60, .8); c.drawRect(r, P(PA)); c.restore()
    def over(s, c, t, u):
        c.save(); saet(c, s.A); [c.drawRect(R_(540 - 210, y - 75, 540 + 210, y + 75), P((.98, .90, .55), None, .82)) for y in (-105,)]; c.restore()
        for i in range(12):          # fodspor: små ved siden af de store
            a = T[43] - .1 + i * SLAG * .55; k = ud(d_(t, a, a + .12))
            if k <= 0: continue
            for st, x0, b in ((1, 842, 34), (0, 236, 22)): v = 1 if i % 2 else -1; x = x0 + v * b * 1.15; y = 1130 - i * (52 if st else 38) + (0 if st else 40); y > 700 and s.spor(c, x, y, b, v, k, t, i, GU if st else CR)
        s.tx.tegn(c, t)
    def spor(s, c, x, y, b, v, k, t, i, f): c.save(); c.translate(x, y); c.rotate(7 * v); c.scale(b / 22 * (1.25 - .25 * k), b / 22 * (1.25 - .25 * k)); q = sti([(-8, 6), (-11, -12), (-9, -30), (0, -38), (9, -30), (11, -12), (8, 6)], .8, i + KOG(t), True); h = sti(cirkel(0, 20, 8.5, 9, 9), .6, i + 3 + KOG(t), True); c.drawPath(q, P(f, None, .95 * k)); c.drawPath(h, P(f, None, .95 * k)); [c.drawLine(-7, -24 + 8 * j, 7, -26 + 8 * j, P(MB, 2, .8)) for j in range(4)]; c.restore()
# ---------------------------------------------------------------- 8 langs åen
import plader as PL
class Aa(Niv):
    F_ = None
    @functools.lru_cache(1)
    def flod(s):
        D = PL.osm(); U = [np.float64(p) for _, _, p in D['aa']]; q = PL.aar(np.concatenate(sorted([u[:, :] for u in U[:8]], key=lambda u: u[0, 0]))); q = q[np.argsort(q[:, 1])]; q = q[np.r_[True, np.diff(q[:, 1]) > .5]]; L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; return q, L
    def pkt(s, d): q, L = s.flod(); d = max(0, min(L[-1], d)); f = lambda d: (float(np.interp(d, L, q[:, 0])), float(np.interp(d, L, q[:, 1]))); a, b = f(max(0, d - 26)), f(d + 26); return (*f(d), math.atan2(b[0] - a[0], b[1] - a[1]))
    @property
    def d0(s): q, L = s.flod(); return float(np.interp(700, q[:, 1], L))
    @property
    def A(s): x, y, v = s.pkt(s.d0); return A_(x, y, .118, -math.degrees(v))
    tx = Tekst(T, (225, 200, [('DRIVER', 51)]), (426, 200, [('LANGS', 52), ('ÅEN', 53)]), gul=(53,))
    def bund(s, c, t): vis(c, 'aakort')
    def over(s, c, t, u):
        d = s.d0 + 165 + 520 * blod(d_(t, T[51] - .1, T[54] + .5)); q, L = s.flod(); K = [(x, y) for x, y, _ in (s.pkt(v) for v in np.arange(s.d0 + 135, d, 18.))]
        c.save(); len(K) > 2 and c.drawPath(sti(K, 1.2, KOG(t)), P(GU, 62, .95, bl=GANGE)); c.restore(); x, y, v = s.pkt(d); streg(c, sti(K, 2, KOG(t)), 5, t=t) if len(K) > 2 else None
        c.save(); c.translate(x, y - 34 + 7 * math.sin(2 * pi * takt(t) / 2)); c.rotate(7 * math.sin(pi * takt(t))); k_ = ud(d_(u, .34, .80)) + .001; c.scale(k_, k_); im, b = pl('baad'); w = 250.; h = w * b[3] / b[2]; skygge(c, R_(-w * .38, h * .3, w * .38, h * .5), 8, 16, 10, .5); mand(c, -8, 26, 138, False, t, (1.2, .2, 1., .1), (1.9, 2.4, -.8, -.4), seed=8); vis(c, 'baad', b=(-w / 2, -h / 2, w / 2, h / 2)); c.restore()
        haand(c, 'Århus Å', 735, 1370, 70, rot=-50, k=d_(t, T[53] - .1, T[53] + .35)); haand(c, 'Åboulevarden', 610, 1030, 44, a=.75, rot=70); haand(c, '© OpenStreetMap', 900, 1700, 30, a=.7); s.tx.tegn(c, t)
# ---------------------------------------------------------------- 9 månen bliver blokeret af dig
class Maane(Niv):
    A = A_(540, 905, .2080); maske = RUND; tx = Tekst(T, (225, 178, [('JEG', 54), ('SER', 55), ('MÅNEN', 56)]), (393, 178, [("BLI'R", 57), ('BLOKERET', 58)]), f='c', gul=(56,)); t2 = Tekst(T, (1300, 250, [('AF', 59), ('DIG', 60)]), f='c', gul=(60,))
    def bund(s, c, t):
        vis(c, 'maane'); q = P((1., .86, .45), None, .34); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 70)); q.setBlendMode(skia.BlendMode.kScreen); c.drawCircle(540, 905, 285, q)
    def over(s, c, t, u):
        a = blod(d_(u, .35, .9)); a > 0 and vis(c, 'maaneskive', a, b=(540 - 244, 905 - 244, 540 + 244, 905 + 244)); c.save(); c.translate(230 + 26 * (t - T[54]), 1640 + 6 * math.sin(pi * takt(t))); c.rotate(4 * math.sin(pi * takt(t) + 1)); mand(c, 0, 26, 130, False, t, (1.2, .2, 1., .1), (2.4, 2.9, -.8, -.4), seed=8); vis(c, 'baad', b=(-110, -57, 110, 57)); streg(c, [(-130, 60), (-60, 68), (0, 60), (60, 70), (130, 60)], 5, CR, .8, t=t); c.restore()
        k = blod(d_(t, T[57] + .05, T[58] + .28))
        if k > 0:          # den store mand går ind foran månen
            K = np.load(ROD + '/kontur.npz')['stor'].astype(np.float32); K = (K - np.float32((214, 0))) * 2.62; x = 545 + 900 * (1 - k); y = 742 + 26 * abs(math.sin(2 * pi * (t - T[57]) * 1.2)) * (1 - k) + 5 * math.sin(pi * takt(t)); c.save(); c.translate(x, y); c.rotate(1.3 * math.sin(pi * takt(t) / 2)); q = sti(K, .7, KOG(t), True); g = P((1., .88, .42), 16, .85); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 13)); g.setBlendMode(skia.BlendMode.kScreen); c.drawPath(q, g); c.drawPath(q, P((.028, .058, .27))); skravl(c, q, (-420, 0, 420, 1300), 13, -34, 7, (.05, .10, .40), .85, 1., 3, t, 3); c.drawPath(q, P(GU, 5, .95)); c.restore()
        s.tx.tegn(c, t); c.save(); c.translate(0, 0); (k > .5 or t < T[54]) and t > T[58] and s.t2.tegn(c, t); c.restore()
# ---------------------------------------------------------------- 10 Den Sidste
class Bar(Niv):
    A = A_(806, 1318, .1560, -8); maske = RUND; tx = Tekst(T, (225, 128, [("NED'", 61), ('PÅ', 62)]), (345, 235, [('DEN', 63), ('SIDSTE', 64)]), f='c', gul=(63, 64), maks=900); t2 = Tekst(T, (590, 128, [('ER', 65), ('VI', 66), ('DE', 67), ('FØRSTE', 68)]), (712, 128, [('TIL', 69), ('AT', 70), ('GÅ', 71)]), (834, 128, [('VORES', 72), ('VEJ', 73)]), f='c', maks=440, x=812)
    def bund(s, c, t):
        vis(c, 'bar'); q = skia.Path(); q.addCircle(806, 1318, 236); skygge(c, q, -14, 20, 22, .8); c.drawPath(sti(cirkel(806, 1318, 236, 40), 1, 2, True), P(PA)); c.drawCircle(806, 1318, 226, P(MB, 5)); c.drawCircle(806, 1318, 180, P(MB, 5))
        p = skia.Path(); p.addArc(R_(806 - 190, 1318 - 190, 806 + 190, 1318 + 190), -200, 359.9); f = skia.Font(tf('anton'), 33); f.setSubpixel(True); x = 0
        for ch in 'DEN SIDSTE  ·  ÅRHUS  ·  DEN SIDSTE  ·  ÅRHUS  ·  ': b = f.measureText(ch) + 3.4; m = math.radians(-200) + (x + b / 2) / 193; c.save(); c.translate(806 + 193 * math.cos(m), 1318 + 193 * math.sin(m)); c.rotate(math.degrees(m) + 90); c.drawString(ch, -b / 2, 0, f, P(MB)); c.restore(); x += b
    def over(s, c, t, u):
        g = d_(t, T[63] - .02, T[63] + .06)          # skiltet blinker tændt
        if g > 0: fl = 1. if t - T[63] > .30 else (.25 if int((t - T[63]) * 22) % 3 == 1 else 1.); q = P((1., .72, .10), None, .50 * g * fl * (.88 + .12 * slag(t))); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)); q.setBlendMode(skia.BlendMode.kScreen); c.drawRect(R_(90, 370, 990, 540), q)
        s.tx.tegn(c, t); s.t2.tegn(c, t); a = d_(t, T[68] - .15, T[68] + 3.3)
        for st, dl in ((True, .0), (False, .10)):          # de to går, og de er de første
            e = a * 1.25 - dl
            if e <= 0: continue
            x = 600 + 560 * e; B, Ar = gang(e * 5.2 + .3 * st); hgt = 330 if st else 270; [c.drawOval(R_(600 + 46 * j - 11, 1838 + 7 * (j % 2), 600 + 46 * j + 15, 1847 + 7 * (j % 2)), P(CR, None, .55)) for j in range(int((x - 600) / 46))]; mand(c, x, 1842, hgt, st, t, B, Ar, hop=6 * abs(math.sin(2 * pi * e * 5.2)), seed=4 + st)
# ---------------------------------------------------------------- 11 hele sommeren
class Kalender(Niv):
    A = A_(540, 1000, .3300); maske = R_(-415, 14, 1495, 1906); PX, PY = 180., 638.
    r1 = Tekst(T, (222, 128, [("TA'R", 74), ('DIG', 75), ('IND,', 76), ("TA'R", 77), ('DIG', 78), ('NU,', 79)]), (350, 205, [("TA'R", 80), ('DIG', 81), ('SOMMEREN', 82), ('UD', 83)]), maks=930); MD = (('JUNI', 30, 2), ('JULI', 31, 4), ('AUGUST', 31, 0), ('SEPTEMBER', 30, 3))
    def riv(s, n, t):
        a = (T[76] - .02, T[79] - .02, T[82] + .30, 9999)[n]; x = max(0., t - a); return (0., 0., 0.) if x <= 0 else ((-1) ** n * 520 * x, -260 * x + 2700 * x * x, (-1) ** n * 85 * x)
    def side(s, c, n, t, kun_top=False):
        dx, dy, r = s.riv(n, t)
        if dy > 1500: return False
        c.translate(540 + dx, 660 + dy); c.rotate(r); c.translate(-540, -660); c.translate(s.PX, s.PY); q = R_(0, 0, 720, 1130); (dx or n == 3) and skygge(c, q, 12, 20, 18, .45); vis(c, f'blad{n}', b=(0, 0, 720, 1130)); navn, dage, fd = s.MD[n]; p, b = glyf(navn, 112); c.save(); c.translate(42, 808); c.drawPath(p, P(MB)); c.restore(); f = skia.Font(tf('barlow-condensed-800'), 50)
        for i in range(dage):
            j = i + fd; x, y = 74 + 96 * (j % 7), 872 + 58 * (j // 7); c.drawString(str(i + 1), x - f.measureText(str(i + 1)) / 2, y, f, P(MB if j % 7 < 5 else (.70, .56, .04))); g = d_(t, T[74] - .5 + .018 * i, T[74] - .4 + .018 * i) if n < 3 else 0
            if n < 3 and g > 0: streg(c, [(x - 26, y - 38), (x + 24, y + 4)], 4.5, t=t, seed=i, k=g, rys=2)
        n == 3 and streg(c, [(360 + 11.5 * v[0], 330 + 11.5 * v[1]) for v in PL.HJ(40)], 13, t=t, rys=3, lukket=False, k=d_(t, T[83] - .05, T[83] + .30)); return True
    def bund(s, c, t):
        vis(c, 'vaeg'); skygge(c, R_(s.PX + 6, s.PY + 6, s.PX + 714, s.PY + 1126), 20, 30, 26, .55)
        for n in (3, 2, 1, 0): c.save(); s.side(c, n, t); c.restore()
    def barn(s, t):
        dx, dy, r = s.riv(0, t)
        if dy > 1500: return A_(5000, 5000, .001)
        if not dx: return s.A
        e = complex(math.cos(math.radians(r)), math.sin(math.radians(r))); z = complex(540 + dx, 660 + dy) + e * (complex(540, 1000) - complex(540, 660)); return (z, .33 * e)
    def over(s, c, t, u):
        q = R_(s.PX - 14, s.PY - 34, s.PX + 734, s.PY + 22); skygge(c, q, 6, 9, 7, .5); c.drawRect(q, P(MB)); [c.drawLine(s.PX + 30 + 55 * i, s.PY - 48, s.PX + 30 + 55 * i, s.PY + 34, P(PA, 9)) for i in range(13)]; s.r1.tegn(c, t)
# ---------------------------------------------------------------- 12 mit hjerte i Århus
class Hjerte(Niv):
    foelg = True; A = A_(540, 1180, .098, 5); tx = Tekst(T, (225, 178, [('HER,', 84), ('JEG', 85), ("GI'R", 86), ('DIG', 87)]), (412, 178, [('MIT', 88), ('HJERTE', 89), ('I', 90), ('ÅRHUS', 91)]), f='c', gul=(89,), maks=900)
    def z(s, t): x = (takt(t) % 2) * SLAG; return 1 + .055 * math.exp(-9 * x) + .035 * math.exp(-9 * max(0, x - .22)) * (x > .22)
    def barn(s, t): k = s.z(t); return A_(540, 1180, .098 * k, 5)
    def bund(s, c, t):
        vis(c, 'haender'); k = s.z(t); c.save(); c.translate(540, 1180); c.scale(k, k); g = P((1., .80, .20), None, .42); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)); g.setBlendMode(skia.BlendMode.kScreen); c.drawCircle(0, 0, 300, g); q = sti(PL.HJ(60) * 18.2 + np.float32((0, -14)), 0, 0, True); skygge(c, q, 10, 22, 20, .75); vis(c, 'hjerte'); streg(c, sti(PL.HJ(60) * 18.9 + np.float32((0, -14)), 2.2, KOG(t), True), 7, t=t); c.save(); c.scale(.098, .098); c.rotate(5); r = R_(-645, -1065, 645, 1065); skygge(c, r, 40, 70, 70, .6); c.drawRect(r, P(PA)); c.restore(); c.restore()
    @functools.lru_cache(1)
    def skilt(s): import skilte; return skilte.byskilt('Aarhus')
    def over(s, c, t, u):
        im = s.skilt(); im = im[0] if isinstance(im, tuple) else im; k = fjed(t, T[91] - .06, f=2.4, d=6)
        if t > T[91] - .06: w = 430.; h = w * im.height() / im.width(); c.save(); c.translate(540, 1610 + 190 * (1 - k)); c.rotate(-3 + 9 * (1 - k)); [c.drawRect(R_(x - 9, 0, x + 9, 420), P((.60, .66, .80))) or c.drawRect(R_(x - 9, 0, x + 9, 420), P(MB, 3)) for x in (-130, 130)]; skygge(c, R_(-w / 2 + 6, -h / 2 + 6, w / 2 - 6, h / 2 - 6), 10, 16, 14, .7); c.drawImageRect(im, R_(-w / 2, -h / 2, w / 2, h / 2), SAM, skia.Paint(AntiAlias=True)); c.restore()
        s.tx.tegn(c, t)
# ---------------------------------------------------------------- 13 og 14 den store mand
BYEN = None
def by(c, t):
    """Aarhus, tegnet med kuglepen i det sidste billedes mål: Domkirken, rådhustårnet, ARoS med regnbuen, Isbjerget og gavlhuse. Dækker hans fødder"""
    global BYEN
    if BYEN is None:
        BYEN = []
        for v in range(3):
            rec = skia.PictureRecorder(); q = rec.beginRecording(R_(-120, 1200, 1200, 2100)); r = np.random.default_rng(12); fl = lambda P_, f=PA, b=3.2: (q.drawPath(kant(P_, .7, int(P_[0][0]) + 7 * v), P(f)), q.drawPath(kant(P_, .7, int(P_[0][0]) + 7 * v), P(MB, b)))
            def vind(x0, y0, x1, y1, dx, dy, b=6, h=9): [q.drawRect(R_(x, y, x + b, y + h), P(GU if r.random() < .4 else MB, None, .95)) for x in np.arange(x0, x1, dx) for y in np.arange(y0, y1, dy)]
            def hus(x, w, h, y=1775, tag=.5): fl([(x, y), (x, y - h), (x + w / 2, y - h - w * tag), (x + w, y - h), (x + w, y)]); vind(x + 7, y - h + 8, x + w - 10, y - 14, 13, 19)
            x = -80.
            while x < 1160: w = r.uniform(36, 62); hus(x, w, r.uniform(66, 108), 1748 + r.uniform(-8, 8)); x += w - 2
            # domkirken
            fl([(112, 1750), (112, 1600), (128, 1600), (141, 1468), (154, 1600), (170, 1600), (170, 1750)]); fl([(170, 1750), (170, 1660), (190, 1632), (290, 1632), (300, 1660), (300, 1750)]); vind(180, 1672, 292, 1730, 18, 30, 7, 18); q.drawCircle(141, 1622, 9, P(GU)); q.drawCircle(141, 1622, 9, P(MB, 2.4)); q.drawLine(141, 1468, 141, 1448, P(MB, 3)); q.drawLine(134, 1456, 148, 1456, P(MB, 3))
            # rådhustårnet
            fl([(396, 1750), (396, 1572), (436, 1572), (436, 1750)]); [q.drawLine(396 + 8 * i, 1572, 396 + 8 * i, 1750, P(MB, 1.4, .8)) for i in range(1, 5)]; [q.drawLine(396, 1572 + 18 * i, 436, 1572 + 18 * i, P(MB, 1.4, .8)) for i in range(1, 10)]; q.drawCircle(416, 1602, 14, P(PA)); q.drawCircle(416, 1602, 14, P(MB, 2.6)); q.drawLine(416, 1602, 416, 1592, P(MB, 2)); q.drawLine(416, 1602, 423, 1604, P(MB, 2))
            # Isbjerget
            for xs in ((930, 966, 1002), (985, 1026, 1060), (1040, 1084, 1130)): fl([(xs[0], 1750), (xs[0], 1690), (xs[1], 1586 - 14 * (xs[0] % 3)), (xs[2], 1680), (xs[2], 1750)]); vind(xs[0] + 8, 1696, xs[2] - 10, 1742, 13, 17)
            # ARoS med regnbuen
            fl([(790, 1752), (790, 1648), (900, 1648), (900, 1752)]); vind(800, 1664, 890, 1740, 22, 24, 10, 10); q.drawOval(R_(784, 1620, 906, 1646), P(GU, 11)); q.drawOval(R_(778, 1614, 912, 1652), P(MB, 2.6)); q.drawOval(R_(791, 1626, 899, 1640), P(MB, 2.2))
            x = -100.
            while x < 1180: w = r.uniform(44, 78); hus(x, w, r.uniform(38, 74), 1822 + r.uniform(-6, 8), .55); x += w - 3
            q.drawRect(R_(-120, 1816, 1200, 2100), P(PA)); skravl(q, sti([(-120, 1822), (200, 1814), (540, 1824), (880, 1814), (1200, 1822), (1200, 2100), (-120, 2100)], 0, 0, False), (-120, 1800, 1200, 2120), 17, -8, 3.4, a=.75, seed=v)
            for x in np.arange(-90, 1180, 47.): y = 1818 + 7 * math.sin(x); s_ = sti(cirkel(x, y - 14, 15 + 4 * math.sin(3 * x), 9), 2.5, int(x) + v + 200, True); q.drawPath(s_, P(PA)); skravl(q, s_, (x - 20, y - 36, x + 20, y + 8), 5, -40, 2.4, seed=v); q.drawPath(s_, P(MB, 2.6))
            BYEN.append(rec.finishRecordingAsPicture())
    c.drawPicture(BYEN[KOG(t)])
def svaj(t): return 1.05 * math.sin(pi * takt(t) + .5) * (.6 + .4 * slag(t, 3.))
def kaempe(c, t, taet=0.):
    """den store mand i det sidste billedes mål. taet = 1: benene i fin opløsning ovenpå"""
    c.save(); c.rotate(svaj(t), 690, 1720); im, b = pl('tobias'); x0, y0 = 690 + (636 - 745) * PL.KT, (98) * PL.KT + 28 - 98 * PL.KT + 98 * PL.KT - 0; x0 = 690 + (636 - 745) * PL.KT; y0 = 98 * PL.KT + PL.TY; w, h = b[2], b[3]; R = (x0, y0, x0 + w, y0 + h); c.save(); c.translate(16, 22); q = skia.Paint(AntiAlias=True, Alphaf=.38); q.setColorFilter(skia.ColorFilters.Blend(F((.03, .05, .22)), skia.BlendMode.kSrcIn)); q.setImageFilter(skia.ImageFilters.Blur(12, 12)); c.drawImageRect(im, R_(0, 0, im.width(), im.height()), R_(*R), SAM, q); c.restore(); vis(c, 'tobias', b=R)
    if taet > 0: _, b2 = pl('ben'); k = PL.BS; X = 690 + (660 - 745) * PL.KT; Y = 400 * PL.KT + PL.TY; c.save(); c.clipRect(R_(X - 5, Y + 14, X + 900, Y + 900)); vis(c, 'ben', taet, b=(X, Y, X + b2[2] * k, Y + b2[3] * k)); c.restore()
    c.restore()
class Dans(Niv):
    hul = foelg = True; A = A_(236, 985, .100, -6); tx = Tekst(T, (225, 180, [('HAR', 92), ('ALDRIG', 93), ('DANSET', 94)]), (395, 180, [('MED', 95), ('EN', 96), ('STOR', 97), ('MAND', 98)]), gul=(97, 98))
    @staticmethod
    def ud_(c): k = 1 / PL.BS; c.concat(skia.Matrix.MakeAll(k, 0, 540 - PL.BX * k, 0, k, 960 - PL.BY * k, 0, 0, 1))          # fra det sidste billedes mål til dette
    def barn(s, t): a = math.radians(svaj(t)); p = complex((690 - PL.BX) / PL.BS + 540, (1720 - PL.BY) / PL.BS + 960); e = complex(math.cos(a), math.sin(a)); z, r = s.A; return p + e * (z - p), r * e
    def bund(s, c, t): c.save(); s.ud_(c); vis(c, 'papir'); kaempe(c, t, 1.); c.restore()
    def over(s, c, t, u):
        c.save(); saet(c, s.barn(t)); q = P(PA, 62); q.setStrokeCap(skia.Paint.kButt_Cap); c.drawRect(R_(-77, -77, 1157, 1997), q); c.drawRect(R_(-112, -112, 1192, 2032), P(MB, 22)); [c.drawLine(*map(float, v), P(GU, 34)) for i in range(9) for v in ((-60 + 150 * i, -150, -20 + 150 * i, -60), (-60 + 150 * i, 1980, -20 + 150 * i, 2070))]; [c.drawLine(*map(float, v), P(GU, 34)) for i in range(14) for v in ((-150, -60 + 150 * i, -60, -20 + 150 * i), (1140, -60 + 150 * i, 1230, -20 + 150 * i))]; c.restore()
        c.save(); s.ud_(c); by(c, t); c.restore(); b = takt(t); f = b / 2; v = math.sin(pi * b); q = abs(math.sin(pi * b))          # den lille danser på taget, mellem benene
        hx = 565 + 46 * math.sin(pi * b / 2); mand(c, hx, 1492, 470, False, t, (.35 * v + .15, .1 * v - .1, .35 * v - .2, .55 * v), (2.2 + .5 * v, 2.6 - .5 * v, -2.0 + .6 * v, -2.7 + .3 * v), hop=30 * q, vip=7 * v, vend=1 if math.sin(pi * b / 4) > 0 else -1, seed=6); s.tx.tegn(c, t)
class Stor(Niv):
    A = A_(PL.BX, PL.BY, PL.BS); maske = None; tx = Tekst(T, (225, 176, [('EN', 99), ('STOR', 100), ('MAND', 101)]), gul=(100, 101), maks=900); t2 = Tekst(T, (414, 176, [('SOM', 102)]), (590, 215, [('DIG', 103)]), gul=(103,), venstre=70)
    def bund(s, c, t): vis(c, 'papir'); kaempe(c, t, 1 - blod(d_(s.u, .35, .8)) if s.u < 1 else 0)
    u = 1.
    def over(s, c, t, u):
        im, b = pl('andreas'); c.save(); c.translate(232, 1800); c.rotate(-1.6 * math.sin(pi * takt(t)) + 0); vis(c, 'andreas', b=(-b[2] / 2, -b[3], b[2] / 2, 0)); c.restore(); by_ = R_(-120, 1770, 420, 2100); c.save(); c.clipRect(by_); by(c, t); c.restore()
        s.tx.tegn(c, t); s.t2.tegn(c, t); k = d_(t, T[102], T[103] + .1); streg(c, [(950, 1690), (956, 1050), (950, 446)], 7, t=t, k=k); k >= 1 and [streg(c, [(950 - 24, y + d), (950, y), (950 + 24, y + d)], 7, t=t) for y, d in ((442, 34), (1694, -34))]; haand(c, 'STOR', 972, 1050, 74, rot=90, k=d_(t, T[103], T[103] + .3)); a = T[103] - .05
        for i, (o, u_, y) in enumerate((('LIKE', 'hvis den ramte', 862), ('FØLG', 'for mere', 1044), ('SKRIV', 'hvad du synes', 1204))):
            k = ud(d_(t, a + .22 * i, a + .22 * i + .20))
            if k <= 0: continue
            c.save(); c.translate(70 - 60 * (1 - k), y); x = 44.
            if i == 0: q = sti(PL.HJ(26) * 2.55 + np.float32((x, -4)), 1.2, KOG(t), True); c.drawPath(q, P(GU)); c.drawPath(q, P(MB, 6))
            if i == 1: q = sti(cirkel(x, 0, 41, 16), 1.2, KOG(t), True); c.drawPath(q, P(GU)); c.drawPath(q, P(MB, 6)); c.drawLine(x - 19, 0, x + 19, 0, P(MB, 9)); c.drawLine(x, -19, x, 19, P(MB, 9))
            if i == 2: q = sti([(x - 42, -30), (x, -38), (x + 42, -30), (x + 44, 6), (x + 6, 22), (x - 22, 46), (x - 18, 20), (x - 44, 8)], 1.2, KOG(t), True); c.drawPath(q, P(GU)); c.drawPath(q, P(MB, 6)); [c.drawCircle(x - 20 + 20 * j, -6, 5, P(MB)) for j in range(3)]
            p, b_ = glyf(o, 92); c.translate(108, 22); c.drawPath(p, P(MB)); c.restore(); haand(c, u_, 180, y + 74, 52, midt=False, k=k)
NIV = [Kort(), Plade(), Ur(), Dollar(), Rister(), Hus(), Silhuet(), Vej(), Aa(), Maane(), Bar(), Kalender(), Hjerte(), Dans(), Stor()]; NN = len(NIV)
START = [T[LI[i]] for i in range(8)] + [T[51], T[54]] + [T[LI[i]] for i in range(9, 14)]          # hvornår hvert niveau begynder at synge
FOER = {11: .56, 12: .32, 9: .50, 7: .46, 14: .48}; EFTER = .22; PLAT = .95
def graense(k): m, i = divmod(k, NN); s = START[i] + m * TOT; return s - FOER.get(i, .52), s + EFTER
def kamera(t):
    """(niveau, u): u = 0 er det forrige billede fuldt ud, 1 er dette"""
    k = next(k for k in range(2 * NN, -NN - 1, -1) if graense(k)[0] <= t); a, b = graense(k); n = graense(k + 1)[0]; return k, PLAT * io(d_(t, a, b)) + (1 - PLAT) * (t - a) / (n - a)
def tegn(c, k, t, u, rod=True, dyb=0):
    m, i = divmod(k, NN); s = NIV[i]; tt = t - m * TOT; s.u = u if rod else 1.
    if rod or not s.hul: s.bund(c, tt)
    A = s.barn(tt); st = abs(A[1])
    if dyb < 4:
        c.save(); saet(c, A); M = c.getTotalMatrix(); sk = math.hypot(M.getScaleX(), M.getSkewY())
        if sk * 1080 > 7 and st > .002:
            q = s.maske; q is not None and (c.clipPath(q, skia.ClipOp.kIntersect, True) if isinstance(q, skia.Path) else c.clipRect(q, skia.ClipOp.kIntersect, True)); tegn(c, k - 1, t, 1., False, dyb + 1)
        c.restore()
    s.over(c, tt, u if rod else 1.)
def matrix(k, u, t):
    m, i = divmod(k, NN); A = NIV[i].barn(t - m * TOT) if NIV[i].foelg else NIV[i].A; z, a = A; f = (z - a * MID) / (1 - a); g = np.exp(-(1 - u) * np.log(a)); g = complex(g); q = f - g * f; return skia.Matrix.MakeAll(g.real, -g.imag, q.real, g.imag, g.real, q.imag, 0, 0, 1)
KO = dict(dx=lambda t: 5 * math.sin(2 * pi * t * 13 / TOT) + 3 * math.sin(2 * pi * t * 31 / TOT + 1), dy=lambda t: 6 * math.sin(2 * pi * t * 11 / TOT + 2) + 3 * math.sin(2 * pi * t * 29 / TOT), r=lambda t: .22 * math.sin(2 * pi * t * 9 / TOT + .7))
def ryst(t): return sum(math.exp(-13 * (t - b)) * math.sin(70 * (t - b)) * 9 for b in RY if 0 <= t - b < .5)
RY = [graense(k)[1] - .16 for k in range(0, NN)] + [T[32], T[21], T[58] + .2, T[89], T[97]]
def et(S, t):
    c = S.getCanvas(); c.save(); k, u = kamera(t); z = 1.016 + .007 * slag(t); c.translate(540 + KO['dx'](t), 960 + KO['dy'](t) + ryst(t)); c.rotate(KO['r'](t)); c.scale(z, z); c.translate(-540, -960); c.concat(matrix(k, u, t)); tegn(c, k, t, u); c.restore()
@functools.lru_cache(1)
def lampe(): y, x = np.mgrid[0:HH, 0:W].astype(np.float32); r = np.hypot((x - 380) / 1300, (y - 620) / 1700); return (np.clip(1.10 - .46 * r ** 1.5, .5, 1.2)[..., None] * np.float32((1.03, 1.0, .945)))
def rgb(S): return S.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32) / 255
def billede(n, slut=True):
    t = n / FPS; S = _fl(); k, u0 = kamera(t - .25 / FPS); k1, u1 = kamera(t + .25 / FPS); fart = abs(math.log(abs(NIV[k % NN].A[1]))) * abs(u1 - u0) if k == k1 else .1; m = 1 if fart < .006 else min(9, 3 + int(fart * 60)); U = 0.
    for j in range(m): et(S, t + (j / m - .5 + .5 / m) * (.5 / FPS) if m > 1 else t); U = U + rgb(S)
    I = U / m; L = LY.lin((I * 255)) * lampe(); I = LY.fremkald(L, t, eks=1.22, gloed=.05, korn=.042, maet=.88, vig=.42, sort=.010)
    LY.vandmaerke(I); LY.maerkat(I, 'POV: du danser med en stor mand for første gang', t, 4.0); return I
@functools.lru_cache(1)
def _fl(): return skia.Surface(W, HH)
if __name__ == '__main__':
    m = sys.argv[1]; cv2.setNumThreads(int(os.environ.get('TRAADE', 2)))
    if m == 'ark':
        ud_f, kol, NR = sys.argv[2], int(sys.argv[3]), [int(float(x)) for x in sys.argv[4:]]; h = int(os.environ.get('HOJ', 960)); U = []
        for n in NR: a = cv2.resize((billede(n)[..., ::-1] * 255 + .5).astype(np.uint8), (h * 9 // 16, h), interpolation=cv2.INTER_AREA); cv2.putText(a, str(n), (8, h - 10), 0, .7, (0, 0, 255), 2); U.append(a)
        while len(U) % kol: U.append(U[0] * 0)
        cv2.imwrite(ud_f, np.vstack([np.hstack(U[i:i + kol]) for i in range(0, len(U), kol)]), [1, 90])
    if m == 'stills': os.makedirs(sys.argv[2], exist_ok=True); [LY.gem(billede(int(n)), f'{sys.argv[2]}/{int(n):04d}.png') for n in sys.argv[3:]]
    if m in ('video', 'del'):          # video ud.mp4 fra til   ·   del fra til ud.mp4 (byg.sh)
        import subprocess; ud_f, a, b = (sys.argv[4], int(sys.argv[2]), int(sys.argv[3])) if m == 'del' else (sys.argv[2], int(sys.argv[3]), int(sys.argv[4])); p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', ud_f], stdin=subprocess.PIPE)
        for n in range(a, b): p.stdin.write((billede(n) * 255 + .5).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait()

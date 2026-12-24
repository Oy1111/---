"""1 PLAKATEN (efter 2 Steppers): creme papir, sorte silhuetter, én rød, en lampe, lange skygger, og en kæmpe sko der træder scenen væk. Michael Williams - Stepper"""
from f16 import *
import maerker, seddel
ORD, N, T = laes('r01'); SORT, ROED, CREME = (19, 18, 18), (190, 30, 38), (233, 227, 211); LYS = (246, 242, 230)
B_, C_, D_, E_, F_ = 1.62, 4.02, 5.10, 6.60, 8.36       # klippene: her rammer skoen gulvet
TX = Fraser(ORD, [(['BRÆKKER _hende_ NED', '_som_ _en_ *KITKAT*'], B_ + .0), (['HVEM _ellers_', '*STEPPER*', '_som_ OS'], C_, dict(y=262, luft=44)), (['UH HU UH HU', '*UH* *HU*'], D_), (['BRORMAND _jeg_ GIDER', '_ikk\'_ *GENTAGE*'], E_), (['DER\' _kun_ MIN *GUAP*', '_på_ AGENDAEN'], F_), (['HVEM _ellers_', '*STEPPER*', '_som_ OS'], T + .3, dict(y=262, luft=44))], y=270, cap=(84, 150), max=900, luft=54, mellem=.3)
@lru_cache(None)
def papir(moerk=False):
    f = np.array((40, 36, 33) if moerk else CREME, f32) / 255; q = stoej(3, W, H, 1.1) * .012 + stoej(4, W, H, 6) * .008 + stoej(5, W, H, 70) * .012; fib = np.zeros((H, W), f32); r = np.random.default_rng(8)
    for _ in range(420): x, y, a = r.uniform(0, W), r.uniform(0, H), r.uniform(0, 6.3); l = r.uniform(14, 46); cv2.line(fib, (int(x), int(y)), (int(x + l * np.cos(a)), int(y + l * np.sin(a))), float(r.uniform(-1, 1)), 1)
    return np.clip(f[None, None] * (1 + (q + pust(fib, .8) * .035)[..., None] * (2.4 if moerk else 1)), 0, 1)
@lru_cache(None)
def slid(): q = stoej(11, W, H, 1.0) + .8 * stoej(12, W, H, 3); return (1 - .55 * ss(3.1, 3.9, q))[..., None]      # små huller i trykket
def kap(c, a, b, r0, r1, p):
    """et lem: smallere forneden"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; l = np.hypot(*d) + 1e-6; n = np.array([-d[1], d[0]]) / l; c.drawPath(sti([a + n * r0, b + n * r1, b - n * r1, a - n * r0]), p); c.drawCircle(*a, r0, p); c.drawCircle(*b, r1, p)
def gaa(c, x, y, h, f, type_=0, sp=1, p=None, kant=None):
    """gående silhuet fra siden, fødderne på y. type 0 hætte, 1 frakke, 2 kasket (rød)"""
    p = p or P(SORT); q = lambda dx, dy: (x + sp * dx * h, y - dy * h); hop = .012 * abs(np.cos(f)); hy = .50 + hop
    for s_ in (1, -1):
        g = f + (0 if s_ > 0 else np.pi); th = .50 * np.sin(g); kn = .95 * max(0, np.sin(g + 1.9)) ** 1.5 + .06; k = (np.sin(th) * .245, hy - np.cos(th) * .245); a = (k[0] + np.sin(th - kn) * .235, k[1] - np.cos(th - kn) * .235); kap(c, q(0, hy), q(*k), .052 * h, .037 * h, p); kap(c, q(*k), q(*a), .037 * h, .024 * h, p); v = (th - kn) * .8; c.save(); c.translate(*q(*a)); c.scale(sp, 1); c.rotate(np.degrees(-v)); c.drawPath(blod([(-.03 * h, .005 * h), (-.03 * h, -.02 * h), (.02 * h, -.02 * h), (.075 * h, .004 * h), (.08 * h, .022 * h), (-.03 * h, .022 * h)]), p); c.restore()
        ar = -.55 * np.sin(g); s0 = (.0, .79 + hop); e = (s0[0] + np.sin(ar) * .15, s0[1] - np.cos(ar) * .15); u = (e[0] + np.sin(ar + .35) * .14, e[1] - np.cos(ar + .35) * .14); kap(c, q(*s0), q(*e), .042 * h, .032 * h, p); kap(c, q(*e), q(*u), .032 * h, .022 * h, p); kant and s_ > 0 and c.drawPath(sti([q(s0[0] + .02, s0[1] - .02), q(e[0] + .03, e[1]), q(u[0] + .02, u[1])], False), P(kant, .9, max(2, .006 * h)))
    ned = {0: .46, 1: .30, 2: .47}[type_]; sv = .02 * np.sin(f * 2); c.drawPath(blod([q(-.055, .86 + hop), q(.05, .86 + hop), q(.085, .72), q(.075, .55), q(.075 + sv, ned), q(-.075 + sv, ned), q(-.08, .56), q(-.085, .74)]), p); kap(c, q(.005, .84), q(.012, .90 + hop), .035 * h, .03 * h, p); c.drawOval(R(*sorted((q(-.045, 0)[0], q(.065, 0)[0]))[:1], q(0, .995 + hop)[1], sorted((q(-.045, 0)[0], q(.065, 0)[0]))[1], q(0, .865 + hop)[1]), p)
    if type_ == 0: c.drawPath(blod([q(-.07, .86), q(-.075, .95), q(-.02, 1.012 + hop), q(.05, .995 + hop), q(.045, .95), q(.03, .87)]), p)
    if type_ == 2: rd = P(ROED); c.drawPath(blod([q(-.05, .945 + hop), q(-.04, .99 + hop), q(.02, 1.005 + hop), q(.062, .955 + hop)]), rd); c.drawPath(sti([q(.05, .965 + hop), q(.115, .95 + hop), q(.112, .94 + hop), q(.045, .942 + hop)]), rd)
def front(c, x, y, h, f, type_=0):
    """gående silhuet lige forfra med hvide streger, som på referencens forside"""
    p, w = P(SORT), P(LYS, .95, max(2.2, .0075 * h)); q = lambda dx, dy: (x + dx * h, y - dy * h); b = .010 * np.cos(2 * f); hu = .5 + b
    for s_ in (-1, 1):
        l = .5 + .5 * np.sin(f + (0 if s_ < 0 else np.pi)); fod = .02 + .075 * (1 - l); kx = s_ * (.052 + .006 * l); kap(c, q(s_ * .045, hu), q(kx, .27 + .03 * (1 - l)), .055 * h, .042 * h, p); kap(c, q(kx, .27 + .03 * (1 - l)), q(s_ * .058, fod + .03), .042 * h, .030 * h, p); c.drawPath(blod([q(s_ * .058 - .032, fod + .03), q(s_ * .058 + .032, fod + .03), q(s_ * .062 + .04, fod - .012 - .012 * l), q(s_ * .062 - .04, fod - .012 - .012 * l)]), p); l > .6 and c.drawLine(*q(s_ * .062 - .034, fod - .012 - .010 * l), *q(s_ * .062 + .034, fod - .012 - .010 * l), w)
        sv = .03 * np.sin(f + (np.pi if s_ < 0 else 0)); kap(c, q(s_ * .125, .80 + b), q(s_ * (.165), .63 + sv * .4 + b), .045 * h, .036 * h, p); kap(c, q(s_ * .165, .63 + sv * .4 + b), q(s_ * .155, .475 + sv + b), .036 * h, .026 * h, p); c.drawPath(sti([q(s_ * .118, .80 + b), q(s_ * .128, .62 + b), q(s_ * .122, .50 + sv + b)], False), w)
    ned = {0: .46, 1: .33, 2: .47}[type_]; c.drawPath(blod([q(-.06, .87 + b), q(.06, .87 + b), q(.145, .825 + b), q(.13, .66 + b), q(.115 + (.03 if type_ == 1 else 0), ned), q(-.115 - (.03 if type_ == 1 else 0), ned), q(-.13, .66 + b), q(-.145, .825 + b)]), p); kap(c, q(0, .85 + b), q(0, .91 + b), .036 * h, .034 * h, p); c.drawOval(R(*q(-.052, 1.0 + b), *q(.052, .865 + b)), p)
    if type_ == 0: c.drawPath(blod([q(-.085, .84 + b), q(-.08, .95 + b), q(0, 1.03 + b), q(.08, .95 + b), q(.085, .84 + b)]), p); c.drawPath(blod([q(-.05, .87 + b), q(-.055, .95 + b), q(0, .995 + b), q(.055, .95 + b), q(.05, .87 + b)]), w); c.drawPath(blod([q(-.04, .88 + b), q(-.045, .95 + b), q(0, .98 + b), q(.045, .95 + b), q(.04, .88 + b)]), P((52, 50, 48)))
    if type_ == 1: c.drawPath(sti([q(-.035, .855 + b), q(0, .70 + b), q(.035, .855 + b)]), P(LYS)); c.drawPath(sti([q(-.012, .845 + b), q(-.016, .72 + b), q(0, .70 + b), q(.016, .72 + b), q(.012, .845 + b)]), p); [c.drawLine(*q(s_ * .038, .855 + b), *q(0, .60 + b), w) for s_ in (-1, 1)]
    if type_ == 2: rd = P(ROED); c.drawPath(blod([q(-.058, .945 + b), q(-.045, 1.0 + b), q(.045, 1.0 + b), q(.058, .945 + b)]), rd); c.drawOval(R(*q(-.066, .955 + b), *q(.066, .925 + b)), rd); [c.drawPath(sti([q(-.11, z + b), q(0, z - .012 + b), q(.11, z + b)], False), w) for z in (.77, .70, .63, .56)]
def sko(c, x, y, b, rot=0.):
    """stor sort sko med hvid sål, spidsen til højre. y = under sålen"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(b / 100, b / 100); k = P(SORT); w = P(LYS, 1, 1.0); c.drawPath(blod([(-46, -9), (-48, -26), (-43, -43), (-30, -41), (-14, -44), (-4, -36), (10, -27), (32, -21), (47, -15), (50, -8), (20, -7), (-20, -7)]), k); c.drawPath(blod([(-47, -10), (0, -9.5), (49, -11), (52, -5), (48, 0), (0, 0), (-46, 0), (-49, -5)]), P(LYS)); c.drawLine(-47, -4.6, 51, -5, P((170, 164, 150), 1, .7)); c.drawPath(sti([(-43, -43), (-39, -36), (-24, -34), (-14, -44)], False), w); c.drawPath(sti([(-4, -36), (-10, -20), (-8, -9)], False), P((92, 88, 82), 1, .7)); c.drawPath(sti([(30, -21), (24, -14), (26, -9)], False), P((92, 88, 82), 1, .7)); c.drawPath(sti([(-47, -28), (-34, -24), (-32, -9)], False), P((92, 88, 82), 1, .7))
    for i in range(5): u = i / 4; c.drawLine(-9 + 27 * u, -39.5 + 14.5 * u, -3 + 27 * u, -33.5 + 14 * u, P(LYS, 1, 2.0))
    c.restore()
def ben(c, x, y, b, rot=0.):
    """benet op ud af billedet og skoen"""
    a = np.radians(rot); ax, ay = x - .29 * b * np.cos(a) + .36 * b * np.sin(a), y - .29 * b * np.sin(a) - .36 * b * np.cos(a); L = 2300; dx, dy = np.sin(a * .5) * L, -np.cos(a * .5) * L; c.drawPath(sti([(ax - .15 * b, ay), (ax + .15 * b, ay), (ax + .19 * b + dx, ay + dy), (ax - .19 * b + dx, ay + dy)]), P(SORT)); c.drawLine(ax + .02 * b, ay - .1 * b, ax + .02 * b + dx, ay + dy, P((62, 58, 54), 1, 4)); c.drawLine(ax + .15 * b, ay, ax + .19 * b + dx, ay + dy, P(LYS, .9, 4)); sko(c, x, y, b, rot)
def smaek(c, x, y, k, f=SORT):
    if 0 < k < 1:
        for s_ in (-1, 1):
            for j in range(3): a = np.radians(-14 - 26 * j); r0, r1 = 40 + 90 * ud(k), 95 + 130 * ud(k); c.drawLine(x + s_ * (300 + r0 * np.cos(a)), y + r0 * np.sin(a), x + s_ * (300 + r1 * np.cos(a)), y + r1 * np.sin(a), P(f, 1 - k ** 2, 13))
def lampe(c, x, y, sv, bred_=430, bund=1500):
    a = np.radians(sv); px, py = x + np.sin(a) * y, np.cos(a) * y; c.drawLine(x, -10, px, py - 40, P(SORT, 1, 5)); c.save(); c.translate(px, py); c.rotate(-sv); c.drawPath(sti([(-44, 26), (44, 26), (bred_ * .62, bund - y), (-bred_ * .62, bund - y)]), Sh(lin_((0, 20), (0, bund - y), [(255, 253, 244, .95), (255, 253, 244, .55), (255, 253, 244, 0)], [0, .45, 1]))); c.drawPath(blod([(-14, -44), (14, -44), (22, -20), (58, 14), (58, 26), (-58, 26), (-58, 14), (-22, -20)]), P(SORT)); c.restore()
def skygge(c, tegn, x, y, a=.26, sk=-1.1, sy=.42):
    """samme tegning lagt ned på gulvet som skygge"""
    c.save(); c.translate(x, y); c.concat(skia.Matrix.MakeAll(1, sk * -1, 0, 0, -sy, 0, 0, 0, 1)); c.translate(-x, -y); p = skia.Paint(ImageFilter=skia.ImageFilters.Blur(3, 3), ColorFilter=skia.ColorFilters.Blend(skia.ColorSetRGB(19, 18, 18), skia.BlendMode.kSrcIn)); p.setAlphaf(a); c.saveLayer(None, p); tegn(c); c.restore(); c.restore()
@lru_cache(None)
def kit():
    """en KitKat-bar: to fingre i rødt papir med det rigtige logo, chokolade stikker ud af enderne"""
    def t(c):
        for i in (0, 1): y = 60 + i * 150; c.drawRRect(RR(30, y, 970, y + 138, 16), P((74, 42, 28))); c.drawRRect(RR(44, y + 8, 956, y + 58, 14), P((104, 62, 42))); c.drawRRect(RR(30, y, 970, y + 138, 16), P((42, 22, 15), 1, 5))
        c.drawPath(sti([(120, 40)] + [(120 + 9 * (j % 2), 40 + j * 13.6) for j in range(26)] + [(120, 392), (880, 392)] + [(880 - 9 * (j % 2), 392 - j * 13.6) for j in range(26)] + [(880, 40)]), P(ROED)); c.drawRect(R(120, 204, 880, 212), P((140, 16, 24))); c.drawRect(R(128, 56, 872, 70), P((226, 84, 88), .8)); [c.drawLine(140 + 730 * q, 40, 150 + 730 * q, 392, P((150, 18, 26), .35, 3)) for q in (.12, .3, .71, .9)]
        c.drawOval(R(196, 84, 804, 340), P((250, 248, 242))); maerker.logo(c, 'kitkat', 500, 212, 640, skygge=None)
    q = flade(t, 1000, 440); return til_skia(q * 255, True)
def sc_kit(c, t):
    k = t - ORD[5][1]; fald = ud((t + .25) / .3); lampe(c, 540, 130, 2.2 * np.sin(2.4 * t), 640, 1500); im = kit(); y = 960 + 14 * np.exp(-max(k, 0) / .1) * (k > 0); g = ud(k / .16) if k > 0 else 0.; g2 = np.clip(k, 0, 1)
    c.drawOval(R(120 - 40 * g, 1190, 960 + 40 * g, 1290), P((60, 52, 44), .30, sloer=16))
    for s_ in (-1, 1):
        c.save(); c.translate(s_ * (34 * g + 14 * g2), 26 * g); c.rotate(s_ * (13 * g + 2.5 * g2), 540, 1150); z = [(540, 700)] + [(540 + ((j * 7919) % 5 - 2) * 9, 720 + j * 34) for j in range(16)] + [(540, 1290)]; c.clipPath(sti(z + ([(1200, 1290), (1200, 700)] if s_ > 0 else [(-120, 1290), (-120, 700)])), True); saet(c, im, 540, y, 830, -3); c.restore()
    if k > 0:
        r = np.random.default_rng(5)
        for i in range(34): a, v = r.uniform(-2.9, -.25), r.uniform(300, 1000); s = r.uniform(5, 17); px, py = 540 + np.cos(a) * v * k, 950 + np.sin(a) * v * k + 1500 * k * k; py < 1270 and c.drawRect(R(px - s, py - s * .7, px + s, py + s * .7), P(((74, 42, 28), (120, 74, 50), (222, 196, 150))[i % 3]))
        smaek(c, 540, 1000, k / .3)
def sc_plakat(c, t, t0, moerk=False):
    u = t - t0; pul = 1 + .018 * np.exp(-((u * 2.4) % 1) * 5); lampe(c, 540, 130, 2.0 * np.sin(2.2 * t + 1), 600, 1420); z = 330 * (1 + .03 * u) * pul * tilbage(np.clip((u + .1) / .3, 0, 1), 1.1); c.drawCircle(540, 985, z, P(ROED)); g = 1 + .055 * u
    for x, h, ty, d in ((300, 560, 0, .6), (780, 555, 2, 2.4), (540, 640, 1, 0.)):
        f = 2 * np.pi * u / .8334 + d; X, Y = 540 + (x - 540) * g, 1330 + (20 if ty == 1 else 0) + 14 * u; skygge(c, lambda c, x=X, y=Y, h=h, f=f, ty=ty: front(c, x, y, h * g, f, ty), X, Y, .30, -.55, .34); front(c, X, Y, h * g, f, ty)
def sc_trin(c, t):
    """UH HU: skoen tramper på hvert HU, og et rødt glas hopper"""
    HU = [w[1] for w in ORD if w[0] == 'hu']; y0 = 1400; i = sum(t >= a for a in HU); n = HU[min(i, 2)]; p = HU[i - 1] if i else C_; loft = np.sin(np.pi * np.clip((t - p - .03) / max(n - p - .03, .05), 0, 1)) if i < 3 else 0.; loft = max(loft, 1 - ud((t - C_) / .12) if i == 0 else 0) if t < HU[0] else loft; k = t - (HU[i - 1] if i else -9); st = np.exp(-k / .09) if k < .5 else 0
    c.drawPath(sti([(0, 470), (1080, 860), (1080, 1400), (0, 1400)]), P((206, 199, 183), .75)); c.drawRect(R(0, y0, W, H), P((52, 49, 46))); c.drawRect(R(0, y0 - 14, W, y0 + 8), P((196, 188, 170))); c.drawRect(R(0, y0 + 8, W, y0 + 14), P(SORT))
    x, y = 640, y0 - 6 - 250 * loft; c.drawPath(blod([(x - 380, y0 + 60), (x + 300, y0 + 40), (x + 460, y0 + 200), (x + 420 + 60 * loft, y0 + 330), (x - 40, y0 + 260)]), P(SORT, .75, sloer=5)); gy = y0 - 8 - 46 * st; gx = 175; c.drawPath(sti([(gx - 98, gy - 270), (gx + 98, gy - 270), (gx + 84, gy), (gx - 84, gy)]), P(LYS, .45)); s = 22 * np.exp(-k * 3) * np.sin(24 * k) if 0 < k < 1 else 0; c.drawPath(sti([(gx - 92, gy - 165 - s), (gx + 92, gy - 165 + s), (gx + 84, gy - 8), (gx - 84, gy - 8)]), P(ROED)); c.drawPath(sti([(gx - 98, gy - 270), (gx - 84, gy), (gx + 84, gy), (gx + 98, gy - 270)], False), P(SORT, 1, 8)); c.drawOval(R(gx - 98, gy - 284, gx + 98, gy - 256), P(SORT, 1, 7))
    ben(c, x, y, 620, -7 * loft); k < .22 and smaek(c, x, y0 - 14, k / .22)
def sc_tlf(c, t):
    """GIDER IKK' GENTAGE: gentag-knappen på telefonen bliver slået fra"""
    u = t - D_; k = t - ORD[21][1] - .03; c.save(); c.translate(540, 1090); c.rotate(-5 + 1.2 * u); g = 1 + .02 * u; c.scale(g, g); c.drawRRect(RR(-226, -404, 250, 448, 70), P((50, 42, 34), .30, sloer=20)); c.drawRRect(RR(-238, -424, 238, 424, 66), P((250, 247, 240))); c.drawRRect(RR(-238, -424, 238, 424, 66), P((150, 144, 132), 1, 4)); c.drawRRect(RR(-212, -330, 212, 318, 6), P(SORT)); c.drawCircle(0, 370, 34, P((160, 154, 142), 1, 4)); c.drawRRect(RR(-40, -384, 40, -374, 5), P((120, 114, 104)))
    c.drawRect(R(-150, -290, 150, 10), P(ROED)); c.save(); c.translate(0, 0); c.clipRect(R(-150, -290, 150, 10)); c.drawCircle(0, -110, 92, P(CREME)); gaa(c, -50, -10, 190, 2 * np.pi * u / .8334, 1); gaa(c, 55, -10, 176, 2 * np.pi * u / .8334 + 2, 2); c.restore(); txt(c, 'Stepper', -150, 62, 38, LYS, 'inter-900', just='v'); txt(c, 'Michael Williams', -150, 98, 25, (170, 164, 152), 'inter-600', just='v'); c.drawRRect(RR(-150, 126, 150, 132, 3), P((96, 92, 86))); c.drawRRect(RR(-150, 126, -150 + 300 * (.3 + .1 * u), 132, 3), P(LYS))
    c.drawPath(sti([(-18, 178), (-18, 230), (30, 204)]), P(LYS)); on = k < 0; f = ROED if on else (110, 106, 100); c.save(); c.translate(118, 204); z = 1 + .35 * np.exp(-max(k, 0) / .08) * (k >= 0); c.scale(z, z); c.rotate(0); c.drawPath(sti([(-30, 4), (-30, -20), (18, -20)], False), P(f, 1, 7)); c.drawPath(sti([(12, -34), (30, -20), (12, -6)]), P(f)); c.drawPath(sti([(30, -4), (30, 20), (-18, 20)], False), P(f, 1, 7)); c.drawPath(sti([(-12, 6), (-30, 20), (-12, 34)]), P(f)); c.restore(); c.restore()
    if k > -.12:                                   # stort gentag-tegn, der bliver streget over
        c.save(); c.translate(790, 1330); z = .9 * tilbage((k + .12) / .16); c.scale(z, z); c.rotate(8 - 60 * (1 - ud((k + .12) / .3))); c.drawCircle(6, 10, 158, P((50, 42, 34), .28, sloer=12)); c.drawCircle(0, 0, 156, P(LYS)); c.drawCircle(0, 0, 156, P(SORT, 1, 10)); p = P(SORT, 1, 24); c.drawPath(sti([(-82, 14), (-82, -48), (50, -48)], False), p); c.drawPath(sti([(42, -92), (98, -48), (42, -4)]), P(SORT)); c.drawPath(sti([(82, -14), (82, 48), (-50, 48)], False), p); c.drawPath(sti([(-42, 92), (-98, 48), (-42, 4)]), P(SORT)); v = ud((k - .02) / .14); v > 0 and c.drawLine(-125, -125, -125 + 250 * v, -125 + 250 * v, P(ROED, 1, 30)); c.restore()
def sc_agenda(c, t):
    u = t - E_; g = 1 + .025 * u; c.save(); c.translate(540, 1080); c.rotate(3 - 1.4 * u); c.scale(g, g); GU, AG = ORD[25][1], ORD[27][1]
    import seddel
    for i, (dx, r) in enumerate(((-150, -16), (20, 3), (180, 19))): k = tilbage((t - GU + .10 - i * .05) / .2, 1.2); k > 0 and saet(c, _sed(), dx, -430 + 260 * (1 - k) - 40, 430, r + 78, midte=(.5, .5))
    c.drawRRect(RR(-318, -404, 348, 446, 16), P((50, 42, 34), .32, sloer=20)); c.drawRRect(RR(-336, -430, 330, 420, 14), P(SORT)); c.drawRect(R(-300, -408, 308, 398), P(LYS)); c.drawRect(R(-300, -408, 308, -268), P(ROED)); txt(c, 'AGENDA', 4, -302, 112, LYS); [(c.drawCircle(-318, -360 + 92 * i, 13, P(CREME)), c.drawPath(blod([(-352, -366 + 92 * i), (-335, -380 + 92 * i), (-314, -362 + 92 * i)], False), P((150, 144, 132), 1, 8))) for i in range(9)]
    for i in range(3):
        y = -140 + 178 * i; c.drawRect(R(-250, y - 56, -178, y + 16), P(SORT, 1, 8)); txt(c, 'GUAP', -140, y + 18, 104, SORT, just='v'); c.drawLine(-250, y + 62, 260, y + 62, P((176, 168, 152), 1, 3)); v = ud((t - AG + .06 - i * .16) / .13); v > 0 and c.drawPath(sti([(-262, y - 26), (-222, y + 14)] + ([(-222 + 80 * v, y + 14 - 100 * v)] if v > .3 else []), False), P(ROED, 1, 20))
    c.restore()
@lru_cache(None)
def _sed(): im = seddel.billede(1000); s = 860 / im.width(); return til_skia(flade(lambda c: (c.save(), c.scale(s, s), c.drawImage(im, 0, 0, MIP), c.restore()), 860, im.height() * s) * 255 * np.array([.93, .88, .84, 1], f32), True)
def sc_gade(c, t):
    """nat: facade med vinduer, KIOSK, og de går forbi"""
    u = t - F_; dx = -70 * u; c.save(); c.translate(dx, 0)
    for i in range(5):
        x = -60 + i * 330; c.drawRect(R(x, 0, x + 322, 960), P(((52, 47, 43), (45, 41, 38))[i % 2]))
        for r in range(5):
            for q in range(2): on = (i * 7 + r * 3 + q * 5) % 6 == 0; X, Y = x + 48 + q * 132, 60 + r * 172; c.drawRect(R(X, Y, X + 92, Y + 118), P((232, 216, 178) if on else (30, 27, 26))); c.drawLine(X + 46, Y, X + 46, Y + 118, P((52, 47, 43), 1, 6)); c.drawLine(X - 6, Y + 122, X + 98, Y + 122, P((70, 64, 58), 1, 8))
        n = ('VASKERI', 'KIOSK', 'BAGERI', 'GRILL', 'KIOSK')[i]; k = n == 'KIOSK'; c.drawRect(R(x, 956, x + 322, 1028), P(ROED if k else SORT)); txt(c, n, x + 161, 1007, 44, LYS, 'inter-900'); c.drawRect(R(x, 1028, x + 322, 1370), P((32, 29, 27))); c.drawRect(R(x + 22, 1048, x + 196, 1370), P((241, 234, 214) if k else (205, 190, 160))); c.drawRect(R(x + 214, 1048, x + 300, 1370), P((214, 204, 180) if k else (120, 108, 90))); c.drawRect(R(x + 22, 1240, x + 196, 1250), P((120, 110, 94), .5))
    c.restore(); c.drawRect(R(0, 1370, W, H), P((25, 23, 22))); c.drawRect(R(0, 1370, W, 1382), P((86, 80, 73)))
    for i in range(4): x = (i * 360 - 260 * u) % 1440 - 200; c.drawRect(R(x, 1852, x + 170, 1862), P((112, 105, 96)))
    for i, (x, ty, h) in enumerate(((180, 0, 400), (430, 1, 440), (690, 2, 405))): X = x + 95 * u; f = 2 * np.pi * u / .8334 + i * 1.9; skygge(c, lambda c, X=X, h=h, f=f, ty=ty: gaa(c, X, 1420, h, f, ty), X, 1420, .5, .6, .2); gaa(c, X, 1420, h, f, ty, kant=(150, 142, 128)); 
    slut(c, t, F_ + .25, 330, 1545, LYS, (212, 40, 46), .22, .84)
def tekst_foer(moerk):
    def f(c, o, st, n, a, y):
        c.drawString(o['s'], o['x'] + 5, y + 6, skrift(st, n), P((70, 62, 54) if not moerk else (0, 0, 0), .30 * a, sloer=5)); c.drawString(o['s'], o['x'] + 3, y + 4, skrift(st, n), P(SORT if o['rd'] else LYS, a) if not moerk else P((0, 0, 0), .6 * a)); c.drawString(o['s'], o['x'], y, skrift(st, n), P(LYS if not o['rd'] else SORT, .9 * a, 5)) if not moerk else None
    return f
for L, *_ in TX.F:
    for o in L: o['rd'] = o['s'] in ('KITKAT', 'GUAP', 'STEPPER') and not (o['s'] == 'STEPPER' and o['t'] < 5); o['rd'] and o.update(f=ROED if o['t'] < 8 else (212, 40, 46))
KLIP = [(0., sc_kit), (B_, lambda c, t: sc_plakat(c, t, B_)), (C_, sc_trin), (D_, sc_tlf), (E_, sc_agenda), (F_, sc_gade)]
TRIN = [B_, D_, F_, T]                                # her træder kæmpeskoen den gamle scene væk
def billede(n):
    t = n / 30; tt = (n // 2) * 2 / 30 if n % 30 else t; i = max(j for j, (a, _) in enumerate(KLIP) if t >= a - 1e-6); moerk = i == 5; q = flade(lambda c: KLIP[i][1](c, t)); O = oven(papir(moerk) * (1 if moerk else 1), q); O = O * slid() + papir(moerk) * (1 - slid())
    if moerk: O *= 1.0
    else: O = vig(O, .30, .5, .42, .35)
    def top(c):
        for a in TRIN:                                # skoen kommer ned oppefra, rammer i klippet og går op igen
            u = t - a if a < T else (t - T if t > T / 2 else t)
            if -.17 < u < .20: h = (1 - ud((u + .17) / .17)) if u < 0 else ss(.05, .20, u); ben(c, 560, 1330 - 1750 * h, 1150, -9 * h); u >= 0 and smaek(c, 560, 1325, (u + .02) / .2, LYS if moerk else SORT)
        if C_ - .0 <= t < C_ + .0: pass
        for o in [0]: TX.tegn(c, t, foer=tekst_foer(moerk), pop=.12) if not moerk else TX.tegn(c, t, foer=tekst_foer(True), pop=.12, farve=LYS)
        note(c, t, 'POV: du bliver spurgt,\nhvem der stepper', 'Michael Williams – Stepper', y=1420, til=3.4); vand(c, 1800, LYS if moerk or C_ <= t < D_ else (40, 34, 28), .30)
    O = oven(O, flade(top)); st = sum(np.exp(-max(t - a, 0) / .06) * (t >= a) for a in TRIN); st += np.exp(-t / .06) if t < .3 else 0
    if st > .02: O = flyt(O, 0, 13 * st * (1 if n % 2 else -1))
    return ud8(korn(O, n // 2, .017))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

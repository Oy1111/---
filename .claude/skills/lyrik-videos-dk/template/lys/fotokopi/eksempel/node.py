"""Node – Pull Up, 28,8 sekunder (64 slag): filmen, scene for scene. ROD/ = arbejdsmappe med yt_node/ (hent_yt.py), rap/node/ (rapper.py) og node_ord.json"""
import sys, os, json, functools; HER = os.path.dirname(os.path.realpath(__file__)); SK = HER + '/../../../..'; sys.path[:0] = [HER + '/..', HER + '/../../skygge', HER + '/../..', HER + '/../../../ting', SK + '/stile']
from kopi import *; import seddel, maerker, kopi; ROD = os.environ['ROD'] + '/'; START = 11.9; T = 28.8; N = 864
FOTO = HER + '/../../../ting/maerker/foto/'; ORD = [w for l in json.load(open(ROD + 'node_ord.json'))[5:18] for w in l]; B_ = functools.lru_cache(60); _i = [0]; SLAG = [b - START for b in (11.177, 11.642, 12.083, 12.547, 13.012, 13.453, 13.917, 14.358, 14.8, 15.241, 15.682, 16.053, 16.448, 16.889, 17.354, 17.818, 18.259, 18.7, 19.165, 19.606, 20.047, 20.465, 20.86, 21.255, 21.696, 22.137, 22.601, 23.112, 23.646, 24.088, 24.552, 25.063, 25.597, 26.038, 26.502, 26.944, 27.408, 27.849, 28.314, 28.732, 29.196, 29.684, 30.148, 30.589, 31.007, 31.448, 31.889, 32.331, 32.795, 33.236, 33.701, 34.165, 34.606, 35.047, 35.512, 35.93, 36.394, 36.835, 37.276, 37.671, 38.043, 38.484, 38.902, 39.32, 39.738, 40.156, 40.597, 41.)]
def O(tekst, stil='hvid', **s):
    """næste ord fra sangen: [(ORD, tid, stil)]. s = særlig stil for enkelte ord efter nummer: _1='gul'"""
    R = []
    for i, q in enumerate(tekst.split(' ')):
        w = ORD[_i[0]]; n = lambda z: ''.join(ch for ch in z.lower() if ch.isalnum()); assert n(w['w']) == n(q), (w, q, tekst); R.append((q, round(w['t'] - START, 3), s.get(f'_{i}', stil))); _i[0] += 1
    return R
def slag(t, d=.12): b = max([q for q in SLAG if q <= t] or [0]); return float(np.exp(-(t - b) / d))
# ---------- udklip (regnes én gang og gemmes) ----------
def matte(fil, felt=None):
    """personens omrids fra stile/rapper.py, gemt ved siden af billedet"""
    f = fil.rsplit('.', 1)[0] + '_matte.png'
    if not os.path.exists(f): import rapper; q = rapper.fri(cv2.imread(fil)); cv2.imwrite(f, q[..., 3])
    return cv2.imread(f, 0).astype(f32) / 255
@B_
def person(fil, x0, y0, x1, y1, b, kant=13, seed=1, bund=True, spejl=False, **k):
    """rapperen klippet ud: feltet x0..x1, y0..y1 i billedet gøres b px bredt"""
    I = cv2.imread(ROD + fil); a = matte(ROD + fil); I, a = I[y0:y1, x0:x1], a[y0:y1, x0:x1]; s = b / I.shape[1]; I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA); a = cv2.resize(a, (I.shape[1], I.shape[0]), interpolation=cv2.INTER_LINEAR); g = graa(I, **k); p = 24; g = cv2.copyMakeBorder(g, p, 0 if bund else p, p, p, cv2.BORDER_REPLICATE); a = cv2.copyMakeBorder(a, p, 0 if bund else p, p, p, cv2.BORDER_CONSTANT)
    if spejl: g, a = g[:, ::-1], a[:, ::-1]
    return klip(g, ss(.35, .65, a), kant, seed=seed)
@B_
def ting(navn, b, kant=11, **k):
    I = cv2.imread(FOTO + navn + '.webp', cv2.IMREAD_UNCHANGED); s = b / I.shape[1]; I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); a = I[..., 3].astype(f32) / 255; g = graa((I[..., :3] * a[..., None] + 128 * (1 - a[..., None])).astype(np.uint8), **k); p = 24; g, a = [cv2.copyMakeBorder(q, p, p, p, p, m) for q, m in ((g, cv2.BORDER_REPLICATE), (a, cv2.BORDER_CONSTANT))]; return klip(g, a, kant, seed=5)
@B_
def felt(fil, x0, y0, x1, y1, b, **k): I = cv2.imread(ROD + fil)[y0:y1, x0:x1]; s = b / I.shape[1]; I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); g = graa(I, **k) * 255; return til_skia(np.dstack([g, g, g, np.full_like(g, 255)]))
# ---------- scenerne ----------
HELT = ('rap/node/foto-01.jpg', 40, 20, 1190, 1200, 980)
A0 = [O('PULL UP,', _0='klip', _1='gul'), O('PULL UP,', _0='klip2', _1='gul')]
def forside(K, t, bil=1., u=0., n=0):
    """åbningen og slutningen: Node foran væggen, og bilen, der holder foran ham"""
    blok(K, lambda c: fotolag(c, vaeg(1), 540, 960 + 6 * np.sin(t), 1120)); saet(K.c, person(*HELT, gamma=.95), 540, 960 - 3 * slag(t), 1. + .012 * slag(t), .3 * np.sin(1.1 * t))
    if bil > .001:
        x = 560 + 1250 * (1 - bil); c = K.c; saet(c, ting('mercedes', 1010, gamma=.85), x, 1470 + 5 * slag(t, .08), 1., 0.); d = K.c
def s0(t, n):
    K = Side(); t1, t2 = A0[0][1][1], A0[1][1][1]; k = np.clip((t - .02) / .26, 0, 1); b = tilbage(k, 1.1); forside(K, t, b, n=n); raekke(K.o, A0[0], t, 225, 118); raekke(K.o, A0[1], t, 400, 118, seed=3); return K, {}
def ned(c, y0, y1): c.drawRect(skia.Rect.MakeXYWH(-100, y0, 1300, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [0x000A0A0A, 0xFF0A0A0A])))      # billedet går over i sort forneden
# ---- min bror, han har den på sig
A1 = [O('MIN BROR,', _1='sort'), O('HAN HAR DEN', _2='gul'), O('PÅ SIG', 'hvid')]
def s1(t, n):
    K = Side(); u = t - A1[0][0][1]; td = A1[1][2][1]; z = 1.04 + .05 * u; fuld(K, lambda c: (fotolag(c, vaeg(2, 1.1, .25, .4), 540, 980, 1130), saet(c, person('rap/node/cover-08.jpg', 215, 0, 860, 715, 1060, gamma=.9), 545, 1010 + 60 * (z - 1), z, 0), ned(c, 1330, 1580)))
    raekke(K.o, A1[0], t, 300, 100, 540); raekke(K.o, A1[1], t, 1430, 100, 540, seed=4); raekke(K.o, A1[2], t, 1580, 100, 540, seed=5); k = ss(0, .3, t - td); tusch(K.o, cirkel(330, 975, 145, 165), k, 15, GUL, 3, n=n); p, h = pil(120, 1300, 235, 1130, -40); tusch(K.o, p, ss(.15, .35, t - td), 13, GUL, 4, n=n); tusch(K.o, h, ss(.3, .4, t - td), 13, GUL, 5, n=n); return K, {}
# ---- han er to op: de står to mand oppe på taget, og en ny hånd med to fingre kommer op hver gang
A2 = [O('HAN ER TO OP,', _2='sort', _3='gul'), O('TO OP, TO OP,', _0='sort', _1='gul', _2='sort', _3='gul'), O('TO OP', _0='sort', _1='gul')]
@B_
def haand_(navn, b, rz=0, spejl=False, kant=12, rx=0, ry=0):
    """en rigtig hånd i 3D, lyst som et foto og klippet ud. navn fra skygge/stil.py eller 'TO' (to fingre op)"""
    import stil; from haand import omrids, paa; q = stil.p((13, 3, 4, 3), (-9, 3, 4, 3), stil.KN, stil.KN, (22, 60, 38, 44, 52)) if navn == 'TO' else getattr(stil, navn); a = stil.arm('ham'); w = h = int(b * 1.5); L = b * .62; P_ = paa(a.stil(q), w / 2, h * .62, L, rx, ry, rz, spejl); m, tk, z = omrids(P_, a.T, w, h, 1); z = np.where(z > 1e8, np.nan, z); z = np.where(np.isnan(z), np.nanmax(z), z).astype(f32); z = cv2.GaussianBlur(z, (0, 0), 1.6); gx, gy = cv2.Sobel(z, cv2.CV_32F, 1, 0, scale=1 / 8), cv2.Sobel(z, cv2.CV_32F, 0, 1, scale=1 / 8); N_ = np.dstack([gx, gy, np.ones_like(gx)]); N_ /= np.linalg.norm(N_, axis=2, keepdims=True); l = np.clip(-.55 * N_[..., 0] - .50 * N_[..., 1] + .62 * N_[..., 2], 0, 1); g = .02 + .86 * ss(.30, 1.02, l) - .25 * np.clip(cv2.Laplacian(cv2.GaussianBlur(z, (0, 0), 3), cv2.CV_32F) * .5, -.6, .9); return klip(np.clip(g, .02, 1), ss(.3, .7, cv2.GaussianBlur(m, (0, 0), 1.2)), kant, seed=3)
def s2(t, n):
    K = Side(); u = t - A2[0][0][1]; T2 = [A2[0][2][1], A2[1][0][1], A2[1][2][1], A2[2][0][1]]; blok(K, lambda c: fotolag(c, felt('rap/node/cover-10.jpg', 345, 330, 815, 720, 1060, gamma=.8), 540, 925 - 8 * u, 1080 + 26 * u), 520, 1330, seed=6)
    for i, (x, y, r, sp) in enumerate(((215, 1560, -7, False), (850, 1590, 8, True), (430, 1690, -2, False), (665, 1700, 4, True))):
        k = tilbage((t - T2[i] + .03) / .2, 2.); 
        if t > T2[i] - .03: saet(K.c, haand_('TO', 620, r, sp), x, y + 620 * (1 - k) - 5 * slag(t), 1., 0, skygge=(12, 14, .45))
    raekke(K.o, A2[0], t, 190, 92, 520); raekke(K.o, A2[1], t, 336, 92, 520, seed=6); raekke(K.o, A2[2], t, 490, 118, 520, seed=7); return K, {}
# ---- pull-pull up: bilen med lygterne tændt
A3 = [O('PULL-PULL UP,', _0='hvid', _1='gul'), O('PULL UP', _0='klip', _1='gul')]
def s3(t, n):
    K = Side(); u = t - A3[0][0][1]; h1, h2 = A3[0][1][1], A3[1][1][1]; z = 1. + .05 * u + .05 * (t > h1 - .02) + .05 * (t > h2 - .02); gl = max(np.exp(-abs(t - h1) / .12), np.exp(-abs(t - h2) / .12), .35)
    def tegn(c):
        c.save(); c.translate(540, 760); c.scale(z, z); c.translate(-540, -760); fotolag(c, felt('yt_node/gimig_1.jpg', 408, 96, 968, 622, 1130, gamma=.72, lav=4), 540, 730, 1130); c.drawRect(skia.Rect.MakeXYWH(-100, 1080, 1300, 1100), toning((0, 1080), (0, 1330), (.0, .0), 1.) if False else skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(0, 1060), skia.Point(0, 1290)], [0x000A0A0A, 0xFF0A0A0A])))
        for i in range(9): y = ((i / 9 + u * .9) % 1) ** 2.2; yy, b = 1290 + 640 * y, 14 + 60 * y; c.drawPath(sti([(540 - b / 2, yy), (540 + b / 2, yy), (540 + b * .7, yy + 26 + 90 * y), (540 - b * .7, yy + 26 + 90 * y)]), G(.85))
        c.drawRect(skia.Rect.MakeXYWH(-100, 0, 1300, 2000), kugle(918, 742, 460, (1., .5, 0.), [0, .22, 1], 1.) if False else skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial(skia.Point(918, 742), 520 * gl, [skia.Color4f(1, 1, 1, 1).toColor(), skia.Color4f(.45, .45, .45, 1).toColor(), skia.Color4f(0, 0, 0, 1).toColor()], [0, .2, 1])))
        for i in range(12): a = i * np.pi / 6 + .2; r = 640 * gl * (1 if i % 2 else .55); c.drawPath(sti([(918 + 16 * np.sin(a), 742 - 16 * np.cos(a)), (918 + r * np.cos(a), 742 + r * np.sin(a)), (918 - 16 * np.sin(a), 742 + 16 * np.cos(a))]), G(1.))
        c.restore()
    fuld(K, tegn, seed=8); raekke(K.o, A3[0], t, 1330, 118, 540); raekke(K.o, A3[1], t, 1530, 160, 540, seed=2); return K, {}
# ---- gi'r dem bar' designer: poserne
A4 = [O("GI'R-GI'R DEM", _1='sort'), O("BAR' DESIGNER,", _1='gul')]
@B_
def pose(logo, moerk, b=470, h=560):
    def tegn(c):
        f, l = (.10, .97) if moerk else (.97, .06); x0, y0 = 60, 190; c.drawPath(sti([(x0 + b, y0), (x0 + b + 95, y0 - 42), (x0 + b + 95, y0 + h - 62), (x0 + b, y0 + h)]), G(.42 if not moerk else .02)); c.drawPath(sti([(x0, y0), (x0 + 95, y0 - 42), (x0 + b + 95, y0 - 42), (x0 + b, y0)]), G(.22)); c.drawRect(skia.Rect.MakeXYWH(x0, y0, b, h), toning((x0, y0), (x0 + b, y0 + h), (f, f * .82 if not moerk else .2)))
        for dy in (0, -42): q = skia.Path(); xx = x0 + (95 if dy else 0); q.moveTo(xx + b * .3, y0 + dy + 30); q.cubicTo(xx + b * .3, y0 + dy - 170, xx + b * .7, y0 + dy - 170, xx + b * .7, y0 + dy + 30); c.drawPath(q, G(.03 if not moerk else .9, 1, 9))
        [c.drawLine(x0 + 4, y0 + h * q, x0 + b - 4, y0 + h * q + 7, G(.0 if not moerk else 1, .10, 3)) for q in (.33, .66)]; maerker.logo(c, logo, x0 + b / 2, y0 + h * .5, b * .74, farve='#ffffff' if moerk else '#101010', skygge=None)
    return sprite(tegn, b + 240, h + 240, 13, 4)
def s4(t, n):
    K = Side(); T4 = [A4[0][0][1], A4[0][1][1], A4[1][0][1], A4[1][1][1]]
    for i, (lo, m, x, y, s, r) in enumerate((('gucci', False, 300, 900, 1., -5), ('louis-vuitton', True, 770, 980, 1., 5), ('balenciaga', False, 330, 1420, .92, 4), ('prada', True, 760, 1480, .98, -4))):
        t0 = T4[i]; 
        if t < t0 - .03: continue
        k = tilbage((t - t0 + .03) / .2, 2.4); saet(K.c, pose(lo, m), x, y - 420 * (1 - k), s * (.98 + .02 * k) * (1 + .012 * slag(t)), r + 9 * (1 - k), skygge=(20, 22, .5))
    raekke(K.o, A4[0], t, 260, 112, 500); raekke(K.o, A4[1], t, 430, 124, 520, seed=5); return K, {}
# ---- så skrug op: knappen går et hak op hver gang
A5 = [O('SÅ SKRUG OP,', _1='hvid', _2='gul'), O('SKRUG OP', _1='gul'), O('SKRUG OP,', _0='sort', _1='gul'), O('SKRUG OP,', _0='klip', _1='gul')]
def s5(t, n):
    K = Side(); To = [A5[0][2][1], A5[1][1][1], A5[2][1][1], A5[3][1][1]]; v = 3 + sum(2 * tilbage((t - q + .04) / .16, 1.7) for q in To if t > q - .04); X, Y, R = 540, 960, 285; a = lambda q: np.radians(-225 + 270 * q / 11)
    def tegn(c):
        fotolag(c, vaeg(3, .45, .5, .25), 540, 960, 1130); c.drawRect(skia.Rect.MakeXYWH(-10, 610, 1100, 900), toning((0, 610), (0, 760), (.62, .13))); c.drawRect(skia.Rect.MakeXYWH(-10, 1505, 1100, 10), G(.9)); c.drawRect(skia.Rect.MakeXYWH(-10, 608, 1100, 8), G(1.)); F = skrift(62)
        for q in range(12): aa = a(q); c.drawLine(X + (R + 34) * np.cos(aa), Y + (R + 34) * np.sin(aa), X + (R + 66) * np.cos(aa), Y + (R + 66) * np.sin(aa), G(1., 1, 9)); s = str(q); c.drawString(s, X + (R + 112) * np.cos(aa) - F.measureText(s) / 2, Y + (R + 112) * np.sin(aa) + 24, F, G(1.))
        c.drawCircle(X + 14, Y + 22, R + 8, G(0., .8)); c.drawCircle(X, Y, R, kugle(X - 90, Y - 120, R * 1.5, (.95, .42, .05))); c.drawCircle(X, Y, R * .78, kugle(X - 60, Y - 90, R * 1.2, (.55, .16, .02))); c.drawCircle(X, Y, R, G(1., 1, 8)); aa = a(v); c.drawLine(X + R * .30 * np.cos(aa), Y + R * .30 * np.sin(aa), X + R * .92 * np.cos(aa), Y + R * .92 * np.sin(aa), G(1., 1, 26))
        for i, x in enumerate((110, 250, 830, 970)): c.drawCircle(x, 1400, 44, kugle(x - 12, 1386, 60, (.9, .3, .04))); c.drawCircle(x, 1400, 44, G(1., 1, 5))
    fuld(K, tegn, seed=9); o = K.o; q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(X - R - 18, Y - R - 18, X + R + 18, Y + R + 18), -225, float(270 * v / 11)); o.drawPath(q, P(GUL, .25, 44, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))); o.drawPath(q, P(GUL, 1, 17)); ly = slag(t); o.drawCircle(970, 690, 15, P(GUL)); o.drawCircle(970, 690, 34 + 14 * ly, P(GUL, .35, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
    i = sum(t >= q[0][1] - .04 for q in A5) - 1; y0 = 300; q = A5[max(0, i)]; raekke(o, q, t, y0, 128, 520, seed=3 + i); r = (1.6 * i + 1.) * np.exp(-max(0, t - To[max(0, i)]) / .12) * (t > To[max(0, i)]); return K, dict(ryst=(9 * r * np.sin(t * 90), 7 * r * np.cos(t * 77)))
# ---- pausen: højttaleren pumper, og naboen klager
@B_
def hoejt(w, h):
    def tegn(c): c.drawRoundRect(skia.Rect.MakeXYWH(20, 20, w - 40, h - 40), 34, 34, toning((0, 0), (w, h), (.20, .05))); [(c.drawCircle(x, y, 13, G(.8)), c.drawLine(x - 7, y - 7, x + 7, y + 7, G(.0, 1, 4))) for x in (56, w - 56) for y in (56, h - 56)]
    return sprite(tegn, w, h, 14, 5)
def s6(t, n):
    K = Side(); u = t - 9.36; ly = slag(t, .10); 
    def tegn(c): fotolag(c, vaeg(4, 1., .5, .5), 540, 960, 1130)
    blok(K, tegn, 560, 1520, seed=11, y1=None) if False else blok(K, tegn, 420, 1500, seed=11); c = K.c; s = 1 + .016 * ly; c.save(); c.translate(540, 960); c.scale(s, s); c.translate(-540, -960); saet(c, hoejt(640, 1010), 540, 960)
    for x, y, r, f in ((540, 640, 92, .5), (540, 1090, 236, 1.)): q = r * (1 + .05 * ly * f); c.drawCircle(x, y, q + 16, G(1., 1, 8)); c.drawCircle(x, y, q, kugle(x - r * .25, y - r * .3, r * 1.25, (.75, .20, .02))); [c.drawCircle(x, y, q * z, G(.0, .7, 6)) for z in (.84, .68)]; c.drawCircle(x, y, q * .40, kugle(x - r * .12, y - r * .14, r * .5, (1., .5, .05))); 
    c.restore(); o = K.o
    for i in range(3):
        k = (u * 1.12 + i / 3) % 1; r = 300 + 460 * k
        for sd in (0, 180): q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(540 - r, 1000 - r, 540 + r, 1000 + r), sd - 26, 52); o.drawPath(q, P(SORT if False else GUL, .95 * (1 - k) ** .6, 13))
    tape(o, 'NABOEN KLAGER', 1330, 1130, ss(.42, .74, u), fart=26 * u); tape(o, 'SKRU NED', 560, 800, ss(1.05, 1.35, u), 80, 'sort', fart=-30 * u); r = ly * 5; return K, dict(ryst=(r * np.sin(t * 81), r * np.cos(t * 67)))
# ---- sten fra dolce gabbana
A6 = [O('STEN FRA', _0='gul'), O('DOLCE GABBANA', _0='hvid', _1='sort')]
def s7(t, n):
    K = Side(); u = t - A6[0][0][1]; k = tilbage((u + .05) / .24, 1.6); q = n // 3; r = np.random.default_rng(q)
    def sten(c):
        cx, w = 450, 410; top, gi, bu = 60, 250, 800; T_ = [(cx - w * .56, top), (cx - w * .2, top), (cx + w * .2, top), (cx + w * .56, top)]; M = [(cx - w, gi), (cx - w * .5, gi), (cx, gi), (cx + w * .5, gi), (cx + w, gi)]; F_ = [[T_[0], M[0], M[1]], [T_[0], T_[1], M[1]], [T_[1], M[1], M[2]], [T_[1], T_[2], M[2]], [T_[2], M[2], M[3]], [T_[2], T_[3], M[3]], [T_[3], M[3], M[4]]] + [[M[i], M[i + 1], (cx, bu)] for i in range(4)] + [[M[0], M[1], (cx - w * .3, gi + 230)], [M[3], M[4], (cx + w * .3, gi + 230)], [M[1], M[2], (cx - w * .1, gi + 300)], [M[2], M[3], (cx + w * .1, gi + 300)]]; f0 = (.95, .55, .82, 1., .60, .28, .12, .62, .97, .38, .10, 1., .55, .25, .78)
        for i, (p, f) in enumerate(zip(F_, f0)): v = float(np.clip(f + .34 * np.sin(q * 1.3 + i * 2.1), .04, 1)); c.drawPath(sti(p), G(v)); c.drawPath(sti(p), G(.0, .9, 5))
    saet(K.c, sprite(sten, 900, 860, 15, 6), 540, 1010 - 700 * (1 - k) + 8 * np.sin(2 * t), 1.02, -5 + 3 * np.sin(1.6 * t), skygge=(26, 28, .5)); o = K.o
    for i in range(5):
        x, y = ((205, 760), (905, 830), (800, 1330), (250, 1240), (560, 640))[i]; z = abs(np.sin(2.3 * t + i * 1.9)) ** 3 * 58; o.drawPath(sti([(x, y - z), (x + z * .16, y - z * .16), (x + z, y), (x + z * .16, y + z * .16), (x, y + z), (x - z * .16, y + z * .16), (x - z, y), (x - z * .16, y - z * .16)]), P(GUL if i % 2 else SORT))
    td = A6[1][0][1]; k2 = tilbage((t - td + .03) / .2, 2.2)
    if t > td - .03: o.save(); o.translate(560, 1500 + 300 * (1 - k2)); o.rotate(float(-4 + 3 * np.sin(3 * t))); p = sti([(-230, -150), (190, -150), (290, 0), (190, 150), (-230, 150)]); o.save(); o.translate(7, 11); o.drawPath(p, P((0, 0, 0), .5, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4))); o.restore(); o.drawPath(p, P(HVID)); o.drawCircle(238, 0, 15, P(SORT)); maerker.logo(o, 'dolce-gabbana', -34, -4, 270, farve='#141414', skygge=None); o.restore(); tusch(o, [(792, 1462), (735, 1400), (640, 1370)], k2, 6, SORT, 2, n=n)
    raekke(o, A6[0], t, 260, 124, 520, seed=2); raekke(o, A6[1], t, 440, 112, 520, seed=8); return K, {}
# ---- du-duften nærmer, råber: fri marijuana
A7 = [O('DU-DUFTEN', 'hvid'), O('NÆRMER,', 'sort'), O('RÅBER:', 'gul'), O("'FRI", 'gul'), O("MARIJUANA'", 'sort')]
def blad(c, x, y, s, rot=0., f=.06, k=1.):
    """et hampeblad med syv takkede flige"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for a, l in ((0, 1.), (32, .88), (-32, .88), (62, .64), (-62, .64), (98, .36), (-98, .36)):
        l *= 300 * k; b = l * .115; n = 9; u = np.linspace(0, 1, n * 2 + 1); br = b * np.sin(np.pi * np.clip(u * .96 + .04, 0, 1) ** .72) * (1 + .32 * (np.arange(n * 2 + 1) % 2)); p = [(q, -l * w) for q, w in zip(br, u)] + [(-q, -l * w) for q, w in zip(br[::-1], u[::-1])]; c.save(); c.rotate(a); c.drawPath(sti(p), G(f)); c.drawLine(0, 0, 0, -l * .93, G(1 - f, .85, 4)); [c.drawLine(0, -l * w, sg * br[2 * i + 2] * .7, -l * (w + .07), G(1 - f, .7, 2.4)) for i, w in enumerate(np.linspace(.12, .78, 7)) for sg in (-1, 1)]; c.restore()
    c.drawLine(0, 0, 4, 120 * k, G(f, 1, 12)); c.restore()
@B_
def _blad(): return sprite(lambda c: blad(c, 330, 340, 1.), 660, 520, 13, 7)
def s8(t, n):
    K = Side(); u = t - A7[0][0][1]; tf = A7[3][0][1]; blok(K, lambda c: fotolag(c, vaeg(5, .9, .8, .5), 540, 960, 1130), 470, 1400, seed=12); saet(K.c, person('yt_node/zebah_0.jpg', 330, 0, 960, 632, 960, gamma=.85, bund=True), 470 - 10 * u, 905, 1.03, 0)
    if t < tf - .04:
        for i in range(4):
            x = np.linspace(1130, 1130 - (470 - 24 * i) * ss(0, .5, u + .06), 40); y = 800 + 74 * (i - 1.5) * ((x - 640) / 440).clip(0) + 26 * np.sin(x / 58 - 9 * t + i) * ((x - 600) / 480).clip(0, 1); p = np.stack([x, y], 1); K.c.drawPath(sti(p, False), G(.0, 1, 34 - 3 * i)); K.c.drawPath(sti(p, False), G(1., 1, 21 - 3 * i))
        saet(K.c, _blad(), 1010 - 190 * ss(0, .7, u), 1120, .62, 12 * np.sin(5 * t), skygge=(12, 14, .5))
    else:
        k = tilbage((t - tf + .04) / .2, 1.9); y = 1620 + 900 * (1 - k); r = 2.5 * np.sin(7 * t); c = K.c; c.save(); c.translate(640, y); c.rotate(r + 3); c.scale(.80, .80); c.drawRect(skia.Rect.MakeXYWH(-24, -200, 48, 900), G(.55)); c.drawRect(skia.Rect.MakeXYWH(-24, -200, 48, 900), G(0., 1, 7)); q = sti(ru_kant(-400, -640, 400, 10, 9, 4)); c.save(); c.translate(20, 22); c.drawPath(q, G(.0, .7)); c.restore(); c.drawPath(q, G(1.)); c.drawPath(q, G(.0, 1, 9)); blad(c, 0, -190, 1.16, 0, .05); c.restore()
        for sg in (-1, 1): saet(c, haand_('NAEVE', 560, 0, sg > 0), 640 + sg * 30, y + 250, .9, sg * 4, skygge=(10, 12, .5)) if sg < 0 else None
    o = K.o; raekke(o, A7[0], t, 215, 108, 520, til=tf - .04); raekke(o, A7[1], t, 365, 108, 520, til=tf - .04, seed=4); raekke(o, A7[2], t, 1390, 130, 520, til=tf - .04, seed=5); raekke(o, A7[3], t, 250, 140, 520, seed=6); raekke(o, A7[4], t, 440, 150, 520, seed=7); return K, {}
# ---- cicita fløjet ind fra dominicana
A8 = [O("'CI-'CITA", 'klip2'), O('FLØJET IND FRA', _0='sort'), O('DOMINICANA', 'gul')]
@B_
def fly_():
    def tegn(c):
        q = skia.Path(); q.moveTo(70, 330); q.cubicTo(100, 262, 200, 240, 320, 238); q.lineTo(1010, 238); q.cubicTo(1130, 240, 1240, 270, 1330, 262); q.cubicTo(1300, 330, 1130, 412, 950, 416); q.lineTo(260, 416); q.cubicTo(150, 414, 76, 380, 70, 330); q.close(); c.drawPath(sti([(1100, 250), (1230, 40), (1330, 40), (1290, 262)]), toning((1100, 40), (1320, 260), (.10, .30))); c.drawPath(q, toning((0, 236), (0, 420), (1., .30))); c.save(); c.clipPath(q, True); c.drawRect(skia.Rect.MakeXYWH(0, 376, 1400, 60), G(.10)); c.drawRect(skia.Rect.MakeXYWH(0, 352, 1400, 7), G(.0)); c.restore()
        for i in range(26): c.drawRoundRect(skia.Rect.MakeXYWH(290 + i * 29, 288, 15, 24), 6, 6, G(.04))
        c.drawPath(sti([(108, 292), (150, 268), (196, 268), (196, 300), (106, 306)]), G(.03)); c.drawPath(sti([(560, 372), (760, 372), (1000, 560), (900, 560)]), toning((560, 372), (960, 560), (.85, .25))); c.drawPath(sti([(1130, 300), (1240, 300), (1350, 380), (1290, 380)]), G(.4)); [(c.drawRoundRect(skia.Rect.MakeXYWH(x, y, 150, 74), 36, 36, toning((0, y), (0, y + 74), (.95, .12))), c.drawOval(skia.Rect.MakeXYWH(x - 6, y + 4, 34, 66), G(.03))) for x, y in ((610, 432),)]; F = skrift(76); c.drawString('CICITA AIR', 600 - 260, 0, F, G(0))
    return sprite(tegn, 1420, 620, 13, 8)
def palme(c, x, y, s, rot=0., f=.0, vind=0.):
    """en palme i silhuet: hvert blad er en ribbe med smalle flige, der hænger"""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(rot); c.drawPath(sti([(-15, 0), (-9, -150), (2, -300), (14, -430), (27, -430), (20, -300), (13, -150), (17, 0)]), G(f)); r = np.random.default_rng(int(abs(x)) + 3)
    for a, L in ((-178, 215), (-152, 235), (-122, 215), (-96, 185), (-66, 205), (-36, 235), (-6, 225), (16, 170), (196, 165)):
        a = np.radians(a + r.uniform(-5, 5)); u = np.linspace(0, 1, 26); xs, ys = 20 + L * u * np.cos(a) + vind * u * u, -428 + L * u * np.sin(a) + 125 * u ** 2.1; c.drawPath(sti(np.stack([xs, ys], 1), False), G(f, 1, 5)); dx, dy = np.gradient(xs), np.gradient(ys); q = np.hypot(dx, dy); dx, dy = dx / q, dy / q
        for i in range(2, 26):
            l = 74 * np.sin(np.pi * u[i] ** .75) ** .8 + 10
            for sg in (-1, 1): vx, vy = dx[i] * .72 - sg * dy[i] * .70, dy[i] * .72 + sg * dx[i] * .70 + .42; m = np.hypot(vx, vy); c.drawPath(sti([(xs[i] - 3 * dy[i], ys[i]), (xs[i] + 3 * dy[i] + 4, ys[i] + 3), (xs[i] + l * vx / m, ys[i] + l * vy / m)]), G(f))
    c.restore()
def s9(t, n):
    K = Side(); u = t - A8[0][0][1]; tf, td = A8[1][0][1], A8[2][0][1]
    def tegn(c):
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), toning((0, 180), (0, 1500), (.34, 1.))); c.drawCircle(800, 1180, 250, G(1.)); r = np.random.default_rng(6)
        for i in range(7):
            x, y, s = (r.uniform(-200, 1300) + 60 * u) % 1500 - 200, r.uniform(480, 1150), r.uniform(.6, 1.4); [c.drawCircle(x + q * 60 * s, y - abs(1.5 - q) * -16 * s, (52 - 12 * abs(1.5 - q)) * s, G(.92, .55)) for q in range(4)]
        c.drawRect(skia.Rect.MakeXYWH(0, 1440, W, 500), toning((0, 1440), (0, 1920), (.55, .06))); [c.drawLine(800 - (30 + 230 * q) * (1 - .5 * q), 1452 + 330 * q ** 1.5, 800 + (30 + 230 * q) * (1 - .5 * q), 1452 + 330 * q ** 1.5, G(1., .9, 5 + 8 * q)) for q in np.linspace(0, .72, 9)]; k = ss(-.1, .35, t - td)
        for x, s, r_ in ((70, 2.15, 4), (1015, 1.8, -7), (250, 1.35, -5)): palme(c, x, 1960 + 900 * (1 - k), s, r_ + 1.4 * np.sin(2 * t + x), .0, 14 * np.sin(3 * t + x))
    fuld(K, tegn, seed=13); k = ss(0, 1.45, t - tf + .05); x, y = 1700 - 1130 * (1 - (1 - k) ** 2), 760 + 190 * k; t > tf - .06 and saet(K.c, fly_(), x + 10 * np.sin(2 * t), y + 8 * np.sin(3 * t), .80, 3.5 - 6 * k); k0 = tilbage((u + .05) / .2, 1.5)
    if t < tf + .28: q = _kvinde(); s_ = ss(0, .3, t - tf + .02); saet(K.c, q, 560 - 1000 * s_, 1370 + 500 * (1 - k0), 1.12)
    o = K.o; raekke(o, A8[0], t, 300, 128, 520, seed=4); raekke(o, A8[1], t, 470, 100, 520, seed=5); kd = tilbage((t - td + .03) / .2, 2.)
    if t > td - .03:
        o.save(); o.translate(540, 1420 + 400 * (1 - kd)); o.rotate(-3.); p = sti(ru_kant(-430, -150, 430, 150, 4, 1.5)); o.save(); o.translate(8, 12); o.drawPath(p, P((0, 0, 0), .5, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4))); o.restore(); o.drawPath(p, P(HVID)); o.drawRect(skia.Rect.MakeXYWH(-430, -150, 860, 52), P(SORT)); o.drawString('BOARDING PASS', -400, -112, skrift(32, 'inter-900'), P(HVID)); F = skrift(100); o.drawString('SDQ', -400, 24, F, P(SORT)); o.drawString('CPH', 20, 24, F, P(SORT)); o.drawLine(-190, -14, -30, -14, P(SORT, 1, 8)); o.drawPath(sti([(-30, -40), (8, -14), (-30, 12)]), P(SORT)); f2 = skrift(28, 'inter-600'); o.drawString('SANTO DOMINGO', -400, 74, f2, P(SORT)); o.drawString('KØBENHAVN', 20, 74, f2, P(SORT)); o.drawString("PASSAGER: 'CICITA", -400, 122, f2, P(SORT)); r = np.random.default_rng(3); xx = 262
        while xx < 405: w = float(r.uniform(3, 10)); o.drawRect(skia.Rect.MakeXYWH(xx, -76, w, 200), P(SORT)); xx += w + float(r.uniform(3, 8))
        [o.drawCircle(232, yy, 4, P(SORT)) for yy in range(-85, 145, 18)]; o.restore()
    raekke(o, A8[2], t, 1640, 158, 540, seed=6); return K, {}
@B_
def _kvinde(kun=None):
    """en kvinde i profil med hestehale, helt sort med hvid saksekant"""
    from profil import hoved; P_, Tn = hoved('hun', 'ponytail01', 520, 470, 440, -90); m = np.zeros((1250, 1000), np.uint8)
    for q in Tn: cv2.fillConvexPoly(m, np.round(P_[q][:, :2] * 8).astype(np.int32), 255, cv2.LINE_AA, 3)
    a = m.astype(f32) / 255; y, x = np.mgrid[0:1250, 0:1000].astype(f32); e = cv2.GaussianBlur(a, (0, 0), 16); g = .02 + .55 * ss(.35, .75, np.roll(e, -26, 1) * 0 + (1 - np.roll(e, 20, 1))) * a; return klip(np.clip(g, 0, 1), a, 14, seed=9, )
# ---- flous
A9 = [O('FLOUS', 'gul')]
def s10(t, n):
    K = Side(); t0 = A9[0][0][1]; u = t - t0; 
    def tegn(c): fotolag(c, felt('yt_node/didi_1.jpg', 318, 104, 838, 622, 1240, gamma=.62, klahe=4., lav=6), 540, 800, 1240 + 40 * u); c.drawRect(skia.Rect.MakeXYWH(0, 1200, W, 740), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 1220), skia.Point(0, 1430)], [0x000A0A0A, 0xFF0A0A0A])))
    fuld(K, tegn, seed=14); c = K.c; r = np.random.default_rng(8); im = seddel.billede(1000); 
    for i in range(34):
        b, x, w = r.uniform(300, 520), r.uniform(-40, 1120), r.uniform(0, 6.28); lig = i < 17; x = x if abs(x - 520) > 300 else 540 + 330 * np.sign(x - 519); f = (u + .15) * r.uniform(1.0, 1.5) * 1500 - r.uniform(0, 2300) * (0 if lig else 1); y = min(-200 + f, 1610 + (i % 9) * 34) if lig else -240 + f
        if y < -230 or y > H + 200 or f < 0: continue
        ld = lig and y >= 1609; c.save(); c.translate(x + (0 if ld else 50 * np.sin(4 * t + w)), y); c.rotate(float(r.uniform(-30, 30) + (0 if ld else 40 * np.sin(3 * t + w)))); c.scale(1, float(.62 if ld else .35 + .6 * abs(np.sin(5 * t + w)))); h = b * im.height() / im.width(); q = skia.Paint(AntiAlias=True); q.setColorFilter(skia.ColorFilters.Matrix([.45, .95, .25, 0, -.42] * 3 + [0, 0, 0, 1, 0])); c.drawRect(skia.Rect.MakeXYWH(-b / 2 - 7, -h / 2 - 7, b + 14, h + 14), G(.02)); c.drawRect(skia.Rect.MakeXYWH(-b / 2 - 4, -h / 2 - 4, b + 8, h + 8), G(1.)); c.drawImageRect(im, skia.Rect.MakeXYWH(-b / 2, -h / 2, b, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), q); c.restore()
    s = 1 + .03 * slag(t); raekke(K.o, A9[0], t, 1235, int(250 * s), 540, seed=3); return K, dict(ryst=(8 * np.exp(-max(0, u) / .12) * np.sin(t * 90) * (u > 0), 0))
# ---- stilen bar' christian dior: mærket bliver syet på
A10 = [O("STILEN BAR'", _0='sort'), O('CHRISTIAN DIOR', _0='hvid', _1='gul')]
def s11(t, n):
    K = Side(); u = t - A10[0][0][1]; td = A10[1][0][1]; fuld(K, lambda c: (fotolag(c, vaeg(6, 1., .2, .4), 540, 960, 1130), saet(c, person('rap/node/cover-01.jpg', 340, 60, 1000, 930, 1120, gamma=.8, lav=3.), 545, 1130 - 10 * u, 1. + .02 * u)), seed=15); o = K.o; k = ss(-.05, .16, t - td)
    if t > td - .05:
        o.save(); o.translate(400, 1500 + 260 * (1 - k)); o.rotate(-5.); r = skia.Rect.MakeXYWH(-310, -130, 620, 260); o.save(); o.translate(8, 12); o.drawRect(r, P((0, 0, 0), .6, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))); o.restore(); o.drawRect(r, P(HVID)); [o.drawLine(-310, q, 310, q, P((190, 186, 182), .5, 1.6)) for q in range(-126, 130, 7)]; maerker.logo(o, 'dior', 0, 0, 430, farve='#141414', skygge=None); per = np.array([(-292, -112), (292, -112), (292, 112), (-292, 112), (-292, -112)], float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(per, axis=0).T))]; ks = ss(.1, .85, t - td) * d[-1]
        for q in np.arange(0, ks, 34): a, b = [(np.interp(z, d, per[:, 0]), np.interp(z, d, per[:, 1])) for z in (q, min(q + 20, d[-1]))]; o.drawLine(*a, *b, P(GUL, 1, 8))
        if ks < d[-1]: x, y = np.interp(ks, d, per[:, 0]), np.interp(ks, d, per[:, 1]); o.drawLine(x, y, x + 95, y - 150 + 40 * np.sin(t * 60), P(SORT, 1, 13)); o.drawLine(x, y, x + 95, y - 150 + 40 * np.sin(t * 60), P((235, 235, 235), 1, 7))
        o.restore()
    raekke(o, A10[0], t, 300, 112, 520, seed=2); raekke(o, A10[1], t, 470, 112, 520, seed=4); return K, {}
# ---- hun er ikk' hidsig, men slår
A11 = [O("HUN ER IKK'", _0='sort'), O('HIDSIG, MEN', _0='hvid', _1='sort'), O('SLÅR', 'gul')]
def s12(t, n):
    K = Side(); u = t - A11[0][0][1]; ts = A11[2][0][1]; k0 = tilbage((u + .06) / .2, 1.4); saet(K.c, _kvinde(), 420 - 500 * (1 - k0), 1290, 1.05, 0, skygge=(22, 24, .45)); o = K.o; f = t - ts
    if f > -.17:
        k = ss(-.17, 0, f); x, r = 1550 - 830 * k, 48 - 62 * k; im = haand_('AABEN', 980, 0, True, 15)
        if f < .0: [saet(K.c, im, x + 130 * q, 1120 - 26 * q, 1.12, r + 12 * q, a=.30) for q in (3, 2, 1)]
        saet(K.c, im, x + 16 * np.sin(t * 70) * np.exp(-max(0, f) / .08), 1120, 1.12 * (1 + .10 * np.exp(-max(0, f) / .07)), r, skygge=(30, 34, .55))
    if f > 0:
        for i in range(16): a = i * np.pi / 8 + .15; r0, r1 = 400 + 50 * (i % 2), 400 + (150 + 90 * (i % 3)) * ud(f / .12); tusch(o, [(690 + r0 * np.cos(a), 880 + r0 * np.sin(a)), (690 + r1 * np.cos(a), 880 + r1 * np.sin(a))], 1, 13, SORT, i, n=n)
    raekke(o, A11[0], t, 215, 104, 520, seed=2); raekke(o, A11[1], t, 362, 104, 520, seed=3); raekke(o, A11[2], t, 1500, 230, 560, seed=6); q = 22 * np.exp(-max(0, f) / .10) * (f > 0); return K, dict(ryst=(q * np.sin(t * 95), q * np.cos(t * 80)))
# ---- jeg gi'r hva' jeg får
A12 = [O("JEG GI'R", _1='gul'), O("HVA' JEG FÅR", _2='gul')]
def s13(t, n):
    K = Side(); u = t - A12[0][0][1]; blok(K, lambda c: fotolag(c, felt('rap/node/cover-06.jpg', 22, 40, 978, 640, 1080, gamma=1.05, lav=4, klahe=2.6), 540, 868, 1080 + 40 * u), 520, 1200, seed=16); o = K.o; t1, t2 = A12[0][1][1], A12[1][2][1]
    for f, w in ((HVID, 40), (SORT, 24)):
        p, h = pil(290, 1300, 800, 1300, -90, 74); tusch(o, p, ss(0, .16, t - t1), w, f, 1, n=n); tusch(o, h, ss(.13, .2, t - t1), w, f, 2, n=n)
    for f, w in ((SORT, 40), (GUL, 24)):
        p, h = pil(800, 1590, 290, 1590, -90, 74); tusch(o, p, ss(0, .16, t - t2), w, f, 3, n=n); tusch(o, h, ss(.13, .2, t - t2), w, f, 4, n=n)
    raekke(o, A12[0], t, 230, 124, 520, seed=5); raekke(o, A12[1], t, 402, 118, 520, seed=8); return K, {}
# ---- si'r til hende hva' jeg får: beskeden
A13 = [O("SI'R TIL HENDE", _2='sort'), O("HVA' JEG FÅR", _2='gul')]
def s14(t, n):
    K = Side(); u = t - A13[0][0][1]; k = tilbage((u + .05) / .24, 1.3); fuld(K, lambda c: fotolag(c, vaeg(7, 1.05, .7, .6), 540, 960, 1130), seed=17); o = K.o; o.save(); o.translate(560, 1180 + 900 * (1 - k)); o.rotate(float(4 + 1.2 * np.sin(2 * t))); R_ = lambda x, y, b, h, r, p: o.drawRoundRect(skia.Rect.MakeXYWH(x, y, b, h), r, r, p); o.save(); o.translate(16, 20); R_(-310, -560, 620, 1180, 92, P((0, 0, 0), .55, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))); o.restore(); R_(-322, -572, 644, 1204, 100, P(HVID)); R_(-308, -558, 616, 1176, 88, P(SORT)); R_(-286, -536, 572, 1132, 68, P(HVID)); R_(-80, -512, 160, 44, 22, P(SORT)); o.drawString('9:41', -232, -476, skrift(30, 'inter-600'), P(SORT)); F = skrift(40, 'inter-900'); o.drawCircle(0, -392, 46, P(SORT)); o.drawString('H', -15, -377, F, P(HVID)); f2 = skrift(30, 'inter-600'); o.drawString('Hende', -f2.measureText('Hende') / 2, -312, f2, P(SORT)); o.drawLine(-286, -284, 286, -284, P((160, 156, 152), 1, 2)); f3 = skrift(39, 'inter-600'); t1, t2 = A13[0][2][1], A13[1][0][1]
    def boble(tx, y, hoejre, k, f, tf):
        if k <= 0: return
        b = max(f3.measureText(q) for q in tx) + 56; h = 48 * len(tx) + 38; x = 262 - b if hoejre else -262; o.save(); xx = x + (b if hoejre else 0); o.translate(xx, y + h); o.scale(float(k), float(k)); o.translate(-xx, -y - h); R_(x, y, b, h, 34, P(f)); [o.drawString(q, x + 28, y + 57 + 48 * i, f3, P(tf)) for i, q in enumerate(tx)]; o.restore()
    boble(["Hva' gi'r du mig?"], -240, False, tilbage((u + .02) / .16), (196, 192, 188), SORT); boble(["Det samme,", "som jeg får"], -96, True, tilbage((t - t2 + .03) / .16), GUL, SORT); t > t2 + .3 and [o.drawCircle(-222 + 34 * i, 170 - 8 * max(0, np.sin(9 * t - i)), 11, P((120, 117, 114))) for i in range(3)]; R_(-262, 500, 440, 64, 32, P((160, 156, 152), 1, 3)); o.drawString('Besked', -234, 543, skrift(30, 'inter-600'), P((130, 127, 124))); o.drawCircle(228, 532, 32, P(GUL)); o.drawPath(sti([(228, 514), (244, 534), (233, 534), (233, 550), (223, 550), (223, 534), (212, 534)]), P(SORT)); o.restore(); raekke(o, A13[0], t, 290, 112, 520, seed=3); raekke(o, A13[1], t, 455, 118, 520, seed=6); return K, {}
# ---- slutkort: samme billede som åbningen, så filmen går i ring
def s15(t, n):
    t0 = 26.72; u = t - t0; k = ss(T - .34, T - .03, t); K = Side(); forside(K, t, 1 + 0 * k, n=n) if k == 0 else None
    if k > 0: forside(K, t, 0., n=n); saet(K.c, ting('mercedes', 1010, gamma=.85), 560 - 1500 * k * k, 1470, 1., 0)
    e = T - .10
    if t < e: o = K.o; raekke(o, [('NODE', t0 + .04, 'klip')], t, 230, 128, 520, seed=2); raekke(o, [('PULL UP', t0 + .16, 'gul')], t, 412, 150, 520, seed=4); raekke(o, [('LIKE', t0 + .42, 'hvid'), ('FØLG', t0 + .60, 'sort'), ('SKRIV', t0 + .78, 'hvid')], t, 1105, 88, 540, seed=5); raekke(o, [('ØNSK NÆSTE SANG', t0 + .98, 'gul')], t, 1232, 74, 540, seed=6)
    return K, {}
t_ = lambda A, d=.05: A[0][0][1] - d
SC = [(0., s0, None, 0), (t_(A1), s1, 'scan', .20), (t_(A2, .04), s2, 'glid', .13), (t_(A3), s3, 'scan', .18), (t_(A4), s4, 'glid', .15), (t_(A5), s5, 'riv', .20), (9.36, s6, 'glid', .15), (t_(A6, .06), s7, 'scan', .20), (t_(A7), s8, 'glid2', .16), (t_(A8), s9, 'riv', .24), (t_(A9, .06), s10, 'scan', .18), (t_(A10), s11, 'glid', .16), (t_(A11), s12, 'scan', .18), (t_(A12, .10), s13, 'riv', .24), (t_(A13), s14, 'glid2', .15), (26.72, s15, 'scan', .22)]
MAERKAT = 'POV: din bror henter dig nu'
@B_
def _maerkat():
    F = skrift(43, 'inter-600'); w = F.measureText(MAERKAT); S = skia.Surface(W, 110); c = S.getCanvas(); c.clear(0); c.drawRoundRect(skia.Rect.MakeXYWH(540 - w / 2 - 34, 8, w + 68, 88), 30, 30, P((14, 14, 14), .93)); c.drawString(MAERKAT, 540 - w / 2, 67, F, P((255, 255, 255))); return S.makeImageSnapshot()
@B_
def _vand():
    F = skrift(31, 'inter-900'); s = 'RAPFRADK'; w = F.measureText(s) + 7 * 4; S = skia.Surface(W, 60); c = S.getCanvas(); c.clear(0xFF000000); X = 540 - w / 2
    for q in s: c.drawString(q, X, 42, F, P((255, 255, 255))); X += F.measureText(q) + 4
    return S.toarray()[..., :1].astype(f32) / 255
def side(i, t, n):
    a, f = SC[i][:2]; K, x = f(t, n); r = x.pop('ryst', None); O_ = K.faerdig(t, n, **x); return ryst(O_, *r, 0, 1.012) if r and abs(r[0]) + abs(r[1]) > .4 else O_
def billede(n):
    t = (n % N) / 30 + 1e-4; i = max(j for j, q in enumerate(SC) if q[0] <= t); a, _, typ, d = SC[i]; O_ = side(i, t, n); k = (t - a + .017) / d if d else 1
    if k < 1: A_ = side(i - 1, t, n); O_ = scan(A_, O_, k) if typ == 'scan' else riv(A_, O_, k, seed=i) if typ == 'riv' else glid(A_, O_, k, 1 if typ == 'glid' else -1, i)
    if t < 4.: q = skia.Surface(W, 110); q.getCanvas().clear(0); q.getCanvas().drawImage(_maerkat(), 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=float(np.clip(min((4. - t) / .2, (t + .03) / .1), 0, 1)))); q = q.toarray(colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(f32) / 255; O_[1236:1346] = O_[1236:1346] * (1 - q[..., 3:]) + q[..., :3]
    v = _vand() * .30; O_[1410:1470] = O_[1410:1470] * (1 - v) + .52 * v; return ud8(O_)
if __name__ == '__main__':
    import subprocess
    if sys.argv[1] == 'stil':
        for q in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}{int(q):04d}.png', cv2.resize(billede(int(q)), (270, 480), interpolation=cv2.INTER_AREA))
    elif sys.argv[1] == 'del':
        a, z, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-threads', '2', f], stdin=subprocess.PIPE)
        for q in range(a, min(z, N)): p.stdin.write(billede(q).tobytes())
        p.stdin.close(); p.wait(); print('faerdig', a, z)

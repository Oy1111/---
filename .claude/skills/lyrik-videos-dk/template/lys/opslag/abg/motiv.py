"""motiverne til ABG: alt er trykt på en kopimaskine. Hver funktion giver et ark (rgb lineært + alfa) i Q gange skærmstørrelsen"""
import os, sys
HER = os.path.dirname(os.path.realpath(__file__)); ROD = os.path.abspath(os.environ.get('ABG_ROD', os.getcwd())); os.environ.setdefault('LYS_ROD', ROD); os.environ.setdefault('OPSLAG_GEM', ROD + '/gem')
sys.path.insert(0, os.path.join(HER, '..'))
from papir import *
import look, maerker, bil, seddel
from faelles import P as M_, tekst, rekt, sti, rund, bredde as tbred, til_np, fra_np, laeg as ilaeg
Q = 1.2; K0 = '#000000'; HV = '#ffffff'
q_ = lambda v: int(round(v * Q))
def rgba(f): I = cv2.imread(f, cv2.IMREAD_UNCHANGED); return cv2.cvtColor(I, cv2.COLOR_BGRA2RGBA if I.shape[2] == 4 else cv2.COLOR_BGR2RGBA).astype(f32) / 255
def foto(f, x0, y0, x1, y1, w, h, **k):
    """udsnit af et foto (dele af bredde og højde) som toner i w x h"""
    I = rgba(f); hh, ww = I.shape[:2]; I = I[int(y0 * hh):int(y1 * hh), int(x0 * ww):int(x1 * ww)]; I = cv2.resize(I, (w, h), interpolation=cv2.INTER_AREA if I.shape[1] > w else cv2.INTER_CUBIC); return look.kopi(I, **k)
def ind_i(w, h, m, x, y): o = np.zeros((h, w), f32); mh, mw = m.shape; x, y = int(x), int(y); a, b, c, d = max(0, y), min(h, y + mh), max(0, x), min(w, x + mw); o[a:b, c:d] = m[a - y:b - y, c - x:d - x]; return o
def tusch(T, f, farve=SORT, a=1.):
    """tegner ovenpå et færdigt ark med tusch: f(c) tegner i arkets egne punkter"""
    h, w = T.shape[:2]; S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); f(c); m = S_.toarray()[..., 3].astype(f32)[..., None] / 255 * a; O = np.array(T); O[..., :3] = O[..., :3] * (1 - m) + f32(farve) * m; return O
def klammer(c, w, L):
    """hæfteklammer: lyse streger med mørk kant"""
    for x, y, r in L: c.save(); c.translate(x, y); c.rotate(r); c.drawPath(rund(-15, -2.6, 30, 5.2, 2), M_(K0, .75)); c.restore()
def logo_ton(navn, b, ens=True, graense=.62):
    """logoet som toner. ens=False: de mørke dele af det rigtige logo bliver sorte og de lyse hvide"""
    S_ = skia.Surface(int(b), int(b * maerker.hoejde(navn)) + 2); c = S_.getCanvas(); c.clear(0); maerker.logo(c, navn, b / 2, b * maerker.hoejde(navn) / 2 + 1, b, farve=K0 if ens else None, skygge=None); a = til_np(S_)
    return a[..., 3] if ens else a[..., 3] * np.clip((graense - look.graa(a)) * 8 + .5, 0, 1)
def im_kopi(im, w, h=None, **k): a = til_np(im); h = h or int(w * a.shape[0] / a.shape[1]); return look.kopi(cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA).astype(f32), **k)
def cachet(navn):
    def d(f): return lambda: husk('m-' + navn, f)
    return d
F1 = ROD + '/udkl/foto-01.png'; GRIN = ROD + '/link/v1.jpg'; HAND = ROD + '/link/v2.jpg'; NAER = ROD + '/link/cover.jpg'
# ---------------------------------------------------------------- 1: opslaget med strimlerne
FW, FH = 800, 690                                   # opslagets krop på skærmen
SN, SW, SH = 17, 800 / 17, 188                      # 17 strimler
def _hoved(c, w): tekst(c, 'QUANDO RONDO', w / 2, 62 * Q, 'anton', 50 * Q, M_(K0), sp=.16); c.drawRect(rekt(40 * Q, 78 * Q, w - 80 * Q, 5 * Q), M_(K0)); tekst(c, 'ANYBODY CAN GET IT', w / 2, 178 * Q, 'anton', 101 * Q, M_(K0)); 
@cachet('opslag')
def opslag():
    w, h = q_(FW), q_(FH); m = foto(F1, .12, .015, .93, .545, w, int(w * .53 / .81), graense=.50, gain=5., lys=1.06); return ark_tex(w, h, lambda c: (_hoved(c, w), klammer(c, w, ((34, 24, -8), (w - 36, 26, 11)))), ind_i(w, h, m, 0, 192 * Q)[:h], seed=3)
def strimmel(i, s='ANYBODY CAN GET IT', farve=HVID):
    def f():
        w, h = q_(SW), q_(SH)
        def t(c): c.save(); c.translate(w / 2, h / 2); c.rotate(90); tekst(c, s, -6 * Q, 9 * Q, 'anton', 20 * Q, M_(K0)); c.restore(); tekst(c, str(i + 1), w / 2, h - 8 * Q, 'inter-600', 13 * Q, M_(K0))
        T = ark_tex(w, h, t, seed=40 + i, farve=farve); T[:, :2, :3] *= .55; return T
    return husk(f'm-strimmel-{i}-{len(s)}-{int(farve[2] * 100)}', f)
# ---------------------------------------------------------------- 2: guldtænderne
@cachet('grin')
def grin():
    w, h = q_(FW), q_(770); m = foto(GRIN, .195, .055, .755, .945, w, h, graense=.43, gain=4.5, lys=1.30); return ark_tex(w, h, lambda c: klammer(c, w, ((34, 24, -8), (w - 36, 26, 11))), m, seed=8)
# ---------------------------------------------------------------- 3: spørgsmålstegnet
@cachet('hvad')
def hvad(): w, h = q_(720), q_(800); return ark_tex(w, h, lambda c: (tekst(c, '?', w / 2, h * .885, 'anton', 700 * Q, M_(K0)), klammer(c, w, ((34, 24, 9), (w - 36, 26, -7)))), farve=GUL, seed=11)
# ---------------------------------------------------------------- 4: hop og gaden
@cachet('jumpman')
def jumpman(): w, h = q_(560), q_(640); m = logo_ton('jordan', w * .74); return ark_tex(w, h, lambda c: klammer(c, w, ((w / 2, 24, 4),)), ind_i(w, h, m, (w - m.shape[1]) / 2, (h - m.shape[0]) / 2 + 10), seed=13)
@cachet('gade')
def gade():
    w, h = q_(860), q_(800); I = rgba(ROD + '/hent/h/' + os.environ.get('ABG_GADE', 'hansaplatz') + '.jpg'); hh, ww = I.shape[:2]; X, Y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(-1, 1, h) * h / w); v = math.radians(47); f = 1 / math.tan(v); lon = np.arctan2(X, f) + math.radians(float(os.environ.get('ABG_LON', '20'))); lat = np.arctan2(-(Y - .20), np.hypot(X, f)); I = cv2.remap(I, ((lon / (2 * math.pi) + .5) % 1 * ww).astype(f32), ((.5 - lat / math.pi) * hh).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); return ark_tex(w, h, None, look.kopi(I, graense=.44, gain=4., lys=1.25), seed=17)
# ---------------------------------------------------------------- 5/11: Mercedes uden og med hjul
@functools.lru_cache(2)
def bilkrop():
    b = q_(760); im = bil.billede('papir', 'side', '#8d9298'); a = til_np(im); a = cv2.resize(a, (b, int(b * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_AREA); return look.kopi(a, graense=.47, gain=5., lys=1.)
@functools.lru_cache(2)
def bilhjul():
    """dæk, fælg med fem dobbelte eger og stjernen i midten; det hvide i fælgen dækker det sorte bag hjulet"""
    n = q_(760 * 76 / 506); S_ = skia.Surface(n * 2, n * 2); c = S_.getCanvas(); c.clear(0); c.translate(n, n); r = n * .985; c.drawCircle(0, 0, r * .86, M_(K0, streg=r * .27)); c.drawCircle(0, 0, r * .66, M_(K0, streg=r * .035))
    for i in range(5):
        for d in (-7, 7): c.save(); c.rotate(i * 72 + d); c.drawPath(sti((-r * .035, -r * .16), (-r * .055, -r * .72), (r * .055, -r * .72), (r * .035, -r * .16)), M_(K0)); c.restore()
    c.drawCircle(0, 0, r * .17, M_(K0)); a = S_.toarray()[..., 3].astype(f32) / 255; return cv2.resize(a, (n, n), interpolation=cv2.INTER_AREA)
def _hjul(o, m, x, y):
    h, w = m.shape; H_, W_ = o.shape; x, y = int(round(x)), int(round(y)); a, b, c, d = max(0, y), min(H_, y + h), max(0, x), min(W_, x + w)
    if b > a and d > c: Y, X = np.mgrid[0:h, 0:w]; D = np.clip(h * .49 - np.hypot(X - w / 2 + .5, Y - h / 2 + .5), 0, 1).astype(f32)[a - y:b - y, c - x:d - x]; o[a:b, c:d] = o[a:b, c:d] * (1 - D) + np.maximum(m[a - y:b - y, c - x:d - x], .06) * D
def _lap(o, m, x, y):
    h, w = m.shape; H_, W_ = o.shape; x, y = int(round(x)), int(round(y)); a, b, c, d = max(0, y), min(H_, y + h), max(0, x), min(W_, x + w)
    if b > a and d > c: o[a:b, c:d] = np.maximum(o[a:b, c:d], m[a - y:b - y, c - x:d - x])
@cachet('bilbund')
def bilbund(): return ark_tex(q_(960), q_(560), None, seed=21)
@cachet('bilbundgul')
def bilbundgul(): return ark_tex(q_(960), q_(560), None, seed=22, farve=GUL)
def bilark(x=0., hjul=0., streger=0., loft=0., rul=None, bund=None):
    """bilen på et ark, 960 x 560. x = hvor langt den er kørt, loft = klodser under, rul = (hvor langt hjulene er trillet)"""
    T = np.array(bund if bund is not None else bilbund()); h, w = T.shape[:2]; o = np.zeros((h, w), f32); k = bilkrop(); b = k.shape[1]; s = b / 506; x0 = (w - b) / 2 + x * Q; y1 = h * .80; ho = k.shape[0]; y0 = y1 - ho + 4 * s - loft * Q
    o[int(y1):int(y1) + 5] = 1; hj = bilhjul(); n = hj.shape[0]; R = cv2.warpAffine(hj, cv2.getRotationMatrix2D((n / 2, n / 2), hjul, 1), (n, n)); _lap(o, k, x0, y0)
    for i, hx in enumerate(bil.HX):
        cx = x0 + (hx + 6) * s
        if rul is None: _hjul(o, R, cx - n / 2, y1 - n)
        else:
            if loft: a, c_ = int(cx - 30 * Q), int(cx + 30 * Q); o[int(y1 - (loft + 15) * Q):int(y1), max(0, a):c_] = .72; [o.__setitem__((slice(int(y1 - (loft + 15) * Q * (j / 2)) - 3, int(y1 - (loft + 15) * Q * (j / 2)) + 2), slice(max(0, a), c_)), 1.) for j in (1, 2)]
            v = rul * (1 if i else -1); g = cv2.warpAffine(hj, cv2.getRotationMatrix2D((n / 2, n / 2), -v / (n / 2 / Q) * 57.3, 1), (n, n)); _hjul(o, g, cx - n / 2 + v * Q, y1 - n)
    if streger > 0:
        r = np.random.default_rng(int(hjul)); 
        for i in range(12): yy = int(r.uniform(.12, .74) * h); a = int(r.uniform(.5, 1.0) * w); b = a + int(streger * r.uniform(80, 260) * Q); o[yy:yy + 3, a:b] = np.maximum(o[yy:yy + 3, a:b], .9)
    T[..., :3] = T[..., :3] * (1 - o[..., None]) + f32(SORT) * o[..., None]; return T
# ---------------------------------------------------------------- 6: bagsædet og 45
def _bagrude(c, w, h, ude):
    ram = sti((w * .10, h * .72), (w * .20, h * .16, w * .24, h * .12, w * .32, h * .11), (w * .50, h * .095, w * .50, h * .095, w * .68, h * .11), (w * .76, h * .12, w * .80, h * .16, w * .90, h * .72), (w * .5, h * .78, w * .5, h * .78, w * .10, h * .72)); kar = sti((0, h), (0, h * .80), (w * .05, h * .70, w * .12, h * .16, w * .22, h * .06), (w * .5, h * .02, w * .5, h * .02, w * .78, h * .06), (w * .88, h * .16, w * .95, h * .70, w, h * .80), (w, h))
    c.drawPath(kar, M_(K0)); c.drawPath(ram, M_(HV, bm=skia.BlendMode.kClear)); c.save(); c.clipPath(ram, doAntiAlias=True)
    for x in (.27, .73): c.drawPath(rund(w * (x - .085), h * .40, w * .17, h * .20, 30), M_(K0, .55)); c.drawRect(rekt(w * x - 26, h * .55, 14, h * .1), M_(K0, .55)); c.drawRect(rekt(w * x + 12, h * .55, 14, h * .1), M_(K0, .55))
    c.drawPath(sti((w * .05, h * .61), (w * .5, h * .57, w * .5, h * .57, w * .95, h * .61), (w * .95, h), (w * .05, h)), M_(K0))
    c.drawPath(sti((w * .30, h * .72), (w * .31, h * .60, w * .36, h * .55, w * .405, h * .525), (w * .385, h * .47, w * .375, h * .40, w * .385, h * .34), (w * .40, h * .24, w * .45, h * .19, w * .50, h * .185), (w * .55, h * .19, w * .60, h * .24, w * .615, h * .34), (w * .625, h * .40, w * .615, h * .47, w * .595, h * .525), (w * .64, h * .55, w * .69, h * .60, w * .70, h * .72)), M_(K0)); c.restore()
    tekst(c, 'LEEKY', w / 2, h * .945, 'anton', 104 * Q, M_(HV, bm=skia.BlendMode.kClear), sp=.12)
@cachet('bagsaede')
def bagsaede(): w, h = q_(860), q_(740); return ark_tex(w, h, lambda c: _bagrude(c, w, h, 0), seed=24)
@cachet('bagsaedelys')
def bagsaedelys():
    w, h = q_(860), q_(740); m = np.zeros((h, w), f32); m[int(h * .1):int(h * .74)] = 1; return ark_tex(w, h, lambda c: _bagrude(c, w, h, 1), seed=24, ekstra=((m, GUL),))
def tal(s, farve, w=440, h=700, st=660, seed=30, under=None): return husk(f'm-tal-{s}-{w}-{int(farve[2] * 100)}', lambda: ark_tex(q_(w), q_(h), lambda c: (tekst(c, s, q_(w) / 2, q_(h) * .5 + st * Q * .43, 'anton', min(st, st * (w - 50) / max(1, tbred(s, 'anton', st))) * Q, M_(K0)), klammer(c, 0, ((q_(w) / 2, 22, 5),)), under and tekst(c, under, q_(w) / 2, q_(h) - 22 * Q, 'inter-600', 26 * Q, M_(K0))), farve=farve, seed=seed))
# ---------------------------------------------------------------- 7: uret
@cachet('ur')
def ur():
    w, h = q_(720), q_(800); a = rgba(os.path.join(os.path.dirname(maerker.__file__), 'maerker', 'foto', 'rolex.webp')); hh = int(h * .98); ww = int(hh * a.shape[1] / a.shape[0]); m = look.kopi(cv2.resize(a, (ww, hh), interpolation=cv2.INTER_AREA), graense=.46, gain=5.); return ark_tex(w, h, lambda c: klammer(c, w, ((34, 24, 9), (w - 36, 26, -7))), ind_i(w, h, m, (w - ww) / 2, (h - hh) / 2), seed=33)
def stempel(c, s, x, y, st, rot, a=1.):
    b = tbred(s, 'anton', st) + st * .5; c.save(); c.translate(x, y); c.rotate(rot); c.drawPath(rund(-b / 2, -st * .66, b, st * 1.32, 12), M_(K0, a, streg=st * .085)); tekst(c, s, 0, st * .44, 'anton', st, M_(K0, a)); c.restore()
# ---------------------------------------------------------------- 8: kasketten (New Era)
def _kasket(c, w, h):
    g = lambda y0, y1, a, b: M_(K0)
    kr = sti((w * .17, h * .60), (w * .15, h * .30, w * .30, h * .115, w * .53, h * .11), (w * .76, h * .115, w * .87, h * .32, w * .855, h * .60), (w * .60, h * .67, w * .38, h * .67, w * .17, h * .60))
    c.drawPath(kr, M_('#23252a')); c.save(); c.clipPath(kr, doAntiAlias=True)
    c.drawPath(sti((w * .20, h * .5), (w * .18, h * .28, w * .33, h * .14, w * .46, h * .13), (w * .36, h * .2, w * .30, h * .34, w * .31, h * .6)), M_('#6c7078', slor=26)); c.drawPath(sti((w * .70, h * .16), (w * .82, h * .26, w * .84, h * .44, w * .83, h * .60), (w * .78, h * .62), (w * .79, h * .44, w * .76, h * .28, w * .66, h * .16)), M_('#565a62', slor=18))
    for p in (((w * .53, h * .11), (w * .34, h * .18, w * .30, h * .40, w * .315, h * .64)), ((w * .53, h * .11), (w * .72, h * .18, w * .76, h * .40, w * .74, h * .64)), ((w * .53, h * .11), (w * .53, h * .30, w * .53, h * .50, w * .53, h * .66))):
        q = skia.Path(); q.moveTo(*p[0]); q.cubicTo(*p[1]); c.drawPath(q, M_('#050506', streg=5)); c.drawPath(q, M_('#8a8e96', .5, streg=1.6))
    for x, y in ((.40, .27), (.655, .27)): c.drawCircle(w * x, h * y, 9, M_('#000000')); c.drawCircle(w * x, h * y, 11, M_('#9a9ea6', .8, streg=2.5))
    c.restore(); c.drawPath(rund(w * .505, h * .095, w * .05, h * .026, 9), M_('#33363c'))
    sk = sti((w * .165, h * .585), (w * .36, h * .665, w * .62, h * .665, w * .86, h * .585), (w * .97, h * .66, w * 1.0, h * .76, w * .95, h * .80), (w * .72, h * .715, w * .34, h * .715, w * .08, h * .81), (w * .03, h * .76, w * .06, h * .65, w * .165, h * .585)); c.drawPath(sk, M_('#17181c')); c.save(); c.clipPath(sk, doAntiAlias=True)
    for i in range(6): q = skia.Path(); q.moveTo(w * .05, h * (.655 + i * .026)); q.cubicTo(w * .33, h * (.70 + i * .012), w * .70, h * (.70 + i * .012), w * .98, h * (.65 + i * .026)); c.drawPath(q, M_('#70747c', .75, streg=2.2))
    c.restore()
@cachet('kasket')
def kasket():
    w, h = q_(820), q_(760); S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); _kasket(c, w, h); a = til_np(S_); m = look.kopi(a, graense=.45, gain=5., korn=.10); pass; T = ark_tex(w, h, lambda c: klammer(c, w, ((34, 24, 9), (w - 36, 26, -7))), m, seed=35)
    T = tusch(T, lambda c: tekst(c, 'ABG', w * .53, h * .50, 'anton', 150 * Q, M_(HV)), HVID); x, y = int(w * .70), int(h * .70); r = np.zeros((h, w), f32); cv2.circle(r, (int(w * .30), int(h * .735)), int(46 * Q), 1, -1, cv2.LINE_AA); T[..., :3] = T[..., :3] * (1 - r[..., None]) + f32(GUL) * r[..., None]; return tusch(T, lambda c: (tekst(c, 'NEW ERA', w * .30, h * .728, 'inter-900', 17 * Q, M_(K0)), tekst(c, '59FIFTY', w * .30, h * .757, 'inter-900', 15 * Q, M_(K0))))
def huller(T, L, r=17., seed=1):
    """små runde, flossede huller gennem papiret: L = [(x, y)] i arkets punkter"""
    O = np.array(T); h, w = O.shape[:2]
    for i, (x, y) in enumerate(L):
        g = np.random.default_rng(seed + i); R = r * Q * g.uniform(.92, 1.1); n = int(R * 2.6); x0, y0, x1, y1 = max(0, int(x - n)), max(0, int(y - n)), min(w, int(x + n)), min(h, int(y + n)); Y, X = np.mgrid[y0:y1, x0:x1]; a = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y) / (R * (1 + .10 * np.sin(a * 5 + g.uniform(0, 6)) + .07 * np.sin(a * 11 + g.uniform(0, 6)))); k = np.clip((d - 1) * 9, 0, 1); kant = np.exp(-((d - 1.16) / .16) ** 2); O[y0:y1, x0:x1, 3] *= k; O[y0:y1, x0:x1, :3] = O[y0:y1, x0:x1, :3] * (1 - kant[..., None]) + f32(HVID) * 1.05 * kant[..., None]
    return O
# ---------------------------------------------------------------- 12: LOST
@cachet('lost')
def lost():
    w, h = q_(760), q_(820)
    def t(c):
        tekst(c, 'LOST', w / 2, 205 * Q, 'anton', 215 * Q, M_(K0), sp=.05); c.save(); c.translate(w * .06, 232 * Q); s = 400 * Q; c.drawPath(sti((-s * .06, s), (-s * .04, s * .84, s * .10, s * .80, s * .28, s * .76), (s * .35, s * .74, s * .36, s * .70, s * .35, s * .62), (s * .24, s * .55, s * .20, s * .42, s * .22, s * .28), (s * .26, s * .06, s * .42, s * .02, s * .54, s * .03), (s * .68, s * .05, s * .755, s * .14, s * .765, s * .245), (s * .90, s * .255, s * 1.00, s * .285, s * 1.03, s * .315), (s * .96, s * .33, s * .86, s * .325, s * .765, s * .32), (s * .775, s * .36, s * .78, s * .38, s * .782, s * .40), (s * .80, s * .43, s * .815, s * .455, s * .81, s * .47), (s * .795, s * .48, s * .785, s * .485, s * .782, s * .50), (s * .785, s * .53, s * .77, s * .55, s * .772, s * .57), (s * .77, s * .635, s * .74, s * .665, s * .69, s * .67), (s * .63, s * .675, s * .60, s * .67, s * .575, s * .67), (s * .57, s * .74, s * .60, s * .77, s * .70, s * .79), (s * .90, s * .83, s * 1.02, s * .88, s * 1.04, s)), M_(K0)); c.restore()
        tekst(c, 'STREET CRED', w / 2, 728 * Q, 'anton', 92 * Q, M_(K0), sp=.03); tekst(c, 'LAST SEEN: INSTAGRAM  ·  REWARD: $0', w / 2, 785 * Q, 'inter-600', 32 * Q, M_(K0)); klammer(c, w, ((34, 24, 9), (w - 36, 26, -7)))
    return ark_tex(w, h, t, seed=41)
@cachet('naese')
def naese(): return ark_tex(q_(620), q_(44), None, seed=43, farve=GUL)
# ---------------------------------------------------------------- 13: Glock 21
def _glock(c, w):
    """en Glock 21 set fra siden (løbet mod venstre), tegnet i 1000 punkter i bredden"""
    c.save(); c.scale(w / 1000, w / 1000); D, G, L = '#26282d', '#17191c', '#777c85'
    c.drawPath(sti((60, 78), (72, 70), (905, 70), (918, 82), (918, 196), (905, 206), (60, 206)), M_(D)); c.drawRect(rekt(60, 84, 850, 9), M_(L, .8)); c.drawRect(rekt(60, 176, 858, 5), M_('#050506'))
    for i in range(8): c.drawRect(rekt(772 + i * 16, 98, 7, 76), M_('#050506')); c.drawRect(rekt(779 + i * 16, 98, 3, 76), M_(L, .7))
    c.drawPath(sti((420, 74), (585, 74), (585, 124), (430, 124)), M_('#8b9099')); c.drawPath(sti((420, 74), (585, 74), (585, 124), (430, 124)), M_('#050506', streg=4)); c.drawRect(rekt(84, 56, 26, 16), M_(G)); c.drawRect(rekt(862, 52, 40, 20), M_(G)); c.drawCircle(64, 118, 0, M_(G))
    c.drawPath(sti((82, 206), (912, 206), (936, 214, 948, 226, 944, 240), (930, 246, 905, 250, 886, 262), (876, 300, 884, 352, 902, 410), (930, 494, 948, 560, 952, 606), (948, 622), (700, 636), (688, 622), (672, 540, 662, 470, 650, 404), (640, 372, 622, 352, 600, 350), (560, 356, 470, 362, 430, 356), (404, 350, 398, 330, 398, 300), (398, 282), (90, 276), (82, 268)), M_(G)); c.drawPath(sti((440, 290), (590, 290), (604, 306, 604, 326, 594, 334), (560, 338, 480, 342, 446, 336), (430, 330, 430, 300, 440, 290)), M_(K0, bm=skia.BlendMode.kClear)); c.drawPath(sti((520, 284), (548, 284), (546, 306, 540, 324, 524, 336), (512, 330), (520, 316, 522, 300, 520, 284)), M_(G))
    for j in range(11):
        for i in range(8): c.drawCircle(724 + i * 21 + j * 7.4, 392 + j * 19, 4.6, M_(L, .75))
    c.drawRect(rekt(100, 224, 270, 6), M_(L, .55)); c.drawRect(rekt(100, 246, 270, 5), M_('#000000')); c.drawPath(rund(612, 214, 96, 15, 6), M_(L, .6)); tekst(c, '21', 688, 160, 'anton', 58, M_('#aeb3bb')); tekst(c, '.45 AUTO', 320, 152, 'inter-600', 32, M_('#aeb3bb')); c.restore()
@cachet('glock')
def glock():
    w, h = q_(900), q_(800); S_ = skia.Surface(int(w * .90), int(w * .60)); c = S_.getCanvas(); c.clear(0); _glock(c, w * .90); m = look.kopi(til_np(S_), graense=.42, gain=6., korn=.10, lys=.9); o = ind_i(w, h, m, w * .05, h * .20); l = logo_ton('glock', 118 * Q); o = np.maximum(o, ind_i(w, h, l, 44 * Q, h - l.shape[0] - 40 * Q)); return ark_tex(w, h, lambda c: (tekst(c, 'GLOCK 21', w * .20, 118 * Q, 'anton', 92 * Q, M_(K0)) if False else None, klammer(c, w, ((34, 24, 9), (w - 36, 26, -7)))), o, seed=45)
# 17 huller, der tegner tallet 17
HUL17 = [(.20, .30), (.28, .20), (.28, .32), (.28, .44), (.28, .56), (.28, .68), (.28, .80), (.48, .20), (.57, .20), (.66, .20), (.75, .20), (.72, .30), (.68, .40), (.64, .50), (.605, .60), (.57, .70), (.54, .80)]
# ---------------------------------------------------------------- 15: blokken og eksamen
@cachet('kort')
def kort():
    w, h = q_(820), q_(760); r = np.random.default_rng(5); S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); c.save(); c.translate(w / 2, h / 2); c.rotate(-14); c.translate(-w * .75, -h * .75); X = np.cumsum([0] + [150 + 24 * r.random() for _ in range(11)]); Y = np.cumsum([0] + [118 + 22 * r.random() for _ in range(12)])
    for i in range(11):
        for j in range(12):
            if (i, j) in ((5, 6), (6, 6)): pass
            n = int(r.integers(2, 5)); bw = (X[i + 1] - X[i] - 26) / n
            for k in range(n):
                for l in (0, 1): c.drawRect(rekt(X[i] + 13 + k * bw + 5, Y[j] + 13 + l * (Y[j + 1] - Y[j] - 26) / 2 + 4, bw - 10, (Y[j + 1] - Y[j] - 26) / 2 - 8 - 10 * r.random()), M_(K0, .32 if (i * 7 + j * 3) % 5 else .5))
    c.drawRect(rekt(X[4] - 20, -400, 40, 4000), M_(K0, bm=skia.BlendMode.kClear)); c.drawRect(rekt(X[4] - 22, -400, 5, 4000), M_(K0, .8)); c.drawRect(rekt(X[4] + 18, -400, 5, 4000), M_(K0, .8)); c.restore(); m = S_.toarray()[..., 3].astype(f32) / 255; T = ark_tex(w, h, lambda c: klammer(c, w, ((34, 24, 9), (w - 36, 26, -7))), m, seed=47); l = logo_ton('google-maps', 90 * Q) if False else None
    return tusch(tusch(T, lambda c: c.drawPath(rund(30 * Q, 30 * Q, 330 * Q, 84 * Q, 14), M_(HV)), HVID), lambda c: (c.drawPath(rund(30 * Q, 30 * Q, 330 * Q, 84 * Q, 14), M_(K0, streg=4)), tekst(c, 'Savannah, GA', 195 * Q, 86 * Q, 'inter-600', 42 * Q, M_(K0))))
def naal(): return til_np(maerker.logobillede('google-maps', None, None, 420))
@cachet('eksamen')
def eksamen():
    w, h = q_(820), q_(780); hh = int(h - 92 * Q); m = foto(HAND, .235, .045, .235 + .91 * 720 * w / hh / 1280, .955, w, hh, graense=.33, gain=4.5, lys=2.0); o = ind_i(w, h, m, 0, 0)
    return ark_tex(w, h, lambda c: (c.drawRect(rekt(0, h - 92 * Q, w, 92 * Q), M_(K0)), tekst(c, 'CLASS OF ABG', w / 2, h - 22 * Q, 'anton', 72 * Q, M_(HV, bm=skia.BlendMode.kClear), sp=.10), klammer(c, w, ((34, 24, 9), (w - 36, 26, -7)))), o, seed=51)
# ---------------------------------------------------------------- 17: kopi af en kopi
@cachet('blegtoner')
def blegtoner(): w, h = q_(800), q_(790); m = foto(F1, .10, .005, .95, .845, w, int(w * .84 / .85), graense=.52, gain=5., lys=1.02); return ind_i(w, h, m, 0, 0)
def stjerne(x, y, r, k=.46): return sti(*[(x + math.cos(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * k), y + math.sin(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * k)) for i in range(10)])
# ---------------------------------------------------------------- 18: sedlen fra mor
@cachet('mor')
def mor():
    w, h = q_(760), q_(700); m = np.zeros((h, w), f32); r = np.zeros((h, w), f32)
    for y in range(int(96 * Q), h, int(70 * Q)): m[y:y + 2] = 1
    r[:, int(88 * Q):int(88 * Q) + 3] = 1; return ark_tex(w, h, None, seed=55, farve=(.80, .765, .64), ekstra=((m * .55, (.25, .38, .62)), (r * .6, (.62, .12, .14))), slid=.1)
# ---------------------------------------------------------------- 19: Instagram
IW, IH = 820, 560
@cachet('insta')
def insta():
    w, h = q_(IW), q_(IH); g = logo_ton('instagram', 74 * Q, False, .75); m = foto(F1, .40, .02, .80, .42, int(96 * Q), int(96 * Q), graense=.5, gain=5.); r = np.zeros_like(m); cv2.circle(r, (m.shape[1] // 2, m.shape[0] // 2), int(46 * Q), 1, -1, cv2.LINE_AA); o = ind_i(w, h, m * r, 34 * Q, 26 * Q); o = np.maximum(o, ind_i(w, h, g, w - 112 * Q, 36 * Q))
    def t(c): c.drawCircle(82 * Q, 74 * Q, 50 * Q, M_(K0, streg=5)); tekst(c, 'quandorondo', 152 * Q, 88 * Q, 'inter-600', 42 * Q, M_(K0), just='v'); c.drawRect(rekt(0, 146 * Q, w, 4), M_(K0)); c.drawRect(rekt(0, 146 * Q, w, h), M_(K0)); tekst(c, 'ABG', w / 2, 492 * Q, 'anton', 395 * Q, M_(HV, bm=skia.BlendMode.kClear), sp=.03)
    return ark_tex(w, h, t, o, seed=57)
STR3 = [('LIKE', 'hjerte'), ('FOLLOW', 'plus'), ('COMMENT', 'boble')]
def hjerte(x, y, s): return sti((x, y + s * .92), (x - s * 1.5, y - s * .1, x - s * .95, y - s * 1.12, x, y - s * .38), (x + s * .95, y - s * 1.12, x + s * 1.5, y - s * .1, x, y + s * .92))
def ikon(c, n, x, y, s, fyld=0.):
    if n == 'hjerte':
        p = hjerte(x, y, s)
        if fyld > 0: c.save(); c.clipRect(rekt(x - 2 * s, y + s - 2.2 * s * fyld, 4 * s, 4 * s)); c.drawPath(p, M_(K0)); c.restore()
        c.drawPath(p, M_(K0, streg=s * .20))
    elif n == 'plus': c.drawCircle(x, y, s * .92, M_(K0, streg=s * .20)); c.drawPath(rund(x - s * .5, y - s * .1, s, s * .2, 2), M_(K0)); c.drawPath(rund(x - s * .1, y - s * .5, s * .2, s, 2), M_(K0))
    else: p = skia.Path(); p.addPath(rund(x - s, y - s * .86, 2 * s, s * 1.45, s * .5)); q = sti((x - s * .5, y + s * .42), (x - s * .62, y + s * 1.02), (x + s * .1, y + s * .52)); p = skia.Op(p, q, skia.PathOp.kUnion_PathOp); c.drawPath(p, M_(K0, streg=s * .20)); [c.drawCircle(x + d * s * .45, y - s * .14, s * .11, M_(K0)) for d in (-1, 0, 1)]
S3W, S3H = IW / 3, 300
def strimmel3(i, fyld=0.):
    n = int(round(fyld * 12)); s, k = STR3[i]
    def f():
        w, h = q_(S3W), q_(S3H); T = ark_tex(w, h, lambda c: (ikon(c, k, w / 2, 104 * Q, 58 * Q, n / 12), tekst(c, s, w / 2, 252 * Q, 'anton', (76 if i < 2 else 62) * Q, M_(K0))), farve=GUL if i == 0 else HVID if i == 1 else GUL, seed=60 + i); T[:, :3, :3] *= .5; return T
    return husk(f'm-s3-{i}-{n}', f)
if __name__ == '__main__':
    L = [opslag, grin, hvad, jumpman, gade, bilark, bagsaede, bagsaedelys, lambda: tal('4', GUL), ur, kasket, lambda: huller(kasket(), [(500, 420)]), lost, glock, lambda: huller(glock(), [(x * q_(900), y * q_(800)) for x, y in HUL17]), kort, eksamen, lambda: ark_tex(q_(800), q_(790), None, np.array(blegtoner())), mor, insta, lambda: strimmel3(0, .5), lambda: strimmel3(1), lambda: strimmel3(2), lambda: strimmel(4)]
    import traceback; R = []
    for f in L:
        try: T = np.array(f()); I = srgb(T[..., :3]) * T[..., 3:] + np.array((.2, .3, .4)) * (1 - T[..., 3:])
        except Exception: traceback.print_exc(); I = np.zeros((300, 300, 3))
        k = min(330 / I.shape[1], 330 / I.shape[0]); I = cv2.resize(I.astype(f32), None, fx=k, fy=k, interpolation=cv2.INTER_AREA); O = np.full((334, 334, 3), .25, f32); O[:I.shape[0], :I.shape[1]] = I; R.append(O)
    while len(R) % 6: R.append(np.zeros_like(R[0]))
    gem(np.vstack([np.hstack(R[i:i + 6]) for i in range(0, len(R), 6)]), ROD + '/motiver.png'); print('ok')

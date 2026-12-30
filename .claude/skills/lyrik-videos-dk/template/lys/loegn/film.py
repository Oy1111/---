"""LØGNEDETEKTOREN (D1MA – I Know). Papiret kører, pennene skriver, og maskinen siger SANDT eller LØGN.
    python3 film.py stil MAPPE/ n1 n2 …     små prøvebilleder      python3 film.py stor ud.png n      python3 film.py del a b ud.mp4"""
import subprocess
from motor import *
from ting import *
ORD = json.load(open(os.path.join(ROD, 'ord.json'))); ENV = np.load(os.path.join(ROD, 'env.npy'))
def o(l, i): return ORD[str(l)][i][1]
SLAG = lambda k: k * P
# ---------------------------------------------------------------- siderne: a = papiret ligger stille, d = hvor længe rykket varer, v = hvor hurtigt det kryber bagefter, L = længden på papiret
SID = []
def side(a, d=.30, v=26., L=1200, **k):
    def g(f): SID.append(dict(a=a, d=d, v=v, L=L, f=f, navn=f.__name__, **k)); return f
    return g
def raek(c, t, y, st, ords, x=540, farve=BLAEK, font='anton', luft=.24, bleg=.21, just=0, strak=1.):
    """én linje: ordene ligger blegt på papiret og får blæk på ordet. ords = [(ord, tid[, farve])]. just: 0 midt, -1 venstre"""
    b = bred(ords, st, font, luft); st = st * min(1., 806 / b); F = fnt(font, st); B = [F.measureText(w[0]) for w in ords]; mel = st * luft; b = sum(B) + mel * (len(B) - 1); q = x - b / 2 if just == 0 else x
    for w, bw in zip(ords, B):
        f = w[2] if len(w) > 2 and w[2] else farve; k = d_(t, w[1] - .05, w[1] + .055); c.save(); c.translate(q, y)
        if k < 1: c.drawString(w[0], 0, 0, F, pnt(f, bleg))
        if k > 0:
            s = 1 + .09 * math.exp(-13 * max(0, t - w[1] - .02)) * (k > .5); c.translate(bw / 2, -st * .42); c.scale(s, s); c.translate(-bw / 2, st * .42)
            if k < 1: c.clipRect(skia.Rect(-st * .2, -st * 1.4, -st * .05 + (bw + st * .1) * k, st * .5))
            c.drawString(w[0], 0, 0, F, pnt(f, .97))
        c.restore(); q += bw + mel
    return b
def bred(ords, st, font='anton', luft=.24): F = fnt(font, st); return sum(F.measureText(w[0]) for w in ords) + st * luft * (len(ords) - 1)
def spm(c, n, s, y=120): c.drawString('SPØRGSMÅL %d:  %s' % (n, s), 150, y, fnt('skriv', 33), pnt(BLAEK, .86))
def W_(l, i, s, f=None): return (s, o(l, i), f)
def land(t, t0, v=.17): return ud(d_(t, t0 - v, t0))
class Ting:
    """samler de ting, der ligger oven på papiret, med deres skygge"""
    def __init__(s, M): s.F = flade(); s.S = flade(); s.c = s.F.getCanvas(); s.k = s.S.getCanvas(); s.c.clear(0); s.k.clear(0); s.c.concat(_sm(M)); s.k.concat(_sm(M)); s.M = M; s.brugt = False; s.y0 = 0.
    def til(s, y0): s.y0 = y0
    def laeg(s, im, x, y, w, rot=0., z=6., a=1., sx=1., sy=1., m44=None):
        """im midt i (x, y) på siden, w px bred, z = højde over papiret (skyggen)"""
        if a <= 0: return
        s.brugt = True; h = w * im.height() / im.width(); y += s.y0; R_ = skia.Rect(-w / 2, -h / 2, w / 2, h / 2)
        for blur, dx, al in ((2.5 + z * .16, .16, .62), (6 + z * .55, .62, .50)):
            c = s.k; c.save(); c.translate(x + dx * z + 2, y + dx * z * .9 + 2); c.rotate(rot); c.scale(sx, sy); c.drawImageRect(im, R_, LIN, skia.Paint(AntiAlias=True, Alphaf=a * al, ColorFilter=skia.ColorFilters.Blend(0xFF000000, skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(blur, blur))); c.restore()
        c = s.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(sx, sy); c.drawImageRect(im, R_, KUB if im.width() < w * 2 else LIN, skia.Paint(AntiAlias=True, Alphaf=a)); c.restore()
import motor; _sm = motor._sm
def stempel(c, s, x, y, st, rot, t, t0, f=ROED, ramme=True):
    """et gummistempel i rødt"""
    k = d_(t, t0 - .06, t0)
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); q = 1 + .5 * (1 - k); c.scale(q, q); F = fnt('anton', st); b = F.measureText(s); c.saveLayer(None, skia.Paint(Alphaf=.96 * k)); c.drawString(s, -b / 2, st * .36, F, pnt(f))
    if ramme: c.drawRoundRect(skia.Rect(-b / 2 - st * .24, -st * .62, b / 2 + st * .24, st * .60), st * .10, st * .10, pnt(f, 1, style=skia.Paint.kStroke_Style, strokeWidth=st * .085))
    p = skia.Paint(BlendMode=skia.BlendMode.kDstOut, Shader=_slid()); c.drawRect(skia.Rect(-b, -st, b, st), p); c.restore(); c.restore()
@functools.lru_cache(None)
def _slid():
    q = cv2.GaussianBlur(np.random.default_rng(8).standard_normal((512, 512)).astype(f32), (0, 0), 1.6, borderType=cv2.BORDER_REFLECT_101); q /= q.std(); r = cv2.GaussianBlur(np.random.default_rng(9).standard_normal((512, 512)).astype(f32), (0, 0), 26); r /= r.std(); a = np.clip((q + r * .35 - 1.3) * 1.1, 0, .8); im = np.zeros((512, 512, 4), np.uint8); im[..., 3] = a * 255; return til_skia(im).makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, LIN)
# ----- 0: heltesiden (går hen over loopet: tiden er DUR + t i starten)
@side(-.92, .30, 20.)
def helt(c, t, T):
    c.drawImageRect(spor('kenti'), skia.Rect(60, 646, 1036, 1259), LIN); k = lambda i: o(6, i) - (DUR if o(6, i) > 30 else 0)
    raek(c, t, 205, 92, [('AT', k(0)), ('DU', k(1)), ('F*CKER', k(2)), ('MED', k(3)), ('EN', k(4))]); raek(c, t, 398, 196, [('SMOOTH', k(5))]); raek(c, t, 590, 196, [('OPERATOR', k(6), ROED)])
@side(1.90, 0.20, 250., 2400)
def well(c, t, T):
    raek(c, t, 640, 92, [W_(7, 0, 'HUN'), W_(7, 1, 'SIGER:')]); raek(c, t, 850, 205, [W_(7, 2, '"OH,', ROED), W_(7, 3, 'WELL"', ROED)])
@side(3.21, 0.21, 24.)
def kysset(c, t, T):
    spm(c, 1, 'Har du kysset min kæreste?'); raek(c, t, 236, 104, [W_(8, 0, 'I'), W_(8, 1, 'CAN'), W_(8, 2, 'ONLY')]); raek(c, t, 432, 190, [W_(8, 3, 'KISS', ROED), W_(8, 4, 'YOU,')]); raek(c, t, 562, 104, [W_(8, 5, 'IF'), W_(8, 6, 'YOU'), W_(8, 7, "DON'T"), W_(8, 8, 'TELL')])
    k = d_(t, o(8, 3) - .02, o(8, 3) + .05)
    if k > 0: c.save(); c.translate(735, 860); c.rotate(38); s = 1 + .06 * (1 - k); c.scale(s, s); c.drawImageRect(kys(), skia.Rect(-250, -225, 250, 225), LIN, skia.Paint(Alphaf=k)); c.restore()
    T.laeg(foto_tys(), 330 - 500 * (1 - land(t, o(8, 7), .24)), 890, 440, -6 - 9 * (1 - land(t, o(8, 7), .24)), 9)
@side(5.30, 0.22, 22.)
def lavt(c, t, T):
    k = blod(d_(t, o(9, 1) - .04, o(9, 1) + .16)); c.save(); c.translate(0, 300); c.scale(1, 1 - .55 * k); raek(c, t, 0, 215, [W_(9, 0, 'LAY'), W_(9, 1, 'LOW,', ROED)]); c.restore()
    raek(c, t, 420, 96, [W_(9, 2, 'MEET'), W_(9, 3, 'ME'), W_(9, 4, 'AT'), W_(9, 5, 'THE')]); raek(c, t, 585, 176, [W_(9, 6, 'HOTEL')]); q = land(t, o(9, 6), .26); s = t - o(9, 6); T.laeg(doerhaenger(), 700, 905 - 40, 262, 9 * math.exp(-2.2 * max(s, 0)) * math.cos(9 * s) + 5, 14, d_(t, o(9, 6) - .26, o(9, 6) - .1), 1 + .5 * (1 - q), 1 + .5 * (1 - q))
@side(6.98, 0.22, 24.)
def inn(c, t, T):
    spm(c, 2, 'Hvor var du i lørdags?'); raek(c, t, 240, 104, [W_(10, 0, 'ENDER'), W_(10, 1, "IND'"), W_(10, 2, 'I')]); raek(c, t, 440, 192, [W_(10, 3, 'HOLIDAY')]); raek(c, t, 618, 172, [W_(10, 4, 'INN')]); k = land(t, o(10, 3), .30); q = ud(d_(t, o(10, 4) - .1, o(10, 4) + .35)); T.laeg(noeglekort(), 560 + 900 * (1 - k) - 20 * q, 905, 640, -7 + 22 * (1 - k) + 3 * q, 12 + 20 * (1 - k))
@side(9.66, 0.26, 20.)
def vaagen(c, t, T):
    raek(c, t, 206, 104, [W_(11, 0, 'SIGER,'), W_(11, 1, 'HUN'), W_(11, 2, 'HOLDER'), W_(11, 3, 'SIG')]); raek(c, t, 480, 200, [W_(11, 4, 'VÅGEN', ROED)]); raek(c, t, 598, 100, [W_(11, 5, 'FOR'), W_(11, 6, 'MIG')])
    aa = .02 + .98 * ud(d_(t, o(11, 4) - .06, o(11, 4) + .30)); bl = t - 11.86; aa *= 1 - .92 * math.exp(-((bl) / .055) ** 2); cy = 957.
    q = skia.Path(); h = 244 * aa; q.moveTo(110, cy); q.cubicTo(270, cy - h * 1.32, 760, cy - h * 1.32, 980, cy - 6); q.cubicTo(790, cy + h * 1.2, 300, cy + h * 1.2, 110, cy); q.close(); c.save(); c.clipPath(q, True); c.drawImageRect(spor('oeje'), skia.Rect(90, 652, 990, 1273), LIN); c.restore(); c.drawPath(q, pnt(BLAEK, .95, style=skia.Paint.kStroke_Style, strokeWidth=7, strokeJoin=skia.Paint.kRound_Join))
    for i in range(13): u = i / 12; x = 170 + 740 * u; b = 4 * u * (1 - u); y = cy - h * .97 * b - 4; v = -1.05 + 1.0 * (u - .1) * 1.0; l = 46 + 30 * b; ax = math.sin(-1.0 + 2.0 * u) * l; ay = -math.cos(-1.0 + 2.0 * u) * l * (aa * 1.5 - .5); c.drawLine(x, y, x + ax, y + ay, pnt(BLAEK, .95, strokeWidth=6, strokeCap=skia.Paint.kRound_Cap))
@side(12.15, 0.24, 0.)
def ventet(c, t, T):
    raek(c, t, 580, 84, [W_(12, 0, 'HAR'), W_(12, 1, 'VENTET'), W_(12, 2, 'PÅ,')]); raek(c, t, 720, 124, [W_(12, 3, 'JEG'), W_(12, 4, "SVARED'", ROED)])
    for i, (x, f) in enumerate(((400, BLAEK), (540, ROED), (680, GRAA))):
        r = 4 + 40 * d_(t, 12.45 + .12 * i, 14.1) ** .55 if t > 12.40 else 0
        if r > 0: T.fri.append((x, r, f, i))
def blaekplet(c, x, y, r, f, s):
    q = skia.Path(); n = 60; R_ = np.random.default_rng(s); a = R_.random(5) * 6.28
    for i in range(n): v = 2 * math.pi * i / n; k = r * (1 + .05 * math.sin(3 * v + a[0]) + .04 * math.sin(7 * v + a[1]) + .025 * math.sin(17 * v + a[2]) + .02 * math.sin(29 * v + a[3])); (q.moveTo if i == 0 else q.lineTo)(x + k * math.cos(v), y + k * math.sin(v))
    q.close(); c.drawPath(q, pnt(f, .22, maskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))); c.drawPath(q, pnt(f, .95))
@side(14.22, 0.24, 415., 2400)
def herfra(c, t, T):
    raek(c, t, 640, 112, [W_(13, 0, "KA'"), W_(13, 1, "HÅB',")], 330); raek(c, t, 780, 112, [W_(13, 2, 'JEG'), W_(13, 3, "TA'R")], 330); raek(c, t, 1330, 196, [W_(13, 4, 'HERFRA')], 395); raek(c, t, 1500, 142, [W_(13, 5, 'MED'), W_(13, 6, 'HENDE', ROED)], 395)
    for x, y, s in ((250, 1560, 'DIG'),): pass
@side(17.24, 0.22, 24.)
def feel(c, t, T):
    spm(c, 3, 'Har du følelser for hende?'); raek(c, t, 236, 104, [W_(14, 0, 'I'), W_(14, 1, "DON'T"), W_(14, 2, 'CATCH')]); raek(c, t, 436, 196, [W_(14, 3, 'FEELINGS,')]); raek(c, t, 560, 96, [W_(14, 4, 'GIRL')]); stempel(c, 'LØGN', 560, 850, 250, -11, t, 17.93)
@side(18.50, 0.14, 24.)
def flights(c, t, T):
    raek(c, t, 214, 112, [W_(14, 5, 'I'), W_(14, 6, 'CATCH')]); raek(c, t, 425, 210, [W_(14, 7, 'FLIGHTS', ROED)]); k = land(t, 18.70, .22); T.laeg(boarding(), 540 - 900 * (1 - k), 760, 850, -4 - 14 * (1 - k), 10 + 30 * (1 - k)); stempel(c, 'SANDT', 540, 1060, 130, 5, t, 18.95, BLAEK)
@side(19.46, 0.24, 24., 3600)
def sport(c, t, T):
    raek(c, t, 836, 88, [W_(15, 0, 'BRRP,'), W_(15, 1, 'I'), W_(15, 2, 'DEN'), W_(15, 3, 'WHIP,')], 662); raek(c, t, 1006, 148, [W_(15, 4, 'TRYK'), W_(15, 5, 'SPORT', ROED)], 646)
@side(20.92, 0.15, 24.)
def butterfly(c, t, T):
    raek(c, t, 196, 90, [W_(16, 0, "KA'"), W_(16, 1, "IKK'"), W_(16, 2, "LØFT'"), W_(16, 3, 'DE'), W_(16, 4, 'HER')]); raek(c, t, 372, 176, [W_(16, 5, 'BUTTERFLY')]); raek(c, t, 548, 176, [W_(16, 6, 'DOORS,')]); doere(T, t)
def doere(T, t):
    """McLaren'en er klippet ud af et rigtigt foto. Dørene er hver sit stykke og bliver løftet"""
    kr, v, h = bildele(); w = 960; s = w / 1440; k = 0. if t < o(16, 5) - .1 else ud(d_(t, o(16, 5) - .1, o(16, 5) + .30)) * (1 - .10 * math.sin(20 * (t - o(16, 5))) * math.exp(-6 * max(0, t - o(16, 5) - .1))); y0 = 1206 - 1000 * s - 6; ind_ = 1.
    for im, hx_, hy, ret in ((v, 318, 470, 1), (h, 1122, 470, -1)):
        a = (1 - k) * -172 * ret; c = T.c; Mx = lambda c: (c.translate(60 + hx_ * s, T.y0 + y0 + hy * s), c.rotate(a), c.scale(s, s), c.translate(-hx_, -hy))
        c = T.k; c.save(); c.translate(9, 9); Mx(c); c.drawImage(im, 0, 0, LIN, skia.Paint(Alphaf=.5 * ind_, ColorFilter=skia.ColorFilters.Blend(0xFF000000, skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(9, 9))); c.restore(); c = T.c; c.save(); Mx(c); c.drawImage(im, 0, 0, LIN, skia.Paint(Alphaf=ind_)); c.restore()
    T.laeg(kr, 540, y0 + 500 * s, w, 0, 9, ind_)
@functools.lru_cache(None)
def bildele():
    a = cv2.cvtColor(cv2.imread(os.path.join(ROD, 'mat', 'bil.png'), -1), cv2.COLOR_BGRA2RGBA); h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w]; a[..., 3] = np.where(a[..., 3] < 30, 0, a[..., 3]); r = []
    vm = ((x < 372) & (y < 560) & ~((y > 455) & (x > 300))) ; vm |= (x < 300) & (y < 680) & (y > 400) & (x < 170 + 0 * y); hm = vm[:, ::-1]
    for m in (~(vm | hm), vm, hm): q = a.copy(); q[..., 3] = (q[..., 3] * cv2.GaussianBlur(m.astype(f32), (0, 0), 1.2)).astype(np.uint8); q[..., :3] = (q[..., :3].astype(f32) * q[..., 3:] / 255).astype(np.uint8); r.append(til_skia(q).withDefaultMipmaps())
    return r
@side(22.46, 0.13, 20., riv=(23.34, 23.62))
def face(c, t, T):
    raek(c, t, 330, 200, [W_(16, 7, 'GET'), W_(16, 8, 'THE')]); raek(c, t, 620, 268, [W_(16, 9, 'F*CK', ROED), W_(16, 10, 'OUT')]); raek(c, t, 890, 240, [W_(16, 11, 'MY'), W_(16, 12, 'FACE')])
@side(23.62, 0.02, 20.)
def ballin(c, t, T):
    raek(c, t, 210, 108, [W_(17, 0, 'B*TCH,'), W_(17, 1, "I'M")]); raek(c, t, 420, 210, [W_(17, 2, "BALLIN'", ROED)]); raek(c, t, 556, 104, [W_(17, 3, 'OF'), W_(17, 4, 'COURSE')]); u = (t / P * 2) % 1.; b = 4 * u * (1 - u); k = d_(t, 23.62, 24.95); x = 1240 - 1080 * k; y = 1050 - 330 * b; sq = .10 * math.exp(-((min(u, 1 - u)) / .07) ** 2); r = 320
    T.laeg(png('bold'), x, y, r, -430 * k, 8 + 95 * b, 1, 1 + sq, 1 - sq)
    for j in range(45, 48):                                                 # aftryk, hvor bolden ramte
        tj = SLAG(j) if False else j * P / 2 * 1.; 
@side(25.10, 0.16, 24.)
def tour(c, t, T):
    spm(c, 4, 'Hvad har du ellers gang i?'); raek(c, t, 214, 90, [W_(18, 0, 'DEN'), W_(18, 1, 'HER'), W_(18, 2, 'P*K'), W_(18, 3, 'HAR'), W_(18, 4, 'EN')]); raek(c, t, 395, 184, [W_(18, 5, 'HEADLINE', ROED)]); raek(c, t, 562, 170, [W_(18, 6, 'TOUR,')]); k = land(t, 25.72, .24); T.laeg(foto_live(), 540, 895 + 520 * (1 - k), 840, 3 + 6 * (1 - k), 10)
@side(26.66, 0.16, 90., 2400)
def lacag(c, t, T):
    raek(c, t, 340, 240, [W_(18, 7, 'LACAG', ROED)]); raek(c, t, 500, 124, [W_(18, 8, "COMIN'"), W_(18, 9, 'MY'), W_(18, 10, 'WAY')])
    for i, (x, r) in enumerate(((330, -12), (760, 9), (480, 17), (820, -20), (250, 12), (600, -6), (420, -24), (780, 14))):
        q = t - 26.42 - i * .145
        if q > -.05: ye = (735, 800, 985, 905, 1090, 1010, 1150, 1075)[i]; y = ye + (1480 - ye) * math.exp(-3.0 * q); T.sedler.append((x + 60 * math.sin(i * 2.1) * q, y, r + 26 * q * (1 if i % 2 else -1), i))
@side(27.92, 0.22, 20.)
def offshore(c, t, T):
    raek(c, t, 220, 118, [W_(19, 0, 'LÆG'), W_(19, 1, 'MIN')]); raek(c, t, 410, 186, [W_(19, 2, 'BUSINESS')]); raek(c, t, 600, 186, [W_(19, 3, 'OFF-SHORE', ROED)]); k = ud(d_(t, 28.02, 28.26)); u = blod(d_(t, o(19, 3) - .04, 29.0)); T.laeg(visitkort(), 520 + 560 * u, 890 + 26 * u, 560, -5 + 16 * u, 10 + 40 * (1 - k), k, 1 + .4 * (1 - k), 1 + .4 * (1 - k))
@side(29.26, 0.20, 22.)
def skattefar(c, t, T):
    raek(c, t, 196, 90, [W_(20, 0, 'TØR'), W_(20, 1, "IKK'"), W_(20, 2, "TÆNK'"), W_(20, 3, 'PÅ,'), W_(20, 4, 'AT')]); raek(c, t, 372, 184, [W_(20, 5, 'SKATTE-FAR')]); raek(c, t, 540, 160, [W_(20, 6, 'SCORER,', ROED)]); k = land(t, o(20, 5), .2); T.laeg(skat(), 530, 860, 760, -3 + 6 * (1 - k), 9 + 60 * (1 - k), d_(t, o(20, 5) - .2, o(20, 5) - .1), 1 + .35 * (1 - k), 1 + .35 * (1 - k))
@side(30.90, 0.16, 24.)
def money(c, t, T):
    raek(c, t, 260, 128, [W_(20, 7, 'IN'), W_(20, 8, 'IT'), W_(20, 9, 'FOR')]); raek(c, t, 480, 220, [W_(20, 10, 'THE'), W_(20, 11, 'MONEY', ROED)])
    for i, (x, y, r) in enumerate(((330, 760, -14), (760, 820, 12), (420, 980, 8), (740, 1060, -9), (540, 880, -3))):
        k = land(t, 30.95 + .13 * i, .2)
        if k > 0: T.sedler.append((x + (x - 540) * 1.6 * (1 - k), y - 500 * (1 - k), r + 50 * (1 - k), 10 + i))
@side(31.96, 0.22, 330., 2400)
def kende(c, t, T):
    spm(c, 5, 'Kender du hende?', 480); raek(c, t, 640, 112, [W_(21, 0, "HVOR'N"), W_(21, 1, "SKU'"), W_(21, 2, 'JEG')]); raek(c, t, 850, 215, [W_(21, 3, 'KENDE')]); raek(c, t, 1064, 215, [W_(21, 4, 'HENDE?', ROED)]); raek(c, t, 1230, 128, [W_(21, 5, 'OH'), W_(21, 6, 'LORD')])
@side(33.50, 0.14, 22.)
def tom(c, t, T):
    spm(c, 6, 'Ved nogen andre det?'); raek(c, t, 226, 104, [W_(22, 0, 'HUN'), W_(22, 1, 'HAR'), W_(22, 2, 'HILST'), W_(22, 3, 'PÅ')]); raek(c, t, 410, 180, [W_(22, 4, 'MIN'), W_(22, 5, 'VEN')]); raek(c, t, 580, 150, [W_(22, 6, 'I'), W_(22, 7, 'TOM', ROED), W_(22, 8, 'FORD,', ROED)]); k = land(t, o(22, 7), .22); T.laeg(tomford(), 540, 880 - 340 * (1 - k), 720, 4 - 12 * (1 - k), 8 + 50 * (1 - k), d_(t, o(22, 7) - .22, o(22, 7) - .1))
@side(35.08, 0.16, 22.)
def guarded(c, t, T):
    raek(c, t, 206, 104, [W_(22, 9, 'MAN'), W_(22, 10, 'ER')]); raek(c, t, 400, 196, [W_(22, 11, 'HEAVY')]); raek(c, t, 590, 196, [W_(22, 12, 'GUARDED', ROED)]); im = spor('inter'); g = o(22, 12)
    for x, w, t0 in ((215, 470, g - .02), (865, 470, g + .12), (540, 640, 34.5)):
        k = ud(d_(t, t0 - .1, t0 + .08)); h = w * im.height() / im.width()
        if k > 0: c.save(); c.clipRect(skia.Rect(x - (165 if x != 540 else 340), 600, x + (165 if x != 540 else 340), 1206)); c.drawImageRect(im, skia.Rect(x - w / 2, 1212 - h * k, x + w / 2, 1212 + h * (1 - k)), LIN, skia.Paint(Alphaf=.8 if x != 540 else 1)); c.restore()
@side(36.31, 0.24, 24.)
def comfort(c, t, T):
    raek(c, t, 836, 88, [W_(23, 0, 'BRRP,'), W_(23, 1, 'I'), W_(23, 2, 'DEN'), W_(23, 3, 'WHIP,')], 440); raek(c, t, 1010, 158, [W_(23, 4, 'COMFORT', (.015, .11, .33))], 440)
@side(37.63, 0.25, 20.)
def suicide(c, t, T):
    raek(c, t, 220, 128, [W_(24, 0, 'PRESS'), W_(24, 1, 'CLOSE,')])
    HUL(T, t, 360, 104, [W_(24, 2, 'DE'), W_(24, 3, 'HER')]); HUL(T, t, 540, 184, [W_(24, 4, 'SUICIDE'), W_(24, 5, 'DOORS,')], .80); stjerner(T, t, 37.75); prikbil(T, t)
@side(39.32, 0.13, 20.)
def saetter(c, t, T): HUL(T, t, 330, 176, [W_(24, 6, 'NÅR'), W_(24, 7, 'JEG')]); HUL(T, t, 530, 176, [W_(24, 8, 'SÆTTER')]); HUL(T, t, 730, 176, [W_(24, 9, 'MIG'), W_(24, 10, 'IND')]); stjerner(T, t, 30., 7); rrlogo(T, t)
def HUL(T, t, y, st, ords, tr=1.):
    """ordene er stukket gennem papiret, og lyset står bag ved"""
    c = T.h; c.save(); c.translate(0, T.y0); T.hbrugt = True; F = fnt('anton', st); b = bred(ords, st); s = min(1, 900 / b); q = 540 - b * s / 2; pt = prikker()
    for w in ords:
        bw = F.measureText(w[0]) * s; k = d_(t, w[1] - .05, w[1] + .08)
        if k > 0:
            c.save(); c.translate(q, y); c.scale(s, s); fl = 1 + .9 * math.exp(-9 * max(0, t - w[1])); p = pnt((1., .84, .58), min(1, k)); c.drawString(w[0], 0, 0, F, skia.Paint(AntiAlias=True, Shader=pt, Alphaf=k)); c.restore()
        q += bw + st * .24 * s
    c.restore()
@functools.lru_cache(None)
def prikker():
    S = skia.Surface(44, 44); c = S.getCanvas(); c.clear(0); p = pnt((1., .76, .42)); [c.drawCircle(x, y, 8.9, p) for x, y in ((11, 11), (33, 11), (11, 33), (33, 33))]; return S.makeImageSnapshot().withDefaultMipmaps().makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, LIN, skia.Matrix.Scale(.46, .46))
def stjerner(T, t, t0, seed=3):
    c = T.h; T.hbrugt = True; r = np.random.default_rng(seed); c.save(); c.translate(0, T.y0)
    for i in range(420):
        x, y, s, f, q = 66 + 948 * r.random(), 1206 * r.random(), r.random() ** 3, r.random() * 6.28, r.random(); k = d_(t, t0 + .9 * q, t0 + .9 * q + .15) * (.62 + .38 * math.sin(f + t * (3 + 5 * q)))
        if k > 0: c.drawCircle(x, y, 1.3 + 2.3 * s, pnt((1., .84, .60), k * (.35 + .65 * s) if s < .3 else k))
    c.restore()
@functools.lru_cache(None)
def bilprik():
    a = cv2.imread(os.path.join(ROD, 'mat', 'wraith.png'), -1); m = a[..., 3].astype(f32) / 255; g = cv2.createCLAHE(3., (6, 6)).apply(cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2GRAY)).astype(f32) / 255; st = 14; r = []
    w = 860; h = int(w * a.shape[0] / a.shape[1]); G = cv2.resize(g * m, (w // st, h // st), interpolation=cv2.INTER_AREA)
    for j in range(G.shape[0]):
        for i in range(G.shape[1]):
            v = max(0, G[j, i] - .10) ** 1.3 * 7.6
            if v > .9: r.append((i * st + st * .5 * (j % 2), j * st, min(v, 6.6)))
    return r, w, h
def prikbil(T, t):
    r, w, h = bilprik(); c = T.h; c.save(); c.translate(540 - w / 2, T.y0 + 1196 - h); k0 = d_(t, 38.05, 38.95); p = {}
    for x, y, v in r:
        k = d_(k0 * 1.5, x / w, x / w + .25)
        if k > 0: c.drawCircle(x, y, v * k, pnt((1., .76, .42), .95))
    c.restore()
@functools.lru_cache(None)
def rrlys():
    a = maerker.logobillede('rolls-royce', None, None, 600).toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; l = np.clip((a[..., :3].mean(2) - .12) / .6, 0, 1) * a[..., 3]; q = np.zeros((*l.shape, 4), np.uint8); q[..., 3] = l * 255; [q.__setitem__((..., i), (l * 255 * v ** (1 / 2.2)).astype(np.uint8)) for i, v in enumerate((1., .76, .42))]; return til_skia(q).withDefaultMipmaps()
def rrlogo(T, t):
    c = T.h; c.save(); c.translate(0, T.y0); k = d_(t, o(24, 9) - .05, o(24, 9) + .3); im = rrlys(); w = 200; h = w * im.height() / im.width(); c.drawImageRect(im, skia.Rect(540 - w / 2, 800, 540 + w / 2, 800 + h), LIN, skia.Paint(Alphaf=k)); c.restore()
@side(40.52, 0.20, 40.)
def udenspor(c, t, T):
    k = 1 - .80 * d_(t, 41.0, 41.5); c.saveLayer(None, skia.Paint(Alphaf=k)); raek(c, t, 260, 96, [W_(25, 0, 'VI')]); raek(c, t, 410, 156, [W_(25, 1, 'FORSVINDER')]); c.restore(); r = T.r; T.rbrugt = True; r.save(); r.translate(0, T.y0); raek(r, t, 690, 232, [W_(25, 2, 'UDEN')], bleg=0.); raek(r, t, 930, 232, [W_(25, 3, 'SPOR')], bleg=0.); r.restore()
@side(41.86, 0.14, 22.)
def griner(c, t, T):
    raek(c, t, 196, 104, [W_(26, 0, 'OG'), W_(26, 1, 'HUN')]); raek(c, t, 385, 200, [W_(26, 2, 'GRINER', ROED)]); raek(c, t, 520, 112, [W_(26, 3, 'AF'), W_(26, 4, 'ALT,')]); h = math.exp(-3 * ((t * 5.2) % 1)) * d_(t, 42., 42.1); c.save(); c.translate(560, 1206); c.rotate(-2.2 * h); c.translate(0, -10 * h); c.drawImageRect(spor('latter', ROED), skia.Rect(-450, -630, 450, 0), LIN); c.restore()
@side(42.98, 0.14, 20.)
def gjorde(c, t, T):
    raek(c, t, 206, 108, [W_(26, 5, "HVA'"), W_(26, 6, 'DU'), W_(26, 7, 'GJORDE')]); raek(c, t, 370, 160, [W_(26, 8, 'FOR'), W_(26, 9, 'HENDE,', ROED)]); raek(c, t, 528, 136, [W_(26, 10, 'HELE'), W_(26, 11, 'VEJEN'), W_(26, 12, 'HJEM')]); k = land(t, 43.12, .2); T.laeg(liste(), 500 - 700 * (1 - k), 880, 620, -4 - 10 * (1 - k), 10)
    for i in range(5): t0 = 43.30 + .2 * i; T.over.append(('ha!', 850 + 26 * (i % 2), 700 + i * 92, 84, -8 + 5 * (i % 3), t0))
@side(44.62, 0.14, 22.)
def soergede(c, t, T):
    spm(c, 7, 'Hvad gjorde jeg forkert?'); raek(c, t, 226, 104, [W_(27, 0, 'HUN'), W_(27, 1, 'SIGER,'), W_(27, 2, 'DU')]); raek(c, t, 416, 190, [W_(27, 3, 'SØRGEDE')]); raek(c, t, 560, 122, [W_(27, 4, 'FOR'), W_(27, 5, 'HENDE', ROED)]); k = land(t, 45.24, .26); T.laeg(foto_roser(), 540 + 800 * (1 - k), 898, 520, -5 + 18 * (1 - k), 12)
@side(46.72, 0.14, 18.)
def doeren(c, t, T):
    raek(c, t, 206, 104, [W_(28, 0, 'DU'), W_(28, 1, 'ÅBNEDE')]); raek(c, t, 392, 196, [W_(28, 2, 'DØREN')]); raek(c, t, 530, 116, [W_(28, 3, 'FOR'), W_(28, 4, 'HENDE', ROED)]); T.doer = 78 * ud(d_(t, o(28, 2) - .06, o(28, 2) + .55)) + 10 * d_(t, 47.9, 48.8)
@side(48.90, 0.02, 22.)
def vidst(c, t, T):
    spm(c, 8, 'Hvordan vidste du det?'); raek(c, t, 232, 102, [W_(29, 0, 'BABY,'), W_(29, 1, 'DET'), W_(29, 2, 'VAR')]); raek(c, t, 488, 196, [W_(29, 3, "SÅ'N,"), W_(29, 4, 'JEG')]); raek(c, t, 690, 206, [W_(29, 5, "VIDST'", ROED)]); stempel(c, 'SANDT', 540, 955, 190, -8, t, 50.02, BLAEK)
@side(50.40, 0.14, 14.)
def know(c, t, T):
    raek(c, t, 176, 88, [W_(30, 0, 'I'), W_(30, 1, "AIN'T"), W_(30, 2, 'NEVER'), W_(30, 3, "GON'")]); raek(c, t, 322, 142, [W_(30, 4, 'TRUST'), W_(30, 5, 'NO'), W_(30, 6, 'B*TCH,')]); raek(c, t, 440, 100, [W_(30, 7, "'CAUSE")]); raek(c, t, 716, 292, [W_(30, 8, 'I', ROED), W_(30, 9, 'KNOW', ROED)])
    for i, (a, b) in enumerate((('LIKE', 'hvis du har prøvet det'), ('FØLG', 'for mere'), ('SKRIV', 'sandt eller løgn?'))):
        k = ud(d_(t, 50.75 + .22 * i, 50.98 + .22 * i)); y = 862 + i * 112
        if k <= 0: continue
        c.save(); c.translate(-40 * (1 - k), 0); q = pnt(BLAEK, .95 * k, style=skia.Paint.kStroke_Style, strokeWidth=6); c.drawRect(skia.Rect(132, y - 62, 196, y + 2), q); c.drawString(a, 226, y, fnt('anton', 82), pnt(BLAEK, .97 * k)); c.drawString(b, 226 + fnt('anton', 82).measureText('SKRIV') + 34, y - 6, fnt('skriv', 40), pnt(GRAA, k)); kr = d_(t, 52.5 + .16 * i, 52.62 + .16 * i)
        if kr > 0: p = skia.Path(); p.moveTo(140, y - 34); p.lineTo(160, y - 10); p.lineTo(160 + 58 * kr, y - 10 - 84 * kr); c.drawPath(p, pnt(ROED, 1, style=skia.Paint.kStroke_Style, strokeWidth=11, strokeCap=skia.Paint.kRound_Cap, strokeJoin=skia.Paint.kRound_Join))
        c.restore()
# ---------------------------------------------------------------- papirets gang
OF = [0]
for q in SID: OF.append(OF[-1] + q['L'])
TOT = OF[-1]; assert TOT % 1200 == 0
def S_(t):
    """hvor langt papiret er kørt, i px. Går op i loopet: S(t + DUR) = S(t) + TOT"""
    k = math.floor((t - SID[0]['a']) / DUR); t = t - k * DUR; n = len(SID)
    for i in range(n - 1, -1, -1):
        q = SID[i]
        if t >= q['a']: break
    nx = SID[i + 1] if i + 1 < n else dict(SID[0], a=SID[0]['a'] + DUR); b = nx['a'] - nx['d']; x = OF[i] + q['v'] * (min(t, b) - q['a'])
    if q['navn'] == 'sport': u = max(0., min(t, b) - o(15, 5) - .16); x += 2600 * u * u * 2.2 + 300 * u
    if q['navn'] == 'kende': u = max(0., min(t, b) - 32.7); x += 260 * u
    if t > b: s = d_(t, b, nx['a']); s = s * s * (3 - 2 * s) if nx['d'] > .1 else s; s = s ** .82; x = x + (OF[i + 1] - x) * s
    return x + k * TOT
# ---------------------------------------------------------------- pennene: x(t) og drejning
def spor_(t, h):
    x = h[0]
    for a, m, d in h[1:]:
        if t > a: x = mix(x, m, blod(d_(t, a, a + d)))
    return x
def env(t): i = (t % DUR) * 120; j = int(i); f = i - j; return float(ENV[j % len(ENV)] * (1 - f) + ENV[(j + 1) % len(ENV)] * f)
VILD = [(17.80, 18.22, 1.), (22.3, 23.5, .75), (30.2, 30.8, .35), (32.15, 33.36, 1.35), (51.5, 51.9, .4)]
def vild(t): return max([0.] + [v * d_(t, a, a + .06) * (1 - d_(t, b - .12, b)) for a, b, v in VILD])
def rystelse(t, s): return .5 * math.sin(t * 61 + s) + .32 * math.sin(t * 97 + 2 * s) + .30 * math.sin(t * 37 + 3 * s)
def ham(t):
    b = spor_(t, [122, (11.95, 400, .25), (14.0, 122, .22), (14.2, 700, .55), (15.62, 1120, 1.15), (17.02, 122, .2), (31.7, 540, .3), (33.3, 122, .18), (43.0, 122, .1)]); g = 0
    if 14.3 < t < 16.9: g = 15 * math.sin(t * 9)
    if 36.95 < t < 37.4: g += 0
    a = 26 * env(t) * rystelse(t, 1.); gl = d_(t, .1, .4) * 0; m = d_(t, 36.9, 37.1) * (1 - d_(t, 40.4, 40.6))
    a = a * (1 - m) + m * 24 * math.sin(t * 4.2); return b + g + a + vild(t) * 250 * rystelse(t * .62, 4) * (1 if 31.6 < t < 33.4 else .28)
def hende(t):
    b = spor_(t, [958, (1.72, 560, .3), (2.72, 958, .17), (11.95, 540, .25), (14.0, 958, .22), (14.2, 790, .55), (15.62, 1200, 1.15), (17.02, 958, .2), (31.7, 700, .3), (33.3, 958, .18)]); g = 0
    if 14.3 < t < 16.9: g = 15 * math.sin(t * 9 + .5)
    w = d_(t, 1.9, 2.05) * (1 - d_(t, 2.6, 2.72)); g += w * 300 * math.sin((t - 1.95) * 9.5) * math.exp(-.3 * (t - 1.95)); l = d_(t, 42., 42.1) * (1 - d_(t, 44.1, 44.3)); g += l * 30 * abs(math.sin(t * 16.3)) * -1
    return b + g + 8 * math.sin(t * 5.1) * (1 - w) + 5 * rystelse(t, 7) + vild(t) * 210 * rystelse(t * .66, 9) * (1 if 31.6 < t < 33.4 else .22)
def dig(t):
    b = spor_(t, [-60, (11.95, 680, .28), (14.0, 250, .22), (17.02, -60, .2), (31.7, 300, .3), (33.3, -60, .18)]); u = (t / P) % 1.; hj = 26 * math.exp(-((u - .1) / .035) ** 2) - 18 * math.exp(-((u - .19) / .04) ** 2); return b + hj * (.0 if 12.2 < t < 13.98 else 1) + 3 * rystelse(t, 11) + vild(t) * 150 * rystelse(t * .6, 14) * (1 if 31.6 < t < 33.4 else 0)
def stil_(f, t):
    """pennene står helt stille, mens hun venter"""
    return f(12.2 + .001 * (t - 12.2)) if 12.22 < t < 13.97 else f(t)
PEN = (('DIG', dig, GRAA, 4.2), ('HENDE', hende, ROED, 5.), ('HAM', ham, BLAEK, 5.))
LOEFT = ((11.85, 12.17), (13.92, 14.27), (16.86, 17.26), (31.6, 31.98), (33.22, 33.53))
def nede(t): return not any(a < t < b for a, b in LOEFT)
def blaek_paa(t): return 1 - d_(t, 40.95, 41.35) * (1 if t < 41.74 else 0)
@functools.lru_cache(1)
def _tidslinje():
    """papir og penne på 240 punkter pr. sekund, ét loop før og efter"""
    n = N * 8; T_ = np.arange(-n, 2 * n + 1) / 240.; b = np.arange(n) / 240.; Sg = np.array([S_(t) for t in b]); s = np.concatenate([Sg - TOT, Sg, Sg + TOT, [Sg[0] + 2 * TOT]]); s = np.maximum.accumulate(s); X = [np.tile(np.array([stil_(f, t) for t in b]), 3) for _, f, _, _ in PEN]; B = np.tile(np.array([blaek_paa(t) if nede(t) else -1. for t in b]), 3); return T_, s, X, B, n
def tegn_spor(c, r, t, S):
    T_, s, X, B, n = _tidslinje(); j = n + int(round(t * 240)); i0 = np.searchsorted(s, S - 1420.)
    for (nv, f, fv, st), x in zip(PEN, X):
        y = NAAL - (S - s[i0:j + 1]); q = x[i0:j + 1]; b = B[i0:j + 1]; m = (q > 52) & (q < 1028); d = np.ones(len(y), bool); d[1:-1] = (np.abs(np.diff(y))[:-1] + np.abs(np.diff(q))[:-1]) > .35; idx = np.flatnonzero(d)
        for (kv, cc, al) in ((m & (b > .5), c, .93), (m & (b <= .5) & (b >= 0), r, 1.)):
            if cc is None or not kv.any(): continue
            p = skia.Path(); ny = True
            for i in idx:
                if not kv[i]: ny = True; continue
                (p.moveTo if ny else p.lineTo)(float(q[i]), float(y[i])); ny = False
            cc.drawPath(p, pnt(fv, al, style=skia.Paint.kStroke_Style, strokeWidth=st, strokeJoin=skia.Paint.kRound_Join, strokeCap=skia.Paint.kRound_Cap))
# ---------------------------------------------------------------- lys og kamera
def LYS(t):
    L = dict(lampe=1., himmel=.055); u = 2 * math.pi * t / DUR; L['kegle'] = (430 + 70 * math.sin(3 * u), 480 + 60 * math.cos(2 * u), 830.)
    def dyk(a, b, v, i=.12, ud_=.2): L['lampe'] *= 1 - (1 - v) * blod(d_(t, a, a + i)) * (1 - blod(d_(t, b, b + ud_)))
    dyk(5.42, 6.85, .52); dyk(12.15, 14.0, .62, .3); dyk(17.86, 18.16, .55, .05, .1); dyk(32.02, 33.34, .17, .1, .15); dyk(37.80, 40.33, .0, .10, .02); dyk(40.32, 41.74, .10, .02, .1); dyk(47.2, 48.75, .55, .3)
    L['bag'] = 1 + 1.6 * d_(t, 37.8, 38.) * (1 - d_(t, 40.36, 40.45)) + (.8 * d_(t, 47., 47.2) + 5 * d_(t, 48.52, 48.88) ** 2) * (t < 48.9); L['lampe'] *= 1 + (3.2 * math.exp(-11 * (t - 48.9)) if 48.89 < t < 49.6 else 0); L['himmel'] *= 1 - .72 * d_(t, 37.8, 37.95) * (1 - d_(t, 40.3, 40.45)); L['skraa'] = 1.05 * d_(t, 40.32, 40.40) * (1 - d_(t, 41.72, 41.84))
    bl = lambda a, b: d_(t, a, a + .04) * (1 - d_(t, b - .08, b)); L['logn'] = 1.1 * bl(17.84, 18.24) + (1.5 * bl(32.05, 33.42)) * (.55 + .45 * math.cos(2 * math.pi * (t - 32.05) / (P / 2))) + .9 * bl(51.5, 51.85); L['glod_logn'] = 5.; L['sandt'] = .8 * bl(18.80, 19.2) + 1. * bl(49.98, 50.6) + .9 * bl(52.45, 53.5); L['glod_sandt'] = 1.4
    if L['logn'] > 0: L['rum'] = (.26 * L['logn'] * (1 if 31 < t < 34 else .35), .004 * L['logn'], .002)
    L['sport'] = d_(t, o(15, 5) - .02, o(15, 5) + .04) * (1 - d_(t, 21.6, 22.2)); L['comfort'] = d_(t, o(23, 4) - .02, o(23, 4) + .04) * (1 - d_(t, 37.75, 37.9)); L['glod_sport'] = 2.; L['glod_comfort'] = 2.; L['tryk'] = 'sport' if o(15, 4) + .10 < t < o(15, 5) + .12 else 'comfort' if o(23, 4) - .10 < t < o(23, 4) + .12 else None; L['skilt'] = 1 - max(d_(t, 19.18, 19.30) * (1 - d_(t, 20.92, 21.1)), d_(t, 36.03, 36.15) * (1 - d_(t, 37.63, 37.85))); return L
KAM = {}                                                               # side -> (z0, z1, cx, cy, rul)
for i, q in enumerate(SID): KAM[q['navn']] = (1.015, 1.06, 540 + (8 if i % 2 else -8), 952, (.45 if i % 2 else -.45))
KAM.update(helt=(1.02, 1.05, 540, 950, -.4), well=(1.03, 1.05, 540, 988, .5), ventet=(1.32, 1.50, 540, 1115, 0), herfra=(1.0, 1.03, 545, 972, -.6), sport=(1.18, 1.22, 748, 1312, .8), comfort=(1.19, 1.22, 322, 1312, -.8), offshore=(1.0, 1.02, 575, 950, .4), kende=(1.05, 1.22, 540, 1050, -1.2), udenspor=(1.02, 1.08, 540, 945, .5), saetter=(1.0, 1.05, 540, 950, 0), face=(1.05, 1.16, 540, 930, -.8), know=(1.0, 1.03, 540, 948, 0))
STOD = [(3.63, 5), (4.19, 8), (6.26, 6), (7.85, 9), (17.93, 15), (18.70, 7), (18.95, 6), (20.18, 10), (20.95, 7), (21.55, 8), (22.57, 9), (22.8, 9), (23.14, 13), (25.72, 8), (29.88, 10), (31.0, 4), (31.31, 6), (32.53, 9), (32.72, 14), (33.1, 13), (34.4, 9), (35.48, 8), (37.03, 7), (43.02, 7), (45.24, 7), (47.32, 9), (50.02, 11), (52.27, 10), (52.47, 15)]
def KAMERA(t):
    k = math.floor((t - SID[0]['a']) / DUR); t0 = t - k * DUR; n = len(SID)
    for i in range(n - 1, -1, -1):
        if t0 >= SID[i]['a']: break
    a = SID[i]['a']; nx = SID[i + 1] if i + 1 < n else dict(SID[0], a=SID[0]['a'] + DUR); b = nx['a']
    def st(j, u): z0, z1, cx, cy, r = KAM[SID[j % n]['navn']]; return np.array([z0 + (z1 - z0) * u, cx, cy, r * (1 - .5 * u)])
    v = st(i, (t0 - a) / (b - a)); d = max(nx['d'], .22) + .06
    if t0 > b - d and nx['navn'] not in ('ballin', 'vidst'):
        u = d_(t0, b - d, b); ny = st(i + 1, 0); uv = np.full(4, blod(u))
        if nx['navn'] in ('sport', 'comfort'): uv[1], uv[2] = blod(max(0, (u - .45) / .55)), blod(min(1, u / .55))       # ned først, så til siden: pæren går uden om vandmærket
        if SID[i]['navn'] in ('sport', 'comfort'): uv[1], uv[2] = blod(min(1, u / .5)), blod(max(0, (u - .4) / .6))      # til siden først, så op
        v = v * (1 - uv[[0, 1, 2, 3]]) + ny * uv
    if SID[i]['navn'] == 'ballin': v = st(i, (t0 - a) / (b - a)) if t0 < b - d else v
    if 48.50 < t0 < 48.90: k_ = ((t0 - 48.50) / .40) ** 2.2; v = mix(v, np.array([v[0], 588, 782, 5.]), min(1, k_ * 1.6)); v[0] = KAM['doeren'][1] * 5.4 ** k_
    x = y = 0.
    for a_, s in STOD:
        q = t0 - a_
        if 0 <= q < .5: e = s * math.exp(-9 * q); x += e * math.sin(66 * q + a_); y += e * math.cos(57 * q + 2 * a_)
    w = 14 * vild(t0) if 31.6 < t0 < 33.4 else 5 * vild(t0); x += w * math.sin(t0 * 71); y += w * math.cos(t0 * 83); pu = .004 * math.exp(-7 * ((t0 / P) % 1) * P); return kamera(v[0] * (1 + pu), v[1], v[2], v[3], .030, 540 + x, 960 + y)
# ---------------------------------------------------------------- ét billede
def seddel_(T, x, y, r, i):
    c = skia.PictureRecorder(); q = c.beginRecording(skia.Rect(-400, -900, 1500, 2400)); v = (1000, 500, 1000, 200, 1000, 1000, 500, 1000)[i % 8]; seddel.en(q, x, y + T.y0, 430, v, skygge=None, rx=18 * math.sin(i * 1.7 + y * .004), ry=20 * math.cos(i * 2.3 + y * .003), rz=r, boej=.05 + .03 * math.sin(i)); p = c.finishRecordingAsPicture(); T.brugt = True
    s = skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xFF000000, skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(11, 11), Alphaf=.62); T.k.save(); T.k.translate(13, 14); T.k.saveLayer(None, s); T.k.drawPicture(p); T.k.restore(); T.k.restore(); T.c.drawPicture(p)
def doer(T, t, y0):
    """en dør skåret i papiret: den åbner sig mod venstre, og lyset står ud"""
    g = T.doer; x0, y1, x1, y2 = 400, 640, 700, 1206; T.hbrugt = True; c = T.h; c.save(); c.translate(0, y0)
    if g > .5:
        k = math.cos(math.radians(g)); R_ = skia.Rect(x0 + (x1 - x0) * k * .96, y1, x1, y2); c.save(); c.clipRect(R_, True); c.drawRect(skia.Rect(x0, y1, x1, y2), skia.Paint(Shader=skia.GradientShader.MakeRadial((560, 900), 380, [hexf((1., .93, .74)).toColor(), hexf((1., .62, .26)).toColor()])))
        a = blod(d_(t, o(28, 3) - .1, o(28, 3) + .35)); im = silhuet(); w = 470; h = w * im.height() / im.width(); c.drawImageRect(im, skia.Rect(550 - w / 2, y2 - h * .98 + 40 * (1 - a), 550 + w / 2, y2 + h * .02 + 40 * (1 - a)), LIN, skia.Paint(Alphaf=a)); c.restore()
        q = skia.Path(); s = math.sin(math.radians(g)); q.moveTo(x0, y1); q.lineTo(x0 + (x1 - x0) * k, y1 - 74 * s); q.lineTo(x0 + (x1 - x0) * k, y2 + 74 * s); q.lineTo(x0, y2); q.close(); T.k.save(); T.k.translate(-26 * s, y0 + 6); T.k.drawPath(q, skia.Paint(AntiAlias=True, Color=0x88000000, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))); T.k.restore(); T.brugt = True; T.c.save(); T.c.translate(0, y0); b = mix(.62, .30, s); T.c.drawPath(q, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x0, 0), (x0 + (x1 - x0) * k, 0)], [hexf((b, b * .86, b * .66)).toColor(), hexf((b * 1.35, b * 1.08, b * .72)).toColor()]))); T.c.drawPath(q, pnt((.95, .80, .55), .8, style=skia.Paint.kStroke_Style, strokeWidth=2.5)); T.c.drawCircle(x0 + (x1 - x0) * k * .86, 930, 9 * max(k, .3), pnt(BLAEK)); T.c.restore()
    else: T.c.save(); T.c.translate(0, y0); T.brugt = True; T.c.drawRect(skia.Rect(x0, y1, x1, y2), pnt(BLAEK, .55, style=skia.Paint.kStroke_Style, strokeWidth=3)); T.c.drawCircle(x1 - 42, 930, 9, pnt(BLAEK, .8)); T.c.restore()
    c.restore()
@functools.lru_cache(None)
def silhuet(): a = cv2.imread(os.path.join(ROD, 'mat', 'kenti.png'), -1)[:, 100:1010]; al = np.pad(a[..., 3], ((0, 80), (80, 80)), mode='edge'); al = cv2.morphologyEx(al, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (71, 71)))[:-80, 80:-80]; q = np.zeros((*a.shape[:2], 4), np.uint8); q[..., 3] = np.clip(al.astype(int) * 1.05, 0, 255); q[..., 0] = q[..., 3] * .10; q[..., 1] = q[..., 3] * .06; q[..., 2] = q[..., 3] * .05; return til_skia(q).withDefaultMipmaps()
def blad(c, S):
    """gitteret og hullerne i kanten, som på rigtigt målepapir"""
    c.save(); c.clipRect(skia.Rect(50, -200, 1030, NAAL if False else 1300)); o_ = -(S % 100)
    p1, p2 = pnt((.62, .20, .08), .15, strokeWidth=1.3), pnt((.62, .20, .08), .27, strokeWidth=1.9)
    for i in range(70): y = -200 + i * 20 + o_ % 100; c.drawLine(98, y, 982, y, p2 if i % 5 == 0 else p1)
    for i in range(45): x = 100 + i * 20; c.drawLine(x, -200, x, 1300, p2 if i % 5 == 0 else p1) if x <= 980 else None
    c.restore()
def lag(t, M, S, sider=None, under=0):
    """blækket og tingene for papirets stilling S"""
    F = flade(); c = F.getCanvas(); c.clear(0); c.concat(_sm(M)); T = Ting(M); R_ = flade(); T.r = R_.getCanvas(); T.r.clear(0); T.r.concat(_sm(M)); T.rbrugt = T.hbrugt = False; Hu = flade(); T.h = Hu.getCanvas(); T.h.clear(0); T.h.concat(_sm(M)); T.sedler = []; T.over = []; T.doer = None; T.fri = []; blad(c, S)
    for cc in (c, T.r): cc.save(); cc.clipRect(skia.Rect(-200, -400, 1300, NAAL))
    n = len(SID); base = math.floor((S - 0) / TOT)
    for b in (base - 1, base, base + 1):
        for i, q in enumerate(SID):
            y0 = b * TOT + OF[i] - S
            if y0 > NAAL or y0 + q['L'] < -80 or (sider and i not in sider): continue
            tl = t - (b - 0) * DUR if False else t; tl = t - DUR if i == 0 and t > 30 else t          # heltesiden bruger tiden før 0
            c.save(); c.translate(0, y0); T.til(y0); T.sedler = []; T.over = []; T.doer = None; f0 = len(T.fri); q['f'](c, tl, T); c.restore()
            T.fri[f0:] = [(*q_, y0) for q_ in T.fri[f0:]]
            for s in T.sedler: seddel_(T, *s)
            if T.doer is not None: doer(T, tl, y0)
            for s, x, y, st, rot, t0 in T.over:
                k = d_(tl, t0, t0 + .1)
                if k > 0: T.brugt = True; cc = T.c; cc.save(); cc.translate(x, y + y0); cc.rotate(rot); cc.scale(1 + .4 * (1 - k), 1 + .4 * (1 - k)); F_ = fnt('haand', st); cc.drawString(s, -F_.measureText(s) / 2, st * .3, F_, pnt(ROED, k)); cc.restore()
    tegn_spor(c, T.r, t, S); T.rbrugt = T.rbrugt or 40.9 < t < 42.5
    for cc in (c, T.r): cc.restore()
    for x, r_, f_, i_, y_ in T.fri: blaekplet(c, x, NAAL + y_, r_, f_, i_)
    # hullerne i kanten
    hc = Hu.getCanvas(); o_ = -(S % 40); T.hbrugt = True
    if True:
        p = pnt((.010, .008, .007), 1.)
        for i in range(36): [hc.drawCircle(x, -160 + i * 40 + o_ + 40, 8.2, p) for x in (74, 1006)]
    return F, T, R_, Hu
def raat(t, S=None, sider=None, M=None):
    M = KAMERA(t) if M is None else M; S = S_(t) if S is None else S; ds = S - S_(t - .5 / FPS) if sider is None else 0; F, T, R_, Hu = lag(t, M, S, sider); B = F
    if abs(ds) > 14:                                                   # papiret kører stærkt: blækket trækkes ud
        m = min(15, 4 + int(abs(ds) / 13)); A = ud_af(F).astype(f32)
        for j in range(1, m): A += ud_af(lag(t, M, S_(t - .62 / FPS * j / (m - 1)), sider)[0]).astype(f32)
        B = A / (255 * m)
    for nv, f, _, _ in PEN: pen_skygge(T.k, stil_(f, t), float(np.clip((stil_(f, t) - np.mean([stil_(f, t - j / 60) for j in range(1, 7)])) / 260, -.24, .24)))
    X_ = [T.F if T.brugt else None, T.S, R_ if T.rbrugt else None, Hu if T.hbrugt else None]
    if abs(ds) > 14 and sider is None: kk = int(abs(ds) * 1.24 * M[1, 1] / M[2, 2]) | 1; X_ = [None if q is None else cv2.blur(ud_af(q), (1, min(kk, 401)), borderType=cv2.BORDER_CONSTANT) for q in X_]
    pn = []
    for nv, f, _, _ in PEN:
        x = stil_(f, t); y_ = np.mean([stil_(f, t - j / 60) for j in range(1, 7)]); pn.append((nv, x, float(np.clip((x - y_) / 260, -.24, .24))))
    return saml(M, S, B, X_[0], X_[1], LYS(t), pn, t, X_[2], X_[3])
def riv(t, a, b, i):
    """arket bliver revet af: det øverste ryger op mod højre, og et rent ark ligger nedenunder"""
    k = d_(t, a, b); M = KAMERA(t); I0 = raat(t, OF[i] + SID[i]['v'] * (t - SID[i]['a']), {i}, M); I1 = raat(t, float(OF[i + 1]), {i + 1}, M); r = np.random.default_rng(6); n = 90; ys = NAAL - 14 + np.cumsum(r.standard_normal(n)) * 5; ys = ys - np.linspace(ys[0], ys[-1], n) + NAAL - 16; xs = np.linspace(-60, 1140, n)
    e = k ** 1.7; dx, dy, ro = 420 * e, -1500 * e, 16 * e; g = np.linspace(0, 1, n); lo = np.clip(k * 2.2 - (1 - g), 0, 1) if True else 0
    G = M @ np.array([[1, 0, dx], [0, 1, dy], [0, 0, 1.]]) @ np.array([[1, 0, 200], [0, 1, 1206], [0, 0, 1.]]) @ np.array([[math.cos(math.radians(ro)), -math.sin(math.radians(ro)), 0], [math.sin(math.radians(ro)), math.cos(math.radians(ro)), 0], [0, 0, 1.]]) @ np.array([[1, 0, -200], [0, 1, -1206], [0, 0, 1.]]) @ np.linalg.inv(M)
    P_ = np.vstack([np.c_[xs, ys], [[1030, ys[-1]], [1030, -400], [50, -400], [50, ys[0]]]]); P_ = P_[(P_[:, 0] >= 50) & (P_[:, 0] <= 1030)]
    def maske(H_, luft=0): q = np.c_[P_[:, 0], P_[:, 1] + luft, np.ones(len(P_))] @ (H_ @ M).T; q = (q[:, :2] / q[:, 2:] * 8).astype(np.int32); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 3); return m.astype(f32) / 255
    m0, m1 = maske(G, -7), maske(G); W0 = cv2.warpPerspective(I0, G, (W, H), flags=cv2.INTER_LINEAR); sh = cv2.GaussianBlur(np.roll(m1, (26, 22), (0, 1)), (0, 0), 20)[..., None]; I = I1 * (1 - .6 * sh * (1 - k * .4)); kant = np.clip(m1 - m0, 0, 1)[..., None]; I = I * (1 - m1[..., None]) + W0 * m0[..., None] + kant * f32((.95, .86, .70)) * .85; return I
@functools.lru_cache(None)
def _note(s, st=33):
    f = fnt('inter', st); b = f.measureText(s); S = skia.Surface(int(b) + 72, 76); c = S.getCanvas(); c.clear(0); c.drawRoundRect(skia.Rect(3, 3, b + 69, 73), 19, 19, skia.Paint(AntiAlias=True, Color=0xEE0E0E0E)); c.drawString(s, 36, 49, f, skia.Paint(AntiAlias=True, Color=0xFFF6F6F6)); return S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(f32) / 255
def note(I, s, t, til=4.0, y=1232):
    """den sorte note de første fire sekunder. Smal nok til, at pennene kan ses på hver side"""
    a = 1 - d_(t, til - .3, til) if t < til else d_(t, DUR - .2, DUR)
    if a <= 0: return I
    q = _note(s); h, w = q.shape[:2]; x = (W - w) // 2; U = I[y:y + h, x:x + w]; U[:] = U * (1 - q[..., 3:] * a) + q[..., :3] * a; return I
def billede(n):
    t = n / FPS; I = None
    for i, q in enumerate(SID):
        if 'riv' in q and q['riv'][0] < t < q['riv'][1]: I = riv(t, *q['riv'], i)
    if I is None: I = raat(t)
    B = Y.fremkald(I, t, eks=float(os.environ.get('EKS', '1.05')), gloed=.07 + .09 * d_(t, 37.8, 38.) * (1 - d_(t, 40.3, 40.45)), graense=1.05, korn=.032, vig=.62, sort=.014, tone=((.004, .002, -.004), (.004, .0, -.008)), maet=1.04)
    B = np.clip(B, 0, 1); B = B * .55 + .45 * B * B * (3 - 2 * B)
    B = note(B, 'POV: hendes kæreste har en løgnedetektor', t); return Y.vandmaerke(B)
if __name__ == '__main__':
    A = sys.argv[1:]
    if A[0] == 'stil':
        os.makedirs(A[1], exist_ok=True)
        for n in A[2:]: I = billede(int(n)); cv2.imwrite(os.path.join(A[1], '%04d.jpg' % int(n)), cv2.resize((np.clip(I, 0, 1)[..., ::-1] * 255).astype(np.uint8), (540, 960), interpolation=cv2.INTER_AREA), [1, 92])
    elif A[0] == 'stor': Y.gem(billede(int(A[2])), A[1])
    elif A[0] == 'del':
        a, b = int(A[1]), int(A[2]); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', A[3]], stdin=subprocess.PIPE)
        for n in range(a, b): p.stdin.write((np.clip(billede(n), 0, 1) * 255 + .5).astype(np.uint8).tobytes())
        p.stdin.close(); assert p.wait() == 0

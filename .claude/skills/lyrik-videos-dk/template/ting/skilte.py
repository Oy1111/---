"""Skilte, der kommer op præcis på ordet: butikker, bydele, gader, vejskilte, stationer, neon. Altid med de ægte logoer.

    im = skilte.butik('LIDL')                         billedet af skiltet: LIDL, NETTO, REMA 1000, FØTEX, BILKA, ALDI, 7-ELEVEN, SHELL, DANSKE BANK ...
                                                      Alle navne i maerker.BIB virker. Findes butikken ikke: python3 stile/logo.py find "navn"
    im = skilte.andet('KIOSKEN', '#0a4da0', '#fff')    et sted, der ikke er et mærke
    skilte.paa_pind(c, im, x, bund, 430, t, t0)        skyder op på en pind på 0,17 s og bliver stående (R10)
    skilte.klik_paa(c, im, x, y, b, t, t0, ned=(x2, y2, .55, -7))   toner ind på 0,1 s, gribes og slippes længere nede (R5)
    skilte.neon(c, 'KIOSK', x, y, 210, t, t0)          rør, der blinker og tændes
Nørrebro: byskilt('NØRREBRO') er det gule fra R5, gadeskilt('Nørrebrogade') emaljen fra København, station('Nørrebro') S-togets, byzone('Vollsmose') det hvide med byens omrids, vejskilt('E47', 'Nørrebro 47') motorvejen."""
from maerker import *
from maerker import _flad, _fl

def _kant(c, w, h, r, f): c.drawRoundRect(rekt(0, 0, w, h), r, r, P(f))
def _lys(c, w, h, r=0, a=.10):
    """svag glans, så skiltet ligner en plade og ikke en flad farve"""
    p = forloeb((0, 0), (w * .5, h), [(1, 1, 1, a * 1.6), (1, 1, 1, 0), (0, 0, 0, a)]); c.drawRoundRect(rekt(0, 0, w, h), r, r, p)
def _saet(c, navn, x, y, b, farve=None): c.save(); c.translate(x - b / 2, y - b * hoejde(navn) / 2); c.scale(b / 1000., b / 1000.); _flad(c, navn, farve); c.restore()
def _kasse(c, w, h, r, f):
    """lyskasse: metalramme, plade og et svagt lys indefra"""
    c.drawRoundRect(rekt(0, 0, w, h), r + 8, r + 8, forloeb((0, 0), (0, h), ['#dfe3e6', '#8d949a', '#c3c8cc'])); c.drawRoundRect(rekt(9, 9, w - 18, h - 18), r, r, P(f)); p = P('#ffffff'); p.setShader(skia.GradientShader.MakeRadial(skia.Point(w / 2, h / 2), max(w, h) * .62, [far('#ffffff', .22).toColor(), far('#ffffff', 0).toColor()])); c.drawRoundRect(rekt(9, 9, w - 18, h - 18), r, r, p)
def hund(c, x, y, k=1., f='#111111', kurv='#fad85b'): c.save(); c.translate(x, y); c.scale(k * .25, k * .25); [c.drawPath(svgsti(z[0], len(z) > 2), P(f if i == 1 else kurv)) for i, z in enumerate(BIB['netto-hund']['lag'][1:])]; c.restore()
def _stog(c):
    q = sti(*[(300 + 268 * math.cos(math.radians(a)), 300 + 268 * math.sin(math.radians(a))) for a in range(0, 360, 60)]); c.drawPath(q, P('#c8102e')); c.drawPath(q, P('#c8102e', streg=30)); tekst(c, 'S', 300, 452, 'blok', 430, P((1, 1, 1)))
# navn: (logo, pladens farve, bredde, højde, hjørne, logoets bredde i procent). None som farve = logoet fylder hele pladen
_BUTIK = {'LIDL': ('lidl', None, 600, 600, 8, 100), 'ALDI': ('aldi', '#ffffff', 560, 580, 20, 80), 'FØTEX': ('foetex', None, 600, 600, 8, 100), 'BILKA': ('bilka', None, 900, 353, 8, 100), 'REMA 1000': ('rema-1000', '#ffffff', 600, 600, 20, 74), '7-ELEVEN': ('7-eleven', '#ffffff', 540, 660, 26, 78), 'SHELL': ('shell', '#ffffff', 600, 590, 26, 80), 'CIRCLE K': ('circle-k', '#ffffff', 600, 600, 26, 82), "MCDONALD'S": ('mcdonalds', '#c8102e', 620, 580, 30, 76), 'JYSK': ('jysk', None, 860, 393, 8, 100), 'SPAR': ('spar', None, 1100, 172, 6, 100), 'MENY': ('meny', '#ffffff', 900, 420, 14, 90), 'IKEA': ('ikea', '#ffdb00', 900, 420, 10, 86), 'DANSKE BANK': ('danske-bank', '#002346', 1000, 250, 14, 80), 'NORDEA': ('nordea', None, 600, 600, 8, 100), 'JYSKE BANK': ('jyske-bank', '#ffffff', 600, 600, 26, 72), 'MATAS': ('matas', '#ffffff', 900, 330, 12, 78), 'ELGIGANTEN': ('elgiganten', '#ffffff', 1000, 330, 12, 84), 'STARBUCKS': ('starbucks', '#ffffff', 600, 600, 300, 90), 'CHRISTIANIA': ('christiania', None, 600, 600, 8, 100)}
@functools.lru_cache(None)
def butik(navn, s=1.5):
    """skiltet med det ægte logo. Ukendte navne slås op i biblioteket og får en plade, der passer til logoets farver"""
    N = navn.upper()
    if N == 'S-TOG': return flade(600, 600, _stog, s)
    if N == 'NETTO':
        def g(c): _kasse(c, 960, 380, 10, '#fad12e'); c.save(); c.translate(40, 24); c.scale(.332, .332); [c.drawPath(svgsti(z[0], len(z) > 2), P('#fad12e' if z[1] != '#242424' else z[1])) for z in BIB['netto-hund']['lag']]; c.restore(); _saet(c, 'netto-ord', 640, 190, 520, '#111111'); _lys(c, 960, 380, 10, .06)
        return flade(960, 380, g, s)
    if N == 'REMA 1000':
        def g(c): _kasse(c, 640, 760, 20, '#ffffff'); _saet(c, 'rema-1000', 320, 296, 460); tekst(c, 'REMA 1000', 320, 668, 'blok', 98, P('#0b4ea2'), -.03); _lys(c, 640, 760, 20, .06)
        return flade(640, 760, g, s)
    if N in _BUTIK: l, f, w, h, r, p = _BUTIK[N]
    else:
        l = navn.lower().replace(' ', '-').replace('æ', 'ae').replace('ø', 'oe').replace('å', 'aa').replace("'", ''); assert l in BIB, navn + ' findes ikke i biblioteket. Prøv: python3 stile/logo.py find "%s", eller skilte.andet()' % navn
        hl = hoejde(l); L = [lum(_fl(z[1])) for z in BIB[l]['lag']]; f = '#15171c' if np.mean(L) > .72 else '#ffffff'; w = 600 if hl > .6 else 900; b_ = w * .8 if hl <= 1 else w * .8 / hl; h = int(max(b_ * hl + .22 * w, .30 * w)); r, p = 22, 100 * b_ / w
    def g(c):
        if f is None: c.save(); c.clipPath(rund(0, 0, w, h, r), True); c.scale(w / 1000., h / (1000. * hoejde(l))); _flad(c, l); c.restore(); c.drawPath(rund(4, 4, w - 8, h - 8, r), P('#dfe3e6', .9, streg=8))
        else: _kasse(c, w, h, r, f); _saet(c, l, w / 2, h / 2, w * p / 100., '#ffffff' if l == 'danske-bank' else None)
        _lys(c, w, h, r, .06)
    return flade(w, h, g, s)
@functools.lru_cache(None)
def station(navn, s=1.5):
    """stationsskiltet: S-togets røde S og navnet i hvidt på blåt"""
    st = 150; w = int(bredde(navn, 'let', st) + 360); h = 250
    def g(c): _kant(c, w, h, 12, '#dfe3e6'); c.drawRoundRect(rekt(8, 8, w - 16, h - 16), 7, 7, P('#12275c')); c.save(); c.translate(42, 38); c.scale(.29, .29); _stog(c); c.restore(); tekst(c, navn, 262, 178, 'let', st, P('#ffffff'), just='v'); _lys(c, w, h, 12, .06)
    return flade(w, h, g, s)
@functools.lru_cache(None)
def andet(navn, bund='#0a4da0', skrift_='#ffffff', n='blok', w=760, h=330, r=22, s=1.5):
    """enhver anden butik: navnet i butikkens farver"""
    def g(c): _kant(c, w, h, r, bund); st = pas(navn, n, w - 90, h * .52); tekst(c, navn, w / 2, h / 2 + st * .36, n, st, P(skrift_)); _lys(c, w, h, r)
    return flade(w, h, g, s)

@functools.lru_cache(None)
def byskilt(navn, bund='#ffc400', blaek='#111111', s=1.5):
    """gult skilt med sort kant og fed skrift, som NØRREBRO i R5"""
    st = 190; w = int(bredde(navn, 'halvsmal', st, .015) + 130); h = 286
    def g(c): _kant(c, w, h, 26, blaek); c.drawRoundRect(rekt(9, 9, w - 18, h - 18), 19, 19, P(bund)); c.drawRoundRect(rekt(20, 20, w - 40, h - 40), 11, 11, P(blaek, streg=5)); tekst(c, navn, w / 2, 208, 'halvsmal', st, P(blaek), .015); _lys(c, w, h, 26, .07)
    return flade(w, h, g, s)
@functools.lru_cache(None)
def gadeskilt(navn, s=1.5):
    """mørkeblå emalje med hvid skrift og to skruer, som på husene i København"""
    st = 150; w = int(bredde(navn, 'skilt', st, .02) + 170); h = 250
    def g(c):
        _kant(c, w, h, 14, '#f3f1ea'); c.drawRoundRect(rekt(11, 11, w - 22, h - 22), 8, 8, forloeb((0, 0), (0, h), ['#16306e', '#0f2354'])); tekst(c, navn, w / 2, 178, 'skilt', st, P('#f6f4ee'), .02)
        for x in (32, w - 32): c.drawCircle(x, h / 2, 8, P('#c9c6bc')); c.drawCircle(x, h / 2, 8, P('#5b5a55', streg=1.5)); c.drawLine(x - 5, h / 2 - 3, x + 5, h / 2 + 3, P('#5b5a55', streg=2))
        r = R_(len(navn)); [c.drawCircle(r.uniform(12, w - 12), r.choice([13, h - 13]) + r.uniform(-4, 4), r.uniform(1.5, 5), P('#6b4a33', .75)) for _ in range(9)]; _lys(c, w, h, 14)                                   # små afslag i emaljen
    return flade(w, h, g, s)
@functools.lru_cache(None)
def byzone(navn, s=1.5):
    """det hvide byskilt med omridset af en by"""
    w, h = 860, 520
    def g(c):
        _kant(c, w, h, 30, '#f7f7f4'); c.drawRoundRect(rekt(12, 12, w - 24, h - 24), 22, 22, P('#101010', streg=9)); st = pas(navn, 'skilt', w - 110, 170); tekst(c, navn, w / 2, 440, 'skilt', st, P('#101010'))
        c.save(); c.translate(130, 262); K = P('#101010'); c.drawRect(rekt(0, -84, 92, 84), K); c.drawPath(sti((-12, -84), (46, -134), (104, -84)), K); c.drawRect(rekt(110, -150, 104, 150), K); c.drawRect(rekt(232, -112, 82, 112), K); c.drawPath(sti((222, -112), (273, -152), (324, -112)), K)
        c.drawRect(rekt(334, -96, 58, 96), K); c.drawPath(sti((334, -96), (363, -204), (392, -96)), K); c.drawRect(rekt(404, -170, 92, 170), K); c.drawRect(rekt(508, -76, 92, 76), K); c.drawPath(sti((498, -76), (554, -118), (610, -76)), K); H_ = P('#f7f7f4')
        for bx, by, nx, ny in ((124, -134, 3, 5), (418, -152, 3, 5)): [c.drawRect(rekt(bx + i * 27, by + j * 26, 15, 15), H_) for i in range(nx) for j in range(ny)]
        c.drawRect(rekt(34, -34, 24, 34), H_); c.drawRect(rekt(260, -40, 26, 40), H_); c.restore(); _lys(c, w, h, 30, .05)
    return flade(w, h, g, s)
@functools.lru_cache(None)
def vejskilt(e='E47', *linjer, bund='#0a4f9e', s=1.5):
    """motorvejsskilt: grønt E-nummer og hvide linjer. Tallet i sangen kan være nummeret (U1: 47)"""
    n = max(1, len(linjer)); w = int(max([300] + [bredde(q, 'skilt', 118) for q in linjer]) + 250); h = 190 + 132 * n
    def g(c):
        _kant(c, w, h, 26, '#f4f4f2'); c.drawRoundRect(rekt(9, 9, w - 18, h - 18), 18, 18, P(bund)); eb = bredde(e, 'halvsmal', 104) + 60; c.drawRoundRect(rekt(46, 40, eb, 118), 14, 14, P('#f4f4f2')); c.drawRoundRect(rekt(52, 46, eb - 12, 106), 10, 10, P('#00843d')); tekst(c, e, 46 + eb / 2, 136, 'halvsmal', 104, P((1, 1, 1)))
        [tekst(c, q, 52, 262 + 132 * i, 'skilt', 118, P((1, 1, 1)), just='v') for i, q in enumerate(linjer)]; c.save(); c.translate(w - 92, h - 100); W_ = P((1, 1, 1)); c.drawPath(sti((0, -78), (46, -24), (17, -24), (17, 56), (-17, 56), (-17, -24), (-46, -24)), W_); c.restore(); _lys(c, w, h, 26)
    return flade(w, h, g, s)

# ---------- bevægelserne ----------
def paa_pind(c, im, x, bund, b, t, t0, op=520., hv=.17, t1=None, pind=(.72, .55, .36), kant=True, side=1):
    """skiltet skyder op bag noget (tegn muren bagefter). bund = hvor pinden forsvinder, op = hvor højt midten når, t1 = når det dykker ned igen"""
    if t < t0 - .04: return
    k = min(1.05, ud((t - t0 + .04) / (hv + .04)) * 1.05 if t < t0 + hv else 1 + .05 * math.exp(-9 * (t - t0 - hv)) * math.cos(14 * (t - t0 - hv))); 
    if t1 is not None and t > t1: k *= 1 - ind((t - t1) / .22)
    if k <= 0: return
    h = b * im.height() / im.width(); y = bund + h / 2 + 30 - (op + h / 2 + 30) * k; c.save(); c.translate(x, bund + 260); c.rotate(side * (2.2 + sving(t - t0 - hv * .6, 7.5, 2.1, 3.4))); c.translate(-x, -(bund + 260))
    q = rekt(x - 13, y, 26, bund + 300 - y); c.drawRect(rekt(x - 4, y + 10, 30, bund + 300 - y), P((0, 0, 0), .28, slor=9)); c.drawRect(q, forloeb((x - 13, 0), (x + 13, 0), [pind, [v * .72 for v in pind]])); r = R_(int(x)); [c.drawLine(x - 9 + i * 6, y, x - 9 + i * 6 + r.uniform(-2, 2), bund + 300, P([v * .55 for v in pind], .5, streg=1.4)) for i in range(4)]
    laeg(c, _hvidkant(im) if kant else im, x, y, b * (1 + (20. / im.width() if kant else 0)), skygge=(9, 12, 9, .42)); [c.drawCircle(x, y + d * (h / 2 - 15), 5, P('#d9d9d9')) or c.drawCircle(x, y + d * (h / 2 - 15), 5, P((0, 0, 0), .5, streg=1.2)) for d in (-1, 1)]; c.restore()
@functools.lru_cache(64)
def _hvidkant(im): return omrids(im, 9)
def klik_paa(c, im, x, y, b, t, t0, ned=None, t_ned=.55, rot=0.):
    """toner ind på 0,1 s med en gul klik-ring. ned = (x, y, skala, vinkel): gribes og slippes dér, og så bliver det liggende"""
    if t < t0 - .1: return
    k = del_(t, t0 - .1, t0); q = blod(del_(t, t0 + t_ned, t0 + t_ned + .28)) if ned else 0; st = (1.18 - .18 * ud(k)) * lin(1, ned[2] if ned else 1, q); xx, yy, r = lin(x, ned[0], q) if ned else x, lin(y, ned[1], q) - 90 * math.sin(math.pi * q) if ned else y, lin(rot, ned[3], q) if ned else rot
    laeg(c, im, xx, yy, b * st, r, a=k, skygge=(6 + 14 * math.sin(math.pi * q), 9 + 20 * math.sin(math.pi * q), 7 + 10 * math.sin(math.pi * q), .38)); u = del_(t, t0, t0 + .28)
    if 0 < u < 1: c.drawCircle(x + b * .30, y + 40, 20 + 95 * ud(u), P('#ffd21f', 1 - u, streg=9 * (1 - u) + 1))
def neon(c, s, x, y, st, t, t0=0., farve=(1, .22, .30), n='let', taendt=None):
    """neonrør: glasset ses slukket, blinker tre gange og tændes. taendt = 0-1 styrer det selv"""
    q = skia.Path(tekststi(s, x, y, n, st)); q = skia.Simplify(q) or q; dt = t - t0; on = taendt if taendt is not None else 0. if dt < 0 else [1, .1, .85, .15, 1][min(4, int(dt / .055))] if dt < .275 else 1 - .06 * (math.sin(t * 61) > .93)
    c.drawPath(q, P((.45, .42, .42), .55, streg=st * .045)); c.drawPath(q, P((.9, .9, .9), .25, streg=st * .012))
    if on > .02: [c.drawPath(q, P(farve, on * a, streg=b * st, slor=sl * st, bm=BM.kPlus)) for a, b, sl in ((.42, .12, .16), (.55, .08, .055))]; c.drawPath(q, P(farve, on, streg=st * .042, slor=st * .006, bm=BM.kPlus)); c.drawPath(q, P([min(1, v + .72) for v in rgb(farve)], on, streg=st * .018, slor=st * .004))
if __name__ == '__main__':
    S = skia.Surface(2160, 1500); c = S.getCanvas(); c.clear(far('#b9b3a6').toColor())
    for i, n in enumerate(_BUTIK): laeg(c, butik(n), 200 + i * 350, 200, 300 if n not in ('ALDI', '7-ELEVEN') else 250, skygge=(6, 8, 6, .4))
    laeg(c, andet('REMA 1000'), 230, 480, 380, skygge=(6, 8, 6, .4)); laeg(c, byskilt('NØRREBRO'), 760, 480, 540, skygge=(6, 8, 6, .4)); laeg(c, gadeskilt('Blågårdsgade'), 1430, 480, 600, skygge=(6, 8, 6, .4)); laeg(c, byzone('Vollsmose'), 1950, 500, 340, skygge=(6, 8, 6, .4)); laeg(c, vejskilt('E47', 'Nørrebro 47', 'Centrum'), 330, 860, 520, skygge=(6, 8, 6, .4))
    [paa_pind(c, butik(n), 850 + i * 330, 1330, 280, .1 + i * .06, 0.) for i, n in enumerate(('LIDL', 'NETTO', 'ALDI', '7-ELEVEN'))]; c.drawRect(rekt(0, 1330, 2160, 170), P('#6b3a2c')); c.drawRect(rekt(20, 1050, 640, 260), P('#14121a')); neon(c, 'KIOSK', 340, 1240, 190, 1.); import sys; S.makeImageSnapshot().save(sys.argv[1] if len(sys.argv) > 1 else 'skilte.png')

"""Skilte, der kommer op præcis på ordet: butikker, bydele, gader, vejskilte, neon.

    im = skilte.butik('LIDL')                         billedet af skiltet (også NETTO, ALDI, 7-ELEVEN, FAKTA, S-TOG)
    im = skilte.andet('REMA 1000', '#0a4da0', '#fff')  enhver anden butik
    skilte.paa_pind(c, im, x, bund, 430, t, t0)        skyder op på en pind på 0,17 s og bliver stående (R10)
    skilte.klik_paa(c, im, x, y, b, t, t0, ned=(x2, y2, .55, -7))   toner ind på 0,1 s, gribes og slippes længere nede (R5)
    skilte.neon(c, 'KIOSK', x, y, 210, t, t0)          rør, der blinker og tændes
byskilt('NØRREBRO') er det gule fra R5, gadeskilt('Blågårdsgade') emaljen fra København, byzone('Vollsmose') det hvide med byens omrids, vejskilt('E47', 'Nørrebro 47') motorvejen."""
from faelles import *

def _kant(c, w, h, r, f): c.drawRoundRect(rekt(0, 0, w, h), r, r, P(f))
def _lys(c, w, h, r=0, a=.10):
    """svag glans, så skiltet ligner en plade og ikke en flad farve"""
    p = forloeb((0, 0), (w * .5, h), [(1, 1, 1, a * 1.6), (1, 1, 1, 0), (0, 0, 0, a)]); c.drawRoundRect(rekt(0, 0, w, h), r, r, p)
def _lidl(c):
    b, g, r = '#0050aa', '#fff000', '#e60a14'; _kant(c, 600, 600, 10, b); c.drawCircle(300, 300, 283, P(r)); c.drawCircle(300, 300, 262, P(g)); B = P(b)
    c.drawPath(sti((78, 214), (142, 214), (142, 336), (216, 336), (216, 388), (78, 388)), B)                                      # L
    c.save(); c.translate(258, 300); c.skew(-.24, 0); c.drawRect(rekt(-27, -44, 56, 132), P(r)); c.drawRoundRect(rekt(-29, -114, 58, 50), 8, 8, P(r)); c.restore()   # i, rødt og skråt
    q = skia.Path(); q.addOval(rekt(306, 250, 118, 142)); c.drawPath(q, B); c.drawOval(rekt(348, 290, 40, 62), P(g)); c.drawRect(rekt(384, 196, 56, 192), B)          # d
    c.drawRect(rekt(462, 196, 58, 192), B)                                                                                        # l
def hund(c, x, y, k=1., f=(.05, .05, .05), kurv='#ffd400'):
    """den sorte hund med kurven"""
    c.save(); c.translate(x, y); c.scale(k, k)
    c.drawPath(sti((262, 22), (274, 40, 262, 74, 252, 92), (264, 120), (250, 160, 240, 176, 238, 206), (240, 218), (192, 218), (192, 208), (208, 200, 206, 190, 204, 178), (170, 184, 140, 184, 110, 176), (104, 206), (104, 218), (58, 218), (58, 208), (74, 204),
                   (72, 156), (58, 144, 56, 136, 54, 126), (40, 142, 26, 134, 16, 112), (4, 104, 2, 94, 12, 90), (30, 84, 42, 72, 52, 60), (56, 40), (64, 14), (80, 40), (88, 44), (100, 8), (112, 46), (120, 62, 136, 70, 160, 72), (232, 72), (238, 56, 244, 34, 262, 22)), P(f))
    c.drawPath(sti((16, 112), (0, 150), (52, 150), (44, 122), luk=False), P(f, streg=5)); c.drawPath(sti((-4, 150), (58, 150), (50, 194), (4, 194)), P(f)); 
    for i in range(3): c.drawLine(2 + i, 162 + i * 11, 52 - i, 162 + i * 11, P(kurv, streg=3))
    c.drawCircle(50, 78, 4.5, P(kurv)); c.restore()
def _netto(c): _kant(c, 860, 400, 12, '#ffd900'); hund(c, 46, 92, .98, kurv='#ffd900'); tekst(c, 'NETTO', 576, 254, 'blok', 142, P('#0c0c0c'), -.04)
def _aldi(c):
    _kant(c, 520, 620, 64, '#d5001c'); c.drawRoundRect(rekt(24, 24, 472, 572), 48, 48, P('#ffffff')); c.save(); c.clipPath(rund(36, 36, 448, 548, 40), doAntiAlias=True); c.drawRect(rekt(0, 0, 520, 620), forloeb((0, 0), (0, 620), ['#0a1e78', '#04104e']))
    for i in range(5):                                                                                                             # A'et af striber
        f = [lin(a, b, i / 4) for a, b in zip((.62, .93, 1), (.10, .52, .86))]; x = 116 + i * 40; c.drawPath(sti((x + 88, 92), (x + 118, 92), (x + 26, 404), (x - 6, 404)), P(f))
    c.drawPath(sti((318, 92), (352, 92), (428, 404), (366, 404)), P((1, 1, 1))); tekst(c, 'ALDI', 260, 548, 'blok', 126, P((1, 1, 1)), .02); c.restore()
def _syv(c):
    _kant(c, 560, 600, 26, '#ffffff'); c.drawPath(sti((52, 44), (508, 44), (470, 556), (90, 556)), P('#0a7a4b', streg=26)); c.save(); c.clipPath(sti((60, 52), (500, 52), (464, 548), (96, 548)), doAntiAlias=True)
    c.drawPath(sti((132, 96), (436, 96), (436, 176), (132, 176)), P('#f58220')); c.drawPath(sti((436, 176), (322, 176), (250, 300, 226, 400, 222, 520), (322, 520), (326, 410, 360, 300, 436, 176)), P('#ee2737')); c.restore()
    c.drawRect(rekt(84, 268, 392, 104), P('#ffffff')); tekst(c, 'ELEVEn', 280, 348, 'blok', 80, P('#0a7a4b'), -.01)
def _fakta(c): _kant(c, 760, 330, 40, '#d5121e'); tekst(c, 'fakta', 380, 232, 'blok', 210, P((1, 1, 1)), -.04)
def _stog(c):
    q = sti(*[(300 + 268 * math.cos(math.radians(a)), 300 + 268 * math.sin(math.radians(a))) for a in range(0, 360, 60)]); c.drawPath(q, P('#c8102e')); c.drawPath(q, P('#c8102e', streg=30)); tekst(c, 'S', 300, 452, 'blok', 430, P((1, 1, 1)))
_BUTIK = {'LIDL': (_lidl, 600, 600), 'NETTO': (_netto, 860, 400), 'ALDI': (_aldi, 520, 620), '7-ELEVEN': (_syv, 560, 600), 'FAKTA': (_fakta, 760, 330), 'S-TOG': (_stog, 600, 600)}
@functools.lru_cache(None)
def butik(navn, s=1.5):
    f, w, h = _BUTIK[navn.upper()]
    def g(c): f(c); (_lys(c, w, h, {'ALDI': 64, 'FAKTA': 40, '7-ELEVEN': 26}.get(navn.upper(), 10)) if navn.upper() != 'S-TOG' else 0)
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
    laeg(c, _hvidkant(im) if kant else im, x, y, b * (1 + (20. / im.width() if kant else 0)), skygge=(9, 12, 9, .42)); [c.drawCircle(x + d, y - h * .32, 5, P('#d9d9d9')) or c.drawCircle(x + d, y - h * .32, 5, P((0, 0, 0), .5, streg=1.2)) for d in (-7, 7)]; c.restore()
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

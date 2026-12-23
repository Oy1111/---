"""Rigtige telefonskærme til udklip.iphone(): alle tegner på 402 x 872 punkter, t = sekunder siden skærmen kom frem.

    udklip.iphone(c, 540, 960, 1500, lambda c, w, h: skaerme.mobilepay(c, w, h, 1000, 'Mor', t))
    laas(…, '23:45', [(0.4, 'instagram', 'Instagram', 'hun likede dit billede'), …])     låseskærm med notifikationer, der falder ned
    sms(…, 'Bror', [(0, 'dem', 'hvor er du?'), (.8, 'mig', 'nørrebro')], t)               beskeder, der popper op på ordet
    opkald(…, 'Ukendt nummer', t)          mobilepay(…, 1000, 'Mor', t)          danskebank(…, 42.50, t)
    instagram(…, 'navn', billede, t)       spotify(…, cover, 'Titel', 'Kunstner', t)"""
from maerker import *
from maerker import _flad, _fl, _lys
import maerker
_kr = lambda v: ('%s' % format(float(v), ',.2f')).replace(',', 'x').replace('.', ',').replace('x', '.')
def _bund(c, w, h, f): c.drawRect(rekt(0, 0, w, h), P(f) if isinstance(f, str) else forloeb((0, 0), (0, h), f))
def status(c, w, ur='23:45', f='#ffffff'):
    tekst(c, ur, 66, 44, 'let', 17, P(f)); x = w - 104
    for i in range(4): c.drawPath(rund(x + i * 5, 41 - i * 2.6, 3.4, 3.6 + i * 2.6, 1), P(f))
    for i in range(3): c.drawArc(rekt(x + 34 - 4 - i * 4, 43 - 4 - i * 4, 8 + i * 8, 8 + i * 8), -135, 90, False, P(f, 1, streg=2.6 if i else 4))
    c.drawPath(rund(x + 50, 32, 25, 12, 3.8), P(f, .45, streg=1.1)); c.drawPath(rund(x + 52, 34, 17, 8, 2.2), P(f)); c.drawPath(rund(x + 76.2, 35.6, 1.6, 4.6, .8), P(f, .5))
def _hjem(c, w, h, f='#ffffff'): c.drawPath(rund(w / 2 - 69, h - 13, 138, 5, 2.5), P(f, .9))
def _rundt(c, navn, x, y, r, f=('#8f96a6', '#6a7183')): c.drawCircle(x, y, r, forloeb((x, y - r), (x, y + r), list(f))); s = ''.join(q[0] for q in navn.split()[:2]).upper(); tekst(c, s, x, y + r * .30, 'let', r * .82, P('#ffffff'))
def _app(c, navn, x, y, b):
    """app-ikon med mærkets eget logo"""
    c.save(); c.clipPath(rund(x, y, b, b, b * .225), True)
    if navn in ('sms', 'opkald'): c.drawRect(rekt(x, y, b, b), forloeb((x, y), (x, y + b), ['#5df777', '#0dbd28'])); c.drawOval(rekt(x + b * .16, y + b * .20, b * .68, b * .54), P('#ffffff')); c.drawPath(sti((x + b * .26, y + b * .62), (x + b * .20, y + b * .84), (x + b * .46, y + b * .72)), P('#ffffff'))
    else:
        L = BIB[navn]; hl = L['h']; hel = abs(hl - 1) < .06; f0 = _fl(L['lag'][0][1]); c.drawRect(rekt(x, y, b, b), P('#ffffff' if lum(f0) < .93 or hel else '#111111')); bb = b if hel and navn in ('instagram', 'mobilepay', 'dankort', 'facebook') else b * .74 / max(1, hl); c.translate(x + b / 2 - bb / 2, y + b / 2 - bb * hl / 2); c.scale(bb / 1000., bb / 1000.); _flad(c, navn)
    c.restore()
def linjer(s, n, st, maks):
    U = ['']
    for o in s.split(): U = U[:-1] + [(U[-1] + ' ' + o).strip()] if bredde((U[-1] + ' ' + o).strip(), n, st) <= maks else U + [o]
    return U
def laas(c, w, h, ur='23:45', beskeder=(), t=9., dato='onsdag 23. december', bund=None):
    """låseskærmen. beskeder = [(tid, logo eller 'sms', overskrift, tekst)]. bund = None beholder telefonens eget billede"""
    if bund: _bund(c, w, h, bund)
    c.drawRect(rekt(0, 0, w, h), P('#000000', .16)); status(c, w, '')
    tekst(c, dato, w / 2, 118, 'let', 21, P('#ffffff', .92)); tekst(c, ur, w / 2, 212, 'let', 98, P('#ffffff')); y = h - 110; B = [q for q in beskeder if t >= q[0]]
    for i, (t0, app, o, s) in enumerate(reversed(B)):
        k = ud((t - t0) / .28); L = linjer(s, 'let', 15.5, w - 112)[:3]; hh = 46 + 20 * len(L); y -= (hh + 9) * k; sk = lin(.86, 1, fjeder((t - t0) / .5)); c.save(); c.translate(w / 2, y + hh / 2); c.scale(sk, sk); c.translate(-w / 2, -y - hh / 2); c.drawPath(rund(10, y, w - 20, hh, 23), P('#e9e4ea', .80 * k)); _app(c, app, 23, y + 13, 38); tekst(c, o, 73, y + 27, 'let', 15.5, P('#14141a', k), just='v'); tekst(c, 'nu', w - 28, y + 26, 'let', 12.5, P('#4c4a55', k), just='h'); [tekst(c, l, 73, y + 47 + j * 20, 'let', 15.5, P('#26252d', k), just='v') for j, l in enumerate(L)]; c.restore()
    _hjem(c, w, h)
def sms(c, w, h, navn, besked, t=99., ur='23:45', mork=True, skriver=None):
    """beskeder: [(tid, 'mig' eller 'dem', tekst)]. skriver = (fra, til): tre prikker, der hopper"""
    bg, fg, bo = ('#000000', '#ffffff', '#26262a') if mork else ('#ffffff', '#0b0b0d', '#e9e9eb'); _bund(c, w, h, bg); B = [q for q in besked if t >= q[0]]; M = []; y = 0
    for t0, hvem, s in B: L = linjer(s, 'let', 19, 236); bw = max(bredde(l, 'let', 19) for l in L) + 30; hh = 18 + 24 * len(L); M.append((t0, hvem, L, bw, hh, y)); y += hh + 9
    if skriver and skriver[0] <= t < skriver[1]: M.append((skriver[0], 'dem', None, 68, 42, y)); y += 51
    op = max(0, y - (h - 292)); op0 = max(0, (y - M[-1][4] - 9) - (h - 292)) if M else 0; op = lin(op0, op, ud((t - M[-1][0]) / .25)) if M else 0
    c.save(); c.clipRect(rekt(0, 150, w, h - 240)); c.translate(0, 166 - op)
    for t0, hvem, L, bw, hh, y in M:
        mig = hvem == 'mig'; k = fjeder((t - t0) / .42, .10); x = w - 16 - bw if mig else 16; ax = w - 16 if mig else 16; c.save(); c.translate(ax, y + hh); c.scale(max(.01, k), max(.01, k)); c.translate(-ax, -y - hh); f = '#1f8bff' if mig else bo; c.drawPath(rund(x, y, bw, hh, 20), P(f)); q = sti((ax - 18, y + hh - 16), (ax - 10, y + hh - 4, ax - 3, y + hh, ax + 5, y + hh), (ax - 6, y + hh + 3, ax - 20, y + hh, ax - 24, y + hh - 6)) if mig else sti((ax + 18, y + hh - 16), (ax + 10, y + hh - 4, ax + 3, y + hh, ax - 5, y + hh), (ax + 6, y + hh + 3, ax + 20, y + hh, ax + 24, y + hh - 6)); c.drawPath(q, P(f))
        if L: [tekst(c, l, x + 15, y + 28 + j * 24, 'let', 19, P('#ffffff' if mig else fg), just='v') for j, l in enumerate(L)]
        else: [c.drawCircle(x + 20 + i * 14, y + 21 - 4 * max(0, math.sin((t - i * .16) * 7)), 4.6, P(fg, .55)) for i in range(3)]
        c.restore()
    c.restore(); c.drawRect(rekt(0, 0, w, 150), P('#1a1a1d' if mork else '#f6f6f8')); c.drawLine(0, 150, w, 150, P(fg, .14, streg=.8)); status(c, w, ur, fg); _rundt(c, navn, w / 2, 90, 26); tekst(c, navn, w / 2, 137, 'let', 13.5, P(fg)); c.drawPath(sti((30, 80), (18, 92), (30, 104), luk=False), P('#1f8bff', streg=3)); c.drawRect(rekt(0, h - 90, w, 90), P(bg)); c.drawPath(rund(52, h - 78, w - 68, 38, 19), P(fg, .28, streg=1)); tekst(c, 'iMessage', 70, h - 53, 'let', 16.5, P(fg, .34), just='v'); c.drawCircle(28, h - 59, 16, P(bo)); [c.drawLine(28 - 7 * a, h - 59 - 7 * b, 28 + 7 * a, h - 59 + 7 * b, P(fg, .6, streg=2)) for a, b in ((1, 0), (0, 1))]; _hjem(c, w, h, fg)
def _roer(c, x, y, s, f, v=0.):
    """telefonrøret"""
    c.save(); c.translate(x, y); c.rotate(v); c.scale(s, s); c.drawPath(sti((-15, -3), (-15, -9, 15, -9, 15, -3), (15.5, 1, 14.5, 4.5, 12, 4.5), (7, 4.2), (5.6, 4, 5.4, 2.6, 5.4, .4), (2, -1, -2, -1, -5.4, .4), (-5.4, 2.6, -5.6, 4, -7, 4.2), (-12, 4.5), (-14.5, 4.5, -15.5, 1, -15, -3)), P(f)); c.restore()
def opkald(c, w, h, navn='Ukendt nummer', t=0., under='mobil', bund=('#3c4657', '#1b2029', '#0d0f14')):
    """indgående opkald. Knapperne dirrer, så længe det ringer"""
    _bund(c, w, h, list(bund)); status(c, w); tekst(c, under, w / 2, 128, 'let', 18, P('#ffffff', .72)); tekst(c, navn, w / 2, 172, 'let', pas(navn, 'let', w - 50, 36), P('#ffffff')); r = 3.2 * math.sin(t * 46) * (math.sin(t * 5.2) > 0)
    for i in range(3): k = (t * .8 + i / 3.) % 1; c.drawCircle(w - 88, h - 172, 37 + 40 * k, P('#33d158', .34 * (1 - k), streg=2.4))
    for x, f, v, s in ((88, '#ff3b30', 180, 'Afvis'), (w - 88, '#33d158', -45, 'Svar')): c.drawCircle(x, h - 172, 37, P(f)); _roer(c, x, h - 172 + (2 if v == 180 else 0), 1.35, '#ffffff', (180 if v == 180 else v) + r * 2); tekst(c, s, x, h - 112, 'let', 16, P('#ffffff'))
    _hjem(c, w, h)
def mobilepay(c, w, h, beloeb=1000, navn='Mor', t=9., modtag=True, besked='', tael=.7):
    """MobilePay-kvittering: beløbet tæller op, og fluebenet slår til"""
    _bund(c, w, h, ['#5a78ff', '#4c69f2']); status(c, w); b = 74; c.drawPath(rund(w / 2 - b / 2 - 5, 84 - 5, b + 10, b * hoejde('mobilepay') + 10, 20), P('#ffffff')); c.save(); c.clipPath(rund(w / 2 - b / 2, 84, b, b * hoejde('mobilepay'), 16), True); c.translate(w / 2 - b / 2, 84); c.scale(b / 1000., b / 1000.); _flad(c, 'mobilepay'); c.restore(); tekst(c, 'MobilePay', w / 2, 194, 'let', 21, P('#ffffff'))
    k = ud(t / .32); c.save(); c.translate(0, (1 - k) * 70); c.drawPath(rund(20, 226, w - 40, 414, 28), P('#ffffff', k)); tekst(c, 'Du har modtaget' if modtag else 'Du har sendt', w / 2, 330, 'let', 19, P('#5b6170', k)); v = beloeb * ud(t / tael); s = _kr(v if t < tael else beloeb); tekst(c, s, w / 2, 398, 'sans', pas(s, 'sans', w - 90, 58), P('#1b1f2e', k)); tekst(c, 'kr.', w / 2, 428, 'let', 18, P('#5b6170', k)); c.drawLine(52, 460, w - 52, 460, P('#d9dce6', k, streg=1.2)); _rundt(c, navn, 78, 508, 25, ('#7f93ff', '#4d66e6')); tekst(c, ('Fra ' if modtag else 'Til ') + navn, 118, 505, 'let', 18.5, P('#1b1f2e', k), just='v'); tekst(c, 'i dag kl. 23.45', 118, 528, 'let', 14, P('#7b8192', k), just='v')
    if besked: c.drawPath(rund(46, 558, w - 92, 54, 16), P('#eef1ff', k)); tekst(c, besked, w / 2, 592, 'let', pas(besked, 'let', w - 124, 19), P('#2a3150', k))
    q = fjeder((t - tael) / .5, .2) if t > tael else 0; c.drawCircle(w / 2, 272, 27 * q, P('#19b36b')); kk = del_(t, tael + .1, tael + .3); m = sti((w / 2 - 12, 273), (w / 2 - 3, 282), (w / 2 + 13, 263), luk=False); L = skia.PathMeasure(m, False).getLength(); p = P('#ffffff', streg=5); p.setPathEffect(skia.DashPathEffect.Make([max(.01, L * kk), L + 9], 0)); c.drawPath(m, p) if kk > 0 else None; c.restore(); c.drawPath(rund(36, h - 128, w - 72, 56, 28), P('#ffffff')); tekst(c, 'Færdig', w / 2, h - 93, 'let', 19, P('#4c69f2')); _hjem(c, w, h)
def danskebank(c, w, h, saldo=42.50, t=9., fra=None, konto='Lønkonto', poster=(('Netto', -84.95), ('Shell', -400.), ('MobilePay', 200.), ('Lidl', -61.5))):
    """mobilbanken. Tallet løber fra `fra` til saldoen, og bliver rødt under nul"""
    _bund(c, w, h, '#f3f1ec'); c.drawRect(rekt(0, 0, w, 316), forloeb((0, 0), (0, 316), ['#0b3a63', '#002346'])); status(c, w); b = 172; c.save(); c.translate(w / 2 - b / 2, 84); c.scale(b / 1000., b / 1000.); _flad(c, 'danske-bank', '#ffffff'); c.restore(); v = saldo if fra is None else lin(fra, saldo, ud(t / .9)); tekst(c, konto, w / 2, 176, 'let', 17, P('#bcd3e6')); s = _kr(v); tekst(c, s, w / 2, 230, 'sans', pas(s, 'sans', w - 60, 50), P('#ff8d80' if v < 0 else '#ffffff')); tekst(c, 'Til rådighed · DKK', w / 2, 262, 'let', 14, P('#bcd3e6'))
    for i, (n, q) in enumerate(poster):
        k = ud((t - .12 * i) / .3); y = 336 + i * 92 + (1 - k) * 40; c.drawPath(rund(16, y, w - 32, 80, 16), P('#ffffff', k)); l = n.lower().replace(' ', '-'); l = {'netto': 'netto-hund'}.get(l, l)
        _app(c, l, 30, y + 17, 46) if l in BIB and k > .5 else _rundt(c, n, 53, y + 40, 23); tekst(c, n, 92, y + 38, 'let', 18, P('#14202c', k), just='v'); tekst(c, 'i dag', 92, y + 59, 'let', 13.5, P('#7c8791', k), just='v'); tekst(c, _kr(q), w - 32, y + 47, 'let', 18, P('#117a4c' if q > 0 else '#14202c', k), just='h')
    _hjem(c, w, h, '#14202c')
def _hj(x, y, s): return sti((x, y + s * .92), (x - s * 1.5, y - s * .1, x - s * .95, y - s * 1.12, x, y - s * .38), (x + s * .95, y - s * 1.12, x + s * 1.5, y - s * .1, x, y + s * .92))
def _billede(c, im, x, y, b, h, r=0):
    c.save(); c.clipPath(rund(x, y, b, h, r), True)
    if im is None: c.drawRect(rekt(x, y, b, h), forloeb((x, y), (x + b, y + h), ['#3b4252', '#12151c']))
    else: s = max(b / im.width(), h / im.height()); ww, hh = im.width() * s, im.height() * s; c.drawImageRect(im, rekt(x + b / 2 - ww / 2, y + h / 2 - hh / 2, ww, hh), LIN)
    c.restore()
def instagram(c, w, h, navn='navn', billede=None, t=9., likes=48213, like=.6, tekst_='', sted='Nørrebro, København'):
    """opslag på Instagram. Hjertet slår til ved `like`, og tallet tæller op"""
    _bund(c, w, h, '#ffffff'); status(c, w, f='#0b0b0d'); c.save(); c.translate(16, 64); c.scale(.032, .032); _flad(c, 'instagram'); c.restore(); tekst(c, 'Instagram', 58, 89, 'haand', 34, P('#0b0b0d'), just='v'); y = 112; c.drawCircle(34, y + 22, 21, forloeb((13, y + 43), (55, y), ['#fdc468', '#fa7e1e', '#d62976', '#962fbf'])); c.drawCircle(34, y + 22, 18.4, P('#ffffff')); _rundt(c, navn, 34, y + 22, 16.6); tekst(c, navn, 66, y + 19, 'let', 15.5, P('#0b0b0d'), just='v'); tekst(c, sted, 66, y + 37, 'let', 12.5, P('#55565c'), just='v'); _billede(c, billede, 0, 160, w, 482); k = t > like
    q = lin(1, 1, 1) if not k else 1 + .42 * math.exp(-(t - like) * 9) * math.cos((t - like) * 16); c.drawPath(_hj(32, 674, 13 * q), P('#ff3040') if k else P('#0b0b0d', streg=2.4)); c.drawOval(rekt(62, 660, 26, 25), P('#0b0b0d', streg=2.4)); c.drawPath(sti((108, 662), (134, 662), (121, 686), (117, 673)), P('#0b0b0d', streg=2.4)); n = likes + (int(1 + (t - like) * 7) if k else 0); tekst(c, 'Synes godt om: ' + format(n, ',d').replace(',', '.'), 18, 714, 'let', 15.5, P('#0b0b0d'), just='v')
    if tekst_: tekst(c, navn, 18, 738, 'let', 15.5, P('#0b0b0d'), just='v'); tekst(c, tekst_, 26 + bredde(navn, 'let', 15.5), 738, 'let', 15.5, P('#3a3b40'), just='v')
    if k and t - like < .95: z = fjeder((t - like) / .5, .16) * (1 - del_(t, like + .6, like + .95)); c.drawPath(_hj(w / 2, 396, 62 * z), P('#ffffff', .95)) if z > .02 else None
    _hjem(c, w, h, '#0b0b0d')
def spotify(c, w, h, cover=None, titel='Titel', kunstner='Kunstner', t=0., T=187., farve='#5a2430', start=42.):
    """sangen spiller på Spotify, med coveret og den rigtige bjælke, der flytter sig"""
    f = rgb(farve); _bund(c, w, h, [f, f * .55, '#121212']); status(c, w); tekst(c, 'AFSPILLER', w / 2, 88, 'let', 11.5, P('#ffffff', .75), .08); _billede(c, cover, 24, 128, w - 48, w - 48, 9); y = 128 + w - 48; tekst(c, titel, 24, y + 62, 'sans', pas(titel, 'sans', w - 110, 25), P('#ffffff'), just='v'); tekst(c, kunstner, 24, y + 88, 'let', 17, P('#ffffff', .72), just='v'); c.drawPath(_hj(w - 42, y + 66, 13), P('#1ed760')); s = (start + t) % T; k = s / T; yb = y + 128; c.drawPath(rund(24, yb, w - 48, 4, 2), P('#ffffff', .28)); c.drawPath(rund(24, yb, (w - 48) * k, 4, 2), P('#ffffff')); c.drawCircle(24 + (w - 48) * k, yb + 2, 6.5, P('#ffffff')); m = lambda q: '%d:%02d' % (q // 60, q % 60); tekst(c, m(s), 24, yb + 24, 'let', 12.5, P('#ffffff', .7), just='v'); tekst(c, m(T), w - 24, yb + 24, 'let', 12.5, P('#ffffff', .7), just='h'); yk = yb + 78; c.drawCircle(w / 2, yk, 34, P('#ffffff')); [c.drawPath(rund(w / 2 + q, yk - 13, 7, 26, 1.6), P('#121212')) for q in (-11, 4)]
    for r in (-1, 1): X = w / 2 + r * 82; c.drawPath(sti((X - 11 * r, yk - 12), (X + 9 * r, yk), (X - 11 * r, yk + 12)), P('#ffffff')); c.drawRect(rekt(X + (9 if r > 0 else -13), yk - 12, 4, 24), P('#ffffff'))
    if 'spotify' in BIB: c.save(); c.translate(24, h - 74); c.scale(.028, .028); _flad(c, 'spotify'); c.restore(); tekst(c, 'Spotify', 60, h - 53, 'let', 16, P('#ffffff', .9), just='v')
    _hjem(c, w, h)

"""Papirer: kassebon, rykker, lønseddel, print fra en sprække, og papir der rives eller brænder (P1-P4).

    im = papirer.bon('NETTO', [('KOLD SODAVAND', 12.0), ('CHIPS', 19.95)])        summen regnes selv
    papirer.print_ud(c, im, 540, 300, 460, k)                                 kommer ud af sprækken i ryk
    papirer.rykker(4999)   papirer.loenseddel([('Timer', '37'), ('Udbetalt', '18.204,00')])
    papirer.giro(6500, ('UDLEJEREN A/S', 'Nørrebrogade 100', '2200 København N'), ('Husleje', 'januar'), stempel='RYKKER')     det rigtige indbetalingskort med kvittering
    papirer.riv(c, im, 540, 900, 700, k)                                      rives over og falder fra hinanden
    a = papirer.braend(a, b, k, t)                                            hele billedet a brænder væk, og b er bagved (RGB 0-1)"""
from faelles import *
def _kr(v): return f'{v:,.2f}'.replace(',', '#').replace('.', ',').replace('#', '.')
def bon(butik, linjer, b=560, dato='23-12-26  19:23', total='AT BETALE', tak='TAK FOR I DAG', papir='#f6f4ee', kort=True):
    n = len(linjer); h = 470 + n * 52 + (70 if kort else 0) + 150; S = skia.Surface(b, h); c = S.getCanvas(); c.clear(0); r = R_(4); p = skia.Path(); p.moveTo(0, 0); p.lineTo(b, 0); m = 26; p.lineTo(b, h - 14)
    for i in range(m): p.lineTo(b - (i + .5) * b / m, h); p.lineTo(b - (i + 1) * b / m, h - 14)
    p.close(); c.save(); c.clipPath(p, doAntiAlias=True); c.drawRect(rekt(0, 0, b, h), forloeb((0, 0), (b, 0), [rgb(papir) * .90, papir, papir, rgb(papir) * .93], [0, .12, .85, 1])); K = '#2a2b33'; L = 34; R__ = b - 34; y = 92
    tekst(c, butik, b / 2, y, 'blok', pas(butik, 'blok', b * .8, 74), P(K)); y += 46; tekst(c, 'KVITTERING', b / 2, y, 'bon', 26, P(K)); y += 34; tekst(c, dato, b / 2, y, 'bon', 26, P(K)); y += 26
    streg = lambda y: [c.drawRect(rekt(x, y, 9, 2.4), P(K)) for x in np.arange(L, R__, 15.)]
    streg(y); y += 50
    for n_, v in linjer: tekst(c, n_, L, y, 'bon', pas(n_, 'bon', b * .60, 32), P(K), just='v'); tekst(c, _kr(v) if not isinstance(v, str) else v, R__, y, 'bon', 32, P(K), just='h'); y += 52
    y -= 18; streg(y); y += 62; sum_ = sum(v for _, v in linjer if not isinstance(v, str)); tekst(c, total, L, y, 'halvsmal', 50, P(K), just='v'); tekst(c, _kr(sum_), R__, y, 'halvsmal', 50, P(K), just='h'); y += 26
    if kort: y += 26; tekst(c, 'DANKORT  **** 4411', L, y, 'bon', 25, P(K), just='v'); y += 24
    x = b * .16
    while x < b * .84: w = r.choice([2, 3, 5, 7]); c.drawRect(rekt(x, y + 12, w, 84), P(K)); x += w + r.choice([3, 4, 6])
    y += 132; tekst(c, tak, b / 2, y, 'bon', 25, P(K)); c.restore(); return S.makeImageSnapshot()
def print_ud(c, im, x, y, b, k, sprakke=True, farve='#16181c'):
    """papiret kommer ned af en sprække i y. k 0-1: kører i ryk, linje for linje"""
    n = 22; q = kl(k) * n; u = (math.floor(q) + min(1, (q % 1) * 2.2)) / n if k < 1 else 1.; s = b / im.width(); h = im.height() * s; c.save(); c.clipRect(rekt(x - b, y, 2 * b, H * 2)); c.translate(x, y - h * (1 - u)); c.drawRect(rekt(-b / 2 + 10, 14, b, h), P((0, 0, 0), .34, slor=14)); c.scale(s, s); c.drawImage(im, -im.width() / 2, 0, LIN); c.restore()
    if sprakke: c.drawRoundRect(rekt(x - b * .62, y - 44, b * 1.24, 58), 16, 16, forloeb((0, y - 44), (0, y + 14), [rgb(farve) * 2.2 + .05, farve])); c.drawRoundRect(rekt(x - b * .54, y - 8, b * 1.08, 13), 6, 6, P((0, 0, 0))); c.drawRect(rekt(x - b * .5, y + 5, b, 16), forloeb((0, y + 5), (0, y + 21), [(0, 0, 0, .5), (0, 0, 0, 0)]))
def rykker(beloeb, nr=3, fra='INKASSO', b=760, h=1000, emne='Sidste betalingsfrist'):
    def g(c):
        c.drawRect(rekt(0, 0, b, h), P('#f7f5f0')); c.drawRect(rekt(0, 0, b, 128), P('#c4202b')); tekst(c, fra, 48, 86, 'blok', 60, P('#ffffff'), just='v'); tekst(c, '%d. RYKKER' % nr, b - 48, 84, 'halvsmal', 52, P('#ffffff'), just='h')
        for i, w in enumerate((.42, .34, .38)): c.drawRoundRect(rekt(48, 176 + i * 30, b * w, 13), 5, 5, P('#a9a59b'))
        tekst(c, emne, 48, 342, 'fed', 44, P('#1a1a1c'), just='v')
        for i, w in enumerate((.86, .80, .84, .52)): c.drawRoundRect(rekt(48, 388 + i * 34, b * w, 14), 5, 5, P('#bdb9ae'))
        c.drawRoundRect(rekt(48, 560, b - 96, 172), 12, 12, P('#f0dedd')); c.drawRoundRect(rekt(48, 560, b - 96, 172), 12, 12, P('#c4202b', streg=5)); tekst(c, 'BETAL NU', 80, 622, 'halvsmal', 44, P('#c4202b'), just='v'); s = _kr(beloeb) + ' kr.'; tekst(c, s, b - 80, 706, 'blok', pas(s, 'blok', b - 170, 82), P('#1a1a1c'), just='h')
        for i, w in enumerate((.70, .76, .30)): c.drawRoundRect(rekt(48, 788 + i * 34, b * w, 14), 5, 5, P('#bdb9ae'))
        c.save(); c.translate(b * .70, h * .90); c.rotate(-11); c.drawRoundRect(rekt(-150, -48, 300, 96), 10, 10, P('#c4202b', .85, streg=8)); tekst(c, 'FORFALDEN', 0, 20, 'halvsmal', 56, P('#c4202b', .85)); c.restore()
    return flade(b, h, g, 1)
def giro(beloeb, modtager=('UDLEJEREN A/S', 'Nørrebrogade 100', '2200 København N'), besked=('Husleje', 'januar'), dato='02-01-27', navn=('MAX HANSEN', 'Jagtvej 1', '2200 København N'), stempel=None, s=1.):
    """indbetalingskort og kvittering, som de ser ud i Danmark. Numrene er opdigtede"""
    B, L, T = '#0f4f94', '#1c8fd8', '#17181c'; kr, oere = _kr(beloeb).split(','); OCR = '012345678901234'
    def g(c):
        c.drawRect(rekt(0, 0, 1400, 660), P('#fcfdff')); c.drawRect(rekt(0, 0, 575, 80), P('#e6eefa')); lille = lambda q, x, y, st=17, f=L, j='v': tekst(c, q, x, y, 'let', st, P(f), just=j)
        for x0, n in ((74, 4), (228, 10)): [c.drawRect(rekt(x0 + i * 34, 19, 32, 56), P('#ffffff')) for i in range(n)]; lille('Reg.nr.' if n == 4 else 'Kontonr.', x0, 15, 15)
        for q in ((35, 12, 3.4, 29), (35, 38, 26, 3.4), (929, 417, 26, 3.4), (951.6, 392, 3.4, 27)): c.drawRect(rekt(*q), P(T))
        c.drawRect(rekt(582, 14, 386, 44), P(B)); tekst(c, 'INDBETALINGSKORT', 775, 46, 'sans', 29, P('#ffffff')); lille('Kan betales i pengeinstitut og på posthus', 582, 76, 18.5); tekst(c, 'KVITTERING', 1384, 33, 'sans', 28, P(B), just='h'); [lille(q, 1003, 49 + i * 14, 12) for i, q in enumerate(('Kvittering for indbetaling. Gem den, til beløbet er trukket.', 'Ved betaling i netbank tastes kortart, betalings-id og', 'kreditornummer. Modtageren får besked om betalingen.'))]
        for q in ((8, 82, 966, 1.6), (994, 82, 400, 1.6), (573, 82, 1.6, 350), (575, 265, 399, 1.6), (994, 265, 400, 1.6)): c.drawRect(rekt(*q), P('#8fa3bd'))
        lille('Meddelelser vedr. betalingen kan kun anføres i dette felt', 14, 98, 14.5); lille('Kreditornummer og beløbsmodtager', 582, 98, 14.5); lille('Kreditornummer og beløbsmodtager', 1003, 98, 14.5); lille('Underskrift ved overførsel fra egen konto', 582, 283, 14.5); lille('Kvittering', 1003, 283, 14.5); tekst(c, OCR, 46, 128, 'bon', 23, P(T), just='v')
        for x in (602, 1016): tekst(c, '12 34 56 78', x, 126, 'bon', 23, P(T), just='v'); [tekst(c, q, x, 162 + i * 29, 'sans' if i == 0 else 'let', pas(q, 'sans' if i == 0 else 'let', 356, 25), P(T), just='v') for i, q in enumerate(modtager)]
        for i, q in enumerate(besked): tekst(c, q, 46, 196 + i * 62, 'sans', pas(q, 'sans', 480, 54), P(T), just='v')
        for i, q in enumerate(navn): tekst(c, q, 46, 356 + i * 27, 'let', 23, P(T), just='v')
        for x0, x1 in ((8, 981), (994, 1394)):
            [c.drawRect(rekt(x0, y, x1 - x0, 3.6), P(B)) for y in (432, 517)]; q = x0 + 59
            for x, n in ((q, 'Kroner'), (q + 200, 'Øre')): [c.drawRect(rekt(x, y, 3, 10), P(B)) for y in (433, 511)]; c.drawRect(rekt(x + 4, 428, 60 if n == 'Kroner' else 36, 12), P('#fcfdff')); lille(n, x + 6, 440, 16)
            tekst(c, kr, q + 186, 499, 'bon', pas(kr, 'bon', 176, 58), P(T), just='h'); tekst(c, oere, q + 214, 499, 'bon', 58, P(T), just='v')
        c.drawRect(rekt(370, 440, 70, 75), P('#e6eefa')); c.drawRect(rekt(757, 440, 224, 75), P('#e6eefa')); c.drawRect(rekt(576, 428, 124, 12), P('#fcfdff')); lille('Betalingsdato', 582, 440, 16); tekst(c, dato, 586, 497, 'bon', 38, P(T), just='v')
        lille('Til maskinel aflæsning - Undgå venligst at skrive i nedenstående felt', 14, 540, 15); lille('4030S', 800, 536, 14); lille('NETS', 940, 536, 14); tekst(c, '+71<' + OCR + '+12345678<', 58, 604, 'bon', 31, P(T), just='v'); tekst(c, OCR, 1010, 556, 'bon', 23, P(T), just='v'); [c.drawCircle(987, y, 1.7, P('#8793a4')) for y in range(6, 660, 9)]
        if stempel: c.save(); c.translate(330, 300); c.rotate(-12); b = bredde(stempel, 'halvsmal', 92); f = '#c4202b' if stempel != 'BETALT' else '#1c8f4e'; c.drawRoundRect(rekt(-b / 2 - 26, -56, b + 52, 112), 12, 12, P(f, .88, streg=9)); tekst(c, stempel, 0, 33, 'halvsmal', 92, P(f, .88)); c.restore()
    return flade(1400, 660, g, s)
def loenseddel(linjer, navn='LØNSEDDEL', b=760, firma='LAGERET A/S'):
    h = 330 + 78 * len(linjer) + 60
    def g(c):
        c.drawRect(rekt(0, 0, b, h), P('#eef3ee')); c.drawRect(rekt(0, 0, b, 116), P('#2c5a48')); tekst(c, navn, 44, 78, 'blok', 54, P('#ffffff'), just='v'); tekst(c, firma, b - 44, 76, 'halvsmal', 36, P('#d8e8df'), just='h'); y = 220
        for i, (n, v) in enumerate(linjer):
            sidst = i == len(linjer) - 1
            if sidst: c.drawRoundRect(rekt(30, y - 56, b - 60, 84), 10, 10, P('#cfe3d6'))
            elif i % 2 == 0: c.drawRect(rekt(30, y - 52, b - 60, 76), P('#e2ebe4'))
            tekst(c, n, 54, y, 'fed' if sidst else 'sans', 40, P('#1b2b24'), just='v'); tekst(c, v, b - 54, y, 'fed' if sidst else 'bon', 42, P('#1b2b24'), just='h'); y += 78 + (14 if i == len(linjer) - 2 else 0)
        c.save(); c.translate(b * .5, h - 40); [c.drawRoundRect(rekt(-b * .43, i * 18, b * .86 * w, 8), 4, 4, P('#aebcb2')) for i, w in enumerate((1, .6))]; c.restore()
    return flade(b, h, g, 1)
@functools.lru_cache(32)
def _rift(n, seed, amp): r = R_(seed); y = np.cumsum(r.normal(0, 1, n)); y -= np.linspace(y[0], y[-1], n); y = y / (np.abs(y).max() + 1e-6) * amp; return y + r.normal(0, amp * .07, n)
def riv(c, im, x, y, b, k, seed=1, vinkel=12, skygge=True, spred=1.):
    """k 0-1: revnen løber ned (0-0,45), og så falder de to halvdele fra hinanden"""
    w, h = im.width(), im.height(); s = b / w; N = 90; r = _rift(N, seed, w * .035); r2 = r + np.abs(_rift(N, seed + 7, w * .02)) + w * .008; ys = np.linspace(0, h, N); xs = w * .5 + math.tan(math.radians(vinkel)) * (ys - h / 2) + r; xs2 = xs + (r2 - r); rev = kl(k / .45); ab = blod(kl((k - .30) / .70)) * spred
    for sg in (-1, 1):
        p = skia.Path(); kant = skia.Path(); X = xs if sg < 0 else xs2; aab = np.where(ys / h < rev, 1., 0.)
        c.save(); c.translate(x + sg * ab * b * .42, y + ab * ab * b * .55); c.rotate(sg * ab * 21 + sg * 1.6 * rev * (k < .5)); c.scale(s, s); c.translate(-w / 2, -h / 2); yd = 0 if sg < 0 else w; p.moveTo(yd, 0); [p.lineTo(float(a), float(d)) for a, d in zip(xs2 if sg < 0 else xs, ys)]; p.lineTo(yd, h); p.close()
        if skygge: c.save(); c.translate(7, 12); c.drawPath(p, P((0, 0, 0), .38, slor=12)); c.restore()
        c.save(); c.clipPath(p, doAntiAlias=True); 
        if rev > 0: c.drawRect(rekt(0, 0, w, h * rev), P('#fbfaf6'))
        q = skia.Path(); q.moveTo(yd, 0); [q.lineTo(float(a), float(d)) for a, d in zip(np.where(aab > 0, xs - 0 if sg < 0 else xs2, xs2 if sg < 0 else xs), ys)]; q.lineTo(yd, h); q.close(); c.clipPath(q, doAntiAlias=True); c.drawImage(im, 0, 0, LIN); c.restore(); c.restore()
@functools.lru_cache(4)
def _braendfelt(w, h, seed, fra):
    X, Y = np.meshgrid(np.linspace(0, 1, w, dtype=np.float32), np.linspace(0, 1, h, dtype=np.float32) * h / w); q = np.min([np.hypot(X - a, Y - b) for a, b in fra], 0) if fra else np.minimum(np.minimum(X, 1 - X), np.minimum(Y, h / w - Y)); q = q / q.max(); n = stoej(w, h, seed, 190, 4) - .5; m = stoej(w, h, seed + 1, 26, 3) - .5; f = q + n * .55 + m * .13; f = (f - f.min()) / (f.max() - f.min()); return f.astype(np.float32), stoej(w, h, seed + 2, 5, 2)
def braend(a, b, k, t=0., seed=3, fra=((.2, .1), (.85, 1.2))):
    """a brænder væk fra punkterne i fra (0-1 af bredden), glød i kanten, og b kommer frem. b = None giver sort"""
    h, w = a.shape[:2]; f, n = _braendfelt(w, h, seed, fra); g = -.30 + 1.42 * k; d = f - g; b = np.zeros_like(a) if b is None else b; kul = np.clip(d / .17, 0, 1) ** .8; v = np.clip((d - .17) / .12, 0, 1)[..., None]; o = a * (kul[..., None] * (np.float32([1, .97, .92]) * (1 - v) + v) + (1 - kul[..., None]) * np.float32([.10, .05, .03])); hul = np.clip(-d / .006 + .5, 0, 1)[..., None]
    fl = .72 + .5 * n * (.8 + .4 * math.sin(t * 31)) ; gl = np.exp(-((d - .010) / .011) ** 2) * fl; g2 = np.exp(-((d + .012) / .045) ** 2) * .55; o = o * (1 - hul) + b * hul; return np.clip(o + gl[..., None] * np.float32([1.9, .85, .20]) + g2[..., None] * np.float32([.85, .26, .04]) * (.7 + .5 * n)[..., None], 0, 1).astype(np.float32)

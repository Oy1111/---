"""En dansk gade som tegning (etageejendomme, butikker, kviste, skorstene, lygter), der kan laves i alle materialer og køre forbi.

    im = by.raekke('trae', seed=1)                       billede på 2160 x 1500, der kan gentages uden søm
    by.raekke('papir', butikker=('7-ELEVEN', 'NETTO', 'LIDL'))   butikkerne i stueetagen får skilte med de ægte logoer
by.koer(c, im, x, bund, hoejde)                      x = kameraets plads i pixels, gentager sig selv
    by.himmel(c, 'nat') / by.bund(c, 'trae', y)          baggrund og vej i samme materiale"""
from maerker import *
PALET = {'dag': ['#c8553d', '#e0a458', '#8fb8a8', '#d9c5a0', '#b0413e', '#6c8ead', '#e8d8b8'], 'nat': ['#3a3550', '#4a3f5c', '#2f4058', '#5a4358', '#33475b', '#443a55', '#4d4a63'], 'roed': ['#a8322d', '#c4533a', '#8e2f2c', '#d98d55', '#b9473a', '#7c3a33', '#e2b98a']}
# butikkernes bånd: (logo, pladens farve, logoets farve eller None for mærkets egne)
BAAND = {'7-ELEVEN': ('7-eleven', '#ffffff', None), 'NETTO': ('netto-ord', '#fad12e', '#111111'), 'LIDL': ('lidl', '#0050aa', None), 'ALDI': ('aldi', '#ffffff', None), 'REMA 1000': ('rema-1000', '#ffffff', None, 'REMA 1000'), 'FØTEX': ('foetex-ord' if 'foetex-ord' in BIB else 'foetex', '#0b0f4d', None), 'DANSKE BANK': ('danske-bank', '#002346', '#ffffff'), 'NORDEA': ('nordea-ord', '#0000a0', '#ffffff'), "MCDONALD'S": ('mcdonalds', '#c8102e', None), 'MATAS': ('matas', '#ffffff', None), 'SPAR': ('spar', '#e4141c', None), 'MENY': ('meny', '#ffffff', None), 'SHELL': ('shell', '#ffffff', None), 'BURGER KING': ('burger-king', '#f5ebdc', None), 'KFC': ('kfc', '#ffffff', None), 'NIKE': ('nike', '#ffffff', None)}
def _baand(navn): return (BAAND.get(navn.upper()) + (None,))[:4] if navn.upper() in BAAND else (navn.lower().replace(' ', '-').replace('æ', 'ae').replace('ø', 'oe').replace('å', 'aa'), '#ffffff', None, None)
def huse(seed=1, L=2160., palet='dag', lys=None, butik=True, butikker=()):
    """dele til én række huse, L enheder lang (y op, 0 = fortovet). Første og sidste hus passer sammen, så rækken kan gentages"""
    r = R_(seed); D = []; A = lambda q, f, h=8, r_='', v=None: D.append(Del(q, f, h, r_, v)); F = PALET[palet]; lys = lys or ('#ffd98a' if palet == 'nat' else '#dfeaf0'); n = 6; b = r.uniform(.82, 1.2, n); b = b / b.sum() * L; X = 0; K = r.permutation(len(F))
    nr_ = 0
    for i in range(n):
        w = b[i]; et = int(r.integers(4, 6)); h = 190 + et * 172 + r.uniform(-18, 30); f = F[K[i % len(F)]]; m = rgb(f); mork = m * .62; hvid = np.clip(m * .35 + .62, 0, 1); tag = ('#5a2f2a', '#3d444c', '#6b3a2e')[i % 3]; x0, x1 = X, X + w
        A(sti((x0 + 4, h - 8), (x0 + 38, h + 120), (x1 - 38, h + 120), (x1 - 4, h - 8)), tag, 8, 'tag'); s = x0 + w * r.uniform(.2, .75); A(rund(s, h + 96, 58, 96, 4), '#7d4338', 6, 'skorsten'); A(rund(s - 6, h + 186, 70, 16, 3), '#5d3029', 4, 'skorsten')
        nk = 2 if w > 340 else 1
        for j in range(nk): kx = x0 + w * (j + 1) / (nk + 1); A(sti((kx - 46, h - 4), (kx - 46, h + 62), (kx, h + 98), (kx + 46, h + 62), (kx + 46, h - 4)), hvid, 6, 'kvist'); A(rund(kx - 27, h + 6, 54, 54, 4), lys if r.uniform() < .6 else '#39485a', 3, 'rude')
        A(rekt(x0, 0, w, h) and sti((x0, 0), (x0, h), (x1, h), (x1, 0)), f, 9, 'mur'); A(sti((x0 - 4, h - 26), (x0 - 4, h + 4), (x1 + 4, h + 4), (x1 + 4, h - 26)), hvid, 6, 'gesims'); nv = max(2, int(w // 118)); 
        for e in range(1, et + 1):
            y = 44 + e * 172 - 24 
            if y + 118 > h - 30: break
            for j in range(nv):
                vx = x0 + w * (j + .5) / nv; A(rund(vx - 37, y, 74, 116, 3), hvid, 5, 'karm'); on = r.uniform() < (.55 if palet == 'nat' else .25); A(rund(vx - 29, y + 7, 58, 102, 2), lys if on else ('#22304a' if palet == 'nat' else '#41586b'), 3, 'rude'); A(sti((vx - 2.6, y + 7), (vx - 2.6, y + 109), (vx + 2.6, y + 109), (vx + 2.6, y + 7)), hvid, 2, 'sprosse'); A(sti((vx - 29, y + 71), (vx + 29, y + 71), (vx + 29, y + 66), (vx - 29, y + 66)), hvid, 2, 'sprosse')
        if butik:
            q = ('#1f6f54', '#b3332c', '#26507a', '#c98a1e', '#5b3b6b', '#2e2e34')[int(r.integers(6))]; A(rund(x0 + 20, 0, w - 40, 158, 4), hvid * .9, 5, 'butik'); dx = x0 + w * r.choice([.24, .5, .76]); A(rund(x0 + 34, 22, w - 68, 112, 3), '#ffe3a1' if palet == 'nat' else '#bcd3dc', 3, 'rude'); A(rund(dx - 33, 0, 66, 138, 3), mork, 4, 'dør'); A(rund(dx - 22, 40, 44, 88, 3), '#ffe3a1' if palet == 'nat' else '#8fb0be', 2, 'rude')
            if butikker:                                                                                 # ægte butik: et bånd med logoet i stedet for markisen
                l, f, lf, navn = _baand(butikker[nr_ % len(butikker)]); nr_ += 1; A(rund(x0 + 20, 114, w - 40, 72, 4), f, 5, 'baand'); bl = min(w - 76, 58 / hoejde(l)); xl = x0 + w / 2
                if navn: tb = min(bredde(navn, 'blok', 40), w - 90 - bl); q = tekststi(navn, 0, 0, 'blok', 40 * tb / bredde(navn, 'blok', 40), 'v'); xl -= (tb + 14) / 2; M = skia.Matrix(); M.setScale(1, -1); M.postTranslate(xl + bl / 2 + 14, 136); u = skia.Path(); q.transform(M, u); A(u, '#0b4ea2', 1.6, 'logo')
                if l == '7-eleven': [A(rund(x0 + 20, 114 + 8 * j, w - 40, 8, 1), z, 1.2, 'stribe') for j, z in enumerate(('#008653', '#f61a15', '#fb8300'))]
                D.extend(dele_op(l, xl, 150, bl, lf, 1.6, 'logo')); X = x1; continue
            ns = max(4, int((w - 40) // 44)); sw = (w - 40) / ns
            for j in range(ns): sx = x0 + 20 + j * sw; A(sti((sx, 172), (sx + sw, 172), (sx + sw, 128), (sx + sw, 112, sx, 112, sx, 128)), q if j % 2 == 0 else '#f2ead8', 4, 'markise')
        X = x1
    return D
@gemt
def raekke(mat='papir', seed=1, palet='dag', px=2160, py=1500, butik=True, butikker=()):
    """hele rækken som billede (gennemsigtig over tagene). Tager 2-6 s og gemmes"""
    s = px / 2160.; D = huse(seed, 2160., palet, None, butik, tuple(butikker)); f = mat if mat in _NP2 or mat in ('neon', 'kridt', 'blaatryk') else 'papir'; G_ = []
    if f in ('neon', 'kridt', 'blaatryk'): D = [d for d in D if d.rolle not in ('sprosse', 'gesims')]
    if f == 'neon': C = {'mur': (.18, .45, 1.), 'tag': (.55, .25, 1.), 'rude': (1, .80, .35), 'karm': None, 'butik': None, 'markise': (1, .25, .55), 'dør': (.2, .9, .9), 'skorsten': (.55, .25, 1.), 'kvist': (.18, .45, 1.), 'baand': (1, .25, .55), 'logo': (1, .95, .8)}; D = [Del(d.sti, C[d.rolle], d.h, d.rolle) for d in D if C.get(d.rolle)]
    for dx in (-2160, 0, 2160): G_ += [Del(q.sti, q.farve, q.h, q.rolle, q.vinkel) for q in flyt(D, s, -s, dx * s, py - 4) if q.sti.getBounds().right() > -60 and q.sti.getBounds().left() < px + 60]
    im = lav(G_, f, px, py, vaegt=4.)
    if f != mat: a = til_np(im); g = dict(strik=lambda q: strik(q, 21, 15), mosaik=lambda q: mosaik(q, 22), perler=lambda q: perler(q, 18), pixel=lambda q: pixel(q, 9), halvtone=halvtone)[mat]; im = fra_np(np.dstack([g(np.where(a[..., 3:] > .4, a[..., :3], np.float32([.6, .6, .6]))), a[..., 3]]).astype(np.float32))
    return im
from materialer import _NP as _NP2
def koer(c, im, x, bund, h, a=1.):
    """x = kameraets plads. Rækken gentager sig selv, h = højden på skærmen"""
    s = h / im.height(); w = im.width() * s; x0 = -(x % w)
    while x0 < W: c.save(); c.translate(x0, bund - h); c.scale(s, s); c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), P((1, 1, 1), a)); c.restore(); x0 += w
HIMMEL = {'papir': ['#f3e6cb', '#f7d9a8'], 'trae': ['#d9b98a', '#c69a66'], 'ler': ['#8fc4d8', '#d6ebea'], 'filt': ['#9cc3d2', '#e6e2cf'], 'voks': ['#f2b8a2', '#fbe6cf'], 'gele': ['#f5d6e4', '#dff0f4'], 'krom': ['#20262e', '#8b98a5'], 'guld': ['#140f08', '#5a3d12'], 'broderi': ['#f0e6d6', '#e6d9c2'], 'linoleum': ['#ece2cc', '#ece2cc'], 'tegneserie': ['#ffd447', '#ff9a3c'], 'kridt': ['#2b2f2d', '#252927'], 'blaatryk': ['#1d4e8f', '#1a4682'], 'neon': ['#07060f', '#150b2a'], 'strik': ['#7fb0c9', '#dbe7e6'], 'mosaik': ['#bcd8de', '#f0e7d2'], 'perler': ['#d8e8ee', '#d8e8ee'], 'pixel': ['#5c94fc', '#9cc0ff'], 'halvtone': ['#f2efe6', '#f2efe6']}
@gemt
def _himmel(mat, sol, nat=False):
    S = skia.Surface(W, H); c = S.getCanvas(); a, b = HIMMEL[mat] if not nat else ('#141d38', '#24345c'); c.drawRect(rekt(0, 0, W, H), forloeb((0, 0), (0, H * .75), [a, b])); f = til_np(S)[..., :3]
    if mat in _NP2 and mat not in ('krom', 'guld', 'linoleum'):
        r = R_(3); D = [Del(sti((-40, -40), (-40, H + 40), (W + 40, H + 40), (W + 40, -40)), b, 4, '', 1)] + ([Del(cirkel(790, 380, 150 if not nat else 118), '#f6ecc6' if nat else '#f4c542' if mat != 'trae' else '#f3dcae', 16, 'sol')] if sol else []) + ([Del(cirkel(r.uniform(30, W - 30), r.uniform(60, 900), r.uniform(4, 9)), '#f6ecc6', 3, 'stjerne') for _ in range(26)] if nat else [])
        for i in range(4): x, y, s = r.uniform(80, W - 80), 210 + i * 170 + r.uniform(-40, 40), r.uniform(.8, 1.5); q = cirkel(x, y, 60 * s); [q.addPath(cirkel(x + dx * s, y + dy * s, rr * s)) for dx, dy, rr in ((-70, 22, 42), (74, 20, 46), (0, 34, 50), (-120, 40, 24), (124, 40, 26))]; D.append(Del(skia.Simplify(q) or q, '#3d5080' if nat else '#ffffff' if mat != 'trae' else '#ead0a2', 14, 'sky'))
        return lav(D, mat, W, H)
    if mat == 'blaatryk': c.drawRect(rekt(0, 0, W, H), P(a)); [c.drawLine(x, 0, x, H, P((1, 1, 1), .16 if x % 200 else .30, streg=1.5)) for x in range(0, W + 1, 40)]; [c.drawLine(0, y, W, y, P((1, 1, 1), .16 if y % 200 else .30, streg=1.5)) for y in range(0, H + 1, 40)]
    if mat in ('neon', 'krom', 'guld'): r = R_(5); [c.drawCircle(r.uniform(0, W), r.uniform(0, 900), r.uniform(.8, 2.4), P((1, 1, 1), r.uniform(.2, .8))) for _ in range(150)]
    if mat in ('strik', 'mosaik', 'perler', 'pixel', 'halvtone') and sol: c.drawCircle(790, 380, 150, P('#f4c542' if mat != 'halvtone' else '#9a9a94'))
    f = til_np(S)[..., :3]
    if mat == 'kridt': n = stoej(W, H, 9, 120, 3); f = np.clip(f * (1 + (n - .5) * .5)[..., None] + (stoej(W, H, 10, 3, 2) > .72)[..., None] * .02, 0, 1)
    if mat in ('linoleum', 'halvtone'): f = f * (1 + (stoej(W, H, 9, 2.4, 2) - .5) * .06)[..., None]
    if mat in ('strik', 'mosaik', 'perler', 'pixel'): f = dict(strik=lambda q: strik(q, 21, 15), mosaik=lambda q: mosaik(q, 22), perler=lambda q: perler(q, 18), pixel=lambda q: pixel(q, 9))[mat](f)
    return fra_np(np.dstack([np.clip(f, 0, 1), np.ones(f.shape[:2])]).astype(np.float32))
def himmel(c, mat='papir', sol=True, nat=False): c.drawImage(_himmel(mat, sol, nat), 0, 0)
VEJ = {'papir': '#5d5a57', 'trae': '#6d4526', 'ler': '#6b6e76', 'filt': '#4d5058', 'voks': '#7a4a52', 'gele': '#7a6a9a', 'broderi': '#5a5d63', 'tegneserie': '#3c4a8c', 'strik': '#5b5f69', 'mosaik': '#6b6d72', 'perler': '#4b5058', 'pixel': '#555a66', 'krom': '#39424b', 'guld': '#4a3414', 'linoleum': '#15120f'}
@gemt
def _vej(mat, px=2160, py=560, nat=False):
    f = VEJ.get(mat, '#55585e') if not nat else '#262b3a'; D = [Del(sti((-90, 84), (-90, py + 60), (px + 90, py + 60), (px + 90, 84)), f, 4, 'vej', 0), Del(sti((-90, -2), (-90, 92), (px + 90, 92), (px + 90, -2)), np.clip(rgb(f) * .55 + (.40 if not nat else .17), 0, 1), 6, 'fortov', 0)]; N = 6; w = px / N; D += [Del(rund(i * w + w * .2, 300, w * .6, 26, 4), '#f2ead8', 4, 'stribe', 0) for i in range(N)]
    if mat in ('neon', 'kridt', 'blaatryk'): D = [Del(q.sti, {'vej': (.18, .45, 1.), 'fortov': (.55, .25, 1.), 'stribe': (1, .8, .35)}[q.rolle] if mat == 'neon' else '#e8e8e2', q.h, q.rolle) for q in D]; D = [q for q in D if q.rolle != 'fortov'] if mat != 'kridt' else [Del(rund(-90, 80, px + 180, 7, 2), '#e8e8e2', 2, 'kant')] + [q for q in D if q.rolle == 'stribe']
    g = mat if mat in _NP2 or mat in ('neon', 'kridt', 'blaatryk') else 'papir'; im = lav(D, g, px, py, vaegt=4.)
    if g != mat: a = til_np(im); z = dict(strik=lambda q: strik(q, 21, 15), mosaik=lambda q: mosaik(q, 22), perler=lambda q: perler(q, 18), pixel=lambda q: pixel(q, 9), halvtone=halvtone)[mat]; im = fra_np(np.dstack([z(a[..., :3]), a[..., 3]]).astype(np.float32))
    return im
def bund(c, mat, x, y, nat=False): im = _vej(mat, nat=nat); koer(c, im, x, y + im.height(), im.height())

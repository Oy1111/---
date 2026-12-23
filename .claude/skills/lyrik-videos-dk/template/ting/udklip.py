"""De rigtige ting, klippet ud af brugerens egne billeder (maerker/foto) og gjort levende.

    udklip.ting(c, 'mercedes', 540, 1200, 980)                 bil, ur, telefon, maske, seddelbundt, mønt (navnene står i udklip.TING)
    udklip.ting(c, 'bmw', 540, 1200, 980, mat='halvtone')      samme foto lavet om til videoens stil (MATERIALER herunder)
    udklip.ur(c, 540, 960, 700, (23, 45), sek=t)               Rolex, hvor viserne går rigtigt. Brug klokkeslættet fra teksten
    udklip.nokia(c, 540, 960, 1500, ['HVOR ER DU', 'BROR?'])   Nokia 3310 med egen tekst i rigtige pixels (84 x 48)
    udklip.iphone(c, 540, 960, 1500, lambda c, w, h: skaerme.mobilepay(c, w, h, 1000, 'Mor', t))
    udklip.kort(c, 540, 960, 760, 40 * t, 'danske-bank')       hævekort, der drejer. Navn og nummer er opdigtede
    udklip.moent(c, 20, 540, 960, 300, 200 * t)                dansk mønt, der drejer: 20, 10, 5, 2, 1 eller .5
    udklip.moentregn(c, t, 30, T=4.)                           mønter, der falder og drejer. Looper sømløst efter T sekunder
MATERIALER til fotos: papir, tegning, halvtone, strik, mosaik, perler, pixel, neon, guld, krom, is, roed """
import maerker
from maerker import *
from maerker import _flad, _fl, _lys
FO = D + '/maerker/foto/'
TING = sorted(f[:-5] for f in os.listdir(FO) if f.endswith('.webp') and not f.startswith('seddel')) if os.path.isdir(FO) else []
@functools.lru_cache(None)
def foto(navn): a = cv2.imread(FO + navn + '.webp', cv2.IMREAD_UNCHANGED); assert a is not None, '%s findes ikke. Der er: %s' % (navn, ', '.join(TING)); return fra_np(cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA))
TONER = dict(guld=['#1d0f02', '#6b430c', '#b9801f', '#f0c454', '#fff3c4'], krom=['#07090c', '#3a424b', '#87929c', '#dfe6ec', '#ffffff'], is_=['#041225', '#0f3f6e', '#3c8fc4', '#a9dcf2', '#ffffff'], roed=['#120204', '#4d060c', '#a80f1a', '#ec4040', '#ffe1d2'])
def toner(a, farver):
    """fotoets lyshed lagt over på en række farver fra mørk til lys (guld, krom, is, coverets farver)"""
    l = a[..., :3] @ np.float32([.299, .587, .114]); F = np.array([rgb(f) for f in farver]); x = np.linspace(0, 1, len(F)); return np.dstack([np.interp(l, x, F[:, i]) for i in range(3)]).astype(np.float32)
def papirklip(a, al, n=7, seed=3):
    """fotoet klippet ud af n slags papir, der ligger oven på hinanden med hver sin skygge"""
    u = (np.where(al[..., None] > .02, a, .5) * 255).astype(np.uint8)
    for _ in range(3): u = cv2.bilateralFilter(u, 9, 36, 9)
    Z = u.reshape(-1, 3).astype(np.float32); q = np.where(al.reshape(-1) > .5)[0]; q = q[R_(seed).permutation(len(q))[:9000]]; cv2.setRNGSeed(seed); K = cv2.kmeans(Z[q], n, None, (3, 24, .6), 3, cv2.KMEANS_PP_CENTERS)[2]; K = K[np.argsort(K @ [.299, .587, .114])]
    L = np.argmin(((Z[:, None] - K[None]) ** 2).sum(-1), 1).reshape(al.shape).astype(np.uint8); L = cv2.medianBlur(cv2.medianBlur(L, 9), 7); h, w = L.shape; ko = 1 + .05 * stoej(w, h, seed, 5, 2)[..., None]; ud_ = np.zeros((h, w, 3), np.float32)
    for i in range(n):                                                                               # mørkest nederst, og hvert lag kaster skygge på det under
        m = (L >= i).astype(np.float32); m = np.clip((cv2.GaussianBlur(m, (0, 0), 1.6) - .5) * 2.4 + .5, 0, 1); sk = cv2.GaussianBlur(np.roll(m, (5, 3), (0, 1)), (0, 0), 3.4)[..., None]; ud_ = ud_ * (1 - .42 * sk * (1 - m[..., None])) if i else ud_; kant = np.clip(m - np.roll(m, (2, 2), (0, 1)), 0, 1)[..., None]; ud_ = ud_ * (1 - m[..., None]) + (K[i] / 255. * ko + .12 * kant) * m[..., None]
    return np.clip(ud_, 0, 1)
def _linjer(l, s=1.1): a, b = cv2.GaussianBlur(l, (0, 0), s), cv2.GaussianBlur(l, (0, 0), s * 1.7); return np.clip((b - a) * 16, 0, 1)
def tegning(a, blaek='#1a1714', papir='#f1ead9', s=5.):
    """blyant: linjer langs kanterne og skravering i skyggerne"""
    l = a @ np.float32([.299, .587, .114]); h, w = l.shape; y, x = np.mgrid[:h, :w].astype(np.float32); r = stoej(w, h, 5, 40, 2) * 3; m = _linjer(l) * 1.2
    for v, g in ((38, .62), (-24, .38), (80, .20)): q = math.radians(v); st = .5 + .5 * np.cos((x * math.cos(q) + y * math.sin(q) + r) * 2 * math.pi / s); m = np.maximum(m, np.clip((g - l) * 3.2, 0, 1) * np.clip(st * 2.2 - .9, 0, 1) * .85)
    m = np.clip(m * (1 + .35 * stoej(w, h, 9, 3, 1)), 0, 1)[..., None]; return rgb(papir) * (1 - m) + rgb(blaek) * m
@gemt
def _fm(navn, tid, mat, px):
    im = foto(navn); a = til_np(im); s = px / a.shape[1]; a = cv2.resize(np.dstack([a[..., :3] * a[..., 3:], a[..., 3]]), None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); al = np.clip(a[..., 3], 0, 1); r = np.clip(a[..., :3] / np.maximum(al, 1e-3)[..., None], 0, 1)
    if mat == 'papir': o = papirklip(r, al)
    elif mat == 'tegning': o = tegning(r)
    elif mat == 'neon': l = r @ np.float32([.299, .587, .114]); k = np.clip(_linjer(l, 1.6) + cv2.morphologyEx((al > .5).astype(np.float32), cv2.MORPH_GRADIENT, np.ones((5, 5))), 0, 1); g = sum(v * cv2.GaussianBlur(k, (0, 0), q) for q, v in ((2, .9), (7, .9), (18, .9))); F = np.dstack([.25 + 0 * l, .75 + 0 * l, 1 + 0 * l]); o = np.clip(F * g[..., None] + k[..., None], 0, 1); return fra_np(np.dstack([o, np.clip(np.maximum(g * 1.1, .55 * al), 0, 1)]))
    elif mat in ('guld', 'krom', 'is', 'roed'): o = toner(np.clip((r - .04) * 1.12, 0, 1), TONER.get(mat, TONER['is_']))
    else: f = np.where(al[..., None] > .3, r, r[al > .5].mean(0)); o = dict(strik=lambda q: strik(q, 12, 9), mosaik=lambda q: mosaik(q, 13), perler=lambda q: perler(q, 12), pixel=lambda q: pixel(q, 8, 9), halvtone=lambda q: halvtone(q, 7))[mat](f); al = cv2.GaussianBlur((al > .5).astype(np.float32), (0, 0), .8) if mat != 'pixel' else (cv2.resize(cv2.resize(al, (al.shape[1] // 8, al.shape[0] // 8), interpolation=cv2.INTER_AREA), (al.shape[1], al.shape[0]), interpolation=cv2.INTER_NEAREST) > .5).astype(np.float32)
    return fra_np(np.dstack([o, al]).astype(np.float32))
def tingbillede(navn, mat=None, px=1000): return foto(navn) if not mat or mat == 'foto' else _fm(navn, int(os.path.getmtime(FO + navn + '.webp')), mat, px)
def ting(c, navn, x, y, b, rot=0., sx=1., a=1., mat=None, skygge=(10, 18, 16, .42), slor=0, **k):
    """den rigtige ting med bredden b og midten i (x, y). skygge = (dx, dy, slør, styrke) eller None"""
    laeg(c, tingbillede(navn, mat, 1000 if b > 520 else 520), x, y, b, rot, sx, a, slor, skygge, **k)

# ---------- Rolex, der går ----------
UR = dict(midt=(367.8, 610.5), time=(150, 44, 15), min=(238, 46, 13), sek=(254, 84, 3.2), dato=(510, 590, 89, 57))
def _viser(c, v, l, hale, b, sek=False):
    for lag in (0, 1):
        c.save(); c.translate(5 * (1 - lag), 8 * (1 - lag)); c.rotate(v)
        if not lag: c.drawRect(rekt(-b / 2, -l, b, l + hale), P('#000000', .55, slor=4))
        elif sek: c.drawRect(rekt(-b / 2, -l, b, l + 20), P('#eef1f4')); c.drawRect(rekt(-b * 1.15, 8, b * 2.3, hale - 8), P('#e3e7eb')); c.drawRect(rekt(0, 8, b * 1.15, hale - 8), P('#8b9197'))
        else: c.drawRect(rekt(-b / 2, -l, b, l + hale), P('#f3f5f7')); c.drawRect(rekt(0, -l + 2.5, b / 2 - 2, l + hale - 5), P('#24272c')); c.drawRect(rekt(-b / 2 + 2, -l + 2.5, b / 2 - 2, l + hale - 5), P(shader_ := '#d9dee3'))
        c.restore()
def ur(c, x, y, b, tid=(10, 9), sek=None, rot=0., a=1., glans=None, dato=None, skygge=(12, 20, 18, .5), mat=None):
    """Rolex Datejust med bredden b. tid = (timer, minutter), minutter må være kommatal. sek = sekunder (hakker 8 gange i sekundet som en rigtig).
    glans = 0 til 1: et lysskær, der løber hen over uret. dato = tallet i vinduet"""
    im = tingbillede('rolex', mat, 783); w, h = 783., 1500.; laeg(c, im, x, y, b, rot, 1., a, 0, skygge); t_, m = tid; s_ = 0. if sek is None else math.floor(sek * 8) / 8.
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(b / w, b / w); c.translate(-w / 2, -h / 2); c.saveLayerAlpha(None, int(255 * a)) if a < 1 else c.save()
    if dato: X, Y, BW, HH = UR['dato']; c.drawPath(rund(X, Y, BW, HH, 3), P('#eef0f1')); c.save(); c.translate(X + BW / 2, Y + HH * .84); c.scale(1.16, 1); tekst(c, str(dato), 0, 0, 'let', 48, P('#15171a')); c.restore()
    c.translate(*UR['midt']); _viser(c, (t_ % 12 + m / 60.) * 30, *UR['time']); _viser(c, m * 6 + s_ * .1, *UR['min'])
    if sek is not None: _viser(c, s_ * 6, *UR['sek'], sek=True)
    c.drawCircle(0, 0, 13, P('#cfd5da')); c.drawCircle(-2, -2, 8, P('#f7f9fa')); c.drawCircle(0, 0, 2.4, P('#5b6168')); c.translate(-UR['midt'][0], -UR['midt'][1])
    if glans is not None: q = lin(-500, w + 500, glans); p = P('#ffffff', 1, bm=BM.kPlus); p.setShader(skia.GradientShader.MakeLinear([skia.Point(q - 150, 300), skia.Point(q + 150, 420)], [far('#ffffff', 0).toColor(), far('#ffffff', .42).toColor(), far('#ffffff', 0).toColor()])); c.save(); c.clipPath(cirkel(*UR['midt'], 262), True); c.drawRect(rekt(0, 0, w, h), p); c.restore()
    c.restore(); c.restore()

# ---------- Nokia 3310 ----------
LCD = [(113.4, 477.7), (647.0, 469.6), (638.1, 844.5), (129.6, 853.4)]
# den klassiske 5 x 7-skrift fra gamle lcd-skærme: fem kolonner pr. tegn, øverste række er bit 0
_F5 = {chr(32 + i): q for i, q in enumerate(('0000000000 00005F0000 0007000700 147F147F14 242A7F2A12 2313086462 3649562050 0008070300 001C224100 0041221C00 2A1C7F1C2A 08083E0808 0080703000 0808080808 0000606000 ' 
        '2010080402 3E5149453E 00427F4000 7249494946 2141494D33 1814127F10 2745454539 3C4A494931 4121110907 3649494936 464949291E 0000140000 0040340000 0008142241 1414141414 ' 
        '0041221408 0201590906 3E415D594E 7C1211127C 7F49494936 3E41414122 7F4141413E 7F49494941 7F09090901 3E41415173 7F0808087F 00417F4100 2040413F01 7F08142241 7F40404040 ' 
        '7F021C027F 7F0408107F 3E4141413E 7F09090906 3E4151215E 7F09192946 2649494932 03017F0103 3F4040403F 1F2040201F 3F4038403F 6314081463 0304780403 6159494D43 007F414141 ' 
        '0204081020 004141417F 0402010204 4040404040 0003070800 2054547840 7F28444438 3844444428 384444287F 3854545418 00087E0902 18A4A49C78 7F08040478 00447D4000 2040403D00 ' 
        '7F10284400 00417F4000 7C04780478 7C08040478 3844444438 FC18242418 18242418FC 7C08040408 4854545424 04043F4424 3C4040207C 1C2040201C 3C4030403C 4428102844 4C9090907C ' 
        '4464544C44').split())}
_F5.update({'Æ': '7E097F4949', 'Ø': '5E3149463D', 'Å': '7814151478', 'æ': '2454785458', 'ø': '5864544C34', 'å': '2054557840', 'é': '3854565518', 'ü': '3C4140217C', 'ö': '3845444538', '♥': '0E1F3E1F0E', '\u2019': '0000070000'})
@functools.lru_cache(None)
def _px(ch):
    """bogstavet som pixels: 8 rækker (den nederste er til g, p, q, y), og kun så bredt, som det er"""
    q = bytes.fromhex(_F5.get(ch, _F5['?'])); m = np.array([[b >> i & 1 for b in q] for i in range(8)], bool); k = np.where(m.any(0))[0]; return m[:, k[0]:k[-1] + 1] if len(k) else np.zeros((8, 3), bool)
def lcd(linjer, ur_='16:52', menu='Menu', y0=None, signal=5, batteri=5, tegn=None, blink=False):
    """skærmen som 48 x 84 pixels (True = tændt). linjer = op til 4 linjer tekst; tegn = f(array), som selv kan tænde pixels"""
    A = np.zeros((48, 84), bool)
    def skriv(s, x, y, just='m'):
        B = [_px(q) for q in s]; w = sum(b.shape[1] + 1 for b in B) - 1; x = int(round(x - (w / 2 if just == 'm' else w if just == 'h' else 0)))
        for b in B:
            for i, j in zip(*np.where(b)):
                if 0 <= y + i - 7 < 48 and 0 <= x + j < 84: A[y + i - 7, x + j] = True
            x += b.shape[1] + 1
        return x
    if ur_: skriv(ur_, 83, 8, 'h')
    if menu: skriv(menu, 42, 47)
    n = len(linjer); y = y0 if y0 is not None else {0: 22, 1: 27, 2: 22, 3: 19}.get(n, 17); x = 42
    for l in linjer: x = skriv(l, 42, y); y += 9 if n > 2 else 11
    if blink and n: A[y - (9 if n > 2 else 11) - 6:y - (9 if n > 2 else 11) + 1, min(83, x)] = True
    for i in range(5):
        if i < signal: A[38 - i * 6 - 4:38 - i * 6, 0:max(1, i - 1)] = True
        if i < batteri: A[38 - i * 6 - 4:38 - i * 6, 84 - max(1, i - 1):84] = True
    A[40:46, 2] = True; A[40, 0:5] = True; A[41, [0, 4]] = True; A[42, [1, 3]] = True; A[40:46, 80] = True; A[40:46, 83] = True; A[40, 80:84] = True; A[45, 80:84] = True; A[39, 81:83] = True
    if tegn: tegn(A)
    return A
def nokia(c, x, y, h, linjer=(), ur_='16:52', menu='Menu', rot=0., a=1., lys=0., skygge=(12, 20, 18, .45), skaerm=None, **k):
    """Nokia 3310 med højden h. lys = 0 til 1: skærmlyset er tændt. skaerm = færdigt 48 x 84 array (ellers laves det af linjerne)"""
    im = foto('nokia'); w0, h0 = 764., 1800.; b = h * w0 / h0; laeg(c, im, x, y, b, rot, 1., a, 0, skygge); A = lcd(list(linjer), ur_, menu, **k) if skaerm is None else skaerm
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(b / w0, b / w0); c.translate(-w0 / 2, -h0 / 2); c.saveLayerAlpha(None, int(255 * a)) if a < 1 else c.save()
    if lys: q = skia.Path(); q.moveTo(*LCD[0]); [q.lineTo(*z) for z in LCD[1:]]; q.close(); c.drawPath(q, P('#9dff4a', .34 * lys, bm=BM.kPlus)); c.drawPath(q, P('#7dff3a', .30 * lys, slor=60, bm=BM.kPlus))
    M = skia.Matrix(); M.setPolyToPoly([skia.Point(-6, -5), skia.Point(90, -5), skia.Point(90, 53), skia.Point(-6, 53)], [skia.Point(*z) for z in LCD]); c.concat(M); q = skia.Path(); [q.addRect(rekt(j + .05, i + .05, .92, .92)) for i, j in zip(*np.where(A))]; c.drawPath(q, P('#22330f', .20)) if 0 else None
    c.save(); c.translate(.35, .45); c.drawPath(q, P('#1c2c0c', .22)); c.restore(); c.drawPath(q, P('#121a0a', .88)); c.restore(); c.restore()
def tast_frem(s, t, t0, pr=.09): return s[:max(0, int((t - t0) / pr))]                                     # teksten tastes ind, ét bogstav ad gangen

# ---------- iPhone ----------
SK = (22.5, 21.5, 554., 1202., 86.)                                                                   # skærmen i billedet: x, y, bredde, højde, hjørne
@functools.lru_cache(None)
def _iphbag():
    def g(c):
        q = rund(1, 1, 600, 1242, 99); c.drawPath(q, forloeb((0, 0), (602, 1244), ['#6d3a4a', '#4a2230', '#5d3040'])); c.drawPath(q, P('#b98a98', .8, streg=5)); c.drawPath(rund(26, 26, 550, 268, 78), forloeb((0, 26), (0, 294), ['#7b4556', '#5a2c3b'])); c.drawPath(rund(26, 26, 550, 268, 78), P('#c79aa8', .35, streg=2.5))
        for X, Y in ((108, 96), (108, 224), (228, 160)): c.drawCircle(X, Y, 60, P('#3a1824', .8)); c.drawCircle(X, Y, 53, P('#0b0a0d')); c.drawCircle(X, Y, 34, P('#15131c')); c.drawCircle(X, Y, 20, P('#23263a')); c.drawCircle(X - 12, Y - 14, 8, P('#cfe0ff', .55))
        c.drawCircle(508, 92, 21, P('#f4ead8')); c.drawCircle(508, 160, 12, P('#120d10')); c.drawCircle(508, 224, 8, P('#120d10')); b = 150; c.translate(301 - b / 2, 700 - b * hoejde('apple') / 2); c.scale(b / 1000., b / 1000.); _flad(c, 'apple', '#c5929f')
    return flade(602, 1244, g, 1)
def iphone(c, x, y, h, skaerm=None, rot=0., a=1., grader=0., lod=0., skygge=(14, 24, 22, .5)):
    """iPhone med højden h. skaerm(c, w, h) tegner indholdet på 402 x 872 punkter (se skaerme.py). grader = drejet om sin egen akse, bagsiden har kamera og æble"""
    def g(c):
        c.drawImage(foto('iphone'), 0, 0, LIN); X, Y, w, h_, r = SK
        if skaerm: c.save(); c.clipPath(rund(X, Y, w, h_, r), True); c.translate(X, Y); c.scale(w / 402., w / 402.); skaerm(c, 402., 872.); c.restore(); c.drawPath(rund(235, 43, 128, 48, 24), P('#000000')); c.drawCircle(338, 67, 9, P('#141a2c'))
    b = h * 602 / 1244.
    if grader % 360 == 0 and not lod:
        c.save(); c.translate(x, y); c.rotate(rot)
        if skygge: c.drawPath(rund(-b / 2 + skygge[0], -h / 2 + skygge[1], b, h, b * .165), P('#000000', skygge[3] * a, slor=skygge[2]))
        c.saveLayerAlpha(None, int(255 * a)) if a < 1 else c.save(); c.scale(b / 602., b / 602.); c.translate(-301, -622); g(c); c.restore(); c.restore(); return
    drej_billede(c, flade(602, 1244, g, 1 if h < 1300 else 1.5), x, y, b, grader, .11, a, rot, lod, bag=_iphbag(), kant='#c79aa6')

# ---------- hævekort ----------
BANK = {'danske-bank': (['#0a2f57', '#002346', '#0b4a7c'], '#ffffff'), 'nordea': (['#0a0acd', '#00005e', '#2f35ff'], None), 'jyske-bank': (['#0f5a38', '#0a3a26', '#1c7a4e'], '#ffffff'), 'laan-spar': (['#c9cfe6', '#b9c0dc', '#8b958f'], None), 'mobilepay': (['#5a78ff', '#3f5be0', '#8ea2ff'], None), 'guld': (['#8a5d14', '#e8c565', '#a8741c'], '#2a1c05'), 'sort': (['#26282c', '#0b0c0e', '#33363b'], '#d9dde1')}
def _chip(c, x, y, b):
    h = b * .78; c.drawPath(rund(x, y, b, h, b * .14), forloeb((x, y), (x + b, y + h), ['#e9d9a4', '#b9995a', '#e3cf95'])); p = P('#6d5526', .75, streg=max(1.4, b * .018)); c.drawPath(rund(x, y, b, h, b * .14), p); c.drawPath(rund(x + b * .33, y + h * .22, b * .34, h * .56, b * .07), p)
    for q in (.33, .67): c.drawLine(x, y + h * q, x + b * .33, y + h * q, p); c.drawLine(x + b * .67, y + h * q, x + b, y + h * q, p); c.drawLine(x + b * q, y, x + b * q, y + h * .22, p); c.drawLine(x + b * q, y + h * .78, x + b * q, y + h, p)
@functools.lru_cache(None)
def kortbillede(bank='danske-bank', net='mastercard', navn='MAX HANSEN', nr='5413 0000 0000 0000', udloeb='12/29', bag=False):
    """hævekortet, 1012 x 638. net = mastercard, visa eller dankort. Navn og nummer er altid opdigtede"""
    F, lf = BANK.get(bank, (['#2c2f36', '#14161a', '#3b4048'], None)); mork = lum(F[0]) < .5; tx = '#ffffff' if mork else '#1b1d22'; w, h = 1012, 638
    def g(c):
        q = rund(0, 0, w, h, 44); c.save(); c.clipPath(q, True); c.drawRect(rekt(0, 0, w, h), forloeb((0, 0), (w, h), F[:2])); c.drawCircle(w * .98, h * .92, h * .74, P(F[2], .55)); c.drawCircle(w * .62, h * 1.18, h * .46, P(F[2], .35))
        if bag: c.drawRect(rekt(0, 70, w, 122), P('#0d0d0f')); c.drawRect(rekt(54, 240, 640, 84), P('#f1efe8')); [c.drawLine(54, 248 + i * 9, 694, 248 + i * 9, P('#c9c3b4', .7, streg=2)) for i in range(9)]; tekst(c, navn.title(), 90, 300, 'haand', 58, P('#20306a'), just='v'); c.drawRect(rekt(706, 240, 130, 84), P('#ffffff')); tekst(c, '123', 771, 300, 'bon', 52, P('#15171a')); tekst(c, 'Kortet tilhører banken. Findes det, så aflever det i en filial.', 54, 400, 'let', 23, P(tx, .7), just='v')
        else:
            ln = bank if bank in BIB else 'danske-bank'; hl = hoejde(ln); b = min(400., 120 / hl); c.save(); c.translate(56, 62); c.scale(b / 1000., b / 1000.); _flad(c, ln, lf); c.restore()
            if bank == 'laan-spar': tekst(c, 'Lån & Spar', 70 + b, 150, 'let', 66, P('#15161a'), just='v')
            _chip(c, 70, 224, 128); [c.drawArc(rekt(214 + i * 9 - 20 - i * 9, 274 - 13 - i * 11, 40 + i * 18, 26 + i * 22), -38, 76, False, P(tx, .9, streg=6.5)) for i in range(4)]
            for dx, f, al in ((2, '#000000', .35), (0, tx, .95)): tekst(c, nr, 68 + dx, 426 + dx, 'bon', 66, P(f, al), .02, 'v'); tekst(c, udloeb, 470 + dx, 500 + dx, 'bon', 38, P(f, al), just='v'); tekst(c, navn, 68 + dx, 578 + dx, 'bon', 42, P(f, al), .02, 'v')
            tekst(c, 'GYLDIGT', 452, 484, 'let', 13, P(tx, .8), just='h'); tekst(c, 'TIL', 452, 500, 'let', 13, P(tx, .8), just='h')
        hn = hoejde(net); b = min(210., 124 / hn); c.save(); c.translate(w - 58 - b, h - 52 - b * hn); c.scale(b / 1000., b / 1000.); _flad(c, net, '#ffffff' if net == 'visa' and mork else None); c.restore()
        p = P('#ffffff'); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [far('#ffffff', .18).toColor(), far('#ffffff', 0).toColor(), far('#000000', .14).toColor()])); c.drawRect(rekt(0, 0, w, h), p); c.restore(); c.drawPath(rund(1.5, 1.5, w - 3, h - 3, 43), P('#ffffff', .22, streg=3))
    return flade(w, h, g, 1)
def kort(c, x, y, b, grader=0., bank='danske-bank', net='mastercard', rot=0., a=1., lod=0., skygge=None, **k):
    if skygge: c.save(); c.translate(x + skygge[0], y + skygge[1]); c.rotate(rot); bb = b * max(.05, abs(math.cos(math.radians(grader)))); c.drawPath(rund(-bb / 2, -b * .315, bb, b * .63, b * .043), P('#000000', skygge[3] * a, slor=skygge[2])); c.restore()
    drej_billede(c, kortbillede(bank, net, **k), x, y, b, grader, .022, a, rot, lod, bag=kortbillede(bank, net, bag=True, **k))

# ---------- mønter ----------
MM = {20: 27., 10: 23.35, 5: 28.5, 2: 24.5, 1: 20.25, .5: 21.5}; _MF = {20: ('20kr', '20kr-dronning'), 10: ('10kr', '20kr-dronning'), 5: ('5kr', '5kr-krone'), 2: ('2kr', '5kr-krone'), 1: ('1kr', '5kr-krone'), .5: ('50oere', '50oere-krone')}
def moent(c, v, x, y, d, grader=0., rot=0., a=1., lod=0., skygge=None):
    """dansk mønt med diameteren d. Forsiden er tallet, bagsiden dronningen eller kronerne"""
    if skygge: c.save(); c.translate(x + skygge[0], y + skygge[1]); c.scale(max(.06, abs(math.cos(math.radians(grader)))), max(.06, abs(math.cos(math.radians(lod))))); c.drawCircle(0, 0, d / 2, P('#000000', skygge[3] * a, slor=skygge[2])); c.restore()
    f, b = _MF[v]; drej_billede(c, foto('moent-' + f), x, y, d, grader, .085, a, rot, lod, bag=foto('moent-' + b))
def moentregn(c, t, n=30, T=4., seed=2, vaerdier=(20, 10, 5, 2, 1, .5), st=(4.2, 9.), a=1.):
    """mønter, der falder. Små og langsomme bagest, store og hurtige forrest. Looper sømløst efter T sekunder"""
    r = R_(seed); Q = sorted([(r.uniform(0, 1), r.uniform(0, 1), r.uniform(0, 1), vaerdier[i % len(vaerdier)], int(r.integers(2, 5)) * int(r.choice([-1, 1])), r.uniform(0, 360), r.uniform(-28, 28), r.uniform(-25, 25)) for i in range(n)], key=lambda q: q[2])
    for x, f, z, v, om, g0, ro, lo in Q: d = MM[v] * lin(st[0], st[1], z ** 1.6); o = 1 + int(z > .55); k = (f + t / T * o) % 1.; moent(c, v, x * W, lin(-d, H + d, k), d, g0 + 360 * om * t / T, ro, a, lo)

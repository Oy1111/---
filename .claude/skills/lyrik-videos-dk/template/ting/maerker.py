"""Rigtige mærker: ægte logoer som vektor. De kan laves i alle materialer og drejes i 3D.

    maerker.logo(c, 'mercedes', 540, 700, 420)                          i mærkets egne farver
    maerker.logo(c, 'bmw', 540, 700, 420, 'strik')                      samme logo strikket, i træ, guld, neon, broderi, mosaik ...
    maerker.drej(c, 'mercedes', 540, 700, 420, 40 * t, 'krom')          tyk 3D-udgave, der drejer om sin egen akse
    maerker.vaeg(c, ['gucci', 'prada', 'chanel-cc'], t, T=4.)           en hel væg af logoer, der ruller. Looper efter T sekunder
    maerker.ark_over('ark.png')                                         se dem alle
De rigtige ting (bil, ur, telefon, hævekort, mønter) ligger i udklip.py. Findes et mærke ikke: python3 stile/logo.py find "navn" """
import json
from materialer import *
from materialer import _NP
BIB = json.load(open(D + '/maerker/logoer.json', encoding='utf8')) if os.path.exists(D + '/maerker/logoer.json') else {}
_lys = lambda f: lum(f if isinstance(f, str) else f['s'][len(f['s']) // 2][1])
_fl = lambda f: f if isinstance(f, str) else '#%02x%02x%02x' % tuple(int(round(np.mean([int(z[1][i:i + 2], 16) for z in f['s']]))) for i in (1, 3, 5))
def hoejde(navn): return BIB[navn]['h']
def dele(navn, b=1000., x=0., y=0., farve=None):
    """logoet som dele til materialer.lav(). farve = én farve til det hele"""
    s = b / 1000.; M = skia.Matrix(); M.setScale(s, s); M.postTranslate(x, y); U = []
    for i, z in enumerate(BIB[navn]['lag']): q = skia.Path(); svgsti(z[0], len(z) > 2).transform(M, q); U.append(Del(q, farve or _fl(z[1]), b * .035 if i else b * .045, 'logo'))
    return U
def _flad(c, navn, farve=None, ens=0):
    for z in BIB[navn]['lag']:
        p = P(farve or _fl(z[1]))
        if not farve and not ens and not isinstance(z[1], str):
            f = z[1]; pos = [q[0] for q in f['s']]; sf = [far(q[1]).toColor() for q in f['s']]; p.setShader(skia.GradientShader.MakeLinear([skia.Point(*f['l'][:2]), skia.Point(*f['l'][2:])], sf, pos) if 'l' in f else skia.GradientShader.MakeRadial(skia.Point(*f['r'][:2]), max(1, f['r'][2]), sf, pos))
        c.drawPath(svgsti(z[0], len(z) > 2), p)
def dele_op(navn, x, y, b, farve=None, h=1.6, rolle='stjerne'):
    """logoet som dele med y opad og midten i (x, y), til tegninger som bil.py og by.py"""
    U = []
    for q in dele(navn, b, 0, 0, farve): M = skia.Matrix(); M.setScale(1, -1); M.postTranslate(x - b / 2, y + b * hoejde(navn) / 2); r = skia.Path(); q.sti.transform(M, r); U.append(Del(r, q.farve, h, rolle, 0))
    return U
def logobillede(navn, mat=None, farve=None, px=900, bund=None):
    """logoet som billede, px bredt plus 40 px luft hele vejen rundt. bund = farven på en rund plade bagved"""
    if not farve and mat in ('guld', 'krom', 'trae', 'neon', 'kridt', 'blaatryk') and max(_lys(z[1]) for z in BIB[navn]['lag']) < .42: farve = '#ece7da'      # mørke logoer bliver til lyst metal, lyst træ og lyst lys
    return _logob(navn, _ver(navn), mat, farve, px, bund)
@functools.lru_cache(None)
def _ver(navn): import hashlib; return hashlib.md5(json.dumps(BIB[navn]).encode()).hexdigest()[:8]
@gemt
def _logob(navn, ver, mat, farve, px, bund):
    h = int(px * hoejde(navn)); w_, h_ = px + 80, h + 80
    if mat is None or mat == 'flad':
        S = skia.Surface(w_, h_); c = S.getCanvas(); c.clear(0)
        if bund: c.drawCircle(w_ / 2, h_ / 2, max(px, h) * .5 + 38, P(bund))
        c.translate(40, 40); c.scale(px / 1000., px / 1000.); _flad(c, navn, farve); return S.makeImageSnapshot()
    f = mat if mat in _NP or mat in ('neon', 'kridt', 'blaatryk') else 'papir'; G_ = dele(navn, px, 40, 40, farve)
    if f == 'neon': G_ = [Del(q.sti, farve or (q.farve if lum(q.farve) > .16 else '#f2f4ff'), q.h) for q in G_]
    im = lav(G_, f, w_, h_, vaegt=max(4., px * .011))
    if not farve and f not in ('guld', 'krom', 'trae', 'linoleum', 'blaatryk') and any(not isinstance(z[1], str) for z in BIB[navn]['lag']):                    # farveovergange følger med over i materialet
        A_ = []
        for ens in (0, 1): S = skia.Surface(w_, h_); c = S.getCanvas(); c.clear(0); c.translate(40, 40); c.scale(px / 1000., px / 1000.); _flad(c, navn, ens=ens); A_.append(til_np(S.makeImageSnapshot()))
        a = til_np(im); a[..., :3] = np.clip(a[..., :3] * (A_[0][..., :3] + .05) / (A_[1][..., :3] + .05), 0, 1); im = fra_np(a.astype(np.float32))
    if f != mat: a = til_np(im); g = dict(strik=lambda q: strik(q, 15, 11), mosaik=lambda q: mosaik(q, 15), perler=lambda q: perler(q, 14), pixel=lambda q: pixel(q, 9), halvtone=halvtone)[mat]; K = a[..., 3:] > .4; m = a[..., :3][K[..., 0]].mean(0) if K.any() else np.float32([.5] * 3); im = fra_np(np.dstack([g(np.where(K, a[..., :3], m)), a[..., 3]]).astype(np.float32))
    return im
def logo(c, navn, x, y, b, mat=None, rot=0., a=1., farve=None, sx=1., skygge=(8, 12, 10, .38), bund=None):
    """logoet med bredden b og midten i (x, y)"""
    im = logobillede(navn, mat, farve, 900 if b > 300 else 450, bund); n = im.width() - 80; laeg(c, im, x, y, b * im.width() / n, rot, sx, a, skygge=skygge if mat not in ('neon', 'kridt', 'blaatryk') else None)
@functools.lru_cache(64)
def _side(im, m): p = skia.Paint(AntiAlias=True); S = skia.Surface(im.width(), im.height()); c = S.getCanvas(); c.clear(0); p.setColorFilter(skia.ColorFilters.Matrix([m, 0, 0, 0, 0, 0, m, 0, 0, 0, 0, 0, m, 0, 0, 0, 0, 0, 1, 0])); c.drawImage(im, 0, 0, skia.SamplingOptions(), p); return S.makeImageSnapshot()
@functools.lru_cache(24)
def _ensfarvet(im, f):
    """billedets omrids i én farve"""
    S = skia.Surface(im.width(), im.height()); q = S.getCanvas(); q.clear(0); p = P((1, 1, 1)); p.setColorFilter(skia.ColorFilters.Blend(far(f).toColor(), BM.kSrcIn)); q.drawImage(im, 0, 0, LIN, p); return S.makeImageSnapshot()
def drej_billede(c, im, x, y, b, grader, tyk=.10, a=1., rot=0., lod=0., bag=None, kant=None):
    """drejer et udklip om den lodrette akse med tykkelse, så det ligner en rigtig genstand. lod = vip frem (grader).
    Bagsiden vises altid retvendt, aldrig i spejlskrift; bag = et andet billede til bagsiden (mønt, kort, mobil).
    kant = sidens farve. Uden den er siden en mørkere udgave af billedets egen kant"""
    v = math.radians(grader); cs, sn = math.cos(v), math.sin(v); h = b * im.height() / im.width(); T = min(b, 1.25 * h) * tyk; n = max(2, int(abs(sn) * T / 1.6) + 2); c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, math.cos(math.radians(lod))); c.saveLayerAlpha(None, int(255 * a)) if a < 1 else c.save(); k = max(abs(cs), .02); im = bag if bag is not None and cs < 0 else im; r = rekt(-b / 2, -h / 2, b, h); s = _side(im, .46 + .20 * abs(sn)) if kant is None else _ensfarvet(im, tuple(rgb(kant) * (.62 + .38 * abs(sn))))
    for i in range(n): z = (i / (n - 1) - .5) * T * (-1 if cs >= 0 else 1); c.save(); c.translate(z * -sn, 0); c.scale(k, 1); c.drawImageRect(s if i < n - 1 else im, r, LIN); c.restore()
    c.save(); c.translate(-.5 * T * sn * (-1 if cs >= 0 else 1), 0); c.scale(k, 1); g = (grader % 180) / 180.; p = P((1, 1, 1), .55 * abs(cs), bm=BM.kSrcATop); q = lin(-b, b, g); p.setShader(skia.GradientShader.MakeLinear([skia.Point(q - b * .22, -h / 2), skia.Point(q + b * .22, h / 2)], [far((1, 1, 1), 0).toColor(), far((1, 1, 1), .5 * abs(cs)).toColor(), far((1, 1, 1), 0).toColor()])); c.saveLayer(r, None); c.drawImageRect(im, r, LIN); c.drawRect(r, p); c.restore(); c.restore(); c.restore(); c.restore()
def drej(c, navn, x, y, b, grader, mat=None, tyk=.10, a=1., rot=0., farve=None, lod=0., bund=None): im = logobillede(navn, mat, farve, 900 if b > 300 else 450, bund); drej_billede(c, im, x, y, b * im.width() / (im.width() - 80), grader, tyk, a, rot, lod)
def ark_over(ud, navne=None, mat=None, n=12):
    N = navne or sorted(BIB); bw, bh = 200, 170; R = (len(N) + n - 1) // n; S = skia.Surface(n * bw, R * bh); c = S.getCanvas(); c.clear(far('#e9e6df').toColor())
    for i, k in enumerate(N):
        x, y = (i % n + .5) * bw, (i // n + .45) * bh; h = hoejde(k); b = min(158, 112 / h); lys = max(_lys(z[1]) for z in BIB[k]['lag']) > .93 and min(_lys(z[1]) for z in BIB[k]['lag']) > .8
        if lys: c.drawRect(rekt(i % n * bw, i // n * bh, bw, bh), P('#22252b'))
        logo(c, k, x, y, b, mat, skygge=None); tekst(c, k, x, (i // n + .95) * bh, 'let', 17, P('#8a8d92' if lys else '#444'))
    S.makeImageSnapshot().save(ud)
@functools.lru_cache(32)
def _flise(navne, mat, farve, b, px): return [logobillede(n, mat, farve, px) for n in navne]
def vaeg(c, navne, t=0., T=4., mat=None, farve=None, b=230, luft=1.35, skraa=-14., raekker=None, a=1., tur=1, seed=0):
    """en hel væg af logoer i rækker, der ruller hver sin vej. bredden b er for logoer, der er lige så høje som brede; brede navne bliver bredere"""
    N = list(navne); F = _flise(tuple(N), mat, farve, b, 450); trin = b * luft; R = raekker or int(2 * H / trin) + 2; c.save(); c.translate(W / 2, H / 2); c.rotate(skraa); c.saveLayerAlpha(None, int(255 * a)) if a < 1 else c.save()
    br = [min(1.9 * b, max(b, .52 * b / max(.12, hoejde(n)))) if hoejde(n) < .8 else b / max(1., hoejde(n)) for n in N]; om = sum(br) + len(N) * b * (luft - 1) * 1.4
    for r in range(R):
        y = (r - (R - 1) / 2) * trin; x0 = ((t / T * tur * (1 if r % 2 else -1)) % 1.) * om + R_(seed + r).uniform(0, om); x = -W * 1.1 - om + x0 % om; i = r * 3
        while x < W * 1.1: n = i % len(N); w = br[n]; laeg(c, F[n], x + w / 2, y, w * F[n].width() / (F[n].width() - 80.)) if x + w > -W * 1.1 else None; x += w + b * (luft - 1) * 1.4; i += 1
    c.restore(); c.restore()

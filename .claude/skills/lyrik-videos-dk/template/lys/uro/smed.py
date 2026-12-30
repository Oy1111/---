"""URMAGEREN: laver alle urets dele én gang og gemmer dem i ROD/dele.   python3 smed.py [navne ...]     (fire processer: python3 smed.py alle)

Hver del er en tegning (maske) med en affaset kant, et materiale og en børstning. fas() giver den blanke kant, og _del() regner normalerne ud af højden.
Mål: urskiven har radius 470. o = pixel pr. mål. Fotos af rapperen ligger i ROD/foto (se README)."""
import os, sys, math, functools, numpy as np, cv2, skia
from motor import Del, ROD, DELE, HER, f32
TTF = os.path.join(HER, '..', '..', 'ting', 'ttf'); FOTO = os.path.join(ROD, 'foto')
GULD, ROSA, MESSING, STAAL, BLAA, NAVY = (1., .70, .30), (.95, .52, .36), (.86, .60, .26), (.60, .61, .63), (.06, .11, .36), (.050, .075, .155)
RUBIN, CREME = (.42, .008, .022), (.80, .74, .62)
lin = lambda q: np.power(np.clip(q, 0, 1), 2.2).astype(f32)
@functools.lru_cache(20)
def _tf(n): return skia.Typeface.MakeFromFile(f'{TTF}/{n}.ttf')
def maske(b, h, fn, ss=2):
    """fn(c, p) tegner hvidt i pixels. Giver 0-1"""
    S = skia.Surface(int(b * ss), int(h * ss)); c = S.getCanvas(); c.clear(0); c.scale(ss, ss); fn(c, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); a = S.toarray()[..., 3].astype(f32) / 255; return cv2.resize(a, (int(b), int(h)), interpolation=cv2.INTER_AREA) if ss != 1 else a
def edt(m): return cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)
def fas(m, br, h=None, rund=False):
    """blank skrå kant hele vejen rundt: højden vokser de første br pixels"""
    k = np.clip(edt(m) / br, 0, 1); return ((np.sqrt(np.clip(1 - (1 - k) ** 2, 0, 1)) if rund else k) * (h if h is not None else br)).astype(f32)
def blod_(m, s, k=1.): return np.clip((cv2.GaussianBlur(m, (0, 0), s) - .5) * 6 * k + .5, 0, 1)
def git(b, h, ax=None, ay=None): y, x = np.mgrid[0:int(h), 0:int(b)].astype(f32); return x + .5 - (b / 2 if ax is None else ax), y + .5 - (h / 2 if ay is None else ay)
def stoej(b, h, s, seed=1): q = np.random.default_rng(seed).standard_normal((int(h / max(1, s / 2)) + 3, int(b / max(1, s / 2)) + 3)).astype(f32); q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 1.2), (int(b), int(h)), interpolation=cv2.INTER_CUBIC); return q / q.std()
def _del(navn, a, farve, H, ru, me, o, ax=None, ay=None, phi=None, an=0., em=0., luft=1., bl=.8, mikro=.012, seed=3):
    """farve = (r, g, b) eller billede, H = højde i pixels, phi = børsteretning (radianer), an = hvor børstet"""
    h, w = a.shape; ax = w / 2 if ax is None else ax; ay = h / 2 if ay is None else ay; H = cv2.GaussianBlur(np.asarray(H, f32) * np.ones((h, w), f32), (0, 0), bl); nx, ny = -cv2.Sobel(H, cv2.CV_32F, 1, 0, ksize=3) / 8, -cv2.Sobel(H, cv2.CV_32F, 0, 1, ksize=3) / 8
    if mikro: nx += mikro * stoej(w, h, 2, seed); ny += mikro * stoej(w, h, 2, seed + 1)
    k = 1 / np.sqrt(1 + nx * nx + ny * ny); nx *= k; ny *= k; f = np.asarray(farve, f32); f = np.broadcast_to(f, (h, w, 3)) if f.ndim == 1 else f; g = lambda q: np.broadcast_to(np.asarray(q, f32), (h, w)); an = g(an); phi = g(0. if phi is None else phi)
    A = a[..., None]; Del.gem(navn, np.dstack([f * A, a]), np.dstack([nx, ny, g(ru), g(me)]) * A, np.dstack([an * np.cos(2 * phi), an * np.sin(2 * phi), g(luft), g(em)]) * A, o, ax, ay)
def skriv(c, p, s, x, y, st, font='barlow-condensed-800', sp=0., midt=True):
    f = skia.Font(_tf(font), st); f.setSubpixel(True); b = sum(f.measureText(q) for q in s) + sp * st * (len(s) - 1); x = x - b / 2 if midt else x
    for q in s: c.drawString(q, x, y, f, p); x += f.measureText(q) + sp * st
    return b
def paa_bue(c, p, s, r, grad, st, font='barlow-condensed-800', sp=.06, ind=False):
    """tekst langs en cirkel om (0, 0). grad = midten af teksten (0 = kl. 12), ind = læses nedefra"""
    f = skia.Font(_tf(font), st); f.setSubpixel(True); B = [f.measureText(q) + sp * st for q in s]; v = grad - (sum(B) / 2 / r * 57.2958) * (1 if not ind else -1)
    for q, b in zip(s, B): d = b / 2 / r * 57.2958 * (1 if not ind else -1); v += d; c.save(); c.rotate(v); c.translate(0, -r if not ind else -r); c.rotate(180 if ind else 0); c.drawString(q, -(b - sp * st) / 2, st * .36 if ind else st * .36, f, p); c.restore(); v += d
# ---------------------------------------------------------------- tandhjul, skruer, sten
def tand(R, n, m=None, indad=False):
    """omridset af et tandhjul med n tænder og delecirkel R"""
    m = m or 2 * R / n; P = skia.Path(); ra, rf = R + .95 * m, R - 1.15 * m; p = 2 * math.pi / n
    for i in range(n):
        a = i * p
        for j, (r, d) in enumerate(((rf, -.29), (R - .3 * m, -.262), (R + .35 * m, -.20), (ra, -.10), (ra, .10), (R + .35 * m, .20), (R - .3 * m, .262), (rf, .29))):
            x, y = r * math.sin(a + d * p), -r * math.cos(a + d * p); P.lineTo(x, y) if i or j else P.moveTo(x, y)
    P.close(); return P
def hjul(navn, R, n, o, farve, eger=5, eb=None, nav=.24, fuld=False, ru=.22, an=.8, tekst=None, hul=None, m=None, br=3.2):
    m = m or 2 * R / n; S = int((R + 1.6 * m) * 2 * o) + 8; c0 = S / 2; X, Y = git(S, S); r = np.hypot(X, Y) / o; v = np.arctan2(Y, X)
    def t(c, p): c.translate(c0, c0); c.scale(o, o); c.drawPath(tand(R, n, m), p)
    a = maske(S, S, t)
    ri, rn = R - 1.15 * m - .115 * R, nav * R
    if not fuld:
        h = ((r < ri) & (r > rn)).astype(f32); w = (eb or .10 * R)
        for k in range(eger): q = k * 2 * math.pi / eger - math.pi / 2; u, z = X / o * math.cos(q) + Y / o * math.sin(q), -X / o * math.sin(q) + Y / o * math.cos(q); h *= 1 - ((np.abs(z) < w * (.5 + .22 * np.clip(1 - np.abs(r - (ri + rn) / 2) / ((ri - rn) / 2), 0, 1) * -1 + .22)) & (u > 0))
        a *= 1 - blod_(h, .03 * R * o)
    if hul: a *= 1 - np.clip((hul - r) * o + .5, 0, 1)
    Hh = fas(a, br * o / 4 * 1.6, br * o / 4 * 1.5); Hh += .8 * np.clip((ri + .05 * R - r) * o / 3, 0, 1) * -1.2 + 1.
    f = np.empty((S, S, 3), f32); f[:] = farve
    if tekst:
        def g(c, p): c.translate(c0, c0); c.scale(o, o); [paa_bue(c, p, s, rr, gr, st) for s, rr, gr, st in tekst]
        q = maske(S, S, g); Hh -= 1.6 * q; f = f * (1 - .88 * q[..., None]) + f32((.02, .02, .03)) * .88 * q[..., None]
    _del(navn, a, f, Hh, ru, 1., o, phi=v + math.pi / 2, an=an)
def skrue(navn, R, o, farve=BLAA, vinkel=20):
    S = int(2 * R * o) + 8; X, Y = git(S, S); r = np.hypot(X, Y) / o; a = np.clip((R - r) * o + .5, 0, 1); q = math.radians(vinkel); z = np.abs(-X / o * math.sin(q) + Y / o * math.cos(q)); s = np.clip((.17 * R - z) * o * .8 + .5, 0, 1); H = fas(a, .16 * R * o, .13 * R * o, True) + .10 * R * o * np.sqrt(np.clip(1 - (r / R) ** 2, 0, 1)) - .22 * R * o * s; f = np.empty((S, S, 3), f32); f[:] = farve; f *= 1 - .75 * s[..., None]; _del(navn, a, f, H, .10 + .3 * s, 1., o, luft=1 - .6 * s, mikro=.006)
def sten(navn, R, o, kant=1.45):
    """rubin i en guldring"""
    S = int(2 * R * kant * o) + 8; X, Y = git(S, S); r = np.hypot(X, Y) / o; a = np.clip((R * kant - r) * o + .5, 0, 1); g = np.clip((r - R) * o + .5, 0, 1); hul = np.clip((.22 * R - r) * o + .5, 0, 1); H = g * R * o * .30 * np.sqrt(np.clip(1 - ((r - R * (1 + kant) / 2) / (R * (kant - 1) / 2 + 1e-6)) ** 2, 0, 1)) + (1 - g) * R * o * (.18 * np.sqrt(np.clip(1 - (r / R) ** 2, 0, 1))) - .3 * R * o * np.clip((.55 * R - r) / (.55 * R), 0, 1) ** 1.5 * (1 - g)
    f = np.empty((S, S, 3), f32); v = np.arctan2(Y, X); inde = f32(RUBIN) * (.7 + .9 * np.clip(r / R, 0, 1) ** 3 + .25 * np.cos(v * 3 + 1))[..., None]; f[:] = inde * (1 - g[..., None]) + f32(GULD) * g[..., None]; f *= 1 - .8 * hul[..., None]; _del(navn, a, f, H, .07 + .12 * g, g, o, em=(1 - g) * .35 * (1 - hul), mikro=.004)
# ---------------------------------------------------------------- skiven
R0 = 470.; O_ = 1.6; HJ = (112., 104.); HJB = 158.          # skivens radius, pixel pr. mål, hjertets plads og bredde
AAB = (0., 292., 92.); TAEL = (352., 0., 150., 58.)           # den runde åbning (x, y, radius) og tællerens vindue (x, y, b, h)
def hjerte(b, x=0., y=0.):
    """et hjerte med bredden b og midten i (x, y)"""
    s = b / 2.; P = skia.Path(); P.moveTo(x, y + .92 * s); P.cubicTo(x - .42 * s, y + .58 * s, x - 1.0 * s, y + .22 * s, x - 1.0 * s, y - .30 * s); P.cubicTo(x - 1.0 * s, y - .70 * s, x - .72 * s, y - .88 * s, x - .50 * s, y - .88 * s); P.cubicTo(x - .24 * s, y - .88 * s, x - .06 * s, y - .72 * s, x, y - .50 * s); P.cubicTo(x + .06 * s, y - .72 * s, x + .24 * s, y - .88 * s, x + .50 * s, y - .88 * s); P.cubicTo(x + .72 * s, y - .88 * s, x + 1.0 * s, y - .70 * s, x + 1.0 * s, y - .30 * s); P.cubicTo(x + 1.0 * s, y + .22 * s, x + .42 * s, y + .58 * s, x, y + .92 * s); P.close(); return P
def foto(navn, skala, px, py, S, o):
    """rapperen klippet fri, lagt så fotoets (px, py) sidder i skivens midte. Giver (gråtone, alfa)"""
    q = cv2.imread(f'{FOTO}/{navn}_fri.png', cv2.IMREAD_UNCHANGED).astype(f32) / 255; g = q[..., :3] @ f32((.16, .52, .32)); a = q[..., 3]; g = cv2.createCLAHE(1.6, (6, 6)).apply((g * 255).astype(np.uint8)).astype(f32) / 255; k = skala * o; M = f32([[k, 0, S / 2 - px * k], [0, k, S / 2 - py * k]]); w = lambda z: cv2.warpAffine(z, M, (S, S), flags=cv2.INTER_CUBIC); return np.clip(w(g), 0, 1), np.clip(w(a), 0, 1), w(np.ones_like(a))
def skive(navn, fnavn, skala, px, py, bund=170., gam=1., hel=True):
    o = O_; S = int(2 * R0 * o) + 8; X, Y = git(S, S); x, y = X / o, Y / o; r = np.hypot(x, y); v = np.arctan2(Y, X); a = np.clip((R0 - r) * o + .5, 0, 1); g, m, inde = foto(fnavn, skala, px, py, S, o)
    m = m * np.clip((bund + 60 - y) / 90, 0, 1) * np.clip((412 - r) / 16, 0, 1) * inde; lys = np.clip((g - .03) / .90, 0, 1) ** gam
    lo, mid, hi = f32((.006, .010, .024)), f32((.16, .155, .165)), f32((.86, .79, .66)); per = np.where(lys[..., None] < .5, lo + (mid - lo) * (lys[..., None] * 2), mid + (hi - mid) * (lys[..., None] * 2 - 1))
    f = np.empty((S, S, 3), f32); f[:] = NAVY; f *= (1.15 - .75 * (r / R0) ** 2)[..., None]
    f = f * (1 - m[..., None]) + per * m[..., None]; me = 1 - m; ru = .30 + .28 * m; an = .9 * (1 - m); H = np.zeros((S, S), f32)
    # minutringen: trykt i creme på en smal, sænket ring
    ring = np.clip((r - 414) * o + .5, 0, 1); f = f * (1 - ring[..., None]) + f32((.012, .018, .042)) * ring[..., None]; H -= 2. * ring; me = me * (1 - .5 * ring)
    def tik(c, p):
        c.translate(S / 2, S / 2); c.scale(o, o)
        for i in range(240): c.save(); c.rotate(i * 1.5); l, b = (15, 2.6) if i % 20 == 0 else (12, 1.5) if i % 4 == 0 else (6, .7); c.drawRect(skia.Rect.MakeXYWH(-b / 2, -462, b, l), p); c.restore()
        paa_bue(c, p, 'NOAH CARTER', 431, 211, 17, sp=.16, ind=True); paa_bue(c, p, 'VIS DIT HJERTE', 431, 149, 17, sp=.16, ind=True)
    q = maske(S, S, tik); f = f * (1 - q[..., None]) + f32(CREME) * q[..., None]; me = me * (1 - q)
    # små tekster ved åbningerne
    def smaa(c, p):
        c.translate(S / 2, S / 2); c.scale(o, o); skriv(c, p, 'HUN VÅGNER OM', TAEL[0], TAEL[1] - 40, 17, sp=.07)
    q = maske(S, S, smaa); f = f * (1 - q[..., None]) + f32(CREME) * q[..., None]; me = me * (1 - q)
    # huller
    hul = np.clip((AAB[2] - np.hypot(x - AAB[0], y - AAB[1])) * o + .5, 0, 1); qx, qy = np.abs(x - TAEL[0]) - TAEL[2] / 2 + 9, np.abs(y - TAEL[1]) - TAEL[3] / 2 + 9; sd = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - 9; hul = np.maximum(hul, np.clip(-sd * o + .5, 0, 1)); a = a * (1 - hul)
    H += .5 * np.sin(v * 180) * np.clip((r - 60) / 60, 0, 1) * (1 - m) * (1 - ring) * .35          # solstråler i metallet
    def hjt(c, p): c.translate(S / 2, S / 2); c.scale(o, o); c.drawPath(hjerte(HJB, *HJ), p)
    hj = maske(S, S, hjt)
    if hel: _del(navn, a, f, H, ru, me, o, phi=v, an=an, mikro=.006)
    if navn == 'skive':
        _del('skive_hul', a * (1 - hj), f, H, ru, me, o, phi=v, an=an, mikro=.006)
        # lågen i to halvdele med et zigzag-brud ned gennem midten
        Z = [(0, -.62), (.10, -.36), (-.12, -.12), (.12, .16), (-.08, .44), (.02, 1.1)]; s = HJB / 2
        def venstre(c, p):
            c.translate(S / 2, S / 2); c.scale(o, o); c.translate(*HJ); P = skia.Path(); P.moveTo(-200, -200); P.lineTo(0, -200)
            for u, w in Z: P.lineTo(u * s, w * s)
            P.lineTo(-200, 200); P.close(); c.drawPath(P, p)
        ve = maske(S, S, venstre)
        for n, k in (('laag_v', ve), ('laag_h', 1 - ve)):
            d = hj * k; x0, y0 = int(S / 2 + (HJ[0] - 100) * o), int(S / 2 + (HJ[1] - 100) * o); u = slice(y0, y0 + int(200 * o)), slice(x0, x0 + int(200 * o)); _del(n, d[u], f[u], (H + fas(d, 5, 3.5))[u], ru[u] * .8, np.maximum(me, np.clip(1 - edt(d) / 4, 0, 1) * .9)[u], o, phi=v[u], an=an[u], mikro=.006)
def ring(navn, r0, r1, o, farve, profil='rund', ru=.12, an=0., h=1.):
    S = int(2 * r1 * o) + 10; X, Y = git(S, S); r = np.hypot(X, Y) / o; a = np.clip((r1 - r) * o + .5, 0, 1) * np.clip((r - r0) * o + .5, 0, 1); k = np.clip((r - r0) / (r1 - r0), 0, 1); w = (r1 - r0) * o
    H = {'rund': w * .5 * np.sqrt(np.clip(1 - (2 * k - 1) ** 2, 0, 1)), 'skraa': w * .55 * k, 'flad': np.minimum(np.minimum(k, 1 - k) * w, 3.)}[profil] * h; _del(navn, a, farve, H, ru, 1., o, phi=np.arctan2(Y, X) + math.pi / 2, an=an, mikro=.004)
def ramme(navn, P, b, o, farve=GULD, stor=220):
    """en guldtråd langs en form (P i mål om (0, 0))"""
    S = int(stor * o)
    def t(c, p): c.translate(S / 2, S / 2); c.scale(o, o); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(b); p.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(P, p)
    a = maske(S, S, t); d = edt(a); w = b * o / 2; _del(navn, a, farve, w * 1.0 * np.sqrt(np.clip(1 - (1 - np.clip(d / w, 0, 1)) ** 2, 0, 1)), .13, 1., o, mikro=.004, bl=.6)
def viser(navn, L, b, o, farve, spids='svaerd', hale=60, tekst=None, pl=None, plf=CREME, plt=(.02, .03, .08), fac=True):
    """en facetteret viser, der peger op. pl = (afstand fra navet, radius, tekst): en rund emaljeplade, som altid bliver tegnet for sig og står lige op"""
    S = int((b + 60) * o), int((L + hale + 40) * o); ax, ay = S[0] / 2, (L + 20) * o; X, Y = git(*S, ax, ay); x, y = X / o, Y / o
    def t(c, p):
        c.translate(ax, ay); c.scale(o, o); P = skia.Path()
        if spids == 'svaerd': P.moveTo(0, -L); P.lineTo(b * .5, -L + b * 2.6); P.lineTo(b * .34, 0); P.lineTo(b * .22, hale); P.lineTo(-b * .22, hale); P.lineTo(-b * .34, 0); P.lineTo(-b * .5, -L + b * 2.6); P.close(); c.drawPath(P, p)
        elif spids == 'hjerte': P.moveTo(-b * .26, hale); P.lineTo(-b * .30, -L + 1.9 * b); P.lineTo(b * .30, -L + 1.9 * b); P.lineTo(b * .26, hale); P.close(); c.drawPath(P, p); c.save(); c.translate(0, -L + 1.05 * b); c.rotate(180); c.drawPath(hjerte(b * 1.9), p); c.restore(); P2 = skia.Path(); P2.moveTo(-b * .2, -L + .3 * b); P2.lineTo(0, -L - .55 * b); P2.lineTo(b * .2, -L + .3 * b); P2.close(); c.drawPath(P2, p)
        else: c.drawRect(skia.Rect.MakeLTRB(-b / 2, -L, b / 2, hale), p); c.drawCircle(0, hale - 8, b * 2.4, p)
        c.drawCircle(0, 0, 23 if b > 8 else 11, p)
    a = maske(*S, t); d = edt(a); w = b * o / 2; H = np.minimum(d, w) * .62 if fac else np.sqrt(np.clip(1 - (1 - np.clip(d / w, 0, 1)) ** 2, 0, 1)) * w; nv = np.hypot(x, y); H = np.where(nv < 21, np.minimum(H, 4.) + 2 * np.sqrt(np.clip(1 - (nv / 21) ** 2, 0, 1)), H); _del(navn, a, farve, H, .13, 1., o, ax, ay, mikro=.005, bl=.7)
def plade(navn, r, tekst, o, farve=CREME, blaek=(.012, .02, .06), kant=GULD, st=None):
    S = int(2 * (r + 5) * o) + 6; X, Y = git(S, S); q = np.hypot(X, Y) / o; a = np.clip((r + 4 - q) * o + .5, 0, 1); g = np.clip((q - r) * o + .5, 0, 1); T = maske(S, S, lambda c, p: (c.translate(S / 2, S / 2), c.scale(o, o), skriv(c, p, tekst, 0, (st or r * .98) * .355, st or r * .98))); f = np.empty((S, S, 3), f32); f[:] = farve; f = f * (1 - T[..., None]) + f32(blaek) * T[..., None]; f = f * (1 - g[..., None]) + f32(kant) * g[..., None]; H = g * 3.2 * o * .5 * np.sqrt(np.clip(1 - ((q - r - 2) / 2) ** 2, 0, 1)) + (1 - g) * 2.2 * o * np.sqrt(np.clip(1 - (q / (r * 1.02)) ** 2, 0, 1)); _del(navn, a, f, H, .10, g, o, mikro=.003)
def indeks():
    """de tolv timestave i guld"""
    o = O_; S = int(2 * R0 * o) + 8
    def t(c, p):
        c.translate(S / 2, S / 2); c.scale(o, o)
        for i in (0, 1, 2, 4, 5, 7, 8, 9, 10, 11):          # vinduerne sidder ved 3 og 6
            c.save(); c.rotate(30 * i)
            for dx in ((-9, 9) if i == 0 else (0,)): c.drawRoundRect(skia.Rect.MakeXYWH(dx - 6, -411, 12, 46 if i not in (3, 6) else 20), 1.5, 1.5, p)
            c.restore()
    a = maske(S, S, t); d = edt(a); _del('indeks', a, GULD, np.minimum(d, 6 * o) * .8, .11, 1., o, mikro=.004)
def billedskive():
    """emaljeskiven bag den runde åbning: måne, jordklode, hus med lys i vinduet og sol. Hvert billede sidder 190 fra midten"""
    o = 2.2; r1 = 296.; S = int(2 * r1 * o) + 6; X, Y = git(S, S); r = np.hypot(X, Y) / o; a = np.clip((r1 - r) * o + .5, 0, 1); rg = np.random.default_rng(4); f = np.empty((S, S, 3), f32); f[:] = (.010, .020, .070); me = np.zeros((S, S), f32); em = np.zeros((S, S), f32); H = np.zeros((S, S), f32); n = 500; px, py = rg.uniform(4, S - 4, (2, n)).astype(int)
    for x, y, k in zip(px, py, rg.uniform(.15, 1, n) ** 2): cv2.circle(f, (int(x), int(y)), 1 if k < .6 else 2, (.8 * k + .1, .7 * k + .1, .45 * k + .08), -1, cv2.LINE_AA)
    def kugle(fil, lon, R, ly):
        T = lin(cv2.imread(f'{FOTO}/{fil}.jpg')[..., ::-1].astype(f32) / 255); s = int(2 * R * o); u, w = git(s, s); u, w = u / (R * o), w / (R * o); z = np.sqrt(np.clip(1 - u * u - w * w, 0, 1)); la = np.arcsin(np.clip(-w, -1, 1)); lo = np.arctan2(u, z) + math.radians(lon); hh, ww = T.shape[:2]; I = cv2.remap(T, (((lo / (2 * math.pi) + .5) % 1) * (ww - 1)).astype(f32), ((.5 - la / math.pi) * (hh - 1)).astype(f32), cv2.INTER_LINEAR); sh = np.clip(u * ly[0] + w * ly[1] + z * ly[2], 0, 1) ** .8; return I * (sh * 1.15 + .02)[..., None], np.clip((1 - np.hypot(u, w)) * R * o + .5, 0, 1)
    for i, art in enumerate(('maane', 'jord', 'hus', 'sol')):
        q = math.radians(90 * i); cx, cy = S / 2 + 190 * o * math.sin(q), S / 2 - 190 * o * math.cos(q); s = int(176 * o); L = np.zeros((s, s, 3), f32); A = np.zeros((s, s), f32); E_ = np.zeros((s, s), f32); G = np.zeros((s, s), f32)
        if art in ('maane', 'jord'):
            I, k = kugle('moon' if i == 0 else 'earth_daymap', 0 if i == 0 else 10, 62, (-.5, -.35, .8)); e = (s - I.shape[0]) // 2; L[e:e + I.shape[0], e:e + I.shape[1]] = I * (1.5 if i == 0 else 2.2); A[e:e + I.shape[0], e:e + I.shape[1]] = k; E_ = A * .55
        elif art == 'hus':
            def hs(c, p): c.translate(s / 2, s / 2); c.scale(o, o); P = skia.Path(); P.moveTo(-56, 60); P.lineTo(-56, -8); P.lineTo(0, -58); P.lineTo(56, -8); P.lineTo(56, 60); P.close(); c.drawPath(P, p); c.drawRect(skia.Rect.MakeXYWH(26, -56, 14, 34), p)
            def vi(c, p): c.translate(s / 2, s / 2); c.scale(o, o); c.drawRoundRect(skia.Rect.MakeXYWH(-40, 0, 32, 30), 2, 2, p); c.drawRoundRect(skia.Rect.MakeXYWH(10, 0, 30, 60), 3, 3, p)
            A = maske(s, s, hs); W_ = maske(s, s, vi); kr = maske(s, s, lambda c, p: (c.translate(s / 2, s / 2), c.scale(o, o), c.drawRect(skia.Rect.MakeXYWH(-25.5, 0, 3, 30), p), c.drawRect(skia.Rect.MakeXYWH(-40, 13.5, 32, 3), p))); W_ = W_ * (1 - kr); L[:] = GULD; L = L * (1 - W_[..., None]) + f32((1., .55, .16)) * W_[..., None]; E_ = W_ * 2.4; G = A * (1 - W_)
        else:
            def so(c, p):
                c.translate(s / 2, s / 2); c.scale(o, o); c.drawCircle(0, 0, 34, p)
                for k in range(16): c.save(); c.rotate(22.5 * k); P = skia.Path(); P.moveTo(-6, -38); P.lineTo(0, -66 if k % 2 == 0 else -56); P.lineTo(6, -38); P.close(); c.drawPath(P, p); c.restore()
            A = maske(s, s, so); L[:] = (1., .62, .18); E_ = A * .5; G = A
        M = cv2.getRotationMatrix2D((s / 2, s / 2), -90. * i, 1); L, A, E_, G = [cv2.warpAffine(z, M, (s, s)) for z in (L, A, E_, G)]; x0, y0 = int(cx - s / 2), int(cy - s / 2); u = slice(y0, y0 + s), slice(x0, x0 + s); f[u] = f[u] * (1 - A[..., None]) + L * A[..., None]; em[u] = np.maximum(em[u], E_); me[u] = np.maximum(me[u], G); H[u] += fas(G, 5, 4) if G.max() > 0 else 0
    _del('billedskive', a, f, H, .20, me, o, em=em, mikro=.004)
def tal(navn='tal', o=4.):
    """tallene 0-9 under hinanden på en rulle: hvert felt er 42 x 62"""
    b, h = int(42 * o), int(62 * o * 11); T = maske(b, h, lambda c, p: (c.scale(o, o), [skriv(c, p, str(i % 10), 21, 62 * i + 51, 58) for i in range(11)])); f = np.empty((h, b, 3), f32); f[:] = (.018, .026, .055); f = f * (1 - T[..., None]) + f32(CREME) * T[..., None]; X, Y = git(b, h); H = np.minimum(np.minimum(np.arange(b), np.arange(b)[::-1]), 4)[None] * np.ones((h, 1), f32) * .6; _del(navn, np.ones((h, b), f32), f, H, .34, 0., o, 0, 0, mikro=.01, em=T * .10)
    _del('rul', np.ones((240, 240), f32), (.018, .026, .055), 0, .34, 0., 1., mikro=.01); X, Y = git(60, 60); _del('prik', np.clip(24 - np.hypot(X, Y), 0, 1), CREME, 0, .34, 0., 6., em=.10)
# ---------------------------------------------------------------- glasset: revner og fingeraftryk (mål i skivens mål, gemt som billeder)
def glas():
    S = 1400; o = S / 940.; rg = np.random.default_rng(11); cx, cy = S / 2 - 236 * o, S / 2 - 196 * o; K = np.zeros((S, S), f32); V = np.zeros((S, S), f32); arme = []
    for i in range(15):
        v = i / 15 * 2 * math.pi + rg.normal(0, .13); x, y, r = cx, cy, 0; L = rg.choice([1200, 520, 300]) * rg.uniform(.7, 1.1); P = [(x, y)]
        while r < L: d = rg.uniform(16, 46); v += rg.normal(0, .075); x += d * math.cos(v); y += d * math.sin(v); r += d; P.append((x, y))
        arme.append(P); q = np.array(P, f32); n = len(q)
        for j in range(n - 1): cv2.line(K, tuple(int(z * 8) for z in q[j]), tuple(int(z * 8) for z in q[j + 1]), 1., 2 if j < n * .5 else 1, cv2.LINE_AA, 3)
    for r in (34, 72, 128, 205):
        for i in range(15):
            if rg.random() < (.12, .2, .42, .6)[(34, 72, 128, 205).index(r)]: continue
            g = lambda P: min(P, key=lambda z: abs(math.hypot(z[0] - cx, z[1] - cy) - r * o)); a, b = g(arme[i]), g(arme[(i + 1) % 15]); m = ((a[0] + b[0]) / 2 + rg.normal(0, 5), (a[1] + b[1]) / 2 + rg.normal(0, 5)); [cv2.line(K, tuple(int(z * 8) for z in u), tuple(int(z * 8) for z in w), 1., 1, cv2.LINE_AA, 3) for u, w in ((a, m), (m, b))]
    y, x = np.mgrid[0:S, 0:S].astype(f32); r = np.hypot(x - cx, y - cy) / o; K += np.clip(1 - r / 11, 0, 1) * 1.2 * (stoej(S, S, 3, 5) > .1)
    np.save(f'{DELE}/revner.npy', np.dstack([np.clip(K, 0, 1), r]).astype(f32))
    # fingeraftrykket: en hvirvel af linjer
    s = 560; x, y = git(s, s); x, y = x / 150., y / 205.; m = np.clip((1 - (np.hypot(x, y) ** 2.4)) * 5, 0, 1); n1, n2 = stoej(s, s, 70, 7), stoej(s, s, 26, 8); u, w = x + .10 * n1, y + .06 * n1 + .12; bue = np.hypot(u * (1.25 + .25 * w), np.where(w < 0, w * 1.05, w * .62)) * 1.0 + .035 * n2; L = .5 + .5 * np.sin(bue * 2 * math.pi * 15.5 + .6 * np.arctan2(w, u)); L = np.clip((L - .36) * 3.2, 0, 1); pl = np.clip(.72 + .32 * stoej(s, s, 40, 9) + .18 * stoej(s, s, 5, 10), 0, 1); por = np.clip((stoej(s, s, 6, 12) - 1.9) * 4, 0, 1); A = m * L * pl * (1 - por); np.save(f'{DELE}/aftryk.npy', np.dstack([A, m * .5]).astype(f32))
# ---------------------------------------------------------------- værket under skiven
def bro(navn, P, b, h, o, tekst=(), huller=(), vinkel=18., farve=NAVY, skr=14., br=2.6, ru=.30, lys=1.):
    """en bro: blank affaset kant, Genève-striber og indgraveret tekst i guld. P = form i mål, huller = [(x, y, r)] eller stier"""
    S = int(b * o), int(h * o); ax, ay = S[0] / 2, S[1] / 2; X, Y = git(*S); q = math.radians(vinkel); u = (X * math.cos(q) + Y * math.sin(q)) / o; v = u / skr + (.5 if skr > 500 else 0); fr = v - np.floor(v)
    a = maske(*S, lambda c, p: (c.translate(ax, ay), c.scale(o, o), c.drawPath(P, p)))
    for hh in huller:
        g = maske(*S, lambda c, p: (c.translate(ax, ay), c.scale(o, o), c.drawPath(hh, p) if isinstance(hh, skia.Path) else c.drawCircle(hh[0], hh[1], hh[2], p))); a = a * (1 - g)
    T = maske(*S, lambda c, p: (c.translate(ax, ay), c.scale(o, o), [skriv(c, p, *t) if not callable(t) else t(c, p) for t in tekst])) if tekst else np.zeros(S[::-1], f32)
    k = np.clip(edt(a) / (br * o), 0, 1); H = k * br * o * .85 + (np.abs(fr - .5) * .55 * o * .5) * (k >= 1) - 1.1 * o * .5 * T; f = np.empty((*S[::-1], 3), f32); f[:] = np.asarray(farve) * lys; kant = ((k < 1) * 1.)[..., None]; f = f * (1 - kant) + f32((.30, .33, .42)) * kant; f = f * (1 - T[..., None]) + f32(GULD) * T[..., None]
    _del(navn, a, f, H, ru * (1 - .7 * kant[..., 0]) * (1 - .4 * T), 1., o, phi=q + math.pi / 2 + .35 * (fr - .5), an=.85 * (1 - kant[..., 0]) * (1 - T), mikro=.007, bl=.9)
def bundplade():
    """perlage: hundredvis af små, runde slibninger oven på hinanden"""
    R = 520.; o = 2.0; S = int(2 * R * o) + 8; X, Y = git(S, S); r = np.hypot(X, Y) / o; a = np.clip((R - r) * o + .5, 0, 1); tr = 15. * o; rr = 11.5 * o; PH = np.zeros((S, S), f32); D = np.zeros((S, S), f32); n = int(S / tr) + 2; yy, xx = np.mgrid[-int(rr):int(rr) + 1, -int(rr):int(rr) + 1].astype(f32); m = np.hypot(xx, yy) < rr; ph = np.arctan2(yy, xx) + math.pi / 2; dd = np.hypot(xx, yy) / rr; k = int(rr)
    for j in range(n):
        for i in range(n):
            cx, cy = int(i * tr + (tr / 2 if j % 2 else 0)), int(j * tr * .87)
            if cx < k or cy < k or cx >= S - k - 1 or cy >= S - k - 1: continue
            s = slice(cy - k, cy + k + 1), slice(cx - k, cx + k + 1); PH[s] = np.where(m, ph, PH[s]); D[s] = np.where(m, dd, D[s])
    f = np.empty((S, S, 3), f32); f[:] = f32(NAVY) * .72; _del('bundplade', a, f, .22 * D, .46, 1., o, phi=PH, an=.42, mikro=.008, bl=1.)
def uro():
    """uroen: guldhjul med to arme og vægtskruer, og hjertet af rosaguld, der sidder på akslen"""
    o = 4.; R = 112.; S = int((R + 12) * 2 * o); X, Y = git(S, S); r = np.hypot(X, Y) / o; v = np.arctan2(Y, X); a = np.clip((R - r) * o + .5, 0, 1) * np.clip((r - R + 13) * o + .5, 0, 1); arm = (np.abs(Y / o) < 6.5 + 4 * np.clip(r / R, 0, 1) ** 4) * (r < R - 5); a = np.maximum(a, cv2.GaussianBlur(arm.astype(f32), (0, 0), 1)); a = np.maximum(a, np.clip((20 - r) * o + .5, 0, 1)); H = fas(a, 3 * o, 2.6 * o)
    def sk(c, p):
        c.translate(S / 2, S / 2); c.scale(o, o)
        for i in range(16): c.save(); c.rotate(11.25 + i * 22.5); c.drawRoundRect(skia.Rect.MakeXYWH(-4.6, -R - 7.5, 9.2, 10), 1.6, 1.6, p); c.restore()
    s = maske(S, S, sk); H = np.maximum(H, fas(s, 2.6 * o, 2.4 * o, True)); a2 = np.maximum(a, s); f = np.empty((S, S, 3), f32); f[:] = GULD; _del('uro', a2, f, H, .15, 1., o, phi=v + math.pi / 2, an=.7 * (1 - s), mikro=.005)
    for navn, b, fv in (('hjerte', 104., (.93, .30, .20)),):
        S = int((b + 16) * o); a = maske(S, S, lambda c, p: (c.translate(S / 2, S / 2), c.scale(o, o), c.drawPath(hjerte(b), p))); d = edt(a) / o; H = o * 17 * np.sqrt(np.clip(1 - (1 - np.clip(d / 26, 0, 1)) ** 2, 0, 1)); H = cv2.GaussianBlur(H, (0, 0), 5) * a; _del(navn, a, fv, H, .11, 1., o, mikro=.003, bl=1.2)
def medaljon(navn, fnavn=None, skala=1., px=0., py=0., tekst=None, R=84., o=4., gam=1.):
    S = int(2 * (R + 9) * o) + 6; X, Y = git(S, S); r = np.hypot(X, Y) / o; v = np.arctan2(Y, X); a = np.clip((R + 8 - r) * o + .5, 0, 1); g = np.clip((r - R) * o + .5, 0, 1); f = np.empty((S, S, 3), f32); me = np.ones((S, S), f32); H = np.zeros((S, S), f32); an = np.zeros((S, S), f32)
    if fnavn: q, _, m = foto(fnavn, skala, px, py, S, o); q = np.clip(q * m + .015, 0, 1) ** gam; lo, mi, hi = f32((.006, .009, .022)), f32((.15, .14, .15)), f32((.86, .78, .65)); q = q[..., None]; f[:] = np.where(q < .5, lo + (mi - lo) * q * 2, mi + (hi - mi) * (q * 2 - 1)); me = g.copy(); H += (1 - g) * 5 * o * np.sqrt(np.clip(1 - (r / (R * 1.06)) ** 2, 0, 1))
    else:
        f[:] = MESSING; an = .85 * (1 - g); T = maske(S, S, lambda c, p: (c.translate(S / 2, S / 2), c.scale(o, o), [skriv(c, p, *t) for t in tekst])); H -= 2.4 * T; f = f * (1 - .92 * T[..., None])
    f = f * (1 - g[..., None]) + f32(GULD) * g[..., None]; H = H * (1 - g) + g * 4 * o * np.sqrt(np.clip(1 - ((r - R - 4) / 4) ** 2, 0, 1)); _del(navn, a, f, H, .13, me, o, phi=v + math.pi / 2, an=an, mikro=.004)
def klokke():
    o = 3.4; R = 74.; S = int(2 * R * o) + 8; X, Y = git(S, S); r = np.hypot(X, Y) / o; a = np.clip((R - r) * o + .5, 0, 1); H = o * (24 * np.sqrt(np.clip(1 - (r / R) ** 2, 0, 1)) + 2.2 * np.exp(-((r - 52) / 2.4) ** 2) + 1.6 * np.exp(-((r - 22) / 1.8) ** 2)); _del('klokke', a, (.78, .77, .74), H, .09, 1., o, phi=np.arctan2(Y, X) + math.pi / 2, an=.35, mikro=.003)
    def ha(c, p): c.translate(60 * o, 210 * o); c.scale(o, o); c.drawRect(skia.Rect.MakeXYWH(-4.5, -160, 9, 175), p); c.drawRoundRect(skia.Rect.MakeXYWH(-24, -186, 48, 34), 7, 7, p); c.drawCircle(0, 0, 15, p)
    a = maske(120 * o, 240 * o, ha); _del('hammer', a, STAAL, fas(a, 5 * o * .7, 4 * o, True), .12, 1., o, 60 * o, 210 * o, mikro=.004)
def reserve():
    """gangreserven: HELE NATTEN ... TOM"""
    o = 4.; b, h = 270, 250; ax, ay = b * o / 2, 176 * o; S = int(b * o), int(h * o); X, Y = git(*S, ax, ay); r = np.hypot(X, Y) / o; v = np.degrees(np.arctan2(X, -Y))
    def fo(c, p): c.translate(ax, ay); c.scale(o, o); P = skia.Path(); P.addRoundRect(skia.Rect.MakeLTRB(-130, -168, 130, 66), 60, 60); c.drawPath(P, p)
    a = maske(*S, fo); f = np.empty((*S[::-1], 3), f32); f[:] = NAVY; k = np.clip(edt(a) / (3 * o), 0, 1); H = k * 3 * o * .9; kant = (k < 1)[..., None]; f = np.where(kant, f32((.32, .35, .44)), f)
    bue = np.clip((r - 88) * o, 0, 1) * np.clip((104 - r) * o, 0, 1) * np.clip((80 - np.abs(v)) * 6, 0, 1); q = np.clip((v + 80) / 160, 0, 1)[..., None]; fv = np.where(q > .30, f32(CREME), f32((.55, .012, .03))); f = f * (1 - bue[..., None]) + fv * bue[..., None]; H -= bue * 1.6
    def te(c, p): c.translate(ax, ay); c.scale(o, o); [paa_bue(c, p, s, 121, g, 15.5, sp=.07) for s, g in (('HELE NATTEN', 60), ('EN TIME', 13), ('ET KYS', -27), ('TOM', -66))]; skriv(c, p, 'GANGRESERVE', 0, 46, 17, sp=.14); [(c.save(), c.rotate(-80 + 16 * i), c.drawRect(skia.Rect.MakeXYWH(-.9, -86, 1.8, 9 if i % 5 else 14), p), c.restore()) for i in range(11)]
    T = maske(*S, te); f = f * (1 - T[..., None]) + f32(CREME) * T[..., None]; me = (1 - bue) * (1 - T); _del('reserve', a, f, H, .30, me, o, ax, ay, phi=math.pi / 2 + .3, an=.8 * me * (1 - kant[..., 0]), em=bue * .06, mikro=.006); viser('reservenaal', 84, 9, 4., (.75, .02, .035), 'svaerd', 22)
def seddel():
    """reparationssedlen fra urmageren"""
    o = 2.2; b, h = 520, 150; S = int(b * o), int(h * o); a = maske(*S, lambda c, p: (c.scale(o, o), c.drawRoundRect(skia.Rect.MakeXYWH(2, 2, b - 4, h - 4), 9, 9, p))); a *= 1 - maske(*S, lambda c, p: (c.scale(o, o), c.drawCircle(30, h / 2, 10, p))); f = np.empty((*S[::-1], 3), f32); f[:] = (.66, .57, .42); f *= (1 + .05 * stoej(*S, 5, 2) + .05 * stoej(*S, 60, 4))[..., None]
    def tr(c, p): c.scale(o, o); skriv(c, p, 'REPARATION', 58, 38, 23, sp=.10, midt=False); [c.drawRect(skia.Rect.MakeXYWH(58, y, 440, 1.2), p) for y in (92, 134)]; skriv(c, p, 'NAVN', 58, 60, 11, sp=.1, midt=False); skriv(c, p, 'FEJL', 58, 105, 11, sp=.1, midt=False); skriv(c, p, 'NR. 2', 450, 38, 23, midt=False)
    def ha(c, p): c.scale(o, o); skriv(c, p, 'Hr. og Fru Hov', 104, 87, 40, 'caveat-700', midt=False); skriv(c, p, 'uroen er løs', 104, 130, 34, 'caveat-700', midt=False)
    T, U = maske(*S, tr), maske(*S, ha); f = f * (1 - .85 * T[..., None]) + f32((.03, .03, .04)) * .85 * T[..., None]; f = f * (1 - .92 * U[..., None]) + f32((.015, .035, .20)) * .92 * U[..., None]; _del('seddel', a, f, fas(a, 2, 1.4), .75, 0., o, mikro=.02)
def rr(l, t, r, b, k): P = skia.Path(); P.addRoundRect(skia.Rect.MakeLTRB(l, t, r, b), k, k); return P
def taellerbro():
    P = rr(-128, -150, 128, 84, 34); hul = rr(-92, -34, 92, 34, 8); bro('taellerbro', P, 276, 256, 4., [('HUN VÅGNER OM', 0, 62, 17, 'barlow-condensed-800', .16)], [hul], 24); bro('husk', rr(-104, -26, 104, 26, 12), 220, 62, 4.5, [], [], 0, (1., .80, .44), 4000., 2.4, .42)
    o = 4.5; S = int(220 * o), int(62 * o); T = maske(*S, lambda c, p: (c.translate(S[0] / 2, S[1] / 2), c.scale(o, o), skriv(c, p, 'HUSK MIG', 0, 15, 42, 'barlow-condensed-800', .10))); H = -2.2 * T; _del('huskmig', cv2.GaussianBlur(T, (0, 0), .6), (.012, .008, .006), H, .55, .0, o, mikro=.0); ramme('taelramme', rr(-92, -34, 92, 34, 8), 4.5, 4., GULD, 220)
def broer():
    P = skia.Path(); P.addCircle(0, 0, 44); Q = skia.Path(); Q.addRoundRect(skia.Rect.MakeLTRB(-26, 0, 26, 190), 26, 26); P = skia.Op(P, Q, skia.kUnion_PathOp); Q = skia.Path(); Q.addCircle(0, 176, 46); P = skia.Op(P, Q, skia.kUnion_PathOp)
    bro('urobro', P, 110, 470, 4., [('UROEN', 0, 182, 26, 'barlow-condensed-800', .08)], [(0, 0, 25)], 90, br=3.)
    P = skia.Path(); P.moveTo(-230, 60); P.cubicTo(-240, -80, -120, -150, 20, -130); P.cubicTo(120, -118, 140, -60, 220, -70); P.lineTo(240, 40); P.cubicTo(150, 30, 120, 120, 10, 128); P.cubicTo(-90, 134, -160, 90, -230, 60); P.close(); bro('stor_a', P, 500, 320, 3., [('TOOGTYVE RUBINER', -40, 84, 15, 'barlow-condensed-800', .14)], [(-120, -20, 30), (70, -30, 26)], 32)
    bro('stor_b', rr(-170, -90, 170, 90, 60), 360, 200, 3., [('KUN TIL HENDE', 0, 60, 17, 'barlow-condensed-800', .16)], [(-90, -10, 28), (80, -14, 22)], 32)
ALT = {
    'skive': lambda: skive('skive', 'p3_0', .88, 606, 452, 100), 'skive2': lambda: skive('skive2', 'winwin_1', .77, 450, 520, 94, .72), 'skive3': lambda: skive('skive3', 'bo_1', .80, 800, 470, 138, 1.2),
    'ringe': lambda: (ring('kasse', 474, 566, 1.3, (.46, .47, .50), 'rund', .13, .0, .55), ring('rehaut', 462, 482, 1.6, STAAL, 'skraa', .10), ring('lynette', 498, 510, 1.5, GULD, 'rund', .10), ring('aabring', AAB[2] - 1, AAB[2] + 6, 4., GULD), indeks()),
    'rammer': lambda: (ramme('hjerteramme', hjerte(HJB + 3), 6., 4., GULD), ramme('vinduesramme', rr(-TAEL[2] / 2, -TAEL[3] / 2, TAEL[2] / 2, TAEL[3] / 2, 9), 5., 4., GULD), ),
    'visere': lambda: (viser('v_dig', 262, 26, 2.4, GULD, 'hjerte', 52), viser('v_mig', 412, 24, 2.4, GULD, 'svaerd', 66), viser('v_hende', 392, 17, 2.4, STAAL, 'svaerd', 40), viser('v_ham', 268, 17, 2.4, STAAL, 'svaerd', 40), viser('v_sek', 430, 4.2, 2.4, (.75, .02, .035), 'pind', 96, fac=False), skrue('navskrue', 13, 6., GULD, 35)),
    'plader': lambda: (plade('p_dig', 37, 'DIG', 4.5, (.50, .010, .025), CREME, st=40), plade('p_mig', 37, 'MIG', 4.5, st=40), plade('p_ham', 33, 'HAM', 4.5, (.42, .43, .45), kant=STAAL, st=31), plade('p_hende', 38, 'HENDE', 4.5, (.42, .43, .45), kant=STAAL, st=27)),
    'billedskive': billedskive, 'tal': tal, 'glas': glas, 'seddel': seddel, 'bundplade': bundplade, 'uro': uro, 'klokke': klokke, 'reserve': reserve, 'taellerbro': taellerbro, 'broer': broer,
    'medaljoner': lambda: (medaljon('med_for', 'storebror_1', .25, 335, 325, gam=.60), medaljon('med_bag', tekst=(('GIK', 0, -20, 40, 'barlow-condensed-800', .08), ('KL. 06.58', 0, 26, 40, 'barlow-condensed-800', .05)))),
    'hjul': lambda: (hjul('h_dig', 118, 44, 4., ROSA, 5, tekst=(('DIG', 40, 0, 0),) and None), hjul('h_mig', 91.2, 34, 4., GULD, 4), hjul('h_c', 64.4, 24, 4., MESSING, 4), hjul('h_d', 42.9, 16, 4., STAAL, 3, nav=.36), hjul('h_e', 150, 76, 3., GULD, 6), hjul('h_f', 84, 60, 4., MESSING, 5), hjul('h_g', 30, 16, 5., STAAL, fuld=True)),
    'smaat': lambda: (skrue('s_stor', 15, 6.), skrue('s_lille', 9, 8., vinkel=70), skrue('s_guld', 12, 6., GULD, 110), sten('sten', 13, 7.), sten('sten_l', 8, 9.), sten('sten_s', 21, 6., 1.35)),
}
if __name__ == '__main__':
    os.makedirs(DELE, exist_ok=True); n = sys.argv[1:]
    if n == ['alle']:
        import subprocess; subprocess.run(['xargs', '-P4', '-n1', sys.executable, os.path.realpath(__file__)], input='\n'.join(ALT), text=True, check=True)
    else:
        for q in n or ALT: ALT[q](); print('lavet', q, flush=True)

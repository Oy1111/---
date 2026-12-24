"""Samme tegning i videoens eget materiale. En tegning er en liste af dele (Del), nederste først.

    im = materialer.lav(dele, 'trae', w, h)          papir, filt, trae, ler, voks, gele, krom, guld, broderi, linoleum, tegneserie, kridt, blaatryk, neon
    a  = materialer.strik(billede)                   virker på ethvert billede, også foto og film: strik, mosaik, perler, pixel, halvtone
    dele = [Del(sti(...), '#c8242c'), Del(cirkel(0, 0, 40), '#ffffff', h=8)]
lav() giver et skia-billede med gennemsigtig bund og skygge, som lægges ind med faelles.laeg(). Gem resultatet, det tager 0,3-2 s at lave."""
from faelles import *
from dataclasses import dataclass, field
@dataclass
class Del:
    sti: object; farve: object = '#888888'; h: float = 20.; rolle: str = ''; vinkel: float = None        # h = hvor rund kanten er, vinkel = årer og sting
def flyt(dele, sx, sy, dx, dy):
    """fra tegningens egne mål til pixels"""
    M = skia.Matrix(); M.setScaleTranslate(sx, sy, dx, dy); ud_ = []
    for d in dele: q = skia.Path(); d.sti.transform(M, q); ud_.append(Del(q, d.farve, d.h * abs(sx), d.rolle, d.vinkel))
    return ud_
def maske(q, w, h):
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); c.drawPath(q, P((1, 1, 1))); return til_np(S)[..., 3]
def _afst(m): return cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)
def _hvaelv(m, R): k = np.clip(_afst(m) / max(1., R), 0, 1); return R * np.sqrt(1 - (1 - k) ** 2)
def _normal(z, s=1.): gx = cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3) / 8 * s; gy = cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3) / 8 * s; n = np.dstack([-gx, -gy, np.ones_like(gx)]); return n / np.linalg.norm(n, axis=2, keepdims=True)
LYS = np.array([-.48, -.62, .62], np.float32); LYS /= np.linalg.norm(LYS)
_V = [0, 0, 0, 0, 0, 0]                                                                                 # udsnit (x0, y0, w, h) af hele billedet (W, H), så kun delens egen plads regnes
@functools.lru_cache(30)
def _hel(w, h, seed, s, n, sx): a = stoej(max(8, w // sx), h, seed, s, n); return cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC) if sx > 1 else a
def _st(w, h, seed, s, n=2, i=0, sx=1):
    """støj, der ligger fast på hele billedet. i flytter den, så to dele ikke får samme mønster"""
    x0, y0, _, _, W_, H_ = _V if (w, h) == tuple(_V[2:4]) else (0, 0, w, h, w, h); ox, oy = (i * 197) % 300, (i * 311) % 300; return _hel(W_ + 300, H_ + 300, seed, s, n, sx)[y0 + oy:y0 + oy + h, x0 + ox:x0 + ox + w]
def _gitter(w, h): x0, y0 = _V[:2] if (w, h) == tuple(_V[2:4]) else (0, 0); return np.meshgrid(np.arange(x0, x0 + w, dtype=np.float32), np.arange(y0, y0 + h, dtype=np.float32))
def _hele(w, h): return tuple(_V[4:]) if (w, h) == tuple(_V[2:4]) else (w, h)
def _drej(X, Y, v): a = math.radians(v); return X * math.cos(a) + Y * math.sin(a), -X * math.sin(a) + Y * math.cos(a)
def _papir(d, m, i, w, h):
    f = rgb(d.farve); g = _st(w, h, 11, 2.2, 2, i); b = _st(w, h, 31, 130, 3); t = 1 + (g - .5) * .20 + (b - .5) * .16; a = _afst(m); kant = np.clip(1 - a / 2.6, 0, 1) * (m > .3)
    n = _normal(cv2.GaussianBlur(m, (0, 0), 1.6) * 6); l = 1 + .55 * kant * np.clip(n @ LYS - .45, -.5, .6); return np.clip(f * t[..., None] * l[..., None] + kant[..., None] * .10, 0, 1), m, (5, 8, 6, .42)
def _filt(d, m, i, w, h):
    f = rgb(d.farve); r = R_(50 + i); n = np.zeros((h, w), np.float32)
    for v in range(0, 180, 30):                                                                        # fibre i alle retninger
        k = np.zeros((17, 17), np.float32); cv2.line(k, (int(8 - 8 * math.cos(math.radians(v))), int(8 - 8 * math.sin(math.radians(v)))), (int(8 + 8 * math.cos(math.radians(v))), int(8 + 8 * math.sin(math.radians(v)))), 1); n += cv2.filter2D(r.standard_normal((h, w), np.float32), -1, k / math.sqrt(k.sum()))
    n = n / n.std(); z = _hvaelv(m, 13); l = .80 + .22 * (z / 13); m2 = np.clip((cv2.GaussianBlur(m, (0, 0), 1.3) + n * .10 - .5) * 2.4 + .5, 0, 1) * (cv2.GaussianBlur(m, (0, 0), 2) > .06); o = f * (l * (1 + n * .105))[..., None]; a = _afst(m)
    if a.max() > 34:                                                                                    # sting langs kanten
        for K in cv2.findContours((a > 11).astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)[0]:
            K = K[:, 0]; 
            if len(K) < 60: continue
            for q in range(0, len(K) - 14, 22):
                p0, p1 = tuple(int(v) for v in K[q]), tuple(int(v) for v in K[q + 12]); cv2.line(o, (p0[0] + 1, p0[1] + 2), (p1[0] + 1, p1[1] + 2), [float(v) for v in f * .45], 4, cv2.LINE_AA); cv2.line(o, p0, p1, [float(v) for v in np.clip(f * .55 + .42, 0, 1)], 3, cv2.LINE_AA)
    return np.clip(o, 0, 1), m2, (4, 7, 7, .45)
_TRAE = np.array([rgb(q) for q in ('#24150e', '#4e2d1b', '#7f4f2b', '#b27b47', '#d8b07a', '#f0dcb4')])
def _trae(d, m, i, w, h):
    f = rgb(d.farve); L = kl(lum(d.farve)) * 5; a = int(min(4, L)); base = _TRAE[a] * (1 - (L - a)) + _TRAE[a + 1] * (L - a); s = f.max() - f.min(); base = base * (1 - .55 * s) + (f * .72 + base * .28) * .55 * s
    X, Y = _gitter(w, h); u, v = _drej(X, Y, d.vinkel if d.vinkel is not None else [2, -4, 86, 5, -2, 92, 40, -38][i % 8]); q = _st(w, h, 70, 26, 4, i, 6)
    aar = v / 11 + 5.5 * q + .7 * np.sin(u / 210 + i * 2.1); g = .5 + .5 * np.sin(2 * math.pi * aar / 1.6); g = g ** 1.6; p = cv2.blur(R_(90 + i).standard_normal((h, w), np.float32), (39, 1) if abs(d.vinkel if d.vinkel is not None else [2, -4, 86, 5, -2, 92, 40, -38][i % 8]) < 45 else (1, 39)) * 6.2
    o = base * (.80 + .34 * g + .055 * np.clip(p, -2.5, 2.5) + .10 * (_st(w, h, 120, 90, 2, i) - .5))[..., None]; D_ = _afst(m); o *= (1 - .62 * np.clip(1 - D_ / 2.2, 0, 1) * (m > 0))[..., None]; n = _normal(_hvaelv(m, 4)); o += (np.clip(n @ LYS - .62, 0, 1) * .22)[..., None]
    W_, H_ = _hele(w, h); lak = np.exp(-((X * .8 + Y - (W_ * .5 + H_ * .28)) / (W_ * .10)) ** 2) * .05; return np.clip(o + lak[..., None], 0, 1), m, (2, 3, 3, .35)
def _ler(d, m, i, w, h):
    f = rgb(d.farve); z = cv2.GaussianBlur(_hvaelv(m, max(9, min(34, d.h))), (0, 0), 1.6) + (_st(w, h, 8, 46, 3) - .5) * 9 + (_st(w, h, 9, 7, 2, i) - .5) * 1.5; X, Y = _gitter(w, h); r = R_(200 + i)
    for _ in range(3):                                                                                  # fingeraftryk
        ys, xs = np.where(_afst(m) > 24)
        if len(ys) == 0: break
        q = r.integers(len(ys)); cx, cy, R = X[0, xs[q]], Y[ys[q], 0], r.uniform(24, 42); dd = np.hypot((X - cx) * 1.25, Y - cy); z += np.sin(dd * 1.25 + 2 * np.sin(np.arctan2(Y - cy, X - cx) * 2)) * .42 * np.clip(1 - (dd / R) ** 2, 0, 1)
    n = _normal(z, 1.35); dl = np.clip(n @ LYS, 0, 1); hv = LYS + np.array([0, 0, 1.]); hv /= np.linalg.norm(hv); sp = np.clip(n @ hv, 0, 1) ** 26; o = f ** 1.05 * (.42 + .82 * dl)[..., None] + (sp * .20)[..., None] + f * (.10 * np.clip(1 - n[..., 2], 0, 1))[..., None]
    return np.clip(o, 0, 1), m, (9, 14, 13, .48)
def _metal(d, m, i, w, h, guld=False):
    f = rgb(d.farve); L = lum(d.farve); z = cv2.GaussianBlur(_hvaelv(m, max(7, min(30, d.h))), (0, 0), 1.8) + (_st(w, h, 4, 230, 2) - .5) * 15; n = _normal(z, 1.5); X, Y = _gitter(w, h); W_, H_ = _hele(w, h); e = np.clip(.40 + .66 * n[..., 1] + .14 * n[..., 0] + .34 * (Y / H_ - .5) + .03 * np.sin(X / W_ * 9), 0, 1)
    if guld: K = [(0, '#fff6d8'), (.22, '#f7cf6a'), (.44, '#c98a22'), (.52, '#5a3508'), (.60, '#a96f1c'), (.80, '#e8b64c'), (1, '#6d430e')]
    else: K = [(0, '#ffffff'), (.24, '#dfe6ec'), (.44, '#9fb0bd'), (.52, '#1b2229'), (.60, '#56626c'), (.80, '#b9c3ca'), (1, '#2a3138')]
    A = np.array([rgb(q) for _, q in K]); P_ = [q for q, _ in K]; o = np.dstack([np.interp(e, P_, A[:, k]) for k in range(3)]); o *= (.34 + .80 * L if not guld else .45 + .7 * L); s = f.max() - f.min()
    if not guld and s > .25: o *= (f * .9 + .25)
    sp = np.clip(n @ LYS, 0, 1) ** 40; return np.clip(o + sp[..., None] * .55, 0, 1).astype(np.float32), m, (5, 9, 9, .5)
def _voks(d, m, i, w, h):
    """blankt og blødt: store runde former, skarpt genskin og lys i kanten"""
    f = rgb(d.farve); z = cv2.GaussianBlur(_hvaelv(m, max(12, min(42, d.h * 1.5))), (0, 0), 3.2) + (_st(w, h, 14, 90, 2) - .5) * 12; n = _normal(z, 1.25); dl = np.clip(n @ LYS, 0, 1); hv = LYS + np.array([0, 0, 1.]); hv /= np.linalg.norm(hv); q = np.clip(n @ hv, 0, 1); kant = (1 - n[..., 2]) ** 1.5
    return np.clip(f * (.46 + .66 * dl)[..., None] + (q ** 90 * .75 + q ** 18 * .10)[..., None] + np.clip(f * 1.5 + .12, 0, 1) * (kant * .45)[..., None], 0, 1), m, (8, 12, 11, .46)
def _gele(d, m, i, w, h):
    """gennemsigtig gelé: lyset går igennem og samler sig i den modsatte side"""
    f = rgb(d.farve); f = f if f.max() > .3 else f * .5 + np.array([.10, .12, .16]); z = cv2.GaussianBlur(_hvaelv(m, max(14, min(46, d.h * 1.8))), (0, 0), 2.4); n = _normal(z, 1.5); hv = LYS + np.array([0, 0, 1.]); hv /= np.linalg.norm(hv); q = np.clip(n @ hv, 0, 1); im_ = np.clip(-(n[..., 0] * LYS[0] + n[..., 1] * LYS[1]), 0, 1); kant = np.clip(1 - _afst(m) / 5., 0, 1)
    o = f * (.58 + .20 * (_st(w, h, 15, 70, 2) - .5))[..., None] + np.clip(f * 1.35 + .18, 0, 1) * (im_ ** .8 * .95)[..., None] + (q ** 130 * .95 + q ** 26 * .12)[..., None] + (kant * .16)[..., None]; r = R_(400 + i); X, Y = _gitter(w, h); ys, xs = np.where(_afst(m) > 14)
    for _ in range(min(26, len(ys) // 5000)):                                                           # små luftbobler
        k = r.integers(len(ys)); a = r.uniform(2.5, 7); dd = np.hypot(X - X[0, xs[k]], Y - Y[ys[k], 0]) / a; o += (np.clip(1 - np.abs(dd - .8) * 4, 0, 1) * .20)[..., None]
    return np.clip(o, 0, 1), m * np.clip(.80 + .20 * kant + .2 * q ** 40, 0, 1), (12, 18, 12, .55, tuple(np.clip(f * .8, 0, 1)))
def _broderi(d, m, i, w, h):
    f = rgb(d.farve); X, Y = _gitter(w, h); v0 = d.vinkel if d.vinkel is not None else [18, -34, 72, 8, -62, 44][i % 6]; u, v = _drej(X, Y, v0); pi_ = 5.2; v = v + (_st(w, h, 6, 30, 2) - .5) * 5; r = np.floor(v / pi_); tv = np.abs(np.cos(math.pi * v / pi_)); hs = ((r * 12.9898) % 1. + np.abs(np.sin(r * 78.233)) * 43.75) % 1.
    L = 46.; k = (u / L + hs) % 1.; ende = np.clip(1 - np.minimum(k, 1 - k) * L / 4., 0, 1); lh = (np.sin((np.floor(u / L + hs) * 17.1 + r * 3.7)) * .5 + .5); z = _hvaelv(m, 9); o = f * ((.50 + .50 * (1 - tv) ** .75) * (.86 + .22 * lh) * (1 - .34 * ende) * (.84 + .20 * z / 9))[..., None]; gl = (1 - tv) ** 3 * np.clip(np.sin(k * math.pi), 0, 1) ** 2 * .17; o = o * 1.12 + gl[..., None]
    m2 = np.clip((cv2.GaussianBlur(m, (0, 0), .9) + (tv - .5) * .22 - .5) * 2.6 + .5, 0, 1); return np.clip(o, 0, 1), m2, (2, 4, 4, .5)
def _linoleum(d, m, i, w, h, blaek='#15120f', papir='#ece2cc'):
    L = lum(d.farve); X, Y = _gitter(w, h); u, v = _drej(X, Y, d.vinkel if d.vinkel is not None else [24, -30, 80, 10][i % 4]); sm = _st(w, h, 300, 9, 2, i, 5); br = np.clip(.04 + (L - .16) * 1.35, 0, .94); sp = ((v + (sm - .5) * 9) / 9.5) % 1; ind_ = np.where(L > .80, 0., np.where(L < .17, 1., (sp > br * (.62 + .76 * sm)).astype(np.float32))).astype(np.float32); D_ = _afst(m)
    ind_ = np.where(D_ < 3.4, 0 if L < .5 else 1, ind_); ind_ = cv2.GaussianBlur(ind_.astype(np.float32), (0, 0), .8); ink = ind_ * (1 - .75 * (_st(w, h, 400, 3.2, 2) > .80)) * (.90 + .10 * _st(w, h, 401, 60, 2)); return rgb(papir) * (1 - ink[..., None]) + rgb(blaek) * ink[..., None], m, None
def _tegneserie(d, m, i, w, h):
    f = rgb(d.farve); D_ = _afst(m); X, Y = _gitter(w, h); z = cv2.GaussianBlur(_hvaelv(m, 60), (0, 0), 6); n = _normal(z, 1.6); l = n @ LYS; o = np.repeat(f[None, None], h, 0).repeat(w, 1).copy(); u, v = _drej(X, Y, 45); s = 11.; rr = np.hypot(u % s - s / 2, v % s - s / 2); mk = np.clip((.60 - l) * 1.8, 0, .72) * s * .72; o = np.where((rr < mk)[..., None], f * .42, o)
    lys_ = (l > .80) & (D_ > 5) & (D_ < 24); o = np.where(lys_[..., None], np.clip(f * .5 + .52, 0, 1), o).astype(np.float32); o = cv2.GaussianBlur(o, (0, 0), .7); tyk = min(1., float(D_.max()) / 15); kant = np.clip((5.4 + 2.6 * np.clip(-l + .55, -.6, 1)) * max(.28, tyk) - D_, 0, 1) * (m > 0); return o * (1 - kant[..., None]) + np.array([.05, .045, .06]) * kant[..., None], m, None
_NP = dict(papir=_papir, filt=_filt, trae=_trae, ler=_ler, voks=_voks, gele=_gele, krom=_metal, guld=lambda *q: _metal(*q, guld=True), broderi=_broderi, linoleum=_linoleum, tegneserie=_tegneserie)
def _stregform(dele, mat, w, h, farve, vaegt, k):
    """materialer af streger: neon, kridt, blåtryk. k = hvor meget af stregen der er tegnet (0-1)"""
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); alle = skia.Path()
    for d in reversed(dele):                                                                             # skjul det, der ligger bag en højere del
        f = farve or d.farve; q_ = d.sti.getBounds(); vg = vaegt * min(1., max(.24, min(q_.width(), q_.height()) / (vaegt * 14.))); c.save()   # små dele får tynde streger
        if not alle.isEmpty(): c.clipPath(alle, skia.ClipOp.kDifference, True)
        def pen(bredde_, a=1., slor=0, ff=None, bm=None):
            p = P(ff if ff is not None else f, a, streg=bredde_, slor=slor, bm=bm)
            if k < 1: q = skia.PathMeasure(d.sti, False); L = q.getLength(); p.setPathEffect(skia.DashPathEffect.Make([max(.01, L * k), L * 2], 0))
            return p
        if mat == 'neon':
            q = np.array(rgb(f)); q = q / max(.35, q.max()); q = q if q.max() - q.min() > .2 else np.array([.35, .85, 1.]); [c.drawPath(d.sti, pen(vg * b, a, sl * max(.3, vg / vaegt), q, BM.kPlus)) for b, a, sl in ((6.5, .16, 22), (3.2, .42, 7), (1.25, 1, 1.0))]; c.drawPath(d.sti, pen(vg * .5, 1, .6, np.clip(q * .25 + .8, 0, 1)))
        elif mat == 'blaatryk':
            b = d.sti.getBounds(); c.save(); c.clipPath(d.sti, doAntiAlias=True)
            if lum(d.farve) < .22 and k > .9: [c.drawLine(x, b.top(), x + b.height(), b.bottom(), P((1, 1, 1), .30, streg=1.4)) for x in np.arange(b.left() - b.height(), b.right(), 13.)]
            c.restore(); c.drawPath(d.sti, pen(vg * .55, .95, 0, (1, 1, 1)))
        else:
            b = d.sti.getBounds(); c.save(); c.clipPath(d.sti, doAntiAlias=True); r = R_(int(b.width() * 7 + b.top())); q = np.clip(rgb(f) * .72 + .34, 0, 1)
            if k > .9:
                for x in np.arange(b.left() - b.height(), b.right(), 15.): c.drawLine(x + r.uniform(-4, 4), b.bottom() + 4, x + b.height() + r.uniform(-4, 4), b.top() - 4, P(q, r.uniform(.62, .92), streg=r.uniform(8, 14)))
            c.restore(); c.drawPath(d.sti, pen(vg * 1.5, .95, 0, np.clip(rgb(f) * .38 + .64, 0, 1)))
        c.restore(); alle = skia.Op(alle, d.sti, skia.PathOp.kUnion_PathOp) if not alle.isEmpty() else skia.Path(d.sti)
    a = til_np(S)
    if mat == 'kridt': n = _st(w, h, 500, 2.6, 2) * .6 + _st(w, h, 501, 9, 2) * .4; a[..., 3] *= np.clip((n - .30) * 5., 0, 1)
    return fra_np(a)
def lav(dele, mat='papir', w=1080, h=900, farve=None, vaegt=6., k=1., skygge=True):
    """dele i pixels -> skia-billede i materialet"""
    if mat in ('neon', 'kridt', 'blaatryk'): return _stregform(dele, mat, w, h, farve, vaegt, k)
    O = np.zeros((h, w, 3), np.float32); A = np.zeros((h, w), np.float32); m0 = 58                        # O er ganget med A
    for i, d in enumerate(dele):
        b = d.sti.getBounds(); x0, y0, x1, y1 = max(0, int(b.left()) - m0), max(0, int(b.top()) - m0), min(w, int(b.right()) + m0), min(h, int(b.bottom()) + m0)
        if x1 - x0 < 6 or y1 - y0 < 6: continue
        _V[:] = [x0, y0, x1 - x0, y1 - y0, w, h]; q = skia.Path(); M = skia.Matrix(); M.setTranslate(-x0, -y0); d.sti.transform(M, q); m = maske(q, x1 - x0, y1 - y0)
        if m.max() < .02: continue
        o, al, sk = _NP[mat](d if farve is None else Del(d.sti, farve, d.h, d.rolle, d.vinkel), m, i, x1 - x0, y1 - y0); u = np.s_[y0:y1, x0:x1]; al = al.astype(np.float32)
        if skygge and sk: q = (cv2.warpAffine(cv2.GaussianBlur(al, (0, 0), sk[2]), np.float32([[1, 0, sk[0]], [0, 1, sk[1]]]), (x1 - x0, y1 - y0)) * sk[3])[..., None]; O[u] = O[u] * (1 - q) + (np.float32(sk[4]) * q if len(sk) > 4 else 0); A[u] = A[u] * (1 - q[..., 0]) + q[..., 0]
        O[u] = O[u] * (1 - al[..., None]) + np.clip(o, 0, 1) * al[..., None]; A[u] = A[u] * (1 - al) + al
    _V[:] = [0] * 6; return fra_np(np.dstack([np.clip(O / np.maximum(A, 1e-4)[..., None], 0, 1), np.clip(A, 0, 1)]).astype(np.float32))

@gemt
def ord_(s, mat='papir', farve='#c8242c', st=220, skrift='blok', maks=980, kant=None, sp=0.):
    """et ord lavet af materialet. kant = farven på et lag bagved, så ordet kan læses på alt. Billedet er 80 px større end ordet hele vejen rundt"""
    st = pas(s, skrift, maks, st); p = tekststi(s, 0, 0, skrift, st); b = p.getBounds(); w, h = int(b.width() + 160), int(b.height() + 160); M = skia.Matrix(); M.setTranslate(80 - b.left(), 80 - b.top()); q = skia.Path(); p.transform(M, q); q = skia.Simplify(q) or q; D_ = []
    if kant: S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); c.drawPath(q, P((1, 1, 1), streg=st * .17)); c.drawPath(q, P((1, 1, 1))); K = cv2.findContours((til_np(S)[..., 3] > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_TC89_L1)[0]; r = skia.Path(); [(r.moveTo(*map(float, k[0, 0])), [r.lineTo(*map(float, z[0])) for z in k[1:]], r.close()) for k in K if len(k) > 4]; D_ = [Del(r, kant, 10)]
    D_ += [Del(q, farve, st * .10, 'ord')]; f = mat if mat in _NP or mat in ('neon', 'kridt', 'blaatryk') else 'papir'; im = lav(D_ if f == mat or f == 'papir' else D_[-1:], f, w, h, vaegt=max(4., st * .034))
    if f != mat: a = til_np(im); g = dict(strik=lambda q: strik(q, 17, 12), mosaik=lambda q: mosaik(q, 17), perler=lambda q: perler(q, 14), pixel=lambda q: pixel(q, 8), halvtone=halvtone)[mat]; im = fra_np(np.dstack([g(np.where(a[..., 3:] > .4, a[..., :3], rgb(kant or farve))), a[..., 3]]).astype(np.float32))
    return im
def saet_ord(c, s, x, y, k=1., rot=0., a=1., **kw):
    """lægger ordet med midten i (x, y). k = størrelse"""
    im = ord_(s, **kw); laeg(c, im, x, y, im.width() * k, rot, a=a)
# ---------- virker på ethvert billede (RGB 0-1) ----------
def _celler(a, ix, iy, s1, s2):
    h, w = a.shape[:2]; k = cv2.blur(a, (max(1, int(s1)), max(1, int(s2)))); return k[np.clip(iy, 0, h - 1).astype(int), np.clip(ix, 0, w - 1).astype(int)]
def strik(a, sx=18., sy=13., styrke=1.):
    """hver maske er et lille V i billedets egen farve"""
    h, w = a.shape[:2]; X, Y = _gitter(w, h); fx = (X / sx) % 1; t = np.abs(fx - .5) * 2; q = Y / sy + t * 1.05; r = np.floor(q); fy = q - r; col = _celler(a, (np.floor(X / sx) + .5) * sx, (r + .5 - .5) * sy, sx, sy); traad = np.sin(math.pi * np.clip(fy, 0, 1)) ** .55; mid = np.clip(1 - t / .16, 0, 1); yder = np.clip((t - .86) / .14, 0, 1)
    fib = np.sin((q * 3.2 + t * 7) * math.pi) * .05; l = (.46 + .62 * traad) * (1 - .55 * mid) * (1 - .62 * yder) + fib; l = l * (1 + .10 * np.where(fx < .5, 1, -1)); return np.clip(col * (1 + (l - 1) * styrke)[..., None], 0, 1).astype(np.float32)
def mosaik(a, s=26., fuge='#cfc8ba', seed=0):
    h, w = a.shape[:2]; X, Y = _gitter(w, h); gx, gy = np.floor(X / s), np.floor(Y / s); r = R_(seed); J = r.uniform(.18, .82, (int(h / s) + 4, int(w / s) + 4, 2)).astype(np.float32); d1 = np.full((h, w), 1e9, np.float32); d2 = d1.copy(); bx = np.zeros_like(X); by = np.zeros_like(X)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            ix, iy = gx + dx, gy + dy; q = J[(iy + 1).astype(int), (ix + 1).astype(int)]; px, py = (ix + q[..., 0]) * s, (iy + q[..., 1]) * s; d = np.hypot(X - px, Y - py); n = d < d1; d2 = np.where(n, d1, np.minimum(d2, d)); bx = np.where(n, px, bx); by = np.where(n, py, by); d1 = np.where(n, d, d1)
    k = d2 - d1; col = _celler(a, bx, by, s * .7, s * .7); hs = np.sin(bx * 12.9 + by * 78.2) * .5 + .5; l = .88 + .22 * hs; n = _normal(cv2.GaussianBlur(np.clip(k, 0, 7), (0, 0), .8), 1.6); o = col * l[..., None] * (.62 + .55 * np.clip(n @ LYS, 0, 1))[..., None] + (np.clip(n @ LYS, 0, 1) ** 22 * .16)[..., None]; f = np.clip((3.4 - k) / 1.4, 0, 1)[..., None]; return np.clip(o * (1 - f) + rgb(fuge) * (.72 + .3 * _st(w, h, 7, 5, 2))[..., None] * f, 0, 1).astype(np.float32)
PERLER = ['#f7f5ee', '#111214', '#c9242b', '#e8621c', '#f6c51c', '#1f8a43', '#7cc242', '#1c4fa3', '#4fb0e0', '#6b3a9c', '#e77aa8', '#7a4a2a', '#d9a066', '#8a8d92', '#f0c9a0', '#0f5c63']
def perler(a, s=22., plade='#e9e6df', palet=PERLER):
    """strygeperler på en plade"""
    h, w = a.shape[:2]; X, Y = _gitter(w, h); cx, cy = (np.floor(X / s) + .5) * s, (np.floor(Y / s) + .5) * s; col = _celler(a, cx, cy, s, s); Q = np.array([rgb(q) for q in palet], np.float32); lab = lambda z: cv2.cvtColor(z.astype(np.float32), cv2.COLOR_RGB2LAB) * np.float32([.8, 1.5, 1.5]); d = ((lab(col)[..., None, :] - lab(Q[None])[0]) ** 2).sum(-1); f = Q[d.argmin(-1)]; r = np.hypot(X - cx, Y - cy) / s; ring = np.clip((.485 - r) * s, 0, 1) * np.clip((r - .19) * s, 0, 1); a_ = np.arctan2(Y - cy, X - cx); lz = np.cos(a_ + 2.2) * np.sin(np.clip((r - .19) / .295, 0, 1) * math.pi)
    o = f * (.80 + .20 * np.sin(np.clip((r - .19) / .295, 0, 1) * math.pi))[..., None] + (np.clip(lz, 0, 1) ** 3 * .30)[..., None] - (np.clip(-lz, 0, 1) * .10)[..., None]; b = rgb(plade) * (.74 + .26 * (r > .52))[..., None] * np.where(r < .19, .62, .9)[..., None]; return np.clip(o * ring[..., None] + b * (1 - ring[..., None]), 0, 1).astype(np.float32)
def pixel(a, s=10, trin=7): h, w = a.shape[:2]; q = cv2.resize(a, (max(2, w // s), max(2, h // s)), interpolation=cv2.INTER_AREA); l = q.max(-1, keepdims=True) + 1e-4; return cv2.resize(np.clip(q * np.round(l * trin) / trin / l, 0, 1), (w, h), interpolation=cv2.INTER_NEAREST).astype(np.float32)
def halvtone(a, s=9., vinkel=38, blaek='#101010', papir='#f2efe6', kontrast=1.5):
    """fotokopi: sorte prikker på papir (R7)"""
    h, w = a.shape[:2]; X, Y = _gitter(w, h); u, v = _drej(X, Y, vinkel); g = cv2.GaussianBlur(np.clip((a @ np.array([.299, .587, .114], np.float32) - .5) * kontrast + .5, 0, 1), (0, 0), 1.2); th = (np.cos(2 * math.pi * u / s) + np.cos(2 * math.pi * v / s)) * .25 + .5; ink = np.clip((th * .86 + .07 - g) * 7 + .5, 0, 1)[..., None] * (1 - .30 * (_st(w, h, 12, 2.2, 2) > .82))[..., None]; return (rgb(papir) * (1 - ink) + rgb(blaek) * ink).astype(np.float32)

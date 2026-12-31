"""tingene i filmen: foto, bundter, sedler, mønter, bolde, kort, logoer, ild"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
from es import *
from es import _flade, _ram
import seddel, udklip, maerker
HAM = Foto(WD + 'ham.png', kurve=(.03, .93, 1.)); KRONE = Foto(WD + 'krone.png', kurve=(0., .95, .9)); DON = Foto(WD + 'don.png', kurve=(.02, .95, .85)); SKO = Foto(WD + 'skorpion.png', kurve=(0., 1., .8)); SABEL = Foto(WD + 'sabel.png', kurve=(.0, .97, 1.)); FLASKE = Foto(WD + 'flaske.png', kurve=(.05, .97, 1.15)); SJAKAL = Foto(WD + 'sjakal.png', kurve=(.02, .92, 1.)); SJAKAL.a *= blod((np.arange(SJAKAL.h) - 4) / 90.)[:, None].astype(f32); TROEJE = Foto(WD + 'troeje.png', kurve=(.0, .95, 1.)); LABEL = Foto(WD + 'label.png', kurve=(0., .9, 1.))
@functools.lru_cache(None)
def foto(n):
    if n == 'borg':
        F = Foto(ROD + '/op/ud/borg.png', kurve=(.10, .74, 1.)); Y, X = np.mgrid[:F.h, :F.w].astype(f32); F.a = np.clip((F.h - Y) / 60, 0, 1) * np.clip(X / 160, 0, 1); return F
    if n == 'blokke': return Foto(ROD + '/foto/blokke.jpg', kurve=(.10, .93, 1.1))
    if n == 'kaelder': return Foto(ROD + '/ai/kaelder.png', kurve=(.03, .92, 1.05))
    if n == 'sky': F = Foto(ROD + '/foto/sky12.jpg', kurve=(.30, .92, 1.2)); F.a = blod((F.g - .02) / .25).astype(f32); return F
    if n == 'dame': return Foto(ROD + '/op/ud/dame.png', kurve=(.0, .97, 1.))
def ham(L, m, t, x=540., y=850., s=1.08, rot=0., skygge=.35, klip=None, a=1., Q=None):
    b = 1 + .010 * hop(t); return tryk(L, HAM, m, paasaet(HAM, x, y, s * b, rot + .5 * math.sin(t * 1.3), ax=560 / 1400, ay=50 / 1400), t, lh=1.35, ls=.95, skygge=skygge, h=2.2, klip=klip, a=a, Q=Q)
def krone(L, m, t, x=546., y=985., s=.60, rot=6., k=1.): return tryk(L, KRONE, m, paasaet(KRONE, x, y, s, rot, ax=.5, ay=.86), t, skygge=.8, h=1.2, farve=guld)
# ------------------------------------------------------------ sedler
def _lad(f, k=1.):
    I = cv2.imread(f, -1); I = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k != 1 else I; return lin(I[..., :3])[..., ::-1].copy(), I[..., 3].astype(f32) / 255
@functools.lru_cache(8)
def bundt(b, spejl=0): I, a = _lad(WD + 'bundt.png', b / 620.); I = I * .92; return (I[:, ::-1].copy(), a[:, ::-1].copy()) if spejl else (I, a)
def lille(L, I, a, x, y, Q, k=1.):
    """uden skygge, hurtigt: midten i (x, y)"""
    hh, ww = a.shape; x0, y0 = int(round(x - ww / 2)), int(round(y - hh / 2)); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + ww), min(H, y0 + hh)
    if X1 <= X0 or Y1 <= Y0: return L
    s = np.s_[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; q = a[s][..., None] * k; L[Y0:Y1, X0:X1] = L[Y0:Y1, X0:X1] * (1 - q) + I[s] * Q[Y0:Y1, X0:X1, None] * q; return L
def moerk(L, x, y, rx, ry, k=.6):
    """blød kontaktskygge"""
    x0, x1, y0, y1 = max(0, int(x - 2.4 * rx)), min(W, int(x + 2.4 * rx)), max(0, int(y - 2.4 * ry)), min(H, int(y + 2.4 * ry))
    if x1 <= x0 or y1 <= y0: return L
    Y, X = np.mgrid[y0:y1, x0:x1].astype(f32); L[y0:y1, x0:x1] *= (1 - k * np.exp(-((X - x) / rx) ** 2 - ((Y - y) / ry) ** 2))[..., None]; return L
def skialag(L, f, Q, skygge=.5, h=2.):
    """tegn med skia i et gennemsigtigt lag og læg det på med skygge"""
    S_ = skia.Surface(W, H); c = S_.getCanvas(); c.clear(0); f(c); q = S_.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; A = q[..., 3]
    if A.max() < .01: return L
    if skygge: L = L * (1 - skygge * (1 - kast(A, h, .95)))[..., None]
    return L * (1 - A[..., None]) + np.power(q[..., :3], 2.2) * (Q * 1.02)[..., None] * A[..., None]
# ------------------------------------------------------------ bold og mønt
@functools.lru_cache(12)
def _bold(d):
    z = np.load(WD + 'bold.npz'); k = d / 640.; I = [cv2.resize(q, (d, d), interpolation=cv2.INTER_AREA).astype(f32) / 65535 * 1.2 for q in z['I']]; a = cv2.resize(z['a'], (d, d), interpolation=cv2.INTER_AREA).astype(f32) / 255; return I, a
def bold(d, drej, rot=0.):
    """d = diameter, drej = omgange"""
    I, a = _bold(d); q = (drej % 1.) * 48; i = int(q); I = I[i % 48]
    if rot: M = cv2.getRotationMatrix2D((d / 2, d / 2), rot, 1); I = cv2.warpAffine(I, M, (d, d)); a = cv2.warpAffine(a, M, (d, d))
    return np.repeat(I[..., None], 3, 2) * f32((1., .985, .955)), a
@functools.lru_cache(12)
def _moent(d, v=20):
    I, a = _lad(maerker.D + '/maerker/foto/moent-%dkr.webp' % v); g = np.sqrt(np.clip(I @ f32((.3, .59, .11)), 0, 1)); k = a > .5; lo, hi = np.percentile(g[k], (2, 98)); g = np.clip((g - lo) / (hi - lo), 0, 1); Y, X = np.mgrid[:g.shape[0], :g.shape[1]].astype(f32); g = .10 + .56 * g ** 1.1 + .22 * np.clip(1 - (X / g.shape[1] + Y / g.shape[0]), -.5, 1); I = guld(np.clip(g, 0, 1)); return cv2.resize(I, (d, d), interpolation=cv2.INTER_AREA if d < I.shape[1] else cv2.INTER_CUBIC), cv2.resize(a, (d, d), interpolation=cv2.INTER_AREA)
def moent(d, sx=1., v=20):
    """mønten vendt: sx = -1 til 1"""
    I, a = _moent(d, v); w = max(3, int(d * abs(sx))); I = cv2.resize(I, (w, d), interpolation=cv2.INTER_AREA); a = cv2.resize(a, (w, d), interpolation=cv2.INTER_AREA); return np.clip(I * (1.15 + .5 * (1 - abs(sx))), 0, 1.3), a
def boldmoent(d, t, t0, drej, dt=.28, n=1.5):
    """bold til t0, så snurrer den og er en mønt. Giver (I, a)"""
    k = kl((t - t0) / dt)
    if k <= 0: return bold(d, drej)
    c = math.cos(math.pi * n * ud(k) * 2) if k < 1 else 1.
    if k < .34: I, a = bold(d, drej); w = max(3, int(d * abs(c))); return cv2.resize(I, (w, d), interpolation=cv2.INTER_AREA), cv2.resize(a, (w, d), interpolation=cv2.INTER_AREA)
    return moent(d, c)
# ------------------------------------------------------------ kort
@functools.lru_cache(4)
def _kortbund(w, h, r=34):
    S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); c.drawRoundRect(skia.Rect.MakeXYWH(1, 1, w - 2, h - 2), r, r, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); a = S_.toarray()[..., 3].astype(f32) / 255; P = HV[200:200 + h, 100:100 + w] if w < 900 else HV[:h, :w]; return (P * 1.10)[..., None] * f32((1., .985, .955)), a
def _tegn(I, f, farve):
    h, w = I.shape[:2]; S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); f(c); a = S_.toarray()[..., 3:].astype(f32) / 255; return I * (1 - a) + f32(farve) * (HV[:h, :w] / HV.mean())[..., None] * a
def kortfod(I, rang, kul):
    h, w = I.shape[:2]; KU = dict(spar=SPAR, hjerte=HJERTE, ruder=RUDER, kloever=KLOEVER)[kul]; roed = ROED * 1.1
    def g(c, del_):
        for v in (0, 180):
            c.save(); c.translate(w / 2, h / 2); c.rotate(v); c.translate(-w / 2, -h / 2)
            if del_ == 0: c.drawPath(lagt(ordsti(rang)[0], 38 if rang == 'Q' else 58, 100 if rang == 'Q' else 112, 88 if len(rang) < 2 else 76, sx=.88), FYLD())
            else: c.drawPath(lagt(KU, 58, 160, 62), FYLD())
            c.restore()
    I = _tegn(I, lambda c: g(c, 0), roed); return _tegn(I, lambda c: g(c, 1), roed if kul in ('hjerte', 'ruder') else (.012, .012, .012))
@functools.lru_cache(2)
def damekort(w=720, h=1008):
    I, a = _kortbund(w, h); I = I.copy(); F = foto('dame'); C = F.f; g = F.g[..., None]; rg = C[..., 0] - np.maximum(C[..., 1], C[..., 2]); rd = blod((rg / np.maximum(C[..., 0], .02) - .52) / .22)[..., None] * blod((C[..., 0] - .06) / .1)[..., None]
    bill = g * f32((1., .985, .955)) * .80 * (1 - rd) + np.clip(C[..., :1] * 1.5, 0, 1.2) * f32((.62, .035, .035)) * rd; bw, bh = w - 150, 690; s = bw / F.w * 1.005; q = cv2.resize(bill, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); q = q[:bh, :]; x0 = min(max(0, (q.shape[1] - bw) // 2 - 10), q.shape[1] - bw); q = q[:, x0:x0 + bw]
    q = q * (HV[:bh, :bw] / HV.mean())[..., None]; I[92:92 + bh, 75:75 + bw] = q; ram = lambda c: c.drawRect(skia.Rect.MakeXYWH(75, 92, bw, bh), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color=0xFF000000)); I = _tegn(I, ram, (.012, .012, .012)); return kortfod(I, 'Q', 'hjerte'), a
@functools.lru_cache(2)
def tikort(w=720, h=1008): I, a = _kortbund(w, h); return kortfod(I.copy(), '10', 'kloever'), a
PIPS = [(x, y) for x in (-.235, .235) for y in (-.375, -.125, .125, .375)] + [(0, -.25), (0, .25)]
def laegkort(L, I, a, x, y, s, rot, t, sx=1., skygge=.7, h=3., Q=None, klip=None):
    """kortet drejet, skaleret og vendt (sx = cos til vendingen)"""
    hh, ww = a.shape; c, n = math.cos(math.radians(rot)) * s, math.sin(math.radians(rot)) * s; sx = sx if abs(sx) > .02 else .02; M = f32([[c * sx, -n, 0], [n * sx, c, 0]]); M[:, 2] = f32((x, y)) - M[:, :2] @ f32((ww / 2, hh / 2)); Q = np.maximum(ark_lys(t), .72) if Q is None else Q
    A = _varp(a, M); A = A * klip if klip is not None else A; B = _varp(I, M)
    if skygge: L = L * (1 - skygge * (1 - kast(A, h, .95)))[..., None]
    return L * (1 - A[..., None]) + B * (Q * (.72 + .28 * abs(sx)))[..., None] * A[..., None]
def _varp(I, M):
    z = math.sqrt(abs(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]))
    if z < .55: k = max(z * 1.3, .04); I = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); M = M.copy(); M[:, :2] /= k
    return cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
# ------------------------------------------------------------ logoer som form
@functools.lru_cache(32)
def logosti(n):
    p = skia.Path(); [p.addPath(q.sti) for q in maerker.dele(n, 1., -.5, -maerker.hoejde(n) / 2)]; return p, maerker.hoejde(n)
MODE = ['gucci', 'louis-vuitton', 'dior', 'prada', 'versace', 'chanel-cc', 'fendi', 'burberry', 'givenchy', 'balenciaga-ord', 'moncler', 'armani']
@functools.lru_cache(1)
def modevaeg():
    S_ = _flade(); c = S_.getCanvas(); i = 0
    for r in range(8):
        for k in range(4):
            n = MODE[(i * 5 + r) % len(MODE)]; p, h = logosti(n); b = min(215., 120. / max(h, .05)); c.drawPath(lagt(p, 10 + k * 285 + (r % 2) * 142, 880 + r * 150, b), FYLD(.92)); i += 1
    return tal(S_)
# ------------------------------------------------------------ ild af et rigtigt foto, der bliver ved med at brænde
@functools.lru_cache(1)
def _ildfoto():
    I = cv2.imread(ROD + '/foto/ild.jpg'); I = I[:int(I.shape[0] * .80), :int(I.shape[1] * .62)]; I = cv2.resize(I, (1180, int(I.shape[0] * 1180 / I.shape[1])), interpolation=cv2.INTER_CUBIC); q = lin(I)[..., ::-1]; q = np.clip(q - .035, 0, 1) * f32((1.5, 1.0, .55)); return q.copy()
@functools.lru_cache(1)
def _stf(): return [stoej(W // 4, H // 2, s, i, 3) for i, s in ((3, 34), (4, 60), (5, 90))]
def ild(t, bund=1920., h=900., k=1.):
    """flammer i hele bredden: fotoet glider opad i to lag, der afløser hinanden, og bliver vredet af støj. Giver lys (H, W, 3)"""
    F = _ildfoto(); fh, fw = F.shape[:2]; X, Y = gitter(W // 2, H // 2); X, Y = X * 2, Y * 2; O = 0; N_ = _stf(); T_ = .62
    for j in (0, 1):
        f = (t / T_ + j * .5) % 1.; w = math.sin(math.pi * f) ** 2; o = int(t / T_ + j * .5); r = np.random.default_rng([o, j, 5]); dx = r.uniform(0, fw - W); sp = -1 if r.random() < .5 else 1; q = cv2.resize(np.roll(N_[0], -int(t * 260), 0)[:H // 4], (W // 2, H // 2)); q2 = cv2.resize(np.roll(N_[1], -int(t * 170), 0)[:H // 4], (W // 2, H // 2))
        u = X + dx + q * 26 * (.3 + f) + q2 * 18; u = u if sp > 0 else fw - u; v = fh - (bund - Y) * fh / h + f * 210 - 105 + q2 * 16; O = O + w * cv2.remap(F, u.astype(f32), v.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    top = blod((bund - Y) / h * -1 + 1.02 + .12 * cv2.resize(np.roll(N_[2], -int(t * 200), 0)[:H // 4], (W // 2, H // 2))); return cv2.resize(O * top[..., None] * k, (W, H), interpolation=cv2.INTER_LINEAR)
MAND = Foto(WD + 'mand.png', kurve=(.0, .80, .75))

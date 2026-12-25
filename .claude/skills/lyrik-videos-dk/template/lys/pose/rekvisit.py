"""tingene omkring posen: rigtige fotos klippet fri, danske sedler og moenter, prismaerket, smaa poser, silikonefisken og limen. Alt er praemultipliceret lineaert RGBA (f32)."""
import os, sys, math, functools, numpy as np, cv2, skia
HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER, HER + '/..', HER + '/../../ting']
from lys import f32, W, H, lin, _tf
from tivoli import ROD, M, plade, rundt, KORAL, GROEN_, VARM, KOLD
import maerker as MK, udklip as UK, seddel as SE, oppefra as OP
ST = lambda x: x * x * (3 - 2 * x); tr = lambda t, a, b: float(ST(np.clip((t - a) / (b - a), 0, 1)))
def sk(w, h, fn):
    S = skia.Surface(int(w), int(h)); c = S.getCanvas(); c.clear(0); fn(c); a = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; al = a[..., 3:]; return np.concatenate([a[..., :3] ** 2.2 * al, al], 2)
_PYR = {}
def mip(T, s):
    """nedskaleret udgave, saa ingenting flimrer"""
    n = 0
    while s < .5 and min(T.shape[:2]) > 24: s *= 2; n += 1
    if not n: return T, s
    k = (id(T), n)
    if k not in _PYR:
        q = T
        for _ in range(n): q = cv2.resize(q, (max(1, q.shape[1] // 2), max(1, q.shape[0] // 2)), interpolation=cv2.INTER_AREA)
        _PYR[k] = (q, T)
        if len(_PYR) > 400: _PYR.pop(next(iter(_PYR)))
    q = _PYR[k][0]; return q, s * (T.shape[1] / 2 ** n) / q.shape[1]
def saet(I, T, x, y, b, rot=0., a=1., sl=0., lys=1., sx=1., gem=False, spejl=False, plus=False):
    """T med midten i (x, y) og bredden b px i billedet I. sl = sloer i px. plus = kun lyset laegges til. gem = T bruges igen (saa maa den skaleres og gemmes)"""
    s = b / T.shape[1]
    if a <= .003 or b < 1: return I
    if gem: T, s = mip(T, s)
    h, w = T.shape[:2]; c, q = math.cos(math.radians(rot)), math.sin(math.radians(rot)); ex = s * sx * (-1 if spejl else 1); bw = abs(w * ex * c) + abs(h * s * q); bh = abs(w * ex * q) + abs(h * s * c); p = int(3 * sl) + 2; X0, Y0 = int(x - bw / 2) - p, int(y - bh / 2) - p; X1, Y1 = int(x + bw / 2) + p + 1, int(y + bh / 2) + p + 1; x0, y0, x1, y1 = max(0, X0), max(0, Y0), min(I.shape[1], X1), min(I.shape[0], Y1)
    if x1 <= x0 or y1 <= y0: return I
    if sl > 0: rx0, ry0, rx1, ry1 = max(X0, x0 - p), max(Y0, y0 - p), min(X1, x1 + p), min(Y1, y1 + p)
    else: rx0, ry0, rx1, ry1 = x0, y0, x1, y1
    A = f32([[ex * c, -s * q, x - rx0 - ex * c * w / 2 + s * q * h / 2], [ex * q, s * c, y - ry0 - ex * q * w / 2 - s * c * h / 2]]); q_ = cv2.warpAffine(T, A, (rx1 - rx0, ry1 - ry0), flags=cv2.INTER_LINEAR if s <= 1.2 else cv2.INTER_CUBIC)
    if sl > 0:
        k = max(1, int(sl / 4))
        if k > 1: z = cv2.resize(q_, (max(1, q_.shape[1] // k), max(1, q_.shape[0] // k)), interpolation=cv2.INTER_AREA); q_ = cv2.resize(cv2.GaussianBlur(z, (0, 0), sl / k), (q_.shape[1], q_.shape[0]))
        else: q_ = cv2.GaussianBlur(q_, (0, 0), sl)
        q_ = q_[y0 - ry0:y1 - ry0, x0 - rx0:x1 - rx0]
    U = I[y0:y1, x0:x1]
    if I.shape[2] == 4: U *= 1 - q_[..., 3:] * a; U += q_ * f32((*(np.ones(3) * lys), 1)) * a
    else:
        if not plus: U *= 1 - q_[..., 3:] * a
        U += q_[..., :3] * (np.ones(3, f32) * f32(lys)) * a
    return I
def _foto(n, maske=True):
    I = lin(cv2.imread(f'{ROD}/fo/{n}.jpg'))[..., ::-1]
    if not maske: return np.dstack([I, np.ones(I.shape[:2], f32)])
    m = cv2.imread(f'{ROD}/kl/{n}_m.png', 0).astype(f32) / 255; return I, m
@functools.lru_cache(None)
def kat():
    I, m = _foto('kat'); h, w = m.shape; y, x = np.mgrid[0:h, 0:w].astype(f32); m = m * np.clip((500 - y) / 190, 0, 1) * np.clip((x - 420) / 25, 0, 1) * np.clip((905 - x) / 80, 0, 1); g = I @ f32((.3, .5, .2)); oje = np.zeros_like(m)
    for a, b in ((570, 226), (714, 234)): oje = np.maximum(oje, np.exp(-(((x - a) / 34) ** 2 + ((y - b) / 26) ** 2) ** 3))
    gul = np.clip((I[..., 0] - I[..., 2] * 2.2) * 6, 0, 1) * oje; kant = np.clip(cv2.GaussianBlur(m, (0, 0), 14) * -1.5 + 1.4, 0, 1) * m
    K = g[..., None] * f32((.17, .24, .42)) * .8 + kant[..., None] * g[..., None] * f32((3.2, .7, .55)) * .55; K = K * (1 - gul[..., None]) + gul[..., None] * I * f32((2.4, 2.5, .7)) * 1.5; Z = np.dstack([K * m[..., None], m]); return Z[:510, 410:910].copy(), np.dstack([gul[..., None] * I * f32((2.4, 2.5, .7)) * 1.5, gul])[:510, 410:910].copy()
@functools.lru_cache(None)
def haj():
    I, m = _foto('haj'); m = np.clip(m * 1.25 - .15, 0, 1); g = I @ f32((.3, .5, .2)); K = (g ** 1.12)[..., None] * f32((.62, .86, 1.12)) * 1.7; h, w = m.shape; Z = np.dstack([K * m[..., None], m]); ys, xs = np.where(m > .3); return Z[max(0, ys.min() - 20):ys.max() + 20, max(0, xs.min() - 20):xs.max() + 20].copy()
@functools.lru_cache(None)
def kranie():
    """kranie i krom (rigtigt foto). Giver billedet og hullernes midte"""
    I, m = _foto('kranie'); h, w = m.shape; ys, xs = np.where(m > .5); f = np.zeros((h, w), np.uint8); c, _ = cv2.findContours((m > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(f, c, -1, 255, -1); m = np.maximum(m, cv2.GaussianBlur(f.astype(f32) / 255, (0, 0), 1.5)); K = I * 1.15; y0, y1, x0, x1 = max(0, ys.min() - 8), ys.max() + 8, max(0, xs.min() - 8), xs.max() + 8; Z = np.dstack([K * m[..., None], m])[y0:y1, x0:x1].copy(); return Z, ((367 - x0, 272 - y0), (604 - x0, 260 - y0))
@functools.lru_cache(None)
def finger():
    I, m = _foto('finger2'); h, w = m.shape; y, x = np.mgrid[0:h, 0:w].astype(f32); n, lab, st, _ = cv2.connectedComponentsWithStats((m > .4).astype(np.uint8)); k = 1 + int(np.argmax(st[1:, 4])); m = m * cv2.GaussianBlur((cv2.dilate((lab == k).astype(np.uint8), np.ones((5, 5))) > 0).astype(f32), (0, 0), 1); g = I @ f32((.3, .5, .2)); K = (I * .55 + g[..., None] * f32((.42, .46, .62)) * .55) * .75; xs, ys = np.where((m > .5).any(0))[0], np.where((m > .5).any(1))[0]; Z = np.dstack([K * m[..., None], m])[ys.min():ys.max(), xs.min():]; sp = np.argwhere(Z[..., 3] > .5); sp = sp[sp[:, 1].argmin()]; return Z.copy(), (sp[1], sp[0])
@functools.lru_cache(None)
def mercedes():
    I, m = _foto('merc'); h, w = m.shape; y, x = np.mgrid[0:h, 0:w].astype(f32); m = m * np.clip((x - 196) / 6, 0, 1); g = I @ f32((.3, .5, .2)); K = g[..., None] * f32((.32, .42, .66)); r = np.zeros((h, w), f32); cv2.fillPoly(r, [np.int32([(312, 112), (612, 112), (684, 222), (262, 222)])], 1.); r = cv2.GaussianBlur(r, (0, 0), 5)[..., None]; K = K * (1 - .965 * r)
    P = sk(w, h, lambda c: (c.drawRoundRect(skia.Rect.MakeXYWH(404, 369, 156, 34), 4, 4, skia.Paint(Color4f=skia.Color4f(.93, .93, .9, 1), AntiAlias=True)), c.drawRect(skia.Rect.MakeXYWH(406, 371, 12, 30), skia.Paint(Color4f=skia.Color4f(.05, .15, .6, 1))), c.drawString('BO 100 OM', 424, 396, skia.Font(_tf('barlow-condensed-800'), 24), skia.Paint(AntiAlias=True, Color=0xFF111111)))); K = K * (1 - P[..., 3:]) + P[..., :3] * .35
    return np.dstack([K * m[..., None], m])[90:505, 180:790].copy()
LAMPER = ((290 - 180, 312 - 90, 1.), (669 - 180, 312 - 90, 1.), (282 - 180, 412 - 90, .4), (683 - 180, 412 - 90, .4))
@functools.lru_cache(None)
def lighter():
    """haand med lighter: kun lyset laegges til"""
    I = lin(cv2.imread(f'{ROD}/fo/lighter.jpg'))[..., ::-1]; h, w = I.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(f32); I = np.maximum(I - f32((.022, .024, .030)), 0) * np.clip((w - x) / 120, 0, 1)[..., None] * np.clip(x / 200, 0, 1)[..., None]; fl = np.exp(-(((x - 477) / 60) ** 2 + ((y - 235) / 110) ** 2))[..., None]; return np.dstack([I * (.8 + 1.6 * fl), np.clip(I.max(2) * 5, 0, 1)]), (477, 235)
@functools.lru_cache(None)
def polaroid(vaerst=None): return None
# ------------------------------------------------ silikonefisken
@functools.lru_cache(None)
def silikonefisk(_F):
    q = _F.tegn(760, .2, 0., .15); a = q[..., 3]; d = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5); d = cv2.GaussianBlur(d, (0, 0), 5); z = np.sqrt(np.clip(1 - (1 - np.clip(d / 70, 0, 1)) ** 2, 0, 1)) * 62; zy, zx = np.gradient(cv2.GaussianBlur(z, (0, 0), 3)); n = np.dstack([-zx, -zy, np.ones_like(z)]); n /= np.linalg.norm(n, axis=2, keepdims=True); l = np.clip(n @ f32((-.5, -.62, .6)), 0, 1); r2 = np.clip(n @ f32((.62, .3, .5)), 0, 1); tyk = np.clip(d / 60, 0, 1)
    K = (f32((.60, .10, .075)) * (.22 + .62 * l[..., None]) + f32((.95, .25, .16)) * (1 - tyk[..., None]) * .16 + np.clip((l - .90) / .07, 0, 1)[..., None] * .95 + np.clip((r2 - .86) / .1, 0, 1)[..., None] * f32((.5, .22, .22)))
    h, w = a.shape; yy, xx = np.mgrid[0:h, 0:w].astype(f32); xs = np.where(a.max(0) > .5)[0]; ex, ey = xs.max() - 88, h * .45; e = np.hypot(xx - ex, yy - ey); hv = np.clip(22 - e, 0, 1)[..., None]; so = np.clip(13 - np.hypot(xx - ex - 4, yy - ey + 2), 0, 1)[..., None]; gl = np.clip(4.5 - np.hypot(xx - ex - 1, yy - ey + 7), 0, 1)[..., None]; K = K * (1 - hv) + .82 * hv; K = K * (1 - so) + .01 * so; K = K * (1 - gl) + gl
    return np.dstack([K * a[..., None], a]).astype(f32)
# ------------------------------------------------ prismaerket
RED = skia.Color(196, 44, 34)
def _tekst(c, s, x, y, st, font='anton', farve=0xFF17171A, maks=None):
    f = skia.Font(_tf(font), st); b = f.measureText(s)
    if maks and b > maks: f = skia.Font(_tf(font), st * maks / b); b = maks
    c.drawString(s, x - b / 2, y, f, skia.Paint(AntiAlias=True, Color=farve)); return f
@functools.lru_cache(200)
def maerke(stor, hoved='GEVINST', fod='TIVOLI', logo=None):
    """prismaerket af karton, 300 x 420"""
    def g(c):
        p = skia.Path(); p.moveTo(70, 8); p.lineTo(230, 8); p.lineTo(292, 74); p.lineTo(292, 404); p.quadTo(292, 412, 284, 412); p.lineTo(16, 412); p.quadTo(8, 412, 8, 404); p.lineTo(8, 74); p.close(); c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(246, 236, 212))); q = skia.Paint(AntiAlias=True, Color=RED, Style=skia.Paint.kStroke_Style, StrokeWidth=5); c.save(); c.translate(150, 210); c.scale(.91, .93); c.translate(-150, -210); c.drawPath(p, q); c.restore()
        c.drawCircle(150, 46, 17, skia.Paint(AntiAlias=True, Color=RED, Style=skia.Paint.kStroke_Style, StrokeWidth=8)); c.drawCircle(150, 46, 13, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kClear))
        _tekst(c, hoved, 150, 122, 44, farve=RED, maks=220)
        if logo: MK.logo(c, logo, 150, 235, 190 if MK.hoejde(logo) < 1.05 else 190 / MK.hoejde(logo), skygge=None)
        else:
            L = stor.split('|'); n = len(L)
            if n == 1: s = 230; f = skia.Font(_tf('anton'), s); b = f.measureText(stor); s = min(230, 230 * 236 / b); _tekst(c, stor, 150, 246 + s * .43, s)
            else:
                hh = 220 / n
                for i, r in enumerate(L): f = skia.Font(_tf('anton'), 100); s = min(hh / .95, 100 * 236 / f.measureText(r)); _tekst(c, r, 150, 142 + hh * (i + .5) + s * .43, s)
        _tekst(c, fod, 150, 393, 30, farve=RED, maks=220)
    A = sk(300, 420, g); r = np.random.default_rng(4); k = cv2.GaussianBlur(r.normal(0, 1, (420, 300)).astype(f32), (0, 0), 1.1) * .05 + cv2.resize(r.normal(0, 1, (14, 10)).astype(f32), (300, 420), interpolation=cv2.INTER_CUBIC) * .03; A[..., :3] *= (1 + k)[..., None] * np.linspace(1.08, .82, 420, dtype=f32)[:, None, None]; return A * f32((.86, .86, .86, 1))
# ------------------------------------------------ tryk paa posen (1024 x 1024)
@functools.lru_cache(None)
def tryk(slags):
    def g(c):
        if slags == 'lv': MK.logo(c, 'louis-vuitton', 512, 560, 340, farve='#e2b45c', skygge=None); MK.logo(c, 'louis-vuitton-ord', 512, 806, 420, farve='#e2b45c', skygge=None)
        if slags == 'netto': c.drawRoundRect(skia.Rect.MakeXYWH(190, 400, 644, 400), 26, 26, skia.Paint(AntiAlias=True, Color=skia.Color(255, 206, 0))); MK.logo(c, 'netto-hund', 512, 520, 190, skygge=None); MK.logo(c, 'netto-sort', 512, 715, 460, skygge=None)
    A = sk(1024, 1024, g); return A * f32((.75, .75, .75, .97)) if slags == 'lv' else A * f32((.66, .66, .66, .93))
# ------------------------------------------------ smaa ting som enkeltbilleder
@functools.lru_cache(None)
def ting(n, px=420):
    f = lambda c: None; q = px / 2
    if n == 'rolex': f = lambda c: UK.ting(c, 'rolex', q, q, px * .52, skygge=None)
    elif n == 'iphone': f = lambda c: UK.iphone(c, q, q, px * .86, skygge=None)
    elif n == 'nokia': f = lambda c: UK.nokia(c, q, q, px * .86, ('Du er', 'min'), skygge=None)
    elif n.startswith('moent'): f = lambda c: UK.moent(c, int(n[5:]), q, q, px * .8)
    elif n.startswith('logo:'): f = lambda c: MK.logo(c, n[5:], q, q, px * .8, 'guld', skygge=None)
    else: f = lambda c: OP.tegn(c, n, q, q, px * .9 * min(1, OP.MAAL[n]['b'] / OP.MAAL[n]['h']), lampe=(q - 200, q - 300, 500), skygge=0)
    return sk(px, px, f)
@functools.lru_cache(300)
def seddel(rx, ry, bo, v=1000): return sk(560, 420, lambda c: SE.en(c, 280, 210, 470, v, rx=rx * 6, ry=ry * 6, rz=0, boej=bo * .02)) * f32((.8, .8, .8, 1))
@functools.lru_cache(None)
def fartskilt():
    def g(c): P = lambda *k: skia.Paint(AntiAlias=True, Color=skia.Color(*k)); c.drawCircle(250, 250, 240, P(190, 195, 200)); c.drawCircle(250, 250, 234, P(200, 24, 32)); c.drawCircle(250, 250, 184, P(244, 244, 240)); f = _tekst(c, '100', 250, 250 + 84, 200, maks=290)
    A = sk(500, 500, g); y = np.linspace(1.1, .7, 500, dtype=f32)[:, None, None]; return A * np.concatenate([y * np.ones((1, 1, 3), f32) * .8, np.ones_like(y)], 2)
@functools.lru_cache(None)
def lim():
    """en tube superlim med det aegte 3M-maerke, spidsen nedad"""
    def g(c):
        P = lambda *k: skia.Paint(AntiAlias=True, Color=skia.Color(*k)); c.drawRoundRect(skia.Rect.MakeXYWH(60, 6, 240, 46), 6, 6, P(225, 228, 232)); p = skia.Path(); p.moveTo(64, 48); p.lineTo(296, 48); p.cubicTo(290, 260, 262, 420, 236, 500); p.lineTo(124, 500); p.cubicTo(98, 420, 70, 260, 64, 48); c.drawPath(p, P(238, 240, 242)); c.save(); c.clipPath(p, True); c.drawRect(skia.Rect.MakeXYWH(40, 250, 280, 130), P(204, 26, 32)); c.restore(); MK.logo(c, '3m', 180, 150, 128, skygge=None); _tekst(c, 'SUPERLIM', 180, 340, 66, farve=0xFFFFFFFF, maks=176); _tekst(c, '20 G', 180, 440, 44, farve=0xFF17171A)
        c.drawRoundRect(skia.Rect.MakeXYWH(128, 498, 104, 34), 5, 5, P(28, 30, 36)); q = skia.Path(); q.moveTo(146, 530); q.lineTo(214, 530); q.lineTo(188, 640); q.lineTo(172, 640); q.close(); c.drawPath(q, P(36, 38, 46))
    A = sk(360, 650, g); x = np.linspace(-1, 1, 360, dtype=f32)[None, :, None]; s = .35 + .75 * np.clip(1 - (x + .15) ** 2 * 1.7, 0, 1) + .55 * np.exp(-((x + .34) / .07) ** 2) - .12 * np.exp(-((x - .1) / .05) ** 2); r = np.random.default_rng(1); return A * np.concatenate([np.repeat(s * .8, 3, 2) * np.ones((650, 1, 1), f32), np.ones((650, 360, 1), f32)], 2)
def bobler(I, L, SI, lys=1.):
    """luftbobler i vandet: L = [(x, y, r)] i posens enheder"""
    h, w = I.shape[:2]
    for x, y, r in L:
        X, Y, R = w / 2 + x * SI, h / 2 - y * SI, max(2., r * SI); n = int(R) + 3; x0, y0 = int(X) - n, int(Y) - n
        if x0 < 0 or y0 < 0 or x0 + 2 * n >= w or y0 + 2 * n >= h: continue
        yy, xx = np.mgrid[y0:y0 + 2 * n, x0:x0 + 2 * n].astype(f32); q = np.hypot(xx - X, yy - Y) / R; m = np.clip((1 - q) * R, 0, 1); a = (.07 + .55 * np.clip((q - .72) / .28, 0, 1) ** 2) * m; g = np.exp(-(((xx - X + .38 * R) / (.20 * R)) ** 2 + ((yy - Y + .42 * R) / (.16 * R)) ** 2)) * m; k = f32((.50, .62, .80)) * lys * (.5 - .5 * (yy - Y) / R)[..., None]; U = I[y0:y0 + 2 * n, x0:x0 + 2 * n]; U *= (1 - a)[..., None]; U[..., :3] += k * a[..., None] + g[..., None] * 1.6 * lys; U[..., 3] += a + g * (1 - a) * .8
    return I
@functools.lru_cache(None)
def smaaposer(_P, _F):
    """fire smaa poser med hver sin fisk, som faerdige billeder (de haenger bagved og er sloerede)"""
    U = []; B = plade(38) * .34; E = rundt(1, 1, .8)
    for i, (g, y, h) in enumerate(((20, 0., .3), (80, math.pi, .34), (150, .2, .26), (250, math.pi - .2, .32))):
        S = 230; w_, h_ = 460, 640; O = B[1560:1560 + h_, 420:420 + w_].copy(); I1 = np.zeros((760, 760, 4), f32); q = _F.tegn(330, .3 + i * .37, y, .9); saet(I1, q, 380, 400, q.shape[1]); _P.tegn(B, 0, E, O, w_ / 2, 360, S, gir=g, I1=I1, SI=380., niv=h, forskyd=(420, 1560), modes=[(2, 0, .02 * (i % 3 - 1))]); m = _P.maske[..., None]; U.append(np.concatenate([O * m * .9, m * .98], 2))
    return U

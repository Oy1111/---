"""LYSBORDET: 35 mm-strimler og dias på en hvid lysplade, og en lup der kører fra billede til billede (efter brugerens reference R11, Holy Moly-videoen).
Verden er et stort bord i px (1 enhed = 1 px, når zoom er 1). Luppen forstørrer 1,5 gange og står på (LX, LY) på skærmen.
    b = Bord([Strimmel(...), Dias(...), ...])       b.tegn(kam, lup, t) -> premultipliceret RGBA 0-1
    kam = (x, y, zoom): det punkt på bordet, der ligger på (LX, LY)      lup = (x, y): hvor på bordet luppen står"""
import cv2, numpy as np, skia, os, sys, functools
_HER = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, _HER + '/../fotokopi')
from kopi import ss, sti, stoej, til_skia
W, H = 1080, 1920; f32 = np.float32; TTF = _HER + '/../../ting/ttf/'; LX, LY = 510, 1005; FB, FH, TRIN = 677, 428, 718; SS = 1.5; M = 1.5; RY, RI, RF = 315, 281, 401
SORT, ROED = (19, 19, 21), (190, 24, 36); SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def P(f, a=1., st=None, sloer=0., **k):
    p = skia.Paint(Color4f=skia.Color4f(f[0] / 255, f[1] / 255, f[2] / 255, float(np.clip(a, 0, 1))), AntiAlias=True, **k)
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if sloer: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sloer))
    return p
def G(v, a=1., st=None, sloer=0., **k): return P((v, v, v), a, st, sloer, **k)
def R(x0, y0, x1, y1): return skia.Rect.MakeLTRB(x0, y0, x1, y1)
def RR(x0, y0, x1, y1, r): return skia.RRect.MakeRectXY(R(x0, y0, x1, y1), r, r)
@functools.lru_cache(None)
def skrift(fil, s): f = skia.Font(skia.Typeface.MakeFromFile(TTF + fil), s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
def blik(I): s = skia.Surface(I.width(), I.height()); s.getCanvas().drawImage(I, 0, 0); return s.makeImageSnapshot().withDefaultMipmaps()
# ---------- billederne ----------
def lys(I, gamma=.86, lav=1., hoej=99.2, farve=1.02, loeft=.035):
    """et billede på en lysplade: lyset kommer bagfra, så skyggerne åbner, og hvidt brænder næsten ud"""
    x = I.astype(f32) / 255; g = x.mean(2); a, b = np.percentile(g, lav), np.percentile(g, hoej); x = np.clip((x - a) / max(b - a, .25), 0, 1.15); x = np.clip(x, 0, 1) ** gamma; m = x.mean(2, keepdims=True); x = np.clip(m + (x - m) * farve, 0, 1); x = x * x * (3 - 2 * x) * .35 + x * .65; return np.clip(loeft + (1.01 - loeft) * x, 0, 1)
def matte(fil):
    """personens omrids 0-1 (findes med stile/rapper.py én gang og gemmes ved siden af billedet)"""
    f = fil.rsplit('.', 1)[0] + '_matte.png'
    if not os.path.exists(f): sys.path.insert(0, _HER + '/../../../stile'); import rapper; cv2.imwrite(f, rapper.fri(cv2.imread(fil))[..., 3])
    return cv2.imread(f, 0).astype(f32) / 255
def udsnit(fil, boks, b, h, skarp=.45, **k):
    I = cv2.imread(fil); x0, y0, x1, y1 = boks or (0, 0, I.shape[1], I.shape[0]); bw, bh = int(b * SS), int(h * SS); w, q = x1 - x0, y1 - y0; s = max(bw / w, bh / q); cw, ch = bw / s, bh / s; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    A = np.array([[s, 0, -(cx - cw / 2) * s], [0, s, -(cy - ch / 2) * s]], f32); f = lambda J: cv2.warpAffine(J, A, (bw, bh), flags=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); return f, A
class Foto:
    """et billede i en ramme. liv=True: personen er klippet fri og bevæger sig en smule mere end baggrunden, så billedet lever som film"""
    def __init__(s, fil, boks=None, b=FB, h=FH, liv=True, vindue=None, **k):
        f, _ = udsnit(fil, boks, b, h); I = f(cv2.imread(fil)); I = cv2.addWeighted(I, 1.45, cv2.GaussianBlur(I, (0, 0), 1.6), -.45, 0); L = lys(I, **k); L = np.clip(L + .012 * stoej(len(fil), L.shape[1], L.shape[0], .8)[..., None], 0, 1); s.b, s.h, s.vindue, s.fg = b, h, vindue, None; q = lambda A, a=None: blik(til_skia(np.dstack([A[..., ::-1] * 255, np.full(A.shape[:2], 255., f32) if a is None else a * 255])))
        if liv:
            a = ss(.35, .7, f(matte(fil))); m = cv2.dilate(a, np.ones((31, 31))); u = 1 - m; sl = lambda z: cv2.GaussianBlur(z, (0, 0), 26); B = sl(L * u[..., None]) / (sl(u)[..., None] + 1e-3); B = L * (1 - m)[..., None] + B * m[..., None]; s.bg, s.fg = q(B), q(L, cv2.GaussianBlur(a, (0, 0), 1.)); s.midte = ((float((a.sum(0) * np.arange(a.shape[1])).sum() / (a.sum() + 1)) / a.shape[1] - .5) * b, 0)
        else: s.bg = q(L)
        s.arr = L
    def tegn(s, c, t, u=0.):
        """u 0-1: hvor langt vi er i det stop, hvor luppen kigger på billedet"""
        c.save(); c.clipRRect(RR(-s.b / 2, -s.h / 2, s.b / 2, s.h / 2, 7), True); d = R(-s.b / 2, -s.h / 2, s.b / 2, s.h / 2); w = np.sin(t * 1.9 + s.b) * 1.5
        z = 1.03 + .03 * u; c.save(); c.scale(z, z); c.drawImageRect(s.bg, d, SMP); c.restore()
        if s.fg: z, mx = 1.03 + .085 * u, s.midte[0]; c.save(); c.translate(mx + 2 * w, s.h / 2 + 2); c.scale(z, z); c.translate(-mx, -s.h / 2); c.drawImageRect(s.fg, d, SMP); c.restore()
        c.restore()
# ---------- tingene på bordet ----------
class Strimmel:
    def __init__(s, x, y, rot, fotos, nr=1):
        s.x, s.y, s.rot, s.f, s.L = x, y, rot, fotos, len(fotos) * TRIN + 46; s.bred, s.hoej = s.L, 650; s.sprite = _strimmel(len(fotos), nr)
    def midt(s, i): return -s.L / 2 + 23 + TRIN * (i + .5)
    def tegn(s, c, t, U):
        c.drawImageRect(s.sprite, R(-s.L / 2 - 40, -365, s.L / 2 + 40, 385), SMP)
        for i, f in enumerate(s.f): c.save(); c.translate(s.midt(i), 0); f.tegn(c, t, U.get((id(s), i), 0.)); c.drawRRect(RR(-FB / 2, -FH / 2, FB / 2, FH / 2, 7), G(255, .10, 2)); c.restore()
@functools.lru_cache(None)
def _strimmel(n, nr):
    L = n * TRIN + 46; S = skia.Surface(int((L + 80) * SS), int(750 * SS)); c = S.getCanvas(); c.scale(SS, SS); c.translate(L / 2 + 40, 365); x0, x1 = -L / 2, L / 2; r = np.random.default_rng(nr)
    hul = skia.Path(); k = int((L - 20) / 86); fo = (L - (k - 1) * 86) / 2
    for i in range(k):
        for y in (-266, 268): hul.addRRect(RR(x0 + fo + i * 86 - 25.5, y - 21, x0 + fo + i * 86 + 25.5, y + 21, 11))
    c.save(); c.clipPath(hul, skia.ClipOp.kDifference, True); c.drawRect(R(x0 + 3, -314, x1 + 5, 338), P((40, 44, 52), .30, sloer=9)); c.drawPath(sti([(x0 + r.uniform(-3, 3), -318), (x1 + r.uniform(-3, 3), -318), (x1 + r.uniform(-3, 3), 332), (x0 + r.uniform(-3, 3), 332)]), G(17, .985)); c.drawRect(R(x0, -318, x1, -314), G(80, .55)); c.drawRect(R(x0, 328, x1, 332), G(90, .5)); c.drawRect(R(x1 - 4, -318, x1, 332), G(70, .5))
    c.drawPath(hul, G(255, .50, 9, sloer=6)); c.drawPath(hul, G(255, .55, 2.5)); [c.drawLine(x0, y, x1, y, G(255, .035, 1.2)) for y in r.uniform(-310, 325, 16)]; f = skrift('share-tech-mono-400.ttf', 25); am = P((214, 152, 74), .95)
    for i in range(n):
        for q, s_ in ((-.27, f'{nr + i}'), (.23, f'{nr + i}A')): X = x0 + 23 + TRIN * (i + .5 + q); c.drawString(s_, X, 323, f, am); w = f.measureText(s_); c.drawPath(sti([(X + w + 14, 306), (X + w + 28, 313.5), (X + w + 14, 321)]), am)
    c.restore(); return blik(S.makeImageSnapshot())
class Dias:
    """et dias i en grå plastramme, 900 x 900. staa=True: vinduet står op"""
    def __init__(s, x, y, rot, foto, staa=False, efter=None): s.x, s.y, s.rot, s.f, s.staa, s.efter = x, y, rot, [foto], staa, efter; s.bred = s.hoej = 900; s.sprite = _dias(staa, int(abs(x)) % 7)
    def midt(s, i): return 0.
    def tegn(s, c, t, U): c.drawImageRect(s.sprite, R(-500, -500, 500, 500), SMP); s.f[0].tegn(c, t, U.get((id(s), 0), 0.)); s.efter and s.efter(c, t); b, h = (440, 665) if s.staa else (665, 440); c.drawRRect(RR(-b / 2, -h / 2, b / 2, h / 2, 7), G(60, .30, 3, sloer=2))
@functools.lru_cache(None)
def _dias(staa, seed):
    S = skia.Surface(int(1000 * SS), int(1000 * SS)); c = S.getCanvas(); c.scale(SS, SS); c.translate(500, 500); b, h = (440, 665) if staa else (665, 440); q = RR(-450, -450, 450, 450, 40); c.drawRRect(RR(-446, -440, 456, 462, 40), P((70, 78, 88), .25, sloer=13)); sh = skia.GradientShader.MakeLinear([skia.Point(-450, -450), skia.Point(450, 450)], [0xFFEDF0F0, 0xFFE5E9EA, 0xFFDFE4E6])
    c.drawRRect(q, skia.Paint(Shader=sh, AntiAlias=True)); c.drawRRect(RR(-447, -447, 447, 447, 38), G(255, .85, 5)); c.drawRRect(RR(-442, -442, 446, 446, 36), P((150, 160, 166), .45, 2)); c.drawRRect(RR(-412, -412, 412, 412, 24), P((158, 170, 176), .55, 2.2)); c.drawRRect(RR(-409.5, -409.5, 414.5, 414.5, 24), G(255, .8, 2.))
    for i in range(9): y = -110 + i * 28; c.drawLine(-438, y, -398 if i % 4 == 0 else -408, y, P((140, 150, 156), .7, 2.2))
    c.drawCircle(-426, -330, 5.5, P((95, 104, 112), .85)); c.drawRRect(RR(-b / 2 - 34, -h / 2 - 34, b / 2 + 34, h / 2 + 34, 20), P((150, 160, 166), .5, 2.5)); c.drawRRect(RR(-b / 2 - 30, -h / 2 - 30, b / 2 + 30, h / 2 + 30, 18), G(251, 1.)); c.drawRRect(RR(-b / 2 - 5, -h / 2 - 5, b / 2 + 5, h / 2 + 5, 10), P((120, 128, 134), .55, sloer=4)); c.drawRRect(RR(-b / 2, -h / 2, b / 2, h / 2, 7), G(20))
    return blik(S.makeImageSnapshot())
# ---------- den røde fedtstift ----------
def krids(c, p, k, b=17, f=(198, 28, 40)):
    """p: punkter i verdens-px, k 0-1: hvor meget der er tegnet"""
    n = len(p); m = int(np.ceil(np.clip(k, 0, 1) * n))
    if m < 2: return
    s = sti(p[:m], False); c.drawPath(s, P((90, 10, 18), .28, b + 3, sloer=2)); c.drawPath(s, P(f, .95, b)); q = P((240, 118, 116), .70, b * .28); q.setPathEffect(skia.DashPathEffect.Make([b * 1.2, b * 1.9], 3)); c.drawPath(s, q)
def ring(x, y, rx, ry, seed=1, n=70): a = np.linspace(-np.pi / 2 - .15, 1.5 * np.pi + .22, n); r = np.random.default_rng(seed); w = 1 + np.interp(a, np.linspace(a[0], a[-1], 9), r.normal(0, .035, 9)) + np.linspace(0, .06, n); return np.stack([x + rx * w * np.cos(a), y + ry * w * np.sin(a)], 1)
def streg(x0, y0, x1, y1, bue=.05, n=24): u = np.linspace(0, 1, n); dx, dy = x1 - x0, y1 - y0; b = np.sin(np.pi * u) * bue; return np.stack([x0 + dx * u - dy * b, y0 + dy * u + dx * b], 1)
# ---------- bord og lup ----------
@functools.lru_cache(None)
def _plade():
    y, x = np.mgrid[0:H, 0:W].astype(f32); v = 1 - .072 * ss(.55, 1.12, np.hypot((x - 540) / 1000, (y - 900) / 1250)) + .004 * cv2.resize(stoej(3, W // 8, H // 8, 6), (W, H)); A = np.array([243, 244, 247], f32) * v[..., None]; return til_skia(np.dstack([np.clip(A, 0, 255), np.full((H, W), 255, f32)]))
class Bord:
    def __init__(s, ting, stoev=900, felt=(-400, -900, 8200, 6400)): s.t = ting; r = np.random.default_rng(5); s.st = np.stack([r.uniform(felt[0], felt[2], stoev), r.uniform(felt[1], felt[3], stoev), r.uniform(1., 3.1, stoev), r.uniform(.25, .7, stoev)], 1); s.over = []; s.U = {}
    def verden(s, c, px, py, ax, ay, z, t, r_):
        """tegner bordet, så verdens-punktet (px, py) ligger på (ax, ay) i zoom z; kun det, der er inden for r_ px"""
        c.save(); c.translate(ax, ay); c.scale(z, z); c.translate(-px, -py)
        if z > .4:
            for x, y, d, a in s.st[(np.abs(s.st[:, 0] - px) < r_ / z) & (np.abs(s.st[:, 1] - py) < r_ / z)]: c.drawCircle(x, y, d, G(70, a))
        for q in s.t:
            if abs(q.x - px) < q.bred / 2 + r_ / z + 60 and abs(q.y - py) < q.hoej / 2 + r_ / z + 60: c.save(); c.translate(q.x, q.y); c.rotate(q.rot); q.tegn(c, t, s.U); [f(c, t) for g, f in s.over if g is q]; c.restore()
        c.restore()
    def et(s, kam, lup, t, lupvis=1.):
        S = skia.Surface(W, H); c = S.getCanvas(); c.drawImage(_plade(), 0, 0); kx, ky, z = kam; s.verden(c, kx, ky, LX, LY, z, t, 1500); lx, ly = LX + (lup[0] - kx) * z, LY + (lup[1] - ky) * z
        if lupvis > 0 and -500 < lx < W + 500: s.lup(c, lx, ly, z, lup, t)
        return S.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(f32) / 255
    def lup(s, c, x, y, z, lup, t):
        c.save(); c.translate(x, y); c.scale(z, z); c.drawCircle(8, 16, RF + 2, P((60, 70, 84), .13, sloer=16)); c.drawCircle(6, 14, RY + 6, P((30, 36, 46), .34, sloer=20))
        c.drawCircle(0, 0, RF, G(255, .17)); c.drawCircle(0, 0, RF, P((128, 138, 148), .55, 3.)); c.drawCircle(0, 0, RF - 6, G(255, .32, 14, sloer=5)); c.drawCircle(0, 0, RF - 4, G(255, .92, 3.4)); c.restore()
        c.save(); k = skia.Path(); k.addCircle(x, y, RI * z); c.clipPath(k, True); c.drawColor(skia.Color(246, 247, 249)); s.verden(c, lup[0], lup[1], x, y, z * M, t, RI * z * 1.05); c.translate(x, y); c.scale(z, z)
        c.drawCircle(0, 0, RI, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(0, 0), RI, [0x00000000, 0x00000000, 0x3A101418], [0, .80, 1]))); c.drawArc(R(-RI + 24, -RI + 24, RI - 24, RI - 24), 188, 52, False, G(255, .20, 3.)); c.drawCircle(-6, -10, RI - 6, G(255, .12, 9, sloer=5)); c.restore()
        c.save(); c.translate(x, y); c.scale(z, z); rm = (RY + RI) / 2; c.drawCircle(0, 0, rm, G(17, 1, RY - RI)); c.drawCircle(0, 0, RY - 3, G(70, .55, 2.5)); c.drawCircle(0, 0, RI + 3, G(4, .9, 5)); c.drawCircle(0, 0, RI - 1.5, P((188, 128, 112), .55, 2.)); c.drawCircle(0, 0, rm + 5, G(255, .05, 9, sloer=4))
        c.drawArc(R(-rm - 5, -rm - 5, rm + 5, rm + 5), 197, 62, False, G(120, .75, 8, sloer=1.2)); c.drawArc(R(-rm + 2, -rm + 2, rm - 2, rm - 2), 20, 40, False, G(110, .22, 6, sloer=3)); c.restore()
    def tegn(s, K, t, lukker=.75):
        """K(t) -> (kam, lup). Hurtige kørsler bliver til bevægelsessløring: flere del-billeder lagt sammen"""
        a, b = K(t - .5 / 30), K(t + .5 / 30); v = max(np.hypot(b[0][0] - a[0][0], b[0][1] - a[0][1]) * a[0][2], np.hypot(b[1][0] - a[1][0], b[1][1] - a[1][1]) * a[0][2], abs(np.log(b[0][2] / a[0][2])) * 700); n = int(np.clip(v * lukker / 8, 1, 14)); O = 0
        for i in range(n): u = ((i + .5) / n - .5) * lukker / 30; k, l = K(t + u); O = O + s.et(k, l, t + u)
        return O / n
# ---------- skriften ----------
def linjer(L, bredde=800):
    """L: [[(ord, t, farve), ...], ...] med linjens stil 's' (lille) eller 'k' (stor) som første element. Giver ord med plads"""
    ud, y = [], 253
    for st, *o in L:
        f = skrift('anton.ttf', 200); cap = 90 if st == 's' else 178; w = [f.measureText(q[0]) / 200 for q in o]; mel = .235; tot = sum(w) + mel * (len(o) - 1); s = min(cap / .859 * 1.0, bredde / tot); cap = s * .859; x = LX - tot * s / 2; y += cap
        for q, b in zip(o, w): ud.append((q[0], q[1], q[2] if len(q) > 2 else SORT, x, y, s)); x += (b + mel) * s
        y += 34 if st == 's' else 40
    return ud
def skriv(c, ord_, t, slut, op=12):
    a_ = 1 - ss(slut - .12, slut + .01, t); dy = -op * (1 - a_)
    if a_ <= 0: return
    V = [(w, f, x, y + dy, s, float(ss(q - .035, q + .06, t) * a_)) for w, q, f, x, y, s in ord_ if t > q - .035]
    for w, f, x, y, s, a in V: c.drawString(w, x, y, skrift('anton.ttf', s), G(250, a * .85, 16, sloer=9)); c.drawString(w, x, y, skrift('anton.ttf', s), G(250, a * .9, 5, sloer=2))
    for w, f, x, y, s, a in V: c.drawString(w, x, y, skrift('anton.ttf', s), P(f, a))

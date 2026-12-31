"""D1ma - Losses, 55,73 s: en flipbog tegnet med blyant efter rigtig film, og lyset kommer ind gennem hullerne i papiret"""
from flip import *
import flip; from flip import _hg, _tf, _tand, _amb, _papir
import subprocess
T = NF / FPS; B0 = 1.086; SL = .3871
O_ = __import__('json').load(open(f'{ROD}/lyd/ord.json' if os.path.exists(f'{ROD}/lyd/ord.json') else os.path.join(os.path.dirname(os.path.realpath(__file__)), 'ord.json')))
def o(l, a, b=None, tekst=None):          # ordene a..b i linje l med deres tider
    q = O_[l - 1][a - 1:(b or a)]; return [((tekst.split()[i] if tekst else w).upper(), s) for i, (w, s, e) in enumerate(q)]
def puls(t, d=.16): return math.exp(-((t - B0) % SL) / d)
def takt(t, d=.3): return math.exp(-((t - B0) % (SL * 4)) / d)
u_ = lambda t, a, b: min(1., max(0., (t - a) / (b - a)))
Y1 = 236
def To(smaa, stor, st=330, st1=98, y=Y1, til=1e9, til1=None, slags='b', luft=36, **k):          # lille linje + stort ord
    R = Rk(stor, 0, st, til, slags, **k); R.y = y + luft + KAP * R.st; r = [R]
    if smaa: r.append(Rk(smaa, y, st1, til if til1 is None else til1, slags, **k))
    return r
KM = [None]
def bleg(D, a=560, b=760): _, y = gitter(); KM[0] = d_(y, a, b); return D * (KM[0] * .92 + .08)
lys2 = lambda g, gam: np.clip(g, 0, 1) ** gam
def klar(g, c=2., n=6): return cv2.createCLAHE(c, (n, n)).apply((np.clip(g, 0, 1) * 255).astype(np.uint8)).astype(f32) / 255
def hm(m): return sdf(cv2.resize(m.astype(f32), (HW, HH), interpolation=cv2.INTER_AREA))
def skya(p, seed, st=.12, sk=260): r = rnd(0, seed); return st * stoej(W, H, sk, seed, 4)
S = {}; NAVN = []
def scene(f): S[f.__name__] = f; NAVN.append(f.__name__); return f
# ---------------------------------------------------------------- 1 STOLT
def _straaler(p, x0, y0, n=30, st=.22, r0=300):
    x, y = gitter(); a = np.arctan2(y - y0, x - x0); r = np.hypot(x - x0, y - y0); q = .5 + .5 * np.sin(a * n + 3 * np.sin(a * 3 + p * .7)); return st * np.clip(q * 2 - .7, 0, 1) * d_(r, r0, r0 + 80) * (1 - .6 * d_(r, r0 + 250, r0 + 900))
@scene
def stolt(p, t):
    s = 28.86 + .41 * max(0, t); hx = np.interp(s, [28.9, 29.2, 29.5, 29.7, 29.9], [893, 930, 945, 954, 960]); hy = np.interp(s, [28.9, 29.2, 29.5, 29.9], [140, 180, 200, 222]); z = 1.36 + .05 * u_(t, 0, 2.6)
    g = film('mv/mv1.m4v', s, hx, hy, z, 540, 905); D = moerke(g, .08, .74, 1.1); m = cv2.GaussianBlur(g, (0, 0), 5) < .44; m[:700] &= np.abs(gitter()[0][:700] - 540) < 260
    D = np.maximum(D, _straaler(p, 540, 940, 26, .30, 330)); return dict(D=D, g=g, hul=np.maximum(rund(540, 940, 312 + 10 * puls(t)), -hm(m)), rk=To(o(1, 1, 5), o(1, 6), 330, til=1.95, til1=1.66) + [Rk(o(1, 7, 8), 706, 100, 2.02)] + [Rk(o(2, 1, 4), Y1, 98)], lys=.92 + .14 * puls(t))
# ---------------------------------------------------------------- 2 ÆNDRET
_sf = lambda: cv2.imread(f'{ROD}/mk/sf.png', -1)
def fugl_lag(cx, cy, z, flap, rot):
    q = _sf().astype(f32) / 255; h, w = q.shape[:2]; o_ = np.zeros((H, W, 4), f32)
    for sg in (-1, 1):
        A = q.copy(); (A[:, w // 2:] if sg < 0 else A[:, :w // 2])[:] = 0; c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot)); fx = z * flap; sk = -.32 * (1 - flap) * z * sg          # vingen loeftes og bliver smal
        M = f32([[fx * c - sk * s, -z * s], [fx * s + sk * c, z * c]]); M = np.hstack([M, f32([[cx], [cy]]) - M @ f32([[w / 2], [h * .45]])]); o_ = np.maximum(o_, cv2.warpAffine(A, M, (W, H), flags=cv2.INTER_LINEAR))
    return o_
@scene
def aendret(p, t):
    u = u_(t, 2.4, 4.2); g = saet(foto('monark.jpg'), 365, 640, 1.62, 540, 1510, kant='spejl'); D = moerke(g, .16, .52, .9) * .75; _, y = gitter(); q = d_(y, 1395, 1500); g = g * q + .5 * (1 - q); D = D * q + .10 * stoej(W, H, 300, 4, 3)
    fl = [1., .74, .40, .70, .97][p % 5] if t > 2.68 else .16 + .3 * u_(t, 2.4, 2.7); L = fugl_lag(540 + 26 * math.sin(p * .5), 1110 - 110 * ud(u), 1.42 + .1 * u, fl, 7 * math.sin(p * .37)); a = L[..., 3]; D = D * (1 - a) + np.clip(1.05 - L[..., 0], 0, 1) * a; g = g * (1 - a) + a * L[..., 0]
    return dict(D=D, g=g, hul=hm(L[..., 1] > .45), rk=To(o(2, 1, 4), o(2, 5), 330) + [Rk(o(2, 6, 7), 706, 100)], lys=.95 + .15 * puls(t))
# ---------------------------------------------------------------- 3 VENDT: kurven falder, siden vendes, og saa stiger den
KU = f32([(-40, 760), (90, 830), (170, 1010), (260, 930), (350, 1140), (455, 1075), (560, 1300), (650, 1225), (770, 1470), (860, 1405), (1010, 1640)])
def _graf(p, spejl):
    x, y = gitter(); d = np.minimum(np.abs((x + 14) % 90 - 45 - 42.5) , np.abs((y + 20) % 90 - 45 - 42.5)); D = .34 * np.exp(-(d / 1.5) ** 2) * d_(y, 660, 760) + .07
    r = np.random.default_rng(5); xs = np.arange(75, 1040, 62)
    def f(c):
        for i, q in enumerate(xs):
            ym = np.interp(q, KU[:, 0], KU[:, 1]); a = r.uniform(24, 95); c1 = r.uniform(30, 90); c.drawLine(q, ym - a - 40, q, ym + a + 40, P(4, .8)); c.drawRect(skia.Rect.MakeLTRB(q - 17, ym - a * .5, q + 17, ym + c1 * .6), P(0 if i % 3 else 4, .85))
    M = tegn(f, W, H, 1.) * .8; D = np.maximum(D, M); return D[:, ::-1] if spejl else D
def _kurve(k, spejl, pil):
    pts = [tuple(KU[0])]; n = len(KU) - 1; f = k * n
    for i in range(n):
        if f > i: q = min(1, f - i); pts.append(tuple(KU[i] * (1 - q) + KU[i + 1] * q))
    if pil == 0 and spejl: pts = [(-40, 760)] + pts[1:]
    def d(c):
        c.drawPath(sti(pts), P(30)); (x0, y0), (x1, y1) = pts[-2], pts[-1]; a = math.atan2(y1 - y0, x1 - x0) if not spejl else 0
        if pil and not spejl: c.save(); c.translate(x1, y1); c.rotate(math.degrees(a)); c.drawPath(sti([(-26, -62), (62, 0), (-26, 62)], True), P()); c.restore()
        if pil and spejl: x1, y1 = 118, 846; c.save(); c.translate(x1, y1); c.rotate(180 + 58); c.scale(pil, pil); c.drawPath(sti([(-30, -72), (74, 0), (-30, 72)], True), P()); c.restore()
    m = tegn(d); return sdf(m[:, ::-1] if spejl else m)
@scene
def falder(p, t):
    k = min(1, ud(u_(t, 3.98, 4.66)) + .12); return dict(D=_graf(p, False), hul=_kurve(k, False, 1), rk=To(o(3, 1, 4), [("VENDT", 99)], 330), lys=.8 + .15 * puls(t))
@scene
def stiger(p, t):
    q = _graf(p, True) * .16; k = u_(t, 5.08, 5.24); return dict(D=q + .04, hul=_kurve(1, True, .01 + .99 * blod(k)), rk=To(o(3, 1, 4), [("VENDT", 4.86)], 330) + [Rk(o(3, 6, 8), 706, 100)], lys=1. + .15 * puls(t))
# ---------------------------------------------------------------- 4 LOSSES
def bogst(s, x0, x1, y, h, ud_=()):
    """bogstaver strakt, saa de fylder fra x0 til x1 og er h hoeje. giver (maske, [midten af hvert bogstav])"""
    f = skia.Font(_tf('anton'), 400); b = [f.measureText(c) for c in s]; sx = (x1 - x0) / sum(b); sy = h / (400 * KAP); xs = []; pth = []; x = x0
    for c, w in zip(s, b): xs.append((x + w * sx / 2, w * sx)); pth.append(x); x += w * sx
    def d(c):
        for i, ch in enumerate(s):
            if i in ud_: continue
            c.save(); c.translate(pth[i], y); c.scale(sx, sy); c.drawString(ch, 0, 0, f, P()); c.restore()
    return tegn(d, W, H, 1.), xs
@scene
def losses(p, t):
    g = saet(foto('by.jpg'), 480, 416, 1.95, 540, 1330, kant='spejl'); D = bleg(moerke(g, .05, .62, .9), 420, 900) * .80; x, y = gitter(); n = t + S16 > 7.31; hul = None
    if n:
        k = ud(u_(t, 7.46, 7.98)); h = 470 * min(1, .6 + .4 * u_(t, 7.2, 7.36)); M, xs = bogst('LOSSES', 44, 1036, 1326, h, (1,)); O, _ = bogst('LOSSES', 44, 1036, 1326, h, (0, 2, 3, 4, 5)); al = np.maximum(M, O); D = D * (1 - .8 * np.clip(bloed(al, 16) * 1.6, 0, 1)); E = np.roll(al, (-9, 12), (0, 1)); D = np.maximum(D * (1 - M), M * .97); D = np.maximum(D, .50 * np.clip(E - al, 0, 1))
        R = al[1326 - 440:1326][::-1]; q = np.roll(R, 3 * (p % 3) - 3, 1); D[1336:1336 + 440] = np.maximum(D[1336:1336 + 440], q * (.55 - .5 * np.linspace(0, 1, 440)[:, None]))
        ox, ow = xs[1]; o2 = sdf(cv2.resize(O, (HW, HH), interpolation=cv2.INTER_AREA)); cx, cy = mix(ox, 540, blod(k)), mix(1326 - h / 2, 610, k); X, Y = _hg(); m = f32([[1, 0, (ox - cx) / 2], [0, 1, (1326 - h / 2 - cy) / 2]]); o2 = cv2.warpAffine(o2, m, (HW, HH), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); hul = flet(o2, rund(cx, cy, 165), blod(u_(k, .05, .75)))
        if k > .02: D = np.maximum(D * (1 - O), O * .97); D = D * (1 - np.clip(1 - cv2.resize(rund(cx, cy, 190), (W, H)) / 8, 0, 1))
    return dict(D=D, g=g if not n else None, hul=hul, rk=[Rk(o(4, 1, 2), Y1, 98), Rk(o(4, 3, 4), Y1 + 166, 150)], lys=1.0 + .2 * puls(t), ro=.8)
# ---------------------------------------------------------------- 5 TJENT / DELT: en 20-krone gnedet frem med blyant
@functools.lru_cache(1)
def _moent():
    I = cv2.imread(f'{LYS}/../ting/maerker/foto/moent-20kr.webp', -1); g = cv2.cvtColor(I[..., :3], cv2.COLOR_BGR2GRAY).astype(f32) / 255; a = I[..., 3].astype(f32) / 255; g = cv2.resize(g, (700, 700), interpolation=cv2.INTER_CUBIC); a = cv2.resize(a, (700, 700)); l = cv2.GaussianBlur(g, (0, 0), 26); s = np.sqrt(cv2.GaussianBlur((g - l) ** 2, (0, 0), 30)) + .03; q = np.clip(.5 + (g - l) / s * .27, 0, 1)
    G = np.ones((H, W), f32); A = np.zeros((H, W), f32); G[690:1390, 190:890] = q; A[690:1390, 190:890] = a; return G, A
@scene
def tjent(p, t):
    G, A = _moent(); x, y = gitter(); k = u_(t, 7.9, 8.86); r = (x * .5 + y + 90 * np.sin(x / 46 + p) * (k < 1) - 750) / 1050; rub = d_(k * 1.35 - r, 0, .10) * d_(np.hypot(x - 540, y - 1040) + 40 * np.sin(np.arctan2(y - 1040, x - 540) * 9), 560, 390); D = np.maximum(.30 * rub * (1 - A), (1.02 - G) * A * rub * .98 + .10 * A * rub) + .05
    X, Y = _hg(); an = (np.arctan2(Y - 1040, X - 540) + math.pi / 2) % (2 * math.pi); ring = np.abs(np.hypot(X - 540, Y - 1040) - 357) - 9; ring = np.where(an < 2 * math.pi * ud(k) + .02, ring / 2, 40.)
    return dict(D=D, hul=ring.astype(f32), rk=To(o(5, 1, 4), o(5, 5), 330, til=9.24) + To(o(5, 6, 7), o(5, 8), 330), lys=.9 + .2 * puls(t))
# ---------------------------------------------------------------- 6 KENDT / SET
@scene
def set_(p, t):
    s = np.interp(t, [10.0, 10.6, 11.0, 11.9, 12.4], [.12, .5, .5, 1.75, 1.95]); z = 1.38 + .12 * u_(t, 9.8, 12.3); g = film('kl/oeje1.mp4', s, 917, 396, z, 540, 1150, kant='spejl'); D = bleg(moerke(g, .10, .72, 1.25), 560, 700); k = ud(u_(t, 11.84, 12.0)); r = 46 * k + 4 * puls(t) * k
    return dict(D=D, g=g, hul=rund(540, 1150, r) if k > 0 else None, rk=To(o(6, 1, 5), o(6, 6), 330, til=11.52) + To(o(6, 7, 8), o(6, 9), 360))
# ---------------------------------------------------------------- 7 SOLSKIN / MORGENSTUND
@scene
def solskin(p, t):
    s = .2 + .5 * u_(t, 12.2, 13.5); sx, sy = np.interp(s, [.3, 1.5], [1167, 1238]), np.interp(s, [.3, 1.5], [459, 347]); g = film('kl/sol1.mp4', s, sx, 540, 2.0, 540, 1420, kant='spejl'); D = bleg(moerke(g, .05, .66, .9), 1100, 1420); r = 205 + 16 * puls(t); D = np.maximum(D, _straaler(p, 540, 1080, 34, .42, 330))
    X, Y = _hg(); an = np.arctan2(Y - 1080, X - 540); rr = np.hypot(X - 540, Y - 1080); n = 16; q = ((an + p * .0) / (2 * math.pi) * n + .5) % 1 - .5; j = np.floor((an / (2 * math.pi) * n + .5) % n).astype(int); L = r + 95 + 62 * ((j + p) % 2) + 40 * puls(t); w = np.abs(q) * 2 * math.pi / n * rr; strl = np.maximum(w - 11 * (1 - (rr - r) / (L - r + 60)), np.maximum(r + 38 - rr, rr - L)) / 2
    return dict(D=D, g=None, hul=smin(rund(540, 1080, r), strl), rk=[Rk(o(7, 1), Y1 + 150, 280), Rk(o(7, 2, 4), Y1 + 280, 100)], lys=1.05 + .2 * puls(t))
@scene
def morgenstund(p, t):
    z = .86 + .06 * u_(t, 13.4, 14.2); g = saet(foto('smil2.jpg'), 830, 690, z, 540, 1140, kant='spejl'); g = klar(g, 2.5); D = bleg(moerke(g, .10, .84, 1.0), 540, 700); cx, cy = 540 + (747 - 830) * z, 1140 + (667 - 690) * z; pts = [(540 + (a - 830) * z, 1140 + (b - 690) * z) for a, b in ((663, 592), (750, 583), (836, 592), (842, 690), (828, 746), (700, 752), (668, 738), (655, 660))]
    m = tegn(lambda c: c.drawPath(sti(pts, True), P())); m = np.maximum(m, tegn(lambda c: c.drawPath(sti(pts, True), P(10)))); X, Y = _hg(); k = blod(u_(t, 13.42, 13.6)); l = 170 * k * (.75 + .35 * ((p % 2))); gx, gy = cx - 40, cy - 60; st = np.minimum(np.abs(X - gx) + np.abs(Y - gy) * 7 , np.abs(X - gx) * 7 + np.abs(Y - gy)); glimt = (st - l) / 14
    return dict(D=D, g=g, hul=smin(sdf(m), glimt), rk=[Rk(o(7, 2, 4), Y1, 98), Rk(o(7, 5), Y1 + 215, 330)], lys=.95 + .2 * puls(t))
# ---------------------------------------------------------------- 8 DEM DER ELSKER MIG
@scene
def elsker(p, t):
    z = 1.2 + .08 * u_(t, 14, 16.4); g = saet(foto('venner5.jpg'), 960, 650, z, 540, 1200, kant='spejl'); D = bleg(moerke(g, .10, .80, .9), 620, 800); H_ = []
    for i, (x, y, t0) in enumerate(((712, 520, 15.13), (922, 492, 15.32), (1064, 548, 15.56), (1232, 500, 15.77))):
        k = blod(u_(t, t0 - .06, t0 + .12))
        if k > 0: H_.append((540 + (x - 960) * z, 1200 + (y - 650) * z, 52 * k * (1 + .22 * puls(t, .1))))
    return dict(D=D, g=g, hul=sdf(tegn(lambda c: [c.drawPath(hjerte(*h), P()) for h in H_])) if H_ else None, rk=To(o(8, 1, 5), o(8, 6), 330) + [Rk(o(8, 7, 8), 706, 100)], lys=1.1)
# ---------------------------------------------------------------- 9 VENDT igen: timeglasset
def _glas(p, t):
    x, y = gitter(); cy = 1225; h = 395; v = (y - cy) / h; r = 26 + 236 * np.sin(np.clip(np.abs(v), 0, 1) ** .80 * math.pi * .5) ** 1.2 * (1 - .10 * np.clip(np.abs(v) - .8, 0, 1) * 5); q = (x - 540) / np.maximum(r, 1); ins = (np.abs(q) < 1) & (np.abs(v) < 1)
    D = .10 + .10 * stoej(W, H, 300, 8, 3); gl = .10 + .62 * np.abs(q) ** 7 + .22 * np.exp(-((q + .62) / .07) ** 2) * 0; hoej = np.exp(-((q + .55) / .10) ** 2) * .5; D = np.where(ins, np.clip(gl - hoej * .4, 0.02, 1), D); kant = np.abs(np.abs(x - 540) - r) < 5; D = np.where(kant & (np.abs(v) < 1), .92, D)
    for s in (-1, 1): yp = cy + s * (h + 34); m = (np.abs(y - yp) < 36) & (np.abs(x - 540) < 330 - 10 * np.abs(y - yp) / 36); D = np.where(m, .62 + .30 * ((y - yp) / 36) + .12 * np.sin(x / 23 + np.sin(x / 90) * 3), D)
    for s in (-1, 1): xs = 540 + s * 296; m = (np.abs(x - xs) < 15 + 5 * np.cos(v * 9)) & (np.abs(v) < 1); D = np.where(m, .45 + .5 * np.abs((x - xs + 5) / 20), D)
    D = np.maximum(D, .55 * np.exp(-((y - (cy + h + 88)) / 26) ** 2) * (np.abs(x - 560) < 380)); X, Y = _hg(); V = (Y - cy) / h; R = cv2.resize(r.astype(f32), (HW, HH)) - 17; k = u_(t, 17.5, 18.75) * .5 ** .5 * .6; top = -.80 + .55 * k + .03 * np.abs(X - 540) / 100 * (1 if k > 0 else 0)
    A = np.maximum(np.abs(X - 540) - R, np.maximum(top * h - (Y - cy), (Y - cy) + 8))
    if t > 17.42: b = .97 - .55 * k; pil = np.maximum(np.abs(X - 540) - R, np.maximum((b * h + np.abs(X - 540) * .55) - (Y - cy), (Y - cy) - .97 * h)); st = np.maximum(np.abs(X - 540) - 5, np.maximum(-8 - (Y - cy), (Y - cy) - .95 * h * u_(t, 17.42, 17.6))); A = smin(A, smin(pil, st))
    return D, A / 2
@scene
def glasned(p, t): D, A = _glas(p, 16.); return dict(D=D, hul=A, rk=[Rk(o(9, 1, 4), 1345, 150, vend=True)], lys=.8, vendt=True)
@scene
def glasop(p, t): D, A = _glas(p, t); return dict(D=D, hul=A, rk=To(o(9, 1, 4), [("VENDT", 17.2)], 330) + [Rk(o(9, 6, 8), 706, 100)], lys=1. + .18 * puls(t))
# ---------------------------------------------------------------- 10 SOLEN KOMMER OP, ALHAMDULILLAH
@functools.lru_cache(1)
def _arab():
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(f'{ROD}/font/amiri-bold.ttf', 300, layout_engine=ImageFont.Layout.RAQM); I = Image.new('L', (1600, 700), 0); ImageDraw.Draw(I).text((800, 350), 'الحمد لله', 255, f, 'mm', direction='rtl', language='ar'); a = np.array(I); y, x = np.nonzero(a > 40); return a[y.min():y.max() + 1, x.min():x.max() + 1]
@scene
def solop(p, t):
    k = np.interp(t, [18.4, 18.8, 19.8, 20.2, 21.8], [0, .10, .52, .96, 1.0]); z = 2.25 + .12 * u_(t, 18.4, 21.8); g = film('mv/mv1.m4v', 19.36, 446, 360, z, 540, 1330, kant='spejl'); D = bleg(moerke(g, .06, .60, 1.), 760, 1200); m = (cv2.GaussianBlur(g, (0, 0), 2) < .47); m[1560:] = True; m[:900] = False; cy = 1560 - 560 * k; r = 285 + 14 * puls(t) * (t > 20.2); hul = np.maximum(rund(540, cy, r), -hm(m)); D = np.maximum(D, _straaler(p, 540, cy, 30, .34, r + 60) * (~m))
    dyb = None
    if t + S16 > 20.32: a = _arab(); w = int(470 * (.9 + .1 * blod(u_(t, 20.25, 20.5)))); q = cv2.resize(a, (w, int(a.shape[0] * w / a.shape[1])), interpolation=cv2.INTER_AREA).astype(f32) / 255; M = np.zeros((H, W), f32); y0 = int(cy - 40 - q.shape[0] / 2); M[y0:y0 + q.shape[0], 540 - w // 2:540 - w // 2 + w] = q; hul = np.maximum(hul, (cv2.resize(M, (HW, HH), interpolation=cv2.INTER_AREA) - .5) * 4); D = np.maximum(D, M); dyb = M
    return dict(D=D, g=g, hul=hul, dyb=dyb, ryst_=.8, rk=To(o(10, 1, 2), o(10, 3), 330, til=20.30, til1=20.30) + [Rk(o(10, 4), Y1 + 130, 330, max=930)], lys=1.0 + .22 * puls(t) + .2 * (t > 20.2))
# ---------------------------------------------------------------- 11 OVERLEVE: lyset revner asfalten, og saa kommer spiren
@scene
def revne(p, t):
    z = 3.05; pa = np.load(f'{ROD}/mk/revne.npy').astype(f32); g = saet(foto('revne.jpg'), 660, 319, z, 540, 960, kant='spejl'); D = np.clip(moerke(g, .10, .62, 1.) * 1.0, 0, .92) * .8; X, Y = _hg(); ys = (Y - 960) / z + 319; cx = 540 + (np.interp(ys.ravel(), np.arange(len(pa)), pa).reshape(ys.shape) - 660) * z; k = ud(u_(t, 21.7, 23.35)); front = 1990 - 1420 * k; b = (4 + 26 * u_(t, 21.7, 23.5)) * np.clip((Y - front) / 420, 0, 1) ** .6 * (.75 + .5 * stoej(HW, HH, 24, 3, 2)); hul = ((np.abs(X - cx) - b) / 2 + 40 * (Y < front)).astype(f32)
    r2 = np.random.default_rng(4)
    if k > .4:
        def gren(c):
            for i in range(9):
                y = 1900 - i * 150; q = u_(k, .3 + i * .055, .6 + i * .055)
                if q > 0 and y > front + 60: x0 = 540 + (np.interp((y - 960) / z + 319, np.arange(len(pa)), pa) - 660) * z; s = 1 if i % 2 else -1; pt = [(x0, y)]; [pt.append((pt[-1][0] + s * r2.uniform(30, 66) * q, pt[-1][1] - r2.uniform(-22, 40))) for _ in range(4)]; c.drawPath(sti(pt), P(5 * q + 1))
        hul = smin(hul, sdf(tegn(gren)))
    return dict(D=D, g=g, hul=hul, rk=[Rk(o(11, 1, 3), Y1, 98), Rk(o(11, 4, 6), Y1 + 150, 130)], lys=.7 + .5 * k + .15 * puls(t), ro=.95)
@scene
def spire(p, t):
    k = .35 + .65 * ud(u_(t, 23.3, 23.95)); z = 2.02 * k; g0 = saet(foto('spire.jpg'), 503, 482, 2.02, 540, 1470, kant='spejl'); g = saet(foto('spire.jpg'), 503, 482, z, 540, 1470, kant='spejl'); _, y = gitter(); q = d_(y, 1440, 1480); g = g * (1 - q) + g0 * q; D = bleg(moerke(g, .02, .50, .7), 560, 980); D = np.maximum(D * (.55 + .45 * q), .88 * d_(y, 1600, 1780)); h = saet(cv2.imread(f'{ROD}/mk/spire_h.png', 0), 503, 482, z, 540, 1470, fyld=0); D = D * (1 - .7 * bloed(h, 30))
    X, Y = _hg(); gl = np.maximum(np.abs(X - 540) * .10 + np.abs(Y - 1478) - 16 * k, -1e3) / 2
    return dict(D=D, g=g, hul=smin(hm(h > .5), gl.astype(f32)), rk=[Rk(o(11, 4, 6), Y1, 98), Rk(o(11, 7), Y1 + 292, 330)], lys=.95 + .22 * puls(t))
# ---------------------------------------------------------------- 12 PÅ TIDE, GÅR OP, LÆRER
@scene
def ur(p, t):
    z = 2.35 + .1 * u_(t, 24.8, 26.5); g = saet(foto('ur.jpg'), 686, 386, z, 540, 1170, rot=0, kant='spejl'); x, y = gitter(); r = np.hypot(x - 540, y - 1170); g = np.where(r < 80 * z, .86 - .05 * (r / (80 * z)), g); D = bleg(moerke(g, .10, .84, 1.), 560, 700); ring = np.abs(((t - B0) / SL) % 1 - 0) < .4; D = kamera(D, 1, 5 * (p % 2 * 2 - 1) * ring, 0, 1.2 * (p % 2 * 2 - 1) * ring); m = -720 * ud(u_(t, 24.7, 25.9)) * 1. + 0; tm = -150 + m / 12
    def v(c):
        c.translate(540, 1170); [(c.save(), c.rotate(a), c.drawPath(sti([(-b, 28), (-b * .7, -l), (b * .7, -l), (b, 28)], True), P()), c.restore()) for a, l, b in ((m, 172, 11), (tm + 60, 112, 14))]; c.drawCircle(0, 0, 24, P())
    X, Y = _hg(); return dict(D=D, g=g, hul=sdf(tegn(v)), rk=To(o(12, 1, 2), o(12, 3), 330, til=26.40) + [Rk(o(12, 4, 5), 706, 100, 26.5)], lys=1. + .3 * puls(t))
def _lyn(t, sp=0.):
    """lynlaasen: (moerke, hul, glideren)"""
    x, y = gitter(); k = blod(u_(t, 26.42, 27.15)); yg = 1720 - 1010 * k; aa = np.clip((y - yg - 40) / 900, 0, 2) ** .8 * 190 * (k > 0) + sp * 700; aa = np.where(y > yg + 40, aa, sp * 700); d = np.abs(x - 540); D = .60 + .22 * stoej(W, H, 160, 12, 4) - .16 * np.exp(-((d - aa - 120) / 34) ** 2) + .3 * np.exp(-((d - aa - 74) / 7) ** 2); D = D * d_(y, 560, 700); n = 34; fase = (y + (x > 540) * n / 2) % n; tand = (d - aa < 34) & (d - aa > -13) & (fase < n * .52); baand = (d - aa < 62) & (d > aa - 4) & (y > 600); D = np.where(baand, .82, D); D = np.where(tand & (y > 600), .16 + .5 * (fase / n), D)
    X, Y = _hg(); A = cv2.resize(aa.astype(f32), (HW, HH)); hul = np.where((Y > yg + 60) & (A > 0), (np.abs(X - 540) - A + 10) / 2, 30).astype(f32)
    def sl(c, a=1): c.drawPath(sti([(-46, -62), (46, -62), (60, 20), (26, 74), (-26, 74), (-60, 20)], True), P()); c.drawRoundRect(skia.Rect.MakeXYWH(-24, 10, 48, 190), 20, 20, P())
    q = tegn(lambda c: (c.translate(540, yg), sl(c)), W, H, 1.) * (sp == 0); D = D * (1 - q) + q * (.34 + .3 * np.sin((x - 540) / 16)); kq = np.clip(cv2.GaussianBlur(q, (0, 0), 3) * 4 * (1 - cv2.GaussianBlur(q, (0, 0), 3)) - .2, 0, 1); D = np.maximum(D, kq); hul = np.maximum(hul, (cv2.resize(q, (HW, HH)) - .5) * 40); return D, hul
@scene
def lynlaas(p, t): D, h = _lyn(t); return dict(D=D, hul=h, rk=To(o(12, 6), o(12, 7), 330) + [Rk(o(12, 8, 9), 706, 100)], lys=1. + .2 * puls(t), ro=.9)
@scene
def baby(p, t):
    s = 15.4 + (t - 27.2) * 1.5; z = 1.72; g = film('kl/baby2.mp4', s, 1190, 640, z, 560, 1330, kant='spejl'); D = bleg(moerke(g, .16, .86, 1.2), 520, 700); H_ = [(q, y, r) for i, (q, y, r) in enumerate(((560 - 40, 1700, -6), (400, 1640, 5), (720, 1600, -8), (240, 1560, 4), (900, 1520, -5))) if t > 27.28 + i * .19]
    def fod(c):
        for x, y, r in H_: c.save(); c.translate(x, y); c.rotate(r + 62); c.scale(1.25, 1.25); c.drawOval(skia.Rect.MakeXYWH(-21, -10, 42, 62), P()); c.drawOval(skia.Rect.MakeXYWH(-26, -44, 52, 50), P()); [c.drawCircle(-24 + i * 12, -56 - [2, 8, 8, 4, -2][i], [9, 7, 6.5, 6, 5][i], P()) for i in range(5)]; c.restore()
    return dict(D=D, g=g, hul=sdf(tegn(fod)) if H_ else None, rk=[Rk(o(12, 10, 13), Y1, 98), Rk(o(12, 14), Y1 + 325, 330)], lys=1.05)
# ---------------------------------------------------------------- 13 VÆRSTE / OVERLEVET: en flad linje, og saa slaar den igen
def _ekg(t):
    X, Y = _hg(); x = np.arange(HW) * 2 + 1.; y = np.zeros(HW); fr = [(29.80, 1.), (30.187, 1.), (30.574, 1.), (30.961, .8)]
    for t0, s in fr:
        c = 1120 - (t - t0) * 1500 if t > t0 - .05 else None
        if c is not None: d = (x - c + 160) / 1.; y += s * (330 * np.interp(d, [-46, -22, 6, 30, 52], [0, -.42, 1., -.55, 0]) + 46 * np.exp(-((d + 130) / 34) ** 2) + 60 * np.exp(-((d - 150) / 44) ** 2))
    return x, y
@scene
def vaerste(p, t):
    s = np.interp(t, [28.3, 29.6, 31.2], [8.7, 9.3, 11.6]); z = 1.16; g = film('kl/bokser1.mp4', s, 1130, 560, z, 540, 1300, kant='spejl'); D = bleg(moerke(g, .02, .50, .85), 580, 740); x, y = _ekg(t); X, Y = _hg(); yy = 1216 - y[None]; gr = np.gradient(y, 2.)[None]; b = 7 + 3 * (t > 29.76); hul = ((np.abs(Y - yy) / np.sqrt(1 + gr ** 2) - b) / 2).astype(f32)
    return dict(D=D, g=g, hul=hul, rk=To(o(13, 1, 2), o(13, 3), 330, til=29.78) + [Rk(o(13, 4), 706, 100, 29.98)] + [Rk(o(13, 5), Y1 + 250, 330, max=930)], lys=(.62 if t < 29.76 else 1.05 + .35 * puls(t)), amb=.82 if t < 29.76 else 1.)
# ---------------------------------------------------------------- 14 ALT I MINE ORD / TAK' DIG
def _ting(c, i, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if i == 0: c.drawPath(hjerte(0, 0, 60), P())
    elif i == 1: c.drawCircle(0, 0, 52, P())
    elif i == 2: c.drawPath(sti([(0, -8), (-30, -52), (-66, -44), (-58, -4), (-26, 6), (-44, 40), (-18, 48), (0, 10), (18, 48), (44, 40), (26, 6), (58, -4), (66, -44), (30, -52)], True), P())
    elif i == 3: c.drawPath(sti([(-40, -58), (40, -58), (6, 0), (40, 58), (-40, 58), (-6, 0)], True), P())
    elif i == 4: c.drawPath(sti([(-70, 40), (-30, 0), (-8, 22), (42, -34), (18, -40), (70, -62), (66, -4), (54, -22), (-6, 50), (-30, 26), (-62, 56)], True), P())
    c.restore()
@scene
def alt(p, t):
    s = 23.45 + (t - 31.0) * .98; hx = np.interp(s, [23.4, 24.3, 25.2], [850, 1245, 1575]); hy = np.interp(s, [23.4, 24.3, 25.2], [315, 230, 300]); g = film('mv/mv1.m4v', s, hx, hy, 1.60, 540, 1120, kant='spejl'); D = bleg(moerke(g, .04, .66, 1.05), 700, 800); r = np.random.default_rng(2); Q = []
    for i in range(16):
        t0 = 32.06 + i * .045; v = (t - t0)
        if v > 0: Q.append((i % 5, r.uniform(90, 990), 740 + 2400 * v * v + 700 * v, r.uniform(.7, 1.25), r.uniform(-60, 60) + v * 200))
        else: r.uniform(0, 1, 3)
    return dict(D=D, g=g, hul=sdf(tegn(lambda c: [_ting(c, *q) for q in Q])) if Q else None, rk=To(o(14, 1, 3), o(14, 4), 330) + [Rk(o(14, 5, 6), 706, 100)], lys=1.)
VERS = ["Da jeg hørt' du var stolt af mig", "Det' hva' der har ændret mig mest", "Se hva' vi har vendt det her til", "Vi' kommet op fra losses", "Mere end hva' vi tjent' har vi delt", "Og mere end hva' vi kendt' har vi set", "Solskin i den her morgenstund", "Og jeg' med dem der elsker mig mest", "Solen kommer op, alhamdulillah", "Ting vi var ment til at overleve", "Det' på tide at det går op for os", "på tide at vi lærer", "Alt det værste er overlevet", "Men jeg lægger alt i min' ord", "Med panden mod jorden", "ogs' når stormen den har lagt sig"]
@functools.lru_cache(1)
def _haand():
    f = skia.Font(_tf('reenie'), 92); return tegn(lambda c: [c.drawString(s, 60 + 14 * math.sin(i * 2.1), 700 + i * 76, f, P()) for i, s in enumerate(VERS)], W, H, 1.)
@scene
def ordd(p, t):
    x, y = gitter(); D = .85 * _haand() + .22 * (np.abs((y - 712) % 76) < 1.6) * (y > 640) + .05; M, xs = bogst('ORD', 60, 1020, 1690, 640 * min(1, .6 + .4 * u_(t, 32.75, 32.95))); r = np.random.default_rng(8); Q = []
    for i in range(24):
        t0 = 32.7 + i * .062; v = t - t0; a, b, c, d = r.uniform(0, 1), r.uniform(0, 1), r.uniform(.6, 1.05), r.uniform(-60, 60); y0 = 480 + 700 * v + 2400 * v * v
        if 0 < v and y0 < 1150: Q.append((i % 5, 120 + 840 * a, y0, c, d + v * 200))
    hul = sdf(cv2.resize(M, (HW, HH), interpolation=cv2.INTER_AREA)); fuld = .55 + .45 * u_(t, 32.8, 34.0)
    if Q: hul = smin(hul, sdf(tegn(lambda c: [_ting(c, *q) for q in Q])))
    return dict(D=D, hul=hul, rk=[Rk(o(14, 7), Y1, 98, 33.0)] * 0 + [Rk(o(14, 8, 11), Y1, 98), Rk(o(14, 12, 13), Y1 + 150, 130)], lys=fuld + .15 * puls(t), kerne=1., spred=.50)
@scene
def tak(p, t):
    g = saet(foto('dreng.jpg'), 937, 760, .95, 540, 1230, kant='spejl'); D = moerke(g, .03, .56, .75); q = d_(gitter()[1], 1480, 1690); D = D * (1 - q) + .9 * q; k = ud(u_(t, 34.3, 34.6)); X, Y = _hg(); lys_ = np.hypot((X - 540) / 1.25, Y - 1260) - 92 * k - 8 * puls(t); return dict(D=D, g=g, hul=(lys_ / 2).astype(f32), rk=[Rk(o(14, 12, 13), Y1, 98), Rk(o(14, 14), Y1 + 330, 330, slags='h'), Rk(o(14, 15), Y1 + 490, 150, slags='h')], lys=1.05, spred=.62)
# ---------------------------------------------------------------- 15 PANDEN MOD JORDEN / STORMEN
@scene
def jorden(p, t):
    z = .70 + .035 * u_(t, 34.9, 36.5); g = saet(foto('bed.jpg'), 1090, 1940, z, 640, 1330, kant='spejl'); g = lys2(g * 1.5, .75); D = moerke(g, .02, .66, .85); k = ud(u_(t, 35.86, 36.15)); X, Y = _hg(); hb = 90 + 900 * k; tyk = 9 + 5 * k; hul = np.maximum(np.abs(X - 650) - hb, np.abs(Y - 1362 - 0 * X) - tyk * np.clip(1.2 - np.abs(X - 650) / (hb + 60), .15, 1)) / 2; a = np.maximum(np.hypot((X - 650) / 2.6, Y - 1356) - 26, Y - 1366) / 2
    return dict(D=D, g=g, hul=smin(hul, a).astype(f32), rk=[Rk(o(15, 1, 3), Y1, 98), Rk(o(15, 4), Y1 + 310, 330, slags='h')], lys=.8 + .35 * k + .1 * puls(t), spred=.7)
@scene
def storm(p, t):
    k = blod(u_(t, 37.10, 37.72)); s = 8.2 + (t - 36.2) * 1.3; z = 3.0; g = film('kl/storm1.mp4', s, 640, 372, z, 540, 1060, kant='spejl'); x, y = gitter(); ro = cv2.resize(cv2.GaussianBlur(g, (0, 0), 60), (W, H)); g2 = .60 - .10 * d_(y, 1060, 1900) + .05 * np.sin(y / (6 + .03 * np.clip(y - 1060, 0, None)) + 2 * np.sin(x / 200)) * (y > 1080); g = g * (1 - k) + g2 * k; D = bleg(moerke(g, .18, .62, 1.), 480, 760); regn = np.clip(np.sin((x * .92 + y * .39) / 7.5 + 6 * stoej(W, H, 60, 3 + p % 5, 2)) * 1.6 - .9, 0, 1) * stoej(W, H, 90, 13 + p % 4, 2); D = np.maximum(D, regn * .9 * (1 - k) * (y > 300))
    r = np.random.default_rng(3); X, Y = _hg(); xx = np.arange(HW) * 2.; am = 1 - k; b = sum(a * np.sin(xx / l + f + t * w) for a, l, f, w in ((60, 90, 0, 9), (34, 41, 2, 13), (18, 17, 4, 21), (10, 9, 1, 27))) * am; b = b - 30 * np.abs(np.sin(xx / 70 + t * 5)) * am; hul = (np.abs(Y - 1060 - b[None]) - (6 + 5 * k)) / 2; ha = u_(t, 37.98, 38.12)
    return dict(D=D, g=g, hul=hul.astype(f32), rk=To(o(15, 5, 6), o(15, 7), 330, til=37.05, til1=37.05) + [Rk(o(15, 8, 9), Y1, 98, 37.97), Rk(o(15, 10, 11), Y1 + 300, 330, 38.12)] + [Rk(o(16, 1), Y1, 98)], lys=.8 + .35 * k + .1 * puls(t), amb=.86 + .14 * k)
# ---------------------------------------------------------------- 16 JALOUSIEN
@scene
def slidser(p, t):
    k = ud(u_(t, 38.05, 38.5)); X, Y = _hg(); hul = None; ys = [1060 + (i - 3) * 128 * k for i in range(9)]; tyk = 9 + 8 * k + 5 * puls(t)
    for y in ys: h = np.maximum(np.abs(Y - y) - tyk, np.abs(X - 540) - mix(700, 452, k)) / 2; hul = h if hul is None else smin(hul, h)
    x, y = gitter(); q = ((y - 1060 + 64) % 128) / 128; ind_ = (np.abs(x - 540) < 480) & (y > 640) & (y < 1800); D = np.where(ind_, .34 + .5 * np.abs(q - .5) * 2 * (q < .5) + .12, .16 + .1 * stoej(W, H, 200, 2, 3)); D = np.where((np.abs(np.abs(x - 540) - 480) < 7) & (y > 634) & (y < 1806), .95, D); D = np.where((np.abs(y - 640) < 9) & (np.abs(x - 540) < 486), .95, D); D = np.where((np.abs(np.abs(x - 540) - 300) < 3.5) & ind_, .9, D); D = D * mix(.4, 1, k)
    return dict(D=D, hul=hul.astype(f32), rk=[Rk(o(16, 1, 4), Y1, 98), Rk(o(16, 5), Y1 + 310, 330)] + [Rk(o(16, 6), 670, 100)], lys=.95 + .2 * puls(t))
@scene
def jalousien(p, t):
    z = 1.26 + .05 * u_(t, 39.3, 41); g = saet(foto('persienne.jpg'), 905, 510, z, 560, 1080, kant='spejl'); D = moerke(lys2(g, .8), .05, .66, .9); x, y = gitter(); D = bleg(D, 520, 720) * .96; lm = cv2.GaussianBlur(g, (0, 0), 2) > .80; lm &= (x > 560) & (np.abs(y - 1080) < 130); aab = blod(u_(t, 39.3, 39.6)); X, Y = _hg(); hul = np.maximum(hm(lm), (np.abs(Y - 1082) - 110 * (.12 + .88 * aab) - 6 * puls(t)) / 2); return dict(D=D, g=g, hul=hul.astype(f32), rk=To([o(16, 6)[0]], o(16, 7), 330, max=930) + [Rk(o(16, 8, 10), Y1 + 380, 100)], lys=1. + .2 * puls(t))
# ---------------------------------------------------------------- 17 VELSIGNELSER
@scene
def velsignelser(p, t):
    z = .72 + .05 * u_(t, 40.8, 44.4); g = saet(foto('haender1.jpg'), 907, 1601, z, 540, 1180, kant='spejl'); D = moerke(lys2(g, .7), .06, .62, .85); x, y = gitter(); D = np.clip(D, 0, .93); st = u_(t, 41.66, 42.0); pl = u_(t, 42.56, 42.8); vand = cv2.GaussianBlur(g, (0, 0), 1.2) > .62; vand &= np.where(np.abs(x - 540) < 70, y < 700 + 2000 * st, (pl > 0) & (np.hypot(x - 540, y - 1180) < 200 + 1300 * pl)); vand &= (np.sin(y / 23. - p * 2.1 + 3 * np.sin(x / 40.)) > -.75); r = np.random.default_rng(6); dr = []
    for i in range(70):
        a, b, c, d = r.uniform(0, 1, 4)
        if i < 26 and st > 0: yy = ((b * 1300 + (t - 41.7) * 1500) % 1300); dr.append((540 + (a - .5) * 46, yy, 5 + 6 * c, 26 + 30 * d))
        elif i >= 26 and pl > 0: v = ((t - 42.6) * .9 + b * .7) % .7; an = -math.pi * (.08 + .84 * a); q = 500 + 700 * c; dr.append((540 + math.cos(an) * q * v, 1160 + math.sin(an) * q * v + 1500 * v * v, 5 + 8 * d, 8 + 10 * d))
    m = np.maximum(cv2.resize(vand.astype(f32), (HW, HH), interpolation=cv2.INTER_AREA), tegn(lambda c: [c.drawOval(skia.Rect.MakeXYWH(x - a, y - b, 2 * a, 2 * b), P()) for x, y, a, b in dr])); hul = sdf(m)
    return dict(D=D, g=g, hul=hul, ryst_=.6, rk=[Rk(o(17, 1, 5), Y1, 98, 42.62), Rk(o(17, 6, 9), Y1 + 160, 140, 42.64), Rk(o(17, 10), Y1 + 120, 330, max=930), Rk(o(17, 11, 13), Y1 + 260, 110)], lys=1.05 + .25 * puls(t))
# ---------------------------------------------------------------- 18 CAREFREE
@scene
def carefree(p, t):
    sv = math.sin((t - 44.3) * 2 * math.pi / (SL * 4)); z = .735; g = saet(foto('gynge.jpg'), 935, 1560, z, 540 + 34 * sv, 1160 - 14 * abs(sv), rot=3.4 * sv, kant='spejl'); D = bleg(moerke(g, .06, .66, 1.), 330, 620); m = cv2.GaussianBlur(g, (0, 0), 3) < .30; hul = np.maximum(rund(540, 1180, 300 + 14 * puls(t)), -hm(m)); return dict(D=D, g=g, hul=hul, rk=To(o(18, 1, 3), o(18, 4), 330, max=930), lys=1.05 + .15 * puls(t))
# ---------------------------------------------------------------- 19 KHEIR I
@scene
def kheir(p, t):
    s = 8.3 + (t - 45.8) * .6; z = 1.72 * (1 + .05 * u_(t, 45.8, 47.6)); g = film('kl/folk1.mp4', s, 520, 1300, z, 540, 800, kant='spejl'); D = bleg(moerke(klar(g, 1.6), .08, .80, 1.0), 720, 830); Q = [(540 + (x - 520) * z, 800 + (y - 1300) * z, r * z * (1 + .14 * puls(t))) for x, y, r in ((214, 1368, 38), (410, 1352, 28), (592, 1392, 40), (826, 1398, 42))]
    return dict(D=D, g=g, hul=sdf(tegn(lambda c: [c.drawPath(hjerte(*q), P()) for q in Q])), lys=0, rk=To(o(19, 1, 4), o(19, 5), 330) + [Rk(o(19, 6), 706, 110)])
# ---------------------------------------------------------------- 20 BLODSUGERE
@scene
def blodsugere(p, t):
    z = 1.04 + .08 * u_(t, 47.4, 50.4); g = saet(foto('myg1.jpg'), 1069, 499, z, 560, 1130, kant='spejl'); D = moerke(lys2(g, .85), .04, .66, .95); D = bleg(D, 420, 860); k = ud(u_(t, 47.5, 48.7)); X, Y = _hg(); hul = (np.hypot((X - 560), (Y - 1130) * 1.12) - (18 + 74 * k + 6 * puls(t))) / 2
    return dict(D=D, g=g, hul=hul.astype(f32), rk=[Rk(o(19, 6), 706, 110, 47.62)] * 0 + [Rk(o(20, 1), Y1 + 90, 330, 48.70, max=930), Rk(o(20, 2), Y1 + 240, 150, 48.70)] + To(o(20, 3, 4), o(20, 5), 330, til=49.42, til1=49.27) + [Rk(o(20, 6, 9), Y1, 98), Rk(o(20, 10), Y1 + 260, 250), Rk(o(20, 11, 12), Y1 + 420, 150)], lys=(.8 + .35 * k + .2 * puls(t)) * (1 - .7 * u_(t, 49.1, 50.2)))
# ---------------------------------------------------------------- 21 GUD / SMIL / TRØST
@scene
def smil(p, t):
    x, y = gitter(); D = .86 + .12 * stoej(W, H, 240, 6, 3); r = np.random.default_rng(12); n = 90; Q = [(r.uniform(30, 1050), r.uniform(60, 1850), r.uniform(1.6, 5.5), r.uniform(0, 6)) for _ in range(n)]; kt = u_(t, 50.3, 51.3); g1 = u_(t, 51.30, 51.6); k = blod(u_(t, 52.06, 52.34)); m = tegn(lambda c: [c.drawCircle(a, b, q * (.8 + .4 * math.sin(f + p * 1.7)) * (1 + .6 * g1), P()) for i, (a, b, q, f) in enumerate(Q) if i / n < .25 + kt and not (150 < b < 720 and 60 < a < 1020)]); hul = sdf(m); X, Y = _hg()
    ro = mix(-52, 0, k); R = 268; rot = math.radians(ro); mx, my = 540, 1130; cx, cy = mx + 118 * math.sin(rot) * 1., my - 118 * math.cos(rot) * 1.; ny = np.maximum(np.hypot(X - mx, Y - my) - R, (R * .985) - np.hypot(X - cx, Y - cy)) / 2; hul = smin(hul, ny)          # maanen laegger sig ned og bliver et smil
    if k > 0: hul = smin(hul, smin(rund(540 - 118, 985, 30 * k), rund(540 + 118, 985, 30 * k)))
    return dict(D=D, hul=hul.astype(f32), rk=[Rk(o(21, 1, 3), Y1, 98, 52.1, 'h'), Rk(o(21, 4), Y1 + 328, 330, 51.95, 'h'), Rk(o(21, 5, 7), Y1 + 440 + 30, 100, 52.12, 'h')] + [Rk(o(21, 8), Y1 + 250, 330, slags='h'), Rk(o(21, 9, 10), Y1 + 380, 110, slags='h')], lys=.78 + .35 * g1 + .12 * puls(t), spred=.62)
@scene
def troest(p, t):
    i = int(np.clip((t - 52.6) / 1.0 * 19, 0, 19)); s = 1.2 + .1 * i; g = film('kl/kram2.mp4', s, 500, 700, 1.05, 540, 1130, kant='spejl'); D = bleg(moerke(klar(g, 1.8), .14, .92, 1.15), 560, 720); m = saet(cv2.imread(f'{ROD}/mk/kram_{i:02d}.png', 0), 250, 350, 2.1, 540, 1130); D = np.where(m > .5, D, D * .35); k = ud(u_(t, 52.5, 53.2)); hul = np.maximum(sdf(tegn(lambda c: c.drawPath(hjerte(560, 1020, 330 + 70 * k + 14 * puls(t)), P()))), -hm(m > .5)); return dict(D=D, g=g, hul=hul, rk=To(o(21, 9, 10), o(21, 11), 330), lys=.95 + .15 * puls(t))
# ---------------------------------------------------------------- 22 ENERGIEN IMOD ØST, og de tre andre retninger
CX, CY, CR = 540, 1024, 308
@functools.lru_cache(1)
def _kompas():
    x, y = gitter(); r = np.hypot(x - CX, y - CY); a = np.arctan2(y - CY, x - CX); D = .08 + .12 * stoej(W, H, 260, 21, 3) + .5 * np.exp(-((np.hypot(x - CX - 26, y - CY - 40) - CR - 60) / 34) ** 2) * (r > CR + 60); D = np.where((r < CR + 62) & (r > CR), .34 + .42 * np.sin((r - CR) / 62 * math.pi * 2.2 + 1) * 1. + .28 * np.cos(a + 2.3), D); D = np.where(r <= CR, .10 + .12 * (r / CR) ** 3 + .10 * d_(x + y, 1400, 1800), D); D = np.where((np.abs(r - CR) < 4) | (np.abs(r - CR - 62) < 4), .95, D); g = np.degrees(a) % 360; st = np.minimum(g % 10, 10 - g % 10) * math.pi / 180 * r; st5 = np.minimum(g % 30, 30 - g % 30) * math.pi / 180 * r; D = np.where((r > CR - 30) & (r < CR - 10) & (st < 2), .85, D); D = np.where((r > CR - 46) & (r < CR - 10) & (st5 < 4), .95, D)
    def rose(c):
        for i in range(8):
            l, b = (196, 32) if i % 2 == 0 else (118, 22)
            c.save(); c.translate(CX, CY); c.rotate(i * 45); c.drawPath(sti([(0, 0), (-b, -b * 1.1), (0, -l)], True), P()); c.drawPath(sti([(0, 0), (b, -b * 1.1), (0, -l)], True), P(3)); c.restore()
    return np.maximum(D, tegn(rose, W, H, 1.) * .8)
@scene
def oest(p, t):
    D = _kompas().copy(); v = 90 * ud(u_(t, 54.86, 55.30)) + (1 - u_(t, 54.9, 55.34)) * 26 * math.sin((t - 53.4) * 9); k3 = u_(t, 55.24, 55.4)
    def nl(c): c.translate(CX, CY); c.rotate(v); c.drawPath(sti([(-24, 0), (0, -240 - 18 * k3), (24, 0)], True), P()); c.drawCircle(0, 0, 21, P())
    m = tegn(nl)
    def fl(c):
        for i in range(9):
            q = (t - 53.9) * 620 - 90 - i * 96 + 40 * math.sin(i * 7); j = abs((i % 9) - 0); yy = 1610 + (i % 2 * 2 - 1) * (i + 1) // 2 * 34 + 14 * math.sin(p * .6 + i); vi = [26, 8, -16, 4][(p + i) % 4]; c.save(); c.translate(q, yy); c.scale(.86, .86); s = skia.Path(); s.moveTo(-52, -vi); s.quadTo(-24, -vi - 12, 0, 6); s.quadTo(24, -vi - 12, 52, -vi); s.quadTo(24, -vi + 6, 5, 17); s.lineTo(-5, 17); s.quadTo(-24, -vi + 6, -52, -vi); c.drawPath(s, P()); c.restore()
    m = np.maximum(m, tegn(fl)); hul = sdf(m); et = [Rk([("LIKE", 53.75)], CY - CR + 122, 92, x=CX), Rk([("FØLG", 54.17)], CY + 36, 92, x=CX - 196), Rk([("SKRIV", 54.92)], CY + CR - 50, 92, x=CX)]
    return dict(D=D, hul=hul, rk=[Rk(o(22, 1, 2), Y1, 98), Rk(o(22, 3), Y1 + 160, 140), Rk(o(22, 4), CY + 58, 170, slags='b', x=CX + 200)] + et, lys=1. + .2 * puls(t))
# ================================================================ siderne
@functools.lru_cache(10)
def lav(n, p, tn=0):
    """en faerdig side i lineaert lys. tn = 1: siden er fra starten af naeste omgang"""
    t = ptid(p) - (T if tn else 0); KM[0] = None; q = dict(S[n](p, t)); v = q.pop('vendt', 0); L = saml(Side(p, q.pop('D'), q.pop('g', None), t=t, km=KM[0], **q)).astype(f32); return L[::-1, ::-1].copy() if v else L
@functools.lru_cache(1)
def tom(): return Side(3, np.full((H, W), .03, f32), None)[0] * .50
def under(f): return tom()
# ---------------------------------------------------------------- overgange
def o_vend(a, b, k, f, vinkel=0, R=120): return blad(a, b, blod(k), vinkel, R)
def o_skift(a, b, k, f): return a if k < .5 else b
def o_drej(a, b, k, f):
    """siden vendes om sin lodrette midte: bagsiden er spejlet"""
    th = blod(k) * math.pi; c = math.cos(th); I = a if c > 0 else b; s = abs(c); d = math.sin(th) * .20 * (1 if c > 0 else -1); w = max(6., s * W / 2 * 1.0); U = under(f) * 1.
    P0 = f32([[0, 0], [W, 0], [W, H], [0, H]]); P1 = f32([[540 - w, -d * H * .5], [540 + w, d * H * .5], [540 + w, H - d * H * .5], [540 - w, H + d * H * .5]]); M = cv2.getPerspectiveTransform(P0, P1); O = cv2.warpPerspective(I, M, (W, H), flags=cv2.INTER_AREA); m = cv2.warpPerspective(np.ones((H, W), f32), M, (W, H)); sk = cv2.GaussianBlur(m, (0, 0), 40)[..., None]; return U * (1 - .75 * sk) * (1 - m[..., None]) + O * m[..., None] * (.62 + .38 * s)
def o_rot(a, b, k, f):
    r = 180 * (1 - blod(k)); U = under(f); z = 1 - .10 * math.sin(blod(k) * math.pi); O = kamera(b, z, 0, 0, r); m = cv2.warpAffine(np.ones((H, W), f32), cv2.getRotationMatrix2D((540, 960), r, z), (W, H)); sk = cv2.GaussianBlur(m, (0, 0), 40)[..., None]; return U * (1 - .7 * sk) * (1 - m[..., None]) + O * m[..., None]
def _stykke(a, M, m): return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR), cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR)
def _mellem():
    a = 536 - (bredde('HAR', 98) + bredde('VI', 98) + 98 * .23) / 2 + bredde('HAR', 98) + 98 * .115 - 540; b = 536 - bredde('DELT', 330) / 2 + bredde('DE', 330) - 540; return np.interp(np.arange(H), [0, 250, 285, 580, 760], [a, a, b, b, 0]).astype(f32)
def o_riv(a, b, k, f, akse=0, kurve=None, seed=1):
    """siden rives i to: hvide fibre langs flaengen. akse 0 = lodret flaenge, 1 = vandret"""
    x, y = gitter(); r = np.random.default_rng(seed); n = H if akse == 0 else W; s = np.cumsum(r.normal(0, 1, n)); s -= np.linspace(s[0], s[-1], n); s = cv2.GaussianBlur(s.astype(f32)[:, None], (0, 0), 2)[:, 0]; c = (540 if akse == 0 else 1216) + s * 2.0 + 10 * np.sin(np.arange(n) / 70); e = 15 + 9 * cv2.GaussianBlur(r.normal(0, 1, (n, 1)).astype(f32), (0, 0), 6)[:, 0] * 3; e = np.clip(e, 5, 40)
    c = c + kurve() if kurve else c; q, cc, ee = (x, c[:, None], e[:, None]) if akse == 0 else (y, c[None], e[None]); O = b.copy(); kk = ind(k) * .85 + .15 * k; HV = KOLD * 1.25
    for sg in (-1, 1):
        m = (sg * (q - cc) > 0).astype(f32); me = (sg * (q - cc) > -ee).astype(f32); A = a * m[..., None] + HV * (1 - m[..., None]) * _papir_n()[..., None]; d = sg * kk * (W * .78 if akse == 0 else H * .72); rot = -sg * kk * (13 if akse == 0 else 5); piv = (540 + sg * 400, 2100) if akse == 0 else (540 - 900 * 0, 1216 + sg * 500); M = cv2.getRotationMatrix2D(piv, rot, 1); M[0 if akse == 0 else 1, 2] += d; I, mm = _stykke(A, M, me); sk = cv2.GaussianBlur(mm, (0, 0), 24)[..., None]; O = O * (1 - .55 * sk * (1 - mm[..., None])); O = O * (1 - mm[..., None]) + I * mm[..., None]
    return O
@functools.lru_cache(1)
def _papir_n(): return .82 + .26 * _tand()[:H, :W]
def o_fald(a, b, k, f, rot=-16, dx=-120):
    kk = k * k; M = cv2.getRotationMatrix2D((200, 200), rot * kk, 1 - .06 * kk); M[:, 2] += (dx * kk, 2250 * kk); I, m = _stykke(a, M, np.ones((H, W), f32)); sk = cv2.GaussianBlur(m, (0, 0), 40)[..., None]; return b * (1 - .5 * sk) * (1 - m[..., None]) + I * m[..., None]
def o_blaest(a, b, k, f):
    """vinden tager siden"""
    kk = ind(k); x, y = gitter(); s = 1 + .5 * kk; mx = (x - 540 - 1500 * kk) / s + 540 + 90 * k * np.sin(y / 210 + k * 7); my = (y - 960 + 900 * kk) / s + 960 + 120 * k * np.sin(x / 260 + k * 8); an = -.5 * kk; X = 540 + (mx - 540) * math.cos(an) - (my - 960) * math.sin(an); Y = 960 + (mx - 540) * math.sin(an) + (my - 960) * math.cos(an); I = cv2.remap(a, X.astype(f32), Y.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = ((X > 0) & (X < W) & (Y > 0) & (Y < H)).astype(f32); m = cv2.GaussianBlur(m, (0, 0), .8); sh = 1 + .45 * k * np.sin(y / 210 + k * 7 + 1.2); sk = cv2.GaussianBlur(m, (0, 0), 34)[..., None]; return b * (1 - .5 * sk) * (1 - m[..., None]) + I * (m * sh)[..., None]
def o_hul(a, b, k, f, x0=540, y0=1150, r0=46):
    """gennem pupillen: hullet vokser til hele billedet, og derinde er den naeste side"""
    s = math.exp(math.log(30) * ind(k) ** .9); I = kamera(a, s, 0, 0, 0, x0, y0); x, y = gitter(); r = np.hypot(x - x0, y - y0); R = r0 * s; m = np.clip((R - r) / (3 + .06 * R), 0, 1)[..., None]; l = (1 - k) ** 1.2; return I * (1 - m) + (b * (1 - l) + KERNE * 2.6 * l) * m
def o_skub(a, b, k, f, op=1):
    e = blod(k); d = int(e * H); O = np.empty_like(a); sk = np.linspace(.35, 1, 90)[:, None, None]
    if op: O[:H - d] = a[d:]; O[H - d:] = b[:d]; n = min(90, d); O[H - d:H - d + n] *= sk[-n:] if n < 90 else sk
    else: O[d:] = a[:H - d]; O[:d] = b[H - d:]; n = min(90, d); O[d - n:d] *= sk[::-1][:n] if n < 90 else sk[::-1]
    return O
def o_bunke(a, b, k, f, sider=(), n_=.30, vink=(8, -6, 14, 0, 10, -10)):
    """hele bunken slippes: side efter side suser forbi"""
    L = b; alle = [a] + [lav(*s) for s in sider]; N = len(alle); st = (1 - n_) / max(1, N - 1)
    for i in range(N - 1, -1, -1):
        q = (k - i * st) / n_
        if q < 1: L = blad(alle[i], L, q if q <= 0 else mix(q, blod(q), .5), vink[i % len(vink)], 105) if q > 0 else alle[i]
    return L
def o_lyn(a, b, k, f):
    """lynlaasen gaar helt op, og derinde er den naeste side"""
    x, y = gitter(); D = 540 - np.abs(x - 540); e = ind(k); aa = np.clip((y - 750) / 900, 0, 2) ** .8 * 190 + e * 900 - 190 * (1 - min(1, e * 6)) * 0; d = np.abs(x - 540); sh = e * 900; mx = np.where(x > 540, x - sh, x + sh); I = cv2.remap(a, mx.astype(f32), y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = np.clip((aa - 10 - d) / 6 + .5, 0, 1)[..., None] * (y > 0)[..., None]; m = np.maximum(m, np.clip((sh - d) / 6, 0, 1)[..., None]); l = (1 - k); return I * (1 - m) + (b * (1 - l) + KERNE * 2.2 * l) * m
@functools.lru_cache(1)
def _brik():
    """siden delt i stykker, som man river dem af: (nummer pr. pixel, hvornaar)"""
    r = np.random.default_rng(7); pts = [(130, 1760), (520, 1800), (930, 1740), (180, 1420), (560, 1460), (930, 1390), (150, 1080), (540, 1120), (930, 1060), (120, 800), (420, 800), (700, 790), (980, 780), (110, 60), (540, 40), (960, 70), (60, 330), (1020, 380), (300, 560), (800, 420), (540, 620)]; x, y = gitter(); wx = 46 * (stoej(W, H, 60, 31, 4) - .5) * 2; wy = 46 * (stoej(W, H, 60, 32, 4) - .5) * 2; d = np.stack([np.hypot(x + wx - a, y + wy - b) for a, b in pts]); q = np.sort(d, 0)[:2]; n = d.argmin(0); return n, (q[1] - q[0]) / 2, pts
def o_tag(a, b, k, f):
    n, kant, pts = _brik(); t = f / FPS; O = b.copy(); R = [2, 0, 5, 1, 4, 3, 8, 6, 7, 12, 9, 13, 15, 14, 11, 10, 17, 16, 19, 18, 20]; tid = {j: 48.98 + i * .069 for i, j in enumerate(R)}; tid[18] = 50.36; tid[20] = 50.42; tid[19] = 50.31; hv = np.clip((13 + 7 * (stoej(W, H, 14, 5, 2) - .5) * 2 - kant), 0, 1)
    paa = np.isin(n, [j for j in range(len(pts)) if t < tid[j]]); fri = cv2.erode(paa.astype(np.uint8), np.ones((3, 3))); naboer = [j for j in range(len(pts)) if t >= tid[j]]; d = cv2.distanceTransform(paa.astype(np.uint8), cv2.DIST_L2, 5) if naboer else np.full((H, W), 99., f32); w = np.clip(12 + 12 * (stoej(W, H, 12, 5, 3) - .5) - d, 0, 1)[..., None]; I = a * (1 - w) + KOLD * 1.2 * _papir_n()[..., None] * w; m = paa.astype(f32); sk = cv2.GaussianBlur(m, (0, 0), 26)[..., None]; O = O * (1 - .5 * sk) * (1 - m[..., None]) + I * m[..., None]
    for j in naboer:
        q = (t - tid[j]) / .30
        if q < 1:
            mj = (n == j).astype(f32); hj = np.clip(kant < 13, 0, 1)[..., None] * 1.; A = a * (1 - hj) + KOLD * 1.2 * hj; M = cv2.getRotationMatrix2D(tuple(map(float, pts[j])), 55 * q * (1 if j % 2 else -1), 1 + .5 * q); M[:, 2] += ((700 if pts[j][0] > 540 else -700) * q, -160 * q + 1500 * q * q); J, m2 = _stykke(A, M, mj); O = O * (1 - m2[..., None]) + J * m2[..., None]
    return O
# (scene, start, slut paa overgangen IND i den, overgang, mere)
V = [('stolt', 0, 0, None, {}), ('aendret', 2.46, 2.72, o_vend, dict(vinkel=20)), ('falder', 3.90, 4.10, o_skub, {}), ('stiger', 4.76, 5.02, o_drej, {}), ('losses', 6.00, 6.27, o_vend, dict(vinkel=72)), ('tjent', 7.86, 8.16, o_fald, {}), ('set_', 9.86, 10.30, o_riv, dict(kurve=_mellem)), ('solskin', 12.16, 12.40, o_hul, {}), ('morgenstund', 13.40, 13.50, o_skift, {}), ('elsker', 13.94, 14.17, o_vend, dict(vinkel=-24)), ('glasned', 16.20, 16.54, o_bunke, dict(sider=(('losses', 80), ('aendret', 34)), n_=.5)), ('glasop', 17.18, 17.48, o_rot, {}), ('solop', 18.58, 18.82, o_skub, {}), ('revne', 21.62, 21.90, o_vend, dict(vinkel=200)), ('spire', 23.40, 23.50, o_skift, {}), ('ur', 24.34, 25.36, o_bunke, dict(sider=(('solop', 222), ('elsker', 164), ('solskin', 134), ('set_', 124), ('tjent', 93), ('losses', 82), ('aendret', 33), ('stolt', 14)), n_=.22)), ('lynlaas', 26.34, 26.44, o_skift, {}), ('baby', 27.28, 27.46, o_lyn, {}), ('vaerste', 28.28, 28.54, o_vend, dict(vinkel=0)), ('alt', 30.86, 31.26, o_riv, dict(akse=1, seed=4)), ('ordd', 32.80, 32.90, o_skift, {}), ('tak', 34.32, 34.42, o_skift, {}), ('jorden', 34.98, 35.22, o_vend, dict(vinkel=-90)), ('storm', 36.24, 36.60, o_blaest, {}), ('slidser', 38.06, 38.16, o_skift, {}), ('jalousien', 39.32, 39.42, o_skift, {}), ('velsignelser', 40.70, 40.96, o_vend, dict(vinkel=110)), ('carefree', 44.26, 44.48, o_skub, dict(op=0)), ('kheir', 45.72, 46.00, o_vend, dict(vinkel=12)), ('blodsugere', 47.44, 47.54, o_skift, {}), ('smil', 48.98, 50.72, o_tag, {}), ('troest', 52.66, 52.92, o_vend, dict(vinkel=35)), ('oest', 53.46, 53.74, o_fald, dict(rot=14, dx=160)), ('stolt', 55.55, T, o_vend, dict(vinkel=90))]
def kantflip(L, f):
    """siden, der lige er sluppet, ses som en smal bue i hoejre kant"""
    j = f - next(q for q in range(f, f - 6, -1) if side(q % NF) != side((q - 1) % NF)); x = (42, 18)[j] if j < 2 else 0
    if not x: return L
    q = np.linspace(0, 1, x, dtype=f32); s = (KOLD * .74)[None, None] * (.55 + .55 * np.sin(q * math.pi * .9))[None, :, None]; O = L.copy(); sk = np.linspace(1, .55, 50, dtype=f32)[None, :, None]; O[:, W - x - 50:W - x] *= sk; a = .80 if j == 0 else .9; O[:, W - x:] = O[:, W - x:] * (1 - a) + s * a; return O
def billede(f):
    f = f % NF; t = f / FPS; p = side(f); i = max(j for j, v in enumerate(V) if t >= v[1]); n, a, b, fn, kw = V[i]; naeste = i == len(V) - 1
    if fn and t < b: k = (t - a + .5 / FPS) / (b - a); L = fn(lav(V[i - 1][0], p), lav(n, p, 1 if naeste else 0), k, f, **kw)
    else: L = kantflip(lav(n, p), f)
    r = rnd(p, 3); z = 1.004 + .007 * puls(t, .09); L = kamera(L, z, r.uniform(-1.6, 1.6), r.uniform(-1.6, 1.6), r.uniform(-.09, .09)); I = fremkald(L * (1 + r.uniform(-.012, .012)), t, eks=1.36, vig=.55, korn=.030); vandmaerke(I); maerkat(I, "POV: du har gjort dem stolte", t, 4.0, 1545, .12); return I
def main():
    if sys.argv[1] == 'del':
        a, b = int(sys.argv[2]), int(sys.argv[3]); P_ = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p {sys.argv[4]}'.split(), stdin=subprocess.PIPE)
        for f in range(a, b): P_.stdin.write((np.clip(billede(f), 0, 1) * 255 + .5).astype(np.uint8).tobytes())
        P_.stdin.close(); P_.wait()
    elif sys.argv[1] == 'ark':          # ark ud.jpg kolonner tid tid ...
        o_ = [cv2.resize((np.clip(billede(int(round(float(q) * FPS))), 0, 1)[..., ::-1] * 255).astype(np.uint8), (324, 576), interpolation=cv2.INTER_AREA) for q in sys.argv[4:]]; k = int(sys.argv[3]); [cv2.putText(I, q, (6, 566), 0, .6, (0, 0, 255), 2) for I, q in zip(o_, sys.argv[4:])]; o_ += [o_[0] * 0] * (-len(o_) % k); cv2.imwrite(sys.argv[2], np.vstack([np.hstack(o_[i:i + k]) for i in range(0, len(o_), k)]), [1, 88])
    else: gem(billede(int(round(float(sys.argv[2]) * FPS))), sys.argv[1])
if __name__ == '__main__': main()

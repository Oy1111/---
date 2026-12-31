"""UDEN CHAUFFØR, motoren: AI-plader af en bil om natten (grønne ruder, spejle og skærme skåret ud), video bagved, lys, der spiller på slagene, duftetræer og ren tekst på det mørke loft.
ROD = arbejdsmappen med pl2/ (plader 1536x2688), vf/<navn>/%04d.jpg (AI-klip), mv/<navn>_%03d.jpg (klip fra musikvideoen)"""
import os, sys, json, math, functools, numpy as np, cv2, skia
K = os.environ.get('K', '/home/user/---/.claude/skills/lyrik-videos-dk'); [sys.path.insert(0, K + '/' + q) for q in ('template/ting', 'template/lys/de16')]
import f16 as F16; from f16 import *; import maerker, seddel
cv2.setNumThreads(1); ROD = os.environ.get('ROD', os.path.dirname(os.path.abspath(__file__))) + '/'
lru = functools.lru_cache; YY, XX = np.mgrid[0:H, 0:W].astype(f32); LUM = np.array([.3, .59, .11], f32); CREME = (244, 240, 230); CAP = F16.CAP
BEAT = lambda t: ((t + 17.515 - .06) / .54545); puls = lambda t, k=5.: math.exp(-k * (BEAT(t) % 1)); bl = lambda a, b, k: a + (b - a) * k
# ---------- plader
@lru(None)
def plade(n):
    """RGBA uint8, ganget med alfa. Det grønne er skåret væk, og det grønne skær er taget af resten"""
    if os.path.exists(ROD + f'npl/{n}.png'): I = cv2.imread(ROD + f'npl/{n}.png', -1); return cv2.cvtColor(I, cv2.COLOR_BGRA2RGBA if I.shape[2] == 4 else cv2.COLOR_BGR2RGB)          # allerede skåret fri (amg.py)
    f = ROD + f'pl2/{n}.png'; I = cv2.imread(f)
    if I is None: I = np.full((2688, 1536, 3), 26, np.uint8); cv2.putText(I, n, (300, 1300), 0, 5, (90, 90, 90), 9)
    I = I[..., ::-1].astype(f32) / 255; m = np.maximum(I[..., 0], I[..., 2]); g = I[..., 1] - m; h = (g > .15).astype(np.uint8); k, L, st, _ = cv2.connectedComponentsWithStats(cv2.erode(h, np.ones((5, 5), np.uint8))); a = np.ones(g.shape, f32)
    for i in range(1, k):
        if st[i, 4] > .008 * g.size: o = cv2.dilate((L == i).astype(np.uint8), np.ones((19, 19), np.uint8)); a = np.where(o > 0, np.minimum(a, 1 - ss(.05, .15, g)), a)
    a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 1.1); I[..., 1] = np.minimum(I[..., 1], m * 1.0); return ud8(np.dstack([I * a[..., None], a]))
@lru(None)
def rude(n):
    """det grønne felts hjørner i pladens egne mål (768 x 1344): (venstre-top, højre-top, højre-bund, venstre-bund) og kassen"""
    a = plade(n)[..., 3] < 128; y, x = np.nonzero(a)
    if not len(x): return np.float32([[200, 500], [560, 500], [560, 760], [200, 760]]), (200, 500, 560, 760)
    x, y = x / 2., y / 2.; p, q = x + y, x - y; return np.float32([[x[i], y[i]] for i in (p.argmin(), q.argmax(), p.argmax(), q.argmin())]), (x.min(), y.min(), x.max(), y.max())
def matr(n, s=1., fx=.5, fy=.5, rot=0., tx=540., ty=960., frit=False):
    """kameraet: pladens punkt (fx, fy) ligger i (tx, ty), og s = 1 er pladen i fuld højde. Går aldrig ud over kanten"""
    h, w = plade(n).shape[:2]; k = s * H / h; x, y = fx * w, fy * h
    if not frit: x = np.clip(x, tx / k + 2, max(w - (W - tx) / k - 2, tx / k + 2)) if w * k > W else w / 2; y = np.clip(y, ty / k + 2, max(h - (H - ty) / k - 2, ty / k + 2)) if h * k > H + 4 else h / 2
    M = cv2.getRotationMatrix2D((float(x), float(y)), rot, k); M[0, 2] += tx - x; M[1, 2] += ty - y; return M
def pt(M, x, y): x, y = x * 2, y * 2; return M[0, 0] * x + M[0, 1] * y + M[0, 2], M[1, 0] * x + M[1, 1] * y + M[1, 2]
def vis(n, M):
    q = cv2.warpAffine(plade(n), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101).astype(f32) / 255; return q[..., :3], q[..., 3:]
def paa(M):
    m = skia.Matrix(); m.setAll(M[0, 0] * 2, M[0, 1] * 2, M[0, 2], M[1, 0] * 2, M[1, 1] * 2, M[1, 2], 0, 0, 1); return m
def lag(I, M, g, a=1., add=False):
    """tegn i pladens egne mål (768 x 1344) oven på billedet"""
    q = flade(lambda c: (M is not None and c.concat(paa(M)), g(c))); return I + q[..., :3] * a if add else oven(I, q, a)
# ---------- video og billeder bag ruden
@lru(24)
def _jpg(f): I = cv2.imread(f); return None if I is None else I[..., ::-1].copy()
@lru(None)
def antal(n): import glob; return len(glob.glob(ROD + (f'vf/{n}/*.jpg' if os.path.isdir(ROD + 'vf/' + n) else f'mv/{n}_*.jpg')))
def klip(n, t, frem=1.):
    """billede t sekunder inde i klippet. Er det brugt op, løber det baglæns tilbage (frem og tilbage uden hop)"""
    N = antal(n)
    if not N:
        I = _jpg(ROD + f'pl2/o_{n}.png'); I = np.full((1920, 1080, 3), 60, np.uint8) if I is None else I; z = 1 + .10 * t; h, w = I.shape[:2]; return cv2.warpAffine(I, np.float32([[z, 0, w / 2 * (1 - z)], [0, z, h * .55 * (1 - z)]]), (w, h))
    i = int(t * 30 * frem) % max(2 * N - 2, 1); i = i if i < N else 2 * N - 2 - i; return _jpg(ROD + (f'vf/{n}/{i + 1:04d}.jpg' if os.path.isdir(ROD + 'vf/' + n) else f'mv/{n}_{i + 1:03d}.jpg'))
def laeg(I, x, y, b, fx=.5, fy=.5, rot=0., g=1.):
    """billedet lagt ind, så dets punkt (fx, fy) er i (x, y), og bredden er b. g løfter mørke klip"""
    h, w = I.shape[:2]; k = b / w; M = cv2.getRotationMatrix2D((fx * w, fy * h), rot, k); M[0, 2] += x - fx * w; M[1, 2] += y - fy * h
    if k < .6: s = 1 / k / 1.4; I = cv2.resize(I, None, fx=1 / s, fy=1 / s, interpolation=cv2.INTER_AREA); M[:, :2] *= s
    O = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32) / 255; return np.power(O, 1 / g) if g != 1 else O
def bagved(q, B): return q[0] + B * (1 - q[1])
def skaerm(I, n, M, w, h, g, hj=None, lys=1., glas=.0):
    """tegn et skærmbillede på w x h, og læg det i den grønne skærm med rigtigt perspektiv og et skær rundt om"""
    q = flade(g, w, h, (6, 6, 9)); hj = rude(n)[0] if hj is None else np.float32(hj); D = np.float32([pt(M, *p) for p in hj]); T = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), D); u = cv2.warpPerspective((q[..., :3] * 255).astype(np.uint8), T, (W, H), flags=cv2.INTER_AREA).astype(f32) / 255
    a = cv2.warpPerspective(np.full((int(h), int(w)), 255, np.uint8), T, (W, H)).astype(f32)[..., None] / 255; return u * lys, a
# ---------- lyset: magenta fra venstre, guld fra højre. Det skifter farve med verset, slår på slagene, og gadelygter glider hen over loftet
MAG, GULD, BLAA, ROED, TEAL, HVID, VIOL = [np.array(q, f32) for q in ((1.25, .22, .85), (1.35, .82, .26), (.22, .50, 1.6), (1.5, .16, .14), (.20, 1.0, 1.0), (1., 1., 1.), (.72, .30, 1.35))]
@lru(None)
def _sider(): v = ss(.72, .0, XX / W) if False else 1 - ss(.05, .75, XX / W); h = ss(.25, .95, XX / W); return v[..., None].astype(f32), h[..., None].astype(f32)
def lys(I, t, v=MAG, h=GULD, k=.55, styrke=1., slag=.30, lampe=1., fase=0.):
    l = (I @ LUM)[..., None]; sv, sh = _sider(); I = I * (1 - k) + l * (sv * v + sh * h + .12) * 1.45 * k; p = puls(t); I = I * (styrke * (1 + slag * p))
    if lampe:          # en gadelygte pr. to slag: et bånd af lys fra forruden og op over loftet
        u = ((BEAT(t) + fase) / 2) % 1; y = bl(860, -420, u ** .85); x = 540 + 330 * (1 if int((BEAT(t) + fase) // 2) % 2 else -1); g = np.exp(-((YY - y) / 190) ** 2 - ((XX - x) / 620) ** 2)[..., None] * lampe * ss(0, .12, u) * (1 - ss(.8, 1, u)); I = I + (l * 3.0 + .030) * g * (h if x > 540 else v)
    return I
# ---------- duftetræet
DUFT = ['MANDAG', 'TIRSDAG', 'ONSDAG', 'TORSDAG', 'FREDAG', 'LØRDAG', 'SØNDAG']; TFARVE = [(30, 128, 66), (206, 38, 128), (222, 152, 28), (30, 92, 190), (200, 34, 38), (112, 58, 176), (24, 140, 142)]
@lru(None)
def traebund():
    """AI-pladens hvide paptræ, skåret fri: (RGBA float, x0, y0) med snorhullet øverst"""
    p = plade('trae').astype(f32) / 255; a = p[..., 3]; y, x = np.nonzero(a > .5); p = p[y.min():y.max() + 1, x.min():x.max() + 1]; return p
@lru(None)
def trae_tex(f, linjer, lille='', b=760):
    """træet i en farve med trykt tekst: papkant, tryk, der er lidt slidt, og lys fra siden. (billedet, midten, toppen)"""
    p = traebund(); a = p[..., 3:]; l = ((p[..., :3] / np.maximum(a, .02)) @ LUM)[..., None]; h, w = l.shape[:2]; x0, x1, y0, y1, rk = skala(); k = b / (x1 - x0); st = 760 * k / b
    g_ = np.clip(l / np.percentile(l[a[..., 0] > .9], 80), 0, 1.15) ** 1.6; F = np.array(f, f32) / 255; yy = np.arange(h)[:, None, None]; papir = np.clip(stoej(3, w // 2, h // 2, 1.2), -2.5, 2.5); papir = cv2.resize(papir, (w, h))[..., None] * .022 + cv2.resize(stoej(8, w // 8 + 1, h // 8 + 1, 6.), (w, h))[..., None] * .045
    inde = cv2.erode((a[..., 0] > .5).astype(np.uint8), np.ones((5, 5), np.uint8), iterations=max(int(5 / k), 1)).astype(f32); inde = cv2.GaussianBlur(inde, (0, 0), 1.2)[..., None]          # en hvid papkant uden om trykket
    I = g_ * (F * (1 + papir * 1.6) * inde + (1 - inde) * np.array([.90, .88, .83], f32)); I = np.where(yy < y0, g_ * .85, I); I = I * (1.10 - .34 * ss(y0, y1, yy))
    I = cv2.resize(ud8(np.dstack([I * a, a])), None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC).astype(f32) / 255; hh, ww = I.shape[:2]; mx = (x0 + x1) / 2 * k; top, H_ = y0 * k, (y1 - y0) * k
    def g(c):
        n = len(linjer); S_ = [(linjer[0], .425, .585, .170), (linjer[1], .615, .90, .255)] if n > 1 else [(linjer[0], .50, .82, .30)]
        for s, u0, u1, mh in S_:
            r = np.interp(y0 + (y1 - y0) * (u0 + .055), rk[0], rk[1]) * k * .86; q = min(r / max(bred(s, 100), 1) * 100, mh * H_ / CAP); txt(c, s, mx, top + H_ * (u0 + u1) / 2 + q * CAP / 2, q, (250, 246, 234))
        if lille[:1] == '@': ikon(c, lille[1:], mx, top + H_ * .375, H_ * .062)
        elif lille: q = min(.030 * H_, np.interp(y0 + (y1 - y0) * .40, rk[0], rk[1]) * k * .74 / max(bred(lille, 100, 'inter-900'), 1) * 100); txt(c, lille, mx, top + H_ * .405, q, (250, 246, 234), 'inter-900', .95)
    q = flade(g, ww, hh); s_ = cv2.resize(stoej(12, ww // 2, hh // 2, .9), (ww, hh))[..., None]; s_ = q[..., 3:] * .97 * np.clip(1.08 - .10 * np.maximum(s_ - 1.5, 0) * 2, .6, 1); A = np.clip(I[..., 3:], 0, 1); I = np.dstack([I[..., :3] * (1 - s_) + np.array([.98, .965, .915], f32) * s_ * A * (1.16 - .20 * ss(top, top + H_, np.arange(hh)[:, None, None])), A]); return til_skia(I * 255, True), mx, top
def ikon(c, s, x, y, r):
    f = (250, 246, 234)
    if s == 'hjerte': hjerte(c, x, y, r * 1.1, P(f))
    elif s == 'plus': c.drawCircle(x, y, r * 1.05, P(f, 1., r * .24)); c.drawLine(x - r * .55, y, x + r * .55, y, P(f, 1., r * .26)); c.drawLine(x, y - r * .55, x, y + r * .55, P(f, 1., r * .26))
    else: q = skia.Path(); q.addRRect(RR(x - r * 1.15, y - r * .95, x + r * 1.15, y + r * .6, r * .4)); q.addPath(sti([(x - r * .5, y + r * .5), (x - r * .55, y + r * 1.15), (x + r * .2, y + r * .5)])); c.drawPath(q, P(f)); [c.drawCircle(x + j * r * .55, y - r * .17, r * .15, P((60, 40, 20))) for j in (-1, 0, 1)]
@lru(None)
def skala():
    """venstre, højre, top og bund af selve pappet uden stammen, og hvor bredt det er i hver højde (snoren øverst er tynd)"""
    a = traebund()[..., 3] > .5; n = a.sum(1); y = np.nonzero(n > .09 * n.max())[0]; y2 = np.nonzero(n > .55 * n.max())[0]; x = np.nonzero(a.sum(0) > 4)[0]; return float(x.min()), float(x.max()), float(y.min()), float(y2.max()), (np.arange(len(n)).astype(f32), cv2.GaussianBlur(n.astype(f32)[:, None], (0, 0), 4)[:, 0])
def traet(I, x, y, b, im, v=0., yaw=0., snor=600., a=1., skygge=.6, li=1.):
    """hænger i en snor: x, y er knuden på træet, v hælder om snorens øverste ende, yaw drejer pappet"""
    im, mx, top = im; s = b / 760; r = math.radians(v); ox, oy = x, y - snor; px, py = ox + math.sin(-r) * snor * -1, oy + math.cos(r) * snor; cy = max(abs(math.cos(yaw)), .08); l = li * (.62 + .38 * math.cos(yaw)) * (1 + .22 * math.sin(yaw))
    def g(c, sk=False):
        c.save(); c.translate(px, py); c.rotate(-v); c.scale(s * cy, s); p = skia.Paint(AntiAlias=True)
        if sk: p.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(0, 0, 0, 1).toColor(), skia.BlendMode.kSrcIn))
        else: p.setColorFilter(skia.ColorFilters.Matrix([l * 1.02, 0, 0, 0, 0, 0, l * .96, 0, 0, 0, 0, 0, l, 0, 0, 0, 0, 0, 1, 0]))
        c.drawImage(im, -mx, -top, CUB if s > .5 else MIP, p); c.restore()
    if skygge:
        z = 4; q = flade(lambda c: (c.scale(1 / z, 1 / z), c.translate(30 * s + 8, 46 * s + 8), g(c, True)), W // z, H // z)[..., 3]; q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 26 * s / z + 1), (W, H))[..., None]; I = I * (1 - q * skygge * a)
    q = flade(lambda c: (c.drawLine(ox, oy, px, py + 6 * s, P((205, 202, 194), .85, max(2.2, 4.5 * s))), g(c)))
    if s > .3: u = (XX - px) / (b * .5) * (1 if yaw > -.2 else -1); q[..., :3] *= (np.clip(.80 - .16 * u, .5, 1.2)[..., None] + np.clip(-u, 0, 1)[..., None] * np.array([.30, .02, .20], f32) + np.clip(u, 0, 1)[..., None] * np.array([.34, .22, .06], f32))          # magenta fra venstre og guld fra højre
    return oven(I, q, a)
def fald(t, t0, x, y, b, i, linjer=('HVERDAGS', 'TING'), lille=None, I=None, snor=None, ud=99., v0=11., h=1500.):
    """den store: falder ned i sin elastik og er på plads præcis på ordet, svinger og drejer. Rykkes op igen ved ud"""
    d = t - t0; k = np.clip((d + .13) / .13, 0, 1); 
    if k <= 0: return I
    op = -h * (1 - k ** 1.7) + (46 * math.exp(-7 * d) * math.sin(2 * math.pi * 3.1 * d) if d > 0 else 0); w = v0 * math.exp(-1.5 * max(d, 0)) * math.cos(2 * math.pi * .92 * d + .5); yaw = .62 * math.exp(-1.9 * max(d, 0)) * math.cos(2 * math.pi * 1.05 * d + 1.35)
    if t > ud: op -= h * ss(0, .16, t - ud) ** 1.5
    return traet(I, x, y + op, b, trae_tex(TFARVE[i % 7], linjer, 'DUFT AF ' + DUFT[i % 7] if lille is None else lille), w, yaw, snor or y + 60, li=1 + .20 * puls(t))
def smaa(I, t, M, n, x, y, b, l, spred=1., nr=None):
    """de træer, der allerede hænger i spejlet: x, y er knuden på spejlet i pladens mål, b bredden og l snorens længde i pixel på skærmen"""
    px, py = pt(M, x, y)
    for j in range(n):
        i = (nr or 0) + j; f = .5 * math.sin(i * 2.1); w = 5.5 * math.sin(2 * math.pi * (BEAT(t) / 4 + .13 * i)) + (i - (n - 1) / 2) * 5.0 * spred; I = traet(I, px + (i - (n - 1) / 2) * b * .10, py + l * (1 + .28 * f), b, trae_tex(TFARVE[i % 7], ('HVERDAGS', 'TING'), 'DUFT AF ' + DUFT[i % 7]), w, .5 * math.sin(2 * math.pi * BEAT(t) / 8 + i * 1.7), l * (1 + .28 * f), skygge=.5, li=.62 + .3 * puls(t))
    return I
# ---------- fælles finish
@lru(None)
def _vg(): r = np.hypot((XX - 540) / 820, (YY - 940) / 1260); return (1 - .42 * ss(.42, 1.12, r)).astype(f32)[..., None]
def finish(I, n, t, korn_=.030):
    l = np.clip(I @ LUM, 0, 1); z = cv2.resize(I, (W // 6, H // 6), interpolation=cv2.INTER_AREA); z = cv2.GaussianBlur(np.maximum(z - .52, 0), (0, 0), 9); I = I + cv2.resize(z, (W, H)) * .75          # lysene bløder lidt ud
    I = I * _vg(); I = I / (1 + .10 * np.maximum(I, 0)) * 1.075; g = F16._korn()[(n * 3) % 5]; g = g if n % 2 else g[:, ::-1]; I = I + g * korn_ * (.42 + 1.5 * l * (1 - l))[..., None]; return np.clip(I + .012 * (1 - l)[..., None] * np.array([1.1, .9, 1.25], f32), 0, 1)

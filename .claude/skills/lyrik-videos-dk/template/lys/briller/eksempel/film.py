"""PILOTBRILLER (Benny Jamz - Pilot): alt er sløret af røg, og kun gennem pilotbrillen er verden skarp. Én brille hele vejen, og en ny verden i glassene på hver linje.
    python3 film.py stil MAPPE/ n1 n2 ...    små prøvebilleder     python3 film.py del a b ud.mp4    billede a til b     billede(n) giver BGR
ROD=arbejdsmappe skal være sat. Se ../README.md"""
import os, sys, subprocess
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('NUMBA_NUM_THREADS', '1')
sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)), os.path.dirname(os.path.realpath(__file__)) + '/..']
from verden import *; from lys import _tf, _rgba
import tekst, udklip, seddel, oppefra, skaerme
N, T = 1656, 55.2; SLAG = lambda k: .1 + .6 * k
# ================================================================ brillen: ét spor hele vejen. H(s) = højre glas i midten, V(s) = venstre
def Hg(s, y=1150): return (540 - 38.3 * s, y - 1.5 * s, s)
def Vg(s, y=1150): return (540 + 38.3 * s, y - 1.5 * s, s)
A = (540, 1190, 7.9)
SPOR = [(0., A, 0, 0, 0), (2.2, A, 5, 3, -3), (3.35, Hg(14.6), -5, 0, 5), (4.2, Hg(15), 4, 0, 1), (5.0, Hg(15.4), -7, 0, -4), (5.32, (540, 1190, 8.2), 0, 4, 3), (6.7, A, -4, 0, -1), (7.36, A, 4, 0, 3),
        (7.62, Hg(14.6, 1130), 0, 0, -4), (8.38, Hg(15, 1110), 6, 0, 3), (8.72, (560, -620, 13), -30, 26, 26), (8.78, (540, -420, 9), 0, 30, -20), (9.08, (540, 1200, 8), 0, 0, 0), (10.1, A, 0, -4, 1), (11.2, A, 8, 3, 6), (12.2, A, -4, 0, -2),
        (12.6, A, 0, 6, -5), (14.6, A, 0, -4, 4), (14.95, Vg(14.4), 3, 0, 0), (16.3, Vg(15), -3, 0, -2), (16.66, A, 0, 0, -11), (17.6, (540, 1185, 8.1), 5, 0, -11), (17.86, A, 0, 0, 0), (19.2, A, 0, 0, 0),
        (19.6, A, 0, 0, 15), (20.2, A, 0, 0, -15), (20.8, (540, 1190, 7.5), 14, 0, 12), (21.2, A, 0, 0, 0), (22.32, A, -5, 0, 2), (22.5, Hg(14.6), 4, 0, 5), (23.58, Hg(15.4), -4, 0, -3), (23.8, (540, 1200, 6.6), 0, 0, -40), (24.72, (540, 1200, 6.6), 0, 0, -740), (24.9, A, 0, 0, -716), (24.901, A, 0, 0, 4), (25.4, A, 4, 0, -4), (25.9, (540, 1190, 8.2), 0, 0, 2),
        (26.06, Hg(14.6), 5, 0, -6), (26.56, Hg(15.4), -3, 0, 6), (26.72, A, 0, 0, 0), (27.0, A, 0, 0, 17), (27.35, A, 0, 0, -17), (27.7, A, 0, 0, 5), (27.96, Hg(14.8), 4, 0, -5), (29.45, Hg(15.6), -4, 0, 3), (29.78, (540, 1300, 12.6), 0, 0, 5), (30.50, (540, 1296, 13.2), 0, 0, -4), (30.70, A, 0, 8, 0), (31.8, A, 4, 0, -2),
        (32.3, (540, 1200, 7.7), -8, -5, 6), (33.6, (540, 1185, 8), 8, 5, -7), (33.92, Vg(14.6), 0, 0, 0), (35.35, Vg(15.2), 4, 0, 2), (35.55, A, 0, 10, 0), (37.2, A, 4, 0, 4), (37.36, A, 0, 0, 0), (37.8, A, 0, 0, 0), (38.1, A, 4, 0, -4), (40.2, A, -4, 0, 4), (40.45, A, 0, 0, 0), (41.3, A, 0, 0, 0), (42.6, (540, 1160, 9), 0, -14, 9),
        (42.76, Hg(14.4, 1160), 8, 0, -8), (44.1, Hg(15, 1160), -4, 0, 4), (44.34, A, 0, 0, 0), (44.95, (540, 1190, 8.2), 0, 0, 0), (45.14, Hg(14.6), 4, 0, 4), (46.5, Hg(15.4), -4, 0, -4), (46.72, A, 5, 0, 3), (47.4, A, -4, 0, -2), (47.62, A, 0, 7, 0), (49.7, A, 0, -4, 0), (49.98, A, 0, 0, 0), (51.8, A, 4, 0, 0),
        (51.98, (540, 1190, 7.9), 0, 0, -4.6), (52.3, (540, 1190, 8.2), 0, 0, -4.6), (52.6, (540, 1120, 7.9), 0, 5, 3), (54.6, (540, 1120, 7.9), 5, 0, -3), (55.2, A, 0, 0, 0)]
_ST = np.array([[k, *p, *r] for k, p, *r in SPOR], float)
def pose(t):
    t = t % T if t >= T else max(t, 0.); i = int(np.clip(np.searchsorted(_ST[:, 0], t, 'right') - 1, 0, len(_ST) - 2)); a, b = _ST[i], _ST[i + 1]; k = (t - a[0]) / max(b[0] - a[0], 1e-6); k = k * k * (3 - 2 * k); q = a + (b - a) * k; w = 2 * math.pi * t / T
    ro = math.exp(-((t - .085) % .6) * 7) if t > .05 else 0; m = 1 if q[3] < 10 else 1.4
    return dict(x=q[1] + 5 * m * math.sin(8 * w), y=q[2] + 6 * m * math.sin(12 * w) - 5 * ro, s=q[3] * (1 + .012 * ro), yaw=q[4] + 2.5 * math.sin(7 * w), pitch=q[5] + 2 * math.sin(10 * w), roll=q[6] + .8 * math.sin(9 * w))
def gl(t, s):
    """midten af et glas på skærmen: s = -1 venstre, 1 højre"""
    P = pose(t); R = drej(P); c = ud(np.array([[38.3 * s, -1.5, -2.]]), P, R)[0]; return c[0], c[1]
L_, R_ = (238., 1202.), (842., 1202.); M_ = (540., 1150.)
# ================================================================ verdenerne. Hver giver (det skarpe billede, dict med lys, farve, røg ...)
def bane(t):
    u = t + .74 if t < 3.1 else 3.84 + (t - 3.1) * 1.75; k = tr(t, 2.2, 3.35); z = bl_(1.85, 1.30, tr(t, .5, 3.6)); I = grad(klip('bane', u), 2.6, 1.05, (.92, 1., 1.12)); py = bl_(.90, .80, tr(t, 0, 3.3)) - .19 * tr(t, 3.1, 4.4); return lay(I, bl_(842, 540, k), bl_(1235, 1160, k), z, .497, py), dict(moerk=.95, roeg=.7)
def pilot(t): u = t - 4.2; return lay(grad(foto_('r/video-02.jpg'), 1.9, .9), M_[0], M_[1] + 10, 1.42 + .10 * u, .345, .40, 1.5 * u), dict(moerk=.85)
def besaet(t):
    if t < 5.87: return lay(grad(klip('cockpit', t - 5.0), 1.5, .85), 540, 1200, 1.62, .60, .62 - .03 * (t - 5)), dict(moerk=.7)
    u = t - 5.87; return lay(grad(foto_('r/cover-07.jpg'), 1.25, .8), 540, 1205 - 8 * u, .715 * (1 + .03 * u), .5075, .285), dict(moerk=.8, fokus=.95 * tr(t, 6.66, 6.84) * (1 - tr(t, 7.2, 7.4)))
def himmel(t): u = t - 7.4; return lay(grad(foto_('l/cover.jpg'), 1.05, .95, (.94, 1., 1.08)), 540 + 14 * math.sin(u * 2), 1240 - 40 * u - 40 * tr(t, 8.4, 8.9), 2.68, .503, .55, 2.5 * math.sin(u * 1.7)), dict(moerk=.85, fokus=tr(t, 8.40, 8.62) * (1 - tr(t, 8.84, 8.96)))
@functools.lru_cache(1)
def _vin():
    I = grad(foto_('f/vindue6.jpg'), 1.15, .9); h, w = I.shape[:2]; g = (I.mean(2) > .30).astype(np.uint8); n, l, s, c = cv2.connectedComponentsWithStats(g); i = 1 + int(np.argmax(s[1:, 4])); m = cv2.morphologyEx((l == i).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); y0 = s[i, 1]; m = cv2.GaussianBlur(m.astype(f32), (0, 0), 2); return I, m, s[i, :4]
def vindue(t):
    I, m, (x, y, w, h) = _vin(); k = .06 + .24 * tr(t, 9.2, 9.36) + .32 * tr(t, 9.41, 9.62) + .16 * tr(t, 9.72, 9.88) - .30 * tr(t, 9.96, 10.08) + .52 * tr(t, 10.14, 10.32); hh, ww = I.shape[:2]; Y = np.arange(hh, dtype=f32)[:, None]; e = y + k * h; a = np.clip((e - Y) / 2, 0, 1) * m
    rib = .30 + .05 * np.sin(Y / 6.) + .10 * np.exp(-((Y - e + 34) / 9) ** 2) - .16 * np.exp(-((Y - e + 20) / 6) ** 2) + .16 * np.exp(-((Y - e + 5) / 4) ** 2); C = rib[..., None] * f32((1., .95, .86)) * (.55 + .5 * np.clip((Y - y) / h, 0, 1))[..., None]; J = I * (1 - a[..., None]) + C * a[..., None]; sk = np.exp(-np.clip(Y - e, 0, None) / 26) * (Y > e) * m; J = J * (1 - .5 * sk[..., None])
    px, py = (x + w / 2) / ww, (y + h / 2) / hh; s = 372. / h; q = tr(t, 10.2, 11.6); return to(lay(J, *L_, s, px, py), lay(J, *R_, s, px, py)), dict(moerk=.75 - .2 * q, stor=t - 10.05, dug=.9 * tr(t, 10.85, 11.5) * (1 - tr(t, 11.85, 12.2)), foran=.5 * tr(t, 10.2, 11.2) * (1 - tr(t, 11.7, 12.2)))
@functools.lru_cache(1)
def _baand():
    y, x = np.mgrid[0:H, 0:W].astype(f32); n = stoej(W, H, 9, 5, 3); I = f32((.030, .032, .036)) * (.7 + .6 * n)[..., None] * (1 + 1.6 * np.exp(-((y - 1000) / 420) ** 2))[..., None]; kant = (np.abs(y - 1200) > 420); r = .10 + .22 * np.abs(np.sin((x) / 38.)) ** 3; return np.where(kant[..., None], r[..., None] * f32((.8, .9, 1.)) * (1.2 - np.abs(y - 1200) / 900)[..., None], I).astype(f32)
def bakke(c, x, y, b=470, h=640):
    c.drawRRect(rr(x - b / 2 + 10, y - h / 2 + 34, b, h, 54), P_('#000000', .7, slor=26)); c.drawRRect(rr(x - b / 2, y - h / 2, b, h, 54), P_(sh=ned(y - h / 2, y + h / 2, '#a9b2b8', '#7f898f', '#8f999f'))); c.drawRRect(rr(x - b / 2 + 5, y - h / 2 + 5, b - 10, h - 10, 50), P_('#dfe8ee', .55, streg=4)); c.drawRRect(rr(x - b / 2 + 26, y - h / 2 + 26, b - 52, h - 52, 34), P_(sh=ned(y - h / 2, y + h / 2, '#5e676d', '#7a848a', '#868f95')))
    c.drawRRect(rr(x - b / 2 + 26, y - h / 2 + 26, b - 52, h - 52, 34), P_('#1c2226', .55, streg=7, slor=4))
def bakker(t):
    Sk, c = tilskia(_baand()); u = bl_(620, 0, ind(t, 12.15, .5)) - 6 * (t - 12.6); lp = (540 + 260 * math.sin(t), 700, 900); la = dict(varme=(1., .95, .86), styrke=1.7, himmel=.75)
    for i, x in enumerate((-366, 238, 842, 1446)): bakke(c, x + u, 1202)
    def ned_(n, x, y, b, r, a): k = np.clip((t - a + .13) / .13, 0, 1) ** 2; (oppefra.tegn(c, n, x + u, y - 190 * (1 - k), b * (1 + .75 * (1 - k)), r, lp, z=260 * (1 - k), alfa=min(1, 4 * k), **la) if k > 0 else None)
    ned_('sovemaske', 842, 1080, 250, 5, 12.51); ned_('lommeur', 262, 1120, 118, 24, 12.97); ned_('troeje', 238, 1215, 356, -7, 13.31); ned_('sko_v', 768, 1240, 112, -9, 14.21); ned_('sko_h', 898, 1246, 112, 8, 14.35); ned_('n_bmw', 238, 1030, 62, 70, 14.53); return fraskia(Sk) * f32((.95, 1., 1.06)) * 1.15, dict(moerk=.75, roeg=1.)
@functools.lru_cache(1)
def _plade(): M = Mat('Metal009', 1.4, buk=.9, farve=(.62, .66, .70)); return flade(M, [Lampe(250, 500, 700, (1., .93, .82), 1.15), Lampe(1000, 1700, 900, (.55, .75, 1.), .5)], (.10, .11, .13), blank=.7, F0=.5)
def laas(t):
    Sk, c = tilskia(_plade()); x, y = M_; k = fjeder(t, 16.0, 4, 11); d = -92 * k + 5 * math.sin(max(0, t - 15.7) * 40) * tr(t, 15.7, 15.74) * (1 - tr(t, 15.88, 15.98))
    c.drawCircle(x + 8, y + 16, 338, P_('#000000', .55, slor=22)); c.drawCircle(x, y, 334, P_(sh=skia.GradientShader.MakeSweep(x, y, [farv(q) for q in ('#cfd4d6', '#6f7678', '#e9ecec', '#7e8688', '#c4c9ca', '#6a7173', '#cfd4d6')]))); c.drawCircle(x, y, 334, P_('#ffffff', .5, streg=3)); c.drawCircle(x, y, 306, P_(sh=ned(y - 306, y + 306, '#3c4244', '#6d7476'))); c.drawCircle(x, y, 300, P_(sh=skia.GradientShader.MakeSweep(x, y, [farv(q) for q in ('#9aa1a3', '#c9cecf', '#8b9294', '#b9bebf', '#858c8e', '#c9cecf', '#9aa1a3')])))
    c.save(); v = rr(x - 226, y - 222, 452, 132, 26); c.clipRRect(v, True); o = 480 * np.clip(k, 0, 1)
    for s, f, g, dx in (('LEDIG', '#0f7a3c', '#0a5a2c', 0), ('OPTAGET', '#c4161c', '#8e0d12', 480)): c.drawRect(skia.Rect.MakeXYWH(x - 240 + dx - o, y - 222, 480, 132), P_(sh=ned(y - 222, y - 90, f, g))); txt(c, s, x + dx - o, y - 122, 96, 'barlow-condensed-800')
    c.restore(); c.drawRRect(v, P_('#0c0f10', .8, streg=9, slor=3)); c.drawRRect(v, P_('#e9eeee', .45, streg=2.5)); c.save(); c.translate(x, y + 96); c.rotate(d); c.drawCircle(8, 14, 142, P_('#000000', .5, slor=14)); c.drawCircle(0, 0, 136, P_(sh=rad(-50, -60, 240, '#f2f4f4', '#9aa2a4', '#4d5456'))); c.drawCircle(0, 0, 136, P_('#ffffff', .4, streg=3)); c.drawRRect(rr(-30, -150, 60, 300, 28), P_('#000000', .45, slor=9)); c.drawRRect(rr(-28, -152, 56, 304, 27), P_(sh=ned(0, 0, '#f6f7f7', '#a7aeb0', '#666d6f', x0=-28, x1=28))); c.restore()
    return fraskia(Sk) * 1.05, dict(moerk=.7, sol=.05 * k)
def stjerne(c, x, y, r, p, v=0): q = skia.Path(); [(q.moveTo if i == 0 else q.lineTo)(x + r * (1 if i % 2 == 0 else .40) * math.sin(v + i * math.pi / 5), y - r * (1 if i % 2 == 0 else .40) * math.cos(v + i * math.pi / 5)) for i in range(10)]; q.close(); c.drawPath(q, p)
@functools.lru_cache(1)
def _c02(): C = grad(foto_('r/cover-02.jpg'), 1.15, .85); C[384:462, 70:335] = C[374:378, 70:335].mean((0, 1)); return C
def ros(t):
    C = _c02(); a, b = gl(t, -1), gl(t, 1); u = t - 16.5; return to(lay(C, a[0], a[1] - 4, 1.62 + .1 * u, .137, .192, 8), lay(C, b[0], b[1] + 6, .92 + .05 * u, .578, .27)), dict(moerk=.7, bag=lay(C, 540, 1200, 1.5, .5, .4), foran_fn=lambda I: _stjerner(I, t))
def _stjerner(I, t):
    def g(c):
        for i in range(5):
            k = fjeder(t, 17.04 + .06 * i, 3, 9) * (1 - tr(t, 17.6, 17.7))
            if k > .01: x, y, r = 540 + (i - 2) * 138, 1490 - 12 * abs(i - 2) + 0, 60 * k; stjerne(c, x + 5, y + 9, r, P_('#000000', .5, slor=9)); stjerne(c, x, y, r, P_(sh=ned(y - r, y + r, '#ffe9a6', '#e0a032', '#8f5a12', '#ffd56e'))); stjerne(c, x, y, r, P_('#fff4cf', .7, streg=2.5))
    f, a = lag(g); return ly(I, a, f)
@functools.lru_cache(2)
def _spiral(v): y, x = np.mgrid[-300:300, -300:300].astype(f32); r = np.hypot(x, y) + 1; a = np.arctan2(y, x); s = np.sin(3 * a + 15 * np.log(r) - v / 1000.); return np.clip(s * r / 22 + .5, 0, 1)
def uret(t):
    Sk, c = tilskia(bund((.045, .060, .085), 540, 1150, 1.3)); a, b = gl(t, -1), gl(t, 1)
    for i, q in enumerate((a, b)): k = fjeder(t, 17.36 + .1 * i, 2.4, 6); udklip.ur(c, q[0], q[1] - 6 + 700 * (1 - k), 372, tid=(10, 9) if i == 0 else (4, 20), sek=(t * 1.) % 60 + 20 * i, rot=-6 + 12 * i, glans=(t * .5) % 1)
    I = fraskia(Sk) * 1.2; h = tr(t, 19.3, 19.62)
    if h > 0:
        for s, q in ((1, a), (-1, b)): x, y = int(q[0]) - 300, int(q[1]) - 300; k = _spiral(int((t * 9.5 % (2 * math.pi)) * 1000)); k = k if s > 0 else k[:, ::-1]; x0, x1 = max(0, x), min(W, x + 600); k = k[:, x0 - x:x1 - x, None]; I[y:y + 600, x0:x1] = I[y:y + 600, x0:x1] * (1 - h) + h * (k * f32((.80, .74, .60)) + .012)
    return I, dict(moerk=.8, tone=KLAR if h > .5 else None)
def psyk(t):
    B = np.power(klip('blaek', .55 + (t - 19.9) * 1.6), .92) * 1.35; y, x = np.mgrid[0:H, 0:W].astype(f32); U = []
    for s in (-1, 1): q = gl(t, s); dx, dy = x - q[0], y - q[1]; r = np.hypot(dx, dy); a = np.arctan2(dy, dx) + s * (t - 19.9) * 1.3; g = 2 * math.pi / 8; a = np.abs((a % g) - g / 2) + math.pi / 2 - .1; z = 1.05 + .25 * math.sin(t * 4); U.append(cv2.remap(B, (640 + 40 * s + (r * z + 20) * np.cos(a)).astype(f32), (150 + (r * z + 20) * np.sin(a)).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101))
    return to(*U, bl=20), dict(moerk=.8, tone=KLAR, tone2=KLAR)
def choko(t): u = t - 21.2; a = lay(grad(foto_('f/choko.jpg'), 2.2, .95, (1., .98, .98)), *L_, 1.32 + .04 * u, .415, .44); k = .10 + 1.2 * tr(t, 21.74, 21.84); b = lay(grad(foto_('f/svamp.jpg'), k, 1., (.95, 1., 1.05)), R_[0], R_[1], 1.0 + .05 * u, .52, .43); return to(a, b), dict(moerk=.75, tone=KLAR)
def lastbil(t): u = t - 22.42; return lay(grad(klip('lastbil', .38 + u * 1.15), .95, .8), M_[0], M_[1] + 20, 1.75 + .5 * u, .385 - .165 * u * 1.15, .69), dict(moerk=.62)
def tog(t): u = t - 22.92; return lay(grad(klip('tog', .25 + u * 1.25), .95, .75), M_[0] - 10, M_[1], 2.0 + .25 * u, .745 + .10 * u * 1.25, .47), dict(moerk=.6)
def spind(t): u = t - 23.66; return lay(grad(klip('motor', .9 + u * .55), 1.0, .7, (.92, 1., 1.1)), 540, 1200, 2.5 + .3 * u, .815 - .01 * u, .50 + .06 * u, 5 * u), dict(moerk=.42, fokus=.45)
def tyfon(t): u = t - 24.8; I = grad(klip('tyfon', u), 1.1, .9); q = 26 * u; return to(lay(I, *L_, 1.0 + .15 * u, .465, .50, -q), lay(I, *R_, 1.0 + .15 * u, .465, .50, 40 - q)), dict(moerk=.7)
def _loeb(c, x, y, v, r=172):
    c.drawCircle(x, y, r + 26, P_('#000000', .8, slor=16)); c.drawCircle(x, y, r + 16, P_(sh=skia.GradientShader.MakeSweep(x, y, [farv(q) for q in ('#30363a', '#8b959b', '#23282b', '#6e777c', '#1d2123', '#7f898f', '#30363a')]))); c.drawCircle(x, y, r + 2, P_('#0a0c0d')); c.drawCircle(x, y, r * .97, P_(sh=rad(x - 40, y - 60, r * 1.5, '#4b5459', '#1c2123', '#0b0d0e')))
    for i in range(6): a = v + i * math.pi / 3; X, Y = x + .60 * r * math.cos(a), y + .60 * r * math.sin(a); q = r * .285; c.drawCircle(X + 3, Y + 6, q + 3, P_('#000000', .7, slor=6)); c.drawCircle(X, Y, q, P_(sh=ned(Y - q, Y + q, '#dfe6ea', '#59636a', '#232a2e', x0=X - q * .5, x1=X + q * .5))); c.drawCircle(X, Y, q * .62, P_('#050606')); c.drawCircle(X, Y, q * .62, P_('#aab4ba', .7, streg=2.4)); c.drawCircle(X, Y, q, P_('#f4f8fa', .35, streg=1.6))
    c.drawCircle(x, y, r * .24, P_(sh=rad(x - 10, y - 14, r * .4, '#cfd7db', '#4a5359', '#171b1d')))
def gatling(t):
    u = t - 25.4; I = 0
    for j in range(4): Sk, c = tilskia(bund((.05, .06, .075), 540, 1000, 1.4)); [_loeb(c, *q, s * (16 * (u + j / 130.) + .3)) for s, q in ((1, L_), (-1, R_))]; I = I + fraskia(Sk) * .25
    return I * 1.5, dict(moerk=.8, tone=KLAR)
def slange(t):
    u = t - 25.94; I = lay(grad(foto_('f/slange.jpg'), 1.35, .95, (.9, 1., 1.05)), 540, 1140, 1.75 + .35 * u, .487, .62); y, x = np.mgrid[0:H, 0:W].astype(f32); return cv2.remap(I, x + 16 * np.sin(y / 120. - u * 13) * np.clip((1330 - y) / 200, 0, 1), y + 8 * np.sin(x / 150. + u * 10), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), dict(moerk=.7, tone=KLAR)
def _gyro(c, x, y, r, v, h):
    c.drawCircle(x + 6, y + 12, r * 1.2, P_('#000000', .7, slor=18)); c.drawCircle(x, y, r * 1.18, P_(sh=skia.GradientShader.MakeSweep(x, y, [farv(q) for q in ('#23272a', '#5d666b', '#1a1d1f', '#4b5358', '#15181a', '#5a6368', '#23272a')]))); c.save(); q = skia.Path(); q.addCircle(x, y, r); c.clipPath(q, True); c.save(); c.translate(x, y); c.rotate(v); c.translate(0, h); c.drawRect(skia.Rect.MakeXYWH(-400, -500, 800, 500), P_(sh=ned(-r, 0, '#1b5f9e', '#5aa9dd'))); c.drawRect(skia.Rect.MakeXYWH(-400, 0, 800, 500), P_(sh=ned(0, r, '#7a4a1e', '#3c220d'))); c.drawLine(-400, 0, 400, 0, P_('#ffffff', streg=5))
    for i in (-3, -2, -1, 1, 2, 3): b = 52 if i % 2 == 0 else 30; c.drawLine(-b, i * 34, b, i * 34, P_('#ffffff', .95, streg=4)); (txt(c, str(abs(i) * 5), b + 26, i * 34 + 9, 25), txt(c, str(abs(i) * 5), -b - 26, i * 34 + 9, 25)) if i % 2 == 0 else None
    c.restore(); c.drawCircle(x, y, r, P_('#000000', .55, streg=26, slor=12)); c.restore()
    for i in range(-6, 7): a = math.radians(i * 15); c.drawLine(x + r * .97 * math.sin(a), y - r * .97 * math.cos(a), x + r * (.86 if i % 2 else .80) * math.sin(a), y - r * (.86 if i % 2 else .80) * math.cos(a), P_('#ffffff', streg=5 if i % 2 == 0 else 3))
    p = P_('#ff9a1f', streg=9); c.drawLine(x - 104, y, x - 44, y, p); c.drawLine(x - 44, y, x - 44, y + 18, p); c.drawLine(x + 104, y, x + 44, y, p); c.drawLine(x + 44, y, x + 44, y + 18, p); c.drawCircle(x, y, 7, P_('#ff9a1f')); c.drawArc(skia.Rect.MakeXYWH(x - r * .92, y - r * .92, 2 * r * .92, 2 * r * .92), 200, 70, False, P_('#ffffff', .16, streg=20, slor=5))
def gyro(t): Sk, c = tilskia(bund((.055, .062, .070), 540, 1200, 1.2)); P = pose(t); [_gyro(c, *gl(t, s), 158, P['roll'] * 1.5 + 6 * math.sin(t * 5 + s), 34 * math.sin((t - 26.6) * 5 + s)) for s in (-1, 1)]; return fraskia(Sk) * 1.35, dict(moerk=.8, tone=KLAR)
@functools.lru_cache(1)
def _sut(): I = grad(foto_('f/sutsko0.jpg'), 1.0, .85); g = I.mean(2, keepdims=True); I = np.minimum(I * (1 + 2.6 * np.exp(-g / .035)), .75); return cv2.GaussianBlur(cv2.resize(I, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), (0, 0), 1.3)
def sutsko(t):
    u = t - 27.76; I = lay(_sut(), 540, 1165, 1.06 + .035 * u, .785, .56); y, x = np.mgrid[0:H, 0:W].astype(f32); w = 6. * math.sin((t - .085) / .6 * math.pi) * np.clip((1420 - y) / 420, 0, 1.4); return cv2.remap(I, x + w * 2.4, y + w * .4, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), dict(moerk=.62)
def bro(t): u = t - 29.6; return lay(grad(foto_('f/bro3.jpg'), 1.7, 1.), 540 + 30 * u, 1240, 1.95 + .08 * u, .55, .42), dict(moerk=.55, fokus=.6)
@functools.lru_cache(1)
def _bord(): return flade(Mat('metal_plate', 1.2, buk=.7, farve=(.16, .18, .21)), [Lampe(540, 700, 620, (1., .80, .55), 5.), Lampe(200, 1800, 900, (.4, .6, 1.), .7)], (.05, .06, .08), blank=.5)
STAK = [(30.56, 0), (30.72, 1), (30.88, 0), (31.03, 1), (31.18, 0), (31.33, 1), (31.43, 0), (31.53, 1), (31.63, 0), (31.73, 1)]
def flous(t):
    Sk, c = tilskia(_bord()); n = [0, 0]; r = np.random.default_rng(8)
    for a, s in STAK:
        d, e, g = r.uniform(-5, 5), r.uniform(-9, 9), r.uniform(-6, 6); k = np.clip((t - a + .10) / .10, 0, 1) ** 2; i = n[s]; n[s] += 1
        if k > 0: q = (L_, R_)[s]; oppefra.tegn(c, 'seddelbundt', q[0] + e, q[1] + g + 58 - 25 * i - 260 * (1 - k), 408 * (1 + .035 * i) * (1 + .6 * (1 - k)), d + 14 * (1 - k), (540, 500, 1100), z=300 * (1 - k), skygge=.6, alfa=min(1, 4 * k), varme=(1., .90, .76), styrke=1.15, kold=(.55, .75, 1.), himmel=.45)
    return fraskia(Sk) * 1.15, dict(moerk=.8, tone=KLAR)
def skys(t):
    u = t - 31.8; I = lay(grad(klip('skyer', .25 + u * 1.15), .80, .85), 540, 1200, 1.72, .53, .52); Sk, c = tilskia(I); r = np.random.default_rng(12)
    for i in range(15): z = (i + .5) / 15; x0, f, v = r.uniform(-60, W + 60), r.uniform(0, 1), r.uniform(.8, 1.2); x0, f = ((238, .02), (842, .22), (238, .52), (842, .74))[i - 11] if i >= 11 else (x0, f); k = (f + u * (.30 + .28 * z) * v) % 1.; b = 110 + 250 * z ** 1.7; y = 1920 + 160 - k * 1500 if i % 3 else 1750 - k * 1050; a = np.clip(u / .25, 0, 1) * np.clip((1 - k) * 6, 0, 1) * np.clip(k * 8, 0, 1); seddel.en(c, x0 + 90 * math.sin(k * 7 + i), y, b, rx=360 * k * 1.3 + 40 * i, ry=30 * math.sin(k * 9 + i), rz=60 * math.sin(k * 5 + 2 * i), boej=.10 * math.sin(k * 12 + i), a=float(a))
    return fraskia(Sk), dict(moerk=.72, fokus=.12)
def tlf(t):
    def sk(c, w, h):
        k = tr(t, 34.44, 34.62); c.drawRect(skia.Rect.MakeWH(w, h), P_(sh=ned(0, h, '#27405c', '#152233', '#0b1119'))); c.save(); c.translate(-w * 1.05 * k, 0); c.drawRRect(rr(31, 262, 340, 340, 58), P_('#dfe9f5', .20)); on = fjeder(t, 33.85, 4, 12); T_ = [('✈', 116, 347, on), ('((', 286, 347, 1 - on), ('B', 116, 517, 1 - on), ('▮', 286, 517, 1 - on)]
        for i, (s, x, y, a) in enumerate(T_):
            a = float(np.clip(a, 0, 1)); r = 66 * (1 + (.10 * math.exp(-max(0, t - 33.85) * 9) if i == 0 and t > 33.85 else 0)); c.drawCircle(x, y, r, P_('#ffffff', .16)); c.drawCircle(x, y, r, P_(['#ff9f0a', '#0a84ff', '#0a84ff', '#30d158'][i], a)); p = P_('#ffffff')
            if i == 0: f = skia.Font(skia.Typeface('DejaVu Sans'), 92); c.save(); c.translate(x, y); c.rotate(-45); c.drawString('✈', -f.measureText('✈') / 2, 33, f, p); c.restore()
            elif i == 1: [c.drawArc(skia.Rect.MakeXYWH(x - q, y + 20 - q, 2 * q, 2 * q), 225, 90, False, P_('#ffffff', streg=9)) for q in (18, 36, 54)]; c.drawCircle(x, y + 18, 6, p)
            elif i == 2: q = skia.Path(); q.moveTo(x - 18, y - 18); q.lineTo(x + 18, y + 16); q.lineTo(x, y + 34); q.lineTo(x, y - 34); q.lineTo(x + 18, y - 16); q.lineTo(x - 18, y + 18); c.drawPath(q, P_('#ffffff', streg=7))
            else: [c.drawRRect(rr(x - 33 + 18 * j, y + 26 - 12 * (j + 1), 12, 12 * (j + 1), 3), p) for j in range(4)]
        c.restore(); c.save(); c.translate(w * 1.05 * (1 - k), 0); b = t > 35.2; c.drawCircle(w / 2, 344, 74, P_(sh=ned(270, 418, '#9aa3b2', '#6c7587'))); c.drawCircle(w / 2, 322, 25, P_('#eef1f6')); c.drawArc(skia.Rect.MakeXYWH(w / 2 - 46, 354, 92, 92), 180, 180, True, P_('#eef1f6')); txt(c, 'Ukendt nummer', w / 2, 474, 40)
        txt(c, 'Opkaldet mislykkedes' if b else 'ringer op' + '.' * (1 + int(t * 6) % 3), w / 2, 520, 30, f='#ff6a60' if b else '#c5cfdd'); c.drawCircle(w / 2, 600, 44, P_('#ff3b30')); c.drawArc(skia.Rect.MakeXYWH(w / 2 - 25, 592, 50, 40), 200, 140, False, P_('#ffffff', streg=13)); c.restore()
    Sk, c = tilskia(bund((.045, .055, .07), 540, 1000, 1.3)); r = 3 * math.sin(t * 38) * tr(t, 34.95, 35.0) * (1 - tr(t, 35.18, 35.22)); udklip.iphone(c, 540 + r * 2, 1150, 1500, sk, rot=-3 + 3 * (t - 33.8) + r * .3); return fraskia(Sk) * 1.1, dict(moerk=.75, tone=KLAR)
def dryp(t):
    if t < 36.1: I = grad(klip('pyt', .1), 1.0, .7); a = lay(grad(klip('pyt', .12 + max(0, t - 35.58) * 1.1), 1.05, .7), *L_, .92, .50, .52); b = lay(grad(klip('pyt', .12 + max(0, t - 35.86) * 1.1), 1.05, .7), *R_, .92, .50, .52); return to(a, b), dict(moerk=.55)
    if t < 36.52: u = t - 36.1; return lay(grad(klip('splat', .10 + u * 1.0), 1.0, .75), 540, 1200, 2.3, .5, .56), dict(moerk=.55, fokus=.45, draaber=u)
    u = t - 36.52; return lay(grad(klip('pyt', .45 + u * 1.2), 1.0, .7), 540, 1200, 1.55 + .2 * u, .50, .52), dict(moerk=.55, fokus=.2, draaber=.4 + u)
@functools.lru_cache(2)
def _stoevle(i): Q = cv2.imread(ROD + '/par18.png', -1); x, y, b, h = ((140, 30, 439, 1259), (745, 48, 407, 1252))[i]; q = Q[y:y + h, x:x + b].astype(f32); a = q[..., 3:] / 255; f = lin(q[..., :3])[..., ::-1] * a; z = 1. / 1.45; return cv2.resize(f, None, fx=z, fy=z, interpolation=cv2.INTER_AREA), cv2.resize(a, None, fx=z, fy=z, interpolation=cv2.INTER_AREA)
def stoevle(t):
    u = t - 37.28; I = lay(grad(klip('pyt', .35 + u * 1.3), .62, .6), 540, 1300, 1.5, .5, .5)
    for i, (x, y) in enumerate((L_, R_)):
        k = np.clip((t - 37.25 - .10 * i) / .11, 0, 1) ** 2; f, a = _stoevle(i); z = .60; h, b = f.shape[:2]; X, Y = x - b * z / 2 + (12 if i == 0 else -4), 1352 - h * z - 900 * (1 - k); M = f32([[z, 0, X], [0, z, Y]]); F = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_AREA); A_ = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA); yb = Y + h * z - 14; M2 = f32([[z, 0, X], [0, -z * .7, yb + h * z * .7 - 8]]); I = ly(I, .55 * cv2.warpAffine(a, M2, (W, H)) * k, .30 * cv2.warpAffine(f, M2, (W, H)) * k); I = ly(I, A_, F * 3.2)
    return I, dict(moerk=.8, fokus=.35, tone=KLAR, draaber=.5 + u)
def papeg(t):
    u = t - 37.8; b2 = tr(t, 38.78, 38.86); f = lambda a: math.sin(min(1, max(0, (t - a) / .16)) * math.pi)
    k1 = sum(f(a) for a in (37.94, 38.18, 38.34, 38.56, 39.24, 39.56, 40.04)); k2 = sum(f(a) for a in (38.88, 39.08, 39.24, 39.46, 39.90, 40.04)); A_ = lay(grad(klip('papa', 1.0 + u * .8), 1.15, .85), L_[0], L_[1] - 14 * k1, 1.72 + .07 * k1, .565, .36, -3 * k1); B_ = lay(grad(klip('papb', .0 + u * .55), 1.0 , .95), R_[0], R_[1] - 14 * k2, 1.30 + .07 * k2, .43 + .02 * u, .27, 3 * k2); return to(A_, B_), dict(moerk=.7, tone=KLAR)
def dans(t): u = t - 40.3; I = grad(klip('dans', .15 + u * 1.45), .95, .85); return to(lay(I, *L_, .80, .31, .74), lay(I, *R_, .80, .835, .74)), dict(moerk=.6, bag=lay(I, 540, 1190, 1.0, .572, .74))
def forsv(t): u = t - 41.36; return lay(grad(klip('disko', u), 1.8, .8), 540, 1130, 1.30 - .05 * u, .56, .5), dict(moerk=.95, roeg=1.4)
def _pose(c, x, y, b, r, im):
    h = b * 1.30; c.save(); c.translate(x, y); c.rotate(r); q = skia.Path(); n = 40; [(q.moveTo if i == 0 else q.lineTo)(-b / 2 + b * i / n, -h / 2 + (5 if i % 2 else 0)) for i in range(n + 1)]; q.cubicTo(b * .475, -h * .2, b * .525, h * .2, b / 2, h / 2); [q.lineTo(b / 2 - b * i / n, h / 2 - (5 if i % 2 else 0)) for i in range(n + 1)]; q.cubicTo(-b * .525, h * .2, -b * .475, -h * .2, -b / 2, -h / 2); q.close(); c.save(); c.translate(14, 30); c.drawPath(q, P_('#000000', .65, slor=30)); c.restore(); c.save(); c.clipPath(q, True); c.drawImageRect(im, skia.Rect.MakeXYWH(im.width() * .05, 0, im.width() * .90, im.height()), skia.Rect.MakeXYWH(-b / 2 - 6, -h / 2 + h * .115, b + 12, h * .80), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.drawRect(skia.Rect.MakeXYWH(-b, -h / 2, 2 * b, h * .118), P_('#ff7fe0')); c.drawRect(skia.Rect.MakeXYWH(-b, h / 2 - h * .088, 2 * b, h * .1), P_('#00aeef'))
    for y_ in (-h * .395, h * .435): c.drawRect(skia.Rect.MakeXYWH(-b, y_, 2 * b, 5), P_('#000000', .28)); c.drawRect(skia.Rect.MakeXYWH(-b, y_ + 5, 2 * b, 4), P_('#ffffff', .5))
    c.drawRect(skia.Rect.MakeXYWH(-b, -h / 2, 2 * b, h), P_(0xFFFFFFFF, sh=skia.GradientShader.MakeLinear([skia.Point(-b / 2, 0), skia.Point(b / 2, 60)], [skia.Color4f(0, 0, 0, .55).toColor(), skia.Color4f(1, 1, 1, .34).toColor(), skia.Color4f(1, 1, 1, 0).toColor(), skia.Color4f(0, 0, 0, .10).toColor(), skia.Color4f(1, 1, 1, .20).toColor(), skia.Color4f(0, 0, 0, .55).toColor()], [0, .14, .30, .70, .88, 1.])))
    R = np.random.default_rng(3)
    for i in range(16): a = R.uniform(0, 6.28); X, Y = b * .46 * R.choice([-1, 1]) * R.uniform(.4, 1), h * R.uniform(-.36, .42); l = R.uniform(20, 80); g = skia.Path(); g.moveTo(X, Y); g.quadTo(X + l * .5 * math.cos(a) + 8, Y + l * .5 * math.sin(a), X + l * math.cos(a), Y + l * math.sin(a)); c.drawPath(g, P_('#ffffff' if i % 2 else '#000000', .28, streg=5, slor=4))
    c.restore(); c.restore()
def cali(t):
    Sk, c = tilskia(bund((.05, .045, .065), 540, 1100, 1.4)); C = cv2.cvtColor(cv2.imread(ROD + '/rap/cover-41.jpg'), cv2.COLOR_BGR2RGBA); im = skia.Image.fromarray(C, colorType=skia.kRGBA_8888_ColorType, copy=True)
    for a, x, y, r, z in ((42.70, 540, 1160, -4, 1.), (43.64, 170, 1330, -16, .82), (43.96, 930, 1300, 15, .82)): k = ind(t, a - .06, .26); (_pose(c, x, y + 1000 * (1 - k), 560 * z, r + 18 * (1 - k) + 2 * math.sin(t * 3 + x), im) if k > 0 else None)
    return fraskia(Sk) * .95, dict(moerk=.8, tone=KLAR, stor=2.6 - 1.4 * (t - 42.7) if t < 43.2 else None, stor_k=1 - tr(t, 42.72, 43.15))
def roser(t): u = t - 44.2; I = grad(foto_('f/rose7.jpg'), 1.5, 1.05, (1.05, .95, 1.)); q = 14 * u; return to(lay(I, *L_, .92 + .08 * u, .545, .58, q), lay(I[:, ::-1], *R_, .92 + .08 * u, .455, .58, -q)), dict(moerk=.7, tone=ROSA if t > 44.40 else GROEN, tone2=ROSA if t > 44.52 else GROEN)
def jamz(t):
    if t < 46.10: u = t - 45.0; return lay(grad(foto_('r/cover-01.jpg'), 1.35, .9), 540, 1160, 1.12 + .05 * u, .60, .56, -1.5 * u), dict(moerk=.75)
    u = t - 46.1; return lay(grad(foto_('r/cover-07.jpg'), 1.4, .7), 540, 1150, 1.75 + .1 * u, .845, .085), dict(moerk=.75)
@functools.lru_cache(1)
def _rulle(): r = np.random.default_rng(6); q = r.standard_normal((H, 1)).astype(f32); return cv2.GaussianBlur(q, (1, 0), 0, sigmaY=5) * 60 + cv2.GaussianBlur(q, (1, 0), 0, sigmaY=30) * 260
def byen(t):
    u = t - 46.5; I = lay(grad(foto_('f/nyhavn.jpg'), 1.25, .8), 540 - 20 * u, 1200, 1.98 + .05 * u, .50, .50); k = tr(t, 46.86, 47.24); x = np.arange(W, dtype=f32)[None]; e = -120 + 1420 * k + _rulle(); m = np.clip((e - x) / 10, 0, 1)[..., None]; g = (I @ f32((.3, .6, .1)))[..., None]; R = np.power(g, .85) * f32((1.75, .055, .045)) + f32((.03, 0, 0)); v = np.exp(-((e - x - 14) / 12) ** 2)[..., None] * (0 < k < 1); return I * (1 - m) + R * m + v * f32((.5, .02, .02)), dict(moerk=.8, tone=KLAR, tone2=KLAR)
TA = [(47.53, 0), (47.83, 1), (48.13, 0), (48.28, 1), (48.43, 0), (48.63, 1), (48.83, 0)]
def tryk(t):
    if t >= 49.02: u = t - 49.02; I = grad(foto_('f/tast4.jpg'), 2.0, .8); return to(lay(I, *L_, 1.5 + .1 * u, .36, .62), lay(I, R_[0], R_[1], 2.5 + .1 * u, .552, .365, -20)), dict(moerk=.6)
    I = lay(grad(foto_('f/asd.jpg'), 1.25, .9), 238, 1202, 1.655, .162, .462); y, x = np.mgrid[0:H, 0:W].astype(f32)
    for s, X in ((0, 238), (1, 842)): k = max([math.sin(min(1, max(0, (t - a + .05) / .17)) * math.pi) for a, q in TA if q == s]); m = np.exp(-((np.abs(x - X) / 215) ** 8 + (np.abs(y - 1200) / 165) ** 8)) * k; I = cv2.remap(I, x, y - 15 * m, cv2.INTER_LINEAR) * (1 - .45 * m)[..., None]
    return I, dict(moerk=.75, fokus=.15, tone=KLAR, foran_fn=lambda I: _tryk(I, t))
def _tryk(I, t):
    """sedlerne bliver trykket ud af glassene og flyver forbi os"""
    def g(c):
        for j, (a, s) in enumerate(TA):
            k = (t - a) / .80
            if 0 < k < 1: X = (238, 842)[s]; q = k ** 1.25; d = -1 if s == 0 else 1; seddel.en(c, X + d * (60 + 460 * q) * q, 1190 - 330 * math.sin(math.pi * min(1, q * .92 + .02)) + 560 * q * q, 130 + 460 * q, rx=64 - 70 * q + 12 * math.sin(k * 9 + j), ry=30 * math.sin(k * 6 + j), rz=d * (6 + 34 * q) + 9 * math.sin(k * 7 + j), boej=.10 * math.sin(k * 10 + j), a=float(np.clip(k * 9, 0, 1) * np.clip((1 - k) * 6, 0, 1)))
    f, a = lag(g); sk = cv2.resize(cv2.GaussianBlur(cv2.resize(np.roll(a, 40, 0), (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 7), (W, H)); I = I * (1 - .5 * sk)[..., None]; return ly(I, a, f * f32((.95, .93, .90)))
@functools.lru_cache(2)
def _hjul(): q = cv2.imread(ROD + '/hjul.png', -1).astype(f32); a = q[..., 3:] / 255; return lin(q[..., :3])[..., ::-1] * a, a
def _fael(I, x, y, d, v, dv, farve):
    f, a = _hjul(); F, A_ = 0, 0; n = 9
    for j in range(n): M = cv2.getRotationMatrix2D((450, 450), v + dv * j / n, d / 900.); M[:, 2] += (x - 450, y - 450); F = F + cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_AREA) / n; A_ = A_ + cv2.warpAffine(a, M, (W, H)) / n
    yy, xx = np.mgrid[0:H, 0:W].astype(f32); r = np.hypot(xx - x, yy - y); D = np.clip(d * .60 - r, 0, 1); G_ = (.020 + .020 * np.clip(-(yy - y) / d, 0, 1) + .012 * (np.abs(r - d * .555) < 3)); I = I * (1 - .75 * np.exp(-np.clip(r - d * .6, 0, None) / 40))[..., None]; I = I * (1 - D[..., None]) + (D * G_)[..., None] * f32((.9, 1., 1.1)); return ly(I, A_, F * f32(farve))
@functools.lru_cache(1)
def _bil(): m = cv2.imread(TING + 'maerker/foto/mercedes.webp', -1).astype(f32); a = m[..., 3:] / 255; return lin(m[..., :3])[..., ::-1] * a, a
def bil(cx, cy, sk, px, py, rot, eks=1., B=None):
    f, a = _bil(); k = .5; f, a = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); s = sk / k; h, w = a.shape; M = cv2.getRotationMatrix2D((px * w, py * h), -rot, s); M[:, 2] += (cx - px * w, cy - py * h); return ly(bund((.05, .06, .08), 540, 1300, 1.2).copy() if B is None else B, cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR), cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR) * eks * f32((.92, 1., 1.1)))
def faelge(t):
    I = bund((.075, .085, .105), 540, 1000, 1.4).copy(); k = tr(t, 51.02, 51.14); n = fjeder(t, 51.15, 3, 8) if t > 51.1 else 0; o = 700 * (t - 49.8) + 120 * (t - 49.8) ** 2
    for s, (x, y) in ((1, L_), (-1, R_)):
        if k < 1: I = _fael(I, x, y + 900 * k ** 2, 352, -s * o, 13, (1.35, 1.38, 1.42))
        if n > 0: I = _fael(I, x, y, 352 * n, -s * 900 * (t - 51.1), 15, (1.9, 1.22, .50))
    return I, dict(moerk=.8, tone=KLAR)
def slaeden(t):
    u = t - 51.88; k = tr(t, 52.0, 52.05); I = bil(238, 1178, .618 * (1 + .03 * u), .0625, .43, 0, 1.15)
    for x, y in ((238, 1180), (842, 1228)): yy, xx = np.mgrid[0:H, 0:W].astype(f32); r2 = ((xx - x) ** 2 + (yy - y) ** 2); I = I + (k * (1.5 * np.exp(-r2 / 45 ** 2) + .16 * np.exp(-r2 / 190 ** 2)))[..., None] * f32((.80, .92, 1.1))
    return I, dict(moerk=.9, fokus=.5, tone=KLAR)
def pakker(t):
    u = t - 52.3; l = 1 + .5 * tr(t, 54.05, 54.2) + .10 * math.sin(t * 21); J = grad(klip('jul', u), 2.1, .95, (1., .99, .98)); a = lay(J, L_[0], 1132, 1.75 + .04 * u, .515, .80); b = lay(J, R_[0], 1132, 1.12 + .04 * u, .50, .44) * l; return to(a, b), dict(moerk=1.15, tone=KLAR, bag=lay(J, 540, 1120, 2.0, .50, .50) * l, foran_fn=lambda I: maerkater(I, t))
# ---------------------------------------------------------------- til/fra-mærkater i pakkepapir: LIKE, FØLG, SKRIV
def _ikon(c, i, x, y, r):
    if i == 0: q = skia.Path(); q.moveTo(x, y + r * .9); q.cubicTo(x - r * 1.6, y - r * .1, x - r * .9, y - r * 1.2, x, y - r * .42); q.cubicTo(x + r * .9, y - r * 1.2, x + r * 1.6, y - r * .1, x, y + r * .9); c.drawPath(q, P_('#c4161c'))
    elif i == 1: c.drawCircle(x, y, r * .95, P_('#1c1712', streg=6)); c.drawLine(x - r * .45, y, x + r * .45, y, P_('#1c1712', streg=6)); c.drawLine(x, y - r * .45, x, y + r * .45, P_('#1c1712', streg=6))
    else: q = skia.Path(); q.addRRect(rr(x - r, y - r * .85, 2 * r, r * 1.4, r * .4)); q.moveTo(x - r * .5, y + r * .5); q.lineTo(x - r * .55, y + r * 1.05); q.lineTo(x + r * .1, y + r * .5); q.close(); c.drawPath(q, P_('#1c1712')); [c.drawCircle(x + d * r * .5, y - r * .15, r * .13, P_('#d7b68a')) for d in (-1, 0, 1)]
@functools.lru_cache(3)
def _maerkat(i):
    b, h = 268, 178; s, u = (('LIKE', 'hvis den ramte'), ('FØLG', 'for mere'), ('SKRIV', 'dit næste nummer'))[i]
    def g(c):
        q = skia.Path(); q.moveTo(24, 64); q.lineTo(94, 24); q.lineTo(b - 34, 24); q.lineTo(b, 64); q.lineTo(b, h + 16); q.lineTo(24, h + 16); q.close(); q = skia.Path(); q.addPoly([skia.Point(*z) for z in ((40, 60), (88, 22), (b - 24, 22), (b + 24, 60), (b + 24, h + 22), (40, h + 22))], True); c.drawPath(q, P_(sh=ned(20, h + 20, '#dcbb90', '#c79f6e'))); c.drawPath(q, P_('#7a5630', .5, streg=2)); m = (b + 64) / 2; c.drawCircle(m, 44, 12, P_('#6b1518')); c.drawCircle(m, 44, 7, P_('#1a0f08')); f = skia.Font(_tf('anton'), 74); w = f.measureText(s); _ikon(c, i, m - w / 2 - 12, 116, 23); c.drawString(s, m - w / 2 + 26, 146, f, P_('#1c1712')); txt(c, u, m, 184, 25, f='#3a2c1e')
    f, a = lag(g, 340, 230); n = stoej(340, 230, 5, 9 + i, 3); return f * (.80 + .36 * n)[..., None], a
def maerkater(I, t):
    for i, a in enumerate((52.86, 53.46, 54.06)):
        k = fjeder(t, a - .1, 1.7, 4.2); o = tr(t, 54.90, 55.12)
        if k <= .001 or o >= 1: continue
        f, al = _maerkat(i); x, y = (190, 486, 782)[i], 1374 + (0, 26, 0)[i]; v = 26 * math.exp(-3 * (t - a + .1)) * math.cos((t - a) * 8) + 2.2 * math.sin(t * 2.6 + i * 2); dy = -260 * (1 - k) + 640 * o ** 2; M = cv2.getRotationMatrix2D((166, 44), -v, 1.09); M[:, 2] += (x - 166, y + dy); F = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR); A_ = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR) * min(1, k * 2.5) * (1 - o); F = F * min(1, k * 2.5) * (1 - o); sk = cv2.GaussianBlur(cv2.resize(cv2.warpAffine(A_, f32([[1, 0, 10], [0, 1, 24]]), (W, H)), (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 4); I = I * (1 - .55 * cv2.resize(sk, (W, H)))[..., None]
        def snor(c): q = skia.Path(); q.moveTo(x, y + dy); q.quadTo(x + 8, y + dy - 40, x + (540 - x) * .05, 1306 + 40 * o); c.drawPath(q, P_('#b3161c', 1 - o, streg=5))
        q, b = lag(snor); I = ly(I, b, q); I = ly(I, A_, F * f32((.95, .86, .74)) * .95)
    return I
# ================================================================ tidslinjen: (start, verden, overgang ind)
SC = [(0., bane, ''), (4.24, pilot, 'fokus'), (5.06, besaet, 'foer'), (7.40, himmel, 'foer'), (8.90, vindue, 'fokus'), (12.22, bakker, ''), (14.80, laas, 'whip'), (16.50, ros, 'blink'), (17.62, uret, 'foer'), (19.92, psyk, 'fokus'), (21.20, choko, 'whip'), (22.38, lastbil, 'foer'), (22.90, tog, 'whip'), (23.66, spind, 'foer'), (24.80, tyfon, 'fokus'), (25.40, gatling, 'whip'), (25.94, slange, 'foer'), (26.60, gyro, 'foer'), (27.74, sutsko, 'whip'), (29.60, bro, 'foer'), (30.57, flous, 'whip'),
      (31.90, skys, 'fokus'), (33.76, tlf, 'whip'), (35.46, dryp, 'foer'), (37.24, stoevle, 'blink'), (37.84, papeg, 'whip'), (40.28, dans, 'foer'), (41.34, forsv, 'fokus'), (42.70, cali, ''), (44.18, roser, 'blink'), (45.00, jamz, 'foer'), (46.54, byen, 'whip'), (47.46, tryk, 'foer'), (49.80, faelge, 'whip'), (51.78, slaeden, 'foer'), (52.33, pakker, 'fokus')]
_S0 = [s[0] for s in SC]
def _draaber(I, u):
    """vanddråber på glasset: hver dråbe vender verden på hovedet"""
    r = np.random.default_rng(21); d = 1 - tr(u, 1.1, 1.5)
    for i in range(15):
        s = r.choice([-1, 1]); X, Y, R = 540 + s * r.uniform(120, 480), r.uniform(1050, 1350), r.uniform(9, 30); a = r.uniform(0, .25); k = tr(u, a, a + .06) * d
        if k <= 0: continue
        Y += 26 * u * (R / 30); n = int(R + 3); x0, y0 = int(X) - n, int(Y) - n
        if x0 < 0 or x0 + 2 * n >= W: continue
        q = I[y0:y0 + 2 * n, x0:x0 + 2 * n]; yy, xx = np.mgrid[-n:n, -n:n].astype(f32); rr0 = np.hypot(xx, yy * .92) / (R * k); m = np.clip((1 - rr0) * R * .5, 0, 1)[..., None]; w = cv2.resize(q[::-1, ::-1], (2 * n, 2 * n)); w = cv2.GaussianBlur(w, (0, 0), 1.5) * (.72 + .7 * np.clip(yy / R, -1, 1))[..., None]; h = np.exp(-(((xx + R * .35) / (R * .20)) ** 2 + ((yy + R * .42) / (R * .16)) ** 2))[..., None]; q[:] = q * (1 - m) + (w + h * 1.3 - .22 * np.clip(rr0 - .72, 0, .28)[..., None] * w * 3) * m
    return I
def verden(i, t): S, o = SC[i][1](t); return S, o
def scene(t):
    """alt undtagen teksten, i lineært lys"""
    i = int(np.searchsorted(_S0, t + 1e-6, 'right') - 1); S, o = verden(i, t); r = 44 * (1 - o.get('fokus', 0)); Sg = S; to_, to2 = o.get('tone') or GROEN, o.get('tone2'); inde = 0.; dk = 1.; w = 0
    c0 = SC[i][0]; ind_ = SC[i][2]; n = SC[i + 1] if i + 1 < len(SC) else None
    if ind_ == 'fokus' and t - c0 < .16: inde = 18 * (1 - (t - c0) / .16); r = max(r, 44)
    if ind_ == 'whip' and t - c0 < .11: w = 1 - (t - c0) / .11
    if ind_ == 'blink' and t - c0 < .10: dk = (t - c0 + .02) / .12
    if n:
        d = n[0] - t
        if n[2] == 'fokus' and d < .13: inde = 18 * (1 - d / .13)
        if n[2] == 'whip' and d < .09: w = -(1 - d / .09)
        if n[2] == 'blink' and d < .09: dk = max(0, d / .09)
        if n[2] == 'foer' and d < min(.20, .17 * (n[0] - c0)): Sg, o2 = verden(i + 1, t); to_, to2 = o2.get('tone') or GROEN, o2.get('tone2')
    B = o.get('bag'); B = S if B is None else B
    if t > 54.75: k = tr(t, 54.75, 55.17); S2, o2 = bane(t - T); Sg = Sg * (1 - k) + S2 * k; B = B * (1 - k) + S2 * k * .95 / o['moerk']; inde = max(inde, 10 * math.sin(math.pi * k)); to_ = tuple(tuple(a + (b - a) * k for a, b in zip(p, q)) for p, q in zip(KLAR, GROEN)); r = 44 + 26 * math.sin(math.pi * k)
    if inde: Sg = sloer(Sg, inde)
    if w: k = np.zeros((1, 2 * int(150 * abs(w)) + 1), f32) + 1; k /= k.size; f = lambda I: cv2.resize(cv2.filter2D(cv2.resize(np.roll(I, int(-260 * w), 1), (W // 4, H // 4), interpolation=cv2.INTER_AREA), -1, k[:, ::4] / k[:, ::4].sum()), (W, H)); Sg = Sg * (1 - abs(w)) + f(Sg) * abs(w); B = B * (1 - abs(w)) + f(B) * abs(w)
    f = o.get('fokus', 0); y = np.linspace(0, 1, H, dtype=f32)[:, None, None]; I = sloer(B, r) * (bl_(o.get('moerk', .75), 1., f) * (1 - (.42 - .2 * f) * np.clip(1 - y / .42, 0, 1))); ro = o.get('roeg', 1.) * (1 - .8 * f); tl = float(I[220:700:20, 100:980:20].mean()); I = I * (1 - (1 - min(1., .165 / max(tl, 1e-3))) * np.clip((1000 - y * H) / 340, 0, 1)); lum = .05 + .5 * float(I[::40, ::40].mean()); I = I * (1 - .10 * ro) + (tynd(t) * ro * (.9 * lum + .03))[..., None] * f32((.80, .95, 1.10)) + .006 * ro
    if o.get('stor') is not None and o['stor'] > 0: st = roeg_lag(o['stor']) * o.get('stor_k', 1.); I = I * (1 - .92 * st)[..., None] + (st * .34)[..., None] * f32((.86, .97, 1.08))
    va = 1 - tr(t, 41.40, 41.72) if 41.34 <= t < 42.7 else 1.
    if va > 0:
        J = I if va == 1 else I.copy(); P = pose(t); Q = pose(min(t + 1 / 60., T - .001)); fart = math.hypot(P['x'] - Q['x'], P['y'] - Q['y']) + abs(P['s'] - Q['s']) * 40 + abs(P['roll'] - Q['roll']) * (5 if abs(P['roll'] - Q['roll']) < 90 else 0); m = int(np.clip(fart / 12, 1, 6)); dg = o.get('dug', 0); sol = .02 * math.sin(2 * math.pi * t / T * 8) + .10 * math.exp(-((t - 1.285) % 2.4) * 2.2) + o.get('sol', 0); U = 0; Sl = cv2.resize(I, (54, 96), interpolation=cv2.INTER_AREA)
        for j in range(m):
            q = {k: P[k] + (Q[k] - P[k]) * j / m for k in P}; U = U + saet(J.copy() if m > 1 else J, Sg, q, t, tone=tuple(f32(z) * dk for z in to_), tone2=None if to2 is None else tuple(f32(z) * dk for z in to2), sol=sol, S=Sl, dug=(dg, dg * .94) if dg else None)
        J = U / m; I = J if va == 1 else I * (1 - va) + J * va
    if o.get('draaber') is not None: I = _draaber(I, o['draaber'])
    if 41.36 < t < 42.7: a = tr(t, 41.38, 41.6) * (1 - tr(t, 41.8, 42.5)); b = tr(t, 42.45, 42.7); st = roeg_lag(1.0 + (t - 41.36) * 2.6) * a + roeg_lag(2.6) * b; I = I * (1 - .80 * st)[..., None] + (st * .36)[..., None] * f32((.86, .97, 1.08))
    if o.get('foran', 0) > 0: st = roeg_lag(o['stor'] * .8 + .3) * o['foran']; I = I * (1 - .6 * st)[..., None] + (st * .30)[..., None] * f32((.86, .97, 1.08))
    if o.get('foran_fn'): I = o['foran_fn'](I)
    return I
NOTE = 'POV: du låner Benny Jamz’ pilotbriller'
def billede(n):
    t = (n % N) / 30.; I = scene(t); I = tekst.paa(I, t); I = fremkald(I, t, 1.12, gloed=.11, graense=.80, korn=.026, vig=.62, maet=1.04); I = maerkat(I, NOTE, t, 4.0, 1486, .15); I = vandmaerke(I); return (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1] == 'stil':
        for n in map(int, sys.argv[3:]): cv2.imwrite(f'{sys.argv[2]}{n:04d}.png', cv2.resize(billede(n), (270, 480), interpolation=cv2.INTER_AREA))
    elif sys.argv[1] == 'del':
        a, b, u = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-threads', '2', u], stdin=subprocess.PIPE)
        for n in range(a, b): p.stdin.write(billede(n).tobytes())
        p.stdin.close(); p.wait()

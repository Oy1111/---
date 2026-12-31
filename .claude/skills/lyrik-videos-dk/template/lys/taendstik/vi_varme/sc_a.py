"""scene 1-6: sengen, det koger, dansen, øjnene, de ting du gjorde, mit ord"""
from vv import *
from vv import _lys_i, _tf, _sk, _np, _n
FOD = 1580.
@functools.lru_cache(1)
def _scene(): return Scene(yf=FOD)
@functools.lru_cache(1)
def _dyne():
    q = lin(cv2.imread(f'{HENT}/t/gingham_check_diff.jpg'))[..., ::-1]; q = cv2.resize(q, (760, 760), interpolation=cv2.INTER_AREA); q = np.tile(q, (2, 1, 1))[:1100, 40:40 + 652]; g = q @ F((.3, .59, .11)); m = np.clip((g - .03) / .55, 0, 1)[..., None]; return (F((.030, .115, .135)) * (1 - m) + F((.72, .66, .56)) * m).astype(f32), stoej(652, 1100, 210, 5, 4), stoej(652, 1100, 7, 6, 2)
def etiket_paa(L, cx, cy, h, lys=1., T=None): w = h * 800 / 1240; return plade(L, T if T is not None else etiket_tryk(), [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], lys)
def s1(t):
    """NÅR VI LÆG' OS I SENG: æsken åbnes, og skuffen er en seng"""
    z = mk(t, (.0, 1.0), (.75, 0.)); op = ind(d_(t, .02, .62)) ** .8; ly = [LOFT(1.15, 180, 420)]; L = oppe(bord(), ly, [(_kasse()[0], 60)], slor=16)
    X0, Y0, w, h = 200, 700, 680, 990; A, B, sk = _kasse(); L = L * (1 - A[..., None]) + B * A[..., None] * felt(ly, 0, amb=(.02, .028, .034), k=1.)
    g = d_(t, 1.60, 1.70); g2 = d_(t, 2.04, 2.14); na = 78 * ud(g) * .55 + 78 * .45 * ud(g2) ; vi = math.sin((t - 1.5) * 21) * 5 * d_(t, 1.6, 1.75) * (1 - .5 * d_(t, 2.2, 2.6)); hx, sx = 648 - na + vi, 432 + na * 1. + vi
    P1, P2 = [(690, 1650), (hx + 22, 1250), (hx, 905)], [(400, 1650), (sx - 22, 1250), (sx, 905)]; bl = [lampe(540, 890, 60, styrke=1.6 * (math.exp(-5 * max(0, t - 1.66)) * (t > 1.66) + 1.4 * math.exp(-3.5 * max(0, t - 2.14)) * (t > 2.14)), fald=260)]; al = ly + bl; sg = np.zeros((H, W), f32); D = np.zeros((1, 1, 3), f32)
    for P, f in ((P1, BLAA), (P2, ROED)): stik(np.zeros((H, W, 3), f32), P, 64, al, skyg=sg, kun_a=True)
    L *= kast(sg, 180, 420, 950, 34, 9, .75)[..., None]; han(L, P1, 64, al, phi=.8); hun(L, P2, 64, al, phi=.7)
    k = mk(t, (.62, 0.), (1.10, 1.)); k += .02 * math.sin(26 * (t - 1.12)) * math.exp(-9 * (t - 1.12)) if t > 1.12 else 0; top = int(1676 - (1676 - 1065) * k)
    if top < 1670:
        Q, n1, n2 = _dyne(); hh = 1676 - top; yy = np.arange(hh, dtype=f32)[:, None] + top; xx = np.arange(652, dtype=f32)[None] + 214; f = (yy - 905) / 745; bu = 0.
        for P in (P1, P2): bx = np.interp(np.arange(hh) + top, [905, 1250, 1650], [P[2][0], P[1][0], P[0][0]])[:, None]; bu = bu + 40 * np.exp(-((xx - bx) / 62) ** 2)
        hj = (bu + 34 * n1[:hh] + 14 * np.exp(-(yy - top) / 9)).astype(f32); hj = cv2.GaussianBlur(hj, (0, 0), 3); gx = cv2.Sobel(hj, cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(hj, cv2.CV_32F, 0, 1, ksize=3) / 8; iz = 1 / np.sqrt(gx * gx + gy * gy + .30); lx, lyy, lz = -.52, -.62, .58; sh = np.clip((-gx * lx * .8 - gy * lyy * .8 + .62 * lz) * iz, 0.05, 1.4); E = (sh * 1.05)[..., None] * F((1, .76, .54)) + F((.035, .045, .05)); 
        for l in bl: E = E + ((l[6] ** 2 * .4 / ((xx - l[0]) ** 2 + (yy - l[1]) ** 2 + 90 ** 2)))[..., None] * F(l[3:6])
        U = L[top - 34:top, 214:866]; U *= np.linspace(1, .45, 34, dtype=f32)[:, None, None]; L[top:1676, 214:866] = Q[:hh] * E * (.86 + .22 * n2[:hh, :, None])
    for a, r, i in ((t - 1.66, 60, 1), (t - 2.14, 105, 2)):
        if 0 <= a < 1: blus(L, 540, 895, r, a, i); gnister(L, 540, 895, a, 40 + 30 * i, 600 + 250 * i, i, 500, .5)
    if t > 2.14: flamme(L, 540, 905, 190 * ud((t - 2.14) / .15), t, 4); skaer(L, 540, 850, 170, .25)
    L = zoom(L, 1 + .9 * z * .28, 540, 1180)
    if op < 1: etiket_paa(L, 540, 960 - 2150 * op, 1980 - 420 * (1 - z) * .6, 1.05)
    return L
@functools.lru_cache(1)
def _kasse():
    """skuffen: pap med kanter, pude og skygge fra væggene"""
    X0, Y0, w, h = 200, 700, 680, 990; A = np.zeros((H, W), f32); B = np.zeros((H, W, 3), f32); A[Y0:Y0 + h, X0:X0 + w] = 1; B[Y0:Y0 + h, X0:X0 + w] = pap(w, h, 3, (.60, .50, .37)); v = 14; ix, iy = X0 + v, Y0 + v; iw, ih = w - 2 * v, h - 2 * v; X, Y = gitter(iw, ih); d = np.minimum(np.minimum(X, iw - X), np.minimum(Y, ih - Y)); ao = .42 + .58 * np.clip(d / 90, 0, 1) ** .6; sk = 1 - .6 * np.clip(1 - np.minimum(X / 60, Y / 75), 0, 1) ** .7
    B[iy:iy + ih, ix:ix + iw] = pap(iw, ih, 7, (.50, .42, .31)) * (ao * sk)[..., None]
    pu = lin(cv2.imread(f'{HENT}/t/rough_linen_diff.jpg'))[..., ::-1]; pw, ph = 580, 230; pu = cv2.resize(pu, (900, 900), interpolation=cv2.INTER_AREA)[:ph, :pw]; g = pu.mean(2, keepdims=True); pu = g / g.mean() * F((.74, .68, .58)); X, Y = gitter(pw, ph); u, vv = np.abs(X / pw * 2 - 1), np.abs(Y / ph * 2 - 1); m = np.clip((1.02 - (u ** 6 + vv ** 5) ** (1 / 5.5)) * 60, 0, 1); hj = 46 * np.power(np.clip(1 - u ** 4, 0, 1) * np.clip(1 - vv ** 3, 0, 1), .5); hj = hj - 15 * (np.exp(-((X - 178) / 60) ** 2 - ((Y - 100) / 60) ** 2) + np.exp(-((X - 402) / 60) ** 2 - ((Y - 100) / 60) ** 2)) + 10 * stoej(pw, ph, 90, 3, 3); hj = cv2.GaussianBlur(hj.astype(f32), (0, 0), 3); gx = cv2.Sobel(hj, cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(hj, cv2.CV_32F, 0, 1, ksize=3) / 8; s = np.clip((gx * .5 + gy * .6 + .62) / np.sqrt(gx * gx + gy * gy + .7), .1, 1.5)
    px, py = 540 - pw // 2, 782; U = B[py - 20:py + ph + 40, px - 20:px + pw + 40]; ms = np.zeros(U.shape[:2], f32); ms[20:20 + ph, 20:20 + pw] = m; ms = cv2.GaussianBlur(np.roll(ms, (14, 12), (0, 1)), (0, 0), 12); U *= (1 - .65 * ms)[..., None]; U = B[py:py + ph, px:px + pw]; U[:] = U * (1 - m[..., None]) + pu * (s * m)[..., None] * 1.02; return A, B, None
def _svag(L): return cv2.resize(cv2.GaussianBlur(cv2.resize(L, (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 5), (W, H), interpolation=cv2.INTER_CUBIC)
@functools.lru_cache(1)
def _s1fast(): return _svag(s1(2.70))
def s2(t):
    """DET' KOGENDE HERIND': termometeret glider ind midt i billedet (tegnes i samlet.py). Bagved går sengen ud af fokus, og så kommer dansen"""
    f = blod(d_(t, 2.32, 2.70)); k = blod(d_(t, 3.5, 4.35)); a = _s1fast() if f >= 1 else bloed(s1(t), 20 * f) if f < .9 else _svag(s1(t)); a = a * mix(1, .50 + .20 * flak(t), f)
    if k > 0: b = s3(max(t, 3.6)); a = a * (1 - k) + bloed(b, 22 * (1 - .4 * k)) * k
    v = np.clip((np.arange(H) - 500) / 900., 0, 1)[:, None, None]; varm = blod(d_(t, 2.6, 3.8)) * (1 - blod(d_(t, 4.05, 4.4))); a = a * (1 - .35 * varm) + v * F((.055, .012, .005)) * varm * (.8 + .2 * hop(t))
    for i in range(3): roeg(a, 380 + 160 * i, 1960, t, 2.5 + .1 * i, k=.55 * varm, hoej=1500, fart=900, seed=11 + i, farve=(.42, .36, .32), bred=1.6)
    return a
def s2b(t): return bloed(s3(t), 13.2 * (1 - blod(d_(t, 4.42, 4.8))))
def s3(t):
    """DEN MÅDE HUN BEVÆG' SIG, DET FREMMER NATUREN: hun danser, og han springer ud"""
    S = _scene(); b = 58; fa = 2 * math.pi * (t - EN) / (SLAG * 2); am = mk(t, (4.4, .35), (5.1, 1.)); A = lige(395 + 26 * math.sin(fa * .5) * am, FOD, 3 * math.sin(fa) * am, 610, 16 * math.sin(fa + .6) * am, 18, 34 * math.sin(fa) * am); B = lige(715, FOD, -1 + 1.5 * math.sin(fa * .5), 610, -5 - 5 * d_(t, 5.8, 6.2)); vi = -.22 * math.cos(fa) * am; ly = [ild_i(A[-1], b, 250, styrke=1.5 * flak(t), fald=310)]
    L = S.rum(t, ly, skygger=[(A[0][0], b, 600), (715, b, 600)]); 
    for i, (f, sd, r, st) in enumerate(((.30, 1, 62, 150), (.42, -1, -58, 170), (.55, 1, 52, 185), (.66, -1, -50, 160), (.78, 1, 44, 150), (.86, -1, -38, 120))):
        k = fjed(t, 5.93 + .055 * i, .30, 2.4)
        if k <= 0: continue
        j = int(f * (len(B) - 1)); q = np.array(B[j]); a = math.radians(r + 5 * math.sin(4 * t + i)); l = 54 * min(k, 1); e = q + (math.sin(a) * l, -math.cos(a) * l); stik(L, [tuple(q), tuple(e)], 7, ly, hov=0, trae=(.20, .24, .06), seed=60 + i); bi, ma = blade()[i % 6]; z = st * k / bi.shape[0]
        if z <= .02: continue
        M = cv2.getRotationMatrix2D((bi.shape[1] / 2, bi.shape[0]), -(r * 1.05 + 8 * math.sin(5 * t + i)), z); n = int(st * 2.6); M[:, 2] += (n / 2 - bi.shape[1] / 2, n / 2 - bi.shape[0]); c = cv2.warpAffine(bi, M, (n, n), flags=cv2.INTER_AREA); m = cv2.warpAffine(ma, M, (n, n), flags=cv2.INTER_AREA); m = np.clip((m - .3) / .5, 0, 1); lv = _lys_i(ly, e[0], e[1]) * .85 + F((.03, .06, .06)); laeg(L, c * lv, m, e[0] - n / 2, e[1] - n / 2)
    han(L, B, b, ly); hun(L, A, b, ly); flamme(L, A[-1][0], A[-1][1] - 12, 250, t, 1, vind=vi); skaer(L, A[-1][0], A[-1][1] - 90, 180, .22); return S.genskin(L)
def s4(t):
    """KUN KIGGER MIG I ØJNENE: hun står med ild foran etiketten og lyser ham i øjnene"""
    k = blod(d_(t, 6.80, 7.46)); h = mix(1300, 2330, k) * (1 + .03 * max(0, t - 7.5)); cy = mix(1180, 1130 + h * (.5 - 745 / 1240), k); cx = mix(560, 625 - h * (473 - 400) / 1240, k); sv = blod(d_(t, 7.75, 7.98)); x = mk(t, (6.7, 125), (7.5, 160), (7.95, 205), (8.9, 225)); b = 96; A = lige(x - 60, 1990, 4 + 3 * math.sin(t * 3), 890, 8 * math.sin(t * 2.2), 8); hh = 330 + 150 * sv; ly = [lampe(A[-1][0] + 60, A[-1][1] - hh * .45, 210, styrke=(2.1 + .8 * sv) * flak(t), fald=560)]
    L = np.zeros((H, W, 3), f32) + F((.004, .010, .012)); E = felt(ly, 0, amb=(.10, .13, .14)); sg = np.zeros((H, W), f32); stik(L, A, b, ly, kun_a=True, skyg=sg); E *= kast(sg, ly[0][0], ly[0][1], 210, 90, 30, .6)[..., None]; m = etiket_paa(L, cx, cy, h, E); L *= (1 - k * np.clip((330 - np.arange(H)) / 130., 0, .93))[:, None, None]; 
    X, Y = gitter(); d = ((X - A[-1][0] - 90) / 210) ** 2 + ((Y - A[-1][1] + hh * .5) / 330) ** 2; L += (np.exp(-d) * .10 * m)[..., None] * F(FLAMMELYS); ly2 = [lampe(A[-1][0], A[-1][1] - hh * .42, 80, styrke=1.5 * flak(t), fald=330)]; hun(L, A, b, ly2, slor=2.2); flamme(L, A[-1][0], A[-1][1] - 20, hh, t, 1, slor=2.0, vind=.10 * sv); skaer(L, A[-1][0], A[-1][1] - 130, 260, .20); return L
@functools.lru_cache(1)
def _bunke():
    r = R_(12); U = []
    for i in range(34):
        k = i / 34; y = FOD - 10 - 190 * k ** 1.1 + r.uniform(-14, 14); br = 300 * (1 - .72 * k); x = 800 + r.uniform(-1, 1) * br; v = r.choice([-1, 1]) * r.uniform(62, 100); U.append((x, y, v, r.uniform(300, 400), r.uniform(-70, 70), r.uniform(.45, 1.02), r.random() < .3, i))
    return U
def s5(t):
    """KED AF DE TING, SOM DU GJORDE: en bunke udbrændte tændstikker, og han hænger med hovedet"""
    S = _scene(); b = 56; k = ud(d_(t, 9.40, 9.75)); A = lige(190, FOD, 3 + 2 * math.sin(t * 2.5), 640, 6); B = lige(455, FOD, 2 + 3 * k, 600, 6 + 104 * k, 22); ly = [ild_i(A[-1], b, 230, styrke=1.35 * flak(t), fald=330), lampe(1000, 560, 330, (.35, .62, .72), .42, 620)]; L = S.rum(t, ly[:1], skygger=[(190, b, 600), (455, b, 560), (800, 420, 170)])
    for (x, y, v, l, bu, br, gl, i) in _bunke(): q = math.radians(v); P = lige(x - math.sin(q) * l / 2, y, v, l, bu, 9); P = [(p[0], p[1] - (P[len(P) // 2][1] - y)) for p in P]; stik(L, P, 32, ly, seed=i + 100, braendt=l * br, gloed=(.55 + .35 * st1(t, i, .8)) * gl, hoedt=1, phi=.3 + (i * .37) % .9, spids=0)
    f = d_(t, 10.10, 10.52); a = t - 10.52
    if f > 0: y = mix(560, 1385, f * f) + (10 * math.exp(-9 * a) * math.sin(30 * a) if a > 0 else 0); v = mix(-160, 78, f) + (6 * math.exp(-8 * a) * math.sin(26 * a) if a > 0 else 0); P = lige(0, 0, v, 380, 40, 9); m = P[4]; P = [(p[0] - m[0] + 760, p[1] - m[1] + y) for p in P]; stik(L, P, 34, ly, seed=77, braendt=330, gloed=1, hoedt=1); gnister(L, 760, 1400, a, 46, 520, 5, 700, .6, -1.57, 2.6)
    roeg(L, 800, 1390, t, 5, k=.5, seed=8, hoej=760, fart=230); han(L, B, b, ly); hun(L, A, b, ly); flamme(L, A[-1][0], A[-1][1] - 12, 230, t, 2); skaer(L, A[-1][0], A[-1][1] - 90, 170, .2); return S.genskin(L)
# O R D
_O = [((190, 1240), (190, 1010)), ((190, 960), (190, 760)), ((226, 748), (352, 748)), ((388, 760), (388, 990)), ((388, 1040), (388, 1240)), ((352, 1262), (226, 1262))]
_R = [((470, 1266), (470, 1020)), ((470, 990), (470, 760)), ((500, 748), (640, 748)), ((676, 768), (676, 960)), ((650, 1000), (506, 1000)), ((540, 1030), (672, 1262))]
_D = [((760, 1266), (760, 1020)), ((760, 990), (760, 760)), ((792, 748), (896, 772)), ((936, 812), (936, 1000)), ((936, 1040), (930, 1210)), ((900, 1246), (792, 1264))]
ORD_ = [(p, q, i) for i, (p, q) in enumerate(_O + _R + _D)]; BLOEDE = 12.62
def s6(t):
    """MIT ORD: han lægger ordet af tændstikker, og det tager ild på ordet"""
    M = bord(1.1, .13, .4); ta = lambda i: 10.98 + i * .088; al = [LOFT(1.05 - .45 * d_(t, 12.6, 12.9), 220, 260)]; bl = [t - BLOEDE - .018 * ((i * 7) % 18) for *_, i in ORD_]; fl = lambda a: 0 if a < 0 else (min(1, a / .1) * (1 + 1.1 * math.exp(-7 * a)))
    for (cx, js) in ((290, range(0, 6)), (570, range(6, 12)), (850, range(12, 18))):
        k = sum(fl(bl[j]) for j in js) / 6
        if k > 0: al.append(lampe(cx, 930, 150, styrke=.95 * k * flak(t, cx), fald=300))
    lig, fald = np.zeros((H, W), f32), []; D = np.zeros((4, 4, 3), f32); pos = []
    for p, q, i in ORD_:
        a = t - ta(i)
        if a < -.16: pos.append(None); continue
        k = kl((a + .16) / .16); h = 420 * (1 - k * k) + 26; z = 950 / max(950 - h * 1.1, 200); r = (1 - k) * (50 if i % 2 else -60); c = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); ra = math.radians(r); f = lambda u: ((math.cos(ra) * (u[0] - c[0]) - math.sin(ra) * (u[1] - c[1])) * z + c[0], (math.sin(ra) * (u[0] - c[0]) + math.cos(ra) * (u[1] - c[1])) * z + c[1] - (1 - k) * 120); pos.append((f(p), f(q), h, z))
        if h < 40: stik(np.empty((H, W, 0), f32), [f(p), f(q)], 44, (), kun_a=True, skyg=lig)
        else: m = np.zeros((H, W), f32); stik(np.empty((H, W, 0), f32), [f(p), f(q)], 44 * z, (), kun_a=True, skyg=m); fald.append((m, h))
    L = oppe(M, al, [(lig, 28)] + fald)
    for (p, q, i), u in zip(ORD_, pos):
        if u is None: continue
        a = bl[i]; stik(L, [u[0], u[1]], 44 * u[3], al, seed=i, hoved=BLAA if i % 3 else ROED, phi=.25 + (i * .29) % 1., braendt=kl(a / .8) * 150 if a > 0 else 0, gloed=1. if a > 0 else 0, hoedt=kl(a / .3), slor=min(9, (u[2] - 26) / 40))
    for (p, q, i), u in zip(ORD_, pos):
        a = bl[i]
        if a > 0 and u: blus(L, u[1][0], u[1][1], 46, a, i); flamme(L, u[1][0], u[1][1] + 6, 170 * min(1, a / .12), t, i, vind=.06 * st1(t, i))
    gnister(L, 540, 1000, t - BLOEDE, 110, 1000, 4, 300, .55); return L

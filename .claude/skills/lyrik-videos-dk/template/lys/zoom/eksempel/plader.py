"""Fladerne, alt i videoen er trykt på. python3 plader.py [navne]. Scenens mål er 1080x1920 med kant udenom; tallene er plads og størrelse i de rigtige fotos"""
import os, sys, json, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from tryk import *
HEL = (-580, -170, 1660, 2090)          # flader, der skal kunne ses gennem et rundt hul (radius 1110 om midten)
def geo():
    U = []
    for f in json.load(open(H + 'ne.json'))['features']:
        if f['properties']['ADM0_A3'] not in ('DNK', 'DEU'): continue
        g = f['geometry']; U += [np.float64(r[0]) for r in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]) if (np.float64(r[0])[:, 1].max() > 54.0 and np.float64(r[0])[:, 0].max() > 7 and np.float64(r[0])[:, 0].min() < 16 and np.float64(r[0])[:, 1].min() < 58.4)]
    return U
KM = 3.02          # billedpunkter pr. km på danmarkskortet
def dk(lon, lat): return 560 + (np.asarray(lon) - 10.2) * 111.32 * math.cos(math.radians(56.2)) * KM, 1090 - (np.asarray(lat) - 56.15) * 111.2 * KM
OLON, OLAT, OM = 10.2062, 56.1553, 1.95
def aar(p, om=OM, x0=540, y0=960, drej=True):
    """bykortet: å'en løber oppefra og ned, så den gule stribe fra vejen fortsætter i den"""
    p = np.float64(p); x = (p[..., 0] - OLON) * 111320 * math.cos(math.radians(OLAT)); y = (p[..., 1] - OLAT) * 111200
    return np.stack([x0 + om * y, y0 + om * x], -1) if drej else np.stack([x0 + om * x, y0 - om * y], -1)
def osm(): return json.load(open(H + 'osm.json'))
def bykort(l, om, x0, y0, drej, tyk=1., k=.95):
    D = osm(); A = np.zeros((l.h, l.w), np.uint8); B = A.copy(); V = A.copy(); T = lambda p: np.round((aar(p, om, x0, y0, drej) - l.b[:2]) * Q * 16).astype(np.int32)
    for p in D['hus']:
        if len(p) > 3: cv2.fillPoly(B, [T(p)], 255, cv2.LINE_AA, 4)
    for _, _, p in D['vand']:
        if len(p) > 3: cv2.fillPoly(V, [T(p)], 255, cv2.LINE_AA, 4)
    for h, n, p in D['vej']:
        b = {'primary': 5, 'secondary': 5, 'tertiary': 4, 'residential': 3, 'unclassified': 3, 'living_street': 3, 'pedestrian': 3}.get(h, 0)
        if b: cv2.polylines(A, [T(p)], False, 255, max(1, round(b * Q * tyk)), cv2.LINE_AA, 4)
    a, b, v = (q.astype(f32) / 255 for q in (A, B, V)); kant = np.clip(cv2.GaussianBlur(b, (0, 0), .9 * Q) * 2, 0, 1) - cv2.erode(b, np.ones((3, 3)), iterations=1); return a, b, np.clip(kant, 0, 1), v
def kort():
    l = Lag(*HEL); l.lin(k=.15); X, Y = l.gitter(); L = [np.stack(dk(p[:, 0], p[:, 1]), -1) for p in geo()]; m = form(l, L, .5); bl = cv2.GaussianBlur(m, (0, 0), 9 * Q)
    hav = (1 - m) * np.clip(bl * 2.4, 0, 1) ** 1.2; bol = .5 + .5 * np.sin((Y + 5 * np.sin(X / 23)) * 2 * np.pi / 11); l.kb += hav * (.16 + .42 * (bol > .62)); kant = np.clip(cv2.dilate(m, np.ones((3, 3))) - cv2.erode(m, np.ones((3, 3))), 0, 1); l.kb += .95 * cv2.GaussianBlur(kant, (0, 0), .8)
    jy = m * sigm(dk(10.95, 56)[0] - X, -30, 10) * sigm(Y, 480, 520); dkm = form(l, [p for p in L if p[:, 1].min() < 1540], .5) * (Y < dk(9, 54.82)[1]); l.ky += .95 * m * (X < dk(10.98, 56)[0]) * (Y < dk(9, 54.83)[1] - 6 + 5 * np.sin(X / 40)) * (1 - .5 * m * ((X > dk(9.72, 55)[0]) & (Y > dk(9, 55.62)[1]) & (Y < dk(9, 55.0)[1]) & (X > dk(9.80, 55)[0]))); l.gem('kort', 3)
def plade():
    """pladen og dens gule omslag. Rillerne er rigtige cirkler, glansen kommer i filmen"""
    l = Lag(*HEL); X, Y = l.gitter(); l.ky[:] = 1.; l.kb += .06 * stoej(l.w, l.h, 500, 4)
    r = np.hypot(X - 540, Y - 1150); m = np.clip((476 - r) * Q + .5, 0, 1); l.kb += .75 * cv2.GaussianBlur(cv2.warpAffine(m, f32([[1, 0, 16 * Q], [0, 1, 26 * Q]]), (l.w, l.h)), (0, 0), 20 * Q) * (1 - m)
    ril = .5 + .5 * np.sin(r * 2 * np.pi / 3.1); spor = np.zeros_like(r)
    for a in (246, 322, 391): spor = np.maximum(spor, np.exp(-((r - a) / 3.4) ** 2))
    k = 1.42 - .46 * ril * (1 - spor) * (r > 186) + .1 * (stoej(l.w, l.h, 60, 8) - .5) - .34 * np.exp(-((r - 471) / 3.2) ** 2) - .15 * spor; l.kb = l.kb * (1 - m) + m * k; l.ky *= 1 - m; l.gem('plade', 5)
def foto(navn, k, ox, oy, b=(-60, -60, 1140, 1980), **kw): l = Lag(*b); g = l.warp(graa(H + navn), k, ox, oy); return l, g
def ur():
    l = Lag(*HEL); k = 3.; g = l.warp(graa(H + 'ur.jpg'), k, 540 - 330 * k, 1200 - 384 * k); X, Y = l.gitter(); g = g + .10 * (g - cv2.GaussianBlur(g, (0, 0), 6 * Q)) * 6; l.kb = raster(blaek(g, 1.25, -.07, 1.25), 8.5, .8); r = np.hypot(X - 540, Y - 1196); m = np.clip((290 - r) * Q, 0, 1); l.kb *= 1 - m; l.kb += m * .10 * sigm(r, 250, 292)
    l.ky += .0; l.gem('ur', 7)
def dollar():
    b = (-520, -320, 1600, 2240); l = Lag(*b); X, Y = l.gitter(); g = l.warp(graa(H + 'gade.jpg'), 1.9, 540 - 480 * 1.9, -140); g = np.where(Y > 2100, g, g); l.kb = raster(blaek(g, 1.0, -.20, 1.5, .9), 8, .7); P = revet(-300, 800, 1420, 1990, 4, 12, 18); m = form(l, P, .5); l.kb = l.kb * skyg(m, 8, 16, 14, -.8) if False else l.kb + .5 * (1 - skyg(m, 8, 18, 16, 1.)); k = 1.95; g = l.warp(graa(H + 'dollar.jpg'), k, 400 - 385 * k, 1330 - 265 * k)
    g = np.clip(g + 1.6 * (g - cv2.GaussianBlur(g, (0, 0), 3.2 * Q)), 0, 1); kd = blaek(np.clip((g - .12) / .62, 0, 1), 1.25, .06, 1.3); kant = np.clip(form(l, revet(-306, 794, 1426, 1996, 4, 12, 18), .5) - m, 0, 1); l.kb = l.kb * (1 - np.clip(m + kant, 0, 1)) + m * raster(kd, 6.5, .45); l.ky = m * .30; l.gem('dollar', 9)
def rister():
    b = (-60, -60, 1140, 1980); l = Lag(*b); k = 1.46; X, Y = l.gitter(); ox, oy = 560 - 449 * k, 1290 - 396 * k; g0 = graa(H + 'rister.jpg'); g = g0.copy(); g[230:372, 318:580] = np.linspace(g0[300, 312], g0[300, 584], 262)[None]; g[352:398, 318:580] = cv2.GaussianBlur(np.tile(g0[352:398, 262:318], (1, 5))[:, :262], (0, 0), 1.5)
    g = l.warp(g, k, ox, oy); y1 = oy + 636 * k; q = np.clip((Y - (y1 - 220)) / 1, 0, None); ned = l.warp(g0, k, ox, oy + 9999); src = np.where(Y > y1 - 4, 0, g); ræk = src[int((y1 - 10 - b[1]) * Q)]; g = np.where(Y > y1 - 6, ræk[None], g)
    X0, X1 = ox + 184 * k, ox + 812 * k; krop = form(l, f32([(X0 + 12, oy + 372 * k), (X0 + 26, oy + 362 * k), (X1 - 26, oy + 362 * k), (X1 - 8, oy + 400 * k), (X1 - 4, oy + 440 * k), (ox + 852 * k, oy + 446 * k), (ox + 858 * k, oy + 484 * k), (X1 - 2, oy + 488 * k), (X1 + 4, 2100), (X0 - 8, 2100), (X0 - 2, oy + 430 * k)]), 1.2)
    kb = blaek(g, 1.55, -.02, 1.3); l.kb = raster(kb * krop + (1 - krop) * .05 * stoej(l.w, l.h, 700, 3), 8, .75); l.ky = 1 - krop; l.kb += (1 - krop) * .28 * (1 - skyg(krop, 26, 10, 34, 1.)); l.gem('rister', 11)
    f = Lag(*b); f.kb, f.ky = l.kb.copy(), l.ky.copy(); X, Y = f.gitter(); a = krop * sigm(Y, 1296, 1301); f.gem('rister_for', 11, alfa=a)          # fronten, som brødet går ned bag
    s = Lag(0, 0, 420, 470); g = cv2.imread(H + 'rister.jpg')[248:392, 330:572]; g = cv2.cvtColor(g, cv2.COLOR_BGR2GRAY).astype(f32) / 255; g = np.vstack([g, g[::-1][4:]]); g = cv2.resize(g, (s.w, s.h), interpolation=cv2.INTER_CUBIC); X, Y = s.gitter(); hj = lambda x, y, r: 0
    P = [];
    for a in np.linspace(0, 2 * np.pi, 160, endpoint=False): c_, s_ = math.cos(a), math.sin(a); n = 5.2; P.append((210 + 196 * np.sign(c_) * abs(c_) ** (2 / n) * (1 + .035 * (s_ < -.5)), 235 + 222 * np.sign(s_) * abs(s_) ** (2 / n)))
    a = form(s, f32(P), .8); sk = np.clip(1 - cv2.erode(a, np.ones((int(15 * Q),) * 2)), 0, 1); sk = cv2.GaussianBlur(sk, (0, 0), 5 * Q); s.kb = raster(blaek(g, 1.3, .10, 1.1) * .6 + .5 * sk * a, 7, .5); s.ky = np.clip(.45 + .5 * sk, 0, 1) * a; s.gem('broed', 12, alfa=a)
def hus():
    """gavlen. Himlen er ternet papir; natten bliver skraveret i filmen"""
    b = (-80, -80, 1160, 2000); l = Lag(*b); l.lin(k=.13); k = 1.9; ox, oy = 540 - 466 * k, 1350 - 506 * k; g0 = graa(H + 'hus.jpg'); g0[385:, 376:556] = g0[385:, 196:376]; g0[616:] = g0[600:601]; g = l.warp(g0, k, ox, oy); X, Y = l.gitter(); P = [(ox + x * k, oy + y * k) for x, y in ((-60, 408), (0, 377), (468, 163), (960, 390), (1020, 416))]; P = f32(P + [(1400, 2200), (-400, 2200)]); m = form(l, P, .7)
    g = np.where(Y > oy + 600 * k, g, g); l.kb = l.kb * (1 - m) + m * raster(blaek(g, 1.15, .02, 1.42), 8, .6); l.kb += (1 - m) * .3 * (1 - skyg(m, 0, -8, 10, 1.)) * 0; l.gem('hus', 13)
    f = Lag(*b); f.kb = l.kb.copy(); f.gem('hus_for', 13, alfa=m)
def vej():
    l = Lag(); k = 2.2; oy = 1240 - 280 * k; ox = 540 - 487 * k; a = cv2.imread(H + 'sko.jpg').astype(f32) / 255; oven = a[66:262]; q = np.vstack([oven[::-1], oven, oven[::-1], a[66:]]); oy -= (len(oven) * 3 - 66) * k; g = cv2.cvtColor(q, cv2.COLOR_BGR2GRAY); gul = np.clip((q[..., 2] - q[..., 0] - .18) * 3.2, 0, 1); G = l.warp(g, k, ox, oy, cv2.BORDER_REFLECT); U = l.warp(gul, k, ox, oy, cv2.BORDER_REFLECT)
    G = np.clip(G * 1.25 + .5 * (G - cv2.GaussianBlur(G, (0, 0), 5)), 0, 1); l.kb = raster(blaek(np.clip(G * 1.25, 0, 1), 1., 0, 1.5, .95) * (1 - U) + U * .22 * (1 - np.clip(G * 1.8, 0, 1)) , 7, .4); X, Y = l.gitter(); s_ = sigm(Y + 9 * np.sin(X / 11), 716, 728); n = np.clip(cv2.GaussianBlur((cv2.dilate(U, np.ones((25, 25))) > .1).astype(f32), (0, 0), 4), 0, 1) * (1 - s_); q_ = raster(blaek(np.clip(G * 1.25, 0, 1), 1., 0, 1.5, .95), 7, .4); l.kb = l.kb * (1 - n) + n * np.roll(q_, int(260 * Q), 1); l.ky = U * s_; l.gem('vej', 15)
def aakort():
    l = Lag(*HEL); X, Y = l.gitter(); a, b, kant, v = bykort(l, OM, 540, 960, True, 1.0); l.lin(k=.10); l.kb += .19 * b * (1 - a) + .62 * kant * (1 - v) + .0 * a; l.kb *= .30 + .70 * sigm(Y, 560, 820); vk = np.clip(cv2.dilate(v, np.ones((5, 5))) - cv2.erode(v, np.ones((3, 3))), 0, 1); bol = .5 + .5 * np.sin((X + 5 * np.sin(Y / 19)) * 2 * np.pi / 10); l.kb = l.kb * (1 - v) + (v * (.45 + .5 * (bol > .5)) + .7 * vk) * sigm(Y, 610, 660); l.gem('aakort', 17)
def maane():
    l = Lag(*HEL); k = 2.02; ox, oy = 540 - 440 * k, 1300 - 300 * k; a = cv2.imread(H + 'kanal.jpg').astype(f32) / 255; g = a.max(2); G = l.warp(g, k, ox, oy, cv2.BORDER_REFLECT); X, Y = l.gitter(); lys = np.clip(l.warp(a[..., 2], k, ox, oy, cv2.BORDER_REFLECT), 0, 1); top = sigm(Y, oy + 20, oy + 330); himmel = .12 + .15 * sigm(Y, 300, 1250); G = np.clip(G ** .8 * 1.35, 0, 1)
    trae = np.clip((np.abs(X - 560) - 330) / 160, 0, 1) * sigm(Y, 900, 1120); G = himmel * (1 - top) + top * np.maximum(G, himmel * (1 - trae) * (1 - sigm(Y, 1180, 1300))); l.kb = raster(blaek(G, 1., 0, 1.5, 1.0), 7.5, .5); l.ky = np.clip((lys - .42) * 1.9, 0, 1) * top; l.gem('maane', 19)
def bar():
    l = Lag(*HEL); k = 2.0; ox, oy = 330 - 365 * k, 1690 - 560 * k; a = cv2.imread(H + 'oel.jpg').astype(f32) / 255; G = l.warp(a.max(2), k, ox, oy, cv2.BORDER_REFLECT); R = l.warp(np.clip((a[..., 2] - a[..., 0]) * 1.5, 0, 1), k, ox, oy, cv2.BORDER_CONSTANT); X, Y = l.gitter(); top = sigm(Y, oy - 40, oy + 190); G = np.clip(G * 1.12, 0, 1); G = G * top + (1 - top) * .16; G *= 1 - .62 * sigm(X, 540, 680) * (1 - sigm(Y, 960, 1120)); l.kb = raster(blaek(G, 1.1, -.02, 1.5), 7.5, .55); gl = form(l, f32([(ox + x * k, oy + y * k) for x, y in ((228, 90), (500, 90), (506, 250), (478, 330), (468, 560), (268, 560), (246, 330), (226, 250))]), 4); l.ky = np.clip(np.clip(R * 1.5, 0, 1) * gl + .0, 0, 1); l.kb *= 1 - .52 * gl * np.clip(R * 1.4, 0, 1); l.gem('bar', 21)
def kalender():
    l = Lag(); X, Y = l.gitter(); l.ky[:] = 1; l.kb += .03 * stoej(l.w, l.h, 40, 6) + .05 * stoej(l.w, l.h, 700, 7); l.gem('vaeg', 23)
    v = cv2.imread(H + 'v3.png').astype(f32) / 255; v2 = cv2.imread(ROD + '/tr/video-02.jpg').astype(f32) / 255
    for n, (a, x0, y0, b_) in enumerate(((None,) * 4, (v2, 440, 90, 400), (v, 468, 76, 400), (None,) * 4)):
        s = Lag(0, 0, 720, 1130); s.kb += .02
        if a is not None: h_ = int(b_ * 640 / 640); u = a[y0:y0 + h_, x0:x0 + b_]; g = cv2.resize(cv2.cvtColor(u, cv2.COLOR_BGR2GRAY), (int(640 * Q), int(640 * Q)), interpolation=cv2.INTER_CUBIC); gu = cv2.resize(gult(u), g.shape[::-1], interpolation=cv2.INTER_LINEAR); i, j = int(40 * Q), int(40 * Q); s.kb[i:i + g.shape[0], j:j + g.shape[1]] = blaek(g, 1.15, .06, 1.35); s.ky[i:i + g.shape[0], j:j + g.shape[1]] = gu; s.kb[i:i + g.shape[0], j:j + g.shape[1]] *= 1 - .55 * gu; s.kb = raster(s.kb, 7, .7)
        s.gem(f'blad{n}', 24 + n)
HJ = lambda n=120: f32([(16 * math.sin(a) ** 3, -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)])
def hjerte():
    l = Lag(); k = 2.05 * .495; a = cv2.rotate(graa(H + 'haender.jpg'), cv2.ROTATE_180); ox, oy = 540 - 505 / .495 * k, 1190 - 305 / .495 * k; G = l.warp(a, k, ox, oy, cv2.BORDER_REFLECT); X, Y = l.gitter(); G = G * (1 - .80 * sigm(-Y, -760, -520)); r = np.hypot((X - 540) / 1.0, (Y - 1190) / 1.); G = np.clip(G * 1.35, 0, 1); l.kb = raster(blaek(G, 1.05, 0, 1.48, 1.0), 7.5, .6); l.gem('haender', 29)
    s = Lag(-330, -320, 330, 320); m = form(s, HJ() * 18.2 + f32((0, -14)), .6); A, B, kant, v = bykort(s, .74, 0, 10, False, .8); s.kb = (.10 * B + .55 * kant) * (1 - v) + v * .85; s.ky[:] = .96; ind = cv2.erode(m, np.ones((int(9 * Q),) * 2)); s.kb = s.kb * ind + .98 * (m - ind); s.gem('hjerte', 30, alfa=m)
def gult(u): return np.clip((u[..., 2] - u[..., 0] - .10) * 7, 0, 1) * np.clip((u[..., 1] - .60) * 11, 0, 1) * np.clip((u[..., 2] - u[..., 1]) * 16 + .35, 0, 1)
KT, TX, TY = 2.5, 690 - 745 * 2.5, 170.          # den store mand: maal, venstre kant og top i det sidste billede
BS, BX, BY = .283, 690., 1497.                  # udsnittet af hans ben, hvor de danser: stoerrelse og midte i det sidste billede
def stor():
    l = Lag(-90, -90, 1170, 2010); l.lin(k=.13); l.gem('papir', 31); U = fri_begge(); v = cv2.imread(H + 'v3.png').astype(f32) / 255
    def fig(navn, x0, y0, x1, y1, k, trin, seed, streg=3.):
        s = Lag(0, 0, (x1 - x0) * k, (y1 - y0) * k); a = U[y0:y1, x0:x1].copy(); a = np.pad(a[2:-2, 2:-2], 2); u = v[y0:y1, x0:x1]; g = cv2.cvtColor(u, cv2.COLOR_BGR2GRAY); G = s.warp(g, k, 0, 0); G = np.clip(G + .8 * (G - cv2.GaussianBlur(G, (0, 0), 2.2 * k)), 0, 1); A = np.clip((cv2.GaussianBlur(s.warp(a, k, 0, 0), (0, 0), .8 * k) - .5) * 1.1 * k + .5, 0, 1); gu = np.clip(s.warp(gult(u), k, 0, 0), 0, 1) * A
        gu = cv2.GaussianBlur(cv2.morphologyEx((gu > .35).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((int(5 * k),) * 2)).astype(f32), (0, 0), 1.2); kb = blaek(np.clip((G - .08) / .70, 0, 1), 1.12, .05, 1.42) * (1 - .40 * gu); n = max(3, int(streg * Q) | 1); kant = A - cv2.erode(A, cv2.getStructuringElement(2, (n, n))); s.kb = raster(kb, trin, .6) * (1 - kant) + 1.15 * kant; s.ky = gu; s.gem(navn, seed, alfa=A, forskudt=2)
    fig('tobias', 636, 98, 846, 616, KT, 7., 33); fig('andreas', 480, 150, 616, 640, 1.02, 4.5, 34, 2.4); fig('ben', 660, 400, 846, 616, KT / BS, 11., 35, 6.)
def fri_begge():
    f = ROD + '/fri.npz'
    if os.path.exists(f): return np.load(f)['a']
    import importlib; rp = importlib.import_module('rapper'); v = cv2.imread(H + 'v3.png'); U = np.zeros((*v.shape[:2],), f32)
    u = v[60:700, 440:1000]; q = rp.fri(cv2.resize(u, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)); q = cv2.resize(q[..., 3], (u.shape[1], u.shape[0]), interpolation=cv2.INTER_AREA).astype(f32) / 255; U[60:700, 440:1000] = q; np.savez_compressed(f, a=U); return U
def ting():
    """månen, båden, jointen og de fem, der bliver til silhuetter"""
    s = Lag(0, 0, 520, 520); g = graa(H + 'maane.jpg'); k = 520 / 800.; G = s.warp(g, k, -80 * k, -86 * k); X, Y = s.gitter(); r = np.hypot(X - 260, Y - 260); G = np.clip(G * 1.55, 0, 1); G = np.maximum(G, .42 * sigm(r, 150, 262)); a = np.clip((248 - r) * Q, 0, 1); s.kb = raster(blaek(G, 1.15, .06, 1.1), 6.5, .5); s.ky[:] = .10; s.gem('maaneskive', 40, alfa=a)
    s = Lag(0, 0, 560, 290); b = cv2.imread(H + 'baad.jpg').astype(f32) / 255; k = 1.03; ox, oy = -352 * k, -322 * k; B = np.stack([s.warp(b[..., i], k, ox, oy) for i in range(3)], -1); a = np.clip((B[..., 2] - B[..., 0] - .22) * 6, 0, 1); a = cv2.GaussianBlur(cv2.morphologyEx((a > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9))).astype(f32), (0, 0), 1.2); g = B[..., 1] * .6 + B[..., 2] * .4; g = (g - .28) / .42; kant = a - cv2.erode(a, np.ones((5, 5))); s.kb = raster(blaek(np.clip(g, 0, 1), 1.25, .22, .95), 6.5, .5) * (1 - kant) + 1.1 * kant; s.ky[:] = .92; s.gem('baad', 41, alfa=a)
    import oppefra; L, a, v_ = None, None, None
    m = json.load(open(os.path.join(S_, 'template', 'ting', 'oppefra', 'maal.json'))); T = os.path.join(S_, 'template', 'ting', 'oppefra', 'joint'); A = cv2.imread(T + '.webp'); al = cv2.imread(T + '-a.webp', 0).astype(f32) / 255; h = al.shape[0]; R = [A[i * h:(i + 1) * h].astype(f32) / 255 for i in range(A.shape[0] // h)]; I = np.clip(sum(w * r for w, r in zip((.55, .55, .25, .15, .1, .1), R)), 0, 1); g = I.mean(2); o = np.clip((I[..., 2] - I[..., 0] - .25) * 4, 0, 1)
    al = al[:, 60:]; g = g[:, 60:]; o = o[:, 60:]; s = Lag(0, 0, 640, 640 * al.shape[0] / al.shape[1]); k = 640 / al.shape[1]; G, A_, O = s.warp(g, k, 0, 0), np.clip(s.warp(al, k, 0, 0), 0, 1), np.clip(s.warp(o, k, 0, 0), 0, 1); A2 = (A_ > .5).astype(f32); kant = A2 - cv2.erode(A2, np.ones((5, 5))); X, Y = s.gitter(); aske = sigm(X, 566, 590); s.kb = raster(blaek(np.clip(G * 1.25, 0, 1), 1.2, .08 - .35 * aske.mean(), 1.2) * (1 - O), 6.5, .5) * (1 - kant) + 1.1 * kant; s.ky = O; s.gem('joint', 42, alfa=A_)
    import importlib; rp = importlib.import_module('rapper'); D = {}; TR = ROD + '/'
    def kontur(a, n): c_, _ = cv2.findContours((cv2.GaussianBlur(a, (0, 0), 1.6) > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q = max(c_, key=cv2.contourArea)[:, 0].astype(f32); D[n] = q[::max(1, len(q) // 260)]
    U = fri_begge(); kontur(cv2.resize(U[98:616, 636:846], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 'stor'); kontur(cv2.resize(U[150:640, 480:616], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 'lille')
    for n, f in (('kasket', 'tr/foto-01.jpg'), ('slips', 'ao/foto-01.jpg')): i = cv2.imread(TR + f); i = cv2.resize(i, (700, int(700 * i.shape[0] / i.shape[1])), interpolation=cv2.INTER_AREA); kontur(rp.fri(i)[..., 3].astype(f32) / 255, n)
    g = graa(H + 'sil.jpg'); a = (cv2.GaussianBlur(g, (0, 0), 2) < .16).astype(f32); a[1140:] = 0; kontur(a[380:1140, 200:760], 'krop'); np.savez(ROD + '/kontur.npz', **D); print({k: v.shape for k, v in D.items()})
if __name__ == '__main__':
    A = [a for a in sys.argv[1:]] or ['kort', 'plade', 'ur', 'dollar', 'rister', 'hus', 'vej', 'aakort', 'maane', 'bar', 'kalender', 'hjerte', 'stor', 'ting']
    for a in A: globals()[a]()

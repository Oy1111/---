"""scene 7-12: verden, uret, baby og smil, kysset, bikinien, hold mig væk, det samme igen"""
from vv import *
from vv import _lys_i, _tf, _sk, _np, _n
from sc_a import _scene, FOD, etiket_paa
@functools.lru_cache(1)
def _land():
    J = json.load(open(f'{KILDE}/ne_110m_land.geojson')); M = np.zeros((720, 1440), np.uint8)
    for f in J['features']:
        g = f['geometry']; 
        for po in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']): cv2.fillPoly(M, [np.round(np.array([[(a + 180) * 4, (90 - b) * 4] for a, b, *_ in po[0]])).astype(np.int32)], 255)
    return M
@functools.lru_cache(4)
def _fib(n): i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = math.pi * (1 + 5 ** .5) * i; return np.stack([np.cos(th) * np.sin(ph), -np.cos(ph), np.sin(th) * np.sin(ph)], 1).astype(np.float64)
@nb.njit(fastmath=True, cache=True)
def _kugler(L, Zb, C, NG, rh, K, EM, LY, amb, N):
    h, w = Zb.shape; nm = N.shape[0]
    for q in range(len(C)):
        cx, cy, cz = C[q]; r = rh[q]; x0 = max(0, int(cx - r - 1)); x1 = min(w, int(cx + r + 2)); y0 = max(0, int(cy - r - 1)); y1 = min(h, int(cy + r + 2)); o1 = (q * 37) % 400; o2 = (q * 91) % 400
        for i in range(y0, y1):
            for j in range(x0, x1):
                dx = (j + .5 - cx) / r; dy = (i + .5 - cy) / r; d2 = dx * dx + dy * dy
                if d2 >= 1.08: continue
                z = math.sqrt(max(0., 1 - d2)); zz = cz + z * r
                if zz <= Zb[i, j]: continue
                a = min(1., (1.04 - math.sqrt(d2)) * r); a = max(0., a); k = N[int(i * 1.6 + o1) % nm, int(j * 1.6 + o2) % nm, 0]; g1 = N[int(i * 1.6 + o1) % nm, int(j * 1.6 + o2) % nm, 3] * .5; g2 = N[int(i * 1.6 + o1) % nm, int(j * 1.6 + o2) % nm, 2] * .5
                nx = dx + g1; ny = dy + g2; nz = z + .1; f = 1 / math.sqrt(nx * nx + ny * ny + nz * nz); nx *= f; ny *= f; nz *= f; ao = min(1., max(.12, .35 + .75 * (nx * NG[q, 0] + ny * NG[q, 1] + nz * NG[q, 2]))); f = .7 + .6 * k; r_ = amb[0]; g_ = amb[1]; b_ = amb[2]; sp = 0.
                for m in range(LY.shape[0]):
                    lx = LY[m, 0] - cx; ly = LY[m, 1] - cy; lz = LY[m, 2] - cz; D = lx * lx + ly * ly + lz * lz; il = 1 / math.sqrt(D); lx *= il; ly *= il; lz *= il; at = LY[m, 6] ** 2 / D; gl = min(1., max(0., (NG[q, 0] * lx + NG[q, 1] * ly + NG[q, 2] * lz) * 1.6 + .25)); nl = max(0., nx * lx + ny * ly + nz * lz) * at * gl; hx = lx; hy = ly; hz = lz + 1; ih = 1 / math.sqrt(hx * hx + hy * hy + hz * hz); s = max(0., (nx * hx + ny * hy + nz * hz) * ih) ** 26 * .34 * at * gl; r_ += nl * LY[m, 3]; g_ += nl * LY[m, 4]; b_ += nl * LY[m, 5]; sp += s
                e = EM[q] * (.35 + 1.1 * (1 - k)); O0 = K[q, 0] * f * r_ * ao + sp + e * 2.6; O1 = K[q, 1] * f * g_ * ao + sp * .8 + e * (.38 + .5 * min(1., e)); O2 = K[q, 2] * f * b_ * ao + sp * .6 + e * (.03 + .13 * min(1., e))
                L[i, j, 0] = L[i, j, 0] * (1 - a) + O0 * a; L[i, j, 1] = L[i, j, 1] * (1 - a) + O1 * a; L[i, j, 2] = L[i, j, 2] * (1 - a) + O2 * a
                if a > .5: Zb[i, j] = zz
def klode(L, cx, cy, R, dreh, tilt, lys, n=2400, saml=None, glod=None, slags='jord', Zb=None):
    P = _fib(n); lat, lon = np.degrees(np.arcsin(-P[:, 1])), np.degrees(np.arctan2(P[:, 0], P[:, 2])); ca, sa = math.cos(dreh), math.sin(dreh); x, y, z = P[:, 0] * ca + P[:, 2] * sa, P[:, 1], -P[:, 0] * sa + P[:, 2] * ca; ct, st = math.cos(tilt), math.sin(tilt); y, z = y * ct + z * st, -y * st + z * ct; NG = np.stack([x, y, z], 1)
    if slags == 'jord': la = _land()[np.clip(((90 - lat) * 4).astype(int), 0, 719), np.clip(((lon + 180) * 4).astype(int), 0, 1439)] > 127; K = np.where(la[:, None], np.array(ROED), np.array(BLAA)).astype(np.float64)
    else: K = np.zeros((n, 3)) + np.array((.50, .40, .28))
    E = np.zeros(n) if glod is None else glod(NG, lat, lon); K = np.where((E > 0)[:, None], K * .22, K); C = NG * R; rh = np.full(n, R * 2.02 / math.sqrt(n))
    if saml is not None: r = R_(6); f = saml(r.random(n)); V = r.normal(0, 1, (n, 3)) * R * 1.4 + NG * R * 2.2; C = C * f[:, None] + V * (1 - f[:, None]); rh = rh * np.clip(f * 1.6, 0, 1); v = rh > 1.; C, NG, K, E, rh = C[v], NG[v], K[v], E[v], rh[v]
    v = (C[:, 2] > -R * .35) | (np.hypot(C[:, 0], C[:, 1]) > R * .97); C, NG, K, E, rh = C[v], NG[v], K[v], E[v], rh[v]; C = C + np.array((cx, cy, 0.)); Zb = np.full((H, W), -1e9, f32) if Zb is None else Zb; from ild import _tex
    if len(C): _kugler(L, Zb, C.astype(np.float64), NG.astype(np.float64), rh.astype(np.float64), K.astype(np.float64), E.astype(np.float64), np.array(lys, np.float64), np.array((.020, .032, .038)), _tex()[1])
    return C, NG, E, Zb
def s7(t):
    """HEL' VERDEN OG MER': svovlhoveder samler sig til en klode, Danmark tager ild, og månen kommer med"""
    S = _scene(); cx, cy, R = 540, 1140, 385; tb = 14.17; dreh = -math.radians(12) - 1.9 * (1 - blod(d_(t, 13.2, 14.3))) + .20 * max(0, t - 14.3); ly = [lampe(130, 640, 620, (1, .74, .50), 1.15, 760), lampe(1100, 1500, 300, (.25, .55, .66), .55, 520)]
    def glod(NG, lat, lon):
        d = np.degrees(np.arccos(np.clip(np.sin(np.radians(56)) * np.sin(np.radians(lat)) + np.cos(np.radians(56)) * np.cos(np.radians(lat)) * np.cos(np.radians(lon - 10)), -1, 1))); a = t - tb - d / 105; la = _land()[np.clip(((90 - lat) * 4).astype(int), 0, 719), np.clip(((lon + 180) * 4).astype(int), 0, 1439)] > 127; return np.where(a > 0, np.exp(-np.maximum(a, 0) * 6.) * 1.25 + np.where(la, .085, .006), 0)
    if t > tb: ly.append(lampe(cx, cy - 120, R + 230, styrke=.9 * min(1, (t - tb) * 4) * flak(t), fald=430))
    L = S.rum(t, [(l[0], l[1], *l[2:]) for l in ly[2:]] or [lampe(300, 700, 200, (1, .7, .45), .28, 420)], skygger=[(cx, 520, 60)]); C, NG, E, Zb = klode(L, cx, cy, R, dreh, .62, ly, saml=lambda q: np.array([ud(d_(t, 13.05 + .75 * u, 13.45 + .75 * u)) for u in q]), glod=glod if t > tb else None)
    if t > tb:
        i = np.where((E > .5) & (C[:, 2] > R * .12))[0]
        for j in i[:: max(1, len(i) // 34)]: flamme(L, C[j, 0], C[j, 1], 40 + 95 * E[j], t, int(j), k=min(1, E[j] * .8), fed=1.2)
        i = np.where((C[:, 1] < cy - R * .84) & (E > .09))[0]
        for j in i[::4]: flamme(L, C[j, 0], C[j, 1], 46 + 90 * E[j], t, int(j), fed=1.2)
        blus(L, cx, cy - 150, 90, t - tb, 3)
    k = ud(d_(t, 14.45, 14.80))
    if k > 0: an = -2.2 + 1.35 * k + .35 * max(0, t - 14.8); klode(L, cx + math.cos(an) * 520 + 420 * (1 - k), cy + math.sin(an) * 470, 88, t * 1.1, .3, ly, n=260, slags='maane')
    return S.genskin(L, .20)
def s8(t):
    """ALT DER IKK' HAR TID: et ur af tændstikker. Viserne ræser, stopper på TID, og så løber ilden rundt"""
    M = bord(1.1, .31, .1); cx, cy = 540, 1235; u = d_(t, 15.05, 15.72); v1 = 2 * math.pi * (5.0 * (1 - (1 - u) ** 2.2)); v2 = v1 / 12 * 1. + math.radians(305 - 150); st = 7 * math.exp(-8 * max(0, t - 15.72)) * math.sin(34 * (t - 15.72)) if t > 15.72 else 0; v1 += math.radians(st); al = [LOFT(1.0 - .25 * d_(t, 16, 16.6), 260, 330)]; T0, DT = 15.90, .075; ting = []
    P = lambda a, r: (cx + math.sin(a) * r, cy - math.cos(a) * r)
    for i in range(12): a = math.radians(30 * i); ting.append((P(a, 285 if i % 3 else 262), P(a, 378), 35, BLAA if i % 3 else ROED, i, t - T0 - i * DT, 24))
    ting.append((P(v2 + math.pi, 55), P(v2, 195), 41, BLAA, 20, -1, 40)); ting.append((P(v1 + math.pi, 70), P(v1, 248), 35, ROED, 21, -1, 62)); n = sum(1 for q in ting if q[5] > 0)
    if n: a = math.radians(30 * (n - 1) / 2); al.append(lampe(*P(a, 330 * (1 - n / 16)), 210, styrke=.35 + .08 * n, fald=300))
    lag = {}; fart = (1 - u) * 3
    for p, q, b, *_, h in ting: lag.setdefault(h, np.zeros((H, W), f32)); stik(np.empty((H, W, 0), f32), [p, q], b, (), kun_a=True, skyg=lag[h])
    L = oppe(M, al, [(m, h) for h, m in lag.items()])
    for p, q, b, f, i, a, h in ting:
        if h > 30 and fart > .25:           # viserne er slørede, når de ræser
            for j in range(9): w = (j - 4) * fart * .040 * (1 if i == 21 else 1 / 12); c, s = math.cos(w), math.sin(w); ro = lambda z: (cx + c * (z[0] - cx) - s * (z[1] - cy), cy + s * (z[0] - cx) + c * (z[1] - cy)); stik(L, [ro(p), ro(q)], b, al, hoved=f, seed=i, al=.22)
        else: stik(L, [p, q], b, al, hoved=f, seed=i, phi=.3 + (i * .3) % 1, braendt=kl(a / .7) * 62 if a > 0 else 0, gloed=1. if a > 0 else 0, hoedt=kl(a / .3) if a > 0 else 0)
    D = _fib(80); Z = np.full((H, W), -1e9, f32); klode(L, cx, cy, 30, 0, 0, al, n=60, slags='maane')
    for p, q, b, f, i, a, h in ting:
        if a > 0: blus(L, q[0], q[1], 42, a, i); flamme(L, q[0], q[1] + 4, 128 * min(1, a / .1), t, i)
    return L
def _par(t, k=0., ax=355, bx=725, b=58, l=600): return lige(ax + 40 * k, FOD, 2 + 7 * k, l, 5 + 9 * k), lige(bx - 40 * k, FOD, -2 - 7 * k, l, -5 - 9 * k)
def s9a(t):
    """DU' MIN BABY, IKK' STRESS: en lille ny tændstik popper op imellem dem, og han ryger af stress"""
    S = _scene(); b = 58; k = blod(d_(t, 17.1, 17.6)) * .6; stress = d_(t, 18.24, 18.34) * (1 - d_(t, 18.80, 18.95)); A, B = _par(t, k); ry = 7 * math.sin(t * 62) * stress; B = [(x + ry * (i / len(B)), y) for i, (x, y) in enumerate(B)]; A = [(x + 5 * math.sin(3 * t) * i / len(A), y) for i, (x, y) in enumerate(A)]; f = fjed(t, 17.55, .32, 2.6); ly = [ild_i(A[-1], b, 230, styrke=1.45 * flak(t), fald=320)]; L = S.rum(t, ly, skygger=[(A[0][0], b, 600), (B[0][0], b, 600)] + ([(540, 34, 250)] if f > .3 else []))
    if f > .02: C = lige(540, FOD + 6, 4 * math.sin(8 * t) * math.exp(-1.2 * (t - 17.6)), 262 * f, 6 * math.sin(5 * t)); stik(L, C, 40 * min(1, f), ly, hoved=(.40, .16, .30), seed=9, phi=.7); pynt(L, C, 40, ly, 'briller') if f > .5 else None; pynt(L, C, 40, ly, 'oereringe') if f > .5 else None
    han(L, B, b, ly, gloed=stress * .7, hoedt=stress * .45); hun(L, A, b, ly); flamme(L, A[-1][0], A[-1][1] - 12, 230, t, 1); skaer(L, A[-1][0], A[-1][1] - 90, 170, .22)
    if t > 18.2: roeg(L, B[-1][0], B[-1][1] - 26, t, 18.22, 18.85, k=1.15, seed=5, hoej=620, fart=620, bred=1.3); roeg(L, B[-1][0] + 20, B[-1][1] - 10, t, 18.26, 18.85, k=.9, seed=6, hoej=560, fart=520, bred=1.9, vind=.8)
    return S.genskin(L)
def s9b(t):
    """SMIL DET VÆK: en bøjet, brændt tændstik er sur, vender på SMIL, og blæser væk på VÆK"""
    M = bord(1.1, .62, .35); al = [LOFT(1.1, 300, 420)]; k = blod(d_(t, 19.28, 19.44)); y = math.cos(math.pi * k); y += .10 * math.exp(-8 * max(0, t - 19.44)) * math.sin(28 * (t - 19.44)) if t > 19.44 else 0; va = ind(d_(t, 20.12, 20.75)); bl = math.sin(math.pi * d_(t, 19.72, 19.86)); cx, cy = 540, 1330; P = []
    for i in range(19): u = i / 18 * 2 - 1; P.append((cx + 255 * u, cy - 118 * y * (1 - u * u) + 45 * y))
    P = P[::-1]; dele = [([(395, 850 + 40 * bl), (395, 1050)], 52, ROED, 1, 0, 26), ([(685, 850 + 40 * bl), (685, 1050)], 52, BLAA, 2, 0, 26), (P, 40, ROED, 3, 560, 26 + 60 * math.sin(math.pi * k))]; U = []
    for j, (p, b, f, i, br, h) in enumerate(dele):
        c = np.mean(p, 0); w = va * (2.4 + j); d = va * (1500 + 260 * j); e = va * (-160 + 130 * j); co, s = math.cos(w), math.sin(w); U.append(([(c[0] + co * (x - c[0]) - s * (yy - c[1]) + d, c[1] + s * (x - c[0]) + co * (yy - c[1]) + e) for x, yy in p], b, f, i, br, h + 200 * va))
    sg = []
    for p, b, f, i, br, h in U: m = np.zeros((H, W), f32); stik(np.empty((H, W, 0), f32), p, b, (), kun_a=True, skyg=m); sg.append((m, h))
    L = oppe(M, al, sg)
    for p, b, f, i, br, h in U: stik(L, p, b, al, hoved=f, seed=i, braendt=br, gloed=.75 + .25 * flak(t, 3) if br else 0, hoedt=1 if br else 0, phi=.5, slor=12 * va)
    if va > 0: gnister(L, 400 + 700 * va, 1300, t - 20.15, 80, 1700, 9, 200, .5, 0., .7)
    roeg(L, U[2][0][-1][0], U[2][0][-1][1], t, 19.0, 20.2, k=.35, seed=4, hoej=700, fart=300, vind=2 * va); return L
def s10a(t):
    """LA' OS LIG, LA' MIG KYS' DIG: de lægger sig, hovederne mødes, og så er der ild"""
    M = bord(1.1, .05, .8); T1, T2 = 21.487, 22.007; al = [LOFT(1.0 - .5 * d_(t, T2, T2 + .1), 540, 300)]; fald = kl((t - 21.17) / (T1 - 21.17)); g = blod(d_(t, 21.6, T2)); y = 1240; mel = mix(150, 37, g) - 6 * d_(t, T2, T2 + .05); r = (1 - fald * fald) * 70; a = t - T2; ti = []
    for sg_, f, sl in ((-1, BLAA, 0), (1, ROED, 1)): c = (540 + sg_ * (mel + 300), y); h = 24 + 520 * (1 - fald * fald); z = 950 / (950 - h); q = math.radians(-r * sg_); l = 300 * z; ti.append(((c[0] + math.cos(q) * sg_ * l, c[1] + math.sin(q) * sg_ * l - (z - 1) * 300), (c[0] - math.cos(q) * sg_ * l, c[1] - math.sin(q) * sg_ * l - (z - 1) * 300), h, z, f, sl))
    if a > 0: al.append(lampe(540, y - 60, 130, styrke=(1.3 + 2.2 * math.exp(-5 * a)) * flak(t), fald=430))
    sg = []
    for p, q, h, z, f, sl in ti: m = np.zeros((H, W), f32); stik(np.empty((H, W, 0), f32), [p, q], 70 * z, (), kun_a=True, skyg=m); sg.append((m, h))
    L = oppe(M, al, sg)
    for p, q, h, z, f, sl in ti: (hun if sl else han)(L, [p, q], 70 * z, al, slor=min(8, (h - 24) / 50), hoedt=kl(a / .5) * .8 if a > 0 else 0, gloed=.8 if a > 0 else 0, braendt=kl(a / .7) * 90 if a > 0 else 0)
    if a > 0: blus(L, 540, y, 235, a, 7); flamme(L, 540, y + 20, 470 * ud(a / .16) * (1 + .4 * math.exp(-4 * a)), t, 5, fed=1.25); flamme(L, 505, y + 26, 280 * ud(a / .2), t, 6, vind=-.12); flamme(L, 575, y + 26, 300 * ud(a / .2), t, 8, vind=.12); skaer(L, 540, y - 130, 330, .30); gnister(L, 540, y, a, 150, 1500, 5, 500, .75)
    return L
@functools.lru_cache(1)
def _bikini():
    """rød bikini i stof: (farve, maske, højde), 760 x 420"""
    w, h = 760, 460; S, c = _sk(w, h); c.clear(0); p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); s = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=9, StrokeCap=skia.Paint.kRound_Cap)
    def sti(*q): P = skia.Path(); P.moveTo(*q[0]); [P.quadTo(*a, *b) for a, b in zip(q[1::2], q[2::2])]; P.close(); return P
    for x in (118, 262): c.drawPath(sti((x, 40), (x + 26, 120), (x + 74, 196), (x, 222), (x - 74, 196), (x - 26, 120), (x, 40)), p); c.drawLine(x, 44, x, 6, s)
    c.drawLine(40, 204, 340, 204, s); c.drawPath(sti((440, 60), (570, 84), (700, 60), (690, 110), (690, 128), (610, 150), (588, 250), (570, 262), (552, 250), (530, 150), (450, 128), (450, 100), (440, 60)), p); q = S.toarray()[..., 3].astype(f32) / 255; T = lin(cv2.imread(f'{HENT}/t/velour_velvet_diff.jpg'))[..., ::-1]; T = cv2.resize(T, (900, 900), interpolation=cv2.INTER_AREA)[:h, :w]; T = T / T.mean((0, 1)) * F((.62, .035, .030)); X, Y = gitter(w, h)
    D, c = _sk(w, h); c.clear(0)
    for j in range(16):
        for i in range(26): c.drawCircle(i * 30 + (15 if j % 2 else 0), j * 27 + 10, 5.2, p)
    d = D.toarray()[..., 3].astype(f32)[..., None] / 255; T = T * (1 - d) + d * F((.80, .74, .64)); n = stoej(w, h, 70, 9, 3); hj = cv2.GaussianBlur(q, (0, 0), 12) * 16 + n * 22 + 5 * np.sin(X * .11 + n * 5) * np.clip(Y / 200, 0, 1); gx = cv2.Sobel(hj.astype(f32), cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(hj.astype(f32), cv2.CV_32F, 0, 1, ksize=3) / 8; sh = np.clip((gx * .5 + gy * .6 + .72) / np.sqrt(gx * gx + gy * gy + .6), .15, 1.5); return (T * sh[..., None]).astype(f32), q, stoej(w, h, 60, 21, 5)
def s10b(t):
    """TRYL' DIN BIKINI VÆK: en tryllestav, et knips, og bikinien går op i røg"""
    S = _scene(); b = 54; A = lige(235, FOD, -2, 650, -3); B = lige(950, FOD, 2, 650, 3); V = 24.066; a = t - V; sn = [(A[-1][0], A[-1][1] + 86), (540, A[-1][1] + 126), (B[-1][0], B[-1][1] + 86)]; ly = [ild_i(A[-1], b, 220, styrke=1.35 * flak(t), fald=330), ild_i(B[-1], b, 220, styrke=1.2 * flak(t, 5), fald=330)]
    if a > 0: ly.append(lampe(540, 1130, 140, styrke=2.4 * math.exp(-3.5 * a), fald=380))
    L = S.rum(t, ly, skygger=[(235, b, 640), (950, b, 640)]); q = np.array([((1 - u) ** 2 * sn[0][0] + 2 * u * (1 - u) * sn[1][0] + u * u * sn[2][0], (1 - u) ** 2 * sn[0][1] + 2 * u * (1 - u) * (sn[1][1] + 26) + u * u * sn[2][1]) for u in np.linspace(0, 1, 30)]); O = np.zeros((H, W), f32); cv2.polylines(O, [np.round(q * 8).astype(np.int32)], False, 1., 4, cv2.LINE_AA, 3); L[:] = L * (1 - O[..., None]) + O[..., None] * F((.34, .24, .15))
    T, m, n = _bikini(); svaj = 5 * math.sin(2.6 * t) + 7 * math.sin(4.1 * t + 1) * .4; k = d_(t, V, V + .42); X, Y = gitter(760, 460); 
    if k < 1:
        ma = m * np.clip((n - (k * 1.25 - .12)) / .05, 0, 1) if k > 0 else m; em = np.clip(1 - np.abs(n - (k * 1.25 - .10)) / .10, 0, 1) * (k > 0); dx = svaj * (Y / 260) * 2.2 + 3 * np.sin(Y * .03 + t * 5); f = lambda I: cv2.remap(I, X - .5 - dx, Y - .5, cv2.INTER_LINEAR); ma, em, Tk = f(ma), f(em), f(T); v = felt(ly, 0, amb=(.03, .045, .05), k=.8)[1005:1005 + 460, 212:972]; laeg(L, Tk * v * (1 - .7 * em)[..., None] + (em * em)[..., None] * F((5, 1.7, .3)), ma, 212, 1005)
        for x in (330, 474, 674, 890): x_ = x; y_ = np.interp(x_, q[:, 0], q[:, 1]); stik(L, [(x_, y_ + 34), (x_ + 1, y_ - 26)], 15, ly, hov=0, seed=x)
    blus(L, 590, 1130, 200, a, 9); gnister(L, 590, 1130, a, 170, 1200, 8, 300, .9)
    if a > .05:
        for i in range(4): roeg(L, 380 + 140 * i, 1180, t, V + .05, V + .5, k=.75, seed=30 + i, hoej=640, fart=420, bred=2.2)
    han(L, A, b, ly, phi=.9); hun(L, B, b, ly, phi=.6); flamme(L, A[-1][0], A[-1][1] - 12, 220, t, 1); flamme(L, B[-1][0], B[-1][1] - 12, 220, t, 2)
    # tryllestaven
    g = blod(d_(t, 22.75, 23.05)) * (1 - ind(d_(t, 24.35, 24.8))); sv = math.sin((t - 22.99) * 9) * .22 * d_(t, 22.95, 23.1) * (1 - d_(t, 23.8, 23.95)) - .5 * blod(d_(t, 23.82, 23.96)) + .62 * blod(d_(t, 23.98, V + .02))
    if g > 0: sp = np.array((770 + 500 * (1 - g), 1330 + 300 * (1 - g))); an = -.85 + sv; e = sp + np.array((math.sin(an), -math.cos(an))) * 300; d = (e - sp) / 300; f = sp - d * 230; w_ = lambda u: tuple(f + (e - f) * u); stik(L, [w_(0), w_(1)], 34, ly, hov=0, trae=(.012, .012, .013), seed=5, phi=.7); stik(L, [w_(.86), w_(1)], 35, ly, hov=0, trae=(.80, .76, .70), seed=6, phi=.7); stik(L, [w_(0), w_(.12)], 35, ly, hov=0, trae=(.80, .76, .70), seed=7, phi=.7); gnister(L, e[0], e[1], (t - 22.99) % .26, 16, 420, int(t / .26), 300, .5) if 22.95 < t < V else None
    return S.genskin(L)
@functools.lru_cache(1)
def _skilt():
    """bagsiden af æsken: det rigtige faremærke for brandfare og den rigtige sætning (P210)"""
    w, h = 620, 800; S, c = _sk(w, h); c.clear(0xFFEDE4D0); p = lambda k: skia.Paint(AntiAlias=True, Color=k); c.save(); c.translate(w / 2, 262); c.rotate(45); c.drawRect(skia.Rect.MakeXYWH(-154, -154, 308, 308), p(0xFFD0201A)); c.drawRect(skia.Rect.MakeXYWH(-128, -128, 256, 256), p(0xFFF7F2E6)); c.restore()
    P = skia.Path(); P.moveTo(310, 128); P.cubicTo(322, 178, 372, 200, 372, 268); P.cubicTo(372, 314, 346, 338, 310, 338); P.cubicTo(274, 338, 248, 314, 248, 270); P.cubicTo(248, 236, 268, 222, 274, 196); P.cubicTo(284, 208, 288, 216, 290, 228); P.cubicTo(304, 206, 312, 168, 310, 128); P.close(); c.drawPath(P, p(0xFF141210)); Q = skia.Path(); Q.moveTo(312, 236); Q.cubicTo(318, 262, 338, 272, 338, 298); Q.cubicTo(338, 320, 326, 330, 310, 330); Q.cubicTo(292, 330, 282, 318, 282, 302); Q.cubicTo(282, 288, 290, 280, 294, 270); Q.cubicTo(306, 262, 310, 252, 312, 236); Q.close(); c.drawPath(Q, p(0xFFF7F2E6)); c.drawRect(skia.Rect.MakeXYWH(238, 350, 144, 13), p(0xFF141210))
    tekst(c, 'HOLDES VÆK', w / 2, 598, 116, 0xFF17130F); tekst(c, 'FRA VARME', w / 2, 722, 116, 0xFFC4231A); tekst(c, 'gnister, åben ild og andre antændelseskilder', w / 2, 766, 24, 0xFF3A332A, 'inter-600'); q, _ = _np(S); n = stoej(w, h, 3, 8, 3); m = stoej(w, h, 130, 9, 4); return (q * (.86 + .14 * n + .10 * (m - .5))[..., None]).astype(f32)
def s11(t):
    """HOLD MIG VÆK, LANGT VÆK: han bliver skubbet længere og længere ud i mørket, og et skilt smækker ned imellem"""
    S = _scene(); b = 60; k1 = blod(d_(t, 26.60, 26.80)); k2 = blod(d_(t, 26.99, 27.36)); kold = mk(t, (25.4, 0.), (27.3, 1.)); A = lige(255, FOD, 1 + 4 * k1 + 1.4 * math.sin(3 * t), 620, 8 * k1); s = mix(mix(1., .72, k1), .30, k2); fy = S.hz + (FOD - S.hz) * s; bx = mix(mix(560, 780, k1), 925, k2) + (4 * math.sin(40 * t) * math.exp(-6 * max(0, t - 26.8)) if t > 26.8 else 0); B = lige(bx, fy, -2 + 5 * k1 * (1 - k2) + 14 * math.exp(-9 * abs(t - 26.75)), 600 * s, 6); st = (1.45 - .55 * kold) * flak(t); hf = 230 - 90 * kold; ly = [ild_i(A[-1], b, hf, styrke=st, fald=320), lampe(980, 500, 380, (.30, .58, .70), .25 + .75 * kold, 640)]
    L = S.rum(t, ly, himmel=tuple(np.array((.010, .030, .036)) * (1 + .5 * kold)), skygger=[(255, b, 600)] + [(bx, b * s, 600 * s, fy)]); han(L, B, b * s, [ly[1], lampe(A[-1][0], A[-1][1] - 80, 90, styrke=st * mix(1, .5, k2), fald=320)], slor=5.5 * k2 + 1.2 * k1 * (1 - k2)); hun(L, A, b, ly); flamme(L, A[-1][0], A[-1][1] - 12, hf, t, 1, vind=-.10 * k1); skaer(L, A[-1][0], A[-1][1] - 80, 150, .2 - .08 * kold)
    f = d_(t, 28.05, 28.24)
    if f > 0:
        a = t - 28.24; v = 9 * math.exp(-10 * a) * math.sin(38 * a) if a > 0 else 0; h = 545; w = 422; cx, by = 610, FOD + 108; y = by - 1300 * (1 - f * f); sk = math.sin(math.radians(v)) * h; hj = [(cx - w / 2 + sk, y - h), (cx + w / 2 + sk, y - h), (cx + w / 2, y), (cx - w / 2, y)]
        L[int(by) - 10:] *= 1 - .5 * f * np.exp(-((np.arange(W) - cx) / 280.) ** 4)[None, :, None] * np.exp(-np.arange(H - int(by) + 10) / 60.)[:, None, None]; plade(L, _skilt(), hj, felt([lampe(l[0], l[1], 330, l[3:6], 1.35, l[6] * 1.25) for l in ly], 0, amb=(.10, .12, .13)), slor=0 if f >= 1 else 3)
        X = [(hj[1][0], hj[1][1]), (hj[1][0] + 16, hj[1][1] + 6), (hj[2][0] + 16, hj[2][1] - 6), hj[2]]; plade(L, pap(16, 545, 4, (.10, .085, .065)), X, .5)
        if 0 < a < .6: gnister(L, cx, by, a, 40, 520, 3, 500, .5, -1.57, 2.8)
    return S.genskin(L)
def _spm(x, y, k, z=1.):
    """en tændstik, der krøller sig til et spørgsmålstegn"""
    P = [(x, y)]; n1, n2 = 6, 22; l = 600 * z
    for i in range(n1 + n2): u = (i - n1) / (n2 - 1); a = 0 if i < n1 else k * (58 * blod(u / .22) if u < .22 else 58 - 262 * ((u - .22) / .78)); q = math.radians(a); d = l * (.36 / n1 if i < n1 else .64 / n2); P.append((P[-1][0] + math.sin(q) * d, P[-1][1] - math.cos(q) * d))
    return P
KLON = [(560, 1., 30.0), (785, .86, 30.43), (380, .84, 30.57), (945, .74, 30.75), (640, .72, 30.89), (250, .70, 30.98), (860, .62, 31.07), (480, .61, 31.11), (720, .54, 31.15), (330, .53, 31.19), (985, .52, 31.22), (590, .47, 31.26), (845, .44, 31.30), (430, .43, 31.33)]
def s12(t):
    """NÅR DU SI'R DET SAMME: han bliver til fjorten af de samme, og de ender alle som spørgsmålstegn"""
    S = _scene(); b = 58; tale = math.sin(2 * math.pi * (t - EN) / SLAG) ; k = blod(d_(t, 31.85, 32.40)); ly0 = lampe(130, 1000, 210, styrke=1.9 * flak(t), fald=520); ly = [ly0, lampe(1000, 520, 420, (.30, .58, .70), .75, 640)]; akt = [(x, s, t0) for x, s, t0 in KLON if t > t0 - .05 or s == 1.]; L = S.rum(t, [ly0], skygger=[(x, b * s, 560 * s, S.hz + (FOD - S.hz) * s) for x, s, _ in akt[:6]])
    for x, s, t0 in sorted(akt, key=lambda q: q[1]):
        f = 1. if s == 1. else fjed(t, t0 - .05, .22, 2.2); z = s * max(.02, f); fy = S.hz + (FOD - S.hz) * s; v = (3.5 * tale + 1.5) * (1 - k)
        if k <= 0: B = lige(x, fy, v, 600 * z, 5 * tale)
        else: B = _spm(x - 20 * k * s, fy - 92 * z * k, k, z); q = math.radians(v); B = [(px + math.sin(q) * (fy - py), py) for px, py in B]
        l2 = [lampe(l[0], l[1], l[2], l[3:6], 1. * (.55 + .45 * s), l[6]) for l in ly]
        if k > .05: stik(L, [(x - 20 * k * s, fy + 2), (x - 20 * k * s, fy - 34 * z)], b * z * .62, l2, hoved=BLAA, seed=int(x), hov=1)
        han(L, B, b * z, l2, slor=max(0, (.80 - s) * 9), seed=2)
    P = lige(118, 1990, 3, 940, 6 + 3 * math.sin(2 * t)); hun(L, P, 100, [lampe(P[-1][0], P[-1][1] - 130, 90, styrke=1.4 * flak(t), fald=300)], slor=6); flamme(L, P[-1][0], P[-1][1] - 20, 330, t, 1, slor=5); skaer(L, P[-1][0], P[-1][1] - 130, 250, .2); return S.genskin(L)

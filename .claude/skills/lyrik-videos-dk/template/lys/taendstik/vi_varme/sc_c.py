"""scene 13-17: røgen, stregerne, hjertet, sidste gang, slutkortet og finalen"""
from vv import *
from vv import _lys_i, _tf, _sk, _np, _n
from sc_a import _scene, FOD, etiket_paa
def s13(t):
    """IKK' SEND MIG EN DRØM: han er gået ud, og røgen skriver DRØM"""
    S = _scene(); b = 58; k = d_(t, 33.42, 33.86); va = d_(t, 34.62, 35.30); gl = mk(t, (33.0, 1.), (35.2, .45)) * (.85 + .15 * st1(t, 2, 2)); B = lige(540, FOD, 1.5 * math.sin(2 * t), 520, 4); h = B[-1]; ly = [lampe(h[0], h[1], 60, (1, .30, .06), .55 * gl, 200), lampe(900, 420, 420, (.34, .56, .66), .95, 660)]; L = S.rum(t, ly[:1], himmel=(.012, .028, .034), skygger=[(540, b, 520)])
    for i in range(3): roeg(L, h[0] - 6 + 6 * i, h[1] - 30, t, 31.6 + .2 * i, k=.42, seed=40 + i, hoej=900, fart=430, bred=.9 + .5 * i)
    if k > 0: roegord(L, 'DRØM', 540, 850, 430, .84 * ud(k), va, 3)
    han(L, B, b, ly, hoedt=1, gloed=gl, braendt=70); skaer(L, h[0], h[1], 90, .10 * gl, (1, .3, .06)); return S.genskin(L)
# stregerne: fem ad gangen, som på en cellevæg
def _pladser():
    G = [(i, j) for j in range(-3, 6) for i in range(-3, 3)]; G.sort(key=lambda q: (q[1] < -1, q[1] < 0, abs(q[0] + .3) * 1.0 + abs(q[1]) * .9, q[1], q[0])); return G
PL = _pladser(); TAL = [35.37, 35.51, 35.69, 35.83, 35.97, 36.27, 36.47, 36.75, 36.87]; TAL = [35.37, 35.51, 35.69, 35.83, 35.96, 36.27, 36.47, 36.62, 36.75, 36.86]
for a, e, n in ((36.98, 37.22, 15), (37.28, 37.62, 25), (37.72, 38.0, 35), (38.06, 38.36, 55), (38.62, 39.42, 70), (39.74, 40.44, 60)): TAL += [a + (e - a) * i / n for i in range(n)]
TAL = TAL[:len(PL) * 5]
def s14(t):
    """DÉT SAMME, JEG LOVER HENDE HVER EVIG ENESTE GANG: en streg for hver gang. Kameraet kører ud, og der er alt for mange"""
    z = math.exp(mk(t, (35.3, math.log(3.3)), (36.9, math.log(2.7)), (38.4, math.log(1.16)), (41.2, math.log(.98)))); wx, wy = mk(t, (35.3, 66), (36.2, 60), (38.4, -36)), mk(t, (35.3, 10), (38.4, 0)); M = bord(1.0, .2, .55, .30, 'concrete_wall_008'); br = [t - 39.35 - .0062 * i for i in range(len(TAL))]; al = [LOFT(1.0, 300, 640)]; n = sum(1 for q in TAL if q <= t + .1)
    ga = max(0, t - 39.35); 
    if ga: al.append(lampe(540, 1190, 330, styrke=1.0 * min(1, ga * 1.4) * (1 - .55 * d_(t, 40.6, 41.2)) * flak(t), fald=430))
    U = []; ned = np.zeros((H, W), f32); f_ = []
    for q in range(n):
        g, s = divmod(q, 5); i, j = PL[g]; gx, gy = i * 168 + 66, j * 212; r = R_(q, 4); a = t - TAL[q]; e = r.normal(0, 3.4, 4)
        P = ((gx + (s - 1.5) * 29 + e[0], gy + 78 + e[1]), (gx + (s - 1.5) * 29 + e[2], gy - 70 + e[3])) if s < 4 else ((gx - 74 + e[0], gy + 46 + e[1]), (gx + 76 + e[2], gy - 46 + e[3])); k = kl((a + .10) / .10); lf = 1 + .55 * (1 - k * k); c = ((P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2); P = [((c[0] + (p[0] - c[0]) * lf - wx) * z + 540, (c[1] + (p[1] - c[1]) * lf - wy) * z + 1190 - (1 - k * k) * 90) for p in P]
        if max(p[1] for p in P) < -60 or min(p[1] for p in P) > H + 60 or max(p[0] for p in P) < -60 or min(p[0] for p in P) > W + 60: continue
        U.append((P, 15.5 * z * lf, q, 1 - k)); stik(np.empty((H, W, 0), f32), P, 15.5 * z * lf, (), kun_a=True, skyg=ned) if k > .5 else None
    L = oppe(M, al, [(ned, 14 * z)], slor=3 * z)
    for P, b, q, o in U: a = br[q]; stik(L, P, b, al, hoved=BLAA if q % 5 < 4 else ROED, seed=q % 40, phi=.25 + (q * .31) % 1.1, slor=6 * o, braendt=kl(a / 1.1) * 60 * z if a > 0 else 0, gloed=1. * math.exp(-.5 * max(0, a)) if a > 0 else 0, hoedt=kl(a / .3) if a > 0 else 0)
    for P, b, q, o in U:
        a = br[q]
        if a > 0: k = min(1, a / .1) * (1 - d_(a, 1.0, 1.5)); (blus(L, P[1][0], P[1][1], 26 * z, a, q % 9) if q % 3 == 0 else None); flamme(L, P[1][0], P[1][1] + 3, 96 * z * k, t, q % 17, fed=1.1)
    return L * (1 - .55 * np.clip((230 - gitter()[0]) / 130, 0, 1))[..., None]
def bez(P, n=26):
    P = np.array(P, float); t = np.linspace(0, 1, n)[:, None]; return (1 - t) ** 3 * P[0] + 3 * t * (1 - t) ** 2 * P[1] + 3 * t * t * (1 - t) * P[2] + t ** 3 * P[3]
def s15(t):
    """NÅR VI ENDELIG ER SAMMEN: to tændstikker bøjer sig til et hjerte, og to flammer bliver til én"""
    S = _scene(); b = 56; k = blod(d_(t, 41.62, 42.20)); T = 42.212; a = t - T; hjerte = np.vstack([bez([(540, FOD), (470, 1470), (205, 1330), (205, 1105)], 15)[:-1], bez([(205, 1105), (205, 905), (480, 850), (520, 1062)], 15)]); n = len(hjerte); sv = 2.4 * math.sin(3 * t); V = np.array([(210 + 90 * (u / n) ** 2 + sv * u / n, FOD - 640 * u / (n - 1)) for u in range(n)]); m = lambda sp: [(x if sp < 0 else 1080 - x, y) for x, y in V * (1 - k) + hjerte * k]; A, B = m(-1), m(1); puls = 1 + .018 * hop(t, 1, 6) * (a > 0); f = lambda P: [(540 + (x - 540) * puls, FOD + (y - FOD) * puls) for x, y in P]; A, B = f(A), f(B); h = 200 * (1 - .15 * k); g = kl(a / .12) if a > 0 else 0; ly = [ild_i(A[-1], b, h, styrke=(1.35 + .5 * g) * flak(t), fald=330), ild_i(B[-1], b, h, styrke=(1.35 + .5 * g) * flak(t, 4), fald=330)]
    L = S.rum(t, ly, skygger=[(A[0][0], b, 600), (B[0][0], b, 600)]); hun(L, A, b, ly); han(L, B, b, ly, phi=.6)
    if a <= 0: flamme(L, A[-1][0], A[-1][1] - 12, h, t, 1, vind=.12 * k); flamme(L, B[-1][0], B[-1][1] - 12, h, t, 2, vind=-.12 * k)
    else: x, y = 540, A[-1][1] - 14; blus(L, x, y, 120, a, 2); flamme(L, x - 16, y, 250, t, 1, vind=.05); flamme(L, x + 16, y, 250, t, 2, vind=-.05); flamme(L, x, y - 10, 430 * ud(a / .2) * puls, t, 5, fed=1.12); gnister(L, x, y, a, 80, 900, 3, 500, .7)
    skaer(L, 540 if a > 0 else A[-1][0], A[-1][1] - 110, 240, .24); return S.genskin(L)
GL = (560, 985)          # hans hoved i det sidste billede. Det er gløden, finalen begynder i
def _slyng(k, w, t):
    """hendes rygrad: står ved siden af (0), læner sig ind (k), snor sig om ham (w). Giver punkter og dybde"""
    n = 60; u = np.linspace(0, 1, n); q = np.radians(1 + 13 * k * u + 1.5 * math.sin(2.4 * t) * u); x = 250 + np.concatenate([[0], np.cumsum(np.sin(q[1:]) * 620 / n)]); y = FOD - np.concatenate([[0], np.cumsum(np.cos(q[1:]) * 620 / n)]); th = -math.pi * .5 + u * 2 * math.pi * 1.62; r = 66 * (1 - .10 * u); X = 560 + r * np.sin(th) - 26 * (1 - u) ** 2; Y = FOD + 4 - 560 * u ** 1.02 - 26 * np.cos(th) * .4; Z = np.cos(th); X[-1] += 0; return np.stack([x * (1 - w) + X * w, y * (1 - w) + Y * w], 1), Z * w + (1 - w)
def s16(t):
    """HUN KIG' PÅ MIG, HUN HOLD OM MIG, SOM OM DET' SIDSTE GANG: hun snor sig om ham, og så bliver der pustet"""
    S = _scene(); b = 58; k = blod(d_(t, 43.25, 43.62)); w = blod(d_(t, 44.20, 44.72)); T = 46.395; a = t - T; sl = 1 - d_(t, T - .02, T + .12); uro = mk(t, (45.0, 0.), (46.0, 1.)); vi = .20 * uro * math.sin(13 * t) + .9 * d_(t, T - .16, T) ; hf = (240 - 90 * uro) * sl; B = [(560, FOD), (560, 1300), GL]; P, Z = _slyng(k, w, t); hh = P[-1]; ly = [lampe(hh[0] + 20, hh[1] - 110, 95, styrke=1.55 * flak(t) * sl * (1 - .3 * uro), fald=320), lampe(960, 520, 420, (.30, .54, .66), .55 + .35 * (1 - sl), 640)]
    if a > 0: ly.append(lampe(GL[0], GL[1], 60, (1, .30, .06), .5 * (.8 + .2 * st1(t, 4, 2)), 180))
    L = S.rum(t, ly[:1] if sl > 0 else ly[2:], himmel=tuple(np.array((.010, .030, .036)) * (1 - .45 * (1 - sl))), skygger=[(560, b, 560), (P[0][0], b, 560)]); ki = dict(gloed=.9 * (1 - sl), hoedt=(1 - sl) * 1.)
    i0 = 0; dele = []
    for i in range(1, len(P) + 1):
        if i == len(P) or (Z[i] >= 0) != (Z[i0] >= 0): dele.append((P[max(0, i0 - 1):i], Z[i0] >= 0, i == len(P))); i0 = i
    for p, foran, sidst in dele:
        if not foran and len(p) > 1: stik(L, p, b * .86, ly, hoved=ROED, seed=1, phi=.55, hov=0)
    han(L, B, b, ly, **ki)
    for p, foran, sidst in dele:
        if (foran or sidst) and len(p) > 1: (hun(L, p, b * mix(1, .92, w), ly, **ki) if sidst else stik(L, p, b * .92, ly, hoved=ROED, seed=1, phi=.55, hov=0))
    if hf > 6: flamme(L, hh[0], hh[1] - 12, hf, t, 1, vind=vi, k=sl); skaer(L, hh[0], hh[1] - 90, 180, .22 * sl)
    if a > -.02: roeg(L, hh[0], hh[1] - 24, t, T, k=1., seed=5, hoej=880, fart=420, vind=.5); gnister(L, hh[0], hh[1], a, 24, 700, 2, 300, .5, 0., 1.0); skaer(L, GL[0], GL[1], 120, .10, (1, .3, .06))
    return S.genskin(L)
@functools.lru_cache(8)
def _aeske(tit, u1, u2, farve, blaek):
    w, h = 800, 236; S, c = _sk(w, h); c.clear(farve); p = skia.Paint(AntiAlias=True, Color=blaek)
    for r, ty in ((13, 4), (22, 1.6)): c.drawRoundRect(skia.Rect.MakeLTRB(r, r, w - r, h - r), 8, 8, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=ty, Color=blaek))
    cx, cy = 118, h / 2
    if tit == 'LIKE': P = skia.Path(); P.moveTo(cx, cy + 58); P.cubicTo(cx - 92, cy - 4, cx - 54, cy - 72, cx, cy - 26); P.cubicTo(cx + 54, cy - 72, cx + 92, cy - 4, cx, cy + 58); P.close(); c.drawPath(P, p)
    elif tit == 'FØLG': c.drawCircle(cx, cy, 58, p); q = skia.Paint(AntiAlias=True, Color=farve); c.drawRoundRect(skia.Rect.MakeXYWH(cx - 34, cy - 7, 68, 14), 5, 5, q); c.drawRoundRect(skia.Rect.MakeXYWH(cx - 7, cy - 34, 14, 68), 5, 5, q)
    else: c.drawRoundRect(skia.Rect.MakeXYWH(cx - 62, cy - 54, 124, 86), 24, 24, p); P = skia.Path(); P.moveTo(cx - 34, cy + 26); P.lineTo(cx - 38, cy + 62); P.lineTo(cx + 4, cy + 28); P.close(); c.drawPath(P, p); q = skia.Paint(AntiAlias=True, Color=farve); [c.drawCircle(cx + i * 28, cy - 11, 8, q) for i in (-1, 0, 1)]
    b = tekst(c, tit, 208, h / 2 + (51 if u2 else 58), 126 if u2 else 140, blaek, midt=False, sp=2); x = 208 + b + 26; mal = lambda s, st: min(st, st * (w - 40 - x) / skia.Font(_tf('inter-600'), st).measureText(s)); L_ = [u1] + [q for q in u2.split('|') if q]; sz = 44 * min(1, (w - 42 - x) / max(skia.Font(_tf('inter-600'), 44).measureText(q) for q in L_)); g_ = sz * 1.2; [tekst(c, q, x, h / 2 + 15 + (i - (len(L_) - 1) / 2) * g_, sz, blaek, 'inter-600', midt=False) for i, q in enumerate(L_)]
    q, _ = _np(S); n = stoej(w, h, 3, len(tit) + farve % 7, 3); m = stoej(w, h, 110, 9 + len(tit), 4); return (q * (.86 + .16 * n[..., None]) * (.88 + .16 * m[..., None])).astype(f32)
SLUT = [('LIKE', 'hvis den ramte', '', 0xFFAE2A1C, 0xFFF6ECD6), ('FØLG', 'for mere', '', 0xFF1C5560, 0xFFF6ECD6), ('SKRIV', 'hvad du synes', 'og ønsk det|næste nummer', 0xFFE9DFC8, 0xFF1B1713)]
def s_ud(t):
    """slutkortet: en tændstik bliver strøget i mørket, og tre æsker skubbes ind"""
    M = bord(1.1, .45, .7); T = 46.98; a = t - T; x, y = mk(t, (T - .02, 960), (T + .16, 690)), mk(t, (T - .02, 1760), (T + .16, 1700)); x = mk(t, (T, 1010), (T + .14, 560)); y = 1650; k = kl(a / .08) if a > 0 else 0; ly = [lampe(x, y - 90, 230, styrke=(1.35 + 2. * math.exp(-7 * max(0, a))) * k * flak(t), fald=560), LOFT(.42 * k + .05, 300, 500)]; ting = []; pos = []
    for i, (tit, u1, u2, f, bl) in enumerate(SLUT): q = ud(d_(t, T + .05 + .26 * i, T + .30 + .26 * i)); r = (1 - q) * (9 if i % 2 else -9) + (-1.6, 1.2, -.6)[i]; cx = 563 + (1 - q) * (1150 if i % 2 == 0 else -1150); cy = 768 + 254 * i; pos.append((cx, cy, r)); m = np.zeros((H, W), f32)
    for cx, cy, r in pos: c, s = math.cos(math.radians(r)), math.sin(math.radians(r)); hj = [(cx + c * dx - s * dy, cy + s * dx + c * dy) for dx, dy in ((-400, -118), (400, -118), (400, 118), (-400, 118))]; m = np.zeros((H, W), f32); cv2.fillPoly(m, [np.round(np.array(hj) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); ting.append((m, 60, hj))
    L = oppe(M, ly, [(np.maximum.reduce([q[0] for q in ting]), 56)], slor=8); E = felt([(ly[0][0], ly[0][1], 230, *[v * .95 for v in ly[0][3:6]], 760), ly[1]], 0, amb=(.012, .016, .018), k=1.)
    for (m, h, hj), d in zip(ting, SLUT): plade(L, _aeske(*d), hj, E); side = [hj[3], hj[2], (hj[2][0], hj[2][1] + 15), (hj[3][0], hj[3][1] + 15)]; plade(L, strygeflade(800, 16), side, E * .8)
    an = -.72; q = (x + math.sin(an) * -360, y + math.cos(an) * 360 - 40); stik(L, [q, (x, y)], 44, ly, seed=3, phi=.6, hoedt=kl(a / .4) if a > 0 else 0, gloed=1. if a > 0 else 0, braendt=kl(a / 1.6) * 90 if a > 0 else 0)
    if a > 0: blus(L, x, y, 120, a, 5); gnister(L, x, y, a, 90, 1100, 6, 500, .6, math.pi, 1.6); flamme(L, x, y + 4, 205 * min(1, a / .12), t, 3, vind=.35 * (1 - d_(t, T, T + .3))); skaer(L, x, y - 80, 190, .22)
    return L
# ---------------------------------------------------------------- finalen: 13.000 svovlhoveder er Benny Jamz
P1 = 13.2; BR = 51.18; FART = 1500.
@functools.lru_cache(1)
def _maal():
    """coveret i 9:16 med mere himmel foroven, ét punkt pr. svovlhoved"""
    I = cv2.imread(f'{KILDE}/cover.jpg')[..., ::-1]; h, w = I.shape[:2]; b = 455; x0 = 246; ho = int(round(b * H / W)); op = ho - h; J = np.zeros((ho, b, 3), np.uint8); J[op:] = I[:, x0:x0 + b]; J[:op] = cv2.GaussianBlur(I[:12, x0:x0 + b].mean(0, keepdims=True).astype(np.float32), (0, 0), 20).astype(np.uint8); L = lin(cv2.resize(J, (W, H), interpolation=cv2.INTER_CUBIC)); g = L @ F((.3, .59, .11)); D = cv2.GaussianBlur(L, (0, 0), P1 * .38); d2 = cv2.GaussianBlur(L, (0, 0), P1 * 1.6); return np.clip(D * 1.25 + (D - d2) * .9, .0, 1.5).astype(f32)
@nb.njit(fastmath=True, cache=True)
def _felt(O, T, N, z, ox, oy, t, br, fart, p1, blaa, roed, lamp, ss, puls):
    h, w, _ = O.shape; nm = N.shape[0]; s3 = .8660254
    for i in range(h):
        for j in range(w):
            for q in range(ss * ss):
                px = j + (q % ss + .5) / ss; py = i + (q // ss + .5) / ss; X = (px - ox) / z; Y = (py - oy) / z; bd = 9.; bi = 0; bj = 0; r0 = int(math.floor(Y / s3))
                for rr in range(r0, r0 + 2):
                    of = .5 if rr % 2 else 0.; c0 = int(math.floor(X - of + .5)); dx = X - (c0 + of); dy = Y - rr * s3; d = dx * dx + dy * dy
                    if d < bd: bd = d; bi = c0; bj = rr; ux = dx; uy = dy
                ha = (bi * 374761393 + bj * 668265263) & 0xffffffff; ha = ((ha ^ (ha >> 13)) * 1274126177) & 0xffffffff; hf = (ha & 1023) / 1023.; h2 = ((ha >> 10) & 1023) / 1023.; cx = (bi + (.5 if bj % 2 else 0.)) * p1; cy = bj * s3 * p1; di = math.sqrt(cx * cx + cy * cy); a = t - br - di / fart - .10 * hf; r = math.sqrt(bd) / (.475 + .02 * h2)
                sx = cx * z / p1 + ox - lamp[0]; sy = cy * z / p1 + oy - lamp[1]; li = lamp[2] / (1 + (sx * sx + sy * sy) / (lamp[3] * lamp[3])) + lamp[4]; o0 = .003; o1 = .003; o2 = .003
                if r < 1:
                    zz = math.sqrt(1 - r * r); k = .5; nx = ux / .48; ny = uy / .48
                    if z > 20: ku = min(110., z * .55); v1 = abs(uy * ku + hf * 400 + 60); v2 = abs(ux * ku + h2 * 400 + 60); i1 = int(v1); i2 = int(v2); e1 = v1 - i1; e2 = v2 - i2; e1 = e1 * e1 * (3 - 2 * e1); e2 = e2 * e2 * (3 - 2 * e2); i1 %= nm; i2 %= nm; j1 = (i1 + 1) % nm; j2 = (i2 + 1) % nm; g0 = (1 - e1) * (1 - e2); g1 = (1 - e1) * e2; g2 = e1 * (1 - e2); g3 = e1 * e2; k = N[i1, i2, 0] * g0 + N[i1, j2, 0] * g1 + N[j1, i2, 0] * g2 + N[j1, j2, 0] * g3; nx += (N[i1, i2, 2] * g0 + N[i1, j2, 2] * g1 + N[j1, i2, 2] * g2 + N[j1, j2, 2] * g3) * .5; ny += (N[i1, i2, 3] * g0 + N[i1, j2, 3] * g1 + N[j1, i2, 3] * g2 + N[j1, j2, 3] * g3) * .5
                    f = 1 / math.sqrt(nx * nx + ny * ny + (zz + .1) ** 2); nl = max(0., (-.42 * nx - .50 * ny + .76 * (zz + .1)) * f); kant = .35 + .65 * zz; sp = max(0., (-.24 * nx - .29 * ny + .93 * (zz + .1)) * f) ** 30 * .20
                    roed_ = hf < .5; 
                    if bi == 0 and bj == 0: roed_ = True
                    if bi == 1 and bj == 0: roed_ = False
                    c0_ = roed[0] if roed_ else blaa[0]; c1 = roed[1] if roed_ else blaa[1]; c2 = roed[2] if roed_ else blaa[2]; f = (.7 + .6 * k) * nl * li
                    if a <= 0: o0 = c0_ * f + sp * li; o1 = c1 * f + sp * li; o2 = c2 * f + sp * li
                    else:
                        ix = min(1079, max(0, int(540 + cx))); iy = min(1919, max(0, int(960 + cy))); T0 = T[iy, ix, 0]; T1 = T[iy, ix, 1]; T2 = T[iy, ix, 2]; m = min(1., a / .45); g = (.25 + 1.15 * nl) * kant * 1.32 * (.90 + .20 * h2) * puls; va = max(0., T0 - 1.1 * T2); fl = 1 + .22 * va * math.sin(t * (5 + 6 * hf) + 40 * h2) ; e = math.exp(-a * 7.5) * (1.2 - .6 * k)
                        o0 = (c0_ * f * (1 - m) + (T0 * g * fl + sp * .35) * m) + e * 2.3 * kant; o1 = (c1 * f * (1 - m) + (T1 * g * fl + sp * .35) * m) + e * .62 * kant; o2 = (c2 * f * (1 - m) + (T2 * g + sp * .35) * m) + e * .07 * kant
                O[i, j, 0] += o0; O[i, j, 1] += o1; O[i, j, 2] += o2
    O /= ss * ss
def s17(t):
    """FOR DU VED GODT, AT VI' VARM': to hoveder blandt tusinder. De rører hinanden, ilden løber ud, og helheden er ham"""
    from ild import _tex
    z = math.exp(mk(t, (49.1, math.log(430)), (51.0, math.log(285)), (51.22, math.log(270)), (52.75, math.log(P1)))); k = blod(kl((math.log(270) - math.log(z)) / (math.log(270) - math.log(P1)))); ox, oy = mix(540 - z * .5, 540, k), mix(1180, 960, k); O = np.zeros((H, W, 3), f32); gl = mk(t, (49.1, .25), (50.2, .5), (51.15, 1.)); a = t - BR; lamp = np.array([540., oy - 60, (.55 + .5 * gl) * flak(t) * (1 - .7 * d_(t, BR, BR + .5)), 420., .05]); _felt(O, _maal(), _tex()[1], z, ox, oy, t, BR, FART, P1, np.array(BLAA) * 1.4, np.array(ROED) * 1.25, lamp, 1 if z > 60 else 2 if z > 26 else 3, 1 + .16 * math.exp(-5 * max(0, t - 52.255)) * (t > 52.255) + .05 * hop(t, 1, 6)); L = O * F((1.05, 1., .96)); c = (ox + z * .5, oy)
    if a < 0:           # gløden mellem dem vokser på "du ved godt"
        g = gl * (.8 + .2 * st1(t, 3, 3)); X, Y = gitter(); d = np.hypot((X - c[0]) / (z * .30), (Y - c[1]) / (z * .55)); L *= (1 + (np.exp(-d * d * 1.5) * 5.5 * g)[..., None] * F((1., .30, .05))); skaer(L, c[0], c[1], z * .6, .22 * g, (1, .34, .07)); gnister(L, c[0], c[1], (t - 49.6) % .52, 12, 420, int(t / .52), 200, .5)
    else:
        r = FART * a * z / P1; X, Y = gitter(); d = np.hypot(X - ox, Y - oy); br = max(26., 120 * (z / P1) ** .5); q = _n(1); o = int(t * 900) % 300; n1 = cv2.remap(q, X * .6, Y * .5 + F(400 * a % 400), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); n2 = cv2.remap(_n(3), X * .8, Y * .55 + F(300 + 500 * max(0, 1 - a)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); e = np.exp(-((d - r + (n1 - .5) * br * 1.8) / br) ** 2) * np.clip(n2 * 1.9 - .35, 0, 1.4) * max(0, 1 - a / 1.7); L += e[..., None] * F((3.4, 1.25, .22)) + (np.clip(e - .55, 0, 1) * 5)[..., None] * F((1., .8, .45)); blus(L, c[0], c[1], 190, a, 4); gnister(L, c[0], c[1], a, 160, 1700, 6, 300, .8)
        if z > 40:
            R = int(min(9, 1000 / z)) + 1; U = []
            for jj in range(-R, R + 1):
                for ii in range(-R, R + 1): wx, wy = ii + (.5 if jj % 2 else 0), jj * .8660254; aa = a - math.hypot(wx, wy) * P1 / FART; x, y = ox + wx * z, oy + wy * z; (U.append((y, x, aa, ii * 7 + jj * 13)) if 0 < aa < .9 and -80 < x < W + 80 and -40 < y < H + 200 else None)
            for y, x, aa, s in sorted(U)[:150]: flamme(L, x, y, z * 1.25 * min(1, aa / .06) * (1 - d_(aa, .3, .9)), t, abs(s) % 23, fed=1.3)
    if a > 0: L *= (1 - .84 * (1 - d_(t, 51.75, 52.3)) * kl(a / .05) * np.clip((980 - np.arange(H)) / 420., 0, 1))[:, None, None]
    k = ud(d_(t, 52.62, 52.95))
    if k > 0:
        for i, d in enumerate(SLUT):
            q = ud(d_(t, 52.55 + .10 * i, 52.85 + .10 * i)); T = _aeske(*d)[:, :[560, 590, 700][i]]; T = _lille(i); w_, h_ = 300, 96; cx, cy = 220 + 320 * i, 1541 + 420 * (1 - q); m = np.zeros((H, W), f32); cv2.rectangle(m, (int(cx - w_ / 2), int(cy - h_ / 2)), (int(cx + w_ / 2), int(cy + h_ / 2)), 1., -1); L *= (1 - .75 * bloed(np.roll(m, 16, 0), 14))[..., None]; plade(L, T, [(cx - w_ / 2, cy - h_ / 2), (cx + w_ / 2, cy - h_ / 2), (cx + w_ / 2, cy + h_ / 2), (cx - w_ / 2, cy + h_ / 2)], .82)
    k = d_(t, 53.74, 54.09)
    if k > 0: k = ud(k) * .5 + blod(k) * .5; y = 960 - 2150 * (1 - k); m = np.clip((np.arange(H) - (y + 990)) / 90., 0, 1); L *= (.35 + .65 * m)[:, None, None]; etiket_paa(L, 540, y, 1980, 1.05)
    return L
@functools.lru_cache(4)
def _lille(i):
    tit, _, _, f, bl = SLUT[i]; T = _aeske(*SLUT[i]); S, c = _sk(600, 208); c.clear(f); c.drawRoundRect(skia.Rect.MakeLTRB(11, 11, 589, 197), 8, 8, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color=bl)); b = tekst(c, tit, 352, 104 + 57, 138, bl, sp=2); q, _ = _np(S); q = q * (.88 + .16 * stoej(600, 208, 3, 5 + i, 3)[..., None]); q[40:168, 40:134] = cv2.resize(T[24:212, 49:187], (94, 128), interpolation=cv2.INTER_AREA); return q.astype(f32)

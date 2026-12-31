"""TÆNDSTIKKER OG ILD (Vi varme, 2026-12-31). Alt i lineært lys oven på lys.py.
    stik(L, [(x, y), ...], b, lys, ...)     en tændstik: rigtigt asketræ, svovlhoved med korn, kan bøje, brænde ned og gløde. Punkterne går fra fod til hoved
    flamme(L, x, y, h, t, ...)              en rolig flamme (hjerteform, blå fod, hvid kerne), additiv
    blus, gnister, roeg, roegord            når den stryges, gnister, røgtråde og ord skrevet af røg
    Scene(...)                              mørkt bord set forfra med genskin, lys fra flammerne og skygger
    lampe(x, y, z, farve, styrke)           lyspunkt til stik() (flammen er selv lampen)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
from lys import *
from lys import _tf, _rgba
F = f32
ROED, BLAA, TRAE = (.56, .030, .022), (.012, .135, .175), (.62, .45, .29)
GLOED = F((1., .33, .055)); FLAMMELYS = (1., .50, .17); MAANE = (.10, .20, .26)
R_ = lambda *a: np.random.default_rng(list(a))
def st1(t, seed=0, hz=1.):
    """rolig tilfældig bevægelse i -1..1 (én dimension)"""
    r = R_(seed, 77); f = r.uniform(.6, 1.9, 4) * hz; p = r.uniform(0, 6.283, 4); return sum(math.sin(6.283 * f[i] * t + p[i]) * (.42, .28, .18, .12)[i] for i in range(4))
flak = lambda t, seed=0: .90 + .10 * st1(t, seed, 5.) + .05 * st1(t, seed + 9, 12.)
def lampe(x, y, z=70., farve=FLAMMELYS, styrke=1., fald=300.): return (x, y, z, farve[0] * styrke, farve[1] * styrke, farve[2] * styrke, fald)
@functools.lru_cache(2)
def _tex():
    q = lin(cv2.imread(f'{HENT}/t/ash_veneer_diff.jpg'))[..., ::-1]; q = q / q.mean((0, 1)) ; q = np.clip(1 + (q - 1) * 1.7, .3, 1.8); n = stoej(512, 512, 9, 4, 3); n2 = stoej(512, 512, 40, 6, 4)
    gx = cv2.Sobel(n, cv2.CV_32F, 1, 0, ksize=3) * .9; gy = cv2.Sobel(n, cv2.CV_32F, 0, 1, ksize=3) * .9; return q.astype(f32).copy(), np.dstack([n, n2, gx, gy]).astype(f32).copy()
@nb.njit(fastmath=True, cache=True)
def _b(N, u, v, c):
    n = N.shape[0]; u = abs(u); v = abs(v); i = int(u); j = int(v); fu = u - i; fv = v - j; i %= n; j %= n; i2 = (i + 1) % n; j2 = (j + 1) % n; return (N[i, j, c] * (1 - fu) + N[i2, j, c] * fu) * (1 - fv) + (N[i, j2, c] * (1 - fu) + N[i2, j2, c] * fu) * fv
@nb.njit(fastmath=True, cache=True)
def _stik(O, A, x0, y0, P, S, hw, ha, hb, hov, phi, LY, amb, rim, T, N, trae, farve, braendt, gloed, hoedt, sx, sy, spids, seed):
    h, w = A.shape; n = len(P) - 1; Lt = S[-1]; th, tw = T.shape[:2]; nm = N.shape[0]
    sp, cp = math.sin(phi), math.cos(phi); e = -1 + 2 * sp / (sp + cp); ux = P[n, 0] - P[n - 1, 0]; uy = P[n, 1] - P[n - 1, 1]; iu = 1 / math.sqrt(ux * ux + uy * uy); ux *= iu; uy *= iu; cx = P[n, 0]; cy = P[n, 1]
    for i in range(h):
        py = i + y0 + .5
        for j in range(w):
            px = j + x0 + .5; a = 0.; nx = 0.; ny = 0.; nz = 1.; cr = 0.; cg = 0.; cb = 0.; er = 0.; eg = 0.; eb = 0.; sps = .04; spn = 14.; zz = 0.
            # hovedet
            dx = px - cx; dy = py - cy; s = (dx * ux + dy * uy) / ha; d = (-dx * uy + dy * ux) / hb; bul = N[int(abs(s * 60 + sx)) % nm, int(abs(d * 60 + sy)) % nm, 1] - .5; r2 = (s * s * (1.12 if s > 0 else .92) + d * d) * (1 + .16 * bul); r = math.sqrt(r2); ah = (1 - r) * hb + .5 if hov > 0 else -1.
            if ah > 0:
                a = min(1., ah); z = math.sqrt(max(0., 1 - r2)); ku = max(.35, min(2.2, 38. / hb)); ii = int(abs(s * ha * ku + sx + 400)) % nm; jj = int(abs(d * hb * ku + sy + 400)) % nm; g1 = N[ii, jj, 2]; g2 = N[ii, jj, 3]; k = N[ii, jj, 0]; g1 = _b(N, abs(s * ha * ku + sx + 400), abs(d * hb * ku + sy + 400), 2); g2 = _b(N, abs(s * ha * ku + sx + 400), abs(d * hb * ku + sy + 400), 3); k = _b(N, abs(s * ha * ku + sx + 400), abs(d * hb * ku + sy + 400), 0)
                ls = s * hb / ha + g1 * .55; ld = d + g2 * .55; nx = ls * ux - ld * uy; ny = ls * uy + ld * ux; nz = z + .12; q = 1 / math.sqrt(nx * nx + ny * ny + nz * nz); nx *= q; ny *= q; nz *= q; zz = z * hb
                f = .72 + .56 * k; cr = farve[0] * f; cg = farve[1] * f; cb = farve[2] * f; sps = .10; spn = 26.
                if hoedt > 0: f = .018 + .035 * k * k; cr = cr * (1 - hoedt) + f * hoedt; cg = cg * (1 - hoedt) + f * .93 * hoedt; cb = cb * (1 - hoedt) + f * .88 * hoedt; sps = .10 * (1 - hoedt) + .05 * hoedt; g = gloed * hoedt * max(0., 1 - 2.4 * k) ** 1.5 * 9; er = g; eg = g * .26; eb = g * .03
            if a < 1.:
                # træet: nærmeste stykke af rygraden
                bd = 1e18; bs = 0.; bo = 0.; vx = 0.; vy = 1.
                for q_ in range(n):
                    ax = P[q_, 0]; ay = P[q_, 1]; bx = P[q_ + 1, 0] - ax; by = P[q_ + 1, 1] - ay; l2 = bx * bx + by * by; u = ((px - ax) * bx + (py - ay) * by) / l2; uc = min(1., max(0., u)); ex = px - ax - bx * uc; ey = py - ay - by * uc; dd = ex * ex + ey * ey
                    if dd < bd: il = 1 / math.sqrt(l2); bd = dd; vx = bx * il; vy = by * il; bo = -(px - ax) * vy + (py - ay) * vx; bs = S[q_] + u / il
                q = Lt - bs; nn = N[int(abs(bs * .55 + sx)) % nm, int(abs(bo * .55 + sy)) % nm, 0]; n2 = N[int(abs(bs * .8 + sy)) % nm, int(abs(sx + bo * .3)) % nm, 1]; kul = 0.; kant = braendt + (nn - .5) * 26 + (n2 - .5) * 20
                if braendt > 0: kul = min(1., max(0., (kant - q) / 7 + .5))
                w_ = hw * (1 - .20 * kul + .10 * kul * (n2 - .5)); 
                if spids > 0: w_ *= min(1., .25 + bs / spids)
                aw = min(1., max(0., w_ - abs(bo) + .5)) * min(1., max(0., bs + .5)) * (1. if bs < Lt + 1 else 0.)
                if aw > 0:
                    v = bo / w_; m = min(1., max(0., (v - e) / .16 + .5)); ld = -cp * (1 - m) + sp * m; lz = sp * (1 - m) + cp * m; f = max(0., abs(v) - .84) / .16; ld += f * f * 1.1 * (1 if v > 0 else -1); ls = 0.
                    ti = int(abs(bo * 1.1 + sy * 3 + (90 if m > .5 else 0))) % th; tj = int(abs(bs * 1.3 + sx * 5)) % tw
                    r0 = T[ti, tj, 0] * trae[0]; g0 = T[ti, tj, 1] * trae[1]; b0 = T[ti, tj, 2] * trae[2]
                    if q < ha * 1.5 and hov > 0: f = max(0., 1 - (q - ha * .85) / (ha * .5)); f = min(1., f) * .55; r0 = r0 * (1 - f) + farve[0] * f; g0 = g0 * (1 - f) + farve[1] * f; b0 = b0 * (1 - f) + farve[2] * f
                    e0 = 0.; ss = .035; sn = 12.
                    if braendt > 0:
                        br = min(1., max(0., 1 - (q - kant) / (hw * 1.6))); br = br * br; r0 *= 1 - .62 * br; g0 *= 1 - .80 * br; b0 *= 1 - .90 * br; rk = 20. / hw; rev = _b(N, bs * rk * .75 + sx, bo * rk * .55 + sy, 0); g1 = _b(N, bs * rk * .75 + sx, bo * rk * .55 + sy, 2); f = .012 + .045 * rev * rev; r0 = r0 * (1 - kul) + f * kul; g0 = g0 * (1 - kul) + f * .95 * kul; b0 = b0 * (1 - kul) + f * .92 * kul; ls = g1 * .38 * kul; ss = .035 * (1 - kul) + .045 * kul; sn = 12 + 6 * kul
                        e0 = gloed * (math.exp(-abs(q - kant) / (hw * .22 + 2)) * 5.5 * (.4 + rev) + kul * max(0., 1 - 2.6 * rev) ** 2 * 5. * math.exp(-max(0., kant - q) / (hw * 5)))
                    nx1 = ls * vx - ld * vy; ny1 = ls * vy + ld * vx; nz1 = lz; f = 1 / math.sqrt(nx1 * nx1 + ny1 * ny1 + nz1 * nz1)
                    if a <= 0: nx = nx1 * f; ny = ny1 * f; nz = nz1 * f; cr = r0; cg = g0; cb = b0; er = e0; eg = e0 * .27; eb = e0 * .035; sps = ss; spn = sn; a = aw; zz = hw * .6
                    else: o = a; a = max(a, aw); cr = cr * o + r0 * (1 - o); cg = cg * o + g0 * (1 - o); cb = cb * o + b0 * (1 - o); er = er * o + e0 * (1 - o); eg = eg * o + e0 * .27 * (1 - o); eb = eb * o + e0 * .035 * (1 - o)
            if a <= 0: continue
            lr = amb[0]; lg = amb[1]; lb = amb[2]; hr = 0.; hg = 0.; hb_ = 0.; f = max(0., nx * rim[0] + ny * rim[1] + nz * rim[2]); lr += f * rim[3]; lg += f * rim[4]; lb += f * rim[5]; f = max(0., nx * rim[0] * .6 + ny * rim[1] * .6 + nz * (rim[2] + 1) * .6) ** spn * sps * 6; hr += f * rim[3]; hg += f * rim[4]; hb_ += f * rim[5]
            for m_ in range(LY.shape[0]):
                lx = LY[m_, 0] - px; ly = LY[m_, 1] - py; lz_ = LY[m_, 2] - zz; d2 = lx * lx + ly * ly + lz_ * lz_; il = 1 / math.sqrt(d2 + 1.); lx *= il; ly *= il; lz_ *= il; fa = LY[m_, 6]; at = fa * fa / (d2 + fa * fa * .10); nl = max(0., (nx * lx + ny * ly + nz * lz_ + .18) / 1.18)
                hx = lx; hy = ly; hz = lz_ + 1; ih = 1 / math.sqrt(hx * hx + hy * hy + hz * hz + 1e-6); nh = max(0., (nx * hx + ny * hy + nz * hz) * ih); sq = nh ** spn * sps * 4 * at
                lr += nl * at * LY[m_, 3]; lg += nl * at * LY[m_, 4]; lb += nl * at * LY[m_, 5]; hr += sq * LY[m_, 3]; hg += sq * LY[m_, 4]; hb_ += sq * LY[m_, 5]
            O[i, j, 0] = (cr * lr + hr + er) * a; O[i, j, 1] = (cg * lg + hg + eg) * a; O[i, j, 2] = (cb * lb + hb_ + eb) * a; A[i, j] = a
def stik(L, pkt, b, lys=(), hoved=ROED, trae=TRAE, braendt=0., gloed=0., hoedt=0., hov=1., phi=.6, seed=0, amb=(.010, .013, .016), rim=None, slor=0., spids=0., al=1., skyg=None, kun_a=False):
    """tegner på L (ændres). pkt = rygraden i px fra fod til hoved. b = bredden i px. braendt = px fra hovedet, der er kul. gloed = 0-1. skyg = et (H, W)-billede, hvor formen lægges til skygger"""
    P = np.asarray(pkt, np.float64); d = np.hypot(*np.diff(P, axis=0).T); S = np.concatenate([[0], np.cumsum(d)]); hb = b * .70; ha = b * 1.12; m = max(b, ha * 1.25) + 3; h, w = L.shape[:2]
    x0, y0 = int(max(0, math.floor(P[:, 0].min() - m))), int(max(0, math.floor(P[:, 1].min() - m))); x1, y1 = int(min(w, math.ceil(P[:, 0].max() + m))), int(min(h, math.ceil(P[:, 1].max() + m)))
    if x1 <= x0 or y1 <= y0: return L
    r = R_(seed, 5); sx, sy = r.uniform(0, 400, 2); O = np.zeros((y1 - y0, x1 - x0, 3), f32); A = np.zeros((y1 - y0, x1 - x0), f32); T, N = _tex(); rim = rim if rim is not None else (-.75, -.35, .55, *MAANE); lys = np.array(list(lys) or [(0, 0, 100, 0, 0, 0, 100)], np.float64).reshape(-1, 7); k = 1 + .10 * r.uniform(-1, 1)
    _stik(O, A, x0, y0, P, S, b * .5, ha, hb, hov, float(phi), lys, np.array(amb, np.float64), np.array(rim, np.float64), T, N, np.array(trae, np.float64) * k, np.array(hoved, np.float64), float(braendt), float(gloed), float(hoedt), float(sx), float(sy), float(spids), seed)
    if slor > .4:
        p = int(slor * 2.5) + 1; O = cv2.copyMakeBorder(O, p, p, p, p, cv2.BORDER_CONSTANT); A = cv2.copyMakeBorder(A, p, p, p, p, cv2.BORDER_CONSTANT); O, A = bloed(O, slor), bloed(A, slor); X0, Y0 = x0 - p, y0 - p; x0, y0 = max(0, X0), max(0, Y0); x1, y1 = min(w, X0 + A.shape[1]), min(h, Y0 + A.shape[0]); O = O[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0]; A = A[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0]
    if skyg is not None: skyg[y0:y1, x0:x1] = np.maximum(skyg[y0:y1, x0:x1], A * al)
    if not kun_a: U = L[y0:y1, x0:x1]; U *= (1 - A * al)[..., None]; U += O * al
    return L
def lige(x, y, v, l, bue=0., n=14, sving=0.):
    """rygrad: fod (x, y), vinkel v (grader, 0 = lodret op, + = mod højre), længde l, bue = hvor meget den krummer (grader i alt)"""
    P = [(x, y)]; a = v; k = n if bue or sving else 1
    for i in range(k): a = v + bue * ((i + .5) / k) + sving * math.sin(math.pi * 2 * (i + .5) / k); q = math.radians(a); P.append((P[-1][0] + math.sin(q) * l / k, P[-1][1] - math.cos(q) * l / k))
    return P
def mellem(p, q): return [p, q]
# ---------------------------------------------------------------- flammen
def flamme(L, x, y, h, t, seed=0, k=1., vind=0., fed=1., slor=0., ro=1., rot=0.):
    """x, y = midt på hovedet. h = højden i px. k = styrke. vind = hvor langt spidsen skubbes til siden (i andele af h)"""
    if h < 4 or k <= 0: return L
    h = h * (1 + .055 * st1(t, seed, 4.) * ro + .035 * st1(t, seed + 3, 9.) * ro); b = .175 * h * fed; m = int(b * 2.4 + abs(vind) * h * 1.1 + h * .10 + slor * 2) + 4; H_, W_ = L.shape[:2]; x0, x1 = max(0, int(x - m)), min(W_, int(x + m)); y0, y1 = max(0, int(y - h * 1.16 - slor * 2)), min(H_, int(y + h * .24 + slor * 2))
    if x1 <= x0 or y1 <= y0: return L
    Y, X = np.mgrid[y0:y1, x0:x1].astype(f32); v = (y + h * .10 - Y) / (h * 1.10); vv = np.clip(v, 0, 1); r = R_(seed, 3).uniform(0, 6.28, 5)
    c = x + h * (vind * vv ** 1.8 + ro * vv ** 1.5 * (.040 * np.sin(5.2 * vv - 13.0 * t + r[0]) + .022 * np.sin(9.5 * vv - 21. * t + r[1])))
    f = np.power(vv + 1e-4, .55) * np.power(1 - vv, .92) * 1.72 * (1 + .05 * ro * np.sin(11 * vv - 19 * t + r[2])); q = np.abs(X - c) / (b * f + .6); q = np.where((v > 0) & (v < 1), q, 9.)
    ydre = np.clip((1.06 - q) / .50, 0, 1); ydre = ydre * ydre * (3 - 2 * ydre); indre = np.clip((.80 - q) / .62, 0, 1); lav = np.clip((vv - .10) / .30, 0, 1); lav = lav * lav * (3 - 2 * lav); top = np.clip((1 - vv) / .22, 0, 1) ** .7
    E = (ydre * (.25 + .75 * lav) * top)[..., None] * F((1.75, .56, .085)) + (indre * lav * top * (1.1 - .35 * vv))[..., None] * F((4.4, 2.75, 1.05)); bl = np.clip(1 - np.abs(q - .80) / .34, 0, 1) * np.clip(1 - vv / .26, 0, 1) * np.clip(vv / .03, 0, 1); E += bl[..., None] * F((.05, .16, .80)) * 1.1
    if slor > .4: E = bloed(E, slor)
    L[y0:y1, x0:x1] = L[y0:y1, x0:x1] * (1 - .55 * np.clip(ydre * lav, 0, 1) * min(1, k))[..., None] + E * k; return L
def skaer(L, x, y, r, k=1., farve=(1., .42, .12)):
    """blødt skær i luften om flammen"""
    H_, W_ = L.shape[:2]; m = int(r * 2.6); x0, x1, y0, y1 = max(0, int(x - m)), min(W_, int(x + m)), max(0, int(y - m)), min(H_, int(y + m))
    if x1 <= x0 or y1 <= y0 or k <= 0: return L
    Y, X = np.mgrid[y0:y1, x0:x1].astype(f32); d = ((X - x) ** 2 + (Y - y) ** 2) / (r * r); L[y0:y1, x0:x1] += (k * np.clip(np.exp(-d * 1.1) * .75 + .25 / (1 + 6 * d) - .02, 0, None))[..., None] * F(farve); return L
def blus(L, x, y, r, a, seed=0):
    """svovlet blusser op. a = sekunder siden det blev tændt (0-0,5)"""
    if a < 0 or a > .55: return L
    k = math.exp(-a * 8.5) * min(1, a / .025); R = r * (.55 + 1.1 * ud(a / .16)); m = int(R * 1.7); H_, W_ = L.shape[:2]; x0, x1, y0, y1 = max(0, int(x - m)), min(W_, int(x + m)), max(0, int(y - m * 1.2)), min(H_, int(y + m * .8))
    if x1 <= x0 or y1 <= y0: return L
    Y, X = np.mgrid[y0:y1, x0:x1].astype(f32); dx, dy = (X - x) / R, (Y - y + R * .5 * a / .2) / (R * 1.12); n = _n(1); u, v = R_(seed, 8).integers(0, 300, 2); z = 260. / R
    q1 = cv2.remap(n, ((X - x) * z + 400 + u).astype(f32), ((Y - y) * z + 500 + v + a * 500).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); q2 = cv2.remap(_n(3), ((X - x) * z * 1.3 + 500 + v).astype(f32), ((Y - y) * z * 1.3 + 600 + u + a * 900).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); q = np.hypot(dx, dy) * (1 + .75 * (q1 - .5) + .55 * (q2 - .5))
    E = (np.clip(1.12 - q, 0, 1) ** 1.6)[..., None] * F((3.6, 1.25, .26)) + (np.clip(.78 - q, 0, 1) ** 1.2)[..., None] * F((9., 6.6, 3.6)); L[y0:y1, x0:x1] += E * (k * 1.6 * np.clip((1.72 - np.maximum(np.abs(X - x) / R, np.abs(Y - y) / (R * 1.25))) / .55, 0, 1))[..., None]; return L
def gnister(L, x, y, a, n=60, fart=1100., seed=0, tyng=900., liv=.7, retn=None, spred=6.283, tyk=2.2):
    """gnister fra (x, y), a sekunder efter. retn = vinkel i radianer, spred = hvor bredt"""
    if a < 0 or a > liv * 1.5: return L
    r = R_(seed, 21); v = r.uniform(.15, 1, n) ** 1.4 * fart; an = (retn if retn is not None else 0) + r.uniform(-.5, .5, n) * spred; l = liv * r.uniform(.35, 1.3, n); O = np.zeros((H // 1, W, 3), f32); dr = 2.6; mm = False
    def p(q): e = (1 - math.exp(-dr * q)) / dr; return x + np.cos(an) * v * e, y + np.sin(an) * v * e + .5 * tyng * q * q
    a0 = max(0, a - .022); X0, Y0 = p(a0); X1, Y1 = p(a)
    for i in range(n):
        if a > l[i]: continue
        k = (1 - a / l[i]) ** .8; ko = (2.6 * k + .4, 1.5 * k * k + .10, .55 * k ** 3); cv2.line(O, (int(X0[i] * 8), int(Y0[i] * 8)), (int(X1[i] * 8), int(Y1[i] * 8)), tuple(float(c * 2.2) for c in ko), max(1, int(round(tyk * (.5 + .8 * r.random())))), cv2.LINE_AA, 3); mm = True
    if mm: L += cv2.GaussianBlur(O, (0, 0), .8) + .5 * cv2.GaussianBlur(O, (0, 0), 5)
    return L
# ---------------------------------------------------------------- røg
@nb.njit(fastmath=True, cache=True)
def _saet(B, X, Y, V):
    h, w = B.shape
    for i in range(len(X)):
        x = X[i]; y = Y[i]; ix = int(math.floor(x)); iy = int(math.floor(y))
        if ix < 0 or iy < 0 or ix >= w - 1 or iy >= h - 1: continue
        fx = x - ix; fy = y - iy; v = V[i]; B[iy, ix] += v * (1 - fx) * (1 - fy); B[iy, ix + 1] += v * fx * (1 - fy); B[iy + 1, ix] += v * (1 - fx) * fy; B[iy + 1, ix + 1] += v * fx * fy
def roeg(L, x, y, t, t0, t1=1e9, hoej=900., k=1., seed=0, farve=(.34, .38, .42), fart=330., bred=1., vind=0.):
    """røgtråde fra (x, y). Begynder t0, slipper ved t1"""
    a = t - t0
    if a <= 0 or k <= 0: return L
    r = R_(seed, 31); n = 26000; lev = hoej / fart; ag = r.uniform(0, 1, n) * min(a, lev); ag = ag[(t - ag) < t1]; n = len(ag)
    if n < 10: return L
    traad = r.integers(0, 5, n); p = r.uniform(0, 6.28, (5, 4)); off = r.normal(0, 1, n); q = ag / lev; s = t - ag; am = 120 * bred * q ** 1.1
    X = x + vind * q * q * 300 + am * (np.sin(3.1 * s + 5.5 * q + p[traad, 0]) * .55 + np.sin(5.3 * s + 9 * q + p[traad, 1]) * .28 * (1 + .6 * (traad - 2) * q)) + (traad - 2) * 7 * q ** 1.2 * bred + off * (1.6 + 15 * q ** 1.1 * bred); Y = y - fart * ag * (1 - .12 * q) - am * .25 * np.cos(4.4 * s + 8 * q + p[traad, 2])
    V = np.clip(ag / .05, 0, 1) * (1 - q) ** 1.2 * np.clip((min(a, lev) - ag) / max(.03, .85 * min(a, lev)), 0, 1) * min(1, .25 + 1.1 * min(a, lev) / lev); B = np.zeros((H // 2, W // 2), f32); _saet(B, (X / 2).astype(f32), (Y / 2).astype(f32), V.astype(f32)); B = cv2.GaussianBlur(B, (0, 0), 2.6) * .55 + cv2.GaussianBlur(B, (0, 0), 8) * .75; B = 1 - np.exp(-B * .55 * k); B = cv2.resize(B, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    L *= 1 - B * .35; L += B * F(farve) * k; return L
def roegord(L, s, x, y, st, a, vaek, seed=0, farve=(.62, .66, .70)):
    """ordet s dannes af røg. a = 0-1 dannet, vaek = 0-1 blæst op i ingenting"""
    f = skia.Font(_tf('anton'), st); b = f.measureText(s); w, h = W, int(st * 2.6); Sf = skia.Surface(w, h); c = Sf.getCanvas(); c.clear(0); c.drawString(s, x - b / 2, h * .62 + st * .38, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); A = Sf.toarray()[..., 3].astype(f32) / 255
    n1, n2 = _n(1), _n(2); X, Y = gitter(w, h); o = int(vaek * 160) + int(seed) * 7; u = (1 - a) * 70 + vaek * 230; dx = (n1[(o):(o + h), :w] - .5) * u; dy = (n2[(o):(o + h), :w] - .5) * u + (1 - a) * 90 + vaek * 210; A = cv2.remap(A, (X - .5 + dx).astype(f32), (Y - .5 + dy).astype(f32), cv2.INTER_LINEAR); A = bloed(A, 1.5 + 9 * (1 - a) + 12 * vaek); v = .55 + .75 * _n(3)[o:o + h, :w]; A = np.clip(A * v, 0, 1) * a * (1 - vaek) ** 1.2; y0 = int(y - h * .62 - st * .0); ya, yb = max(0, y0), min(H, y0 + h); A = A[ya - y0:yb - y0]; L[ya:yb] = L[ya:yb] * (1 - .6 * A[..., None]) + A[..., None] * F(farve); return L
@functools.lru_cache(8)
def _n(i): return stoej(W, 1400, 150 if i < 3 else 70, 90 + i, 5)
# ---------------------------------------------------------------- bordet set forfra
class Scene:
    """mørkt, blankt bord set forfra. hz = horisonten, yf = der, hvor tingene står. panx flytter kameraet"""
    f, hc = 1500., 300.
    def __init__(s, hz=1240., yf=1560., mat='black_oak_veneer', gang=1.6, moerk=.32):
        s.hz, s.yf = hz, yf; s.Z0 = s.f * s.hc / (yf - hz); M = lin(cv2.imread(f'{HENT}/t/{mat}_diff.jpg'))[..., ::-1]; s.T = np.rot90(M).copy() * F((moerk * 1.0, moerk * .97, moerk * .97)); s.T = cv2.resize(s.T, (1024, 1024), interpolation=cv2.INTER_AREA); s.gang = gang; y0 = int(hz) + 2; s.y0 = y0; Y, X = np.mgrid[y0:H, 0:W].astype(f32); s.Z = s.f * s.hc / (Y + .5 - hz); s.X = (X + .5 - 540) * s.Z / s.f; s.bag = None
    def rum(s, t, lys, panx=0., himmel=(.010, .030, .036), skygger=(), styrke=2.6, slor=0.):
        """baggrunden og bordet under lamperne. lys = lampe(...)-rækker i skærmpunkter. skygger = [(x_fod, bredde, højde)] for ting, der står på bordet"""
        L = np.zeros((H, W, 3), f32); y = np.arange(H, dtype=f32) / H; g = np.exp(-((y - .50) / .34) ** 2)[:, None, None]; xx = np.exp(-((np.arange(W, dtype=f32) - 540) / 620) ** 2)[None, :, None]; L[:] = g * xx * F(himmel) * 1.35 + F(himmel) * .16
        for l in lys: X, Y = gitter(); d = ((X - l[0]) ** 2 + (Y - l[1]) ** 2) / (560. ** 2); L += (np.exp(-d * 1.6) * .030)[..., None] * F(l[3:6])
        Z, X = s.Z, s.X; k = 1024 / (s.Z0 * 1080 / s.f) * s.gang; G = cv2.remap(s.T, ((X + panx * s.Z0 / s.f) * k) % 1024, (Z * k * .8) % 1024, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); fj = np.clip(1.30 - Z / (s.Z0 * 3.3), 0, 1)[..., None]; E = np.zeros_like(G) + F(himmel) * 1.4
        sh = 1.
        for l in lys:
            lx = (l[0] - 540) * s.Z0 / s.f; lh = max(20., (s.yf - l[1]) * s.Z0 / s.f); lz = s.Z0 + 60; d2 = (X - lx) ** 2 + (Z - lz) ** 2 + lh * lh; q = l[6] * s.Z0 / s.f; at = q * q / d2 * (lh / np.sqrt(d2) + .10); m = np.ones_like(at)
            for (xf, b, ho, *fy) in skygger:
                Zs = s.f * s.hc / (fy[0] - s.hz) if fy else s.Z0; ho = ho * Zs / s.Z0; b = b * Zs / s.Z0; fx = (xf - 540) * Zs / s.f; ddx, ddz = fx - lx, Zs - lz; n = math.hypot(ddx, ddz)
                if n < 90: continue
                hs = ho * s.Z0 / s.f; le = n * hs / max(lh - hs, lh * .10); le = min(le, 2200); ux, uz = ddx / n, ddz / n; a = (X - fx) * ux + (Z - Zs) * uz; c = np.abs(-(X - fx) * uz + (Z - Zs) * ux); bb = b * s.Z0 / s.f * .5; bl = 5 + np.clip(a, 0, None) * .085; m *= 1 - .85 * np.clip((bb + bl - c) / (2 * bl), 0, 1) * np.clip(a / 12 + .5, 0, 1) * np.clip((le - a) / (le * .35 + 1), 0, 1)
            E += (at * m)[..., None] * F(l[3:6]) * styrke
        ao = np.ones_like(X)
        for (xf, b, ho, *fy) in skygger: Zs = s.f * s.hc / (fy[0] - s.hz) if fy else s.Z0; fx = (xf - 540) * Zs / s.f; q = ((X - fx) ** 2 + ((Z - Zs) * .8) ** 2) / ((b * Zs / s.f * .9) ** 2); ao *= 1 - .8 * np.exp(-q)
        L[s.y0:] = L[s.y0:] * (1 - fj) + (G * E * ao[..., None]) * fj; L[s.y0 - 26:s.y0 + 26] = cv2.GaussianBlur(L[s.y0 - 60:s.y0 + 60], (0, 0), 12)[34:86]; return L
    def genskin(s, L, k=.16, slor=7.):
        """bordet er blankt: det, der står på det, spejler sig. Kald til sidst"""
        yf = int(s.yf); n = H - yf; q = L[yf - n:yf][::-1]; q = cv2.GaussianBlur(np.minimum(q, 5), (0, 0), sigmaX=slor, sigmaY=slor * 2.6); f = np.linspace(1, .25, n, dtype=f32)[:, None, None]; L[yf:] += q * k * f; return L
def kast(sk, lx, ly, lz, h, slor=6., moerk=.8):
    """skyggen på bordet set oppefra: tingene i sk (0-1) ligger h px over bordet, lampen er i (lx, ly, lz)"""
    k = lz / max(lz - h, 1.); M = F([[k, 0, lx * (1 - k)], [0, k, ly * (1 - k)]]); q = cv2.warpAffine(sk, M, (W, H), flags=cv2.INTER_LINEAR); return 1 - moerk * np.clip(bloed(q, slor), 0, 1)

"""HOTELFACADEN: 64 x 100 vinduer, hvor hvert vindue er en billedprik. Alt er lineaert lys.

    H = Hotel(PLADER, FOTOS)            pladerne fra st/ og fotos fra eksempel/hent.py
    S = H.tom(t)                        en almindelig aften: en tredjedel af vaerelserne har lys
    S.E[r, c] = (r, g, b)               lyset i vaerelset          S.O = gardinets aabning (0 = trukket for, 1 = aabent)
    S.B = persiennen (0 oppe, 1 nede)   S.K = vaerelsets foto      S.P / S.Pd = person nr. / (x, stoerrelse, lys)
    H.punkt(S, u, v, z, farve, st)      et lys foran facaden (gadelygte, meteor): det rammer karme og saalbaenke fra den rigtige side
    L = H.tag(S, Kam(cx, cv, D, pitch)) billedet. u = vindue fra venstre, v = etage fra taget, D = afstand maalt i vinduer
    H.skilt(L, kam, navn, u, v, k)      tagskilt, HOTEL og gadelygter; H.foran(L, kam, billede, u, v, b, z, vinkel) = en ting i luften foran vinduerne
"""
import os, math, functools, numpy as np, cv2, numba as nb
from lys import lin, bloed, stoej, f32, W, H as HH, kl, blod, mix
NC, NR, G, F = 64, 100, 102., 1500.
VX, VY0, VY1 = .405, .112, .852          # ruden i cellen: halv bredde, top og bund
class Kam:
    def __init__(s, cx, cv, D, pitch=0., roll=0.): s.cx, s.cv, s.D, s.p, s.r = cx, cv, D, pitch, roll
    def pkt(s, u, v, z=0.):
        """vindue (u, etage v, z foran facaden) -> skaermen. Giver x, y, skala"""
        a, b, c = u - s.cx, v - s.cv, s.D - z; sp, cp = math.sin(s.p), math.cos(s.p); y, q = b * cp + c * sp, -b * sp + c * cp; q = max(q, .05); x, y = a / q * F, y / q * F; cr, sr = math.cos(s.r), math.sin(s.r); return W / 2 + cr * x - sr * y, HH / 2 + sr * x + cr * y, F / q
def pyr(I):
    """alle formindskelser i en lang liste, saa smaa vinduer ikke flimrer"""
    I = I.astype(f32); I = I[..., None] if I.ndim == 2 else I; L, of, sz = [], [], []; n = 0
    while True:
        h = I.shape[0]; L.append(I.reshape(-1, I.shape[2])); of.append(n); sz.append(h); n += h * h
        if h <= 2: break
        I = I.reshape(h // 2, 2, h // 2, 2, -1).mean((1, 3))
    return np.ascontiguousarray(np.concatenate(L)), np.int64(of), np.int64(sz)
def pyrer(Q): U = [pyr(q) for q in Q]; return np.ascontiguousarray(np.stack([u[0] for u in U])), U[0][1], U[0][2]
@nb.njit(fastmath=True, inline='always')
def _tap(T, of, sz, lod, x, y, ud, n, kant):
    """trilineaert opslag. kant = 0: gentag, 1: bliv ved kanten"""
    L = len(sz) - 1; lod = min(max(lod, 0.), L - .001); l0 = int(lod); fl = lod - l0
    for i in range(n): ud[i] = 0.
    for m in range(2):
        l = l0 + m; w = fl if m else 1 - fl
        if w < .002: continue
        s = sz[l]; X = x * s - .5; Y = y * s - .5; x0 = math.floor(X); y0 = math.floor(Y); ax = X - x0; ay = Y - y0; i0 = int(x0); j0 = int(y0); i1 = i0 + 1; j1 = j0 + 1
        if kant: i0 = min(max(i0, 0), s - 1); i1 = min(max(i1, 0), s - 1); j0 = min(max(j0, 0), s - 1); j1 = min(max(j1, 0), s - 1)
        else: i0 %= s; i1 %= s; j0 %= s; j1 %= s
        a = of[l] + j0 * s; b = of[l] + j1 * s; w00 = w * (1 - ax) * (1 - ay); w10 = w * ax * (1 - ay); w01 = w * (1 - ax) * ay; w11 = w * ax * ay
        for i in range(n): ud[i] += w00 * T[a + i0, i] + w10 * T[a + i1, i] + w01 * T[b + i0, i] + w11 * T[b + i1, i]
@nb.njit(fastmath=True, inline='always')
def _him(SK, a, e, ud):
    """himlen (og byen paa den anden side) i retningen a = til siden, e = op"""
    h, w = SK.shape[:2]; X = (math.atan(a) / 2.6 + .5) * w - .5; Y = (1.2 - math.atan(e)) / 1.7 * h - .5; X = min(max(X, 0.), w - 1.01); Y = min(max(Y, 0.), h - 1.01); i = int(X); j = int(Y); x = X - i; y = Y - j
    for k in range(3): ud[k] = (SK[j, i, k] * (1 - x) + SK[j, i + 1, k] * x) * (1 - y) + (SK[j + 1, i, k] * (1 - x) + SK[j + 1, i + 1, k] * x) * y
@nb.njit(fastmath=True, inline='always')
def _bil(E, u, v, n, ud):
    h, w = E.shape[:2]; X = min(max(u - .5, 0.), w - 1.001); Y = min(max(v - .5, 0.), h - 1.001); i = int(X); j = int(Y); x = X - i; y = Y - j
    for k in range(n): ud[k] = (E[j, i, k] * (1 - x) + E[j, i + 1, k] * x) * (1 - y) + (E[j + 1, i, k] * (1 - x) + E[j + 1, i + 1, k] * x) * y
@nb.njit(fastmath=True, cache=True)
def _facade(UD, cam, E, glat, O, B, K, P, Pd, TI, ST, JT, A, LV, oel, SK, SKR, sol, T, To, Ts, FO, Fo, Fs, CO, Co, Cs, RO, Ro, Rs, PE, Po, Ps, AS, Ao, As, FT, Fto, Fts, fk, LO, Lo, Ls, lamper, lobby, tid):
    cx, cv, D, p, rl, f = cam; h, w = UD.shape[:2]; cp, sp, cr, sr = math.cos(p), math.sin(p), math.cos(rl), math.sin(rl)
    k = np.zeros(8, np.float32); q = np.zeros(4, np.float32); q2 = np.zeros(4, np.float32); a = np.zeros(18, np.float32); inn = np.zeros(3, np.float32); e = np.zeros(3, np.float32); s_ = np.zeros(3, np.float32); A2 = A
    for j in range(h):
        for i in range(w):
            X0 = (i + .5 - w * .5) / f; Y0 = (j + .5 - h * .5) / f; X = cr * X0 + sr * Y0; Y = -sr * X0 + cr * Y0; dv = Y * cp - sp; dz = cp + Y * sp; o = UD[j, i]
            t = D / dz if dz > 1e-3 else 1e9; u = cx + X * t; v = cv + dv * t
            if v > G and dv > 1e-4:          # ---------------- gaden: vaad asfalt, der spejler facaden
                tg = (G - cv) / dv; gx = cx + X * tg; zf = D - tg * dz; s = f / tg; il = 1 / math.sqrt(X * X + dv * dv + dz * dz); cs = dv * il; fr = .03 + .97 * (1 - cs) ** 5
                fort = zf < 2.2
                if fort:
                    _tap(CO, Co, Cs, math.log2(max(1., Cs[0] / 2.2 / s)) + .3, gx / 2.2, zf / 2.2 + .37, q, 3, 0); lum = q[0] * .075; nx = (q[0] - 1.) * .22; ny = nx * .6; pyt = .35; r1 = gx / .55; r1 -= math.floor(r1); r2 = zf / .55; r2 -= math.floor(r2)
                    fuge = min(min(r1, 1 - r1), min(r2, 1 - r2)) * .55 * s; lum *= .4 + .6 * min(1., fuge * .5)
                    if zf > 2.08: lum *= 1.8
                    q[0] = q[1] = q[2] = lum
                else:
                    lo = math.log2(max(1., As[0] / 2.6 / (s * max(.25, cs * 1.6)))); _tap(AS, Ao, As, lo, gx / 2.6, zf / 2.6, a, 5, 0); nx = a[3]; ny = a[4]; _tap(AS, Ao, As, max(0., math.log2(max(1., As[0] / 11. / s))), gx / 11. + .3, zf / 11. + .13, k, 6, 0); pyt = k[5]; nx *= 1 - .93 * pyt; ny *= 1 - .93 * pyt
                    for c_ in range(3): q[c_] = a[c_] * .42 * (1 - .6 * pyt)
                    m = (gx + 400.) / 2.4; m -= math.floor(m)
                    if abs(zf - 6.4) < .07 and m < .42 and a[0] > .06: q[0] = q[1] = q[2] = .26
                    if 2.2 <= zf < 2.27: q[0] *= .3; q[1] *= .3; q[2] *= .3
                vr = 2 * G - v; am = 1.1 + min(3., .06 * D); ur = u + nx * am * .55; vr = vr + ny * am * 1.6 + abs(nx) * am * .5
                if vr > -4.5 and -3. < ur < NC + 3.: _tap(FT, Fto, Fts, max(0., math.log2((.85 * (1 - pyt) ** 1.5 + .012) * Fts[0] / fk[2])), (ur - fk[0]) / fk[2], (vr - fk[1]) / fk[2], q2, 3, 1)
                else: _him(SKR, X / dz, dv / dz, s_); q2[0] = s_[0]; q2[1] = s_[1]; q2[2] = s_[2]
                rf = fr * (.42 + 1.0 * pyt) + .02; am2 = lobby[3] * math.exp(-max(0., zf) / 1.6)
                for c_ in range(3): o[c_] = q2[c_] * rf + q[c_] * (A[NR - 1, min(max(int(gx), 0), NC - 1), 3 + c_] * .12 + SKR[0, 0, c_] * .35 + lobby[c_] * am2)
                for l in range(lamper.shape[0]):
                    ax = lamper[l, 0] - gx; az = zf - lamper[l, 1]; ah = lamper[l, 2]; r2 = ax * ax + az * az + ah * ah
                    if r2 > 900.: continue
                    ir = 1 / math.sqrt(r2); d_ = ah * ir * ir * ir * 9.; hx = ax * ir - X * il; hy = ah * ir + dv * il; hz = az * ir - dz * il; ih = 1 / math.sqrt(hx * hx + hy * hy + hz * hz + 1e-6); nd = max(0., (hy + nx * 1.5 * hx + ny * 1.5 * hz) * ih); ek = 60. + 700. * pyt; sp_ = nd ** ek * (.25 + 2.2 * pyt) * (fr + .05) * 26.
                    for c_ in range(3): o[c_] += (q[c_] * d_ + sp_ * ir * ir * 6.) * lamper[l, 3 + c_]
                continue
            if v < -1.2 or u < 0 or u >= NC or dz <= 1e-3:
                _him(SK, X / max(dz, 1e-3), -dv / max(dz, 1e-3), s_); o[0] = s_[0]; o[1] = s_[1]; o[2] = s_[2]; continue
            s = f / t; lc = math.log2(max(1., Cs[0] / 8. / s)); _tap(CO, Co, Cs, lc, u / 8., v / 8., q, 3, 0)
            if v < 0.:          # tagkanten
                _bil(A2, u, .5, 18, a); br = 1.25 if v < -1.05 else (.55 if v > -.12 else .95)
                for c_ in range(3): o[c_] = q[c_] * br * .32 * (a[c_] + a[3 + c_] + a[6 + c_] + a[9 + c_] + 1.6 * a[12 + c_] + .08 * a[15 + c_])
                continue
            if v >= NR:          # stueetagen: rigtige rum bag store ruder
                vv = v - NR; b8 = u / 2.56; bn = int(b8); uu = (b8 - bn) * 2.56; _bil(A2, u, NR - .5, 18, a); soejle = uu < .13 or uu > 2.43 or vv < .26 or vv > 1.95
                if soejle:
                    sk = .6 + .4 * min(1., min(abs(uu - .13), abs(2.43 - uu)) * 9)
                    for c_ in range(3): o[c_] = q[c_] * sk * (.3 * (a[c_] + a[3 + c_] + a[6 + c_] + a[9 + c_] + 1.5 * a[12 + c_]) + .10 * lobby[c_])
                else:
                    rn = (bn * 3 + 1) % LO.shape[0]; _tap(LO[rn], Lo, Ls, math.log2(max(1., Ls[0] / 2.9 / s)), .5 + (uu - 1.28) / 2.9 + X / dz * .30, .06 + (vv - .26) / 1.95 + dv / dz * .25, q, 3, 1); m = (uu - .13) / .767; m -= math.floor(m); ram = 1. if min(m, 1 - m) * .767 > .018 and vv < 1.90 and abs(vv - .62) > .013 else .04; _him(SKR, X / dz, dv / dz, s_)
                    for c_ in range(3): o[c_] = q[c_] * lobby[c_] * ram * (1.25 - .25 * vv) + s_[c_] * .10 * (1. if ram > .5 else 0.)
                continue
            r = int(v); c = int(u); fx = u - c; fy = v - r; _tap(T, To, Ts, math.log2(max(1., Ts[0] / s)) - .25, fx, fy, k, 8, 0); gl = min(1., max(0., k[7])); _bil(A2, u, v, 18, a); g_ = glat[0]
            if g_ > 0: _bil(E, u, v, 3, e)
            for c_ in range(3): e[c_] = E[r, c, c_] * (1 - g_) + e[c_] * g_ if g_ > 0 else E[r, c, c_]
            st = ST[r, c]
            if gl < .998:
                for c_ in range(3):
                    vaeg = 0.
                    for l in range(6): vaeg += k[l] * a[l * 3 + c_] if l != 4 else min(k[4], .56 + .4 * (1 - gl)) * a[12 + c_]
                    o[c_] = q[c_] * st * vaeg + max(0., k[6] - gl) * e[c_] * .42
            if gl > .002:
                gx = (fx - .5) / VX; gy = (fy - VY0) / (VY1 - VY0); px = X / dz; py = dv / dz; aab = O[r, c]; lev = LV[c, 0] + (LV[min(c + 1, NC - 1), 0] - LV[c, 0]) * fx
                oe = 0.; rnv = TI[r, c, 3]
                if v > lev - LV[c, 1] and oel[3] > 0: oe = oel[3]
                if aab > .001 or oe > 0:
                    rn = K[r, c]; fl = 1. if (r * 7 + c * 3) % 2 else -1.; _tap(RO[rn], Ro, Rs, math.log2(max(1., Rs[0] / 1.5 / s)), .5 + fl * ((fx - .5) + px * .9) / 1.5, .5 + ((fy - .482) + py * .9) / 1.42, q, 3, 1)
                    for c_ in range(3): inn[c_] = q[c_] * e[c_] * 1.55 + .004
                    pn = P[r, c]
                    if pn >= 0:
                        sz = Pd[r, c, 1]; pu = .5 + ((fx - .5) + px * .22 - Pd[r, c, 0]) / sz; pv = 1 - (VY1 + .02 - fy - py * .22) / sz
                        if 0 < pu < 1 and 0 < pv < 1:
                            _tap(PE[pn], Po, Ps, math.log2(max(1., Ps[0] / sz / s)), pu, pv, q, 4, 1); aa = q[3]
                            for c_ in range(3): inn[c_] = inn[c_] * (1 - aa) + q[c_] * (.35 * e[c_] + .65 * (e[0] * .3 + e[1] * .5 + e[2] * .2)) * Pd[r, c, 2]
                else: inn[0] = inn[1] = inn[2] = 0.
                if aab < .999:          # gardinet: to halvdele, der bliver presset sammen, naar det traekkes fra
                    ox = abs(gx); bl = 1 - aab; ka = min(1., max(0., (ox - aab) * VX * s + .5)) if aab > 0 else 1.
                    if ka > 0:
                        fu = (ox - aab) / max(bl, .06); si = .31 if gx > 0 else 0.; _tap(FO, Fo, Fs, math.log2(max(1., Fs[0] * .5 / s / max(bl, .2))), rnv + si + fu * .46, fy * .8 + .1, q, 2, 0); kr = 2.1 * q[0] ** (1 + .9 * aab) * (1. + .25 * aab); sd = .82 + .18 * (1 - gy); pr = 1.
                        pn = P[r, c]
                        for c_ in range(3): lk = TI[r, c, c_] * (kr * e[c_] * sd * pr + q[1] * (a[12 + c_] * .55 + .2 * (a[c_] + a[3 + c_] + a[6 + c_] + a[9 + c_])) + .3 * a[15 + c_] * q[1]); inn[c_] = inn[c_] * (1 - ka) + lk * ka
                if oe > 0:          # oellet stiger bag ruden
                    dy_ = v - (lev - LV[c, 1]); sk_ = LV[c, 1]; bo = 0.
                    if dy_ < sk_:
                        n1 = math.sin(u * 9.1 + v * 7.3) * math.sin(u * 5.7 - v * 11.9 + 1.3) + .5 * math.sin(u * 23. + v * 19.) * math.sin(v * 29. - u * 17.); m = 1.55 + .12 * n1
                        for c_ in range(3): inn[c_] = inn[c_] * (1 - oe) + oe * m * (1., .93, .78)[c_] * (.75 + .25 * min(1., dy_ * 2))
                    else:
                        dyb = v - lev
                        for n_ in range(4):
                            bx = u * (3.1 + n_ * 1.7) + n_ * 3.3; by = v * (3.1 + n_ * 1.7) * .9 + tid * (5.5 + 2.2 * n_); ix = math.floor(bx); iy = math.floor(by); hs = math.sin(ix * 127.1 + iy * 311.7 + n_ * 74.7) * 43758.5453; hs -= math.floor(hs); h2 = math.sin(ix * 269.5 + iy * 183.3 + n_ * 11.) * 43758.5453; h2 -= math.floor(h2)
                            if hs > .52: rr = math.hypot(bx - ix - .5 - .28 * (h2 - .5), by - iy - .5); ra = .10 + .22 * h2; bo += max(0., 1 - abs(rr - ra) * 9.) * .5 + (.35 if rr < ra * .4 else 0.)
                        for c_ in range(3): m = oel[c_] * (1.25 * math.exp(-dyb * .02) + .1) * (.86 + .14 * math.sin(u * 2.1 + tid) * math.sin(v * .7)); inn[c_] = inn[c_] * (1 - oe) + oe * (m + bo * (.8, .62, .3)[c_] * .7)
                bb = B[r, c]
                if bb > .001:          # persiennen: lameller, der kommer ned ovenfra
                    ka = min(1., max(0., (bb - gy) * s * .74 + .5))
                    if ka > 0:
                        n_ = 12.; sl = gy * n_; sl -= math.floor(sl); lp = s * .74 / n_; fd = min(1., max(0., (lp - 1.2) / 2.)); lk = (1. if sl < .16 else 0.) * fd + .16 * (1 - fd); gr = (.62 + .5 * sl) * fd + .85 * (1 - fd)
                        for c_ in range(3): inn[c_] = inn[c_] * (1 - ka) + ka * (inn[c_] * lk + (1 - lk) * gr * (.075 * e[c_] + .5 * (a[12 + c_] * .6 + .3 * (a[c_] + a[3 + c_] + a[6 + c_] + a[9 + c_]) + .22 * a[15 + c_])))
                rx = px + JT[r, c, 0]; ry = py + JT[r, c, 1]; _him(SKR, rx, ry, s_); cs = 1 / math.sqrt(1 + px * px + py * py); fr = .055 + .945 * (1 - cs) ** 5 + sol[7]
                if sol[6] > 0: d2 = (rx - sol[0]) ** 2 + (ry - sol[1]) ** 2; g2 = sol[6] * math.exp(-d2 / (2 * sol[2] * sol[2]))
                else: g2 = 0.
                for c_ in range(3): inn[c_] += s_[c_] * fr + g2 * sol[3 + c_]
                for c_ in range(3): o[c_] = o[c_] * (1 - gl) + inn[c_] * gl if gl < .998 else inn[c_]
class St: pass
class Hotel:
    def __init__(s, plader, fotos, fri, rum, folk, lobby):
        r = lambda n: cv2.imread(f'{plader}/{n}.png', -1).astype(f32) / 65535; g = lambda n: (lambda I: I if I.ndim == 2 else I[..., 0])(r('celle_' + n)); s.pl, s.fo, s.fr = plader, fotos, fri; q = [g(n) for n in ('op', 'ned', 'venstre', 'hoejre', 'front', 'himmel', 'vindue', 'glas')]
        s.T = pyr(np.stack(q, 2)); s.F = pyr(np.stack([g('fold') / .44 * .47, g('foldf') / .24 * .3], 2))
        def tx(n, st): return cv2.resize(cv2.imread(f'{os.path.dirname(plader)}/hent/t/{n}.jpg'), (st, st), interpolation=cv2.INTER_AREA)[..., ::-1]
        c = lin(tx('concrete_wall_008_diff', 1024)); m = c.mean((0, 1)); s.C = pyr(mix(c / m, (c / m).mean(2, keepdims=True), .5) * f32((1.0, .96, .90)))
        a = lin(tx('asphalt_02_diff', 1024)); n = tx('asphalt_02_nor', 1024).astype(f32) / 127.5 - 1; d = cv2.GaussianBlur(np.tile(cv2.resize(stoej(1024, 1024, 330, 8, 4), (1024, 1024)), (1, 1)), (0, 0), 3); x = np.linspace(0, 1, 1024, dtype=f32); b = np.minimum(1, np.minimum(x, 1 - x) * 8); b = b[None] * b[:, None]; d = mix(.5, d, b); s.A = pyr(np.dstack([a, n[..., 0], -n[..., 1], np.clip((d - .56) / .10, 0, 1)]))
        def foto(n, k, z=256):
            I = lin(cv2.imread(f'{fotos}/{n}.jpg'))[..., ::-1]; h, w = I.shape[:2]; b = min(w, h * 1.1); x = int((w - b) * k); I = cv2.resize(I[:int(b / 1.1), x:x + int(b)], (z, z), interpolation=cv2.INTER_AREA); return np.clip(I / max(.12, np.percentile(I, 80)) * .75, 0, 1.6)
        s.R = pyrer([foto(n, k) for n, k in rum]); s.L = pyrer([foto(n, k, 1024) for n, k in lobby])
        def pers(n):
            I = cv2.imread(f'{fri}/{n}.png', -1).astype(f32); a = I[..., 3:] / 255; h, w = a.shape[:2]; I = lin(I[..., :3])[..., ::-1] * a; Q = np.zeros((max(h, w), max(h, w), 4), f32); x = (Q.shape[1] - w) // 2; y = Q.shape[0] - h; Q[y:, x:x + w] = np.dstack([I, a]); g = (I.sum(2) / 3)[a[..., 0] > .5].mean(); Q[..., :3] *= np.clip(.30 / g, .6, 2.2); return cv2.resize(Q, (256, 256), interpolation=cv2.INTER_AREA)
        s.P = pyrer([pers(n) for n in folk]); r = np.random.default_rng(41); s.r1 = r.random((NR, NC)).astype(f32); s.r2 = r.random((NR, NC)).astype(f32); s.r3 = r.random((NR, NC)).astype(f32); s.st = (.86 + .2 * cv2.resize(stoej(64, 100, 22, 5, 3), (NC, NR)) + .06 * (r.random((NR, NC)) - .5)).astype(f32); s.jt = (r.normal(0, 1, (NR, NC, 2)) * (.022, .03)).astype(f32)
        V = f32([(1, .55, .22), (1, .62, .30), (1, .70, .40), (1, .80, .58), (1, .66, .34), (.50, .66, 1.)]); s.varm = V[np.minimum((s.r2 * 5.35).astype(int), 5)]; s.ti = np.dstack([np.broadcast_to(f32((1., .97, .92)), (NR, NC, 3)) * (.88 + .16 * r.random((NR, NC, 1))), r.random((NR, NC))]).astype(f32); s.K0 = r.integers(0, len(rum), (NR, NC)).astype(np.int64)
        s.tom_paa = (s.r1 < .36).astype(f32); s.sk = {}
        y, x = np.mgrid[0:NR, 0:NC].astype(f32); s.y, s.x = y + .5, x + .5
    def tom(s, t=0., lys=1.):
        S = St(); S.t = t; S.E = s.varm * (s.tom_paa * (.45 + .75 * s.r3) * lys)[..., None]; S.O = np.where(s.r2 * 7 % 1 < .45, 0., .55 + .45 * s.r3).astype(f32); S.B = np.where((s.r3 * 13) % 1 < .12, .25 + .6 * s.r2, 0).astype(f32); S.K = s.K0; S.P = np.full((NR, NC), -1, np.int64); S.Pd = np.zeros((NR, NC, 3), f32); S.Pd[..., 1:] = (.62, 1.); S.ti = s.ti; S.glat = 0.
        S.A = np.zeros((NR, NC, 6, 3), f32); S.A[..., 5, :] = f32((.16, .24, .44)) * 1.1; S.A[..., 1, :] = f32((.10, .062, .03)) * np.exp(-(NR - s.y) / 14.)[..., None] * .8; S.A[..., 4, :] = f32((.010, .013, .022))
        S.lv = np.full((NC, 2), 1e6, f32); S.oel = f32((.95, .42, .05, 0)); S.sol = np.zeros(8, f32); S.sky = s.himmel('nat'); S.lamper = np.zeros((0, 6), f32); S.lobby = f32((1., .66, .34, .5)); S.ekstra = []; return S
    def himmel(s, n):
        """himlen (til at se paa) og den slebne, der spejler sig i ruderne: byen paa den anden side af gaden"""
        if n in s.sk: return s.sk[n]
        h, w = 640, 960; e = (1.2 - (np.arange(h) + .5) / h * 1.7)[:, None]; a = ((np.arange(w) + .5) / w - .5)[None] * 2.6; el = np.clip(e, 0, 1.2) / 1.2
        def grad(*p): return np.stack([np.interp(el, [q[0] for q in p], [q[1][i] for q in p]) for i in range(3)], 2).astype(f32) * np.ones((1, w, 1), f32)
        def foto(f): I = lin(cv2.imread(f'{s.fo}/{f}.jpg'))[..., ::-1]; return I
        yb = int(1.2 / 1.7 * h)
        if n == 'nat':
            I = grad((0, (.030, .026, .034)), (.12, (.013, .017, .032)), (.5, (.004, .007, .018)), (1, (.002, .004, .012))); pass
            q = cv2.resize(foto('skyer')[:300], (w, yb), interpolation=cv2.INTER_CUBIC); I[:yb] += q * f32((.12, .13, .2))
        elif n == 'dag':
            I = grad((0, (1.25, .62, .26)), (.10, (1.1, .55, .28)), (.28, (.72, .52, .42)), (.55, (.36, .42, .52)), (1, (.16, .25, .42))); q = cv2.resize(foto('skyer')[:300], (w, yb), interpolation=cv2.INTER_CUBIC); q = q.mean(2) / q.mean(); I[:yb] *= (.62 + .38 * np.clip(q, 0, 2.2))[..., None]
        elif n == 'skumring':
            I = grad((0, (.62, .17, .055)), (.10, (.40, .12, .07)), (.28, (.12, .062, .085)), (.6, (.028, .034, .075)), (1, (.010, .015, .042))); q = cv2.resize(foto('skyer')[:300], (w, yb), interpolation=cv2.INTER_CUBIC); q = q.mean(2) / q.mean(); I[:yb] *= (.6 + .4 * np.clip(q, 0, 2.4))[..., None]
        SK = I.copy()
        # spejlbilledet: huse paa den anden side af gaden under horisonten og lidt over
        by = foto('by'); by = cv2.resize(by[60:470], (w, int(h * .24)), interpolation=cv2.INTER_AREA); R = cv2.GaussianBlur(I, (0, 0), 3); y1 = yb + int(h * .02); y0 = y1 - by.shape[0]; m = np.clip((np.arange(by.shape[0]) / by.shape[0])[:, None] * 2.2 - .1 + .5 * (by.mean(2) > .02), 0, 1)[..., None]; dk = dict(nat=1., dag=.0, skumring=.6)[n]; R[y0:y1] = R[y0:y1] * (1 - .8 * m) + by * m * 1.6 * dk + (1 - dk) * m * .05 * R[y0:y1]; R[y1:] = R[y1 - 1:y1] * .3
        s.sk[n] = (np.ascontiguousarray(SK.astype(f32)), np.ascontiguousarray(R.astype(f32))); return s.sk[n]
    def himmel_mix(s, a, b, k): (A, B), (C, D) = s.himmel(a), s.himmel(b); return (A * (1 - k) + C * k, B * (1 - k) + D * k) if 0 < k < 1 else ((A, B) if k <= 0 else (C, D))
    def punkt(s, S, u, v, z, farve, st):
        dx, dy = u - s.x, v - s.y; w = st / (dx * dx + dy * dy + z * z) ** 1.5; q = np.stack([np.maximum(-dy, 0) * w, np.maximum(dy, 0) * w, np.maximum(-dx, 0) * w, np.maximum(dx, 0) * w, z * w], 2); S.A[..., :5, :] += q[..., None] * f32(farve)
    def lampe(s, S, u, zf, h, farve, st): S.lamper = np.vstack([S.lamper, f32([[u, zf, h, *(f32(farve) * st)]])])
    def kort(s, S, kam):
        """facaden i lille, som gaden spejler: hele huset, eller et skarpt udsnit, naar kameraet staar paa gaden"""
        N, k = 512, 4; ou, ov, sp = s.fk = np.float64((-24, -7, 112) if kam.D > 24 else (kam.cx - 12, 79.5, 24)); w = f32([0, 1, 1, 1])[None] * f32([.3, 1, 1, .8])[:, None] * .95; hel = np.minimum(1, .55 + .45 * (1 - S.O))[..., None]; Q = S.E * hel * (1 - .8 * S.B)[..., None]; ov_ = (s.y[..., None] > (S.lv[:, 0])[None, :, None]) * S.oel[3]; Q = Q * (1 - ov_) + ov_ * S.oel[:3]
        V = np.repeat(np.repeat(Q, k, 0), k, 1) * np.tile(w, (NR, NC))[..., None]; V += np.repeat(np.repeat(S.A.sum(2) * .06, k, 0), k, 1); z = N / sp; M_ = f32([[z / k, 0, -ou * z], [0, z / k, -ov * z]]); M = cv2.warpAffine(V, M_, (N, N), flags=cv2.INTER_LINEAR)
        if not hasattr(s, 'lob'):
            I = np.zeros((84, 25 * 108, 3), f32)
            for i in range(25): q = s.L[0][(i * 3 + 1) % len(s.L[0])][s.L[1][2]:s.L[1][2] + s.L[2][2] ** 2].reshape(s.L[2][2], s.L[2][2], 3); I[11:82, i * 108 + 5:i * 108 + 103] = cv2.resize(q, (98, 71), interpolation=cv2.INTER_AREA)
            s.lob = I
        kx = z * 2.56 / 108; cv2.warpAffine(s.lob * S.lobby[:3], f32([[kx, 0, -ou * z], [0, 2 * z / 84, (100 - ov) * z]]), (N, N), dst=M, flags=cv2.INTER_AREA if kx < .4 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_TRANSPARENT)
        for (n, u, v, bb, hh, kk) in S.ekstra:
            I = s.skiltet(n)[1]; q = cv2.resize(I[..., :3], (max(2, int(bb * z)), max(2, int(hh * z))), interpolation=cv2.INTER_AREA) * f32(kk) * 1.6; x, y = int((u - bb / 2 - ou) * z), int((v - hh / 2 - ov) * z); xa, ya = max(0, x), max(0, y)
            if x + q.shape[1] <= 0 or y + q.shape[0] <= 0 or x >= N or y >= N: continue
            U = M[ya:y + q.shape[0], xa:x + q.shape[1]]; U += q[ya - y:ya - y + U.shape[0], xa - x:xa - x + U.shape[1]]
        return pyr(M)
    def tag(s, S, k):
        L = np.zeros((HH, W, 3), f32); s.fk = np.float64((-24, -7, 112)); FT = s.kort(S, k) if k.pkt(k.cx, G)[1] < HH + 5 else s.__dict__.setdefault('_f0', pyr(np.zeros((512, 512, 3), f32))); c = np.ascontiguousarray
        _facade(L, np.float64([k.cx, k.cv, k.D, k.p, k.r, F]), c(S.E.astype(f32)), f32([S.glat]), c(S.O.astype(f32)), c(S.B.astype(f32)), c(S.K), c(S.P), c(S.Pd), c(S.ti), s.st, s.jt, c(S.A.reshape(NR, NC, 18).astype(f32)), c(S.lv.astype(f32)), S.oel.astype(f32), S.sky[0], S.sky[1], S.sol.astype(f32), *s.T, *s.F, *s.C, *s.R, *s.P, *s.A, *FT, s.fk, *s.L, S.lamper.astype(f32), S.lobby.astype(f32), float(S.t)); return L
    @functools.lru_cache(16)
    def skiltet(s, n):
        a, b = (cv2.imread(f'{s.pl}/{n}_{q}.png', -1).astype(f32)[..., [2, 1, 0, 3]] / 65535 for q in ('ude', 'on')); a[..., :3] *= a[..., 3:]; return a, b
    def laeg(s, L, I, M, lys=1., alfa=1., bl=0.):
        """I = premultipliceret RGBA (lineaert), M = 3x3 fra billedet til skaermen"""
        h, w = I.shape[:2]; P = cv2.perspectiveTransform(f32([[[0, 0], [w, 0], [w, h], [0, h]]]), M.astype(np.float64))[0]; x0, y0 = np.maximum(np.floor(P.min(0)).astype(int) - 2, 0); x1, y1 = np.ceil(P.max(0)).astype(int) + 3; x1, y1 = min(x1, W), min(y1, HH)
        if x1 <= x0 or y1 <= y0: return L
        z = max(abs(P[1] - P[0]).max() / w, 1e-3); m = 1
        while z * m < .6 and min(I.shape[:2]) > 8: I = cv2.resize(I, (I.shape[1] // 2, I.shape[0] // 2), interpolation=cv2.INTER_AREA); m *= 2
        D = np.diag([w / I.shape[1], h / I.shape[0], 1.]); T = np.float64([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]); Q = cv2.warpPerspective(I, T @ M @ D, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
        if bl > .5: Q = bloed(Q, bl)
        U = L[y0:y1, x0:x1]; U *= 1 - Q[..., 3:] * alfa; U += Q[..., :3] * f32(lys) * alfa; return L
    def hom(s, kam, u0, v0, u1, v1, z, w, h, vink=0.):
        cu, cv_ = (u0 + u1) / 2, (v0 + v1) / 2; ca, sa = math.cos(vink), math.sin(vink); P = [(cu + ca * (a - cu) - sa * (b - cv_), cv_ + sa * (a - cu) + ca * (b - cv_)) for a, b in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]; Q = [kam.pkt(a, b, z)[:2] for a, b in P]; return cv2.getPerspectiveTransform(f32([[0, 0], [w, 0], [w, h], [0, h]]), f32(Q))
    def skilt(s, L, S, kam, n, u, v, b, h, k, z=0., omg=(.10, .10, .14)):
        """n = 'tag' | 'hotel' | 'lygte'. k = lysets farve (0 = slukket)"""
        A, B = s.skiltet(n); I = A.copy(); I[..., :3] = A[..., :3] * f32(omg) + B[..., :3] * f32(k); return s.laeg(L, I, s.hom(kam, u - b / 2, v - h / 2, u + b / 2, v + h / 2, z, I.shape[1], I.shape[0]))
    def stjerner(s, L, kam, k=1.):
        """smaa, skarpe stjerner i den frie himmel"""
        if not hasattr(s, 'stj'): r = np.random.default_rng(4); n = 3400; s.stj = np.stack([r.uniform(-1.1, 1.1, n), r.uniform(.03, 1.3, n) ** .8, np.minimum(.5 / r.random(n) ** .8, 9.), r.uniform(.75, 1.1, n), r.uniform(.8, 1.35, n)], 1)
        cp, sp, cr, sr = math.cos(kam.p), math.sin(kam.p), math.cos(kam.r), math.sin(kam.r); a, b = np.tan(s.stj[:, 0]), -np.tan(s.stj[:, 1]); y, q = b * cp + sp, -b * sp + cp; x, y = a / q * F, y / q * F; X, Y = W / 2 + cr * x - sr * y, HH / 2 + sr * x + cr * y; m = (q > .1) & (X > 2) & (X < W - 3) & (Y > 2) & (Y < HH - 3)
        for x, y, (_, e, st, f1, f2) in zip(X[m], Y[m], s.stj[m]):
            rx, ry = (x - W / 2) / F, (y - HH / 2) / F; dv = ry * cp - sp; dz = cp + ry * sp; u = kam.cx + rx * kam.D / dz; v = kam.cv + dv * kam.D / dz
            if v > -1.3 and -.05 < u < NC + .05: continue
            i, j = int(x), int(y); fx, fy = x - i, y - j; w = f32([[(1 - fx) * (1 - fy), fx * (1 - fy)], [(1 - fx) * fy, fx * fy]]); L[j:j + 2, i:i + 2] += (w * st * k * min(1., 3 * e))[..., None] * f32((f1, .9, f2))
        return L
    def roert(s, L, a, b, n=None):
        """uskarpheden, naar kameraet flytter sig fra a til b, mens lukkeren er aaben"""
        P = [(a.cx + i * a.D * .3, a.cv + j * a.D * .5) for i in (-1, 1) for j in (-1, 1)]; A, B = f32([a.pkt(*p)[:2] for p in P]), f32([b.pkt(*p)[:2] for p in P]); d = np.abs(A - B).max()
        if d < 3: return L
        n = min(18, max(3, int(d / 5))); q = cv2.resize(L, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) if d > 60 else L; z = .5 if d > 60 else 1.; O = np.zeros_like(q)
        for i in range(n): k = (i + .5) / n - .5; O += cv2.warpPerspective(q, cv2.getPerspectiveTransform(A * z, (A + (B - A) * k) * z), (q.shape[1], q.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        O /= n; return cv2.resize(O, (W, HH), interpolation=cv2.INTER_LINEAR) if z < 1 else O
    def foran(s, L, kam, I, u, v, b, z=1., vink=0., lys=1., alfa=1., bl=0., skygge=0., hoej=None):
        h = hoej or b * I.shape[0] / I.shape[1]
        if skygge > 0: Q = np.zeros((I.shape[0] // 4 + 1, I.shape[1] // 4 + 1, 4), f32); Q[..., 3] = cv2.resize(I[..., 3], (Q.shape[1], Q.shape[0]), interpolation=cv2.INTER_AREA); s.laeg(L, Q, s.hom(kam, u - b / 2 + z * .3, v - h / 2 + z * .5, u + b / 2 + z * .3, v + h / 2 + z * .5, 0, Q.shape[1], Q.shape[0], vink), 0., skygge, bl=max(2., .25 * z * kam.pkt(u, v)[2]))
        return s.laeg(L, I, s.hom(kam, u - b / 2, v - h / 2, u + b / 2, v + h / 2, z, I.shape[1], I.shape[0], vink), lys, alfa, bl)

"""PLASTIKPOSEN: en gennemsigtig pose med vand, regnet ud som en rigtig linse (numba). Een ting i 3D. Alt andet i billedet er fotos.
    P = Pose()                              formen: drawbe og hjerte
    I = P.tegn(B, E, t, sted, ...)          B = billedet bag posen (lineaert, H+2M x W+2M x 3), E = rundt-om-billedet (equirekt), sted = dict(x, y, s, ...)
Vandet bryder lyset (n = 1.333), saa verden bagved staar paa hovedet i posen, og fisken bliver stoerre ved midten og klemt sammen ved kanten.
Enheder: posen er 2 hoej og 1.6 bred. s = px pr. enhed. x mod hoejre, y op, z mod kameraet. Midten (0, 0) er posens tyngdepunkt, knuden er i y = 1.02."""
import math, functools, numpy as np, cv2, numba as nb
f32 = np.float32; NA, NT = 300, 640; CY = -.10
AL = (math.pi * np.linspace(0, 1, NA) ** 1.5)          # taet ved knuden
TH = np.linspace(0, 2 * math.pi, NT + 1)
PROFIL = np.array([(1.02, .050), (.98, .055), (.93, .085), (.86, .150), (.76, .255), (.62, .390), (.45, .520), (.25, .640), (.05, .725), (-.15, .775), (-.35, .785), (-.55, .745), (-.72, .650), (-.85, .510), (-.94, .330), (-.985, .160), (-1.0, 0.)])
def _profil_rho():
    from numpy import interp
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(PROFIL, axis=0).T))]; k = np.linspace(0, d[-1], 4000); y, r = interp(k, d, PROFIL[:, 0]), interp(k, d, PROFIL[:, 1]); g = np.exp(-.5 * (np.arange(-120, 121) / 45) ** 2); g /= g.sum(); y2, r2 = np.convolve(np.pad(y, 120, 'edge'), g, 'valid'), np.convolve(np.pad(r, 120, 'reflect', reflect_type='odd'), g, 'valid'); y2[0], r2[0] = y[0], r[0]; r2 = np.maximum(r2, 0); a = np.arctan2(r2, y2 - CY); return interp(AL, a, np.hypot(r2, y2 - CY))
def _hjerte_rho():
    """et rundt hjerte i 3D: roden af den kendte ligning (x2 + 9/4 z2 + y2 - 1)3 - x2 y3 - 9/80 z2 y3 = 0 langs hver retning"""
    A, T = np.meshgrid(AL, TH, indexing='ij'); dx, dy, dz = np.sin(A) * np.sin(T), np.cos(A), np.sin(A) * np.cos(T); lo = np.full(A.shape, .02); hi = np.full(A.shape, 1.6)
    def F(r): x, y, z = r * dx, r * dy + .10, r * dz; q = x * x + 1.55 * z * z + y * y - 1; return q ** 3 - x * x * y ** 3 - .1125 * z * z * y ** 3
    for r in np.linspace(1.5, .1, 160): m = F(np.full(A.shape, r)) > 0; hi = np.where(m & (hi > r), r, hi)
    lo = hi - .012
    for _ in range(12): c = .5 * (lo + hi); m = F(c) > 0; hi = np.where(m, c, hi); lo = np.where(m, lo, c)
    return (.90 * hi).astype(np.float64)
@nb.njit(fastmath=True, cache=True)
def _net(R, V, N, CYb):
    na, nt = R.shape
    for i in range(na):
        a = AL_[i]; sa, ca = math.sin(a), math.cos(a)
        for j in range(nt):
            th = TH_[j]; V[i, j, 0] = R[i, j] * sa * math.sin(th); V[i, j, 1] = R[i, j] * ca + CYb; V[i, j, 2] = R[i, j] * sa * math.cos(th)
    for i in range(na):
        for j in range(nt - 1):
            i0, i1 = max(0, i - 1), min(na - 1, i + 1); j0, j1 = (j - 1) % (nt - 1), (j + 1) % (nt - 1); ax = V[i1, j, 0] - V[i0, j, 0]; ay = V[i1, j, 1] - V[i0, j, 1]; az = V[i1, j, 2] - V[i0, j, 2]; bx = V[i, j1, 0] - V[i, j0, 0]; by = V[i, j1, 1] - V[i, j0, 1]; bz = V[i, j1, 2] - V[i, j0, 2]
            nx = ay * bz - az * by; ny = az * bx - ax * bz; nz = ax * by - ay * bx; l = math.sqrt(nx * nx + ny * ny + nz * nz)
            if l < 1e-12: nx, ny, nz, l = 0., (1. if i < na // 2 else -1.), 0., 1.
            N[i, j, 0] = nx / l; N[i, j, 1] = ny / l; N[i, j, 2] = nz / l
        for k in range(3): N[i, nt - 1, k] = N[i, 0, k]
AL_, TH_ = AL.copy(), TH.copy()
@nb.njit(fastmath=True, cache=True)
def _raster(V, N, S, cx, cy, D, G, bag):
    """G = (h, w, 7): dybde, pkt xyz, normal xyz. bag = tegn den side, der vender vaek (den bageste)"""
    H, W = G.shape[:2]; na, nt = V.shape[:2]
    for i in range(H):
        for j in range(W): G[i, j, 0] = 1e9 if bag else -1e9
    for i in range(na - 1):
        for j in range(nt - 1):
            for q in range(2):
                if q == 0: ids = ((i, j), (i + 1, j), (i, j + 1))
                else: ids = ((i + 1, j), (i + 1, j + 1), (i, j + 1))
                X = [0., 0., 0.]; Y = [0., 0., 0.]
                for k in range(3): a, b = ids[k]; f = D / (D - V[a, b, 2]); X[k] = cx + S * V[a, b, 0] * f; Y[k] = cy - S * V[a, b, 1] * f
                ar = (X[1] - X[0]) * (Y[2] - Y[0]) - (X[2] - X[0]) * (Y[1] - Y[0])
                if abs(ar) < 1e-9 or (ar < 0) == bag: continue
                x0 = max(0, int(math.ceil(min(X[0], X[1], X[2]) - .5))); x1 = min(W - 1, int(math.floor(max(X[0], X[1], X[2]) - .5))); y0 = max(0, int(math.ceil(min(Y[0], Y[1], Y[2]) - .5))); y1 = min(H - 1, int(math.floor(max(Y[0], Y[1], Y[2]) - .5)))
                for y in range(y0, y1 + 1):
                    for x in range(x0, x1 + 1):
                        px, py = x + .5, y + .5; w0 = ((X[1] - px) * (Y[2] - py) - (X[2] - px) * (Y[1] - py)) / ar; w1 = ((X[2] - px) * (Y[0] - py) - (X[0] - px) * (Y[2] - py)) / ar; w2 = 1 - w0 - w1
                        if w0 < -1e-4 or w1 < -1e-4 or w2 < -1e-4: continue
                        z = w0 * V[ids[0]][2] + w1 * V[ids[1]][2] + w2 * V[ids[2]][2]
                        if (z > G[y, x, 0]) if not bag else (z < G[y, x, 0]):
                            G[y, x, 0] = z
                            for k in range(3): G[y, x, 1 + k] = w0 * V[ids[0][0], ids[0][1], k] + w1 * V[ids[1][0], ids[1][1], k] + w2 * V[ids[2][0], ids[2][1], k]; G[y, x, 4 + k] = w0 * N[ids[0][0], ids[0][1], k] + w1 * N[ids[1][0], ids[1][1], k] + w2 * N[ids[2][0], ids[2][1], k]
@nb.njit(fastmath=True, inline='always')
def _bi(T, y, x, k):
    h, w = T.shape[0], T.shape[1]
    if y < 0: y = 0.
    if x < 0: x = 0.
    if y > h - 1.001: y = h - 1.001
    if x > w - 1.001: x = w - 1.001
    i = int(y); j = int(x); fy = y - i; fx = x - j
    return (T[i, j, k] * (1 - fx) + T[i, j + 1, k] * fx) * (1 - fy) + (T[i + 1, j, k] * (1 - fx) + T[i + 1, j + 1, k] * fx) * fy
@nb.njit(fastmath=True, inline='always')
def _env(E, dx, dy, dz, k):
    h, w = E.shape[0], E.shape[1]; u = (math.atan2(dx, -dz) / (2 * math.pi) + .5) * w; v = math.acos(max(-1., min(1., dy))) / math.pi * h; return _bi(E, v - .5, u - .5, k)
@nb.njit(fastmath=True, inline='always')
def _tab(R, px, py, pz):
    """|p| / rho(retning): under 1 er inde i posen"""
    q = py - CY; l = math.sqrt(px * px + q * q + pz * pz) + 1e-9; a = math.acos(max(-1., min(1., q / l))) / math.pi; i = a ** (2. / 3.) * (NA - 1); th = math.atan2(px, pz)
    if th < 0: th += 2 * math.pi
    j = th / (2 * math.pi) * NT; ii = min(int(i), NA - 2); jj = min(int(j), NT - 1); fi, fj = i - ii, j - jj
    return l / ((R[ii, jj] * (1 - fj) + R[ii, jj + 1] * fj) * (1 - fi) + (R[ii + 1, jj] * (1 - fj) + R[ii + 1, jj + 1] * fj) * fi), i, j
@nb.njit(fastmath=True, inline='always')
def _ntab(N, i, j, k):
    ii = min(int(i), NA - 2); jj = min(int(j), NT - 1); fi, fj = i - ii, j - jj; return (N[ii, jj, k] * (1 - fj) + N[ii, jj + 1, k] * fj) * (1 - fi) + (N[ii + 1, jj, k] * (1 - fj) + N[ii + 1, jj + 1, k] * fj) * fi
@nb.njit(fastmath=True, cache=True, parallel=False)
def _skyg(B, M, E, GF, GB, R, N, RO, I1, I2, S, cx, cy, D, ox, oy, niv, bt, bv, zb, toning, taet, dug, glans, fresk, zi1, zi2, SI, indlys, tb, TR, UD):
    """posen lagt oven paa UD (som allerede er billedet bagved). RO = verden -> pose (rotation), I1/I2 = fisk og ting i vandet (praemultipliceret, foran/bagest), SI = px pr. enhed i dem"""
    H, W = GF.shape[:2]; eta = 1 / 1.333; hb, wb = B.shape[:2]; hi, wi = I1.shape[:2]
    for y in range(H):
        for x in range(W):
            if GF[y, x, 0] < -1e8: continue
            px, py, pz = GF[y, x, 1], GF[y, x, 2], GF[y, x, 3]; nx, ny, nz = GF[y, x, 4], GF[y, x, 5], GF[y, x, 6]; l = 1 / math.sqrt(nx * nx + ny * ny + nz * nz + 1e-12); nx *= l; ny *= l; nz *= l
            # synsstraalen i verden
            vx = (x + .5 - cx) / S; vy = -(y + .5 - cy) / S; vz = -D; l = 1 / math.sqrt(vx * vx + vy * vy + vz * vz); vx *= l; vy *= l; vz *= l; c1 = -(vx * nx + vy * ny + vz * nz)
            if c1 < .02: c1 = .02
            yl = RO[1, 0] * px + RO[1, 1] * py + RO[1, 2] * pz; wl = niv + bt * math.sin(9 * px + 5 * pz + bv) + .6 * bt * math.sin(14 * pz - 7 * px - 1.7 * bv)          # vandspejlet er vandret i verden
            vand = py + tb * pz < wl; nw = 1 / math.sqrt(1 + tb * tb)
            fr = .02 + .98 * (1 - c1) ** 5 if vand else min(1., .085 + .915 * (1 - c1) ** 3.6); rx, ry, rz = vx + 2 * c1 * nx, vy + 2 * c1 * ny, vz + 2 * c1 * nz
            r0 = r1 = r2 = 0.; tr = 1.
            if not vand:                                                                       # luft: kun film. Lyset gaar lige igennem
                r0, r1, r2 = UD[y, x, 0], UD[y, x, 1], UD[y, x, 2]
                # rammer straalen vandspejlet inde i posen?
                vq = vy + tb * vz
                if vq < -1e-4:
                    s = (wl - py - tb * pz) / vq; qx, qy, qz = px + s * vx, py + s * vy, pz + s * vz; lx = RO[0, 0] * qx + RO[0, 1] * qy + RO[0, 2] * qz; ly = RO[1, 0] * qx + RO[1, 1] * qy + RO[1, 2] * qz; lz = RO[2, 0] * qx + RO[2, 1] * qy + RO[2, 2] * qz; g, _, _ = _tab(R, lx, ly, lz)
                    if g < 1:
                        hx = bt * 9 * math.cos(9 * qx + 5 * qz + bv) - bt * 4.2 * math.cos(14 * qz - 7 * qx - 1.7 * bv); hz = bt * 5 * math.cos(9 * qx + 5 * qz + bv) + bt * 8.4 * math.cos(14 * qz - 7 * qx - 1.7 * bv); hz -= tb; m = 1 / math.sqrt(hx * hx + hz * hz + 1); wx, wy, wz = -hx * m, m, -hz * m; cc = max(.03, -(vx * wx + vy * wy + vz * wz)); f2 = .02 + .98 * (1 - cc) ** 5
                        kx, ky, kz = vx + 2 * cc * wx, vy + 2 * cc * wy, vz + 2 * cc * wz; ran = max(0., min(1., (1 - g) * 14)); b_ = .55 + .45 * ran
                        ax = lx * SI + wi / 2; az = hi / 2 - (ly - .10 + lz * .25) * SI
                        for k in range(3):
                            q = r0 if k == 0 else (r1 if k == 1 else r2); q = q * .55 * (1 - f2) + _env(E, kx, ky, kz, k) * min(1., f2 * 1.6) + .012 * toning[k]; q = q * b_ + (1 - ran) * .05 * (.4 + fresk)
                            if k == 0: r0 = q
                            elif k == 1: r1 = q
                            else: r2 = q
                op = 1 - math.exp(-.060 / c1); r0 = r0 * (1 - op) + op * .10 * indlys[0]; r1 = r1 * (1 - op) + op * .11 * indlys[1]; r2 = r2 * (1 - op) + op * .13 * indlys[2]
            else:
                k_ = 1 - eta * eta * (1 - c1 * c1); q = eta * c1 - math.sqrt(k_); dx, dy, dz = eta * vx + q * nx, eta * vy + q * ny, eta * vz + q * nz
                qx, qy, qz = px, py, pz; vej = 0.; sidst = 0.; op_ = False
                for st in range(24):                                                            # gaa gennem vandet til bagsiden
                    s = .085; nxq, nyq, nzq = qx + dx * s, qy + dy * s, qz + dz * s
                    dn = (dy + tb * dz) * nw
                    if nyq + tb * nzq > wl and dn > 0 and not op_: dy -= 2 * dn * nw; dz -= 2 * dn * nw * tb; op_ = True; continue            # under vandspejlet: total tilbagekastning
                    lx = RO[0, 0] * nxq + RO[0, 1] * nyq + RO[0, 2] * nzq; ly = RO[1, 0] * nxq + RO[1, 1] * nyq + RO[1, 2] * nzq; lz = RO[2, 0] * nxq + RO[2, 1] * nyq + RO[2, 2] * nzq; g, gi, gj = _tab(R, lx, ly, lz)
                    if g > 1 and st > 0:
                        a_, b_ = 0., s
                        for _ in range(7):
                            m = .5 * (a_ + b_); lx = RO[0, 0] * (qx + dx * m) + RO[0, 1] * (qy + dy * m) + RO[0, 2] * (qz + dz * m); ly = RO[1, 0] * (qx + dx * m) + RO[1, 1] * (qy + dy * m) + RO[1, 2] * (qz + dz * m); lz = RO[2, 0] * (qx + dx * m) + RO[2, 1] * (qy + dy * m) + RO[2, 2] * (qz + dz * m); g, gi, gj = _tab(R, lx, ly, lz)
                            if g > 1: b_ = m
                            else: a_ = m
                        qx += dx * a_; qy += dy * a_; qz += dz * a_; vej += a_; break
                    qx, qy, qz = nxq, nyq, nzq; vej += s
                # normal paa bagsiden (pose -> verden er den transponerede)
                n0, n1, n2 = _ntab(N, gi, gj, 0), _ntab(N, gi, gj, 1), _ntab(N, gi, gj, 2); ax = RO[0, 0] * n0 + RO[1, 0] * n1 + RO[2, 0] * n2; ay = RO[0, 1] * n0 + RO[1, 1] * n1 + RO[2, 1] * n2; az = RO[0, 2] * n0 + RO[1, 2] * n1 + RO[2, 2] * n2; l = 1 / math.sqrt(ax * ax + ay * ay + az * az + 1e-12); ax *= l; ay *= l; az *= l
                c2 = dx * ax + dy * ay + dz * az
                if c2 < .02: c2 = .02
                k_ = 1 - 1.333 ** 2 * (1 - c2 * c2); tot = 0.
                if k_ > 0: q = math.sqrt(k_) - 1.333 * c2; ex, ey, ez = 1.333 * dx + q * ax, 1.333 * dy + q * ay, 1.333 * dz + q * az; f2 = .02 + .98 * (1 - math.sqrt(k_)) ** 5
                else: ex, ey, ez = dx - 2 * c2 * ax, dy - 2 * c2 * ay, dz - 2 * c2 * az; f2 = 0.; tot = 1.
                # verden bagved: planen i z = -zb er billedet B, ellers rundt-om-billedet
                kant = 0.; bx = by = 0.
                if ez < -.12:
                    s = (-zb - qz) / ez; hx_, hy_ = qx + ex * s, qy + ey * s; f = S * D / (D + zb); bx = cx + hx_ * f + M + ox; by = cy - hy_ * f + M + oy; e_ = min(bx, wb - 1 - bx, by, hb - 1 - by); kant = max(0., min(1., e_ / 110.)) * min(1., (-ez - .12) * 5)
                r_ = [0., 0., 0.]
                for k in range(3):
                    q = 0.
                    if kant > 0: q += kant * _bi(B, by - .5, bx - .5, k)
                    if kant < 1: q += (1 - kant) * _env(E, ex, ey, ez, k) * (.72 if tot > 0 else 1.)
                    r_[k] = q * (1 - f2) * math.exp(-vej * taet[k]) + toning[k] * (1 - math.exp(-vej * .55))
                # tingene i vandet: straalen skaerer to lag
                for lag in range(2):
                    z_ = zi2 if lag == 0 else zi1; T = I2 if lag == 0 else I1
                    if abs(dz) < 1e-3: continue
                    s = (z_ - pz) / dz
                    if s < 0 or s > vej + .03: continue
                    hx_, hy_ = px + dx * s, py + dy * s; lx = RO[0, 0] * hx_ + RO[0, 1] * hy_ + RO[0, 2] * z_; ly = RO[1, 0] * hx_ + RO[1, 1] * hy_ + RO[1, 2] * z_; u, v = lx * SI + wi / 2 - .5, hi / 2 - ly * SI - .5
                    if u < 1 or v < 1 or u > wi - 2 or v > hi - 2: continue
                    al = _bi(T, v, u, 3)
                    if al > .002:
                        for k in range(3): r_[k] = r_[k] * (1 - al) + _bi(T, v, u, k) * math.exp(-s * taet[k])
                r0, r1, r2 = r_[0], r_[1], r_[2]
                # bagsidens genskin gennem vandet
                kx, ky, kz = dx - 2 * c2 * ax, dy - 2 * c2 * ay, dz - 2 * c2 * az
                for k in range(3):
                    q = _env(E, kx, ky, kz, k) * (.020 + .25 * (1 - c2) ** 4) * .8 * glans
                    if k == 0: r0 += q
                    elif k == 1: r1 += q
                    else: r2 += q
                tr = 1 - fr
                me = abs(py + tb * pz - wl)
                if me < .022: q = (1 - me / .022) ** 2; r0 = r0 * (1 - .45 * q) + .05 * q * indlys[0]; r1 = r1 * (1 - .45 * q) + .055 * q * indlys[1]; r2 = r2 * (1 - .45 * q) + .065 * q * indlys[2]          # kanten, hvor vandet hoerer op
            if TR.shape[0] > 8:
                lx = RO[0, 0] * px + RO[0, 1] * py + RO[0, 2] * pz; ly = RO[1, 0] * px + RO[1, 1] * py + RO[1, 2] * pz; lz = RO[2, 0] * px + RO[2, 1] * py + RO[2, 2] * pz
                if lz > 0:
                    u = (math.atan2(lx, lz) / 2.6 + .5) * TR.shape[1]; v = (.5 - ly * .5) * TR.shape[0]
                    if u > 1 and v > 1 and u < TR.shape[1] - 2 and v < TR.shape[0] - 2: al = _bi(TR, v, u, 3); li = .25 + .75 * max(0., nx * -.45 + ny * .45 + nz * .77); r0 = r0 * (1 - al) + _bi(TR, v, u, 0) * li * indlys[0]; r1 = r1 * (1 - al) + _bi(TR, v, u, 1) * li * indlys[1]; r2 = r2 * (1 - al) + _bi(TR, v, u, 2) * li * indlys[2]
            # dug paa ydersiden
            if dug > 0:
                gr = .30 * (r0 + r1 + r2) / 3 + .035; r0 = r0 * (1 - dug) + dug * gr * indlys[0]; r1 = r1 * (1 - dug) + dug * gr * 1.05 * indlys[1]; r2 = r2 * (1 - dug) + dug * gr * 1.2 * indlys[2]
            # forsidens genskin
            sp = fr * glans; r0 = r0 * tr + _env(E, rx, ry, rz, 0) * sp; r1 = r1 * tr + _env(E, rx, ry, rz, 1) * sp; r2 = r2 * tr + _env(E, rx, ry, rz, 2) * sp
            # bagsidens film i luften
            if not vand and GB[y, x, 0] < 1e8:
                nx, ny, nz = GB[y, x, 4], GB[y, x, 5], GB[y, x, 6]; l = 1 / math.sqrt(nx * nx + ny * ny + nz * nz + 1e-12); nx *= -l; ny *= -l; nz *= -l; c = max(.02, -(vx * nx + vy * ny + vz * nz)); f3 = min(1., .07 + .93 * (1 - c) ** 3.8) * .9 * glans
                if GB[y, x, 2] + tb * GB[y, x, 3] > wl: kx, ky, kz = vx + 2 * c * nx, vy + 2 * c * ny, vz + 2 * c * nz; r0 += _env(E, kx, ky, kz, 0) * f3; r1 += _env(E, kx, ky, kz, 1) * f3; r2 += _env(E, kx, ky, kz, 2) * f3
            UD[y, x, 0] = r0; UD[y, x, 1] = r1; UD[y, x, 2] = r2
def drej(gir=0., niks=0., krang=0.):
    a, b, c = map(math.radians, (gir, niks, krang)); Y = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); X = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]]); Z = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]]); return Z @ X @ Y
class Pose:
    def __init__(s, seed=3):
        s.draabe = _profil_rho()[:, None] * np.ones((1, NT + 1)); s.hj = _hjerte_rho(); A, T = np.meshgrid(AL, TH, indexing='ij'); s.A, s.T = A, T; r = np.random.default_rng(seed)
        # folder: taette laeg ved knuden, der loeber ud i svage rynker
        n = np.zeros_like(A)
        for k, am in ((7, .30), (11, .42), (16, .40), (23, .26), (31, .15)): p, tw = r.uniform(0, 7), r.normal(0, 1.4); q = np.cos(k * T + p + tw * A + .6 * np.sin(2 * T + p)); n += am * (1 - np.abs(q)) ** 1.0 - am * .36
        s.laeg = n * (np.exp(-(A / .36) ** 1.6) * .30 + np.exp(-(A / .95) ** 2.4) * .055)
        n = np.zeros_like(A)
        for k in range(26): a0, t0 = r.uniform(.7, 2.9), r.uniform(0, 6.28); v = r.uniform(-.9, .9); da = A - a0; dt = (T - t0 + math.pi) % (2 * math.pi) - math.pi; dt = dt * np.sin(np.clip(a0, .4, 2.7)); q = da * math.sin(v) + dt * math.cos(v); l = da * math.cos(v) - dt * math.sin(v); n += r.uniform(.4, 1) * np.exp(-(q / r.uniform(.018, .05)) ** 2 - (l / r.uniform(.2, .55)) ** 2)
        s.ryn = -n * .0042; s.ryn[:, -1] = s.ryn[:, 0]
        n = np.zeros_like(A)
        for k in range(46): a0, t0 = r.uniform(.12, .95) ** .8, r.uniform(0, 6.28); v = r.normal(0, .5); q0 = r.uniform(.010, .028); da = A - a0; dt = ((T - t0 + math.pi) % (2 * math.pi) - math.pi) * max(.25, math.sin(a0) + .15); q = da * math.sin(v) + dt * math.cos(v); l = da * math.cos(v) - dt * math.sin(v); n += r.choice((-1, 1)) * r.uniform(.4, 1) * np.exp(-np.abs(q / q0) ** 1.4 - (l / r.uniform(.08, .30)) ** 2)
        s.ryn = s.ryn + n * .011 * np.exp(-(A / 1.05) ** 5); s.ryn[:, -1] = s.ryn[:, 0]
        hj = lambda c: np.exp(-(((A - c) / .20) ** 2)) * np.abs(np.sin(T)) ** 14; s.oerer = .20 * hj(2.52); s.flad = -.05 * np.exp(-(((A - 2.7) / .5) ** 2)) * np.cos(T) ** 2
        # flosset plastik over knuden
        s.fA = np.linspace(0, 1, 46)
    def rho(s, hjerte=0., modes=(), buler=()):
        """modes = [(l, m, amplitude)]: poseblobbens dirren"""
        R = s.draabe * (1 + s.laeg + s.ryn + s.oerer + s.flad)
        if hjerte: h = s.hj * (1 + .45 * s.laeg + s.ryn); R = R * (1 - hjerte) + h * hjerte
        d = np.zeros_like(R); mask = np.clip((s.A - .25) / .8, 0, 1)
        for l, m, a in modes:
            if abs(a) < 1e-5: continue
            c = np.cos(s.A); g = {1: c, 2: 1.5 * c * c - .5, 3: 2.5 * c ** 3 - 1.5 * c}.get(l); g = np.cos(l * s.A) if g is None else g; d += a * g * (np.cos(m * s.T) if m else 1)
        for a0, t0, st, br in buler:          # tryk fra en finger, en naal eller en flamme: (vinkel fra toppen, rundt om, dybde, bredde)
            dt = (s.T - t0 + math.pi) % (2 * math.pi) - math.pi; q = ((s.A - a0) ** 2 + (dt * math.sin(a0)) ** 2) / br ** 2; d -= st * (np.exp(-q) - .35 * np.exp(-q / 6))
        return R * (1 + d * mask)
    def frynse(s, t=0., k=1.):
        """plastikken over knuden: en aaben tragt med folder"""
        u = s.fA[:, None]; T = TH[None, :: 2]; r = (.050 + .30 * u ** .8 * k) * (1 + (.30 * np.sin(7 * T + .5 + 2 * u) + .20 * np.sin(12 * T + 2) + .12 * np.sin(19 * T)) * (.35 + .65 * u)); y = 1.015 + .36 * u * (1 + .16 * np.sin(3 * T + 1) + .08 * np.sin(8 * T)) - .10 * u ** 3; V = np.stack([r * np.sin(T), y + 0 * T, r * np.cos(T) * .7], -1); ax = np.gradient(V, axis=0); at = np.gradient(V, axis=1); N = np.cross(ax, at); N = -N / (np.linalg.norm(N, axis=2, keepdims=True) + 1e-9); N[:, -1] = N[:, 0]; return V, -N
    def tegn(s, B, M, E, UD, x, y, S, gir=0., niks=7., krang=0., hjerte=0., modes=(), niv=.30, bt=.004, bv=0., zb=2.2, toning=(.004, .012, .020), taet=(.16, .07, .05), dug=0., glans=1., I1=None, I2=None, zi1=.16, zi2=-.22, SI=620., indlys=(1, 1, 1), D=5.6, ss=1, ophaeng=True, forskyd=(0, 0), tryk=None, buler=()):
        """UD (h, w, 3) = billedet, posen laegges paa. (x, y) = midten af posen i px. krang drejer om knuden. Giver knudens plads (px)"""
        RP = drej(gir, niks, 0); a = math.radians(krang); K = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]); RW = K @ RP; R = s.rho(hjerte, modes, buler); tb = math.tan(math.radians(niks)); TR = np.zeros((4, 4, 4), f32) if tryk is None else tryk; V, N = np.empty((NA, NT + 1, 3)), np.empty((NA, NT + 1, 3)); _net(R, V, N, CY); H, W = UD.shape[:2]
        kn = np.array([0, 1.02, 0.]); dv = kn - K @ kn if ophaeng else 0 * kn          # svinger om knuden
        flyt = lambda V: V @ RW.T + dv; Vw = flyt(V); Nw = N @ RW.T
        # kun udsnittet, hvor posen er
        f = D / (D - Vw[..., 2]); X, Y = x + S * Vw[..., 0] * f, y - S * Vw[..., 1] * f; Vf, Nf = s.frynse(); Vf = flyt(Vf); Nf = Nf @ RW.T; ff = D / (D - Vf[..., 2]); Xf, Yf = x + S * Vf[..., 0] * ff, y - S * Vf[..., 1] * ff
        x0, x1, y0, y1 = max(0, int(min(X.min(), Xf.min())) - 2), min(W, int(max(X.max(), Xf.max())) + 3), max(0, int(min(Y.min(), Yf.min())) - 2), min(H, int(Y.max()) + 3); k = kn @ RW.T + dv; fk = D / (D - k[2]); knude = (x + S * k[0] * fk, y - S * k[1] * fk)
        if x1 <= x0 or y1 <= y0: return knude
        h, w = y1 - y0, x1 - x0; U = UD[y0:y1, x0:x1]; Uo = U.copy(); GF, GB = np.empty((h, w, 7), f32), np.empty((h, w, 7), f32); RO = RW.T.copy(); vand0 = float(dv[1]); tom = np.zeros((4, 4, 4), f32); I1 = tom if I1 is None else I1; I2 = tom if I2 is None else I2
        # posen i sit eget koordinatsystem: flyt oejet i stedet for posen
        P = lambda V: V - dv
        _raster(P(Vw), Nw, S, x - x0 + S * dv[0], y - y0 - S * dv[1], D, GF, False); _raster(P(Vw), Nw, S, x - x0 + S * dv[0], y - y0 - S * dv[1], D, GB, True); cx, cy = x - x0 + S * dv[0], y - y0 - S * dv[1]
        arg = lambda a: np.asarray(a, np.float64)
        _skyg(B, float(M), E, GF, GB, R, N, RO, I1, I2, float(S), float(cx), float(cy), float(D), float(x0 + forskyd[0]), float(y0 + forskyd[1]), float(niv), float(bt), float(bv), float(zb), arg(toning), arg(taet), float(dug), float(glans), 1., float(zi1), float(zi2), float(SI), arg(indlys), float(tb), TR, U)
        G1, G2 = np.empty((h, w, 7), f32), np.empty((h, w, 7), f32); _raster(P(Vf), Nf, S, cx, cy, D, G1, False); _raster(P(Vf), Nf, S, cx, cy, D, G2, True); tomR = np.full((NA, NT + 1), 1e-3)
        for G in (G2, G1):          # flosset er kun film
            G[~np.isfinite(G)] = 0
            G[G[..., 0] > 1e8] = -1e9; n = G[..., 4:]; vend = np.sign(n[..., 2:]); vend[vend == 0] = 1; G[..., 4:] = n * vend; GB[..., 0] = 1e9; _skyg(B, float(M), E, G, GB, tomR, N, RO, tom, tom, float(S), float(cx), float(cy), float(D), 0., 0., -9., 0., 0., 1., arg(toning), arg(taet), 0., float(glans) * .8, 0., 0., 0., 1., arg(indlys), 0., tom, U)
        # bloed kant (posen er tegnet uden kantudjaevning)
        m = np.maximum(GF[..., 0] > -1e8, G1[..., 0] > -1e8).astype(f32); m = cv2.GaussianBlur(m, (0, 0), .8); m = np.clip((m - .32) / .5, 0, 1)[..., None]; s.maske = np.zeros((H, W), f32); s.maske[y0:y1, x0:x1] = m[..., 0]; U[:] = Uo * (1 - m) + U * m; return knude

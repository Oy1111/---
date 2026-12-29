"""DISKOKUGLEN: en rigtig spejlkugle. Hver flise er et fladt spejl, der viser rummet omkring (hdri.npy) og de farvede lamper, og hver flise kaster en lysplet ned på stoffet.
    K = Kugle(x, y, r, vinkel, lamper)     K.skygge(G)     G.efter.append(K.tegn(G.kam))     G.spot = K.pletter(G.kam)"""
from ledning import *
LAMPER = [((-.62, -.30, .72), (3.2, .35, 1.5)), ((.70, -.36, .62), (.25, 1.35, 3.2)), ((.10, .74, .66), (3.0, 1.55, .50))]                    # retning (x, y ned, z op) og farve
@functools.lru_cache(1)
def _rum(): q = np.load(os.path.join(ROD, 'hdri.npy')).astype(f32); q = cv2.resize(q, (256, 128), interpolation=cv2.INTER_AREA); return np.minimum(q, 14.)
@functools.lru_cache(1)
def _skive():
    n = 160; y, x = (np.mgrid[0:n, 0:n] + .5) / n * 2 - 1; r = np.hypot(x, y); A = np.clip((1 - r) * n / 2, 0, 1).astype(f32); Z = (np.sqrt(np.clip(1 - r * r, 0, 1)) + 1).astype(f32) * A; return Ting(np.zeros((6, n, n, 3), f32), A, Z * 1., n / 2., .8)
@njit(cache=True, fastmath=True)
def _kugle(I, cx, cy, R, ang, ti, nl, rum, LD, LF, noegle, KF):
    h, w, _ = I.shape; ct, st = math.cos(ti), math.sin(ti); EH, EW = rum.shape[:2]
    for y in range(max(0, int(cy - R - 1)), min(h, int(cy + R + 2))):
        for x in range(max(0, int(cx - R - 1)), min(w, int(cx + R + 2))):
            a = s0 = s1 = s2 = 0.
            for q in range(4):
                nx = (x + .25 + .5 * (q % 2) - cx) / R; ny = (y + .25 + .5 * (q // 2) - cy) / R; r2 = nx * nx + ny * ny
                if r2 >= 1: continue
                a += .25; nz = math.sqrt(1 - r2); yy = ny * ct - nz * st; zz = ny * st + nz * ct; la = math.asin(-1. if yy < -1 else 1. if yy > 1 else yy); lo = math.atan2(nx, zz) + ang; f = (la / math.pi + .5) * nl; i = min(nl - 1, int(f)); lc = (i + .5) / nl * math.pi - math.pi / 2; m = max(4, int(round(2 * nl * math.cos(lc)))); g = (lo / (2 * math.pi)) % 1. * m; j = int(g); u = f - i; v = g - j; e = min(min(u, 1 - u), min(v, 1 - v))
                h0 = (math.sin(i * 12.9898 + j * 78.233) * 43758.5453) % 1.; h1 = (math.sin(i * 39.346 + j * 11.135) * 24634.6345) % 1.; lc += (h0 - .5) * .05; lm = (j + .5) / m * 2 * math.pi - ang + (h1 - .5) * .05; mx = math.cos(lc) * math.sin(lm); mz0 = math.cos(lc) * math.cos(lm); my0 = math.sin(lc); my = my0 * ct + mz0 * st; mz = -my0 * st + mz0 * ct
                if e < .045: k = .10 + .25 * h0; s0 += .25 * .03 * k; s1 += .25 * .03 * k; s2 += .25 * .035 * k; continue
                rx = 2 * mz * mx; ry = 2 * mz * my; rz = 2 * mz * mz - 1; eu = int((math.atan2(rx, -ry) / (2 * math.pi) + .5) * EW) % EW; ev = min(EH - 1, int(math.acos(-1. if rz < -1 else 1. if rz > 1 else rz) / math.pi * EH)); mk = .55 + .45 * h1
                c0 = rum[ev, eu, 0] * KF[0] * mk; c1 = rum[ev, eu, 1] * KF[1] * mk; c2 = rum[ev, eu, 2] * KF[2] * mk
                if rz < 0: c0 = .010 + .05 * h1 * KF[0]; c1 = .016 + .05 * h1 * KF[1]; c2 = .035 + .06 * h1 * KF[2]
                for l in range(len(LD)):
                    d = rx * LD[l, 0] + ry * LD[l, 1] + rz * LD[l, 2]
                    if d > .80: p = ((d - .80) / .20) ** 2 * 5.; c0 += LF[l, 0] * p; c1 += LF[l, 1] * p; c2 += LF[l, 2] * p
                k = .75 + .25 * min(1., e * 6); s0 += .25 * c0 * k; s1 += .25 * c1 * k; s2 += .25 * c2 * k
            if a > 0: I[y, x, 0] = I[y, x, 0] * (1 - a) + s0; I[y, x, 1] = I[y, x, 1] * (1 - a) + s1; I[y, x, 2] = I[y, x, 2] * (1 - a) + s2
class Kugle:
    def __init__(s, x, y, r, ang, lamper=LAMPER, nl=20, tilt=-.32, styrke=1., rum=(.5, .5, .55)): s.x, s.y, s.r, s.ang, s.nl, s.ti, s.k, s.rum = x, y, r, ang, nl, tilt, styrke, rum; L = np.array([d for d, _ in lamper], np.float64); s.LD = L / np.linalg.norm(L, axis=1, keepdims=True); s.LF = np.array([f for _, f in lamper], np.float64) * styrke
    def skygge(s, G): T = _skive(); n = len(G.ting); Billede.saet(G, T, s.x, s.y, s.r * 2 / T.w, 0., 0.)          # kun skyggen: tingen selv er ikke i over-listen
    def tegn(s, kam):
        def f(I, I0): X, Y = kam.til(s.x, s.y); _kugle(I, X * SK, Y * SK, s.r * kam.z * SK, s.ang, s.ti, s.nl, _rum(), s.LD, s.LF, 0., np.array(s.rum, np.float64)); return I
        return f
    def pletter(s, kam, styrke=1., taet=.5):
        """lyspletterne: hver flise sender lampens lys videre ned på stoffet"""
        q = .5; h, w = int(BH * q), int(BW * q); S = np.zeros((h, w, 3), f32); z = kam.z * SK * q; ct, st = math.cos(s.ti), math.sin(s.ti); cx, cy = (v * SK * q for v in kam.til(s.x, s.y)); rr = math.radians(kam.r); cr_, sr_ = math.cos(rr), math.sin(rr); dl = math.pi / s.nl * .5 * .82
        for i in range(s.nl):
            la = (i + .5) / s.nl * pi - pi / 2; m = max(4, int(round(2 * s.nl * math.cos(la))))
            for j in range(m):
                lm = (j + .5) / m * 2 * pi - s.ang; n0 = np.array((math.cos(la) * math.sin(lm), math.sin(la), math.cos(la) * math.cos(lm))); n = np.array((n0[0], n0[1] * ct + n0[2] * st, -n0[1] * st + n0[2] * ct)); h0 = (math.sin(i * 12.9898 + j * 78.233) * 43758.5453) % 1.
                if h0 < taet: continue          # ikke alle fliser rammer: ellers bliver det til støj
                for d, f in zip(s.LD, s.LF):
                    nd = float(n @ d)
                    if nd < .06: continue
                    R = 2 * nd * n - d
                    if R[2] > -.10: continue
                    k = s.r * (1 + n[2]) / -R[2]; px, py = s.x + s.r * n[0] + R[0] * k, s.y + s.r * n[1] + R[1] * k; X, Y = kam.til(px, py); X *= SK * q; Y *= SK * q
                    if not (-60 < X < w + 60 and -60 < Y < h + 60): continue
                    b = (s.r * dl * 1.1 + k * .020) * z; e = np.array((R[0], R[1])) / max(1e-6, math.hypot(R[0], R[1])); e = np.array((e[0] * cr_ - e[1] * sr_, e[0] * sr_ + e[1] * cr_)); o = np.array((-e[1], e[0])); l = min(3.2, 1 / -R[2]); P = np.array([(X, Y) + e * b * l * u + o * b * v for u, v in ((-1, -.9), (1, -1), (1, 1), (-1, .9))]); g = nd * (.9 + .9 * h0) * styrke / (1 + (k / 1100) ** 2)
                    x0, y0 = np.floor(P.min(0)).astype(int) - 2; x1, y1 = np.ceil(P.max(0)).astype(int) + 3; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
                    if x1 <= x0 or y1 <= y0: continue
                    u = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillConvexPoly(u, np.round((P - (x0, y0)) * 16).astype(np.int32), 255, cv2.LINE_AA, 4); S[y0:y1, x0:x1] += (u.astype(f32) / 255 * g)[..., None] * f.astype(f32)
        S = cv2.GaussianBlur(S, (0, 0), 3.2 * z / q * 1.); return cv2.resize(S, (BW, BH), interpolation=cv2.INTER_LINEAR)

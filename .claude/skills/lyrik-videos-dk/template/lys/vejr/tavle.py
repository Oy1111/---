"""VEJRUDSIGTEN: hele København som en model set oppefra, hvor solen, skyerne og vandet er rigtige i lyset.
Kortet er OpenStreetMap: 148.771 huse med deres egen højde. Hvert hus kaster skygge efter solens stilling, og havnen glimter.
Enheder: 1 = 2,5 m = 1 px ved zoom 1. (0, 0) er kortets øverste venstre hjørne, z er op mod kameraet.
Lyset ligger i to lag: `amb` (himlen) og `sol`. En skygge tager kun solen, så alt, der ligger ovenpå, kan skygge for alt under."""
import os, sys, math, functools, numpy as np, cv2, skia, numba as nb
ROD = os.environ['ROD']; SKILL = os.environ.get('SKILL') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))
os.environ.setdefault('LYS_HENT', f'{ROD}/hent'); sys.path[:0] = [f'{SKILL}/template/lys', f'{SKILL}/template/ting']
from lys import *
H_ = H; F = 2600.; _LUT = np.power(np.arange(256, dtype=f32) / 255, 2.2); u8 = lambda a: np.clip(a * 255 + .5, 0, 255).astype(np.uint8)
LON0, LAT1, M_ = 12.455, 55.753, 2.5; KX = 111320 * math.cos(math.radians(55.68)) / M_; KY = 111320 / M_; KW, KH = 5752, 6813
def sted(lat, lon): return (lon - LON0) * KX, (LAT1 - lat) * KY
import json
TAET = json.load(open(f'{ROD}/kort/taet.json'))
@functools.lru_cache(None)
def kortet(i):
    if i < 0: return np.load(f'{ROD}/kort/tA0.npy'), np.load(f'{ROD}/kort/tB0.npy')
    return np.load(f'{ROD}/kort/A{i}.npy'), np.load(f'{ROD}/kort/B{i}.npy')
# ------------------------------------------------------------ kameraet: hænger over byen og ser ned. tip = hvor meget det læner sig bagud
class Kam:
    def __init__(s, x, y, zoom, tip=0., rul=0., my=1000.):
        s.z = F / zoom; a, c = tip, rul; Rx = np.float64([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]); Rz = np.float64([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
        s.R = Rz @ Rx; s.K = np.float64([[F, 0, W / 2], [0, F, my], [0, 0, 1]]); s.KR = s.K @ s.R; s.C = np.float64([x, y, 0]) - s.R.T @ np.float64([0, 0, s.z]); s.zoom = zoom; s.rul = rul; s.x, s.y = x, y        # ser altid lige på (x, y)
    def plan(s, z=0.): return s.KR @ np.column_stack([(1, 0, 0), (0, 1, 0), np.float64([0, 0, -z]) - s.C])
    def p(s, x, y, z=0.): q = s.plan(z) @ np.float64([x, y, 1]); return q[0] / q[2], q[1] / q[2], F / q[2]
class Sol:
    """az = hvor solen står (0 = øst/højre, 90 = nord/op, 180 = vest), el = højden i grader, farve ganget med styrken, amb = himlens lys"""
    def __init__(s, az=140., el=30., farve=(1., .86, .62), styrke=2.6, amb=(.20, .25, .33), nat=0., sky=0., skydrift=(0., 0.), vand=0., lamper=(), regn=0.):
        a, e = math.radians(az), math.radians(max(4., el)); s.d = f32((math.cos(a) * math.cos(e), -math.sin(a) * math.cos(e), math.sin(e))); s.tan = math.tan(e); s.f = f32(farve) * styrke; s.amb = f32(amb); s.nat = nat; s.sky = sky; s.drift = skydrift; s.vand = vand; s.lamper = np.float32([(*l[:3], *l[3], l[4]) for l in lamper]).reshape(-1, 7); s.regn = regn; s.az = az
@functools.lru_cache(None)
def _bol():
    """krusninger på vandet, som kan gentages"""
    n = 1024; r = np.random.default_rng(4); kx = np.fft.fftfreq(n)[None] * n; ky = np.fft.fftfreq(n)[:, None] * n; k = np.hypot(kx, ky); k[0, 0] = 1; a = np.where((k > 14) & (k < 260), k ** -1.55, 0) * np.exp(-(k / 170) ** 2); h = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * a).real; gx = np.roll(h, -1, 1) - np.roll(h, 1, 1); gy = np.roll(h, -1, 0) - np.roll(h, 1, 0); s = np.hypot(gx, gy).std() + gx.std(); return np.dstack([gx / s, gy / s]).astype(f32)
@functools.lru_cache(None)
def _skykort():
    """skyernes skygger på byen: bløde felter, som kan gentages"""
    n = 1024; r = np.random.default_rng(12); kx = np.fft.fftfreq(n)[None] * n; ky = np.fft.fftfreq(n)[:, None] * n; k = np.hypot(kx, ky); k[0, 0] = 1; a = np.where(k > 1.5, k ** -1.75, 0) * np.exp(-(k / 60) ** 2); h = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * a).real; return ((h - h.mean()) / h.std()).astype(f32)
@nb.njit(fastmath=True, cache=True)
def _by(AM, SO, A, B, Hi, d, tan, f, amb, nat, sky, dx, dy, lut, BO, SK, zoom, t, vs, L, oje, rux, ruy):
    """byen: himmellys, sol med skygge fra husene, vand med krusninger, gadelys og løse lamper"""
    h, w = A.shape[:2]; n = BO.shape[0]; hm = 34. ; sx = d[0] * rux - d[1] * ruy; sy = d[0] * ruy + d[1] * rux; lg = math.sqrt(sx * sx + sy * sy) + 1e-6; sx /= lg; sy /= lg; lmax = min(64., hm / tan * zoom); N = int(min(20, max(5, lmax / 1.6))); st = lmax / N; op = st / zoom * tan
    for i in range(h):
        for j in range(w):
            u = Hi[0, 0] * j + Hi[0, 1] * i + Hi[0, 2]; v = Hi[1, 0] * j + Hi[1, 1] * i + Hi[1, 2]; q = Hi[2, 0] * j + Hi[2, 1] * i + Hi[2, 2]; X = u / q; Y = v / q
            r = lut[A[i, j, 0]]; g = lut[A[i, j, 1]]; b = lut[A[i, j, 2]]; gg = (.3 * r + .59 * g + .11 * b); r = (gg + (r - gg) * .70) * .90; g = (gg + (g - gg) * .70) * .88; b = (gg + (b - gg) * .70) * .86; tv = A[i, j, 3] * (1 / 255.); h0 = B[i, j, 2] * (1 / 6.); em = B[i, j, 3] * (1 / 255.)
            nx = B[i, j, 0] * (1 / 127.) - 1.004; ny = B[i, j, 1] * (1 / 127.) - 1.004; vis = 1.; vand = tv > .992; ov = 0.
            if vs > 0 and not vand:
                ov = min(1., max(0., (tv - (1 - vs)) * 26.)) * min(1., max(0., (5.5 + 5 * vs - h0) * .5))
            if vand: ov = 1.
            for k in range(1, N + 1):                                             # går mod solen og ser, om noget rager op foran den
                a = i + int(sy * k * st); c = j + int(sx * k * st)
                if a < 0 or c < 0 or a >= h or c >= w: break
                z = B[a, c, 2] * (1 / 6.) - h0 - k * op
                if z > 0: vis = min(vis, 1 - min(1., z * .9 + .25))
                if vis <= 0.01: break
            if sky > 0:
                a = SK[int(Y * .42 + dy) % n, int(X * .42 + dx) % n]; vis *= 1 - sky * min(1., max(0., a * .8 + .62 ))
            nz = math.sqrt(max(.05, 1 - nx * nx - ny * ny)); lm = 0.; s0 = 0.; s1 = 0.; s2 = 0.
            if ov > 0:
                p = 1.7 if zoom > .55 else 1.; a = int(Y * p + t * 17) % n; c = int(X * p + t * 11) % n; e = int(Y * p * .53 - t * 13) % n; o = int(X * p * .53 + t * 19) % n; k1 = .11 + .10 * min(1., vs * 3); wx = (BO[a, c, 0] + BO[e, o, 0]) * k1; wy = (BO[a, c, 1] + BO[e, o, 1]) * k1; wn = 1 / math.sqrt(1 + wx * wx + wy * wy)
                nx = nx * (1 - ov) + wx * wn * ov; ny = ny * (1 - ov) + wy * wn * ov; nz = nz * (1 - ov) + wn * ov
                if not vand: r += (.040 - r) * .86 * ov; g += (.083 - g) * .86 * ov; b += (.098 - b) * .86 * ov
                vx = oje[0] - X; vy = oje[1] - Y; vz = oje[2]; iv = 1 / math.sqrt(vx * vx + vy * vy + vz * vz); hx_ = d[0] + vx * iv; hy = d[1] + vy * iv; hz = d[2] + vz * iv; ih = 1 / math.sqrt(hx_ * hx_ + hy * hy + hz * hz); nh = max(0., (nx * hx_ + ny * hy + nz * hz) * ih); s0 = 5.5 * math.exp(190 * (nh - 1)) * ov
                kr = .5 + .5 * min(1., max(-1., (wx - wy) * 2.2)); lm = .030 * kr * ov
            nl = max(0., nx * d[0] + ny * d[1] + nz * d[2]); k = .72 + .28 * nz - .22 * min(1., max(0., -nx * d[0] - ny * d[1]))
            AM[i, j, 0] = r * amb[0] * k + lm * amb[0]; AM[i, j, 1] = g * amb[1] * k + lm * amb[1]; AM[i, j, 2] = b * amb[2] * k + lm * amb[2]
            di = nl * vis * 1.25; s0 *= vis; SO[i, j, 0] = (r * di + s0) * f[0]; SO[i, j, 1] = (g * di + s0) * f[1]; SO[i, j, 2] = (b * di + s0) * f[2]
            if nat > 0: e = em * nat * (1 - .8 * ov) if not vand else 0.; AM[i, j, 0] += e * 1.25; AM[i, j, 1] += e * .66; AM[i, j, 2] += e * .22
            for m in range(L.shape[0]):
                lx = L[m, 0] - X; ly = L[m, 1] - Y; lz = L[m, 2] - h0; r2 = lx * lx + ly * ly + lz * lz
                R2 = L[m, 6] * L[m, 6]
                if r2 > R2 * 9: continue
                il = 1 / math.sqrt(r2); e = max(0., (nx * lx + ny * ly + nz * lz) * il); a = R2 / (R2 + 6 * r2); a = a * a * (1 - r2 / (R2 * 9)); e = (e * 1.5 + .15) * a; c = .10 * ov * a
                AM[i, j, 0] += (r * e + c) * L[m, 3]; AM[i, j, 1] += (g * e + c) * L[m, 4]; AM[i, j, 2] += (b * e + c) * L[m, 5]
def by(kam, sol, t):
    """-> (amb, sol) i hele billedet"""
    z = kam.zoom; i = 0 if z > .60 else 1 if z > .30 else 2; Hk = kam.plan(); x0 = y0 = 0.
    if z > .95:                                                                   # midtbyen findes også i dobbelt størrelse
        g = np.linalg.inv(Hk) @ np.float64([[0, W, W, 0], [0, 0, H_, H_], [1, 1, 1, 1]]); g = g[:2] / g[2]; tx, ty, tq, tw, th = TAET
        if g[0].min() > tx + 4 and g[0].max() < tx + tw / tq - 4 and g[1].min() > ty + 4 and g[1].max() < ty + th / tq - 4: i = -1; x0, y0 = tx, ty
    A, B = kortet(i); q = 2. ** i; T = np.float64([[q, 0, (q - 1) / 2 + x0], [0, q, (q - 1) / 2 + y0], [0, 0, 1]]); HT = Hk @ T; Hi = np.linalg.inv(Hk); fl = cv2.INTER_LINEAR
    a = cv2.warpPerspective(A, HT, (W, H_), flags=fl, borderMode=cv2.BORDER_REPLICATE); b = cv2.warpPerspective(B, HT, (W, H_), flags=fl, borderMode=cv2.BORDER_REPLICATE)
    AM = np.empty((H_, W, 3), f32); SO = np.empty((H_, W, 3), f32); _by(AM, SO, a, b, Hi, sol.d, sol.tan, sol.f, sol.amb, float(sol.nat), float(sol.sky), float(sol.drift[0]), float(sol.drift[1]), _LUT, _bol(), _skykort(), float(z), float(t), float(sol.vand), sol.lamper, f32((kam.C[0], kam.C[1], -kam.C[2])), math.cos(kam.rul), math.sin(kam.rul)); return AM, SO
# ------------------------------------------------------------ ting: farve, gennemsigtighed, buler og blankhed. De ligger på kortet eller svæver over det
class Ting:
    """alb (lineær), a, n (normaler nx, ny), gl (blankhed), em (eget lys). Gemmes som 8 bit, så de er hurtige at dreje"""
    def __init__(s, alb, a, hoej=None, gl=.35, em=None, buk=1., n=None):
        h, w = a.shape; s.w, s.h = w, h
        if hoej is not None: g = bloed(hoej, .8); nx = -cv2.Sobel(g, -1, 1, 0, ksize=3) / 8 * buk; ny = -cv2.Sobel(g, -1, 0, 1, ksize=3) / 8 * buk
        elif n is not None: nx, ny = n[..., 0], n[..., 1]
        else: nx = ny = np.zeros((h, w), f32)
        z = np.sqrt(nx * nx + ny * ny + 1); gl = np.broadcast_to(np.asarray(gl, f32), (h, w)); em = np.zeros((h, w), f32) if em is None else em
        s.A = np.dstack([u8(np.power(np.clip(alb, 0, 1), 1 / 2.2) * a[..., None]), u8(a)]); s.B = np.dstack([u8((nx / z * .5 + .5) * a), u8((ny / z * .5 + .5) * a), u8(gl * a), u8(np.clip(em, 0, 1) * a)]); s.sk = cv2.resize(a, (max(8, w // 4), max(8, h // 4)), interpolation=cv2.INTER_AREA); s.mip = [(s.A, s.B)]
        while max(s.mip[-1][0].shape[:2]) > 160 and len(s.mip) < 4: s.mip.append(tuple(cv2.resize(q, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for q in s.mip[-1]))
@nb.njit(fastmath=True, cache=True)
def _ting(AM, SO, A, B, d, f, amb, c, s, al, lys, lut, ekstra, vsol):
    h, w = A.shape[:2]
    for i in range(h):
        for j in range(w):
            a0 = A[i, j, 3] * (1 / 255.)
            if a0 < .004: continue
            q = 1 / a0; a = a0 * al; r = lut[min(255, int(A[i, j, 0] * q))]; g = lut[min(255, int(A[i, j, 1] * q))]; b = lut[min(255, int(A[i, j, 2] * q))]; m = (2 / 255.) * q; x = B[i, j, 0] * m - 1; y = B[i, j, 1] * m - 1; nx = x * c - y * s; ny = x * s + y * c; nz = math.sqrt(max(.04, 1 - nx * nx - ny * ny)); gl = B[i, j, 2] * q * (1 / 255.); em = B[i, j, 3] * q * (1 / 255.)
            nl = max(0., nx * d[0] + ny * d[1] + nz * d[2]) * vsol; hx_ = d[0]; hy = d[1]; hz = d[2] + 1; ih = 1 / math.sqrt(hx_ * hx_ + hy * hy + hz * hz); nh = max(0., (nx * hx_ + ny * hy + nz * hz) * ih); e = 8 + 220 * gl * gl; sp = (e + 8) * .035 * gl * math.exp(e * (nh - 1)) * nl
            k = .74 + .26 * nz - .30 * ny * .6; se = gl * .10 * max(0., min(1., .5 - ny * 2.4 - nx * .8)); di = nl * 1.25
            AM[i, j, 0] = AM[i, j, 0] * (1 - a) + (r * (amb[0] * k + ekstra[0]) + se * amb[0] + em * r * lys) * a; AM[i, j, 1] = AM[i, j, 1] * (1 - a) + (g * (amb[1] * k + ekstra[1]) + se * amb[1] + em * g * lys) * a; AM[i, j, 2] = AM[i, j, 2] * (1 - a) + (b * (amb[2] * k + ekstra[2]) + se * amb[2] + em * b * lys) * a
            SO[i, j, 0] = SO[i, j, 0] * (1 - a) + (r * di + sp) * f[0] * a; SO[i, j, 1] = SO[i, j, 1] * (1 - a) + (g * di + sp) * f[1] * a; SO[i, j, 2] = SO[i, j, 2] * (1 - a) + (b * di + sp) * f[2] * a
def _firk(Q, m=0): xa, ya = np.floor(Q.min(0) - m).astype(int); xb, yb = np.ceil(Q.max(0) + m).astype(int) + 1; return max(0, xa), max(0, ya), min(W, xb), min(H_, yb)
def _hjoerner(Hm, w, h): q = (Hm @ np.float64([[0, w, w, 0], [0, 0, h, h], [1, 1, 1, 1]])); return (q[:2] / q[2]).T
def laeg_ting(O, kam, sol, T_, x, y, b, rot=0., z=0., sx=1., sy=1., al=1., lys=0., skygge=1., tyk=9., mid=(.5, .5), skaerm=False, ekstra=(0, 0, 0), vsol=1., kast=None, slor=0.):
    """T_ med midten i (x, y) og bredden b. z = hvor højt den svæver. sx < 1: den drejer om sin lodrette akse. skaerm: x, y, b er px på skærmen (ZK står foran kortet)"""
    AM, SO = O; k = b / T_.w; c, s = math.cos(rot), math.sin(rot); mx, my = T_.w * mid[0], T_.h * mid[1]; S2 = np.float64([[c * k * sx, -s * k * sy, x - c * k * sx * mx + s * k * sy * my], [s * k * sx, c * k * sy, y - s * k * sx * mx - c * k * sy * my], [0, 0, 1]])
    Hm = S2 if skaerm else kam.plan(z) @ S2; zo = 1. if skaerm else kam.zoom
    if skygge > 0 and sol.f.max() * vsol > .02 and al > .02:                              # skyggen på det, der ligger under: jo højere oppe, jo længere væk og jo blødere
        zz = z + tyk; ln = zz / sol.tan if kast is None else kast; ux, uy = -sol.d[0], -sol.d[1]; lg = math.hypot(ux, uy) + 1e-6; ux, uy = ux / lg * ln, uy / lg * ln
        Sk = np.float64([[1, 0, ux], [0, 1, uy], [0, 0, 1]]) @ S2; Hs = Sk if skaerm else kam.plan(0) @ Sk; q = T_.w / T_.sk.shape[1]; Q = _hjoerner(Hs, T_.w, T_.h); bl = (1.2 + ln * .10) * zo; xa, ya, xb, yb = _firk(Q, bl * 2.6)
        if xb > xa and yb > ya:
            m = cv2.warpPerspective(T_.sk, np.float64([[1, 0, -xa], [0, 1, -ya], [0, 0, 1]]) @ Hs @ np.diag([q, T_.h / T_.sk.shape[0], 1]), (xb - xa, yb - ya), flags=cv2.INTER_LINEAR); m = bloed(m, bl) if bl > .4 else m; SO[ya:yb, xa:xb] *= (1 - .96 * skygge * al * m)[..., None]
        nær = math.exp(-z / 60.)
        if nær > .05:
            Hs = Hm; Q = _hjoerner(Hs, T_.w, T_.h); bl = (4 + z * .3) * zo; xa, ya, xb, yb = _firk(Q, bl * 2.6)
            if xb > xa and yb > ya: m = cv2.warpPerspective(T_.sk, np.float64([[1, 0, -xa], [0, 1, -ya], [0, 0, 1]]) @ Hs @ np.diag([q, T_.h / T_.sk.shape[0], 1]), (xb - xa, yb - ya), flags=cv2.INTER_LINEAR); AM[ya:yb, xa:xb] *= (1 - .5 * nær * skygge * al * bloed(m, bl))[..., None]
    Q = _hjoerner(Hm, T_.w, T_.h); xa, ya, xb, yb = _firk(Q, 1 + slor * 2)
    if xb <= xa or yb <= ya or al <= 0: return
    st = math.sqrt(max(1e-9, abs(cv2.contourArea(f32(Q))) / (T_.w * T_.h * max(.02, abs(sx * sy))))); n = min(len(T_.mip) - 1, max(0, int(math.log2(max(1e-3, 1 / max(st, 1e-3))) + .35))); A, B = T_.mip[n]; D = np.float64([[1, 0, -xa], [0, 1, -ya], [0, 0, 1]]) @ Hm @ np.diag([T_.w / A.shape[1], T_.h / A.shape[0], 1])
    a = cv2.warpPerspective(A, D, (xb - xa, yb - ya), flags=cv2.INTER_LINEAR); e = cv2.warpPerspective(B, D, (xb - xa, yb - ya), flags=cv2.INTER_LINEAR)
    if slor > .4: a = cv2.GaussianBlur(a, (0, 0), slor); e = cv2.GaussianBlur(e, (0, 0), slor)
    r = rot + (0 if skaerm else kam.rul); _ting(AM[ya:yb, xa:xb], SO[ya:yb, xa:xb], a, e, sol.d, sol.f, sol.amb, math.cos(r), math.sin(r), float(al), float(lys), _LUT, f32(ekstra), float(vsol))
def dybde(I, midt=1010., skarp=300., bl=9.):
    """kun midten er skarp, som når man fotograferer en model tæt på"""
    y = np.arange(H_, dtype=f32); k = np.clip((np.abs(y - midt) - skarp) / 560., 0, 1); s = cv2.resize(I, (W // 2, H_ // 2), interpolation=cv2.INTER_AREA); a = cv2.resize(bloed(s, bl * .22), (W, H_)); b = cv2.resize(bloed(s, bl * .55), (W, H_)); k1 = np.clip(k * 2, 0, 1)[:, None, None]; k2 = np.clip(k * 2 - 1, 0, 1)[:, None, None]; return (I * (1 - k1) + a * k1) * (1 - k2) + b * k2

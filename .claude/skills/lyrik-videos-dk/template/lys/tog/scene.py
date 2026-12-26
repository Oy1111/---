"""Alt uden for toget og bag ruderne: himmel, by, jord, sne, lygter, gardiner, bordlamper, lystavler og rullegardiner"""
from tog import *; from tog import _tf_, _LUT
import skilte
T = 32 * 5 / 3; SLAG_ = 5 / 6; V = 7000.; SP = V * SLAG_                      # SP = afstanden mellem lygterne ved banen: én pr. slag ved fuld fart
AMBER = (1., .62, .16)
# ------------------------------------------------------------ bag ruden
@functools.lru_cache(None)
def indre(w, h, slags):
    """gardiner og en lille bordlampe, set gennem ruden. Forudganget, lineært"""
    k = 1.; W_, H2 = int(w * 1.10), int(h * 1.08); x, y = gitter(W_, H2); R = np.zeros((H2, W_, 4), f32)
    if slags in ('salon', 'mørk'):
        for v in (0, 1):
            q = x if v == 0 else W_ - x; kant = W_ * (.125 + .055 * np.sin(y / H2 * 3.0 + .3) ** 2 - .045 * np.exp(-((y - H2 * .60) / (H2 * .05)) ** 2)); a = np.clip((kant - q) / 3, 0, 1); f = .5 + .5 * np.sin(q / (6.5 + 3 * y / H2) + 1.7 * np.sin(q / 31) + v); ly = np.exp(-((y - H2 * .74) / (H2 * .30)) ** 2) * np.exp(-q / (W_ * .5)); c = (f32((.050, .020, .012)) * (.25 + .9 * f ** 2)[..., None]) * (1 + 9 * ly)[..., None] * f32((1.2, .85, .5)); R[..., :3] = R[..., :3] * (1 - a[..., None]) + c * a[..., None]; R[..., 3] = np.maximum(R[..., 3], a)
        kp = H2 * (.085 + .016 * np.abs(np.sin(x / 47))); a = np.clip((kp - y) / 3, 0, 1); f = .5 + .5 * np.sin(x / 7.); c = f32((.05, .02, .012)) * (.4 + f)[..., None]; R[..., :3] = R[..., :3] * (1 - a[..., None]) + c * a[..., None]; R[..., 3] = np.maximum(R[..., 3], a)
    if slags == 'salon':
        cx, bund = W_ * .815, H2 * .985; b = H2 * .115
        U = tegn(W_, H2, lambda c: (c.drawRect(RK(0, bund - 12, W_, 40), skia.Paint(Color=0xFF20120A)), c.drawRect(RK(0, bund - 14, W_, 3), skia.Paint(Color=0xFF8A5B2A)), c.drawRect(RK(cx - 3, bund - 2.0 * b, 6, 2 * b), skia.Paint(AntiAlias=True, Color=0xFFC08A3C)), c.drawOval(RK(cx - b * .42, bund - 20, b * .84, 14), skia.Paint(AntiAlias=True, Color=0xFFC08A3C))), 1.); R = R * (1 - U[..., 3:]) + U
        p = skia.Path(); p.addPoly([skia.Point(*q) for q in ((cx - b * .42, bund - 3.0 * b), (cx + b * .42, bund - 3.0 * b), (cx + b * .80, bund - 1.75 * b), (cx - b * .80, bund - 1.75 * b))], True); U = tegn(W_, H2, lambda c: c.drawPath(p, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)), 1.)[..., 3]; f = np.clip(1.15 - np.abs(x - cx) / (b * 1.1), .35, 1.1) * np.clip(1 - np.abs(y - (bund - 2.2 * b)) / (b * 1.7), .45, 1); R = R * (1 - U[..., None]); R[..., :3] += (f32((2.3, 1.18, .40)) * (f * U)[..., None]); R[..., 3] += U
        r = np.hypot(x - cx, y - (bund - 2.1 * b)); R[..., :3] += f32((1., .52, .17)) * (.30 * np.exp(-(r / (b * 1.5)) ** 2) + .10 * np.exp(-(r / (b * 4.4)) ** 2))[..., None]
    if slags == 'dd':                                                             # sæderygge i silhuet
        def g(c):
            for i in range(3): X = (i + .5) * W_ / 3; c.drawRoundRect(RK(X - W_ * .085, H2 * .80, W_ * .17, H2 * .4), 18, 18, skia.Paint(AntiAlias=True, Color=0xFF0B1018)); c.drawRoundRect(RK(X - W_ * .070, H2 * .775, W_ * .14, H2 * .10), 12, 12, skia.Paint(AntiAlias=True, Color=0xFF39424E))
        U = tegn(W_, H2, g, 1.); R = R * (1 - U[..., 3:]) + U
    return R
@functools.lru_cache(None)
def rullegardin(w, h, tekst=''):
    """et rullegardin i mørkt lærred med messingstang og evt. et skilt"""
    W_, H2 = int(w * 1.06), int(h * 1.04); x, y = gitter(W_, H2); f = f32((.20, .105, .038)) * (.78 + .28 * stoej(W_, H2, 3, 5, 2) + .20 * stoej(W_, H2, 200, 6, 2))[..., None]; r = np.hypot(x - W_ * .80, y - H2 * .76) / H2; f *= (.30 + 1.5 * np.exp(-(r / .42) ** 2) + .5 * np.exp(-(r / .9) ** 2))[..., None]; R = np.dstack([f, np.ones((H2, W_), f32)]).astype(f32)
    def g(c):
        c.drawRect(RK(0, H2 - 20, W_, 20), skia.Paint(Color=0xFFB98236)); c.drawRect(RK(0, H2 - 20, W_, 5), skia.Paint(Color=0xFFF1CE86)); p = skia.Paint(AntiAlias=True, Color=0xFFC99548, Style=skia.Paint.kStroke_Style, StrokeWidth=5); c.drawLine(W_ / 2, H2 - 20, W_ / 2, H2 - 40, p); c.drawCircle(W_ / 2, H2 - 50, 11, p)
        for i, s in enumerate(tekst.split('|') if tekst else ()): st = 92; ft = _f2('playfair-italic', st); c.drawString(s, W_ / 2 - ft.measureText(s) / 2, H2 * .60 + i * 88, ft, skia.Paint(AntiAlias=True, Color=0xFF1A0F06))
    U = tegn(W_, H2, g, 1.); return R * (1 - U[..., 3:]) + U
_f2 = lambda n, st: skia.Font(_tf_(n), st)
@functools.lru_cache(1)
def _spejling():
    """lygter og huse, der glider hen over glasset"""
    r = np.random.default_rng(8); R = np.zeros((300, 1500, 3), f32)
    for _ in range(46): x, y, b, h = r.integers(0, 1500), r.integers(0, 300), r.integers(6, 40), r.integers(3, 14); c = f32([(1, .72, .42), (.6, .8, 1.15), (.9, .95, 1)][r.integers(0, 3)]) * r.uniform(.2, 1.); R[max(0, y - h // 2):y + h // 2 + 1, x:x + b] += c
    R = np.concatenate([R] * 3, 1); R = cv2.GaussianBlur(R, (0, 0), 7); R = cv2.blur(R, (90, 1)); return R[:, 1500:3000]
def glas(O, r, t, dist, x0, kam, lamper):
    """genskin i ruden: en skrå lyskegle, byens lys, der løber forbi, og lygten på hvert slag"""
    xa, ya, xb, yb, m = r; s = kam.f / abs(kam.C[2]); R = _spejling(); u = ((np.arange(xa, xb) / s * .8 + dist * .16) % 1500).astype(int); v = np.clip((np.arange(ya, yb) - ya) * 300 // max(1, yb - ya), 0, 299); g = R[v][:, u] * .30; x = (np.arange(xa, xb) - xa) / max(1, xb - xa); y = (np.arange(ya, yb) - ya) / max(1, yb - ya); sk = np.exp(-(((x[None] * 1.0 + y[:, None] * .55) - .42) / .10) ** 2) * .5 + np.exp(-(((x[None] + y[:, None] * .55) - .62) / .035) ** 2) * .35; g = g + (sk * (1 - .6 * y[:, None]))[..., None] * f32((.030, .040, .058))
    for l in lamper: X = kam.p(l[0], 300)[0]; g = g + (np.exp(-((np.arange(xa, xb) - X) / (90 * s)) ** 2)[None] * (1 - .5 * y[:, None]))[..., None] * f32(l[3]) * .012
    U = O[ya:yb, xa:xb]; U += g * (m.astype(f32) / 255)[..., None]
# ------------------------------------------------------------ lystavler: rigtige prikker af lys
@functools.lru_cache(256)
def _prikker(s, st=20, n='barlow-condensed-800'):
    f = _f2(n, st); f.setEdging(skia.Font.Edging.kAlias); b = int(sum(f.measureText(c) + 1 for c in s)) + 2; U = skia.Surface(b, 20); c = U.getCanvas(); c.clear(0); x = 1
    for ch in s: c.drawString(ch, round(x), 17, f, skia.Paint(Color=0xFFFFFFFF)); x += round(f.measureText(ch)) + 1
    return U.toarray()[..., 3] > 110
@functools.lru_cache(8)
def _prik(k): x, y = gitter(k, k); r = np.hypot(x - k / 2, y - k / 2) / k; return np.clip((.40 - r) / .10, 0, 1).astype(f32)
def lystavle(felter, bred=150, k=6, farve=AMBER, styrke=2.4):
    """felter = [(tekst, dx, dy)] i prikker, midt på tavlen + forskydning. Giver forudganget rgba i lineært lys, bred*k gange 24*k"""
    P_ = np.zeros((24, bred), f32)
    for s, dx, dy in felter:
        q = _prikker(s); h, w = q.shape; x, y = int((bred - w) // 2 + dx), int(2 + dy); a, b, c, d = max(0, x), min(bred, x + w), max(1, y), min(23, y + h)
        if b > a and d > c: P_[c:d, a:b] = np.maximum(P_[c:d, a:b], q[c - y:d - y, a - x:b - x])
    G = np.kron(P_, np.ones((k, k), f32)) * np.tile(_prik(k), P_.shape); slukket = np.tile(_prik(k), P_.shape) * .010; gl = cv2.GaussianBlur(G, (0, 0), k * .9) * .8 + cv2.GaussianBlur(G, (0, 0), k * 3) * .5; R = np.zeros(G.shape + (4,), f32); R[..., :3] = f32((.004, .004, .005)) + (G * styrke + slukket + gl * .22 * styrke)[..., None] * f32(farve); R[..., 3] = 1.; return R
# ------------------------------------------------------------ himmel, by og jord
def _foto(n): return lin(cv2.imread(f'{ROD}/fo/{n}.jpg'))[..., ::-1]
@functools.lru_cache(1)
def _himmel():
    I = _foto('9NRF8XPDPJ')[:300]; I = cv2.resize(I, (1500, 620), interpolation=cv2.INTER_CUBIC); g = I @ f32((.3, .59, .11)); g = np.clip(g / np.percentile(g, 97), 0, 1.4) ** 1.15; g = np.concatenate([g, g[:, ::-1]], 1); g = cv2.GaussianBlur(g, (0, 0), 3); y = np.linspace(0, 1, 620)[:, None]; return (g[..., None] * f32((.013, .024, .043)) + f32((.0022, .0044, .0100)) + (y ** 3)[..., None] * f32((.009, .014, .022))).astype(f32)
@functools.lru_cache(1)
def _by():
    I = _foto('7AVEXUYJHQ')[60:560]; I = np.clip(I - .012, 0, 4); I = np.concatenate([I, I[:, ::-1]], 1); I = cv2.GaussianBlur(np.concatenate([I] * 3, 1), (0, 0), 1.6)[:, 1920:3840]; k = np.clip(np.linspace(0, 1, 500) / .16, 0, 1)[:, None, None]; return I * k * f32((1.0, .92, .85))
@functools.lru_cache(1)
def _krat():
    n = stoej(1000, 60, 90, 21, 5); n = np.concatenate([n, n[:, ::-1]], 1)[30]; y = np.arange(420)[:, None]; a = np.clip((y - (150 - 130 * n[None])) / 26, 0, 1); return cv2.blur(np.concatenate([a] * 3, 1).astype(f32), (60, 1))[:, 2000:4000]
def bagved(t, dist, tot, kam, by=0., tunnel=0., klart=1.):
    """himmel, by og krat bag toget, i halv størrelse, for det er ude af fokus. Alt går op efter tot, så klippet looper"""
    w, h = W // 2, H_ // 2; u = dist / tot; O = np.zeros((h, w, 3), f32); yaw = math.tan(kam.yaw) * kam.f / 2; oy = int(-kam.pitch * kam.f / 2)
    def laeg_(I, n, k, y0): P_ = I.shape[1]; sx = (u * n * P_ + yaw) % P_; c = cv2.warpAffine(I, f32([[k, 0, sx % P_], [0, k, 0]]), (w, int(I.shape[0] / k)), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_WRAP); return c, y0 + oy
    c, y = laeg_(_himmel(), 1, 1.6, -10); n = min(h - max(0, y), c.shape[0]); O[max(0, y):max(0, y) + n] = c[:n] * klart; O[max(0, y) + n:] = c[-1:].mean(1, keepdims=True) * klart
    if by > 0: c, y = laeg_(_by(), 2, 1.25, 150); y = max(0, y); e = min(h, y + c.shape[0]); O[y:e] += c[:e - y] * by
    c, y = laeg_(_krat(), 18, 1.1, 262); y = max(0, y); e = min(h, y + c.shape[0]); a = c[:e - y][..., None] * (1 - .55 * by); O[y:e] = O[y:e] * (1 - a) + f32((.0035, .0050, .0085)) * a; O[e:] = f32((.0035, .0050, .0085))
    if tunnel > 0: x, yy = gitter(w, h); q = (.35 + .65 * stoej(w, h, 220, 9, 3)) * np.clip(yy / 330, .15, 1); O = O * (1 - tunnel) + tunnel * (q[..., None] * f32((.0095, .0105, .0125)))
    return cv2.resize(O, (W, H_), interpolation=cv2.INTER_LINEAR)
@functools.lru_cache(4)
def _grus(sl):
    """skærver og sne, sløret af farten. sl = hvor langt jorden flytter sig, mens lukkeren er åben (0 = står stille)"""
    I = lin(cv2.resize(cv2.imread(f'{ROD}/hent/t/gravel_stones_diff.jpg'), (1024, 1024), interpolation=cv2.INTER_AREA))[..., ::-1]; I = np.concatenate([I, I[:, ::-1]], 1); n = stoej(1024, 1024, 210, 31, 5); n = np.concatenate([n, n[:, ::-1]], 1); g = I @ f32((.3, .59, .11)); k = np.clip((n - .36 + (g - g.mean()) * 1.6) / .16, 0, 1)[..., None]; I = I * (1 - k) * f32((.8, .9, 1.05)) + f32((.60, .66, .74)) * k * (.82 + .18 * stoej(2048, 1024, 6, 3, 2)[..., None]); q = np.concatenate([I] * 3, 1)
    return (cv2.blur(q, (sl, 1)) if sl > 1 else q)[:, 2048:4096].astype(f32)
@nb.njit(fastmath=True, cache=True)
def _jordlys(O, y0, Hi, tex, off, skala, R, L, amb, skinne):
    h, w = O.shape[:2]; th, tw = tex.shape[:2]
    for i in range(y0, h):
        for j in range(w):
            q = Hi[2, 0] * j + Hi[2, 1] * i + Hi[2, 2]; X = (Hi[0, 0] * j + Hi[0, 1] * i + Hi[0, 2]) / q; Z = (Hi[1, 0] * j + Hi[1, 1] * i + Hi[1, 2]) / q
            if Z > 900 or Z < -3000: continue
            u = ((X + off) * skala) % tw; v = (Z * skala + 5e4) % th; a = int(u); b = int(v); fu = u - a; a2 = (a + 1) % tw; e0 = amb[0]; e1 = amb[1]; e2 = amb[2]; ud_ = max(0., -Z); mk = 1. / (1 + max(0., Z + 30) / 70.)
            for m in range(R.shape[0]):
                dx = R[m, 0] - X; hy = R[m, 1]; dz = ud_ + 25; r2 = dx * dx + hy * hy + dz * dz; g = R[m, 2] * dz * hy / (3.14 * r2 * r2) * 11.; e0 += R[m, 3] * g; e1 += R[m, 4] * g; e2 += R[m, 5] * g
            for m in range(L.shape[0]):
                dx = L[m, 0] - X; hy = 1250 - L[m, 1]; dz = L[m, 2] - ud_; r2 = dx * dx + hy * hy + dz * dz; at = L[m, 6] * L[m, 6] / (L[m, 6] * L[m, 6] + r2); g = at * at * 4 * hy / math.sqrt(r2); e0 += L[m, 3] * g; e1 += L[m, 4] * g; e2 += L[m, 5] * g
            c0 = tex[b, a, 0] * (1 - fu) + tex[b, a2, 0] * fu; c1 = tex[b, a, 1] * (1 - fu) + tex[b, a2, 1] * fu; c2 = tex[b, a, 2] * (1 - fu) + tex[b, a2, 2] * fu
            for s in skinne:
                d = abs(Z - s)
                if d < 15: k = 1 if d < 11 else (15 - d) / 4; bl = math.exp(-((Z - s - 3) / 5.) ** 2) * 1.6 + .25; c0 = c0 * (1 - k) + bl * k; c1 = c1 * (1 - k) + bl * k; c2 = c2 * (1 - k) + bl * k
                elif d < 44 and Z < s: k = (44 - d) / 29 * .7; c0 *= 1 - k; c1 *= 1 - k; c2 *= 1 - k
            O[i, j, 0] = c0 * e0 * mk; O[i, j, 1] = c1 * e1 * mk; O[i, j, 2] = c2 * e2 * mk
def jord(O, kam, dist, fart, ruder, lamper, amb=(.010, .015, .025), skinner=(-250.,)):
    """banelegemet foran toget. ruder = [(x, højde over jorden, areal, (r, g, b))]: lyset fra vinduerne falder ud på sneen"""
    Hj = kam.jord(); y0 = max(0, int(kam.p(kam.C[0], YB, 40)[1]) - 6)
    if y0 >= H_: return
    sl = int(np.clip(round(fart / 60 * .55 / 40) * 40, 0, 120)); tex = _grus(sl); R = np.float64([(a, b, c, *d) for a, b, c, d in ruder]) if ruder else np.zeros((0, 6)); L = np.float64([(l[0], l[1], l[2], *l[3], l[4]) for l in lamper]) if lamper else np.zeros((0, 7)); _jordlys(O, y0, np.linalg.inv(Hj), tex, dist, .55, R, L, np.float64(amb), np.float64(skinner))
@functools.lru_cache(1)
def _fnug(): r = np.random.default_rng(12); n = 520; return np.column_stack([r.uniform(0, SP, n), r.uniform(-900, 1350, n), r.uniform(-1500, 260, n), r.uniform(2.2, 5.5, n), r.uniform(160, 330, n), r.uniform(0, 6.3, n)])
def snefald(O, t, kam, dist, fart, G, styrke=1.):
    """snefnug i rigtig dybde. De bliver til streger, når toget kører, og falder stille, når det holder"""
    F_ = _fnug(); S_ = np.zeros((H_ // 2, W // 2), np.uint8); lu = 1 / 60; cx = kam.C[0]; faldh = 2250.
    for x, y, z, r, v, f in F_:
        n = round(v * T / faldh); yy = (y + 900 + n * faldh * t / T) % faldh - 900; X = (x - dist + 90 * math.sin(f + 2 * math.pi * t * 6 / T) - cx + SP / 2) % SP - SP / 2 + cx; a = kam.p(X, yy, z)
        if a[2] <= 0 or not -60 < a[1] < H_ + 60 or not -400 < a[0] < W + 400: continue
        b = kam.p(X + fart * lu, yy - v * lu, z); w = max(1, int(round(r * a[2] / 2.4))); l = math.hypot(b[0] - a[0], b[1] - a[1]); al = min(1., 7 * w / (l * .5 + 7 * w)) * min(1, 1.5 / a[2]) * 255; cv2.line(S_, (int(a[0] * 4), int(a[1] * 4)), (int(b[0] * 4), int(b[1] * 4)), int(al), w, cv2.LINE_AA, 3)
    s = cv2.resize(cv2.GaussianBlur(S_, (0, 0), .8), (W, H_), interpolation=cv2.INTER_LINEAR).astype(f32)[..., None] / 255 * styrke; O += s * (f32((.10, .13, .18)) + G * .55)

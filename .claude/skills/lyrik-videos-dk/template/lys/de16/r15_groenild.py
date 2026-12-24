"""15 GRØN ILD (efter Frk. Escobar): alt i mørket er lavet af grøn ild, revnet sten eller lysende streg. En rigtig tændstik tænder det hele. Lamin - Enzym
Figurerne er fotos (StockSnap LFKUHOHQJN og 2010434197, Burst professional-man-portrait og hand-with-idea-lightbulb), der kun bruges som form: `ild()` sætter ild til en maske, `sten()` gør et foto til revnet sten."""
from f16 import *
import bil
ORD, N, T = laes('r15'); O_ = [w[1] for w in ORD]; HV, GR, OR = (240, 255, 248), (40, 235, 150), (255, 140, 48); U = ROD + 'ud/'; h2, w2 = H // 2, W // 2
A_, B_, C_, D_ = .44, 2.50, 4.70, 7.08; BY, ENZ, TYP, MEN, SKY = O_[4], O_[9], O_[15], O_[16], O_[20]
TX = Fraser(ORD, [(['KØRER TILBAGE', 'IND TIL *BYEN*'], B_), (["HUN VIL GERN'", 'BLANDE', '*ENZYM*'], C_), (['HUN FORTÆLLER,', "JEG' LIGE HENDES", '*TYPE,*'], 6.52), (['*MEN–*'], D_), (["JEG' ALLEREDE", 'PÅ *SKYEN*'], T + .3)], y=1090, cap=(92, 168), max=860, luft=36, farver=dict(n=HV, k=HV, i=HV), mellem=.26, ud=.20)
def f3(*a): return np.array(a, f32) / 255
@lru_cache(None)
def net(): y, x = np.mgrid[0:h2, 0:w2].astype(f32); return x, y
@lru_cache(None)
def _st(seed, sx, sy, hh=h2 * 2): a = stoej(seed, w2 // max(1, sx // 2) + 2, hh // max(1, sy // 2) + 2, 1.6); a = cv2.resize(a, (w2, hh), interpolation=cv2.INTER_CUBIC); a = np.vstack([a[:hh - 160], a[hh - 160:] * np.linspace(1, 0, 160, dtype=f32)[:, None] + a[:160] * np.linspace(0, 1, 160, dtype=f32)[:, None]]); return (a / a.std()).astype(f32)
def rul(seed, sx, sy, v): a = _st(seed, sx, sy); k = int(v) % (a.shape[0] - 160); i = (np.arange(h2) + k) % (a.shape[0] - 160); return a[i]
RAMP = {'g': ([0, .22, .45, .70, .90, 1.25], [(0, 0, 0), (0, 34, 22), (4, 130, 80), (30, 230, 145), (150, 255, 205), (240, 255, 248)]), 'o': ([0, .22, .45, .70, .90, 1.25], [(0, 0, 0), (52, 10, 0), (190, 62, 8), (255, 138, 40), (255, 214, 130), (255, 250, 232)])}
def farv(v, n='g'): a, b = RAMP[n]; b = np.array(b, f32) / 255; return np.dstack([np.interp(v, a, b[:, i]) for i in range(3)]).astype(f32)
def ild(M, t, G=None, vind=(0., -1.), trin=15, skridt=11, fald=.90, seed=1, uro=1., kerne=1.):
    """M = maske (540 x 960). Flammerne er masken, der bliver trukket med vinden og revet i strimler. Giver styrken 0-1,3"""
    x, y = net(); s = rul(seed, 5, 34, 210 * t); g = rul(seed + 1, 44, 60, 120 * t); s2 = rul(seed + 2, 8, 60, 330 * t); L = np.hypot(*vind) + 1e-6; vx, vy = vind[0], vind[1]; mx = x - vx * skridt - uro * 4.5 * g; my = y - vy * skridt + uro * 1.5 * s; b = M * np.clip(.86 + .42 * s, 0, 1.4); acc = np.zeros_like(M)
    for i in range(trin): b = cv2.remap(b, mx, my, cv2.INTER_LINEAR, borderValue=0) * np.clip(fald + .13 * s2 + .06 * g, 0, 1.02); acc = np.maximum(acc, b * (1 - i / trin) ** .8)
    kant = np.clip(M - pust(M, 5), 0, 1) * 2 + np.clip(M - pust(M, 14), 0, 1) * 1.0; ind = .36 + .16 * s + .15 * g + (.55 * (G - .42) if G is not None else 0) + .75 * kant; return np.maximum(np.clip(acc * .86, 0, 1.1) * (1 - .4 * M), M * np.clip(ind * kerne, 0, 1.3))
def halv(I): return cv2.resize(I, (W, H), interpolation=cv2.INTER_LINEAR)
def glo(O, s=(9, 34, 90), a=(.35, .35, .30)): Q = cv2.resize(np.clip(O, 0, 1.6), (W // 4, H // 4), interpolation=cv2.INTER_AREA); return O + sum(cv2.resize(pust(Q, q / 4), (W, H), interpolation=cv2.INTER_LINEAR) * k for q, k in zip(s, a))
def bund(t, col=(8, 40, 28), y0=700, st=1.): x, y = net(); g = rul(31, 150, 150, 14 * t); return halv((np.exp(-(((x - 270) / 330) ** 2 + ((y - y0 / 2) / 330) ** 2)) * (.62 + .30 * g))[..., None] * f3(*col) * st) + f3(3, 6, 5)
def gnister(c, t, x, y, n, a, seed=1, f=(255, 150, 60), op=520, sp=300, vx=0., t0=0., liv=1.):
    r = np.random.default_rng(seed)
    for i in range(n):
        p = ((t - t0) * r.uniform(.5, 1.3) / liv + r.random()) % 1; X0, Y0 = x + r.normal() * sp * .3, y + r.normal() * 40; v = r.uniform(.4, 1.); X, Y = X0 + (r.normal() * sp * .5 + vx) * p + 14 * np.sin(8 * p + i), Y0 - op * v * p; l = 18 * v * (1 - p) + 3; dx = (vx * .03 + 2 * np.cos(8 * p + i)); q = a * (1 - p) ** .8 * min(1, p * 8); c.drawLine(X, Y, X - dx, Y + l, P(f, q * .5, 7, sloer=5)); c.drawLine(X, Y, X - dx, Y + l, P(tuple(min(255, k + 70) for k in f), q, r.uniform(1.4, 3.4)))
@lru_cache(None)
def foto(n, b):
    I = cv2.imread(U + n + '.jpg'); M = fri(U + n + '.jpg').copy(); h, w = M.shape
    if n == 'haand': M[:280, 480:712] = 0; M[:300, 690:735] = 0
    G = I[..., 1].astype(f32) / 255; s = b / w; f = lambda q: cv2.resize(q, (b, int(h * s)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); return f(M), f(G)
def laeg(q, x, y, rot=0., sx=1., s=1., w=w2, h=h2):      # billede -> lærred: midten i (x, y)
    hh, ww = q.shape[:2]; a = np.radians(rot); c, n = np.cos(a) * s, np.sin(a) * s; M = np.float32([[c * sx, -n, x - c * sx * ww / 2 + n * hh / 2], [n * sx, c, y - n * sx * ww / 2 - c * hh / 2]]); return cv2.warpAffine(q, M, (w, h), flags=cv2.INTER_LINEAR)
@lru_cache(None)
def revner(w, h, n, seed):
    r = np.random.default_rng(seed); s = 2; P_ = r.uniform(0, 1, (n, 2)) * (w / s, h / s); y, x = np.mgrid[0:h // s, 0:w // s].astype(f32); x = x + 5 * stoej(seed, w // s, h // s, 9); y = y + 5 * stoej(seed + 1, w // s, h // s, 9); a = np.full(x.shape, 1e9, f32); b = a.copy()
    for px, py in P_: d = np.hypot(x - px, y - py); m = d < a; b = np.where(m, a, np.minimum(b, d)); a = np.where(m, d, a)
    return cv2.resize(b - a, (w, h), interpolation=cv2.INTER_CUBIC)
@lru_cache(None)
def sten(n, b, celler=150, seed=3):
    """fotoet som grå, revnet sten: (rgb, maske, revnernes form 0-1)"""
    M, G = foto(n, b); h, w = M.shape; hh = pust(G, 1.2); G2 = np.clip((hh - np.percentile(hh[M > .5], 3)) / (np.percentile(hh[M > .5], 98) - np.percentile(hh[M > .5], 3)), 0, 1); st = stoej(seed, w, h, 2.2) * .5 + stoej(seed + 1, w, h, 6) * .5 + stoej(seed + 2, w, h, 1.) * .3; R1, R2 = revner(w, h, celler, seed), revner(w, h, celler * 6, seed + 9); z = 9 * G2 + 1.1 * st - 5 * np.exp(-(R1 / 3.) ** 2) - 1.6 * np.exp(-(R2 / 1.6) ** 2); gx, gy = cv2.Sobel(z.astype(f32), cv2.CV_32F, 1, 0) / 8, cv2.Sobel(z.astype(f32), cv2.CV_32F, 0, 1) / 8; L = np.clip(.52 - .55 * gx - .75 * gy, .05, 1.5); C = (.06 + .55 * G2 ** 1.1)[..., None] * L[..., None] * f3(190, 214, 204); return C.astype(f32), M, np.exp(-(R1 / 3.4) ** 2).astype(f32) + .45 * np.exp(-(R1 / 9) ** 2).astype(f32)
def hel(q, *a, **k): return laeg(q, *a, w=W, h=H, **k)
def neon(c, tegn, f=(120, 255, 200), a=1., w=6):
    tegn(c, lambda q=1.: P(f, .55 * a, w * 3.2 * q, sloer=11)); tegn(c, lambda q=1.: P(f, a, w * q)); tegn(c, lambda q=1.: P((255, 255, 250), .85 * a, w * .42 * q))
# ---------- 0: tændstikken ----------
@lru_cache(None)
def _stik():
    y, x = np.mgrid[0:H, 0:W].astype(f32); a = np.radians(-52); u, v = (x - 400) * np.cos(a) + (y - 900) * np.sin(a), -(x - 400) * np.sin(a) + (y - 900) * np.cos(a); n = stoej(41, W, H, 3) * .5 + stoej(42, W, H, 11) * .5; k = np.clip(1 - (u / 236) ** 2 - (v / 148) ** 2 + .045 * n, 0, 1); zk = 150 * np.sqrt(k) + 5 * n; mh = ss(0, .05, k); tr = stoej(43, W, 60, 2.); tr = cv2.resize(tr, (W, H)); g = cv2.remap(cv2.resize(stoej(44, 12, H, 1.2), (W, H), interpolation=cv2.INTER_CUBIC).astype(f32), np.clip(u * .3 + 400, 0, W - 1).astype(f32), np.clip(v * 3 + 900, 0, H - 1).astype(f32), cv2.INTER_LINEAR); ms = (u > 90) * ss(84, 80, np.abs(v)) * 1.; return u, v, zk.astype(f32), mh.astype(f32), g.astype(f32), ms.astype(f32), n.astype(f32)
def taend(t):
    """tændstikken stryges: gnist -> glød -> hvidt"""
    u, v, zk, mh, g, ms, n = _stik(); k = float(np.clip((t + .30) / .72, 0, 1)); d = 46 * k; fl = (.06 + 2.6 * k ** 3.2) * (1 + .12 * np.sin(70 * t)); gx, gy = cv2.Sobel(zk, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(zk, cv2.CV_32F, 0, 1) / 8; y, x = np.mgrid[0:H, 0:W].astype(f32); lx, ly = 300 - x, 1070 - y; r = np.hypot(lx, ly) + 40; nz = 1 / np.sqrt(1 + gx ** 2 + gy ** 2); lam = np.clip((-gx * lx / r - gy * ly / r + .30) * nz, 0, 1) * (260 / r) ** 1.35; ho = f3(120, 92, 78) * (.9 + .16 * n)[..., None]; tr = f3(214, 164, 92) * (.86 + .22 * g)[..., None] * np.where(np.abs(v)[..., None] < 40, 1., .55) ; S = tr * ((260 / r) ** 1.3 * .9)[..., None]; O = np.zeros((H, W, 3), f32) + f3(4, 7, 6); bord = ss(1086, 1100, y) * (.5 + .22 * _bordstr()) * (300 / r) ** 1.5; O = O + bord[..., None] * f3(96, 62, 40) * fl
    O = O * (1 - ms[..., None]) + S * fl * ms[..., None] + f3(20, 18, 16) * ms[..., None] * .25; O = O * (1 - mh[..., None]) + (ho * lam[..., None] * fl * 1.7 + f3(20, 20, 20) * .35) * mh[..., None]; O = O + (np.exp(-(r / (40 + 130 * k ** 2)) ** 1.2) * fl * 1.0)[..., None] * f3(255, 224, 150)
    q = flade(lambda c: gnister(c, t + 3, 300, 1080, int(10 + 90 * k), .5 + .5 * k, 7, (255, 176, 80), 430, 620, 60, 0, .5)); O = np.roll(O, int(d), axis=1) if 0 else O; return O + q[..., :3]
@lru_cache(None)
def _bordstr(): return cv2.resize(stoej(45, W, 140, 2.2), (W, H), interpolation=cv2.INTER_CUBIC).astype(f32)
# ---------- 1: bilen af ild ind til byen ----------
@lru_cache(None)
def bilmaske(): q = flade(lambda c: bil.tegn(c, 'krom', 270, 420, 400, visning='side', gulv=False, px=800), w2, h2); a = q[..., 3]; return a, np.where(a > .1, q[..., 1] / np.maximum(a, .1), 0)
@lru_cache(None)
def skyline():
    r = np.random.default_rng(17); M = np.zeros((420, 1500), f32); L = np.zeros((420, 1500, 3), f32); x = -10
    while x < 1500:
        b, h = int(r.integers(34, 96)), int(r.integers(80, 330) * (1 - .35 * abs(x - 820) / 900)); M[420 - h:, max(0, x):x + b] = 1; L[:, max(0, x):x + b] *= (M[:, max(0, x):x + b] < .5)[..., None] if 0 else 1
        for yy in range(420 - h + 10, 412, 15):
            for xx in range(max(0, x + 6), min(1494, x + b - 7), 11):
                if r.random() < .40: L[yy:yy + 7, xx:xx + 5] = f3(255, 150, 60) * r.uniform(.4, 1.3) if r.random() < .8 else f3(90, 255, 180) * r.uniform(.4, 1.)
        x += b + int(r.integers(-6, 12))
    e = np.clip(M - cv2.erode(M, np.ones((5, 5))), 0, 1); return M, L, e
def korsel(t):
    u = t - A_; k = float(ss(BY - .30, BY + .25, t)); M, G = bilmaske(); dx = 26 * np.sin(1.4 * u) - 14; hop = 2.2 * abs(np.sin(9 * t)); M = np.roll(np.roll(M, int(dx), 1), -int(hop), 0); G = np.roll(np.roll(G, int(dx), 1), -int(hop), 0); v = ild(M, t, G, (-1.65, -.62), 20, 11, .925, 1, 1.0, 1.0); F = farv(v); O = bund(t, (10, 44, 30), 760) + bund(t + 9, (70, 30, 10), 900, k * 1.2)
    m, l, e = skyline(); hy = 978; op = float(ud(np.clip((t - BY + .28) / .5, 0, 1))); X = int(150 * u) % 300; hh = int(400 * op)
    if hh > 4: s = m[:hh, X:X + W], l[:hh, X:X + W], e[:hh, X:X + W]; Y = hy - hh; O[Y:hy] = O[Y:hy] * (1 - s[0][..., None] * .92) + s[1] * .95 + s[2][..., None] * f3(255, 120, 40) * .55
    fu = np.vstack([F[:hy // 2], np.zeros_like(F)[:h2 - hy // 2]]); O = O + halv(fu)
    def tegn(c):
        cx, cy = 540 + 2 * dx, 840 - 2 * hop
        for i in range(24): r = np.random.default_rng(i); yy = r.uniform(620, 960); q = ((t * r.uniform(1.5, 3) + r.random()) % 1); xx = W + 300 - 1900 * q; c.drawLine(xx, yy, xx + r.uniform(60, 260), yy, P((90, 255, 180), .10 + .16 * r.random(), r.uniform(1, 3)))
        c.drawPath(sti([(cx + 380, cy - 66), (W + 300, cy - 190), (W + 300, cy + 170), (cx + 380, cy - 40)]), P((190, 255, 220), .15, sloer=16)); c.drawCircle(cx + 376, cy - 52, 15, P((250, 255, 250))); c.drawCircle(cx + 376, cy - 52, 58, P((160, 255, 210), .6, sloer=26)); c.drawRect(R(cx - 396, cy - 74, cx - 380, cy - 44), P((255, 90, 30))); c.drawRect(R(cx - 620, cy - 66, cx - 386, cy - 52), Sh(lin_((cx - 620, 0), (cx - 386, 0), [(255, 70, 20, 0), (255, 110, 40, .9)])))
        gnister(c, t, cx - 200, cy + 20, 60, 1, 3, (255, 150, 60), 300, 700, -700)
    q = flade(tegn); O = O * (1 - q[..., 3:] * .3) + q[..., :3]; O = glo(O)
    R_ = O[hy - (H - hy):hy][::-1] if hy >= H - hy else np.vstack([O[:hy][::-1]] + [np.zeros((H - 2 * hy, W, 3), f32)] * (H > 2 * hy)); R_ = cv2.blur(R_, (5, 41)); a = np.linspace(.42, .04, H - hy, dtype=f32)[:, None, None]; rp = 1 + .22 * np.sin(np.arange(hy, H) / 5.5 + 9 * t)[:, None, None]; O[hy:] = R_[:H - hy] * a * rp + f3(3, 6, 5); O[hy - 2:hy + 1] += f3(40, 110, 80) * .5; return O
# ---------- 2: hånden af ild blander enzymet ----------
FX, FY = 430, 860                                       # kolbens midte
def kolbe(c, p):
    k = blod([(-44, -250), (-44, -120), (-70, -60), (-168, 128), (-172, 176), (-138, 200), (138, 200), (172, 176), (168, 128), (70, -60), (44, -120), (44, -250)], False); c.drawPath(k, p()); c.drawRRect(RR(-60, -272, 60, -248, 11), p()); [c.drawLine(74 + 13 * i, 26 + 34 * i, 104 + 13 * i, 26 + 34 * i, p(.7)) for i in range(4)]
def lab(t):
    u = t - B_; e = float(ss(ENZ - .05, ENZ + .10, t)); M0, G0 = foto('haand', 560); vip = 5 * np.sin(2.2 * u) - 7 * float(ss(0, .5, u)); hx_, hy_ = 790 + 260 * (1 - float(ud(np.clip(u / .34, 0, 1)))), 560 + 8 * np.sin(3 * t); M = laeg(M0, hx_ / 2, hy_ / 2, -112 + vip); G = laeg(G0, hx_ / 2, hy_ / 2, -112 + vip); F = farv(ild(M, t, G, (-.25, -1.), 14, 11, .90, 5)); O = bund(t, (9, 46, 32), 800, 1.1) + bund(t + 5, (110, 44, 12), 820, 1.3 * e)
    a = np.radians(-112 + vip); f = lambda x, y: (hx_ + (x * np.cos(a) - y * np.sin(a)), hy_ + (x * np.sin(a) + y * np.cos(a))); s = 2 * 560 / 1099; tx, ty = 47 * s, -160 * s; op = f(tx, ty - 245)
    def roer(c, p): c.save(); c.translate(hx_, hy_); c.rotate(-112 + vip); c.translate(tx, ty); c.drawPath(blod([(-38, -240), (-38, 150), (-22, 186), (0, 194), (22, 186), (38, 150), (38, -240)], False), p()); c.drawRRect(RR(-50, -256, 50, -238, 8), p()); c.restore()
    def bag(c):
        c.save(); c.translate(hx_, hy_); c.rotate(-112 + vip); c.translate(tx, ty); c.drawPath(blod([(-33, -236), (-33, 150), (0, 188), (33, 150), (33, -60)]), P(OR, .75)); c.restore(); neon(c, roer, (255, 196, 120))
        k = float(ss(.30, .42, u)); y1 = FY + 120
        if k > 0: q = blod([(op[0] - 4, op[1] + 6), (FX + 10, op[1] + 70), (FX + 2, FY - 160), (FX + 3 * np.sin(30 * t), y1)], False); c.drawPath(q, P(OR, .55 * k, 34, sloer=14)); c.drawPath(q, P((255, 190, 110), k, 13)); c.drawPath(q, P((255, 246, 220), k, 5))
        c.save(); c.translate(FX, FY); lv = 120 - 150 * float(ss(.4, 2., u)) - 40 * e; b = lambda y: 60 + (y + 60) * .52 if y > -60 else 44; w = max(44., min(166., b(lv))); wv = 6 * np.sin(11 * t); col = lambda n: tuple(int(p + (q - p) * e) for p, q in zip(*n)); c.drawPath(sti([(-w, lv + wv), (0, lv - wv), (w, lv + wv), (160, 128), (166, 176), (136, 194), (-136, 194), (-166, 176), (-160, 128)]), Sh(lin_((0, lv), (0, 196), [col(((90, 255, 180), (255, 226, 150))), col(((10, 160, 100), (255, 112, 36)))]))); r = np.random.default_rng(6)
        for i in range(34): p = (t * r.uniform(.8, 2.2) + r.random()) % 1; yy = 180 - (180 - lv) * p; xx = r.uniform(-1, 1) * (40 + .5 * (yy + 60)); c.drawCircle(xx, yy, r.uniform(3, 11), P((255, 255, 240), .75, 2.4))
        c.restore(); c.save(); c.translate(FX, FY); neon(c, kolbe, (150, 255, 210) if e < .5 else (255, 206, 140)); c.restore()
        for i, (x, y, s_) in enumerate(((150, 480, .8), (890, 960, .74), (196, 1010, .5), (670, 330, .5))): molekyle(c, x + 10 * np.sin(t + i), y - 30 * u, 62 * s_, 14 * t + 40 * i, float(ss(.2 + .3 * i, .5 + .3 * i, u)) * .75, (255, 170, 90) if i % 2 else (90, 255, 180))
        if e > 0: gnister(c, t, FX, FY - 260, 150, e, 9, (255, 170, 80), 700, 720, 0, 0, .55); gnister(c, t, FX, FY - 250, 80, e, 19, (80, 255, 170), 760, 560, 0, 0, .6)
    q = flade(bag); O = O * (1 - .3 * q[..., 3:]) + q[..., :3]
    if e > 0: m = np.zeros((h2, w2), f32); cv2.ellipse(m, (FX // 2, (FY - 262) // 2), (32, 12), 0, 0, 360, 1., -1); O = O + halv(farv(ild(pust(m, 2) * e * 1.3, t, None, (0, -1), 24, 11, .95, 9, 2.2), 'o')) * 1.1 + halv(farv(ild(pust(m, 3) * e, t + 2, None, (.1, -1), 24, 12, .96, 13, 3.), 'g')) * .6
    return glo(O + halv(F))
def molekyle(c, x, y, r, v, a, f):
    def g(c, p):
        q = [(r * np.cos(k * np.pi / 3), r * np.sin(k * np.pi / 3)) for k in range(6)]; c.drawPath(sti(q), p()); c.drawLine(q[0][0], q[0][1], 2 * r, 0, p()); c.drawLine(q[2][0], q[2][1], 2 * q[2][0], 2 * q[2][1], p()); c.drawCircle(2 * r + 11, 0, 11, p()); c.drawCircle(2 * q[2][0] - 5, 2 * q[2][1] + 9, 11, p()); [c.drawLine(q[k][0] * .74, q[k][1] * .74, q[k + 1][0] * .74, q[k + 1][1] * .74, p(.7)) for k in (0, 2, 4)]
    a > 0 and (c.save(), c.translate(x, y), c.rotate(v), neon(c, g, f, a, 3.6), c.restore())
# ---------- 3: hun hvisker, og stenen gløder ----------
def hvisk(t):
    u = t - C_; g = float(ss(TYP - .06, TYP + .28, t) * (1 - ss(MEN - .06, MEN + .16, t))); ud_ = float(ss(MEN - .02, MEN + .42, t)); C, M, V = sten('mand', 1240, 210, 3); z = 1 + .03 * u; X, Y = 250 - 6 * u, 690; f = lambda q: hel(q, X, Y, 2 * np.sin(1.2 * t) - 1.5, 1., z); c3, m, v = f(C), f(M)[..., None], f(V)[..., None]; O = bund(t, (10, 50, 34), 640, 1.1); O = O * (1 - m) + c3 * m
    x, y = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32)); hx_, hy_ = 330, 990; d = np.hypot(x - hx_, y - hy_)[..., None]; ra = 60 + 1100 * float(ss(TYP - .05, TYP + .42, t)); gl = np.exp(-(d / 190) ** 2) * .5 * (1 + .3 * np.sin(8 * t)) * (1 - ud_) + g * (1 - ss(ra - 160, ra, d)); O = O + v * m * gl * f3(255, 110, 28) * 1.5 + m * gl * .10 * f3(255, 100, 30)
    kan = np.clip(m[..., 0] - pust(np.roll(m[..., 0], -14, 1), 9), 0, 1)[..., None] * ss(300, 560, x)[..., None]; O = O + kan * f3(60, 255, 165) * .9 * (1 - .8 * ud_)
    K0, KG = foto('kvinde', 440); a = 1 - ud_; xk = 800 - 22 * float(ss(0, 1.2, u)) + 160 * ud_; K = laeg(K0, xk / 2, 760 / 2, 3 * np.sin(1.6 * t) - 5, -1., 1.05); G = laeg(KG, xk / 2, 760 / 2, 3 * np.sin(1.6 * t) - 5, -1., 1.05); yy = net()[1]; K = K * (1 - ss(520, 620, yy)); n = rul(23, 30, 30, 90 * t); K = K * ss(ud_ * 2.6 - 1.5, ud_ * 2.6 - 1.1, n) if ud_ > 0 else K; O = O * (1 - .8 * halv(K)[..., None]) + halv(farv(ild(K, t, G, (.35, -1.), 17, 11, .92, 3))) * 1.05
    def h(c):
        p = 1 + .13 * abs(np.sin(np.pi * 1.7 * t)) + .5 * g; k = lambda q, w: (c.save(), c.translate(hx_, hy_), c.scale(p, p), c.drawPath(sk_hjerte(0, 0, 44), q), c.restore()); a = 1 - ud_
        if a > 0: k(P((255, 120, 36), .7 * a, sloer=24), 0); k(P((255, 170, 80), .85 * a), 0); k(P((255, 246, 214), a, 5), 0)
        gnister(c, t, 760, 1020, 70, .9, 4, (80, 255, 170), 700, 520); g > 0 and gnister(c, t, hx_, hy_, 80, g, 14, (255, 150, 60), 620, 520, 0, 0, .6)
        if ud_ > 0: gnister(c, t, 860, 860, 150, ud_ * (1 - .5 * ud_), 24, (120, 255, 190), 700, 760, 240, 0, .7); [c.drawCircle(hx_ + 20 * np.sin(3 * t + i), hy_ - 40 - 260 * ud_ * i / 7, 20 + 34 * i / 7, P((170, 190, 182), .22 * (1 - ud_ * .5), sloer=20)) for i in range(8)]
    q = flade(h); return glo(O * (1 - .2 * q[..., 3:]) + q[..., :3])
def sk_hjerte(x, y, r): p = skia.Path(); p.moveTo(x, y + r); p.cubicTo(x - r * 1.7, y - r * .1, x - r * .9, y - r * 1.2, x, y - r * .35); p.cubicTo(x + r * .9, y - r * 1.2, x + r * 1.7, y - r * .1, x, y + r); p.close(); return p
# ---------- 4: på skyen over byen ----------
@lru_cache(None)
def skyen():
    w, h = 1240, 640; y, x = np.mgrid[0:h, 0:w].astype(f32); r = np.random.default_rng(8); z = np.zeros((h, w), f32); f = stoej(61, w, h, 60) * .5 + stoej(62, w, h, 24) * .32 + stoej(63, w, h, 9) * .16; xx, yy = x + 26 * f, y + 22 * stoej(64, w, h, 34)
    for bx, by, br in [(210, 420, 120), (330, 350, 150), (480, 380, 170), (640, 350, 190), (800, 370, 170), (950, 390, 150), (1060, 430, 110), (560, 450, 150), (760, 460, 150), (400, 460, 130), (900, 470, 120)] + [(r.uniform(160, 1080), r.uniform(330, 480), r.uniform(50, 100)) for _ in range(26)]: d = 1 - ((xx - bx) / br) ** 2 - ((yy - by) / (br * .82)) ** 2; z = np.maximum(z, br * np.sqrt(np.clip(d, 0, 1)))
    z = pust(z, 5) + 15 * f; gx, gy = cv2.Sobel(z, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(z, cv2.CV_32F, 0, 1) / 8; n = 1 / np.sqrt(1 + gx ** 2 + gy ** 2); l = lambda a, b, c: np.clip((-gx * a - gy * b + c) * n / np.sqrt(a * a + b * b + c * c), 0, 1); al = ss(18, 74, z); return al.astype(f32), np.dstack([l(-.2, -1, .45)[..., None] * f3(150, 190, 176) * .85 + l(.1, 1., .15)[..., None] * f3(20, 220, 130) * .75 + l(1., .5, .2)[..., None] * f3(255, 120, 40) * .30 + f3(10, 22, 18)]).astype(f32)
@lru_cache(None)
def liggende():
    C, M, V = [q.copy() for q in sten('ligger', 1000, 120, 5)]; return C, M, V
def paasky(t):
    u = t - D_; a, s = skyen(); y0 = 700 + 90 * (1 - float(ud(np.clip(u / .9, 0, 1)))) - 10 * u + 9 * np.sin(1.7 * t); O = bund(t, (10, 46, 32), 640, 1.1) + bund(t + 3, (96, 42, 14), 1560, 1.7); r = np.random.default_rng(21)
    def by(c):
        for i in range(210): p = r.random(); y = 1010 + 930 * p ** 1.6; x = r.uniform(-60, 1140) + 26 * u * p; q = 3 + 34 * p ** 1.7 * r.uniform(.6, 1.2); f = [(255, 160, 56), (255, 160, 56), (60, 240, 150), (240, 240, 226)][r.integers(0, 4)]; c.drawCircle(x, y - 34 * u * p, q, P(f, r.uniform(.25, .8) * (1 - .35 * p) * (.8 + .2 * np.sin(5 * t + i)))); q > 9 and c.drawCircle(x, y - 34 * u * p, q, P(f, .5, 1.6))
    q = flade(by); O = O + q[..., :3] * .85; C, M, V = liggende(); X = 560 + 8 * np.sin(t)
    def pl(q, w, x, y, s=1., rot=0.): return hel(q, x, y, rot, 1., s)
    sA, sC = pl(a, 0, 540, y0 + 220), pl(s, 0, 540, y0 + 220); O = O * (1 - sA[..., None] * .96) + sC * sA[..., None]; g = float(ss(SKY - .05, SKY + .2, t))
    m, c3, v = pl(M, 0, X - 16, y0 - 6, 1.02, -1.5)[..., None], pl(C, 0, X - 16, y0 - 6, 1.02, -1.5), pl(V, 0, X - 16, y0 - 6, 1.02, -1.5)[..., None]; hm = flade(lambda c: (c.drawOval(R(196, y0 + 62, 318, y0 + 170), P((255, 255, 255))), c.drawPath(blod([(186, y0 + 96), (204, y0 + 56), (262, y0 + 48), (270, y0 + 66), (214, y0 + 118)]), P((255, 255, 255)))))[..., 3:]; O = O * (1 - hm) + f3(70, 80, 76) * (.55 + .4 * _bordstr()[..., None] * .3) * hm; O = O * (1 - m) + c3 * m; O = O + v * m * f3(255, 110, 28) * (.55 + .45 * np.sin(4 * t) * .4 + .8 * g); ka = np.clip(np.maximum(m, hm)[..., 0] - pust(np.roll(np.maximum(m, hm)[..., 0], 9, 0), 6), 0, 1)[..., None]; O = O + ka * f3(110, 255, 190) * .75
    fr = pl(a, 0, 560, y0 + 330, .96)[..., None]; fr = fr * ss(y0 + 152, y0 + 236, np.arange(H, dtype=f32))[:, None, None]; O = O * (1 - fr) + pl(s, 0, 560, y0 + 330, .96) * fr
    def ro(c):
        for j in range(22): p = (t * .40 + j / 22) % 1; c.drawCircle(300 + 70 * np.sin(4.6 * p + 1.3 * t) * p + 60 * p, y0 + 60 - 480 * p, 8 + 58 * p, P((120, 255, 196), .17 * (1 - p) * min(1, 7 * p), sloer=9 + 16 * p))
        gnister(c, t, 540, 1240, 80, .8, 33, (255, 160, 70), 900, 1300, 0, 0, 1.6)
    q = flade(ro); return glo(O + q[..., :3])
def tekst(c, t):
    for o, k, u in TX.nu(t):
        st = o['h'] / CAP; F = skrift(st); v = o['st'] == 'k'; gf = (255, 120, 60) if v and o['s'] in ('BYEN', 'ENZYM', 'TYPE,') else (30, 235, 150); z = 1 + .30 * (1 - ud(k)) * v; f = (255, 240, 230) if gf[0] == 255 else HV; c.save(); c.translate(o['x'] + o['b'] / 2, o['y'] - o['h'] / 2); c.scale(z, z); c.translate(-o['x'] - o['b'] / 2, -o['y'] + o['h'] / 2); c.drawString(o['s'], o['x'], o['y'], F, P((0, 0, 0), .55 * k, 16, sloer=14)); c.drawString(o['s'], o['x'], o['y'], F, P(gf, .95 * k, 10, sloer=26)); c.drawString(o['s'], o['x'], o['y'], F, P(gf, .9 * k, 5, sloer=8)); c.drawString(o['s'], o['x'], o['y'], F, P(f, k)); c.restore()
@lru_cache(None)
def _flis(): a = cv2.resize(stoej(71, W // 9, H // 9, 1.6), (W, H), interpolation=cv2.INTER_NEAREST); b = stoej(72, W, H, 9); return (a * .6 + b * .6).astype(f32)
def billede(n):
    t = n / 30
    if t < A_: O = taend(t)
    else: O = korsel(t) if t < B_ else lab(t) if t < C_ else hvisk(t) if t < D_ else paasky(t)
    if t > T - .34: k = float(ss(T - .32, T - .03, t)); O = O * (1 - k) + taend(t - T) * k
    b = 1.; bl = lambda t0, s, d=.13: s * float(ss(t0 - .07, t0, t)) * float(np.exp(-max(0, t - t0) / d)); O = O + bl(A_, 1.5) + bl(ENZ + .02, .55, .09); s = 9 * np.exp(-max(0, t - A_) / .1) * (t > A_) + 10 * np.exp(-max(0, t - ENZ) / .12) * (t > ENZ) + 7 * np.exp(-max(0, t - TYP) / .1) * (t > TYP)
    if s > .4: O = flyt(O, s * np.sin(61 * t), s * np.cos(47 * t), 0, 1.012)
    for tc in (B_, C_, D_): O = O * (1 - .8 * np.exp(-((t - tc) / .06) ** 2))
    if t > D_: a = .62 * float(ss(D_ + .2, D_ + .5, t) * (1 - ss(T - .32, T - .06, t))); y = np.arange(H, dtype=f32)[:, None, None]; O = O * (1 - a * ss(1500, 1580, y))
    q = flade(lambda c: tekst(c, t)); ud_ = max([u for _, _, u in TX.nu(t)] or [0]) if t < T - .4 else 0.
    if ud_ > 0: q = q * ss(ud_ * 3.2 - 1.9, ud_ * 3.2 - 1.75, _flis())[..., None]
    if t > T - .3: q = q * float(1 - ss(T - .28, T - .06, t))
    O = O * (1 - q[..., 3:]) + q[..., :3]
    def top(c): note(c, t, 'POV: hun er kemiker\nom natten', 'Lamin – Enzym', y=236, til=3.7, bund=(6, 12, 10)); vand(c, 1884, HV, .30); slut(c, t, D_ + .42, 300, 1590, HV, (255, 84, 70), .28, 1.02, t1=T - .20)
    O = oven(np.minimum(O, 1.4), flade(top)); return ud8(korn(vig(O, .22, .5, .5, .5), n, .020))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

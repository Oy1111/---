from verden import *
import verden as V
from verden import _tf
from sc1 import KB, LB, KR, drift, plet, lyspuls, kopper, MESS
KIDD = S_ + '/kl/'
@functools.lru_cache(8)
def kidd(n, x0=0., x1=1., y1=1., loft=1.25, kant=9):
    """Kidd fra hans egne optagelser som papirudklip: coverets farver og en hvid klippekant"""
    I = cv2.imread(KIDD + n + '.png', -1); h, w = I.shape[:2]; I = I[:int(h * y1), int(w * x0):int(w * x1)]; a = I[..., 3].astype(f32) / 255; L = duo(LY.lin(I[..., 2::-1]), .94, gul=False, loft=loft); y, x = np.where(a > .4); I = None; y0, y1_, x0_, x1_ = max(0, y.min()), y.max() + 1, x.min(), x.max() + 1; a, L = a[y0:y1_, x0_:x1_], L[y0:y1_, x0_:x1_]; m = kant + 6; a = np.pad(a, ((m, 0), (m, m))); L = np.pad(L, ((m, 0), (m, m), (0, 0))); k = cv2.dilate((a > .5).astype(f32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * kant + 1,) * 2)); k = cv2.GaussianBlur(k, (0, 0), 2.5); k = np.clip((k - .5) * 6 + .5, 0, 1); k[-2:] = k[-3]; O = f32((.88, .84, .74)) * (1 - a[..., None]) + L * a[..., None]; return np.dstack([O * k[..., None], k]).astype(f32)
def maskelin(P, sl=1.2):
    """polygon paa skaermen -> blød maske"""
    q = np.zeros((H, W), np.uint8); cv2.fillPoly(q, [np.int32(P)], 255, cv2.LINE_AA); return cv2.GaussianBlur(q.astype(f32) / 255, (0, 0), sl)
def roer(C, r, m=10):
    """et roer langs en kurve (fjederen)"""
    C = np.float64(C); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); u = np.cross(T, (0, 1, .02)); u /= np.linalg.norm(u, axis=1, keepdims=True); v = np.cross(T, u); b = np.linspace(0, 2 * math.pi, m); return (C[None] + r * (np.cos(b)[:, None, None] * u[None] + np.sin(b)[:, None, None] * v[None])).astype(f32)
# ---------------------------------------------------------------- 9. snakketaenderne
@functools.lru_cache(40)
def _tand(luk):
    Q = frit('taender', 1.15); h, w = Q.shape[:2]; g0, g1 = .40, .62; tab = luk / 12 * (g1 - g0) * .95; nh = int(h * (1 - tab)); y = np.arange(nh) / h; gap = g1 - g0 - tab; src = np.where(y < g0, y, np.where(y < g0 + gap, g0 + (y - g0) * (g1 - g0) / max(gap, 1e-3), y + tab)) * h; my = np.broadcast_to(src[:, None], (nh, w)).astype(f32); mx = np.broadcast_to(np.arange(w, dtype=f32), (nh, w)).astype(f32); return np.ascontiguousarray(cv2.remap(Q, mx, my, cv2.INTER_LINEAR)), nh / h
def tand(B, x, y, b, luk, vend=1, rot=0., lys=1.):
    Q, k = _tand(int(round(kl(luk) * 12))); saet(B, Q, x, y, b, rot, sx=vend, skygge=(.5, .16, 18, .8), lys=lys)
def s09(t):
    z = drift(t, 22.3, 24.25, 1.25, 1.32); B = plade('bord', .5, .76, z); lyspuls(B, t); st = t >= 23.66; u = min(t, 23.66)
    for x, y, b, v, f, p in ((540, 1236, 200, 1, 7.1, .3), (250, 1300, 230, -1, 8.3, 1.4), (835, 1290, 225, 1, 7.7, 2.2), (300, 1560, 440, -1, 6.5, 0.), (790, 1600, 460, 1, 6.5, 1.57)):
        ind_ = ud(d_(t, 22.3 + .1 * p, 22.52 + .1 * p)); s = abs(math.sin(math.pi * f * u + p)); hop = (abs(math.sin(math.pi * u / B_ + p)) * 26) * (not st); tand(B, x, y - hop - 700 * (1 - ind_), b, 1. if st else 1 - s, v, 0 if st else 3 * math.sin(9 * u + p))
    raekke(B, [('JA', 22.4), ('DE', 22.62), ('VIL', 22.84)], 250, 130, t); ord_(B, 'SNAK', 540, 620, 360, t, 23.08); raekke(B, [('OM', 23.44), ('MIG', 23.64)], 820, 170, t, ind='slam'); return B
# ---------------------------------------------------------------- 10. klaedet bliver en paraglider, og hatten er kurven
def _skaerm(t, k=0.):
    n, m = 150, 40; u = np.linspace(-1, 1, n)[None]; v = np.linspace(0, 1, m)[:, None]; th = u * 1.13; R = 13.5; cho = 8.2 * np.sqrt(np.clip(1 - .72 * u ** 4, .05, 1)); celle = np.abs(np.sin(math.pi * 9 * u)) ** .6; pro = np.sin(math.pi * v ** .55) * .9 + .42 * celle * np.sin(math.pi * np.clip(v * 1.1, 0, 1)) ** .5; r = R + pro + .10 * np.sin(6 * t + 9 * u) * v; X = r * np.sin(th); Y = r * np.cos(th) * .74; Z = (v - .5) * cho; return np.stack([X + 0 * v, Y + 0 * v, Z + 0 * u], -1)
def _drej(P, ax=0., az=0.):
    c, s = math.cos(ax), math.sin(ax); X, Y, Z = P[..., 0], P[..., 1], P[..., 2]; Y, Z = Y * c - Z * s, Y * s + Z * c; c, s = math.cos(az), math.sin(az); return np.stack([X * c - Y * s, X * s + Y * c, Z], -1)
@functools.lru_cache(1)
def _hatprofil():
    P = np.float64([(0.02, 0), (3.6, 0), (3.95, .25), (4.0, .8), (3.75, 3.5), (3.7, 6.2), (3.95, 8.6), (4.2, 9.0), (6.1, 9.25), (6.6, 9.7), (6.5, 9.95), (4.3, 9.5)]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(0, s[-1], 80); return np.stack([np.interp(q, s, P[:, i]) for i in (0, 1)], 1)
def hatnet(st=1.): p = _hatprofil() * st; a = np.linspace(0, 2 * math.pi, 100); return np.stack([p[:, :1] * np.cos(a), np.broadcast_to(p[:, 1:], (80, 100)), p[:, :1] * np.sin(a)], -1)
def s10(t):
    a, b = 24.25, 26.0; u = t - a; B = plade('bjerge', .5 - .05 + .10 * d_(t, a, b), .62, drift(t, a, b, 1.25, 1.42), loft=1.15); lyspuls(B, t); k = ud(d_(t, a, 25.2)); fl = ind(d_(t, 25.55, 26.02)); sc = .95 + .10 * k + 9 * fl ** 1.5; az = .17 * math.sin(2.6 * u + .5) * (1 - fl); x, y = mix(-4, .6, k) + 1.5 * math.sin(1.7 * u), mix(mix(-13, -6.0, k) + .8 * math.sin(3 * u), -10.3 * sc, fl ** .6)
    f = lambda P: (_drej(P, -.50, az) * sc + np.float64((x, y, 0))).astype(f32); P = f(_skaerm(t)); hang = np.float64([(-1.1, -7.6, 0), (1.1, -7.6, 0)])
    def snor(c):
        for i in range(1, 18):
            u_ = -1 + i / 9; th = u_ * 1.13
            for v in (.05, .85):
                cho = 8.2 * math.sqrt(max(.05, 1 - .72 * u_ ** 4)); q = KR.px(np.stack([f(np.float64([13.4 * math.sin(th), 13.4 * math.cos(th) * .74, (v - .5) * cho])), f(hang[0 if u_ < 0 else 1])])); c.drawLine(float(q[0, 0]), float(q[0, 1]), float(q[1, 0]), float(q[1, 1]), skia.Paint(AntiAlias=True, Color=skia.Color(236, 226, 200, 190), StrokeWidth=2.2 * sc ** .5))
    hp = KR.px(f(np.float64([0, -8.6, 0]))); s1 = KR.f / 100 * sc; hx, hy = float(hp[0]), float(hp[1]); gr = -math.degrees(az)
    raekke(B, [('JEG', 24.32), ('UD', 24.55), ('AT', 24.78)], 240, 124, t); ord_(B, 'PARAGLIDE', 540, 500, 300, t, 24.94)
    paa(B, skia_lag(snor)); K_ = kidd('voice_1', .30, .585, .47, 1.9)
    H_ = (_drej(hatnet(.74) - np.float64((0, 7.3, 0)), .25, az) * sc).astype(f32) + f32([(hx - 540) / 35.8, -(hy - 960) / 35.8 + 1.2 * sc, 0]); A, I, _ = net(H_, KR, farve=(.17, .19, .32), lys=.95); B *= 1 - A[..., None]; B += I * A[..., None]
    ox, oy, rx = hx, hy - 1.2 * s1, 4.35 * .74 * s1; a_ = np.linspace(0, math.pi, 24); ex, ey = rx * np.cos(a_), rx * .25 * np.sin(a_) - 2; c_, q_ = math.cos(-az), math.sin(-az); R_ = rx * 8; pol = [(ox + R_, oy), (ox + R_, oy - R_), (ox - R_, oy - R_), (ox - R_, oy)][::1]; pol = [(ox + R_, oy - R_), (ox + R_, oy)] + [(ox + c_ * x - q_ * y, oy + q_ * x + c_ * y) for x, y in zip(ex, ey)] + [(ox - R_, oy), (ox - R_, oy - R_)]
    saet(B, K_, ox, oy + 1.3 * s1, 5.0 * s1, gr + 5 * math.sin(5 * t), anker=(.5, 1.), ramme=maskelin(pol))
    klaede(B, P, KR, Lys((-46, -14, 130), 1.25, blod=2.4), staerk=0, krus=.02); return B
# ---------------------------------------------------------------- 11. trolden i aesken
KA = Kam((0, 80, 172), (0, 31, 0), 25.)
def _kassekol(t): return [(x, 7, z, 7.5, 9.5, 7.5, .5) for x in (-6.5, 0, 6.5) for z in (-5, 5)] + [(4, 18.5, -4, 9.5, 7.5, 6.5, .5)]
def _kassepins(t, P):
    if t < 1.94: return []
    k = t - 1.94; return [(0, j, tuple(P[0, j] + np.float64((1.7, 3.6 + 9 * k, -.4)))) for j in range(0, P.shape[1], 4)]
def _kassesim():
    n = 96; P0 = ark(n, 60, 32, 0, 1, 12, 5); return sim('kasse5', P0, 82, _kassepins, _kassekol, side=60., forud=45, luft=1.2)
KASSE = ((.258, .655), (.535, .702), (.757, .665), (.494, .627))                                       # aabningens fire hjoerner paa pladen
def s11(t):
    a, b = 26.0, 29.7; z = drift(t, a, b, 1.10, 1.17); cy = .30; B = plade('aeske', .5, cy, z, loft=1.25); lyspuls(B, t); pop = t - 28.12; q = [plpx('aeske', *p, .5, cy, z) for p in KASSE]; mx, my = np.mean(q, 0); bw = q[2][0] - q[0][0]
    if pop > 0:
        f = fj(pop, 1.9, 3.2); lo = .5 * (1 + math.cos(2 * math.pi * (t - 29.16) / B_)) * d_(t, 28.9, 29.1); hoej = 270 * f - 55 * lo; sv = (.17 * math.sin(7.3 * pop) * math.exp(-1.0 * pop) + .08 * math.sin(2 * math.pi * (t - 29.16) / (2 * B_)) * d_(t, 28.8, 29.1)); tx, ty = mx + 1.6 * hoej * math.sin(sv), my + 40 - hoej * math.cos(sv)
        n = 520; s = np.linspace(0, 1, n); o = s * 2 * math.pi * 6; cx, cy_ = mix(mx, tx, s ** 1.3), mix(my + 150, ty + 10, s); rr = bw * .19; C = np.stack([(cx + rr * np.cos(o) - 540) / 35.8, -(cy_ + rr * .30 * np.sin(o) - 960) / 35.8, rr * np.sin(o) / 35.8], -1); A, I, _ = net(roer(C, .34), KR, lys=1.1); ram = maskelin([(0, -10), (1080, -10), (1080, q[2][1]), q[2], q[1], q[0], (0, q[0][1])])
        A = A * ram; B *= 1 - A[..., None]; B += duo(I, .6, gul=False) * A[..., None]; saet(B, kidd('p3_3', 0., .8, .93, 1.15), tx, ty + 40, 455, math.degrees(sv), anker=(.5, 1.), ramme=ram)
    i = (t - a) * 30
    if t < 28.9: P = _kassesim(); i = kl(i, 0, len(P) - 1); j = int(i); Q = (P[j] * (1 - i + j) + P[min(j + 1, len(P) - 1)] * (i - j)).astype(f32).copy(); klaede(B, Q, KA, LB, staerk=.8 if t < 27.9 else .0)
    for s, fv in ((-1, (.10, .17, .44)), (1, (.30, .17, .07))):
        # oejnene kigger paa aesken, maa kigge vaek, og glor saa op paa ham
        w = blod(d_(t, 26.25, 26.45)) * (1 - blod(d_(t, 27.35, 27.55))); op = .55 * ud(d_(t, 28.12, 28.3)); oeje(B, 540 + s * 415, 1742, 92, (-s * mix(.62, -.80, w), mix(.10, -.05, w) + op), fv)
    if t < 27.43: raekke(B, [('DET', 26.0), ('ER', 26.1)], 230, 130, t); ord_(B, 'SVÆRT', 540, 560, 320, t, 26.24); raekke(B, [('AT', 26.6), ('SE', 26.73), ('PÅ', 27.0), ('EN', 27.3)], 760, 150, t)
    if t < 28.2: raekke(B, [('DER', 27.46)], 250, 130, t, 28.10); ord_(B, 'BRUGER', 540, 600, 340, t, 27.66, 28.10)
    ord_(B, 'LIVET', 540, 440, 330, t, 28.2); raekke(B, [('SOM', 28.6), ('EN', 28.93), ('LEG', 29.16)], 615, 150, t)
    return B
# ---------------------------------------------------------------- 12. uret loeber til 04.52
URC = (.492, .629, .425)                                                                                    # skivens midte og radius i udklippet (maales)
def visere(c, x, y, r, tim, sek, tal=True):
    nv = skia.Color(16, 22, 62); p = skia.Paint(AntiAlias=True, Color=nv)
    if tal:
        f = skia.Font(_tf('anton'), r * .20)
        for i in range(60):
            a = i * math.pi / 30; r0 = .90 if i % 5 else .86; c.drawLine(x + r * r0 * math.sin(a), y - r * r0 * math.cos(a), x + r * .94 * math.sin(a), y - r * .94 * math.cos(a), skia.Paint(AntiAlias=True, Color=nv, StrokeWidth=r * (.008 if i % 5 else .02)))
        for i in range(1, 13): a = i * math.pi / 6; s = str(i); w = f.measureText(s); c.drawString(s, x + r * .70 * math.sin(a) - w / 2, y - r * .70 * math.cos(a) + r * .083, f, p)
    sk = skia.Paint(AntiAlias=True, Color=skia.Color(10, 12, 40, 90), ImageFilter=skia.ImageFilters.Blur(r * .012, r * .012))
    def vis(a, L, b, pa, ox=0, oy=0): c.save(); c.translate(x + ox, y + oy); c.rotate(math.degrees(a)); q = skia.Path(); q.moveTo(-b, r * .14); q.lineTo(-b * 1.1, -L * .55); q.quadTo(-b * 2.6, -L * .72, 0, -L); q.quadTo(b * 2.6, -L * .72, b * 1.1, -L * .55); q.lineTo(b, r * .14); q.close(); c.drawPath(q, pa); c.restore()
    ah, am = tim * math.pi / 6, tim * 2 * math.pi
    for L, b, a in ((r * .50, r * .030, ah), (r * .78, r * .022, am)): vis(a, L, b, sk, r * .02, r * .03); vis(a, L, b, p)
    c.save(); c.translate(x, y); c.rotate(sek * 6); c.drawRect(skia.Rect.MakeXYWH(-r * .006, -r * .84, r * .012, r * 1.06), skia.Paint(AntiAlias=True, Color=skia.Color(232, 180, 10))); c.restore(); c.drawCircle(x, y, r * .045, p); c.drawCircle(x, y, r * .02, skia.Paint(AntiAlias=True, Color=skia.Color(232, 180, 10)))
def ur(B, x, y, b, tim, sek, rot=0., slor=0., lys=1., bold=0.):
    """lommeuret med midten af skiven i (x, y), b = udklippets bredde"""
    Q = frit('ur', 1.1); h, w = Q.shape[:2]; cx, cy, r = URC; saet(B, Q, x, y, b, rot, anker=(cx, cy), slor=slor, lys=lys, skygge=None); R = r * b; U = skia_lag(lambda c: (c.translate(x, y), c.rotate(rot), visere(c, 0, 0, R, tim, sek))); U = bloed(U, slor) if slor else U; U[..., :3] *= lys; paa(B, U); return B
def s12(t):
    z = drift(t, 29.7, 31.6, 1., 1.08); B = plade('bord', .5, .80, 1.9, sl=6) * .9; lyspuls(B, t); k = d_(t, 29.75, 30.62); k = 1 - (1 - k) ** 3; tim = mix(22.0, 28 + 52 / 60, k) + .012 * math.exp(-7 * max(0, t - 30.62)) * math.sin(40 * (t - 30.62)) * (t > 30.62); plet(B, 620, 1515, 400, 370, .6, 60); ur(B, 540, 1415, 850 * z, tim, (t * 6) // 1 * 1. * 6 % 60 + 20, 6)
    raekke(B, [('DET', 29.9), ('BLEVET', 30.2)], 230, 130, t); ord_(B, 'SENT', 540, 525, 310, t, 30.46); ord_(B, 'YEAH', 540, 662, 140, t, 30.95); return B
# ---------------------------------------------------------------- 13. hypnose
LUKB = 510 / 436
def s13(t):
    z = drift(t, 31.6, 33.3, 1., 1.06); B = plade('bord', .5, .78, 1.55, sl=3); lyspuls(B, t); A = .46 * math.cos(2 * math.pi * (t - 31.6 - .1) / (4 * B_)); va = math.sin(2 * math.pi * (t - 31.7) / (4 * B_)); luk = d_(t, 32.30, 32.37); hv = -3.2 * math.sin(2 * math.pi * (t - 31.95) / (4 * B_)) * (1 - .6 * luk)
    b = 800 * z; ned = 26 * blod(d_(t, 32.3, 32.9))
    n = 'kanin_luk' if t >= 32.335 else 'kanin'; sq = .045 * math.exp(-9 * (t - 32.335)) * math.cos(22 * (t - 32.335)) if t >= 32.335 else .03 * d_(t, 32.2, 32.33)
    saet(B, frit(n, 1.0, False), 540, 1800 + ned, b * (LUKB if n == 'kanin_luk' else 1.) * (1 + sq), hv, skygge=(.45, .12, 30, .8))
    raekke(B, [('DU', 31.8), ('BLEVET', 32.03)], 230, 130, t)
    # kaeden og uret svinger foran snuden
    px_, py_, L = 540, -260, 1230; x, y = px_ + L * math.sin(A), py_ + L * math.cos(A)
    def kaede(c):
        n = 46; q = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color=skia.Color(214, 210, 200)); m = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8, Color=skia.Color(20, 26, 60)); c.translate(px_, py_); c.rotate(-math.degrees(A))
        for i in range(n): yy = (L - 190) * i / n; w = 15 if i % 2 else 7; [c.drawOval(skia.Rect.MakeXYWH(-w / 2, yy, w, (L - 190) / n * 1.5), k_) for k_ in (m, q)]
    paa(B, skia_lag(kaede)); ur(B, x, y, 380, 28 + 52 / 60, t * 60 % 360 / 6, -math.degrees(A), slor=5.5 * abs(va))
    ord_(B, 'TRÆT', 540, 560, 340, t, 32.33); ord_(B, 'YEAH', 540, 740, 150, t, 32.83); return B
# ---------------------------------------------------------------- 14. hop bag paa cyklen
HJUL = ((.25, .679), (.768, .686), .137)
@functools.lru_cache(1)
def _cykel():
    """cyklen i fuld ramme (1152 x 768) og hjulene for sig, saa de kan rulle"""
    I = cv2.imread(V._find('cykel')).astype(f32) / 255; b, g, r = I[..., 0], I[..., 1], I[..., 2]; d = g - np.maximum(r, b); a = 1 - np.clip((d - .07) / .17, 0, 1); gl = ((r + g) / 2 - b > .28) & (r > .45); k, lab, st, _ = cv2.connectedComponentsWithStats((a > .35).astype(np.uint8)); ok = lab == 1 + st[1:, 4].argmax(); a = a * cv2.dilate(ok.astype(np.uint8), np.ones((3, 3), np.uint8)); g = np.minimum(g, np.maximum(r, b)); L = duo(np.stack([r, g, b], -1) ** 2.2, .9, gul=False, loft=2.6) + f32((.004, .007, .03)); return np.dstack([L * a[..., None], a]).astype(f32)
@functools.lru_cache(1)
def _rul():
    """hjulene, naar de ruller: egerne bliver til et svagt slør, stellet staar stille"""
    Q = _cykel().copy(); h, w = Q.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(f32); R = HJUL[2] * w; tyk = np.clip((cv2.GaussianBlur(Q[..., 3], (0, 0), 3.2) - .5) / .2, 0, 1)
    for cx, cy in HJUL[:2]: d = np.hypot(xx - cx * w, yy - cy * h); V_ = sum(cv2.warpAffine(_cykel(), cv2.getRotationMatrix2D((cx * w, cy * h), 15. * i, 1.), (w, h)) for i in range(24)) / 24; m = (np.clip((R * .84 - d) / 3, 0, 1) * np.clip((d - R * .15) / 3, 0, 1) * (1 - tyk))[..., None]; Q = Q * (1 - m) + V_ * .8 * m
    return Q
def cykel(B, x, y, b, rul, rot=0., lys=1.1, skyg=True):
    """midten af hjulenes bund i (x, y). rul 0-1: hjulene staar stille eller ruller"""
    Q = _cykel() * (1 - rul) + _rul() * rul
    if skyg: plet(B, x + 30, y + 4, b * .42, b * .022, .75, 16)
    return saet(B, Q, x, y, b, rot, anker=(.5 * (HJUL[0][0] + HJUL[1][0]), .925), lys=lys)
def s14(t):
    a, b = 33.3, 35.95; fart = blod(d_(t, 34.35, 34.9)); vej = max(0, t - 34.35) ** 1.5 * .30; z = 1.25; B = plade('bjerge', .30 + .08 * d_(t, a, b) + vej * .40, .74, 1.75, loft=.95, sl=4) * .55
    yy, xx = np.mgrid[0:H, 0:W].astype(f32) if False else silke._g(W, H)[::-1]; lk = np.exp(-(((xx - 540) / 500) ** 2 + ((yy - 1250) / 430) ** 2) ** 1.7); B += lk[..., None] * f32((.66, .60, .48)) * .80 * (1 + .1 * puls(t))         # spotten paa taeppet, saa den sorte cykel staar tydeligt
    gy = 1600; br = 1120; land = 34.13; sq = math.exp(-7 * max(0, t - land)) * math.sin(22 * (t - land)) if t > land else 0; hop = 9 * abs(math.sin(math.pi * t / B_)) * fart; x = 540 + 10 * math.sin(2 * t); ry = gy - br * (.925 - .395) * 768 / 1152; rx = x - br * (.509 - .195)
    u = (t - 33.45) / (land - 33.45); kx, ky = (mix(-170, rx + 30, kl(u)), mix(gy, ry, kl(u)) - 560 * 4 * kl(u) * (1 - kl(u)) * .62) if u < 1 else (rx + 30, ry - hop * 1.3 + 9 * sq); rk = mix(-24, 10, kl(u)) if u < 1 else 0
    def kan(): saet(B, frit('kaninside'), kx, ky + 12, 350, rk, sy=1 - .14 * sq - (.10 if t < 33.5 else 0), anker=(.5, 1.))
    cykel(B, x, gy - hop + 5 * abs(sq), br, fart, -1.2 * sq - 1.2 * fart); kan()
    if t < 34.65: ord_(B, 'HOP', 540, 450, 340, t, 33.49); raekke(B, [('BAG', 33.69), ('PÅ', 33.95), ('CYKLEN', 34.13)], 685, 180, t, ind='slam')
    raekke(B, [('JEG', 34.69), ('KAN', 34.85), ("VIS'", 35.05)], 240, 130, t); raekke(B, [('HVOR', 35.3)], 560, 320, t, ind='slam'); raekke(B, [('DU', 35.57), ('SKAL', 35.73)], 710, 130, t); return B
# ---------------------------------------------------------------- 15. i hatten
def aand(B, x, y, r, k):
    """en flade i billedet traekker vejret"""
    x0, x1, y0, y1 = max(0, int(x - 2.2 * r)), min(W, int(x + 2.2 * r)), max(0, int(y - 2.2 * r)), min(H, int(y + 2.2 * r)); Y, X = np.mgrid[y0:y1, x0:x1].astype(f32); g = np.exp(-(((X - x) ** 2 + (Y - y) ** 2) / r ** 2) ** 1.2) * k; B[y0:y1, x0:x1] = cv2.remap(B, x + (X - x) * (1 - g), y + .0 * r + (Y - y) * (1 - g) + g * r * .25, cv2.INTER_LINEAR)[..., :]; return B
def s15(t):
    z = drift(t, 35.95, 37.02, 1.0, 1.10); B = plade('hat', .5, .80, z * 1.24, loft=1.15); lyspuls(B, t); x, y = plpx('hat', .56, .72, .5, .80, z * 1.24); aand(B, x, y, 180, .05 * (.5 - .5 * math.cos(2 * math.pi * (t - 35.95) / (4 * B_))))
    ord_(B, 'SOVE', 540, 520, 380, t, 36.03); ord_(B, 'YEAH', 540, 695, 140, t, 36.53); return B
# ---------------------------------------------------------------- 16. kaninens oeje
OEJE = (.545, .475, .172)
def s16(t):
    a, b = 37.02, 39.0; z = drift(t, a, b, 1.9, 2.15); C_ = (.60, .400); B = plade('oeje', *C_, z, loft=1.35); lyspuls(B, t, .05); x, y = plpx('oeje', *OEJE[:2], *C_, z); r = OEJE[2] * 1080 * z * 1344 / 1344
    k = ud(d_(t, 37.80, 38.0))
    if k > 0: Q = kidd('jamel_0', .25, .80, .80, 1.6, 1); U = np.zeros((H, W, 3), f32); U4 = np.zeros((H, W, 3), f32); saet(U, Q, x + 8 * math.sin(2 * t), y + r * .92, r * 1.35, -4, anker=(.5, 1.)); yy, xx = silke._g(W, H)[::-1]; d = np.hypot(xx - x, yy - y) / r; m = np.clip((.90 - d) / .22, 0, 1); q = cv2.GaussianBlur(U, (0, 0), 1.2); B += q * (m * .62 * k)[..., None] * f32((.85, .9, 1.05))
    if t < 37.84: raekke(B, [('DIT', 37.15)], 250, 130, t); ord_(B, 'BLIK', 540, 600, 340, t, 37.37); raekke(B, [('HAR', 37.63)], 760, 130, t)
    ord_(B, 'HOLDT', 540, 460, 340, t, 37.89); raekke(B, [('MIG', 38.13), ('HEN', 38.35)], 640, 150, t, ind='slam'); return B
# ---------------------------------------------------------------- 17. klaederne, der aldrig faar ende
@functools.lru_cache(1)
def _baandtryk():
    f = [(.90, .84, .70), (.90, .60, .012), (.030, .050, .20)]; n = 1500; T = np.zeros((40, n * 3, 4), f32)
    for i, c in enumerate(f): T[:, i * n:(i + 1) * n, :3] = c
    T[..., 3] = 1; return T
def s17(t):
    a, b = 39.0, 40.8; u = t - a; B = plade('bord', .5, .82, 1.35); lyspuls(B, t); hx, hy = 540, 1655; fr = 9 * u + 46 * u ** 1.15; L = kl(fr, 2, 130); n = 420; s = np.linspace(0, L, n)
    # s = afstanden fra hatten; knuderne foelger stoffet, og stoffet bliver ved
    w = np.clip(s / 14, 0, 1); x = 9.5 * np.sin(s * .125 - 1.5 * u + .4) * w + 1.0 * np.sin(s * .31 + 4 * u) * w; y = -21.0 + 14 * (1 - np.exp(-s / 9)) + s * .30 + 1.5 * np.sin(s * .2 - 3 * u) * w; zc = 9 * np.cos(s * .125 - 1.5 * u) * w
    ma = (fr - s) / 26.; knu = np.abs(((ma + .5) % 1) - .5) * 2; br = 6.2 * (.16 + .84 * np.clip(knu * 1.9, 0, 1) ** .7) * np.clip(.35 + s / 9, 0, 1); C = np.stack([x, y, zc], -1); P = np.swapaxes(baand(C, br, (.2, .1, 1), .9 * np.sin(s * .09 + 2 * u), 13, .0, t), 0, 1)
    fa = f32([(.88, .80, .64), (.86, .575, .006), (.05, .08, .30)]); ix = np.floor(ma).astype(int) % 3; T = np.zeros((13, n, 4), f32); T[..., :3] = fa[ix][None]; T[..., 3] = 1
    H_ = (_drej(hatnet(1.05) - np.float64((0, 9.9, 0)), .33)).astype(f32) + f32([0, -14.6, 0]); plet(B, 640, 1830, 330, 60, .7, 40); A, I, _ = net(H_, KR, farve=(.17, .19, .32), lys=.85); B *= 1 - A[..., None]; B += I * A[..., None]
    a_, I_, _ = tegn(P, KR, Lys((-60, 80, 110), 1.05), tryk=T, krus=.012); xx, yy = silke._g(W, H); my = 960 + 14.6 * 35.8; rx, ry = 4.4 * 1.05 * 35.8, 4.4 * 1.05 * 35.8 * math.sin(.33); foran = my + ry * np.sqrt(np.clip(1 - ((xx - 540) / rx) ** 2, 0, 1)) - 3; a_ = a_ * np.clip(foran - yy, 0, 1); B *= 1 - a_[..., None]; B += I_ * a_[..., None]
    raekke(B, [('DERFOR', 39.05), ('JEG', 39.37), ('ER', 39.57)], 225, 118, t); raekke(B, [('BLEVET', 39.71), ('SÅ', 39.99)], 395, 118, t); ord_(B, 'LÆNGE', 540, 725, 360, t, 40.19); return B
# ---------------------------------------------------------------- 18. moenten forsvinder
GM = f32((1.10, .84, .30, 1.))
def s18(t):
    a, b = 40.8, 42.25; B = plade('lomme', .62, .385, drift(t, a, b, 1.30, 1.38), loft=1.5); lyspuls(B, t); raekke(B, [('DU', 40.85), ('MANGLER', 41.11)], 240, 128, t, 42.2); st = 360; h = st * KAP; y = 610; bm, bn, bt = (bredde(o, st) for o in 'MNT'); d = h * .98; g = 14; X = 540 - (bm + bn + bt + d + 3 * g) / 2
    ord_(B, 'M', X + bm / 2, y, st, t, 41.53); ord_(B, 'N', X + bm + d + 2 * g + bn / 2, y, st, t, 41.53, seed=1); ord_(B, 'T', X + bm + d + 3 * g + bn + bt / 2, y, st, t, 41.53, seed=2); cx, cy = X + bm + g + d / 2, y - h / 2
    import udklip
    k = ud(d_(t, 41.30, 41.53)); fo = d_(t, 41.72, 41.84)
    if k > 0 and fo < 1: q = math.exp(-6 * max(0, t - 41.53)); paa(B, GM * skia_lag(lambda c: udklip.moent(c, 20, mix(300, cx, k), mix(1290, cy, k) - 160 * math.sin(math.pi * k), d * (1 - .9 * ind(fo)), 720 * (1 - k) + 30 * math.sin(9 * t) * q + 900 * fo, 0, 1., 0)))
    if 0 < (q := t - 41.80) < .5:
        g_ = np.random.default_rng(3); P = [(g_.uniform(0, 6.3), g_.uniform(160, 560), g_.uniform(3, 8)) for _ in range(40)]; paa(B, skia_lag(lambda c: [c.drawCircle(cx + math.cos(a_) * v * (1 - math.exp(-4 * q)), cy + math.sin(a_) * v * (1 - math.exp(-4 * q)) + 260 * q * q, r * (1 - q / .5), skia.Paint(AntiAlias=True, Color=skia.Color(250, 222, 110))) for a_, v, r in P]))
    raekke(B, [('PÅ', 41.80), ('LOMMEN', 41.99)], 810, 150, t, ind='slam'); return B
# ---------------------------------------------------------------- 19. vi to under klaedet, og saa ingenting
def _tokol(t):
    if t > 1.24: return []
    return [(-15, 9, 0, 11.5, 13, 9, .45), (-15, 27, 0, 7.5, 8, 7.5, .45), (-19.5, 37, 0, 2.5, 8, 2.5, .45), (-10.5, 37, 0, 2.5, 8, 2.5, .45), (15, 9, 0, 12, 14, 9, .45), (15, 30, 0, 7.5, 9.5, 8, .45)]
def _topins(t, P):
    if t > 1.20: return []
    n = P.shape[0]; c = n // 2; d = int(round(21 / 96 * (n - 1))); k = blod(kl((t + 55 / 30) / 1.3)); st = 96 / (n - 1); return [(c + e, c + s * d + f, (mix(s * 21., s * 15., k) + f * st * .97, mix(60, h, k) - .12 * (e * e + f * f), e * st * .97)) for s, h in ((-1, 35.6), (1, 40.1)) for e in range(-2, 3) for f in range(-2, 3)]
def _tosim(): n = 130; P0 = ark(n, 96, 60, 0, 0, 0, 8); return sim('to4', P0, 66, _topins, _tokol, side=96., forud=55, luft=1.3)
KT = Kam((-2.2, 54, 224), (-2.2, 21, 0), 25.)
def s19(t):
    a, b = 42.25, 44.3; B = plade('bord', .5, .685, drift(t, a, b, 2.0, 2.1)); lyspuls(B, t); P = _tosim(); i = kl((t - a) * 30, 0, len(P) - 1); j = int(i); Q = (P[j] * (1 - i + j) + P[min(j + 1, len(P) - 1)] * (i - j)).astype(f32); klaede(B, Q, KT, LB)
    raekke(B, [('MEN', 42.25), ('VI', 42.47), ('TO', 42.70)], 240, 130, t); ord_(B, 'MANGLER', 540, 440, 200, t, 42.97); ord_(B, 'INGENTING', 540, 730, 330, t, 43.51); return B
# ---------------------------------------------------------------- 20. buongiorno: det er blevet morgen
def sol(B, t, k=1.):
    """loevet udenfor vugger i solen"""
    g = np.zeros((H // 8, W // 8), f32); yy, xx = np.mgrid[0:H // 8, 0:W // 8].astype(f32); n = stoej(W // 8 + 60, H // 8 + 60, 22, 12); dx, dy = 20 + 9 * math.sin(1.3 * t), 20 + 5 * math.sin(1.7 * t + 1); g = cv2.remap(n.astype(f32), xx + dx + 3 * np.sin(yy * .08 + 2 * t), yy + dy, cv2.INTER_LINEAR); g = np.clip((g - .48) * 7 + .5, 0, 1); g = cv2.resize(cv2.GaussianBlur(g, (0, 0), 1.6), (W, H), interpolation=cv2.INTER_LINEAR); B *= (1 - .17 * k * g)[..., None]; return B
def damp(B, t, P, k=.5):
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(f32); n = stoej(400, 700, 26, 5); O = np.zeros_like(xx)
    for x, y, h in P: u = (y / 4 - yy) / (h / 4); w = (12 + 34 * u) * 1.; cx = x / 4 + 12 * np.sin(u * 4 - t * 2.2) * u; m = np.exp(-((xx - cx) / np.maximum(w, 4)) ** 2) * np.clip(u * 5, 0, 1) * np.clip(1 - u, 0, 1); q = cv2.remap(n.astype(f32), (xx * 1.2 + 9 * np.sin(yy * .05 + t)) % 398, (yy * .8 + t * 62) % 698, cv2.INTER_LINEAR); O += m * np.clip((q - .36) * 2.4, 0, 1)
    O = cv2.resize(cv2.GaussianBlur(O, (0, 0), 1.5), (W, H), interpolation=cv2.INTER_LINEAR); B += O[..., None] * k * f32((1., .97, .90)) * .5; return B
KOP = [(.47, .505, 430), (.69, .675, 330), (.725, .63, 300)]
GULD = f32((1.18, 1.0, .70)); MB = dict(farve=NAVY, vend=False, sk=0)
def s20(t):
    a, b = 44.3, 47.6; z = drift(t, 44.9, b, 1.20, 1.06); B = plade('morgen', .56, .62, z, k=.40, loft=1.25) * GULD; sol(B, t); damp(B, t, [(*plpx('morgen', u, v, .56, .62, z), h) for u, v, h in KOP]); k = puls(t, 7); B *= 1 + .05 * k
    ord_(B, 'BUON', 540, 520, 430, t, 44.99, **MB); ord_(B, 'GIORNO', 540, 870, 430, t, 45.47, **MB); return B
# ---------------------------------------------------------------- 21. de tre kopper
def ikon(c, n, x, y, r, f):
    p = skia.Paint(AntiAlias=True, Color=f)
    if n == 0: q = skia.Path(); q.moveTo(x, y + .78 * r); q.cubicTo(x - 1.35 * r, y - .05 * r, x - .75 * r, y - .95 * r, x, y - .34 * r); q.cubicTo(x + .75 * r, y - .95 * r, x + 1.35 * r, y - .05 * r, x, y + .78 * r); c.drawPath(q, p)
    elif n == 1: w = .17 * r; c.drawCircle(x, y, .80 * r, skia.Paint(AntiAlias=True, Color=f, Style=skia.Paint.kStroke_Style, StrokeWidth=w)); [c.drawRoundRect(skia.Rect.MakeXYWH(x - a * r / 2, y - b * r / 2, a * r, b * r), w / 2, w / 2, p) for a, b in ((.85, .19), (.19, .85))]
    else: c.drawRoundRect(skia.Rect.MakeXYWH(x - .86 * r, y - .68 * r, 1.72 * r, 1.16 * r), .34 * r, .34 * r, p); q = skia.Path(); q.moveTo(x - .45 * r, y + .4 * r); q.lineTo(x - .52 * r, y + .88 * r); q.lineTo(x + .05 * r, y + .44 * r); q.close(); c.drawPath(q, p); [c.drawCircle(x + i * .42 * r, y - .10 * r, .11 * r, skia.Paint(AntiAlias=True, Color=skia.Color(16, 22, 62))) for i in (-1, 0, 1)]
CTA = [(48.01, 'LIKE', 'HVIS DEN RAMTE'), (49.40, 'FØLG', 'FOR MERE'), (50.78, 'SKRIV', 'HVAD DU SYNES')]
def s21(t):
    a, b = 47.6, 52.2; z = drift(t, a, b, 1.05, 1.14); B = plade('morgenbord', .5, .54, z * 1.38, k=.40, loft=1.45) * GULD; sol(B, t); K = KB; P = []
    for i, (t0, o, u) in enumerate(CTA):
        X = (i - 1) * 13.2; k = ud(d_(t, t0 - .10, t0 + .16)); px = K.px(f32([X, 5.0, 0])); s = K.f / px[2]
        if t > t0 - .12:
            g = 1 + .10 * math.exp(-6 * max(0, t - t0)) * math.sin(22 * (t - t0)) + .03 * puls(t); plet(B, px[0] + 40, px[1] + 5.3 * s, 5 * s, .9 * s, .55, 18); r = 5.2 * s * g
            def br(c, x=px[0], y=px[1], r=r, i=i): c.drawCircle(x + 5, y + 7, r, skia.Paint(AntiAlias=True, Color=skia.Color(8, 11, 36))); c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x - r * .4, y - r * .5), r * 2, [skia.Color(44, 58, 138), skia.Color(14, 20, 62)]))); c.drawCircle(x, y, r * .90, skia.Paint(AntiAlias=True, Color=skia.Color(235, 226, 200, 150), Style=skia.Paint.kStroke_Style, StrokeWidth=3)); ikon(c, i, x, y, r * .58, skia.Color(250, 214, 30) if i == 0 else skia.Color(246, 238, 214))
            paa(B, skia_lag(br))
        if k < 1: P.append((X, 30 * ind(d_(t, t0 - .12, t0 + .22)) + .6 * abs(math.sin(math.pi * t / B_)) * (t < t0 - .2), 0, .35 * ind(d_(t, t0 - .12, t0 + .2)) * (1 if i else -1)))
    kopper(B, P, lys=1.35)
    for i, (t0, o, u) in enumerate(CTA):
        t1 = CTA[i + 1][0] - .18 if i < 2 else 99.; px = K.px(f32([(i - 1) * 13.2, 0, 0])); ord_(B, o, 540, 620, 400, t, t0, t1, **MB); raekke(B, [(w, t0 + .16 + .1 * j) for j, w in enumerate(u.split())], 790, 130, t, t1, **MB); ord_(B, o, px[0], 1560, 112, t, t0 + .05, **MB)
    return B
# ---------------------------------------------------------------- 22. Kidd med det gule maerke, og ind i det
LAP = f32([(832, 570), (943, 580), (934, 627), (823, 616)])                                          # maerkets fire hjoerner i Kidds eget billede
@functools.lru_cache(1)
def _foto():
    """udsnittet 720 x 720 omkring Kidd, gjort stoerre (x3)"""
    I = cv2.imread(S_ + '/b/zulu_x3.png'); return duo(LY.lin(I[..., ::-1]), .80, gul=True, loft=1.25)
class KamF(Kam):
    """samme kamera som KF, men et bredere billede, hvor skaermens midte ligger ved BU af bredden"""
    def px(s, P): q = Kam.px(s, P); q[..., 0] += (BU - .5) * s.w; return q
BT, BU = 4516, .81
@functools.lru_cache(1)
def silke_bred(k):
    """silken fra billede 0 i hele maerkets bredde"""
    P = V._fej(1); a = int(k); Q = (P[a] * (1 - (k - a)) + P[a + 1] * (k - a)).astype(f32); K = KamF((0, 0, 100), (0, 0, 0), 30., BT, H); A, I, _ = tegn(Q, K, LF, GUL, krus=.035); v = (P[a + 1] - P[max(0, a - 1)])[..., 0].mean() / 2; n = int(kl(abs(v) * 1920 / 53.6 * .38, 1, 90)); mi = slice(int(BU * BT) - W // 2, int(BU * BT) + W // 2); g_ = float((I[:, mi] @ f32((.2126, .7152, .0722))).mean()) * .92; l_ = I @ f32((.2126, .7152, .0722)); I = I * ((g_ + (l_ - g_) * .45) / np.maximum(l_, 1e-3))[..., None]; I = cv2.blur(I, (n, 1)); hul = (A.min(0) < .5).nonzero()[0]; x0 = int((hul[hul < BT // 2].max() + 60) if (hul < BT // 2).any() else 0); x1 = int((hul[hul > BT // 2].min() - 60) if (hul > BT // 2).any() else BT); x = np.arange(BT); x = np.where(x < x0, 2 * x0 - x, np.where(x >= x1, 2 * x1 - x - 1, x)).clip(0, BT - 1); return I[:, x]
def s22(t):
    a, b = 52.2, TOT; u_ = (TOT - t) * FPS; kfra = 8. if u_ < 1.5 else 7.          # silken er allerede paa vej, naar den fylder skaermen
    F = _foto(); n = F.shape[0]; m = 3.; L = (LAP - f32((430, 0))) * m; uv, vv = (L[1] - L[0] + L[2] - L[3]) / 2, (L[3] - L[0] + L[2] - L[1]) / 2; l = L[0] + BU * uv + .5 * vv; s0 = 900 / n; s1 = H / np.linalg.norm(vv); k = d_(t, 53.95, b - 1 / 30); e = k ** 1.25; s = s0 * (1 + .04 * d_(t, a, 53.95)) * (s1 / s0 / 1.04) ** e; w = (1 - s0 / s) / (1 - s0 / s1); cx, cy = mix(540 + (l[0] - n / 2) * s0, 540, kl(w ** .5)), mix(1270 + (l[1] - n / 2) * s0, 960, kl(w ** .5))
    B = plade('morgenbord', .5, .54, 1.45 * (s / s0) ** .5, k=.40, loft=1.45) * GULD; sol(B, t); r = math.radians(mix(-3.2, -5.1, blod(k))); A = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]) * s; M = np.column_stack([A, np.array([cx, cy]) - A @ l]).astype(f32); g = 40; R = lambda q, c=cv2.INTER_LINEAR: cv2.warpAffine(q, M, (W, H), flags=c)
    Mk = M.copy(); Mk[:, 2] -= Mk[:, :2] @ f32([g, g]); al = cv2.warpAffine(np.ones((n + 2 * g, n + 2 * g), f32), Mk, (W, H)); sk = cv2.warpAffine(bloed(al, 24), f32([[1, 0, 40], [0, 1, 34]]), (W, H)); B *= 1 - .62 * sk[..., None]; B *= 1 - al[..., None]; B += f32((.86, .82, .72)) * al[..., None]; a2 = R(np.ones((n, n), f32))[..., None]; B *= 1 - a2; B += (R(F) if s < 1.5 else R(F, cv2.INTER_CUBIC)).clip(0) * a2
    T = silke_bred(kfra); w_ = blod(d_(k, .62, 1.)); A3 = (A @ np.column_stack([uv / BT, vv / H])) * (1 - w_) + np.eye(2) * w_; M3 = np.column_stack([A3, np.array([cx, cy]) - A3 @ np.array([BU * BT, H / 2])]).astype(f32); ss = float(np.linalg.norm(A3[:, 1])); q = int(min(8, max(1, round(.7 / ss)))); T_ = T
    if q > 1: T_ = cv2.resize(T, (BT // q, H // q), interpolation=cv2.INTER_AREA); M3[:, 0] *= BT / (BT // q); M3[:, 1] *= H / (H // q)
    U = cv2.warpAffine(T_, M3, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); al = cv2.warpAffine(np.ones(T_.shape[:2], f32), M3, (W, H))[..., None] if k < 1 else 1.; B = B * (1 - al) + U * al
    if k < .5: ord_(B, 'BUONGIORNO', 540, 620, 400, t, 52.40, 54.1, **MB)
    return B

from verden import *
import verden as V
from verden import _tf
KB = Kam((0, 44, 170), (0, 17, 0), 25.); LB = Lys()
KR = Kam((0, 0, 100), (0, 0, 0), 30.)
def drift(t, a, b, z0, z1): return mix(z0, z1, blod(d_(t, a, b)) * .5 + .5 * d_(t, a, b))
def plet(B, x, y, rx, ry, k=.7, sl=14):
    q = np.zeros((H // 4, W // 4), f32); cv2.ellipse(q, (int(x / 4), int(y / 4)), (max(1, int(rx / 4)), max(1, int(ry / 4))), 0, 0, 360, 1., -1); B *= 1 - k * cv2.resize(cv2.GaussianBlur(q, (0, 0), sl / 4), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]; return B
def lyspuls(B, t, k=.10): B *= 1 + k * puls(t, 7); return B
# ---------------------------------------------------------------- 1. tankelaesning
TANKER = [('farlig', .645, .485, -5, 2.37, 84), ('sjov', .365, .578, -4, 2.60, 74), ('hjem?', .63, .595, 4, 2.87, 84), ('kys', .315, .655, -6, 3.05, 78), ('mor!', .215, .475, -24, 3.27, 74)]
def s01(t):
    if t < 2.0:
        z = drift(t, 0, 2.0, 1.30, 1.42); B = plade('buste', .56, .56, z); lyspuls(B, t)
        raekke(B, [('JEG', .286), ('VED', .486), ('GODT', .77)], 250, 118, t); raekke(B, [('HVAD', .99), ('DU', 1.21)], 392, 130, t); ord_(B, 'TROEDE', 540, 700, 330, t, 1.43)
    else:
        z = drift(t, 2.0, 3.9, 1.0, 1.10); B = plade('isse', .5, .6, z); lyspuls(B, t)
        for o, u, v, r, t0, st in TANKER: x, y = plpx('isse', u, v, .5, .6, z); ord_(B, o, x, y + .35 * st, st * 1.25 * z, t, t0, farve=(.018, .040, .27), rot=r, vend=False, sk=0, font='playfair-italic', a=1.)
        raekke(B, [('DE', 2.09)], 196, 112, t, x=162); ord_(B, 'TANKER', 540, 480, 310, t, 2.37); raekke(B, [('I', 2.87), ('DIT', 3.05), ('HOVED', 3.27)], 628, 128, t)
    return B
# ---------------------------------------------------------------- 2. ord i munden: silken bliver trukket ud af Sandhedens Mund i Rom
MUND = (.505, .628)
@functools.lru_cache(1)
def _ordb(): return tekstbaand('ORD ORD ORD ORD ORD ORD ORD ORD', 4200, 300, NAVY, 250, mellem=120)
def s02(t):
    a, b = 3.9, 7.5; z = drift(t, a, b, 1.22, 1.32); B = plade('maske', .5, .30, z, loft=1.1); lyspuls(B, t)
    if t < 5.45: raekke(B, [('JEG', 3.97), ('VED', 4.19), ('DU', 4.46)], 240, 118, t, 5.36); raekke(B, [("IK'", 4.73), ('ER', 4.90)], 380, 118, t, 5.36); ord_(B, 'DUM', 540, 700, 350, t, 5.12, 5.36)
    raekke(B, [('BURDE', 5.53), ('AT', 5.74), ("HA'", 5.85)], 225, 118, t); raekke(B, [('MERE', 6.06), ('END', 6.31), ('ORD', 6.58), ('I', 6.79)], 360, 118, t)
    if t > 6.35:
        mx, my = plpx('maske', *MUND, .5, .30, z); k = ud(d_(t, 6.40, 7.05)); L = 4 + 74 * k; s = np.linspace(0, L, 150); ud_ = 1 - np.exp(-s / 15); C = np.stack([np.sin(s * .10 - t * 5) * 1.6 * ud_ * (s / 30) + .6 * s ** 1.02 * .10, -.5 * 620 * (s / 92) ** 2 * .55 + 1.5 * np.sin(s * .13 - 6 * t) * ud_, 20 * ud_ + s * .22], -1); c0 = f32([(mx - 540) / 35.8, -(my - 960) / 35.8, 0]); vr = .55 * np.sin(s * .055 - t * 2.4) * ud_; br = 9.2 * (1 - .45 * np.exp(-s / 5))
        P = baand(C + c0, br, (0, 1, .25), vr, 11, .05, t)[:, ::-1]; Q = np.swapaxes(P, 0, 1); T = _ordb(); ofs = int((1 - k) * 0); m = tegn(Q, KR, Lys((-60, 80, 110), 1.05), tryk=T[::-1, ofs:ofs + int(L * 27)], krus=.03, fin=2); q = m[0].copy(); yy, xx = np.mgrid[0:H, 0:W]; lp = np.clip((yy - (my - 4)) / 6, 0, 1).astype(f32); q *= lp; I2 = m[1] * (.06 + .94 * np.clip((yy - my - 30) / 120, 0, 1) ** 1.3)[..., None].astype(f32); sk = cv2.warpAffine(bloed(q, 22), f32([[1, 0, 46], [0, 1, 30]]), (W, H)); B *= 1 - .6 * sk[..., None]; B *= 1 - q[..., None]; B += I2 * q[..., None]
    ord_(B, 'MUNDEN', 540, 650, 320, t, 6.96)
    return B
# ---------------------------------------------------------------- 3. kop og kugle: to oejne, der glor, og en citron, der aldrig kunne vaere der
@functools.lru_cache(1)
def _profil():
    P = np.float64([(5.9, 0), (6.15, .25), (6.1, .7), (5.75, 1.0), (5.6, 1.5), (5.95, 1.9), (5.95, 2.35), (5.5, 2.75), (5.25, 4), (4.95, 7), (4.65, 10), (4.45, 11.8), (4.2, 12.7), (3.5, 13.3), (2.6, 13.45), (2.3, 13.3), (1.5, 13.05), (0.05, 13.0)]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(0, s[-1], 90); return np.stack([np.interp(q, s, P[:, i]) for i in (0, 1)], 1)
def kop(c, tilt=0., st=1., om=0.):
    p = _profil() * st; a = np.linspace(0, 2 * math.pi, 120); r, y = p[:, 0:1], p[:, 1:2]; X = r * np.cos(a); Z = r * np.sin(a); Y = np.broadcast_to(y, X.shape) + .03 * np.sin(a * 36) * np.exp(-((y - 2.1) / .25) ** 2); h = y.max() * .5; c_, s_ = math.cos(tilt), math.sin(tilt); Y0 = Y - h; X2 = X * c_ - Y0 * s_; Y2 = X * s_ + Y0 * c_ + h
    return np.stack([X2 + c[0], Y2 + c[1], Z + c[2]], -1).astype(f32)
MESS = (.98, .80, .58)
def kopper(B, pos, K=KB, farve=MESS, lys=1.05, skyg=True):
    """pos = [(x, y, z, haeldning)] fra bagest til forrest"""
    for x, y, z, ti in pos:
        px = K.px(f32([x, 0, z])); s = K.f / px[2]
        if skyg: plet(B, px[0] + s * (5 + y * .9), px[1] - s * .2, s * (7.5 - .1 * y), s * 1.7, .78 / (1 + .10 * y), 16 + 5 * y)
        a, I, _ = net(kop((x, y, z), ti), K, farve=farve, lys=lys); B *= 1 - a[..., None]; B += duo(I, .55, gul=False) * a[..., None]
    return B
def s03(t):
    a, b = 7.5, 10.98; z = drift(t, a, b, 1.22, 1.30); B = plade('bord', .5, .73, z); lyspuls(B, t)
    # koppene bytter plads paa slagene, til 'glo'
    X = [-13.2, 0., 13.2]; pos = [0, 1, 2]; sw = [(7.56, 0, 1), (7.95, 1, 2), (8.34, 0, 2)]; xx = X[:]; zz = [0., 0., 0.]
    for ta, i, j in sw:
        k = blod(d_(t, ta, ta + .34)); ia, ib = pos.index(i), pos.index(j)
        if k >= 1: pos[ia], pos[ib] = pos[ib], pos[ia]; continue
        if k > 0: xx[ia] = mix(X[i], X[j], k); xx[ib] = mix(X[j], X[i], k); zz[ia] = 9 * math.sin(math.pi * k); zz[ib] = -9 * math.sin(math.pi * k)
        break
    for q in range(3):
        if zz[q] == 0: xx[q] = X[pos[q]]
    l1, l2 = ud(d_(t, 8.72, 8.98)), ud(d_(t, 10.56, 10.80)); e = .55 * math.sin(math.pi * d_(t, 9.25, 9.60)) * 0; kig = blod(d_(t, 8.98, 9.12)); mid = blod(d_(t, 10.60, 10.74)); op = .0
    for s, f in ((-1, (.10, .17, .44)), (1, (.30, .17, .07))):
        if t > 8.66: px = KB.px(f32([s * 13.2, 4.3, 0])); r = 4.5 * KB.f / px[2]; kn = 1 - .9 * (d_(t, 9.70, 9.76) * (1 - d_(t, 9.80, 9.88))); oeje(B, px[0], px[1], r, (-s * mix(0, .62, kig) * (1 - .10 * mid) + .02 * math.sin(23 * t + s), -.04 - .10 * mid), f)
    if t > 10.50: px = KB.px(f32([0, 0, 2])); g = 1 + .14 * math.exp(-8 * max(0, t - 10.67)) * math.cos(20 * (t - 10.67)); saet(B, frit('citron'), px[0], px[1] + 14, 330 * g, anker=(.5, 1.), skygge=(.5, .18, 16, .8))
    P = []
    for q in range(3):
        side = xx[q]; h, ti = 0., 0.
        if t > 8.6 and abs(side) > 5: h, ti = 13.5 * l1, -.42 * l1 * np.sign(side)
        elif t > 8.6: h, ti = 15 * l2 + 2 * l2 * math.sin(3 * t), .10 * l2
        h += .9 * abs(math.sin(math.pi * t / B_)) * (t < 8.6 and zz[q] == 0) * .5
        if h > 40: continue
        P.append((side, h, zz[q], ti))
    kopper(B, sorted(P, key=lambda p: p[2]))
    if t < 9.42: raekke(B, [('BRUGT', 7.62), ('I', 7.95), ('NAT', 8.13)], 232, 122, t, 9.34); raekke(B, [('PÅ', 8.36), ('AT', 8.64)], 392, 122, t, 9.34); ord_(B, 'GLO', 540, 712, 350, t, 8.80, 9.34)
    raekke(B, [('DET', 9.48), ('BARE', 9.75), ('SVÆRT', 10.14)], 250, 130, t); raekke(B, [('AT', 10.50), ('TRO', 10.67)], 590, 300, t, ind='slam')
    return B
@functools.lru_cache(1)
def _jakke():
    """arbejdsjakken med det gule maerke, som Kidd selv havde paa til Zulu Awards 2021"""
    Q = frit('jakke', 3.4).copy(); h, w = Q.shape[:2]
    def f(c):
        c.rotate(1.5, w * .66, h * .40); c.drawRect(skia.Rect.MakeXYWH(w * .565, h * .405, w * .165, h * .062), skia.Paint(AntiAlias=True, Color=skia.Color(247, 208, 22))); q = skia.Font(_tf('playfair-italic'), h * .036); q.setScaleX(.95); q.setEmbolden(True); c.drawString('Buongiorno', w * .565, h * .405 + h * .096, q, skia.Paint(AntiAlias=True, Color=skia.Color(240, 236, 224)))
    U = skia_lag(f, w, h); U[..., :3] *= .9; Y = np.clip(Q[..., :3].mean(-1) / .05, .55, 1.15)[..., None]; a = U[..., 3:]; Q[..., :3] = Q[..., :3] * (1 - a) + U[..., :3] * Y * a; return Q
# ---------------------------------------------------------------- 4. jakken og coveret: en Houdini
@functools.lru_cache(2)
def _cov(n):
    I = cv2.imread(S_ + '/link/cover_uden_kant.jpg') if n == 'fuld' else cv2.imread(V._find('cover_tom')); I = cv2.resize(I, (1080, 1080), interpolation=cv2.INTER_CUBIC); return LY.lin(I[..., ::-1])
def s04(t):
    if t < 11.93:
        B = plade('bord', .5, .30, 1.5, sl=14) * .8; yy, xx = V.silke._g(W, H)[::-1]; B += np.exp(-(((xx - 540) / 420) ** 2 + ((yy - 1150) / 560) ** 2) ** 1.4)[..., None] * f32((.30, .28, .25)); lyspuls(B, t); k = d_(t, 11.60, 11.86); sv = .10 * math.exp(-3 * max(0, t - 11.62)) * math.sin(13 * (t - 11.62)) if t > 11.62 else .02 * math.sin(5 * t)
        x, y = 540, 760; r = math.degrees(sv)
        saet(B, frit('boejle', 2.2), x, y, 640, r, anker=(.5, .02), skygge=None)
        if k < 1: e = ind(k); rj = r + 50 * e; saet(B, _jakke(), x + 1500 * e, y - 260 * e, 860 * (1 + .15 * e), rj, anker=(.5, .02), slor=0 if k <= 0 else 14 * e)
        raekke(B, [('SNUP', 11.08), ('DIN', 11.38)], 250, 130, t); ord_(B, "JAK'", 540, 590, 350, t, 11.62)
    else:
        B = plade('bord', .5, .78, 1.35); lyspuls(B, t); z = drift(t, 11.9, 12.95, 1., 1.05); C = _cov('tom' if t >= 12.31 else 'fuld'); s = 980 / 1080 * z; M = cv2.getRotationMatrix2D((540, 540), 2.2, s); M[:, 2] += (0, 1260 - 540); al = cv2.warpAffine(np.ones((1080, 1080), f32), M.astype(f32), (W, H)); q = cv2.warpAffine(C, M.astype(f32), (W, H)); sk = cv2.warpAffine(bloed(al, 26), f32([[1, 0, 34], [0, 1, 40]]), (W, H)); B *= 1 - .8 * sk[..., None]; yy, xx = V.silke._g(W, H)[::-1]; gl = 1.05 - .35 * np.hypot((xx - 300) / 1100, (yy - 900) / 1300); B = B * (1 - al[..., None]) + q * (1.25 + .5 * (math.exp(-9 * (t - 12.31)) if t >= 12.31 else 0)) * gl[..., None] * al[..., None]
        raekke(B, [('LAV', 11.84), ('EN', 12.10)], 250, 130, t); ord_(B, 'HOUDINI', 540, 610, 330, t, 12.30)
    return B
# ---------------------------------------------------------------- 5. ringene: O'et i OS og O'et i TO
def s05(t):
    B = plade('bord', .5, .35, 1.3, sl=5) * .9; lyspuls(B, t); raekke(B, [('DET', 12.92), ('KUNNE', 13.16), ('BLIVE', 13.41)], 250, 130, t)
    k1, k2 = d_(t, 13.62, 13.97), d_(t, 13.96, 14.31); R, r = 5.35, .66; L = []
    f1, f2 = fj(t - 13.97, 1.8, 5), fj(t - 14.31, 2., 5); y1 = mix(34, 4.3, ind(k1)) + (.5 * (f1 - 1) if t > 13.97 else 0); y2 = mix(-46, -4.1, 1 - (1 - k2) ** 2) - (.5 * (f2 - 1) if t > 14.31 else 0); w1 = 6 * (1 - k1) + .30 * math.sin(3.2 * (t - 13.97)) + .34; w2 = -5 * (1 - k2) - .30 * math.sin(3.0 * (t - 14.31)) - .42
    for y, w, q in ((y1, w1, k1), (y2, w2, k2)):
        if q > 0: L.append(net(torus((0, y, 0), R, r, (math.sin(w), .05, math.cos(w))), KR, lys=1.15))
    if L:
        Z = np.stack([l[2] for l in L]); i = Z.argmax(0); A = np.max([l[0] for l in L], 0); I = np.take_along_axis(np.stack([l[1] for l in L]), i[None, ..., None], 0)[0]; B *= 1 - .5 * cv2.warpAffine(bloed(A, 30), f32([[1, 0, 50], [0, 1, 60]]), (W, H))[..., None]; B *= 1 - A[..., None]; B += duo(I, .6, gul=False) * A[..., None]
    c1, c2 = 960 - y1 * 35.8, 960 - y2 * 35.8; h = 2 * (R + r) * 35.8
    ord_(B, 'S', 912, c1 + h / 2, h / KAP, t, 13.97, vend=False); ord_(B, 'T', 172, c2 + h / 2, h / KAP, t, 14.31, vend=False)
    return B
# ---------------------------------------------------------------- 6. haandjernene
def s06(t):
    B = plade('bord', .5, .78, 1.5); lyspuls(B, t); Q = frit('haandjern', 1.25, fil=LYRIK + '/template/lys/magnet/foto/haandjern.webp'); k = d_(t, 15.28, 15.50); y = mix(-500, 1290, k * k) - 60 * abs(math.sin(9 * (t - 15.5))) * math.exp(-7 * (t - 15.5)) * (t > 15.5); saet(B, Q, 540, y, 960, mix(-60, -4, ud(k)) + 3 * math.exp(-5 * max(0, t - 15.5)) * math.sin(20 * (t - 15.5)), anker=(.5, .5), skygge=None if k < 1 else (.0, .0, 1, 0)); 
    raekke(B, [('EN', 15.31)], 250, 130, t); ord_(B, 'HOUDINI', 540, 610, 330, t, 15.50); return B
# ---------------------------------------------------------------- 7. diamanten med tilbudsmaerkat
@functools.lru_cache(1)
def _pris():
    import maerker
    def f(c):
        g = skia.Color(247, 212, 20); p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(20, 20, 560, 560), 34, 34); c.drawPath(p, skia.Paint(AntiAlias=True, Color=g)); b = skia.Font(_tf('anton'), 330); s = '5,-'; c.drawString(s, 300 - b.measureText(s) / 2, 470, b, skia.Paint(AntiAlias=True, Color=skia.Color(14, 18, 42))); c.save(); w = 380; c.translate(300 - w / 2, 56); c.scale(w / 1000, w / 1000); maerker._flad(c, 'netto-ord', '#0E1128'); c.restore(); q = skia.Font(_tf('inter-600'), 40); s = 'SPAR 99.995,-'; c.drawString(s, 300 - q.measureText(s) / 2, 545, q, skia.Paint(AntiAlias=True, Color=skia.Color(14, 18, 42)))
    return skia_lag(f, 600, 600)
def s07(t):
    z = drift(t, 16.5, 18.45, 1.42, 1.58); B = plade('diamant', .5, .60, z, loft=1.3); lyspuls(B, t, .18)
    g = np.random.default_rng(int(t * 15)); 
    raekke(B, [("LA'", 16.63), ('DEM', 16.83), ('TRO', 17.05), ('DU', 17.35)], 250, 128, t); ord_(B, 'BILLIG', 540, 610, 350, t, 17.57)
    k = d_(t, 17.44, 17.57)
    if k > 0: s = mix(2.2, 1., ud(k)) * (1 + .05 * math.exp(-6 * max(0, t - 17.57)) * math.sin(24 * (t - 17.57))); saet(B, _pris(), 742, 1420, 430 * s, mix(30, 9, ud(k)), anker=(.5, .5), a=kl(k * 3), lys=1.0)
    return B
# ---------------------------------------------------------------- 8. citronen bliver savet over, og vaegten siger rimeligt
def s08(t):
    if t < 20.38:
        B = plade('bord', .5, .76, drift(t, 18.45, 20.38, 1.35, 1.45)); lyspuls(B, t); sn = 19.18; y = 1330
        if t < sn: saet(B, frit('citron'), 540, y + 200 + 8 * math.sin(40 * t) * d_(t, 18.9, 19.15), 720, 4 * math.sin(30 * t) * d_(t, 18.9, 19.15), skygge=(.55, .16, 26, .8))
        else:
            k = ud(d_(t, sn, sn + .25)); pr = .5 - .5 * math.cos(2 * math.pi * d_(t, 19.55, 20.30)); Q = frit('halve'); w = Q.shape[1]
            for s, q in ((-1, Q[:, :w // 2]), (1, Q[:, w // 2:])): saet(B, np.ascontiguousarray(q), 540 + s * mix(150, 235, k), y + 205, 430 * (1 + .10 * pr), s * 7 * k, sy=1 - .24 * pr, skygge=(.5, .15, 24, .8))
            g = np.random.default_rng(6); u = t - sn
            def dr(c):
                for _ in range(46):
                    vx, vy, r, t0 = g.normal(0, 430), -g.uniform(250, 1250), g.uniform(4, 15), g.choice([0, .40]); v = u - t0
                    if 0 < v < .62: c.drawOval(skia.Rect.MakeXYWH(540 + vx * .3 + vx * v, 1330 + vy * v + 1500 * v * v, r, r * 1.35), skia.Paint(AntiAlias=True, Color=skia.Color(250, 222, 60, 235)))
            paa(B, skia_lag(dr))
            if t < sn + .10: q = 1 - d_(t, sn, sn + .10); paa(B, skia_lag(lambda c: c.drawRect(skia.Rect.MakeXYWH(537, 880, 6, 800), skia.Paint(Color=skia.Color(255, 250, 235, int(255 * q))))))
        raekke(B, [('DET', 18.5), ('DU', 18.74), ('VIL', 18.95)], 250, 130, t); ord_(B, 'UDNYT', 540, 620, 350, t, 19.18)
        return B
    B = plade('bord', .5, .62, 1.3, sl=3) * .95; lyspuls(B, t); a = .30 * math.exp(-1.9 * max(0, t - 20.3)) * math.cos(7.2 * (t - 20.3)) * (1 - blod(d_(t, 20.9, 21.28))) ; vaegt(B, 540, 1560, a, t)
    raekke(B, [('HAR', 19.65), ('JEG', 19.9), ('ALTID', 20.1)], 240, 122, t); raekke(B, [("KU'", 20.54), ('MÆRK', 20.82), ('VAR', 21.04)], 382, 122, t); ord_(B, 'RIMELIGT', 540, 660, 330, t, 21.28); return B
def vaegt(B, x, y, a, t):
    """staaende vaegt: soejle, bjaelke, der vipper, og to skaale med hver sin halve citron"""
    S, D = frit('stander', 1.1), frit('skaal', 1.1); hs = 830; bs = hs * S.shape[1] / S.shape[0]; saet(B, S, x, y, bs, skygge=(.35, .10, 24, .7)); tx, ty = x, y - hs * .93; L = 330; ca, sa = math.cos(a), math.sin(a)
    def bj(c):
        c.translate(tx, ty); c.rotate(math.degrees(a)); p = skia.Path(); p.moveTo(-L - 14, 2); p.quadTo(-L * .5, -30, 0, -26); p.quadTo(L * .5, -30, L + 14, 2); p.quadTo(L * .5, 6, 0, 22); p.quadTo(-L * .5, 6, -L - 14, 2); p.close(); c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(0, -30), skia.Point(0, 22)], [skia.Color(255, 236, 170), skia.Color(176, 136, 44), skia.Color(52, 40, 30)], [0, .4, 1]))); c.drawCircle(0, -2, 19, skia.Paint(AntiAlias=True, Color=skia.Color(240, 208, 110))); c.drawCircle(-3, -5, 9, skia.Paint(AntiAlias=True, Color=skia.Color(110, 80, 24)))
    Q = frit('halve'); w = Q.shape[1]
    for s in (-1, 1):
        px, py = tx + s * L * ca, ty + s * L * sa; b = 400; h = b * D.shape[0] / D.shape[1]; r = -6 * math.degrees(a) * .05; saet(B, D, px, py, b, r, anker=(.5, .015)); q = np.ascontiguousarray(Q[:, :w // 2] if s < 0 else Q[:, w // 2:]); saet(B, q, px, py + h * SKAAL_BUND, 190, s * 8, anker=(.5, 1.))
    paa(B, skia_lag(bj)); return B
SKAAL_BUND = .86

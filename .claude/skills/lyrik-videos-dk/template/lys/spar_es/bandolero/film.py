"""BANDOLERO: ét spillekort fra først til sidst. Ingen klip: stregen i midten drejer, flytter sig, bliver til horisont, mållinje og lunte."""
from dele import *
from dele import _varp, _kortbund, _tegn
from es import _ram, _flade
import tekst
# stregen: (tid, varighed, x, vinkel, y). Imellem står den stille
LIN = [(0., 0., 540, 0, 960), (.04, .26, 540, 180, 960), (.52, .26, 540, 360, 960), (1.27, .22, -90, 360, 960), (2.20, .14, 540, 360, 960),
 (11.40, .13, 540, 418, 1120), (12.30, .30, 210, 392, 960), (14.30, .24, 540, 360, 960), (15.06, .74, 1180, 360, 960), (16.12, .15, 540, 360, 960),
 (25.26, .22, 1180, 360, 960), (25.72, .16, 540, 360, 960), (27.72, .22, -90, 360, 960), (29.40, .13, 540, 360, 960), (30.14, .26, 540, 242, 1240), (31.42, .26, 540, 62, 1240), (32.42, .26, 540, 0, 960),
 (34.98, .34, 540, 90, 850), (37.04, .26, 540, 180, 960), (40.70, .18, 540, 180, 960), (43.02, .26, 540, 270, 1500), (45.42, .24, 540, 360, 960), (48.02, .18, 540, 540, 960), (51.88, .30, 540, 720, 960)]
def linje(t):
    a = LIN[0]
    for q in LIN[1:]:
        if t < q[0]: break
        k = blod((t - q[0]) / q[1]); a = tuple(mix(u, v, k) for u, v in zip(a, q))
    return a[2], a[3], a[4]
def plan(t): x, v, y = linje(t); return Mask().plan(x, v, y)
def vinkelslor(t):
    """hvor meget stregen drejer i dette billede"""
    return abs(linje(t + 1 / 60)[1] - linje(t - 1 / 60)[1])
def ark(t):
    """det sorte ark som maske, blødt når det drejer hurtigt"""
    d = vinkelslor(t)
    if d < 3: return plan(t).tal()
    n = min(18, 5 + int(d / 2)); return sum(plan(t + (i / (n - 1) - .5) / 40).tal() for i in range(n)) / n
KORT = [(0., 'A', 'spar'), (3.70, 'K', 'spar'), (6.95, 'A', 'spar'), (25.82, 'Q', 'hjerte'), (27.92, 'J', 'spar'), (32.50, 'A', 'ruder'), (37.20, 'A', 'spar'), (41.44, '10', 'kloever'), (51.95, 'A', 'spar')]
def hjoerne(L, m, t):
    i = max(j for j, q in enumerate(KORT) if t >= q[0]); q = KORT[i]; k = kl((t - q[0]) / .12) if i else 1.
    if i + 1 < len(KORT) and t > KORT[i + 1][0] - .10: k = kl((KORT[i + 1][0] - t) / .10)
    return hjoerner(L, m, t, q[1], q[2], k=.5 + .5 * k)
def skub_ind(t, t0, t1, d=.22, ud_=.18):
    """0 = ude, 1 = inde: ind ved t0, ud ved t1"""
    return ud(kl((t - t0) / d)) * (1 - kl((t - t1) / ud_) ** 2)
def fald(t, t0, hojde=900., d=.16): k = kl((t0 - t) / d); return -hojde * k * k
# ------------------------------------------------------------ scenerne. Hver giver billedet uden hjørner og tekst
HY = 880
def s0(t, m):                                                                             # coveret vender på hvert dalé, og Don Omar kommer ud af det sorte ark
    x, v, y = linje(t); f = 1 - blod((t - 1.22) / .16)
    M_ = plan(t)
    if f > .02: M_.x(HOVED, 540, 1130, 640 * (f if t > 1 else 1 + .05 * slag(t, (.10, .58), 9.)), rot=v)
    m2 = M_.tal(); 
    if vinkelslor(t) >= 3: m2 = sum(plan(t + e).x(HOVED, 540, 1130, 640, rot=linje(t + e)[1]).tal() for e in np.linspace(-.0125, .0125, 16)) / 16
    L = verden(m2, t)
    if t > 1.24:
        k = ud(kl((t - 1.26) / .30)); g = kl((t - 2.07) / .20); xx = mix(1250, 560, k) - 1500 * g * g; L = tryk(L, DON, m, paasaet(DON, xx, 830 + 6 * math.sin(3 * t), .80 * (1 + .03 * (t - 1.3)), 0, ax=.44, ay=.05), t, ls=1.15, lh=1.2, klip=None)
    return L
def taleringe(M_, t, t0, x, y):
    for i in range(3):
        k = kl((t - t0 - i * .07) / .10)
        if k > 0: p = skia.Path(); r = 60 + i * 46; p.addArc(skia.Rect.MakeLTRB(-r, -r, r, r), 150, 60); q = skia.Path(); skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=16 * k, StrokeCap=skia.Paint.kRound_Cap).getFillPath(p, q); M_.c.drawPath(lagt(q, x, y, 1.), XOR())
def s1(t, m):                                                                             # Ace: sparen springer op bag ham. Kronen lander på kongekroner
    k = fjeder(t, 2.27, .34); g = kl((t - 4.42) / .2); M_ = plan(t); M_.x(SPAR, 540, 1240 - 20 * hop(t), max(1., 1010 * k * (1 + .02 * hop(t)) * (1 - g * .0)), rot=mix(-40, 0, ud(kl((t - 2.27) / .22))))
    if 2.70 < t < 3.05: taleringe(M_, t, 2.71, 400, 1086)
    L = verden(M_.tal(), t); y = HY + mix(900, 0, ud(kl((t - 2.30) / .26))); b = 10 * slag(t, (3.72,), 10.); L = ham(L, m, t, y=y + b, s=1.08)
    if t > 3.48: L = krone(L, m, t, y=HY + 136 + b + fald(t, 3.72, 1300, .20), rot=6 + 24 * kl((3.72 - t) / .2), s=.585)
    return L
KOL = [(80, .0), (390, .06), (700, .03), (1010, .09)]
def bunker(L, t, t0, raek, dt=.15, b=430, ud_t=None, y0=1990.):
    Q = np.maximum(ark_lys(t), .62); r = np.random.default_rng(6); h_ = b * 118 / 620
    J = r.uniform(-16, 16, (30, 4)); sp = r.integers(0, 2, (30, 4)); ned = 0 if ud_t is None else 1500 * kl((t - ud_t) / .26) ** 2
    for i in range(raek):
        for j, (x, f) in enumerate(KOL):
            tt = t0 + i * dt + f
            if t < tt - .15: continue
            I, a = bundt(b, int(sp[i, j])); y = y0 - (i + 1) * h_ + fald(t, tt, 760, .15) + ned * (1 + .12 * j); L = moerk(L, x + J[i, j], y + a.shape[0] * .5, b * .46, 26, .55) if t >= tt else L; L = lille(L, I, a, x + J[i, j], y, Q)
    return L
def s2(t, m):                                                                             # stabler: bundterne bygger en mur op foran ham, til kun kronen og øjnene er tilbage
    M_ = plan(t); g = kl((t - 4.36) / .22); 
    if g < 1: M_.x(SPAR, 540, 1240 + 900 * g * g, 1010)
    L = verden(M_.tal(), t); op = 1400 * kl((t - 6.76) / .24) ** 2; L = ham(L, m, t, y=HY + op); L = krone(L, m, t, y=HY + 136 + op, s=.585); return bunker(L, t, 4.55, 10, .165, ud_t=6.72)
def ringe(t):
    """papirtunnelen: (radius, farveskift) for hver ring. En ny på hvert dudu, og så kører vi ind i den"""
    fart = 0 if t < 8.80 else ((t - 8.80) * 2.6) ** 2 * 1.2; R = []
    for i, t0 in enumerate((7.00, 7.14, 7.28, 7.42, 7.55, 7.72, 7.90, 8.07, 8.25, 8.40)): 
        k = fjeder(t, t0 - .02, .26)
        if k > 0: R.append((130. + 104 * (9 - i)) * .95 * k * math.exp(fart * .9))
    return R
def s3(t, m):                                                                             # dudu: ring på ring af papir, en tunnel ind i zonen
    R = ringe(t); M_ = plan(t); g = kl((t - 9.16) / .16); f = 1 - g; cx, cy = 540, 1210; rr = _rr(cx, cy)
    for r in R:
        if r * f > 4 and r < 2600: M_.S.getCanvas().drawCircle(cx, cy, r * f, XOR())
    L = verden(M_.tal(), t, h=1.5); sk = np.ones((H // 4, W // 4), f32)
    for r in R:
        r *= f; d = r - rr[::4, ::4]; sk *= np.where(d > 0, 1 - .30 * np.exp(-d / (14 + r * .06)), 1)
    L = L * cv2.resize(sk, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    if R:                                                                                 # ham inderst i tunnelen
        ri = min(R) if len(R) > 1 else R[0]; 
        ri = sorted(R)[0]; s = ri / 560 if t > 8.2 else 0; s = max(s, 0); k = blod((t - 8.40) / .16) * f
        if k > .02 and ri > 20: kl_ = np.clip(ri * f - rr + .5, 0, 1); L = ham(L, m, t, x=cx + 10 * s, y=cy - ri * .62, s=1.0 * ri / 420, klip=kl_, skygge=0, a=k)
    return L
@functools.lru_cache(4)
def _rr(cx, cy): X, Y = gitter(); return np.hypot(X - cx, Y - cy)
class Vred(Foto):
    """et foto, hvor kroppen svinger, som når noget kravler"""
    def __init__(s, F, t, amp=9., n=1.4, hz=2.2): Y, X = np.mgrid[:F.h, :F.w].astype(f32); v = Y / F.h; dx = amp * np.sin(6.283 * (n * v - hz * t)) * (.25 + v); s.g = cv2.remap(F.g, X + dx, Y, cv2.INTER_LINEAR); s.a = cv2.remap(F.a, X + dx, Y, cv2.INTER_LINEAR); s.h, s.w = F.h, F.w
def modsat(L, F, m, M, t, skygge=.5, h=1.2, klip=None):
    """et mørkt motiv som sort på hvidt og hvidt på sort"""
    Q = ark_lys(t); A = _ram(F.a, M); A = A * klip if klip is not None else A; g = _ram(F.g, M); L = L * (1 - skygge * (1 - kast(A, h, .9)))[..., None]; sv = SO * .8 + g * .75; hv = HV * np.clip(1.0 - g * 1.5, .10, 1); v = (sv * (1 - m) + hv * m)[..., None] * f32((1., .988, .965)); return L * (1 - A[..., None]) + v * Q[..., None] * A[..., None]
def s4(t, m):                                                                             # akrapa: hans egen skorpion kravler hen over stregen, og sablen skærer kortet over
    L = verden(m, t); k = blod((t - 9.26) / .5); g = kl((t - 12.16) / .2); y = mix(2350, 1250, k) - 14 * math.sin(t * 5) + 1300 * g * g; hug = slag(t, (11.46,), 6.)
    L = modsat(L, Vred(SKO, t, 8 if t < 11.4 else 2, hz=2.0), m, paasaet(SKO, 540 + 10 * math.sin(t * 2.3), y, .74, 5 * math.sin(t * 1.7) + mix(-8, 0, k)), t)
    if t > 10.44:                                                                         # den lange ting: bladet bliver ved med at komme
        q = ud(kl((t - 10.46) / .96)) if t < 11.42 else 1.; r = mix(-3, -32, blod((t - 11.38) / .13)); x = mix(-1500, 560, q) + 1900 * g * g; cy = mix(1100, 1120, blod((t - 11.38) / .13)); L = tryk(L, SABEL, m, paasaet(SABEL, x, cy - 1150 * g * g * .62, 1.42, r, ax=.52, ay=.5), t, lh=1.1, ls=1.15, skygge=.75, h=2.2)
        if hug > .05: X, Y = gitter(); u = (X - 540) * math.cos(math.radians(32)) - (Y - 1120) * math.sin(math.radians(32)); w = (X - 540) * math.sin(math.radians(32)) + (Y - 1120) * math.cos(math.radians(32)); p = -900 + 2100 * kl((t - 11.44) / .30); L = L + (np.exp(-((u - p) / 170) ** 2 - (w / 7) ** 2) * 5 * hug + np.exp(-((u - p) / 90) ** 2 - (w / 40) ** 2) * .7 * hug)[..., None]
    return L
def _oejne():
    """sjakalens øjne i fotoets punkter"""
    return [(.379, .398), (.622, .400)]
def s5(t, m):                                                                             # sjakalen står i det sorte ark, og øjnene bliver røde på radikabel
    L = verden(m, t); k = blod((t - 12.42) / .5); b = ud(kl((t - 13.50) / .14)); g = kl((t - 14.18) / .24); s = mix(1.24, 1.32, k) + .16 * b + .02 * (t - 13.5) * b; x, y = 556, 1300 + 1300 * g * g + 20 * (1 - k); M = paasaet(SJAKAL, x, y, s, 1.2 * math.sin(t * 2), ax=.5, ay=.48); X, Y = gitter()
    a = blod((k * 1.25 - np.clip(np.hypot((X - 556) / 660, (Y - 1230) / 720), 0, 1.6) * .8) / .25) if k < 1 else 1.; L = tryk(L, SJAKAL, m, M, t, lh=1.1, ls=1.05, klip=a if k < 1 else None, skygge=.0)
    if b > 0:
        for ex, ey in _oejne():
            p = M[:, :2] @ f32((ex * SJAKAL.w, ey * SJAKAL.h)) + M[:, 2]; d = np.hypot(X - p[0], (Y - p[1]) * 1.15); q = np.exp(-(d / (21 * s)) ** 4) * _ram(SJAKAL.a, M); v = b * (.85 + .35 * hop(t)); L = L * (1 - .72 * q * b)[..., None] + (q * .50 * v * (.35 + .65 * np.clip(_ram(SJAKAL.g, M) * 3, 0, 1)) + np.exp(-(d / (70 * s)) ** 2) * .10 * v)[..., None] * f32((1.5, .05, .035))
    return L
def s6(t, m):                                                                             # staten: Christiansborg rykker ind på det hvide ark og skubber ham ud. Men vi tales
    L = verden(m, t); x, _, _ = linje(t); F = foto('borg'); ind_ = ud(kl((t - 14.62) / .26)); vk = 1 - (1 - m); hv = 1 - m
    retur = kl((t - 16.12) / .15); bx = x - 545 - 60 * (1 - ind_) - (900 * retur ** 2) + (0 if t < 15.06 else 0); by = 1930 + mix(700, 0, ind_)
    L = tryk(L, F, m, paasaet(F, mix(-700, bx, ind_) + 40, by, 1.05, 0, ax=.5, ay=1.), t, lh=1.02, klip=hv)
    ude = x - 540 if t < 16.12 else (x - 540) * 1.; b = ud(kl((t - 16.24) / .14)); g = kl((t - 16.64) / .22); ry = 3 * math.sin(t * 60) * (1 if 15.1 < t < 15.8 else 0); return ham(L, m, t, x=540 + ude * 1.22 + ry, y=850 - 10 * b + 1300 * g * g + mix(900, 0, ud(kl((t - 14.40) / .26))), s=1.08 + .16 * b, rot=5 * kl(ude / 500))
def taarn(L, t, Q):
    ned = kl((t - 18.90) / .26) ** 2 * 1500; I, a = bundt(600); h_ = 600 * 118 / 620; r = np.random.default_rng(3); J = r.uniform(-11, 11, 12); T0 = [18.0 + i * .0825 for i in range(9)]
    for i, tt in enumerate(T0):
        if t < tt - .10: continue
        y = 1870 - i * h_ + fald(t, tt, 330, .10) + ned; L = moerk(L, 540 + J[i], y + 90, 300, 30, .5); L = lille(L, I, a, 540 + J[i], y, Q)
    return L
SED = None
def s7(t, m):                                                                             # millioner flyver ind fra alle sider og bliver til én stabel
    L = verden(m, t); global SED
    if SED is None: r = np.random.default_rng(12); SED = [(r.uniform(0, 6.28), r.uniform(.2, 1), r.uniform(0, 1), r.uniform(-60, 60), r.uniform(-50, 50), r.uniform(0, 360), r.choice([-1, 1]) * r.uniform(60, 170), r.uniform(0, 6.28)) for _ in range(26)]; SED.sort(key=lambda q: q[2])
    Q = np.maximum(ark_lys(t), .7)
    def f(c):
        for i, (v, r, z, rx, ry, rz, om, fa) in enumerate(SED):
            t0 = 16.78 + (i * 7 % 26) * .022; k = ud(kl((t - t0) / .55)); lande = 17.95 + (i * 11 % 26) / 26 * .62; g = blod((t - lande) / .20)
            if k <= 0 or g >= 1: continue
            u = v + (t - 16.8) * .8; R = mix(1500, 250 + 330 * r, k); x, y = 540 + R * math.cos(u) * .92, 1250 + R * math.sin(u) * .85; b = mix(230, 400, z); yy = _staby(t); x, y = mix(x, 540, g), mix(y, yy, g); q = dict(rx=mix(rx + 25 * math.sin(3 * t + fa), 62, g), ry=mix(ry + 30 * math.sin(2.4 * t + fa), 0, g), rz=mix(rz + om * t, round((rz + om * t) / 180) * 180, g), boej=.06 * (1 - g), fase=fa + 5 * t); seddel.en(c, x, y, b, **q)
    L = taarn(L, t, Q)
    return skialag(L, f, Q)
def _staby(t): return 1810 - 600 * 118 / 620 * max(0, min(8, (t - 18.0) / .0825))
def s8(t, m):                                                                             # én plade: guld på den hvide side, platin på den sorte
    L = verden(m, t); g = kl((t - 20.97) / .27); d = 900; k = fjeder(t, 19.06, .30) if t > 19.0 else 0; x = 540 + 1300 * g * g; rot = (t - 19) * 60 + 200 * g; y = 1240; s = mix(1.6, 1., ud(kl((t - 18.96) / .14))); fl = slag(t, (20.49,), 5.) if t < 21.1 else 0
    if t < 19.2: L = taarn(L, t, np.maximum(ark_lys(t), .7))
    n = int(d * s); I, a = skive(n, guld, rot); p = kl((t - 19.50) / .14)
    if p > 0:
        J, _ = skive(n, platin, rot); c = math.cos(math.pi * p) if p < 1 else -1.; X = np.arange(n) - n / 2 + (x - 540); I = np.where((X > 0)[None, :, None], J if c < 0 else I, I)
        if p < 1: I = I * np.where((X > 0)[None, :, None], .35 + .9 * abs(c), 1.)
    L = ind(L, I, a * kl((t - 18.95) / .06), x, y, t=t, skygge=.7, h=2.6)
    if fl > .02: X, Y = gitter(); L = L * (1 + 2.6 * fl) + (np.exp(-((X - 840) ** 2 + (Y - 940) ** 2) / 120 ** 2) * 2.2 * fl)[..., None]
    return L
def s9(t, m):                                                                             # flasken: først et hul i papiret, så er den der i guld med sparen på
    k = ud(kl((t - 21.30) / .30)); g = kl((t - 23.23) / .23); y = mix(2400, 1292, k) + 1300 * g * g; r = 1.5 * math.sin(t * 2.2); F = FLASKE; gu = blod((t - 22.80) / .14); M = paasaet(F, 540, y, .92 * (1 + .03 * slag(t, (22.84,), 7.)), r, ax=.5, ay=.5); A = _ram(F.a, M); fr = np.clip((gu * 1300 - (gitter()[1] - y + 560)) / 60, 0, 1) if 0 < gu < 1 else gu; L = verden(m + (A - 2 * m * A) * (1 - fr) if t > 21.2 and gu < 1 else m, t)
    if gu > 0:
        X, Y = gitter(); v = Y - (y - 540) - (1 - gu) * 1200; kp = fr if gu < 1 else None; L = tryk(L, F, m, M, t, farve=guld, skygge=.75, h=3., klip=kp); cs, sn = math.cos(math.radians(r)), math.sin(math.radians(r)); c_ = _flade(); cc = c_.getCanvas(); cc.save(); cc.translate(540, y); cc.rotate(r); cc.translate(-540, -y); cc.drawPath(lagt(SPAR, 540, y + 180, 218), FYLD()); q, b = ordsti('ARMAND DE BRIGNAC', 'playfair-italic'); cc.drawPath(lagt(q, 540, y + 336, 21), FYLD()); cc.restore(); a = tal(c_) * gu; e = a - skub(a, 2, 2.4); a = a * (kp if kp is not None else 1); rund = np.clip(1 - np.abs((X - 540) / 250) ** 2, 0, 1); L = L * (1 - a[..., None]) + ((.05 + .28 * rund * (.5 + .5 * np.sin((X - 540) / 60 + 1.1)) + np.clip(e, 0, 1) * .7)[..., None] * f32((.95, .97, 1.)) * a[..., None])
        p = 640 + 1500 * kl((t - 22.86) / .5); st = np.exp(-((X * .5 + Y - p - 420) / 46) ** 2) * _ram(F.a, M) * 1.1; L = L + st[..., None] * f32((1., .9, .7)) * .9
    return L
def bander(L, m, t, k):
    """to boligblokke: dag på den hvide side, nat på den sorte"""
    F = foto('blokke'); M = paasaet(F, 540, 1935 + 1000 * (1 - k), 1.15, 0, ax=894 / 1800, ay=1.); Q = ark_lys(t); g = _ram(F.g, M); a = blod((.80 - _ram(F.g, M, 1.)) / .10); a = np.maximum(a, 0) if k > 0 else a; return tryk(L, F, m, M, t, lh=1.25, ls=.42)
def s10(t, m):                                                                            # ghetto: blokkene. Stregen fejer hen over, og så er alt modetøj
    L = verden(m, t); k = fjeder(t, 23.92, .30) if t < 25.24 else 1 - kl((t - 25.24) / .2) ** 2
    if k > .01:
        F = foto('blokke'); M = paasaet(F, 540, 1935 + 900 * (1 - k), 1.15, 0, ax=894 / 1800, ay=1.); g = _ram(F.g, M, 1.); a = blod((.80 - g) / .12) * (_ram(np.ones_like(F.g), M) > .5); Q = ark_lys(t); v = (HV * np.clip(g * 1.25 + .02, 0, 1) * (1 - m) + (SO * .7 + g * .34 + blod((g - .42) / .2) * a * .35) * m)[..., None] * f32((1., .985, .96)); L = L * (1 - a[..., None]) + v * Q[..., None] * a[..., None]
    f = kl((t - 25.24) / .1) * (1 - kl((t - 25.64) / .14))
    if f > 0: V = skub(modevaeg(), -(t - 25.2) * 40, -(t - 25.2) * 26) * f * (1 - m); L = L * (1 - .93 * V[..., None])
    g = kl((t - 25.56) / .24); return ham(L, m, t, y=850 + mix(1000, 0, ud(kl((t - 23.44) / .28))) + 1300 * g * g, s=1.08 + .10 * ud(kl((t - 25.34) / .14)))
@functools.lru_cache(1)
def arabisk():
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 150); I = Image.new('L', (900, 260)); d = ImageDraw.Draw(I); d.text((450, 120), 'حبيبتي', font=f, fill=255, anchor='mm'); a = np.array(I).astype(f32) / 255; y, x = np.where(a > .1); return a[y.min() - 6:y.max() + 6, x.min() - 6:x.max() + 6]
@functools.lru_cache(1)
def laeber():
    """de røde læber fra fotoet, trykt stort: rødt papir med rasterprikker i skyggen og lyset"""
    F = foto('dame'); C = F.f[230:490, 180:520]; C = cv2.resize(C, None, fx=2.6, fy=2.6, interpolation=cv2.INTER_CUBIC); rg = C[..., 0] - np.maximum(C[..., 1], C[..., 2]); a = blod((rg / np.maximum(C[..., 0], .02) - .50) / .2) * blod((C[..., 0] - .05) / .1); n, l, st, _ = cv2.connectedComponentsWithStats((a > .4).astype(np.uint8)); i = 1 + st[1:, 4].argmax(); K, _ = cv2.findContours((l == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q = np.zeros(a.shape, np.uint8); cv2.drawContours(q, K, -1, 255, -1); q = cv2.GaussianBlur(q.astype(f32) / 255, (0, 0), 9); x, y, w, h = cv2.boundingRect((q > .5).astype(np.uint8)); s = np.s_[y - 14:y + h + 14, x - 14:x + w + 14]; g = np.sqrt(np.clip(C[s][..., 0], 0, 1)); q = q[s]
    k = 2; g = cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); g = cv2.GaussianBlur(g, (0, 0), 4); lok = g - cv2.GaussianBlur(g, (0, 0), 40); g = (g - g.min()) / (g.max() - g.min()) + lok * 1.6; q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); a = blod((q - .46) / .08)
    Y, X = np.mgrid[:g.shape[0], :g.shape[1]].astype(f32); p = 17.; r = .5 + .25 * (np.cos((X + Y) * .7071 * 6.283 / p) + np.cos((X - Y) * .7071 * 6.283 / p)); sk = blod((r - (.10 + g * 1.05)) / .10); hl = blod(((1 - r) * .55 + g - 1.22) / .10)
    I = ROED * 1.12 * (1 - sk[..., None]) + f32((.030, .006, .006)) * sk[..., None]; I = I * (1 - hl[..., None]) + f32((.72, .70, .67)) * hl[..., None]; return I.astype(f32), a.astype(f32)
def s11(t, m):                                                                            # habibti: hjerter dame. Pop: hjerterne springer. Nasty: læberne
    L = verden(m, t); k = kl((t - 25.80) / .20); g = kl((t - 27.50) / .26); sx = math.sin(math.pi / 2 * ud(k)) ; I, a = damekort(); po = slag(t, (26.56,), 8.); r = -5 + 7 * po + 2 * math.sin(t * 2) + 30 * g; y = 1275 + 1500 * g * g
    L = laegkort(L, I, a, 540, y - 20 * po, .96 * (1 + .05 * po), r, t, sx=sx)
    q = kl((t - 26.02) / .16)
    if q > 0:                                                                             # حبيبتي skrevet på kortet
        A = arabisk(); s = 430 / A.shape[1]; c, n = math.cos(math.radians(r - 6)) * s, math.sin(math.radians(r - 6)) * s; M = f32([[c, -n, 0], [n, c, 0]]); M[:, 2] = f32((540 - 6 * r, y + 352)) - M @ f32((A.shape[1] / 2, A.shape[0] / 2, 0)); B = _varp(A, M) * blod((q * 1.3 - (1 - gitter()[0] / W)) / .2); L = L * (1 - B[..., None]) + ROED * 1.15 * B[..., None] * ark_lys(t)[..., None]
    if 26.5 < t < 27.6:
        rg = np.random.default_rng(8); a1, a2 = _flade(), _flade(); u = t - 26.54
        for i in range(34):
            v, f = rg.uniform(0, 6.283), rg.uniform(500, 1500); st = rg.uniform(34, 92); x, yy = 540 + f * math.cos(v) * ud(kl(u / .8)), 1180 + f * math.sin(v) * ud(kl(u / .8)) + 900 * u * u; z = st * kl(u / .06); (a1 if i % 2 else a2).getCanvas().drawPath(lagt(HJERTE if i % 2 else SPAR, x, yy, z, rot=rg.uniform(-60, 60) + 200 * u * rg.uniform(-1, 1), sx=math.cos(u * rg.uniform(4, 9))), FYLD())
        L = paa(L, tal(a1), (HV / HV.mean())[..., None] * ROED, np.maximum(ark_lys(t), .7), 1.6); b = tal(a2); L = paa(L, b, HV * m + SO * .8 * (1 - m), np.maximum(ark_lys(t), .7), 1.6)
    if t > 27.08:
        J, b = laeber(); s = 610 / b.shape[1] * fjeder(t, 27.10, .30) * (1 + .03 * hop(t)); w, h = max(4, int(b.shape[1] * s)), max(4, int(b.shape[0] * s)); L = ind(L, cv2.resize(J, (w, h), interpolation=cv2.INTER_AREA), cv2.resize(b, (w, h), interpolation=cv2.INTER_AREA), 560, 1210 + 1500 * g * g, t=t, skygge=.8, h=3.)
    return L
def _spejl(M): Z = M.copy(); Z[0] = -M[0]; Z[0, 2] = W - M[0, 2]; return Z
def s12(t, m):                                                                            # bandolero: manden med es foran ansigtet. Min bror: der er to af dem
    b = blod((t - 29.40) / .13); L = verden(m, t); k = ud(kl((t - 27.80) / .24)); g = kl((t - 29.92) / .24); x = mix(540, 826, ud(kl((t - 29.40) / .16))); s = mix(1.20, 1.0, blod((t - 29.40) / .16)); y = mix(1900, mix(600, 740, blod((t - 29.40) / .16)), k) + 1300 * g * g; la = slag(t, (28.02,), 9.)
    def mand(L, sp):
        M = paasaet(MAND, x, y + 14 * la, s, 1.2 * math.sin(t * 1.6), ax=568 / 1280, ay=.055); M = _spejl(M) if sp else M; kp = (1 - m if sp else m) if b > 0 else None; return tryk(L, MAND, m, M, t, lh=1.0, ls=1.0, klip=kp, sort=.012, skygge=.3)
    L = mand(L, 0); return mand(L, 1) if b > 0 else L
def skyer(L, m, t, k):
    F = foto('sky')
    for i, (x, y, s, v) in enumerate(((250, 1180, .60, 26), (870, 1420, .66, -22), (300, 1720, .70, 18), (860, 1010, .5, -30))):
        q = blod((k * 1.6 - i * .2) / .5); L = tryk(L, F, m, paasaet(F, x + v * (t - 32), y + 60 * (1 - q), s, ax=.52, ay=.5, sx=-1. if i % 2 else 1.), t, lh=1.25, ls=.75, a=q) if q > 0 else L
    return L
def s13(t, m):                                                                            # et billedkort: Don Omar den ene vej, Jamaika den anden. Så vender det
    x, v, y = linje(t); L = verden(m, t); k = ud(kl((t - 30.18) / .28)); dr = blod((t - 31.42) / .26) * 180; g = kl((t - 32.17) / .27); dre = blod((t - 31.86) / .4)
    if dre > 0: L = skyer(L, m, t, dre * (1 - g))
    c = (540, 1240); bl = 1.
    def figur(L, F, ax, ay, s, op, side, lh, ls):
        r = math.radians(op + dr); ho = 470 + 900 * (1 - k) + 1100 * g * g; px, py = 0, -ho; X = c[0] + px * math.cos(r) - py * math.sin(r); Y = c[1] + px * math.sin(r) + py * math.cos(r); return tryk(L, F, m, paasaet(F, X, Y, s, op + dr, ax=ax, ay=ay), t, lh=lh, ls=ls, klip=side, skygge=.0)
    # Don Omar hører til det sorte ark, Jamaika til det hvide
    L = figur(L, DON, .46, .04, .56, 0, m, 1.2, 1.15); return figur(L, HAM, 560 / 1400, .035, 1.16, 180, 1 - m, 1.35, .95)
PL = [(32.48, 32.79), (33.05, 33.39), (33.45, 33.72), (33.95, 34.33)]
def s14(t, m):                                                                            # gemmer guldpladerne: de glider ind under det sorte ark, og lyset siver ud
    Q = ark_lys(t); P_ = HV[..., None] * f32((1., .985, .955)); U_ = P_.copy(); hv = 1 - m; gem_ = sum(kl((t - b) / .12) for a, b in PL); ud_ = kl((t - 34.80) / .17)
    for i, (a, b) in enumerate(PL):
        if t < a - .02 or t > b + .4: continue
        ind_ = ud(kl((t - a) / .24)); vaek = blod((t - b + .06) / .20); x = mix(-420, 330, ind_) + 760 * vaek; I, al = skive(720, guld, (x - 330) * .16 + i * 70); U_ = ind(U_, I / 1.0, al, x, 1290, t=t, skygge=.7, h=2.2, Q=np.ones((H, W), f32))
    L = verden(m, t, h=1.8, under=U_); X, Y = gitter(); d = np.clip(540 - X, 0, None); gl = gem_ * (.8 + .25 * hop(t)) * (1 - ud_); lodr = np.exp(-((Y - 1290) / 430) ** 2)
    L = L * (1 + (np.exp(-d / 90) * .35 * gl * lodr * hv)[..., None] * f32((1.1, .7, .15))) + (np.exp(-d / 26) * .22 * gl * lodr * hv + np.exp(-np.abs(X - 540) / 5) * .8 * gl * lodr)[..., None] * f32((1., .60, .16)); bu = np.exp(-(((X - 830) / 330) ** 2 + ((Y - 1290) / 350) ** 2) ** 3) * m * min(1., gem_ / 2); return L * (1 + .9 * bu * (.5 + .5 * np.clip((830 - X + 1290 - Y) / 400, -1, 1)))[..., None]
def s15(t, m):                                                                            # stregen bliver til gulvet, og nedenunder er kælderen fuld af platin
    L = verden(m, t); x, v, y = linje(t); k = blod((t - 35.02) / .3) * (1 - blod((t - 36.96) / .13)); F = foto('kaelder'); z = 1.42 + .10 * (t - 35); lamp = (.55 + .45 * blod((t - 35.44) / .08)) * (.93 + .07 * math.sin(t * 41) * math.sin(t * 17)) + .5 * slag(t, (36.54,), 4.)
    if k > 0: A = m * k; g = _ram(F.g, paasaet(F, 540, 1330, z, 0, ax=.5, ay=.44)); Q = .5 + .5 * ark_lys(t); L = L * (1 - A[..., None]) + ((SO * .5 + g * .95 * lamp) * A * Q)[..., None] * f32((1., .985, .96)); sk = np.clip(1 - np.exp(-(gitter()[1] - y) / 60.), .25, 1); L = L * np.where(m > .5, sk, 1)[..., None] if t > 35.3 and t < 37.04 else L
    if t > 35.9:                                                                          # pladerne står på gulvet og kommer frem mod os
        u = ud(kl((t - 36.46) / .30)); g = kl((t - 36.86) / .24)
        for i, (sx, z0) in enumerate(((-1, .30), (1, .34), (0, 1.))):
            q = ud(kl((t - 35.95 - i * .25) / .3)) if i < 2 else u
            if q <= 0: continue
            n = int((330 if i < 2 else 640) * (.55 + .45 * q)); I, a = skive(n, platin, t * 40 + i * 60, lv=-90); xx = 540 + sx * mix(120, 330, q); yy = mix(1240, 1620 if i < 2 else 1440, q) + 900 * g * g; L = ind(L, I * (.7 if i < 2 else 1.), a * blod(q * 3), xx, yy, t=t, skygge=.7, h=2.5, klip=np.maximum(m, .0))
    return L
@functools.lru_cache(1)
def _braend(): X, Y = gitter(); n = stoej(W, H, 170, 3, 5); n2 = stoej(W, H, 26, 9, 3); return X, Y, (n * 60 + n2 * 14).astype(f32)
def braendt(t, m):
    """det hvide ark brænder væk fra stregen og ud til højre. Giver (maske med det sorte bagved, afstand til ilden). Bagefter glider et nyt hvidt ark ind"""
    if t < 38.36 or t > 41.1: return m, None
    X, Y, n = _braend(); f = -60 + 150 * ud(kl((t - 38.40) / .5)) + 900 * blod((t - 39.58) / .75); d = (X - 540) - f - n * .8 + (Y - 960) * .16                # d > 0: papiret er der endnu
    ny = kl((t - 40.68) / .20); hvid = (1 - m) * blod(d / 4.) if ny < 1 else 1 - m
    if ny > 0: hvid = np.maximum(hvid, (1 - m) * (X > 1080 - 545 * ud(ny)))
    return 1 - hvid, d
def s16(t, m):                                                                            # suego: stregen brænder som en lunte, og så går det hvide ark op i flammer bag ham
    X, Y, n = _braend(); ud_ = kl((t - 40.60) / .25); be, d = braendt(t, m); L = verden(be, t); hv = 1 - m
    if d is not None and t < 40.9:
        kn = np.exp(-np.clip(d, 0, None) / 20) * hv; gl = np.exp(-(np.clip(d + 2, -30, None) / 5.5) ** 2) * hv; fl = .75 + .25 * np.sin(n * .4 + t * 23); sl = 1 - blod((t - 40.66) / .1); L = L * (1 - .85 * kn * sl)[..., None] + (gl * fl * sl)[..., None] * f32((3.4, .95, .12)) + (np.exp(-np.abs(d) / 60) * .20 * hv * sl)[..., None] * f32((1., .36, .06))
    k = blod((t - 39.56) / .24) * (1 - ud_)
    if k > 0: L = L + ild(t, 1960, 1250 * (.6 + .4 * k), k * 1.5) * be[..., None]
    L = ham(L, be, t, y=850 + mix(1000, 0, ud(kl((t - 37.10) / .28))) + 1300 * ud_ ** 2, s=1.08 + .05 * blod((t - 39.7) / .3), skygge=.35)
    if k > 0: glo = np.clip((Y - 700) / 1300, 0, 1) * k * .30 * (.85 + .15 * math.sin(t * 31)); L = L + (L + .004) * glo[..., None] * f32((1.7, .55, .06))
    return L
def tikortet(L, t, x, y, s, rot, t_mont=1e9, sx=1., Q=None):
    I, a = tikort(); L = laegkort(L, I, a, x, y, s, rot, t, sx=sx, Q=Q); Q = np.maximum(ark_lys(t), .75) if Q is None else Q; c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot)); d = int(round(150 * s / 6) * 6)
    if d < 24 or abs(sx) < .7: return L
    for i, (u, v) in enumerate(PIPS): px, py = u * 720 * s, v * 1008 * s * .82; J, b = boldmoent(d, t, t_mont + (i * 3 % 10) * .035, t * .55 + i * .13); xx, yy = x + px * c - py * n, y + px * n + py * c; L = moerk(L, xx + 7 * s, yy + 12 * s, d * .5, d * .46, .45); L = lille(L, J, b, xx, yy, Q)
    return L
def s17(t, m):                                                                            # har den til dig: ti'eren bliver delt lige op i kameraet. Lago: boldene bliver til penge
    L = verden(m, t); k = kl((t - 41.10) / .36); g = kl((t - 42.79) / .23)
    if k <= 0: return L
    k = ud(k); return tikortet(L, t, 540 + 1300 * g * g, mix(900, 1275, k) - 12 * hop(t), mix(.08, 1.0, k) * (1 + .05 * slag(t, (41.46,), 8.)), mix(-260, 4, k) + 1.5 * math.sin(t * 2) + 40 * g, 42.10)
def s18(t, m):                                                                            # bolden ligger på stregen. Og så er den en tyver
    L = verden(m, t); x_, v, y_ = linje(t); d = 600; k = ud(kl((t - 43.02) / .62)); g = kl((t - 45.20) / .24); x = mix(-420, 540, k) + 1200 * g * g; y = 1500 - d / 2 + 6 - 10 * slag(t, (43.71,), 8.); Q = np.maximum(ark_lys(t), .8); dr = (x - 540) / (math.pi * d); L = moerk(L, x + 20, 1506, d * .42, 22, .75 * kl((t - 43.2) / .1))
    if t < 44.50: I, a = bold(d, dr * 1.0 + .02 * math.sin(t)); return lille(L, I, a, x, y, Q)
    I, a = boldmoent(d, t, 44.50, dr, .46, 2.); return lille(L, I, a, x, y - 60 * slag(t, (44.55,), 7.), Q)
def s19(t, m):                                                                            # balenciaga-mærket i nakken. Walaalo: brødrene bliver flere og flere
    n = 0 if t < 46.68 else 1 + int(min(3, (t - 46.68) / .15)); g = kl((t - 47.84) / .21); M_ = plan(t)
    for i in range(-(n - 1), n) if n else (): k = fjeder(t, 46.68 + abs(i) * .15, .22); M_.x(HOVED, 540 + i * 190, 1230 + abs(i) * 34 + 1200 * g * g, 640 * k * (1 - .09 * abs(i)))
    L = verden(M_.tal(), t); e = kl((t - 46.44) / .2)
    if t < 46.66: y = 1200 + fald(t, 45.66, 1650, .20) + 1400 * e * e; r = -3 + 1.2 * math.sin(t * 2.3) + 20 * e; s = 1.40 * (1 + .04 * slag(t, (45.66,), 8.)); M = paasaet(LABEL, 540, y, s, r, ax=.5, ay=.5); L = tryk(L, LABEL, np.ones_like(m), M, t, ls=.62, sort=.015, skygge=.8, h=2.6); p, h = logosti('balenciaga-ord'); S_ = _flade(); S_.getCanvas().drawPath(lagt(p, 540, y, 640, rot=r), FYLD()); a = tal(S_); vf = .82 + .18 * np.sin((gitter()[0] + gitter()[1]) * 1.05); L = L * (1 - a[..., None] * .96) + (a * .74 * vf * np.maximum(ark_lys(t), .7))[..., None]
    return L
def ring(L, t, bag, x, y, t_m, Q, a=1.):
    """ti bolde i en bane rundt om ham"""
    for i in range(10):
        v = 2 * math.pi * (i / 10 + (t - 49.8) * .34); z = math.sin(v)
        if (z < 0) != bag: continue
        X, Y = x + 470 * math.cos(v), y + 150 * z; d = int(round((150 + 52 * z) * a / 6) * 6)
        if d < 24: continue
        J, b = boldmoent(d, t, t_m + (i * 3 % 10) * .03, t * .7 + i * .11); L = moerk(L, X + 8, Y + 16, d * .5, d * .46, .4); L = lille(L, J * (.72 + .28 * (z + 1) / 2 + .1), b, X, Y, Q)
    return L
def s20(t, m):                                                                            # Messi: trøjen. Så ti bolde i bane om ham, og på lago er de penge
    L = verden(m, t); Q = np.maximum(ark_lys(t), .75); g = kl((t - 49.84) / .22)
    if t < 50.1:
        k = ud(kl((t - 48.06) / .24)); y = mix(-900, 1312, k) + 1500 * g * g; r = 3.2 * math.sin((t - 48.2) * math.pi / .6) * (1 - .6 * kl((t - 49.2) / .3)); F = TROEJE; M = paasaet(F, 540 + 4 * r, y, 1.12 * (1 + .02 * hop(t)), r, ax=.5, ay=.5); A = _ram(F.a, M)[..., None]; sk = L * (1 - .7 * (1 - kast(A[..., 0], 2.6, .95)))[..., None]; C = np.dstack([_ram(F.f[..., j], M) for j in range(3)]) * 1.05; L = sk * (1 - A) + C * Q[..., None] * A
        if t > 49.24:
            rg = np.random.default_rng(21)
            for i in range(26): xx, st, f, om = rg.uniform(20, 1060), rg.uniform(100, 230), rg.uniform(1500, 2300), rg.uniform(1.5, 4); t0 = 49.26 + rg.uniform(0, .42); yy = -160 + f * (t - t0) * 1.15; J, b = moent(int(st / 6) * 6, math.cos(om * 6 * (t - t0) + i), 20 if i % 3 else 10); L = lille(L, J, b, xx, yy, Q) if t > t0 and yy < 2150 else L
        return L if t < 49.84 else ringham(L, m, t, Q)
    return ringham(L, m, t, Q)
def ringham(L, m, t, Q): k = ud(kl((t - 49.86) / .28)); y = mix(1900, 850, k); L = ring(L, t, True, 540, 1235, 51.14, Q, k); L = ham(L, m, t, y=y, s=1.08); return ring(L, t, False, 540, 1235, 51.14, Q, k)
# ------------------------------------------------------------ slutningen: hele viften
def raa(t):
    """scenen på tiden t med hjørner, uden tekst"""
    m = ark(t); return hjoerne(scene(t, m), m, t)
@functools.lru_cache(8)
def _kortbillede(t, ny=False):
    f = f'{WD}kort_{t:.2f}.npy'
    if os.path.exists(f) and not ny: return np.load(f).astype(f32)
    L = np.clip(raa(t), 0, 3); np.save(f, L.astype(np.float16)); return L
@functools.lru_cache(8)
def _rund(w, h, r): S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); c.drawRoundRect(skia.Rect.MakeWH(w, h), r, r, FYLD()); return S_.toarray()[..., 3].astype(f32) / 255
@functools.lru_cache(8)
def _rammet(tt): return rammet(_kortbillede(tt))
def rammet(I, r=88):
    """et af filmens billeder som kort: rund kant og hvid papirkant"""
    h, w = I.shape[:2]; b = max(2, int(w * .022)); a = _rund(w, h, r); K = np.ones_like(I) * .62 * f32((1, .985, .955)); q = _rund(w - 2 * b, h - 2 * b, max(4, r - b)); K[b:h - b, b:w - b] = K[b:h - b, b:w - b] * (1 - q[..., None]) + I[b:h - b, b:w - b] * q[..., None]; return K, a
VIFTE = [(51.60, -20), (29.90, -10), (26.40, 0), (4.10, 10), (0., 20)]                    # 10, J, Q, K, A
LFS = [('LIKE', 'hjerte', 0, 52.92), ('FØLG', 'spar', 1, 53.40), ('SKRIV', 'ruder', 0, 53.70)]
@functools.lru_cache(4)
def lfskort(i):
    o, kul, sort, _ = LFS[i]; w, h = 330, 440; I, a = _kortbund(w, h, 26); I = I * 1.02 if not sort else (SO[300:300 + h, 200:200 + w] * 1.5)[..., None] * f32((1, .99, .98)); KU = dict(hjerte=HJERTE, spar=SPAR, ruder=RUDER)[kul]; f = ROED * 1.2 if kul != 'spar' else f32((.72, .71, .69)); I = _tegn(I, lambda c: c.drawPath(lagt(KU, w / 2, 150, 190), FYLD()), f); q, b = ordsti(o); st = min(150, 285 / b); I = _tegn(I, lambda c: c.drawPath(lagt(q, w / 2, 400, st), FYLD()), (.012, .012, .012) if not sort else (.72, .71, .69)); return I, a
def s21(t, m):                                                                            # kameraet trækker ud: hele filmen var ét sæt kort. Og så ind i esset igen
    L = verden(m, t); Q = np.maximum(ark_lys(t), .85); u = blod((t - 51.90) / .46); z = blod((t - 54.70) / .465); fo = blod((t - 52.12) / .34); px, py = 540, 2130; R = 1010
    for i, (tt, v) in enumerate(VIFTE):
        ess = i == 4; ti = i == 0
        if t < 52.06 and not ti: continue
        A_ = v * fo + (-20 * (1 - fo) if not ti else 0) + 1.2 * math.sin(t * 2 + i * .5) * (1 - z); 
        if ti: A_ = mix(0, v, u)
        x, y, s, r = px + R * math.sin(math.radians(A_)), py - R * math.cos(math.radians(A_)), .72, A_
        if ti: x, y, s = mix(540, x, u), mix(960, y, u), mix(2.0, s, u)
        if ess and z > 0: x, y, s, r = mix(x, 540, z), mix(y, 960, z), math.exp(mix(math.log(.72), math.log(2.0), z)), mix(r, 0, z)
        I = _kortbillede(tt); kant = (1 - u) if ti else z if ess else 0.; K, a = _rammet(tt) if kant < .97 else (I, np.ones(I.shape[:2], f32))
        if kant > 0 and kant < .97: a = mix(a, np.ones_like(a), blod((kant - .75) / .2)); K = mix(K, I, blod((kant - .6) / .3))
        if ess and z > .02:                                                               # småkortene ryger væk, før esset fylder det hele
            L = smaa(L, t, z, Q); L = laegkort(L, K, a, x, y, s / 2, r, t, skygge=.7 * (1 - z), Q=np.ones((H, W), f32) * mix(1.1, 1., z)); continue
        L = laegkort(L, K, a, x, y, s / 2, r, t, skygge=.7 if not (ti and u < .05) else 0, h=3.5, Q=np.ones((H, W), f32) * (1.1 if not ti else mix(1., 1.1, u)))
    return smaa(L, t, 0, Q) if z <= .02 else L
def smaa(L, t, z, Q):
    for i, (o, kul, so, t0) in enumerate(LFS):
        k = kl((t - t0 + .10) / .16)
        if k <= 0: continue
        I, a = lfskort(i); k = ud(k); x = 540 + (i - 1) * 322; y = mix(2300, 1218 - (18 if i == 1 else 0), k) + 1500 * z ** 1.3 * 1.4; L = laegkort(L, I, a, x, y, .94 * (1 + .03 * hop(t)), (i - 1) * 5 + 30 * (1 - k), t, Q=Q, h=3.)
    return L
SC = [(0., s0), (2.27, s1), (4.40, s2), (7.0, s3), (9.32, s4), (12.36, s5), (14.42, s6), (16.86, s7), (18.96, s8), (21.24, s9), (23.46, s10), (25.80, s11), (27.76, s12), (30.16, s13), (32.44, s14), (34.98, s15), (37.10, s16), (40.86, s17), (43.02, s18), (45.44, s19), (48.06, s20), (51.90, s21)]
# scenen, der er på vej ud, bliver tegnet færdig oveni i kort tid: (scene, til)
def scene(t, m):
    i = max(j for j, q in enumerate(SC) if t >= q[0]); return SC[i][1](t, m)
RYST = [(.10, 5), (.58, 9), (1.33, 7), (2.30, 10), (3.72, 14), (4.86, 6), (6.15, 7), (8.25, 8), (11.46, 16), (13.54, 12), (14.72, 8), (15.80, 10), (16.28, 12), (18.66, 14), (19.08, 12), (19.59, 9), (20.49, 7), (22.84, 10), (24.10, 11), (25.36, 9), (26.56, 10), (27.14, 7), (28.02, 15), (29.48, 11), (31.67, 7), (33.72, 5), (34.33, 6), (35.47, 9), (36.54, 9), (38.46, 7), (39.74, 12), (41.46, 13), (44.55, 11), (45.66, 12), (46.73, 7), (49.36, 9), (51.18, 10)]
def kamera(L, t):
    dx = dy = 0.
    for t0, a in RYST:
        u = t - t0
        if 0 <= u < .5: e = a * math.exp(-11 * u); dx += e * math.sin(u * 95 + t0); dy += e * math.cos(u * 83 + t0 * 2)
    slut = 1 - blod((t - 54.6) / .4) if t > 54 else 1.
    z = 1 + (.007 * hop(t) + (.012 if t > .02 else 0.) * kl(t / .3)) * slut; return zoom(L, z, dx=dx, dy=dy)
def ramme(t, tekst_=True, note=True):
    t = t % TOTAL; m = ark(t); L = scene(t, m)
    mt = tekstmaske(t, m)
    if t < 51.90: L = hjoerne(L, mt, t)
    if tekst_: L = skriv(L, tekst.U, mt, t)
    L = kamera(L, t); I = faerdig(L, t)
    if note: maerkat(I, 'POV: du trækker spar es', t, til=4.05, fra=.35)
    vandmaerke(I); return I
def tekstmaske(t, m): return braendt(t, m)[0]

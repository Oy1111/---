"""10 FORSTÆRKEREN (Node - Pull Up). "Skrug op": den store knap bliver drejet et hak for hver gang, og på det sidste står den på 11. Viserne følger sangens rigtige lyd. På "designer" lyser mærkerne på knapperne."""
from faelles2 import *; from lys import _rgba, _tf; import maerker
SEK, START, SANG = 5.268, 6.83, 'node'
o = lambda s, t: (s, t - START); AMB = (1., .66, .22); ROED = (.96, .25, .14); TA, TB, TC = 8.12 - START, 9.72 - START, 10.60 - START; SK = [9.911 - START, 10.276 - START, 10.689 - START, 11.165 - START]; PU, DE = 7.08 - START, 9.197 - START
L_ = stak(200, dict(ord=[o('PULL-PULL', 7.08), o('UP,', 7.36)], st=170, til=TA, fra=0), dict(ord=[o('PULL', 7.705), o('UP', 7.87)], st=262, til=TA, ind='slag', fra=.3, venter=.10)) \
   + stak(200, dict(ord=[o("GI'R-GI'R", 8.396), o('DEM', 8.73), o("BAR'", 9.04)], st=122, til=TB - .10, fra=TA + .2), dict(ord=[o('DESIGNER,', 9.197)], st=270, til=TB - .10, ind='slag', fra=TA + .3, venter=0, f={'DESIGNER,': AMB}, gloed={'DESIGNER,': (.24, .13, .03)})) \
   + stak(184, dict(ord=[o('SÅ', 9.818), o('SKRUG', 9.911), o('OP,', 10.12)], st=142, til=99, fra=TB), dict(ord=[o('SKRUG', 10.276), o('OP', 10.43)], st=142, til=99, luft=20, fra=TB + .1), dict(ord=[o('SKRUG', 10.689), o('OP,', 10.87), o(' SKRUG', 11.165), o(' OP', 11.38)], st=142, til=99, luft=20, fra=TC, f={' SKRUG': ROED, ' OP': ROED}))
POV, TITEL, NR = 'POV: naboen banker på væggen', 'Node – Pull Up', 10
KX, KY, KR = 540, 1356, 232; VU = [(300, 806, 420, 286), (780, 806, 420, 286)]; TAST = [(112, 1250, 'dior'), (968, 1250, 'gucci'), (112, 1462, 'dolce-gabbana'), (968, 1462, 'prada')]
_r = np.hypot(X - KX, Y - KY); _v = [sdf(X, Y, *q, 16) for q in VU]; _t = [sdf(X, Y, x, y, 158, 118, 16) for x, y, _ in TAST]
_h = np.interp(_r, (KR + 6, KR + 14, KR + 22, KR + 30), (-14, -14, 0, 0)).astype(f32)
for q in _v: _h = np.where(q < 26, np.interp(q, (-6, 0, 8, 18, 26), (-26, 6, 14, 10, 0)), _h).astype(f32)
for q in _t: _h = np.where(q < 8, np.interp(q, (-18, -3, 0, 8), (14, 12, -10, 0)), _h).astype(f32)
AL = Mat('Metal009', 1.35, buk=.75); AL.farve = AL.farve * .135 * f32((1., .96, .92)); AL.ru = np.clip(AL.ru * .75 + .14, .18, 1); _k = np.clip(np.abs(cv2.Laplacian(cv2.GaussianBlur(_h, (0, 0), 4), cv2.CV_32F)) * 14, 0, 1); FL = bland(AL, Form(cv2.GaussianBlur(_h, (0, 0), 2.0), (.10, .098, .095), .24), np.clip(cv2.GaussianBlur((np.abs(_h) > .5).astype(f32), (0, 0), 2), 0, 1))
VIND = np.clip(-np.minimum(*_v) / 2, 0, 1).astype(f32); V11 = lambda v: math.radians(-90 - 145 + 290 * v / 11)
def _tryk(c):
    p = mal(0xFFD9D2C2)
    for i in range(0, 111, 2):
        a = V11(i / 10); q = i % 10 == 0; r0, r1 = KR + 34, KR + (62 if q else 48); c.drawLine(KX + r0 * math.cos(a), KY + r0 * math.sin(a), KX + r1 * math.cos(a), KY + r1 * math.sin(a), mal(0xFFD9D2C2 if i < 95 else 0xFFFF4A2A, 5 if q else 2.4))
        if q: ord_(c, str(i // 10), KX + (KR + 92) * math.cos(a), KY + (KR + 92) * math.sin(a) + 15, 40, 'barlow-condensed-800', 0xFFD9D2C2 if i < 95 else 0xFFFF4A2A)
    ord_(c, 'VOLUME', KX, KY + KR + 82, 34, 'barlow-condensed-800', 0xFFD9D2C2, sp=9)
TRQ, TRa = tegn(W, H, _tryk)
# viserinstrumentet
VB, VHO = 420, 286; PIV = (VB / 2, VHO + 92); DBS = ((-20, -46), (-10, -31), (-7, -23), (-5, -16), (-3, -7), (-2, -1.5), (-1, 4.5), (0, 11), (1, 19), (2, 28), (3, 38))
def _skive(c):
    c.drawRect(skia.Rect.MakeWH(VB, VHO), mal(0xFFFFF3D2)); R_ = 252; bx = skia.Rect.MakeXYWH(PIV[0] - R_, PIV[1] - R_, 2 * R_, 2 * R_); p = skia.Path(); p.addArc(bx, -90 - 48, 48 + 11); c.drawPath(p, mal(0xFF1B1712, 4)); p = skia.Path(); p.addArc(bx, -90 + 11, 31); c.drawPath(p, mal(0xFFC5200F, 13))
    for d, g in DBS:
        a = math.radians(-90 + g); f = 0xFF1B1712 if d < 0 else 0xFFB81C0C; c.drawLine(PIV[0] + R_ * math.cos(a), PIV[1] + R_ * math.sin(a), PIV[0] + (R_ + 17) * math.cos(a), PIV[1] + (R_ + 17) * math.sin(a), mal(f, 4)); ord_(c, str(abs(d)), PIV[0] + (R_ + 34) * math.cos(a), PIV[1] + (R_ + 34) * math.sin(a) + 9, 27, 'barlow-condensed-800', f)
    ord_(c, 'VU', PIV[0], 226, 58, 'barlow-condensed-800', 0xFF1B1712)
SKV = tegn(VB, VHO, _skive)[0]; _vy, _vx = np.mgrid[0:VHO, 0:VB].astype(f32); BAG = (.22 + 1.05 * np.exp(-(((_vx - VB / 2) / 230) ** 2 + ((_vy - VHO * 1.02) / 210) ** 2)) + .28 * np.exp(-(((np.abs(_vx - VB / 2) - 130) / 60) ** 2 + ((_vy - VHO) / 90) ** 2)))
STY = kurve('node', START - .02, SEK + .2, lav=None, slap=.72)
def vol(t):
    v = 3.0 + .0 * t
    for s, a in zip(SK, (2., 2., 2., 2.)): u = d_(t, s - .02, s + .20); v += a * (ud(u) + .10 * math.sin(math.pi * min(1, u * 1.0)) * (u < 1))
    return min(v, 11.12)
def maaler(t, k):
    x = t * FPS - k * .9; i = int(np.clip(x, 0, len(STY) - 2)); s = mix(STY[i], STY[i + 1], float(np.clip(x - i, 0, 1))); u_ = max(0, vol(t) - 3) / 8; return float(np.clip(-47 + s * (46 + 44 * u_) * (.94 + .06 * k) + 26 * u_ ** 1.4 + 2 * math.sin(t * 37 + k), -48, 41 + 1.6 * math.sin(t * 60)))
_, _n = _r, None; VK = np.arctan2(Y - KY, X - KX); _rn = np.random.default_rng(3).standard_normal(400).astype(f32); RIL = np.interp(_r, np.arange(400), cv2.GaussianBlur(_rn[None], (0, 0), .8)[0]).astype(f32)
def knap(t, on):
    """drejet metal: lyset ligger i vifter, der bliver stående, mens mærket drejer rundt"""
    v = V11(vol(t)); g = np.zeros((H, W), f32); sp = lambda a, n: np.clip(np.cos(VK - a), 0, 1) ** n
    g = .052 + .60 * (sp(-2.25, 26) + sp(-2.25 + math.pi, 40) * .55) + .16 * (sp(-1.0, 60) + sp(2.2, 60)) + .05 * RIL * (1 + 5 * sp(-2.25, 10)); C = g[..., None] * f32((1., .93, .84)); C += (.30 * on * sp(-math.pi / 2, 7) * np.clip(_r / KR, 0, 1) ** 1.5)[..., None] * f32(AMB)
    ring = np.clip((_r - KR + 40) / 2, 0, 1); rif = .5 + .5 * np.cos((VK - v) * 96); C = C * (1 - ring[..., None]) + ring[..., None] * ((.05 + .34 * np.clip(np.cos(VK + 2.25), 0, 1) ** 3 + .20 * on * np.clip(-np.sin(VK), 0, 1) ** 3) * (.35 + .9 * rif))[..., None] * f32((1., .9, .76)); fas = np.exp(-((_r - KR + 44) / 3.4) ** 2); C += (fas * (.10 + .8 * np.clip(np.cos(VK + 2.25), 0, 1) ** 2))[..., None]
    u = (X - KX) * math.cos(v) + (Y - KY) * math.sin(v); w = -(X - KX) * math.sin(v) + (Y - KY) * math.cos(v); st = np.clip(1 - (np.maximum(np.abs(w) - 7, 0) + np.maximum(np.abs(u - KR * .60) - 46, 0)) / 1.4, 0, 1); C = C * (1 - st[..., None]) + st[..., None] * f32((1.5, .16, .06)); hl = bloed(st, 12); C += hl[..., None] * f32((.7, .05, .01)) * .5
    return C, np.clip(KR - _r + .5, 0, 1)
def _tast(navn):
    S = skia.Surface(158, 118); c = S.getCanvas(); c.clear(0); maerker.logo(c, navn, 79, 59, 112 if navn != 'gucci' else 92, None, farve='#ffffff', skygge=None); q = _rgba(S); return q[..., 3]
TA_ = [_tast(n) for _, _, n in TAST]
STOEV = [(np.random.default_rng(i).uniform(0, W), np.random.default_rng(i + 99).uniform(660, 1800)) for i in range(60)]
def bag(rute): return None
def billede(t, V, ren=False):
    on = d_(t, PU - .02, PU + .03) * (1 - .55 * (PU + .05 < t < PU + .09)) + .0; st = float(STY[int(np.clip(t * FPS, 0, len(STY) - 1))]); vo = vol(t); varme = on * (.86 + .26 * st * vo / 8)
    A = [Lampe(200, 260, 560, (1., .80, .58), .62, 700), Lampe(1150, 1750, 800, (.30, .48, 1.), .34, 900), Lampe(300, 960, 190, AMB, .95 * varme, 230), Lampe(780, 960, 190, AMB, .95 * varme, 230)]
    L = flade(FL, A, rum=(.030, .032, .040), blank=.65, F0=.45); L = L * (1 - TRa[..., None] * .85) + TRQ * TRa[..., None] * (.26 + .30 * varme)
    for k, (x, y, b, h) in enumerate(VU):
        S = skia.Surface(VB, VHO); c = S.getCanvas(); c.clear(0); g = math.radians(-90 + maaler(t, k)); p1 = (PIV[0] + 262 * math.cos(g), PIV[1] + 262 * math.sin(g)); g0 = math.radians(-90 + maaler(max(0, t - .016), k)); c.drawLine(*PIV, *p1, mal(0xFF000000, 5)); c.drawLine(*PIV, PIV[0] + 262 * math.cos(g0), PIV[1] + 262 * math.sin(g0), mal(0x88000000, 5)); n = _rgba(S)[..., 3]; sk = skygge_af(n, 9, 7, 3, .45)
        roed_ = np.clip(maaler(t, k) - 14, 0, 26) / 26; Q = SKV * (BAG * sk)[..., None] * f32(AMB) * (.03 + 1.55 * varme); Q = Q * (1 - n[..., None]) + n[..., None] * .010; gl = np.clip(1 - np.abs((_vx - _vy * .8) - 96) / 60, 0, 1) * .035 + np.clip(1 - np.abs((_vx - _vy * .8) - 196) / 16, 0, 1) * .03; Q = Q + gl[..., None] * f32((.7, .85, 1.)); Q[..., 0] += .22 * roed_ * BAG; x0, y0 = int(x - b / 2), int(y - h / 2); m = VIND[y0:y0 + h, x0:x0 + b, None]; L[y0:y0 + h, x0:x0 + b] = L[y0:y0 + h, x0:x0 + b] * (1 - m) + Q * m * np.clip((_vy[..., None] + 8) / 26, .3, 1)
    for i, ((x, y, n), a) in enumerate(zip(TAST, TA_)):
        k = d_(t, DE - .02 + .07 * i, DE + .03 + .07 * i); x0, y0 = x - 79, y - 59; g = cv2.GaussianBlur(np.pad(a, 40), (0, 0), 13); U = L[y0 - 40:y0 + 158, x0 - 40 if x0 >= 40 else 0:x0 + 198]; gx0 = 0 if x0 >= 40 else 40 - x0; g = g[:, gx0:gx0 + U.shape[1]]; U += (g * k * .85)[..., None] * f32(AMB) + (np.pad(np.ones((118, 158), f32), 40)[:, gx0:gx0 + U.shape[1]] * k * .035)[..., None] * f32(AMB); L[y0:y0 + 118, x0:x0 + 158] = L[y0:y0 + 118, x0:x0 + 158] * (1 - a[..., None] * .9) + a[..., None] * f32(AMB) * (.07 + 2.0 * k)
    C, a = knap(t, varme); L *= (skygge_af(a, 16, 26, 14, .75) * skygge_af(a, 40, 66, 46, .6))[..., None]; L = L * (1 - a[..., None]) + C * a[..., None]
    fuld = d_(t, SK[3], SK[3] + .2); rys = (1.2 + 5.5 * (vo / 11) ** 2 * st) * on; z = 1.015 + .010 * st * vo / 6 * on + .05 * blod(d_(t, SK[0] - .3, SEK)); L = kam(L, z, 540, 1240, dx=rys * math.sin(t * 91), dy=rys * math.cos(t * 77))
    I = fremkald(L, t, eks=1.16 + .16 * fuld * st, gloed=.17 + .08 * fuld, graense=.72, vig=.88, tone=((.0, .004, .014), (.012, .003, -.02)))
    if ren: return I
    I = skrift(I, L_, t); vandmaerke(I); maerkat(I, POV, t, 3.0, y=1640); return nummer(I, NR, TITEL, t)

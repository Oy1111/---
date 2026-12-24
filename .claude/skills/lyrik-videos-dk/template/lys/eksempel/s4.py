"""4 VANDPYTTEN (D1ma - Moonlight). Våd asfalt om natten, alt ses som spejling i en pyt. Månen danser på slaget, telefonen RINGER, så der kommer RINGE i vandet, og vinduet derhjemme tændes."""
import sti, sys, math
from lys import *; from lys import _rgba, _tf
import udklip, skaerme
SEK, START, SANG = 12 * 60 / 119, .135, 'moonlight'
R = os.path.dirname(HENT); BEAT = 60 / 119; SLAG = [.28 + i * BEAT - START for i in range(-1, 14)]
o = lambda s, t: (s, t - START)
TIL = 5.93 - START + .3; BLAA, GROEN, VARM = (.80, .90, 1.), (.42, .88, .52), (1., .80, .45)
L_ = stak(228, dict(ord=[o('VI', .28), o('DANSER', .56), o('KUN', 1.10), o('I', 1.38)], st=118, til=2.40, fra=0), dict(ord=[o('MOONLIGHT', 1.61)], st=330, til=2.40, ind='slag', f={'MOONLIGHT': BLAA}, gloed={'MOONLIGHT': (.08, .16, .34)}, fra=.5, venter=0)) \
   + stak(212, dict(ord=[o('BABY,', 2.67), o('JEG', 3.15)], st=108, til=TIL), dict(ord=[o('RINGER', 3.41)], st=300, til=TIL, ind='slag', f={'RINGER': GROEN}, gloed={'RINGER': (.02, .16, .05)}, fra=2.6, venter=0), dict(ord=[o('FØRST,', 3.87)], st=108, til=4.0, fra=3.)) \
   + stak(212 + .885 * 408 + 52 + 24, dict(ord=[o('NÅR', 4.15), o('DU', 4.41), o('ER', 4.69), o("DERHJEMM'", 4.93)], st=108, til=TIL, f={"DERHJEMM'": VARM}, gloed={"DERHJEMM'": (.26, .14, .03)}, fra=4.08))
POV, TITEL, NR = 'POV: du venter på det opkald', 'D1ma – Moonlight', 4
HO, PI_, FOV = .46, math.radians(45), 64.; F = 960 / math.tan(math.radians(FOV / 2))
XW, ZW, CEL = (-.78, .78), (.08, 2.42), .003; GW, GH = int((XW[1] - XW[0]) / CEL), int((ZW[1] - ZW[0]) / CEL)
def verd(x, z): return (x - XW[0]) / CEL, (z - ZW[0]) / CEL
TX = 1.5       # meter pr. gentagelse af asfalten
def _asf():
    M = {}
    for n, f in (('diff', 1), ('nor', 1), ('disp', 0), ('rough', 0)): I = cv2.imread(f'{HENT}/t/asphalt_02_{n}.jpg', f); I = I if I.ndim == 3 else I; M[n] = [I] + [cv2.resize(I, None, fx=1 / k, fy=1 / k, interpolation=cv2.INTER_AREA) for k in (2, 4, 8)]
    return M
ASF = _asf(); PAN = cv2.imread(f'{HENT}/h/hansaplatz.jpg')[600:2300]; PY0 = 600; AZ = math.radians(-24)
VLYS = np.zeros_like(PAN)                                   # vinduet derhjemme, kun lyset
for i_, (a_, b_, c_, d__) in enumerate(((3458, 1056, 3514, 1132), (3356, 1088, 3414, 1168), (3456, 1194, 3516, 1290), (3356, 1226, 3416, 1322), (3141, 1306, 3240, 1402))):
    b_ -= PY0; d__ -= PY0; q_ = PAN[b_:d__, a_:c_].astype(f32)
    if i_ == 0: VLYS[b_:d__, a_:c_] = PAN[b_:d__, a_:c_]
    PAN[b_:d__, a_:c_] = np.clip(q_ @ f32((.3, .4, .3)) * .16, 0, 255)[..., None] * f32((1.2, 1., .8))
BLP = cv2.GaussianBlur(cv2.resize(lin(cv2.imread(f'{HENT}/h/hansaplatz.jpg')), (512, 256), interpolation=cv2.INTER_AREA), (0, 0), 9)[..., ::-1].copy()
MAANE = lin(cv2.cvtColor(cv2.imread(f'{HENT}/moon_087a.jpg'), cv2.COLOR_BGR2GRAY))
def _md():
    n = 512; y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j].astype(f32); r2 = x * x + y * y; z = np.sqrt(np.clip(1 - r2, 0, 1)); la, lo = np.arcsin(np.clip(-y, -1, 1)), np.arctan2(x, z); h, w = MAANE.shape; I = cv2.remap(MAANE, ((lo / (2 * np.pi) + .5) * w).astype(f32), ((.5 - la / np.pi) * h).astype(f32), cv2.INTER_LINEAR); a = np.clip((1 - np.sqrt(r2)) * n / 4, 0, 1); return np.clip(I * 2.6, .12, 1.35) * (.72 + .28 * z) * a, a
MD, MA = _md(); MEL, MAZ, MR = math.radians(47.2), math.radians(-13.5), math.radians(4.5); m3 = f32((math.sin(MAZ) * math.cos(MEL), math.sin(MEL), math.cos(MAZ) * math.cos(MEL))); e1 = np.cross((0, 1, 0), m3); e1 /= np.linalg.norm(e1); e2 = np.cross(m3, e1)
SKY = stoej(1024, 512, 120, 31, 5)
# pyttens form (verden): en skål + ujævn asfalt
_y, _x = np.mgrid[0:GH, 0:GW].astype(f32); _X, _Z = _x * CEL + XW[0], _y * CEL + ZW[0]
_D = cv2.remap(ASF['disp'][2], ((_X / TX % 1) * 1024).astype(f32), ((_Z / TX % 1) * 1024).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(f32) / 255
SKAAL = np.hypot((_X + .03) / .50, (_Z - .735) / .47) ** 2 + .75 * (stoej(GW, GH, 150, 8, 4) - .5) + .30 * (_D - .5)
PYT = np.clip((1.0 - SKAAL) / .035, 0, 1).astype(f32); VAAD = np.clip((1.75 - SKAAL) / .75, 0, 1).astype(f32); INDE = np.clip((cv2.GaussianBlur(PYT, (0, 0), 5) - .62) / .36, 0, 1)
TEL = (.125, .395, 17.)        # telefonens plads på asfalten (x, z, grader)
def _dr():
    D = []; r = np.random.default_rng(4)
    for i, s in enumerate(SLAG): x, z = gulv(470, 800) if i % 2 else gulv(60, 820); D.append((s, *verd(x + r.normal(0, .008), z + r.normal(0, .01)), 9, .050 if s < 2.5 else .024))
    for t0, l in ((3.41, .42), (3.87, .24), (4.42, .42), (4.93, .20)):          # telefonen brummer i vandkanten: ringe i vandet
        for k in range(int(l * 150)): D.append((t0 - START + k / 150, *verd(TEL[0] - .05, TEL[1] + .085), 5, .021 * math.sin(2 * math.pi * 6.2 * k / 150) * min(1, k / 10)))
    for k in range(24): D.append((r.uniform(0, SEK), *verd(r.uniform(-.34, .34), r.uniform(.42, 1.3)), 4, .02))
    return D
def gulv(x, y):
    """stedet på asfalten (x, z) under billedets punkt (x, y)"""
    px, py = (x - 540) / F, -(y - 960) / F; sp, cp = math.sin(PI_), math.cos(PI_); d = np.array([px, py * cp - sp, py * sp + cp]); s_ = HO / -d[1]; return d[0] * s_, d[2] * s_
def bag(rute): return vand('s4', GW, GH, SEK, _dr(), PYT, fart=.20, brems=.9935, trin=5, skala=1, forvarm=1.5, rute=rute)
def _skaerm(t):
    """D1mas pressefoto fylder skærmen, som når en kontakt med billede ringer"""
    b, h = 640, 1384; S = skia.Surface(b, h); c = S.getCanvas(); c.clear(0xFF020305)
    if t < 3.41 - START: return S.makeImageSnapshot()
    I = cv2.cvtColor(cv2.imread(R + '/rap/d1ma/foto-01.jpg'), cv2.COLOR_BGR2RGBA); I = np.clip(I.astype(f32) * f32((1.9, 1.9, 1.9, 1)), 0, 255).astype(np.uint8); n = I.shape[0]; im = skia.Image.fromarray(I.copy(), colorType=skia.kRGBA_8888_ColorType); s = h * .98 / n; c.drawImageRect(im, skia.Rect.MakeXYWH(b / 2 - n * s * .47, h * .06, n * s, n * s), skia.SamplingOptions(skia.FilterMode.kLinear), None)
    c.drawRect(skia.Rect.MakeWH(b, h), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [0x99000000, 0x00000000, 0x00000000, 0xCC000000], [0, .28, .62, 1])))
    w = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); f = skia.Font(_tf('inter-900'), 118); c.drawString('D1ma', b / 2 - f.measureText('D1ma') / 2, 262, f, w); f = skia.Font(_tf('inter-600'), 38); c.drawString('mobil', b / 2 - f.measureText('mobil') / 2, 148, f, skia.Paint(AntiAlias=True, Color=0xCCFFFFFF))
    p = 1 + .07 * math.sin(t * 13)
    for x, fv, v in ((150, 0xFFFF3B30, 135), (490, 0xFF34C759, 0)):
        c.save(); c.translate(x, 1180); c.scale(p, p) if v == 0 else None; c.drawCircle(0, 0, 68, skia.Paint(AntiAlias=True, Color=fv)); c.rotate(v); q = skia.Path(); q.moveTo(-28, -20); q.cubicTo(-22, 14, 8, 34, 28, 30); q.lineTo(31, 17); q.lineTo(17, 8); q.lineTo(9, 13); q.cubicTo(-2, 8, -9, 0, -12, -9); q.lineTo(-6, -16); q.lineTo(-13, -31); q.lineTo(-26, -30); q.close(); c.drawPath(q, w); c.restore()
    return S.makeImageSnapshot()
def _telefon(t):
    """(billede lineært, alfa, skærmens lys): telefonen set lige oppefra"""
    w, h = 640, 1240; S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0); im = _skaerm(t); x, y, b, hh = 22, 22, w - 44, h - 44; r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, b, hh), 96, 96); c.drawRRect(r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 0), (w, h)], [0xFF5B616C, 0xFF23262C, 0xFF7A828F, 0xFF1B1D22], [0, .3, .62, 1]))); r2 = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 9, y + 9, b - 18, hh - 18), 88, 88); c.drawRRect(r2, skia.Paint(AntiAlias=True, Color=0xFF050608)); r3 = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 22, y + 22, b - 44, hh - 44), 74, 74); c.save(); c.clipRRect(r3, True); c.drawImageRect(im, skia.Rect.MakeXYWH(x + 22, y + 22, b - 44, hh - 44), skia.SamplingOptions(skia.FilterMode.kLinear), None); c.restore(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(w / 2 - 92, y + 44, 184, 50), 25, 25), skia.Paint(AntiAlias=True, Color=0xFF000000))
    a = _rgba(S); m = np.zeros((h, w), f32); cv2.rectangle(m, (x + 24, y + 24), (x + b - 24, y + hh - 24), 1., -1); return np.power(a[..., :3], 2.2), a[..., 3], m
@functools.lru_cache(2)
def _tb(k): return _telefon(2. if k == 0 else 3.41 + k / 30.)
def frame(t, V):
    i = min(int(round(t * FPS)), len(V) - 1); u = np.asarray(V[i], f32); dr = d_(t, 0, SEK); cx, cz, h0 = -.012 + .024 * dr + .0015 * math.sin(2.1 * t), -.015 + .06 * blod(dr), HO - .018 * blod(dr) + .0012 * math.sin(3.3 * t)
    X, Y = gitter(); px, py = (X - 540) / F, -(Y - 960) / F; sp, cp = math.sin(PI_), math.cos(PI_); d = np.stack([px, py * cp - sp, py * sp + cp], 2); d /= np.linalg.norm(d, axis=2, keepdims=True); s = h0 / -d[..., 1]; Px, Pz = cx + d[..., 0] * s, cz + d[..., 2] * s
    gx, gz = ((Px - XW[0]) / CEL).astype(f32), ((Pz - ZW[0]) / CEL).astype(f32); re = lambda A: cv2.remap(A, gx, gz, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    pyt, vaad = re(PYT), re(VAAD); ub = cv2.GaussianBlur(u, (0, 0), .9); hx_, hz_ = re(cv2.Sobel(ub, cv2.CV_32F, 1, 0, ksize=3) / 8 * INDE), re(cv2.Sobel(ub, cv2.CV_32F, 0, 1, ksize=3) / 8 * INDE)
    # asfalten: tre størrelser, så den ikke flimrer langt væk
    tu, tv = Px / TX % 1, Pz / TX % 1; lv = np.clip(np.log2(np.maximum(s / F * 4096 / TX, 1e-3)) + .3, 0, 2.99)
    def tex(n):
        O = 0
        for k in range(4):
            v = np.clip(1 - np.abs(lv - k), 0, 1)
            if v.max() <= 0: continue
            I = ASF[n][k]; q = I.shape[0]; A = cv2.remap(I, (tu * q).astype(f32), (tv * q).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(f32); O = O + A * (v[..., None] if A.ndim == 3 else v)
        return O
    fa = np.power(tex('diff')[..., ::-1] / 255, 2.2) * (1 - .55 * vaad[..., None]); n = tex('nor')[..., ::-1] / 127.5 - 1; bu = 1.05 - .35 * vaad; N = np.stack([n[..., 0] * bu, np.maximum(n[..., 2], .2), n[..., 1] * bu], 2); N /= np.linalg.norm(N, axis=2, keepdims=True); V_ = -d
    ma = mix(.34, 1., blod(d_(t, 1.61 - START - .10, 1.61 - START + .22))) * (1 + .10 * slag(t, SLAG, 5)); vk = blod(d_(t, 4.93 - START, 4.93 - START + .10)); tl = d_(t, 3.41 - START, 3.41 - START + .06)
    # månelys på våde sten
    hv = V_ + m3; hv /= np.linalg.norm(hv, axis=2, keepdims=True); nh = np.clip((N * hv).sum(2), 0, 1); al = .30 - .17 * vaad; D = al ** 2 / (np.pi * ((nh * nh) * (al ** 2 - 1) + 1) ** 2); nl = np.clip(N @ m3, 0, 1); C = f32((.62, .78, 1.)); O = fa * (nl[..., None] * .16 * C * ma + f32((.010, .013, .020))) + (np.minimum(D, 12) * nl * .062 * (.25 + .75 * vaad))[..., None] * C * ma
    rr = d - 2 * (d * N).sum(2)[..., None] * N; az = np.arctan2(rr[..., 0], rr[..., 2]) + AZ; el = np.arctan2(np.maximum(rr[..., 1], .02), np.hypot(rr[..., 0], rr[..., 2])); O += cv2.remap(BLP, ((az / (2 * np.pi) + .5) % 1 * 512).astype(f32), ((.5 - el / np.pi) * 256).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP) * (.09 + .30 * vaad)[..., None] * f32((.62, .72, .95)) * (.05 + .95 * (1 - np.clip(V_[..., 1], 0, 1)) ** 2)[..., None]
    # telefonens lys på asfalten
    if tl > 0: qx, qz = Px - TEL[0], Pz - TEL[1]; r2 = qx * qx + qz * qz + .05 ** 2; ld = np.stack([-qx, np.full_like(qx, .05), -qz], 2) / np.sqrt(r2)[..., None]; k = np.clip((N * ld).sum(2), 0, 1) * .05 ** 2 / r2; O += (fa * 2.4 + .05) * (k * tl * (1 + .25 * math.sin(t * 13)))[..., None] * f32((.45, .72, 1.)) * 2.2
    # pytten: spejlingen
    
    # husene står næsten stille i vandet, månen danser
    def spejl(k): Nw = np.stack([-hx_ * k, np.ones_like(hx_), -hz_ * k], 2); Nw /= np.linalg.norm(Nw, axis=2, keepdims=True); dn = (d * Nw).sum(2); return d - 2 * dn[..., None] * Nw, dn
    vink = lambda q: (np.arctan2(q[..., 0], q[..., 2]), np.arctan2(np.maximum(q[..., 1], .01), np.hypot(q[..., 0], q[..., 2])))
    az, el = vink(spejl(.36)[0]); q, dn = spejl(.62); u_, v_ = (((az + AZ) / (2 * np.pi) + .5) % 1 * 8192).astype(f32), ((.5 - el / np.pi) * 4096 - PY0).astype(f32)
    E = np.power(cv2.remap(PAN, u_, v_, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32)[..., ::-1] / 255, 2.2); g = E.max(2); vin = np.clip((g - .42) / .3, 0, 1); hu = np.clip((E[..., 0] - E[..., 2]) * 3, 0, 1); E = mix(E, (E @ f32((.3, .59, .11)))[..., None], .72) * f32((.50, .68, 1.)) * .62 * (1 - vin)[..., None] + E * f32((1.5, 1.05, .62)) * vin[..., None] * 1.15
    az, el = vink(q); himmel = np.clip((el - math.radians(34)) / math.radians(8), 0, 1); ca = np.clip(q @ m3, -1, 1); vi = np.arccos(ca); sk = cv2.remap(SKY, ((az * 180 + 512 + t * 5) % 1023).astype(f32), (np.clip(el * 260, 0, 511)).astype(f32), cv2.INTER_LINEAR); halo = np.exp(-vi / math.radians(5.)) * .42 + np.exp(-vi / math.radians(15)) * .17; E += (halo * (.30 + 1.15 * sk ** 1.5) * ma + .012 * himmel)[..., None] * f32((.55, .74, 1.))
    U, W_ = (q @ e1.astype(f32)) / np.maximum(ca, .1) / math.tan(MR), (q @ e2.astype(f32)) / np.maximum(ca, .1) / math.tan(MR); I_ = cv2.remap(MD, ((U + 1) * 256).astype(f32), ((1 - W_) * 256).astype(f32), cv2.INTER_LINEAR, borderValue=0); A_ = cv2.remap(MA, ((U + 1) * 256).astype(f32), ((1 - W_) * 256).astype(f32), cv2.INTER_LINEAR, borderValue=0); sky_ = np.clip(1.25 - 1.1 * np.clip(sk - .62, 0, 1), .3, 1); E = E * (1 - A_[..., None] * .9) + (I_ * 2.9 * ma * sky_)[..., None] * f32((.86, .94, 1.))
    if vk > 0: w_ = np.power(cv2.remap(VLYS, u_, v_, cv2.INTER_LINEAR).astype(f32)[..., ::-1] / 255, 2.2); g_ = np.exp(-(((u_ - 3486) / 95) ** 2 + ((v_ - 1094 + PY0) / 105) ** 2)); E = E * (1 + (2.6 * vk * g_)[..., None] * f32((1., .62, .25))) + (w_ * 5.2 * f32((1.2, .82, .42)) + (g_ * .045)[..., None] * f32((1., .6, .25))) * vk
    fr = .30 + .70 * (1 - np.clip(-dn, 0, 1)) ** 3; bun = fa * .10 * f32((.5, .7, 1.)); Vv = E * (fr * 1.65)[..., None] + bun; kant = np.clip(pyt * (1 - pyt) * 4, 0, 1); O = O * (1 - pyt[..., None]) + Vv * pyt[..., None] 
    # telefonen lægges ned på asfalten
    I, a, m = _tb(0 if tl <= 0 else 1 + int((t - 3.41 + START) * 30) % 14); br = 0 if tl <= 0 else .0011 * math.sin(t * 160) * (1 if any(0 <= t + START - z < .42 for z in (3.41, 3.87, 4.42, 4.93)) else .1); b_, h_ = .104, .104 * 1240 / 640; w = math.radians(TEL[2] + br * 420); K = []
    for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1)): x, z = TEL[0] + br + (sx * b_ / 2) * math.cos(w) + (sz * h_ / 2) * math.sin(w) - cx, TEL[1] - (sx * b_ / 2) * math.sin(w) + (sz * h_ / 2) * math.cos(w) - cz; y = .009 - h0; vx, vy, vz = x, y * cp + z * sp, -y * sp + z * cp; K.append((540 + F * vx / vz, 960 - F * vy / vz))
    M = cv2.getPerspectiveTransform(f32(((0, 0), (640, 0), (640, 1240), (0, 1240))), f32(K)); A = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_AREA); sh = cv2.warpAffine(A, f32([[1, 0, -5], [0, 1, 15]]), (W, H)); O *= (1 - .80 * bloed(sh, 9))[..., None]; Q = cv2.warpPerspective(I, M, (W, H), flags=cv2.INTER_AREA); Mk = cv2.warpPerspective(m, M, (W, H), flags=cv2.INTER_AREA); rf = np.exp(-(((Y - np.mean([k_[1] for k_ in K])) - (X - np.mean([k_[0] for k_ in K])) * .9 + 60) / 34) ** 2) * .035 * ma
    Q = Q * (Mk * (1.55 if tl > 0 else 0) + (1 - Mk) * (.16 * ma + .16 * tl))[..., None] + (rf * Mk + .004)[..., None] * C; O = O * (1 - A[..., None]) + Q * A[..., None]
    return O
def billede(t, V, ren=False):
    L = frame(t, V); I = fremkald(L, t, eks=1.55, gloed=.16, graense=.8, korn=.030, vig=.85, tone=((0, .004, .016), (0, 0, 0)))
    if ren: return I
    I = skrift(I, L_, t); vandmaerke(I); maerkat(I, POV, t, 4.); return nummer(I, NR, TITEL, t)

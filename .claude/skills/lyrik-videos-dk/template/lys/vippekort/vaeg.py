"""slutvaeggen: alle kortene paa ét bord. Hvert lille kort har seks sider: farver, sort-hvid, FAKE/DET, LIKE/FØLG/SKRIV, farver igen"""
from scener import *
PB, PH = 262, 466; DX, DY = 284, 490; RK = [-174, 316, 806, 1296, 1786]; SO = [-28, 256, 540, 824, 1108]; MB, MH, MR = 300, 533, 42
NAVNE = [['hund', 'oje', 'knae', 'grin', 'barn'], ['kage', 'troede', 'hund', 'maske', 'kompas'], ['knae', 'fest', 'facade', 'oje', 'troede'], ['grin', 'barn', 'cover', 'kage', 'fest'], ['facade', 'kompas', 'maske', 'knae', 'hund']]
FS = dict(maske=(1, 2), kage=(1, 0), gennem=(1, 2)); SENNEP, ROSA, GROEN = (.58, .31, .035), (.38, .10, .09), (.035, .13, .125)
def _ikon(c, n, x, y, s, p):
    c.save(); c.translate(x, y); c.scale(s, s)
    if n == 'hjerte': q = skia.Path(); q.moveTo(0, 38); q.cubicTo(-62, -4, -44, -48, -16, -42); q.cubicTo(-6, -40, 0, -30, 0, -24); q.cubicTo(0, -30, 6, -40, 16, -42); q.cubicTo(44, -48, 62, -4, 0, 38); c.drawPath(q, p)
    if n == 'plus': c.drawRoundRect(skia.Rect.MakeXYWH(-9, -40, 18, 80), 5, 5, p); c.drawRoundRect(skia.Rect.MakeXYWH(-40, -9, 80, 18), 5, 5, p)
    if n == 'boble': q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-46, -38, 92, 62), 18, 18); q.moveTo(-26, 18); q.lineTo(-30, 46); q.lineTo(2, 20); q.close(); c.drawPath(q, p)
    c.restore()
def _raekke(ord_, under, bund, blaek, ikon=None, st=330):
    """et billede paa tvaers af hele vaeggen (W x PH), som kortene deler mellem sig"""
    o = skia.Surface(W + 200, PH); c = o.getCanvas(); c.clear(skia.Color4f(*[v ** (1 / 2.2) for v in bund], 1)); p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*[v ** (1 / 2.2) for v in blaek], 1)); f = skia.Font(lys._tf('anton'), st); b = f.measureText(ord_); ib = 230 if ikon else 0; s = min(1, 800 / (b + ib)); f = skia.Font(lys._tf('anton'), st * s); b *= s; ib *= s; x = 100 + 540 - (b + ib) / 2; g = PH / 2 + KAP * st * s / 2 - ((92 if ord_ == 'SKRIV' else 26) if under else 0)
    if ikon: _ikon(c, ikon, x + 82 * s, g - KAP * st * s / 2, 1.9 * s, p)
    c.drawString(ord_, x + ib, g, f, p)
    if under: u = skia.Font(lys._tf('anton'), 74); c.drawString(under, 640 - u.measureText(under) / 2, g + 92, u, p)
    return lin(o.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3])
def lille(n):
    """den lille udgave af et korts to sider, gemt paa disken"""
    k, o = f'{S}b/kt/{n}.npy', f'{S}b/kt/{n}_s.npy'
    if os.path.exists(k) and os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(k): return np.load(o)
    K = np.load(k, mmap_mode='r') if os.path.exists(k) else hent(n).im; a, b = FS.get(n, (0, 1)); a, b = min(a, len(K) - 1), min(b, len(K) - 1); r = np.stack([cv2.resize(np.array(K[i], f32), (MB, MH), interpolation=cv2.INTER_AREA) for i in (a, b)])
    if os.path.exists(k): np.save(f'{o}.{os.getpid()}.npy', r); os.replace(f'{o}.{os.getpid()}.npy', o)
    return r
@functools.lru_cache(1)
def kortene():
    f = S + 'b/kt/vaeg.npy'; R1 = {1: _raekke('FAKE', '', (.012, .012, .013), tuple(GUL)), 2: _raekke('DET', '', (.012, .012, .013), tuple(HVID)), 3: _raekke('JONATHAN', '', (.012, .012, .013), tuple(HVID))}; R2 = {1: _raekke('LIKE', 'HVIS DEN RAMTE', SENNEP, (.02, .018, .015), 'hjerte', 250), 2: _raekke('FØLG', 'FOR MERE', ROSA, (.93, .9, .82), 'plus', 250), 3: _raekke('SKRIV', 'HVAD DU SYNES', GROEN, (.93, .9, .82), 'boble', 250)}; O = {}
    smaa = {n: lille(n) for n in {q for r in NAVNE for q in r}}
    for i, r in enumerate(NAVNE):
        for j, n in enumerate(r):
            A, B = smaa[n]; u = lambda R: cv2.resize(cv2.copyMakeBorder(R, 0, 0, 300, 300, cv2.BORDER_REPLICATE)[:, SO[j] - DX // 2 + 400:SO[j] + DX // 2 + 400], (MB, MH), interpolation=cv2.INTER_CUBIC)
            C = u(R1[i]) if R1.get(i) is not None else B; D = u(R2[i]) if i in R2 else B; O[i, j] = Kort([A, B, C, D, A], ril=MR)
    return O
@functools.lru_cache(1)
def bord():
    M = Mat('velour_velvet', 1.6); M.farve = np.repeat((M.farve @ GR)[..., None], 3, 2) * f32((.34, .33, .33)); return flade(M, [Lampe(300, 300, 1100, (1, .97, .9), .55, 1300)], rum=(.03, .03, .033), blank=.3)
@functools.lru_cache(64)
def smaa_ord(): return None
def side(i, j, t):
    """hvilken side viser kortet i raekke i, soejle j"""
    d = .035 * abs(j - 2) + .05 * abs(i - 2); hop = [(48.82 + d, 1, .3)]
    if i == 1: hop = [(48.82 + d, 2, .3), (52.07 + .05 * j, 3, .28)]
    elif i == 2: hop = [(48.90 + d, 1, .25), (49.32 + .03 * j, 2, .28), (52.51 + .05 * j, 3, .28)]
    elif i == 3: hop += [(49.72 + d, 0, .25), (50.62 + d, 1, .25), (51.30 + .04 * j, 2, .28), (52.97 + .05 * j, 3, .28)]
    else: hop += [(49.72 + d, 0, .25), (50.62 + d, 1, .25), (51.30 + d, 0, .25), (51.77 + d, 1, .25)]
    hop += [(54.75 + .04 * abs(j - 1) + .05 * abs(i - 2), 4, .30)]; return fase(t, hop, 0.)
def s13(t):
    """kameraet traekker sig ud fra facaden til hele bordet, og dykker til sidst ned i festen igen"""
    O = kortene(); Z0 = KB / PB; k = blod(d_(t, 47.40, 48.86)); k2 = d_(t, 54.95, TOT); k2 = k2 * k2 * (3 - 2 * k2); LZ = math.log(Z0); z = math.exp(LZ * ((1 - k) + k2)) * (1 + .018 * math.sin(math.pi * d_(t, 48.86, 55.3)))
    if t < 52: fx, fy = 540, 806
    else: fx, fy = 256, 806
    w = (1 - 1 / z) / (1 - 1 / Z0); cx, cy = 540 + (fx - 540) * w, 960 + (fy - 960) * w; X, Y = gitter(); B = bord()
    if z > 1.01: B = cv2.warpAffine(B, f32([[min(z, 1.6), 0, 540 * (1 - min(z, 1.6))], [0, min(z, 1.6), 960 * (1 - min(z, 1.6))]]), (W, H))
    L = B.copy(); g0 = s12(t) if t < 52 else s1(t - TOT); lampe = (330 + sving(t, 4, 420), 620, 1500); m = z / Z0
    for (i, j), K in O.items():
        x, y = 540 + z * (SO[j] - cx), 960 + z * (RK[i] - cy)
        if x < -z * PB or x > W + z * PB or y < -z * PH or y > H + z * PH: continue
        f = side(i, j, t); hoved = (i, j) == ((2, 2) if t < 52 else (2, 1)); stor = hoved and z > 1.35; q = vink(f, 7.) + sving(t, 9, 1.1)
        lp, gl = lampe, .9 - .42 * kl((z - 1) / .25)
        if hoved: e = kl((z - 1) / 1.6); gl = mix(gl, g0['glans'], e); lp = tuple(mix(a_, b_, e) for a_, b_ in zip(lampe, g0['lampe'])); q = mix(q, g0['ry'], e); rx, rz = g0['rx'] * e, g0['rz'] * e; x += g0['x'] * e * m; y += g0['y'] * e * m; zz = mix(1, g0['z'], e)
        else: rx = rz = 0.; zz = 1.
        zz *= 1 + .05 * math.sin(math.pi * kl((f % 1)))
        if stor: Q, ff, M = g0['K'], (g0['f'] if t < 52 else 0. if f > 3.5 else min(f, 1.)), hjem(q, rx, rz, m * zz, x - 540, y - 960)
        else: Q, ff, M = K, f, hjem(q, rx, rz, z * PB / MB * zz, x - 540, y - 960, kb=MB, kh=MH)
        skyg(L, Q, M, 10 * z, 16 * z, 16 * z, .55); tegn(L, Q, ff, vip_af_(M, *(Q.im.shape[1:3])), M=M, lampe=lp, kant=46 if stor else 11, par=46. if stor else 0., glans=gl, T=g0['T'] if stor and t < 52 else None)
    return fart(L, t, fx, fy, Z0)
def zoom_ved(t, LZ):
    k2 = d_(t, 54.95, TOT); return LZ * ((1 - blod(d_(t, 47.40, 48.86))) + k2 * k2 * (3 - 2 * k2))
def fart(L, t, fx, fy, Z0):
    """bevaegelsesslaering, mens kameraet koerer ud og ind: ellers flimrer rillerne"""
    LZ = math.log(Z0); v = abs(zoom_ved(min(t + 1 / 60, TOT), LZ) - zoom_ved(t - 1 / 60, LZ)) * (.6 if t < 52 else 1.5)
    if v < .006: return L
    c = 1 / (1 - 1 / Z0); X, Y = 540 + (fx - 540) * c, 960 + (fy - 960) * c; n = 7; R = np.zeros_like(L)
    for i in range(n): q = math.exp(v * (i / (n - 1) - .5)); R += cv2.warpAffine(L, f32([[q, 0, X * (1 - q)], [0, q, Y * (1 - q)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return R / n
def vip_af_(M, h, b):
    P = cv2.perspectiveTransform(f32([[[0, 0], [b, 0], [b, h], [0, h]]]), M)[0]; h1, h2 = abs(P[3, 1] - P[0, 1]), abs(P[2, 1] - P[1, 1]); z = (h1 + h2) / 2 / h; q = (h2 - h1) / max(h1 + h2, 1e-6) * 2; return -math.degrees(math.asin(kl(q * FOK / (b * max(z, .05)), -1, 1)))

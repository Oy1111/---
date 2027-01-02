"""fake det. som ét vippekort. Hver scene giver et 'greb': hvilket kort, hvilken side (f) og hvordan det holdes"""
from kort import *
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; TOT = 1688 / 30; SL = TOT / 120          # 120 slag
SIDER = dict(gennem='HGH', maske='HGH', kage='HGG')          # G = den falske side (gul skrift), H = den aegte (hvid)
@functools.lru_cache(5)
def hent(n):
    if os.environ.get('STUB') and not os.path.exists(f'{S}b/kt/{n}.npy'): n = ('fest', 'troede', 'cover', 'ur')[sum(map(ord, n)) % 4]
    K = Kort.__new__(Kort); K.im = np.load(f'{S}b/kt/{n}.npy').astype(f32); d = np.load(f'{S}b/kt/{n}_d.npy').astype(f32); K.n = len(K.im); K.dy = d if len(d) == K.n else np.stack([d[min(i, len(d) - 1)] for i in range(K.n)]); K.ril = RIL; K.farver = np.stack([GUL if q == 'G' else HVID for q in SIDER.get(n, 'GH')]).astype(f32); K.bas = None; return K
def spr(k): k = kl(k); return blod(k) + .10 * math.sin(math.pi * k) * k                                       # en anelse for langt og tilbage
def fase(t, hop, f0=0.):
    """hop = [(tid, side, varighed)]: kortet vippes til siden paa ordet"""
    v = f0
    for h in hop:
        T0, m = h[:2]; d = h[2] if len(h) > 2 else .22
        if t >= T0 - .3 * d: v = mix(v, m, spr((t - T0 + .3 * d) / d))
    return v
def vink(f, a=6.5):
    """drejningen, der hoerer til siden"""
    q = f % 2; q = q if q <= 1 else 2 - q; return -a + 2 * a * q
def puls(t): u = (t / SL) % 1; return math.exp(-5 * u)
def sving(t, n, a): return a * math.sin(2 * math.pi * n * t / TOT)                                            # langsom bevaegelse, der gaar op i filmens laengde
def greb(K, f, t, T=None, a=6.5, z=1., x=0., y=0., ry=0., rx=0., rz=0., cx=.5, cy=.5, lampe=None, **k):
    r = vink(f, a) + sving(t, 9, 1.1) + ry; h = abs(f - round(f)) * 2; y += (z - 1) * 640; k.setdefault('glans', .40 + .62 * h); ly = 620 + sving(t, 11, 260) + 700 * (f % 1) * (1 if f < K.n - 1 else 0); return dict(K=K, f=f, T=T, ry=r, rx=rx + sving(t, 7, .9), rz=rz + sving(t, 5, .35), z=z * (1 + .010 * puls(t)), x=x, y=y, cx=cx, cy=cy, lampe=lampe or (330 + sving(t, 4, 420), ly, 1500), **k)
def laegkort(L, g, **m):
    """tegn kortet; m laegger til drejning, stoerrelse og plads"""
    g = dict(g); sk = m.pop('skygge', None)
    for n in ('ry', 'rx', 'rz', 'x', 'y'): g[n] += m.pop(n, 0.)
    g['z'] *= m.pop('z', 1.); g.update(m); M = hjem(g.pop('ry'), g.pop('rx'), g.pop('rz'), g.pop('z'), g.pop('x'), g.pop('y'), g.pop('cx'), g.pop('cy')); K, f, T = g.pop('K'), g.pop('f'), g.pop('T'); a = math.degrees(math.atan2(M[2, 0] * FOK * KB / KB, 1)) if 0 else vip_af(M)
    return tegn(L, K, f, a, M=M, T=T, skygge=sk, **g)
def vip_af(M):
    """drejningen om den lodrette akse, laest af formen (forholdet mellem kanterne)"""
    P = cv2.perspectiveTransform(f32([[[0, 0], [KB, 0], [KB, KH], [0, KH]]]), M)[0]; h1, h2 = abs(P[3, 1] - P[0, 1]), abs(P[2, 1] - P[1, 1]); z = (h1 + h2) / 2 / KH; q = (h2 - h1) / max(h1 + h2, 1e-6) * 2; return -math.degrees(math.asin(kl(q * FOK / (KB * max(z, .05)) , -1, 1)))
# tekstens pladser i kortet
SIDST = [0.]
def toer(T, t, smaa, stor, til, y=395, st=124, st2=330, luft=34, **k):
    """en lille linje og ét kaempe ord under den. Den naeste linje venter, til den foer er vaek"""
    if T is not SIDST[0]: SIDST[:] = [T, -9.]
    fra = max((smaa or stor)[0][1] - .22, SIDST[1] + .08); SIDST[1] = til
    if smaa: linje(T, t, smaa, y, st, til, max=940, fra=fra, falm=.09)
    if stor:
        b = sum(bredde(o, st2) for o, _ in stor) + st2 * .2 * (len(stor) - 1); s = st2 * min(1, 950 / b); luft += .17 * s * any('Å' in o for o, _ in stor); linje(T, t, stor, y + luft + KAP * s, s, til, mellem=.2, fra=fra, falm=.09)
    return T
# ---------------------------------------------------------------- 1: alle er væk
def s1(t):
    f = fase(t, [(1.01, 1), (3.39, 0, .2), (4.52, 1, .24), (5.63, .55, .18), (5.86, 1, .18), (6.56, .42, .2), (6.85, 1, .2), (7.5, .5, .16), (7.7, 1, .16)]); T = nyt()
    toer(T, t, [('ALLE', .33), ('ER', .83)], [('VÆK', 1.01)], 1.37, st2=400)
    toer(T, t, [('OG', 1.42), ('DU', 1.65), ('STÅR', 1.89), ('HELT', 2.32)], [('ALENE', 2.77)], 3.24)
    linje(T, t, [('TILBAGE', 3.39)], 560, 270, 7.55); linje(T, t, [('TILBAGE', 4.52)], 850, 270, 7.55, svag=0.)
    k = blod(d_(t, 1.7, 3.2)) * (1 - blod(d_(t, 3.3, 3.55))) + 1.0 * blod(d_(t, 4.6, 7.9)); return greb(hent('fest'), f, t, T, z=1 + .13 * k)
# ---------------------------------------------------------------- 2: for gammel
def s2(t):
    f = fase(t, [(9.44, 1), (10.58, 0, .22), (11.13, 1, .2), (11.38, .74, .16), (11.59, 1, .16)]); T = nyt()
    toer(T, t, [('MÅSKE', 8.25), ('DU', 8.78), ('LIDT', 8.98), ('FOR', 9.19)], [('GAMMEL', 9.44)], 9.86)
    toer(T, t, [('TIL', 9.99), ('AT', 10.23), ('OPFØRE', 10.45), ('DIG', 10.91)], [('SÅDAN', 11.13), ('HER', 11.59)], 12.1)
    r = math.sin(20 * (t - 11.1)) * 1.3 * d_(t, 11.1, 11.2) * (1 - d_(t, 11.75, 11.95)); return greb(hent('barn'), f, t, T, z=1.0 + .05 * blod(d_(t, 9.4, 10)) + .05 * d_(t, 11.1, 11.9), rz=r)
# ---------------------------------------------------------------- 5: troede det var godt nok
def s5(t):
    f = fase(t, [(20.50, 1, .26)]); T = nyt(); toer(T, t, [('TROEDE', 19.52), ('DET', 20.03), ('VAR', 20.21)], [('GODT', 20.50), ('NOK', 21.00)], 21.55, y=330, st2=300); return greb(hent('troede'), f, t, T, z=1 + .05 * d_(t, 19.4, 21.8))
def jag(T, t, raab, st=150):
    """de smaa raab bagefter: [(ÅH, tid, x, y)]"""
    for o, q, x, y in raab: linje(T, t, [(o, q)], y, st, q + .62, svag=0., x=x, falm=.12)
    return T
def lap(K, i, x0, y0, x1, y1, fn):
    """ret et udsnit af side i i dette billede: fn(udsnit) -> nyt udsnit"""
    K.im[i, y0:y1, x0:x1] = fn(K.im[i, y0:y1, x0:x1])
# levende ting inde i kortets billeder
def friskt(K, i, x0, y0, x1, y1):
    """udsnittet af side i, som det var, da kortet blev lavet"""
    K.bas = K.im.copy() if K.bas is None else K.bas; return K.bas[i, y0:y1, x0:x1].copy()
def draabe(K, i, t, vej, T0, varig=.70, r=27, spor=True):
    """en taare loeber ned ad vej = [(x, y), ...] i kortets maal: den bryder lyset som en lille linse"""
    V = np.float32(vej); x0, y0 = (V.min(0) - 70).astype(int); x1, y1 = (V.max(0) + 110).astype(int); B = friskt(K, i, x0, y0, x1, y1)
    for q in T0:
        u = (t - q) / varig
        if not 0 <= u <= 1.25: continue
        e = min(1, u); e = e * e * (3 - 2 * e) * .55 + e * e * .45; s = e * (len(V) - 1); j = min(int(s), len(V) - 2); cx, cy = V[j] * (1 - s + j) + V[j + 1] * (s - j); al = 1 - d_(u, 1.0, 1.25); R = r * (.7 + .3 * min(1, u * 5)); X, Y = np.meshgrid(np.arange(x0, x1, dtype=f32) - cx, np.arange(y0, y1, dtype=f32) - cy)
        w = np.where(Y < 0, 1 + np.clip(-Y / (2.3 * R), 0, .92) * .9, 1.); d = np.sqrt((X * w) ** 2 + (np.where(Y < 0, Y * .46, Y)) ** 2) / R; m = (np.clip((1 - d) * R * .5 + .5, 0, 1) * al)[..., None]
        L = cv2.remap(B.astype(f32), f32(X + cx - x0 - 1.5 * X), f32(Y + cy - y0 - 1.3 * Y), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * (.72 + .5 * np.clip(Y / R, -1, 1))[..., None] + .07; L += 1.5 * np.exp(-((X + .34 * R) ** 2 + (Y + .40 * R) ** 2) / (.15 * R) ** 2)[..., None] + .30 * np.exp(-((X - .2 * R) ** 2 + (Y - .55 * R) ** 2) / (.3 * R) ** 2)[..., None]
        sk = np.clip(1.25 - np.hypot(X - 4, Y - 8) / R, 0, 1)[..., None] * .35 * al; B = B * (1 - sk * (1 - m)); B = B * (1 - m) + L * m
    K.im[i, y0:y1, x0:x1] = B
@functools.lru_cache(2)
def _regn(k):
    r = np.random.default_rng(40 + k); A = np.zeros((KH, KB), f32)
    for _ in range((150, 70)[k]):
        x, y, l = r.uniform(0, KB), r.uniform(0, KH), r.uniform(*((60, 120), (130, 240))[k]); a = float(r.uniform(.25, 1))
        for o in (-KH, 0, KH): cv2.line(A, (int(x * 8), int((y + o) * 8)), (int((x - .05 * l) * 8), int((y + o + l) * 8)), a, (1, 2)[k], cv2.LINE_AA, 3)
    return cv2.GaussianBlur(A, (3, 3), 0)
def regn(K, t, sider=(0, 1), styrke=.20):
    """regnen falder inde i kortet, i to lag"""
    K.bas = K.im.copy() if K.bas is None else K.bas; R = np.roll(_regn(0), int(t * 2500) % KH, 0) * .6 + np.roll(_regn(1), int(t * 4100) % KH, 0)
    for i in sider: K.im[i] = K.bas[i] + (R * styrke)[..., None] * f32((.92, .96, 1.))
def bobler(K, i, t, x, y0, y1, br, n=16):
    """smaa luftbobler stiger op i et glas (x = midten, y0 = bunden, y1 = vandet)"""
    a, b, c, d = int(x - br - 24), int(y1 - 24), int(x + br + 24), int(y0 + 24); B = friskt(K, i, a, b, c, d); X, Y = np.meshgrid(np.arange(a, c, dtype=f32), np.arange(b, d, dtype=f32)); r = np.random.default_rng(3)
    for q in range(n):
        f, xx, R, v = r.uniform(), r.uniform(-1, 1) * br, r.uniform(5, 13), r.uniform(.5, 1.1); u = (f + t * v) % 1; cx, cy = x + xx + 7 * math.sin(9 * u + q), mix(y0, y1, u); e = np.hypot(X - cx, Y - cy); k = np.exp(-((e - R) / 2.0) ** 2) * .45 + np.exp(-((X - cx + R * .35) ** 2 + (Y - cy + R * .35) ** 2) / (R * .25) ** 2) * .9; B += (k * min(1, 6 * u, 6 * (1 - u)))[..., None]
    K.im[i, b:d, a:c] = B
@functools.lru_cache(1)
def _ur(): a = cv2.imread(S + 'b/hjerte.png', cv2.IMREAD_UNCHANGED).astype(f32) / 255; g = (a[..., 2::-1] @ GR) ** 2.2; return np.ascontiguousarray(np.dstack([g * 1.25, a[..., 3]]).astype(f32))
def hjerte(K, i, t, x=592, y=1560, s=.74):
    """urvaerket, hvor hjertet skulle sidde. Det tikker et hak paa hvert halve slag"""
    k = t / (SL / 2); n = math.floor(k); u = k - n; r = blod(min(1, u * 3.4)); v = 13 * (r if n % 2 else 1 - r) - 8 + 3 * math.exp(-7 * u) * math.sin(30 * u); z = s * (1 + .05 * puls(t)); x0, y0, x1, y1 = 130, 1180, 1060, 2040; B = friskt(K, i, x0, y0, x1, y1); c, q = math.cos(math.radians(v)) * z, math.sin(math.radians(v)) * z
    M = f32([[c, -q, x - x0 - c * 265 + q * 250], [q, c, y - y0 - q * 265 - c * 250]]); U = cv2.warpAffine(_ur(), M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA); m = U[..., 1]; gl = bloed(m, 34); sk = bloed(cv2.warpAffine(m, f32([[1, 0, 10], [0, 1, 16]]), (x1 - x0, y1 - y0)), 9)
    B = B * (1 - .6 * sk)[..., None] + (.10 * gl)[..., None]; K.im[i, y0:y1, x0:x1] = B * (1 - m[..., None]) + U[..., :1] * m[..., None]
# ---------------------------------------------------------------- 3: ansvar
def s3(t):
    f = fase(t, [(13.33, 1)]); T = nyt(); toer(T, t, [('SÅ', 11.97), ('TAG', 12.19), ('DOG', 12.51), ('NOGET', 12.73)], [('ANSVAR', 13.33)], 15.3); jag(T, t, [('ÅH', 14.16, 215, 1100), ('ÅH', 14.33, 215, 1330)]); return greb(hent('hund'), f, t, T, z=1 + .03 * d_(t, 11.8, 13.2) + .035 * blod(d_(t, 13.3, 15.4)))
# ---------------------------------------------------------------- 4: kompasset
KOMP = dict(cx=623, cy=1444, r=345)
def kompasnaal(t):
    a = 16 * math.sin(3.1 * t) + 8 * math.sin(7.7 * t) + 183 * spr(d_(t, 16.86, 17.35)) + 6 * math.sin(31 * t) * d_(t, 17.3, 18.5)
    if t > 18.5: a += 1250 * (t - 18.5) ** 1.15
    return a
def s4(t):
    K = hent('kompas'); K.bas = K.im.copy() if K.bas is None else K.bas; f = fase(t, [(18.58, 1, .2)]); q = KOMP; R = int(q['r'] * 1.05); x0, y0 = q['cx'] - R, q['cy'] - R; a = math.radians(kompasnaal(t)); n = 2 * R
    X, Y = np.meshgrid(np.arange(n, dtype=f32) - R, np.arange(n, dtype=f32) - R); u = X * math.sin(a) - Y * math.cos(a); v = X * math.cos(a) + Y * math.sin(a); l = q['r'] * .80; br = q['r'] * .085 * np.clip(1 - np.abs(u) / l, 0, 1); m = np.clip(br - np.abs(v) + .8, 0, 1) * (np.abs(u) < l); nav = np.clip(q['r'] * .07 - np.hypot(X, Y) + .7, 0, 1)
    sk = bloed(cv2.warpAffine(m, f32([[1, 0, 9], [0, 1, 14]]), (n, n)), 5) * .55
    for i in (0, 1):
        if (i == 0 and f > .98) or (i == 1 and f < .02): continue
        B = K.bas[i, y0:y0 + n, x0:x0 + n]; fv = np.where((u > 0)[..., None], f32((.62, .07, .05)) if i == 0 else f32((.05, .05, .05)), f32((.03, .03, .035)) if i == 0 else f32((.55, .55, .53))) * (.75 + .5 * (v > 0))[..., None]; O = B * (1 - sk[..., None]); O = O * (1 - m[..., None]) + fv * m[..., None]; O = O * (1 - nav[..., None]) + f32((.75, .55, .22) if i == 0 else (.6, .6, .58)) * nav[..., None]; K.im[i, y0:y0 + n, x0:x0 + n] = O
    T = nyt(); toer(T, t, [('ELLERS', 15.53), ('ER', 16.03), ('DIT', 16.25)], [('ETISKE', 16.90)], 17.52, st2=300)
    if t > 17.3: toer(T, t, [('KOMPAS', 17.64), ('DER', 18.16), ('ER', 18.40)], [('FUCKED', 18.58), ('OP', 19.12)], 19.5)
    r = 1.1 * math.sin(20 * t) * d_(t, 18.55, 18.65) * (1 - d_(t, 19.0, 19.3)); return greb(K, f, t, T, rz=r, z=1.0 + .05 * d_(t, 15.4, 18.5) + .03 * d_(t, 18.5, 18.62))
# ---------------------------------------------------------------- 6: når du græder
Q_ = KH / 1120
TAARE = [([(190, 684), (178, 742), (160, 820), (158, 905), (176, 960)], [(428, 690), (446, 752), (462, 830), (462, 915), (446, 965)]), ([(205, 572), (196, 622), (178, 690), (176, 760), (190, 815)], [(392, 582), (404, 625), (414, 668)])]
TAARE = [tuple([(x * Q_ - 0, y * Q_) for x, y in v] for v in TAARE[0]), tuple([(x * 2 - 24, y * 2 + 46) for x, y in v] for v in TAARE[1])]
def s6(t):
    K = hent('oje'); f = fase(t, [(24.05, 1, .26)]); b = [k * SL for k in range(47, 55)]
    for i in (0, 1):
        if (i == 0 and f < .99) or (i == 1 and f > .01): draabe(K, i, t, TAARE[i][0], b[::2], .86); draabe(K, i, t, TAARE[i][1], b[1::2], .86)
    T = nyt(); toer(T, t, [('FOR', 21.84), ('NÅR', 22.05), ('DU', 22.32)], [('GRÆDER', 22.53)], 22.91); toer(T, t, [('JA', 23.03), ('SÅ', 23.26), ('SER', 23.45), ('JEG', 23.82)], [('IGENNEM', 24.05), ('DET', 24.71)], 25.5)
    return greb(K, f, t, T, z=1.0 + .10 * blod(d_(t, 21.7, 24.0)) - .06 * blod(d_(t, 24.0, 24.4)))
# ---------------------------------------------------------------- 7: skuespil på knæene
def s7(t):
    f = fase(t, [(26.22, 1, .26), (27.24, 0, .24), (27.90, 1, .22), (28.51, 0, .2), (28.96, 1, .2)]); T = nyt(); toer(T, t, [('DU', 25.60), ('SPILLER', 25.77)], [('SKUESPIL', 26.22)], 27.08, y=330, st=116, st2=255); toer(T, t, [('HELT', 27.19), ('NEDE', 27.46), ('PÅ', 27.69)], [('KNÆENE', 27.90)], 29.4, y=330, st=116, st2=255); jag(T, t, [('ÅH', 28.51, 235, 1180), ('ÅH', 28.96, 965, 1180)])
    K = hent('knae'); regn(K, t, [i for i in (0, 1) if abs(f - i) < .99], .22); k = blod(d_(t, 27.5, 28.1)); return greb(K, f, t, T, z=1 + .08 * k)
# ---------------------------------------------------------------- 8: gennemskuet
def s8(t):
    K = hent('gennem'); f = fase(t, [(30.08, 1, .2), (30.50, 2, .26)]); hjerte(K, 2, t); T = nyt(); toer(T, t, [('JEG', 29.62), ('HAR', 29.84)], [('GENNEMSKUET', 30.08)], 31.08, y=330, st=116, st2=300); toer(T, t, [('ALT', 31.16), ('VED', 31.44)], [('DIG', 31.79)], 32.2, y=330, st=116, st2=255)
    k = blod(d_(t, 31.1, 32.1)); return greb(K, f, t, T, z=1 + .10 * k + .05 * d_(t, 29.5, 30.1) * (1 - d_(t, 30.1, 30.3)))
def faket(T, t, a, til): toer(T, t, [(o, q + a) for o, q in (('DU', 32.39), ('KAN', 32.65), ('IKKE', 32.95), ("LÆNGER'", 33.34))], [('FAKE', 33.78 + a), ('DET', 34.29 + a)], til); return T
def s9(t):
    K = hent('maske'); f = fase(t, [(32.34, 1, .24), (33.78, 2, .28)])
    if f < 1: hjerte(K, 0, t)
    T = nyt(); faket(T, t, 0, 36.5); return greb(K, f, t, T, z=1 + .05 * d_(t, 32.2, 33.7) + .05 * d_(t, 33.78, 34.0))
def s9b(t): T = nyt(); faket(T, t, 0, 36.5); return greb(hent('ur'), fase(t, [(35.17, 1)]), t, T, z=1.04)
def s9c(t): T = nyt(); faket(T, t, 0, 36.5); return greb(hent('seddel'), fase(t, [(36.10, 1)]), t, T, z=1.04)
# ---------------------------------------------------------------- 10: når du griner
def s10(t):
    f = fase(t, [(39.43, 1, .24)]); u = (t / (SL / 2)) % 1; h = d_(t, 39.45, 39.55); T = nyt(); toer(T, t, [('FOR', 36.90), ('NÅR', 37.09), ('DU', 37.36)], [('GRINER', 37.58)], 38.08); toer(T, t, [('ER', 38.14), ('DET', 38.29), ('SLET', 38.45), ('IKKE', 38.87)], [('ÆGTE', 39.43)], 40.5, st2=380)
    K = hent('grin')
    if f > 0: bobler(K, 1, t, 609, 1771, 1150, 270)
    la = math.sin(2 * math.pi * 6 * t) * 5 * d_(t, 37.58, 37.7) * (1 - d_(t, 38.9, 39.3)); return greb(K, f, t, T, y=la - 9 * h * math.exp(-4 * u),  z=1.03 + .05 * d_(t, 36.6, 39.3))
# ---------------------------------------------------------------- 11: du ville benægte
def s11(t):
    f = fase(t, [(42.72, 1, .24), (43.14, 2, .2), (43.38, 1, .2), (43.79, 2, .2), (44.07, 1, .2)]); T = nyt(); toer(T, t, [("KU'", 40.62)], [('KONFRONTERE', 40.89), ('DIG', 41.83)], 42.09, st2=250); toer(T, t, [('OG', 42.14), ('DU', 42.27), ('VILLE', 42.51)], [('BENÆGTE', 42.72)], 44.4); jag(T, t, [('ÅH', 43.79, 235, 1180), ('ÅH', 44.07, 965, 1180)])
    return greb(hent('kage'), f, t, T, z=1 + .08 * blod(d_(t, 40.5, 42.5)) * (1 - d_(t, 42.6, 42.8)))
# ---------------------------------------------------------------- 12: facaden
def s12(t):
    f = fase(t, [(45.07, 1, .3)]); T = nyt(); toer(T, t, [('JEG', 44.61), ('HAR', 44.83)], [('GENNEMSKUET', 45.07)], 46.1, y=310, st=116, st2=300); toer(T, t, [('ALT', 46.18), ('VED', 46.45)], [('DIG', 46.80)], 47.1, y=310, st=116, st2=255)
    if t > 47.0: linje(T, t, [('DU', 47.39), ('KAN', 47.66), ('IKKE', 47.96), ("LÆNGER'", 48.35)], 420, 124, 48.7)
    return greb(hent('facade'), f, t, T, z=1 + .05 * d_(t, 44.5, 47))

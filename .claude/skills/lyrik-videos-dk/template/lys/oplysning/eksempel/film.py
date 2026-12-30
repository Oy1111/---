"""Hverdagsting (Shooter Gang): en oplysningsfilm fra 1950'erne om en gangsters hverdag. Rigtige gamle film (Prelinger), overbelyst op i hvidt, og én rød Dymo-mærkat.
python3 film.py stil MAPPE/ n1 n2 ..   stor MAPPE/ n1 ..   del a b ud.mp4"""
import sys, os, json, glob, math, functools, numpy as np, cv2, skia
S = os.environ['ROD']; HER = os.path.dirname(os.path.abspath(__file__)); K = os.path.abspath(HER + '/../../../..'); sys.path[:0] = [HER, HER + '/..', K + '/template/lys/de16', K + '/template/ting']
import f16 as F16, dymo; from f16 import ss, ud, tilbage, P, R, RR, txt, bred, sti, flade, stoej, Fraser, W, H, f32; from klip import KL
cv2.setNumThreads(1); N, SEK = 1702, 1702 / 30; ORD = [(w, t) for w, t in json.load(open(HER + '/ord.json'))]; MT = [t for w, t in ORD if w.lower().startswith('hverdagsting')]; PAPIR = .955
BEAT = lambda t: ((t + 17.515 - .06) / .54545) % 1
# ---------- filmklippene
@functools.lru_cache(None)
def filer(n): return {int(f[-7:-4]): f for f in glob.glob(f'{S}/kl/{n}_???.jpg')}
@functools.lru_cache(60)
def raa(n, j): q = filer(n); j = min(q, key=lambda i: abs(i - j)); return cv2.imread(q[j], 0)
GR = dict(nat=(.02, .55, 1.0), hjerte=(.0, .93, .95), tremmer=(.02, .97, .72), rat=(.01, .985, .62), jaloux=(.01, .985, .72), slaas=(.01, .985, .66), flaske=(.01, .975, .74), seng=(.01, .99, .72), hund=(.01, .985, .74), dommer=(.02, .97, .8), sekser=(.03, .97, .8), foto=(.01, .98, .8), skriv=(.01, .985, .72), plade=(.01, .98, .78))
@functools.lru_cache(None)
def lut(n):
    q = sorted(filer(n)); a, b, g = GR.get(n, (.012, .985, .80)); v = np.concatenate([cv2.resize(raa(n, q[i]), None, fx=.2, fy=.2, interpolation=3).ravel() for i in (0, len(q) // 2, -1)]); lo, hi = np.quantile(v, a), np.quantile(v, b) if n != 'nat' else 150
    x = np.clip((np.arange(256) - lo) / (hi - lo + 1e-6), 0, 1) ** g; return (.018 + .95 * (x + .16 * np.sin(2 * np.pi * (x - .5)) / np.pi * 1.0)).clip(0, 1).astype(f32)
YY, XX = np.mgrid[0:H, 0:W].astype(f32)
@functools.lru_cache(40)
def rampe(a, b): y = np.arange(H, dtype=f32); return (1 - ss(a, b, y))[:, None].astype(f32)
def bil(n, ft, z=1., px=0., py=0., fok=(540, 1280), rot=0., top='lys', ramp=None, bund=1945):
    """klippet n ved filmtiden ft (sekunder inde i klippet): fylder bredden, står på bunden og løber ud i hvidt (eller sort) foroven"""
    I = raa(n, int(round(ft * 24))); h, w = I.shape; M = np.float32([[1, 0, 540 - w / 2 + px], [0, 1, bund - h + py]]); Z = np.vstack([cv2.getRotationMatrix2D(fok, rot, z), [0, 0, 1]]); M = (Z @ np.vstack([M, [0, 0, 1]]))[:2]
    G = lut(n)[cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)]; yt = max(M[1, 1] * 0 + M[1, 2], 0); a = ramp or (max(545, yt + 12), max(545, yt + 12) + 360); r = rampe(*[round(q) for q in a])
    if top == 'lys': G = 1 - (1 - np.minimum(G * (1 + .9 * r), 1)) * (1 - r) ** 1.15; G = np.minimum(G, 1) * (1 - r * (1 - PAPIR)); G = np.where(r >= 1, PAPIR, G)
    else: G = G * (1 - r) ** 1.3 + .035 * r
    return G * (1 - .30 * rampe_bund())
@functools.lru_cache(None)
def rampe_bund(): return ss(1560, 1960, np.arange(H, dtype=f32))[:, None].astype(f32)
def tre(G): return cv2.merge([G, G, G]) if G.ndim == 2 else G
def lag(I, tegn, y0=0, y1=H):
    """skia-lag oven på billedet mellem to højder (hurtigere end hele fladen)"""
    q = np.zeros((y1 - y0, W, 4), np.uint8); s = skia.Surface(q); c = s.getCanvas(); c.translate(0, -y0); tegn(c); s.flushAndSubmit() if hasattr(s, 'flushAndSubmit') else None; q = q[..., [2, 1, 0, 3]] if skia.kN32_ColorType == skia.kBGRA_8888_ColorType else q; q = q.astype(f32) / 255; I[y0:y1] = I[y0:y1] * (1 - q[..., 3:]) + q[..., :3]; return I
def graa(q, maet=0.):
    """ting i farver bliver til sort-hvid film. maet = hvor meget af farven, der er tilbage"""
    l = (q[..., :3] @ np.array([.30, .59, .11], f32))[..., None]; return np.dstack([l * (1 - maet) + q[..., :3] * maet, q[..., 3]])
# ---------- mærkaten: falder ned på ordet, bliver siddende
def maerkat(I, t, t0, x, y, rot, s=1., tekst='HVERDAGSTING', h=134, ikon=None, foer=False):
    d = t - t0
    if foer: d = 9.
    if d < -.10: return I
    k = np.clip((d + .10) / .10, 0, 1); z = 1 + .95 * (1 - k) ** 1.4; hop = .035 * math.exp(-max(d, 0) * 17) * math.cos(max(d, 0) * 60) if d >= 0 else 0; lys = (round((.12 + .30 * ss(0, 1.3, d) + .05 * math.sin(t * 2.2)) * 24) / 24) if d < 8 else .2
    return dymo.saet(I, dymo.strimmel(tekst, h, lys, ikon), x + 40 * (1 - k), y - 150 * (1 - k), rot + 13 * (1 - k), s * (z - hop), min(1, k * 2.2), loeft=70 * (1 - k))
def ryst(t, tider, st=13):
    a = b = 0.
    for t0 in tider:
        d = t - t0
        if 0 <= d < .32: e = st * math.exp(-d * 13); a += e * math.sin(d * 95 + t0); b += e * math.cos(d * 80 + t0 * 3)
    return a, b
# ---------- scenerne: f(t) -> billede. L = mærkatens tidspunkt på linjen, igen = anden gang (mærkaten sidder der allerede)
def fr(t, L): return min(t, L) if L else t          # på mærkaten står filmen stille
DAGE = ('MAN', 'TIR', 'ONS', 'TOR', 'FRE')
def s_ur(t, t0, igen=False):
    a = t - t0; I = tre(bil('ur', .35 + a * .9, z=1.0 + .05 * a, px=-6, py=50, bund=1960, rot=2.2 * math.sin(a * 46) * math.exp(-a * 2.2)))
    return maerkat(I, t, 0, 520, 1568, -5, .92, foer=True) if igen else I
def s_seng(t, t0, igen=False): a = t - t0; I = tre(bil('seng', .15 + a, z=1.10 + .05 * a, px=60, py=30)); return maerkat(I, t, 0, 600, 1345, 8, .80, foer=True) if igen else I
RK = [648 + i * 250 for i in range(5)]
def s_dage(t, t0, L, tider, igen=False):
    ft = .15 + fr(t, L) - t0; I = raa('tand', int(round(ft * 24))); G = lut('tand')[cv2.resize(I, (1130, round(1130 * I.shape[0] / I.shape[1])), interpolation=cv2.INTER_LINEAR)]; O = np.full((H, W), PAPIR, f32)
    for i in range(5):
        k = ud((t - tider[i] + .05) / .16)
        if k <= 0: continue
        y = RK[i]; h = 240; q = G[186:186 + h, 12:12 + W]; d = int((1 - k) * W) * (1 if i % 2 else -1); q = np.roll(q, 0, 1); M = np.float32([[1, 0, d], [0, 1, 0]]); m = cv2.warpAffine(np.ones_like(q), M, (W, h)); q = cv2.warpAffine(q, M, (W, h)); O[y:y + h] = O[y:y + h] * (1 - m) + q * m
    O[1500:] *= 1 - .10 * rampe_bund()[1500:]; O = tre(O)
    def g(c):
        for i in range(5):
            k = ud((t - tider[i] + .05) / .16)
            if k > 0: x = 1050 + (1 - k) * W * (1 if i % 2 else -1); b = bred(DAGE[i], 74); c.drawRect(R(x - b - 34, RK[i] + 142, x + 30, RK[i] + 240), P((12, 12, 12), 1)); txt(c, DAGE[i], x - 8, RK[i] + 142 + 78, 74, (244, 241, 232), just='h')
    O = lag(O, g, 640, H)
    if igen: [maerkat(O, t, 0, (314, 286, 314, 222, 314)[i], RK[i] + 52, (-3, 2, -2, 4, -3)[i], .44, foer=True) for i in range(5) if t > tider[i] + .1]
    return maerkat(O, t, L, 530, 1190 if not igen else 1150, -7 if not igen else 6)
def s_bil(t, t0, igen=False): a = t - t0; I = tre(bil('bil', .2 + a, z=1.06 + .03 * a, px=10, py=-150, bund=2095)); return maerkat(I, t, 0, 560, 1590, -4, .85, foer=True) if igen else I
def s_gaar(t, t0, igen=False):
    a = t - t0; I = tre(bil('gaar', .1 + a * 1.35, z=1.05 + .02 * a, px=0, py=0, fok=(560, 1100))); return maerkat(I, t, 0, 540, 1590, 6, .85, foer=True) if igen else I
def s_rat(t, t0, L, igen=False):
    I = tre(bil('rat', .1 + fr(t, L) - t0, z=1.02 + .03 * (t - t0), px=40, py=110)); igen and maerkat(I, t, 0, 545, 1010, -5, foer=True); return maerkat(I, t, L, 540, 1010 if not igen else 1262, -5 if not igen else 7)
def s_torv(t, t0, igen=False):
    a = t - t0; I = tre(bil('torv', .1 + a, z=1.0 + .10 * a, fok=(500, 1300))); return maerkat(I, t, 0, 540, 1240, 5, .9, foer=True) if igen else I
@functools.lru_cache(None)
def bi():
    q = cv2.imread(HER + '/bi.png', -1)[..., [2, 1, 0, 3]].astype(f32) / 255; q = graa(q); q[..., :3] = np.clip(q[..., :3] * 1.9, 0, 1) ** .72; q = q[:, ::-1]; q = np.pad(q, ((30, 30), (30, 30), (0, 0)))          # vendt mod ansigtet
    k = cv2.dilate(q[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); k = cv2.GaussianBlur(k, (0, 0), 1.2); o = np.dstack([q[..., :3] * q[..., 3:] + .95 * (k[..., None] - q[..., 3:]).clip(0), np.maximum(k, q[..., 3])]); return o.astype(f32)          # klippet ud med hvid kant
BX, BY = 655, 930
def s_cigar(t, t0, tb, L=None, ind=0., igen=False, siddende=False):
    a = fr(t, L) - t0; z = 1.03 + .03 * (t - t0); I = tre(bil('cigar', ind + a, z=z, px=70, py=30)); k = 1. if siddende else np.clip((t - tb + .34) / .34, 0, 1)
    if k > 0:          # humlen flyver ind i en bue og sætter sig på cigaren
        e = ud(k); x = 1190 + (BX - 1190) * e; y = 560 + (BY - 560) * e + 90 * math.sin(k * 9) * (1 - k); vip = 0 if L and t > L else math.sin(t * 34) * (2.2 if k >= 1 else 7); I = dymo.saet(I, bi(), x, y + (abs(math.sin(t * 17)) * 5 if k >= 1 and not (L and t > L) else 0), -15 + vip + 34 * (1 - k), .80 + .35 * (1 - k), min(1, k * 4), loeft=4 + 60 * (1 - k), sk=.5)
    if igen: maerkat(I, t, 0, 500, 1330, 4, foer=True)
    return maerkat(I, t, L, 500, 1330 if not igen else 1560, 4 if not igen else -5) if L else I
@functools.lru_cache(4)
def bundt(maet=.0):
    import oppefra
    q = flade(lambda c: oppefra.tegn(c, 'seddelbundt', 380, 210, 640, lampe=(120, -200, 700), skygge=0, varme=(1, 1, 1), kold=(1, 1, 1)), 760, 420); g = graa(q, maet); g[..., :3] = np.clip(g[..., :3] * 1.02, 0, 1) ** 1.25; return g
def s_kasse(t, t0, tider, igen=False):
    a = t - t0; dx, dy = ryst(t, tider, 11); I = tre(bil('kasse', .2 + a * .8, z=1.05 + .03 * a, px=-20 + dx, py=20 + dy))
    if igen: maerkat(I, t, 0, 560, 1660, -3, .8, foer=True)
    for i, tk in enumerate(tider):          # bundterne med danske tusindlapper klasker ned i hånden
        k = np.clip((t - tk + .12) / .12, 0, 1)
        if k > 0: v = (14, -9, 6)[i]; dymo.saet(I, bundt(), (600, 560, 590)[i] + dx * 1.4 + 60 * (1 - k), (1395, 1345, 1290)[i] + dy * 1.4 - 620 * (1 - k ** 1.5), v + 40 * (1 - k), .84 + .4 * (1 - k), min(1, k * 4), loeft=6 + 80 * (1 - k), sk=.6)
    return I
def s_betjent(t, t0): a = t - t0; return tre(bil('betjent', .1 + a * 1.2, z=1.05 + .05 * a, fok=(480, 1000)))
def s_dommer(t, t0, ts): a = t - t0; dx, dy = ryst(t, [ts], 16); return tre(bil('dommer', .1 + a, z=1.03 + .04 * a + .05 * math.exp(-max(t - ts, 0) * 8) * (t >= ts), px=-10 + dx, py=60 + dy, fok=(560, 1000)))
def s_foto(t, t0, L): a = t - t0; I = tre(bil('foto', .1 + fr(t, L) - t0, z=1.30 + .03 * a, px=70, py=40, fok=(540, 1250))); return maerkat(I, t, L, 540, 1566, -4)
def s_nat(t, t0): a = t - t0; return tre(bil('nat', a, z=1.02 + .07 * a, top='moerk', ramp=(480, 900)))
def s_onair(t, t0):
    a = t - t0; g = 1. if a > .2 else (.16, .85, .3, 1., .55, 1.)[int(a * 30) % 6]; return tre(np.clip(bil('onair', .1 + a, z=.93 + .05 * a, px=-46, py=0, top='moerk', bund=1720, ramp=(640, 860), fok=(540, 1190)) * (.62 + .55 * g), 0, 1))
@functools.lru_cache(4)
def jd():
    import oppefra
    q = flade(lambda c: oppefra.tegn(c, 'jd', 300, 640, 420, lampe=(-400, 100, 500), skygge=0, varme=(1.6, 1.6, 1.6), kold=(1., 1., 1.), himmel=.10), 600, 1280); g = graa(q); g[..., :3] = np.clip(g[..., :3] * 1.45, 0, 1) ** .86; y, x = np.mgrid[0:1280, 0:600].astype(f32); m = (ss(143, 149, x) * ss(459, 453, x) * ss(634, 640, y) * ss(1071, 1065, y))[..., None]; v = g[..., :3]; g[..., :3] = v * .74 * (1 - m) + np.clip((v - .50) * 2.1 + .05, .045, .97) * m; return g
def s_flaske(t, t0, tj):
    a = t - t0; I = tre(bil('flaske', .15 + a, z=1.08 + .06 * a, px=-90, py=-40, top='moerk', bund=1985)); k = np.clip((t - tj + .14) / .14, 0, 1)
    if k > 0: dx, dy = ryst(t, [tj], 7); dymo.saet(I, jd(), 830 + dx + 260 * (1 - k) ** 2, 1235 + dy, 3 * math.exp(-max(t - tj, 0) * 9) * math.cos((t - tj) * 40) + 9 * (1 - k), .93, 1, loeft=14, sk=.7)
    return I
def s_skriv(t, t0): a = t - t0; return tre(bil('skriv', .1 + a, z=1.04 + .05 * a, px=40, top='moerk', fok=(420, 1300)))
def s_plade(t, t0): a = t - t0; return tre(bil('plade', .3 + a * 1.4, z=1.05 + .04 * a))
def s_tremmer(t, t0): a = t - t0; return tre(bil('hegn', .1 + a, z=1.12 + .10 * a, px=-20))
def s_mik(t, t0): a = t - t0; return tre(bil('mik', .2 + a, z=1.04 + .04 * a, fok=(560, 1100)))
def s_hjerte(t, t0): a = t - t0; b = BEAT(t); return tre(bil('hjerte2', .58 + a * .55, z=.90 + .075 * (math.exp(-b * 7) + .5 * math.exp(-((b - .30) / .07) ** 2)) + .02 * a, top='moerk', py=40, fok=(540, 1200), ramp=(520, 760)))
def s_dukker(t, t0): a = t - t0; return tre(bil('dukker', .1 + a, z=1.04 + .09 * a, fok=(560, 1500)))
def s_dukkek(t, t0, tf):
    a = t - t0; I = tre(bil('dukkek', .1 + a, z=1.16 + .05 * a, px=20, py=40, fok=(540, 1000))); return I
def s_oeje(t, t0, tf):
    a = t - t0; s = 26 * (1 - ss(tf - .25, tf + .16, t)); G = bil('oeje', .1 + a, z=1.10 + .10 * a + 2.6 * ss(tf + .30, tf + .62, t) ** 2, px=-20, py=60, fok=(560, 1165)); return tre(F16.sloer(G, s, 4) if s > 1.2 else G)
@functools.lru_cache(None)
def skaerm():
    C = cv2.imread(S + '/f/cover.jpg')[..., ::-1].astype(f32) / 255; C[96:214, 577:] = C[230:240, 610:].mean((0, 1)); l = C @ np.array([.3, .59, .11], f32); r = np.clip((C[..., 0] - np.maximum(C[..., 1], C[..., 2]) - .10) * 5, 0, 1); r = cv2.GaussianBlur(r, (0, 0), 2)[..., None]; r[:150] = 0; r[262:] = 0
    return np.clip(l[..., None] * 1.5, 0, 1) ** .82 * (1 - r) + np.clip(C * np.array([1.25, .7, .7], f32), 0, 1) * r
def s_tv(t, t0, tp):
    """coveret kører på familiens fjernsyn: det røde 100 på tælleren er det eneste i farver. På PAID flyver sedlerne ud af skærmen"""
    a = t - t0; z = 1.62 - .30 * ud(a / .5) + .03 * a; fok = (540, 1130); py = 60; I = tre(bil('tv', .1, z=z, px=-8, py=py, fok=fok)); h, w = raa('tv', 0).shape; x0, y0 = 540 - w / 2 - 8, 1945 - h + py; q = np.float32([SK_[i] for i in range(4)]) + (x0, y0); q = (q - fok) * z + fok; C = skaerm(); ch, cw = C.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [cw, 0], [cw, ch], [0, ch]]), q.astype(f32)); o = cv2.warpPerspective(C, M, (W, H)); u = cv2.warpPerspective(np.ones((ch, cw), f32) * SKM(), M, (W, H)); lin = .90 + .10 * np.sin(YY * 1.05); o = np.clip(o * lin[..., None] * (1.06 + .05 * math.sin(t * 70)), 0, 1); I = I * (1 - u[..., None]) + o * u[..., None]
    if t > tp - .06:
        import seddel
        def g(c):
            for i in range(9):
                r = np.random.default_rng(50 + i); d = (t - tp + .06 - i * .035)
                if d < 0: continue
                v = d / .62; an = r.uniform(-2.9, -.25) if i % 3 else r.uniform(.2, 2.9); rr = 90 + 1150 * v ** 1.25; seddel.en(c, 540 + rr * math.cos(an), 1110 + rr * .95 * math.sin(an), 150 + 620 * v, 1000, rx=float(r.uniform(-30, 30) + 160 * v), ry=float(r.uniform(-20, 20) + r.uniform(-1, 1) * 220 * v), rz=float(r.uniform(-60, 60) + 90 * v), boej=.06, fase=float(8 * v), amb=.62)
        q = np.zeros((H, W, 4), np.uint8); s = skia.Surface(q); g(s.getCanvas()); q = (q[..., [2, 1, 0, 3]] if skia.kN32_ColorType == skia.kBGRA_8888_ColorType else q).astype(f32) / 255; q = graa(q, .55); I = I * (1 - q[..., 3:]) + q[..., :3]
    return I
SK_ = [(300, 330), (1000, 330), (1000, 850), (300, 850)]
@functools.lru_cache(None)
def SKM():
    h, w = skaerm().shape[:2]; y, x = np.mgrid[-1:1:h * 1j, -1:1:w * 1j].astype(f32); d = (np.abs(x) ** 4.5 + np.abs(y) ** 4.5) ** (1 / 4.5); return (1 - ss(.95, 1.0, d)).astype(f32)
def s_pael(t, t0): a = t - t0; return tre(bil('pael', .1 + a, z=1.04 + .05 * a))
def s_fade(t, t0, tf): a = t - t0; return tre(bil('klip', .2 + a, z=1.04 + .05 * a, px=0, py=20))
def s_sekser(t, t0, ts):          # uret spoler frem og står på seks lige på ordet
    a = (t - ts); return tre(bil('sekser', 2.2 + (a * 1.6 if a < 0 else 0) + max(a - .22, 0) * 1.3, z=1.06 + .04 * (t - t0), px=-6, py=-60, bund=2005, fok=(540, 1230)))
def s_sover(t, t0): a = t - t0; return tre(bil('sover', .1 + a, z=1.10 + .05 * a, px=60, fok=(480, 1400)))
def s_hvisk(t, t0): a = t - t0; return tre(bil('hvisk', .1 + a * 1.1, z=1.05 + .05 * a))
def s_jaloux(t, t0): a = t - t0; return tre(bil('jaloux', .1 + a, z=1.10 + .10 * a, px=10, py=30, fok=(540, 1000)))
def s_hund(t, t0, tg): a = t - t0; return tre(bil('hund', np.clip(3.58 + (t - tg) * 1.0, .1, 3.9), z=1.06 + .03 * a, px=0, fok=(500, 1300)))
def s_venner(t, t0): a = t - t0; return tre(bil('venner', .2 + a, z=1.04 + .05 * a))
@functools.lru_cache(None)
def bevis():
    """garantibeviset på brormands ord: trykt papir, stempel, streger. Gælder i nul dage"""
    w, h = 1000, 1240
    def g(c):
        c.drawRect(R(0, 0, w, h), P((238, 235, 226))); k = (26, 25, 24)
        for i, q in enumerate((26, 40, 74)): c.drawRect(R(q, q, w - q, h - q), P(k, 1, (5, 2, 2)[i]))
        for i in range(0, 200):
            for (x0, y0, dx, dy, n) in ((57, 57, 6, 0, 148), (57, h - 57, 6, 0, 148), (57, 57, 0, 6, 188), (w - 57, 57, 0, 6, 188)):
                if i < n: c.drawCircle(x0 + dx * i, y0 + dy * i, 9 if i % 2 else 5, P(k, .75, 1.3))
        txt(c, 'GARANTIBEVIS', 500, 268, 158, k); txt(c, 'UDSTEDT PÅ', 500, 372, 40, k, 'courier-prime-700', sp=6); txt(c, 'BRORMANDS ORD', 500, 510, 122, k); c.drawLine(130, 560, 870, 560, P(k, .8, 3))
        for i, (a, b) in enumerate((('Gælder for:', 'ingenting'), ('Gælder i:', '0 dage'), ('Kan ombyttes:', 'nej'))): y = 650 + i * 92; txt(c, a, 140, y, 44, k, 'courier-prime-700', just='v'); txt(c, b, 860, y + 4, 66, k, 'caveat-700', just='h'); [c.drawCircle(470 + j * 14, y - 2, 1.8, P(k, .6)) for j in range(int((860 - bred(b, 66, 'caveat-700') - 490) / 14))]
        c.drawLine(140, 1080, 560, 1080, P(k, .9, 3)); txt(c, 'Brormand', 330, 1062, 100, k, 'reenie'); txt(c, 'underskrift', 340, 1118, 30, k, 'courier-prime-700')
        c.save(); c.translate(745, 1010); c.rotate(-14); c.drawCircle(0, 0, 112, P(k, .72, 8)); c.drawCircle(0, 0, 92, P(k, .72, 3)); txt(c, 'UDEN', 0, -6, 62, k, a=.75); txt(c, 'GARANTI', 0, 52, 52, k, a=.75); c.restore()
    q = flade(g, w, h); n = .5 * stoej(3, w, h, 1.) + .6 * stoej(4, w, h, 60); q[..., :3] = np.clip(q[..., :3] * (1 + n[..., None] * .022), 0, 1); return q.astype(f32)
@functools.lru_cache(None)
def rift(): r = np.random.default_rng(8); y = np.cumsum(r.normal(0, 1, 1240)); y -= np.linspace(y[0], y[-1], 1240); y = y / np.abs(y).max() * 46; return (500 + y + r.normal(0, 2.2, 1240)).astype(f32)
def s_bevis(t, t0, tr, B=None):
    """papiret ligger foran. På GARANTI bliver det revet over, og vennerne sidder bagved"""
    a = t - t0; q = bevis(); k = ss(tr, tr + .50, t); I = np.full((H, W, 3), PAPIR, f32) if B is None else B; x = np.arange(1000, dtype=f32)[None]; e = rift()[:, None]; ny = np.arange(1240, dtype=f32)[:, None]; aab = ss(0, .30, (t - tr)); ind_ = ud((a + .1) / .26)
    if B is not None and k <= 0: I = np.full((H, W, 3), PAPIR, f32)
    for sg in (-1, 1):
        m = np.clip((x - e) * sg + (0 if sg > 0 else 7) + .5, 0, 1); kant = np.clip(1 - np.abs((x - e) * sg - (3 if sg > 0 else 3)) / 5, 0, 1) if t > tr else 0; p = q.copy(); p[..., :3] = p[..., :3] * (1 - np.atleast_3d(kant) * .9) + .99 * np.atleast_3d(kant) * .9; p *= m[..., None]; o = np.dstack([p[..., :3], q[..., 3] * m]); d = 900 * k ** 1.6 + 16 * aab
        dymo.saet(I, o, 540 + sg * d, 1290 + 230 * k ** 2 + 1300 * (1 - ind_), -3.5 + sg * (24 * k + 1.2 * aab), 1.0, 1, loeft=10, sk=.5)
    r = rampe(560, 700)[..., None]; I = I * (1 - r) + PAPIR * r if k <= 0 else I; return I
def s_tre(t, t0, tr): a = t - t0; return s_bevis(t, t0 - .9, tr, tre(bil('bord', .1 + a, z=1.04 + .04 * a, fok=(540, 1100)))) if t < tr + .52 else tre(bil('bord', .1 + a, z=1.04 + .04 * a, fok=(540, 1100)))
def s_slaas(t, t0): a = t - t0; dx, dy = ryst(t, [t0 + .02], 26); return tre(bil('slaas', .1 + a, z=1.18 + .06 * a, px=dx - 60, py=dy + 30, fok=(560, 1300)))
def leder(navn):
    """filmens startbånd med dagen på: kryds, cirkler og en viser, der fejer rundt"""
    def f(t, t0):
        a = t - t0; an = np.arctan2(XX - 540, -(YY - 960)) % (2 * np.pi); v = (a / .5) * 2 * np.pi; O = np.where(an < v, .70, .86).astype(f32); r = np.hypot(XX - 540, YY - 960)
        for q in (430, 470): O *= 1 - .9 * np.clip(3.2 - np.abs(r - q), 0, 1)
        O *= 1 - .85 * np.clip(2.2 - np.abs(XX - 540), 0, 1); O *= 1 - .85 * np.clip(2.2 - np.abs(YY - 960), 0, 1); st = min(330, 330 * 800 / bred(navn, 330)); return lag(tre(O), lambda c: txt(c, navn, 540, 960 + st * F16.CAP / 2, st, (14, 14, 14)), 600, 1320)
    return f
# ---------- overgange: A, B og k 0-1
def o_klip(A, B, k): return A if k < .5 else B
def o_slip(A, B, k):          # billedet hopper i filmporten: rammen ruller
    y = int(H * ud(k) + 30 * math.sin(k * 20) * (1 - k)); y = min(max(y, 0), H); O = np.empty_like(B); O[:H - y] = A[y:]; O[H - y:] = B[:y]; a, b = max(H - y - 16, 0), min(H - y + 16, H); O[a:b] = .03; return O
def _m(A, B, m): m = m[..., None] if m.ndim == 2 else m; return A * (1 - m) + B * m
def o_diag(A, B, k): return _m(A, B, ss(0, 70, (XX * .9 + (H - YY) * .55) * -1 + (W * .9 + H * .55 + 70) * k * 1.02))
def o_iris(A, B, k, a=(540, 1200), b=(470, 930)):          # stumfilmens blænde lukker om den ene ting og åbner fra den næste
    if k < .5: c, r, I = a, 1500 * (1 - ud(k * 2)) ** 1.0, A
    else: c, r, I = b, 1500 * ss(0, 1, k * 2 - 1), B
    return I * (ss(-9, 9, r - np.hypot(XX - c[0], YY - c[1])))[..., None] + .02
def o_viser(A, B, k, c=(540, 1200)): an = np.arctan2(XX - c[0], -(YY - c[1])) % (2 * np.pi); return _m(A, B, ss(-.03, .03, k * 6.4 - .06 - an))
def o_cirkel(A, B, k, c=(420, 850)): r = np.hypot(XX - c[0], YY - c[1]); q = 1500 * k ** 1.3; O = _m(A, B, ss(-6, 6, q - r)); return O * (1 - .9 * np.clip(9 - np.abs(r - q), 0, 1))[..., None]
def o_glimt(A, B, k): I = A if k < .35 else B; e = 1 - abs(k - .4) / .6; return 1 - (1 - I) * (1 - np.clip(e, 0, 1) ** 1.2 * .98)
@functools.lru_cache(None)
def _felt(s, a): n = cv2.resize(np.random.default_rng(s).normal(0, 1, (H // a + 4, W // a + 4)).astype(f32), (W, H), interpolation=cv2.INTER_CUBIC); return n / n.std()
def o_roeg(A, B, k): f = (1 - YY / H) * .0 + (XX / W) * -.5 + _felt(3, 150) * .16 + _felt(4, 50) * .06; q = ss(-.16, .16, k * 1.9 - 1.15 - f); m = q; O = _m(A, B, m); return O + (1 - O) * (.65 * (4 * q * (1 - q)))[..., None] * (1 - .3 * k)
def o_braend(A, B, k):          # filmen sidder fast i lampen og brænder igennem
    r = np.hypot((XX - 560) / 1.0, (YY - 1080) / 1.25) / 1150 + _felt(5, 120) * .055 + _felt(6, 34) * .02; q = k * 1.35 - .12; hul = ss(0, .012, q - r); sod = ss(-.10, 0, q - r) * (1 - hul); glo = np.exp(-((q - r + .012) / .012) ** 2); L = 1 - (1 - B) * (1 - .75 * (1 - k)) ; O = A * (1 - .95 * sod)[..., None]; O = _m(O, L, hul); return O + glo[..., None] * np.array([.75, .62, .5], f32) * .6
def o_persienne(A, B, k, n=9): y = (YY % (H / n)) / (H / n); return _m(A, B, ss(-.02, .02, k * 1.05 - y)) * (1 - .5 * np.exp(-((k - y) / .05) ** 2))[..., None]
def o_blitz(A, B, k): return A if k < .12 else 1 - (1 - B) * (1 - np.clip(1 - (k - .12) / .88, 0, 1) ** 1.6)
def o_sluk(A, B, k):          # lyset går, og byen står der
    return A * max(0, 1 - k * 2.4) ** 2 if k < .42 else B * ss(.42, 1, k)
def o_taend(A, B, k): return A * (1 - ss(0, .3, k)) if k < .3 else B
def o_pisk(A, B, k, r=1):
    e = ss(0, 1, k); d = int(W * e); O = np.concatenate([A, B], 1)[:, d:d + W] if r > 0 else np.concatenate([B, A], 1)[:, W - d:2 * W - d]; b = int(170 * math.sin(math.pi * k)) | 1; return cv2.blur(O, (b, 1)) if b > 3 else O
def o_ned(A, B, k): e = tilbage(k, .9); y = int(np.clip(H * e, 0, H)); O = np.empty_like(A); O[y:] = A[y:] if k < 1 else B[y:]; O[:y] = B[H - y:]; s = np.exp(-np.clip(np.arange(H) - y, 0, 999) / 40.) * (np.arange(H) >= y) * .55; return O * (1 - s[:, None, None].astype(f32))
def o_tremmer(A, B, k, n=6): x = (XX % (W / n)) / (W / n); q = np.abs(x - .5) * 2; m = ss(-.03, .03, k * 1.06 - q); return _m(A, B, m) * (1 - .75 * np.exp(-((k - q) / .07) ** 2) * (1 - k))[..., None]
def o_negativ(A, B, k): return A if k < .15 else 1 - A if k < .45 else 1 - B if k < .8 else B
def o_slag(A, B, k):
    z = 1 + .5 * k ** 2 if k < .5 else 1 + .28 * (1 - k) ** 1.5; I = A if k < .5 else B; return cv2.warpAffine(I, cv2.getRotationMatrix2D((540, 1250), 0, z), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def o_oeje(A, B, k): h = 1250 * k ** 1.3; m = ss(-5, 5, h * (1 - ((XX - 540) / 900) ** 2) - np.abs(YY - 1120)); return _m(A * (1 - .85 * ss(0, .5, k)), B, m)
def o_pupil(A, B, k): r = np.hypot(XX - 560, YY - 1165); q = 60 + 1500 * k ** 1.7; return _m(A * (1 - .5 * k), B, ss(-14, 14, q - r) * ss(0, .15, k))
def o_striber(A, B, k): u = (XX * .8 + YY * .6) / 190; q = u % 1; m = ss(-.03, .03, k * 1.06 - q); return _m(A, B, m)
def o_hvid(A, B, k): e = 1 - abs(2 * k - 1); I = A if k < .5 else B; return I * (1 - ss(0, .8, e)) + .97 * ss(0, .8, e)
def o_doer(A, B, k): d = int(540 * ud(k)); O = B.copy(); O[:, :540 - d] = A[:, d:540]; O[:, 540 + d:] = A[:, 540:W - d]; s = np.exp(-np.clip(np.abs(XX[0] - 540) - 0, 0, 999) / 1.) * 0; return O
def o_stjerne(A, B, k):
    an = np.arctan2(YY - 1150, XX - 540) + k * 1.2; r = np.hypot(XX - 540, YY - 1150); q = 1 + .34 * np.cos(an * 5); R_ = 2300 * k ** 1.5 * q; O = _m(A, B, ss(-6, 6, R_ - r)); return O * (1 - .9 * np.clip(9 - np.abs(r - R_), 0, 1))[..., None]
def o_blad(A, B, k):          # vendes som en side
    x = int(W * (1 - ss(0, 1, k))); O = B.copy(); O[:, :x] = A[:, :x]; w = min(int(170 + 60 * k), W - x) if x < W else 0
    if w > 4 and x > 0: g = np.linspace(.62, .98, w, dtype=f32)[None, :, None]; O[:, x:x + w] = O[:, x:x + w] * .0 + g; s = np.exp(-np.arange(W - x - w, dtype=f32) / 60)[None, :, None] * .5; O[:, x + w:] *= 1 - s
    return O
# ---------- tidslinjen
T1, T2, T3, T4, T5, T6, T7 = MT; D = 43.64
def skud(d=0., igen=False):
    L = (T1, T2, T3) if not igen else (T5, T6, T7); dag = [t + d for t in (1.888, 2.188, 2.448, 2.748, 3.049)]
    return [(.72 + d, lambda t, a: s_seng(t, a, igen), o_slip if not igen else o_diag, .20), (1.80 + d, lambda t, a: s_dage(t, a, L[0], dag, igen), o_ned if igen else o_klip, .16 if igen else .07), (4.66 + d, lambda t, a: s_bil(t, a, igen), o_diag if not igen else o_persienne, .26),
            (5.98 + d, lambda t, a: s_gaar(t, a, igen), o_glimt, .16), (7.56 + d, lambda t, a: s_rat(t, a, L[1], igen), o_iris, .36), (9.24 + d, lambda t, a: s_torv(t, a, igen), o_viser if not igen else o_stjerne, .30)]
SK = [(0., lambda t, a: s_ur(t, a), None, 0)] + skud() + [
    (10.06, lambda t, a: s_cigar(t, a, 10.36), o_cirkel, .24), (11.12, lambda t, a: s_kasse(t, a, (11.44, 11.70, 12.02)), o_glimt, .16), (12.13, lambda t, a: s_cigar(t, a, 0, T3, 1.5, siddende=True), o_roeg, .26), (13.42, s_betjent, o_braend, .46), (14.98, lambda t, a: s_dommer(t, a, 15.83), o_persienne, .24),
    (16.33, lambda t, a: s_foto(t, a, T4), o_blitz, .30), (17.74, s_nat, o_sluk, .30), (18.44, s_onair, o_taend, .12), (18.98, lambda t, a: s_flaske(t, a, 19.147), o_pisk, .20), (19.58, s_skriv, o_ned, .24), (21.80, s_plade, o_viser, .30), (22.62, s_tremmer, o_tremmer, .22), (23.14, s_mik, o_doer, .24),
    (24.03, s_hjerte, o_negativ, .24), (26.36, s_dukker, o_slag, .22), (28.03, lambda t, a: s_dukkek(t, a, 28.24), o_klip, .07), (28.52, lambda t, a: s_oeje(t, a, 29.195), o_oeje, .28), (29.86, lambda t, a: s_tv(t, a, 30.30), o_pupil, .26), (30.72, leder('ONSDAG'), o_glimt, .10), (31.00, s_pael, o_viser, .20),
    (31.90, lambda t, a: s_fade(t, a, 32.715), o_striber, .26), (33.02, lambda t, a: s_sekser(t, a, 33.855), o_hvid, .56), (34.10, s_sover, o_slip, .20), (35.22, leder('TORSDAG'), o_hvid, .12), (35.54, s_hvisk, o_cirkel, .24), (36.44, s_jaloux, o_doer, .24), (37.22, lambda t, a: s_hund(t, a, 38.785), o_pisk, .22),
    (39.54, s_venner, o_blad, .30), (40.36, lambda t, a: s_bevis(t, a, 40.945), o_klip, .07), (40.93, lambda t, a: s_tre(t, a, 40.945), o_klip, .0), (43.12, s_slaas, o_klip, .07), (43.58, leder('FREDAG'), o_glimt, .12), (43.94, lambda t, a: s_ur(t, a, True), o_iris, .24)] + skud(D, True) + [
    (10.06 + D, lambda t, a: s_cigar(t, a, 10.36 + D, igen=True), o_roeg, .24), (11.12 + D, lambda t, a: s_kasse(t, a, (11.44 + D, 11.70 + D, 12.02 + D), True), o_glimt, .16), (12.13 + D, lambda t, a: s_cigar(t, a, 0, T7, 1.5, True, True), o_cirkel, .24)]
SLUT = SEK
def scene(t):
    i = max(j for j, s in enumerate(SK) if s[0] - s[3] / 2 <= t); t0, f, o, d = SK[i]
    if i and o and d and t < t0 + d / 2: A = SK[i - 1][1](t, SK[i - 1][0]); return np.clip(o(A, f(t, t0), float(np.clip((t - t0 + d / 2) / d, 0, 1))), 0, 1)
    return f(t, t0)
# ---------- teksten
def FR(a): return [([r.strip() for r in x[0].split('/')],) + tuple(x[1:]) for x in a]
OM = lambda d: [('STÅR OP, TÆNKER / *FUCK* *DET* *HELE*', 1.86 + d), ('HVER DAG DET / *SAMME,* *JA*', 3.24 + d), ('KALD DET EN', 4.62 + d, dict(cap=(124, 124))), ('CHAUFFØREN HAN HAR / LIGE *SAGT* *OP*', 6.23 + d), ('SÅ VI STRESSER / OM EN *NY,* *JA*', 7.57 + d), ('KALD DET EN', 9.22 + d, dict(cap=(124, 124))), ('FANG MIG PÅ / *TORVET*', 10.05 + d), ('MED EN *BRUMBASSE* / I MUNDEN', 11.12 + d), ('OG NOGEN *KLIP* / KLAPPER PÅ', 12.13 + d), ('DET ER EN', 13.36 + d if not d else 99, dict(cap=(124, 124)))]
FRA = FR(OM(0) + [('NORMALT VI OVERTRÆDER / *LOVEN*', 14.97), ("GIR' EN FUCK / FOR EN *STRAF,* *JA*", 16.32), ('KALD DET EN', 17.68, dict(cap=(124, 124))), ("SENT OM NATTEN / IND' I *STUDIET*", 18.80), ('MED EN / *JACK* *D*', 19.57), ('SKRIVER / *POESI*', 20.42), ('HVERT RIM HAR JEG / *GENNEMTÆNKT*', 21.80), ('FUCK EN / *TOPLINE*', 22.62), ('JEG HAR / *BARS*', 23.09), ('JEG VIL / *INDSPILLE*', 24.03),
    ("MEGET PÅ MIT / *HJERT'*", 24.77), ('SÅ DE ORD KOMMER / *LIGE* *TIL*', 26.34), ("KA' IKK' LÆNGER' / GI' EN *FUCK*", 27.54), ('FOR DE FOLK, / DE ER *FAKE*', 28.50), ('NU ER JEG FULD / *FOKUSERET*', 29.72), ('PÅ KUN AT / *GET* *PAID*', 30.68), ('KOMMER UD AF / *BARBERSHOPPEN*', 31.90), ('MED EN FRISK / NY *FADE*', 33.02), ('HAR ET MØDE / *KLOKKEN* *SEKS*', 34.09), ('MEN JEG KOMMER / NOK *LATE*', 35.18), ('FUCK DET HATE OG DERES / *JALOUSI*', 37.20),
    ("KA' MÆRK' / *LOYALITETEN*", 38.34), ('ER BLEVET / *IRONI*', 39.55), ("DERS' BRORMANDS ORD HAR / IKK' NOGEN *GARANTI*", 41.52), ('FOR NOGEN GANGE ER / *VENNER*', 42.71), ('VIRKELIG DIN / *ENEMIES*', 43.56)] + OM(D))
OT = [(w, t) for w, t in ORD if not w.lower().startswith('hverdagsting')]
nT = sum(len(r.split()) for f in FRA for r in f[0]); assert nT == len(OT), (nT, len(OT)); assert len(MT) == 7
def laesbar(OT, FRA, mindst=.36, hoejst=.20, luft=.065):
    """hvert ord skal kunne ses i mindst .36 s: linjen bliver stående, til den næste begynder, og de sidste ord kommer højst .20 s før stemmen"""
    T = [t for _, t in OT]; F2 = []; j = len(T); naeste = None
    for x in FRA[::-1]:
        n = sum(len(r.split()) for r in x[0]); i = j - n; e = x[1] if naeste is None else min(x[1] + .06, naeste - .034); graense = e - mindst + .034
        for q in range(j - 1, i - 1, -1): T[q] = max(min(T[q], graense), OT[q][1] - hoejst); graense = T[q] - luft
        naeste = T[i]; F2.append((x[0], e) + tuple(x[2:])); j = i
    return [(w, t) for (w, _), t in zip(OT, T)], F2[::-1]
OT2, FRA2 = laesbar(OT, FRA)
TX = Fraser(OT2, FRA2, y=214, cap=(84, 160), max=950, luft=46, ind=.06, ud=.06)
def tekst(I, t):
    q = TX.nu(t)
    if not q: return I
    a = np.zeros((620, W, 4), np.uint8); s = skia.Surface(a); c = s.getCanvas(); c.translate(0, -140); TX.tegn(c, t, farve=(255, 255, 255), glid=22, pop=.10); s.flushAndSubmit() if hasattr(s, 'flushAndSubmit') else None; a = a[..., 3:].astype(f32) / 255
    B = I[140:760]; l = cv2.blur(B @ np.array([.3, .59, .11], f32), (27, 27)); m = ss(.40, .52, l)[..., None]; f = np.array([.957, .941, .902], f32) * (1 - m) + np.array([.05, .047, .047], f32) * m; I[140:760] = B * (1 - a) + f * a; return I
# ---------- filmen selv: korn, ridser, støv, lys, der flakker
@functools.lru_cache(None)
def _korn(i): return (.70 * stoej(40 + i, W, H, .8) + .42 * stoej(60 + i, W, H, 1.9)).astype(f32)
@functools.lru_cache(None)
def _stoev(i):
    r = np.random.default_rng(900 + i)
    def g(c):
        for _ in range(r.integers(2, 6)): x, y = r.uniform(0, W), r.uniform(0, H); c.drawCircle(x, y, r.uniform(1.2, 4.2), P((0, 0, 0) if r.random() < .62 else (255, 255, 255), .75))
        if r.random() < .5:
            x, y = r.uniform(60, W - 60), r.uniform(60, H - 60); q = skia.Path(); q.moveTo(x, y); q.cubicTo(*[float(v) for v in (x + r.uniform(-50, 50), y + r.uniform(-50, 50), x + r.uniform(-70, 70), y + r.uniform(-70, 70), x + r.uniform(-90, 90), y + r.uniform(-90, 90))]); c.drawPath(q, P((0, 0, 0), .6, 1.8))
    return flade(g).astype(f32)
@functools.lru_cache(None)
def _vig(): r = np.hypot((XX - 540) / 860, (YY - 960) / 1330); return (1 - .30 * ss(.52, 1.1, r)).astype(f32)
KORN = float(os.environ.get('KORN', .56))
def film(I, n, t):
    k = n // 2 * 2; r = np.random.default_rng(k); dx, dy, z = r.normal(0, .9), r.normal(0, 1.3), 1.008; M = cv2.getRotationMatrix2D((540, 960), r.normal(0, .02), z); M[:, 2] += (dx, dy); I = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    l = I @ np.array([.3, .59, .11], f32); g = _korn(n % 4 if n % 8 < 4 else 3 - n % 4); g = g if n % 3 else g[:, ::-1]; I = I + (g * KORN * (.020 + .050 * 4 * l * (1 - l) * .6))[..., None]
    for i, (x, a, s) in enumerate(((212, .10, 1.7), (871, .13, 2.3), (640, .07, 3.1))):          # lodrette ridser, der vandrer
        if math.sin(t * s + i * 2) > .1: xx = int(x + 26 * math.sin(t * .9 * s) + r.normal(0, 1.2)); I[:, xx:xx + 2] += a if i != 1 else -a
    if r.random() < .5: q = _stoev(int(r.integers(0, 12))); I = I * (1 - q[..., 3:]) + q[..., :3]
    I *= (_vig() * (1 + r.normal(0, .010)))[..., None]; l = np.clip(l, 0, 1)[..., None]; return np.clip(I * np.array([1.012, 1.0, .965], f32) + (1 - l) * np.array([.030, .024, .022], f32), 0, 1)
# ---------- LIKE, FØLG, SKRIV på tre små strimler
def outro(I, t):
    for i, (s, k, u) in enumerate((('LIKE', 'hjerte', 'hvis den ramte'), ('FØLG', 'plus', 'for mere'), ('SKRIV', 'boble', 'hvad du synes'))):
        t0 = 53.02 + i * .5455; y = (742, 742, 742)[i]
        maerkat(I, t, t0, (205, 540, 874)[i], 662 + (6, -4, 5)[i], (-4, 2, -3)[i], 1., s, 82, k)
    return I
VM = None
def billede(n):
    global VM
    n %= N; t = n / 30; I = scene(t).astype(f32); I = I.copy() if not I.flags.writeable else I
    ry = ryst(t, MT, 15)
    I = outro(I, t) if t > 52.8 else I; I = tekst(I, t)
    if abs(ry[0]) + abs(ry[1]) > .3: I = cv2.warpAffine(I, np.float32([[1, 0, ry[0]], [0, 1, ry[1]]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    slut = ss(SEK - .16, SEK, t); start = 1 - ss(0, .14, t)          # loopet: filmen løber ud i lyset, og vækkeuret kommer frem af det
    if slut > 0: I = I * (1 - slut * .92) + slut * .92
    elif start > 0: I = I * (1 - start * .80) + start * .80
    I = film(I, n, t)
    if t < 3.7: I = lag(I, lambda c: F16.note(c, t, 'POV: din hverdag er en', y=1290, til=3.6, st=42) or F16.note(c, t, 'oplysningsfilm fra 1954', y=1290 + 74, til=3.6, st=42) if False else F16.note(c, t, 'POV: din hverdag er blevet\nen oplysningsfilm fra 1954', y=1268, til=3.6, st=42), 1200, 1420)
    I = lag(I, lambda c: F16.vand(c, 1445, (255, 255, 255), .36, 38, kant=(0, 0, 0)), 1390, 1470)
    return (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__': F16.koer(billede, N)

"""Maluda - Napoli: Uden for billedet. 30 takter = 54,53 s.   ROD=arbejdsmappe python3 film.py stil MAPPE/ n1 n2 ... | del a b ud.mp4"""
import sys, os, subprocess
HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER, HER + '/..', HER + '/../..', HER + '/../../../ting']
import verdener as VE, tekst, ui
from verdener import *
from ui import *
N = 1636; T = N / 30.; O_ = tekst.O; SLAG = O_['slag']; W2 = 2 * math.pi / T
s_ = lambda t, a, b: blod(d_(t, a, b))
def ovr(k): return 1 - (1 - kl(k)) ** 4                                   # hurtigt ud, blødt stop
def spring(k): k = kl(k); return 1 - math.exp(-6.5 * k) * math.cos(9 * k) * (1 - k)
def bane(t, *q):
    """q = (tid, Kam, kurve) ...: kameraet går fra den ene til den næste. kurve gælder vejen hen til punktet"""
    if t <= q[0][0]: return q[0][1]
    for (a, ka, *_), (b, kb, *c) in zip(q, q[1:]):
        if t < b: return ka.bland(kb, (c[0] if c else blod)((t - a) / (b - a)))
    return q[-1][1]
def ryst(k, t, m=1.):
    """hånden er aldrig helt stille. Går op i T, så loopet passer"""
    a = 9 * m * (1 - .55 * k.s); return Kam(k.x + a * (math.sin(W2 * 31 * t) + .6 * math.sin(W2 * 53 * t + 1)), k.y + a * (.8 * math.sin(W2 * 37 * t + 2) + .5 * math.sin(W2 * 61 * t)), k.s * (1 + .0025 * m * math.sin(W2 * 41 * t)), k.r + .004 * m * (1 - .6 * k.s) * math.sin(W2 * 29 * t + .7))
def ned(k, n): return k.flyt(70 * n, 1500 * n, 1., .20 * n)              # hånden sænker telefonen
TL = Telefon(); UIY = SKH / 2 - TOP - 960
# ---------------------------------------------------------------- hvad der sker i verdenerne
VE.NEON = lambda t: 0. if t < 4.93 else ((.9, .1, .75, .05, .6)[int((t - 4.93) * 30) // 2] if t < 4.93 + 10 / 30 else 1.) * (1 if not 6.10 < t < 6.18 else .12) * (1 + .10 * slag(t, SLAG, 6))
VE.VIFTE = lambda t: int(round(9 * ovr(d_(t, 7.35, 8.20))))
VE.RYK = lambda t: s_(t, 34.03, 34.66) ** .8
VE.TRIN = lambda t, i: float(t > (22.42, 22.60, 22.94, 23.24, 23.54)[i])
VE.SOL = lambda t: (1. if t < 47.26 else (.25, 1.05, .1, .8, 0.)[min(4, int((t - 47.26) * 30) // 3)]) * (.94 + .06 * slag(t, SLAG, 5))
FASE = lambda t: 2 * math.pi * (t - 51.66) / .909
VE.BEN = lambda t, i: (.105 * math.sin(FASE(t) + math.pi * i) + .02, 34 * abs(math.sin(FASE(t))) - 26 + (60 * max(0, math.sin(FASE(t) + math.pi * i + 1.4)) * -1))
VE.VEJ = lambda t: 1000 - ((t - 51.6) * 950) % 700
# ---------------------------------------------------------------- et skud
UDE = dict(toilet=dict(eks=1.05, maet=.45), napoli=dict(eks=.62), paris=dict(eks=.52), lejlighed=dict(eks=.52), hotel=dict(eks=.66), koekken=dict(eks=.60), plan=dict(eks=.62, maet=.30), palme=dict(eks=.52), stjerne=dict(eks=.72), perfekt=dict(eks=.52), koel=dict(eks=.60), venner=dict(eks=.42), klub=dict(eks=.66), loeb=dict(eks=.80))
INDE = dict(toilet=dict(eks=1.10), venner=dict(eks=1.05), koekken=dict(eks=1.25), plan=dict(tone=(1.0, 1., .98), maet=1.1), klub=dict(maet=1.1), rig=dict(eks=1.15), stjerne=dict(eks=1.35), palme=dict(eks=1.2), loeb=dict(eks=1.0, maet=1.1), perfekt=dict(eks=1.16), lejlighed=dict(eks=1.12), hotel=dict(eks=1.05))
I_BRUG = []
def v(n):
    """en verden fylder ca. 1 GB, så hver proces husker kun de tre seneste"""
    if n in I_BRUG: I_BRUG.remove(n)
    I_BRUG.append(n)
    while len(I_BRUG) > int(os.environ.get('HUSK', '3')): getattr(VE, I_BRUG.pop(0)).cache_clear()
    q = getattr(VE, n)(); return q if isinstance(q, tuple) else (q, q)
def ude(n, k, t): return hjemme(v(n)[0].tegn(k, t), **UDE.get(n, {}))
def fortael(n, k, t, i=0, p=0., tegn=None, m=8, under=None, tid='2 t', knap=1., kam=None):
    """storyen n, som den ser ud på en skærm, der sidder ved kameraet k: billedet, bjælkerne og klistermærkerne"""
    if n == 'seere': L = np.zeros((H, W, 3), f32)
    else:
        q = kam or HEL; kk = k if kam is None else samlet(k, q); L = story(v(n)[1].tegn(kk, t), **INDE.get(n, {}))
    if k.s < .995: L *= klip(k)[..., None]
    S, c = nyt()
    if n == 'seere': seere(c, t, (36.90, 37.54, 38.08))
    else:
        g = skia.GradientShader.MakeLinear([skia.Point(0, TOP), skia.Point(0, TOP + 330)], [0x8C000000, 0]); c.drawRect(skia.Rect.MakeXYWH(0, TOP, 1080, 330), skia.Paint(Shader=g)); top(c, i, m, p, mix(24, 128, s_(k.s, .6, .98)), tid, under)
        if tegn: tegn(c)
        if k.s < .995: sort(c); status(c); bund(c)
    return laeg_paa(L, Lag(rgba(S), 0, UIY), k)
def samlet(k, q):
    """kameraet q (hvad storyen viser) set gennem telefonen ved k"""
    x, y = (q.x - 540) * k.s, (q.y - 960) * k.s; c, s = math.cos(k.r), math.sin(k.r); return Kam(k.x + x * c - y * s, k.y + x * s + y * c, k.s * q.s, k.r + q.r)
def daekker(k):
    """fylder storyen hele skærmen? Så er der ingen telefon at se, og ingen fingre i kanten"""
    c, s = math.cos(-k.r), math.sin(-k.r)
    for X in (0, W):
        for Y in (0, H):
            u, v_ = ((X - k.x) * c - (Y - k.y) * s) / k.s, ((X - k.x) * s + (Y - k.y) * c) / k.s
            if abs(u) > 543 or abs(v_) > 963: return False
    return True
def skud(n, k, kt, t, inde, lys=(.50, .57, .66), sk=.6):
    """verden n ved kameraet k, og telefonen ved kt med `inde` på skærmen. kt = None: ingen telefon"""
    if kt is None or kt.y - 1300 * kt.s > H: return ude(n, k, t)
    I = inde(kt)
    if daekker(kt): return I
    return TL.saet(ude(n, k, t), I, kt, t=t, lys=lys, skygge=sk)
# ---------------------------------------------------------------- overgange
def terning(A, B, p):
    """to storyer på hver sin side af en terning, der drejer"""
    th = p * math.pi / 2; f = 2300.; R = W / 2; O = np.zeros((H, W, 3), f32); y, x = 0, 0
    for I, a in sorted(((A, -th), (B, math.pi / 2 - th)), key=lambda q: math.cos(q[1])):
        if math.cos(a) < .02: continue
        P = []
        for u, w in ((-R, -960), (R, -960), (R, 960), (-R, 960)): X = math.cos(a) * u + math.sin(a) * R; Z = -math.sin(a) * u + math.cos(a) * R; z = f / (f + R - Z); P.append((540 + X * z, 960 + w * z))
        M = cv2.getPerspectiveTransform(f32([[0, 0], [W, 0], [W, H], [0, H]]), f32(P)); g = cv2.warpPerspective(I, M, (W, H), flags=cv2.INTER_LINEAR); m = cv2.warpPerspective(np.ones((H, W), f32), M, (W, H)); O = O * (1 - m[..., None]) + g * (.25 + .75 * math.cos(a))
    return O
def sedler(L, t, t0, kun=None):
    """tusindlapperne blæser ud af telefonen og forbi kameraet. kun = de sedler, der allerede var på vej ved tiden kun (så de flyver videre hen over klippet)"""
    import seddel; S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); r = np.random.default_rng(12)
    for i in range(34):
        a = t0 + .020 * i; p = (t - a) / .85; v_, ra, z, rz, fa = 2.399963 * i + r.uniform(-.3, .3), r.uniform(.85, 1.25), r.uniform(.6, 1.6), r.uniform(-60, 60), r.uniform(0, 6)
        if not 0 < p < 1.1 or (kun and (kun - a) / .85 < .30): continue
        g = p ** 1.3; b = 90 + 900 * g * z; seddel.en(c, 540 + math.cos(v_) * ra * 1500 * g, 1130 + math.sin(v_) * ra * 2000 * g - 130 * math.sin(3 * p), b, 1000, rx=50 * math.sin(fa + 6 * p), ry=60 * math.cos(fa * 2 + 5 * p), rz=rz + 160 * p * (1 if math.cos(v_) > 0 else -1), boej=.10 * math.sin(fa + 8 * p), fase=fa, n=(12, 2), amb=.75)
    q = rgba(S); return L * (1 - q[..., 3:]) + q[..., :3] * f32((.86, .82, .80))
def blitz(L, t, tider, st=1.6, fald=9.): k = slag(t, tider, fald); return L * (1 + st * k) + .55 * st * k * k if k > .01 else L
# ---------------------------------------------------------------- filmen: hvert afsnit er en funktion af t
K = Kam
def a_toilet(t, slut=False):
    k0 = HEL; k1 = K(540, 1150, .36); sted_ = lambda c: ui.sted(c, 'OVER ALPERNE', 1310, d_(t, .10, .32)) if t > .10 else None
    k = bane(t, (0, HEL), (1.12, K(540, 960, 1.05), lambda q: q ** 1.6), (1.92, k1, ovr), (3.3, k1.flyt(0, 0, .95))); k = ryst(k, t, d_(t, .9, 1.5)); n = s_(t, 2.38, 2.78); ko = ned(k, n)
    if t > 2.95: kt = bane(t, (2.95, K(620, 2700, .55, .22)), (3.42, HEL, blod)); return skud('toilet', k, kt, t, lambda q: fortael('napoli', q, t, 1, 0))
    return skud('toilet', k, ko, t, lambda q: fortael('toilet', q, t, 0, t / 3.2, sted_))
def a_napoli(t):
    k1 = K(405, 1175, .42); k = bane(t, (3.42, HEL), (4.74, K(540, 950, 1.06), lambda q: q), (5.36, k1, ovr), (6.0, k1.flyt(0, 0, .985)), (6.45, k1.flyt(60, -10, .96)), (6.9, k1.flyt(60, -10, .955))); k = ryst(k, t, d_(t, 4.7, 5.3)); n = s_(t, 5.98, 6.34); st = lambda c: ui.sted(c, 'NAPOLI, ITALIEN', 1310, d_(t, 3.62, 3.84))
    if t > 6.72: kt = bane(t, (6.72, K(640, 2700, .55, .22)), (7.16, HEL, blod)); return skud('napoli', k, kt, t, lambda q: fortael('rig', q, t, 2, 0))
    return skud('napoli', k, ned(k, n), t, lambda q: fortael('napoli', q, t, 1, (t - 3.4) / 3.3, st))
def a_rig(t): return fortael('rig', HEL, t, 2, (t - 7.16) / 1.23, kam=K(540, 960, 1.0 + .05 * (t - 7.16)))
def a_ring(t): return fortael('ring', HEL, t, 3, (t - 8.39) / 1.05, lambda c: ui.afstemning(c, 1330, d_(t, 8.98, 9.22), t=t, k0=d_(t, 8.44, 8.62)), kam=K(540, 960, 1.02 + .07 * (t - 8.39)))
def a_paris(t):
    k1 = K(540, 1150, .40); k = bane(t, (9.44, HEL), (10.68, K(540, 985, 1.05), lambda q: q), (11.32, k1, ovr), (12.4, k1.flyt(-20, 0, .95))); k = ryst(k, t, d_(t, 10.7, 11.2)); n = s_(t, 11.55, 11.92); return skud('paris', k, ned(k, n), t, lambda q: fortael('paris', q, t, 4, (t - 9.44) / 2.6, lambda c: ui.sted(c, 'FASHIONWEEK', 1330, d_(t, 9.98, 10.2))))
def a_hjem(t):
    k0, k1 = K(500, 1120, .285), K(520, 1120, .36); k = bane(t, (12.4, k0), (15.6, k1), (16.0, k1), (16.14, k1)); k = ryst(k, t, 1.3); kt = None
    if t > 14.62:          # telefonen leder efter det ene pæne hjørne
        soeg = [(14.62, K(700, 2500, .40, .25)), (14.98, K(760, 1200, .40, .05), ovr), (15.24, K(765, 1190, .40, .04)), (15.52, K(330, 1240, .39, -.05), blod), (15.62, K(335, 1236, .39, -.045)), (15.84, k, blod)]
        if t < 15.84: kt = bane(t, *soeg); kv = K(540 + (kt.x - k.x) / k.s * -1, 960 + (kt.y - k.y) / k.s * -1, .36 / .39)
        else: kt = bane(t, (15.84, k), (15.95, k), (16.27, HEL, blod))
    if kt is not None and t < 15.84: return skud('lejlighed', k, kt, t, lambda q: live(q, k, t))
    if t > 15.84: k = kt
    return skud('lejlighed', k, kt, t, lambda q: fortael('lejlighed', q, t, 5, 0, lambda c: (ui.sted(c, 'GRAND HOTEL NAPOLI', 1300, d_(t, 16.02, 16.2)), ui.deler(c, 1480, t, 16.27, 16.86)), tid='nu'))
def live(q, k, t):
    """telefonen er i kameraet: den viser det, der er bag den"""
    L = story(v('lejlighed')[1].tegn(k, t), **INDE['lejlighed']) * klip(q)[..., None]; S, c = nyt(); sort(c); status(c); c.drawCircle(540, TOP + 1740, 92, P(HV, Style=skia.Paint.kStroke_Style, StrokeWidth=12)); c.drawCircle(540, TOP + 1740, 72, P()); return laeg_paa(L, Lag(rgba(S), 0, UIY), q)
def a_poster(t): return fortael('lejlighed', HEL, t, 5, (t - 16.27) / .75, lambda c: (ui.sted(c, 'GRAND HOTEL NAPOLI', 1300, 1), ui.deler(c, 1480, t, 16.27, 16.80)), tid='nu', kam=K(540, 960, 1 + .03 * (t - 16.27)))
def a_hotel(t):
    k1 = K(520, 1140, .42); k = bane(t, (17.0, HEL), (17.90, K(540, 975, 1.05), lambda q: q), (18.50, k1, ovr), (19.1, k1.flyt(0, 0, .97))); k = ryst(k, t, d_(t, 17.9, 18.5)); kt = k
    if t > 18.74: kt = bane(t, (18.74, k), (19.10, HEL, blod)); p = s_(t, 18.70, 19.02); return skud('hotel', kt, kt, t, lambda q: skub(fortael('hotel', q, t, 6, 1), fortael('koekken', q, t, 7, 0), q, p))
    return skud('hotel', k, kt, t, lambda q: fortael('hotel', q, t, 6, (t - 17) / 1.7, lambda c: ui.sted(c, 'ROOM SERVICE', 1330, d_(t, 17.15, 17.35))))
def skub(A, B, q, p):
    """næste story skubber den gamle væk inde i skærmen"""
    d = int(round(W * q.s * p)); O = np.zeros_like(A); b = int(round(W * q.s)); x0 = int(round(q.x - b / 2))
    if d > 0: O[:, :W - d] = A[:, d:]
    else: O[:] = A
    sh = b - d
    if sh < W: m = np.arange(W) >= x0 + b - d; C = np.zeros_like(B); C[:, max(0, sh):] = B[:, :W - max(0, sh)]; O[:, m] = C[:, m]
    return O
def a_koekken(t):
    k1 = K(520, 1160, .42); k = bane(t, (19.10, HEL), (20.28, K(540, 940, 1.05), lambda q: q), (20.88, k1, ovr), (21.24, k1), (21.62, K(530, 1235, .52)), (22.2, K(530, 1235, .535))); k = ryst(k, t, d_(t, 20.3, 20.9)); st = lambda c: (ui.sted(c, 'SUNSET I NAPOLI', 1500, d_(t, 19.3, 19.5)),)
    def ind_(q):
        L = fortael('koekken', q, t, 7, (t - 19.1) / 3., st)
        if t > 21.4: S, c = nyt(); ui.banner(c, TOP + 590, 'Mor', 'Er du hjemme?', d_(t, 21.44, 21.68), 0xFF8C5A6B); ui.banner(c, TOP + 910, 'Far', 'Ring til os', d_(t, 21.74, 21.98), 0xFF4F6B8C); L = laeg_paa(L, Lag(rgba(S), 0, UIY), q)
        return L
    b = .10 * max(math.exp(-9 * (t - a)) * abs(math.sin(60 * (t - a))) if t > a else 0 for a in (21.46, 21.76)); k = k.flyt(60 * b * math.sin(130 * t), 0, 1, .05 * b * math.sin(110 * t)); return skud('koekken', k, k, t, ind_)
def a_plan(t):
    k1 = K(540, 1160, .40); k = bane(t, (22.12, K(540, 960, 1.0)), (24.10, K(540, 966, 1.03), lambda q: q), (24.74, k1, ovr), (26.1, k1.flyt(0, 0, .95))); k = ryst(k, t, d_(t, 24.1, 24.7)); n = s_(t, 24.90, 25.26); fald = math.exp(-8 * (t - 25.51)) * math.sin(70 * (t - 25.51)) if t > 25.51 else 0; k = k.flyt(9 * fald, 15 * fald, 1, .006 * fald); u = K(540 + 0 * t, 960, 1.)
    if t > 25.70: kt = bane(t, (25.70, K(640, 2700, .55, .22)), (26.12, HEL, blod)); return skud('plan', k, kt, t, lambda q: fortael('palme', q, t, 1, 0))
    return skud('plan', k, ned(k, n), t, lambda q: fortael('plan', q, t, 0, (t - 22.1) / 3., kam=u))
def a_palme(t):
    k1 = K(600, 1165, .42); k = bane(t, (26.12, HEL), (26.60, K(540, 970, 1.03), lambda q: q), (27.14, k1, ovr), (27.7, k1.flyt(20, 0, .97)), (29.3, k1.flyt(30, 0, .93))); k = ryst(k, t, d_(t, 26.5, 27.1)); n = s_(t, 27.20, 27.52); st = lambda c: ui.sted(c, 'STRANDEN', 1240, d_(t, 26.0, 26.2), 400)
    if t > 27.62:
        k2 = K(540, 1190, .47); mk = -(1130 - 960); kt = bane(t, (27.62, K(660, 2700, .47, .22)), (28.02, k2, ovr), (28.84, k2.flyt(0, 0, 1.03))); kt = ryst(kt, t, 1 - d_(t, 28.8, 29.2))
        if t > 28.84: p = d_(t, 28.84, 29.36); s = kt.s * math.exp(math.log(11 / kt.s) * p ** 1.7); sx, sy = mix(kt.x - 280 * kt.s, 540, blod(p * 1.25)), mix(kt.y + 100 * kt.s, 960, blod(p * 1.25)); kt = K(sx + 280 * s, sy - 100 * s, s, -.5 * p * p)
        return skud('palme', k, kt, t, lambda q: fortael('palme', q, t, 1, (t - 27) / 3, lambda c: ui.musik(c, 1060, d_(t, 27.86, 28.06), t)))
    return skud('palme', k, ned(k, n), t, lambda q: fortael('palme', q, t, 1, (t - 26.1) / 3, st))
def a_stjerne(t):
    k1 = K(540, 1060, .37); k = bane(t, (29.30, K(540, 960, 3.6, -.5)), (29.74, HEL, ovr), (30.72, K(540, 965, 1.05), lambda q: q), (31.30, k1, ovr), (33, k1.flyt(0, 0, .94))); k = ryst(k, t, d_(t, 30.7, 31.2)); n = s_(t, 31.75, 32.1); L = skud('stjerne', k, ned(k, n), t, lambda q: blitz(fortael('stjerne', q, t, 2, (t - 29.4) / 3, lambda c: ui.sted(c, 'HOLLYWOOD', 1480, d_(t, 29.9, 30.1)) if t > 29.9 else None), t, (29.94, 30.85), .9)); return blitz(L, t, (32.66,), 2.2, 5.)
def a_perfekt(t):
    k1 = K(560, 1120, .36); k = bane(t, (32.93, k1.flyt(0, 0, .93)), (34.9, k1), (36.0, k1)); k = ryst(k, t, 1.); r = .5 * math.exp(-7 * (t - 34.62)) * math.sin(60 * (t - 34.62)) if t > 34.62 else 0; k = k.flyt(8 * r, 10 * r)
    if t < 34.80: return ude('perfekt', k, t)
    kt = bane(t, (34.80, K(700, 2500, .36, .22)), (35.22, k, ovr), (35.72, k), (36.10, HEL, blod), (36.7, K(540, 960, 1.03)))
    if t > 35.22: k = kt
    def hj(c):
        for i in range(7):
            p = (t - 36.10 - .07 * i) / .9
            if 0 < p < 1: ui.hjerte(c, 860 + 46 * math.sin(5 * p + i * 1.7), TOP + 1660 - 780 * p, 30 + 34 * math.sin(math.pi * p) + 4 * (i % 3), P(int(255 * min(1, 3 * (1 - p))) << 24 | 0xD5202A))
    return skud('perfekt', k, kt, t, lambda q: fortael('perfekt', q, t, 3, (t - 35.2) / 1.5, hj))
def a_likes(t):
    if t > 40.34: kt = bane(t, (40.34, K(640, 2600, .55, .22)), (40.86, HEL, blod)); return TL.saet(SENG() * .3, fortael('koel', kt, t, 4, 0, kam=kort(0, 1.012)), kt, t=t, lys=(.34, .40, .52))
    k0 = K(540, 1375, .50); kt = bane(t, (36.64, K(540, 2700, .60, .1)), (36.92, k0, ovr), (39.4, k0.flyt(0, 0, 1.04)), (39.55, k0.flyt(0, 10, 1.04)), (39.86, k0.flyt(40, 1500, .9, .3), ind)); kt = ryst(kt, t, 1.); s = max([math.exp(-14 * abs(t - a)) for a in (36.90, 37.54, 38.08)]); kt = kt.flyt(0, 12 * s)
    B = SENG().copy(); r = 0 if t < 39.60 else d_(t, 39.60, 39.84); B *= mix(1, .30, r) * (1 + .05 * math.sin(W2 * 60 * t)); return TL.saet(B, fortael('seere', kt, t), kt, t=t, lys=(.34, .40, .52), skygge=.6, skaerm=.95) if kt.y - 1300 * kt.s < H else B
@functools.lru_cache(1)
def SENG(): G = foto('dyne'); G = daekke(np.rot90(G).copy(), W, H, .5, .5); G = bloed(G, 5); g = (G @ LU)[..., None]; G = g * f32((.62, .82, 1.15)); y, x = gitter(); l = np.exp(-(((x - 540) / 520) ** 2 + ((y - 1250) / 640) ** 2)); return (G * (.05 + .42 * l)[..., None]).astype(f32)
KORT = VE.KORT
def kort(i, z=1.): x, y, r = KORT[i]; c, s = math.cos(-r), math.sin(-r); return K(540 - (x * c - y * s) * z, 960 - (x * s + y * c) * z, z, -r)
def a_byer(t):
    i0 = ('KBH 14°', 'x'); nv = (('PARIS', 0), ('VENEDIG', 1), ('MILANO', 2))
    def en(i, t): a = (40.86, 41.34, 41.92)[i]; return fortael('koel', HEL, t, 4 + i, (t - a) / .52, kam=kort(i, 1.012 + .06 * (t - a)))
    if t < 41.27: return en(0, t)
    if t < 41.50: return terning(en(0, t), en(1, t), blod(d_(t, 41.27, 41.50)))
    if t < 41.85: return en(1, t)
    if t < 42.08: return terning(en(1, t), en(2, t), blod(d_(t, 41.85, 42.08)))
    if t < 42.62: return en(2, t)
    kk = kort(2, 1.012 + .06 * (t - 41.92)); k1 = K(540, 1130, .292); k = bane(t, (42.62, kk), (43.34, k1, blod), (43.60, k1.flyt(0, 0, 1.01)), (44.10, K(202, 318, .56)), (44.7, K(184, 270, .59))); k = ryst(k, t, d_(t, 42.7, 43.3)); x, y, r = KORT[2]; c, s = math.cos(k.r), math.sin(k.r); kt = K(k.x + (x * c - y * s) * k.s, k.y + (x * s + y * c) * k.s, k.s / 1.0, k.r + r); n = s_(t, 43.20, 43.58); kt = ned(kt, n).flyt(500 * n)
    L = ude('koel', k, t) if t > 42.7 else np.zeros((H, W, 3), f32); m = s_(t, 43.95, 44.12)
    if m > 0: X, Y = gitter(); nx, ny = k.x + 640 * k.s, k.y + 1700 * k.s; L = L * (1 - .45 * m * (1 - np.exp(-(((X - nx) / 260) ** 2 + ((Y - ny) / 250) ** 2) ** 1.5)))[..., None] * mix(1, 1.0, m) * (1 + .75 * m * np.exp(-(((X - nx) / 240) ** 2 + ((Y - ny) / 230) ** 2)))[..., None]
    if kt.y - 1300 * kt.s > H: return L if t < 44.22 else overtag('koel', L, t, 44.22, 44.62, 'venner', 7)
    kx, ky, kr = KORT[2]; I = fortael('koel', kt, t, 6, 1, kam=kort(2, 1.)); return TL.saet(L, I, kt, t=t)
def overtag(n, L, t, a, b, ny, i):
    """telefonen kommer op med den næste story og fylder skærmen"""
    kt = bane(t, (a, K(640, 2700, .55, .22)), (b, HEL, blod)); I = fortael(ny, kt, t, i, 0); return I if t >= b else TL.saet(L, I, kt, t=t)
def a_venner(t):
    k1 = K(610, 1160, .42); k = bane(t, (44.62, HEL), (45.72, K(540, 940, 1.05), lambda q: q), (46.34, k1, ovr), (48.1, k1.flyt(20, 0, .94))); k = ryst(k, t, d_(t, 45.7, 46.3)); n = s_(t, 46.62, 46.98); L = skud('venner', k, ned(k, n), t, lambda q: fortael('venner', q, t, 7, (t - 44.6) / 2, lambda c: ui.sted(c, 'ALLE MINE VENNER', 1500, d_(t, 44.86, 45.06)))); return L * mix(1., .20, d_(t, 47.62, 47.98))
def a_klub(t):
    k1 = K(540, 1150, .42); k = bane(t, (48.05, K(540, 960, 1.10)), (48.5, HEL, ovr), (49.84, K(540, 950, 1.05), lambda q: q), (50.42, k1, ovr), (51.8, k1.flyt(0, 0, .95))); k = ryst(k, t, d_(t, 49.8, 50.4)); g = .55 + .75 * slag(t, SLAG, 4.5); st = lambda c: ui.sted(c, 'VIP, NAPOLI', 1500, d_(t, 48.6, 48.8))
    L = skud('klub', k, k, t, lambda q: fortael('klub', q, t, 7, (t - 48) / 3, st) * mix(g, 1, .35)); return sedler(L, t, 50.88) if t > 50.88 else L
def a_loeb(t):
    k1 = K(540, 1160, .44); k = bane(t, (51.6, HEL), (53.06, K(540, 965, 1.03), lambda q: q), (53.58, k1, ovr), (53.95, k1.flyt(0, 0, .985))); k = ryst(k, t, d_(t, 53.1, 53.6) * (1 - d_(t, 54.1, T))); kt = k
    if t > 53.95: kt = bane(t, (53.95, k), (T, HEL, lambda q: blod(q) ** 1.1)); p = s_(t, 53.86, 54.14); k = kt
    else: p = s_(t, 53.86, 54.14)
    def ind_(q):
        A = fortael('loeb', q, t, 7, (t - 51.6) / 2.4, lambda c: ui.cta(c, t)) if p < 1 else None
        if p <= 0: return A
        B = fortael('toilet', q, t - T, 0, 0.); return B if A is None else skub(A, B, q, p)
    L = skud('loeb', k, kt, t, ind_); return sedler(L, t, 50.88, 51.66) if t < 52.4 else L
AFSNIT = [(0, a_toilet), (3.42, a_napoli), (7.16, a_rig), (8.39, a_ring), (9.44, a_paris), (12.44, a_hjem), (16.27, a_poster), (17.0, a_hotel), (19.10, a_koekken), (22.12, a_plan), (26.12, a_palme), (29.36, a_stjerne), (32.93, a_perfekt), (36.70, a_likes), (40.86, a_byer), (44.62, a_venner), (48.05, a_klub), (51.66, a_loeb)]
def verden(t):
    for a, f in AFSNIT[::-1]:
        if t >= a - 1e-6: return f(t)
class Spor(Exception): pass
TOER = [0]
_ude, _fortael, _skud = ude, fortael, skud
def ude(n, k, t):
    if TOER[0]: raise Spor([k])
    return _ude(n, k, t)
def fortael(n, k, t, *a, kam=None, **q):
    if TOER[0]: raise Spor([k if kam is None else samlet(k, kam)])
    return _fortael(n, k, t, *a, kam=kam, **q)
def skud(n, k, kt, t, inde, **q):
    if TOER[0]: raise Spor([k] + ([kt] if kt is not None else []))
    return _skud(n, k, kt, t, inde, **q)
def spor(t):
    TOER[0] = 1
    try: verden(t); return []
    except Spor as e: return e.args[0]
    finally: TOER[0] = 0
EKSTRA = [(41.27, 41.50, 260), (41.85, 42.08, 260), (43.20, 43.60, 90), (34.05, 34.60, 40), (51.66, 53.95, 22), (39.62, 39.88, 90), (40.34, 40.86, 60), (44.22, 44.62, 60)]
def fart(t, d=.0165):
    """hvor mange px billedets hjørner flytter sig, mens lukkeren er åben"""
    a, b = spor(max(0, t - d / 2)), spor(min(T - 1e-3, t + d / 2)); m = max([v * d * 30 for x, y, v in EKSTRA if x < t < y] or [0])
    if len(a) != len(b): return max(m, 12)
    for p, q in zip(a, b):
        for X, Y in ((-540, -960), (540, -960), (540, 960), (-540, 960)): e = [(k.x + (X * math.cos(k.r) - Y * math.sin(k.r)) * k.s, k.y + (X * math.sin(k.r) + Y * math.cos(k.r)) * k.s) for k in (p, q)]; w = [max(abs(v[0] - 540) - 700, abs(v[1] - 960) - 1200, 0) for v in e]; m = max(m, math.hypot(e[0][0] - e[1][0], e[0][1] - e[1][1])) if min(w) < 900 else m
    return m
def snit(t): return max(a for a, _ in AFSNIT if t >= a - 1e-6), min([a for a, _ in AFSNIT if a > t + 1e-6] + [T])
def lukker(t, d=.0165):
    """tiderne for de delbilleder, der lægges sammen til ét"""
    m = min(12, max(1, int(math.ceil(fart(t) / 7.)))); a, b = snit(t); return [min(b - 1e-4, max(a, t + ((i + .5) / m - .5) * d)) for i in range(m)] if m > 1 else [t]
def billede(n, tekst_=True):
    t = (n % N) / 30.; q_ = lukker(t); L = sum(verden(x) for x in q_) / len(q_)
    # bag teksten dæmpes billedet lidt, som på en rigtig story
    a = 0.
    for q in tekst.UD:
        for tt in (t, t + T): a = max(a, d_(tt, q.fra, q.fra + .2) * (1 - d_(tt, q.til, q.til + .2)))
    if a > 0: y = np.arange(H, dtype=f32) + .5; g = np.clip((860 - y) / 420, 0, 1); g = g * g * (3 - 2 * g); L = L * (1 - .52 * a * g)[:, None, None]
    I = fremkald(L, t, eks=1.0, gloed=.10, korn=.030, vig=.50, sort=.012)
    if tekst_:
        I = skrift(I, tekst.UD, t, skygge=.85, papir=.25, falm=.16)
        if t < .4: I = skrift(I, tekst.UD, t + T, skygge=.85, papir=.25, falm=.16)
    maerkat(I, 'POV: hun er "i Italien" igen', t, 4.0, 1560); vandmaerke(I, y=1000, a=.30); return (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__' and len(sys.argv) > 1:
    if sys.argv[1] == 'stil':
        b = int(os.environ.get('B', '300'))
        for n in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}{int(n):04d}.png', cv2.resize(billede(int(n)), (b, b * 16 // 9), interpolation=cv2.INTER_AREA))
    else:
        a, b, u = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; Q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', u], stdin=subprocess.PIPE)
        for n in range(a, b): Q.stdin.write(billede(n).tobytes())
        Q.stdin.close(); Q.wait()

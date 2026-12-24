"""Lamin – 100 %, 30 sekunder (64 slag): filmen, scene for scene. ROD/ = arbejdsmappe med yt_lamin/ (hent_yt.py), rap/lamin/foto-01.jpg, globus.jpg og lamin_ord.json"""
import sys, os, json, functools; HER = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HER + '/..', HER + '/../../skygge', HER + '/../../../ting']
from projektor import *; ROD = os.environ['ROD'] + '/'; Y = ROD + 'yt_lamin/'; START = 4.95; T = 30.0; N = 900; SLAG = .46875
ORD = [w for l in json.load(open(ROD + 'lamin_ord.json')) for w in l]; _i = [0]
def L_(tekst, **k):
    """næste linje: tiderne hentes i rækkefølge fra sangens egne ordtider"""
    o = tekst.split(' '); R = []
    for q in o:
        w = ORD[_i[0]]; n = lambda z: ''.join(ch for ch in z.lower() if ch.isalnum()); assert n(w['w']) == n(q), (w, q, tekst); R.append(round(w['t'] - START, 3)); _i[0] += 1
    return Linje(tekst, R, **k)
# ---------- billeder (klargøres én gang pr. proces) ----------
B_ = functools.lru_cache(40)
@B_
def b(n):
    F = foto
    return {'haender': lambda: F(Y + 'hvdol_0.jpg', (640, 316), 1240, .5, 1700, klahe=1.3), 'mand': lambda: F(Y + 'hvdol_0.jpg', (603, 372), 190, 1.62, 640, klahe=1.2),
        'presse': lambda: F(ROD + 'rap/lamin/foto-01.jpg', (590, 560), 1000, 1.1, 1500, klahe=1.6), 'presse_t': lambda: F(ROD + 'rap/lamin/foto-01.jpg', (640, 520), 560, 1.25, 1300, klahe=1.3),
        'hat': lambda: F(Y + 'tour_0.jpg', (815, 300), 540, 1.25, 1180), 'milano': lambda: F(Y + 'milano_2.jpg', (715, 330), 470, 1.2, 1200), 'roed': lambda: F(Y + 'aest_1.jpg', (700, 370), 560, 1.0, 1500, tone=((.0, .0, .12), (.16, .10, 1.05)), klahe=2.),
        'profil': lambda: F(Y + 'drphil_2.jpg', (470, 330), 720, .95, 1260), 'gul': lambda: F(Y + 'mood_1.jpg', (930, 390), 560, .93, 1200, sh=False, farve=.9), 'gul2': lambda: F(Y + 'mood_2.jpg', (600, 390), 600, .88, 1200, sh=False, farve=.9),
        'solbrille': lambda: F(Y + 'tiger_2.jpg', (600, 360), 620, .85, 1240), 'groen': lambda: F(Y + 'aest_3.jpg', (560, 370), 640, .85, 1200, sh=False, farve=.85), 'scene': lambda: F(Y + 'orange_0.jpg', (740, 330), 640, 1.0, 1240, sh=False, farve=.8, klahe=1.),
        'bagfra': lambda: F(Y + 'drphil_0.jpg', (620, 380), 600, 1.12, 1240, klahe=1.2, gamma=.9), 'forum': lambda: F(Y + 'forum_1.jpg', (470, 340), 560, 1.2, 1240, tone=((.10, .02, .0), (1.0, .72, .42)), klahe=1.8), 'haette': lambda: F(Y + 'tiger_0.jpg', (700, 390), 600, .95, 1300, klahe=1.8),
        'svaever': lambda: F(Y + 'forfra_0.jpg', (640, 330), 700, 1.0, 1700, sh=False, farve=1.1, klahe=1.), 'arena': lambda: F(Y + 'drphil_1.jpg', (660, 390), 640, 1.05, 1300, sh=False, farve=.95, klahe=1.6), 'seddel': seddel_, 'globus': None or (lambda: None)}[n]()
def seddel_():
    import seddel, skia as sk; a = seddel.billede(1000).toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)[..., :3].astype(f32) / 255; return a ** 2.0
@B_
def fri(n, fil, midte, bredde, forhold, st):
    """personens omrids i samme udsnit som billedet (til ord, der bøjer om skulderen, og til skygger)"""
    f = f'{ROD}fri_{n}.png'
    if not os.path.exists(f): sys.path.insert(0, HER + '/../../../../stile'); import rapper; q = rapper.fri(cv2.imread(fil)); q = q[..., 3]; K, _ = cv2.findContours((q > 110).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); h = q.copy(); cv2.drawContours(h, K, -1, 255, -1); cv2.imwrite(f, np.maximum(q, h))
    return cv2.GaussianBlur(beskaer(cv2.imread(f, 0), midte, bredde, forhold, st), (0, 0), 2.).astype(f32) / 255
KANT = {'bagfra': (Y + 'drphil_0.jpg', (620, 380), 600, 1.12, 1240), 'hat': (Y + 'tour_0.jpg', (815, 300), 540, 1.25, 1180), 'profil': (Y + 'drphil_2.jpg', (470, 330), 720, .95, 1260), 'solbrille': (Y + 'tiger_2.jpg', (600, 360), 620, .85, 1240), 'arena': (Y + 'drphil_1.jpg', (660, 390), 640, 1.05, 1300)}
def kant(n, x, y, s): return paa(fri(n, *KANT[n]), x, y, s)      # samme felt og størrelse som billedet i b()
def paa(m, x, y, s=1., rot=0.): h, w = m.shape; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, s); M[:, 2] += (x - w / 2, y - h / 2); return cv2.warpAffine(m, M.astype(f32), (W, H))
def hop(t, t0, s=.10, d=.16): return 1 + s * np.exp(-max(0, t - t0) / d * 2.2) * (t >= t0)
@B_
def ring_noise(seed): return cv2.resize(stoej(seed, 135, 240, 5), (W, H), interpolation=cv2.INTER_CUBIC)
# ---------- skygger foran projektoren ----------
@B_
def _hoved(hv, haar, x, y, st, drej, nik=0):
    import haand, profil; P, Tn = profil.hoved(hv, haar, x, y, st, drej, nik=nik); m = np.zeros((H, W), np.uint8)
    for t in Tn: cv2.fillConvexPoly(m, np.round(P[t][:, :2] * 8).astype(np.int32), 255, cv2.LINE_AA, 3)
    return cv2.GaussianBlur(m.astype(f32) / 255, (0, 0), 3.4)
def flyt(m, dx, dy):
    """skubber en skygge. Masken må gerne være bredere end billedet"""
    return cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H))
# ---------- globus ----------
@B_
def _kort():
    I = cv2.imread(ROD + 'globus.jpg'); I = cv2.resize(I, (2048, 1024), interpolation=cv2.INTER_AREA).astype(f32) / 255; v = cv2.resize(cv2.imread(ROD + 'vand.png', 0), (2048, 1024), interpolation=cv2.INTER_AREA).astype(f32) / 255; hav = (v if v[512, 100] > .5 else 1 - v)[..., None]; g = I.max(2); land = np.stack([.30 + .5 * g, .56 + .42 * g, .80 + .28 * g], 2) * (.72 + .5 * (I[..., 1:2])); return land * (1 - hav) + np.array([.80, .74, .56], f32) * (.92 + .25 * g[..., None]) * hav
def globus(D, lon, vip=14):
    y, x = np.mgrid[0:D, 0:D].astype(f32) / (D - 1) * 2 - 1; r2 = x * x + y * y; z = np.sqrt(np.clip(1 - r2, 0, 1)); a = np.radians(23.4); x2, y2 = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a); e = np.radians(vip); y3, z3 = y2 * np.cos(e) + z * np.sin(e), -y2 * np.sin(e) + z * np.cos(e)
    la = np.arcsin(np.clip(-y3, -1, 1)); lo = np.arctan2(x2, z3) + lon; u = (lo / (2 * np.pi) + .5) % 1 * 2047; v = (.5 - la / np.pi) * 1023; Q = cv2.remap(_kort(), u.astype(f32), v.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    lys = np.clip(.30 + .85 * (-.42 * x - .48 * y + .72 * z), 0, 1.3); m = 1 - ss(.985, 1.0, np.sqrt(r2)); gl = np.exp(-((x + .38) ** 2 + (y + .46) ** 2) / .018) * .5; net = ((np.abs((np.degrees(lo) / 15) % 1 - .5) > .488) | (np.abs((np.degrees(la) / 15) % 1 - .5) > .488)).astype(f32) * .13; return np.maximum((Q * (1 - net[..., None])) ** 2 * lys[..., None] ** 1.6 + gl[..., None] * .5, 0) * m[..., None], m
# ---------- scenerne. Hver giver (lys, ord, linsens x, højdekort) ----------
O1 = [L_("JUU'EN HELT", y=318, h=104), L_('MAGISK,', y=520, h=168)]; O1b = [L_('HOKUS', y=1290, h=170, til=None)]; O1c = [L_('POKUS', y=1290, h=170)]
def s1(t):
    L = nul(); h = b('haender'); lu = .5 + .5 * ss(.75, 1.0, t); s = .74 + .03 * t; d = 26 * np.sin(t * 2.2) * ss(1., 1.3, t)
    m = np.ones(h.shape[:2], f32); m[:, 660:1010] = 0; m = cv2.GaussianBlur(m, (0, 0), 14); laeg(L, h, 540, 830 + d * .3, s * hop(t, 1.02, .05), maske=m, k=1.25 * lu); t1 = O1b[0].t[0]
    if t >= t1: k = ud((t - t1) / .16); laeg(L, b('mand'), 516, 905 - 14 * np.sin(t * 5.), (.44 + .14 * k) * hop(t, t1, .25), maske=rund(640, 1036, .22), k=1.25 + 2.2 * (1 - k)); r = np.hypot(*(np.mgrid[0:H, 0:W][::-1].astype(f32) - np.array([516, 830], f32)[:, None, None])); q = (t - t1) / .5; L += (np.exp(-((r - 90 - 620 * ud(q)) / (30 + 90 * q)) ** 2) * max(0, 1 - q) * .8 * np.clip(.6 + .5 * ring_noise(4), 0, 2))[..., None] * VARM
    return L, O1 + O1b, 300, None
def s1c(t):
    t1 = O1c[0].t[0]; u = t - t1; L = nul(); laeg(L, b('presse'), 520, 900, (.80 + .05 * u) * hop(t, t1, .16), maske=rund(1500, 1650, .17), k=1.35, slor=9 * (1 - ud(u / .18))); return L, O1 + O1b_op + O1c, 760, None
O1b_op = [Linje('HOKUS', O1b[0].t, y=1290, h=170, til=O1c[0].t[0])]; O1c[0].y = 1450; O1b_op = []
O2 = [L_('JEG VAR LIGE', y=318, h=120), L_("VED AT MIST'", y=476, h=120)]; O2b = [L_('MIT', y=1330, h=96, fyld=False, b=300), L_('FOKUS', y=1500, h=150)]
def s2(t):
    tm, tf = O2[1].t[2], O2b[1].t[0]; u = ss(tm - .05, tf, t) * (1 - ss(tf + .02, tf + .2, t)); L = nul(); h = b('hat'); m = baand(1180, 1475, .22, .3); s = .98 + .015 * (t - O2[0].t[0])
    if u > .02: laeg(L, h, 540 - 46 * u, 880, s, maske=m, k=.62, slor=17 * u); laeg(L, h, 540 + 50 * u, 880 + 12 * u, s * 1.02, maske=m, k=.5, slor=17 * u)
    else: laeg(L, h, 540, 880, s * hop(t, tf + .1, .03), maske=m, k=1.08)
    return L, O2 + O2b, 540, kant('hat', 540, 880, s) if u < .5 else None
O3 = [L_('BRUGT SÅ', y=318, h=118), L_('MEGET TID', y=486, h=130)]; O3b = [L_("PÅ AT JAGT' EN", y=318, h=118)]; O3c = [L_('BONUS', y=1480, h=190)]
@B_
def _urskive():
    S = skia.Surface(1100, 1100); c = S.getCanvas(); c.clear(0xFF000000); P = skia.Paint(Color=0xFFFFFFFF, AntiAlias=True); F = skia.Font(_type_ur(), 132)
    c.drawCircle(550, 550, 520, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=20))
    for i in range(60):
        a = i * np.pi / 30; r0 = 440 if i % 5 == 0 else 470; c.drawLine(550 + r0 * np.sin(a), 550 - r0 * np.cos(a), 550 + 500 * np.sin(a), 550 - 500 * np.cos(a), skia.Paint(Color=0xFFFFFFFF, AntiAlias=True, StrokeWidth=16 if i % 5 == 0 else 6))
    for i in range(1, 13): a = i * np.pi / 6; w = F.measureText(str(i)); c.drawString(str(i), 550 + 355 * np.sin(a) - w / 2, 550 - 355 * np.cos(a) + 46, F, P)
    return S.toarray()[..., 0].astype(f32) / 255
def _type_ur(): return skia.Typeface.MakeFromFile(HER + '/../saira/s0700.ttf')
def s3(t):
    t0 = O3[0].t[0]; u = t - t0; L = nul(); laeg(L, b('milano'), 560, 940, .97 + .02 * u, maske=baand(1200, 1440, .22, .26), k=.95); S = skia.Surface(1100, 1100); c = S.getCanvas(); c.clear(0xFF000000)
    for v, l, w in ((u * 5.2, 280, 46), (u * 62.4, 420, 30)): c.save(); c.rotate(float(np.degrees(v)), 550, 550); c.drawRoundRect(skia.Rect.MakeXYWH(550 - w / 2, 550 - l, w, l + 60), 8, 8, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); c.restore()
    c.drawCircle(550, 550, 40, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); v = S.toarray()[..., 0].astype(f32) / 255; v = cv2.blur(v, (5, 5)); m = np.maximum(_urskive(), v); m = paa(cv2.GaussianBlur(m, (0, 0), 2.2), 540, 940, .93 + .015 * u, -3); return L * (1 - .90 * m)[..., None], O3, 420, None
def s3b(t):
    """øjnene i tusindkronesedlen: portrættet gennemlyser sedlen, som bølger i luften fra linsen"""
    t0 = O3b[0].t[0]; u = t - t0; q = b('seddel'); hq, wq = q.shape[:2]; y, x = np.mgrid[0:H, 0:W].astype(f32); a = np.radians(-7 + 2 * u); cx, cy, s = 560 - 40 * u, 930, 1900 * (1 + .03 * u) / wq; xx, yy = x - cx, y - cy - 26 * np.sin(x / 210 - 5 * t) - 12 * np.sin(x / 71 + 3 * t); X = (xx * np.cos(a) + yy * np.sin(a)) / s + wq / 2; Y_ = (-xx * np.sin(a) + yy * np.cos(a)) / s + hq / 2; X, Y_ = X.astype(f32), Y_.astype(f32); Q = cv2.remap(q, X, Y_, cv2.INTER_LINEAR); m = ((X > 0) & (X < wq - 1) & (Y_ > 0) & (Y_ < hq - 1)).astype(f32); m = cv2.GaussianBlur(m, (0, 0), 1.6)
    A = nul(); laeg(A, b('milano'), 560, 960, 1.02, k=1.); g = np.sqrt(A.max(2)); lys = .86 + .26 * np.cos(x / 210 - 5 * t); Q = np.clip(Q.mean(2, keepdims=True) + (Q - Q.mean(2, keepdims=True)) * 1.7, 0, 1.2) ** 1.15; L = Q * (m * lys)[..., None] * (.09 + 1.45 * g[..., None]) * 1.3; tb = O3c[0].t[0]
    if t > tb - .02: L += sedler(t - tb)
    return L, O3b + O3c, 700, None
def sedler(u):
    import seddel; S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); r = np.random.default_rng(5)
    for i in range(15):
        z = r.random(); f = u * (1500 + 700 * z) - 260 * i * .35; x = r.uniform(60, 1020) + 70 * np.sin(3 * u + i); y = H + 160 - f; b_ = 250 + 210 * z
        if y < 560 or y > H + 200: continue
        c.save(); c.translate(x, y); c.rotate(float(r.uniform(-50, 50) + 60 * np.sin(2.2 * u + i))); c.scale(1, float(.55 + .4 * np.sin(5 * u + i * 1.7))); I = seddel.billede(1000); w, h = I.width(), I.height(); c.drawImageRect(I, skia.Rect.MakeXYWH(-b_ / 2, -b_ * h / w / 2, b_, b_ * h / w), skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.restore()
    q = S.toarray()[..., :3].astype(f32) / 255; return cv2.GaussianBlur(q, (0, 0), 1.) ** 2.0 * .9
O4 = [L_("OG JEG VIL'", y=318, h=120), L_('GØRE DET', y=486, h=130)]; O4b = [L_('IGEN,', y=1010, h=210)]; O4c = [L_('FOR JEG VIL', y=318, h=120), L_("IK' TÆNK'", y=486, h=130)]
def s4(t):
    u = t - O4[0].t[0]; L = nul(); laeg(L, b('roed'), 560, 960, .98 + .03 * u, maske=baand(1500, 1500, .2, .25), k=.95); return L, O4, 240, None
def s4b(t):
    """IGEN: filmen glider i lågen, og ordet kommer igen og igen"""
    t0 = O4b[0].t[0]; u = t - t0; L = nul(); laeg(L, b('roed'), 560, 960, 1.42, k=1.15); L += np.array([.0, .0, .05], f32); y0, y1, M = O4b[0].masker(); m = M[0]; per = 420; dy = 1500 * (1 - ud(u / .42)); G = np.zeros((H, W), f32)
    for i in range(-5, 7):
        a = int(round(y0 + i * per + dy)) % (per * 12) - per * 4; e = 1. if abs(a - y0) < per / 2 else .42
        q0, q1 = max(0, a), min(H, a + m.shape[0])
        if q1 > q0: G[q0:q1] = np.maximum(G[q0:q1], m[q0 - a:q1 - a] * e)
    v = 60 * (1 - ud(u / .42)); G = cv2.blur(G, (1, int(v) | 1)); L = film(L, dy * .6, v) * (1 - .6 * G)[..., None] + G[..., None] * np.array([.88, .93, 1.05], f32) * 1.25; x = np.zeros((H, W), f32); p = int(dy * .6)
    for i in range(-1, 14): cv2.rectangle(x, (1046, (i * 150 + p) % (H + 150) - 100), (1072, (i * 150 + p) % (H + 150) - 30), 1, -1)
    return L + cv2.GaussianBlur(x, (0, 0), 2)[..., None] * VARM * .5, [], 420, None
def s4c(t):
    u = t - O4c[0].t[0]; L = nul(); laeg(L, b('profil'), 560, 980, 1. + .02 * u, maske=baand(1260, 1197, .22, .26), k=1.15); return L, O4c, 300, kant('profil', 560, 980, 1. + .02 * u)
O5 = [L_("BAR' DREJ PÅ EN", y=318, h=118), L_('GLOBUS', y=1500, h=165)]
def s5(t):
    import haand; t0 = O5[0].t[0]; u = t - t0; y, x = np.mgrid[0:H, 0:W].astype(f32); r = np.hypot((x - 540) / 560, (y - 900) / 600); lys = (1 - ss(.72, 1.04, r)); L = (lys * .60)[..., None] * np.array([.42, .74, 1.], f32); sp = 1.0 + 8.5 * ud((u - .2) / .9) * (u > .2) + 1.2 * u; G, m = globus(760, sp); L = laeg(L, G.astype(f32), 540, 900, .98 * hop(t, O5[1].t[0], .05), maske=m.astype(f32), k=1.25, oven=True); f = np.exp(-max(0, u - .15) * 4) * 0
    ph = ss(0, .22, u); st = ss(.22, .5, u); q = _finger(); q = flyt(q, 520 * (1 - ph) - 230 * st, 330 * (1 - ph) - 30 * st); return L * (1 - .97 * q)[..., None], O5, 540, None
@B_
def _finger():
    from stil import PEG, han, tegn; return cv2.GaussianBlur(np.asarray(tegn([han(PEG, 1010, 1225, 600, 0, 0, -60)], 1900, H), f32), (0, 0), 4.)
O6 = [L_("HVORFOR SKU'", y=318, h=120), L_("JEG SNAK'", y=486, h=130)]; O6b = [L_('MED DEM', y=1330, h=120, b=500)]; O6c = [L_('OG MED DEM', y=1330, h=120, x=75)]; O6d = [L_('OG MED DEM?', y=1330, h=120)]
def s6(t):
    u = t - O6[0].t[0]; L = nul(); laeg(L, b('hat'), 540, 940, .80 + .012 * u, maske=rund(1180, 1475, .12), k=.95); y, x = np.mgrid[0:H, 0:W].astype(f32); L += (1 - ss(.7, 1.02, np.hypot((x - 540) / 620, (y - 930) / 640)))[..., None] * VARM * .085; o = O6
    for i, (ol, a, d) in enumerate(((O6b, ('ham', 'short03', 40, 1010, 430, 90), -1), (O6c, ('hun', 'ponytail01', 1060, 1030, 410, -90), 1), (O6d, ('ham', 'short01', 560, 1180, 520, 180), 0))):
        td = ol[0].t[-1] - .10
        if t >= td: k = ud((t - td) / .2); q = _hoved(*a); q = flyt(q, d * 420 * (1 - k), (1 - k) * (700 if d == 0 else 60)); L = L * (1 - .97 * q)[..., None]
    n = O6d if t >= O6d[0].t[0] - .03 else O6c if t >= O6c[0].t[0] - .03 else O6b; return L, O6 + n, 540, kant('hat', 540, 940, .80 + .012 * u)
O7 = [L_("DET KA' JEG IK'", y=318, h=118), L_('BRUGE NU', y=486, h=130)]; O7b = [L_('EY,', y=300, h=1)]; O7c = [L_('EY,', y=300, h=1)]; O7d = [L_('EY', y=300, h=1)]
def s7(t): u = t - O7[0].t[0]; L = nul(); laeg(L, b('solbrille'), 560, 960, 1. + .02 * u, maske=baand(1240, 1054, .22, .26), k=1.15); return L, O7, 800, kant('solbrille', 560, 960, 1. + .02 * u)
def ey(i):
    a, y, px = (('groen', 940, 260), ('gul2', 940, 820), ('scene', 960, 540))[i]
    def f(t):
        t0 = (O7b, O7c, O7d)[i][0].t[0]; u = t - t0; L = nul(); q = b(a); laeg(L, q, 540, y, .96 * hop(t, t0, .10) + .015 * u, maske=baand(q.shape[1], q.shape[0], .2, .24), k=1.05, slor=8 * (1 - ud(u / .13))); T0 = [O7b[0].t[0], O7c[0].t[0], O7d[0].t[0]]
        return L, [Linje('EY,', [T0[0]], y=400, h=170, b=260, x=75), Linje('EY,', [T0[1]], y=400, h=170, b=260, x=365), Linje('EY', [T0[2]], y=400, h=170, b=230, x=690)][:i + 1], px, None
    return f
O8 = [L_('SVÆRT AT', y=330, h=136)]; O8b = [L_("FORTÆL'", y=1, h=1)]; O9 = [L_('HVORDAN DET', y=318, h=120), L_('FØLES', y=520, h=170)]; O9b = [L_('FOR MIG', y=1480, h=130)]
def strimmel(L, tekst, t0, t, x, y, b_, rot, h=112):
    """et stykke hvidt lys med mørke bogstaver, klistret hen over billedet. Rulles på fra venstre"""
    if t < t0 - .03: return L
    k = ud((t - t0 + .03) / .16); w, st, sx = _pas_(tekst, b_ - 90, h); F = skia.Font(_t(w), st); S = skia.Surface(int(b_), int(h * 1.75)); c = S.getCanvas(); c.clear(0xFF000000); hh = h * 1.75; r = np.random.default_rng(3); p = skia.Path(); n = 26; p.moveTo(4, 8)
    for i in range(n + 1): p.lineTo(4 + (b_ - 8) * k * i / n, 8 + r.uniform(-2, 2))
    for i in range(9): p.lineTo((b_ - 8) * k + r.uniform(-9, 5), 8 + (hh - 16) * i / 8)
    for i in range(n, -1, -1): p.lineTo(4 + (b_ - 8) * k * i / n, hh - 8 + r.uniform(-2, 2))
    for i in range(8, 0, -1): p.lineTo(6 + r.uniform(-3, 6), 8 + (hh - 16) * i / 8)
    p.close(); c.drawPath(p, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); m = S.toarray()[..., 0].astype(f32) / 255; c.clear(0xFF000000); c.translate(45, hh / 2 + h / 2); c.scale(sx, 1); c.save(); c.clipRect(skia.Rect.MakeXYWH(-60, -2000, b_ * k, 4000)); c.drawString(tekst, 0, 0, F, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); c.restore(); q = S.toarray()[..., 0].astype(f32) / 255
    xx = np.arange(m.shape[1], dtype=f32); bu = 14 * np.sin(xx / m.shape[1] * np.pi); my = (np.mgrid[0:m.shape[0], 0:m.shape[1]][0] + bu).astype(f32); mx = np.repeat(xx[None], m.shape[0], 0); m = cv2.remap(m, mx, my, cv2.INTER_LINEAR); q = cv2.remap(q, mx, my, cv2.INTER_LINEAR); fold = np.clip(1 + .05 * cv2.resize(stoej(8, 24, 6, 1.), (m.shape[1], m.shape[0]), interpolation=cv2.INTER_CUBIC), .8, 1.15); G = (m * (1 - .96 * q) * fold)[..., None] * np.array([.88, .94, 1.], f32) * .92; sk = paa(cv2.GaussianBlur(cv2.copyMakeBorder(m, 30, 30, 30, 30, cv2.BORDER_CONSTANT), (0, 0), 9), x + 4, y + 13, 1., rot); L = L * (1 - .7 * sk)[..., None]; return laeg(L, G.astype(f32), x, y, 1., rot, maske=m, oven=True)
import projektor as _p; _pas_ = _p._pas; _t = _p._type
def s8(t):
    u = t - O8[0].t[0]; L = nul(); laeg(L, b('presse_t'), 520, 960, .98 + .012 * u, maske=baand(1300, 1625, .2, .3), k=1.35); L = strimmel(L, "FORTÆL'", O8b[0].t[0], t, 640, 1046, 800, -5 + .4 * u, 112); return L, O8, 300, None
@B_
def _to(): q = b('presse_t').max(2); return q[..., None] * np.array([.30, .62, 1.15], f32), q[..., None] * np.array([1.25, .62, .34], f32)
def s9(t):
    u = t - O9[0].t[0]; L = nul(); a, c = _to(); m = baand(1300, 1625, .2, .3); d = 120 * (1 - .55 * ss(0, 1.1, u)) + 16 * np.sin(5 * t); laeg(L, a, 520 - d, 980, 1.0, maske=m, k=.95, slor=5 + 3 * np.sin(4 * t)); laeg(L, c, 520 + d, 966, 1.03, maske=m, k=.95, slor=5 - 3 * np.sin(4 * t)); return L, O9 + O9b, 640, None
O10 = [L_('OM JEG VIL', y=318, h=120), L_('GØRE DET', y=486, h=130)]; O10b = [L_('IGEN?', y=1500, h=190)]
def s10(t):
    u = t - O10[0].t[0]; L = nul(); q = b('bagfra'); laeg(L, q, 540, 960, .98 + .035 * u, maske=baand(1240, 1388, .2, .26), k=1.25); t1 = O10b[0].t[0]
    if t > t1 - .02: v = ud((t - t1) / .3); L = film(L, 700 * (1 - v), 90 * (1 - v))
    return L, O10 + O10b, 540, kant('bagfra', 540, 960, .98 + .035 * u)
O11 = [L_('HUNDREDE', y=330, h=136)]; O11b = [L_('PROCENT', y=1520, h=150)]
def nedtaelling(L, t, t0, t1, slut, x=540, y=930, R=430):
    """filmens startbånd: cirkler, kryds, en viser der fejer rundt, og tallet i midten"""
    k = np.clip((t - t0) / (t1 - t0), 0, 1); tal = int(round(slut * (k ** 1.0))); fas = (t - t0) / (SLAG) % 1 if k < 1 else 1.; S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0xFF000000); P = lambda w, a=1.: skia.Paint(Color4f=skia.Color4f(1, 1, 1, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    c.drawCircle(x, y, R, P(9)); c.drawCircle(x, y, R * .86, P(9)); c.drawLine(0, y, W, y, P(4, .6)); c.drawLine(x, y - 560, x, y + 560, P(4, .6)); ln = S.toarray()[..., 0].astype(f32) / 255; yy, xx = np.mgrid[0:H, 0:W].astype(f32); v = (np.arctan2(xx - x, -(yy - y)) / (2 * np.pi)) % 1; fej = (v < fas).astype(f32) * (np.hypot(xx - x, yy - y) < 640) * (1 - ss(420, 560, np.abs(yy - y))); c.clear(0xFF000000); s = str(tal); w, st, sx = _pas_(s, 640 if tal > 99 else 420 if tal > 9 else 230, 330); F = skia.Font(_t(w), st); m = F.measureText(s) * sx; c.translate(x - m / 2, y + 330 / 2); c.scale(sx, 1); c.drawString(s, 0, 0, F, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); q = S.toarray()[..., 0].astype(f32) / 255; bl = lambda z: cv2.GaussianBlur(z, (0, 0), 1.8); L = L * (1 - .42 * fej)[..., None]; return L * (1 - .9 * bl(q))[..., None] * (1 - .55 * bl(ln))[..., None] + (bl(ln) * .55 + bl(q) * 1.15)[..., None] * VARM
def s11(t):
    t0, t1 = O11[0].t[0], O11b[0].t[0]; u = t - t0; L = nul(); laeg(L, b('forum'), 560, 950, 1. + .02 * u, maske=baand(1240, 1488, .22, .28), k=1.5); return nedtaelling(L, t, t0, t1, 100), O11 + O11b, 540, None
O12 = [L_('SVÆRT AT', y=330, h=136)]; O12b = [L_("FORTÆL'", y=1, h=1)]; O13 = [L_('HVORDAN DET', y=318, h=120), L_('FØLES', y=520, h=170)]; O13b = [L_('FOR MIG', y=1480, h=130)]
def s12(t): u = t - O12[0].t[0]; L = nul(); laeg(L, b('haette'), 560, 960, 1.0 + .015 * u, maske=baand(1300, 1235, .2, .28), k=1.15); L = strimmel(L, "FORTÆL'", O12b[0].t[0], t, 545, 890, 640, 4 - .4 * u, 100); return L, O12, 760, None
def s13(t): u = t - O13[0].t[0]; L = nul(); laeg(L, b('svaever'), 520 + 10 * u, 960 - 46 * u, 1.02 + .02 * u, rot=1.5 * np.sin(1.7 * u), k=.80); y = np.mgrid[0:H, 0:W][0].astype(f32); L *= (ss(60, 560, y) * (1 - ss(1330, 1800, y)))[..., None]; return L, O13 + O13b, 420, None
O14 = [L_('OM JEG VIL', y=318, h=120), L_('GØRE DET', y=486, h=130)]; O14b = [L_('IGEN?', y=1500, h=190)]
def s14(t):
    u = t - O14[0].t[0]; L = nul(); laeg(L, b('arena'), 540, 960, .96 + .03 * u, maske=baand(1300, 1365, .2, .26), k=1.2); t1 = O14b[0].t[0]
    if t > t1 - .02: v = ud((t - t1) / .3); L = film(L, -700 * (1 - v), 90 * (1 - v))
    return L, O14 + O14b, 700, kant('arena', 540, 960, .96 + .03 * u)
O15 = [L_('HUNDREDE', y=430, h=150)]; O15b = [L_('PROCENT', y=640, h=165)]; SL = O15[0].t[0]
O15e = [Linje('LAMIN', [SL + .02], y=250, h=54, b=300, k=1.1), Linje('LIKE', [SL + .10], y=930, h=92, x=235, b=190), Linje('FØLG', [SL + .22], y=1080, h=92, x=235, b=200), Linje('SKRIV', [SL + .34], y=1230, h=92, x=235, b=230)]
@B_
def _ikoner():
    """hjerte, person og taleboble tegnet som lys"""
    S = skia.Surface(W, H); U = []; P = skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)
    for i in range(3):
        c = S.getCanvas(); c.clear(0xFF000000); c.save(); c.translate(140, (888, 1038, 1188)[i]); c.scale(1.05, 1.05); p = skia.Path()
        if i == 0: p.moveTo(0, 40); p.cubicTo(-66, -4, -48, -48, -22, -48); p.cubicTo(-8, -48, 0, -38, 0, -28); p.cubicTo(0, -38, 8, -48, 22, -48); p.cubicTo(48, -48, 66, -4, 0, 40); p.close(); c.drawPath(p, P)
        elif i == 1: c.drawCircle(0, -24, 23, P); p.moveTo(-46, 40); p.cubicTo(-46, 8, -24, 4, 0, 4); p.cubicTo(24, 4, 46, 8, 46, 40); p.close(); c.drawPath(p, P)
        else: c.drawRoundRect(skia.Rect.MakeXYWH(-50, -46, 100, 66), 14, 14, P); p.moveTo(-26, 16); p.lineTo(-30, 44); p.lineTo(4, 16); p.close(); c.drawPath(p, P)
        c.restore(); U.append(S.toarray()[..., 0].astype(f32) / 255)
    return U
@B_
def _smaa():
    S = skia.Surface(W, H); U = []; F = skia.Font(_t(75.), 58)
    for tx, x, y in (('hvis den ramte', 455, 926), ('for mere', 465, 1076), ('hvad du synes', 495, 1226)): c = S.getCanvas(); c.clear(0xFF000000); c.drawString(tx, x, y, F, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); U.append(S.toarray()[..., 0].astype(f32) / 255)
    return U
def s15(t):
    u = t - SL; L = nul(); laeg(L, b('bagfra'), 540, 1100, 1.06 - .02 * u, maske=baand(1240, 1388, .2, .3), k=.12)
    for i in range(3):
        k = ss(0, .1, u - (.10, .22, .34)[i])
        if k: L += (_ikoner()[i] * k * 1.05 + _smaa()[i] * k * .8)[..., None] * VARM
    return L, O15 + O15b + O15e, 300, None
# ---------- tidslinjen ----------
t_ = lambda o, d=.05: o[0].t[0] - d
SC = [(0., s1), (t_(O1c), s1c), (t_(O2), s2), (t_(O3), s3), (t_(O3b), s3b), (t_(O4), s4), (t_(O4b), s4b), (t_(O4c), s4c), (t_(O5), s5), (t_(O6), s6), (t_(O7), s7), (t_(O7b), ey(0)), (t_(O7c, .02), ey(1)), (t_(O7d, .02), ey(2)), (t_(O8), s8), (t_(O9), s9), (t_(O10), s10), (t_(O11), s11), (t_(O12), s12), (t_(O13), s13), (t_(O14), s14), (t_(O15), s15)]
UBLITZ = {ey(1), }
MAERKAT = 'POV: nogen spørger, hvordan du har det'
@B_
def _maerkat():
    f = HER + '/../../../ting/ttf/'; c0 = [q for q in os.listdir(f) if 'inter' in q.lower() and 'bold' in q.lower()] or [q for q in os.listdir(f) if 'inter' in q.lower()]; F = skia.Font(skia.Typeface.MakeFromFile(f + sorted(c0)[0]), 43); F.setSubpixel(True); w = F.measureText(MAERKAT); S = skia.Surface(W, 110); c = S.getCanvas(); c.clear(0); c.drawRoundRect(skia.Rect.MakeXYWH(540 - w / 2 - 34, 8, w + 68, 88), 30, 30, skia.Paint(Color=0xE0101010, AntiAlias=True)); c.drawString(MAERKAT, 540 - w / 2, 67, F, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); a = S.toarray().astype(f32) / 255; return a[..., :3], a[..., 3:]
@B_
def _vand():
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0xFF000000); F = skia.Font(_t(75.), 33); w = sum(F.measureText(q) + 7 for q in 'RAPFRADK') - 7; x = 540 - w / 2
    for q in 'RAPFRADK': c.drawString(q, x, 1600, F, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); x += F.measureText(q) + 7
    return S.toarray()[..., 0].astype(f32) / 255
def billede(n):
    t = (n % N) / 30 + 1e-4; i = max(j for j, (a, _) in enumerate(SC) if a <= t); a, f = SC[i]; L, o, px, hk = f(t); u = t - a; z = SC[i + 1][0] if i + 1 < len(SC) else T; hurtig = z - a < .4 or (i and a - SC[i - 1][0] < .4)
    if u < .12 and i and not hurtig: v = 1 - ud(u / .12); L = film(L, -90 * v * (1 if i % 2 else -1), 46 * v)      # filmen hopper på plads
    k = (.9 if not hurtig else .35) * np.exp(-u / .22) + .07; e = max(0, 1 - (z - t) / .12); st = (1 - .55 * e) if not hurtig else 1.; k += (.9 if z == T else .35) * e * (not hurtig); q = ss(T - .24, T - .03, t); st = 1 - .995 * q if z == T else st; L = film(L, -70 * q, 40 * q) if z == T and q > 0 else L      # lampen går ned, og filmen starter i samme mørke
    if i == 0 and u < .3: st *= .07 + .93 * ss(0, .3, u)
    O = faerdig(L, o, t, T, (px, k), hk, st, n=n)
    if t < 4.0: mk = min(1, (4.0 - t) / .2, (t + .03) / .16); q, al = _maerkat(); y0 = 1660; O[y0:y0 + 110] = O[y0:y0 + 110] * (1 - al * mk) + q * mk
    m = _vand()[..., None]; return ud8(O * (1 - .16 * m) + .16 * m * .75)
if __name__ == '__main__':
    import subprocess
    if sys.argv[1] == 'ark':
        n = [int(q) for q in sys.argv[3].split(',')] if len(sys.argv) > 3 else [int((i + .5) * N / 48) for i in range(48)]; k = int(sys.argv[4]) if len(sys.argv) > 4 else 12; A = [cv2.resize(billede(q), (216, 384) if len(n) > 12 else (432, 768), interpolation=cv2.INTER_AREA) for q in n]; cv2.imwrite(sys.argv[2], np.vstack([np.hstack(A[i:i + k]) for i in range(0, len(A), k)]), [1, 90])
    elif sys.argv[1] == 'stil':
        for q in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}{int(q):04d}.png', cv2.resize(billede(int(q)), (270, 480), interpolation=cv2.INTER_AREA))
    elif sys.argv[1] == 'del':
        a, z, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-threads', '2', f], stdin=subprocess.PIPE)
        for q in range(a, min(z, N)): p.stdin.write(billede(q).tobytes())
        p.stdin.close(); p.wait(); print('faerdig', a, z)

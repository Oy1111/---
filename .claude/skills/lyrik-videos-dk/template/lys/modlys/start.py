"""ENTRÉ (Anton Westerlin, Lamin, Ozzy): coveret er hele verdenen. Ét scenelys i rød røg, publikum foran, og ordene er selve lyset.
   LYS_ROD=mappe python3 start.py stil MAPPE/ n1 n2 ... [stor]      LYS_ROD=mappe python3 start.py del a b ud.mp4"""
from motor import *
from motor import staa, _env, _pf, _fotog, _led, _roeg, _mm, _ordm, _foto
from stil import *
import stil, seddel, udklip, skaerme, maerker, math, subprocess
from lys import vandmaerke, maerkat, whip
from overgang import OV
import motor; tegn = motor.tegn; udp = lambda q, p: 1 - (1 - np.clip(q, 0, 1)) ** p
O = json.load(open(ROD + 'ord.json')); f_ = lambda s: (s - T0) * 1.0002
TT = lambda i, j: O[i][j][1]
SLAG = 60 / 108.
fase = lambda t: ((t + T0 - .04) % SLAG) / SLAG
puls = lambda t, f=5.: float(np.exp(-fase(t) * f)); takt = lambda t: ((t + T0 - .588) % (4 * SLAG)) / (4 * SLAG)
hop = lambda t, a=12: a * math.sin(math.pi * min(1, fase(t) * 1.25)) ** 2
rok = lambda t, a=1., s=0: a * (math.sin(2 * math.pi * 3 * t / (N / FPS) * 4 + s) + .5 * math.sin(2 * math.pi * 7 * t / (N / FPS) * 3 + 2 * s))
def rk(i, s, y, st, til, fra=-9, tid=None, foer=0., tidl=None, **kw):
    """en række af linje i. s = 'ord:0 ord:1': teksten og nummeret på det ord i ordtiderne, der tænder den"""
    U = []
    for q in s.split(' '): o, j = q.rsplit(':', 1); U.append((o.replace('_', ' '), TT(i, int(j)) - foer - (tidl or {}).get(int(j), 0) if tid is None else tid + .0 * int(j)))
    return Rk(y, st, U, til, fra=fra, **kw)
E_af = lambda g, loft=.955: -np.log(1 - np.clip(g, 0, loft))
# ---------------------------------------------------------------- telefonen (rigtigt foto: hænder med indgangsarmbånd)
SKQ = f32([[729.5, 348.5], [912, 348.5], [909.5, 719], [730.5, 719]])
@lru(1)
def _tlf():
    I = cv2.imread(ROD + 'pex/p17964711.jpg').astype(f32) / 255; g = cv2.cvtColor(I, cv2.COLOR_BGR2GRAY); r = I[..., 2]; g = .55 * g + .45 * r; h, w = g.shape; x, y = gitter(w, h)
    F = np.zeros((h * 2, w * 2), f32); P_ = [(2 * (640 + a / 2.6), 2 * (320 + b / 2.6)) for a, b in ((735, 985), (700, 962), (640, 938), (575, 912), (520, 899), (478, 897), (446, 910), (428, 930), (430, 955), (452, 975), (500, 1000), (560, 1030), (640, 1062), (735, 1090))]
    cv2.fillPoly(F, [np.int32(P_)], 1.); F = cv2.GaussianBlur(cv2.resize(F, (w, h), interpolation=cv2.INTER_AREA), (0, 0), .8); G = np.clip((g - .03) / .80, 0, 1) ** 1.25; return G, F
@lru(1)
def _rundt(): S = skia.Surface(804, 1744); c = S.getCanvas(); c.clear(0); c.drawPath(rund_(3, 3, 798, 1738, 92), skia.Paint(AntiAlias=True, Color=0xffffffff)); return S.toarray()[..., 3].astype(f32) / 255
def _skaerm(fn, h_=872):
    S = skia.Surface(804, 1744); c = S.getCanvas(); c.clear(skia.ColorBLACK); c.scale(2, 2); c.save(); c.clipPath(rund_(0, 0, 402, 872, 44), True); fn(c); c.restore(); p = skia.Paint(AntiAlias=True, Color=0xff000000); c.drawRoundRect(skia.Rect.MakeXYWH(141, 12, 120, 34), 17, 17, p); return S.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(f32) / 255
def rund_(x, y, w, h, r): q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)); return q
def telefon(t, skaerm, rk_, u=0., y=1010, sk=2.3, ryst=0., lysE=1., px=820., py=532., bund=1.):
    """hele billedet er fotoet. skaerm(c) tegner på 402 x 872"""
    G, F = _tlf(); k = K(t if t < 30 else t - N / FPS, .02); k.t = t; sk = sk * (1 + .012 * math.sin(2 * math.pi * t / (N / FPS) * 6)); x0 = 540 + rok(t, 5) + ryst * math.sin(t * 95) * 7 - px * sk; y0 = y + rok(t, 5, 1.3) + ryst * math.sin(t * 81 + 1) * 4 - py * sk; g = paa_plads(G, x0, y0, sk); op_ = ss(0, 620, Y_)
    k.E = E_af(.86 * g) * (.30 + .85 * op_) * lysE * (1 + .22 * puls(t)) * (.75 + .5 * op(k.n)) + .02; ordlys(k, rk_, t, py=300)
    k.E *= 1 - .75 * ss(1360, 1560, Y_); S = _skaerm(skaerm); Q = SKQ * sk + f32([x0, y0]); M = cv2.getPerspectiveTransform(f32([[0, 0], [804, 0], [804, 1744], [0, 1744]]), Q); I = cv2.warpPerspective(S, M, (W, H), flags=cv2.INTER_AREA); a = cv2.warpPerspective(_rundt(), M, (W, H), flags=cv2.INTER_LINEAR); fi = paa_plads(F, x0, y0, sk); a = a * (1 - fi)
    k.E = k.E * (1 - a) + a * .01; lysL = cv2.GaussianBlur(ned((I @ LUM) * a), (0, 0), 14); k.E += op(lysL) * .30 * (1 - a); k.farve(np.clip(I, 0, 1) ** 1.05 * f32((1., .93, .90)) * a[..., None] * .95, a); return k
skaerme._hjem = lambda *a, **k: None
@lru(1)
def _tapet():
    I = cv2.imread(ROD + 'w/cover1000.jpg')[..., ::-1]; I = cv2.resize(I, (872, 872), interpolation=cv2.INTER_AREA)[:, 330:732]; return skia.Image.fromarray(np.dstack([I, np.full(I.shape[:2], 255, np.uint8)]).copy(order='C'), colorType=skia.kRGBA_8888_ColorType)
def _laas(c, beskeder, t, ur='22:14', dato='fredag 7. marts'):
    c.drawImage(_tapet(), 0, 0); skaerme.laas(c, 402, 800, ur, beskeder, t, dato)
# ---------------------------------------------------------------- scenerne. t = filmtid, u = tid i scenen
def s_tlf(t, u, e):
    B = [(TT(0, 0) + .02, 'instagram', 'Instagram', 'har sendt dig en besked'), (TT(0, 0) + .42, 'tiktok', 'TikTok', '12 nye notifikationer'), (TT(0, 3), 'snapchat', 'Snapchat', 'Ny snap'), (TT(0, 4), 'whatsapp', 'WhatsApp', '4 nye beskeder')]
    r = staa(105, rk(0, 'NOTIFIKATIONER:0', 262, 200, e, 0), rk(0, 'PÅ:1 MIN:2 SNAPCHAT:3', 418, 118, e, 0), rk(0, 'WHATSAPP:4', 572, 118, e, 0), luft=26); ry = sum(np.exp(-(t - b[0]) * 9) * (t > b[0]) for b in B); return telefon(t, lambda c: _laas(c, B, t), r, u, ryst=.6 * ry)
@lru(1)
def _lamper():
    r = np.random.default_rng(8); return [(r.uniform(30, 1050), 1010 + 430 * r.uniform(0, 1) ** 1.3, r.uniform(5, 13), r.uniform(0, 1)) for _ in range(46)]
def lamper(k, p, t, st=5.):
    A = np.zeros((h4, w4), f32)
    for i, (x, y, r, q) in enumerate(_lamper()):
        a = np.clip((p - q) * 9, 0, 1) * (1 + .15 * math.sin(t * 9 + i)); 
        if a > 0: cv2.circle(A, (int((x + rok(t, 3, i)) * 4), int((y - hop(t + i * .03, 8)) * 4)), int(r * 4), float(a), -1, cv2.LINE_AA, 4)
    k.E += op(cv2.GaussianBlur(A, (0, 0), .7) * st + cv2.GaussianBlur(A, (0, 0), 7) * 1.6)
def s_opladt(t, u, e):
    k = K(t, .20, [(540, 1130, 520, 210, .9)]); a, b = TT(1, 3), TT(1, 4) + .22; p = d_(t, a, b); fy = lambda t, X, Y, r: ss(-14, 14, Y - (r.y + 6 - (r.st * KAP + 12) * p))
    ordlys(k, staa(120, rk(1, 'MAN:0 ER:1 FRISK:2', 270, 170, e, f_(11.4)), rk(1, 'HELT:3', 440, 150, e, f_(11.4)), rk(1, 'OPLADT:4', 790, 460, e, f_(11.4), fyld=fy)), t); publikum(k, 'm14084', 5.2 + u, y=1010, sk=1.95, x=.40, top=.27, hop=hop(t)); lamper(k, .08 + .95 * d_(t, TT(1, 0), b), t); return k
@lru(4)
def _ild(n): return np.load(ROD + f'mat/ild{n}.npy', mmap_mode='r')
def ild(k, ts, n='52284', x=0, y=0, sk=2., st=2.6, sx=None, m=None):
    A = _ild(n); a = A[int(ts * 30) % len(A)].astype(f32) / 255; U = cv2.warpAffine(a, f32([[sx or sk, 0, x], [0, sk, y]]), (W, H), flags=cv2.INTER_CUBIC, borderValue=0); U = np.clip(U, 0, 1) ** 1.2 * (1 if m is None else m); k.E += U * st + op(cv2.GaussianBlur(ned(U), (0, 0), 16)) * .5 * st; return U
def s_varm(t, u, e):
    k = K(t, .22, [(560, 1290, 420, 260, 1.5)], v=.75); ild(k, .9 + u, y=380 - 60 * u, sk=2.05, st=2.3); g = ud(d_(t, TT(2, 8) - .10, TT(2, 8) + .06)); fr = f_(12.8)
    ordlys(k, staa(120, rk(2, 'VARM:0 D:1', 470, 380, e, fr), rk(2, "VIL:2 HA':3 JEG:4 SKA':5 TA':6", 612, 120, e, fr), rk(2, 'GODT:7 FAT:8', 850, 236, e, fr)), t); publikum(k, 'm48507', 4.6 + u, y=1150, sk=1.6, x=.6, top=.45, hop=hop(t), dis=.14)
    haender(k, [han(bland(ved(AABEN, led=(0, 0)), NAEVE, g), 560 + rok(t, 6), 1600 - 40 * g + 90 * (1 - ud(d_(u, 0, .5))), 520, 8, 14 - 20 * g, -8)], 3.0, .16, 1700); k.eks = 1 - .35 * g * (1 - d_(t, TT(2, 8) + .06, TT(2, 8) + .3)); return k
def seddel_(k, x, y, b, v=1000, slor=0., mange=None, **kw):
    """en seddel (eller mange = [(x, y, b, dict)]) med lyset igennem papiret"""
    rgb, a = tegn(lambda c: [seddel.en(c, x_, y_, b_, v, **q) for x_, y_, b_, q in (mange or [(x, y, b, kw)])]); L = np.where(a > 0, (rgb @ LUM) / np.maximum(a, 1e-3), 0)
    if slor: L, a = cv2.GaussianBlur(L * a, (0, 0), slor), cv2.GaussianBlur(a, (0, 0), slor); L = L / np.maximum(a, 1e-3)
    bagl = op(cv2.GaussianBlur(ned(np.minimum(k.E, 3)), (0, 0), 9)); k.E = k.E * (1 - a) + a * (.03 + (np.clip(L, 0, 1) ** 2.0) * (.34 + .62 * bagl)); return a
def s_kontant(t, u, e):
    k = K(t, .30, [(500, 1040, 430, 330, 2.6)]); fr = f_(15.16); ordlys(k, staa(120, rk(3, "JEG:0 VIL:1 HA':2", 270, 170, e, fr), rk(3, 'KONTANT:3', 590, 400, e, fr)), t); publikum(k, 'm14084', 2.2 + u, y=1130, sk=1.9, x=.55, top=.30, hop=hop(t)); i = ud(d_(t, TT(3, 3) - .32, TT(3, 3) + .05)); X, Y = 545 + rok(t, 6), 985 + 620 * (1 - i) - hop(t, 10)
    seddel_(k, X, Y, 860, rx=16, ry=-14 + rok(t, 5), rz=-13 + rok(t, 1.5), boej=.05 + .02 * math.sin(t * 5), fase=t * 3); haender(k, [han(KNIB, X + 306, Y + 372, 430, 4, 24, -14 + rok(t, 1.4), False)], 2.2, .14, 1700); return k
def s_dagnat(t, u, e):
    n = ud(d_(t, TT(3, 8) - .06, TT(3, 11) + .05)); cx, cy, R = 540, 960, 430; k = K(t, .30 * (1 - .72 * n), []); d = np.hypot(X_ - cx, Y_ - cy) + 26 * (op(k.n) - .5); k.E += 3.2 * (1 - ss(R - 10, R + 14, d)) + .9 * np.exp(-np.maximum(d - R, 0) / 130) * (.6 + .8 * op(k.n)); mx = cx + 1080 * (1 - n); dm = np.hypot(X_ - mx, Y_ - cy); k.E *= 1 - .985 * (1 - ss(R - 22, R - 6, dm)); fr = f_(16.2); s1 = TT(3, 8) - .12
    A = [rk(3, 'OVENPÅ:4 EN:5 HÅRD:6', 340, 190, s1, fr), rk(3, 'DAG:7', 1165, 480, s1 + .12, 99, sort=True)] if t < s1 + .16 else []; B = [rk(3, 'PÅ:8 EN:9 HÅRD:10', 340, 190, e, s1 + .1), rk(3, 'NAT:11', 1165, 480, e, 99)] if t > s1 + .1 else []; ordlys(k, A + B, t, py=960, glod=.8); publikum(k, 'm48507', 6.5 + u, y=1180, sk=1.75, x=.45, top=.52, hop=hop(t)); return k
@lru(1)
def _by():
    """København i silhuet: Vor Frelsers, Marmorkirken, rådhuset, Rundetårn, Christiansborg og huse"""
    P = skia.Path(); R = lambda x, y, w, h: P.addRect(skia.Rect.MakeXYWH(x, y, w, h)); po = lambda *q: P.addPoly([skia.Point(*a) for a in q], True); r = np.random.default_rng(4); x = -20
    while x < 1100: w = r.uniform(46, 96); h = r.uniform(150, 250); R(x, 1600 - h, w + 1, 900); po((x - 3, 1600 - h), (x + w * .16, 1600 - h - 42), (x + w * .84, 1600 - h - 42), (x + w + 3, 1600 - h)); (R(x + w * .3, 1600 - h - 74, 12, 40) if r.random() < .6 else None); x += w
    # Vor Frelsers: snoet spir
    X = 235; R(X - 52, 1120, 104, 700); R(X - 62, 1112, 124, 14); R(X - 40, 1040, 80, 80); R(X - 47, 1034, 94, 9)
    for i in range(9): q = i / 9; w = 37 * (1 - q) ** 1.05 + 3; y = 1034 - i * 32; po((X - w, y), (X + w, y - 9), (X + w * .86, y - 34), (X - w * .86, y - 25)); po((X - w - 6, y + 2), (X + w + 6, y - 11), (X + w + 6, y - 17), (X - w - 6, y - 4))
    R(X - 2.5, 706, 5, 60); P.addCircle(X, 730, 11); R(X - 9, 700, 18, 4)
    # Marmorkirken
    X = 530; R(X - 120, 1290, 240, 500); R(X - 96, 1216, 192, 80); P.addArc(skia.Rect.MakeXYWH(X - 100, 1086, 200, 262), 180, 180); R(X - 20, 1040, 40, 60); P.addArc(skia.Rect.MakeXYWH(X - 22, 1018, 44, 50), 180, 180); R(X - 2, 976, 4, 50); R(X - 10, 992, 20, 4)
    # rådhuset
    X = 800; R(X - 40, 1010, 80, 800); R(X - 47, 1004, 94, 12); R(X - 31, 950, 62, 56); po((X - 37, 952), (X + 37, 952), (X + 8, 850), (X - 8, 850)); R(X - 2, 800, 4, 54); [po((X + s * 40 - 7, 1008), (X + s * 40 + 7, 1008), (X + s * 40, 966)) for s in (-1, 1)]
    # Rundetårn
    X = 392; R(X - 46, 1236, 92, 500); R(X - 52, 1230, 104, 8); [R(X - 50 + 12 * i, 1210, 2.5, 22) for i in range(9)]; R(X - 50, 1209, 100, 3); P.addArc(skia.Rect.MakeXYWH(X - 19, 1180, 38, 60), 180, 180)
    # Christiansborg
    X = 980; R(X - 44, 1150, 88, 700); R(X - 52, 1143, 104, 10); po((X - 40, 1145), (X + 40, 1145), (X + 22, 1070), (X - 22, 1070)); R(X - 18, 1030, 36, 44); po((X - 20, 1032), (X + 20, 1032), (X + 3, 930), (X - 3, 930)); R(X - 1.5, 890, 3, 42)
    S = skia.Surface(W, 2300); c = S.getCanvas(); c.clear(0); c.drawPath(P, skia.Paint(AntiAlias=True, Color=0xffffffff)); return S.toarray()[..., 3].astype(f32) / 255
def s_landet(t, u, e):
    k = K(t, .30, [(520, 1040, 600, 330, 2.5)]); fr = f_(18.66); ordlys(k, staa(120, rk(4, 'LANDET:0', 470, 380, e, fr), rk(4, 'LIGGER:1 SÅDAN:2 AT:3', 640, 160, 99, fr, tidl={3: .1})), t); i = ud(d_(t, TT(4, 0) - .1, TT(4, 0) + .55)); m = cv2.warpAffine(_by(), f32([[1, 0, 0], [0, 1, 40 + 900 * (1 - i) - 26 * u]]), (W, H)); m = cv2.GaussianBlur(m, (0, 0), sigmaX=1.6, sigmaY=1.6 + 24 * (1 - i)); k.bag(1 - m, .20, 1500, 1800); publikum(k, 'm48507', 1.2 + u, y=1400, sk=1.35, x=.5, top=.62, hop=hop(t)); return k
def s_alt(t, u, e):
    k = K(t, .34, [(480, 1080, 600, 420, 2.9)]); fr = f_(19.86); ordlys(k, staa(120, rk(5, 'NÅR:0 ALT:1', 400, 330, e, fr), rk(5, 'KOMMER:2 TIL:3', 580, 190, e, fr), rk(5, 'ALT:4', 960, 400, 99, fr, foer=.14)), t); publikum(k, 'm14106', .22 + .45 * u, y=960, sk=1.75, x=.55, top=.16, hop=hop(t, 22), slor=(0, 6)); return k
def regn(k, ts, n, b, seed, slor, fald=1., foran=False):
    r = np.random.default_rng(seed); M = []
    for i in range(n):
        x, y0, f, ry, rx, rz, bo = r.uniform(-60, 1140), r.uniform(0, 1), r.uniform(.8, 1.25), r.uniform(150, 380) * r.choice([-1, 1]), r.uniform(-60, 60), r.uniform(-50, 50), r.uniform(.04, .09); y = ((y0 + fald * f * ts) % 1.25) * 2500 - 420; M.append((x + 60 * math.sin(ts * 2 + i), y, b * r.uniform(.8, 1.2), dict(rx=rx + 60 * ts, ry=ry * ts + 40 * i, rz=rz + 30 * math.sin(ts * 1.7 + i), boej=bo, fase=i)))
    seddel_(k, 0, 0, 0, slor=slor, mange=M)
def s_omsat(t, u, e):
    k = K(t, .30, [(540, 1100, 520, 400, 2.6)]); regn(k, .3 + u * .42, 30, 250, 3, 0); publikum(k, 'm14084', 7.2 + u, y=1080, sk=1.9, x=.42, top=.30, hop=hop(t)); regn(k, .52 + u * .75, 7, 480, 12, 4, 1.); fr = f_(20.98); ordlys(k, staa(120, rk(6, "SKA':0 VI:1 HA':2", 330, 200, e, fr), rk(6, 'OMSAT:3 FOR:4', 640, 330, e, fr)), t); return k
@lru(1)
def _lv():
    S = skia.Surface(W, 2400); c = S.getCanvas(); c.clear(0); im = maerker.logobillede('louis-vuitton', None, '#ffffff', 300)
    for j in range(12):
        for i in range(-1, 6): b = 118; h = b * im.height() / im.width(); x, y = i * 226 + (113 if j % 2 else 0), j * 200; c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, b, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    return cv2.GaussianBlur(S.toarray()[..., 3].astype(f32) / 255, (0, 0), 2.4)
@lru(1)
def _rolex(): I = cv2.imread(SK + 'ting/maerker/foto/rolex.webp', -1).astype(f32) / 255; return I[..., :3] @ LUM[::-1], I[..., 3]
def s_finere(t, u, e):
    k = K(t, .24, [(560, 1150, 420, 420, 2.1)]); L = cv2.warpAffine(_lv(), cv2.getRotationMatrix2D((540, 1000), -12, 1.05).astype(f32) + f32([[0, 0, 30 * u], [0, 0, -260 - 46 * u]]), (W, H)); k.E += L * (.35 + .9 * op(k.n)) * .62 * ss(0, .3, u) * (1 + .5 * puls(t)); fr = f_(22.6)
    ordlys(k, staa(120, rk(7, "FOR:0 JEG:1 VIL:2 HA':3 DE:4", 260, 140, e, fr), rk(7, 'FINERE:5 TING:6', 520, 300, e, fr), rk(7, 'I:7 LIVET:8', 690, 160, e, fr)), t); i = ud(d_(t, TT(7, 5) - .3, TT(7, 5) + .12)); X, Y = 585 + rok(t, 5), 1290 + 700 * (1 - i) - hop(t, 8); v = 9 + rok(t, 1.2)
    a_ = math.radians(v); haender(k, [han(NAEVE, X + 150 * math.sin(a_), Y - 150 * math.cos(a_) + 40, 640, 0, 0, v)], 2.6, .16, 1750); g, al = _rolex(); s_ = .45; h, w = g.shape; R = cv2.getRotationMatrix2D((w / 2, h * .43), -v, s_); R[:, 2] += (X - w / 2, Y + 130 - h * .43); G = cv2.warpAffine(g, R, (W, H), flags=cv2.INTER_AREA); A = cv2.warpAffine(al, R, (W, H), flags=cv2.INTER_AREA); x_, y_ = X, Y + 130; q = np.abs(-(X_ - x_) * math.sin(-a_) * -1 + (Y_ - y_) * math.cos(a_)); q = np.abs((Y_ - y_) * math.cos(a_) - (X_ - x_) * math.sin(a_)); A = A * (1 - ss(170, 215, q)); k.E = k.E * (1 - A) + A * (.02 + 1.35 * G ** 1.5 * (1 + 1.4 * np.exp(-((X_ + Y_ * .4 - (300 + 1500 * d_(t, TT(7, 5), TT(7, 8) + .3))) / 70) ** 2))); return k
def skaerm_(t, u, e, foto, sx, sy, sk, y, rk_, pub=('m48507', 3., .5), r=None, bund=.24, styrke=2.0, tone=(.03, .9, 1.25), spejl=False, kilder=(), puby=1160, dug=.35, kant=260):
    k = K(t, bund, list(kilder)); z = 1 + .035 * u; storskaerm(k, foto, sx, sy, sk * z, r or (0, y - 640, 1080, y + 640), styrke * (1 + .14 * puls(t)), tone=tone, spejl=spejl, dug=dug, kant=kant); ordlys(k, rk_, t); publikum(k, pub[0], pub[1] + u, y=puby, sk=1.7, x=pub[2], top=.45, hop=hop(t)); return k
def s_hustler(t, u, e): fr = f_(25.1); return skaerm_(t, u, e, 'pex/y3.jpg', 840, 330, 1.85, 1010, staa(100, rk(7, 'SÅ:9 JEG:10', 235, 140, e, fr), rk(7, 'HUSTLER:11', 520, 330, e, fr)), ('m48507', 2., .5), r=(0, 480, 1080, 1700))
def s_krus(t, u, e):
    k = K(t, .30, [(540, 1060, 430, 420, 2.7)]); m = TT(8, 7) - .10; fr = f_(26.82); A = staa(120, rk(8, "SE:0 MIG:1 HÆLD':2", 330, 230, m, fr), rk(8, 'I:3 MIT:4 KRUS:5 OG:6', 580, 270, m, fr)) if t < m + .12 else []; B = staa(120, rk(8, "BÆL':7", 330, 380, e, m + .05), rk(8, 'DET:8 NED:9', 600, 300, e, m + .05)) if t > m + .05 else []; ordlys(k, A + B, t); publikum(k, 'm14084', 1.0 + u, y=1170, sk=1.85, x=.6, top=.32, hop=hop(t))
    fyl = ud(d_(t, TT(8, 2), TT(8, 5) + .15)) * (1 - blod(d_(t, TT(8, 7) - .02, TT(8, 9) + .12))); tip = blod(d_(t, TT(8, 6) - .05, TT(8, 7) + .15)); X, Y = 540 + rok(t, 5), 1120 - 40 * tip - hop(t, 6); b0, b1, hh = 118, 158, 430
    haender(k, [han(p((4, 34, 34, 20), (0, 36, 34, 20), (-4, 38, 36, 20), (-9, 42, 38, 22), (40, 30, 0, 14, 16)), X + 216, Y + 250, 440, 0, 62, -62 + 16 * tip)], 2.4, .16, 1750)
    def g(c):
        c.save(); c.translate(X, Y); c.rotate(-24 * tip); P_ = lambda a, st=0: skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*a), **(dict(Style=skia.Paint.kStroke_Style, StrokeWidth=st) if st else {})); q = skia.Path(); q.moveTo(-b1, -hh / 2); q.lineTo(b1, -hh / 2); q.lineTo(b0, hh / 2); q.lineTo(-b0, hh / 2); q.close(); c.drawPath(q, P_((.50, .50, .50, .62))); c.save(); c.clipPath(q, True); c.rotate(24 * tip); yl = hh / 2 - (hh - 50) * fyl; c.drawRect(skia.Rect.MakeLTRB(-400, yl, 400, 500), P_((.30, .30, .30, .97))); c.drawRect(skia.Rect.MakeLTRB(-400, yl - 4, 400, yl + 9), P_((.9, .9, .9, .9))); r = np.random.default_rng(3)
        for i in range(34): yy = hh / 2 - ((r.uniform() + t * r.uniform(.3, .8)) % 1) * (hh - 50) * fyl; c.drawCircle(r.uniform(-150, 150), yy, r.uniform(2, 6), P_((.8, .8, .8, .7)))
        c.restore(); [c.drawLine(-b1 + (b1 - b0) * v, -hh / 2 + hh * v, b1 - (b1 - b0) * v, -hh / 2 + hh * v, P_((.95, .95, .95, .35), 3)) for v in (.30, .36, .80)]; c.drawOval(skia.Rect.MakeXYWH(-b1, -hh / 2 - 15, 2 * b1, 30), P_((.97, .97, .97, .95), 9)); c.drawLine(-b1 + 26, -hh / 2 + 26, -b0 + 16, hh / 2 - 26, P_((1, 1, 1, .55), 10)); c.drawPath(q, P_((.12, .12, .12, .8), 4)); c.restore()
        s_ = d_(t, TT(8, 2) - .1, TT(8, 2) + .08) * (1 - d_(t, TT(8, 5) + .02, TT(8, 5) + .16))
        if s_ > 0: y0 = 800 + 260 * d_(t, TT(8, 5) + .02, TT(8, 5) + .16); w = [14 + 5 * math.sin(yy * .02 + t * 30) for yy in range(0, 60)]; q = skia.Path(); ys = np.linspace(y0, Y + hh / 2 - (hh - 50) * fyl, 60); [(q.moveTo if i == 0 else q.lineTo)(X - 20 - w[i] + 5 * math.sin(i * .2 + t * 20), ys[i]) for i in range(60)]; [q.lineTo(X - 20 + w[i] + 5 * math.sin(i * .2 + t * 20), ys[i]) for i in range(59, -1, -1)]; c.drawPath(q, P_((.36, .36, .36, .95)))
        fl = blod(d_(t, TT(8, 0) - .1, TT(8, 2) - .05)) * (1 - blod(d_(t, TT(8, 5) + .02, TT(8, 5) + .22)))
        if fl > 0:
            c.save(); c.translate(X - 14 - 330 * (1 - fl), 800 - 150 * (1 - fl)); c.rotate(118 * fl + 20 * (1 - fl)); q = skia.Path(); q.moveTo(-17, 0); q.lineTo(-17, 120); q.cubicTo(-17, 190, -62, 200, -62, 270); q.lineTo(-62, 560); q.lineTo(62, 560); q.lineTo(62, 270); q.cubicTo(62, 200, 17, 190, 17, 120); q.lineTo(17, 0); q.close(); c.drawPath(q, P_((.22, .22, .22, .93))); c.drawRect(skia.Rect.MakeLTRB(-62, 330, 62, 480), P_((.5, .5, .5, .8))); c.drawLine(-44, 260, -44, 540, P_((.9, .9, .9, .5), 7)); c.drawRect(skia.Rect.MakeLTRB(-21, 0, 21, 22), P_((.05, .05, .05, .9))); c.restore()
    rgb, a = tegn(g); L = (rgb @ LUM) / np.maximum(a, 1e-3); bagl = op(cv2.GaussianBlur(ned(np.minimum(k.E, 3)), (0, 0), 7)); k.E = k.E * (1 - a) + a * (np.clip(L, 0, 1) ** 1.6 * (.42 + .75 * bagl) + .02); return k
def s_flous(t, u, e):
    k = K(t, .24, [(540, 1060, 170, 170, 3.4, 1.2, .3)]); z0 = u * 3.0; ring = 7; M = []
    for j in range(17, 0, -1):
        z = j - z0 % 1; i = j + int(z0); d = 1.9 / (z * .42 + .12)
        for q in range(ring):
            a = (q + .5 * (i % 2)) / ring * 2 * math.pi + .10 * i + .12 * t; R = 300 * d * .62; b = 168 * d
            if b > 1700 or b < 14: continue
            M.append((540 + R * math.cos(a), 1060 + R * 1.12 * math.sin(a), b, dict(rx=30 * math.sin(i * 1.7 + q + t * 2), ry=26 * math.cos(i * 2.3 + q * 2 + t * 2), rz=math.degrees(a) + 90 + 14 * math.sin(i * 3 + q), boej=.05, fase=i + q)))
    seddel_(k, 0, 0, 0, mange=M)
    m = TT(9, 7) - .08; fr = f_(29.08); A = staa(120, rk(9, 'SE:0 MIG:1 SØRGE:2 FOR:3', 300, 170, m, fr), rk(9, "DER':4 FLOUS:5 I:6", 600, 320, m, fr)) if t < m + .12 else []; B = staa(120, rk(9, 'UENDELIGHED:7', 580, 330, e, m + .05)) if t > m + .05 else []; q = np.exp(-((Y_ - 420) / 330) ** 2); k.E *= 1 - .72 * q; ordlys(k, A + B, t, px=540, py=1040); k.E *= 1 - .8 * ss(1390, 1700, Y_); return k
def s_selv(t, u, e):
    k = K(t, .14, []); storskaerm(k, 'pex/y1.jpg', 745 - 6 * u, 330, 1.36, (0, 420, 1080, 1640), 2.5, p=0, tone=(.05, .86, 1.25), dug=.12, kant=180); fr = f_(31.08); ordlys(k, staa(120, rk(10, "HAR:0 IK':1 BRUG:2 FOR:3 NOGEN:4", 235, 140, e, fr), rk(10, "TIL:5 AT:6 BOOST':7 MIN:8", 380, 140, e, fr), rk(10, 'SELVTILLID:9', 640, 330, e, fr)), t); k.E *= 1 - .8 * ss(1330, 1500, Y_); return k
@lru(1)
def _bmw(): I = cv2.imread(SK + 'ting/maerker/foto/bmw.webp', -1).astype(f32) / 255; return I[..., :3] @ LUM[::-1], I[..., 3]
def s_solen(t, u, e):
    ned_ = blod(d_(t, TT(11, 9) - .1, TT(11, 10) + .35)); cy = 1010 + 250 * d_(t, f_(33.3), TT(11, 9)) * .3 + 420 * ned_; R = 300; hz = 1270; k = K(t, .34 * (1 - .45 * ned_), [], v=.55); d = np.hypot(X_ - 400, Y_ - cy) + 10 * (op(k.n) - .5); k.E += (3.4 * (1 - ss(R - 6, R + 8, d)) + 1.1 * np.exp(-np.maximum(d - R, 0) / 190)) * (1 - .35 * ned_); m = TT(11, 5) - .10; fr = f_(33.32)
    A = staa(120, rk(11, 'HUN:0 VIL:1 KØRE:2 MOD:3', 270, 170, m, fr), rk(11, 'SOLEN:4', 600, 400, m, fr, foer=.08)) if t < m + .12 else []; B = staa(120, rk(11, 'OG:5 CRUISE:6 TIL:7 DEN:8', 270, 170, e, m + .05), rk(11, 'GÅR:9 NED:10', 580, 370, e, m + .05)) if t > m + .05 else []; ordlys(k, A + B, t, px=400, py=700)
    j = ss(hz - 3, hz + 3, Y_ + 5 * np.sin(X_ / 210)); sp = np.exp(-((X_ - 400) / (60 + .55 * (Y_ - hz))) ** 2) * np.clip(1.1 - (Y_ - hz) / 420, 0, 1) * (.5 + .5 * np.sin(Y_ * .16 + 3 * np.sin(X_ * .02 + t * 5))); k.E = k.E * (1 - j) + j * (.035 + .9 * sp * (1 - .8 * ned_)); g, a = _bmw(); s_ = .47 - .035 * u; X = 1260 - 760 * udp(d_(u, 0, 2.7), 2.) ; h, w = g.shape; Mx = f32([[s_, 0, X - w * s_ / 2 + 120], [0, s_, hz + 60 - h * s_ * .86 + rok(t, 2)]]); G = cv2.warpAffine(g, Mx, (W, H), flags=cv2.INTER_AREA); A_ = cv2.warpAffine(a, Mx, (W, H), flags=cv2.INTER_AREA); k.E *= 1 - .8 * op(cv2.GaussianBlur(ned(np.roll(A_, 26, 0)), (0, 0), 4)) * j; k.E = k.E * (1 - A_) + A_ * (.012 + .55 * G ** 1.3); q = [(X - w * s_ / 2 + 120 + fx * w * s_, Mx[1, 2] + fy * h * s_) for fx, fy in ((.045, .42), (.27, .47))]
    for x, y in q: k.E += 2.6 * np.exp(-((X_ - x) ** 2 / 26 ** 2 + (Y_ - y) ** 2 / 13 ** 2)) + .5 * np.exp(-np.hypot(X_ - x, (Y_ - y) * 1.6) / 60)
    return k
def s_lyst(t, u, e):
    tl = TT(12, 7); on = _env(t, tl, e, .04, 0); fl = 1 if t > tl + .30 else (.25 if int(t * 30) % 3 == 0 else 1); k = K(t, .13 + .12 * min(1, on), [(540, 900, 620, 200, .5 * min(1, on))]); fr = f_(35.9); st = 640
    r = [rk(12, "SÅ:0 VI:1 KU':2 GØRE:3 LIGE:4 HVA':5 DIN:6", 300, 128, e, fr), Rk(860, 560, [('LYS', tl)], e, x=440, fra=fr, svag=.05), rk(12, 'BEGÆRER:8', 1090, 220, e, fr, svag=.05)]; r[1] = Rk(860, 560, [('LYST', tl)], e, fra=fr, svag=.05); xT = r[1].x0 + bredde('LYS', r[1].st)
    r[1].fyld = lambda t, X, Y, q: np.where(X < xT, fl, 1. if t > tl + .17 else .1); ordlys(k, r, t, py=640, glod=1.5); publikum(k, 'm14106', 1.1 + .4 * u, y=1060, sk=1.6, x=.5, top=.22, hop=hop(t), dis=.16); return k
def s_mere(t, u, e):
    fr = f_(38.12); m = TT(13, 4) - .10; A = staa(120, rk(13, 'FØLELSEN:0', 270, 190, m, fr), rk(13, 'ER:1 JEG:2 FØLER:3', 440, 170, m, fr, tidl={3: .05})) if t < m + .12 else []; B = staa(120, rk(13, 'DU:4 HAR:5 LYST:6 TIL:7', 260, 170, e, m + .05), rk(13, 'MERE:8', 600, 400, e, m + .05, foer=.12)) if t > m + .05 else []; return skaerm_(t, u, e, 'pex/y4.jpg', 690, 300, 1.75, 1090, A + B, ('m14084', 6., .5), r=(0, 520, 1080, 1740), tone=(.12, .98, 1.7), styrke=1.9, puby=1190)
def s_genert(t, u, e):
    m = TT(14, 3) - .10; a = ud(d_(t, TT(14, 6) - .35, TT(14, 6) + .1)); k = K(t, .18 + .14 * a, [(540, 1010, 260 + 320 * a, 260 + 120 * a, 2.4)]); fr = f_(40.16); A = staa(120, rk(14, "IK':0 VÆR:1", 330, 230, m, fr), rk(14, 'GENERT:2', 650, 330, m, fr)) if t < m + .12 else []; B = staa(120, rk(14, 'SELVFØLGELIG:3', 240, 170, e, m + .05), rk(14, 'ER:4 DER:5', 385, 150, e, m + .05), rk(14, 'PLADS:6 TIL:7 JER:8', 610, 270, e, m + .05, tidl={8: .15, 7: .07})) if t > m + .05 else []; ordlys(k, A + B, t)
    publikum(k, 'm14084', 8.1 + u, y=1000, sk=1.95, x=.47, top=.30, hop=hop(t), dy=760 * (1 - a)); i = ud(d_(u, .1, .7)); haender(k, [han(bland(NAEVE, SLAP, .62 + .38 * a), 560 + rok(t, 4), 1700 - 220 * i - 90 * a - hop(t, 8), 330 + 60 * a, 0, 10, 6 + rok(t, 2))], 2.4, .14, 1700); return k
def s_ring(t, u, e):
    fr = f_(42.34); r = staa(105, rk(15, "DER':0 PLADS:1", 250, 150, e, fr), rk(15, "TIL:2 FLER':3", 400, 130, e, fr), rk(15, "BAR':4 RING:5 SIG:6", 580, 170, e, fr, tidl={6: .05}), luft=26); i = d_(t, TT(15, 5) - .05, TT(15, 5)); return telefon(t, lambda c: skaerme.opkald(c, 402, 850, 'Entré', u, 'mobil', ('#7c2417', '#3a120d', '#120a08')), r, u, ryst=.45 + .6 * i)
def s_her(t, u, e):
    k = K(t, .36, [(520, 900, 640, 300, 2.8)]); fr = f_(43.7); ordlys(k, staa(120, rk(15, 'VI:7 ALLE:8', 350, 300, e, fr), rk(15, 'ER:9 HER:10', 660, 330, 99, fr, tidl={9: .14, 10: .2})), t); publikum(k, 'p1763075', 0, y=880, sk=1.55, x=.60, top=.30, hop=hop(t, 20), slor=(0, 5)); return k
def s_entre1(t, u, e):
    b = np.exp(-u * 3.2); k = K(t, .42 + .5 * b, [(540, 1000, 640 + 300 * b, 640 + 300 * b, 3.)]); st = Rk(860, 620, [('ENTRÉ', TT(16, 0))], 99, fra=-9, sort=True, svag=0.); ordlys(k, [st], t); publikum(k, 'm14106', 1.75 + .8 * u, y=1000, sk=1.95, x=.50, top=.12, hop=hop(t, 26), slor=(0, 6)); return k
# ---------------------------------------------------------------- møllet, der flyver ind i lyset
@lru(1)
def _moel():
    """venstre side af et møl med vinger i to lag, årer og pels. Lyset går lidt igennem vingerne"""
    S = skia.Surface(500, 640); c = S.getCanvas(); c.clear(0); P_ = lambda a, st=0: skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*a), **(dict(Style=skia.Paint.kStroke_Style, StrokeWidth=st, StrokeCap=skia.Paint.kRound_Cap) if st else {})); r = np.random.default_rng(2)
    b = skia.Path(); b.moveTo(486, 300); b.cubicTo(380, 300, 200, 350, 150, 440); b.cubicTo(120, 520, 200, 590, 280, 580); b.cubicTo(380, 570, 450, 470, 490, 380); b.close(); f = skia.Path(); f.moveTo(488, 230); f.cubicTo(380, 150, 200, 60, 40, 74); f.cubicTo(4, 80, 20, 130, 44, 180); f.cubicTo(80, 260, 150, 350, 240, 378); f.cubicTo(340, 400, 440, 360, 490, 330); f.close()
    for q, g in ((b, .34), (f, .22)):
        c.drawPath(q, P_((g, g, g, 1))); c.save(); c.clipPath(q, True)
        for i in range(12): a = i / 11; c.drawLine(486, 260 + 50 * a, 40 + 200 * a, 60 + 560 * a, P_((.06, .06, .06, .7), 3))
        for i in range(500): x, y = r.uniform(0, 500), r.uniform(40, 600); c.drawLine(x, y, x + r.uniform(4, 16), y + r.uniform(-5, 5), P_((.5, .5, .5, .16), 2))
        for d in (26, 60, 96): c.drawPath(q, P_((.08, .08, .08, .30), d * .3)); 
        c.drawCircle(230, 220 if g < .3 else 470, 26, P_((.05, .05, .05, .9))); c.drawCircle(230, 220 if g < .3 else 470, 12, P_((.6, .6, .6, .9))); c.restore(); c.drawPath(q, P_((.05, .05, .05, .8), 5))
    A = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; V = np.concatenate([A, np.zeros((640, 40, 4), f32)], 1); return A
@lru(1)
def _krop():
    S = skia.Surface(200, 640); c = S.getCanvas(); c.clear(0); p = skia.Paint(AntiAlias=True, Color=0xff0a0a0a); c.drawOval(skia.Rect.MakeXYWH(62, 190, 76, 150), p); c.drawOval(skia.Rect.MakeXYWH(74, 300, 52, 230), p); c.drawCircle(100, 180, 32, p); r = np.random.default_rng(1); q = skia.Paint(AntiAlias=True, Color=0xff0a0a0a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.4)
    for i in range(300): a = r.uniform(0, 6.28); x, y = 100 + 34 * math.cos(a), 262 + 70 * math.sin(a); c.drawLine(x, y, x + 14 * math.cos(a), y + 14 * math.sin(a), q)
    for s in (-1, 1):
        b = skia.Path(); b.moveTo(100 + s * 12, 156); b.quadTo(100 + s * 40, 90, 100 + s * 88, 60); c.drawPath(b, q)
        for i in range(14): v = i / 13; x, y = 100 + s * (12 + 76 * v), 156 - 96 * v ** .8; c.drawLine(x, y, x + s * 3, y - 17, q); c.drawLine(x, y, x + s * 15, y + 6, q)
    return S.toarray()[..., 3].astype(f32) / 255
def moel(k, x, y, b, v, t, braend=0., slor=1.2):
    """b = vingefanget. v = grader"""
    A = _moel(); L = np.zeros((H, W), f32); al = np.zeros((H, W), f32); n = 3; s = b / 1000.
    for j in range(n):
        fl = .30 + .70 * abs(math.cos((t + j * .010) * 2 * math.pi * 6.2)); R = cv2.getRotationMatrix2D((0, 0), -v, 1.)[:, :2]
        for sd in (1, -1): M = R @ np.array([[sd * s * fl, 0], [0, s]]); T_ = np.array([x, y]) - M @ np.array([492., 280.]); Mx = np.hstack([M, T_[:, None]]).astype(f32); q = cv2.warpAffine(A, Mx, (W, H), flags=cv2.INTER_AREA); L += q[..., 0] / n; al += q[..., 3] / n
    al2 = np.minimum(al, 1); L = L / np.maximum(al, 1e-3); M = R * s; T_ = np.array([x, y]) - M @ np.array([100., 280.]); kr = cv2.warpAffine(_krop(), np.hstack([M, T_[:, None]]).astype(f32), (W, H), flags=cv2.INTER_AREA); L = L * (1 - kr); al2 = np.maximum(al2, kr)
    if slor: al2 = cv2.GaussianBlur(al2, (0, 0), slor); L = cv2.GaussianBlur(L, (0, 0), slor)
    if braend: n_ = cv2.resize(_roeg(5)[:480, :270], (W, H)); hu = ss(braend - .10, braend + .02, n_ * .8 + .1); gl = np.exp(-((n_ * .8 + .1 - braend) / .05) ** 2) * al2; al2 = al2 * hu; 
    bagl = op(cv2.GaussianBlur(ned(np.minimum(k.E, 3)), (0, 0), 6)); k.E = k.E * (1 - al2) + al2 * (.02 + L * .55 * bagl)
    if braend: k.E += gl * 3.4
def s_moel(t, u, e):
    lx, ly = 560, 1010; h = TT(17, 5); tk = 1 - .93 * d_(t, h - .02, h + .06) + .5 * (h < t < h + .12) * (int(t * 30) % 2); k = K(t, .22, [(lx, ly, 330, 330, 3.0 * tk, 1.6, .24)]); m = TT(17, 3) - .10; fr = f_(45.28); A = staa(120, rk(17, 'KOMMER:0', 270, 200, m, fr), rk(17, 'FLYVENDE:1', 500, 270, m, fr), rk(17, 'HERIND:2', 690, 200, m, fr)) if t < m + .12 else []; B = staa(120, rk(17, 'HUN:3 ER:4', 300, 220, e, m + .05), rk(17, 'BRÆNDT:5 AF:6', 600, 330, e, m + .05, tidl={6: .06})) if t > m + .05 else []; ordlys(k, A + B, t, px=lx, py=ly - 200)
    q = d_(t, f_(45.28), h); a = 2 * math.pi * 1.35 * (1 - q) ** 1.15; r = 720 * (1 - q) ** 1.3 + 30; x, y = lx - r * math.cos(a) - 20, ly + 40 + r * .72 * math.sin(a) + 14 * math.sin(t * 17); b_ = d_(t, h - .02, h + .75); publikum(k, 'm14084', 3.4 + u, y=1190, sk=1.8, x=.52, top=.36, hop=hop(t))
    if b_ < 1: moel(k, x, y + 90 * b_ ** 2, 640 - 170 * q, -40 + 70 * math.sin(a) * (1 - q) + 40 * b_, t, b_ * 1.05 if b_ > 0 else 0)
    if t > h - .03: v = t - h; ild(k, 1.5 + v * 1.5, x=lx - 430, y=ly - 1010 - 60 * v, sk=1.6, st=3.6 * np.exp(-max(0, v - .4) * 3) * d_(v, -.03, .05), m=1 - ss(ly + 60, ly + 260, Y_)); r_ = np.random.default_rng(6); Q = np.zeros((h4, w4), f32); [cv2.circle(Q, (int((lx + r_.normal(0, 330) * v + 20 * math.sin(i + 9 * v)) * 4), int((ly - r_.uniform(60, 900) * v + 420 * v * v) * 4)), int(r_.uniform(4, 13)), float(np.exp(-v * 1.7)), -1, cv2.LINE_AA, 4) for i in range(46)]; k.E += op(cv2.GaussianBlur(Q, (0, 0), .5) * 9)
    return k
def s_intet1(t, u, e):
    i0, i1 = TT(18, 2), TT(18, 4) - .06; m = TT(18, 3) - .10; mo = d_(t, f_(47.5), i0); af = d_(t, i0 + .30, i0 + .42); 
    if t < TT(18, 6) - .06:
        g = (1 - .82 * mo) * (1 - .9 * af); k = K(t, .16 * g, [(540, 1010, 300 * g + 60, 300 * g + 60, 1.4 * g ** 2)]); r = [rk(18, 'DET:0 BETYDER:1', 720, 170, m, 0, svag=.05), rk(18, 'INGENTING:2', 1010, 330, i0 + .30, 0, svag=.02)] if t < i0 + .5 else [rk(18, 'FOR:3 DET:4 FØLES:5', 330, 190, e, m, svag=.05)]; ordlys(k, r, t, glod=.7); publikum(k, 'm14084', 5.4 + u, y=1190, sk=1.8, x=.52, top=.36, dis=.05); return k
    v = t - TT(18, 6); k = K(t, .30, []); C = _coverE(); z = 1.085 + .02 * v; m_ = paa_plads(np.ones((1000, 1000), f32), 540 - 500 * z, 1010 - 500 * z, z); G = paa_plads(C, 540 - 500 * z, 1010 - 500 * z, z); ma = ss(1010 - 500 * z, 1010 - 500 * z + 120, Y_) * (1 - ss(1010 + 500 * z - 60, 1010 + 500 * z, Y_)); k.E = k.E * (1 - ma) * (1 - .9 * ss(1100, 1500, Y_)) + ma * G; k.E *= .25 + .75 * d_(v, -.06, .06) + .8 * np.exp(-max(0, v) * 7) * (v > 0); ordlys(k, staa(120, rk(18, 'FOR:3 DET:4 FØLES:5', 260, 160, e, 0), rk(18, 'BEKENDT:6', 480, 290, e, 0)), t); k.E *= 1 - .7 * ss(1400, 1560, Y_); return k
@lru(1)
def _coverE(): g = cv2.imread(ROD + 'w/cover1000.jpg')[..., ::-1].astype(f32) / 255 @ LUM; g = cv2.GaussianBlur(g, (0, 0), 1.4); return E_af(np.clip((g - .075) * 1.1, 0, 1), .95)
@lru(4)
def _cifre(s, st): f = skia.Font(skia.Typeface.MakeFromFile(SK + 'ting/ttf/dseg7.ttf'), st); w = f.measureText(s); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); c.drawString(s, 540 - w / 2, 1010 + st / 2, f, skia.Paint(AntiAlias=True, Color=0xffffffff)); return S.toarray()[..., 3].astype(f32) / 255
def s_sent1(t, u, e):
    k = K(t, .15, []); a = _cifre('04:52' if u < .55 or True else '', 250); a0 = _cifre('88:88', 250); mi = '04:51' if t < TT(19, 4) else '04:52'; a = _cifre(mi, 250); b = 1 + .5 * np.exp(-max(0, t - TT(19, 4)) * 6) * (t > TT(19, 4)); box = np.clip(1 - np.maximum(np.abs(X_ - 540) / 470, np.abs(Y_ - 1010) / 200) ** 14, 0, 1); k.E = k.E * (1 - box) + box * (.02 + .05 * a0) + a * 2.9 * b * _led(8); q = ned(a); k.E += op(cv2.GaussianBlur(q, (0, 0), 12) * .75 + cv2.GaussianBlur(q, (0, 0), 48) * 1.2) * b * (.5 + .9 * op(k.n)); fr = f_(49.74)
    ordlys(k, staa(120, rk(19, "STADIG:0 OP':1 TIL:2", 270, 180, e, fr), rk(19, "DET':3 SENT:4", 600, 350, e, fr, tidl={4: .06})), t); publikum(k, 'm48507', 5. + u, y=1250, sk=1.6, x=.55, top=.52, hop=hop(t), dis=.16); return k
def fotobag(k, navn, sx, sy, dx, dy, sk, tone, styrke=3., top=0, topk=300, gul=1.):
    G = _fotog(navn, *tone); Q = paa_plads(G, dx - sx * sk, dy - sy * sk, sk); yt = dy - sy * sk; m = ss(max(yt, top), max(yt, top) + topk, Y_); k.E = k.E * (1 - m) + m * E_af(Q * .97, .955) * styrke; return m
def s_enes1(t, u, e):
    z = 1 + .03 * u; k = K(t, .12, []); fotobag(k, 'pex/p5191480.jpg', 688, 520, 540 + rok(t, 4), 1130 - hop(t, 8), 1.62 * z, (.05, .72, 1.1), 1.15 * (1 + .25 * puls(t)), 330, 420); h = d_(t, TT(19, 12) - .05, TT(19, 12) + .05); b = 1 + .8 * np.exp(-max(0, t - TT(19, 12)) * 5) * h; m = _pf('p5191480', .10, .5); fr = f_(51.0)
    l_ = np.exp(-(((X_ - 540) / 60) ** 2 + ((Y_ - 1130 + 10) / 70) ** 2)); k.E += l_ * 1.6 * h * b * np.clip(k.E * 1.4 - .25, 0, 1); ordlys(k, staa(120, rk(19, 'SÅ:5 JEG:6 FØLER:7 VI:8', 235, 150, e, fr), rk(19, "NOK:9 SKA':10 KU':11", 390, 150, e, fr), rk(19, 'ENES:12', 720, 380, e, fr)), t, py=1100); k.E *= 1 - .75 * ss(1380, 1560, Y_); return k
def s_entre2(t, u, e):
    b = np.exp(-u * 4); k = K(t, .14, []); sv = 3 * math.sin(t * 2.4); fotobag(k, 'pex/y7.jpg', 640, 330, 540, 1080, 1.62 * (1 + .05 * u), (.14, 1., 1.35), .95 + .8 * b, 420, 260); k2 = K(t, 0, [], [(180 + 180 * i, 640, (i - 2) * 13 + sv * (i - 2), 3.4, .9 * (1 + b)) for i in range(5)]); k.E += k2.E * .9
    ordlys(k, [Rk(620, 520, [('ENTRÉ', TT(20, 0))], 99, fra=-9, svag=.1)], t, py=300, glod=1.7, raek=.8); publikum(k, 'm48509', 1.45 + .4 * u, y=1240, sk=1.6, x=.5, top=.42, hop=hop(t, 24), dis=.16); return k
@lru(1)
def _surfm():
    M = _pf('p2417726', .10, .52); h, w = M.shape; F = np.zeros((h, w), f32); q = 1280 / 990.; cv2.fillPoly(F, [np.int32([(a * q, b * q) for a, b in ((328, 185), (345, 290), (392, 292), (375, 400), (880, 400), (852, 330), (775, 275), (775, 165), (705, 140), (684, 60), (632, 60), (642, 185), (560, 224), (430, 228), (358, 185))])], 1.); F = cv2.GaussianBlur(F, (0, 0), 5); F = np.maximum(F, ss(372 * q, 412 * q, np.arange(h, dtype=f32))[:, None]); return (M * F + 1 - F).astype(f32)
def s_surf(t, u, e):
    q = udp(d_(t, f_(54.14), TT(21, 3) + .1), 2.2); h = TT(21, 5); k = K(t, .30, [(560, 960, 470, 330, 2.4)]); m = TT(21, 3) - .10; fr = f_(54.14); A = staa(120, rk(21, 'KOMMER:0', 260, 190, m, fr), rk(21, 'FLYVENDE:1', 470, 250, m, fr), rk(21, 'HERIND:2', 640, 180, m, fr)) if t < m + .12 else []; B = staa(120, rk(21, 'HUN:3 ER:4', 290, 210, e, m + .05), rk(21, 'BRÆNDT:5 AF:6', 580, 320, e, m + .05, tidl={6: .06})) if t > m + .05 else []; ordlys(k, A + B, t)
    if t > h - .06: v = t - h; s_ = d_(v, -.06, .05) * np.exp(-max(0, v - .45) * 2.2); [ild(k, .9 + v * 1.6 + d, '52304', x=X - 270, y=700 - 40 * v, sk=2.9, sx=1., st=1.9 * s_, m=np.exp(-((X_ - X) / 150) ** 2) * ss(700, 900, Y_) * (1 - ss(1330, 1560, Y_))) for X, d in ((120, 0), (960, .5))]
    publikum(k, _surfm(), 0, y=880, sk=2.05, x=.20 + .435 * q, top=.10, hop=hop(t, 14), slor=(6 * (1 - q), 3), lo=(.10, .50), gul=1500); return k
def s_intet2(t, u, e):
    i0 = TT(22, 2); m = TT(22, 3) - .1
    if t < TT(22, 3) + .02:
        k = K(t, .15, []); sl = lambda i, j: 1.
        n = 'INGENTING'; r1 = rk(22, 'DET:0 BETYDER:1', 420, 180, m, 0, svag=.05); r2 = rk(22, 'INGENTING:2', 760, 330, m + .2, 0, svag=.03); rv = np.random.default_rng(4).permutation(9); xs = np.cumsum([0] + [bredde(c, r2.st) for c in n]) + r2.x0
        def fy(t, X, Y, r): g = np.ones_like(X); [np.copyto(g, 0., where=(X >= xs[j]) & (X < xs[j + 1]) & (t > i0 + .20 + .032 * o_)) for o_, j in enumerate(rv)]; return g
        r2.fyld = fy; ordlys(k, [r1, r2], t); publikum(k, 'm14084', .9 + u, y=1130, sk=1.8, x=.45, top=.32, hop=hop(t), dis=.08); return k
    r = staa(110, rk(22, 'FOR:3 DET:4 FØLES:5', 260, 160, e, 0), rk(22, 'BEKENDT:6', 520, 310, e, 0, foer=.05)); I = _gammelt(min(23, int((t - TT(22, 3)) * 30) % 24)); return telefon(t, lambda c: (c.drawImageRect(skia.Image.fromarray(I, colorType=skia.kRGBA_8888_ColorType), skia.Rect.MakeXYWH(-44, 0, 490, 872), skia.SamplingOptions(skia.FilterMode.kLinear)), _optag(c, t)), r, u)
def _optag(c, t):
    p = skia.Paint(AntiAlias=True, Color=0xffe8382a); c.drawRoundRect(skia.Rect.MakeXYWH(151, 58, 100, 30), 8, 8, p); f = skia.Font(skia.Typeface.MakeFromFile(SK + 'ting/ttf/inter-600.ttf'), 18); c.drawString('00:00:3%d' % (int(t) % 10), 158, 79, f, skia.Paint(AntiAlias=True, Color=0xffffffff)); q = skia.Paint(AntiAlias=True, Color=0xffffffff, Style=skia.Paint.kStroke_Style, StrokeWidth=5); c.drawCircle(201, 742, 37, q); c.drawRoundRect(skia.Rect.MakeXYWH(186, 727, 30, 30), 7, 7, p)
def _gammelt(i):
    f = ROD + f'mat/gammelt_{i:02d}.npy'
    if not os.path.exists(f): a = f_(44.62) + i / 30 * .8; k = s_entre1(a, a - f_(44.52), 99); I = cv2.resize(np.clip(fremk(k), 0, 1), (540, 960), interpolation=cv2.INTER_AREA); np.save(f + f'.{os.getpid()}.npy', np.dstack([(I * 255).astype(np.uint8), np.full((960, 540), 255, np.uint8)]).copy(order='C')); os.replace(f + f'.{os.getpid()}.npy', f)
    return np.load(f)
def s_sent2(t, u, e): fr = f_(58.62); return skaerm_(t, u, e, 'pex/y6.jpg', 660, 250, 1.95, 1080, staa(120, rk(23, "STADIG:0 OP':1 TIL:2", 260, 180, e, fr), rk(23, "DET':3 SENT:4", 560, 320, e, fr, tidl={4: .1})), ('m48507', 7.4, .4), r=(0, 470, 1080, 1760), tone=(.05, 1.12, 1.5), styrke=1.9, puby=1240)
def s_enes2(t, u, e):
    z = 1 + .03 * u; k = K(t, .16, []); fotobag(k, 'pex/p5935412.jpg', 805, 1160, 540 + rok(t, 4), 1120 - hop(t, 8), .92 * z, (.08, .95, 1.5), 1.1 * (1 + .2 * puls(t)), 560, 260); fr = f_(59.76); ordlys(k, staa(120, rk(23, 'SÅ:5 JEG:6 FØLER:7 VI:8', 235, 150, e, fr), rk(23, "NOK:9 SKA':10 KU':11", 390, 150, e, fr), rk(23, 'ENES:12', 690, 340, e, fr)), t, py=1060); k.E *= 1 - .8 * ss(1370, 1540, Y_); return k
def s_ud(t, u, e):
    a, b, c_ = f_(61.95), f_(62.50), f_(63.05); til = f_(64.10); r = staa(110, Rk(300, 230, [('LIKE', a), ('FØLG', b)], til, fra=f_(61.7)), Rk(560, 200, [('SKRIV', c_)], til, fra=f_(61.7)))
    def g(c):
        P_ = lambda f, st=0: skia.Paint(AntiAlias=True, Color=f, **(dict(Style=skia.Paint.kStroke_Style, StrokeWidth=st) if st else {})); c.drawImage(_tapet(), 0, 0)
        if t < til + .05:
            fj = lambda q: 1 + .45 * math.exp(-q * 9) * math.cos(q * 17); v = lambda t0: 0 if t < t0 else fj(t - t0); F = lambda n, s: skia.Font(skia.Typeface.MakeFromFile(SK + f'ting/ttf/inter-{n}.ttf'), s)
            for i, (t0, ikon, s) in enumerate(((a, 'h', 'Synes godt om'), (b, '+', 'Følg'), (c_, 'k', 'Skriv en kommentar'))):
                y = 250 + i * 150; on = t >= t0; q = v(t0) if on else 1; c.save(); c.translate(201, y); c.scale(q, q); c.drawRoundRect(skia.Rect.MakeXYWH(-172, -54, 344, 108), 54, 54, P_(0xfffe2c55 if on else 0x99140c0a)); c.translate(-118, 0)
                if ikon == 'h': c.save(); c.translate(0, -4); c.drawPath(maerker_hj(27), P_(0xffffffff)); c.restore()
                if ikon == '+': [c.drawLine(-20 * x, -20 * y_, 20 * x, 20 * y_, P_(0xffffffff, 8)) for x, y_ in ((1, 0), (0, 1))]
                if ikon == 'k': c.drawRoundRect(skia.Rect.MakeXYWH(-27, -24, 54, 40), 18, 18, P_(0xffffffff)); q2 = skia.Path(); q2.moveTo(-10, 12); q2.lineTo(-14, 28); q2.lineTo(8, 14); q2.close(); c.drawPath(q2, P_(0xffffffff)); [c.drawCircle(x, -4, 4, P_(0xfffe2c55 if on else 0xff2a1512)) for x in (-13, 0, 13)]
                c.restore(); c.save(); c.translate(201, y); c.scale(q, q); c.drawString(s, -70, 9, F(600, 25 if i < 2 else 23), P_(0xffffffff)); c.restore()
        else: skaerme.laas(c, 402, 800, '22:14', [], 9., 'fredag 7. marts')
    ry = sum(np.exp(-(t - q) * 9) * (t > q) for q in (a, b, c_)); return telefon(t, g, r, u, ryst=.5 * ry)
def maerker_hj(s): q = skia.Path(); q.moveTo(0, s * .92); q.cubicTo(-s * 1.5, -s * .1, -s * .95, -s * 1.12, 0, -s * .38); q.cubicTo(s * .95, -s * 1.12, s * 1.5, -s * .1, 0, s * .92); return q
# ---------------------------------------------------------------- rækkefølgen: (scene, start i sangen, overgang ind, varighed)
SC = [(s_tlf, 8.72, None, 0), (s_opladt, 11.40, 'zoom', .26), (s_varm, 12.80, 'ild', .30), (s_kontant, 15.20, 'haand', .30), (s_dagnat, 16.21, 'hvid', .20), (s_landet, 18.62, 'op', .30), (s_alt, 19.87, 'hop', .12), (s_omsat, 21.02, 'whip', .26), (s_finere, 22.58, 'straale', .34), (s_hustler, 25.06, 'dobbelt', .30), (s_krus, 26.80, 'roeg', .40), (s_flous, 29.09, 'zoom', .24), (s_selv, 31.10, 'sort', .24), (s_solen, 33.32, 'iris', .32), (s_lyst, 35.86, 'sluk', .30), (s_mere, 38.12, 'hvid', .24), (s_genert, 40.22, 'ned', .20), (s_ring, 42.38, 'haand', .24), (s_her, 43.76, 'whip', .18), (s_entre1, 44.56, 'hvid', .14), (s_moel, 45.26, 'roeg', .34), (s_intet1, 47.54, 'dobbelt', .20), (s_sent1, 49.74, 'sort', .22), (s_enes1, 50.93, 'iris', .20), (s_entre2, 53.34, 'hop', .12), (s_surf, 54.10, 'whip', .28), (s_intet2, 56.42, 'sluk', .20), (s_sent2, 58.64, 'straale', .22), (s_enes2, 59.76, 'dobbelt', .16), (s_ud, 61.80, 'zoom', .26)]
ST = [f_(q[1]) for q in SC] + [N / FPS]
def scene(i, t):
    e = ST[i + 1] - (SC[i + 1][3] * .5 if i + 1 < len(SC) else 0) - .03; k = SC[i][0](t, max(0, t - ST[i]), e); return np.clip(fremk(k, ryst=5 * puls(t, 9) if k.over == [] else 0), 0, 1.0)
def billede(n):
    t = n / FPS; i = max(j for j in range(len(SC)) if ST[j] - SC[j][3] / 2 <= t); d = SC[i][3]
    if i and t < ST[i] + d / 2: p = (t - ST[i] + d / 2) / d; I = OV[SC[i][2]](lambda: scene(i - 1, t), lambda: scene(i, t), p, t, i)
    else: I = scene(i, t)
    I = korn(I, n); I = maerkat(I, 'POV: du står forrest til Entré', t); return vandmaerke(I)
if __name__ == '__main__':
    if sys.argv[1] == 'stil':
        st = sys.argv[-1] == 'stor'
        for n in map(int, sys.argv[3:len(sys.argv) - st]): I = billede(n); gem(I if st else cv2.resize(I, (270, 480), interpolation=cv2.INTER_AREA), f'{sys.argv[2]}{n:04d}.png')
    if sys.argv[1] == 'del':
        a, b = int(sys.argv[2]), int(sys.argv[3]); ud_ = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '13', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', sys.argv[4]], stdin=subprocess.PIPE)
        for n in range(a, b): ud_.stdin.write((np.clip(billede(n), 0, 1) * 255 + .5).astype(np.uint8).tobytes())
        ud_.stdin.close(); ud_.wait()

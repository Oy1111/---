"""3 TV-MUREN (Sondergaard - Chat Freestyle). Syv gamle fjernsyn (én Blender-render, resten er billeder). Chatten ruller ind, alle går LIVE, karrieren zapper forbi, og på "MIG" bliver de syv skærme til ét stort billede af ham. På "HELE DANMARK" er det Danmarkskortet."""
import sti, sys; from lys import *; from lys import _rgba, _tf
from sti import plade
from exr import laes
BEAT = 60 / 145; SEK, START, SANG = 16 * BEAT, 3.245, 'chat-freestyle'; o = lambda s, t: (s, t - START); T_ = lambda t: t - START
R = os.path.dirname(HENT); ROED, GRON = (1., .20, .16), (.40, 1., .62)
L_ = stak(196, dict(ord=[o('DE', 3.31), o('VIL', 3.42), o('ALLE', 3.58), o('VÆRE', 3.77), o('HER,', 3.99)], st=112, til=T_(4.56), fra=0), dict(ord=[o('CHATTEN', 4.35)], st=330, til=T_(4.56), ind='slag', fra=T_(3.9))) \
   + stak(196, dict(ord=[o("JEG'", 4.61), o('LIVE', 4.73)], st=270, til=T_(6.50), ind='slag', fra=T_(4.58), f={'LIVE': ROED}, gloed={'LIVE': (.42, .04, .03)}), dict(ord=[o('PÅ', 4.93), o('MIT', 5.05), o('SØNDERTHON', 5.18)], st=150, til=T_(6.50), fra=T_(4.8))) \
   + stak(196, dict(ord=[o('EN', 6.66), o('VILD', 6.86)], st=200, til=T_(7.55)), dict(ord=[o('KARRIERE', 7.05)], st=330, til=T_(7.55), ind='slag', fra=T_(6.75))) \
   + stak(196, dict(ord=[o("DET'", 7.67), o('MIG,', 7.79)], st=200, til=T_(9.72), fra=T_(7.62)), dict(ord=[o('HELE', 7.91), o('DANMARK', 8.05)], st=330, til=T_(9.72), ind='slag', fra=T_(7.75)), dict(ord=[o('DE', 8.35), o('SNAKKER', 8.48), o('OM', 8.82)], st=112, til=T_(9.72), fra=T_(8.2)))
POV, TITEL, NR = 'POV: hele Danmark ser med', 'Sondergaard – Chat Freestyle', 3
AMB = laes(plade('tv', 'amb')); AMB = cv2.resize(AMB, (W, H), interpolation=cv2.INTER_AREA); LYS = [cv2.resize(laes(plade('tv', f'lys{i}')), (W, H), interpolation=cv2.INTER_CUBIC) for i in range(7)]
def _uv():
    U = laes(plade('tv', 'uv')); h, w = U.shape[:2]; ID = np.rint(U[..., 2] * 10).astype(int); O = []
    for i in range(7):
        m = (ID == i + 1).astype(f32); ys, xs = np.where(m > 0); u, v = U[..., 0] * m, U[..., 1] * m; k = 7; mm = cv2.blur(m, (k, k)) + 1e-6; uu, vv = np.where(m > 0, u, cv2.blur(u, (k, k)) / mm), np.where(m > 0, v, cv2.blur(v, (k, k)) / mm)          # lidt ud over kanten
        s = (W, H); O.append((cv2.resize(m, s, interpolation=cv2.INTER_AREA), cv2.resize(uu.astype(f32), s, interpolation=cv2.INTER_AREA), cv2.resize(vv.astype(f32), s, interpolation=cv2.INTER_AREA), (xs.min() * W / w, ys.min() * H / h, xs.max() * W / w, ys.max() * H / h)))
    return O
UV = _uv(); BOKS = [u[3] for u in UV]; X, Y = gitter()
def foto(f, x0=0., y0=0., b=1., eks=1.): I = cv2.cvtColor(cv2.imread(R + '/rap/sonder/' + f), cv2.COLOR_BGR2RGB); n = I.shape[0]; return np.clip(I[int(y0 * n):int((y0 + b) * n), int(x0 * n):int((x0 + b) * n)].astype(f32) / 255 * eks, 0, 1)
P0 = foto('foto-01.jpg', 0, 0, 1.); KAR = [foto('cover-01.jpg'), foto('cover-03.jpg', .15, .1, .8, 1.5), foto('cover-04.jpg', .05, .05, .85, 1.2), foto('foto-01.jpg', .22, .02, .58)]
import json
P0L = np.power(P0, 2.2)
NAVNE = ['MajaKbh', 'xX_Lasse', 'BodilFraBrande', 'JonasTV', 'Emma04', 'gamerfar', 'Kasper_P', 'NoahDK', 'Sofie.H', 'RisbyRolf', 'mormor62', 'VejleViktor', 'TinaT', 'Oskar_7', 'Hr.Pedersen', 'LineLive']
BESK = ['LAD OS GOOO', 'hahaha', 'HVAD SKER DER', 'vi er 40.000 herinde', 'spil den igen', 'W', 'WWWWW', 'er det live??', 'hilsen fra Esbjerg', 'min mor ser med', 'KÆMPE', 'første gang her', 'den sidder', 'Brande i huset', 'sig mit navn', 'okay okay okay']
FV = [0xFF9147FF, 0xFF00C46A, 0xFFFF7F50, 0xFF1E90FF, 0xFFFF69B4, 0xFFFFC53D, 0xFF35D4E0]
CW, CH_ = 480, 370
def flade2(): S = skia.Surface(CW, CH_); return S, S.getCanvas()
def bil(S): return np.power(S.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(f32) / 255, 2.2)
def chat(i, t, v):
    """chatten på en livestream: nye beskeder nedefra"""
    S, c = flade2(); c.clear(0xFF101014); f1, f2 = skia.Font(_tf('inter-900'), 34), skia.Font(_tf('inter-600'), 34); n = t * v + i * 3.7; y = CH_ - 26 + (n % 1) * 62 - 62; k = int(n)
    for j in range(8):
        q = k - j + 400 * (i + 1); a, b = NAVNE[(q * 7 + i) % len(NAVNE)], BESK[(q * 5 + 3 * i) % len(BESK)]; c.drawString(a + ':', 20, y, f1, skia.Paint(AntiAlias=True, Color=FV[q % len(FV)])); y -= 0; c.drawString(b, 20, y + 40 - 2, f2, skia.Paint(AntiAlias=True, Color=0xFFF2F2F5)) if False else None; w = f1.measureText(a + ':'); c.drawString(b, 32 + w, y, f2, skia.Paint(AntiAlias=True, Color=0xFFF2F2F5)); y -= 62
    return bil(S)
def live(i, t):
    S, c = flade2(); c.clear(0xFFB90D0D if i in (0, 3, 6) else 0xFF0B0B0D); p = 1 + .05 * slag(t, [j * BEAT for j in range(17)], 8); f = skia.Font(_tf('anton'), 168 * p)
    if i in (0, 3, 6): c.drawCircle(92, CH_ / 2, 30 * p, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); c.drawString('LIVE', 148, CH_ / 2 + 72, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); return bil(S)
    if i in (1, 5): q = d_(t, T_(4.73), T_(6.4)); s = f'{int(1200 + 41800 * ud(q)):,}'.replace(',', '.'); f = skia.Font(_tf('anton'), 132); c.drawString(s, CW / 2 - f.measureText(s) / 2, 218, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); f = skia.Font(_tf('inter-600'), 38); c.drawString('seere lige nu', CW / 2 - f.measureText('seere lige nu') / 2, 290, f, skia.Paint(AntiAlias=True, Color=0xFFFF5A52)); return bil(S)
    return None
BYER = {0: ('KØBENHAVN', 12.57, 55.68), 1: ('AARHUS', 10.20, 56.16), 2: ('ODENSE', 10.39, 55.40), 4: ('AALBORG', 9.92, 57.05), 5: ('ESBJERG', 8.60, 55.50), 6: ('BRANDE', 9.12, 55.94)}
_KORT = [np.array(r) for r in json.load(open(sti.HER + '/dk.json'))]
def by(i, t):
    """Danmark i rødt og hvidt: hele kortet på skærmen i midten, en by på hver af de andre"""
    S, c = flade2(); c.clear(0xFFC8102E); k = math.cos(math.radians(56)); q = skia.Path(); p = 1 + .5 * slag(t, [j * BEAT for j in range(17)], 7)
    if i in BYER: n, lon, lat = BYER[i]; sk = 205.; cx, cy = CW / 2, 150; f = lambda a, b: (cx + (a - lon) * k * sk, cy - (b - lat) * sk)
    else: sk = 98.; f = lambda a, b: (CW / 2 + (a - 10.45) * k * sk, CH_ / 2 - (b - 56.17) * sk)
    for r in _KORT: q.addPoly([skia.Point(*f(a, b)) for a, b in r], True)
    c.drawPath(q, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); D = [f(lon, lat)] if i in BYER else [f(b, l) for _, b, l in BYER.values()]
    for x, y in D: rr = 15 if i in BYER else 8; c.drawCircle(x, y, rr * p, skia.Paint(AntiAlias=True, Color=0xFF0A0A0C)); c.drawCircle(x, y, rr * (1.3 + 1.6 * (t * 2.4 % 1)), skia.Paint(AntiAlias=True, Color=0xFF0A0A0C, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Alphaf=1 - (t * 2.4 % 1)))
    if i in BYER: g = 96.; F = skia.Font(_tf('anton'), g); g *= min(1, 410 / F.measureText(n)); F = skia.Font(_tf('anton'), g); w = F.measureText(n); c.drawRect(skia.Rect.MakeXYWH(CW / 2 - w / 2 - 14, 232, w + 28, g * 1.02 + 14), skia.Paint(Color=0xFF0A0A0C)); c.drawString(n, CW / 2 - w / 2, 232 + g * .98 - 4, F, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF))
    return bil(S)
MY0, MY1 = min(b[1] for b in BOKS) - 14, max(b[3] for b in BOKS) + 14
GX, GY = .4830, .2600; YO = (BOKS[5][1] + BOKS[5][3]) / 2          # øjnene i fotoet, og højden på de øverste skærme
def mur(I, k):
    """fotoet over hele væggen: øjnene på de to øverste skærme, smilet på den i midten"""
    n = I.shape[0]; k = k * 1400 / n; return (X - 556) / k + GX * n, (Y - YO - 18) / k + GY * n
def sne(t, i): r = np.random.default_rng(int(t * 30) * 13 + i); return np.repeat(np.repeat(np.power(r.random((CH_ // 3 + 1, CW // 3 + 1)).astype(f32), 2.2), 3, 0), 3, 1)[:CH_, :CW, None] * np.ones(3, f32) * .8
TAEND = [T_(3.31), T_(3.42), T_(3.58), T_(3.77), T_(3.99), T_(4.16), T_(4.35)]; RK = [5, 3, 6, 2, 0, 4, 1]
LI, KA, MI, DA, SN = T_(4.73), T_(6.66), T_(7.67), T_(7.99), T_(8.80)
def indhold(i, t):
    """hvad skærm i viser (i sine egne koordinater), eller ('mur', billede)"""
    ta = TAEND[RK.index(i)]
    if t < ta: return None, 0
    ny = lambda a: math.exp(-(t - a) * 16) if t >= a else 0
    if t < LI + .03 * i: return chat(i, t, 3.2 + .5 * (i % 3)), ny(ta)
    if t < KA - .10 + .02 * i: q = live(i, t); return (q if q is not None else chat(i, t, 6.)), ny(LI + .03 * i)
    if t < MI: j = int((t - KA + .1) / (BEAT / 2) + i * 2.3); return np.power(KAR[j % 4], 2.2), .85 * math.exp(-(((t - KA + .1) / (BEAT / 2) + i * 2.3) % 1) * 7)
    if t < DA: return 'mig', ny(MI)
    if t < SN + .02 * i: return by(i, t), ny(DA + .02 * i) if t >= DA + .02 * i else 0
    return 'mig', ny(SN)
def bag(rute): return None
def frame(t):
    O = AMB * 1.15; P = np.zeros((H, W, 3), f32); d = np.zeros((H, W), f32); z = 1.08 + .10 * blod(d_(t, MI, SEK)) - .04 * blod(d_(t, MI - .1, MI + .1))
    for i, (m, u, v, (x0, y0, x1, y1)) in enumerate(UV):
        I, sn = indhold(i, t); a, b, c_, e = int(max(0, x0 - 6)), int(max(0, y0 - 6)), int(min(W, x1 + 6)), int(min(H, y1 + 6)); S_ = (slice(b, e), slice(a, c_)); mm, uu, vv = m[S_], u[S_], 1 - v[S_]
        if I is None:
            g = np.exp(-((uu - .5) ** 2 + (vv - .5) ** 2) / .16); continue
        rul = ((t * .55 + i * .23) % 1.6)
        if isinstance(I, str): q = mur(P0L, mix(2.75, 3.0, blod(d_(t, MI, DA))) if t < DA else mix(3.0, 3.55, blod(d_(t, SN, SEK)))); Q = cv2.remap(P0L, q[0][S_].astype(f32), q[1][S_].astype(f32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * 1.3; Q = np.clip(Q, 0, 4)
        else: h, w = I.shape[:2]; k = max(1, w / 480); ar = 1.0; Q = cv2.remap(I if w <= 520 else cv2.resize(I, (520, int(520 * h / w)), interpolation=cv2.INTER_AREA), (uu * (min(w, 520) - 1)).astype(f32), (vv * ((int(520 * h / w) if w > 520 else h) - 1)).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if sn > .02: s = sne(t, i); s = cv2.remap(s, (uu * (CW - 1)).astype(f32), (vv * (CH_ - 1)).astype(f32), cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE); Q = Q * (1 - sn) + s * sn * 1.5
        lin_ = .80 + .20 * np.cos(2 * np.pi * vv * 118); Q = Q * lin_[..., None] * (1 + .10 * np.exp(-((vv - rul) / .10) ** 2))[..., None]; k = np.clip(1.10 - 1.5 * ((uu - .5) ** 2 + (vv - .5) ** 2), .2, 1)[..., None]; fl = 1 + .03 * math.sin(t * 77 + i * 2); Q = np.stack([np.roll(Q[..., 0], 1, 1), Q[..., 1], np.roll(Q[..., 2], -1, 1)], 2); Q = (Q * 1.32 + f32((.010, .013, .018))) * k * fl; U = P[S_]; P[S_] = U + Q * mm[..., None]; gn = (Q * mm[..., None]).sum((0, 1)) / max(1, mm.sum()); O += LYS[i] * (1 - m[..., None]) * gn * .62
    sk = sum(m for m, *_ in UV); O = O * (1 - .55 * np.clip(sk, 0, 1)[..., None]) + P; q = cv2.resize(P, (W // 8, H // 8), interpolation=cv2.INTER_AREA); O += cv2.resize(cv2.GaussianBlur(q, (0, 0), 34), (W, H), interpolation=cv2.INTER_CUBIC) * .20 * (.25 + .75 * np.clip(AMB.mean(2) * 26, 0, 1))[..., None]; return O, z
def billede(t, V=None, ren=False):
    O, z = frame(t); sl = .010 * slag(t, [i * BEAT for i in range(0, 17, 2)], 9); z += sl; cy = mix(960, 1330, .55); ry = (z - 1.04) * 60; O = cv2.warpAffine(O, f32([[z, 0, 540 * (1 - z) + 5 * math.sin(t * .9)], [0, z, cy * (1 - z) + 4 * math.sin(t * 1.2)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    I = fremkald(O, t, eks=1.55, gloed=.20, graense=.62, korn=.030, vig=.7, tone=((0, .002, .010), (0, 0, 0)))
    if ren: return I
    I = skrift(I, L_, t, falm=.12); vandmaerke(I); maerkat(I, POV, t, 3.9, y=1600); return nummer(I, NR, TITEL, t)

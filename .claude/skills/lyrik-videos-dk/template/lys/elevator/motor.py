"""ELEVATOREN, motoren: AI-plader af elevatorer, hvor dørene er lagt i to lag og glider fra hinanden, med video, foto eller en anden plade bagved. Rigtigt LED-display, knappanel, prismærker, sedler, vand og ren tekst.
ROD = arbejdsmappen med pl2/ (plader i dobbelt størrelse), mvk/<navn>_%03d.jpg (klip fra musikvideoen), stk/<navn>_%03d.jpg (rigtige optagelser) og foto/"""
import os, sys, json, math, functools, glob, numpy as np, cv2, skia
K = os.environ.get('K', os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))); [sys.path.insert(0, K + '/template/' + q) for q in ('ting', 'lys/de16')]
import f16 as F16; from f16 import *; import maerker, seddel, oppefra
cv2.setNumThreads(1); ROD = os.environ.get('ROD', '.') + '/'; lru = functools.lru_cache
YY, XX = np.mgrid[0:H, 0:W].astype(f32); LUM = np.array([.3, .59, .11], f32); CREME = (246, 240, 226); ROED = (255, 44, 34); GUL = (255, 206, 40); CAP = .860          # Antons rigtige versalhøjde
bl = lambda a, b, k: a + (b - a) * k; kl = lambda x, a=0., b=1.: a if x < a else b if x > b else x; d_ = lambda t, a, b: kl((t - a) / (b - a)); bld = lambda t, a, b: (lambda q: q * q * (3 - 2 * q))(d_(t, a, b))
# ---------------------------------------------------------------- tid og lyd
TAKT = json.load(open(ROD + 'ord.json')) if os.path.exists(ROD + 'ord.json') else dict(N=1616, B=2.44848, ord=[]); BT = TAKT['B'] / 4; S0 = .012
slag = lambda t: (t - S0) / BT; puls = lambda t, k=5.: math.exp(-k * (slag(t) % 1)); st = lambda i: S0 + i * BT
@lru(None)
def _env():
    """sangens egen bas (35-150 Hz) og hele lyden, målt billede for billede, 0-1"""
    f = ROD + 'env.npy'
    if os.path.exists(f): return np.load(f)
    import soundfile as sf, scipy.signal as sg
    x, sr = sf.read(ROD + 'amg.wav'); x = x.mean(1); b = sg.sosfiltfilt(sg.butter(3, [35, 150], 'band', fs=sr, output='sos'), x); n = TAKT['N']; h = sr / 30; E = np.array([[np.sqrt((q[int(i * h):int((i + 1) * h)] ** 2).mean()) for i in range(n)] for q in (b, x)]); E /= np.percentile(E, 97, axis=1, keepdims=True); np.save(f, np.clip(E, 0, 1.2)); return np.clip(E, 0, 1.2)
bas = lambda t: float(_env()[0][int(round(t * 30)) % TAKT['N']]); styrke = lambda t: float(_env()[1][int(round(t * 30)) % TAKT['N']])
# ---------------------------------------------------------------- plader
DOER = dict(el_k=(145, 402, 628, 1160, 388, (298, 252, 490, 342)))          # åbningen (x0, y0, x1, y1), sømmen og displayet i pladens egne 768 x 1344. Fyldes op i film.py
@lru(None)
def plade(n):
    for m in (ROD + 'pl2/', ROD + 'pl/', os.path.dirname(os.path.abspath(__file__)) + '/plader/'):          # til sidst skillets egne færdige plader
        for e in ('.png', '.jpg'):
            I = cv2.imread(m + n + e)
            if I is not None: return (I if m.endswith('pl2/') else cv2.resize(I, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC))[..., ::-1].copy()
    I = np.full((2688, 1536, 3), 40, np.uint8); cv2.putText(I, n, (200, 1300), 0, 6, (120, 120, 120), 12); return I
RUDE = {'monitor', 'ramme', 'spejl'}
@lru(None)
def groen(n):
    """RGBA float, ganget med alfa, og det grønne skåret væk"""
    I = plade(n).astype(f32) / 255; m = np.maximum(I[..., 0], I[..., 2]); g = I[..., 1] - m; a = 1 - ss(.05, .17, g);
    if n in RUDE: q, l, st_, _ = cv2.connectedComponentsWithStats((a < .5).astype(np.uint8)); i = 1 + int(np.argmax(st_[1:, 4])); a = np.where(cv2.dilate((l == i).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0, a, 1.)          # kun selve ruden, ikke det grønne genskin på bordet
    a = cv2.GaussianBlur(cv2.erode(a.astype(f32), np.ones((3, 3), np.uint8)), (0, 0), 1.); I = I.copy(); I[..., 1] = np.minimum(I[..., 1], m * 1.02); return np.dstack([I * a[..., None], a]).astype(f32)
@lru(None)
def groenkasse(n): a = groen(n)[..., 3] < .5; a = cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)); y, x = np.nonzero(a); return x.min() / 2, y.min() / 2, x.max() / 2, y.max() / 2
def cam(s=1., fx=.5, fy=.5, rot=0., tx=540., ty=960., n='el_k', frit=False):
    """kameraet: pladens punkt (fx, fy) ligger i (tx, ty). s = 1 er pladen i fuld højde. Går ikke ud over kanten, medmindre frit"""
    h, w = plade(n).shape[:2]; k = s * H / h; x, y = fx * w, fy * h
    if not frit: x = np.clip(x, tx / k + 1, max(w - (W - tx) / k - 1, tx / k + 1)) if w * k > W else w / 2; y = np.clip(y, ty / k + 1, max(h - (H - ty) / k - 1, ty / k + 1)) if h * k > H + 4 else h / 2
    M = cv2.getRotationMatrix2D((float(x), float(y)), rot, k); M[0, 2] += tx - x; M[1, 2] += ty - y; return M
def pt(M, x, y): x, y = x * 2, y * 2; return float(M[0, 0] * x + M[0, 1] * y + M[0, 2]), float(M[1, 0] * x + M[1, 1] * y + M[1, 2])
def vis(I, M, kant=cv2.BORDER_REFLECT_101):
    q = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=kant); return q.astype(f32) / 255 if q.dtype == np.uint8 else q
def paa(M): m = skia.Matrix(); m.setAll(M[0, 0] * 2, M[0, 1] * 2, M[0, 2], M[1, 0] * 2, M[1, 1] * 2, M[1, 2], 0, 0, 1); return m
def iplade(M, g): return flade(lambda c: (c.concat(paa(M)), g(c)))          # tegn i pladens egne mål
def uv(M):
    """pladens koordinater (768 x 1344) for hvert punkt på skærmen, og hvor mange pixel en pladeenhed fylder"""
    A = cv2.invertAffineTransform(M) / 2; return (A[0, 0] * XX + A[0, 1] * YY + A[0, 2]).astype(f32), (A[1, 0] * XX + A[1, 1] * YY + A[1, 2]).astype(f32), float(np.hypot(M[0, 0], M[1, 0]) * 2)
# ---------------------------------------------------------------- video og billeder bag dørene
@lru(40)
def jpg(f): I = cv2.imread(f); return None if I is None else I[..., ::-1].copy()
@lru(None)
def antal(n): return len(glob.glob(ROD + n + '_*.jpg'))
def klip(n, t, frem=1.):
    """billedet t sekunder inde i klippet (n = 'mvk/bil'), også mellem to billeder. Er det brugt op, går det baglæns tilbage"""
    N = antal(n)
    if not N: I = np.full((816, 1920, 3), 70, np.uint8); cv2.putText(I, n, (700, 420), 0, 4, (160, 160, 160), 8); return I
    x = max(t, 0) * 30 * frem % max(2 * N - 2, 1); x = x if x <= N - 1 else 2 * N - 2 - x; i = int(x); a = x - i; A = jpg(f'{ROD}{n}_{i + 1:03d}.jpg')
    return A if a < .08 or i + 2 > N else cv2.addWeighted(A, 1 - a, jpg(f'{ROD}{n}_{i + 2:03d}.jpg'), a, 0)
def laeg(I, x, y, b, fx=.5, fy=.5, rot=0., g=1., kant=cv2.BORDER_REPLICATE):
    """billedet lagt ind, så dets punkt (fx, fy) er i (x, y) og bredden er b. g > 1 løfter mørke billeder"""
    h, w = I.shape[:2]; k = b / w
    if k < .6: s = min(1 / k / 1.4, 6); I = cv2.resize(I, None, fx=1 / s, fy=1 / s, interpolation=cv2.INTER_AREA); h, w = I.shape[:2]; k = b / w
    M = cv2.getRotationMatrix2D((fx * w, fy * h), rot, k); M[0, 2] += x - fx * w; M[1, 2] += y - fy * h; O = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_CUBIC if k > 1.5 else cv2.INTER_LINEAR, borderMode=kant).astype(f32); O = np.clip(O / 255, 0, 1) if I.dtype == np.uint8 else O; return np.power(O, 1 / g) if g != 1 else O
def fyld(I, z=1., fx=.5, fy=.5, x=540., y=960., g=1.): h, w = I.shape[:2]; return laeg(I, x, y, max(W, H * w / h) * z, fx, fy, 0., g)          # hele skærmen
def dug(I, m=1., k=1.): l = (I @ LUM)[..., None]; return l + (I - l) * m if k == 1 else (l + (I - l) * m) * k
def tone(I, f, k): l = (I @ LUM)[..., None]; return I * (1 - k) + l * np.array(f, f32) * k
# ---------------------------------------------------------------- dørene
def kasse(n, M): x0, y0, x1, y1, xm, _ = DOER[n]; a, b = pt(M, x0, y0), pt(M, x1, y1); return a[0], a[1], b[0], b[1]          # åbningen på skærmen
def bag_i(n, M, I, z=1.04, fx=.5, fy=.5, dx=0., dy=0., g=1.):
    """læg et billede i åbningen, så det lige fylder den ud (z = hvor meget større)"""
    x0, y0, x1, y1 = kasse(n, M); h, w = I.shape[:2]; b = max(x1 - x0, (y1 - y0) * w / h) * z; ox, oy = (b - (x1 - x0)) / 2, (b * h / w - (y1 - y0)) / 2; return laeg(I, (x0 + x1) / 2 + (.5 - fx) * 2 * ox + dx, (y0 + y1) / 2 + (.5 - fy) * 2 * oy + dy, b, .5, .5, 0., g)
def doer(n, M, k, B=None, spild=.55, gulv=.34, lys=1., skaev=0., ekstra=None, daemp=1.):
    """elevatoren med dørene åbnet k (0-1) og billedet B bagved. spild = lyset, der falder ind i kabinen, gulv = genskin i gulvet. ekstra(c) tegnes på selve dørbladene i pladens mål og følger med dem"""
    p = plade(n); O = vis(p, M) * lys; x0, y0, x1, y1, xm, _ = DOER[n]
    if ekstra is not None: e = ekstra if isinstance(ekstra, np.ndarray) else iplade(np.float64([[1 / 2, 0, 0], [0, 1 / 2, 0]]) * 2, ekstra)
    E = lambda dx: None
    if ekstra is not None:
        def E(dx): q = iplade(M @ np.float64([[1, 0, dx * 2], [0, 1, 0], [0, 0, 1]]), ekstra); return q
    if k <= .001:
        if ekstra is not None: O = oven(O, E(0))
        return O
    U, V, s = uv(M); sm = lambda q: np.clip(q * s + .5, 0, 1); wl, wr = (xm - x0) * k * .985, (x1 - xm) * k * .985; a, b = xm - wl, xm + wr
    m = (sm(U - x0) * sm(x1 - U) * sm(V - y0) * sm(y1 - V))[..., None]; mL, mR = sm(a - U)[..., None], sm(U - b)[..., None]; S = lambda dx: M @ np.float64([[1, 0, dx * 2], [0, 1, 0], [0, 0, 1]]); L, R_ = vis(p, S(-wl)) * lys, vis(p, S(wr)) * lys
    if ekstra is not None: L, R_ = oven(L, E(-wl)), oven(R_, E(wr))
    B = np.zeros((H, W, 3), f32) if B is None else B; f = 1 - .62 * np.exp(-np.maximum(U - a, 0) / 9) - .62 * np.exp(-np.maximum(b - U, 0) / 9) - .45 * np.exp(-np.maximum(V - y0, 0) / 13); B = B * np.clip(f, .05, 1)[..., None] * daemp
    kL, kR = np.exp(-((U - a + 1.1) / 1.0) ** 2)[..., None], np.exp(-((U - b - 1.1) / 1.0) ** 2)[..., None]; L = L * (1 - .75 * np.exp(-((U - a) / 2.2) ** 2))[..., None] + kL * .10; R_ = R_ * (1 - .75 * np.exp(-((U - b) / 2.2) ** 2))[..., None] + kR * .10          # gummilisten og kanten af dørbladet
    inde = B * (1 - mL - mR); ud_ = O.copy(); O = O * (1 - m) + m * (inde + L * mL + R_ * mR)
    if spild > 0:
        z = 12; g = cv2.resize((inde * m), (W // z, H // z), interpolation=cv2.INTER_AREA); g1 = cv2.resize(cv2.GaussianBlur(g, (0, 0), 14), (W, H)); g2 = cv2.resize(cv2.GaussianBlur(g, (0, 0), 34), (W, H)); lu = (ud_ @ LUM)[..., None]; O = O + (1 - m * (1 - mL - mR)) * (g1 * .9 + g2 * 1.5) * (lu * 1.7 + .05) * spild
    if gulv > 0:
        y = pt(M, xm, y1)[1]; i = np.clip(2 * y - YY[:, 0], 0, H - 1).astype(np.int32); q = (inde * m)[i]; q = cv2.resize(cv2.GaussianBlur(cv2.resize(q, (W // 6, H // 6), interpolation=cv2.INTER_AREA), (0, 0), 3.2, sigmaY=7), (W, H)); lu = (ud_ @ LUM)[..., None]; O = O + q * (ss(y1, y1 + 5, V) * np.exp(-np.maximum(V - y1, 0) / 150))[..., None] * (gulv * .55 + lu * gulv * 2.2)
    return O
def aaben(t, op=None, luk=None, h=.20, hl=.18):
    """hvor åbne dørene er: op og luk er tidspunkterne, hvor de er helt i bund. De rammer med et lille hop"""
    k = 1. if op is None else ud(d_(t, op - h, op)) if t < op else 1 - .035 * math.exp(-14 * (t - op)) * abs(math.sin(22 * (t - op)))
    if luk is not None: q = d_(t, luk - hl, luk); k = min(k, 1 - q ** 1.7) if t < luk else (.022 * math.exp(-16 * (t - luk)) * abs(math.sin(26 * (t - luk))))
    return float(k)
def ryst(t, L):
    """rystelser: L = [(tid, px)]. Giver (dx, dy, rot)"""
    x = y = r = 0.
    for a, p in L:
        d = t - a
        if 0 <= d < .5: e = p * math.exp(-11 * d); x += e * math.sin(71 * d + a); y += e * math.cos(83 * d + a * 2); r += e * .035 * math.sin(59 * d)
    return x, y, r
# ---------------------------------------------------------------- LED-displayet: 5 x 7 prikker pr. tegn
_F = dict(zip('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ-.+!x:% <', [bytes.fromhex(q) for q in '3e5149453e 00427f4000 7249494946 2141494d33 1814127f10 2745454539 3c4a494931 4121110907 3649494936 464949291e 7c1211127c 7f49494936 3e41414122 7f4141413e 7f49494941 7f09090901 3e41415173 7f0808087f 00417f4100 2040413f01 7f08142241 7f40404040 7f021c027f 7f0408107f 3e4141413e 7f09090906 3e4151215e 7f09192946 2649494932 03017f0103 3f4040403f 1f2040201f 3f4038403f 6314081463 0304780403 615949 4d43'.replace('4d43', '4d43').replace('615949 4d43', '6159494d43').split() + ['0808080808', '0060600000', '08083e0808', '00005f0000', '2214081422', '0036360000', '2313086462', '0000000000', '1010387c10']]))
_F['▲'] = bytes([0x10, 0x18, 0x1c, 0x18, 0x10]); _F['▼'] = bytes([0x04, 0x0c, 0x1c, 0x0c, 0x04]); _F['Å'] = bytes([0x78, 0x15, 0x14, 0x15, 0x78]); _F['Ø'] = bytes([0x5e, 0x31, 0x49, 0x46, 0x3d])
def prikker(s):
    """tekst -> 7 x n matrix af 0/1"""
    K_ = []
    for ch in s:
        b = [[(q >> r) & 1 for q in _F.get(ch, _F[' '])] for r in range(7)]; b = np.array(b, f32)
        if ch in '1I!.:': b = b[:, b.any(0)] if b.any() else b
        K_ += [b, np.zeros((7, 1), f32)]
    return np.hstack(K_[:-1])
def pil(op, t, fart=9.):
    """rullende pil, 7 x 5"""
    b = np.zeros((10, 5), f32); b[1:7] = np.array([[0, 0, 1, 0, 0], [0, 1, 1, 1, 0], [1, 1, 1, 1, 1], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0]], f32); b = b if op else np.roll(b[::-1], -1, 0); return np.roll(b, int(-t * fart if op else t * fart), 0)[:7]
def tavle(A, r, b, f=ROED, svag=.085, luft=.40):
    """A (rækker x kolonner, 0-1) som et LED-felt: hver prik er en lille rund diode med en lys kerne. r = afstand mellem prikkerne i px"""
    h, w = A.shape; q = np.mgrid[0:r, 0:r].astype(f32) - (r - 1) / 2; d = np.hypot(*q) / (r / 2); p = np.exp(-(d / (1 - luft)) ** 4); kr = np.exp(-(d / .34) ** 2); T = np.tile(p, (h, w)); C = np.tile(kr, (h, w)); a = np.kron(np.clip(A, 0, 1), np.ones((r, r), f32)); F = np.array(f, f32) / 255; return (T * (svag + a * .95))[..., None] * F + (C * a)[..., None] * np.array([.55, .42, .30], f32)
def display(O, n, M, s, op=None, t=0., f=ROED, q=None, lys=1.):
    """etagen i det sorte glas over dørene: s = 'K', '12', 'PH'. op = True/False/None er pilen"""
    x0, y0, x1, y1 = q or DOER[n][5]; A = prikker(s); m = 21; Z = np.zeros((11, m), f32); P_ = np.zeros((7, 5), f32) if op is None else pil(op, t); tot = A.shape[1] + (7 if op is not None else 0); x = (m - tot) // 2
    if op is not None: Z[2:9, x:x + 5] = P_; x += 7
    x = max(x, 0); w_ = min(A.shape[1], m - x); Z[2:9, x:x + w_] = A[:, :w_]; r = 14; T = tavle(Z, r, 0, f); T = np.pad(T, ((10, 10), (12, 12), (0, 0))); h, w = T.shape[:2]; D = np.float32([pt(M, *p) for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]); a_, b_ = (x1 - x0) / (y1 - y0), w / h
    G = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), D); u = cv2.warpPerspective(T, G, (W, H), flags=cv2.INTER_AREA); a = cv2.warpPerspective(np.ones((h, w), f32), G, (W, H))[..., None]; g = cv2.resize(cv2.GaussianBlur(cv2.resize(u, (W // 6, H // 6), interpolation=cv2.INTER_AREA), (0, 0), 8), (W, H)); return O * (1 - a * .80) + u * a * 1.15 * lys + g * 1.5 * lys
# ---------------------------------------------------------------- tekst: en lille linje og ét kæmpe nøgleord. Ren Anton med en blød skygge på scenen
class Tx:
    """L = [(cap, y, 'ORD ORD', [tider], farve)]: cap = versalhøjden, y = toppen. Ordene toner frem ét ad gangen. slut = hvor linjen er væk"""
    def __init__(s, L, slut, bmax=950, x=540, mellem=.25, kant=0.):
        s.O = []; s.slut = slut
        for q in L:
            cap, y, o, T = q[:4]; f = q[4] if len(q) > 4 else CREME; o = o.split(); h = cap; g = lambda h: [bred(w.replace('_', ' '), h / CAP) for w in o]; b = g(h); tot = sum(b) + mellem * h * (len(o) - 1)
            if tot > bmax: h *= bmax / tot; b = g(h); tot = sum(b) + mellem * h * (len(o) - 1)
            X = x - tot / 2
            for w, bb, tt in zip(o, b, T): s.O.append(dict(s=w.replace('_', ' '), x=X, y=y + h, h=h, b=bb, t=tt, f=f, stor=cap > 120)); X += bb + mellem * h
        s.bund = max(q['y'] for q in s.O)
    def lag(s, t, flyt=None, uden=()):
        def g(c):
            for i, o in enumerate(s.O):
                if i in uden: continue
                k = kl((t - o['t'] + .035) / (.07 if o['stor'] else .10)); u = 1 - ss(s.slut - .10, s.slut, t)
                if k <= 0 or u <= 0: continue
                c.save(); dx, dy, z, r = flyt(i, o, t) if flyt else (0, 0, 1, 0); z *= 1 + (.16 if o['stor'] else .0) * (1 - ud(k)) + (.03 * math.exp(-9 * (t - o['t'])) if o['stor'] and t > o['t'] else 0); mx, my = o['x'] + o['b'] / 2, o['y'] - o['h'] / 2; c.translate(mx + dx, my + dy); c.rotate(r); c.scale(z, z); c.translate(-mx, -my); c.drawString(o['s'], o['x'], o['y'], skrift(o['h'] / CAP), P(o['f'], k * u)); c.restore()
        return flade(g)
    def paa(s, O, t, flyt=None, sk=.62, uden=(), lys=1.):
        if t < s.O[0]['t'] - .04 or t >= s.slut: return O
        return saet_tekst(O, s.lag(t, flyt, uden), sk, lys)
@lru(None)
def _pap(): return 1 - .055 * np.clip(stoej(77, W, H, 1.1), -1.2, 2.2)[..., None] - .03 * np.clip(stoej(78, W, H, 40), -2, 2)[..., None]
def saet_tekst(O, q, sk=.62, lys=1.):
    z = 6; a = cv2.resize(q[..., 3], (W // z, H // z), interpolation=cv2.INTER_AREA); a = np.maximum(cv2.GaussianBlur(a, (0, 0), 9) * 1.25, cv2.GaussianBlur(a, (0, 0), 2.2) * .8); a = cv2.warpAffine(a, np.float32([[1, 0, 1.2], [0, 1, 2.2]]), (W // z, H // z)); O = O * (1 - np.clip(cv2.resize(a, (W, H)), 0, 1)[..., None] * sk); return O * (1 - q[..., 3:]) + q[..., :3] * _pap() * lys
# ---------------------------------------------------------------- fælles finish
@lru(None)
def _vg(): r = np.hypot((XX - 540) / 830, (YY - 930) / 1240); return (1 - .50 * ss(.42, 1.12, r)).astype(f32)[..., None]
@lru(None)
def _stoev():
    r = np.random.default_rng(3); I = np.zeros((H, W), f32); [cv2.circle(I, (int(r.integers(0, W)), int(r.integers(0, H))), int(r.integers(1, 3)), float(r.uniform(.2, .7)), -1, cv2.LINE_AA) for _ in range(90)]; return cv2.GaussianBlur(I, (0, 0), .8)[..., None]
def finish(I, n, korn_=.020, vig_=1., gl=.7):
    l = np.clip(I @ LUM, 0, 1); z = cv2.resize(I, (W // 6, H // 6), interpolation=cv2.INTER_AREA); z = cv2.GaussianBlur(np.maximum(z - .62, 0), (0, 0), 9); I = I + cv2.resize(z, (W, H)) * gl; I = I * (1 + (_vg() - 1) * vig_); I = np.maximum(I, 0); I = I / (1 + .13 * I) * 1.10; g = F16._korn()[(n * 3) % 5]; g = g if n % 2 else g[:, ::-1]; I = I + g * korn_ * (.45 + 1.5 * l * (1 - l))[..., None]; return np.clip(I * .985 + .013, 0, 1)
def ned(I, v):
    """lodret bevægelsessløring: elevatoren kører. v = px pr. billede"""
    v = int(abs(v)); return I if v < 4 else cv2.blur(I, (1, v | 1), borderType=cv2.BORDER_REFLECT)
def side(I, v): v = int(abs(v)); return I if v < 4 else cv2.blur(I, (v | 1, 1), borderType=cv2.BORDER_REFLECT)
@lru(None)
def _beton():
    """kanten af etagen, der kører forbi mellem to scener: beton med støv og en lysende revne over og under"""
    h = 620; s = stoej(5, W, h, 1.4) * .018 + stoej(6, W, h, 9) * .022 + stoej(7, W, h, 60) * .03; y = np.arange(h)[:, None] / h; b = (.115 + s) * (1 - .55 * np.abs(y - .5) * 2); b = b + .20 * np.exp(-((y - .06) / .010) ** 2) + .16 * np.exp(-((y - .94) / .010) ** 2) - .08 * np.exp(-((y - .5) / .004) ** 2); return np.repeat(np.clip(b, 0, 1)[..., None], 3, 2) * np.array([1., 1.02, .98], f32)
def etage(A, B, k, op=True):
    """overgangen: elevatoren kører en etage. A ryger ud, betonkanten passerer, og B kommer. k = 0-1"""
    h = _beton().shape[0]; e = k * k * (3 - 2 * k); y = int(round((H + h) * e)); q = np.vstack([A, _beton(), B]) if not op else np.vstack([B, _beton(), A]); o = y if not op else H + h - y; I = q[o:o + H]; return ned(I, 1.5 * (H + h) * 6 * k * (1 - k) / 9)

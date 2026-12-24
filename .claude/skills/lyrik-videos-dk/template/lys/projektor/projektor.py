"""PROJEKTOREN: rapperens rigtige billeder kastet op på en mørk væg af en gammel projektor (efter brugerens reference R2, Gadepenge-videoen).
Alt lys er regnet: billede + ord = lys på væggen, og strålerne ned til linsen er det samme lys set gennem røg.
    B = foto('fil.jpg', midte=(x,y), bredde=px, ...)      klargør et billede (beskæring, skarphed, kontrast, farve)
    L = nul(); laeg(L, B, x, y, skala, rot, maske, styrke)  kaster det op på væggen
    billede = faerdig(L, ord_=[...], t=..., linse=(x, styrke), hoejde=...)   lægger ord, stråler, støv, korn og linse på"""
import cv2, numpy as np, skia, os, functools
W, H = 1080, 1920; f32 = np.float32; _MAPPE = os.path.dirname(os.path.realpath(__file__)); VARM = np.array([1., .955, .885], f32)[::-1].copy()      # BGR, varm hvid som en gammel pære
def nul(): return np.zeros((H, W, 3), f32)
def ss(a, b, x): x = np.clip((x - a) / (b - a + 1e-9), 0, 1); return x * x * (3 - 2 * x)
def ud(k): k = np.clip(k, 0, 1); return 1 - (1 - k) ** 3
def stoej(seed, w, h, s, n=1): r = np.random.default_rng(seed).normal(0, 1, (h, w)).astype(f32); q = cv2.GaussianBlur(r, (0, 0), s); return q / (q.std() + 1e-9)
# ---------- billeder ----------
def beskaer(I, midte, bredde, forhold, st):
    """klipper et felt ud (bredde px i kilden, højde = bredde*forhold) og gør det st px bredt. Uden for billedet bliver sort"""
    b, h = bredde, bredde * forhold; M = np.float32([[st / b, 0, -(midte[0] - b / 2) * st / b], [0, st / b, -(midte[1] - h / 2) * st / b]]); return cv2.warpAffine(I, M, (int(st), int(st * forhold)), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
def foto(fil, midte, bredde, forhold=1.2, st=1080, sh=True, lav=1., hoej=99.4, gamma=1., klahe=1.5, tone=None, farve=1., skarp=.38):
    """-> lineært lys BGR. sh = varm sort-hvid. tone = (mørk, lys) BGR 0-1 giver duotone. farve = mætning, når sh er False"""
    I = cv2.imread(fil) if isinstance(fil, str) else fil; assert I is not None, fil
    I = cv2.bilateralFilter(I, 7, 16, 5); I = beskaer(I, midte, bredde, forhold, st); g = cv2.cvtColor(I, cv2.COLOR_BGR2GRAY) if tone is None else I.max(2)
    if klahe: g2 = cv2.createCLAHE(klahe, (4, 5)).apply(g); g = cv2.addWeighted(g, .35, g2, .65, 0)
    x = g.astype(f32) / 255; u = x[x > 4 / 255]; u = u if u.size > 99 else x; a, b = np.percentile(u, lav), np.percentile(u, hoej); x = np.clip((x - a) / (b - a + 1e-6), 0, 1)
    x = np.clip(x + skarp * (x - cv2.GaussianBlur(x, (0, 0), 3.2)) + .35 * skarp * (x - cv2.GaussianBlur(x, (0, 0), 14)), 0, 1.1) ** gamma
    if tone is not None: m, l = np.array(tone[0], f32), np.array(tone[1], f32); y = (m + (l - m) * x[..., None]) * np.minimum(1, x[..., None] * 1.6 + .0)
    elif sh: y = x[..., None] * VARM
    else:
        J = I.astype(f32) / 255; gg = np.maximum(J @ np.array([.114, .587, .299], f32), .02)[..., None]; y = np.clip(gg + (J - gg) * farve, 0, None) / gg * x[..., None]; y = np.minimum(y, 1.15)
    return np.maximum(y, 0).astype(f32) ** 2.0
@functools.lru_cache(64)
def firkant(b, h, bloed=26, r=18, seed=1):
    """projektorens firkant: bløde, lidt skæve kanter"""
    P = 3 * int(bloed) + 4; m = np.zeros((h, b), f32); cv2.rectangle(m, (P // 2, P // 2), (b - P // 2, h - P // 2), 1, -1); m = cv2.GaussianBlur(m, (0, 0), bloed / 2.2); return m
@functools.lru_cache(64)
def rund(b, h, bloed=.16, seed=2):
    y, x = np.mgrid[0:h, 0:b].astype(f32); r = np.hypot((x - b / 2) / (b / 2), (y - h / 2) / (h / 2)); return (1 - ss(1 - bloed * 2, 1, r)).astype(f32)
def baand(b, h, top=.12, bund=.2):
    """fylder hele bredden, blød for oven og for neden"""
    y = np.linspace(0, 1, h, dtype=f32)[:, None]; return np.repeat((ss(0, top, y) * (1 - ss(1 - bund, 1, y))) ** 1.8, b, 1).astype(f32)
def laeg(L, B, x, y, s=1., rot=0., maske=None, k=1., slor=0., oven=False, hoejde=None):
    """kaster billedet B op med midten i (x,y). oven = dækker det, der er der (skygge/klistret), ellers lægges lyset til"""
    h, b = B.shape[:2]; M = cv2.getRotationMatrix2D((b / 2, h / 2), rot, s); M[:, 2] += (x - b / 2, y - h / 2); C = B if maske is None else B * np.dstack([maske ** 1.55, maske ** 1.15, maske ** .92])      # kanten af lyset er rødbrun som i en gammel linse
    if slor > .4: C = cv2.GaussianBlur(C, (0, 0), slor)
    C = cv2.warpAffine(C, M.astype(f32), (W, H), flags=cv2.INTER_LINEAR)
    if oven: m = cv2.warpAffine(maske if maske is not None else np.ones((h, b), f32), M.astype(f32), (W, H)); L *= (1 - m * min(k, 1))[..., None]
    L += C * f32(k); return L
def film(L, dy, slor=0.):
    """filmen glider i lågen: billedet ruller lodret og kommer igen"""
    dy = int(round(dy)) % H; Q = np.roll(L, dy, 0) if dy else L; return cv2.blur(Q, (1, int(slor) | 1)) if slor > 1 else Q
# ---------- ord: hver linje strækkes til samme bredde med skriftens egen bredde (Saira 50-125) ----------
VB = [50 + 2.5 * i for i in range(31)]
@functools.lru_cache(40)
def _type(w): return skia.Typeface.MakeFromFile(f'{_MAPPE}/saira/s{int(round(w * 10)):04d}.ttf')
@functools.lru_cache(400)
def _pas(tekst, bred, hoej):
    """bredde-akse og størrelse, så linjen fylder bred px med store bogstaver på hoej px"""
    st = hoej / .702
    for w in VB:
        F = skia.Font(_type(w), st); F.setSubpixel(True); m = F.measureText(tekst)
        if m >= bred: break
    if m > bred: st *= bred / m if w == 50 else 1.
    F = skia.Font(_type(w), st); F.setSubpixel(True); sx = bred / F.measureText(tekst) if .9 < bred / F.measureText(tekst) < 1.12 else 1.; return w, st, sx
class Linje:
    """Linje('MIT FOKUS', [t0, t1], y=grundlinje, h=bogstavhøjde, x=75, b=845). Ordene toner frem på deres tid"""
    def __init__(s, tekst, tider, y, h=140, x=75, b=845, farve=(.93, .965, 1.), til=None, k=1.12, neg=False, fyld=True):
        s.o = tekst.split(' '); s.t = list(tider); assert len(s.o) == len(s.t), (tekst, tider); s.y, s.h, s.x, s.b, s.farve, s.til, s.k, s.neg, s.fyld, s.tekst = y, h, x, b, np.array(farve, f32), til, k, neg, fyld, tekst
    def masker(s): return _masker(s.tekst, s.x, s.y, s.h, s.b, s.fyld)
@functools.lru_cache(200)
def _masker(tekst, x, y, h, b, fyld):
    w, st, sx = _pas(tekst, b, h); F = skia.Font(_type(w), st); F.setSubpixel(True); F.setEdging(skia.Font.Edging.kAntiAlias); UDN = []; o = tekst.split(' '); y0 = max(0, int(y - h * 1.55)); y1 = min(H, int(y + h * .35))
    for i, q in enumerate(o):
        S = skia.Surface(W, y1 - y0); c = S.getCanvas(); c.clear(0xFF000000); fx = x + F.measureText(' '.join(o[:i]) + (' ' if i else '')) * sx; c.translate(fx, y - y0); c.scale(sx, 1); c.drawString(q, 0, 0, F, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); UDN.append((S.toarray()[..., 0].astype(f32) / 255))
    return y0, y1, UDN
def ordlys(linjer, t, seed=0):
    """-> (maske HxW 0-1, lys HxWx3, sort HxW). Ordet kommer sløret og for lyst og stiller skarpt på 4 billeder"""
    T = np.zeros((H, W), f32); C = nul(); S = None
    for li in linjer:
        if li.til is not None and t >= li.til: continue
        if t < li.t[0] - .034: continue
        y0, y1, M = li.masker()
        for m, t0 in zip(M, li.t):
            u = (t - t0 + .017) / .13
            if u < 0: continue
            a = .5 + .5 * ss(0, .5, u); sl = 13 * (1 - ud(u)); q = m
            if sl > .5: q = cv2.GaussianBlur(q, (0, 0), sigmaX=sl * .55, sigmaY=sl)
            if li.neg: S = np.zeros((H, W), f32) if S is None else S; S[y0:y1] = np.maximum(S[y0:y1], q * min(1, a * 1.1)); continue
            q = q * a; T[y0:y1] = np.maximum(T[y0:y1], q); C[y0:y1] += (q * li.k * (1 + .9 * (1 - ud(u))))[..., None] * li.farve
    return T, C, S
# ---------- luften, linsen og finishen ----------
@functools.lru_cache(4)
def _vaeg(seed=5):
    a = stoej(seed, W, H, 1.1); b = stoej(seed + 1, W // 4, H // 4, 2.2); b = cv2.resize(b, (W, H), interpolation=cv2.INTER_CUBIC); d = stoej(seed + 2, W // 20, H // 20, 2.5); d = cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC); r = a - np.roll(a, (2, 1), (0, 1)); return np.clip(1 + .030 * r + .022 * b + .05 * d, .6, 1.4).astype(f32)
@functools.lru_cache(2)
def _korn(n=12):
    r = np.random.default_rng(77); return [cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(f32), (0, 0), .75) for _ in range(n)]
@functools.lru_cache(2)
def _vig(): y, x = np.mgrid[0:H, 0:W].astype(f32); r = np.hypot((x - W / 2) / (W * .78), (y - H * .47) / (H * .66)); return (1 - .55 * ss(.55, 1.15, r)).astype(f32)
w6, h6 = W // 6, H // 6; YY6, XX6 = np.mgrid[0:h6, 0:w6].astype(f32); RIL = stoej(3, 2400, 1, 6)[0] * .5 + stoej(4, 2400, 1, 22)[0] * .6
def straaler(L, px, t, tekst=None):
    """røgen mellem linsen og væggen: hvert punkt får det lys, der går igennem det på vej op til billedet"""
    A = cv2.GaussianBlur(cv2.resize(L, (w6, h6), interpolation=cv2.INTER_AREA), (0, 0), 1.3); P = (px / 6, (H + 70) / 6); S = np.zeros_like(A)
    for i in range(88):
        s = 1.031 ** i; M = np.float32([[s, 0, P[0] * (1 - s)], [0, s, P[1] * (1 - s)]]); S += cv2.warpAffine(A, M, (w6, h6), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    S /= 27.; vin = np.arctan2(XX6 - P[0], P[1] - YY6); rr = np.hypot(XX6 - P[0], P[1] - YY6); q = (vin + 1.6) / 3.2 * 1500 + 120; n = np.interp((q + 8 * t) % 2399, np.arange(2400), RIL).astype(f32); n2 = np.interp((q * 1.7 + 300 - 13 * t) % 2399, np.arange(2400), RIL).astype(f32)
    S *= np.clip(.78 + .34 * n + .26 * n2, .12, 2.)[..., None]; S *= (ss(0, 60, rr) * (.55 + .45 * ss(40, 190, rr)))[..., None]
    if tekst is not None:
        a = cv2.resize(tekst, (w6 * 2, h6 * 2), interpolation=cv2.INTER_AREA); p = (P[0] * 2, P[1] * 2); q = np.zeros_like(a)
        for i in range(26): s = 1.0085 ** i; q += cv2.warpAffine(a, np.float32([[s, 0, p[0] * (1 - s)], [0, s, p[1] * (1 - s)]]), (w6 * 2, h6 * 2), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP) * .9 ** i
        S = cv2.resize(S, (w6 * 2, h6 * 2)) * 1. + q * .05
    return cv2.resize(cv2.GaussianBlur(S, (0, 0), 1.2), (W, H), interpolation=cv2.INTER_LINEAR)
_r = np.random.default_rng(9); NS = 260; STV = dict(x=_r.random(NS), y=_r.random(NS), z=_r.random(NS), v=_r.random(NS), f=_r.random(NS))
def stoev(O, lys, t, T):
    """støv i strålen. Kører rundt på T sekunder, så filmen kan gå i ring"""
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0xFF000000); g = cv2.resize(lys.max(2), (54, 96), interpolation=cv2.INTER_AREA); g = cv2.GaussianBlur(g, (0, 0), 3)
    for i in range(NS):
        n = 1 + int(STV['v'][i] * 3); m = 1 + int(STV['f'][i] * 4); x = (STV['x'][i] + (n if i % 2 else -n) * t / T + .02 * np.sin(2 * np.pi * (m * t / T + STV['z'][i]))) % 1 * W; y = (STV['y'][i] - m * t / T) % 1 * H; z = STV['z'][i]; l = min(1, .10 + 1.3 * g[min(95, int(y / 20)), min(53, int(x / 20))]) * (.55 + .45 * np.sin(2 * np.pi * (8 * m * t / T + STV['f'][i])))
        if z > .955: r, a = 6 + 200 * (z - .955), .16; l = max(l, .75 * (y > H * .72)); a *= 1
        elif z > .8: r, a = 2.8, .75
        else: r, a = 1.7, 1.
        c.drawCircle(x, y, r, skia.Paint(Color4f=skia.Color4f(1, .95, .86, float(max(0, a * l))), AntiAlias=True, BlendMode=skia.BlendMode.kPlus))
    O += (S.toarray()[..., :3].astype(f32) / 255) ** 1.6 * .8; return O
@functools.lru_cache(3)
def _fjern(): y, x = np.mgrid[0:H // 2, 0:2 * W // 2].astype(f32) * 2; return x - W, y
def linse_(O, px, k, py=H - 22):
    """linsen nederst: hvid kerne, tynd ring, blåt genskin og en vandret stribe"""
    if k <= .01: return O
    x, y = np.mgrid[0:H // 2, 0:W // 2][::-1].astype(f32) * 2; d = np.hypot(x - px, y - py); q = np.zeros((H // 2, W // 2, 3), f32); v = VARM
    q += (2.6 * np.exp(-(d / 62) ** 2) + .55 * np.exp(-d / 95) + .10 * np.exp(-d / 330))[..., None] * v; q += (.42 * np.exp(-((d - 138) / 7) ** 2))[..., None] * v; q += (.16 * np.exp(-((d - 300) / 9) ** 2) * np.clip((y - py + 330) / 260, 0, 1))[..., None] * np.array([1., .62, .42], f32); q += (.34 * np.exp(-((y - (H - 34)) / 5) ** 2) * np.exp(-np.abs(x - px) / 900))[..., None] * np.array([1., .72, .78], f32)
    for a, r, s in ((.32, 34, .05), (.62, 22, .035), (.8, 46, .035), (1.15, 26, .03)):
        cx, cy = px + (W / 2 - px) * a, py + (H * .42 - py) * a; q += (s * (1 - ss(r - 3, r + 3, np.hypot(x - cx, y - cy))))[..., None] * np.array([1., .9, .8], f32)
    O += cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR) * f32(k); return O
_S = {}
def faerdig(L, ord_=(), t=0., T=30., linse=(540, 0.), hoejde=None, styrke=1., straale=1., ret=None, n=0, seed=0):
    """L = lyset på væggen (lineært). hoejde = kort (0-1) over det, ordene bliver kastet hen over, så de bøjer ved kanten af personen"""
    Tm, Tl, sort = ordlys(ord_, t)
    if hoejde is not None:
        y, x = np.mgrid[0:H, 0:W].astype(f32); my = y + hoejde * 13; mx = x + hoejde * 5; Tm = cv2.remap(Tm, mx, my, cv2.INTER_LINEAR); Tl = cv2.remap(Tl, mx, my, cv2.INTER_LINEAR)
    g = np.clip(cv2.blur(L.max(2), (3, 3)) * 1.3, 0, 1); Tl = Tl * (.74 + .34 * g)[..., None]      # billedet skinner igennem bogstaverne
    if sort is not None: L = L * (1 - .985 * sort)[..., None]
    A = L * (1 - .62 * Tm)[..., None] + Tl; A *= f32(1 + .035 * np.sin(t * 61.3) + .02 * np.sin(t * 143.7)) * f32(styrke); vg = _vaeg()
    lav = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); gl = cv2.GaussianBlur(lav, (0, 0), 3.2) * np.array([.07, .10, .16], f32) + cv2.GaussianBlur(lav, (0, 0), 13) * np.array([.050, .060, .085], f32)
    O = A * vg[..., None] + cv2.resize(gl, (W, H), interpolation=cv2.INTER_LINEAR) + straaler(np.maximum(A - .62 * styrke * Tl, 0), linse[0], t, Tl * f32(styrke)) * f32(.36 * straale); O += np.array([.0016, .0016, .0019], f32) * vg[..., None]
    O = stoev(O, O, t, T); O = linse_(O, linse[0], linse[1]); O *= _vig()[..., None]
    O = np.where(O < .72, O, .72 + .28 * (1 - np.exp(-(O - .72) / .28))); O = np.clip(O, 0, 1) ** (1 / 2.05); k = _korn()[n % 12]; l = O @ np.array([.114, .587, .299], f32); O = O + (k * (.012 + .030 * np.sqrt(np.clip(l, 0, 1)) * (1 - .55 * l)))[..., None]
    return O
def ud8(O): return (np.clip(O, 0, 1) * 255 + .5).astype(np.uint8)

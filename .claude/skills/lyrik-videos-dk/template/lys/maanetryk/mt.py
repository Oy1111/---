"""MÅNETRYKKET: rigtige gamle træsnit trykt om i to farver (preussisk blå og sort) på ét ark papir. Månen er det eneste sted, hvor der ikke er trykt: bart papir med en lampe bagved.

    m = Motiv('goyu2', z=.81, x=-1030, y=-60)        et tryk fra RAA/navn.jpg med masken MASKER/navn.png (hvid = foran månen, sort = himmel, som vi selv trykker)
    A = Ark(himmel=himmel(...))                      papir, himmel og lys
    L = A.tryk(t, [m.lag()], maane=(540, 560, 340), tekst=..., plader=dict(K=1, L=1, M=1, D=1, R=1, S=1))    lineært lys, klar til fremkald()

Hver plade kan trykkes for sig (0-1): K streger, L lyseblå, M mellemblå, D mørk, R rød, S himmel. fejl=(px) forskyder pladerne, så trykket bliver dobbelt.
Teksten er en del af trykket: sort dér, hvor månen er, og bart papir alle andre steder."""
import os, sys, math, functools, numpy as np, cv2, skia, numba as nb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
from lys import *
import lys as _l
ROD = os.environ.get('LYS_ROD', os.getcwd()); RAA = os.path.join(ROD, 'raa'); MASK = os.path.join(ROD, 'm'); CACHE = os.path.join(ROD, 'c'); os.makedirs(CACHE, exist_ok=True)
PAD = 28; WP, HP = W + 2 * PAD, H + 2 * PAD
ROED = f32((.80, .085, .035))                       # cinnober, lineær
KURVE = [(0, (1, 1, 1)), (.12, (.74, .84, .89)), (.28, (.40, .58, .72)), (.48, (.105, .235, .42)), (.68, (.026, .078, .185)), (.85, (.011, .024, .058)), (1, (.0075, .0085, .0125))]
LUT = np.stack([np.interp(np.arange(256) / 255, [k for k, _ in KURVE], [c[i] for _, c in KURVE]) for i in range(3)], 1).astype(f32)
# ---------------------------------------------------------------- papiret: håndlavet washi med lange fibre
@functools.lru_cache(2)
def washi(seed=3):
    f = f'{CACHE}/washi{seed}.npz'
    if os.path.exists(f): q = np.load(f); return q['P'], q['T'], q['N'], q['G']
    r = np.random.default_rng(seed)
    def fibre(n, lmin, lmax, b, al, sd):
        S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); q = np.random.default_rng(sd)
        for _ in range(n):
            x, y = q.uniform(-60, W + 60), q.uniform(-60, H + 60); a = q.uniform(0, 2 * math.pi); l = q.uniform(lmin, lmax); p = skia.Path(); p.moveTo(x, y); k = q.normal(0, .9, 3)
            for i in range(3): x += math.cos(a) * l / 3; y += math.sin(a) * l / 3; a0 = a; a += k[i]; p.quadTo(x + math.cos(a0) * l / 9, y + math.sin(a0) * l / 9, x + math.cos(a) * l / 6, y + math.sin(a) * l / 6)
            c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=float(q.uniform(*b)), StrokeCap=skia.Paint.kRound_Cap, Color=skia.ColorSetARGB(int(255 * q.uniform(*al)), 255, 255, 255)))
        return S.toarray()[..., 3].astype(f32) / 255
    lang = cv2.GaussianBlur(fibre(2600, 90, 420, (.8, 2.4), (.10, .42), 1), (0, 0), .7); kort = fibre(15000, 14, 70, (.6, 1.3), (.05, .22), 2); tyk = cv2.GaussianBlur(fibre(70, 160, 520, (2.5, 5.), (.25, .6), 4), (0, 0), 1.1)
    sky = .55 * stoej(W, H, 120, seed, 4) + .45 * stoej(W, H, 26, seed + 9, 3); fin = stoej(W, H, 5, seed + 3, 3)
    hoej = .06 * lang + .11 * kort + .03 * tyk + .05 * fin; hoej = cv2.GaussianBlur(hoej, (0, 0), .7)
    P = (.93 + .035 * sky + .05 * (lang + kort) - .03 * fin)[..., None] * f32((.865, .795, .665))
    T = np.clip(1.04 - .30 * sky - .42 * lang - .26 * kort - .55 * tyk + .05 * fin, .1, 1.2)                # lyset, der slipper igennem bagfra: fibrene er mørke
    N = np.stack([cv2.Sobel(hoej, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(hoej, cv2.CV_32F, 0, 1, ksize=3)], 2) * .9
    # trækornet og de små hvide prikker (goma-zuri), hvor farven ikke nåede ned i papiret
    aar = cv2.resize(r.random((6, W)).astype(f32), (W, H), interpolation=cv2.INTER_CUBIC); aar = cv2.GaussianBlur(aar, (0, 0), .9); v = (stoej(W, H, 460, seed + 5, 2) - .5) * 90; x, y = gitter(); aar = cv2.remap(aar, x + v, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); aar = (aar - aar.mean()) / aar.std()
    goma = np.clip((stoej(W, H, 4, seed + 6, 2) - .74) * 5, 0, 1); G = np.clip(.5 + .16 * aar + .5 * goma - .10 * (stoej(W, H, 200, seed + 8, 3) - .5), 0, 1)
    tmp = f'{f}.{os.getpid()}.npz'; np.savez(tmp, P=P.astype(f32), T=T.astype(f32), N=N.astype(f32), G=G.astype(f32)); os.replace(tmp, f); return washi(seed)
# ---------------------------------------------------------------- et gammelt tryk bliver til plader
def taethed(I, pap=None, sort=.022, doed=.05, roed=1.):
    """BGR-billede -> (mørkhed 0-1, rødt 0-1). Blå farve tæller som mørk, rød får sin egen plade"""
    L = lin(I)[..., ::-1]; Y = .52 * L[..., 0] + .40 * L[..., 1] + .08 * L[..., 2]; p = pap or float(np.percentile(Y[::4, ::4], 96)); d = np.log(np.maximum(p, 1e-4) / np.maximum(Y, 1e-4)) / math.log(p / sort); d = np.clip((d - doed) / (1 - doed), 0, 1)
    r = np.clip((L[..., 0] - 1.25 * np.maximum(L[..., 1], L[..., 2])) / np.maximum(L[..., 0], .04), 0, 1); r = np.clip((r - .30) / .28, 0, 1) * roed * np.clip((L[..., 0] - .06) / .10, 0, 1); return d.astype(f32), r.astype(f32)
class Motiv:
    """z = hvor meget trykket forstørres på skærmen, x, y = hvor dets øverste venstre hjørne står. maske: '' = navnet, None = hele trykket er himmel-frit (alt foran), 'ren' = intet foran"""
    def __init__(s, navn, z, x, y, maske='', rot=0., pap=None, sort=.022, doed=.05, roed=1., skarp=.6, spejl=False, kant=.8, gam=1., streg=3.2):
        import hashlib; noegle = hashlib.md5(repr((navn, z, maske, pap, sort, doed, roed, skarp, spejl, kant, gam, streg, os.path.getmtime(f'{RAA}/{navn}.jpg'), os.path.getmtime(f'{MASK}/{maske or navn}.png') if maske is not None else 0)).encode()).hexdigest()[:12]; f = f'{CACHE}/{navn}_{noegle}.npy'; s.z, s.x, s.y, s.rot = z, x, y, rot
        if os.path.exists(f): s.A = np.load(f); return
        I = cv2.imread(f'{RAA}/{navn}.jpg'); h, w = I.shape[:2]; ww, hh = int(w * z), int(h * z); F = np.full((h, w), 255, np.uint8) if maske is None else cv2.resize(cv2.imread(f'{MASK}/{maske or navn}.png', 0), (w, h), interpolation=cv2.INTER_CUBIC)
        if z < 1: J = cv2.resize(I, (ww, hh), interpolation=cv2.INTER_AREA)
        else: J = cv2.resize(cv2.bilateralFilter(I, 5, 18, 3), (ww, hh), interpolation=cv2.INTER_CUBIC)
        d, r = taethed(J, pap, sort, doed, roed)
        if skarp: d = np.clip(d + skarp * (d - cv2.GaussianBlur(d, (0, 0), 1.2 * max(1, z))) + .5 * skarp * (d - cv2.GaussianBlur(d, (0, 0), 3.2 * max(1, z))), 0, 1)
        if gam != 1: d = d ** gam
        F = cv2.resize(F, (ww, hh), interpolation=cv2.INTER_CUBIC if z > 1 else cv2.INTER_AREA).astype(f32) / 255; F = cv2.GaussianBlur(F, (0, 0), kant * max(1, z)); F = np.clip((F - .5) * 2.2 + .5, 0, 1)
        zz = max(1., z); b = cv2.GaussianBlur(d, (0, 0), 5.5 * zz); k = np.clip((d - b) * streg - .10, 0, 1); k = np.maximum(k, np.clip((d - .9) * 4, 0, 1) * np.clip(1.6 - b * 1.3, 0, 1)); d = np.maximum(d, .94 * k)          # stregerne: det, der er mørkere end sine naboer. De tynde streger i ansigterne skal være lige så sorte som de tykke
        A = np.stack([d, k, r, F], 2)
        if spejl: A = A[:, ::-1]
        s.A = (np.clip(A, 0, 1) * 255 + .5).astype(np.uint8).copy(); tmp = f'{f}.{os.getpid()}.npy'; np.save(tmp, s.A); os.replace(tmp, f)
    def lag(s, dx=0., dy=0., zz=1., rot=0., om=(540, 960), sx=1., klip=None):
        """lagt på arket. zz og rot drejer om punktet om (på skærmen). sx = gør smallere (et ark, der vender sig). klip = (x0, x1) i skærmpunkter"""
        a = math.radians(rot + s.rot); c, q = math.cos(a) * zz, math.sin(a) * zz; M = f32([[c * sx, -q, 0], [q * sx, c, 0]]); px, py = s.x - om[0], s.y - om[1]; M[0, 2] = c * sx * px - q * py + om[0] + dx + PAD; M[1, 2] = q * sx * px + c * py + om[1] + dy + PAD; return cv2.warpAffine(s.A, M, (WP, HP), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
def oven(B, O):
    """læg laget O oven på B (begge fra Motiv.lag)"""
    a = O[..., 3:].astype(f32) / 255; C = B.astype(f32); C[..., :3] = C[..., :3] * (1 - a) + O[..., :3] * a; C[..., 3:] = np.maximum(C[..., 3:], O[..., 3:]); return (C + .5).astype(np.uint8)
def tom(d=0, f=0): A = np.zeros((HP, WP, 4), np.uint8); A[..., 0] = int(d * 255); A[..., 3] = int(f * 255); return A
def polygon(A, q, v=0, kanal=3, bloed_=1.):
    """tegn i en kanal (0 mørkhed, 1 streger, 2 rød, 3 foran) på skærmens punkter"""
    m = np.zeros((HP, WP), np.uint8); cv2.fillPoly(m, [np.int32([[(x + PAD) * 8, (y + PAD) * 8] for x, y in q])], 255, cv2.LINE_AA, 3); m = cv2.GaussianBlur(m, (0, 0), bloed_).astype(f32) / 255; A[..., kanal] = (A[..., kanal] * (1 - m) + v * 255 * m).astype(np.uint8); return A
# ---------------------------------------------------------------- himlen: vores egen plade med bokashi (farven tørret af forneden)
@functools.lru_cache(64)
def himmel(top=.97, midt=.70, bund=.34, y1=560, y2=1150, seed=1, stjerner=0, hoved=170):
    x, y = gitter(); d = np.interp(y[:, 0], [0, hoved, y1, y2, H], [max(top, .97), top, midt, bund, bund]).astype(f32)[:, None] * np.ones((1, W), f32); d = cv2.GaussianBlur(d, (0, 0), 40); d += (stoej(W, H, 300, seed + 20, 3) - .5) * .06
    if stjerner:
        r = np.random.default_rng(seed); S = np.zeros((H, W), np.uint8)
        for _ in range(stjerner): cv2.circle(S, (int(r.uniform(0, W)), int(r.uniform(0, y2) ** 1)), int(r.choice([1, 2, 2, 3])), 255, -1, cv2.LINE_AA)
        d = d * (1 - S.astype(f32) / 255)
    return np.clip(d, 0, 1)
@functools.lru_cache(16)
def gnid(seed=0, art='baren'):
    """rækkefølgen, farven kommer i, når pladen bliver gnedet på med håndballen. 0 = først"""
    x, y = gitter(W // 2, H // 2); x, y = x * 2, y * 2; n = stoej(W // 2, H // 2, 60, 70 + seed, 3); n2 = stoej(W // 2, H // 2, 9, 80 + seed, 2)
    if art == 'baren': b = 300.; u = np.floor((y + .35 * x) / b); v = (x / W) * (u % 2 == 0) + (1 - x / W) * (u % 2 == 1); q = (u - u.min() + v) / (u.max() - u.min() + 1)
    elif art == 'op': q = 1 - y / H
    elif art == 'ned': q = y / H
    elif art == 'ud': q = np.hypot(x - 540, y - 560) / 1480
    elif art == 'hoejre': q = x / W
    elif art == 'venstre': q = 1 - x / W
    else: q = n
    q = q * .84 + .10 * n + .06 * n2; lo, hi = np.percentile(q, (.2, 99.8)); return cv2.resize(np.clip((q - lo) / (hi - lo), 0, 1), (W, H), interpolation=cv2.INTER_LINEAR).astype(f32)
@nb.njit(fastmath=True, cache=True)
def _tryk(A, S, P, TR, N, G, LU, Gn, pr, of, mo, tx, hal, hu, la, fr, ba, wet, sk, O, E):
    """A = (HP, WP, 4) mørkhed, streger, rød, foran. S = himmel. pr = 6 tal: K L M D R S. of = (5, 2) hele pixels. mo = (x, y, R, mørk side 0-1, fase -1..1, trykt 0-1, kant-slør)"""
    h, w = S.shape; cx, cy, R, moerk, fase, mi, slo = mo; lx, ly, lz, lfald, bx, by, bR, bs, bh, amb = la
    for i in range(h):
        for j in range(w):
            g = Gn[i, j]
            def _r(p): return 0. if p <= 0 else 1. if p >= 1 else min(1., max(0., (p * 1.12 - g) / .12))
            k_, l_, m_, d_, r_, s_ = _r(pr[0]), _r(pr[1]), _r(pr[2]), _r(pr[3]), _r(pr[4]), _r(pr[5])
            f = A[i + PAD, j + PAD, 3] / 255.
            dx = j + .5 - cx; dy = i + .5 - cy; r = math.sqrt(dx * dx + dy * dy); a_ = math.atan2(dy, dx); Rk = R * (1 + .0035 * math.sin(5 * a_ + 1) + .002 * math.sin(11 * a_ + 2)); mm = min(1., max(0., (Rk - r) / slo + .5))
            hl = hal[i, j]; f *= 1 - hl * mm
            # månens mørke side: skyggekanten er en ellipse
            inde = mm; e_m = .035 * G[i, j]
            if moerk > 0 and mm > 0:
                hh = math.sqrt(max(0., 1 - (dy / max(R, 1)) ** 2)); tk = fase * hh; u = (dx / max(R, 1) - tk) * R / 3. + .5; u = min(1., max(0., u)); e_m = max(e_m, moerk * (1 - u)); inde = mm * u
            inde *= 1 - mi; e_s = S[i, j] * s_; e = e_s * (1 - mm) + mm * (e_m * (1 - mi) + mi * e_s)
            if f > .002:
                v = k_ * A[i + PAD + of[0, 1], j + PAD + of[0, 0], 1] / 255.; q = A[i + PAD + of[1, 1], j + PAD + of[1, 0], 0] / 255.; v = max(v, l_ * min(q, .30)); q = A[i + PAD + of[2, 1], j + PAD + of[2, 0], 0] / 255.; v = max(v, m_ * min(q, .54)); q = A[i + PAD + of[3, 1], j + PAD + of[3, 0], 0] / 255.; v = max(v, d_ * q); e = e * (1 - f) + v * f; inde *= 1 - f
            roed = r_ * A[i + PAD + of[4, 1], j + PAD + of[4, 0], 2] / 255. * f
            hq = hu[i, j]
            if hq > 0: e *= 1 - hq; inde = max(inde, hq)
            if hl > 0: maal = .0 * inde + .86 * (1 - inde); e = e * (1 - hl) + hl * (min(e, .04) * inde + max(e, maal) * (1 - inde)); roed *= 1 - hl
            t = tx[i, j]; ind_ = inde
            if t > 0: e = e * (1 - t) + t * (.985 * inde); roed *= 1 - t
            e = max(e * (1 - roed * .9), f * (1 - t) * (1 - hl) * k_ * A[i + PAD + of[0, 1], j + PAD + of[0, 0], 1] / 255. * .93) if roed > 0 else e
            e *= 1 - (G[i, j] - .5) * .34 * (1 - .55 * e); E[i, j] = min(1., max(0., e)); O[i, j, 0] = roed; O[i, j, 1] = hq; O[i, j, 2] = t
    for i in range(h):
        i0, i1 = max(0, i - 1), min(h - 1, i + 1)
        for j in range(w):
            j0, j1 = max(0, j - 1), min(w - 1, j + 1); e = E[i, j]; roed = O[i, j, 0]; hq = O[i, j, 1]; nx = N[i, j, 0] + .55 * (E[i, j1] - E[i, j0]); ny = N[i, j, 1] + .55 * (E[i1, j] - E[i0, j]); il = 1 / math.sqrt(nx * nx + ny * ny + 1); nx *= il; ny *= il; nz = il
            dx = lx - j; dy = ly - i; r2 = dx * dx + dy * dy + lz * lz; q = 1 / math.sqrt(r2); dx *= q; dy *= q; dz = lz * q; nl = max(0., nx * dx + ny * dy + nz * dz) * lfald * lfald / r2
            hz = dz + 1; ih = 1 / math.sqrt(dx * dx + dy * dy + hz * hz); nh = max(0., (nx * dx + ny * dy + nz * hz) * ih); sp = (wet * nh ** 40 * .55 + .02 * nh ** 14) * e * nl
            k = int(e * 255 + .5); bx_ = j - bx; by_ = i - by; rb = math.sqrt(bx_ * bx_ + by_ * by_); B = bs * (1. / (1. + (rb / bR) ** 6)) + bh * math.exp(-rb / (1.25 * bR)) + amb + 1.1 * hq * (bs if bs > .3 else .9); tr = TR[i, j]
            for c in range(3):
                T = LU[k, c] * (1 - roed + roed * sk[c]); O[i, j, c] = P[i, j, c] * T * (nl * fr[c] + .05) + B * tr * ba[c] * T + sp * .5
    return O
class Lys:
    """lampen foran (kold, skrå) og lampen bag papiret (varm, midt i månen)"""
    def __init__(s, x=160, y=-260, z=950, fald=1500, farve=(.80, .92, 1.06), styrke=.62, bag=1.0, bagR=None, skaer=.10, grund=.012, bagfarve=(1., .715, .37), bx=None, by=None): s.__dict__.update(locals())
def tryk(A, S, t=0., maane=(540, 560, 340), plader=None, fejl=(0, 0, 0, 0, 0), tekst=None, halo=None, lys=None, gn=None, vaad=0., moerk=0., fase=-1., trykt=0., slo=1.6, hul=None, washi_=3, ud_=None):
    """ét ark, som det ligger under lampen. Returnerer lineært lys"""
    P, TR, N, G = washi(washi_); q = dict(K=1, L=1, M=1, D=1, R=1, S=1); q.update(plader or {}); lys = lys or Lys(); cx, cy, R = maane
    of = np.zeros((5, 2), np.int64)
    for i, v in enumerate(fejl): vx, vy = (v, v * .6) if np.isscalar(v) else v; of[i] = (int(max(-PAD, min(PAD, round(vx)))), int(max(-PAD, min(PAD, round(vy)))))
    nul = _nul(); O = np.empty((H, W, 3), f32); E = np.empty((H, W), f32); bR = lys.bagR or max(R, 30) * 1.06
    la = np.array([lys.x, lys.y, lys.z, lys.fald, cx if lys.bx is None else lys.bx, cy if lys.by is None else lys.by, bR, lys.bag, lys.skaer, lys.grund], np.float64)
    R_ = _tryk(A, S, P, TR, N, G, LUT, gn if gn is not None else gnid(), np.array([q[k] for k in 'KLMDRS'], np.float64), of, np.array([cx, cy, R, moerk, fase, trykt, slo], np.float64), tekst if tekst is not None else nul, halo if halo is not None else nul, hul if hul is not None else nul, la, f32(lys.farve) * lys.styrke, f32(lys.bagfarve), float(vaad), ROED, O, E)
    if ud_ is not None: ud_.append(E)          # mørkheden i det færdige tryk, til Blok()
    return R_
@functools.lru_cache(1)
def _nul(): return np.zeros((H, W), f32)
# ---------------------------------------------------------------- teksten som maske
class Ord:
    """linjer = [(y-toppen, størrelse, [(ord, tid), ...], til), ...]. Størrelsen er versalernes højde i pixels; en linje bliver aldrig bredere end maks"""
    def __init__(s, *linjer, maks=960, x=540, font='anton', mellem=.26, halo=15):
        s.L = []; s.halo = halo
        for q in linjer:
            y, hoejde, ord_, til = q[:4]; k = q[4] if len(q) > 4 else {}; st = hoejde / KAP; f = k.get('font', font); mx = k.get('maks', maks); me = k.get('mellem', mellem); b = lambda st: sum(bredde(o, st, f) for o, _ in ord_) + st * me * (len(ord_) - 1); st = min(st, st * mx / b(st)); xx = k.get('x', x) - b(st) / 2; r = []
            for i, (o, t0) in enumerate(ord_): bo = bredde(o, st, f); r.append((o, t0, xx, bo, i)); xx += bo + st * me
            s.L.append((y, st, r, til, f, k))
    def tegn(s, t, rystet=0., dx=0., dy=0.):
        M = np.zeros((H, W), f32); var = False; yngst = 9.
        for y, st, r, til, f, k in s.L:
            if t >= til or t < r[0][1] - .05: continue
            for o, t0, x, b, i in r:
                q = d_(t, t0 - .045, t0 + .025)
                if q <= 0: continue
                if 'til' in k and o in k['til'] and t >= k['til'][o]: continue
                a, _, P_, bund = _l._ordlag(o, float(round(st, 2)), i, .5, f, 0.); sk = 1 + .07 * (1 - ud(d_(t, t0 - .045, t0 + .12))); hh, ww = a.shape; cx, cy = x + b / 2 + dx, y + KAP * st / 2 + dy; ro = k.get('rot', 0.); c_, s_ = math.cos(math.radians(ro)) * sk, math.sin(math.radians(ro)) * sk; ax, ay = ww / 2, bund - KAP * st / 2
                T = f32([[c_, -s_, cx - c_ * ax + s_ * ay], [s_, c_, cy - s_ * ax - c_ * ay]]); M = np.maximum(M, cv2.warpAffine(a, T, (W, H), flags=cv2.INTER_LINEAR) * q); var = True; yngst = min(yngst, max(0, t - t0))
        if not var: return None, None, 9.
        h = s.halo; Hq = cv2.dilate(cv2.resize(M, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (h, h))); Hq = cv2.resize(cv2.GaussianBlur(Hq, (0, 0), 2.2), (W, H), interpolation=cv2.INTER_LINEAR); return M, np.clip(Hq, 0, 1), yngst
# ---------------------------------------------------------------- et ægte kartouche: kunstneren og året i et rødt felt
@functools.lru_cache(64)
def kartouche(navn, aar, x=926, y=150, st=34):
    f = skia.Font(_l._tf('anton'), st); s = f'{navn}  {aar}'.upper(); b = int(f.measureText(s)) + 44; S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); c.translate(x + 62, y); c.rotate(90); c.drawRect(skia.Rect.MakeWH(b, 62), skia.Paint(AntiAlias=True, Color=0xFFFF0000)); c.drawRect(skia.Rect.MakeXYWH(5, 5, b - 10, 52), skia.Paint(AntiAlias=True, Color=0xFF00FF00, Style=skia.Paint.kStroke_Style, StrokeWidth=2.)); c.drawString(s, 22, 31 + st * .44, f, skia.Paint(AntiAlias=True, Color=0xFF00FF00)); q = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; r = stoej(W, H, 6, 31, 2); a = q[..., 3] * (1 - .30 * np.clip((r - .62) * 5, 0, 1)); return a, q[..., 1]
def stempel(L, a, hul, k=1., lysn=1.):
    """et rødt stempel oven på trykket: papiret skinner igennem bogstaverne"""
    if k <= 0: return L
    P, TR, N, G = washi(); y0 = np.flatnonzero(a.max(1) > 0); x0 = np.flatnonzero(a.max(0) > 0)
    if not len(y0): return L
    s = np.s_[y0[0]:y0[-1] + 1, x0[0]:x0[-1] + 1]; pa = P[s] * f32((.80, .84, .86)) * .62 * lysn; q = pa * ROED * 1.35 * (1 - .25 * G[s][..., None]); q = q * (1 - hul[s][..., None]) + pa * 1.25 * hul[s][..., None]; m = (a[s] * k)[..., None]; L[s] = L[s] * (1 - m) + q * m; return L

"""ÆGTE VEJSKILTE I ÆGTE LYS. Hver plade er flad tegning (bund) + løftede stykker (fig), men bliver lyst op som metal med refleksfolie: sol, himmel, forlygter, snavs, buler, kant og skygge.

    p = Plade('trekant', 860, 760, bundfn, figfn)          bundfn(c, t), figfn(c, t): skia, midten i (0, 0), 1 enhed = 1 px
    K = Kam(x, y, zoom, rot)                               kameraet (rystelsen ligger i film.py)
    L = tegn(L, p, t, lys, K, x, y, yaw, pitch, rul, s)    lægger pladen på billedet (lineært lys)
    Lys(himmel, sol, retning, styrke, lygte)               lygte = (x, y, radius, styrke, farve): forlygter, som refleksfolien kaster tilbage"""
import os, sys, math, functools, numpy as np, cv2, skia
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
from lys import *
from lys import _tf
import mand as mm
from mand import P, SORT
ROD = os.environ.get('LYS_ROD', os.getcwd())
GUL, ROED, HVID, BLAA = hx('#f7c60a'), hx('#c4141b'), hx('#f1f2ee'), hx('#0b4da2'); GROEN = hx('#00843d')
Q = 1.25; RAND = 150                      # texturens finhed, og plads uden om pladen til det, der stikker ud
F = 2600.                                 # brændvidden
# ------------------------------------------------------------ former
def runding(pkt, r):
    """polygon med runde hjørner"""
    s = skia.Path(); n = len(pkt); s.moveTo((pkt[-1][0] + pkt[0][0]) / 2, (pkt[-1][1] + pkt[0][1]) / 2)
    for i in range(n): s.arcTo(skia.Point(*pkt[i]), skia.Point((pkt[i][0] + pkt[(i + 1) % n][0]) / 2, (pkt[i][1] + pkt[(i + 1) % n][1]) / 2), r)
    s.close(); return s
def trekant(b=860, op=1, r=46, ind_=0):
    h = b * math.sqrt(3) / 2; k = 1 - ind_ / (h / 3); cy = h * (2 / 3) - h / 2                   # tyngdepunktet
    p = [(0, -h * 2 / 3), (b / 2, h / 3), (-b / 2, h / 3)]; return runding([(x * k, (y * k + cy) * op) for x, y in p], max(4, r * k))
def firkant(b, h, r=34): s = skia.Path(); s.addRoundRect(skia.Rect.MakeXYWH(-b / 2, -h / 2, b, h), r, r); return s
def rund(r): s = skia.Path(); s.addCircle(0, 0, r); return s
def ottekant(r, rr=14): return runding([(r * math.cos(math.radians(22.5 + 45 * i)), r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)], rr)
def rude(r, rr=40): return runding([(0, -r), (r, 0), (0, r), (-r, 0)], rr)
# ------------------------------------------------------------ skrift på skilte
def pil(c, x, y, st, v=1, f=SORT):
    """vejpilen: x = midten, y = grundlinjen, v = 1 til højre, -1 til venstre"""
    h = st * .36; b = st * .46; q = mm._sti((x + v * b, y - h), (x + v * b * .1, y - h - st * .30), (x + v * b * .1, y - h + st * .30)); q.close(); c.drawPath(q, P(f)); c.drawLine(x - v * b, y - h, x + v * b * .3, y - h, P(f, 1, st * .17, False))
def tekst(c, s, x, y, st, f=SORT, font='overpass-800', bmax=None, just='m', sp=0., a=1.):
    if s[0] in '←→' or s[-1] in '←→':
        v = s[0] in '←→'; o = s.strip('←→ '); ch = s[0] if v else s[-1]; q = skia.Font(_tf(font), st); b = q.measureText(o) + st * 1.25; k = min(1, (bmax or 1e9) / b); st *= k; b *= k; i = -1 if v else 1; tekst(c, o, x - i * st * .625, y, st, f, font, None, 'm', sp, a); pil(c, x + i * (b / 2 - st * .48), y, st, 1 if ch == '→' else -1, f); return b
    q = skia.Font(_tf(font), st); q.setSubpixel(True); b = sum(q.measureText(o) for o in s) + sp * st * (len(s) - 1)
    if bmax and b > bmax: return tekst(c, s, x, y, st * bmax / b, f, font, None, just, sp, a)
    X = x - (b / 2 if just == 'm' else b if just == 'h' else 0)
    for o in s: c.drawString(o, X, y, q, P(f, a)); X += q.measureText(o) + sp * st
    return b
# ------------------------------------------------------------ overfladen: det, der aldrig ændrer sig
def _img(n):
    a = cv2.imread(f'{HENT}/t/{n}.jpg', 0); return None if a is None else a.astype(f32) / 255
@functools.lru_cache(64)
def overflade(w, h, seed=1, snavs=.35):
    """folie i sekskanter, snavs i striber, ridser, svage buler. Alt i texturens px"""
    r = np.random.default_rng(seed); y, x = np.mgrid[0:h, 0:w].astype(f32); a = 13. * Q
    # RA3-folie: rækker af små ruder med lyse sømme
    u, v = x / a, y / (a * .866); d1 = np.abs((u % 1) - .5) * 2; d2 = np.abs(((u * .5 + v * .866) % 1) - .5) * 2; d3 = np.abs(((u * .5 - v * .866) % 1) - .5) * 2; hexa = np.clip((np.maximum(np.maximum(d1, d2), d3) - .86) / .14, 0, 1)
    striber = cv2.resize(cv2.GaussianBlur(r.random((14, w // 4)).astype(f32), (0, 0), 1.1), (w, h), interpolation=cv2.INTER_CUBIC); striber = np.clip((striber - .52) * 5, 0, 1) * np.clip(.25 + y / h, 0, 1)
    S = _img('SurfaceImperfections012_diff'); S = np.zeros((h, w), f32) if S is None else cv2.resize(S, (max(w, h),) * 2, interpolation=cv2.INTER_AREA)[:h, :w]; R = _img('Scratches004_diff'); R = np.zeros((h, w), f32) if R is None else cv2.resize(R, (max(w, h),) * 2, interpolation=cv2.INTER_AREA)[:h, :w]
    plet = np.clip((stoej(w, h, 9 * Q, seed + 3, 2) - .80) * 6, 0, 1) * np.clip((stoej(w, h, 130 * Q, seed + 4, 3) - .35) * 2, 0, 1) * np.clip((y / h - .25) * 1.6, 0, 1)
    snav = np.clip(.42 * striber + .55 * plet + .30 * stoej(w, h, 170 * Q, seed + 5, 4) * (.4 + .6 * y / h), 0, 1) * snavs * 2; b = bloed(stoej(w, h, 330 * Q, seed + 6, 2), 30); nx = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=5) * 6; ny = cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=5) * 6
    return dict(hexa=hexa.astype(f32), snavs=np.clip(snav, 0, .92).astype(f32), smud=(S - S.mean()).astype(f32), rids=np.clip(R - np.median(R), 0, 1).astype(f32), nx=nx.astype(f32), ny=ny.astype(f32))
def bule(w, h, x, y, r, k):
    """en bule udad: giver (nx, ny)"""
    Y, X = np.mgrid[0:h, 0:w].astype(f32); X, Y = (X - w / 2) / Q - x, (Y - h / 2) / Q - y; q = np.exp(-(X * X + Y * Y) / (2 * r * r)) * k / r; return -X * q * -1, -Y * q * -1
class Lys:
    def __init__(s, himmel=(.5, .56, .62), sol=(1.5, 1.3, 1.05), retning=(-.5, -.55, .67), lygte=None, blad=0., bund=(.10, .10, .09), glans=.05):
        s.himmel, s.sol, s.lygte, s.blad, s.bund, s.glans = f32(himmel), f32(sol), lygte, blad, f32(bund), glans; d = np.array(retning, float); s.d = d / np.linalg.norm(d)
    def med(s, **k): q = Lys.__new__(Lys); q.__dict__.update(s.__dict__); [setattr(q, a, f32(b) if a in ('himmel', 'sol', 'bund') else b) for a, b in k.items()]; return q
def lysmix(A, B, k):
    q = Lys(mix(A.himmel, B.himmel, k), mix(A.sol, B.sol, k), mix(A.d, B.d, k), A.lygte if k < .5 else B.lygte, mix(A.blad, B.blad, k), mix(A.bund, B.bund, k), mix(A.glans, B.glans, k)); return q
class Plade:
    def __init__(s, navn, b, h, form, bund, fig=None, seed=1, snavs=.35, bagside=True, tyk=9, folie=1., rand=RAND):
        s.navn, s.b, s.h, s.form, s.bund, s.fig, s.seed, s.snavs, s.tyk, s.folie, s.rand, s.bagside = navn, b, h, form, bund, fig, seed, snavs, tyk, folie, rand, bagside; s.w, s.H = int((b + 2 * rand) * Q) & ~1, int((h + 2 * rand) * Q) & ~1; s.bule = None; s.ekstra = None
        A = s._skia(lambda c: c.drawPath(form, P((1, 1, 1))))[..., 3]; s.a = A; d = cv2.distanceTransform((A > .5).astype(np.uint8), cv2.DIST_L2, 5) / Q; s.kant = d; s._bag = None
    def _skia(s, fn):
        S = skia.Surface(s.w, s.H); c = S.getCanvas(); c.clear(0); c.translate(s.w / 2, s.H / 2); c.scale(Q, Q); fn(c); return S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255
    def flad(s, t, **k):
        B = s._skia(lambda c: (c.save(), c.clipPath(s.form, True), s.bund(c, t, **k), c.restore())); G = s._skia(lambda c: s.fig(c, t, **k)) if s.fig else None; return B, G
    def lyst(s, t, ly, yaw=0., pitch=0., **k):
        """(farve i lineært lys, alfa) for forsiden"""
        B, G = s.flad(t, **k); al = np.maximum(B[..., 3:], 1e-3); C = np.power(np.clip(B[..., :3] / al, 0, 1), 2.2); O = overflade(s.w, s.H, s.seed, s.snavs); a = s.a; sn = O['snavs'] if s.ekstra is None else np.clip(O['snavs'] + s.ekstra(t), 0, .97)
        cy, sy, cp, sp = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), math.cos(math.radians(pitch)), math.sin(math.radians(pitch)); nx, ny = O['nx'] * .5, O['ny'] * .5
        if s.bule: 
            for (x, y, r, kk) in s.bule(t): q = bule(s.w, s.H, x, y, r, kk); nx = nx + q[0]; ny = ny + q[1]
        # normalen i verden: pladen er drejet yaw om lodret og pitch om vandret
        Nx = nx * cy + sy; Ny = ny + sp; Nz = (cy * cp - nx * sy); n = 1 / np.sqrt(Nx * Nx + Ny * Ny + Nz * Nz); Nx, Ny, Nz = Nx * n, Ny * n, Nz * n; d = ly.d; nl = np.clip(Nx * d[0] + Ny * d[1] + Nz * d[2], 0, 1); skyg = 1.
        if ly.blad > 0: skyg = 1 - ly.blad * _blade(s.w, s.H, t)
        fig = 0.
        if G is not None:
            ga = G[..., 3]; fig = ga; gc = np.power(np.clip(G[..., :3] / np.maximum(G[..., 3:], 1e-3), 0, 1), 2.2); sx, sy_ = -d[0] * 7 * Q, -d[1] * 7 * Q; M = f32([[1, 0, sx], [0, 1, sy_]]); sk = cv2.GaussianBlur(cv2.warpAffine(ga, M, (s.w, s.H)), (0, 0), 3.2 * Q); skyg = skyg * (1 - .62 * sk * (1 - ga)); em = ga - cv2.warpAffine(ga, f32([[1, 0, -d[0] * 2.2 * Q], [0, 1, -d[1] * 2.2 * Q]]), (s.w, s.H)); C = C * (1 - ga[..., None]) + gc * ga[..., None]
        op = np.clip(.5 - .5 * Ny, 0, 1)[..., None]; E = ly.himmel * (.45 + .75 * op) + ly.bund * (1 - op) + (nl * skyg)[..., None] * ly.sol; sh = (1 - .10 * O['hexa'] * s.folie * (1 - fig)) * (1 + .16 * O['smud']); I = C * E * sh[..., None]
        # refleksfolien sender forlygterne lige tilbage
        if ly.lygte:
            X, Y = _xy(s.w, s.H)
            for (lx, ly_, r, st, fv) in ([ly.lygte] if not isinstance(ly.lygte, list) else ly.lygte):
                if st <= 0: continue
                q = st * np.exp(-((X - lx) ** 2 + (Y - ly_) ** 2) / (2 * r * r)) * (.70 + .55 * (1 - O['hexa'])); I += C * f32(fv) * (q * (1 - fig * .85 * np.clip(1.25 - 1.6 * (C @ f32((.25, .65, .10))), 0, 1)))[..., None]          # sorte figurer er mat folie, hvide lyser op som resten
        sn_ = (sn * (1 - .4 * fig))[..., None]; I = I * (1 - sn_ * .80) + f32((.20, .165, .115)) * E * sn_ * .62
        # glansen: himlen spejlet i folien, og solen i kanten
        hx_, hy, hz = d[0], d[1], d[2] + 1; hn = 1 / math.sqrt(hx_ * hx_ + hy * hy + hz * hz); nh = np.clip((Nx * hx_ + Ny * hy + Nz * hz) * hn, 0, 1); I += ((nh ** 90) * .55 * skyg)[..., None] * ly.sol * (1 - sn_) + ly.glans * ly.himmel * (.6 + .8 * op) + (O['rids'] * .30)[..., None] * E * (1 - fig if np.isscalar(fig) else (1 - fig)[..., None])
        kl_ = np.clip(1 - s.kant / 5., 0, 1) * a; I = I * (1 - .35 * kl_[..., None]) + (kl_ * np.clip(.4 - Ny * 1.2, 0, 1) * .16)[..., None] * (E * .6)
        if G is not None: I = I + (np.clip(em, 0, 1) * .22)[..., None] * E - (np.clip(-em, 0, 1) * .30 * (1 - ga))[..., None] * I
        A = np.maximum(a, G[..., 3]) if G is not None else a; return I, A
    def bagfra(s, ly, yaw):
        """den grå bagside af aluminium med to beslag"""
        if s._bag is None:
            m = _img('Metal036_diff'); q = np.full((s.H, s.w), .5, f32) if m is None else cv2.resize(m, (max(s.w, s.H),) * 2)[:s.H, :s.w]; U = s._skia(lambda c: [c.drawRoundRect(skia.Rect.MakeXYWH(-s.b * .30, y - 17, s.b * .60, 34), 5, 5, P((.52, .53, .54))) or c.drawRoundRect(skia.Rect.MakeXYWH(-34, y - 30, 68, 60), 8, 8, P((.42, .43, .44))) or [c.drawCircle(x, y, 7, P((.75, .76, .77))) for x in (-24, 24)] for y in (-s.h * .18, s.h * .20)] and tekst(c, 'EN 12899-1   VD   KL. 3', s.b * .02, s.h * .03, 22, (.2, .2, .2))); g = (.40 + .22 * (q - q.mean()) / max(.02, q.std()) * .4)[..., None]; s._bag = (g * f32((1, 1.01, 1.03))) * (1 - U[..., 3:]) + U[..., :3]; s._bag = np.clip(s._bag, 0, 1) ** 1.7
        nl = max(0., -ly.d[2] * 0 + abs(math.sin(math.radians(yaw))) * .4 + .15); return s._bag * (ly.himmel * .8 + ly.sol * nl) , s.a
@functools.lru_cache(8)
def _xy(w, h): y, x = np.mgrid[0:h, 0:w].astype(f32); return (x - w / 2) / Q, (y - h / 2) / Q
@functools.lru_cache(4)
def _bladtex(): 
    r = np.random.default_rng(8); S = skia.Surface(1400, 1400); c = S.getCanvas(); c.clear(0)
    for _ in range(620):
        x, y = r.random(2) * 1400; a = r.random() * 360; l = r.uniform(26, 62); c.save(); c.translate(x, y); c.rotate(a); c.drawOval(skia.Rect.MakeXYWH(-l / 2, -l * .26, l, l * .52), P((1, 1, 1), .9)); c.restore()
    a = S.toarray()[..., 3].astype(f32) / 255; g = stoej(1400, 1400, 420, 12, 2); return a * np.clip((g - .38) * 4, 0, 1)
def _blade(w, h, t):
    """bladskygger, der rører sig i vinden"""
    T = _bladtex(); o = np.zeros((h // 4, w // 4), f32)
    for i, (z, s_) in enumerate(((1.5, 2.2), (2.1, 4.))):
        dx, dy = 26 * math.sin(t * 1.1 + i * 2) + 90 * i, 14 * math.sin(t * 1.7 + i); o = np.maximum(o, cv2.GaussianBlur(cv2.warpAffine(T, f32([[z / 4 * 1.2, .06 * math.sin(t * .9 + i), dx / 4 - 40], [0, z / 4 * 1.2, dy / 4 - 60]]), (w // 4, h // 4), borderMode=cv2.BORDER_WRAP), (0, 0), s_))
    return cv2.resize(np.clip(o, 0, 1), (w, h), interpolation=cv2.INTER_LINEAR)
# ------------------------------------------------------------ kameraet
PV = 1390.                                # zoomets fodpunkt: skiltets underkant, så skiltet vokser opad og vandmærket står frit
class Kam:
    def __init__(s, x=0., y=0., z=1., rot=0.): s.x, s.y, s.z, s.rot = x, y, z, rot
    def m(s):
        a = math.radians(s.rot); c, q = math.cos(a) * s.z, math.sin(a) * s.z; return np.array([[c, -q, 540 - c * (540 + s.x) + q * (PV + s.y)], [q, c, PV - q * (540 + s.x) - c * (PV + s.y)], [0, 0, 1.]])
def _hom(p, x, y, yaw, pitch, rul, s, dz, K, akse=0.):
    """fra texturens px til skærmen. akse = hvor langt pladens omdrejning ligger fra midten"""
    ya, pi, ru = map(math.radians, (yaw, pitch, rul)); cy, sy, cp, sp, cr, sr = math.cos(ya), math.sin(ya), math.cos(pi), math.sin(pi), math.cos(ru), math.sin(ru); q = s / Q; w, h = p.w / 2, p.H / 2
    # R = Ry * Rx * Rz ; kun kolonnerne for x, y (z = dz konstant)
    R = np.array([[cy * cr + sy * sp * sr, -cy * sr + sy * sp * cr, sy * cp], [cp * sr, cp * cr, -sp], [-sy * cr + cy * sp * sr, sy * sr + cy * sp * cr, cy * cp]]); o = R @ np.array([-akse, 0, 0]) * s + np.array([akse * s, 0, 0]) + R[:, 2] * dz * s; A = np.array([[R[0, 0] * q, R[0, 1] * q, o[0]], [R[1, 0] * q, R[1, 1] * q, o[1]], [R[2, 0] * q, R[2, 1] * q, o[2]]]) @ np.array([[1, 0, -w], [0, 1, -h], [0, 0, 1.]])
    C = np.array([[F, 0, 0], [0, F, 0], [0, 0, 1.]]) @ (A + np.array([[0, 0, 0], [0, 0, 0], [0, 0, F]])); T = np.array([[1, 0, x], [0, 1, y], [0, 0, 1.]]); return K.m() @ T @ C
def _ram(L, I, A, M):
    """læg (I, A) på L gennem homografien M, kun i det felt, der bliver ramt"""
    h, w = A.shape; q = M @ np.array([[0, w, w, 0], [0, 0, h, h], [1, 1, 1, 1.]]); 
    if (q[2] <= 1e-6).any(): return
    q = q[:2] / q[2]; x0, y0 = max(0, int(q[0].min()) - 1), max(0, int(q[1].min()) - 1); x1, y1 = min(L.shape[1], int(q[0].max()) + 2), min(L.shape[0], int(q[1].max()) + 2)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    T = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1.]]) @ M; a = cv2.warpPerspective(A, T, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
    if isinstance(I, np.ndarray) and I.ndim == 3: J = cv2.warpPerspective(I * A[..., None], T, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); L[y0:y1, x0:x1] = L[y0:y1, x0:x1] * (1 - a[..., None]) + J
    else: L[y0:y1, x0:x1] = L[y0:y1, x0:x1] * (1 - a[..., None]) + f32(I) * a[..., None]
def tegn(L, p, t, ly, K, x=540, y=1045, yaw=0., pitch=0., rul=0., s=1., akse=0., slor=None, a=1., **k):
    """hele pladen: kant, bagside eller forside. Mere end 90 grader yaw = man ser bagsiden"""
    ya = (yaw + 180) % 360 - 180; foran = abs(ya) < 90; n = 4; d = p.tyk
    for i in range(n):          # kanten: pladen er 9 mm tyk
        z = (d * (1 - i / n)) if foran else (d * i / n); q = .10 + .20 * abs(math.sin(math.radians(ya))) + .10 * i / n; _ram(L, (ly.himmel * .9 + ly.sol * .35) * q, p.a * a, _hom(p, x, y, yaw, pitch, rul, s, z, K, akse))
    if foran: I, A = p.lyst(t, ly, ya, pitch, **k); M = _hom(p, x, y, yaw, pitch, rul, s, 0, K, akse)
    elif not p.bagside: I, A = p.lyst(t, ly, ya - 180, pitch, **k); M = _hom(p, x, y, yaw, pitch, rul, s, d, K, akse)          # ens på begge sider, fx en mønt
    else: I, A = p.bagfra(ly, ya); M = _hom(p, x, y, yaw, pitch, rul, s, d, K, akse)
    _ram(L, np.maximum(I, 0), A * a, M); return L
@functools.lru_cache(2)
def _roer(w=60, h=2400):
    x = (np.arange(w) + .5) / w * 2 - 1; r = np.random.default_rng(3); sp = np.repeat(np.repeat(r.random((h // 12, w // 6)).astype(f32), 12, 0), 6, 1); sp = cv2.resize(cv2.GaussianBlur(sp, (0, 0), 2.2), (w, h)); return x.astype(f32), (.78 + .44 * (sp - .5) * 1.6).astype(f32)
def stolpe(L, ly, K, x=540, y0=600, y1=2300, r=21):
    """galvaniseret rør med zink-mønster"""
    X, sp = _roer(); w, h = len(X), sp.shape[0]; nz = np.sqrt(np.clip(1 - X * X, 0, 1)); nl = np.clip(X * ly.d[0] + nz * ly.d[2], 0, 1) + .06; I = (sp * .42)[..., None] * (ly.himmel * (.35 + .65 * nz[None, :, None]) + nl[None, :, None] * ly.sol) + (np.exp(-((X - ly.d[0] * .55) / .16) ** 2) * .16)[None, :, None] * (ly.sol + ly.himmel * .5)
    if ly.lygte: st = max((q[3] for q in (ly.lygte if isinstance(ly.lygte, list) else [ly.lygte]))); I = I + (sp * .10 * st * nz[None])[..., None] * f32((1, .95, .85))
    M = K.m() @ np.array([[2 * r / w, 0, x - r], [0, (y1 - y0) / h, y0], [0, 0, 1.]]); _ram(L, I.astype(f32), np.ones((h, w), f32), M); return L

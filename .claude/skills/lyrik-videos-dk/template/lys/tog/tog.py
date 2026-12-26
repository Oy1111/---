"""NATTOGET: en togside af rigtigt malet stål, messing og glas, set fra siden, mens den kører. Hvert vindue er et filmklip med dybde bag ruden.
Enheder: 1 = 1 px, når kameraet står i afstanden F. x = hen ad toget, y = nedad (0 = tagkant), z = ind i billedet (0 = togets side)."""
import os, sys, math, functools, numpy as np, cv2, skia, numba as nb
ROD = os.environ['ROD']; SKILL = os.environ.get('SKILL') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))
os.environ.setdefault('LYS_HENT', f'{ROD}/hent')
sys.path[:0] = [f'{SKILL}/template/lys', f'{SKILL}/template/ting']
from lys import *
S = 1.5; Y0 = -130; YB = 1250; HP = int((YB - Y0) * S); F = 1500.
MESSING = (.86, .58, .22); STAAL = (.55, .57, .60)
_LUT = np.power(np.arange(256, dtype=f32) / 255, 2.2)
u8 = lambda a: np.clip(a * 255 + .5, 0, 255).astype(np.uint8)
RK = skia.Rect.MakeXYWH
def pn(a=1., st=None, w=0): p = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(a * 255))); (p.setStyle(skia.Paint.kStroke_Style), p.setStrokeWidth(w)) if w else None; return p
# ------------------------------------------------------------ pladerne: farve, buler, blankhed, metal, huller
class Byg:
    def __init__(s, L):
        s.L = L; s.w = int(L * S); s.h = HP; z = (s.h, s.w); s.alb = np.zeros(z + (3,), f32); s.hg = np.zeros(z, f32); s.gl = np.full(z, .4, f32); s.me = np.zeros(z, f32); s.ao = np.ones(z, f32); s.al = np.zeros(z, f32); s.nx = np.zeros(z, f32); s.ny = np.zeros(z, f32); s.rd = []
    def m(s, fn, sl=0.):
        """maske 0-1. fn tegner hvidt i verdens enheder"""
        U = skia.Surface(s.w, s.h); c = U.getCanvas(); c.clear(0); c.scale(S, S); c.translate(0, -Y0); fn(c); a = U.toarray()[..., 3].astype(f32) / 255; return cv2.GaussianBlur(a, (0, 0), sl * S) if sl else a
    def mal(s, a, farve=None, gl=None, me=None, dh=0., al=None):
        k = a[..., None]
        if farve is not None: s.alb += (np.asarray(farve, f32) - s.alb) * k
        if gl is not None: s.gl += (gl - s.gl) * a
        if me is not None: s.me += (me - s.me) * a
        if dh: s.hg += dh * a
        if al is not None: s.al += (al - s.al) * a
    def mat(s, a, navn, bred, farve=None, buk=1., dx=0., dy=0., lys=1., gl=None, me=0., al=1.):
        """ægte materiale i masken. bred = hvor mange enheder ét felt af fotoet fylder"""
        M = Mat(navn, s.L / bred, s.w, s.h, dx, dy, buk=buk); f = M.farve
        if farve is not None: g = (f @ f32((.3, .59, .11)))[..., None]; f = g / max(1e-3, float(g.mean())) * f32(farve)
        k = a[..., None]; s.alb += (f * lys - s.alb) * k; s.nx += (M.n[..., 0] - s.nx) * a; s.ny += (M.n[..., 1] - s.ny) * a; s.gl += ((1 - M.ru if gl is None else gl) - s.gl) * a; s.me += (me - s.me) * a; s.al += (al - s.al) * a; s.ao *= 1 - a * (1 - M.ao); return M
    def faerdig(s, styrke=.9):
        q = s.hg; gx = cv2.Sobel(q, cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(q, cv2.CV_32F, 0, 1, ksize=3) / 8; nx = s.nx - gx * styrke; ny = s.ny - gy * styrke; hul = np.clip((bloed(q, 14) - q) * .10, 0, .6); s.alb *= (s.ao * (1 - hul))[..., None]
        n = np.sqrt(nx * nx + ny * ny + 1); A = np.dstack([u8(np.power(np.clip(s.alb, 0, 1), 1 / 2.2)), u8(s.al)]); B = np.dstack([u8(nx / n * .5 + .5), u8(ny / n * .5 + .5), u8(s.gl), u8(s.me)]); return dict(L=s.L, A=A, B=B, rd=s.rd)
def runds(x, y, w, h, r): return lambda c: c.drawRoundRect(RK(x, y, w, h), r, r, pn())
_f = lambda n, st: skia.Font(_tf_(n), st)
@functools.lru_cache(None)
def _tf_(n): return skia.Typeface.MakeFromFile(f'{SKILL}/template/ting/ttf/{n}.ttf')
def skriv(c, s, x, y, st, n='playfair-italic', sp=0., midt=True):
    f = _f(n, st); b = sum(f.measureText(q) for q in s) + sp * (len(s) - 1); x = x - b / 2 if midt else x
    for q in s: c.drawString(q, x, y, f, pn()); x += f.measureText(q) + sp
    return b
def krop(B, top=60, bund=960, farve=(.012, .028, .062), lys=1., tag=True, navn='blue_metal_plate', bred=1500., dx=0., trim=(150, 838), nit=(118, 930), r=34):
    """vognens side: malet stål med nitter, messinglister, tag og understel"""
    L = B.L; r0 = np.random.default_rng(int(L) + int(dx * 97)); understel(B, r0)
    if tag:
        a = B.m(lambda c: c.drawRoundRect(RK(52, 0, L - 104, 130), 46, 46, pn())); y = (np.arange(B.h) / S + Y0)[:, None]; B.mat(a, 'Metal009', 900, (.05, .055, .065), gl=.45, dy=.3); k = np.clip(1 - y / 95, 0, 1); B.ny += (-2.2 * k ** 1.4) * a
        for x in np.arange(140, L - 100, 350): B.mal(B.m(lambda c: c.drawRect(RK(x, 0, 12, 100), pn()), 1), dh=5)
        for x in r0.uniform(220, L - 500, max(1, int(L / 900))): B.mal(B.m(runds(x, -46, 250, 60, 14)), (.03, .033, .04), .35, .4, 6, 1)
    a = B.m(runds(46, top, L - 92, bund - top, r)); B.mat(a, navn, bred, farve, buk=1.25, dx=dx, gl=.58, lys=lys)
    y = (np.arange(B.h) / S + Y0)[:, None]; snavs = np.clip((y - (bund - 260)) / 260, 0, 1) ** 1.6 * (.35 + .65 * stoej(B.w, B.h, 160, int(L) % 97, 4)) * a; B.alb *= (1 - .55 * snavs)[..., None]; B.alb += (snavs * .012)[..., None] * f32((1, .85, .65)); B.gl *= 1 - .6 * snavs
    B.mal(B.m(lambda c: [c.drawCircle(x, yy, 4.2, pn()) for yy in nit for x in np.arange(80, L - 70, 38)], .7), dh=4)
    for yy in trim: B.mal(B.m(lambda c: c.drawRect(RK(50, yy, L - 100, 9), pn()), .5), MESSING, .82, 1., 5)
    k = B.m(lambda c: [c.drawRect(RK(x, top, 60, bund - top), pn()) for x in (30, L - 90)], 12); B.alb *= (1 - .5 * k)[..., None]
    for x in (100, L - 112): B.mal(B.m(runds(x, 420, 12, 400, 6), .6), MESSING, .9, 1., 10)
def understel(B, r0, hjul=True):
    L = B.L; m = (.040, .042, .048)
    b = B.m(lambda c: c.drawRect(RK(0, 170, L, 760), pn())); st = B.m(lambda c: [c.drawRect(RK(x, 150, 7, 800), pn()) for q in (0, L - 58) for x in np.arange(q, q + 58, 13)], .8); B.mal(b, (.010, .011, .013), .25, 0, 0, 1); B.mal(st, (.035, .037, .042), .3, 0, 8, 1)      # harmonikaen mellem vognene
    B.mal(B.m(lambda c: c.drawRect(RK(20, 950, L - 40, 46), pn())), (.05, .054, .06), .5, .4, 5, 1); x = 520.
    while x < L - 640:
        w = float(r0.uniform(150, 380)); h = float(r0.uniform(70, 150)); q = min(w, L - 620 - x); B.mal(B.m(runds(x, 990, q, h, 8)), f32(m) * r0.uniform(.8, 2.2), .35, .3, 7, 1); B.mal(B.m(lambda c: [c.drawRect(RK(x + 14 + i * 22, 1004, 10, h - 28), pn()) for i in range(int((q - 30) / 22))] if r0.random() < .5 else c.drawRect(RK(x + 12, 1004, q - 24, 5), pn()), .5), dh=-4); x += w + float(r0.uniform(14, 80))
    if hjul:
        for x0 in (90, L - 530):
            B.mal(B.m(lambda c: (c.drawRoundRect(RK(x0, 1040, 440, 46), 18, 18, pn()), c.drawRect(RK(x0 + 150, 1000, 140, 70), pn()))), (.07, .072, .08), .5, .5, 9, 1)
            for x in (x0 + 95, x0 + 345):
                for r, f, g, me, d in ((112, (.16, .165, .17), .75, 1, 3), (98, (.05, .052, .056), .4, .5, -5), (62, (.10, .105, .11), .5, .6, 5), (30, (.10, .10, .11), .6, .8, 6)): B.mal(B.m(lambda c: c.drawCircle(x, 1120, r, pn()), .4), f, g, me, d, 1)
            B.mal(B.m(lambda c: [c.drawRect(RK(x0 + 196, 1008 + i * 11, 48, 6), pn()) for i in range(6)], .5), (.08, .08, .085), .5, .6, 6, 1)
def rude(B, x, y, w, h, r=46, ramme='messing', d=190., slags=None, **kw):
    """hul til et vindue med ramme. d = hvor langt inde bag ruden filmen ligger"""
    if ramme:
        f = MESSING if ramme == 'messing' else (.42, .44, .47) if ramme == 'staal' else (.02, .021, .024); me = 0 if ramme == 'gummi' else 1.; b = 24 if ramme != 'gummi' else 14
        B.mal(B.m(runds(x - b - 6, y - b - 6, w + 2 * b + 12, h + 2 * b + 12, r + b), 4), None, dh=-3); B.mal(B.m(runds(x - b, y - b, w + 2 * b, h + 2 * b, r + b), .5), f, .80, me, 9)
        if ramme != 'gummi':
            n = int((w + 2 * b) / 86); B.mal(B.m(lambda c: [c.drawCircle(x + (i + .5) * w / n, yy, 4.6, pn()) for i in range(n) for yy in (y - b / 2, y + h + b / 2)], .5), dh=-3)
    B.mal(B.m(runds(x - 9, y - 9, w + 18, h + 18, r + 9), .5), (.008, .008, .009), .3, 0, -7); B.mal(B.m(runds(x, y, w, h, r), .35), (0, 0, 0), al=0); q = dict(x=x, y=y, w=w, h=h, r=r, d=d, slags=slags, **kw); B.rd.append(q); return q
def mip(P):
    """tre størrelser, så toget også er skarpt på afstand"""
    P['mip'] = [(1., P['A'], P['B'])]
    for k in (2, 4): A, B = P['mip'][-1][1:]; P['mip'].append((1. / k, cv2.resize(A, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(B, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)))
    return P
# ------------------------------------------------------------ kameraet
class Kam:
    def __init__(s, x, y, z, yaw=0., pitch=0., roll=0., f=F, my=960.):
        a, b, c = yaw, pitch, roll; Ry = np.float64([[math.cos(a), 0, -math.sin(a)], [0, 1, 0], [math.sin(a), 0, math.cos(a)]]); Rx = np.float64([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]]); Rz = np.float64([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
        s.R = Rz @ Rx @ Ry; s.C = np.float64([x, y, -z]); s.K = np.float64([[f, 0, W / 2], [0, f, my], [0, 0, 1]]); s.KR = s.K @ s.R; s.yaw, s.pitch, s.f, s.my = yaw, pitch, f, my
    def lod(s, z=0.): return s.KR @ np.column_stack([(1, 0, 0), (0, 1, 0), np.float64([0, 0, z]) - s.C])                  # lodret plan: (x, y, 1) -> skærm
    def jord(s, y=YB): return s.KR @ np.column_stack([(1, 0, 0), (0, 0, 1), np.float64([0, y, 0]) - s.C])                     # vandret plan: (x, z, 1) -> skærm
    def p(s, x, y, z=0.): q = s.KR @ (np.float64([x, y, z]) - s.C); return (q[0] / q[2], q[1] / q[2], s.f / q[2]) if q[2] > 20 else (-9e4, -9e4, 0.)
def paa(H, x, y): q = H @ np.float64([x, y, 1]); return q[:2] / q[2]
# ------------------------------------------------------------ lyset på toget
@nb.njit(fastmath=True, cache=True)
def _belys(O, A, B, G, Hi, L, amb, himmel, oje, lut, jo):
    """O += toget oven på O. A = farve+huller, B = normaler, blankhed, metal. G = lyset fra ruderne (sløret). L = lamper (x, y, z, r, g, b, fald)"""
    h, w = A.shape[:2]
    for i in range(h):
        for j in range(w):
            a = A[i, j, 3] * (1 / 255.)
            if a < .004: continue
            u = Hi[0, 0] * j + Hi[0, 1] * i + Hi[0, 2]; v = Hi[1, 0] * j + Hi[1, 1] * i + Hi[1, 2]; q = Hi[2, 0] * j + Hi[2, 1] * i + Hi[2, 2]; X = u / q; Y = v / q
            nx = B[i, j, 0] * (2 / 255.) - 1; ny = B[i, j, 1] * (2 / 255.) - 1; nz = math.sqrt(max(.02, 1 - nx * nx - ny * ny)); gl = B[i, j, 2] * (1 / 255.); me = B[i, j, 3] * (1 / 255.)
            r = lut[A[i, j, 0]]; g = lut[A[i, j, 1]]; b = lut[A[i, j, 2]]; e = 6 + 240 * gl * gl * gl; nm = (e + 8) * .04 * gl
            vx = oje[0] - X; vy = oje[1] - Y; vz = -oje[2]; iv = 1 / math.sqrt(vx * vx + vy * vy + vz * vz); vx *= iv; vy *= iv; vz *= iv
            up = max(0., -ny); k = .30 + .70 * up; d0 = amb[0] + himmel[0] * k; d1 = amb[1] + himmel[1] * k; d2 = amb[2] + himmel[2] * k; ned = max(0., (Y - 780) / 420) * (.45 + .55 * max(0., ny) * 2); d0 += jo[0] * ned; d1 += jo[1] * ned; d2 += jo[2] * ned; ry = 2 * (nx * vx + ny * vy + nz * vz) * ny - vy; fr = (1 - max(0., nx * vx + ny * vy + nz * vz)) ** 4; se = max(0., -ry + .05); s0 = himmel[0] * se * (.6 + fr); s1 = himmel[1] * se * (.6 + fr); s2 = himmel[2] * se * (.6 + fr)
            for m in range(L.shape[0]):
                dx = L[m, 0] - X; dy = L[m, 1] - Y; dz = L[m, 2]; r2 = dx * dx + dy * dy + dz * dz; il = 1 / math.sqrt(r2); dx *= il; dy *= il; dz *= il; nl = nx * dx + ny * dy + nz * dz
                if nl <= 0: continue
                at = L[m, 6] * L[m, 6] / (L[m, 6] * L[m, 6] + r2); at = at * at * 4; hx = dx + vx; hy = dy + vy; hz = dz + vz; ih = 1 / math.sqrt(hx * hx + hy * hy + hz * hz); nh = max(0., (nx * hx + ny * hy + nz * hz) * ih); sp = nm * math.exp(e * (nh - 1)) * nl * at; di = nl * at
                d0 += L[m, 3] * di; d1 += L[m, 4] * di; d2 += L[m, 5] * di; s0 += L[m, 3] * sp; s1 += L[m, 4] * sp; s2 += L[m, 5] * sp
            g0 = G[i, j, 0]; g1 = G[i, j, 1]; g2 = G[i, j, 2]; kd = 1 - .85 * me; f0 = .045 * (1 - me) + r * me; f1 = .045 * (1 - me) + g * me; f2 = .045 * (1 - me) + b * me; z = .9 * gl * me + .05
            c0 = r * kd * (d0 + g0 * 1.1) + f0 * (s0 + g0 * z * 2.2); c1 = g * kd * (d1 + g1 * 1.1) + f1 * (s1 + g1 * z * 2.2); c2 = b * kd * (d2 + g2 * 1.1) + f2 * (s2 + g2 * z * 2.2)
            O[i, j, 0] = O[i, j, 0] * (1 - a) + c0 * a; O[i, j, 1] = O[i, j, 1] * (1 - a) + c1 * a; O[i, j, 2] = O[i, j, 2] * (1 - a) + c2 * a
def togside(O, P, x0, kam, G, lamper, amb=(.05, .06, .08), himmel=(.10, .15, .24), jordlys=(.62, .44, .28)):
    """lægger én vogn på billedet. x0 = hvor vognen begynder"""
    H = kam.lod(); x = [paa(H, x0 + a, b) for a in (0, P['L']) for b in (Y0, YB)]; ys = [q[1] for q in x]; q2 = [(H @ np.float64([x0 + a, 500, 1]))[2] for a in (0, P['L'])]
    if min(q2) < 60: xa, xb = 0, W                                     # noget af vognen er bag kameraet: tag det hele med
    else: xa, xb = max(0, int(min(q[0] for q in x)) - 2), min(W, int(max(q[0] for q in x)) + 3)
    ya, yb = (max(0, int(min(ys)) - 2), min(H_, int(max(ys)) + 3)) if min(q2) >= 60 else (0, H_)
    if xb <= xa or yb <= ya: return
    s = kam.f / abs(kam.C[2]) / S; n = 0 if s > .62 else 1 if s > .31 else 2; k, A, B = P['mip'][n]; q = S * k; T = np.float64([[1 / q, 0, x0], [0, 1 / q, Y0], [0, 0, 1]]); Hp = np.float64([[1, 0, -xa], [0, 1, -ya], [0, 0, 1]]) @ H @ T; z = (xb - xa, yb - ya)
    a = cv2.warpPerspective(A, Hp, z, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); b = cv2.warpPerspective(B, Hp, z, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); Hi = np.linalg.inv(np.float64([[1, 0, -xa], [0, 1, -ya], [0, 0, 1]]) @ H)
    if min(q2) < 60: v = Hi[2, 0] * np.arange(z[0])[None] + Hi[2, 1] * np.arange(z[1])[:, None] + Hi[2, 2]; a[v * np.sign(np.linalg.det(H)) <= 0] = 0
    L_ = np.float64([(l[0], l[1], l[2], *l[3], l[4]) for l in lamper]) if lamper else np.zeros((0, 7)); _belys(O[ya:yb, xa:xb], a, b, G[ya:yb, xa:xb], Hi, L_, f32(amb), f32(himmel), kam.C, _LUT, f32(jordlys))
H_ = H
# ------------------------------------------------------------ filmklippene
@functools.lru_cache(96)
def _billede(navn, i): I = cv2.imread(f'{ROD}/fr/{navn}/{i:04d}.jpg'); return I
@functools.lru_cache(None)
def _antal(navn): return len(os.listdir(f'{ROD}/fr/{navn}'))
def klip(navn, t, fps=30):
    """billedet t sekunder inde i klippet. Er klippet slut, kører det baglæns tilbage"""
    n = _antal(navn); i = int(max(0, t) * fps); i = i % (2 * n - 2) if n > 1 else 0; i = i if i < n else 2 * n - 2 - i; return _billede(navn, i)
GRAD = dict(kold=(.55, (.72, .90, 1.18), 1.), varm=(.30, (1.20, .94, .66), 1.), ren=(.18, (1, 1, 1), 1.), graa=(1., (.80, .92, 1.10), .8), moerk=(.6, (.7, .9, 1.2), .35))
def farvet(I, g):
    de, to, st = GRAD[g] if isinstance(g, str) else g; L = _LUT[I[..., ::-1]]; q = (L @ f32((.30, .59, .11)))[..., None]; return (L + (q - L) * de) * (f32(to) * st)
def film_i(O, kam, x, y, w, h, I, d=190., luft=1.20, spejl=False, fokus=(.5, .5), kant=5, zoom=1.):
    """filmbilledet I (lineært) på et plan d bag ruden (x, y, w, h). Fylder altid hele ruden"""
    H = kam.lod(0.); c = np.float32([paa(H, x + a * w + e * (2 * a - 1), y + b * h + e * (2 * b - 1)) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)) for e in (kant,)]); q = [(H @ np.float64([x + a, y, 1]))[2] for a in (0, w)]
    if min(q) < 60: return None
    xa, ya = np.floor(c.min(0)).astype(int) - 1; xb, yb = np.ceil(c.max(0)).astype(int) + 2; xa, ya, xb, yb = max(0, xa), max(0, ya), min(W, xb), min(H_, yb)
    if xb <= xa or yb <= ya: return None
    z = 1 + d / abs(kam.C[2]); b, e = w * luft * z, h * luft * z; ih, iw = I.shape[:2]; k = max(b / iw, e / ih) * zoom; X, Y = x + w / 2, y + h / 2
    T = np.float64([[(-k if spejl else k), 0, X - (-1 if spejl else 1) * k * iw * fokus[0]], [0, k, Y - k * ih * fokus[1]], [0, 0, 1]]); Hp = np.float64([[1, 0, -xa], [0, 1, -ya], [0, 0, 1]]) @ kam.lod(d) @ T
    m = np.zeros((yb - ya, xb - xa), np.uint8); cv2.fillConvexPoly(m, np.round((c - (xa, ya)) * 8).astype(np.int32), 255, cv2.LINE_AA, 3); D = cv2.warpPerspective(I, Hp, (xb - xa, yb - ya), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); v = (m.astype(f32) / 255)[..., None]; U = O[ya:yb, xa:xb]; U += (D - U) * v; return (xa, ya, xb, yb, m)
def plan(O, kam, x, y, b, R, z=0., a=1., lysende=False):
    """en tegning (forudganget rgba, lineær) med midten i (x, y) og bredden b på planet z"""
    h, w = R.shape[:2]; k = b / w; H = kam.lod(z); T = np.float64([[k, 0, x - b / 2], [0, k, y - k * h / 2], [0, 0, 1]]); return _laeg(O, H @ T, R, a, lysende)
def _laeg(O, M, R, a=1., lysende=False):
    h, w = R.shape[:2]; q = [M @ np.float64([u, v, 1]) for u, v in ((0, 0), (w, 0), (w, h), (0, h))]
    if min(k[2] for k in q) <= 1e-3 or a <= 0: return
    c = np.float32([k[:2] / k[2] for k in q]); xa, ya = np.floor(c.min(0)).astype(int) - 1; xb, yb = np.ceil(c.max(0)).astype(int) + 2; xa, ya, xb, yb = max(0, xa), max(0, ya), min(W, xb), min(H_, yb)
    if xb <= xa or yb <= ya: return
    s = abs(c[1][0] - c[0][0]) / w
    if s < .55: k = max(.12, s * 1.3); R = cv2.resize(R, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); M = M @ np.diag([w / R.shape[1], h / R.shape[0], 1.])
    D = cv2.warpPerspective(R, np.float64([[1, 0, -xa], [0, 1, -ya], [0, 0, 1]]) @ M, (xb - xa, yb - ya), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) * a; U = O[ya:yb, xa:xb]
    if not lysende: U *= 1 - D[..., 3:]
    U += D[..., :3]
def tegn(w, h, fn, k=1.5):
    """skia-tegning -> forudganget rgba i lineært lys"""
    U = skia.Surface(int(w * k), int(h * k)); c = U.getCanvas(); c.clear(0); c.scale(k, k); fn(c); a = U.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; al = a[..., 3:]; return np.dstack([np.power(np.clip(a[..., :3] / np.maximum(al, 1e-3), 0, 1), 2.2) * al, al]).astype(f32)

"""Vi varme: det, alle scener deler. Tider er i filmens tid (sangens tid minus S0)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
from ild import *
from lys import _tf, _rgba
from ild import _n
import json
S0 = 16.54; N = 1628; TOTAL = N / FPS; SLAG = 2.087 / 4; EN = .564           # EN = første "et"
SLAGENE = [EN + SLAG * i for i in range(-2, 106)]; ETTERE = [EN + SLAG * 4 * i for i in range(0, 27)]
UD = os.path.dirname(os.path.abspath(__file__)); KILDE = os.environ.get('VV_KILDE', os.path.join(os.environ.get('LYS_ROD', os.getcwd()), 'kilde'))          # cover.jpg (720 px) og ne_110m_land.geojson
OR = (1., .56, .17)          # den ene accentfarve: glød
hop = lambda t, k=1., fald=7.: k * slag(t, SLAGENE, fald)
def mk(t, *p):
    """nøgletal med bløde overgange: (tid, værdi), ..."""
    if t <= p[0][0]: return p[0][1]
    for (a, x), (b, y) in zip(p, p[1:]):
        if t < b: return x + (y - x) * blod((t - a) / (b - a))
    return p[-1][1]
def fjed(t, t0, l=.35, over=1.9):
    """0 -> 1 med et lille overskud, når noget popper frem"""
    k = kl((t - t0) / l)
    if k <= 0: return 0.
    q = k - 1; return 1 + (over + 1) * q ** 3 + over * q * q
# ---------------------------------------------------------------- figurerne: han har blåt hoved og coverets guldbriller, hun har rødt hoved og øreringe
@functools.lru_cache(64)
def _pynt(b, slags):
    b = float(b); R = 4; w = int(b * 2.6); S = skia.Surface(w * R // 2, w * R // 2); c = S.getCanvas(); c.clear(0); c.scale(R / 2, R / 2); c.translate(w / 2, w / 2)
    guld = lambda tyk: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=tyk, StrokeCap=skia.Paint.kRound_Cap, Shader=skia.GradientShader.MakeLinear([skia.Point(0, -b * .3), skia.Point(0, b * .3)], [0xFFFFE9B0, 0xFFC68A35, 0xFFF6D58A], [0, .55, 1]))
    if slags == 'briller':
        for sx in (-1, 1):
            r = skia.Rect.MakeXYWH(sx * b * .36 - b * .30, -b * .19, b * .60, b * .42); c.drawRoundRect(r, b * .2, b * .2, skia.Paint(AntiAlias=True, Color=0x40D8E8F0)); c.drawRoundRect(r, b * .2, b * .2, guld(max(1.3, b * .038)))
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, b * .2, b * .2), True); c.drawLine(sx * b * .36 - b * .16, b * .22, sx * b * .36 + b * .02, -b * .2, skia.Paint(AntiAlias=True, Color=0x66FFF4DC, StrokeWidth=b * .07)); c.restore(); c.drawLine(sx * b * .66, -b * .04, sx * b * .80, -b * .10, guld(max(1.3, b * .045)))
        P = skia.Path(); P.moveTo(-b * .07, -b * .02); P.quadTo(0, -b * .12, b * .07, -b * .02); c.drawPath(P, guld(max(1.3, b * .045)))
    else:
        for sx in (-1, 1): c.drawCircle(sx * b * .66, b * .42, b * .15, guld(max(1.3, b * .05)))
    q = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; q = cv2.resize(q, (w, w), interpolation=cv2.INTER_AREA); a = q[..., 3]; q[..., :3] = lin((q[..., :3] / np.maximum(a, 1e-3)[..., None] * 255)) * a[..., None]; return q
def _lys_i(lys, x, y):
    v = F((.03, .04, .05))
    for l in lys: d2 = (l[0] - x) ** 2 + (l[1] - y) ** 2 + 60 ** 2; v = v + F(l[3:6]) * min(3.2, .75 * l[6] ** 2 / d2)
    return v
def pynt(L, pkt, b, lys, slags, slor=0., al=1., dreh=0.):
    p, q = np.array(pkt[-1]), np.array(pkt[-2]); a = math.degrees(math.atan2(p[0] - q[0], q[1] - p[1])) + dreh; S = _pynt(round(b, 1), slags); w = S.shape[0]; M = cv2.getRotationMatrix2D((w / 2, w / 2), -a, 1.); fx, fy = p[0] - math.floor(p[0]), p[1] - math.floor(p[1]); M[:, 2] += (fx, fy); S = cv2.warpAffine(S, M, (w + 2, w + 2), flags=cv2.INTER_LINEAR)
    if slor > .4: S = bloed(S, slor)
    v = _lys_i(lys, p[0], p[1]) * .55 + .02; x, y = int(math.floor(p[0]) - w // 2), int(math.floor(p[1]) - w // 2); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w + 2), min(H, y + w + 2)
    if x1 <= x0 or y1 <= y0: return L
    Q = S[y0 - y:y1 - y, x0 - x:x1 - x]; U = L[y0:y1, x0:x1]; U *= (1 - Q[..., 3:] * al); U += Q[..., :3] * v * al; return L
def han(L, pkt, b, lys, slor=0., pynt_=True, **k):
    stik(L, pkt, b, lys, hoved=BLAA, seed=k.pop('seed', 2), phi=k.pop('phi', .95), slor=slor, **k)
    return pynt(L, pkt, b, lys, 'briller', slor, k.get('al', 1.)) if pynt_ else L
def hun(L, pkt, b, lys, slor=0., pynt_=True, **k):
    stik(L, pkt, b, lys, hoved=ROED, seed=k.pop('seed', 1), phi=k.pop('phi', .55), slor=slor, **k)
    return pynt(L, pkt, b, lys, 'oereringe', slor, k.get('al', 1.)) if pynt_ else L
def ild_i(p, b, h=230, **k): return lampe(p[0], p[1] - h * .40, 70, **k)
# ---------------------------------------------------------------- tændstikæsken: coveret er etiketten
def _sk(w, h): S = skia.Surface(w, h); return S, S.getCanvas()
def _np(S): q = S.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; a = q[..., 3:]; return lin(q[..., :3] / np.maximum(a, 1e-3) * 255), a[..., 0]
def tekst(c, s, x, y, st, farve=0xFFF3EBD9, font='anton', midt=True, sp=0.):
    f = skia.Font(_tf(font), st); f.setSubpixel(True); b = sum(f.measureText(ch) for ch in s) + sp * (len(s) - 1); x = x - b / 2 if midt else x; p = skia.Paint(AntiAlias=True, Color=farve)
    for ch in s: c.drawString(ch, x, y, f, p); x += f.measureText(ch) + sp
    return b
@functools.lru_cache(2)
def cover(st=1000): I = cv2.imread(f'{KILDE}/cover.jpg'); return cv2.resize(I, (st, st), interpolation=cv2.INTER_LANCZOS4)[..., ::-1].copy()
@functools.lru_cache(2)
def etiket(w=800, h=1240):
    """forsiden af æsken (lineært lys). Coveret i højformat med titel, som på en gammel tændstikæske"""
    S, c = _sk(w, h); I = cover(); k = h / 1000 * 1.0; c.clear(0xFF2E5C62); im = skia.Image.fromarray(np.dstack([I, np.full(I.shape[:2], 255, np.uint8)]).copy(), colorType=skia.kRGBA_8888_ColorType); c.drawImageRect(im, skia.Rect.MakeXYWH(w - h * 1.0 + 0, 0, h, h), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    g = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, h * .30)], [0xC0163B42, 0x00163B42])); c.drawRect(skia.Rect.MakeWH(w, h * .30), g)
    b = tekst(c, 'VI VARME', w / 2, 236, 160, 0xFFF6ECD6, sp=6); tekst(c, 'BENNY JAMZ', w / 2, 82, 38, 0xFFF6ECD6, 'inter-600', sp=14)
    for r, tyk in ((20, 5), (32, 2)): c.drawRoundRect(skia.Rect.MakeLTRB(r, r, w - r, h - r), 10, 10, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=tyk, Color=0xE0F6ECD6))
    c.drawRect(skia.Rect.MakeLTRB(34, h - 98, w - 34, h - 34), skia.Paint(Color=0xE6B92B1C)); tekst(c, 'SIKKERHEDSTÆNDSTIKKER · CA. 40 STK.', w / 2, h - 55, 27, 0xFFF6ECD6, 'inter-600', sp=.5)
    q, _ = _np(S); n = stoej(w, h, 3, 8, 3); m = stoej(w, h, 120, 9, 4); q = q * (.88 + .16 * n[..., None]) * (.90 + .14 * m[..., None]); X, Y = gitter(w, h); kant = np.minimum(np.minimum(X, w - X), np.minimum(Y, h - Y)); s = np.clip((5 + 9 * (n - .3) - kant) / 5, 0, 1)[..., None]; return (q * (1 - s) + F((.52, .47, .38)) * s).astype(f32)
@functools.lru_cache(4)
def pap(w, h, seed=3, farve=(.46, .37, .26)):
    n = stoej(w, h, 3, seed, 3); m = stoej(w, h, 60, seed + 1, 4); f = cv2.GaussianBlur(R_(seed).random((h, w)).astype(f32), (0, 0), sigmaX=9, sigmaY=.8); f = (f - f.mean()) / f.std(); return (F(farve) * (.86 + .14 * n + .12 * m + .025 * f)[..., None]).astype(f32)
@functools.lru_cache(2)
def strygeflade(w, h):
    """den røde strygeflade med prikker"""
    S, c = _sk(w, h); c.clear(0xFF4A1A14); p = skia.Paint(AntiAlias=True, Color=0xFF7A2C20)
    for j in range(-1, h // 14 + 1):
        for i in range(-1, w // 14 + 1): c.drawCircle(i * 14 + (7 if j % 2 else 0), j * 14 + 4, 3.6, p)
    q, _ = _np(S); return (q * (.65 + .7 * stoej(w, h, 3, 4, 3)[..., None])).astype(f32)
def plade(L, T, hj, lysfn=1., a=None, slor=0.):
    """lægger billedet T (lineært) på L i firkanten hj = 4 hjørner (øv, øh, nh, nv). Giver masken"""
    h, w = T.shape[:2]; M = cv2.getPerspectiveTransform(F([[0, 0], [w, 0], [w, h], [0, h]]), F(hj)); hj = np.array(hj); x0, y0 = np.maximum(np.floor(hj.min(0)).astype(int) - 3, 0); x1, y1 = np.minimum(np.ceil(hj.max(0)).astype(int) + 3, (W, H)); O = np.zeros((H, W), f32)
    if x1 <= x0 or y1 <= y0: return O
    M = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1.]]) @ M; z = max(abs(hj[1][0] - hj[0][0]), 1) / w; T_ = T; al = np.ones((h, w), f32) if a is None else a
    if z < .5: q = max(z * 1.3, .05); T_ = cv2.resize(T, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); al = cv2.resize(al, (T_.shape[1], T_.shape[0]), interpolation=cv2.INTER_AREA); M = M @ np.diag([w / T_.shape[1], h / T_.shape[0], 1.])
    U = cv2.warpPerspective(T_, M, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); A = cv2.warpPerspective(cv2.copyMakeBorder(al, 1, 1, 1, 1, cv2.BORDER_CONSTANT), M @ np.array([[1, 0, -1], [0, 1, -1], [0, 0, 1.]]), (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR)
    if slor > .4: A = bloed(A, slor); U = bloed(U, slor)
    v = lysfn[y0:y1, x0:x1] if isinstance(lysfn, np.ndarray) else lysfn; L[y0:y1, x0:x1] = L[y0:y1, x0:x1] * (1 - A[..., None]) + U * v * A[..., None]; O[y0:y1, x0:x1] = A; return O
def felt(lys, z0=0., amb=(.012, .018, .022), k=1.):
    """hvor meget lys der falder på en flade, der vender mod kameraet (H, W, 3)"""
    X, Y = gitter(); E = np.zeros((H, W, 3), f32) + F(amb)
    for l in lys: lz = l[2] - z0; d2 = (X - l[0]) ** 2 + (Y - l[1]) ** 2 + lz * lz; E += ((l[6] ** 2 / d2) * (abs(lz) / np.sqrt(d2)) * k)[..., None] * F(l[3:6])
    return E
# ---------------------------------------------------------------- bordet set oppefra
@functools.lru_cache(8)
def bord(gang=1.1, dx=0., dy=0., m=.30, mat='black_oak_veneer'): return Mat(mat, gang, farve=(m, m * .97, m * .97), dx=dx, dy=dy)
def oppe(M, lamper, ting=(), rum=(.014, .021, .026), slor=5., moerk=.86):
    """bordet under lamperne og skyggerne fra ting = [(maske, højde)]. lamper = lampe(...)-rækker"""
    L = M.farve * F(rum) * M.ao[..., None]
    for l in lamper:
        s = max(l[3:6]) or 1.
        if s < 1e-3: continue
        q = flade(M, [Lampe(l[0], l[1], l[2], tuple(v / s for v in l[3:6]), s, l[6])], rum=(0, 0, 0)); m = None
        for a, h in ting: k = kast(a, l[0], l[1], l[2], h, slor + h * .10, moerk); m = k if m is None else m * k
        L += q if m is None else q * m[..., None]
    for a, h in ting: L *= (1 - .55 * np.clip(bloed(cv2.warpAffine(a, F([[1, 0, 0], [0, 1, 5]]), (W, H)), 9 + h * .4), 0, 1) * math.exp(-h / 70))[..., None]
    return L
LOFT = lambda k=1., x=250, y=250: lampe(x, y, 950, (1., .74, .50), 1.15 * k, 950)
# ---------------------------------------------------------------- termometeret: måleren, der tæller hele vejen
GRADER = [(0, 21), (.5, 21), (1.14, 37), (2.35, 39), (2.75, 72), (3.75, 100), (4.4, 99), (5.0, 58), (5.9, 68), (7.5, 74), (8.7, 78), (9.5, 46), (10.6, 38), (11.2, 48), (12.6, 66), (14.2, 80), (15.0, 84), (15.8, 70), (17.6, 76), (18.35, 91), (19.0, 82), (19.4, 60), (20.6, 58), (21.9, 64), (22.12, 97), (23.2, 84), (24.1, 88), (25.2, 58), (26.7, 44), (26.95, 18), (27.4, -4), (28.4, -8), (29.4, 2), (31.1, 8), (32.6, 5), (33.6, 14), (35.2, 11), (36.9, 17), (37.3, 24), (37.75, 31), (38.1, 38), (41.0, 46), (42.2, 60), (42.45, 96), (43.4, 86), (44.4, 92), (46.0, 90), (46.6, 22), (48.8, 12), (49.4, 14), (51.1, 40), (51.35, 82), (52.2, 86), (52.42, 100), (53.45, 100), (54.1, 22), (TOTAL, 21)]
def grader(t):
    v = mk(t, *GRADER); return v + (.5 * st1(t, 3, 2.2) if .3 < t < TOTAL - .3 else 0)
@functools.lru_cache(2)
def _glas(): return stoej(W, H, 240, 55, 4)
def termo(L, t, k=0., al=1., lys=1.):
    """k = 0: smal i venstre side. k = 1: midt i billedet og helt tæt på"""
    v = grader(t); q = blod(k); cx = mix(66, 540, q); tw = mix(30, 168, q); y100, y0 = mix(770, 905, q), mix(1420, 3300, q); py = (y0 - y100) / 100; ytop = y100 - mix(34, 95, q); ybund = y0 + py * 14 + tw * .4; sw = tw * .36; ys = y0 - v * py
    x0, x1 = int(max(0, cx - tw * 2.2 - 40)), int(min(W, cx + tw * 2.6 + 60)); X, Y = np.meshgrid(np.arange(x0, x1, dtype=f32) + .5, np.arange(H, dtype=f32) + .5); r = tw / 2; dx = X - cx
    dy = np.maximum(np.maximum(ytop + r - Y, Y - (ybund - r)), 0); d = np.hypot(dx, dy) - r; A = np.clip(.5 - d, 0, 1) * al; u = np.clip(dx / r, -1, 1); U = L[:, x0:x1]
    if k > .02: sh = np.clip(1 - np.abs(dx - tw * .30) / (tw * .9), 0, 1) * .35 * q; U *= (1 - sh)[..., None]
    glas = (.050 + .10 * np.abs(u) ** 6 + .55 * np.exp(-((u + .62) / .085) ** 2) + .16 * np.exp(-((u - .70) / .05) ** 2))[..., None] * F((.85, .95, 1.)) * (.5 + .5 * lys); bag = U * (.60 - .35 * np.abs(u) ** 5)[..., None]; O = bag + glas * .55
    # den røde søjle
    kog = np.clip((v - 80) / 20, 0, 1); bo = sw * .10 * kog * np.sin(X * .22 + t * 31) if q > .02 else 0; s = np.clip(sw / 2 + .5 - np.abs(dx), 0, 1) * np.clip(Y - ys + .5 + bo + (dx / (sw / 2)) ** 2 * sw * .12, 0, 1) * np.clip(ybund - r * .5 - Y, 0, 1); ku = np.clip(s, 0, 1); hul = np.clip(sw / 2 + .5 - np.abs(dx), 0, 1) * np.clip(Y - (ytop + r * .8), 0, 1) * (1 - ku); O *= (1 - .45 * hul)[..., None]
    w_ = dx / (sw / 2); roed = (.55 + .6 * np.sqrt(np.clip(1 - w_ * w_, 0, 1)))[..., None] * F((.74, .035, .018)) + (1.1 * np.exp(-((w_ + .45) / .16) ** 2))[..., None] * F((1., .42, .34)); roed *= (.6 + .4 * lys) * (1 + .9 * kog * np.exp(-np.abs(Y - ys) / (sw * 3)))[..., None]; O = O * (1 - ku[..., None]) + roed * ku[..., None]
    if q > .02 and kog > 0:
        g = R_(4); 
        for i in range(46):
            p = g.random(5); f = (p[0] + t * (.5 + .9 * p[1])) % 1.; by = ys + (1 - f) * 900; bx = cx + (p[2] - .5) * sw * .74 + math.sin(t * 9 + i) * 3; rr = (3 + 11 * p[3]) * (.5 + .7 * f) * q; dd = np.hypot(X - bx, Y - by); ring = np.clip(1 - np.abs(dd - rr) / 2.4, 0, 1) * kog * np.clip((by - ys) / 12, 0, 1); O += (ring * .75)[..., None] * F((1., .55, .45)) + (np.clip(1 - np.hypot(X - bx + rr * .35, Y - by + rr * .35) / (rr * .35), 0, 1) * kog)[..., None] * F((1.2, .9, .8))
    U[:] = U * (1 - A[..., None]) + O * A[..., None]
    # inddeling, ætset i glasset
    S, c = _sk(x1 - x0, H); c.clear(0); p = skia.Paint(AntiAlias=True, Color=0xE6F2EEE2); st = mix(21, 74, q)
    for g_ in range(-10, 101, 2 if q > .3 else 5):
        y = y0 - g_ * py
        if y < ytop + r * .5 or y > min(H, ybund - r): continue
        stor = g_ % 10 == 0; p.setStrokeWidth(mix(1.8, 5, q) if stor else mix(1.3, 3, q)); xa = cx + tw * .24 - x0; c.drawLine(xa, y, xa + tw * (.26 if stor else .15), y, p)
        if stor and g_ % (10 if q > .3 else 50) == 0: tekst(c, str(g_), cx + tw * .5 + mix(8, 22, q) - x0, y + st * .36, st, 0xE6F2EEE2, 'inter-600', midt=False)
    m = S.toarray()[..., 3].astype(f32) / 255 * al; U[:] = U * (1 - m[..., None] * .92) + m[..., None] * F((.72, .68, .58)) * (.35 + .65 * lys)
    # tallet ved søjlens top
    s_ = f'{int(round(v))}°'; st = mix(52, 150, q); f = skia.Font(_tf('anton'), st); S, c = _sk(int(st * 3.2), int(st * 1.6)); c.clear(0); tekst(c, s_, 4, st * 1.2, st, 0xFFFFFFFF, midt=False); m = S.toarray()[..., 3].astype(f32) / 255 * al * (1 - q); y, x = int(np.clip(ys, 770, 1450) - st * .82), int(cx + tw * .5 + 10)
    if m.max() > 0: hh, ww = m.shape; Q = L[y:y + hh, x:x + ww]; m = m[:Q.shape[0], :Q.shape[1], None]; Q *= 1 - .5 * bloed(m[..., 0], 6)[..., None]; Q[:] = Q * (1 - m) + m * F(mix(np.array((.62, .75, .80)), np.array((1.5, .52, .10)), kl((v - 25) / 55)))
    return L

@functools.lru_cache(1)
def etiket_tryk():
    """samme etiket i dobbelt størrelse med trykprikker, til nærbilleder"""
    q = cv2.resize(etiket(), (1600, 2480), interpolation=cv2.INTER_CUBIC); X, Y = gitter(1600, 2480); g = q @ F((.3, .59, .11)); O = q.copy()
    for ch, v in enumerate((15, 75, 45)):
        a = math.radians(v); u = (X * math.cos(a) + Y * math.sin(a)) * 2 * math.pi / 7.5; w = (-X * math.sin(a) + Y * math.cos(a)) * 2 * math.pi / 7.5; O[..., ch] *= 1 + .34 * (np.cos(u) * np.cos(w)) * (1 - .5 * np.clip(q[..., ch], 0, 1))
    return np.clip(O, 0, 1.2).astype(f32)
@functools.lru_cache(1)
def blade():
    """seks rigtige bøgeblade: [(farve, maske)], stilken nedad"""
    q = f'{HENT}/z/LeafSet014/LeafSet014_1K-JPG_'; I = lin(cv2.imread(q + 'Color.jpg'))[..., ::-1]; a = cv2.imread(q + 'Opacity.jpg', 0).astype(f32) / 255; n, m, st, _ = cv2.connectedComponentsWithStats((a > .4).astype(np.uint8)); U = []
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar > 4000: U.append((I[y:y + h, x:x + w].copy(), (a[y:y + h, x:x + w] * (m[y:y + h, x:x + w] == i)).copy()))
    return U
def zoom(L, z, cx=540., cy=960., dx=0., dy=0., rot=0.):
    """kameraet kører ind på (cx, cy)"""
    if abs(z - 1) < 1e-4 and not dx and not dy and not rot: return L
    M = cv2.getRotationMatrix2D((cx, cy), rot, z); M[:, 2] += (dx, dy); return cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

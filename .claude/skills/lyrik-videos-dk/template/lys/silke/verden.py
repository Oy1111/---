"""TRYLLEBORDET: marineblaa nat, creme lys og eet gult silkeklaede (farverne fra coveret). Alt er lineaert lys til det sidste."""
import os, sys, math, functools, numpy as np, cv2, skia
ROD = os.path.dirname(os.path.abspath(__file__)); S_ = os.environ.get('S', os.path.dirname(ROD)); LYRIK = os.environ.get('LYRIK') or os.path.abspath(os.path.join(ROD, '..', '..', '..')); sys.path[:0] = [LYRIK + '/template/lys', LYRIK + '/template/ting']
os.environ.setdefault('LYS_TTF', LYRIK + '/template/ting/ttf')
import lys as LY
from lys import kl, d_, blod, ud, ind, mix, bloed, stoej, fremkald, gem, maerkat, vandmaerke, _ordlag, bredde, KAP, _tf
from silke import *
import silke
B_ = 60 / 130; FPS = 30; N = 1662; TOT = N / FPS; CREME = f32((.90, .84, .70)); NAVY = f32((.010, .018, .070)); GULT = f32((.93, .68, .02))
fj = lambda t, f=2.2, d=6.: 1 - math.exp(-d * t) * math.cos(2 * math.pi * f * t) if t > 0 else 0.                                # fjeder, der svinger sig paa plads
puls = lambda t, d=9.: math.exp(-d * (t % B_))
# ---------------------------------------------------------------- farverne: alt bliver navy og creme, kun gult faar lov at vaere gult
_TR = np.array([0, .12, .30, .50, .72, 1.]); _TF = np.array([[5, 7, 20], [13, 19, 58], [44, 55, 116], [120, 126, 160], [203, 196, 184], [252, 245, 224]], f32) / 255
_LUTD = np.stack([np.interp(np.linspace(0, 1, 1024), _TR, _TF[:, i]) for i in range(3)], 1).astype(f32) ** 2.2
def duo(L, k=.92, gul=True, loft=1.):
    """lineaert billede -> coverets farver. Det gule (citron, silke) bliver staaende"""
    L = np.asarray(L, f32); Y = np.clip(L @ f32((.30, .60, .10)) * loft, 0, 1); O = _LUTD[(np.power(Y, 1 / 2.2) * 1023).astype(np.int32)]; O = L * loft * (1 - k) + O * k
    if gul: mx = L.max(-1) + 1e-5; m = np.clip((.20 - L[..., 2] / mx) / .10, 0, 1) * np.clip((L[..., 1] / (L[..., 0] + 1e-5) - .46) / .12, 0, 1) * np.clip((1.25 - L[..., 1] / (L[..., 0] + 1e-5)) / .15, 0, 1) * np.clip((mx - .02) / .05, 0, 1); m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]; G = (L @ f32((.45, .55, 0.)))[..., None] * f32((1.12, .80, .05)) * 1.15; O = O * (1 - m) + G * m
    return O
AI = S_ + '/ai2/' if os.path.isdir(S_ + '/ai2') else S_ + '/ai/'
def _find(n):
    for m in (S_ + '/ai2/', S_ + '/ai/'):
        if os.path.exists(m + n + '.png'): return m + n + '.png'
    raise FileNotFoundError(n)
@functools.lru_cache(40)
def _pl(n, loft=1., gul=True, k=.92): I = cv2.imread(_find(n)); return duo(LY.lin(I[..., ::-1]), k, gul=gul, loft=loft)
def plade(n, cx=.5, cy=.5, z=1., rot=0., loft=1., gul=True, sl=0., k=.92):
    """pladen n i 9:16. z = 1 fylder skaermen paa bredden, (cx, cy) er det punkt (0-1), der ligger midt paa skaermen"""
    P = _pl(n, loft, gul, k); h, w = P.shape[:2]; s = max(W / w, H / h) * z; a = math.radians(rot); ca, sa = math.cos(a) / s, math.sin(a) / s; X, Y = cx * w, cy * h; mw, mh = W / 2 / s, H / 2 / s; X, Y = (min(max(X, mw), w - mw), min(max(Y, mh), h - mh)) if not rot else (X, Y)
    M = f32([[ca, sa, X - ca * W / 2 - sa * H / 2], [-sa, ca, Y + sa * W / 2 - ca * H / 2]]); O = cv2.warpAffine(P, M, (W, H), flags=(cv2.INTER_CUBIC if s > .9 else cv2.INTER_LINEAR) | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT); return np.maximum(bloed(O, sl) if sl else O, 0)
def plpx(n, u, v, cx=.5, cy=.5, z=1.):
    """hvor et punkt paa pladen (0-1) ligger paa skaermen"""
    h, w = _pl(n).shape[:2]; s = max(W / w, H / h) * z; X, Y = cx * w, cy * h; mw, mh = W / 2 / s, H / 2 / s; X, Y = min(max(X, mw), w - mw), min(max(Y, mh), h - mh); return (u * w - X) * s + W / 2, (v * h - Y) * s + H / 2
# ---------------------------------------------------------------- ting klippet fri
@functools.lru_cache(40)
def frit(n, loft=1., gul=True, fil=None):
    """AI-ting paa groent (eller en fil med alfa) -> (h, w, 4) lineaert, ganget med alfa"""
    if n == 'citron': fil = S_ + '/ai/citron_fri.png'
    if fil: I = cv2.imread(fil, -1); I[..., 1] = np.minimum(I[..., 1], I[..., 2] * .90) if n == 'citron' else I[..., 1]; a = I[..., 3].astype(f32) / 255; L = LY.lin(I[..., 2::-1])
    else:
        I = cv2.imread(_find(n)).astype(f32) / 255; b, g, r = I[..., 0], I[..., 1], I[..., 2]; d = g - np.maximum(r, b); a = 1 - np.clip((d - .10) / .22, 0, 1)
        if n in ('citron', 'halve'): a = np.clip((.36 - (g - r) / np.maximum(g, .05)) / .12, 0, 1)                       # gult er baade roedt og groent: maal kun mod roedt
        if n in ('jakke', 'boejle', 'ur'): a = a * (1 - np.clip((g - .93 * r) * 20, 0, 1) * np.clip((g - b - .16) * 15, 0, 1) * np.clip((g - .36) * 15, 0, 1))                # det gule skaer i hjoernet af skaermen
        a = cv2.GaussianBlur(a, (0, 0), .8); a = np.clip((a - .25) / .65, 0, 1); g = np.minimum(g, np.maximum(r, b) * 1.02 + .0); L = np.stack([r, g, b], -1) ** 2.2
        k, lab, st, _ = cv2.connectedComponentsWithStats((a > .4).astype(np.uint8)); 
        if k > 2: m = max(st[i, 4] for i in range(1, k) if (st[i, 0] > 0 and st[i, 1] > 0) or k == 2); ok = np.isin(lab, [i for i in range(1, k) if (st[i, 4] == m or (st[i, 0] > 0 and st[i, 1] > 0)) and st[i, 4] > (.25 if n in ('halve', 'citron', 'ur', 'kanin', 'kaninside', 'kanin_luk', 'jakke', 'boejle') else .01) * m]); a = a * cv2.dilate(ok.astype(np.uint8), np.ones((5, 5), np.uint8))
        if n in ('kanin', 'kanin_luk'): L = L ** 1.45                                                     # hvid pels: mere tegning i det lyse
        if n in ('citron', 'halve', 'jakke', 'kanin', 'kanin_luk', 'kaninside', 'hat', 'aeske'):                                        # huller inde i tingen er ikke groen skaerm
            cs, _ = cv2.findContours((a > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); f = np.zeros(a.shape, np.uint8); cv2.drawContours(f, cs, -1, 1, -1); a = np.maximum(a, cv2.erode(f, np.ones((3, 3), np.uint8)).astype(f32))
    y, x = np.where(a > .3); y0, y1, x0, x1 = max(0, y.min() - 3), y.max() + 4, max(0, x.min() - 3), x.max() + 4; a, L = a[y0:y1, x0:x1], L[y0:y1, x0:x1]; return np.dstack([duo(L, gul=gul, loft=loft) * a[..., None], a]).astype(f32)
def saet(B, Q, x, y, b, rot=0., sx=1., sy=1., a=1., lys=1., anker=(.5, 1.), slor=0., skygge=None, skaer=0., ramme=None):
    """tingen Q med bredden b. anker = hvor (x, y) sidder paa tingen. skygge = (laengde, haeldning, sloer, styrke): falder til hoejre paa bordet"""
    h, w = Q.shape[:2]; s = b / w; r = math.radians(rot); c, q = math.cos(r), math.sin(r); A = np.array([[c * s * sx, -q * s * sy + skaer * s], [q * s * sx, c * s * sy]]); o = np.array([x, y]) - A @ np.array([anker[0] * w, anker[1] * h]); M = np.column_stack([A, o])
    if skygge:
        L, hv, sl, k = skygge; A2 = np.array([[s * abs(sx), -L * s * sy], [0, hv * s * sy]]); o2 = np.array([x, y]) - A2 @ np.array([anker[0] * w, h]); M2 = np.column_stack([A2, o2]) * .5; g = cv2.warpAffine(Q[..., 3], M2.astype(f32), (W // 2, H // 2), flags=cv2.INTER_LINEAR); g = .55 * bloed(g, sl / 2) + .45 * bloed(g, max(1., sl / 5)); B *= 1 - k * a * cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    U = cv2.warpAffine(Q if s > .6 else cv2.GaussianBlur(Q, (0, 0), max(.01, .35 / max(s, .05) * .5)) if s < .45 else Q, M.astype(f32), (W, H), flags=cv2.INTER_LINEAR if s < 1.1 else cv2.INTER_CUBIC)
    if slor: U = bloed(U, slor)
    U = np.clip(U, 0, None); m = np.minimum(U[..., 3:], 1) * a
    if ramme is not None: m = m * ramme[..., None]; U = U * ramme[..., None]
    B *= 1 - m; B += U[..., :3] * a * lys; return B
def skia_lag(f, w=W, h=H):
    """tegn med skia -> (h, w, 4) lineaert ganget med alfa"""
    s = skia.Surface(w, h); c = s.getCanvas(); c.clear(0); f(c); q = s.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32) / 255; a = q[..., 3:]; return np.dstack([np.power(np.clip(q[..., :3] / np.maximum(a, 1e-3), 0, 1), 2.2) * a, a[..., 0]])
def paa(B, U, a=1.): B *= 1 - U[..., 3:] * a; B += U[..., :3] * a; return B
# ---------------------------------------------------------------- skriften: ren Anton. Creme paa moerkt, navy paa lyst, og silken gaar hen over den
@functools.lru_cache(1)
def _pap2(): return np.pad(LY._papir(), ((0, 700), (0, 0)), 'reflect')
def ord_(B, o, x, y, st, t, t0, t1=99., farve=None, ind='slam', maks=960, font='anton', a=1., vend=True, rot=0., sk=.55, seed=0, pil=0.):
    """eet ord med midten i x og grundlinjen y. ind = slam | ton"""
    if t < t0 - .045 or t > t1 + .13: return st
    st = min(st, st * maks / max(1, bredde(o, st, font))); k = d_(t, t0 - .045, t0 + (.10 if ind == 'slam' else .09)); ve = d_(t, t1, t1 + .12); al = a * (kl(k * 1.6) if ind == 'slam' else k) * (1 - ve); z = (1 + .20 * (1 - ud(k)) ** 2) * (1 + .012 * math.sin(9 * (t - t0)) * math.exp(-4 * max(0, t - t0))) if ind == 'slam' else 1.; dy = (1 - ud(k)) * st * .07 * (ind != 'slam') - 30 * ve ** 2
    M_, _, P_, bund = _ordlag(o, float(round(st, 1)), seed, .5, font, 0.); hh, ww = M_.shape; r = math.radians(rot); c, q = math.cos(r) * z, math.sin(r) * z; cx, cy = x, y - st * .38 + dy; px, py = ww / 2, bund - st * .38; M = f32([[c, -q, cx - c * px + q * py], [q, c, cy - q * px - c * py]]); m = int(st * .3) + 20; x0, x1, y0, y1 = max(0, int(cx - z * ww / 2 - m)), min(W, int(cx + z * ww / 2 + m)), max(0, int(cy - z * hh / 2 - m - abs(q) * ww / 2)), min(H, int(cy + z * hh / 2 + m + abs(q) * ww / 2))
    if x1 <= x0 or y1 <= y0: return st
    M[:, 2] -= (x0, y0); A = cv2.warpAffine(M_, M, (x1 - x0, y1 - y0)); A = cv2.GaussianBlur(A, (0, 0), 4 * ve) if ve > .05 else A; U = B[y0:y1, x0:x1]
    f = f32(farve) if farve is not None else CREME; F = np.broadcast_to(f, U.shape)
    if vend: Y = cv2.GaussianBlur(U @ f32((.3, .6, .1)), (0, 0), 6); m_ = np.clip((Y - .25) / .05, 0, 1)[..., None]; F = F * (1 - m_) + NAVY * m_
    else: m_ = 0
    if sk: g = np.clip(bloed(A, max(4, st * .07)) * 1.1, 0, 1); g = cv2.warpAffine(g, f32([[1, 0, st * .02], [0, 1, st * .04]]), (g.shape[1], g.shape[0])); U *= 1 - (sk * al * g)[..., None] * (1 - m_)
    p = _pap2()[:y1 - y0, :x1 - x0]; p = (.82 + .18 * p)[..., None]; q_ = (A * al)[..., None]; B[y0:y1, x0:x1] = U * (1 - q_) + F * p * q_; return st
def raekke(B, R, y, st, t, t1=99., x=540, maks=940, farve=None, ind='ton', mellem=.25, **k):
    """smaa ord paa een linje: R = [(ord, tid)]. De kommer eet ad gangen"""
    b = lambda s: sum(bredde(o, s) for o, _ in R) + s * mellem * (len(R) - 1); st = min(st, st * maks / b(st)); X = x - b(st) / 2
    for i, (o, t0) in enumerate(R): bb = bredde(o, st); ord_(B, o, X + bb / 2, y, st, t, t0, t1, farve[i] if isinstance(farve, list) else farve, ind, 9999, seed=i, **k); X += bb + st * mellem
    return st
# ---------------------------------------------------------------- runde ting i blankt staal og glas: ringe og oejne
def rum(R, lys=1.):
    """det, metallet spejler: moerkt blaat rum, en lampe oppe til venstre og en svag kant til hoejre"""
    x, y, z = R[..., 0], R[..., 1], R[..., 2]; g = np.clip(.5 + .5 * y, 0, 1); O = (f32((.010, .016, .05)) * (1 - g)[..., None] + f32((.05, .07, .17)) * g[..., None]); b = np.exp(-(((x + .52) / .24) ** 4 + ((y - .52) / .30) ** 4)) * 2.6 + np.exp(-(((x - .80) / .10) ** 2 + ((y - .1) / .7) ** 2)) * .55 + np.exp(-((y + .30) / .05) ** 2) * .22 + np.exp(-(((x + .1) / .5) ** 2 + ((y - .86) / .10) ** 2)) * .9
    return O + b[..., None] * f32((1., .93, .80)) * lys
def net(P, K, f=None, metal=.9, fin=1, farve=(.92, .90, .86), lys=1., ru=.0):
    """et net (r, k, 3) i blankt metal -> (alfa, lys, 1/dybde)"""
    Q = np.ascontiguousarray(P, f32); S = K.px(Q); Z, U, V = raster(S, K.w, K.h); m = Z > 0; A = np.zeros((K.h, K.w), f32); I = np.zeros((K.h, K.w, 3), f32)
    if not m.any(): return A, I, Z
    y, x = np.where(m); y0, y1, x0, x1 = y.min(), y.max() + 1, x.min(), x.max() + 1; u, v, mm = U[y0:y1, x0:x1], V[y0:y1, x0:x1], m[y0:y1, x0:x1]; N_ = silke._norm(np.cross(np.gradient(Q, axis=1), np.gradient(Q, axis=0))); G = lambda q: cv2.remap(q, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); X, n = G(Q), silke._norm(G(N_)); vv = silke._norm(K.o - X); nv = (n * vv).sum(-1); n *= np.where(nv < 0, -1, 1)[..., None]; nv = np.abs(nv); R = 2 * nv[..., None] * n - vv; R = R @ K.R.T * f32((1, 1, -1)); fr = .55 + .45 * (1 - nv) ** 3; O = rum(R, lys) * f32(farve) * fr[..., None]
    I[y0:y1, x0:x1] = O * mm[..., None]; A[y0:y1, x0:x1] = mm; a = cv2.GaussianBlur(A, (0, 0), .7); return a, cv2.GaussianBlur(I, (0, 0), .7) / np.maximum(a, 1e-3)[..., None], Z
def torus(c, R, r, ax=(0, 0, 1), n=180, m=28, drej=0.):
    a, b = np.meshgrid(np.linspace(0, 2 * math.pi, n), np.linspace(0, 2 * math.pi, m)); ax = np.float64(ax) / np.linalg.norm(ax); u = np.cross(ax, (0, 1, .01)); u /= np.linalg.norm(u); v = np.cross(ax, u); d = np.cos(a)[..., None] * u + np.sin(a)[..., None] * v; return (np.float64(c) + d * (R + r * np.cos(b))[..., None] + ax * (r * np.sin(b))[..., None]).astype(f32)
@functools.lru_cache(4)
def _iris(farve, n=700):
    """regnbuehinde med traade"""
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j].astype(f32); r = np.hypot(x, y); a = np.arctan2(y, x); g = np.random.default_rng(4); T = np.zeros_like(r)
    for k in range(60): f = int(g.integers(30, 160)); T += np.sin(a * f + g.uniform(0, 6.3) + g.uniform(-4, 4) * r) / 8
    T = .5 + .5 * np.tanh(T * 1.1); c = f32(farve); O = c * (.35 + 1.1 * T)[..., None]; O = O * (1 + .8 * np.exp(-((r - .46) / .07) ** 2))[..., None]; O *= np.clip((1. - r) / .16, .05, 1)[..., None]; p = np.clip((r - .36) / .035, 0, 1)[..., None]; O = O * p; return O, np.clip((1. - r) / .05, 0, 1)
def oeje(B, x, y, r, se=(0., 0.), farve=(.10, .16, .42), lys=1., skygge=True, laag=0.):
    """glasoeje. se = (til siden, op) i radianer. laag 0-1: laagene lukker (messing)"""
    if skygge: q = np.zeros((H // 4, W // 4), f32); cv2.ellipse(q, (int((x + r * .75) / 4), int((y + r * .92) / 4)), (int(r * 1.15 / 4), int(r * .26 / 4)), 0, 0, 360, 1., -1); B *= 1 - .75 * cv2.resize(cv2.GaussianBlur(q, (0, 0), r / 26), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    x0, x1, y0, y1 = max(0, int(x - r - 3)), min(W, int(x + r + 4)), max(0, int(y - r - 3)), min(H, int(y + r + 4)); Y, X = np.mgrid[y0:y1, x0:x1].astype(f32); u, v = (X + .5 - x) / r, -(Y + .5 - y) / r; d2 = u * u + v * v; w = np.sqrt(np.clip(1 - d2, 0, 1)); al = np.clip((1 - np.sqrt(d2)) * r + .5, 0, 1); n = np.stack([u, v, w], -1)
    a, b = se; f = f32((math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b))); h = silke._norm(np.cross(f32((0, 1, 0)), f)); o = np.cross(f, h); c = n @ f; iu, iv = (n @ h) / .60, (n @ o) / .60; T, m = _iris(tuple(farve)); g = lambda Q: cv2.remap(Q, (iu * .5 + .5) * (T.shape[1] - 1), (-iv * .5 + .5) * (T.shape[0] - 1), cv2.INTER_LINEAR, borderValue=0); M = (g(m) * (c > 0))[..., None]
    L = silke._norm(f32((-.55, .62, .60))); nl = np.clip(n @ L, 0, 1); hvid = f32((.86, .82, .74)) * (1 - .25 * stoej(300, 300, 30, 8)[(Y.astype(int)) % 300, (X.astype(int)) % 300] * 0)[..., None] if False else np.broadcast_to(f32((.86, .82, .74)), n.shape); O = hvid * (1 - M) + g(T) * M; O = O * ((.10 + 1.0 * nl) * (.35 + .65 * np.clip(w * 1.6, 0, 1)))[..., None] + f32((.012, .02, .06)) * (1 - nl)[..., None]; R = 2 * w[..., None] * n - f32((0, 0, 1)); O += rum(R * f32((1, 1, 1)), lys)[...] * (.05 + .5 * (1 - w) ** 4)[..., None]; s = np.clip(((n @ silke._norm(L + f32((0, 0, 1)))) - .985) / .010, 0, 1); O += s[..., None] * f32((1.6, 1.5, 1.25))
    q = al[..., None]; B[y0:y1, x0:x1] = B[y0:y1, x0:x1] * (1 - q) + O * q * lys; return B
# ---------------------------------------------------------------- silkebaand langs en kurve, med tryk der loeber
def baand(C, b, op=(0, 1, 0), vrid=None, n=9, boel=.0, t=0.):
    """C = (k, 3) midterlinjen. b = bredden. -> net (k, n, 3)"""
    C = np.asarray(C, np.float64); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; o = np.broadcast_to(np.float64(op), T.shape); side = np.cross(T, o); side /= np.linalg.norm(side, axis=1, keepdims=True) + 1e-9; nr = np.cross(side, T)
    if vrid is not None: a = np.asarray(vrid)[:, None]; side, nr = np.cos(a) * side + np.sin(a) * nr, -np.sin(a) * side + np.cos(a) * nr
    v = np.linspace(-.5, .5, n); bb = np.broadcast_to(np.asarray(b), (len(C),)); krum = np.sin(v * 2 * math.pi)[None] * boel * np.sin(np.arange(len(C)) * .22 - t * 9)[:, None]; return (C[:, None] + side[:, None] * (v[None] * bb[:, None])[..., None] + nr[:, None] * (krum * bb[:, None])[..., None]).astype(f32)
def tekstbaand(s, w=3000, h=300, farve=NAVY, st=230, font='anton', mellem=70, rep=1):
    def f(c):
        q = skia.Font(_tf(font), st); x = mellem / 2
        for _ in range(rep): c.drawString(s, x, h / 2 + st * .40, q, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(255 * v ** (1 / 2.2)) for v in farve]))); x += q.measureText(s) + mellem
    q = skia_lag(f, w, h); a = q[..., 3:]; return np.dstack([q[..., :3] / np.maximum(a, 1e-3), a]).astype(f32)
# ---------------------------------------------------------------- silken fejer hen over linsen: overgangen
KF = Kam((0, 0, 100), (0, 0, 0), 30.); LF = Lys((-60, 80, 110), 1., blod=2.2)
def _fej(seed):
    n = 120; P0 = ark(n, 118, 0, 0, 0, 0, seed, .6); Q = np.empty_like(P0); u, v = P0[..., 0], P0[..., 2]; x0 = -88.; Q[..., 0] = u + x0; Q[..., 1] = v; Q[..., 2] = 20 * 0 + 3 * np.sin(u * .09 + seed) * np.cos(v * .07) + P0[..., 1]
    g = np.random.default_rng(seed); fa = g.uniform(0, 6.3, 3); hoe = Q[:, -1].copy(); fa2 = np.linspace(-1, 1, n)
    def pins(t, P):
        x = 150 * blod(kl(t / .62)) + 260 * max(0, t - .36) ** 1.5; return [(i, n - 1, (hoe[i, 0] + x - 9 * fa2[i] ** 2 * (1 + t), hoe[i, 1] * (1 - .10 * math.sin(3 * t)) + 5 * math.sin(7 * t + fa[0]), 4 * math.sin(fa2[i] * 3.4 + 9 * t + fa[1]) + 6 * math.sin(4 * t))) for i in range(0, n, 3)]
    return sim(f'fej{seed}', Q, 42, pins, None, side=118., g=60., luft=2.2, vind=lambda t: (60, 20 * math.sin(6 * t + fa[2]), 25 * math.sin(9 * t + fa[0])), gulv=-999, bled=1e-6, sub=18)
def _rolig():
    """silken daekker alt, bliver haengende og bliver saa revet vaek paa BUONGIORNO (44,20 til 45,2 s)"""
    n = 120; P0 = ark(n, 118, 0, 0, 0, 0, 7, .6); Q = np.empty_like(P0); u, v = P0[..., 0], P0[..., 2]; Q[..., 0] = u - 88; Q[..., 1] = v; Q[..., 2] = 3 * np.sin(u * .09 + 7) * np.cos(v * .07) + P0[..., 1]; hoe = Q[:, -1].copy(); f = np.linspace(-1, 1, n)
    xt = lambda t: float(np.interp(t, [0, .05, .22, .40, .53, .60, .68, .76, .84, 1.1], [0, 7, 48, 50, 53, 74, 106, 146, 194, 360]))
    def pins(t, P): return [(i, n - 1, (hoe[i, 0] + xt(max(0, t)) - 9 * f[i] ** 2, hoe[i, 1] * .96 + 3 * math.sin(6 * t), 4 * math.sin(f[i] * 3.4 + 7 * t) + 5 * math.sin(4 * t))) for i in range(0, n, 3)] + ([(i, 0, (mix(-88, -60, blod(kl(max(0, t) / .25))), hoe[i, 1] * .97, 5 * math.sin(f[i] * 2.5 + 6 * t))) for i in range(0, n, 3)] if t < .53 else [])
    return sim('rolig3', Q, 32, pins, None, side=118., g=60., luft=2.0, vind=lambda t: (50, 20 * math.sin(6 * t), 60 * math.sin(7 * t)), gulv=-999, bled=1e-6, sub=18)
def rolig_(I, A, ro):
    """naar silken fylder alt, skifter folderne saa hurtigt, at det flimrer: loeft skyggerne mod stoffets egen farve"""
    if ro <= 0: return I
    l = I @ f32((.2126, .7152, .0722)); g = (l[A > .5].mean() if (A > .5).any() else .4) * .92; return I * ((g + (l - g) * (1 - .55 * ro)) / np.maximum(l, 1e-3))[..., None]
def fej(B, k, retning=0, seed=1, farve=GUL, slor=True):
    """k = billeder inde i overgangen (0-41). retning 0: mod hoejre, 1: mod venstre, 2: op, 3: ned"""
    P = _fej(seed) if seed < 90 else _rolig(); i = kl(k, 0, len(P) - 1); a = int(i); Q = P[a] * (1 - (i - a)) + P[min(a + 1, len(P) - 1)] * (i - a); Q = Q.astype(f32).copy()
    if seed >= 90 and (h := blod(kl((k - 5) / 3)) * (1 - blod(kl((k - 20) / 3)))) > 0: R_ = np.arange(max(0, a - 5), min(len(P), a + 6)); w_ = np.exp(-.5 * ((R_ - k) / mix(.01, 2.6, h)) ** 2); Q = np.tensordot(w_ / w_.sum(), P[R_], 1).astype(f32)      # mens den haenger, er den tung: folderne glider i stedet for at hoppe
    if retning == 1: Q[..., 0] *= -1
    if retning in (2, 3): s = 1 if retning == 2 else -1; Q = np.stack([-Q[..., 1] * .95, Q[..., 0] * s * 1.25, Q[..., 2]], -1).astype(f32)
    A, I, Z = tegn(Q, KF, LF, farve, krus=.035); 
    I = rolig_(I, A, (1. if seed < 90 else .95) * blod(kl((k - 3) / 3)) * (1 - blod(kl((k - (14 if seed < 90 else 23)) / 3))))
    if slor: v = (P[min(a + 1, len(P) - 1)] - P[max(0, a - 1)])[..., 0].mean() / 2; n = int(kl(abs(v) * 1920 / 53.6 * .38, 1, 90)); q = np.dstack([I * A[..., None], A]); q = cv2.blur(q, (n, 1) if retning < 2 else (1, n)); A = q[..., 3]; I = q[..., :3] / np.maximum(A, 1e-3)[..., None]
    sk = bloed(A, 40); dx = {0: 60, 1: -60}.get(retning, 20); sk = cv2.warpAffine(sk, f32([[1, 0, dx], [0, 1, 40]]), (W, H)); B *= 1 - .55 * sk[..., None]; B *= 1 - A[..., None]; B += I * A[..., None]; return A
def klaede(B, P, K, l=None, farve=GUL, hoej=0., tryk=None, staerk=.8, blod=5., **k):
    """silken med skygge paa bordet, lagt oven paa billedet"""
    l = l or Lys(); s = bordskygge(P, K, l, hoej, blod, staerk=staerk) if staerk else None
    if s is not None: B *= s[..., None]
    A, I, Z = tegn(P, K, l, farve, tryk=tryk, **k); B *= 1 - A[..., None]; B += I * A[..., None]; return A

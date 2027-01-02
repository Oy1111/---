"""VIPPEKORTET: et riflet kort (lentikulaert tryk) i rigtigt lys. Hver rille er en lille linse, der viser ét af flere billeder, alt efter hvordan kortet holdes.
    K = Kort([A, B], dybde=D)            A, B = lineaert lys (KH, KB, 3). dybde = 0-1 (1 = taet paa), saa motivet flytter sig, naar kortet vippes
    tegn(L, K, fase=.0, vip=0., M=None)   fase 0 = billede A, 1 = billede B (ogsaa 1.5 = halvvejs til C). vip = kortets drejning i grader. M = 3x3 fra kort til skaerm
    hjem(rx, ry, rz, z, x, y)             M for et kort, der drejer i rummet
Farver = den falske side, sort-hvid = den aegte."""
import os, sys, math, functools, numpy as np, cv2, numba as nb
LYRIK = os.environ['LYRIK']; sys.path.insert(0, LYRIK + '/template/lys')
import lys
from lys import *
f32 = np.float32; KB, KH = 1200, 2133; RIL = 100                      # kortets stoerrelse og antal riller
RN = np.random.default_rng(4); RSK = (RN.normal(0, .020, RIL + 2) + np.cumsum(RN.normal(0, .006, RIL + 2)) * .5).astype(f32)   # hver rille sidder en anelse skaevt
FOK = 2700.
@nb.njit(fastmath=True, cache=True)
def _tegn(L, bx, Im, Dy, T, Tt, Mi, n, fase, ps, RSK, ril, psi, lx, ly, lz, ry_, gl, kant, spred, par, tpar, blok, dim, lo, skjul):
    harT = T.shape[0] > 4; kh, kb = Im.shape[1:3]; pit = kb / ril; amax = .62; R = kant
    for y in range(bx[1], bx[3]):
        for x in range(bx[0], bx[2]):
            X = x + .5; Y = y + .5; w = Mi[2, 0] * X + Mi[2, 1] * Y + Mi[2, 2]
            if w == 0: continue
            cx = (Mi[0, 0] * X + Mi[0, 1] * Y + Mi[0, 2]) / w; cy = (Mi[1, 0] * X + Mi[1, 1] * Y + Mi[1, 2]) / w
            if cx < 0 or cy < 0 or cx >= kb or cy >= kh: continue
            # runde hjoerner
            dx = max(R - cx, cx - (kb - R), 0.); dy = max(R - cy, cy - (kh - R), 0.); al = 1.
            if dx > 0 and dy > 0:
                q = R - math.sqrt(dx * dx + dy * dy)
                if q <= -1: continue
                al = min(1., max(0., q + 1))
            else:
                e = min(cx, cy, kb - cx, kh - cy); al = min(1., e)
            i = int(cx / pit); u = cx / pit - i - .5; mid = (i + .5) * pit
            s = fase + ps * (cx / kb - .5) + RSK[i] + u * .05                       # hvor i rillens bund vi kigger
            dsp = (s - math.floor(s)) ; sx = mid + (cx - mid) * (1 - blok)
            a = min(n - 1, max(0, int(math.floor(s)))); b = min(n - 1, a + 1)
            o0 = o1 = o2 = 0.; wb = 0.
            for c in range(3):
                q = s + (c - 1) * .022; fa = q - a
                k = (fa - .5) / spred + .5; k = 0. if k < 0 else 1. if k > 1 else k; k = k * k * (3 - 2 * k); k = lo + (1 - 2 * lo) * k
                if a == b: k = 0.
                if c == 1: wb = k
                v = 0.
                for j in range(2):
                    vg = (1 - k) if j == 0 else k
                    if vg < .002: continue
                    m = a if j == 0 else b; yy = min(kh - 1.001, max(0., cy)); iy = int(yy); fy = yy - iy; ix0 = min(kb - 1, max(0, int(sx)))
                    d = Dy[m, iy, ix0]; xx = min(kb - 1.001, max(0., sx + (d - .45) * par * (q - m))); ix = int(xx); fx = xx - ix
                    v += vg * ((Im[m, iy, ix, c] * (1 - fx) + Im[m, iy, ix + 1, c] * fx) * (1 - fy) + (Im[m, iy + 1, ix, c] * (1 - fx) + Im[m, iy + 1, ix + 1, c] * fx) * fy)
                if c == 0: o0 = v
                elif c == 1: o1 = v
                else: o2 = v
            # skriften: ligger foran motivet og skifter farve med siden
            tx = mid + (cx - mid) * (1 - blok * .55) + tpar * (fase - round(fase)); tx = min(kb - 1.001, max(0., tx)) if harT else 0.; yy = min(kh - 1.001, max(0., cy)) if harT else 0.; ix = int(tx); iy = int(yy); fx = tx - ix; fy = yy - iy
            ta = (T[iy, ix, 0] * (1 - fx) + T[iy, ix + 1, 0] * fx) * (1 - fy) + (T[iy + 1, ix, 0] * (1 - fx) + T[iy + 1, ix + 1, 0] * fx) * fy
            sk = T[iy, ix, 1]; o0 *= 1 - sk; o1 *= 1 - sk; o2 *= 1 - sk
            if ta > .002:
                k = wb
                o0 = o0 * (1 - ta) + ta * (Tt[a, 0] * (1 - k) + Tt[b, 0] * k); o1 = o1 * (1 - ta) + ta * (Tt[a, 1] * (1 - k) + Tt[b, 1] * k); o2 = o2 * (1 - ta) + ta * (Tt[a, 2] * (1 - k) + Tt[b, 2] * k)
            # plastikken: lampen i hver rille, mørk fure mellem rillerne
            an = u * 2 * amax; lxs = (lx - X) / lz; vxs = (540. - X) / 2700.; a0 = .5 * (lxs + vxs) - psi; g = (an - a0) / .085; hl = math.exp(-g * g); ys = .5 * ((ly - Y) / lz + (960. - Y) / 2700.); gy = math.exp(-(ys / ry_) ** 2); gy2 = math.exp(-(ys / (ry_ * 4)) ** 2)
            g2 = (an - a0) / .30; br = math.exp(-g2 * g2); au = abs(2 * u); au2 = au * au; fure = 1 - .34 * au2 * au2 * au2; dif = .80 + .20 * math.cos(an - a0 * .8)
            lgt = gl * (hl * (.95 * gy + .10 * gy2) + br * (.10 * gy + .02))
            f = fure * dif * dim
            L[y, x, 0] = L[y, x, 0] * (1 - al) + al * (o0 * f + lgt * 1.0); L[y, x, 1] = L[y, x, 1] * (1 - al) + al * (o1 * f + lgt * .97); L[y, x, 2] = L[y, x, 2] * (1 - al) + al * (o2 * f + lgt * .90)
GUL, HVID = f32((.98, .55, .055)), f32((.90, .89, .84))
TOM = np.zeros((2, 2, 2), f32)
class Kort:
    def __init__(s, im, dybde=None, farver=(GUL, HVID), ril=RIL):
        s.im = np.stack([x.astype(f32) for x in im]); n = len(im); s.ril = ril
        if dybde is None: s.dy = np.full(s.im.shape[:3], .45, f32)
        else: s.dy = np.stack([d.astype(f32) for d in (dybde if isinstance(dybde, (list, tuple)) else [dybde] * n)])
        s.n = n; s.farver = np.stack([farver[min(i, len(farver) - 1)] for i in range(n)]).astype(f32)
def hjem(ry=0., rx=0., rz=0., z=1., x=0., y=0., cx=.5, cy=.5, kb=KB, kh=KH):
    """kort -> skaerm: drej (grader), stoerrelse, flyt"""
    a, b, c = (math.radians(q) for q in (ry, rx, rz)); Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]]); Rz = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    R = Rz @ Rx @ Ry; P = np.stack([R[:, 0], R[:, 1], np.array([0, 0, FOK / z])], 1); K = np.array([[FOK, 0, 540 + x], [0, FOK, 960 + y], [0, 0, 1.]]); C = np.array([[1, 0, -kb * cx], [0, 1, -kh * cy], [0, 0, 1.]]); M = K @ P @ C; return M / M[2, 2]
def omrids(K, M): h, b = K.im.shape[1:3]; return cv2.perspectiveTransform(f32([[[0, 0], [b, 0], [b, h], [0, h]]]), M)[0]
def skyg(L, K, M, dx, dy, sl, st):
    """kortets skygge paa det, der ligger under"""
    P = (omrids(K, M) + f32((dx, dy))) / 4; m = np.zeros((H // 4, W // 4), np.uint8); cv2.fillConvexPoly(m, np.round(np.clip(P, -3000, 3000)).astype(np.int32), 255); L *= (1 - st * cv2.resize(cv2.GaussianBlur(m.astype(f32) / 255, (0, 0), max(.6, sl / 4)), (W, H)))[..., None]; return L
def tegn(L, K, fase=0., vip=0., M=None, T=None, lampe=(300, 420, 1500), glans=.55, ps=.16, spred=.34, par=46., tpar=16., blok=.55, dim=1., lo=.03, bred=.10, kant=46, skygge=None):
    """vip = drejningen i grader (glansen flytter sig med den). skygge = (dx, dy, sloer, styrke)"""
    if M is None: M = hjem(vip)
    if skygge: skyg(L, K, M, *skygge)
    P = omrids(K, M)
    if not np.isfinite(P).all(): return L
    if (P[1, 0] - P[0, 0]) * (P[3, 1] - P[0, 1]) - (P[1, 1] - P[0, 1]) * (P[3, 0] - P[0, 0]) <= 1: return L                    # bagsiden vender frem
    bx = np.array([max(0, math.floor(P[:, 0].min())), max(0, math.floor(P[:, 1].min())), min(W, math.ceil(P[:, 0].max())), min(H, math.ceil(P[:, 1].max()))], np.int64)
    if bx[2] <= bx[0] or bx[3] <= bx[1]: return L
    _tegn(L, bx, K.im, K.dy, TOM if T is None else T, K.farver, np.linalg.inv(M).astype(np.float64), K.n, float(fase), float(ps), RSK, K.ril, math.radians(vip) * 1.5, *map(float, lampe), float(bred), float(glans), float(kant), float(spred), float(par), float(tpar), float(blok), float(dim), float(lo), 0); return L
# ---------------------------------------------------------------- billeder til kortet
def ind_i(I, zoom=1., x=.5, y=.5, b=KB, h=KH):
    """beskaer et billede til kortet (fylder altid)"""
    hh, ww = I.shape[:2]; s = max(b / ww, h / hh) * zoom; M = f32([[s, 0, b / 2 - s * ww * x], [0, s, h / 2 - s * hh * y]]); M[0, 2] = min(0, max(b - s * ww, M[0, 2])); M[1, 2] = min(0, max(h - s * hh, M[1, 2])); return cv2.warpAffine(I, M, (b, h), flags=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
GR = f32((.30, .59, .11))
def sh(I, k=1.06, lys_=.90, bund=.0):
    """den aegte side: sort-hvid som coveret, haardt blitzlys"""
    g = (I.astype(f32)[..., ::-1] / 255) @ GR; g = np.clip((g - .5) * k + .5, 0, 1); g = g * g * (3 - 2 * g) * .45 + g * .55; g = np.clip(bund + g * lys_, 0, 1) ** 2.2; return np.repeat(g[..., None], 3, 2) * f32((1.0, .985, .95))
def farv(I, m=.86, lys_=1.):
    """den falske side: stoevede farver som en gammel plakat"""
    q = I.astype(f32)[..., ::-1] / 255; g = (q @ GR)[..., None]; q = g + (q - g) * m; q = .045 + q * .93; q = q * f32((1.03, .985, .90)) + (1 - g) ** 2 * f32((.03, .012, .035)); return np.clip(q * lys_, 0, 1) ** 2.2
# ---------------------------------------------------------------- skriften i kortet: ren Anton, der vender frem rille for rille
U_ = ((np.arange(KB) + .5) / (KB / RIL)) % 1.
@functools.lru_cache(400)
def _ord(o, st, max_=99999):
    al, _, P, bund = lys._ordlag(o, float(st), 0, .0, 'anton', 0.); xs = np.where(al.max(0) > .01)[0]; ys = np.where(al.max(1) > .01)[0]; m = int(st * .12) + 16
    x0, x1, y0, y1 = max(0, xs[0] - m), min(al.shape[1], xs[-1] + 1 + m), max(0, ys[0] - m), min(al.shape[0], ys[-1] + 1 + m); q = al[y0:y1, x0:x1]; sk = np.clip(bloed(q, max(3., st * .05)) * 1.1, 0, 1); return q, sk, (x1 - x0) / 2, bund - y0
def skr(T, o, x, y, st, k=1., al=1., sk=.62):
    """ordet o med midten i x og grundlinjen i y. k = hvor langt det er vendt frem (0-1)"""
    if al <= .003: return T
    q, g, bx, by = _ord(o, round(st, 1)); h, w = q.shape; x0, y0 = int(round(x - bx)), int(round(y - by)); a, b, c, d = max(0, x0), max(0, y0), min(KB, x0 + w), min(KH, y0 + h)
    if c <= a or d <= b: return T
    q, g = q[b - y0:d - y0, a - x0:c - x0], g[b - y0:d - y0, a - x0:c - x0]; r = np.clip((k * 1.16 - U_[a:c]) / .16, 0, 1).astype(f32)[None] if k < 1 else 1.
    U = T[b:d, a:c]; U[..., 0] = np.maximum(U[..., 0], q * r * al); U[..., 1] = np.maximum(U[..., 1], g * sk * al * min(1, k * 1.5)); return T
def linje(T, t, ord_, y, st, til=99., max=1010, mellem=.24, svag=.15, x=KB / 2, fra=None, falm=.16, sk=.62):
    """ord_ = [(ORD, tid)], ét ad gangen. Det naeste ord staar svagt. Linjen blaendes ned til 'til'"""
    fra = ord_[0][1] - .22 if fra is None else fra
    if t < fra or t > til + falm: return T
    B = [bredde(o, st) for o, _ in ord_]; b = sum(B) + st * mellem * (len(ord_) - 1)
    if b > max: st *= max / b; B = [q * max / b for q in B]; b = max
    ve = 1 - d_(t, til, til + falm); xx = x - b / 2
    for (o, t0), w in zip(ord_, B):
        k = d_(t, t0 - .05, t0 + .075); al = svag * d_(t, fra, fra + .12)
        if al > .01 and k < 1: skr(T, o, xx + w / 2, y, st, 1., al * (1 - k) * ve, .25)
        if k > 0: skr(T, o, xx + w / 2, y, st, k, ve, sk)
        xx += w + st * mellem
    return T
def nyt(): return np.zeros((KH, KB, 2), f32)

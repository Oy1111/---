"""Overgange, hvor noget fysisk sker (R1-R12). a = billedet nu, b = det næste, k = 0 til 1. Alle tager og giver (H, W, 3) uint8.

    a2 = overgange.OV['doer'](a, b, k)                         doer, skak, rul, persienne, riv, braend, splint, dug, vindue, pisk, hul, strik, blade, klap
    overgange.OV['hul'](a, b, k, xy=(540, 800))                zoomer ind gennem et punkt (øje, ring, bogstavet O)
    overgange.OV['vindue'](a, b, k, felt=(300, 700, 480, 360))  b ligger i et lille felt (skærm, ramme, rude) og vokser
Brug 5-9 billeder (0,17-0,30 s), læg midten på slaget, og brug ikke den samme to gange i træk."""
from faelles import *
import papirer
U8 = lambda a: np.clip(a, 0, 255).astype(np.uint8)
def _persp(a, dst, w, h):
    q = np.float32([[0, 0], [a.shape[1], 0], [a.shape[1], a.shape[0]], [0, a.shape[0]]]); M = cv2.getPerspectiveTransform(q, np.float32(dst)); return cv2.warpPerspective(a, M, (w, h), flags=cv2.INTER_LINEAR), cv2.warpPerspective(np.full(a.shape[:2], 255, np.uint8), M, (w, h), flags=cv2.INTER_LINEAR)
def _over(o, a, m, lys=1.): m = m.astype(np.float32)[..., None] / 255; return U8(o * (1 - m) + a * lys * m)
def doer(a, b, k):
    """a deles på midten og åbner som to døre ind mod b"""
    h, w = a.shape[:2]; v = math.radians(96 * blod(k)); d = 1500.; o = U8(b * (.35 + .65 * k)); hw = w // 2
    if v > 1.55: return b
    for sg in (0, 1):
        x = hw * math.cos(v); z = hw * math.sin(v); f = d / (d + z); X0 = 0 if sg == 0 else w; X1 = X0 + (x if sg == 0 else -x); X1 = w / 2 + (X1 - w / 2) * f; y0, y1 = h / 2 - h / 2 * f, h / 2 + h / 2 * f; q = a[:, :hw] if sg == 0 else a[:, hw:]; dst = [(X0, 0), (X1, y0), (X1, y1), (X0, h)] if sg == 0 else [(X1, y0), (X0, 0), (X0, h), (X1, y1)]; q, m = _persp(q, dst, w, h); o = _over(o, q, m, 1 - .55 * math.sin(v))
    return o
def klap(a, b, k):
    """a klapper ned bagover som en plade, og b står bag den"""
    h, w = a.shape[:2]; v = math.radians(92 * ind(k)); d = 1900.
    if v > 1.56: return b
    y, z = h * math.cos(v), h * math.sin(v); f = d / (d + z); q, m = _persp(a, [(w / 2 - w / 2 * f, h - (h - (h - y)) * f), (w / 2 + w / 2 * f, h - y * f), (w, h), (0, h)], w, h); return _over(U8(b * (.4 + .6 * k)), q, m, 1 - .6 * math.sin(v))
def skak(a, b, k, nx=6):
    """felterne vender sig ét for ét på skrå"""
    h, w = a.shape[:2]; o = a.copy(); s = w / nx; ny = int(math.ceil(h / s))
    for j in range(ny):
        for i in range(nx):
            q = kl((k * 1.7 - (i + j) / (nx + ny) * .62 - .30 * ((i + j) % 2)) / .78); 
            if q <= 0: continue
            x0, y0, x1, y1 = int(i * s), int(j * s), int((i + 1) * s), min(h, int((j + 1) * s))
            if q >= 1: o[y0:y1, x0:x1] = b[y0:y1, x0:x1]; continue
            f = abs(math.cos(math.pi * q)); bw = max(1, int((x1 - x0) * f)); src = (a if q < .5 else b)[y0:y1, x0:x1]; o[y0:y1, x0:x1] = U8(b[y0:y1, x0:x1] * .5); xx = x0 + (x1 - x0 - bw) // 2; o[y0:y1, xx:xx + bw] = U8(cv2.resize(src, (bw, y1 - y0), interpolation=cv2.INTER_AREA) * (.45 + .55 * f))
    return o
def rul(a, b, k):
    """rullegardin: a rulles op, og rullen kører med"""
    h, w = a.shape[:2]; y = int(h * (1 - blod(k))); o = b.copy(); r = int(46 + 44 * k); o[:max(0, y)] = a[h - y:h] if False else a[:max(0, y)]; y0 = y - r; yy = np.arange(max(0, y0), min(h, y + r))
    if len(yy) and 0 < k < 1:
        u = (yy - y) / r; v = np.arcsin(np.clip(u, -1, 1)) * r; sy = np.clip(y + v * 1.5 + 60, 0, h - 1).astype(int); l = (.35 + .75 * np.sqrt(np.clip(1 - (u + .30) ** 2, 0, 1)))[:, None, None]; o[yy] = U8((a[sy][:, ::1] * .55 + 95) * l)
        s0, s1 = min(h, y + r), min(h, y + r + 80); q = np.linspace(.45, 1, max(1, s1 - s0))[:, None, None]; o[s0:s1] = U8(o[s0:s1] * q[:s1 - s0])
    return o
def persienne(a, b, k, n=16):
    """lamellerne drejer, a på forsiden og b på bagsiden"""
    h, w = a.shape[:2]; o = np.zeros_like(a); s = h / n
    for i in range(n):
        q = kl((k * 1.35 - i / n * .35)); v = math.pi * blod(q); f = abs(math.cos(v)); y0, y1 = int(i * s), int((i + 1) * s); bh = max(1, int((y1 - y0) * f)); src = (a if v < math.pi / 2 else b)[y0:y1]; yy = y0 + (y1 - y0 - bh) // 2; l = .5 + .5 * f; q2 = U8(cv2.resize(src, (w, bh), interpolation=cv2.INTER_AREA) * l); o[yy:yy + bh] = q2; bh > 6 and f < .96 and o.__setitem__(np.s_[yy:yy + 2], U8(q2[:2] * 1.5 + 30))
    return o
@functools.lru_cache(4)
def _revne(h, w, seed): r = R_(seed); n = 60; q = np.cumsum(r.normal(0, 1, n)); q -= np.linspace(q[0], q[-1], n); q = q / np.abs(q).max() * 70; y = np.arange(h); return (np.interp(y, np.linspace(0, h, n), q) + cv2.GaussianBlur(r.normal(0, 1, (h, 1)), (1, 0 or 5), 1.4)[:, 0] * 9).astype(np.float32), (np.abs(cv2.GaussianBlur(r.normal(0, 1, (h, 1)), (1, 31), 8)[:, 0]) * 90 + 10).astype(np.float32)
def riv(a, b, k, seed=2):
    """billedet rives over som papir med hvid kant"""
    h, w = a.shape[:2]; r, br = _revne(h, w, seed); Y = np.arange(h, dtype=np.float32); mid = w / 2 + (Y - h / 2) * .16 + r; o = b.astype(np.float32); X = np.arange(w, dtype=np.float32)[None]; sp = blod(k) ** 1.4
    for sg in (-1, 1):
        vin = sg * 9 * sp; dx = sg * sp * w * .70; M = cv2.getRotationMatrix2D((0 if sg < 0 else w, h), -vin, 1); M[0, 2] += dx; m = ((X < mid[:, None]) if sg < 0 else (X > mid[:, None] + 0)).astype(np.uint8) * 255; hv = ((X < (mid + br)[:, None]) if sg < 0 else (X > (mid - 0 * br)[:, None])).astype(np.uint8) * 255; W_ = lambda z: cv2.warpAffine(z, M, (w, h), flags=cv2.INTER_LINEAR); m2 = W_(m); h2 = W_(hv); sk = cv2.blur(np.roll(h2, 14, 0), (41, 41)).astype(np.float32)[..., None] / 255 * .45; o = o * (1 - sk); q = h2.astype(np.float32)[..., None] / 255; o = o * (1 - q) + 243 * q; q = m2.astype(np.float32)[..., None] / 255; o = o * (1 - q) + W_(a) * q
    return U8(o)
def braend(a, b, k, t=0.): return U8(papirer.braend(a.astype(np.float32) / 255, b.astype(np.float32) / 255, k, t) * 255)
@functools.lru_cache(2)
def _skaar(h, w, seed, xy):
    r = R_(seed); P_ = [(xy[0] + q * math.cos(v), xy[1] + q * math.sin(v)) for q in (90, 230, 430, 700, 1050, 1500) for v in np.linspace(0, 6.28, 6 + q // 160, endpoint=False) + r.uniform(0, 1)]; P_ = [(min(w - 2, max(1, x + r.normal(0, 24))), min(h - 2, max(1, y + r.normal(0, 24)))) for x, y in P_] + [(1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2), xy, (1, h // 2), (w - 2, h // 2), (w // 2, 1), (w // 2, h - 2)]; S = cv2.Subdiv2D((0, 0, w, h)); [S.insert((float(x), float(y))) for x, y in P_]; return [q.reshape(3, 2) for q in S.getTriangleList() if (q >= 0).all() and (q[::2] <= w).all() and (q[1::2] <= h).all()]
def splint(a, b, k, xy=(540, 900), seed=4):
    """a er glas, der slås i stykker i punktet xy, og skårene falder"""
    h, w = a.shape[:2]; T = _skaar(h, w, seed, xy); S = skia.Surface(w, h); c = S.getCanvas(); I = lambda z: skia.Image.fromarray(np.ascontiguousarray(np.dstack([z, np.full(z.shape[:2], 255, np.uint8)])), colorType=skia.kRGBA_8888_ColorType); c.drawImage(I(b), 0, 0); A = I(a); r = R_(seed + 1)
    for q in T:
        m = q.mean(0); d = np.hypot(*(m - np.array(xy))) / 1500; u = max(0, k - d * .22) / (1 - .22); v = (m - np.array(xy)) / (np.hypot(*(m - np.array(xy))) + 40); rv, rz, f = r.uniform(-260, 260), r.uniform(-1.6, 1.6), r.uniform(.8, 1.3); dx, dy = v[0] * 620 * u * f, v[1] * 420 * u * f + 2500 * u * u * f
        c.save(); c.translate(m[0] + dx, m[1] + dy); c.rotate(rv * u); c.scale(max(.05, abs(math.cos(rz * u * 2))) * (1 + .35 * u), 1 + .35 * u); c.translate(-m[0], -m[1]); p = sti(*[tuple(map(float, z)) for z in q]); 
        c.save(); c.clipPath(p, doAntiAlias=True); c.drawImage(A, 0, 0); c.drawPath(p, P((1, 1, 1), .30 * abs(math.sin(rz * u * 5 + d * 9)) * min(1, u * 6))); c.restore(); c.drawPath(p, P((1, 1, 1), min(.75, k * 5), streg=2.4)); c.restore()
    return U8(til_np(S)[..., :3] * 255)
def _tw(w, h): return max(2, w // 8), max(2, h // 8)
def dug(a, b, k):
    """ruden dugger til i den første halvdel, og b er bag, når den klarer op"""
    h, w = a.shape[:2]; q = a if k < .5 else b; d = 1 - abs(2 * k - 1); l = cv2.resize(cv2.GaussianBlur(cv2.resize(q, _tw(w, h), interpolation=cv2.INTER_AREA), (0, 0), 1.2 + 6 * d), (w, h), interpolation=cv2.INTER_CUBIC); n = _nn(w, h); m = np.clip((d * 1.5 - n * .5) * 1.5, 0, 1)[..., None]; return U8(q * (1 - m) + (l * .62 + np.array([206, 214, 220]) * .38) * m)
@functools.lru_cache(2)
def _nn(w, h): return stoej(w, h, 5, 170, 3)
def vindue(a, b, k, felt=(300, 700, 480, 360)):
    """b ligger i et felt i a, og kameraet kører ind, til b fylder det hele"""
    h, w = a.shape[:2]; x, y, bw, bh = felt; u = blod(k); f0 = max(bw / w, bh / h); s = (1 / f0) ** u; f = f0 * s; cx, cy = x + bw / 2, y + bh / 2; tx, ty = lin(cx, w / 2, u), lin(cy, h / 2, u); o = cv2.warpAffine(a, np.float32([[s, 0, tx - cx * s], [0, s, ty - cy * s]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    q = cv2.warpAffine(b, np.float32([[f, 0, tx - w / 2 * f], [0, f, ty - h / 2 * f]]), (w, h), flags=cv2.INTER_AREA if f < .6 else cv2.INTER_LINEAR); cw, ch = min(f * w, lin(bw * s, w, u * u)), min(f * h, lin(bh * s, h, u * u)); X0, Y0, X1, Y1 = [int(round(v)) for v in (tx - cw / 2, ty - ch / 2, tx + cw / 2, ty + ch / 2)]; X0, Y0 = max(0, X0), max(0, Y0); o[Y0:Y1, X0:X1] = q[Y0:Y1, X0:X1]; return o
def pisk(a, b, k, ret=1):
    """kameraet svinger til siden så hurtigt, at alt bliver til streger"""
    h, w = a.shape[:2]; u = blod(k); f = 6 * k * (1 - k) * w / 5; n = int(max(1, f)) | 1; z = np.concatenate([a, b] if ret > 0 else [b, a], 1); x = int(u * w if ret > 0 else (1 - u) * w); g = cv2.copyMakeBorder(z, 0, 0, n, n, cv2.BORDER_REFLECT); return cv2.blur(g, (n, 1))[:, x + n:x + n + w]
def hul(a, b, k, xy=(540, 960), r0=26):
    """kameraet kører ind gennem et rundt hul i a, og b er inde i hullet"""
    h, w = a.shape[:2]; u = ind(k) if k < 1 else 1; s = lin(1, 46, u ** 1.6); tx, ty = lin(xy[0], w / 2, blod(k)), lin(xy[1], h / 2, blod(k)); o = cv2.warpAffine(a, np.float32([[s, 0, tx - xy[0] * s], [0, s, ty - xy[1] * s]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); R = r0 * s * min(1, k * 6); f = 1.25 - .25 * blod(k); q = cv2.warpAffine(b, np.float32([[f, 0, w / 2 - w / 2 * f], [0, f, h / 2 - h / 2 * f]]), (w, h)); m = np.zeros((h, w), np.uint8); cv2.circle(m, (int(tx), int(ty)), int(R), 255, -1, cv2.LINE_AA); sk = cv2.blur(m, (61, 61)); o = U8(o * (1 - .5 * sk[..., None] / 255)); return _over(o, q, m)
def strik(a, b, k):
    """b strikkes ind række for række nedefra og bliver så skarp"""
    from materialer import strik as S; h, w = a.shape[:2]; q = kl(k / .72); y = int(h * (1 - q)); s = S(b.astype(np.float32) / 255, 26, 19) * 255; u = kl((k - .72) / .28); s = s * (1 - u) + b * u; o = a.copy(); y = y // 19 * 19; X = (np.abs((np.arange(w) / 26 % 1) - .5) * 2 * 19).astype(int); Y = np.arange(h)[:, None]; m = (Y > y + 19 - X[None]) if q < 1 else np.ones((h, w), bool); o = np.where(m[..., None], s, o * np.clip(1 - np.exp(-((y - Y) / 26.) ** 2) * (Y < y + 19) * .45, 0, 1)[..., None]); return U8(o)
def blade(a, b, k, n=7, seed=3):
    """strimler af b skydes ind fra hver sin side som papir"""
    h, w = a.shape[:2]; o = a.astype(np.float32); s = h / n; r = R_(seed); f = r.permutation(n) / n
    for i in range(n):
        q = ud(kl((k - f[i] * .45) / .55)); 
        if q <= 0: continue
        y0, y1 = int(i * s), int((i + 1) * s); sg = 1 if i % 2 else -1; x = int(sg * w * (1 - q)); X0, X1 = max(0, x), min(w, w + x); 
        if X1 <= X0: continue
        yy = np.s_[max(0, y0):min(h, y1 + 26)]; q2 = np.zeros((yy.stop - yy.start, w), np.float32); q2[:, X0:X1] = .4; o[yy] *= (1 - cv2.blur(q2, (45, 45)))[..., None]; o[y0:y1, X0:X1] = b[y0:y1, X0 - x:X1 - x]
    return U8(o)
OV = dict(doer=doer, klap=klap, skak=skak, rul=rul, persienne=persienne, riv=riv, braend=braend, splint=splint, dug=dug, vindue=vindue, pisk=pisk, hul=hul, strik=strik, blade=blade)

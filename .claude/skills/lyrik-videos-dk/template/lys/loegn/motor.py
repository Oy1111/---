"""LØGNEDETEKTOREN: papiret kører op fra maskinen, tre penne skriver (HAM, HENDE, DIG), og en kam af fine nåle tegner fotos. Alt ligger i ét plan (px, som skærmen ved zoom 1).
Lyset er rigtige plader fra Blender (lampe, himmel, LØGN, SANDT, SPORT, COMFORT), papiret ganges på. ROD = mappen med ud/, mat/, font/."""
import os, sys, math, json, functools, numpy as np, cv2, skia
HER = os.path.dirname(os.path.abspath(__file__)); ROD = os.environ.get('ROD', HER); SKILL = os.environ.get('SKILL', '/home/user/---/.claude/skills/lyrik-videos-dk')
sys.path[:0] = [os.path.join(SKILL, 'template', 'lys'), os.path.join(SKILL, 'template', 'ting')]
import lys as Y
from lys import kl, d_, blod, ud, ind, mix, slag
f32 = np.float32; W, H, FPS, N = 1080, 1920, 30, 1642; DUR = N / FPS; P = DUR / 104; PH = 1200; NAAL = 1206; X0, Y0 = -90, -60; PX = (50, 1030)
cv2.setNumThreads(1)
BLAEK = (.020, .018, .020); ROED = (.64, .085, .016); PAPIR = f32((.86, .79, .64)); GRAA = (.30, .27, .22)
def hexf(c, a=1.): return skia.Color4f(*[float(v) ** (1 / 2.2) for v in c], a)          # lineær farve -> skia
def pnt(c=BLAEK, a=1., **k): p = skia.Paint(AntiAlias=True, **{q[0].upper() + q[1:]: v for q, v in k.items()}); p.setColor4f(hexf(c, a)); return p
LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); KUB = skia.SamplingOptions(skia.CubicResampler.Mitchell())
@functools.lru_cache(None)
def tf(n): f = {'skriv': os.path.join(ROD, 'font', 'special-elite.ttf')}.get(n) or os.path.join(Y.TTF, {'anton': 'anton', 'inter': 'inter-600', 'inter9': 'inter-900', 'barlow': 'barlow-condensed-800', 'tusch': 'permanent-marker-400', 'haand': 'caveat-700', 'mono': 'share-tech-mono-400'}[n] + '.ttf'); return skia.Typeface.MakeFromFile(f)
@functools.lru_cache(None)
def fnt(n, st): f = skia.Font(tf(n), st); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone); return f
def til_skia(a): return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType)
@functools.lru_cache(None)
def png(n):
    """mat/<n>.png (BGRA) -> skia-billede"""
    a = cv2.imread(os.path.join(ROD, 'mat', n + '.png'), -1); a = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA if a.shape[2] == 4 else cv2.COLOR_BGR2RGBA); a[..., :3] = (a[..., :3].astype(f32) * a[..., 3:] / 255 + .5).astype(np.uint8); return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
@functools.lru_cache(None)
def spor(n, farve=BLAEK):
    """mat/<n>.spor.png (dækning, 8 bit) som blæk i en farve"""
    a = cv2.imread(os.path.join(ROD, 'mat', n + '.spor.png'), 0); q = np.zeros((*a.shape, 4), np.uint8); q[..., 3] = a
    for i in range(3): q[..., i] = (a * (farve[i] ** (1 / 2.2))).astype(np.uint8)
    return til_skia(q).withDefaultMipmaps()
# ---------------------------------------------------------------- pladerne
def _npy(n): return np.load(os.path.join(ROD, 'ud', n + '.npy')).astype(f32)[..., :3]
@functools.lru_cache(None)
def plader():
    A, HU = {}, {}
    for k in ('lampe', 'himmel', 'logn', 'sandt', 'sport', 'comfort', 'skraa'):
        f = [q for q in ('alt_' + k, 'panel_' + k) if os.path.exists(os.path.join(ROD, 'ud', q + '.npy'))]
        if f: a = _npy(f[0]); A[k] = a if a.shape[1] == 630 else cv2.resize(a, (630, 1110), interpolation=cv2.INTER_LINEAR)
        if os.path.exists(os.path.join(ROD, 'ud', 'hus_%s.npy' % k)): q = _npy('hus_' + k); HU[k] = q if q.shape[1] == 1890 else cv2.resize(q, (1890, 1455), interpolation=cv2.INTER_CUBIC)
    if os.path.exists(os.path.join(ROD, 'ud', 'hus_maske.npy')): m = np.clip(_npy('hus_maske')[..., 0], 0, 1)
    else: m = np.zeros((1455, 1890), f32); m[int(100 * 1.5):] = 1
    K = {}
    for t in ('sport', 'comfort'):
        for l in ('lampe', 'himmel', t):
            f = 'knapper_%s_tryk_%s' % (l, t)
            if os.path.exists(os.path.join(ROD, 'ud', f + '.npy')): K[t, l] = _npy(f)
    for k in list(A):                                                    # lys uden en fin plade: brug den grove
        if k not in HU: HU[k] = cv2.resize(A[k][625:], (1890, 1455))
    a = A['lampe']; g = cv2.GaussianBlur(a[..., 1], (0, 0), 40); y = np.arange(1110); pap = g[:660, 70:560]; top = float(np.percentile(pap, 99)); f = np.power(np.maximum(g, .02) / top, -.55); f = f[..., None].astype(f32); A['lampe'] = a * f / top; hf = cv2.resize(f[625:], (1890, 1455))[..., None]; bl = np.clip((np.arange(1455) / 1.5 - 60) / 60, 0, 1)[:, None, None]; hf = hf * (1 - bl) + bl * 6.5; HU['lampe'] = HU['lampe'] * hf / top
    for t in ('sport', 'comfort'):
        if (t, 'lampe') in K: K[t, 'lampe'] = K[t, 'lampe'] * 6.5 / top
    return A, HU, m, K
@functools.lru_cache(None)
def papirtex():
    """papirets egne fibre som lys og skygge: 1200 x 980, går op i sig selv på langs"""
    n = cv2.imread(os.path.join(ROD, 'hent', 't', 'Paper004_nor.jpg')); n = cv2.resize(n, (1200, 1200), interpolation=cv2.INTER_AREA).astype(f32) / 127.5 - 1; g = n[..., 2] * .30 + n[..., 1] * .28; g -= g.mean(); g /= g.std(); q = np.random.default_rng(2).standard_normal((1200, 1200)).astype(f32); q = cv2.GaussianBlur(np.tile(q, (3, 1)), (0, 0), 26)[1200:2400]; q /= q.std(); return (1 + .035 * g + .018 * q)[:, 110:1090]
# ---------------------------------------------------------------- kameraet
def kamera(z=1., cx=540., cy=960., rul=0., vip=.0, sx=540., sy=960.):
    """planens punkt (cx,cy) ligger i skærmens (sx,sy). vip: toppen af papiret ligger længere væk (0-.2)"""
    a = math.radians(rul); c, s = math.cos(a) * z, math.sin(a) * z; M = np.array([[c, -s, -c * cx + s * cy], [s, c, -s * cx - c * cy], [0, 0, 1.]]); V = np.eye(3); V[2, 1] = -vip / 1000.; return np.array([[1, 0, sx], [0, 1, sy], [0, 0, 1.]]) @ V @ M
def _sm(M): return skia.Matrix.MakeAll(*[float(v) for v in M.ravel()])
def flade(w=W, h=H): return skia.Surface(np.zeros((h, w, 4), np.uint8), colorType=skia.kRGBA_8888_ColorType) if False else skia.Surface.MakeRasterN32Premul(w, h)
def ud_af(S): return S if isinstance(S, np.ndarray) else S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType) if False else S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
LUT = np.power(np.arange(256, dtype=f32) / 255, 2.2)
# ---------------------------------------------------------------- pennene
@functools.lru_cache(None)
def penbil(n, del_):
    r = []
    for l in ('lampe', 'himmel'):
        a = np.load(os.path.join(ROD, 'ud', 'pen_%s_%s_%s.npy' % (n, del_, l))).astype(f32); r.append(a)
    al = np.clip(r[0][..., 3], 0, 1); return r[0][..., :3], r[1][..., :3], al
def _aff(M, a, b, th, ox, oy, sk): c, s = math.cos(th), math.sin(th); L = np.array([[c / sk, -s / sk, a - c * ox + s * oy], [s / sk, c / sk, b - s * ox - c * oy], [0, 0, 1.]]); return M @ L
def laeg_pen(I, M, n, x, th, wl, wh, blik=1.):
    """slæden kører på skinnen, armen drejer. x = spidsens plads, th = armens drejning"""
    if not os.path.exists(os.path.join(ROD, 'ud', 'pen_%s_slaede_himmel.npy' % n)) or not os.path.exists(os.path.join(ROD, 'ud', 'pen_%s_arm_himmel.npy' % n)): return
    b = 155.; xs = x - b * math.sin(th); yo = NAAL + 165.
    for d, (ox, oy, an) in (('slaede', (90, 70, 0.)), ('arm', (60, 190, th))):
        A, B, al = penbil(n, d); sk = 2.
        G = _aff(M, xs, yo - 10 if d == 'arm' else yo, an, ox, oy - 10 if d == 'arm' else oy, sk); h, w = al.shape; q = np.array([[0, 0, 1], [w, 0, 1], [w, h, 1], [0, h, 1.]]) @ G.T; q = q[:, :2] / q[:, 2:]; x0, y0 = np.floor(q.min(0)).astype(int) - 2; x1, y1 = np.ceil(q.max(0)).astype(int) + 2; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if x1 <= x0 or y1 <= y0: continue
        T = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1.]]) @ G; s = (x1 - x0, y1 - y0); R = cv2.warpPerspective(np.dstack([A * wl + B * wh, al]), T, s, flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR); a = R[..., 3:]; U = I[y0:y1, x0:x1]; U[:] = U * (1 - a) + R[..., :3]
def pen_skygge(c, x, th):
    """skyggen af pennen på papiret (lampen står oppe til venstre)"""
    b = 155.; xs = x - b * math.sin(th); yo = NAAL + 155.; c.save(); c.translate(xs + 26, yo + 20); c.rotate(math.degrees(th)); p = skia.Paint(AntiAlias=True, Color=0x90000000, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)); c.drawRect(skia.Rect(-8, -118, 8, 20), p); c.restore()
    p = skia.Paint(AntiAlias=True, Color=0xA0000000, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3)); q = skia.Path(); q.moveTo(x, NAAL); q.lineTo(x + 20 - 5, NAAL + 44); q.lineTo(x + 20 + 9, NAAL + 44); q.close(); c.drawPath(q, p)
# ---------------------------------------------------------------- et færdigt billede
@functools.lru_cache(2)
def _plan(): y, x = np.mgrid[0:1110, 0:630].astype(f32); return x * 2 + X0 + 1, y * 2 + Y0 + 1
def lampekegle(x, y, r, bl=.55, bund=.05):
    """lampens lyskegle i planet: fuldt lys til bl*r, og så blødt ned til bund"""
    X, Yy = _plan(); d = np.hypot(X - x, (Yy - y) * .92) / r; k = np.clip((d - bl) / (1.25 - bl), 0, 1); return bund + (1 - bund) * (1 - k * k * (3 - 2 * k))
def saml(M, S, lag, ting, skyg, L, penne, t, relief=None, huller=None, papirskift=None, **fk):
    """M: kamera. lag: skia-flade med blæk (gennemsigtig). ting: flade med de ting, der ligger på papiret. skyg: flade med skygger (alfa). L: dict med lysets styrker + 'kegle' (x,y,r).
    penne: [(navn, x, vinkel)]"""
    A, HU, m, KN = plader(); kg = lampekegle(*L.get('kegle', (430, 470, 820)))[..., None]
    E = A['lampe'] * (L.get('lampe', 1.) * kg) + A['himmel'] * L.get('himmel', .06); h2 = HU['lampe'] * (L.get('lampe', 1.) * cv2.resize(kg[625:], (1890, 1455))[..., None]) + HU['himmel'] * L.get('himmel', .06)
    if L.get('skraa', 0) and 'skraa' in A: E = E + A['skraa'] * L['skraa']; h2 = h2 + HU['skraa'] * L['skraa']
    for k in ('logn', 'sandt', 'sport', 'comfort'):
        v = L.get(k, 0)
        if v > 0: E = E + A.get(k, 0) * v * L.get('glod_' + k, 1.); h2 = h2 + HU.get(k, 0) * v
    if L.get('rum'): E = E + f32(L['rum']); h2 = h2 + f32(L['rum']) * .04 * (1 + 30 * 0)
    if L.get('tryk'):
        t_ = L['tryk']; q = KN.get((t_, 'lampe'))
        if q is not None: q = q * L.get('lampe', 1.) * float(kg[800, 315, 0]) + KN[t_, 'himmel'] * L.get('himmel', .06) + KN[t_, t_] * L.get(t_, 0); y0, x0 = int((1470 - 1190) * 1.5), int((270 + 90) * 1.5); h2 = h2.copy(); h2[y0:y0 + q.shape[0], x0:x0 + q.shape[1]] = q
    if L.get('skilt', 1.) < 1:                                                 # navneskiltet slukkes, når kameraet er tæt på knapperne: ellers løber det ind i vandmærket
        y0, y1, x0, x1 = int((1700 - 1190) * 1.5), int((1752 - 1190) * 1.5), int((410 + 90) * 1.5), int((670 + 90) * 1.5); h2 = h2.copy(); U = h2[y0:y1, x0:x1]; u = np.minimum(U, np.median(U, (0, 1)) * 1.15); h2[y0:y1, x0:x1] = u + (U - u) * L['skilt']
    G1 = M @ np.array([[2., 0, X0 + .5], [0, 2., Y0 + .5], [0, 0, 1]]); E = cv2.warpPerspective(E, G1, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    G2 = M @ np.array([[1 / 1.5, 0, X0], [0, 1 / 1.5, 1190.], [0, 0, 1]]); F = cv2.warpPerspective(np.dstack([h2, m]), G2, (W, H), flags=cv2.INTER_LINEAR); IN = cv2.warpPerspective(np.pad(np.ones((1435, 1890), f32), ((20, 0), (0, 0))), G2, (W, H), flags=cv2.INTER_LINEAR); MH = F[..., 3]
    E = E * (1 - IN[..., None]) + F[..., :3] * IN[..., None]                     # lyset på papiret, også kammens skygge
    # papiret
    T_ = np.roll(papirtex(), -int(round(S)) % 1200, 0); tx = np.vstack([T_, T_[:120]]); fr = 0.; G3 = M @ np.array([[1, 0, 50.], [0, 1, -60. + (round(S) - S)], [0, 0, 1]]); tx = np.roll(tx[:1200], 60, 0); tx = np.vstack([tx, tx[:140]]); TX = cv2.warpPerspective(tx, G3, (W, H), flags=cv2.INTER_LINEAR, borderValue=0); pm = cv2.warpPerspective(np.full((2 * 670, 980), 1., f32), G3, (W, H), flags=cv2.INTER_LINEAR) * (1 - MH)
    B = lag if isinstance(lag, np.ndarray) else ud_af(lag).astype(f32) / 255; a = B[..., 3]; al = PAPIR * TX[..., None]
    col = np.power(np.clip(B[..., :3] / np.maximum(a, 1e-3)[..., None], 0, 1), 2.2); ak = np.clip(a * (.985 + .75 * (TX - 1.0)), 0, 1)[..., None]; al = al * (1 - ak) + col * ak
    g = cv2.GaussianBlur(a, (0, 0), 1.3); gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3); tr = 1 - .16 * np.clip(gx * .7 + gy * .7, -.8, .8)                                   # trykket i papiret
    if relief is not None: r = ud_af(relief)[..., 3].astype(f32) / 255; r = cv2.GaussianBlur(r, (0, 0), 2.2); gx, gy = cv2.Sobel(r, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(r, cv2.CV_32F, 0, 1, ksize=3); tr = tr * np.clip(1 + fk.pop('relief_k', 1.6) * (gx * .85 + gy * .5), .12, 2.2)
    q = E / .8; sk = None
    if skyg is not None: sk = 1 - .82 * ud_af(skyg)[..., 3].astype(f32)[..., None] / 255
    I = q * al * tr[..., None]
    if huller is not None:
        h_ = ud_af(huller).astype(f32) / 255; ha = h_[..., 3:]; I = I * (1 - ha) + ha * np.power(np.clip(h_[..., :3] / np.maximum(ha, 1e-3), 0, 1), 2.2) * L.get('bag', 1.)
    if sk is not None: I = I * sk
    J = E if sk is None else E * (.25 + .75 * sk); I = J * (1 - pm[..., None]) + I * pm[..., None]
    if ting is not None:
        tt = ud_af(ting).astype(f32) / 255; ta = tt[..., 3:] * (1 - MH[..., None]); I = I * (1 - ta) + np.power(np.clip(tt[..., :3] / np.maximum(tt[..., 3:], 1e-3), 0, 1), 2.2) * ta * q * .96
    I = I * (1 - MH[..., None]) + F[..., :3] * MH[..., None]
    for n, x, th in penne:
        px = kl((x + 90) / 1260); w_ = float(kg[int((NAAL + 100 + 60) / 2), int(px * 629), 0]); laeg_pen(I, M, n, x, th, L.get('lampe', 1.) * w_ * 1.05, L.get('himmel', .06) + .5 * L.get('logn', 0) * .3)
    return I

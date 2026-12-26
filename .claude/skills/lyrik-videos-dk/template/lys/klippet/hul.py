"""KLIPPET UD: papirfotos med huller i. Alt er sort-hvide print, og gennem hullerne ses et andet foto i farver, som ligger et stykke bagved.

    P = Print(foto, udsnit)                 et foto paa hele skaermen (lidt stoerre, saa kameraet kan koere)
    h = hul(P, polygon eller maske)         et saksehul: kantet omrids, hvid papirkant, og stykket, der falder ud
    V = Visning(t); V.bag(...); V.print(P, huller); V.stykke(...); I = V.faerdig()

Alle koordinater er skaermens: 1080 x 1920. Printet er MARG stoerre til alle sider."""
import os, sys, math, functools, json, numpy as np, cv2
HER = os.path.dirname(os.path.abspath(__file__)); ROD = os.environ.get('ROD', os.path.dirname(HER))
SKILL = os.environ.get('SKILL', os.path.abspath(HER + '/../../..'))
sys.path[:0] = [SKILL + '/template/lys', SKILL + '/template/ting', HER]
import lys
from lys import W, H, FPS, f32, kl, d_, blod, ud, ind, mix, bloed, lin, srgb
cv2.setNumThreads(1)
MARG = 150; BW, BH = W + 2 * MARG, H + 2 * MARG
LUT = np.power(np.arange(256) / 255., 2.2).astype(f32)
RAV = (1., .62, .20)                                  # den ene accentfarve, taget fra musikvideoens lamper
l8 = lambda I: LUT[I]                                  # uint8 -> lineaert lys
def m3(*A): return functools.reduce(np.matmul, A)
def flyt(x, y): return np.float64([[1, 0, x], [0, 1, y], [0, 0, 1]])
def skal(s, sy=None): return np.float64([[s, 0, 0], [0, s if sy is None else sy, 0], [0, 0, 1]])
def drej(g): a = math.radians(g); c, s = math.cos(a), math.sin(a); return np.float64([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def rum(rx, ry, rz, f=2400.):
    """drejning i rummet om (0, 0) set med perspektiv: 3x3"""
    rx, ry, rz = map(math.radians, (rx, ry, rz)); cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    R = np.float64([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.float64([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.float64([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    return np.float64([[R[0, 0], R[0, 1], 0], [R[1, 0], R[1, 1], 0], [R[2, 0] / f, R[2, 1] / f, 1]]), R[2, 2]
# ---------------------------------------------------------------- fotos
@functools.lru_cache(64)
def laes(f): I = cv2.imread(f if os.path.exists(f) else f'{ROD}/{f}'); assert I is not None, f; return I[..., ::-1].copy()
def udsnit(I, cx, cy, b, w=BW, h=BH, rot=0., spejl=False):
    """udsnit af et foto: (cx, cy) er midten (0-1), b er bredden af SKAERMEN i fotoets bredder. Kanterne spejles, saa der altid er billede"""
    hh, ww = I.shape[:2]; z = b * ww / W; q = z
    if q > 1.6: k = 1 / (q / 1.3); I = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); hh, ww = I.shape[:2]; z = b * ww / W
    M = m3(flyt(w / 2, h / 2), drej(rot), skal(-1 / z if spejl else 1 / z, 1 / z), flyt(-cx * ww, -cy * hh)); return cv2.warpAffine(I, M[:2], (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
@functools.lru_cache(4)
def _papirkorn(): r = np.random.default_rng(3); g = r.standard_normal((BH, BW)).astype(f32); return .75 * cv2.GaussianBlur(g, (0, 0), .9) * 2.2 + .25 * cv2.GaussianBlur(g[::-1], (0, 0), 2.4) * 5
def sorthvid(I, lys_=1., kontrast=1.12, sort=.02, tone=(1.02, 1., .95), top=.0, korn=4.):
    """selve printet: sort-hvidt med selen-varme lys, korn i filmen, og en moerkere top, hvor teksten skal staa. Resultat: uint8"""
    g = I.astype(f32) @ f32((.34, .50, .16)) / 255.; g = np.clip((g - .5) * kontrast + .5, 0, 1); g = np.power(g, 1.22) * .92 * lys_; g = g - .22 * np.clip(g - .55, 0, 1) ** 1.2; g = sort + g * (1 - sort)
    if top: y = np.linspace(0, 1, g.shape[0], dtype=f32); g *= (1 - top * np.clip(1 - (y - .30) / .22, 0, 1) ** 1)[:, None]
    k = np.tile(_papirkorn(), (1 + g.shape[0] // BH, 1 + g.shape[1] // BW))[:g.shape[0], :g.shape[1]]; g = g + k * korn / 255. * (.35 + np.sqrt(np.clip(g, 0, 1)) * (1.1 - g)); return np.clip(g[..., None] * f32(tone) * 255 + .5, 0, 255).astype(np.uint8)
def farve(I, varm=.0, maet=1., lys_=1.):
    """farvefotoet bagved, trukket mod musikvideoens rav"""
    x = I.astype(f32) / 255.; g = (x @ f32((.3, .59, .11)))[..., None]; x = g + (x - g) * maet; x = x * (1 - varm) + (g ** .92 * f32((1.16, .80, .42)) + (1 - g) * g * f32((.10, .0, -.02))) * varm; return np.clip(x * lys_ * 255 + .5, 0, 255).astype(np.uint8)
# ---------------------------------------------------------------- saksen
def saks(mask, eps=5.5, ud_=0, stoerst=1):
    """en maske bliver til det, en saks kan klippe: et kantet omrids. ud_ = pixels udenom. Giver (maske 0-1 float, liste af omrids)"""
    m = (mask > .5).astype(np.uint8)
    if ud_: k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * abs(ud_) + 1,) * 2); m = cv2.dilate(m, k) if ud_ > 0 else cv2.erode(m, k)
    m = (cv2.GaussianBlur(m.astype(f32), (0, 0), 5) > .5).astype(np.uint8); C, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); C = sorted(C, key=cv2.contourArea, reverse=True)[:stoerst]; C = [cv2.approxPolyDP(c, eps, True)[:, 0] for c in C if cv2.contourArea(c) > 400]
    return poly(C, mask.shape), C
def poly(C, form):
    q = np.zeros((form[0], form[1]), np.uint8); cv2.fillPoly(q, [np.int32(np.round(np.float64(c) * 16)) for c in C], 255, cv2.LINE_AA, 4); return q.astype(f32) / 255
def oval(cx, cy, a, b, n=22, rot=0., seed=1, rys=.02):
    r = np.random.default_rng(seed); u = np.linspace(0, 2 * np.pi, n, endpoint=False); k = 1 + r.normal(0, rys, n); x, y = a * k * np.cos(u), b * k * np.sin(u); g = math.radians(rot); return np.float64(np.c_[cx + x * math.cos(g) - y * math.sin(g), cy + x * math.sin(g) + y * math.cos(g)])
class Hul:
    """et hul i et print. m = masken (hele printet, 0-1), C = omridset, kasse = der, hvor stykket ligger"""
    def __init__(s, C, form=(BH, BW)):
        s.C = [np.float64(c) for c in C]; s.m = poly(s.C, form); A = np.concatenate(s.C); x0, y0 = np.maximum(A.min(0) - 6, 0).astype(int); x1, y1 = np.minimum(A.max(0) + 7, (form[1], form[0])).astype(int); s.kasse = (x0, y0, x1, y1); s.mid = ((x0 + x1) / 2, (y0 + y1) / 2); s._i = {}
    def inde(s, n):
        if n not in s._i: s._i[n] = cv2.erode(s.m, np.ones((n, n), f32))
        return s._i[n]
def snit(C, k, form, bred=5):
    """saksens spor: den foerste del k (0-1) af omridset som en tynd aaben revne"""
    q = np.zeros(form, np.uint8)
    if k <= 0: return q.astype(f32), None
    sp = None
    for c in C:
        P = np.r_[c, c[:1]]; L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = L[-1] * min(k, 1); i = int(np.searchsorted(L, n)); u = P[:max(1, i)]; j = min(i, len(P) - 1); s0 = L[j - 1] if j else 0
        if j: a = (n - s0) / max(1e-6, L[j] - s0); e = P[j - 1] + (P[j] - P[j - 1]) * min(1, a); u = np.r_[P[:j], e[None]]; sp = (e, P[j] - P[j - 1])
        cv2.polylines(q, [np.int32(np.round(u * 16))], False, 255, bred, cv2.LINE_AA, 4)
    return q.astype(f32) / 255, sp
# ---------------------------------------------------------------- papirets overflade
@functools.lru_cache(2)
def _blank():
    """fingeraftryk, fnug og ridser paa det blanke papir (0-1), kun synligt der, hvor lampen spejler sig"""
    r = np.random.default_rng(12); q = np.zeros((BH, BW), np.uint8)
    for _ in range(110): x, y = r.integers(0, BW), r.integers(0, BH); L = r.uniform(30, 260); a = r.normal(1.2, .5); cv2.line(q, (int(x), int(y)), (int(x + L * math.cos(a)), int(y + L * math.sin(a))), int(r.integers(40, 150)), 1, cv2.LINE_AA)
    for _ in range(420): x, y = r.integers(0, BW), r.integers(0, BH); cv2.circle(q, (int(x), int(y)), int(r.integers(1, 3)), int(r.integers(90, 240)), -1, cv2.LINE_AA)
    q = q.astype(f32) / 255; Y, X = np.mgrid[0:BH, 0:BW].astype(f32)
    for cx, cy, g, st in ((300, 1720, .5, 90), (1130, 620, -.4, 84), (930, 1960, .2, 88), (260, 640, 1.1, 80)):
        u, v = (X - cx) * math.cos(g) + (Y - cy) * math.sin(g), -(X - cx) * math.sin(g) + (Y - cy) * math.cos(g); d = np.hypot(u / .72, v); ring = .5 + .5 * np.sin(np.hypot(u, v * .8 + 26) * .95 + 2.2 * np.sin(v * .03 + 1)); q += np.clip(1 - d / st, 0, 1) ** .6 * (ring > .52) * .42
    return cv2.GaussianBlur(np.clip(q, 0, 1), (0, 0), .7)
@functools.lru_cache(2)
def _bule(): return lys.stoej(BW, BH, 760, 5, 2) * 2 - 1, lys.stoej(BW, BH, 620, 9, 2) * 2 - 1
@functools.lru_cache(2)
def _XY(): Y, X = np.mgrid[0:H, 0:W].astype(f32); return X, Y
@functools.lru_cache(4)
def bagside():
    """bagsiden af fotopapiret med Fujifilms tryk"""
    import skia; S = skia.Surface(BW, BH); c = S.getCanvas(); c.clear(0xFFF0EDE6); f = skia.Font(lys._tf('inter-600'), 25); p = skia.Paint(AntiAlias=True, Color=0xFF9DA2A6); c.rotate(-24)
    for i in range(-10, 46):
        for j in range(-8, 9): c.drawString('FUJIFILM', j * 330 + (i % 2) * 165, i * 74, f, p); c.drawString('Fujicolor Crystal Archive Paper', j * 330 + (i % 2) * 165 + 0, i * 74 + 22, skia.Font(lys._tf('inter-600'), 13), p)
    return S.toarray()[..., :3][..., ::-1].copy()
# ---------------------------------------------------------------- kameraet og lampen
class Kam:
    """zoom, x, y, drejning. Lag laengere vaek (dyb i pixels) flytter sig mindre"""
    def __init__(s, z=1., x=0., y=0., rot=0.): s.z, s.x, s.y, s.rot = z, x, y, rot
    def M(s, dyb=0., w=BW, h=BH): k = 2200. / (2200. + dyb); return m3(flyt(W / 2, H / 2), drej(s.rot), skal(1 + (s.z - 1) * k), flyt(-s.x * k, -s.y * k), flyt(-w / 2, -h / 2))
class Lampe:
    """hvor lyset kommer fra: (x, y) paa skaermen, styrke og farve. Skyggen falder den modsatte vej"""
    def __init__(s, x=230, y=170, styrke=1., rav=.0): s.x, s.y, s.k, s.rav = x, y, styrke, rav
    def retning(s): dx, dy = W / 2 - s.x, H * .55 - s.y; n = math.hypot(dx, dy) + 1e-6; return dx / n, dy / n
    def felt(s, r=1500., bund=.26):
        X, Y = _XY(); d = ((X - s.x) ** 2 + (Y - s.y) ** 2) / (r * r); return (bund + (1.16 - bund) / (1 + d * 1.25)) * s.k
class Visning:
    """bygger ét billede bagfra. L er lineaert lys (H, W, 3)"""
    def __init__(s, t, kam=None, lampe=None): s.t, s.kam, s.la = t, kam or Kam(), lampe or Lampe(); s.neutral = 0.; s.L = np.ones((H, W, 3), f32) * f32((.95, .52, .14)); s.F = s.la.felt(); s.glod, s.dyb = .5, 200.
    def bag(s, I, dyb=260., M=None, lys_=1., glod=0., slor=1.0, rav=.18):
        """farvefotoet bag hullerne (uint8). glod = lyset, der kommer indefra. Skyggen fra papiret laegges paa, naar printet kommer"""
        h, w = I.shape[:2]; A = s.kam.M(dyb, w, h) @ (np.eye(3) if M is None else flyt(w / 2, h / 2) @ M @ flyt(-w / 2, -h / 2)); q = cv2.warpPerspective(I, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); q = cv2.GaussianBlur(q, (0, 0), slor) if slor else q
        s.L = l8(q) * f32((1 + .34 * rav, 1., 1 - .45 * rav)) * lys_; s.dyb = dyb; s.glod = glod; return s
    def lag(s, I, a, M=None, dyb=140., lys_=1., skygge=.55):
        """en klippet ting inde i hullet (uint8 rgb og alfa 0-1), mellem baggrunden og papiret"""
        h, w = I.shape[:2]; A = s.kam.M(dyb, BW, BH) @ (np.eye(3) if M is None else M); al = cv2.warpPerspective(a.astype(f32), A, (W, H)); q = l8(cv2.warpPerspective(I, A, (W, H)))
        if skygge: s.L *= lys.skygge_af(al, 20, 30, 16, skygge)[..., None]
        s.L = s.L * (1 - al[..., None]) + q * al[..., None] * lys_; return s
    def print(s, I, hul=None, M=None, dyb=0., spejl=1., kant=3.2, dybskygge=1., lysi=0., rav_kant=.0):
        """papirfotoet I (uint8, BW x BH) oven paa det, der er. hul = 0-1 maske (1 = vaek)"""
        h_, w_ = I.shape[:2]; A = s.kam.M(dyb, w_, h_) @ (np.eye(3) if M is None else flyt(w_ / 2, h_ / 2) @ M @ flyt(-w_ / 2, -h_ / 2)); fuld = M is None; q = cv2.warpPerspective(I, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT if fuld else cv2.BORDER_CONSTANT); dx, dy = s.la.retning()
        P = np.ones((H, W), f32) if fuld else cv2.warpPerspective(np.ones((h_, w_), f32), A, (W, H))
        if hul is not None: P = P * (1 - cv2.warpPerspective(hul, A, (W, H)))
        aaben = P.min() < .99
        if aaben:                                                                                                                                                                                                        # skyggen, papiret kaster ned i hullet
            d = getattr(s, 'dyb', 200.) * .16 * dybskygge; S = lys.skygge_af(P, dx * d, dy * d, 7 + d * .10, .74) * lys.skygge_af(P, dx * d * 2.1, dy * d * 2.1, 40, .44); s.L *= (1 + (S * (.62 + .5 * s.F) - 1) * (1 - getattr(s, 'neutral', 0.)))[..., None]
            if s.glod: s.L += s.glod * bloed(1 - P, 60)[..., None] * f32((1., .60, .20)) * .16
        Fr = l8(q) * s.F[..., None] * f32((1 + .05 * s.la.rav, 1., 1 - .10 * s.la.rav))
        if spejl:                                                                                                                                                                                                       # blankt papir: lampen spejler sig i bulerne, og der ses fingeraftryk
            bx, by = _bule(); y0, x0 = MARG, MARG; X, Y = _XY(); u = (X - s.la.x) * .92 + (Y - s.la.y) * .38 + 330 * bx[y0:y0 + H, x0:x0 + W] + 60 * math.sin(s.t * .9); v = -(X - s.la.x) * .38 + (Y - s.la.y) * .92 + 260 * by[y0:y0 + H, x0:x0 + W]; g = np.exp(-(u / 300) ** 2 - (v / 620) ** 2) * .16 + np.exp(-((u - 760) / 120) ** 2) * .030; Fr += (g * (1 + 1.6 * _blank()[y0:y0 + H, x0:x0 + W]) * spejl * s.la.k)[..., None]
        if aaben and kant:                                                                                                                                                                                              # papirets tykkelse: en hvid, lys kant paa den side, lampen rammer
            a = cv2.warpAffine(P, f32([[1, 0, dx * kant], [0, 1, dy * kant]]), (W, H), borderMode=cv2.BORDER_REPLICATE); b = cv2.warpAffine(P, f32([[1, 0, -dx * kant], [0, 1, -dy * kant]]), (W, H), borderMode=cv2.BORDER_REPLICATE); lysk = np.clip(P - b, 0, 1); morkk = np.clip(P - a, 0, 1); Fr = Fr * (1 - .35 * morkk[..., None]) + (lysk * .85 * (.35 + .65 * s.F))[..., None] * f32((1., .97, .90))
            if rav_kant or s.glod: Fr += (np.clip(bloed(1 - P, 26) * P, 0, 1) * (.30 * s.glod + rav_kant))[..., None] * f32(RAV)                                                                                         # lyset indefra smitter af paa papiret
        if not fuld: s.L *= lys.skygge_af(P, dx * 26, dy * 26, 16, .6)[..., None]
        s.L = s.L * (1 - P[..., None]) + Fr * P[..., None]; s.P = P; return s
    def stykke(s, I, h, x=0., y=0., rx=0., ry=0., rz=0., hoejde=0., sk=1., lys_=1., hvid=5, slor=0., om=None, skygge=.66, farvet=False):
        """et stykke papir klippet ud af printet I langs hullet h: flyttet, drejet i rummet (om = haengslet, ellers midten) og loeftet (hoejde i pixels over fladen). Bagsiden er hvidt fotopapir"""
        cx, cy = om or h.mid; R, nz = rum(rx, ry, rz); z = sk * (1 + hoejde / 2200.); hh_, ww_ = I.shape[:2]; A = s.kam.M(0, ww_, hh_) @ flyt(cx + x, cy + y) @ R @ skal(z) @ flyt(-cx, -cy); dx, dy = s.la.retning(); d = 10 + hoejde * .34; bl = 5 + hoejde * .085
        k0, k1, k2, k3 = h.kasse; q = A @ np.float64([[k0, k2, k2, k0], [k1, k1, k3, k3], [1, 1, 1, 1]]); q = q[:2] / np.maximum(q[2], .05); m = 3 * bl + 8 + slor; x0, y0 = max(0, int(q[0].min() - m + min(0, dx * d))), max(0, int(q[1].min() - m + min(0, dy * d))); x1, y1 = min(W, int(q[0].max() + m + max(0, dx * d))), min(H, int(q[1].max() + m + max(0, dy * d)))
        if x1 - x0 < 4 or y1 - y0 < 4: return s
        A = flyt(-x0, -y0) @ A; g = (x1 - x0, y1 - y0); a = cv2.warpPerspective(h.m, A, g); q = l8(cv2.warpPerspective(I if nz > 0 else (bagside() if hh_ == BH and ww_ == BW else cv2.resize(bagside(), (ww_, hh_))), A, g, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))
        if hvid: hv = 1 - cv2.warpPerspective(h.inde(hvid), A, g); q = q * (1 - hv[..., None]) + hv[..., None] * f32((.80, .78, .73))
        glans = max(0., math.cos(math.radians(rx * 1.3 + 18)) * math.cos(math.radians(ry * 1.3 - 14))) ** 14 * .035; lf = .46 + .55 * abs(nz) ** 1.2; U = s.L[y0:y1, x0:x1]; F = s.F[y0:y1, x0:x1]
        U *= (1 - (skygge / (1 + hoejde / 900)) * cv2.GaussianBlur(cv2.warpAffine(a, f32([[1, 0, dx * d], [0, 1, dy * d]]), g), (0, 0), max(1., bl)))[..., None]
        if slor > 1: n = int(slor) | 1; a = cv2.blur(a, (1, n)); q = cv2.blur(q, (1, n))
        U[:] = U * (1 - a[..., None]) + (q * (F * lf * lys_)[..., None] + glans * s.la.k) * a[..., None]; return s
    def ting(s, I, a, M, hoejde=30., lys_=1., skygge=.6, rav=0.):
        """en loes ting oven paa papiret (uint8 rgb, alfa 0-1). M = fra tingens pixels til skaermen"""
        A = s.kam.M() @ flyt(MARG, MARG) @ M; al = cv2.warpPerspective(a.astype(f32), A, (W, H), flags=cv2.INTER_LINEAR); q = l8(cv2.warpPerspective(I, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)); dx, dy = s.la.retning()
        if skygge: d = 6 + hoejde * .5; s.L *= (lys.skygge_af(al, dx * d, dy * d, 4 + hoejde * .16, skygge) * lys.skygge_af(al, dx * d * 2.4, dy * d * 2.4, 26 + hoejde * .3, skygge * .5))[..., None]
        s.L = s.L * (1 - al[..., None]) + q * (s.F * lys_)[..., None] * al[..., None]; return s
    def faerdig(s, eks=1.10, vig=.85, korn=.052, gloed=.10):
        # skriften staar altid i den oeverste tredjedel: lyset daempes selv, saa creme kan laeses paa hvide billeder
        u = s.L[190:660, 60:1020]; g = float(np.percentile(u @ f32((.3, .59, .11)), 72)); k = min(1., .125 / max(g, 1e-4))
        if k < 1: Y = _XY()[1][:, :1]; s.L = s.L * (1 - (1 - k) * np.clip((760 - Y) / 330, 0, 1) ** .8)[..., None]
        return lys.fremkald(s.L, s.t, eks=eks, vig=vig, korn=korn, gloed=gloed, sort=.014)

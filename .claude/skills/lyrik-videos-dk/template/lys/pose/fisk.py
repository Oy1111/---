"""GULDFISKEN: et rigtigt foto (iNaturalist 347270084, CC0) klippet fri, rettet op og gjort levende som et baand, der bugter sig i dybden.
    klip(ROD)                    laver fisk.npz (krop, brystfinne) i arbejdsmappen, kun foerste gang
    F = Fisk(ROD, 'roed')        'roed' | 'hvid' (samme fisk som perlehvid med roede pletter)
    q = F.tegn(L, t, yaw)        -> premultipliceret RGBA (lineaert), fisken i midten, L = laengde i px, snuden mod hoejre ved yaw = 0, mod venstre ved yaw = pi"""
import os, math, numpy as np, cv2, numba as nb
f32 = np.float32
KROP = [(1558,225),(1552,290),(1535,318),(1520,305),(1490,312),(1440,325),(1390,335),(1345,362),(1300,382),(1235,398),(1180,436),(1100,487),(1015,527),(970,540),(900,550),(800,567),(720,567),(658,573),(640,610),(600,650),(560,700),(515,741),(522,690),(500,650),(468,600),(500,565),(440,597),(420,630),(390,690),(340,755),(300,800),(240,855),(172,862),(210,800),(222,740),(228,680),(215,655),(130,662),(60,666),(30,675),(60,620),(110,570),(200,512),(295,455),(400,405),(430,350),(480,300),(530,255),(580,185),(650,145),(730,110),(820,92),(900,85),(1000,60),(1090,52),(1180,65),(1290,85),(1380,110),(1430,150),(1500,180),(1535,195)]
FINNE = [(1108,392),(1150,402),(1170,440),(1186,472),(1215,492),(1243,530),(1264,575),(1283,639),(1262,634),(1225,606),(1195,560),(1176,512),(1160,462),(1132,424)]
FINGER = [(1240,392),(1200,398),(1165,405),(1100,400),(1030,418),(975,468),(950,560),(1100,520),(1185,460)]
def klip(ROD, foto=None):
    ud = f'{ROD}/fisk.npz'
    if os.path.exists(ud): return ud
    a = cv2.imread(foto or f'{ROD}/fo/g23.jpg')[330:1230, 120:1760]; h, w = a.shape[:2]
    def poly(P, bl=0):
        m = np.zeros((h * 4, w * 4), np.uint8); cv2.fillPoly(m, [np.int32(np.array(P) * 4)], 255); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(f32) / 255; return cv2.GaussianBlur(m, (0, 0), bl) if bl else m
    hsv = cv2.cvtColor(cv2.GaussianBlur(a, (0, 0), 1.2), cv2.COLOR_BGR2HSV).astype(f32); B, G, R = [cv2.GaussianBlur(a, (0, 0), 1.).astype(f32)[..., i] for i in range(3)]
    orange = np.clip((R - .72 * G - .55 * B - 26) / 34, 0, 1) * np.clip((hsv[..., 1] - 120) / 50, 0, 1)
    P = poly(KROP); ydre = np.clip(cv2.GaussianBlur(P, (0, 0), 7) * 2.6 - .12, 0, 1); hud = poly(FINGER) + 0
    haand = np.zeros((h, w), f32); haand[:, 1000:] = 1; haand[:330, 1000:1500] = 0            # ved haanden gaelder den tegnede kant
    m = np.where(haand > 0, cv2.GaussianBlur(P, (0, 0), 1.4), np.maximum(cv2.erode((P > .5).astype(np.uint8), np.ones((9, 9))).astype(f32) * np.clip(orange + .75, 0, 1), orange * ydre)); m = cv2.GaussianBlur(m, (0, 0), .8)
    F = poly(FINNE, 1.0) * np.clip(orange * 1.5, 0, 1); b = a.copy()
    # fingeren over bugen: skael hentes laengere tilbage paa bugen, og farven glider over
    M = np.clip(poly(FINGER, 3) * 1.4 + poly(FINNE, 4) * 1.6, 0, 1); T = f32([[1, 0, -262], [0, 1, 52]]); kil = cv2.warpAffine(a, T, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT); b = (b * (1 - M[..., None]) + kil * M[..., None]).astype(np.uint8)
    # ret op: kroppens akse vandret
    v = math.degrees(math.atan2(-(255 - 500), 1545 - 420)); Mr = cv2.getRotationMatrix2D((800, 440), -v, .78); Mr[:, 2] += (700 - 800, 420 - 440); sz = (1400, 860)
    def ret(I, n=cv2.INTER_AREA): return cv2.warpAffine(cv2.GaussianBlur(I, (0, 0), .6), Mr, sz, flags=cv2.INTER_LINEAR)
    lin = lambda I: np.power(I.astype(f32)[..., ::-1] / 255, 2.2)
    kr, km, fi, fm = lin(ret(b)), ret(m), lin(ret(a)), ret(F); xs = np.where(km.max(0) > .3)[0]; ys = np.where(km.max(1) > .3)[0]; print('fisk', xs[0], xs[-1], ys[0], ys[-1])
    np.savez_compressed(ud, krop=np.dstack([kr * km[..., None], km]).astype(np.float16), finne=np.dstack([fi * fm[..., None], fm]).astype(np.float16), x=np.array([xs[0], xs[-1]]), y=np.array([ys[0], ys[-1]]), rod=(Mr @ [1135, 398, 1]).astype(f32)); return ud
@nb.njit(fastmath=True, cache=True)
def _baand(T, X, Z, L, V0, dv, O):
    """T = tekstur (h, w, 4) praemultipliceret. X, Z, L pr. soejle i teksturen (skaerm-x, dybde, lys). Fjerneste soejler foerst"""
    h, w = T.shape[:2]; H, W = O.shape[:2]; n = len(X); orden = np.argsort(Z)
    for oi in range(n):
        i = orden[oi]
        if i >= n - 1: continue
        x0, x1 = X[i], X[i + 1]; a, b = (x0, x1) if x0 <= x1 else (x1, x0); j0 = int(math.ceil(a - .5)); j1 = int(math.ceil(b - .5))
        for j in range(max(0, j0), min(W, j1)):
            k = (j + .5 - x0) / (x1 - x0); u = (i + k) * (w - 1) / (n - 1); iu = int(u); fu = u - iu
            if iu >= w - 1: iu = w - 2; fu = 1.
            l = L[i] + (L[i + 1] - L[i]) * k
            for y in range(H):
                v = V0 + y * dv
                if v < 0 or v >= h - 1: continue
                iv = int(v); fv = v - iv; w00 = (1 - fu) * (1 - fv); w01 = fu * (1 - fv); w10 = (1 - fu) * fv; w11 = fu * fv
                al = T[iv, iu, 3] * w00 + T[iv, iu + 1, 3] * w01 + T[iv + 1, iu, 3] * w10 + T[iv + 1, iu + 1, 3] * w11
                if al < .003: continue
                for c in range(3): O[y, j, c] = O[y, j, c] * (1 - al) + (T[iv, iu, c] * w00 + T[iv, iu + 1, c] * w01 + T[iv + 1, iu, c] * w10 + T[iv + 1, iu + 1, c] * w11) * l
                O[y, j, 3] = O[y, j, 3] * (1 - al) + al
class Fisk:
    def __init__(s, ROD, slags='roed'):
        s.slags = slags
        d = np.load(klip(ROD)); s.x0, s.x1 = d['x']; s.y0, s.y1 = d['y']; K = d['krop'].astype(f32); F = d['finne'].astype(f32); s.rod = d['rod']; g = lambda T: np.dstack([s.farv(T[..., :3], T[..., 3], slags), T[..., 3]])
        K, F = g(K), g(F); K = K[:, s.x0:s.x1 + 1]; F = F[:, s.x0:s.x1 + 1]; s.K, s.F = K.copy(), F.copy(); s.w = K.shape[1]; s.h = K.shape[0]; s.rx = (s.rod[0] - s.x0) / s.w; s.ry = s.rod[1]; s.my = .5 * (s.y0 + s.y1) - 40; s.lille = None
        k = .5; s.K2, s.F2 = [cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) for q in (s.K, s.F)]
    def farv(s, C, a, slags):
        g = C @ f32((.30, .55, .15))
        if slags == 'roed': return np.clip(np.stack([C[..., 0] * 1.10 + .02 * a, C[..., 1] * .62 + .10 * C[..., 0] * C[..., 1], C[..., 2] * .55 + .035 * C[..., 0]], -1), 0, 1.5)
        gn = g / max(1e-3, np.percentile(g[a > .8], 88)); H, W = g.shape; y, x = np.mgrid[0:H, 0:W].astype(f32); r = np.random.default_rng(4); n = cv2.GaussianBlur(r.standard_normal((H, W)).astype(f32), (0, 0), 46); n /= n.std(); u = (x - s.x0) / (s.x1 - s.x0); pl = np.clip((n + .55 * np.exp(-((u - .86) / .10) ** 2) + .4 * np.exp(-((u - .5) / .16) ** 2) - .9 - .0012 * (y - 380)) * 2.2, 0, 1)[..., None] * a[..., None]
        hv = (np.clip(gn, 0, 1.5) ** .75)[..., None] * f32((.86, .80, .78)) * a[..., None] * .92; rosa = C * f32((1.0, .42, .62)) + .02 * a[..., None]; ud_ = hv * (1 - .82 * pl) + rosa * .82 * pl
        return ud_
    def tegn(s, L, t, yaw=0., svoem=1., fase=0., frek=2.1, boej=0., lys=1., slap=1.):
        """svoem = hvor kraftigt halen slaar, boej = hele kroppen boejet (i en vending), slap = brystfinnen vifter"""
        k = L / s.w; K, F = (s.K, s.F) if k > .5 else (s.K2, s.F2); kk = 1. if k > .5 else .5; n = 260; u = np.linspace(0, 1, n); frem = 1 - u        # 0 = snude
        w = 2 * math.pi * frek * t + fase; phi = yaw + svoem * (.04 + .62 * np.clip(frem - .18, 0, 1) ** 1.25) * np.sin(w - 4.6 * frem) + boej * (frem - .35) * 1.5
        ds = L / (n - 1); cx = np.cumsum(np.cos(phi)) * ds; cz = np.cumsum(-np.sin(phi)) * ds; m = int(.62 * n); cx -= cx[m]; cz -= cz[m]; D = 5.5 * L; pers = D / (D - cz); W = int(L * 1.36) | 1; H = int(s.h * k * 1.12) | 1; X = W / 2 + cx * pers; lx = lys * (.52 + .48 * np.abs(np.cos(phi)) + .16 * np.sin(phi)); O = np.zeros((H, W, 4), f32); hh = K.shape[0]
        _baand(K, X.astype(np.float64), cz, lx.astype(np.float64), float(s.my * kk - H / 2 / (k / kk)), 1 / (k / kk), O)
        # brystfinnen: vifter om sin rod
        a = .55 + .45 * math.sin(w * .62 + 1) * slap; q = F.copy() if kk == 1 else F; rx, ry = s.rx * q.shape[1], s.ry * kk; i = int(s.rx * (n - 1)); c = math.cos(phi[i]); si = k / kk; M = f32([[si * c * (.55 + .45 * a), si * .30 * (a - .5), 0], [0, si * (.70 + .30 * a), 0]]); M[:, 2] = f32([X[i], (ry - (s.my * kk - H / 2 / si)) * si]) - M[:, :2] @ f32([rx, ry]); q = cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_LINEAR) * f32((lys, lys, lys, 1)); O = O * (1 - q[..., 3:]) + q; return O

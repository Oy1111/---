"""Strikmasken, der rulles ned over hovedet række for række (R8), og en tegnet, anonym figur at lægge den på.

    maske.figur(c, 540, 900, 520, mat='papir')                      hoved, hætte og skuldre i videoens materiale. b = hovedets bredde
    maske.maske(c, 540, 900, 520, k, oejne=o, stroeg=s)              k = 0 (rullet op på issen) til 1 (nede). oejne og mund 0-1 åbner hullerne
    k, oejne, stroeg = maske.takt(t - t0)                           tiderne fra referencen: ned på 0,25 s, øjne op på 0,17 s, lys hen over på 0,35 s
Brug den på en tegnet figur eller en silhuet. Læg den ikke på et foto af en rigtig person, så det ligner, at de har den på."""
from materialer import *
HW_Y = np.array([-122, -100, -84, -74, -62, -48, -30, -8, 14, 32, 48, 58, 65, 69.5, 72], np.float32); HW_X = np.array([34, 30, 29.5, 32, 38.5, 45, 50, 52.5, 52, 49, 41, 32, 21, 9, 0], np.float32)
def dele(hud='#a06a45', haar='#17120e', jakke='#20242d', haette='#2d333f', skaeg=True):
    """100 = hovedets bredde, midten i 0, y opad"""
    m = rgb(hud); D = []; A = lambda q, f, h=6, r='', v=None: D.append(Del(q, f, h, r, v)); mork = m * .74; lys = np.clip(m * 1.12 + .03, 0, 1)
    A(sti((-62, -160), (-70, -112, -92, -40, -85, 18), (-78, 82, -38, 106, 0, 106), (38, 106, 78, 82, 85, 18), (92, -40, 70, -112, 62, -160)), rgb(haette) * .80, 10, 'hætte'); A(sti((-54, -150), (-60, -110, -74, -40, -69, 14), (-62, 66, -32, 90, 0, 90), (32, 90, 62, 66, 69, 14), (74, -40, 60, -110, 54, -150)), rgb(haette) * .34, 5, 'hætte ind'); A(sti((-26, -50), (-27, -112), (0, -142), (27, -112), (26, -50)), mork, 6, 'hals')
    A(sti((-190, -330), (-188, -230, -170, -176, -120, -158), (-84, -146, -58, -138, -44, -112), (-30, -134, -14, -148, 0, -152), (14, -148, 30, -134, 44, -112), (58, -138, 84, -146, 120, -158), (170, -176, 188, -230, 190, -330)), jakke, 10, 'jakke'); A(sti((-3, -150), (3, -150), (3, -330), (-3, -330)), rgb(jakke) * .55, 2, 'lynlås')
    for s in (-1, 1): A(sti((s * 24, -138), (s * 30, -170, s * 26, -200, s * 28, -236), (s * 34, -236), (s * 33, -200, s * 37, -170, s * 31, -134)), '#d9d4c6', 2, 'snor')
    for s in (-1, 1): A(sti((s * 47, 12), (s * 58, 18, s * 62, 4, s * 58, -10), (s * 55, -22, s * 49, -24, s * 46, -20)), mork, 4, 'øre')
    A(sti((0, 66), (30, 66, 48, 44, 49, 14), (50, -8, 48, -24, 44, -38), (38, -56, 24, -76, 0, -78), (-24, -76, -38, -56, -44, -38), (-48, -24, -50, -8, -49, 14), (-48, 44, -30, 66, 0, 66)), hud, 12, 'hoved')
    if skaeg: A(sti((-46, -26), (-42, -52, -26, -80, 0, -81), (26, -80, 42, -52, 46, -26), (40, -34, 32, -36, 24, -34), (12, -28, -12, -28, -24, -34), (-32, -36, -40, -34, -46, -26)), rgb(haar) * .8 + m * .16, 3, 'skæg')
    A(sti((-50, 10), (-54, 48, -34, 74, 0, 75), (34, 74, 54, 48, 50, 10), (46, 22, 44, 30, 40, 36), (24, 43, -24, 43, -40, 36), (-44, 30, -46, 22, -50, 10)), haar, 6, 'hår')
    A(sti((-7, 10), (-8, -8, -12, -14, -11, -19), (-6, -24, 6, -24, 11, -19), (12, -14, 8, -8, 7, 10), (3, 4, -3, 4, -7, 10)), mork * 1.06, 4, 'næse'); A(sti((-16, -44), (-8, -39.5, -3, -40, 0, -41.5), (3, -40, 8, -39.5, 16, -44), (10, -52, -10, -52, -16, -44)), np.clip(m * .7 + np.array([.16, .02, .04]), 0, 1), 3, 'mund')
    for s in (-1, 1):
        A(sti((s * 10, 3), (s * 16, 9, s * 28, 9.5, s * 33, 3), (s * 27, -2, s * 16, -2.6, s * 10, 3)), '#f2ece0', 2, 'øje'); A(cirkel(s * 21.5, 3.2, 5.2), '#1d130d', 1.5, 'iris'); A(sti((s * 8.5, 3.4), (s * 15, 11.5, s * 29, 12, s * 35, 3.4), (s * 28, 8, s * 16, 7.6, s * 8.5, 3.4)), mork * .8, 1, 'låg'); A(sti((s * 8, 15), (s * 16, 21, s * 30, 21, s * 38, 13), (s * 30, 17, s * 18, 15.6, s * 9, 11)), haar, 2, 'bryn')
    return D
@functools.lru_cache(24)
def _fig(mat, kv, px): return lav(flyt(dele(**dict(kv)), px / 400, -px / 400, px / 2, px * .30), mat, px, int(px * 1.10), vaegt=5.)
def figur(c, x, y, b, mat='papir', rot=0., a=1., px=1300, **farver):
    """x, y = midt i ansigtet, b = hovedets bredde (100 enheder)"""
    im = _fig(mat, tuple(sorted(farver.items())), px); s = b * 4 / px; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.drawImage(im, -px / 2, -px * .30, LIN, P((1, 1, 1), a)); c.restore()
@nb.njit(fastmath=True, cache=True, parallel=False)
def _strik(ud_, S, x0, y0, HY, HX, VY, VV, k, oj, mu, st, F, fr, sx, sy, no):
    h, w = ud_.shape[:2]; ye = 60. + (-116. - 60.) * k; rul = 11.5 * (1 - k) + 4.2; lx, ly, lz = -.46, .58, .67
    for j in range(h):
        y = y0 - (j + .5) / S; 
        for i in range(w):
            x = x0 + (i + .5) / S; hw = np.interp(y, HY, HX); 
            ekstra = 0.; d = 0.; kant = ye - 5. * (1 - min(1., (x / 53.) ** 2)); band = abs(y - kant) < rul
            if band: q = (y - kant) / rul; ekstra = rul * .62 * math.sqrt(max(0., 1 - q * q))
            if hw + ekstra <= 1.: continue
            s = x / (hw + ekstra + 1.6)
            if abs(s) >= 1. or (y < kant and not band): continue
            ph = math.asin(s); cph = math.cos(ph); al = min(1., (1 - abs(s)) * (hw + ekstra) * S * .8); 
            if y < kant: al = min(al, max(0., (rul - abs(y - kant)) * S * .6))
            u = ph * 53. / sx; v = np.interp(y, VY, VV) / sy; ny = 0.
            if y > 0: ny = min(.95, y / 74.) ** 1.6
            nx = s; nz = math.sqrt(max(.04, 1 - min(.96, nx * nx + ny * ny)))
            hul = 9.; 
            if oj > .01:
                e = math.hypot((abs(x) - 21.5) / 14.5, (y - 3.5) / (8.8 * oj)); hul = (e - 1) * min(14.5, 8.8 * oj)
            if mu > .01: e = math.hypot(x / 14., (y + 45.) / (6.5 * mu)); hul = min(hul, (e - 1) * min(14., 6.5 * mu))
            if hul < 0: 
                if hul < -.8: continue
                al *= (hul + .8) / .8
            if band:                                                                                        # rullen: ribber på tværs og rundt om en pølse
                ribbe = .5 + .5 * math.cos(2 * math.pi * u); q = (y - kant) / rul; ny = q * .92; nz = math.sqrt(max(.05, 1 - min(.95, nx * nx * .8 + ny * ny))); l = .50 + .50 * ribbe ** .7; cf = 1.; row = -1
            elif hul < 3.2:                                                                                 # kant om øjnene
                q = hul / 1.6 - 1; l = .62 + .42 * math.sqrt(max(0., 1 - q * q)); l *= .86 + .14 * math.cos(math.atan2(y - 3.5, abs(x) - 21.5) * 26); row = -2
            else:
                fx = u - math.floor(u); t = abs(fx - .5) * 2; q = v + t * .98; row = int(math.floor(q)); fy = q - row; traad = math.sin(math.pi * min(1., max(0., fy))) ** .55; mid = max(0., 1 - t / .17); yder = max(0., (t - .86) / .14); l = (.44 + .62 * traad) * (1 - .55 * mid) * (1 - .60 * yder) + math.sin((q * 3.2 + t * 7) * math.pi) * .045
                l *= 1. + (.10 if fx < .5 else -.10)
            col = F[0]
            if row >= 0: col = F[fr[row % fr.shape[0]]]
            if row == -1: col = F[1 % F.shape[0]]
            dl = max(0., nx * lx + ny * ly + nz * lz); lys = .30 + .92 * dl; lys *= 1 + (no[j, i] - .5) * .30; lys += st[1] * math.exp(-((s * .5 + .5 - st[0]) / .13) ** 2)
            l2 = min(1.7, l * lys)
            for h_ in range(3): ud_[j, i, h_] = min(1., col[h_] * l2 + .02 * l2)
            ud_[j, i, 3] = al
_VY = np.linspace(-122, 72, 200).astype(np.float32); _z = np.sqrt(np.clip(1 - (np.clip(_VY, 0, 72) / 72.5) ** 2, 0, 1)) * 56; _VV = np.concatenate([[0], np.cumsum(np.hypot(np.diff(_VY), np.diff(_z)))]).astype(np.float32); _VV = _VV[-1] - _VV
def billede(k=1., oejne=1., mund=0., stroeg=(0., 0.), farver=('#2a2f3a', '#1c2029', '#c8242c'), striber=(0,), masker=34, S=5.2):
    """strikket ud i luften som billede (RGBA), der passer til hovedet. farver[0] = bund, farver[1] = kanten, striber = hvilken farve hver række har"""
    w, h = int(132 * S), int(206 * S); a = np.zeros((h, w, 4), np.float32); sx = math.pi * 53 / masker; no = stoej(w, h, 5, 46 * S / 5, 2); _strik(a, S, -66., 80., HW_Y, HW_X, _VY, _VV, float(k), float(oejne), float(mund), np.array(stroeg, np.float64), np.array([rgb(f) for f in farver], np.float32), np.array(striber, np.int64), sx, sx * .72, no); return a
def maske(c, x, y, b, k=1., oejne=1., mund=0., stroeg=(0., 0.), rot=0., **kw):
    S = kl(b / 100, 2., 7.); a = billede(k, oejne, mund, stroeg, S=S, **kw); q = cv2.GaussianBlur(a[..., 3], (0, 0), 2.2 * S); sk = np.zeros_like(a); sk[..., 3] = q * .55; c.save(); c.translate(x, y); c.rotate(rot); c.scale(b / 100 / S, b / 100 / S); c.save(); c.clipPath(_hovedsti(S), doAntiAlias=True); c.drawImage(fra_np(sk), -66 * S, -80 * S + 3.4 * S, LIN); c.restore(); c.drawImage(fra_np(a), -66 * S, -80 * S, LIN); c.restore()
def _hovedsti(S): q = skia.Path(); [(q.moveTo if i == 0 else q.lineTo)(float(X_) * S, -float(Y_) * S) for i, (X_, Y_) in enumerate(list(zip(HW_X, HW_Y)) + list(zip(-HW_X[::-1], HW_Y[::-1])))]; q.close(); return q
def takt(dt, ned=.25, oej=.17, lys=.35):
    """tiderne: masken ruller ned på 0,25 s, så åbner øjnene på 0,17 s, og så glider lyset hen over"""
    k = blod(del_(dt, 0, ned)); return k, ud(del_(dt, ned + .03, ned + .03 + oej)), (lin(-.15, 1.15, del_(dt, ned + oej, ned + oej + lys)), .42 * (0 < del_(dt, ned + oej, ned + oej + lys) < 1))

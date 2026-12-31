"""Shooter Gang – Hverdagsting, anden udgave: UDEN CHAUFFØR. Hele hverdagen set fra bagsædet af en bil, der kører sig selv, fordi chaufføren lige har sagt op."""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, os.path.dirname(H_)]; from motor import *; from motor import _sider, _jpg
N = 1702; SEK = N / 30; ORD = json.load(open(ROD + 'ord.json')); MT = [t for w, t in ORD if w.lower().startswith('hverdagsting')]
SPK = (447., 524.)          # under bakspejlet i kabinen: her hænger træerne
B0 = (.06 - 17.515) % .54545          # det første slag i filmen
slagtid = lambda i: B0 + i * .54545
# ---------- faste skud
NAV = (186.5, 759.5)          # stjernens midte i pladen: rattet drejer om den
SKH = [(357, 667), (467, 663), (485, 776), (366, 784)]          # den store skærm
RUDEK = (0., 428., 758., 637.)
def lysende(n, M): return cv2.warpAffine(plade(n), M, (W, H), flags=cv2.INTER_LINEAR).astype(f32) / 255
def kabine(t, bag, s=1., fx=.5, fy=.5, rot=0., sving=None, skaerm_=None, bagb=1.0, bagfy=.53, gam=1., lk=None, ty=960.):
    """brugerens Mercedes-AMG om natten: byen bag forruden, stemningslyset i instrumentbrættet, og et rat, der drejer af sig selv. Lyset er lagt på her (lk = (venstre, højre, k))"""
    M = matr('kabine', s, fx, fy, rot, ty=ty); q = vis('kabine', M); x0, y0, x1, y1 = RUDEK; cx, cy = pt(M, (x0 + x1) / 2, (y0 + y1) / 2); k = M[0, 0] * 2; p = puls(t); v = sving if sving is not None else 13 * math.sin(t * 2.1) + 5 * math.sin(t * 5.3); lv, lh, kk = lk or (MAG, GULD, .38)
    R_ = cv2.getRotationMatrix2D((NAV[0] * 2, NAV[1] * 2), -v, 1.); M3 = (np.vstack([M, [0, 0, 1]]) @ np.vstack([R_, [0, 0, 1]]))[:2]; r = lysende('rat', M3); sk = cv2.GaussianBlur(cv2.warpAffine(r[..., 3], np.float32([[1, 0, 10 * k], [0, 1, 16 * k]]), (W, H)), (0, 0), 9 * k)[..., None]
    O = q[0] * (1 - .55 * sk); O = O * (1 - r[..., 3:]) + r[..., :3]; O = lys(O, t, lv, lh, kk, 1.12, .30, .9)
    E_ = lysende('lys', M) * (1 - r[..., 3:]) + lysende('ratlys', M3); O = O + E_ * (.85 + .25 * p)
    I_ = klip('bag2', t % 5.0)[290:560, 330:1410][:, ::-1]; D_ = np.float32([pt(M, *p) for p in ((376, 478), (521, 477), (519, 514), (379, 512))]); T_ = cv2.getPerspectiveTransform(np.float32([[0, 0], [1080, 0], [1080, 270], [0, 270]]), D_); u = cv2.warpPerspective(I_, T_, (W, H), flags=cv2.INTER_AREA).astype(f32) / 255; a = cv2.GaussianBlur(cv2.warpPerspective(np.full((270, 1080), 255, np.uint8), T_, (W, H)), (0, 0), 1.5)[..., None].astype(f32) / 255; O = O * (1 - a * .93) + np.power(u, .55) * .80 * a          # rapperen sidder på bagsædet og ses i bakspejlet
    if skaerm_: u, a = skaerm(None, 'kabine', M, 700, 640, skaerm_, SKH); a = a * (1 - r[..., 3:]); O = O * (1 - a) + u * a + sloer(u * a, 26, 6) * .6
    w = flade(lambda c: (c.concat(paa(M)), [c.drawPath(sti(L, False), P((255, 255, 255), 1., 2.2)) for L in AMB]))[..., 3:] * (1 - r[..., 3:]) * q[1]; g = sloer(np.repeat(w, 3, 2), 22 * k, 6) * 5.0 + sloer(np.repeat(w, 3, 2), 5 * k, 2) * 1.4 + w * .9; sv, sh = _sider(); O = O + g * (sv * lv + sh * lh + .10) * (.36 + .40 * p)          # stemningslyset
    a = q[1] * (1 - r[..., 3:]) + r[..., 3:]; B = laeg(bag, cx, cy + 6 * k, (x1 - x0) * k * bagb, .5, bagfy, rot, gam) * np.array([1.02, .96, .98], f32); l = (B @ LUM)[..., None]; B = B * .90 + .10 * l * (sv * lv + sh * lh); return O + B * (1 - a) * (1 + .10 * p), M
AMB = [[(499, 703), (560, 700), (630, 697), (690, 695), (712, 703), (768, 722)], [(309, 716), (340, 716)], [(0, 742), (16, 734), (30, 731)]]          # stemningslyset i instrumentbrættet
def forrude(t, bag, s=1., fx=.5, fy=.5, rot=0., b=1.12, bfy=.55, dx=0., dy=0., g=1.):
    M = matr('forrude', s, fx, fy, rot); q = vis('forrude', M); (x0, y0, x1, y1) = rude('forrude')[1]; cx, cy = pt(M, (x0 + x1) / 2, (y0 + y1) / 2); k = M[0, 0] * 2; bb = max((x1 - x0) * k, (y1 - y0) * k * bag.shape[1] / bag.shape[0]) * b; return bagved(q, laeg(bag, cx + dx, cy + dy, bb, .5, bfy, rot, g)), M
def siderude(t, bag, s=1., fx=.5, fy=.5, rot=0., b=1.10, dx=0., bfx=.5, bfy=.5, g=1., slor=0.):
    M = matr('siderude', s * 1.27, .515, .487, rot, 540, 985); q = vis('siderude', M); (x0, y0, x1, y1) = rude('siderude')[1]; cx, cy = pt(M, (x0 + x1) / 2, (y0 + y1) / 2); k = M[0, 0] * 2; bb = max((x1 - x0) * k, (y1 - y0) * k * bag.shape[1] / bag.shape[0]) * b; B = laeg(bag, cx + dx, cy, bb, bfx, bfy, rot, g); return bagved(q, sloer(B, slor) if slor else B), M
def spejl(t, bag, b=1.05, bfx=.5, bfy=.5, s=1.06, fx=.5, fy=.5, rot=0., g=1.7, flip=True):
    """bakspejlet: rapperen fra musikvideoen, spejlvendt som i et rigtigt spejl"""
    M = matr('spejl', s, fx, fy, rot); q = vis('spejl', M); (x0, y0, x1, y1) = rude('spejl')[1]; cx, cy = pt(M, (x0 + x1) / 2, (y0 + y1) / 2); k = M[0, 0] * 2; bag = bag[:, ::-1] if flip else bag; return bagved(q, laeg(bag, cx, cy, (x1 - x0) * k * b, 1 - bfx if flip else bfx, bfy, rot, g)), M
@lru(None)
def _bokm():
    p = plade('spejl'); l = cv2.GaussianBlur((p[..., :3] @ LUM / 255 * (p[..., 3] / 255.)).astype(f32), (0, 0), 12); return np.repeat((ss(.05, .16, l) * ss(1400, 1640, np.arange(2688)[:, None]) * (1 - ss(2330, 2400, np.arange(2688)[:, None])) * 255).astype(np.uint8)[..., None], 3, 2)
def bokeh(O, M, t):
    """byens lys, der glider forbi ude af fokus bag ruden, så gaden bevæger sig"""
    m = cv2.warpAffine(_bokm(), M, (W, H))[..., :1].astype(f32) / 255; r = np.random.default_rng(21)
    def g(c):
        for i in range(17): v = r.uniform(130, 420) * (1 if i % 4 else -.6); R_ = r.uniform(34, 78); x = (r.uniform(0, 1500) + v * t) % 1500 - 200; y = r.uniform(1080, 1660); f = ((255, 90, 190), (255, 196, 90), (255, 240, 220), (255, 70, 60), (120, 200, 230))[i % 5]; c.drawCircle(x, y, R_, P(f, .42)); c.drawCircle(x, y, R_ - 2, P(f, .30, 4))
    q = flade(g); return O + q[..., :3] * m * (.55 + .35 * puls(t))
# ---------- små skærmbilleder i bilen
SB, SM, SG, SH = (10, 9, 14), (255, 62, 170), (255, 186, 74), (244, 240, 230)
def ui_dage(d, igen):
    def g(c):
        c.drawRect(R(0, 0, 700, 640), P(SB)); txt(c, d, 350, 330, min(230, 600 / bred(d, 100, 'barlow-condensed-800') * 100), SH, 'barlow-condensed-800'); txt(c, igen, 350, 450, 100, SG, 'barlow-condensed-600'); maerker.logo(c, 'mercedes-stjerne', 350, 100, 92, farve='#d8d4dc', skygge=None)
    return g
def ui_soeg(t):
    def g(c):
        c.drawRect(R(0, 0, 1200, 700), P(SB)); txt(c, 'SØGER NY CHAUFFØR', 600, 150, 118, SH, 'barlow-condensed-800')
        for i in range(3): r = ((t * .9 + i / 3) % 1); c.drawCircle(600, 385, 40 + 240 * r, P(SM, .8 * (1 - r), 6))
        c.drawCircle(600, 385, 30, P(SM)); txt(c, 'INGEN I NÆRHEDEN', 600, 622, 84, SG, 'barlow-condensed-600', .55 + .45 * (int(t * 4) % 2))
    return g
def ui_moede(t, t0):
    def g(c):
        c.drawRect(R(0, 0, 1200, 700), P(SB)); k = ud((t - t0) / .22); txt(c, '18:00', 600, 330, 330, SH, 'barlow-condensed-800'); c.saveLayerAlpha(None, int(255 * min(1, max(k, 0)))); c.translate(600, 505); c.scale(.80 + .20 * k, .80 + .20 * k); c.translate(-600, -505); c.drawRRect(RR(150, 410, 1050, 600, 40), P((40, 38, 50))); c.drawRRect(RR(178, 438, 206, 572, 14), P(SM)); txt(c, 'MØDE', 250, 538, 96, SH, 'barlow-condensed-800', just='v'); txt(c, 'KLOKKEN 18', 1010, 536, 84, SG, 'barlow-condensed-600', just='h'); c.restore()
    return g
def ui_bars(t, slam=0.):
    r = np.random.default_rng(int(t * 15)); p = puls(t, 4)
    def g(c):
        c.drawRect(R(0, 0, 1200, 700), P(SB)); n = 22
        for i in range(n):
            e = .30 + .5 * math.exp(-((i - 5) / 5.) ** 2) + .25 * math.exp(-((i - 15) / 4.) ** 2); h = np.clip(e * (.45 + .75 * p + .5 * slam) + .10 * math.sin(i * 1.7 + t * 13) + r.uniform(-.03, .03), .06, 1); x = 60 + i * 50; m = int(h * 17)
            for j in range(m): y = 585 - j * 31; c.drawRRect(RR(x, y - 24, x + 38, y, 5), P(SM if j < 9 else SG if j < 14 else (255, 80, 60)))
    return g
def ui_fart(t, v, skilt=True, blink=0., advar=None):
    """instrumentet: rund speedometer, tallet og fartgrænsen"""
    def g(c):
        c.drawRect(R(0, 0, 1400, 560), P((7, 7, 11))); cx, cy, r = 700, 330, 250
        for i in range(0, 53):
            a = math.radians(150 + i * 240 / 52); f = i * 5 <= v; L = 40 if i % 4 == 0 else 22; c.drawLine(cx + r * math.cos(a), cy + r * math.sin(a), cx + (r - L) * math.cos(a), cy + (r - L) * math.sin(a), P(((255, 70, 60) if i * 5 > 50 else SH) if f else (70, 66, 80), 1., 9 if i % 4 == 0 else 5))
        txt(c, str(int(v)), cx, cy + 66, 210, (255, 92, 78) if v > 55 else SH, 'barlow-condensed-800'); txt(c, 'km/t', cx, cy + 132, 56, SH, 'barlow-condensed-600', .7)
        if skilt: z = 1 + .16 * blink; c.save(); c.translate(1160, 290); c.scale(z, z); c.drawCircle(0, 0, 118, P((206, 28, 36))); c.drawCircle(0, 0, 88, P((250, 250, 250))); txt(c, '50', 0, 42, 118, (15, 15, 15), 'barlow-condensed-800'); c.restore()
        txt(c, 'FØRER', 236, 250, 92, SG, 'barlow-condensed-600'); txt(c, 'INGEN', 236, 376, 144, SH, 'barlow-condensed-800')
    return g
def ui_hjerte(t):
    p = puls(t, 3.5)
    def g(c):
        c.drawRect(R(0, 0, 1400, 560), P((7, 7, 11))); q = skia.Path(); n = 280
        for i in range(n + 1):
            x = i * 5; u = (BEAT(t) - (n - i) / 95); w = u % 1; y = 300 - 190 * math.exp(-((w - .08) / .022) ** 2) + 105 * math.exp(-((w - .14) / .022) ** 2) - 30 * math.exp(-((w - .34) / .05) ** 2); (q.moveTo if i == 0 else q.lineTo)(x, y)
        c.drawPath(q, P((255, 45, 60), .35, 24, 9.)); c.drawPath(q, P((255, 70, 80), 1., 8)); hjerte(c, 700, 285, 130 * (1 + .16 * p), P((7, 7, 11))); hjerte(c, 700, 285, 112 * (1 + .16 * p), P((255, 36, 56), .5 + .5 * p, sloer=14.)); hjerte(c, 700, 285, 104 * (1 + .16 * p), P((235, 24, 46)))
        int(t * 2.2) % 2 and c.drawCircle(84, 84, 30, P((255, 40, 50))); txt(c, 'REC', 134, 118, 100, SH, 'barlow-condensed-800', just='v'); txt(c, 'HJERTET ER TÆNDT', 1340, 114, 84, SG, 'barlow-condensed-600', just='h')
    return g
def ui_garanti(t, t0):
    k = tilbage((t - t0 + .05) / .18) if t > t0 - .05 else 0
    def g(c):
        c.drawRect(R(0, 0, 1400, 560), P((7, 7, 11))); txt(c, 'BRORMANDS ORD', 700, 170, 168, SH, 'barlow-condensed-800'); c.drawLine(150, 214, 1250, 214, P((90, 86, 100), 1., 5)); (k < .6) and txt(c, 'GARANTI', 700, 440, 230, SG, 'barlow-condensed-800', .95)
        if k > 0: c.save(); c.translate(700, 375); c.rotate(-5); c.scale(max(k, .01) * 1., max(k, .01)); c.drawRRect(RR(-500, -126, 500, 126, 20), P((7, 7, 11), .82)); c.drawRRect(RR(-500, -126, 500, 126, 20), P((255, 58, 52), 1., 12)); txt(c, 'UDLØBET', 0, 78, 226, (255, 58, 52), 'barlow-condensed-800'); c.restore()
    return g
def nav(c, a, b, x=540, y=1240, w=560):
    """bilens lille navigationsbjælke på ruden"""
    c.drawRRect(RR(x - w / 2, y, x + w / 2, y + 118, 26), P((14, 13, 18), .86)); c.drawPath(sti([(x - w / 2 + 38, y + 84), (x - w / 2 + 62, y + 28), (x - w / 2 + 86, y + 84), (x - w / 2 + 62, y + 70)]), P(SG)); txt(c, a, x - w / 2 + 116, y + 82, 66, SH, 'barlow-condensed-800', just='v'); txt(c, b, x + w / 2 - 34, y + 80, 52, SG, 'barlow-condensed-600', just='h')
# ---------- skuddene
def tint(I, f, k): l = (I @ LUM)[..., None]; return I * (1 - k) + l * np.array(f, f32) * 1.25 * k
def studiebag(t, t1=18.50):
    """baggyden: skiltet over døren er slukket og tænder rødt med STUDIET præcis på ordet"""
    B = _jpg(ROD + 'pl2/o_studie.png')
    if B is None: return klip('studie', t - 17.7)
    B = B.astype(f32) / 255; h, w = B.shape[:2]; k = w / 640; on = (1. if (t - t1) > .09 or .02 < (t - t1) < .05 else .25) if t > t1 else 0.; q = flade(lambda c: (c.scale(k, k), c.drawRect(R(238, 244, 409, 320), P((18, 10, 12))), c.drawRect(R(243, 249, 404, 315), P((232, 22, 34) if on else (58, 26, 30))), txt(c, 'STUDIET', 323.5, 303, 58, (255, 240, 232) if on else (120, 84, 84), 'anton')), w, h); O = B * (.30 + .75 * on); O = O * (1 - q[..., 3:]) + q[..., :3] * (1 if on == 0 else .5 + .6 * on); y, x = np.mgrid[0:h, 0:w].astype(f32) / k; O = O + on * .38 * np.exp(-((x - 323) / 150) ** 2 - ((y - 285) / 95) ** 2)[..., None] * np.array([1., .10, .12], f32); return (np.clip(O, 0, 1) * 255).astype(np.uint8)
def dunkel(I, g=1.6, k=.92): return (np.power(I / 255., g) * k * 255).astype(np.uint8)          # mindre dis, mørkere nat
def glat(n, k):
    """billede nr. k i klippet, også mellem to billeder: til langsom gengivelse"""
    i = int(k); a = k - i; A, B = _jpg(ROD + f'vf/{n}/{i + 1:04d}.jpg'), _jpg(ROD + f'vf/{n}/{i + 2:04d}.jpg'); return cv2.addWeighted(A, 1 - a, B, a, 0)
def gade_ren(u, fra=1, v=5.2, u0=1.05):
    """gaden i første og sidste billede: kun den rolige del af klippet, før AI'ens egen visker kommer, og et kamera, der kører fremad hen over loopet"""
    B = glat('gade', fra + (u + u0) * v); h, w = B.shape[:2]; z = 1 + .055 * (u + u0); return cv2.warpAffine(B, np.float32([[z, 0, w * .5 * (1 - z)], [0, z, h * .52 * (1 - z)]]), (w, h))
def gade_regn(u): return gade_ren(u, 75, 7.4, 0.)          # slutningen af klippet: samme gade med dråber i luften
def gade(t, d=0.): return klip('gade', t + d)
def s_start(t):
    """bilen vågner: rattet drejer selv. Kameraet ligger ens i første og sidste billede"""
    u = t if t < 28 else t - SEK; s = 1.0 + (.10 * ss(0, 2.0, u) if u >= 0 else .10 * ss(0, 1.2, -u)); return kabine(t, gade_ren(u), s, .5, .50, .35 * math.sin(u * 1.3), sving=20 * math.sin(u * 2.4))[0]
def s_samme(t, dage, t0, bag='gade'):
    """den samme gade om og om igen: hvert slag springer tilbage til det samme billede, og kun dagen skifter"""
    i = int((t - t0) / .54545); d = (t - t0) % .54545; return kabine(t, klip(bag, .05 + d * .85), 1.36 + .05 * d, .46, .56, 0., sving=16 - 44 * d, skaerm_=ui_dage(dage[min(i, len(dage) - 1)], 'DET SAMME'), lk=(MAG, GULD, .38) if bag == 'gade' else (ROED, GULD, .38), ty=1040.)[0]
def s_trae(t, i, M0=None):
    """hverdagsting: bakspejlet med rapperen, og træet falder ned foran"""
def ansigt(t, b=1.0, fy=.36, n='bag2', d=0., fx=.80): return klip(n, max(t, 0) + d)
def s_spejl(t, t0, n, d, bfx, bfy, b, v=MAG, h=GULD, antal_=0, s0=1.06, dz=.05, g=1.8):
    s = s0 + dz * (t - t0); O, M = spejl(t, klip(n, t - t0 + d), b, bfx, bfy, s, .5, .50 + .02 * math.sin(t), .6 * math.sin(t * 1.1), g); O = lys(O, t, v, h, .30, 1., .22, .5); O = bokeh(O, M, t)
    if antal_: O = smaa(O, t, M, antal_, 388, 806, 118, 120, 1.3)
    return O, M
@lru(None)
def oppe(a=.62, y0=300., y1=760.): return (1 - a * (1 - ss(y0, y1, YY)))[..., None].astype(f32)          # mørkere bag teksten
ARK = [(300, 892), (532, 710), (638, 822), (432, 1038)]          # brevets hjørner på sædet
def saede(M, t, nr=1):
    """førersædet med kasketten (den ægte stjerne i mærket) og opsigelsen"""
    O = vis('saede', M)[0]; u, a = skaerm(None, 'saede', M, 900, 640, lambda c: brev(c, nr), ARK); a = ss(.15, .5, (u @ LUM))[..., None] * 0 + a; bl_ = flade(lambda c: brev(c, nr), 900, 640); T = cv2.getPerspectiveTransform(np.float32([[0, 0], [900, 0], [900, 640], [0, 640]]), np.float32([pt(M, *p) for p in ARK])); q = cv2.warpPerspective((bl_ * 255).astype(np.uint8), T, (W, H), flags=cv2.INTER_AREA).astype(f32) / 255; O = O * (1 - q[..., 3:]) + q[..., :3]
    return lag(O, M, lambda c: (c.drawCircle(410, 674, 52, P((13, 12, 15))), c.drawCircle(410, 674, 51, P((150, 146, 156), 1., 2.4)), maerker.logo(c, 'mercedes-stjerne', 410, 674, 88, farve='#cfcad6', skygge=None)))
def s_saede(t, t0, nr=1):
    """opsigelsen på det tomme sæde: først kasketten, og så drejer kameraet ind på brevet"""
    u = t - t0; k = ss(.10, .62, u); s = 1.16 + .04 * u + .62 * k; M = matr('saede', s, bl(.54, .605, k), bl(.60, .655, k), -42 * k, 540, bl(990, 1120, k), frit=True); return lys(saede(M, t, nr), t, k=.20, styrke=.92, slag=.26, lampe=.35) * oppe(), M
def s_saede2(t, t0): u = t - t0; M = matr('saede', 1.12 + .05 * u, .5, .60, 1.2 * math.sin(t), 540, 890); return lys(saede(M, t), t, k=.24, styrke=.95, slag=.30, lampe=.35) * oppe(), M
def brev(c, nr):
    """selve ordene på arket (900 x 640)"""
    f = (24, 26, 44); n = 'caveat-700'
    if nr == 1: txt(c, 'JEG SIGER OP', 460, 300, 150, f, n); txt(c, 'Kør selv.', 60, 480, 104, f, n, just='v'); txt(c, 'Chaufføren', 850, 590, 120, f, 'reenie', just='h'); c.drawPath(sti([(500, 606), (640, 598), (860, 612)], False), P(f, .8, 5))
    else: g = (120, 22, 30); txt(c, 'JEG SIGER', 60, 250, 172, g, 'reenie', just='v'); txt(c, 'OGSÅ OP', 60, 420, 200, g, 'reenie', just='v'); txt(c, 'Den nye', 850, 575, 120, g, 'reenie', just='h'); c.drawPath(sti([(560, 596), (700, 588), (866, 600)], False), P(g, .8, 5))
@lru(None)
def _bi(): return til_skia(cv2.cvtColor(cv2.imread(ROD + 'bi.png', -1), cv2.COLOR_BGRA2RGBA))
def bi(I, t, t0, x, y, b=250):
    """humlen flyver ind gennem kabinen og sætter sig på spejlglasset præcis på ordet"""
    d = t - t0; k = np.clip((d + .42) / .42, 0, 1); 
    if k <= 0: return I
    e = 1 - k; xx = x + 620 * e ** 1.2 * math.cos(2.4 * e + .4) + (6 * math.sin(t * 60) * e + 3 * math.sin(t * 9)); yy = y - 520 * e * math.sin(2.8 * e + .5) + 6 * math.sin(t * 47) * e; s = b * (1 + 1.1 * e); im = _bi()
    fl = .74 + .26 * math.sin(t * 190)
    def g(c, sk=0): p = skia.Paint(AntiAlias=True); sk and p.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(0, 0, 0, 1).toColor(), skia.BlendMode.kSrcIn)); saet(c, im, xx + sk * (16 + 90 * e), yy + sk * (22 + 130 * e), s, -8 + 30 * e + 4 * math.sin(t * 8), p=p, sx=1)
    q = flade(lambda c: g(c, 1))[..., 3:]; q = sloer(np.repeat(q, 3, 2), 7 + 30 * e, 4)[..., :1]; I = I * (1 - .6 * q); q = flade(g); return oven(I, cv2.blur(q, (1 + int(40 * e), 1 + int(18 * e))) if e > .05 else q)
def penge(I, t, tider, x, y, spred, b, seed=3, M=None): return lag(I, None, lambda c: seddel.bunke(c, t, tider, x, y, spred, b, (1000,), seed))
def sedler_rude(I, t, tider, mk):
    """tusindlapper, der blæser mod forruden og bliver hængende: små og langt væk, og så klask"""
    def g(c):
        for i, t0 in enumerate(tider):
            d = t - t0; k = np.clip((d + .40) / .40, 0, 1); r = np.random.default_rng(70 + i * 7); x, y = r.uniform(190, 890), r.uniform(690, 1190)
            if k <= 0: continue
            e = 1 - k; z = 1 / (1 + 7 * e); xx, yy = 540 + (x - 540) * z + 60 * e * math.sin(8 * e + i), 900 + (y - 900) * z + (26 * max(d, 0)); w = math.exp(-5 * max(d, 0)) * math.sin(d * 34 + i); seddel.en(c, xx, yy, 440 * z * (1 + .05 * math.exp(-14 * max(d, 0)) * (d > 0)), 1000, rz=r.uniform(-38, 38) + 190 * e * (1 if i % 2 else -1), rx=55 * e + 5 * w, ry=40 * e * math.sin(i) + 6 * w, boej=.05 + .16 * e + .03 * math.sin(t * 9 + i), fase=t * 3 + i, a=min(1, k * 4), skygge=(10, 16, 14, .4) if e < .02 else None, n=(12, 3), amb=.55)
    q = flade(g); return I * (1 - q[..., 3:] * mk) + q[..., :3] * mk * .86
@lru(None)
def _dugskrift():
    """håndskriften i duggen: linje for linje, og hvor langt fingeren er nået"""
    L = [('Hver dag det samme', 0), ('kald det en', 1), ('hverdagsting', 2)]; q = []
    for s, i in L: a = flade(lambda c: txt(c, s, 540, 860 + i * 176, 150 if i else 128, (255, 255, 255), 'reenie', p=P((255, 255, 255), 1., 5)) or txt(c, s, 540, 860 + i * 176, 150 if i else 128, (255, 255, 255), 'reenie'))[..., 3]; b = bred(s, 150 if i else 128, 'reenie'); q.append((a, 540 - b / 2, 540 + b / 2, i))
    return q
def dug(t, t0, t1):
    s = 1.02 + .03 * (t - t0); M = matr('dug', s, .5, .5); I = vis('dug', M)[0]; O = lys(I, t, VIOL, GULD, .25, .78, .22, .5); m = np.zeros((H, W), f32); D = t1 - t0
    for a, x0, x1, i in _dugskrift(): k = np.clip((t - t0 - .02 - i * D * .30) / (D * .30), 0, 1); m = np.maximum(m, a * ss(x0 + (x1 - x0) * k + 26, x0 + (x1 - x0) * k - 6, XX) if k < 1 else a)
    k_ = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]; kant = np.clip(cv2.GaussianBlur(m, (0, 0), 5)[..., None] - k_, 0, 1); klar = np.clip(sloer(I, 26, 6) * 2.1 + .05, 0, 1.2) * np.array([1.15, .9, 1.05], f32); O = O * (1 - k_) + klar * k_; return O * (1 - .30 * kant) + .05 * kant
def blitzfoto(t, t0):
    """fartkameraets eget billede: sort-hvidt, tal i kanten og en ramme om det tomme førersæde"""
    u = t - t0; M = matr('atk', 1.10 + .10 * ss(0, .5, u), .51, .56, 0, 540, 1050); I = lag(vis('atk', M)[0], M, nummerplade); l = (I @ LUM)[..., None]; I = np.clip(np.power(l * 1.12, .92), 0, 1) * np.array([.97, 1., .98], f32); x, y = pt(M, *ATK['saede']); r = 74 * M[0, 0] * 2; k = tilbage(np.clip((u - .20) / .16, 0, 1))
    def g(c):
        txt(c, 'MÅLT 130 KM/T', 66, 588, 62, SH, 'barlow-condensed-800', just='v'); txt(c, 'GRÆNSE 50', 1014, 588, 62, SH, 'barlow-condensed-600', just='h')
        if k > 0: z = r * (2 - k); c.drawRect(R(x - z, y - z * .72, x + z, y + z * .72), P((255, 60, 50), min(1, k), 8)); c.drawRect(R(x - z - 4, y + z * .72 + 8, x - z + 366, y + z * .72 + 92), P((255, 60, 50), min(1, k))); txt(c, 'FØRER: INGEN', x - z + 14, y + z * .72 + 73, 69, SH, 'barlow-condensed-800', just='v', a=min(1, k))
    I = I * (1 - .66 * np.exp(-((XX - 540) / 330) ** 2 - ((YY - 1420) / 105) ** 2))[..., None]; I = oven(I, flade(g)); return I
ATK = dict(saede=(402, 524))
def nummerplade(c): c.drawRRect(RR(225, 878, 438, 929, 5), P((26, 26, 26), 1., 2.4)); txt(c, 'HVERDAG', 333, 923, 50, (16, 16, 16), 'barlow-condensed-800')
def nik(t, t0, t1):
    """nikkehunden: ja på 'loyaliteten' og nej på 'ironi'. Hovedet er et område i pladen, som flyttes blødt"""
    P_ = HUND; u = BEAT(t); ja = t < t1; a = math.sin(2 * math.pi * u); dx, dy = (0, 24 * a) if ja else (34 * math.sin(2 * math.pi * u * 1.5), 3 * a); rot = (3.5 * a if ja else 8 * math.sin(2 * math.pi * u * 1.5 + .4)); s = 1.05 + .035 * (t - t0); M = matr('hund', s, .5, .56); return _nik(M, dx, dy, rot)
HUND = dict(c=(324, 552), r=(140, 122))
def _nik(M, dx, dy, rot):
    p = plade('hund')[..., :3]; h, w = p.shape[:2]; cx, cy = HUND['c'][0] * 2, HUND['c'][1] * 2; rx, ry = HUND['r'][0] * 2, HUND['r'][1] * 2; x0, x1, y0, y1 = max(int(cx - rx * 1.5), 0), min(int(cx + rx * 1.5), w), max(int(cy - ry * 1.5), 0), min(int(cy + ry * 1.5), h); y, x = np.mgrid[y0:y1, x0:x1].astype(f32); d = np.hypot((x - cx) / rx, (y - cy) / ry); m = 1 - ss(.72, 1.32, d); r = math.radians(rot); py = cy + ry * .55; X, Y = x - cx, y - py; qx = cx + X * math.cos(r) + Y * math.sin(r) - dx * 2; qy = py - X * math.sin(r) + Y * math.cos(r) - dy * 2
    p = p.copy(); p[y0:y1, x0:x1] = cv2.remap(p, x + (qx - x) * m, y + (qy - y) * m, cv2.INTER_LINEAR); return cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32) / 255
def lygter(I, cx, cy, d, f=(1.0, .95, .85), b=1.):
    """to forlygter bagude i sidespejlet"""
    for s in (-1, 1): r = np.hypot(XX - cx - s * d, (YY - cy) * 1.0); I = I + (np.exp(-(r / (d * .22)) ** 2) * 1.6 + .30 * np.exp(-(r / (d * .75))))[..., None] * np.array(f, f32) * b
    return I
def scene(t):
    """hele filmen: et skud ad gangen, klippet på ordene. Giver billedet uden tekst"""
    # ---- omkvæd 1
    if t < 1.80: return s_start(t)
    if t < 3.62: return s_samme(t, ['MANDAG', 'TIRSDAG', 'ONSDAG', 'TORSDAG'], 1.80)
    if t < 4.62: O, M = s_spejl(t, 3.62, 'bag2', .55, *OEJ['bag2']); return fald(t, MT[0], 372, 505, 590, 0, I=O, ud=4.48)
    if t < 6.30:
        O, M = s_saede(t, 4.62); m = 1 - .90 * (ss(6.00, 6.05, t)) * (1 - ss(6.20, 6.27, t)); return O * m
    if t < 6.92: b = klip('bag1', t - 6.30 + .15); return fuld(t, b, .40, .52, 1.06 + .06 * (t - 6.3), 2.0)
    if t < 7.62: M = matr('skaerm', 1.10 + .10 * (t - 6.92), .5, .56, 0, 540, 1035); q = vis('skaerm', M); u, a = skaerm(None, 'skaerm', M, 1200, 700, ui_soeg(t)); O = lys(q[0], t); return O * (1 - a) + u * a + sloer(u * a, 40, 6) * .5
    if t < 9.25:
        O, M = kabine(t, gade_regn(t - 7.62), 1.24 - .05 * (t - 7.62), .5, .50); O = smaa(O, t, M, 1, *SPK, 62, 58); return fald(t, MT[1], 560, 505, 590, 1, I=O, ud=9.08, v0=-12)
    if t < 10.13: O, M = forrude(t, klip('torv', t - 9.25), 1.02 + .05 * (t - 9.25), .5, .5, 0., 1.0, .52, g=1.0); O = lys(O * np.array([.86, .88, 1.0], f32), t, k=.14, slag=.20, lampe=.5); O = smaa(O, t, M, 2, 520, 200, 112, 470, .7); return lag(O, None, lambda c: nav(c, 'TORVET', '0 M', y=1262))
    if t < 11.18: O, M = spejl(t, klip('maske', t - 10.13), 1.0, .52, .73, 1.10 + .08 * (t - 10.13), .5, .505, 0., 1.0, flip=False); O = lys(O, t, k=.25, slag=.22, lampe=.4); x, y = pt(M, 384, 690); return bi(O, t, 10.36, x + 20, y + 6, 235)
    if t < 13.46:
        O, M = s_saede2(t, 11.18); O = penge(O, t, [11.28, 11.44, 11.57, 11.70, 11.86, 12.04, 12.17, 12.30], 540, 960, (270, 210), 500, 5) if t < 12.36 or True else O; return fald(t, MT[2], 530, 505, 590, 2, I=O, ud=13.30)
    # ---- vers
    if t < 15.02:
        v = bl(50, 131, ss(13.75, 14.85, t)); M = matr('instrument', 1.06 + .10 * (t - 13.46), .5, .56, 1.2 * math.sin(t * 17) * ss(14.2, 14.9, t) * .3, 540, 1005); q = vis('instrument', M); u, a = skaerm(None, 'instrument', M, 1400, 560, ui_fart(t, v, blink=puls(t))); bla = ss(14.30, 14.72, t); w = .5 + .5 * math.sin(t * 2 * math.pi * 3.67); O = lys(q[0], t, bl(MAG, BLAA * (1.5 * w), bla), bl(GULD, BLAA * (1.5 * (1 - w)), bla), .55 + .35 * bla, 1 + .5 * bla); O = O * (1 - a) + u * a + sloer(u * a, 44, 6) * .5; return O + bla * (.20 * w * (1 - XX / W) + .20 * (1 - w) * XX / W)[..., None] * np.array([.10, .25, 1.], f32)
    if t < 15.80: w = .5 + .5 * math.sin(t * 2 * math.pi * 3.67); O, M = kabine(t, klip('blaa', t - 15.02), 1.36 + .06 * (t - 15.02), .47, .52, sving=34 * math.sin(t * 9), lk=(BLAA * 1.8 * w, BLAA * 1.8 * (1 - w), .85)); return O + (.14 * w * (1 - XX / W) + .14 * (1 - w) * XX / W)[..., None] * np.array([.1, .25, 1.], f32)
    if t < 16.62: O = blitzfoto(t, 15.80); return O + (1 - O) * np.clip(1.15 * math.exp(-(t - 15.80) * 9), 0, 1)
    if t < 17.70: O, M = s_spejl(t, 16.62, 'bag3', .20, *OEJ['bag3']); return fald(t, MT[3], 372, 505, 590, 3, I=O, ud=17.54, v0=-11)
    if t < 18.86: tn = ss(18.5, 18.56, t); O, M = siderude(t, studiebag(t), 1.03 + .05 * (t - 17.7), .5, .5, dx=40 - 70 * (t - 17.7), b=1.12, bfy=.325); return lys(O, t, ROED, MAG, .16 + .16 * tn, 1., .2, .5)
    if t < 19.62: M = matr('kop', 1.16 + .14 * (t - 18.86), KOP['f'][0], KOP['f'][1], 0, 540, 1080); O = lys(vis('kop', M)[0], t, k=.25); return lag(O, M, etiket)
    if t < 21.86: return dug(t, 19.62, 21.50)
    if t < 23.12: M = matr('skaerm', 1.10 + .10 * (t - 21.86), .5, .56, 0, 540, 1035); q = vis('skaerm', M); u, a = skaerm(None, 'skaerm', M, 1200, 700, ui_bars(t, math.exp(-4 * abs(t - 22.93)) if t > 22.8 else 0)); O = lys(q[0], t, slag=.5); return O * (1 - a) + u * a + sloer(u * a, 40, 6) * .7
    if t < 25.00: M = matr('instrument', 1.08 + .09 * (t - 23.12), .5, .56, 0, 540, 1005); q = vis('instrument', M); u, a = skaerm(None, 'instrument', M, 1400, 560, ui_hjerte(t)); O = lys(q[0], t, ROED, MAG, .7, 1.1, .55); return O * (1 - a) + u * a + sloer(u * a, 44, 6) * .7
    if t < 26.42: O, M = forrude(t, klip('scene2', (t - 25.0) * .5), 1.02 + .13 * (t - 25.0), .5, .5, 0., 1.0, .5, g=1.0); O = lys(O, t, GULD, GULD, .12, 1.05, .40, .4); return smaa(O, t, M, 4, 520, 200, 112, 470, .7)
    if t < 28.50: O, M = siderude(t, (klip('fake', t - 26.42) * .80).astype(np.uint8), 1.02 + .02 * (t - 26.4), .5, .5, b=1.12, bfy=.44 + .10 * float(np.clip((t - 26.42) / 1.25, 0, 1)), dx=90 - 85 * (t - 26.42)); O = lys(O, t, TEAL, MAG, .22, 1., .22, .5); return fake(O, t, M)
    if t < 29.72: k = ss(29.06, 29.26, t); O, M = forrude(t, gade_ren(t - 28.5, 1, 11, 0.), 1.03 + .04 * (t - 28.5)); return visker(lys(O, t, k=.14, slag=.18, lampe=.5), t, 29.02, 29.30, M)
    if t < 30.86: O, M = forrude(t, gade_regn(t - 29.72), 1.05); mk = 1 - vis('forrude', M)[1]; B = sedler_rude(np.zeros((H, W, 3), f32), t, [29.90, 30.03, 30.17, 30.30, 30.42, 30.54, 30.66], 1.); q = flade_sedler(t, [29.90, 30.03, 30.17, 30.30, 30.42, 30.54, 30.66]); O = O * (1 - q[..., 3:] * mk) + q[..., :3] * mk * .85; O = lys(O, t, k=.12, slag=.25, lampe=.4); return O
    if t < 32.02: O, M = siderude(t, klip('barber', t - 30.86), 1.02 + .05 * (t - 30.86), .5, .5, b=1.12); return lys(O, t, ROED, BLAA, .20, 1., .25, .4)
    if t < 33.02:
        O, M = siderude(t, klip('barber', t - 30.86), 1.08 + .06 * (t - 32.02), .5, .5, b=1.25); O = lys(O, t, ROED, BLAA, .20, 1., .2, .4); k = ss(32.30, 32.95, t); y = bl(1.35, -.35, k); f = ss(y - .30, y + .30, YY / H)[..., None]; return O * (1 - f * .97)          # en ny fade: billedet fader nedefra som siderne på en frisk klipning
    if t < 34.14: M = matr('skaerm', 1.08 + .08 * (t - 33.02), .5, .56, 0, 540, 1035); q = vis('skaerm', M); u, a = skaerm(None, 'skaerm', M, 1200, 700, ui_moede(t, 33.40)); O = lys(q[0], t, TEAL, GULD, .5); return O * (1 - a) + u * a + sloer(u * a, 40, 6) * .5
    if t < 35.56: O, M = forrude(t, dunkel(klip('koe', t - 34.14)), 1.02 + .04 * (t - 34.14), bfy=.52); O = lys(O, t, ROED, GULD, .14, .95, .3, .3); O = smaa(O, t, M, 4, 520, 200, 112, 470, .7); return lag(O, None, lambda c: nav(c, 'ANKOMST', '18:47', y=1262))
    if t < 37.24: return persienne(t, 35.56)
    if t < 39.56: return lys(nik(t, 37.24, 38.55), t, ROED if t > 38.7 else MAG, GULD, .30, 1.05, .25, .5)
    if t < 41.52: M = matr('instrument', 1.08 + .08 * (t - 39.56), .5, .56, 0, 540, 1005); q = vis('instrument', M); u, a = skaerm(None, 'instrument', M, 1400, 560, ui_garanti(t, 40.94)); O = lys(q[0], t, GULD, GULD if t < 40.94 else ROED, .55, 1.05); return O * (1 - a) + u * a + sloer(u * a, 44, 6) * .55
    if t < 43.92: return sidespejl(t, 41.52)
    # ---- omkvæd 2: der er kommet en ny chauffør, og så siger han også op
    if t < 45.44: return lys(ny_chauffoer(t, 43.92), t, MAG, GULD, .05, 1.0, .12, .2)
    if t < 47.26: return s_samme(t, ['FREDAG', 'LØRDAG', 'SØNDAG', 'MANDAG'], 45.44, 'morgen')
    if t < 48.26: O, M = kabine(t, klip('morgen', t - 47.26), 1.24, .5, .50, lk=(ROED, GULD, .45)); O = smaa(O, t, M, 4, *SPK, 62, 58); return fald(t, MT[4], 560, 505, 590, 4, I=O, ud=48.12)
    if t < 49.94: O, M = s_saede(t, 48.26, 2); m = 1 - .90 * (ss(49.64, 49.69, t)) * (1 - ss(49.84, 49.91, t)); return O * m
    if t < 50.60: return fuld(t, klip('bag1', t - 49.94 + 1.6), .42, .52, 1.10 + .06 * (t - 49.94), 2.0)
    if t < 51.26: M = matr('skaerm', 1.12 + .10 * (t - 50.6), .5, .56, 0, 540, 1035); q = vis('skaerm', M); u, a = skaerm(None, 'skaerm', M, 1200, 700, ui_soeg(t)); O = lys(q[0], t, VIOL, GULD); return O * (1 - a) + u * a + sloer(u * a, 40, 6) * .5
    if t < 52.88: O, M = kabine(t, gade_regn(t - 51.26), 1.24 - .05 * (t - 51.26), .5, .50); O = smaa(O, t, M, 5, *SPK, 62, 58); return fald(t, MT[5], 560, 505, 590, 5, I=O, ud=52.72, v0=-12)
    if t < 53.76: O, M = forrude(t, klip('torv2', t - 52.88), 1.02 + .05 * (t - 52.88), .5, .5, 0., 1.0, .52, g=1.0); O = lys(O * np.array([.86, .88, 1.0], f32), t, k=.14, slag=.20, lampe=.5); return O
    if t < 54.84: O, M = spejl(t, klip('maske', t - 53.76), 1.0, .52, .73, 1.10 + .08 * (t - 53.76), .5, .505, 0., 1.0, flip=False); O = lys(O, t, k=.25, slag=.22, lampe=.4); x, y = pt(M, 384, 690); return bi(O, t, 54.00, x + 20, y + 6, 235)
    if t < 55.76: O, M = s_saede2(t, 54.84); return penge(O, t, [54.92, 55.08, 55.21, 55.34, 55.50, 55.68], 540, 960, (270, 210), 500, 5)
    return s_start(t)
def _boej(X, Y, cx, cy, rx, ry, gr, dx=0., dy=0., p=2.2):
    """et blødt område af billedet drejes gr grader og flyttes (dx, dy). Udenfor er alt stille"""
    m = np.exp(-(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2) ** p); return m, math.radians(gr), dx, dy
@lru(None)
def _nyp():
    P_ = cv2.imread(ROD + 'npl/ny.png', -1); G_ = cv2.imread(ROD + 'npl/ny_glas.jpg'); return P_[..., [2, 1, 0, 3]].copy(), G_[..., ::-1].copy()
def ny_chauffoer(t, t0):
    """den nye chauffør: ægte billede, ægte gade. Han retter rattet, trækker vejret og lader hovedet falde på FUCK"""
    u = t - t0; P_, G_ = _nyp(); s = 1.075 + .030 * u; k = W / 704 * s; rx = 1.6 * math.sin(t * 9.1) + 1.0 * math.sin(t * 15.7); ry = 1.8 * math.sin(t * 7.3 + 1) + 1.1 * math.sin(t * 17.9); ox = 540 - 366 * k + rx; oy = 960 - 628 * k + ry + 58; X = (XX - ox) / k; Y = (YY - oy) / k          # billedets sted i pladen, med en håndholdt rystelse
    fald_ = ss(44.52, 44.86, t) + .22 * math.exp(-(t - 44.86) * 7) * math.sin((t - 44.86) * 20) * (t > 44.86); suk = ss(43.95, 44.40, t) - 1.5 * ss(44.46, 44.90, t); rat = 2.6 * math.sin(u * 3.3 + .4) + .5 * math.sin(u * 9.)
    mx, my = X.copy(), Y.copy()
    for (m, a, dx, dy), (px, py) in ((_boej(X, Y, 200, 520, 215, 235, 3.1 * fald_, 1.0 * fald_, 3.0 * fald_), (178, 735)), (_boej(X, Y, 545, 800, 150, 150, rat, p=3.), (545, 800)), (_boej(X, Y, 190, 900, 330, 190, 0, 0, -2.6 * suk, p=1.6), (0, 0))):
        vx, vy = X - px, Y - py; c, s_ = math.cos(-a), math.sin(-a); mx += m * (vx * c - vy * s_ - vx - dx); my += m * (vx * s_ + vy * c - vy - dy)
    q = cv2.remap(P_, mx * 2, my * 2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32) / 255; g = cv2.remap(G_, X * 2, Y * 2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32) / 255
    b = klip('lygter', u + .1); x, y = ox + 512 * k, oy + 585 * k; B = laeg(b, x + rx * .6, y + ry * .6, 500 * k, .5, .54); a = q[..., 3:]
    # gadelygterne stryger hen over ham, forfra og bagud, som når bilen kører under dem
    L = np.zeros((H, W, 1), f32)
    for i in range(-1, 4): f = (u - .05 - i * .5454) / .62; x_ = 1250 - 1500 * f; L += (np.exp(-((XX + .35 * (YY - 960) - x_) / 210) ** 2) * (1. if 0 < f < 1 else 0) * min(1, max(0, f) * 6) * min(1, max(0, 1 - f) * 6))[..., None]
    I = q[..., :3]; l = (I @ LUM)[..., None]; I = np.power(np.clip(I, 0, 1), 1.22) * (.66 + .74 * L * np.array([1.0, .84, .62], f32)); l = (I @ LUM)[..., None]; I = I * .86 + .14 * l; I = I / (1 + .30 * np.maximum(I - .45, 0) * 2); O = I + (B * 1.15 + g * (.55 + .5 * L)) * (1 - a); O = O + sloer(B * (1 - a), 34, 6) * .30
    d = ss(120, 620, YY)[..., None]; return O * (.22 + .78 * d) * (1 - .35 * ss(1560, 1900, YY))[..., None]
OEJ = dict(bag2=(.735, .385, 1.55), bag3=(.735, .435, 1.55))
def fuld(t, I, fx, fy, s, g=1., v=MAG, h=GULD, k=.45):
    """et klip i hele skærmen, i bilens farver"""
    h_, w_ = I.shape[:2]; b = max(W, H * w_ / h_) * s; fx = float(np.clip(fx, W / 2 / b, 1 - W / 2 / b)); hh = b * h_ / w_; fy = float(np.clip(fy, H / 2 / hh, 1 - H / 2 / hh)); return lys(laeg(I, 540, 960, b, fx, fy, 0, g), t, v, h, k, 1., .25, .5)
KOP = dict(f=(.56, .58), et=(412, 664, 132, 1.2))
def etiket(c): x, y, b, r = KOP['et']; c.save(); c.translate(x, y); c.rotate(r); c.skew(0, .055); c.drawRect(R(-76, -118, 76, 118), P((15, 15, 16))); c.drawRect(R(-70, -112, 70, 112), P((222, 214, 200), .85, 1.6)); c.drawRect(R(-66, -108, 66, 108), P((222, 214, 200), .5, .7)); c.save(); c.clipRect(R(-66, -104, 66, -4)); maerker.logo(c, 'jack-daniels', 0, -34, 180, skygge=None); c.restore(); txt(c, 'TENNESSEE', 0, 40, 19, (226, 220, 208), 'barlow-condensed-600'); txt(c, 'WHISKEY', 0, 74, 33, (226, 220, 208), 'barlow-condensed-800'); c.restore()
def fake(O, t, M):
    """neonskiltet på ruden: ægte skrift, der tænder på ordet"""
    k = 0 if t < 28.28 else (1 if (t > 28.42 or int(t * 30) % 2) else .3)
    if k <= 0: return O
    x, y = pt(M, 396, 700); q = flade(lambda c: (c.save(), c.translate(x, y), c.rotate(-5), txt(c, 'FAKE', 0, 90, 300, p=P((255, 70, 170), 1., 16)), c.restore())); w = flade(lambda c: (c.save(), c.translate(x, y), c.rotate(-5), txt(c, 'FAKE', 0, 90, 300, p=P((255, 225, 245), 1., 6)), c.restore())); return O * (1 - .25 * k) + k * (sloer(q[..., :3], 34, 6) * 1.5 + sloer(q[..., :3], 9, 3) * .9 + w[..., :3])
def flade_sedler(t, tider):
    def g(c):
        for i, t0 in enumerate(tider):
            d = t - t0; k = np.clip((d + .40) / .40, 0, 1); r = np.random.default_rng(70 + i * 7); x, y = r.uniform(210, 870), r.uniform(720, 1180)
            if k <= 0: continue
            e = 1 - k; z = 1 / (1 + 7 * e); w = math.exp(-5 * max(d, 0)) * math.sin(d * 34 + i); seddel.en(c, 540 + (x - 540) * z + 60 * e * math.sin(8 * e + i), 900 + (y - 900) * z + 26 * max(d, 0), 450 * z, 1000, rz=float(r.uniform(-38, 38) + 190 * e * (1 if i % 2 else -1)), rx=55 * e + 6 * w, ry=40 * e * math.sin(i) + 7 * w, boej=.05 + .16 * e + .02 * math.sin(t * 9 + i), fase=t * 3 + i, a=float(min(1, k * 4)), skygge=(10, 16, 14, .4) if e < .02 else None, n=(12, 3), amb=.6)
    return flade(g)
def visker(O, t, t0, t1, M):
    """ruden er sløret af regn, og viskeren gør den skarp i ét strøg"""
    q = vis('forrude', M)[1]; mk = 1 - q; cx, cy, r = 540., 1560., 1180.; k = np.clip((t - t0) / (t1 - t0), 0, 1); k = k * k * (3 - 2 * k); v = bl(-62, 62, k); A = np.degrees(np.arctan2(XX - cx, cy - YY)); torn = ss(v + 1.2, v - 1.2, A)[..., None] if k < 1 else np.ones((H, W, 1), f32); torn = torn if t > t0 else np.zeros((H, W, 1), f32); S_ = sloer(O, 24, 6); d = _draaber(); S_ = np.clip(S_ + d * .22, 0, 1); O = O * (1 - mk) + (S_ * (1 - torn) + O * torn) * mk
    if 0 < k < 1: a = math.radians(v); x1, y1 = cx + r * math.sin(a), cy - r * math.cos(a); x0, y0 = cx + 330 * math.sin(a), cy - 330 * math.cos(a); b = flade(lambda c: c.drawLine(x0, y0, x1, y1, P((6, 6, 8), 1., 30)))[..., 3:]; O = O * (1 - cv2.blur(b, (15, 9)).reshape(H, W, 1) * mk)
    return O
@lru(None)
def _draaber():
    r = np.random.default_rng(4)
    def g(c):
        for _ in range(900): x, y, s = r.uniform(0, W), r.uniform(0, H), r.gamma(2., 3.2) + 1.5; c.drawOval(R(x - s, y - s * 1.2, x + s, y + s * 1.2), P((255, 255, 255), .55)); c.drawOval(R(x - s * .7, y - s * 1.0, x + s * .7, y + s * .3), P((0, 0, 0), .5))
    return flade(g)[..., :3]
def persienne(t, t0):
    """jalousi er også persienner: de klapper i på ordet, og øjnene er væk"""
    B = _jpg(ROD + 'pl2/o_persienne.png'); B = klip('persienne', t - t0) if B is None else B; O, M = siderude(t, B, 1.04 + .04 * (t - t0), .5, .5, b=1.22 + .10 * (t - t0), bfy=.55); O = lys(O, t, GULD, TEAL, .22, 1., .2, .4); k = ss(36.50, 36.58, t)
    if k > 0:
        q = 1 - vis('siderude', M)[1]; n = 46; f = ((YY + 6) % n) / n; l = .30 + .55 * np.maximum(np.sin(np.pi * np.clip(f * 1.08, 0, 1)), 0) ** .7; sk = np.where(f > .93, .05, l); L_ = (sk * (.62 + .25 * puls(t)))[..., None] * np.array([1.0, .86, .62], f32); y = bl(500, 1500, k); m = (YY < y)[..., None] * q; m = m * (1 - .0); O = O * (1 - m) + L_ * m
    return O
def sidespejl(t, t0):
    """venner i spejlet kan være fjender: lygterne kommer nærmere for hvert slag, og på ordet bliver alt rødt"""
    e = t > 43.10; s = 1.42 + .07 * (t - t0) + (.14 if e else 0); M = matr('sidespejl', s, .425, .53, .8 * math.sin(t * 1.3), 540, 935); q = vis('sidespejl', M); hj, (x0, y0, x1, y1) = rude('sidespejl'); cx, cy = pt(M, (x0 + x1) / 2, (y0 + y1) / 2); k = M[0, 0] * 2; B = laeg(_jpg(ROD + 'pl2/o_gade.png') if antal('gade') == 0 else klip('gade', 2.4 - (t - t0) % 2.4), cx, cy - 10, (x1 - x0) * k * 1.25, .5, .53); i = min(BEAT(t) - BEAT(t0), 5); d = 14 + 9 * int(i) + (36 if e else 0); B = lygter(B * (.75 if not e else .5), cx, cy + 26 * k, d * k * .62, b=1.) ; B = tint(B, (1.6, .16, .12), .75) if e else B; O = bagved(q, B); O = lys(O, t, ROED if e else MAG, ROED if e else GULD, .7 if e else .25, 1., .25, .3)
    def g(c): w = x1 - x0; txt(c, 'VENNER I SPEJLET', (x0 + x1) / 2, y1 - (y1 - y0) * .20, w * .115, (250, 246, 238), 'barlow-condensed-800', .96); txt(c, 'KAN VÆRE FJENDER', (x0 + x1) / 2, y1 - (y1 - y0) * .20 + w * .115, w * .115, (250, 246, 238) if not e else (255, 210, 200), 'barlow-condensed-800', .96)
    return lag(O, M, g)
# ---------- overgange: kameraet drejer hovedet (whip), lyset slår (blink) eller går tæt på
WHIP = {6.30: 1, 10.13: -1, 17.70: 1, 26.42: 1, 30.86: 1, 35.56: 1, 37.24: -1, 50.60: 1, 55.76: -1}; ZOOM = {1.80: 1, 11.18: 1, 19.62: 1, 25.00: 1, 33.02: 1, 41.52: 1, 45.44: 1, 53.76: 1}; BLINK = {4.62, 7.62, 13.46, 21.86, 29.72, 39.56, 43.92, 48.26, 52.88}
def skift(I, t):
    for c, r in WHIP.items():
        d = t - c
        if abs(d) < .10: k = 1 - abs(d) / .10; dx = r * (-1 if d < 0 else 1) * 520 * k ** 2; b = int(260 * k ** 1.3) | 1; I = cv2.warpAffine(I, np.float32([[1, 0, -dx if d < 0 else dx], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REFLECT); return cv2.blur(I, (b, 1))
    for c, r in ZOOM.items():
        d = t - c
        if 0 <= d < .14: k = (1 - d / .14) ** 2; z = 1 + .22 * k; return cv2.warpAffine(I, np.float32([[z, 0, 540 * (1 - z)], [0, z, 900 * (1 - z)]]), (W, H))
    for c in BLINK:
        d = t - c
        if 0 <= d < .16: return I * (1 + 1.1 * (1 - d / .16) ** 2)
    return I
# ---------- teksten på loftet
FR = lambda a: [([r.strip() for r in x[0].split('/')],) + tuple(x[1:]) for x in a]
OM = lambda d: [('STÅR OP, TÆNKER / *FUCK* *DET* *HELE*', 1.86 + d), ('HVER DAG DET / *SAMME,* *JA*', 3.24 + d), ('KALD DET EN', 4.60 + d, dict(cap=(124, 124))), ('CHAUFFØREN HAN HAR / LIGE *SAGT* *OP*', 6.23 + d), ('SÅ VI STRESSER / OM EN *NY,* *JA*', 7.57 + d), ('KALD DET EN', 9.20 + d, dict(cap=(124, 124))), ('FANG MIG PÅ / *TORVET*', 10.05 + d), ('MED EN *BRUMBASSE* / I MUNDEN', 11.12 + d), ('OG NOGEN *KLIP* / KLAPPER PÅ', 12.13 + d), ('DET ER EN', 13.40 + d if not d else 99, dict(cap=(124, 124)))]
D = 43.64
FRA = FR(OM(0) + [('NORMALT VI OVERTRÆDER / *LOVEN*', 14.97), ("GIR' EN FUCK / FOR EN *STRAF,* *JA*", 16.32), ('KALD DET EN', 17.68, dict(cap=(124, 124))), ("SENT OM NATTEN / IND' I *STUDIET*", 18.80), ('MED EN / *JACK* *D*', 19.57), ('SKRIVER / *POESI*', 20.42), ('HVERT RIM HAR JEG / *GENNEMTÆNKT*', 21.80), ('FUCK EN / *TOPLINE*', 22.62), ('JEG HAR / *BARS*', 23.09), ('JEG VIL / *INDSPILLE*', 24.03),
    ("MEGET PÅ MIT / *HJERT'*", 24.77), ('SÅ DE ORD KOMMER / *LIGE* *TIL*', 26.34), ("KA' IKK' LÆNGER' / GI' EN *FUCK*", 27.54), ('FOR DE FOLK, / DE ER *FAKE*', 28.50), ('NU ER JEG FULD / *FOKUSERET*', 29.72), ('PÅ KUN AT / *GET* *PAID*', 30.68), ('KOMMER UD AF / *BARBERSHOPPEN*', 31.90), ('MED EN FRISK / NY *FADE*', 33.02), ('HAR ET MØDE / *KLOKKEN* *SEKS*', 34.09), ('MEN JEG KOMMER / NOK *LATE*', 35.18), ('FUCK DET HATE OG DERES / *JALOUSI*', 37.20),
    ("KA' MÆRK' / *LOYALITETEN*", 38.34), ('ER BLEVET / *IRONI*', 39.55), ("DERS' BRORMANDS ORD HAR / IKK' NOGEN *GARANTI*", 41.52), ('FOR NOGEN GANGE ER / *VENNER*', 42.71), ('VIRKELIG DIN / *ENEMIES*', 43.56)] + OM(D))
OT = [(w, t) for w, t in ORD if not w.lower().startswith('hverdagsting')]; nT = sum(len(r.split()) for f in FRA for r in f[0]); assert nT == len(OT), (nT, len(OT)); assert len(MT) == 7
def laesbar(OT, FRA, mindst=.36, hoejst=.20, luft=.065):
    """hvert ord skal kunne ses i mindst .36 s: linjen bliver stående, til den næste begynder, og de sidste ord kommer højst .20 s før stemmen"""
    T = [t for _, t in OT]; F2 = []; j = len(T); naeste = None
    for x in FRA[::-1]:
        n = sum(len(r.split()) for r in x[0]); i = j - n; e = min(x[1], SEK - .05) if naeste is None else min(x[1] + .06, naeste - .034); graense = e - mindst + .034
        for q in range(j - 1, i - 1, -1): T[q] = max(min(T[q], graense), OT[q][1] - hoejst); graense = T[q] - luft
        naeste = T[i]; F2.append((x[0], e) + tuple(x[2:])); j = i
    return [(w, t) for (w, _), t in zip(OT, T)], F2[::-1]
OT2, FRA2 = laesbar(OT, FRA); TX = Fraser(OT2, FRA2, y=206, cap=(80, 158), max=950, luft=44, ind=.09, ud=.07)
def tekst(I, t):
    q = TX.nu(t)
    if not q: return I
    a = flade(lambda c: (c.translate(0, -130), TX.tegn(c, t, farve=(255, 255, 255), glid=12)), W, 560)[..., 3:]; B = I[130:690]; l = cv2.blur(B @ LUM, (61, 61))[..., None]; B = B * (1 - .45 * ss(.22, .55, l) * np.clip(sloer(np.repeat(a, 3, 2), 22, 4) * 1.6, 0, 1)); f = np.array(CREME, f32) / 255; g = sloer(np.repeat(a, 3, 2), 16, 4)
    I[130:690] = B * (1 - a) + f * a + g * (1 - a) * np.array([.16, .10, .13], f32) * (1 + .6 * puls(t)); return I
def outro(I, t):
    """tre små duftetræer: LIKE, FØLG og SKRIV, ét pr. slag"""
    for i, s in enumerate((('LIKE',), ('FØLG',), ('SKRIV',))):
        t0 = 53.03 + i * .5455; I = fald(t, t0, (212, 540, 868)[i], 912 + (0, 34, 0)[i], 300, (4, 0, 2)[i], s, ('@hjerte', '@plus', '@boble')[i], I, 330, ud=56.46, v0=(9, -8, 9)[i], h=1400)
    return I
def billede(n):
    n %= N; t = n / 30; I = skift(scene(t).astype(f32), t)
    r = np.array([math.sin(t * 2.9) + .5 * math.sin(t * 7.1 + 1), math.sin(t * 3.7 + 2) + .5 * math.sin(t * 8.3)]) * 2.2 * ss(0, .5, min(t, SEK - t)); z = 1.006 + .010 * puls(t, 6); I = cv2.warpAffine(I, np.float32([[z, 0, 540 * (1 - z) + r[0]], [0, z, 960 * (1 - z) + r[1]]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if t > 55.76: I = fald(t, MT[6], 540, 620, 520, 6, I=I, ud=56.46, v0=10) if t < 56.72 else I
    if t > 52.8: I = outro(I, t)
    I = tekst(np.ascontiguousarray(I), t); I = finish(I, n, t)
    if t < 3.7: na = ss(-.02, .20, t); I = I * (1 - na) + lag(I, None, lambda c: F16.note(c, t, 'POV: chaufføren har sagt op', y=1290, til=3.6, st=44)) * na          # toner blødt ind, så loopet ikke hopper
    I = lag(I, None, lambda c: F16.vand(c, 1445, (255, 255, 255), .34, 38, kant=(0, 0, 0))); return (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__': F16.koer(billede, N)

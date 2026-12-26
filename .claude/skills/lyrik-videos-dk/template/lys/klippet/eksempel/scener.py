# ------------------------------------------------------------ scenerne. Hver giver et lineaert billede (H, W, 3)
def aab(v, h, t, t0, B=None, sp=.4, dyb=260, M=None, lys_=1.15, form=(BH, BW)):
    """foer t0: saksens spor vokser. Efter t0: hullet er der, og B ligger bagved"""
    if t < t0: return snit(h.C, d_(t, t0 - sp, t0), form)[0] if t > t0 - sp else None
    if B is not None: v.bag(B, dyb, M, lys_, glod_i(t, t0))
    return h.m
def saksen(v, h, t, t0, sp=.55, l=900.):
    """saksen koerer ind, foelger omridset og er vaek igen lige efter t0"""
    if t0 - sp - .10 < t < t0 + .12: saks_paa(v, snit(h.C, min(.999, max(.02, d_(t, t0 - sp, t0))), (8, 8))[1], t, l, 1 - ud(d_(t, t0, t0 + .12)) if t > t0 else ud(d_(t, t0 - sp - .10, t0 - sp + .02)))
def hop(t, t0, k=9., f=30.): return math.exp(-k * (t - t0)) * math.sin(f * (t - t0)) if t > t0 else 0.
# ---- 1 katten og musen
@cache
def kat_():
    q = ('kat', .60, .50, .80); I = P(*q, lys_=1.25, kontrast=1.05); h = KH(AL(*q), 5, 10); x, y = SK_(196, 1786); u = np.linspace(math.pi, 0, 11); bue = [(x + 132 * math.cos(a), y - 190 - 150 * math.sin(a)) for a in u]; g = Hul([np.float64([(x - 134, y + 2)] + bue + [(x + 136, y)])]); return I, h, g, F('er_0', .57, .30, .50, varm=.2, lys_=1.9, maet=1.2)
@cache
def glod_(): Y, X = np.mgrid[0:600, 0:520].astype(f32); d = np.hypot((X - 260) / 230, (Y - 420) / 330); g = np.clip(1.15 - d, 0, 1)[..., None]; return np.clip(g * f32((255, 178, 74)) + 18, 0, 255).astype(np.uint8), np.ones((600, 520), f32) * (np.abs(X - 260) < 200)
def mus(v, t):
    """kigger ud, loeber ud, og tilbage, da katten springer"""
    J, al = mus_(); hh, ww = al.shape; K = [(.45, 196, 0), (.95, 196, 0), (1.25, 250, 0), (1.85, 760, 1), (2.02, 780, 0), (2.42, 250, 0), (2.60, 150, 0)]
    if t < .10 or t > 2.75: return None
    x = float(np.interp(t, [k[0] for k in K], [k[1] for k in K])); hoej = t < 1.12 or t > 2.0; op = -16 * abs(math.sin(t * 26)) * (1.2 < t < 2.5); s = .86 * (ud(d_(t, .10, .34)) if t < 1 else 1) * (1 - .25 * d_(t, 2.42, 2.7)); y = 1752 + op + 40 * (1 - ud(d_(t, .10, .34)) if t < 1 else 0); ryst = 3 * math.sin(t * 60) if t < 1.2 else 5 * math.sin(t * 26)
    if t < 1.12: hoej = False                                                              # han kigger ud mod os
    return J, al, flyt(x, y) @ drej(ryst) @ skal(s if hoej else -s, s) @ flyt(-ww * .32, -hh * .62), t > 2.40 or t < 1.05
def s1(t):
    I, h, g, B = kat_(); a, b = 0., 3.0; tt, tj = ot(0, 6) - .02, ot(0, 8) - .02; v = Visning(t, kam(t, a, b, (1.03, 1.08), slag=0), lampe(t, 820, 170)); m = g.m; k = aab(v, h, t, tt, None, .34); v.bag(B, 260, None, 1.25, .75)
    if k is not None: m = np.maximum(m, k)
    q = mus(v, t)
    J = glod_(); v.lag(J[0], J[1], flyt(MARG + 196 - 260, MARG + 1620 - 300), 200, 1.5 + .3 * puls(t), 0.)
    if q and q[3]: v.lag(q[0], q[1], flyt(MARG, MARG) @ q[2], 60, 1.0, .35)
    v.print(I, m)
    if q and not q[3]: v.ting(q[0], q[1], q[2], 26, 1.15, .6)
    if t >= tt:
        u = d_(t, tt, tj); e = u ** .8; r = max(0, t - tj - .06); v.stykke(I, h, -270 * e + 60 * min(1, r * 6) + 80 * r, -150 * math.sin(math.pi * u) + 40 * u + 2600 * r * r, rz=-15 * e + 26 * r, ry=-10 * math.sin(math.pi * u), hoejde=150 * math.sin(math.pi * u) + 40 + 200 * r)
    return v.L
# ---- 2 opmaerksomhed: hele salen peger paa hullet
@cache
def publ_():
    q = ('publ', .52, .47, .80); I = P(*q, lys_=1.7, kontrast=1.15); z = ('foto-01', *_om('foto-01', 742, 700, 540, 1330, .93)); h = KH(AL(*z), 7, 30); return I, h, person('foto-01', 742, 690, 540, 1325, 1.0, lys_=1.35)
def s2(t):
    I, h, B = publ_(); a, b = 3.0, 5.4; t0 = ot(1, 3) - .03; tv = ot(1, 7); v = Visning(t, kam(t, a, b, (1.03, 1.10), y=(0, 40)), lampe(t, 540, 260, 1.1)); k = aab(v, h, t, t0, B, .34, 240, om_(drej(1.6 * math.sin((t - t0) * 2.2)), 540, 900)); v.print(I, k); return fald(v, I, h, t, t0, 21, vx=-190).L
# ---- 3 komplimenter: blomsterne er klippet ud, og der bliver ved med at komme flere
@cache
def buket_():
    q = ('buket', .52, .49, .72); I = P(*q, lys_=.80, kontrast=1.25); m = AL(*q); m[int(PK('buket', [(0, 925)], *q[1:])[0][1]):] = 0; h = KH(m, 7, 26); return I, h, F('rose', .48, .42, .55, lys_=1.35)
def s3(t):
    I, h, B = buket_(); a, b = 5.4, 7.8; t0 = ot(2, 5) - .03; v = Visning(t, kam(t, a, b, (1.02, 1.09), y=(0, 20)), lampe(t)); k = aab(v, h, t, t0, B, .4, 260, flyt(0, 60) @ drej(9 * (t - t0))); v.print(I, k); fald(v, I, h, t, t0, 8, vx=210)
    for j in range(9):                                                                       # "det hun vant til": nye buketter hele tiden
        tt = ot(2, 6) - .10 + j * .105
        if t > tt: r = np.random.default_rng(60 + j); u = t - tt; fald(v, I, h, u + 9, 9., 60 + j, vx=(-1) ** j * 120, op=-300, g=2600) if False else v.stykke(I, h, r.uniform(-430, 430), -1500 + 1500 * u + 1500 * u * u, rx=40 * math.sin(u * 5 + j), ry=70 * math.sin(u * 4 + j * 2), rz=r.uniform(-60, 60) + 90 * u * (-1) ** j, hoejde=120 + 60 * j)
    return v.L
# ---- 4 og 5 ansigtet: klippet ud, og saa er der nok af dem
@cache
def ansigt_():
    q = ('ansigt', .557, .3525, .64); I = P(*q, lys_=.86, kontrast=1.25); h = Hul([PK(q[0], oval(537, 612, 176, 288, 26, 2, 4, .012), *q[1:])]); return I, h, F('ansigt', .55, .40, .34, varm=.80, maet=.6)
def s4(t):
    I, h, B = ansigt_(); a, b = 7.8, 10.8; t0 = ot(3, 8) - .03; v = Visning(t, kam(t, a, b, (1.02, 1.10), y=(0, 30)), lampe(t)); k = aab(v, h, t, t0, B, .55, 300, flyt(0, 130) @ skal(1.0 + .06 * (t - t0))); v.print(I, k); fald(v, I, h, t, t0, 5); saksen(v, h, t, t0); return v.L
BUNKE = [(-.02, -250, 250, -24), (.10, 270, 90, 17), (.22, -30, 420, -6), (.34, -330, -40, 32), (.46, 330, 470, -28), (.58, 40, 120, 9), (.70, -240, 520, 21), (.80, 280, -90, -14), (.90, -90, 300, -33), (1.0, 150, 330, 12)]
def s5(t):
    I, h, B = ansigt_(); a, b = 10.8, 12.0; v = Visning(t, kam(t, a, b, (1.12, 1.0), y=(30, 60)), lampe(t)); v.bag(B, 300, flyt(0, 130), 1.1, .6); v.print(I, h.m)
    for j, (dt, x, y, g) in enumerate(BUNKE):
        u = t - (a + dt)
        if u > -.10: e = (1 - d_(u, -.10, 0)) ** 1.6; v.stykke(I, h, x, y - 700 * e, rz=g + 30 * e * (-1) ** j, rx=25 * e, sk=.94, hoejde=16 + 500 * e)
    return v.L
# ---- 6 x-fyren og hans to telefoner
PAR = [(555, 375), (565, 340), (580, 312), (610, 292), (650, 288), (688, 306), (702, 350), (697, 400), (682, 442), (735, 506), (770, 556), (780, 620), (768, 700), (738, 750), (742, 855), (734, 890), (733, 1000), (736, 1150), (734, 1280), (752, 1470), (500, 1470), (480, 1300), (455, 1100), (449, 950), (458, 880), (452, 856), (400, 872), (330, 914), (312, 952), (274, 938), (272, 904), (300, 878), (340, 828), (400, 768), (430, 658), (468, 538), (548, 488), (548, 440), (558, 418)]
@cache
def par_():
    q = ('par', .53, .325, .68); return P(*q, lys_=1.0), Hul([PK(q[0], PAR, *q[1:])]), F('er_0', .60, .46, .42, varm=.25, lys_=1.7, maet=1.15)
def s6(t):
    I, h, B = par_(); a, b = 12.0, 14.4; t0 = ot(5, 1) - .02; v = Visning(t, kam(t, a, b, (1.03, 1.07)), lampe(t, 860, 190)); k = aab(v, h, t, t0, B, .36, 300, flyt(60 * math.sin(t), 0)); v.print(I, k); fald(v, I, h, t, t0, 3, vx=260, op=200, rz=60)
    for k, (tt, x, y, g) in enumerate(((ot(5, 4), 290, 1300, -9), (ot(5, 5), 775, 1340, 8))):
        if t > tt - .12:
            u = d_(t, tt - .12, tt); e = 1 - u ** 1.6; fuld = ot(5, 7); pct = 100 if t >= fuld else int(61 + 38 * d_(t, tt, fuld)); J, al = iph_(pct); s = .60 * (1 + .9 * e) * (1 + .03 * hop(t, tt)) * (1 + .05 * hop(t, fuld, 9, 24)); v.ting(J, al, flyt(x, y - 500 * e) @ drej(g + 18 * e * (1 if k else -1) + 1.2 * math.sin(t * 2 + k) + 3 * hop(t, fuld, 7, 45)) @ skal(s) @ flyt(-380, -665), 40 + 600 * e, 1.6, .7)
    return v.L
# ---- 7 oejet, der har set lidt af hvert
OJ = (540, 1090); OJS = .87
@cache
def oje_():
    q = ('oje', *_om('oje', 1590, 850, *OJ, OJS)); I = P(*q, lys_=.82, kontrast=1.25); C = oval(1588, 852, 304, 268, 30, 0, 3, .008); return I, Hul([PK('oje', C, *q[1:])])
SET = [('solned', 480, 900, 1.0), ('ild', 520, 800, .95), ('paris', 470, 600, 1.15), ('fyrv', 560, 380, .95), ('bil', 560, 780, .80), ('leopard', 400, 340, 1.25), ('champ', 520, 900, 1.05), ('rose', 520, 520, .95), ('is_', 500, 660, 1.0)]
@functools.lru_cache(12)
def set_(i, dx=0, dy=0): n, x, y, s = SET[i]; return Fom(n, x, y, OJ[0] + dx, OJ[1] + dy, s, lys_=1.25, maet=1.1)
def s7(t):
    I, h = oje_(); a, b = 14.4, 15.9; t0 = ot(6, 3) - .03; v = Visning(t, kam(t, a, b, (1.02, 1.12), y=(0, 18)), lampe(t)); i = max(0, int((t - t0) / .1)) % len(SET); u = ((t - t0) / .1) % 1; k = aab(v, h, t, t0, set_(i) if t >= t0 else None, .3, 200, flyt(0, 46 * (1 - ud(u)))); v.print(I, k); return fald(v, I, h, t, t0, 31, vx=230).L
# ---- 8 benene i vejret: billedet bliver vendt paa hovedet, og haelene stritter op i himlen paa det naeste billede
@cache
def ben_():
    q = ('mund', .452, .528, .388); J = uds(*q); J = np.clip(J.astype(f32) * 1.7 - cv2.GaussianBlur(J, (0, 0), 5).astype(f32) * .7, 0, 255).astype(np.uint8); return sorthvid(J, lys_=.92, kontrast=1.2)
def s8(t):
    a, b = 15.9, 17.7; v = Visning(t, kam(t, a, b, (1.02, 1.05)), lampe(t)); v.print(ben_()); t0, t1 = ot(7, 7) - .12, ot(7, 7) + .16
    if t < t0: return v.L
    u = d_(t, t0, t1); e = blod(u) + .035 * hop(t, t1, 7, 26); return kort(s9(t), v.L, om_(flyt(0, 560 * e - 10 * min(1, u) * (t - t1 > 0) * (t - t1) * 8) @ drej(180 * e + 3 * blod(u)) @ skal(1 + .16 * math.sin(math.pi * u) + .04 * blod(u))), hoejde=60 + 400 * math.sin(math.pi * u))
# ---- 9 vejret ryger: himlen er klippet ud og falder ned
@cache
def vej_():
    q = ('vej', .49, .47, .80); I = P(*q, lys_=.95, kontrast=1.25); m = np.zeros((1440, 960), f32); cv2.fillPoly(m, [np.int32([(-5, -5), (965, -5), (965, 668), (800, 672), (640, 690), (560, 706), (400, 706), (330, 690), (160, 676), (-5, 660)])], 1.); al = cv2.dilate(laes(ROD + '/a/vej.png')[..., 0], np.ones((23, 23), np.uint8)) > 60; m[al & (np.arange(1440)[:, None] < 720)] = 0; W_ = udsnit((m * 255).astype(np.uint8)[..., None].repeat(3, 2), *q[1:])[..., 0].astype(f32) / 255; return I, Hul([np.clip(c, (-40, -40), (BW + 40, BH)) for c in saks(W_, 7, 0, 1)[1]]), F('fyrv', .55, .40, .62, lys_=1.35, varm=.35)
def s9(t):
    I, h, B = vej_(); a, b = 17.7, 19.8; t0 = ot(8, 5) - .03; v = Visning(t, kam(t, a, b, (1.03, 1.09)), lampe(t, 540, 150)); k = aab(v, h, t, t0, B, .42, 320, flyt(0, 30) @ skal(1 + .10 * max(0, t - t0))); v.print(I, k); u = t - t0
    if 0 <= u < .95: v.stykke(I, h, 40 * u, 60 * u + 2500 * u ** 2.1, rx=-58 * min(1, u * 1.7), rz=7 * u, hoejde=60 + 420 * u, om=(BW / 2, h.kasse[3]))
    return v.L
# ---- 10 hovedet fyldt med andre ting
KN = (540, 1500)
@cache
def knold_():
    q = ('knold', .507, .385, .46); I = P(*q, lys_=.78, kontrast=1.25); a_ = AL(*q); m = (a_ > .5).astype(np.uint8); m = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (95, 95))); m[:SK_(0, 1090)[1]] = 0; m[SK_(0, 1890)[1]:] = 1 * (m[SK_(0, 1880)[1]][None] > 0); return I, KH(m.astype(f32), 8)
TNK = [('champ', 500, 800, 1.35), ('bil', 560, 800, 1.10), ('stol', 480, 680, 1.0), ('rosevase', 480, 620, 1.3)]
@functools.lru_cache(8)
def tnk_(i): return person('er_1', 592, 345, 540, 1440, 2.05, varm=.2, lys_=1.7) if i == 4 and False else F('er_1', *_om('er_1', 592, 345, 540, 1450, 2.05), varm=.18, lys_=1.75, maet=1.2) if i == 4 else Fom(*TNK[i][:3], *KN, TNK[i][3], lys_=1.25)
def s10(t):
    I, h = knold_(); a, b = 19.8, 21.6; t0 = ot(9, 4) - .03; S = (t0, t0 + .18, ot(9, 6) - .06, ot(9, 7) - .03, ot(9, 8) - .03); i = max(0, sum(t >= q for q in S) - 1); v = Visning(t, kam(t, a, b, (1.02, 1.09), y=(0, 40)), lampe(t)); k = aab(v, h, t, t0, tnk_(i) if t >= t0 else None, .36, 240, flyt(0, 90 * (1 - ud(d_(t, S[i], S[i] + .12)))) if t >= t0 else None); v.print(I, k); return fald(v, I, h, t, t0, 41, vx=-240).L
# ---- 11 kjolen skifter
@cache
def kjole_(): q = ('kjole', .588, .478, .345); m = AL(*q); return P(*q, lys_=.95, kontrast=1.2), KH(cv2.morphologyEx((m > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((61, 61), np.uint8)).astype(f32), 7, 5)
STOF = [('leopard', 430, 760, 3.4), ('rose', 480, 700, 1.6), ('champ', 520, 900, 1.8), ('ild', 520, 900, 1.5), ('solned', 480, 900, 1.5), ('fyrv', 580, 460, 1.8)]
@functools.lru_cache(8)
def stof_(i): n, x, y, s = STOF[i]; return Fom(n, x, y, 560, 1100, s, lys_=1.25, maet=1.1)
def s11(t):
    I, h = kjole_(); a, b = 21.6, 23.4; t0 = ot(10, 2) - .03; v = Visning(t, kam(t, a, b, (1.03, 1.10), y=(0, 30)), lampe(t)); tf = ot(10, 7) - .03; i = 0 if t < tf else 1 + min(4, int((t - tf) / .13)); u = (t - tf) / .13 % 1 if t > tf else 1; k = aab(v, h, t, t0, stof_(i) if t >= t0 else None, .34, 160, flyt(26 * math.sin(t * 5), 120 * (1 - ud(u)))); v.print(I, k); return fald(v, I, h, t, t0, 52, vx=250).L
# ---- 12 dranker-genet: bobler, der snor sig som dna
@cache
def flaske_(): q = ('flaske', .52, .345, .80); m = AL(*q); return P(*q, lys_=1.9, kontrast=1.02), KH(m, 5, 4)
def dna(t):
    Y, X = _dnaxy(); I = np.zeros((BH, BW, 3), np.uint8); I[:] = (196, 112, 14); I[..., 0] = np.clip(150 + 90 * (1 - Y / BH), 0, 255); I[..., 1] = np.clip(66 + 86 * (1 - Y / BH), 0, 255); cx = SK_(540, 0)[0]
    for j in range(46):
        y = (j * 50 - t * 260) % 2300 - 40; p = y * .0125 + t * 2.2
        for s in ((1, -1) if math.sin(p + math.pi / 2) > 0 else (-1, 1)):
            x = cx + s * 104 * math.sin(p); z = s * math.cos(p); r = 15 + 7 * z; f = (255, 236, 190) if z > 0 else (246, 186, 90)
            if s == 1 and j % 2 == 0: cv2.line(I, (int(cx - 104 * math.sin(p)), int(y)), (int(cx + 104 * math.sin(p)), int(y)), (250, 200, 112), 7, cv2.LINE_AA)
            cv2.circle(I, (int(x), int(y)), int(r), f, -1, cv2.LINE_AA); cv2.circle(I, (int(x - r * .3), int(y - r * .3)), int(r * .3), (255, 252, 240), -1, cv2.LINE_AA)
    r = np.random.default_rng(4)
    for j in range(70): x, s = r.uniform(cx - 170, cx + 170), r.uniform(2, 6); y = (r.uniform(0, 2300) - t * r.uniform(300, 700)) % 2300; cv2.circle(I, (int(x), int(y)), int(s), (255, 226, 160), 1, cv2.LINE_AA)
    return I
@cache
def _dnaxy(): return np.mgrid[0:BH, 0:BW].astype(f32)
def s12(t):
    I, h = flaske_(); a, b = 23.4, 24.9; t0 = ot(11, 3) - .03; v = Visning(t, kam(t, a, b, (1.03, 1.10), y=(0, 40)), lampe(t, 200, 260, 1.1)); k = aab(v, h, t, t0, dna(t) if t >= t0 else None, .36, 120, None, 1.35); v.print(I, k); return fald(v, I, h, t, t0, 63, vx=230).L
# ---- 13 fis i kasketten: den letter som et laag
KAS = [(528, 62), (556, 52), (590, 45), (625, 42), (650, 62), (672, 90), (688, 125), (692, 160), (682, 200), (664, 235), (662, 270), (660, 310), (640, 322), (600, 322), (565, 312), (545, 290), (535, 250), (528, 200), (512, 160), (502, 130), (508, 100), (518, 78)]
@cache
def kasket_(): q = ('kasket_', .612, .505, .433); return P(*q, lys_=.92, kontrast=1.2), Hul([PK('kasket_', [(x, y + 420) for x, y in KAS], *q[1:])])
@cache
def puf_(): Y, X = np.mgrid[0:256, 0:256].astype(f32) / 128 - 1; n = lys.stoej(256, 256, 64, 5, 4) * .6 + lys.stoej(256, 256, 22, 9, 3) * .4; n = np.clip((n - .30) * 2.4, 0, 1); return np.clip(1 - np.hypot(X, Y) + .45 * (n - .5), 0, 1) ** 1.25 * (.25 + .85 * n)
def roeg(v, t, t0, x, y):
    if not t0 < t < t0 + 1.6: return
    s = 3; q = np.zeros((H // s, W // s), f32); r = np.random.default_rng(7)
    for j in range(40):
        u = t - t0 - j * .018; vx, vy, g, d = r.normal(0, 560), -r.uniform(-160, 560), r.uniform(0, 360), r.uniform(.6, 1.25)
        if u <= 0: continue
        k = (60 + 250 * (1 - math.exp(-2.4 * u))) * d / s / 128; px, py = (x + vx * (1 - math.exp(-2.6 * u)) * .7) / s, (y + vy * (1 - math.exp(-2.2 * u)) * .62) / s; M = (flyt(px, py) @ drej(g + 50 * u) @ skal(k) @ flyt(-128, -128))[:2]; q = 1 - (1 - q) * (1 - cv2.warpAffine(puf_(), M, (W // s, H // s)) * .72 * math.exp(-1.5 * u))
    lk = np.clip(.62 + 1.5 * (q - cv2.GaussianBlur(cv2.warpAffine(q, f32([[1, 0, 7], [0, 1, 10]]), (W // s, H // s)), (0, 0), 6)), .22, 1.25); a = cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; lk = cv2.resize(lk, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]; a = np.clip(a * .95, 0, .93); v.L = v.L * (1 - a) + a * f32((.82, .60, .34)) * lk * (.40 + .60 * v.F[..., None])
def s13(t):
    I, h = kasket_(); a, b = 24.9, 26.4; t0, t1 = ot(12, 2) - .03, ot(12, 4) - .02; v = Visning(t, kam(t, a, b, (1.03, 1.09), y=(0, -10)), lampe(t)); k = aab(v, h, t, t0, F2_() if t >= t0 else None, .28, 200, None, 1.1); v.print(I, k)
    if t >= t0:
        u = t - t0; e = ud(d_(u, 0, .16)); ned = d_(t, t1 - .12, t1) ** 2; o = e * (1 - ned) + .10 * abs(hop(t, t1, 5, 16)); v.stykke(I, h, 60 * o, -330 * o, rz=24 * o, ry=16 * o, hoejde=30 + 160 * o); roeg(v, t, t0, 560, 1080)
    return v.L
# ---- 14 de falske og den aegte
def _stempel(s, st, f, ramme=True, b=None):
    F_ = skia.Font(lys._tf('anton'), st); w = int(F_.measureText(s)) + 90; hh = int(st * 1.30) + 30; S = skia.Surface(w, hh); c = S.getCanvas(); c.clear(0); p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); c.drawString(s, 45, hh / 2 + st * .43, F_, p)
    if ramme: p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF, Style=skia.Paint.kStroke_Style, StrokeWidth=13); c.drawRoundRect(skia.Rect.MakeXYWH(9, 9, w - 18, hh - 18), 20, 20, p)
    a = S.toarray()[..., 3].astype(f32) / 255; n = lys.stoej(w, hh, 26, 9, 3) * .6 + lys.stoej(w, hh, 5, 2, 2) * .4; a = a * np.clip((n - .34) * 9, .10, 1); return np.uint8(np.ones((hh, w, 3)) * f), a
@cache
def falsk_(): return _stempel('FALSK', 290, (232, 128, 22))
@cache
def aegte_():
    n = 520; S = skia.Surface(n, n); c = S.getCanvas(); c.clear(0); p = skia.Path()
    for i in range(48): a = i * math.pi / 24; r = 250 if i % 2 else 218; (p.lineTo if i else p.moveTo)(n / 2 + r * math.cos(a), n / 2 + r * math.sin(a))
    p.close(); c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeSweep(n / 2, n / 2, [0xFFFFC65A, 0xFFB8741A, 0xFFFFE3A0, 0xFFC98322, 0xFFFFD98A, 0xFFAF6B14, 0xFFFFC65A]))); q = skia.Paint(AntiAlias=True, Color=0xFF2A1704, Style=skia.Paint.kStroke_Style, StrokeWidth=5); c.drawCircle(n / 2, n / 2, 196, q); c.drawCircle(n / 2, n / 2, 184, q); f = skia.Font(lys._tf('anton'), 168); s = 'ÆGTE'; c.drawString(s, n / 2 - f.measureText(s) / 2, n / 2 + 72, f, skia.Paint(AntiAlias=True, Color=0xFF2A1704)); q = S.toarray(colorType=skia.kRGBA_8888_ColorType); a = q[..., 3].astype(f32) / 255; return np.clip(q[..., :3] / np.maximum(a[..., None], 1e-3), 0, 255).astype(np.uint8), a
DU3 = [(400, 508), (396, 560), (402, 640), (425, 690), (430, 728), (412, 756), (340, 775), (240, 800), (214, 850), (194, 960), (160, 1250), (820, 1250), (770, 960), (716, 822), (640, 778), (562, 758), (552, 722), (565, 690), (578, 640), (575, 560), (562, 508)]
@cache
def dukke_(i): return P(f'dukke{i}_', *((.345, .575, .592), (.27, .585, .592), (.505, .575, .592))[i - 1], lys_=1.25, kontrast=1.1)
@cache
def aegte_hul(): return Hul([PK('dukke3_', DU3, .505, .575, .592)]), person('lov_1', 492, 200, 545, 905, 1.75, varm=.05, lys_=1.25)
def s14(t):
    a, b = 26.4, 29.4; i = 1 if t < 26.7 else 2 if t < 27.0 else 3; s0 = (26.4, 26.7, 27.0)[i - 1]; v = Visning(t, kam(t, s0, s0 + (.3 if i < 3 else 2.4), (1.02, 1.03 if i < 3 else 1.09)), lampe(t)); I = dukke_(i); t0 = ot(13, 9) - .03; h, B = aegte_hul(); v.print(I, aab(v, h, t, t0, B, .5, 200) if i == 3 else None); ts = s0 + (.10 if i < 3 else ot(13, 3) - 27.0)
    if t > ts - .07 and t < t0:
        e = 1 - d_(t, ts - .07, ts); J, al = falsk_(); hh, ww = al.shape; v.ting(J, al * .94 * (1 - .6 * e), flyt((470, 560, 540)[i - 1], (1420, 1450, 1440)[i - 1]) @ drej((-13, 9, -9)[i - 1]) @ skal((1.0, .9, 1.12)[i - 1] * (1 + 1.3 * e)) @ flyt(-ww / 2, -hh / 2), 2 + 200 * e, 1.25, .25 * e)
    if i == 3: fald(v, I, h, t, t0, 71, vx=-900, g=6800.); saksen(v, h, t, t0, .5, 860)
    if t > t0 + .02: u = d_(t, t0 + .02, t0 + .14); e = (1 - u) ** 1.5; J, al = aegte_(); v.ting(J, al, flyt(850, 1560) @ drej(14 + 60 * e + 2 * math.sin(t * 3)) @ skal(.62 * (1 + 1.2 * e) * (1 + .05 * hop(t, t0 + .14))) @ flyt(-260, -260), 26 + 400 * e, 1.5, .6)
    return v.L
# ---- 15 doeren gaar op
@cache
def dor_(): q = ('dor', .543, .47, .80); return P(*q, lys_=1.0, kontrast=1.15), Hul([PK('dor', [(288, 170), (752, 170), (752, 1236), (288, 1236)], *q[1:])]), F('er_0', .60, .50, .52, varm=.2, lys_=1.7, maet=1.2)
def s15(t):
    I, h, B = dor_(); a, b = 29.4, 31.2; t0 = ot(14, 9) - .03; t1 = ot(14, 10) + .02; o = ud(d_(t, t0, t1 + .10)); dyk = d_(t, 30.98, 31.2) ** 2; bank = sum(hop(t, q, 16, 50) for q in (29.7, 29.85, 30.0, 30.3)) * (t < t0); k = kam(t, a, b, (1.03, 1.08)); k.z += 1.7 * dyk + .02 * bank; k.y += 60 * dyk; k.x += 10 * bank; v = Visning(t, k, lampe(t, 260, 170, 1 - .25 * o)); sp = d_(t, ot(14, 6), t0)
    if t < t0: C = np.r_[h.C[0][1:], h.C[0][:1]][[2, 3, 0, 1]]; C = np.float64([h.C[0][3], h.C[0][2], h.C[0][1], h.C[0][0]]); q = np.zeros((BH, BW), np.uint8); L = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; n = L[-1] * sp; xs = [np.interp(np.linspace(0, n, 40), L, C[:, j]) for j in (0, 1)]; cv2.polylines(q, [np.int32(np.c_[xs[0], xs[1]] * 16)], False, 255, 6, cv2.LINE_AA, 4); m = q.astype(f32) / 255 if sp > 0 else None
    else: v.bag(B, 420, flyt(0, 60), 1.35, .9 + 1.4 * o); m = h.m
    v.print(I, m)
    if t >= t0: x0, y0, x1, y1 = h.kasse; v.stykke(I, h, ry=112 * o + 3 * math.sin(t * 9) * o, om=(x0 + 8, (y0 + y1) / 2), hoejde=0, lys_=.95); g = cv2.warpPerspective(h.m, v.kam.M(), (W, H)); v.L += (lys.bloed(g, 110) * .20 * o)[..., None] * f32((1., .60, .20))
    if 0 < sp < 1 and t < t0 + .1: saks_paa(v, ((xs[0][-1], xs[1][-1]), (xs[0][-1] - xs[0][-6], xs[1][-1] - xs[1][-6])), t, 860)
    return v.L
# ---- 16 oejnene, der siger amok
O1 = [(150, 322), (165, 300), (190, 287), (216, 291), (238, 317), (244, 334), (222, 337), (190, 338), (165, 335)]; O2 = [(371, 343), (390, 321), (420, 303), (455, 299), (490, 311), (516, 336), (505, 346), (470, 348), (430, 344), (395, 344)]
@cache
def blik_():
    q = ('blik', *_om('blik', 330, 318, 540, 1010, 2.55)); I = P(*q, lys_=.92, kontrast=1.25); h = Hul([PK('blik', O1, *q[1:]), PK('blik', O2, *q[1:])]); r = np.random.default_rng(5); S = []
    for j in range(11):
        x, y = SK_(r.uniform(120, 960), 700 + j * 105 + r.uniform(-40, 40)); g = math.radians(r.uniform(-34, 34)); l, w_ = r.uniform(260, 520), r.uniform(28, 74); c, s = math.cos(g), math.sin(g); S.append(Hul([np.float64([(x + a * l * c - b_ * w_ * s, y + a * l * s + b_ * w_ * c) for a, b_ in ((-1, 0), (-.4, -.8), (.3, -1), (1, .1), (.35, .7), (-.5, .9))])]))
    return I, h, S, [F('ild', .5, .50, .60, lys_=1.7), F('ild', .55, .42, .62, sp=True, lys_=1.7)]
def s16(t):
    I, h, S, B = blik_(); a, b = 31.2, 33.0; t0 = ot(15, 1) - .03; ta = ot(15, 7) - .10; am = d_(t, ta, ta + .1); k = kam(t, a, b, (1.02, 1.12)); r = np.random.default_rng(int(t * 30)); k.x += 26 * am * r.normal(); k.y += 26 * am * r.normal(); k.rot += 1.6 * am * r.normal(); v = Visning(t, k, lampe(t)); m = aab(v, h, t, t0, B[int(t * 10) % 2] if t >= t0 else None, .26, 300, flyt(0, -260 * (t - t0) + 90) @ skal(1.05 + .05 * math.sin(t * 13)), 1.3)
    for j, q in enumerate(S):
        if t >= ta + j * .034: m = np.maximum(m, q.m)
    v.print(I, m); fald(v, I, h, t, t0, 80, vx=120)
    for j, q in enumerate(S): fald(v, I, q, t, ta + j * .034, 90 + j, vx=(-1) ** j * 500, op=500)
    return v.L
# ---- 17 folk: hovederne bliver hullet ud
HOV = [(420, 232, 27), (520, 243, 25), (330, 262, 24), (262, 262, 26), (480, 282, 28), (598, 288, 38), (240, 300, 36), (384, 318, 46), (146, 352, 52), (546, 352, 48), (194, 400, 34), (293, 396, 82), (446, 520, 84), (590, 500, 86)]
@cache
def folk_():
    q = ('folk', .385, .350, .50); I = P(*q, lys_=.92, kontrast=1.1); r = np.random.default_rng(2); hs = [Hul([PK('folk', [(x + s * math.cos(a), y + s * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], *q[1:])]) for x, y, s in HOV]; return I, hs, F('er_0', .55, .40, .62, varm=.25, lys_=2.6, maet=1.2)
def s17(t):
    I, hs, B = folk_(); a, b = 33.0, 34.5; T_ = [33.18 + .062 * j for j in range(9)] + [ot(16, 4) - .02, ot(16, 4) + .10, ot(16, 5) - .04, ot(16, 5) + .03, ot(16, 5) + .10]; slag = sum(math.exp(-30 * (t - q)) for q in T_ if t >= q); k = kam(t, a, b, (1.03, 1.10)); k.y += 9 * slag; v = Visning(t, k, lampe(t)); v.bag(B, 240, flyt(-40 * (t - a), 0), 1.2, 1.0); m = np.zeros((BH, BW), f32)
    for h, q in zip(hs, T_):
        if t >= q: m = np.maximum(m, h.m)
    v.print(I, m)
    for j, (h, q) in enumerate(zip(hs, T_)): fald(v, I, h, t, q, 120 + j, op=300, vx=(-1) ** j * 260)
    return v.L
# ---- 18 de andre skal fjerne sig, og saa er han her
G = dict(g1=[(845, 440), (890, 408), (985, 398), (1040, 416), (1085, 472), (1130, 590), (1165, 700), (1205, 830), (1160, 862), (1100, 878), (1032, 978), (972, 1140), (1036, 1185), (1030, 1300), (1052, 1600), (1034, 1640), (1050, 1760), (628, 1760), (618, 1650), (570, 1620), (532, 1550), (556, 1392), (524, 1372), (498, 1310), (552, 1200), (586, 1000), (616, 862), (656, 768), (728, 730), (796, 716), (862, 626), (850, 560)],
 g2=[(1360, 520), (1435, 532), (1502, 612), (1532, 738), (1548, 822), (1545, 868), (1604, 946), (1672, 1078), (1692, 1230), (1648, 1262), (1656, 1350), (1646, 1450), (1596, 1548), (1628, 1620), (1652, 1760), (1050, 1760), (1034, 1640), (1052, 1600), (1030, 1300), (1036, 1185), (972, 1140), (1032, 978), (1100, 878), (1172, 846), (1206, 822), (1262, 738), (1236, 640), (1236, 592), (1296, 540)],
 g3=[(1505, 298), (1530, 268), (1590, 258), (1680, 292), (1736, 370), (1745, 420), (1700, 446), (1652, 466), (1624, 498), (1634, 560), (1628, 640), (1624, 720), (1602, 830), (1592, 872), (1562, 884), (1545, 868), (1548, 822), (1532, 738), (1502, 612), (1456, 566), (1456, 500), (1476, 410), (1498, 384)],
 g5=[(2046, 384), (2090, 326), (2150, 314), (2250, 344), (2318, 398), (2340, 480), (2316, 574), (2258, 612), (2356, 676), (2398, 742), (2400, 872), (2466, 902), (2546, 1010), (2512, 1088), (2330, 1210), (2326, 1290), (2230, 1370), (2196, 1440), (2196, 1570), (2110, 1576), (2042, 1546), (2002, 1400), (1986, 1290), (2028, 1190), (2042, 1060), (2040, 980), (2014, 850), (1964, 786), (1916, 730), (1912, 620), (1916, 540), (1956, 456), (2020, 420)])
GW, GH = 3400, BH + 300; GS = 1.36; GQ = ('gruppe', .5, .43, W / GS / 2600)
def gx(x, y): return (PK('gruppe', [(x, y)], *GQ[1:], w=GW, h=GH)[0]) - (GW / 2, GH / 2)
@cache
def gruppe_(): return P(*GQ, w=GW, h=GH, lys_=.95, kontrast=1.18), {k: Hul([PK('gruppe', p, *GQ[1:], w=GW, h=GH)], (GH, GW)) for k, p in G.items()}
@cache
def ham_(): return person('foto-01', 742, 340, 540, 930, 1.05, lys_=1.35)
GT = dict(g1=ot(17, 5) - .02, g5=ot(17, 7) + .02, g3=ot(17, 8) - .02, g2=ot(17, 9) - .02)
@cache
def F2_(): return F('er_1', .5, .5, .5, varm=.35, lys_=1.4, maet=1.1)
def s18(t):
    I, hs = gruppe_(); a, b = 34.5, 39.0; her = ot(18, 9) - .03; X = lambda x: gx(x, 0)[0]; x = mix(mix(X(1010), X(1800), glat(t, a + .1, 36.3)), X(1545), glat(t, 37.5, her)); k = kam(t, a, b, (1.0, 1.03)); k.x += x; k.y += gx(0, 690)[1]; k.z = 1.01 + .02 * d_(t, a, b) + .05 * glat(t, 37.5, her + .1) + .05 * math.exp(-10 * max(0, t - her)) * (t > her)
    v = Visning(t, k, lampe(t)); m = np.zeros((GH, GW), f32); nyt = 9
    for n, h in hs.items():
        if t >= GT[n]: m = np.maximum(m, h.m); nyt = min(nyt, t - GT[n])
        elif t > GT[n] - .32: m = np.maximum(m, snit(h.C, d_(t, GT[n] - .32, GT[n]), (GH, GW))[0])
    e = ud(d_(t, her - .16, her)); v.bag(F2_(), 300, None, .8, .55 + .8 * math.exp(-6 * nyt) + .5 * e)
    if e > 0: v.lag(ham_(), np.ones((BH, BW), f32), flyt(X(1330), gx(0, 690)[1] + 60 + 1500 * (1 - e)), 170, 1.2, .3)
    v.print(I, m)
    for i, (n, h) in enumerate(hs.items()): fald(v, I, h, t, GT[n], 11 + i)
    return v.L
# ---- 19-21 han er ogsaa her, og her, og her
def _mont(n, px, py, sx, sy, sk, C, B, **k): q = (n, *_om(n, px, py, sx, sy, sk)); return P(*q, **k), Hul([PK(n, C, *q[1:])]) if not isinstance(C, str) else KH(AL(*q), 6, 8), B
@functools.lru_cache(8)
def mont_(i):
    r = lambda cx, cy, a, b=None: oval(cx, cy, a, b or a, 34, 0, 4, .004)
    if i == 0: return _mont('stol', 478, 700, 540, 1210, 1.42, '', person('cover-05', 640, 170, 560, 880, 1.15, lys_=1.2), lys_=1.15)
    if i == 1: return _mont('ramme', 475, 722, 540, 1110, 2.0, [(345, 568), (604, 568), (604, 880), (345, 880)], person('foto-01', 742, 345, 540, 1040, .95, lys_=1.35), lys_=.80, kontrast=1.3)
    if i == 2: return _mont('koe', 480, 690, 540, 1100, 1.40, r(481, 690, 280), F('er_1', *_om('er_1', 592, 345, 545, 1090, 1.95), varm=.15, lys_=1.8, maet=1.2), lys_=1.1)
    if i == 3: return _mont('gaard', 486, 486, 540, 1120, 1.55, r(485, 484, 326), person('senere_2', 733, 290, 545, 1060, 1.70, lys_=1.35, varm=.25), lys_=1.6)
    if i == 4: return _mont('paris', 473, 717, 540, 1110, 2.75, [(397, 612), (549, 612), (549, 823), (397, 823)], person('kesi-01', 648, 620, 540, 1130, .62, lys_=1.0), lys_=1.0)
    if i == 5: return _mont('leopard', 400, 760, 530, 1200, 1.40, '', person('kesi-04', 483, 350, 500, 900, 1.35, lys_=1.1), lys_=1.0)
    if i == 6: return _mont('saks', 470, 760, 540, 1150, 1.30, '', F('er_2', .42, .50, .50, varm=.15, lys_=2.0, maet=1.2), lys_=.72, kontrast=1.3)
def sm(t):
    i = int((t - 39.0) / Q + 1e-4) if t < 41.5 else 4 + int((t - 44.4) / Q + 1e-4); i = min(i, 3 if t < 41.5 else 6); a = (39.0 + i * Q) if i < 4 else 44.4 + (i - 4) * Q; I, h, B = mont_(i); t0 = a + .02; v = Visning(t, kam(t, a, a + Q, (1.03, 1.06)), lampe(t)); v.print(I, aab(v, h, t, t0, B, .10, 200, flyt(0, 60 * (1 - ud(d_(t, t0, t0 + .15)))))); return fald(v, I, h, t, t0, 150 + i, op=900, g=9000., vx=(-1) ** i * 3300).L
SPE = [(697, 521), (714, 512), (742, 513), (790, 522), (835, 535), (855, 551), (859, 576), (855, 610), (845, 631), (824, 641), (780, 641), (730, 634), (698, 627), (690, 600), (690, 560)]
@cache
def spejl_(): q = ('spejl', *_om('spejl', 716, 577, 540, 1090, 2.05)); return P(*q, lys_=1.0, kontrast=1.15), Hul([PK('spejl', SPE, *q[1:])]), person('senere_0', 648, 145, 660, 1070, 1.35, sp=True, varm=.05, lys_=1.2)
KOER = [('solned', 480, 900, .80, 1.25), ('paris', 480, 760, .80, .80), ('fyrv', 560, 420, .80, 1.0)]
@functools.lru_cache(4)
def koer_(i): n, x, y, k, l = KOER[i]; return Fom(n, x, y, 660, 1080, k, lys_=l, maet=1.1, varm=.25)
def s20(t):
    """spejlbilledet falder ud paa slaget, landskaber koerer forbi i spejlet, og paa "her" er det ham"""
    I, h, B = spejl_(); a, b = 41.4, 44.4; her = ot(19, 9) - .03; t0 = 42.0; z = glat(t, 42.5, her + .1); k = kam(t, a, b, (1.0, 1.03)); k.z += .62 * z; k.x += 128 * z; k.y += 100 * z; k.rot += -3 * z; v = Visning(t, k, lampe(t)); m = aab(v, h, t, t0, None, .30)
    if t >= her: v.bag(B, 150, flyt(0, 420 * (1 - ud(d_(t, her - .02, her + .10)))), 1.15, glod_i(t, her))
    elif t >= t0: i = min(2, int((t - t0) / Q + 1e-4)); u = (t - t0 - i * Q) / Q; v.bag(koer_(i), 150, flyt(110 - 190 * u + 260 * (1 - ud(min(1, u * 5))), 0), 1.15, .6 + .6 * math.exp(-6 * u))
    v.print(I, m); return fald(v, I, h, t, t0, 160, vx=-900, g=6500.).L
@cache
def iris_(): return person('foto-01', 742, 345, OJ[0], OJ[1] - 20, 1.02, lys_=1.35)
def s21(t):
    """pupillen vokser paa slaget, for hun nyder det, og man kan se ham derinde. Saa bliver hele iris klippet ud"""
    I, h = oje_(); a, b = 46.2, 49.2; her = ot(20, 9) - .03; k = kam(t, a, b, (1.0, 1.10)); z = glat(t, 47.6, her); k.z += .40 * z; k.y += 90 * z; v = Visning(t, k, lampe(t, 700, 160)); ny = ot(20, 5) - .03
    r = 0.
    for q, st in ((46.8, 66), (47.4, 34), (ny, 52)): r += st * (ud(d_(t, q, q + .10)) + .22 * hop(t, q + .05, 9, 26))
    p = None
    if r > 1: x, y = SK_(*OJ); y -= 21 * OJS; p = np.zeros((BH, BW), np.uint8); cv2.circle(p, (int(x * 16), int(y * 16)), int(r * 16), 255, -1, cv2.LINE_AA, 4); p = p.astype(f32) / 255
    if t >= 46.8: v.bag(iris_(), 180, flyt(0, 420 * (1 - ud(d_(t, her - .02, her + .10)))) if t >= her - .02 else om_(flyt(0, 6) @ skal(.62), OJ[0] - W / 2, OJ[1] - 20 - H / 2) , 1.15, glod_i(t, her) if t >= her else .7 + .5 * math.exp(-6 * (t - (ny if t >= ny else 47.4 if t >= 47.4 else 46.8))))
    m = aab(v, h, t, her, None, .6); m = p if m is None else m if p is None else np.maximum(m, p); v.print(I, m)
    if t >= her: q = Hul.__new__(Hul); q.__dict__.update(h.__dict__); q.m = h.m * (1 - p); q._i = {}; fald(v, I, q, t, her, 170, vx=260)
    saksen(v, h, t, her, .6, 760); return v.L
# ---- 22 bagsiden af billedet: LIKE, FOELG og SKRIV er klippet ud
def ordhul(s, st, x, y, dx=0, sy=1.):
    """bogstaver som huller: maske i printets pixels. Oeerne i bogstaverne bliver siddende"""
    f = skia.Font(lys._tf('anton'), st); S = skia.Surface(BW, BH); c = S.getCanvas(); c.clear(0); b = sum(f.measureText(q) for q in s) + dx * (len(s) - 1); u = x + MARG - b / 2
    c.translate(0, y + MARG); c.scale(1, sy)
    for q in s: c.drawString(q, u, st * .443, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); u += f.measureText(q) + dx
    return S.toarray()[..., 3].astype(f32) / 255
IK = (270, 236)
@cache
def slut_():
    R = [('LIKE', 1130), ('FØLG', 1350), ('SKRIV', 1570)]; M = []
    for i, (s, y) in enumerate(R):
        S = skia.Surface(BW, BH); c = S.getCanvas(); c.clear(0); p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF); c.translate(MARG + 236, MARG + y)
        if i == 0: q = skia.Path(); q.moveTo(0, 66); q.cubicTo(-110, -8, -70, -88, 0, -34); q.cubicTo(70, -88, 110, -8, 0, 66); c.drawPath(q, p)
        elif i == 1: c.drawRect(skia.Rect.MakeXYWH(-18, -68, 36, 136), p); c.drawRect(skia.Rect.MakeXYWH(-68, -18, 136, 36), p)
        else: c.drawRoundRect(skia.Rect.MakeXYWH(-74, -62, 148, 100), 30, 30, p); q = skia.Path(); q.moveTo(-34, 30); q.lineTo(-44, 74); q.lineTo(10, 34); q.close(); c.drawPath(q, p)
        M.append(np.maximum(S.toarray()[..., 3].astype(f32) / 255, ordhul(s, 208, 620, y, 6)))
    rav = _bagtaeppe(560, 1330); return M, np.clip(F('er_2', .47, .52, .44, varm=.45, lys_=1.9, maet=1.1) * .85 + rav * .75, 0, 255).astype(np.uint8), np.clip(F('er_0', .60, .45, .46, varm=.45, lys_=1.9, maet=1.1) * .85 + rav * .75, 0, 255).astype(np.uint8)
def s22(t):
    M, B, B2 = slut_(); a, b = 49.2, 54.0; v = Visning(t, kam(t, a, b, (1.02, 1.06)), lampe(t, 240, 860, .40)); U = (49.2, 49.8, 50.4); m = np.zeros((BH, BW), f32); n = 9
    for q, u in zip(M, U):
        if t >= u: m = np.maximum(m, q); n = min(n, t - u)
    j = int(t / Q + 1e-4) % 3; p = math.exp(-5 * (t % Q)); v.bag(B2 if int(t / 1.2) % 2 else B, 240, flyt(50 * math.sin(t * .8), 0), 1.6 + .5 * p, 1.1 + .7 * math.exp(-6 * n)); v.print(bagside(), m, kant=3.4)
    for i, (q, u) in enumerate(zip(M, U)):
        if 0 <= t - u < .8: fald(v, bagside(), _ord(i), t, u, 180 + i, op=300, g=9500., hvid=0)
    for j in range(9):
        t1 = 50.7 + j * .36; u = t - t1
        if 0 < u < 2.2:
            I, h = rest_(j); r = np.random.default_rng(300 + j); w_ = I.shape[1]; hw = h.kasse[2] - h.kasse[0]; hh = h.kasse[3] - h.kasse[1]; k = min(430 / hw, 560 / hh); sx, sy = (190, 860, 520, 930, 130, 640, 330, 800, 240)[j], -420 + 1150 * u + 120 * u * u; v.stykke(I, h, sx + 40 * math.sin(u * 3 + j) - (h.mid[0] - (w_ - W) / 2), sy - (h.mid[1] - (I.shape[0] - H) / 2), rx=38 * math.sin(u * 3.1 + j), ry=52 * math.sin(u * 2.6 + 2 * j), rz=r.uniform(-40, 40) + 70 * u * (-1) ** j, sk=k, hoejde=90, hvid=int(5 / k) | 1, lys_=1.9)
    return v.L
@cache
def rest_(j):
    if j in (3, 6): I, hs = gruppe_(); return I, hs['g1' if j == 3 else 'g5']
    return ((ansigt_, 0), (par_, 0), (lambda: (dukke_(3), aegte_hul()[0]), 0), None, (buket_, 0), (kasket_, 0), None, (flaske_, 0), (lambda: mont_(5), 0))[j][0]()[:2]
@cache
def _ord(i): h = Hul.__new__(Hul); h.m = slut_()[0][i]; h._i = {}; y, x = np.where(h.m > .2); h.kasse = (x.min() - 6, y.min() - 6, x.max() + 7, y.max() + 7); h.mid = ((x.min() + x.max()) / 2, (y.min() + y.max()) / 2); return h
# ---- 23 HER: bogstaverne er hullerne, og vi dykker igennem til det foerste billede igen
@cache
def her_(): return ordhul('HER', 735, 540, 1090, 8, 1.42)
@cache
def herP(): return P('ryg', *_om('ryg', 470, 470, 540, 940, 1.35), lys_=.80, kontrast=1.2)
def s23(t):
    a = 54.0; v = Visning(t, kam(t, a, T, (1.02, 1.05)), lampe(t)); d = d_(t, 54.60, T); e = d ** 2.6; ned = ud(d_(t, 54.54, 54.80)); u = ot(21, 9) - .06
    L0 = s1(t - T) if t > 54.5 else None; v.bag(person_her(), 200, flyt(0, 60 * (1 - ud(d_(t, u, u + .15)))), 1.25, .9); hul_ = her_()
    if t < u: hul_ = None
    if L0 is None: v.print(herP(), hul_); return v.L
    # han bliver trukket vaek bag bogstaverne, og katten ligger bagved. Saa dykker kameraet gennem E'et
    L1 = kort(L0, v.L, om_(flyt(120 * ned, 2300 * ned ** 1.5) @ drej(8 * ned)), hoejde=80) if ned < 1 else L0; k0 = v.kam; k0.z += 15 * e; px, py = 505 - 540, 1090 - 960; k0.x += px * min(1, d * 1.6) * (1 if e < 1 else 1); k0.y += py * min(1, d * 1.6); v.L = L1; v.glod = .6 * (1 - d) ** 2; v.neutral = blod(d_(d, .25, .92)); v.dyb = 240 * (1 - e) + 1; v.print(herP(), hul_, spejl=1 - e); return v.L
@cache
def person_her(): return person('foto-01', 742, 345, 540, 900, 1.75, lys_=1.35)
SC = [(0., 3.0, s1, 'slam', .134), (3.0, 5.4, s2, 'traek', .24), (5.4, 7.8, s3, 'klip', .30), (7.8, 10.8, s4, 'hard', 0), (10.8, 12.0, s5, 'ned', .26), (12.0, 14.4, s6, 'slam', .134), (14.4, 15.9, s7, 'hard', 0), (15.9, 17.7, s8, 'ned', .26), (17.7, 19.8, s9, 'vend', .30), (19.8, 21.6, s10, 'slam', .134), (21.6, 23.4, s11, 'traek', .24), (23.4, 24.9, s12, 'klip', .30), (24.9, 26.4, s13, 'hard', 0), (26.4, 29.4, s14, 'slam', .134), (29.4, 31.2, s15, 'hard', 0), (31.2, 33.0, s16, 'klip', .30), (33.0, 34.5, s17, 'slam', .134), (34.5, 39.0, s18, 'hard', 0),
      (39.0, 41.4, sm, 'traek', .24), (41.4, 44.4, s20, 'slam', .134), (44.4, 46.2, sm, 'klip', .30), (46.2, 49.2, s21, 'vend', .30), (49.2, 54.0, s22, 'slam', .134), (54.0, T, s23, 'hard', 0)]

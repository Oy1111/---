"""MellemFingaMuzik – AMG: hele sangen er én elevatortur "fra en kælder til en fucking penthouse". Dørene åbner præcis på ordet, og bag dem ligger det, linjen siger."""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, os.path.dirname(H_)]; from motor import *; import motor as MO
N = TAKT['N']; SEK = N / 30
DOER.update(el_k=(145, 402, 628, 1160, 388, (298, 252, 490, 342)), el_s=(151, 379, 618, 1208, 384.5, (283, 247, 490, 317)), el_g=(143, 380, 627, 1160, 385, (294, 105, 481, 220)))
def w(o, n=1): return [q[1] for q in TAKT['ord'] if q[0] == o][n - 1]          # hvornår ordet bliver sagt, n = hvilken gang
def T2(l, tl, s, ts, slut, y=612, cl=84, cs=230, **k): y -= 60 * ('Å' in s); cs_ = 74 * ('Å' in s); return Tx([(cl, y, l, tl), (cs, y + cl + 36 + cs_, s, ts)], slut, **k)
FARV = lambda I, m=.86: dug(I, m)
foto = lambda n: jpg(ROD + 'foto/' + n + '.jpg')
def cel(I, t, hz=.7, a=.03): return I * (1 + a * math.sin(6.28 * hz * t))
# ---------------------------------------------------------------- etager, der kører forbi, mens dørene står åbne
def celle(I, b, h, fx=.5, fy=.5, z=1.02):
    H_, W_ = I.shape[:2]; k = max(b / W_, h / H_) * z; w_, h_ = b / k, h / k; x, y = (W_ - w_) * fx, (H_ - h_) * fy; q = I[int(y):int(y + h_), int(x):int(x + w_)]; q = cv2.resize(q, (b, h), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); return q.astype(f32) / 255 if q.dtype == np.uint8 else q
def rul(n, M, L, p, v=0., slab=.15):
    """udsigten gennem åbne døre, mens elevatoren kører: L = etagerne nedefra og op (billede, fx, fy), p = hvor vi er, v = fart i etager pr. billede"""
    x0, y0, x1, y1 = kasse(n, M); b, h = int(x1 - x0) + 6, int(y1 - y0) + 6; s = int(h * slab); c = h + s; B = np.zeros((h, b, 3), f32) + .05; be = cv2.resize(MO._beton(), (b, s))
    for i in (math.floor(p) - 1, math.floor(p), math.floor(p) + 1, math.floor(p) + 2):
        o = int(round((p - i) * c))          # kører vi op, glider etagen ned
        for im, y, hh in ((None if not 0 <= i < len(L) else L[i], o, h), (be, o - s, s)):
            a, z = max(y, 0), min(y + hh, h)
            if z <= a or im is None: continue
            q = im if hh == s else celle(im[0], b, h, *im[1:]); B[a:z] = q[a - y:z - y]
    if abs(v) * c > 4: B = cv2.blur(B, (1, min(int(abs(v) * c * .8), 900) | 1), borderType=cv2.BORDER_REFLECT)
    O = np.zeros((H, W, 3), f32); X, Y = int(x0) - 3, int(y0) - 3; xa, xb, ya, yb = max(X, 0), min(X + b, W), max(Y, 0), min(Y + h, H); O[ya:yb, xa:xb] = B[ya - Y:yb - Y, xa - X:xb - X]; return O
# ---------------------------------------------------------------- panelet
PAN = dict(panel_k=([256, 531.5], [286, 442, 592, 767, 921.5, 1096.5], 67), panel_g=([256, 526], [306, 460, 614.5, 773, 931, 1090], 65))          # knappernes midter i pladens mål, og deres radius
def knap(n, i): X, Y, r = PAN[n]; return X[i % 2], Y[i // 2], r
def ikon(c, s, x, y, r, f):
    if s == 'pause': [c.drawRRect(RR(x + d - r * .13, y - r * .42, x + d + r * .13, y + r * .42, r * .05), P(f)) for d in (-r * .25, r * .25)]
    elif s == 'hjerte': hjerte(c, x, y + r * .06, r * .50, P(f))
    elif s == 'plus': c.drawRRect(RR(x - r * .5, y - r * .11, x + r * .5, y + r * .11, 3), P(f)); c.drawRRect(RR(x - r * .11, y - r * .5, x + r * .11, y + r * .5, 3), P(f))
    elif s == 'taleboble': c.drawRRect(RR(x - r * .5, y - r * .42, x + r * .5, y + r * .26, r * .16), P(f)); c.drawPath(sti([(x - r * .26, y + r * .2), (x - r * .3, y + r * .58), (x + r * .10, y + r * .2)]), P(f))
    else: st = r * (1.05 if len(s) < 3 else .74); txt(c, s, x, y + st * .36, st, f, 'barlow-condensed-800')
def panel(n, M, navne, t, taend=(), mork=(22, 22, 24), uden=(), lys=1., f=ROED):
    """knappanelet med indgraverede tegn. taend = [(nr, styrke 0-1)]: ringen om knappen og tegnet lyser"""
    O = vis(plade(n), M) * lys
    def g(c):
        for i, s in enumerate(navne):
            if s and i not in uden: x, y, r = knap(n, i); ikon(c, s, x + .9, y + 1.2, r, (255, 255, 255, )[:3] if False else (235, 232, 225)); ikon(c, s, x, y, r, mork)
    q = iplade(M, g); O = O * (1 - q[..., 3:] * .92) + q[..., :3] * .92 * np.clip(.35 + (O @ LUM)[..., None] * 1.1, 0, 1)
    if taend:
        def e(c):
            for i, a in taend: x, y, r = knap(n, i); c.drawCircle(x, y, r * .97, P(f, a, 5)); navne[i] in ('hjerte', 'plus', 'taleboble') and c.drawCircle(x, y, r * .95, P(tuple(int(z * .80) for z in f), .80 * a))
        def e2(c):
            for i, a in taend: x, y, r = knap(n, i); c.saveLayerAlpha(None, int(255 * a)); ikon(c, navne[i], x, y, r, f if navne[i] not in ('hjerte', 'plus', 'taleboble') else (255, 236, 226)); c.restore()
        q = iplade(M, e); q2 = iplade(M, e2)
        if any(navne[i] in ('hjerte', 'plus', 'taleboble') for i, _ in taend): l = (O @ LUM)[..., None]; L = q[..., :3]; return oven(O * (1 - q[..., 3:]) + L * (.55 + .9 * l), q2) + sloer(L, 22, 6) * .45 + sloer(L, 80, 10) * .55
        L = q[..., :3] + q2[..., :3]; O = O * (1 - np.clip(q[..., 3:] + q2[..., 3:], 0, 1) * .7) + L * 1.15 + sloer(L, 26, 6) * 1.5 + sloer(L, 70, 10) * 1.3
    return O
def papskilt(c, x, y, b, rot, linjer, st=.265, tape=True):
    """et papirskilt sat fast med rød tape, i pladens mål"""
    h = b * (.20 + .27 * len(linjer)); c.save(); c.translate(x, y); c.rotate(rot); [c.drawRect(R(-b / 2 + d, -h / 2 + d * 1.4, b / 2 + d, h / 2 + d * 1.4), P((0, 0, 0), .16, sloer=3. + d)) for d in (2, 5)]; c.drawRect(R(-b / 2, -h / 2, b / 2, h / 2), Sh(lin_((-b / 2, -h / 2), (b / 2, h / 2), [(238, 234, 222), (205, 200, 186)])))
    for i, l in enumerate(linjer): s = min(b * st, b * .86 / bred(l, 100) * 100); txt(c, l, 0, -h / 2 + b * .14 + (i + .78) * b * .265, s, (18, 18, 20) if i or len(linjer) == 1 else (18, 18, 20))
    if tape: [(c.save(), c.translate(sx * b * .47, sy * h * .43), c.rotate(-sx * sy * 38), c.drawRect(R(-b * .15, -b * .045, b * .15, b * .045), P((196, 30, 28), .93)), c.drawRect(R(-b * .15, -b * .045, b * .15, -b * .030), P((255, 120, 110), .35)), c.restore()) for sx in (-1, 1) for sy in (-1, 1)]
    c.restore()
# ---------------------------------------------------------------- 1 kælderen
T_PAUSE = Tx([(84, 262, "DER' IKK' NOGEN", [w('der'), w('ikk'), w('nogen')]), (270, 384, 'PAUSE', [w('pause')])], 1.86)
def s_land(t):
    """elevatoren er lige landet i kælderen: lyset blinker, dørene hopper"""
    x, y, r = ryst(t, [(-.01, 34)]); M = cam(1.10 - .06 * ud(max(t, 0) / .5), .5, .47, r, 540 + x, 960 + y, 'el_k'); li = 1.0 - .55 * math.exp(-7 * max(t, 0)) * (math.sin(47 * t + 3.4) > 0); k = .05 * math.exp(-9 * max(t, 0)) * abs(math.sin(24 * t)); O = doer('el_k', M, k, np.full((H, W, 3), .55, f32) * np.array([1., .93, .8], f32), lys=li); return display(O, 'el_k', M, 'K', None, t)
def s_pause(t):
    p = w('pause'); k = knap('panel_k', 5); x, y, r = ryst(t, [(p, 16)]); z = bl(1.0, 1.10, bld(t, .3, 1.8)) + .10 * ud(d_(t, p, p + .12)); M = cam(z, .5, .5, r - .8, 540 + x, 960 + y, 'panel_k'); L = [(10, .9)]; b = (math.sin(t * 31) > -.2) * (t < p)
    O = panel('panel_k', M, PK, t, L + ([(5, .85)] if b else []))
    O = daempet(O)
    if t > p - .10: u = d_(t, p - .10, p); O = oven(O, iplade(M, lambda c: papskilt(c, k[0] - 10, k[1] + 8 + (1 - u) * -46, 224 * (1 + .9 * (1 - u)), -7 + 16 * (1 - u), ['UDE AF', 'DRIFT'])), min(1, u * 2))
    return T_PAUSE.paa(O, t)
PK = ['10', '11', '8', '9', '6', 'pause', '4', '5', '2', '3', 'K', '1']
def daempet(O, y0=380, y1=900, k=.60): return O * (1 - k * (1 - ss(y0, y1, YY)))[..., None]          # ro bag teksten
T_TRAVLT = T2("ALL'SAMM' HAR", [w('all'), w('samm'), w('har')], 'TRAVLT', [w('travlt')], 3.0)
def s_travlt(t):
    x, y, r = ryst(t, [(2.10, 14), (2.98, 16)]); M = cam(bl(1.02, 1.16, bld(t, 1.85, 2.95)), .5, .50, r, 540 + x, 960 + y, 'el_k'); k = aaben(t, 2.12, 2.98); B = bag_i('el_k', M, klip('stk/crowd', (t - 1.8), 1.7), 1.0, .62, .5) if k > .001 else None
    if B is not None: B = FARV(side(B, 10), .62) * np.array([1.0, .98, .90], f32)
    return T_TRAVLT.paa(display(doer('el_k', M, k, B), 'el_k', M, '1', None, t), t)
T_BIL = T2('HOP IND I', [w('hop'), w('ind'), w('i')], 'BILEN', [w('bilen')], 4.27)
T_AMG = Tx([(330, 250, 'AMG', [w('amg')]), (150, 612, 'SOUND', [w('sound')])], 5.27)
def s_bil(t):
    x, y, r = ryst(t, [(3.27, 12)]); q = bld(t, 3.3, 4.3); M = cam(bl(1.05, 1.42, q), .5, bl(.52, .60, q), r, 540 + x, 960 + y, 'el_k'); k = aaben(t, 3.27); B = bag_i('el_k', M, klip('mvk/bil', (t - 3.2) * .85), 1.06, .50, .5, g=1.35); return T_BIL.paa(display(doer('el_k', M, k, B), 'el_k', M, '1', None, t), t)
def s_badge(t):
    b = bas(t); I = klip('mvk/badge', .05 + (t - 4.28) * .95); q = 1.10 + .05 * (t - 4.3) + .05 * b; B = laeg(I, 540, 1010, 1920 * H / 816 * .64 * q, .525, .56, .6 * math.sin(t * 9) * b, 1.30, kant=cv2.BORDER_REFLECT_101); B = B * (1 - .75 * ss(1500, 1760, YY))[..., None]; M = cam(1.60 + .02 * b, .5, .60, 0., 540, 960, 'el_k'); O = doer('el_k', M, 1., B, .5, .3); return T_AMG.paa(O, t)
# ---------------------------------------------------------------- pengene vælter ind
R3 = np.random.default_rng(8); FLYV = [dict(x=R3.uniform(-.42, .42), y=R3.uniform(-.1, .5), vx=R3.uniform(-1, 1), vy=R3.uniform(-.7, .6), t=R3.uniform(-.02, .40), rx=R3.uniform(-60, 60), ry=R3.uniform(-60, 60), rz=R3.uniform(-60, 60), w=R3.uniform(-420, 420, 3), s=R3.uniform(.75, 1.2)) for _ in range(46)]
def ud_af(c, t, t0, x, y, b, n=46, s0=170, s1=720, g=1.0):
    """sedler, der vælter ud ad dørene mod kameraet"""
    for d in sorted(FLYV[:n], key=lambda d: -d['t']):
        u = (t - t0 - d['t'] * .7) / .50
        if not 0 < u < 1.15: continue
        e = u ** 1.35; seddel.en(c, x + d['x'] * b + d['vx'] * 620 * e, y + d['y'] * 420 + d['vy'] * 560 * e + g * 900 * e * e, bl(s0, s1 * d['s'], e), (1000, 500, 1000, 200)[int(d['s'] * 100) % 4], rx=d['rx'] + d['w'][0] * u * .6, ry=d['ry'] + d['w'][1] * u * .6, rz=d['rz'] + d['w'][2] * u * .4, boej=.07, fase=7 * u + d['x'] * 9, n=(12, 3), amb=.62)
@lru(None)
def pengevaeg():
    """bag dørene er der penge helt op: krøllede sedler i lag, med lampen ovenfra og mørke mellemrum"""
    r = np.random.default_rng(4); L = np.zeros((H, W, 3), f32) + .012; n = 0
    for lag_ in range(5):
        def g(c):
            for i in range(26): x, y = r.uniform(-60, W + 60), r.uniform(-40, H + 40); seddel.en(c, x, y, r.uniform(430, 600), (1000, 1000, 500, 1000, 200)[i % 5], rz=r.uniform(-75, 75), rx=r.uniform(-52, 52), ry=r.uniform(-52, 52), boej=r.uniform(.05, .10), fase=r.uniform(0, 6), n=(14, 3), amb=.50)
        q = flade(g); s = sloer(np.repeat(cv2.warpAffine(q[..., 3], np.float32([[1, 0, 10], [0, 1, 22]]), (W, H))[..., None], 3, 2), 16, 5); L = L * (1 - .72 * s); L = L * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:] ** 0 * (.42 + .14 * lag_)
    L = dug(np.clip(L, 0, 1) ** 1.12, .80) * np.array([1.0, .93, .80], f32); return ud8(L * (1.10 - .55 * ss(300, 1900, YY))[..., None])
T_BOOM = T2('FORRETNINGEN', [w('forretningen')], 'BOOMER', [w('boomer')], 6.50)
def s_boom(t):
    p = w('boomer'); x, y, r = ryst(t, [(p, 30), (5.9, 7), (5.62, 5)]); M = cam(1.0 + .09 * bld(t, 5.2, 6.1) - .05 * ud(d_(t, p, p + .3)), .5, .50, r, 540 + x, 960 + y, 'el_k'); bul = .05 * max(0, math.sin((t - 5.3) * 14)) * (t < p) * bld(t, 5.35, 6.0); k = max(aaben(t, p + .02, h=.09), bul); B = bag_i('el_k', M, pengevaeg(), 1.05, .5, .5 + .3 * d_(t, p, p + 1)) * 1.05; O = display(doer('el_k', M, k, B, .7), 'el_k', M, str(int(bl(2, 9, d_(t, 5.3, 6.1)))), True, t); O = T_BOOM.paa(O, t); return oven(O, flade(lambda c: ud_af(c, t, p - .02, 540, 1150, 620))) if t > p - .03 else O
T_BEG = T2('MEN TING SKAL', [w('men'), w('ting'), w('skal')], 'BEGRAVES', [w('begraves')], 7.88)
def jord(t, t0, M, n='el_k'):
    """jord, der drysser ned i åbningen"""
    x0, y0, x1, y1 = kasse(n, M); r = np.random.default_rng(12)
    def g(c):
        for i in range(230):
            a, b, v, s = r.uniform(0, 1), r.uniform(-.1, .5), r.uniform(1.2, 2.6), r.uniform(2, 11) ** 1.0; u = t - t0 - b
            if u < 0: continue
            y = y0 - 20 + 1500 * v * u * u * .8 + 260 * u; f = r.uniform(.5, 1.1)
            if y < y1 + 30: c.drawOval(R(x0 + a * (x1 - x0) - s, y - s * (1 + u * 2), x0 + a * (x1 - x0) + s, y + s), P((74 * f, 52 * f, 34 * f), .95))
    q = flade(g); U = (XX > x0) & (XX < x1) & (YY > y0) & (YY < y1 + 14); return q * U[..., None]
def s_beg(t):
    p = w('begraves'); x, y, r = ryst(t, [(p, 20)]); M = cam(bl(1.04, 1.15, bld(t, 6.5, 7.9)), .5, .53, r, 540 + x, 960 + y, 'el_k'); k = aaben(t, p + .02, h=.16); I = plade('b_jord'); B = bag_i('el_k', M, I, 1.03, .5, .75) * np.array([1.05, 1., .92], f32); e = int(bl(1, -6.9, d_(t, 6.5, p - .02))); O = doer('el_k', M, k, B, .45); O = oven(O, jord(t, p - .06, M)) if t > p - .06 else O; O = display(O, 'el_k', M, str(e) if e else 'K', False if t < p else None, t); return T_BEG.paa(O, t)
# ---------------------------------------------------------------- fra en kælder til en penthouse
T_KAEL = T2('STADIG FRA EN', [w('stadig'), w('fra'), w('en')], 'KÆLDER', [w('kælder')], 8.90)
T_PENT = T2('TIL EN FUCKING', [w('til'), w('en', 2), w('fucking')], 'PENTHOUSE', [w('penthouse')], 10.42)
@lru(None)
def etager(): b = lambda n: plade(n); return [(b('b_kaelder'), .5, .6), (klip('stk/crowd', .9), .62, .5), (klip('stk/shib', 1.2), .5, .5), (foto('px1010657'), .62, .5), (klip('stk/paris', .8), .97, .5), (foto('px2909241'), .7, .8), (klip('mvk/pool', .3), .5, .5), (b('b_pent'), .5, .6)]
def s_tur(t):
    """dørene står åbne hele vejen op: etagerne suser forbi"""
    a, p = 8.86, w('penthouse'); u = d_(t, a, p); f = lambda u: 7 * (u * u * (3 - 2 * u)); P0 = f(u); v = (f(min(u + .03, 1)) - f(max(u - .03, 0))) / .06 / 30 / (p - a); x, y, r = ryst(t, [(p, 22), (7.98, 6)]); y += 5 * math.sin(t * 90) * (0 < u < 1); M = cam(1.12 + .05 * u + .05 * bld(t, p, 10.4), .5, .53, r, 540 + x, 960 + y, 'el_k'); L = etager(); fl = 1. if t > a else .72 + .28 * (math.sin(t * 23) * math.sin(t * 7.1) > -.3)
    B = rul('el_k', M, L, P0, v) if t < p + .4 else rul('el_k', M, L, 7., 0.); B = B * (fl if u <= 0 else 1); k = aaben(t, 8.0); O = doer('el_k', M, k, B, .75, .45); s = 'K' if t < a else 'PH' if t >= p else str(int(1 + 59 * u ** 1.5)); return T_PENT.paa(T_KAEL.paa(display(O, 'el_k', M, s, True if a < t < p else None, t), t), t)
# ---------------------------------------------------------------- højttaleren i elevatoren
@lru(None)
def _hoejt():
    I = plade('el_k')[900:1900, 330:760].astype(f32) / 255; I = cv2.resize(I, (W, H), interpolation=cv2.INTER_CUBIC); I = I * 1.0 + stoej(31, W, H, 0)[..., None] * 0 + cv2.blur(stoej(32, W, H, .6), (91, 1))[..., None] * .020; p = 14.5; h = p * .866; j = np.round(YY / h); o = (j % 2) * p / 2; i = np.round((XX - o) / p); cx, cy = i * p + o, j * h; d = np.hypot(XX - cx, YY - cy); L = flade(lambda c: maerker.logo(c, 'amg', 540, 905, 960, farve='#ffffff', skygge=None))[..., 3]; L = cv2.GaussianBlur(L, (0, 0), 1.6); m = cv2.remap(L, np.clip(cx, 0, W - 1), np.clip(cy, 0, H - 1), cv2.INTER_LINEAR); rr = np.hypot(cx - 540, (cy - 905)); ind = (np.hypot((cx - 540) / 500, (cy - 905) / 640) < 1); hul = (1 - ss(4.0, 5.2, d)) * ind; kant = np.exp(-((d - 5.5) / .9) ** 2) * ind * np.clip((YY - cy) / 5, -1, 1); return I, hul[..., None].astype(f32), kant[..., None].astype(f32), m[..., None].astype(f32), rr[..., None].astype(f32), np.exp(-(d / 3.0) ** 2)[..., None].astype(f32)
T_SOUND = Tx([(230, 300, 'SOUND', [w('sound', 2)])], 12.28)
def s_hoejt(t):
    """AMG SOUND: hullerne i højttaleren danner AMG og lyser i takt med sangens egen bas"""
    I, hul, kant, m, rr, kerne = _hoejt(); a = ud(d_(t, w('amg', 2) - .03, w('amg', 2) + .08)); E = np.interp(rr[..., 0].ravel()[:1], [0], [0]); e = np.array([bas(max(t - q / 30, 0)) for q in range(12)], f32); amp = np.interp(rr[..., 0], np.arange(12) * 90., e)[..., None].astype(f32); z = 1 + .035 * bas(t); O = I * (1 - .96 * hul) + kant * .22; O = O * (1 + .10 * np.sin(rr / 60 - t * 22) * amp); f = np.array([1.0, .13, .07], f32); g = hul * m * a * (.50 + .80 * amp); L = g * f + g * kerne * np.array([.35, .42, .30], f32); O = O + L + sloer(L, 20, 6) * .75 + sloer(L, 70, 10) * .9; x, y, r = ryst(t, [(w('amg', 2), 14), (w('sound', 2), 14)]); O = flyt_(O, x, y, r, z * 1.02 + .03 * d_(t, 10.4, 12.3)); return T_SOUND.paa(O, t)
def flyt_(I, dx, dy, rot, s): M = cv2.getRotationMatrix2D((540, 960), rot, s); M[:, 2] += (dx, dy); return cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
T_MAS = Tx([(196, 262, 'MASERATI', [w('maserati')]), (150, 494, 'SOUND', [w('sound', 3)])], 14.62)
def s_mas(t):
    p, q = w('maserati'), w('sound', 3); b = bas(t); x, y, r = ryst(t, [(p, 16), (q, 16)]); M = cam(1.0 + .06 * bld(t, 12.25, p) + (.30 + .03 * b) * ud(d_(t, p - .02, p + .5)), .5, .56, r, 540 + x, 960 + y, 'el_k'); k = aaben(t, p + .02, 14.56, h=.17); I = klip('mvk/mas1', (t - p + .05) * .75) if t < q else klip('mvk/mas2', (t - q) * .42); B = bag_i('el_k', M, I, 1.05, .68 if t < q else .5, .55, g=1.12) if k > .001 else None; O = doer('el_k', M, k, B, .8, .5); return T_MAS.paa(display(O, 'el_k', M, 'PH', None, t), t)
# ---------------------------------------------------------------- vers 1: stål
def bitmap(s, k=1): A = prikker(s); return np.kron(A, np.ones((k, k), f32))
def paa_(Z, A, y, x):
    h, b = A.shape; x, y = int(x), int(y); a, z = max(x, 0), min(x + b, Z.shape[1])
    if z > a: Z[y:y + h, a:z] = np.maximum(Z[y:y + h, a:z], A[:, a - x:z - x][:max(0, Z.shape[0] - y)])
KURV = [3, 5, 4, 7, 6, 9, 7, 8, 12, 10, 13, 12, 15, 14, 18, 16, 21, 24, 23, 28, 31]
T_KURS = Tx([(84, 392, 'KURSEN DEN ER', [w('kursen'), w('den'), w('er')]), (250, 512, 'STEGET', [w('steget')])], 16.50)
T_SAH = Tx([(84, 1262, 'SAHBE', [w('sahbe')])], 16.50)
T_DOB = Tx([(84, 392, 'DOBBEL OP I', [w('dobbel'), w('op', 1), w('i', 2)]), (300, 512, 'PRIS', [w('pris')])], 17.52)
def s_kurs(t):
    """displayet er en børskurs: den stiger på STEGET og bliver dobbelt på PRIS"""
    x, y, r = ryst(t, [(w('steget'), 12), (w('pris'), 18)]); M = cam(3.28 + .10 * bld(t, 14.7, 16.4) + .06 * ud(d_(t, w('pris'), w('pris') + .2)), .503, .2098, r, 540 + x, 1060 + y, 'el_s'); O = vis(plade('el_s'), M) * .72; Z = np.zeros((34, 98), f32); s = w('steget'); d = w('dobbel'); pr = w('pris')
    if t < d - .02:
        u = d_(t, 14.75, s) * .62 + .38 * ud(d_(t, s - .02, s + .30)); n = int(u * 97); xs = np.arange(98); ys = np.interp(xs, np.linspace(0, 97, len(KURV)), KURV)
        for i in range(1, n + 1): a, b = sorted((ys[i - 1], ys[i])); Z[int(33 - b):int(33 - a) + 1, i] = 1.; Z[int(33 - a) + 1:, i] = .10
        v = int(np.interp(n, [0, 60, 97], [212, 309, 500])); paa_(Z, bitmap('▲' if n > 6 else ' '), 2, 2); paa_(Z, bitmap(str(v) + ' KR'), 2, 10)
    else: u = d_(t, d, pr); v = int(500 + 500 * u ** 1.4 // 1) if t < pr else 1000; A = bitmap(str(v), 3); bl_ = t < pr or math.sin((t - pr) * 19) > -.75; paa_(Z, A * bl_, 7, (98 - A.shape[1]) / 2); paa_(Z, bitmap('▲'), 2, 1); paa_(Z, bitmap('X2'), 25, 86) if t > pr else None
    T = tavle(Z, 12, 0); T = np.pad(T, ((14, 14), (14, 14), (0, 0))); h, b = T.shape[:2]; x0, y0, x1, y1 = DOER['el_s'][5]; G = cv2.getPerspectiveTransform(np.float32([[0, 0], [b, 0], [b, h], [0, h]]), np.float32([pt(M, *p) for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])); u = cv2.warpPerspective(T, G, (W, H), flags=cv2.INTER_AREA); a = cv2.warpPerspective(np.ones((h, b), f32), G, (W, H))[..., None]; O = O * (1 - a * .92) + u * 1.2 + sloer(u, 24, 6) * 1.6 + sloer(u, 90, 12) * 1.5 * (.3 + (O @ LUM)[..., None]); return T_DOB.paa(T_SAH.paa(T_KURS.paa(O, t), t), t)
T_SANT = T2('SOLO', [w('solo')], 'SANTORINI', [w('santorini')], 18.72, cl=100)
T_PAR = Tx([(84, 612, 'OG LIDT', [w('og'), w('lidt')]), (190, 732, 'SHOPPING', [w('shopping')]), (130, 956, 'I PARIS', [w('i', 3), w('paris')])], 20.02)
POSE = [('louis-vuitton', '#3a1c0a', 68, 293), ('dior', '#14110f', 293, 503), ('prada', '#e9e2cf', 505, 722), ('gucci', '#d9b46a', 722, 946)]          # mærket, dets farve, og hvor posen står i pladen (promille)
@lru(None)
def poser_():
    """de fire poser skåret fri hver for sig. Den grønne kan ikke skæres på farven, kun på lyset"""
    I = plade('poser').astype(f32) / 255; h, b = I.shape[:2]; R_ = []
    for i, (_, _, x0, x1) in enumerate(POSE):
        q = I[int(h * .155):int(h * .838), int(b * x0 / 1000):int(b * x1 / 1000)]; g = q[..., 1] - np.maximum(q[..., 0], q[..., 2]); a = 1 - (ss(.46, .60, q[..., 1]) * ss(.2, .4, g) if i == 3 else ss(.06, .2, g)); a = cv2.GaussianBlur(cv2.erode(a.astype(f32), np.ones((3, 3), np.uint8)), (0, 0), 1.); q = q.copy(); q[..., 1] = q[..., 1] if i == 3 else np.minimum(q[..., 1], np.maximum(q[..., 0], q[..., 2]) * 1.03); R_.append(np.dstack([q * a[..., None], a]).astype(f32))
    return R_
def pose(O, i, x, bund, h, rot=0., sk=1.):
    Q = poser_()
    if not Q: return O
    q = Q[i % len(Q)]; H_, W_ = q.shape[:2]; k = h / H_; M = cv2.getRotationMatrix2D((W_ / 2, H_), rot, k); M[0, 2] += x - W_ / 2; M[1, 2] += bund - H_; n, f = POSE[i % 4][:2]; L = flade(lambda c: maerker.logo(c, n, W_ / 2, H_ * .64, W_ * (.46 if n in ('louis-vuitton', 'gucci') else .60), farve=f, skygge=None), W_, H_); q = np.dstack([q[..., :3] * (1 - L[..., 3:] * .93) + L[..., :3] * .93 * (.86 + .25 * (q[..., :3] @ LUM)[..., None]) * q[..., 3:], q[..., 3]]); q = cv2.warpAffine(q.astype(f32), M, (W, H), flags=cv2.INTER_AREA); s = cv2.warpAffine(q[..., 3], np.float32([[1, 0, 16], [0, .10, bund * .90 + 6]]), (W, H)); s = sloer(np.repeat(s[..., None], 3, 2), 16, 5)[..., :1]; O = O * (1 - .7 * s * sk); return O * (1 - q[..., 3:]) + q[..., :3] * .92
def s_ferie(t):
    """én etage er Santorini, den næste er Paris: dørene står åbne, mens elevatoren kører op"""
    a, b = 18.60, 18.98; u = d_(t, a, b); f = lambda u: u * u * (3 - 2 * u); v = (f(min(u + .05, 1)) - f(max(u - .05, 0))) / .1 / 30 / (b - a); p = f(u); x, y, r = ryst(t, [(w('santorini'), 8), (b, 9)]); M = cam(1.0 + .10 * bld(t, 17.5, 18.7) + .05 * bld(t, 18.9, 20), .5, .52, r, 540 + x, 960 + y, 'el_s'); k = aaben(t, 17.74, 20.0); z = bl(1.0, .0, d_(t, 17.5, 18.9)); L = [(foto('px1010657'), .60 + .04 * z, .5), (klip('stk/paris', (t - 18.7) * 1.2), .985, .5)]; B = FARV(rul('el_s', M, L, p, v), .74) if k > .001 else None; O = doer('el_s', M, k, B, .62, .5); O = display(O, 'el_s', M, '30' if u < .5 else '75', True if 0 < u < 1 else None, t); O = T_PAR.paa(T_SANT.paa(O, t), t)
    for i, (tt, xx, h, ro) in enumerate([(w('shopping'), 190, 560, 3), (w('shopping') + .16, 872, 520, -4), (w('i', 3), 420, 356, -3), (w('paris'), 648, 366, 4)]):
        if t > tt - .12: q = d_(t, tt - .12, tt); e = 0 if t < tt else math.exp(-13 * (t - tt)) * math.sin(30 * (t - tt)); O = pose(O, i, xx, 1838 - (1 - q) ** 2 * 900 - 8 * abs(e), h * (1 - .05 * e), ro + 14 * (1 - q) + 3 * e, q)
    return O
T_YAH = Tx([(190, 146, 'YAHRI', [w('yahri')])], 21.42)
def s_spejl(t):
    """de to fra videoen i elevatorens spejl"""
    M = cam(1.0 + .05 * bld(t, 20, 21.4), .5, .42, 0., 540, 840, 'spejl'); q = vis(groen('spejl'), M); x0, y0, x1, y1 = groenkasse('spejl') if 'spejl' in har() else (150, 300, 620, 900); (a, b), (c, d) = pt(M, x0, y0), pt(M, x1, y1); I = klip('mvk/to', (t - 20.0) * .8); B = laeg(I[:, ::-1], (a + c) / 2, (b + d) / 2 + 235, max(c - a, (d - b) * 1920 / 816) * 1.12, .68, .50, 0., 1.5); B = FARV(B, .80); O = q[..., :3] + B * (1 - q[..., 3:]) * .95; return T_YAH.paa(O, t)
@lru(None)
def har(): return {os.path.basename(f)[:-4] for m in ('pl', 'pl2') for f in glob.glob(ROD + m + '/*.png')}
T_POL = T2("FUCK OGS' THE", [w('fuck'), w('også'), w('the')], 'POLICE', [w('police')], 22.66)
def s_politi(t):
    """de løber efter elevatoren, og dørene lukker for næsen af dem"""
    x, y, r = ryst(t, [(22.36, 18)]); M = cam(1.06 + .06 * bld(t, 21.4, 22.4), .5, .52, r, 540 + x, 960 + y, 'el_s'); k = aaben(t, None, 22.36, hl=.62) if t < 22.36 else .016; z = 1.0 + .55 * bld(t, 21.2, 22.5); u = (t - 21.4) * 9; B = bag_i('el_s', M, plade('b_politi'), 1.04 * z, .5, .62, dy=10 * abs(math.sin(u)), dx=6 * math.sin(u * .5)); s = .5 + .5 * math.sin(slag(t) * math.pi); B = B * (.55 + .5 * s) + np.array([.02, .07, .30], f32) * (1 - s) * .9 + (B @ LUM)[..., None] * np.array([.1, .3, 1.], f32) * .7; return T_POL.paa(display(doer('el_s', M, k, B * (1 if t < 22.36 else 2.2), 1.3, .7), 'el_s', M, '2', None, t), t)
T_FAED = Tx([(84, 150, 'ØKONOMISK', [w('økonomisk')]), (210, 264, 'FÆDRE', [w('fædre')]), (84, 506, 'PARTNER', [w('partner')])], 23.86)
SKILTP = (384, 1066, 98, 24)          # messingskiltet under rammen: midten, bredden og versalhøjden i pladens mål
def s_ramme(t):
    """stifterne hænger i guldramme på væggen i elevatoren"""
    M = cam(1.03 + .08 * bld(t, 22.6, 23.9), .5, .54, -.3, 540, 960 + ryst(t, [(w('partner'), 14)])[1], 'ramme'); q = vis(groen('ramme'), M); x0, y0, x1, y1 = groenkasse('ramme') if 'ramme' in har() else (150, 600, 620, 860); (a, b), (c, d) = pt(M, x0, y0), pt(M, x1, y1); I = klip('mvk/to', .05 + (t - 22.6) * .35); B = laeg(I, (a + c) / 2, (b + d) / 2, max(c - a, (d - b) * 1920 / 816) * 1.04, .315 if t < w('partner') else .80, .5, 0., 1.35); B = tone(B, (1.10, .96, .76), .45); y, x = YY - b, XX - a; B = B * np.clip(.35 + np.minimum(np.minimum(x, c - XX), np.minimum(y, d - YY)) / 34, .35, 1)[..., None]; O = q[..., :3] + B * (1 - q[..., 3:]); X, Y, br, h = SKILTP; O = oven(O, iplade(M, lambda c: (txt(c, 'STIFTERNE', X + .7, Y + h * .5 + .9, min(h, br * .84 / bred('STIFTERNE', 100, 'barlow-condensed-800') * 100), (255, 236, 180), 'barlow-condensed-800', .8), txt(c, 'STIFTERNE', X, Y + h * .5, min(h, br * .84 / bred('STIFTERNE', 100, 'barlow-condensed-800') * 100), (50, 34, 12), 'barlow-condensed-800')))); return T_FAED.paa(O, t)
# ---------------------------------------------------------------- alting har sin pris
def prismaerke(c, x, y, b, rot, navn, pris, k=1., gul=False):
    """en prislap fra en prispistol: hvid eller gul, med stregkode, i pladens mål"""
    h = b * .60; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.drawRRect(RR(-b / 2 + 2, -h / 2 + 4, b / 2 + 3, h / 2 + 5, b * .05), P((0, 0, 0), .45, sloer=b * .025)); c.drawRRect(RR(-b / 2, -h / 2, b / 2, h / 2, b * .05), Sh(lin_((-b / 2, -h / 2), (b / 2, h / 2), [(255, 216, 50), (238, 184, 24)] if gul else [(250, 248, 242), (222, 218, 208)])))
    s = min(b * .15, b * .86 / bred(navn, 100, 'barlow-condensed-800') * 100); txt(c, navn, -b * .44, -h * .30, s, (20, 20, 22), 'barlow-condensed-800', just='v'); s = min(b * .315, b * .88 / bred(pris, 100) * 100); txt(c, pris, 0, h * .215, s, (206, 24, 28)); r = np.random.default_rng(len(navn) * 7); xx = -b * .43
    while xx < b * .40: v = r.uniform(.006, .022) * b; c.drawRect(R(xx, h * .30, xx + v, h * .43), P((20, 20, 22))); xx += v + r.uniform(.008, .02) * b
    c.restore()
LAP = [('DØR', '4.995,-', 262, 700, 150, -6), ('DISPLAY', '2.495,-', 386, 283, 120, 4), ('GELÆNDER', '899,-', 700, 880, 118, 12), ('LUFT', '50,-', 512, 775, 150, 8), ('TAVSHED', '10.000,-', 222, 985, 156, -4), ('LYS', '199,-', 120, 100, 104, -12), ('GULV', '1.250,-', 470, 1262, 130, 3), ('EN TUR OP', '1.000,-', 505, 560, 150, -9)]
r_ = np.random.default_rng(31); LAP2 = [(n, p, float(r_.uniform(40, 728)), float(r_.uniform(190, 1310)), float(r_.uniform(92, 150)), float(r_.uniform(-24, 24))) for n, p in [('SKRUE', '4,-'), ('RIDSE', '35,-'), ('SPEJL', '1.499,-'), ('EKKO', '75,-'), ('ETAGE', '900,-'), ('KNAP', '49,-'), ('STØV', '2,-'), ('ALARM', '600,-'), ('KABEL', '3.200,-'), ('MINUT', '20,-'), ('VENNER', '0,-'), ('VENTETID', '15,-'), ('UDSIGT', '9.999,-'), ('HJØRNE', '120,-')] * 3]; LAP2 = [q for q in LAP2 if not (930 < q[3] < 1095 and 190 < q[2] < 580)]          # vandmærket skal stå frit
T_PRIS = T2('ALTING HAR SIN', [w('alting'), w('har', 2), w('sin')], 'PRIS', [w('pris', 2)], 25.10, cs=290)
T_PRI2 = T2('ALTING HAR SIN', [w('alting', 2), w('har', 3), w('sin', 2)], 'PRIS', [w('pris', 3)], 26.10, y=612, cs=290)
def s_pris(t):
    p2 = w('alting', 2) - .06; an = t > p2; x, y, r = ryst(t, [(w('pris', 2), 14), (w('pris', 3), 20)]); M = cam(bl(1.42, 1.26, bld(t, 23.8, 25.0)) if not an else bl(1.10, 1.0, ud(d_(t, p2, 26.0))), .5, .46 if not an else .5, r + (-1.5 if not an else 1.0), 540 + x, 960 + y, 'el_s'); O = vis(plade('el_s'), M); O = display(O, 'el_s', M, 'PH', None, t); G_ = [w('alting') + .03, w('har', 2), w('sin'), w('pris', 2), w('pris', 2) + .15, w('pris', 2) + .30, w('pris', 2) + .40, w('alting') + .15]
    def g(c):
        for i, (q, tt) in enumerate(zip(LAP, G_)):
            if t > tt - .06: k = d_(t, tt - .06, tt); prismaerke(c, *q[2:], q[0], q[1], 1 + 1.3 * (1 - k), i % 3 == 1)
        if an:
            for i, q in enumerate(LAP2):
                tt = p2 + .05 + i * .021
                if t > tt - .06: k = d_(t, tt - .06, tt); prismaerke(c, *q[2:], q[0], q[1], 1 + 1.0 * (1 - k), i % 3 == 0)
    O = oven(O, iplade(M, g)); return (T_PRI2 if an else T_PRIS).paa(O, t)
# ---------------------------------------------------------------- fis og spis
T_FIS = Tx([(84, 262, "DER' IK' SÅ MEGET", [w('der', 2), w('ik'), w('så'), w('meget')]), (270, 384, 'FIS', [w('fis')])], 27.17)
def fisskilt(c, x, y, r):
    """emaljeskiltet: sky i rød ring"""
    b, h = r * 2.7, r * 3.5; c.drawRRect(RR(x - b / 2 + 4, y - h / 2 + 7, x + b / 2 + 5, y + h / 2 + 8, 10), P((0, 0, 0), .5, sloer=6.)); c.drawRRect(RR(x - b / 2, y - h / 2, x + b / 2, y + h / 2, 9), Sh(lin_((x - b / 2, y - h / 2), (x + b / 2, y + h / 2), [(250, 249, 245), (214, 212, 206)]))); [c.drawCircle(x + sx * (b / 2 - 8), y + sy * (h / 2 - 8), 3.4, P((120, 120, 122))) for sx in (-1, 1) for sy in (-1, 1)]; cy = y - r * .42
    [c.drawCircle(x + dx * r, cy + dy * r, q * r, P((40, 42, 46))) for dx, dy, q in ((-.34, .10, .24), (-.10, -.12, .30), (.20, -.04, .27), (.38, .16, .18), (.0, .16, .26))]; [c.drawPath(blod([(x + (d - .02) * r, cy + .42 * r), (x + (d + .06) * r, cy + .52 * r), (x + (d - .04) * r, cy + .60 * r), (x + (d + .04) * r, cy + .70 * r)], False), P((40, 42, 46), 1., r * .045)) for d in (-.22, .02, .26)]; c.drawCircle(x, cy, r, P((204, 22, 28), 1., r * .20)); d = r * .70; c.drawLine(x - d, cy - d, x + d, cy + d, P((204, 22, 28), 1., r * .20)); txt(c, 'INGEN FIS', x, y + h * .36, min(r * .62, b * .84 / bred('INGEN FIS', 100) * 100), (20, 20, 22)); txt(c, 'I ELEVATOREN', x, y + h * .445, r * .26, (20, 20, 22), 'barlow-condensed-800')
SX, SY = 384, 800
def s_fis(t):
    x, y, r = ryst(t, [(w('fis'), 14)]); M = cam(1.30 + .10 * bld(t, 26.0, 27.2), .5, .58, r + .6, 540 + x, 960 + y, 'el_s'); O = vis(plade('el_s'), M); k = d_(t, w('fis') - .8, w('fis') - .72); O = oven(O, iplade(M, lambda c: fisskilt(c, SX, SY + 40, 84 * (1 + .3 * (1 - k)))), k); return T_FIS.paa(O, t)
SP = [w('spis'), w('spis', 2), w('spis', 3)]; T_DET = Tx([(84, 612, 'DET BARE', [w('det'), w('bare')])], 28.68); T_SPIS = [Tx([(290, 732, 'SPIS', [p])], e) for p, e in zip(SP, SP[1:] + [28.68])]
def s_spis(t):
    """dørene er en mund: de tygger tre gange"""
    x, y, r = ryst(t, [(p, 18) for p in SP] + [(p - .10, 12) for p in SP[1:]]); M = cam(1.05 + .05 * (bisect(SP, t)), .5, .53, r, 540 + x, 960 + y, 'el_s'); i = max(bisect(SP, t + .10) - 1, 0); p = SP[i]; k = aaben(t, p, h=.10) if t > p - .10 else 0.
    if i < 2 and t > SP[i + 1] - .20: k = min(k, 1 - d_(t, SP[i + 1] - .20, SP[i + 1] - .10) ** 1.6)
    if t > 28.50: k = 1 - d_(t, 28.50, 28.64) ** 1.6
    B = bag_i('el_s', M, plade(f'mad{i + 1}'), 1.04 + .10 * (t - p), .5, .62) if k > .001 else None; O = doer('el_s', M, k, B, .9, .5); O = T_DET.paa(display(O, 'el_s', M, 'NAM' if t > SP[0] else '4', None, t), t); return T_SPIS[i].paa(O, t)
def bisect(L, t): return sum(t >= a for a in L)
# ---------------------------------------------------------------- tråde og bevis
T_TRA0 = Tx([(84, 400, 'T-T-TRÆKKER STADIG', [w('trækker'), w('stadig', 2)])], 29.70); T_TRAA = Tx([(250, 640, 'T R Å D E', [w('tråde') + .025 * i for i in range(5)])], 29.70, mellem=.05)
def s_traad(t):
    """elevatorskakten nedefra: ordet hænger i wirerne"""
    n = 'skakt_op'; M = cam(1.12 + .10 * bld(t, 28.6, 29.8), .5, .5, -3 + 5 * bld(t, 28.6, 29.8), 540, 960, n); O = vis(plade(n), M); p = w('tråde'); sv = lambda i, tt: (0, 0, 1, 0) if T_TRAA.O[i]['h'] < 120 else (0, (1 - ud(d_(tt, T_TRAA.O[i]['t'] - .03, T_TRAA.O[i]['t'] + .14))) * -420 + 12 * math.exp(-5 * max(tt - T_TRAA.O[i]['t'], 0)) * math.sin(26 * (tt - T_TRAA.O[i]['t'])), 1, 3.0 * math.sin(5.2 * (tt - p) + i * 1.3) * math.exp(-1.2 * max(tt - p, 0)))
    if t > p - .06:
        def g(c):
            for i, o in enumerate(T_TRAA.O):
                if o['h'] < 120: continue
                _, dy, _, ro = sv(i, t); x = o['x'] + o['b'] / 2; yy = o['y'] - o['h'] + dy + 6; [c.drawLine(x + ro * 5 + e - 0, -20, x + e, yy, P(f, 1., br)) for e, f, br in ((2, (0, 0, 0), 7), (0, (150, 152, 150), 5), (-1.4, (226, 226, 220), 1.6))]
        q = flade(g); O = oven(O, q)
    return T_TRA0.paa(T_TRAA.paa(O, t, lambda i, o, tt: sv(i, tt)), t)
T_BEV = Tx([(84, 262, "MEN DE HAR IKK' NOGET", [w('men', 2), w('de'), w('har', 4), w('ikk', 2), w('noget')]), (270, 384, 'BEVIS', [w('bevis')])], 31.12)
def fyldt(q):
    """tasken er åben, så den bliver fyldt med penge: krøllede sedler i åbningen med skygge langs kanten"""
    h, w_ = q.shape[:2]; r = np.random.default_rng(6); PO = [(.215, .275), (.30, .385), (.40, .475), (.50, .555), (.615, .632), (.655, .575), (.735, .485), (.775, .405), (.62, .30), (.48, .205), (.38, .155), (.29, .19), (.24, .225)]; pl = sti([(x * w_, y * h) for x, y in PO])
    def g(c):
        c.clipPath(pl, skia.ClipOp.kIntersect, True)
        for i in range(34): u, v = r.uniform(.0, 1), r.uniform(-1, 1); x, y = bl(.28, .70, u), bl(.24, .53, u); seddel.en(c, (x + v * .085) * w_, (y - v * .10) * h, r.uniform(.27, .34) * w_, (1000, 1000, 500, 1000, 200)[i % 5], rz=38 + r.uniform(-40, 40), rx=r.uniform(-45, 45), ry=r.uniform(-45, 45), boej=r.uniform(.05, .1), fase=r.uniform(0, 6), n=(12, 3), amb=.55, skygge=(4, 8, 9, .6))
    m = flade(lambda c: c.drawPath(pl, P((255, 255, 255))), w_, h)[..., 3]; k = flade(g, w_, h); d = np.clip(cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5) / 95, .12, 1)[..., None]; o = q.copy(); o[..., :3] = o[..., :3] * (1 - k[..., 3:]) + k[..., :3] * d * .78; Y, X = np.mgrid[0:h, 0:w_]; v = ((Y > .845 * h) & (X > .56 * w_)).astype(f32); o *= (1 - cv2.GaussianBlur(v, (0, 0), 3))[..., None]; return o.astype(f32)
@lru(None)
def _sprite(n):
    q = groen(n); a = q[..., 3] > .5; y, x = np.nonzero(cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))); q = q[y.min():y.max() + 1, x.min():x.max() + 1] if len(y) else q[:40, :40] * 0; return fyldt(q) if n == 'taske' and len(y) else q
def sprite(O, n, x, y, b, rot=0., a=1., lys=1., sk=None, slr=0.):
    q = _sprite(n); h, w_ = q.shape[:2]; k = b / w_
    if k < .5: s = min(.5 / k, 8); q = cv2.resize(q, None, fx=1 / s, fy=1 / s, interpolation=cv2.INTER_AREA); h, w_ = q.shape[:2]; k = b / w_
    M = cv2.getRotationMatrix2D((w_ / 2, h / 2), rot, k); M[0, 2] += x - w_ / 2; M[1, 2] += y - h / 2; q = cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_LINEAR); q = np.ascontiguousarray(q)
    if slr > 1: q = cv2.GaussianBlur(q, (0, 0), slr)
    if sk: s = cv2.warpAffine(q[..., 3], np.float32([[1, 0, sk[0]], [0, 1, sk[1]]]), (W, H)); s = sloer(np.repeat(s[..., None], 3, 2), sk[2], 5)[..., :1]; O = O * (1 - sk[3] * s)
    return O * (1 - q[..., 3:] * a) + q[..., :3] * lys * a
@lru(None)
def _kamera(med):
    """overvågningsbilledet i 1000 x 750: elevatoren med tasken, og uden"""
    I = celle(plade('cctv' if med else 'cctv_tom'), 1000, 750, .5, .90)
    if med: Z = np.zeros((H, W, 3), f32); Z[:750, :1000] = I; I = sprite(Z, 'taske', 560, 330, 390, -8, lys=1.1, sk=(20, 28, 14, .6))[:750, :1000]
    return I
def s_bevis(t):
    p = w('bevis'); M = cam(1.05 + .09 * bld(t, 29.6, 31.1), .5, .56, .4, 540, 960, 'monitor'); q = vis(groen('monitor'), M); x0, y0, x1, y1 = groenkasse('monitor') if 'monitor' in har() else (180, 620, 590, 940); (a, b), (c, d) = pt(M, x0, y0), pt(M, x1, y1); g = d_(t, p - .10, p) * (1 - d_(t, p + .06, p + .22)); r = np.random.default_rng(int(t * 30)); I = _kamera(t < p).copy(); l = (I @ LUM)[..., None]; I = np.repeat(np.clip(l * .88, 0, 1) ** 1.2, 3, 2) * np.array([.86, 1.0, .94], f32)
    if g > 0:
        for _ in range(14): y, h = r.integers(0, 700), r.integers(8, 60); I[y:y + h] = np.roll(I[y:y + h], int(r.normal(0, 130) * g), 1)
        I = I * (1 - .5 * g) + r.uniform(0, 1, (750, 1000, 1)).astype(f32) * .55 * g
    s = int(t * 30) % 30; u = flade(lambda c: (txt(c, 'KAM 04  ELEVATOR', 92, 104, 52, (235, 245, 238), 'barlow-condensed-800', just='v'), txt(c, f'03:14:{int(t) % 60:02d}:{s:02d}', 908, 104, 52, (235, 245, 238), 'barlow-condensed-800', just='h'), (int(t * 2) % 2 == 0) and c.drawCircle(106, 656, 15, P((255, 40, 40))), txt(c, 'REC', 136, 674, 52, (235, 245, 238), 'barlow-condensed-800', just='v'), (t > p + .16) and txt(c, 'INGENTING AT SE', 908, 674, 52, (235, 245, 238), 'barlow-condensed-800', just='h')), 1000, 750); I = oven(I, u); yy = np.arange(750)[:, None, None]; I = I * (.86 + .14 * np.sin(yy * 2.1)) * (1 + .10 * np.exp(-(((yy - (t * 330) % 900) / 60.) ** 2))) + r.normal(0, .03, (750, 1000, 1)).astype(f32); v, h_ = (np.linspace(-1, 1, 750)[:, None], np.linspace(-1, 1, 1000)[None]); I = np.clip(I * (1 - .35 * (v ** 2 + h_ ** 2) / 1.4)[..., None], 0, 1)
    m = 14; T_ = cv2.getPerspectiveTransform(np.float32([[0, 0], [1000, 0], [1000, 750], [0, 750]]), np.float32([(a - m, b - m), (c + m, b - m), (c + m, d + m), (a - m, d + m)])); B = cv2.warpPerspective(I.astype(f32), T_, (W, H), flags=cv2.INTER_AREA); B = B * (1 - q[..., 3:]); O = q[..., :3] + B * 1.05 + sloer(B, 60, 10) * .35; return T_BEV.paa(O, t)
# ---------------------------------------------------------------- båden, tasken og farvel
T_BAAD = T2('J-JUMP OP I', [w('jump'), w('op', 2), w('i', 4)], 'BÅDEN', [w('båden')], 32.14)
def s_baad(t):
    x, y, r = ryst(t, [(31.24, 14)]); r += 2.6 * math.sin((t - 31.2) * 6.0) * bld(t, 31.2, 31.5); M = cam(1.10 + .14 * bld(t, 31.2, 32.1), .5, .54, r, 540 + x, 960 + y + 14 * math.sin((t - 31.2) * 7), 'el_s'); k = aaben(t, 31.26, h=.14); B = bag_i('el_s', M, klip('stk/speed', (t - 31.1) * 1.3), 1.06 + .10 * bld(t, 31.2, 32.1), .5, .5, dy=bl(420, 60, 1 - (1 - d_(t, 31.12, 31.75)) ** 3), g=1.15); O = doer('el_s', M, k, B, .6, .7); return T_BAAD.paa(display(O, 'el_s', M, 'H2O', None, t), t)
T_TASK = T2('HENT', [w('hent')], 'TASKEN', [w('tasken')], 32.80, cl=100)
def vises(c):
    """VI SES malet på dørene: ordene mødes, når dørene lukker"""
    s = 150 / CAP; txt(c, 'VI', 374, 640 + 150, s, CREME, just='h'); txt(c, 'SES', 398, 640 + 150, s, CREME, just='v')
def s_task(t):          # mvk/bagl = klippet uden de sorte blink, musikvideoen selv har
    p, q = w('vi'), w('ses'); x, y, r = ryst(t, [(q + .03, 26)]); M = cam(1.05 + .06 * bld(t, 32.1, 32.9), .5, .52, r, 540 + x, 960 + y + 5 * math.sin(t * 80) * bld(t, 33.5, 33.8), 'el_s'); k = aaben(t, None, q + .03, hl=.34); B = bag_i('el_s', M, klip('mvk/bagl', (t - 32.1) * .52), 1.05, bl(.665, .60, d_(t, 32.3, 33.1)), .5, g=1.45) if k > .001 else None; O = doer('el_s', M, k, B, .8, .4, ekstra=vises); O = display(O, 'el_s', M, 'PH' if t < 33.4 else str(int(bl(61, 99, d_(t, 33.4, 34.3)))), t > 33.4 or None, t, lys=1); return T_TASK.paa(O, t)
# ---------------------------------------------------------------- omkvæd 2: guld
T_PAU2 = Tx([(84, 262, "DER' IKK' NOGEN", [w('der', 3), w('ikk', 3), w('nogen', 2)]), (270, 384, 'PAUSE', [w('pause', 2)])], 36.08)
PGN = ['PH', '90', '75', '80', '50', 'pause', '30', '40', '10', '20', 'K', '1']
@lru(None)
def _knap(n, i):
    x, y, r = [int(q * 2) for q in knap(n, i)]; r = int(r * 1.16); q = plade(n)[y - r:y + r, x - r:x + r].astype(f32) / 255; Y, X = np.mgrid[-r:r, -r:r]; a = 1 - ss(r - 3, r - .5, np.hypot(X, Y)); f = flade(lambda c: ikon(c, 'pause', r, r, r * .86, (30, 22, 8)), 2 * r, 2 * r); q = oven(q, f, .9); return np.dstack([q * a[..., None], a]).astype(f32)
def hullet(O, M, n, t):
    """der, hvor pauseknappen sad: et sort hul med to løse ledninger"""
    X, Y, rr = knap(n, 5); return oven(O, iplade(M, lambda c: (c.drawCircle(X, Y, rr * 1.10, Sh(rad_(X, Y, rr * 1.1, [(4, 4, 5), (10, 8, 6), (30, 22, 12)], [0, .8, 1.]))), [c.drawPath(blod([(X + d, Y - 22), (X + d * 2.2 + 3 * math.sin(t * 9 + d), Y + 16), (X + d * .6 + 6 * math.sin(t * 7 + d), Y + 50)], False), P(f, 1., 5.)) for d, f in ((-11, (190, 34, 30)), (8, (40, 80, 170)))])))
def s_paus2(t):
    """pauseknappen falder af"""
    n = 'panel_g'; p = w('pause', 2); x, y, r = ryst(t, [(p, 14)]); M = cam(1.0 + .12 * bld(t, 34.4, 36.0), .5, .5, r + .8, 540 + x, 960 + y, n); af = t > p; O = panel(n, M, PGN, t, [(10, .6 + .4 * puls(t))], (44, 30, 8), (5,), f=(255, 236, 190)); O = daempet(O); X, Y, rr = knap(n, 5); fl = d_(t, p, p + .9)
    if af:
        O = hullet(O, M, n, t)
    q = _knap(n, 5); h = q.shape[0]; k = M[0, 0]; a = t - p; wob = 0 if af else 3.0 * math.sin(t * 60) * bld(t, 34.9, p); cx, cy = pt(M, X, Y); xx, yy = cx + (60 * a if af else wob * .3), cy + (120 * a * -1 + 2600 * a * a if af else 0); G = cv2.getRotationMatrix2D((h / 2, h / 2), -420 * a if af else wob, k * (1 + .5 * a if af else 1)); G[0, 2] += xx - h / 2; G[1, 2] += yy - h / 2; z = cv2.warpAffine(q, G, (W, H)); s = cv2.warpAffine(z[..., 3], np.float32([[1, 0, 10 + 60 * a if af else 3], [0, 1, 14 + 60 * a if af else 4]]), (W, H)); O = O * (1 - .55 * cv2.GaussianBlur(s, (0, 0), 9 if af else 3)[..., None]); O = O * (1 - z[..., 3:]) + z[..., :3]; return T_PAU2.paa(O, t)
T_TRA2 = Tx([(84, 500, "ALL'SAMM' HAR", [w('all', 2), w('samm', 2), w('har', 5)]), (250, 622, 'TRAVLT', [w('travlt', 2)])], 37.30)
def s_tre(t):
    """lobbyen: kameraet farer forbi tre elevatorer, og i hver af dem har en travlt"""
    TT = [w('all', 2) + .06, w('samm', 2) + .12, w('travlt', 2)]; f = lambda t: ss(TT[1] - .20, TT[1] - .02, t) + ss(TT[2] - .20, TT[2] - .02, t); X = f(t); v = abs(f(t + .017) - f(t - .017)); sp = 1100; O = np.zeros((H, W, 3), f32)
    for i, n in enumerate(('mvk/tlf', 'mvk/ur', 'mvk/kaede')):
        x = (i - X) * sp
        if abs(x) >= W: continue
        M = cam(1.10 + .04 * d_(t, 36.1, 37.3), .5, .54, 0., 540, 960 + 5 * math.sin(t * 40 + i) * v * 3, 'el_g'); k = aaben(t, TT[i], h=.14); B = bag_i('el_g', M, klip(n, max(t - TT[i] + .15, 0)), 1.03, .455, .5, g=(1.25, 1.15, 1.15)[i]) if k > .001 else None; q = display(doer('el_g', M, k, B, .8, .5), 'el_g', M, ('A', 'B', 'C')[i], None, t); a, b = max(0, int(x)), min(W, int(x) + W); O[:, a:b] = q[:, a - int(x):b - int(x)]
    return T_TRA2.paa(side(O, v * sp * .8), t)
T_BIL2 = T2('HOP IND I', [w('hop', 2), w('ind', 2), w('i', 5)], 'BILEN', [w('bilen', 2)], 38.56)
def s_bil2(t):
    x, y, r = ryst(t, [(37.44, 12)]); q = bld(t, 37.5, 38.6); M = cam(1.03 + .30 * q, .5, bl(.52, .58, q), r, 540 + x, 960 + y, 'el_g'); B = bag_i('el_g', M, klip('mvk/ind', (t - 37.3) * .9), 1.05, bl(.50, .80, bld(t, 37.5, 38.6)), .5, g=1.25); return T_BIL2.paa(display(doer('el_g', M, aaben(t, 37.46), B, .9, .6), 'el_g', M, 'P2', None, t), t)
T_SND2 = Tx([(230, 640, 'SOUND', [w('sound', 4)])], 39.56)
@lru(None)
def _krom(): return flade(lambda c: maerker.logo(c, 'amg', 540, 540, 900, 'krom', skygge=(6, 12, 9, .55)), 1080, 1080)
def s_krom(t):
    """AMG i krom på gulddørene: på SOUND deler dørene mærket"""
    p, q = w('amg', 3), w('sound', 4); x, y, r = ryst(t, [(p, 16), (q, 20)]); b = bas(t); M = cam(1.16 + .05 * bld(t, 38.5, 39.5) + .015 * b, .5, .54, r, 540 + x, 960 + y, 'el_g'); k = aaben(t, q + .02, h=.12); L = _krom(); im = til_skia(np.dstack([L[..., :3], L[..., 3]]) * 255, True); z = 1 + .8 * (1 - ud(d_(t, p - .08, p + .02))); a = d_(t, p - .08, p - .02)
    def g(c): saet(c, im, 385, 690, 474 * z, a=a)
    B = bag_i('el_g', M, klip('mvk/bil', .40 + (t - q) * .8), 1.12, .53, .80, g=1.45) if k > .001 else None; O = doer('el_g', M, k, B, 1.0, .5, ekstra=g); s = ss(0, 1, d_(t, p, p + .5)); gl = np.exp(-((XX + YY * .5 - bl(200, 2100, s)) / 60) ** 2)[..., None] * (0 < s < 1) * .16; return T_SND2.paa(display(O + gl * (O @ LUM)[..., None] * 3, 'el_g', M, 'PH', None, t), t)
T_BOO2 = Tx([(84, 612, 'FORRETNINGEN', [w('forretningen', 2)]), (250, 732, 'BOOMER', [w('boomer', 2)])], 40.80)
def s_boom2(t):
    """forretningen vokser: 1 elevator bliver til 4 og 9"""
    A = [39.50, 39.81, w('boomer', 2) - .02]; n = bisect(A, t) or 1; t0 = A[n - 1]; M = cam(1.0, .5, .5, 0., 540, 960, 'el_g'); fas = []
    for j in range(min(n, 3)): v = t - t0 - j * .05; k = kl(ud(v / .16)); B = bag_i('el_g', M, pengevaeg(), 1.05 + .06 * j, .3 + .2 * j, .3 + .3 * j) * 1.05; q = display(doer('el_g', M, k, B, .7, .5), 'el_g', M, ('1', '4', '9')[n - 1], True, t + j * .1); q = oven(q, flade(lambda c: ud_af(c, t, t0 + j * .05, 540, 1150, 620, 22 if n < 3 else 14, 130, 460))); fas.append(q)
    b, h = W // n, H // n; O = np.zeros((H, W, 3), f32)
    for i in range(n * n): q = fas[(i + i // n) % len(fas)] if n > 1 else fas[0]; y, x = (i // n) * h, (i % n) * b; O[y:y + h, x:x + b] = cv2.resize(q, (b, h), interpolation=cv2.INTER_AREA) if n > 1 else q
    z = 1 + .16 * math.exp(-11 * (t - t0)); x, y, r = ryst(t, [(A[1], 12), (A[2], 26)]); return T_BOO2.paa(flyt_(O, x, y, r, z), t)
T_BEG2 = Tx([(84, 262, 'MEN TING SKAL', [w('men', 3), w('ting', 2), w('skal', 2)]), (236, 384, 'BEGRAVES', [w('begraves', 2)])], 42.18)
def s_ned(t):
    """tasken forsvinder ned i skakten"""
    n = 'skakt_ned'; p = w('begraves', 2); M = cam(1.08 + .12 * bld(t, 40.8, 42.2), .5, .5, 4 - 7 * bld(t, 40.8, 42.2), 540, 960, n); O = vis(plade(n), M); u = d_(t, 40.86, p + .08); z = 1 / (1 + 7.5 * u ** 1.6); x, y = bl(600, 548, u ** .6), bl(1000, 1290, u ** .8); O = sprite(O, 'taske', x, y, 860 * z, 20 + 210 * u, 1 - .55 * u ** 3, lys=bl(1.5, .9, u), sk=(30 * z, 60 * z, 26 * z + 2, .5), slr=2.5 * u) if u < 1 else O
    if u >= 1: v = t - p - .08; R_ = np.hypot(XX - 548, (YY - 1290) * 1.1); O = O + (.30 * math.exp(-4 * v) * np.exp(-((R_ - 60 - 520 * ud(v / .7)) / (50 + 160 * v)) ** 2))[..., None] * np.array([.8, .74, .62], f32) * .6
    return T_BEG2.paa(O, t)
T_KAE2 = Tx([(84, 262, 'STADIG FRA EN', [w('stadig', 3), w('fra', 2), w('en', 3)]), (250, 384, 'KÆLDER', [w('kælder', 2)])], 43.14)
T_PEN2 = Tx([(84, 262, 'TIL EN FUCKING', [w('til', 2), w('en', 4), w('fucking', 2)]), (220, 384, 'PENTHOUSE', [w('penthouse', 2)])], 44.66)
def s_op(t):
    """knapperne tænder én for én fra K til PH, og kameraet kører med op"""
    n = 'panel_g'; a, b = w('til', 2), w('penthouse', 2); u = d_(t, a, b - .05); e = u * u * (3 - 2 * u); y0 = knap(n, 10)[1] / 1344; y1 = knap(n, 0)[1] / 1344; M = cam(1.62, .5, bl(y0, y1, e), .8 - 1.6 * e, 540, bl(1130, 1010, e), n); O_ = [10, 11, 8, 9, 6, 7, 4, 2, 3, 1, 0]; i = u * (len(O_) - 1); L = [(j, float(np.clip(1.2 - abs(i - q) * .75, .10 if q < i else 0, 1))) for q, j in enumerate(O_)]; L = [(j, k * (.75 + .25 * puls(t))) for j, k in L if k > .02]; v = abs(bld(t + .017, a, b - .05) - bld(t - .017, a, b - .05)) * (y0 - y1) * H * 1.62; O = ned(hullet(panel(n, M, PGN, t, L, (44, 30, 8), (5,), f=(255, 236, 190)), M, n, t), v * .7); O = daempet(O); return T_PEN2.paa(T_KAE2.paa(O, t), t)
def s_pool(t):
    p = w('penthouse', 2); x, y, r = ryst(t, [(p, 18)]); M = cam(1.0 + .22 * bld(t, p - .1, 44.7), .5, .54, r, 540 + x, 960 + y, 'el_g'); B = bag_i('el_g', M, klip('mvk/pool', (t - p + .1) * .85), 1.05, .46, .5, g=1.22); return T_PEN2.paa(display(doer('el_g', M, aaben(t, p + .02, h=.12), B, 1.0, .6), 'el_g', M, 'PH', None, t), t)
T_AMG3 = Tx([(230, 560, 'SOUND', [w('sound', 5)])], 46.22)
@lru(None)
def _maatte(): return flade(lambda c: maerker.logo(c, 'amg', 540, 540, 1000, 'broderi', farve='#d2ab54', skygge=None), 1080, 1080)
MAAT = (389, 735, 440)          # måttens midte og hvor bredt mærket er, i pladens mål
def s_gulv(t):
    """dørmåtten i elevatoren: AMG vævet ind, og lyset fra dørene falder hen over"""
    n = 'gulv'; p, q = w('amg', 4), w('sound', 5); x, y, r = ryst(t, [(p, 14), (q, 14)]); b = bas(t); M = cam(1.05 + .10 * bld(t, 44.6, 46.2) + .02 * b, .5, .54, r - 2 + 3 * bld(t, 44.6, 46.2), 540 + x, 960 + y, n); O = vis(plade(n), M); L = _maatte(); im = til_skia(np.dstack([L[..., :3], L[..., 3]]) * 255, True); X, Y, br = MAAT; k = ud(d_(t, p - .05, p + .10)); g = iplade(M, lambda c: saet(c, im, X, Y, br, a=k)); l = np.clip(.92 + (O @ LUM)[..., None] * 1.2, 0, 1.3); O = O * (1 - g[..., 3:]) + g[..., :3] * l * .95; d = ud(d_(t, 44.66, 44.95)); s = np.exp(-(np.maximum(np.abs(XX - 540 - (YY - 960) * .06) - 640 * d, 0) / 60) ** 2)[..., None]; O = O * (.34 + 1.05 * s * (.85 + .35 * b)); return T_AMG3.paa(O, t)
# ---------------------------------------------------------------- like, følg, skriv
LFS = [('hjerte', 'LIKE', st(76)), ('plus', 'FØLG', st(77)), ('taleboble', 'SKRIV', st(78))]
PL = ['PH', '90', 'hjerte', '75', 'plus', '50', 'taleboble', '40', '10', '20', 'K', '1']
T_LFS = [Tx([(270, 210, s, [tt])], LFS[i + 1][2] - .02 if i < 2 else 49.45) for i, (_, s, tt) in enumerate(LFS)]
def s_like(t):
    n = 'panel_g'; i = max(bisect([q[2] for q in LFS], t) - 1, 0); a = [q[2] for q in LFS]; Y = [knap(n, j)[1] / 1344 for j in (2, 4, 6)]; f = np.interp(t, [a[0] - .3, a[1] - .14, a[1] + .06, a[2] - .14, a[2] + .06, 50], [Y[0], Y[0], Y[1], Y[1], Y[2], Y[2]]); x, y, r = ryst(t, [(q, 9) for q in a]); M = cam(1.95 - .15 * bld(t, a[2] - .1, a[2] + .5), .42, f, r - .8, 540 + x, 1228 + y, n); L = [(j, (.95 if i == q or t > a[2] + .55 else .70) if t > a[q] else .0) for q, j in enumerate((2, 4, 6))]; L = [(j, k * (.8 + .2 * puls(t))) for j, k in L if k > 0]; O = panel(n, M, PL, t, L, (44, 30, 8), f=(255, 70, 60)); O = daempet(O, 250, 850, .55); O = T_LFS[i].paa(O, t); return O
T_MAS2 = Tx([(196, 262, 'MASERATI', [w('maserati', 2)]), (150, 494, 'SOUND', [w('sound', 6)])], 51.0)
def s_abe(t):
    p, q = w('maserati', 2), w('sound', 6); b = bas(t); x, y, r = ryst(t, [(p, 16), (q, 18)]); M = cam(1.05 + (.25 + .03 * b) * ud(d_(t, p - .02, p + .5)), .5, .56, r, 540 + x, 960 + y, 'el_g'); k = aaben(t, p + .02, 51.10, h=.15); B = bag_i('el_g', M, klip('mvk/abe', (t - p + .1) * .72), 1.06, .49, .55, g=1.40) if k > .001 else None; return T_MAS2.paa(display(doer('el_g', M, k, B, .9, .6), 'el_g', M, 'PH', None, t), t)
# ---------------------------------------------------------------- frit fald, tilbage til kælderen
def s_fald(t):
    """wiren ryger: hele turen baglæns, gennem åbne døre, fra guld over stål til kælderen"""
    a, z = 51.55, SEK - .16; u = d_(t, a, z); f = lambda u: 7 * (1 - u ** 1.9); p = f(u); v = (f(max(u - .02, 0)) - f(min(u + .02, 1))) / .04 / 30 / (z - a); n = 'el_g' if t < st(86) - .02 else 'el_s' if t < st(87) - .02 else 'el_k'; k = aaben(t, 51.50, SEK - .02, h=.16, hl=.16); ry = 3 + 12 * u; dy = ry * math.sin(t * 97); dx = ry * .5 * math.sin(t * 83); ro = 1.6 * u * math.sin(t * 13); x, y, r = ryst(t, [(51.50, 10)]); s_ = 1.02 + .08 * u; M = cam(s_ if t < SEK - .3 else bl(s_, 1.10, bld(t, SEK - .3, SEK)), .5, .5 - .03 * u, ro * (1 - bld(t, SEK - .2, SEK)) + r, 540 + dx + x, 960 + dy + y, n); B = rul(n, M, etager(), p, v) if k > .001 else None; li = 1. if t < 51.9 else .74 + .26 * (math.sin(t * 21) > -.55); e = 'PH' if t < a else 'K' if p < .2 else str(max(int(60 * (p / 7) ** 1.4), 1)); O = doer(n, M, k, B, .9, .5, lys=li); O = display(O, n, M, e, False if t > a and p > .2 else None, t); return ned(O, 34 * u ** 2 * (1 - bld(t, SEK - .10, SEK)))
# ---------------------------------------------------------------- rækkefølgen og overgangene
SC = [(0., s_land), (.36, s_pause), (1.86, s_travlt), (3.02, s_bil), (4.27, s_badge), (5.28, s_boom), (6.50, s_beg), (7.88, s_tur), (10.42, s_hoejt), (12.28, s_mas), (14.66, s_kurs), (17.52, s_ferie), (20.02, s_spejl), (21.42, s_politi), (22.68, s_ramme), (23.86, s_pris), (26.10, s_fis), (27.18, s_spis), (28.68, s_traad), (29.70, s_bevis), (31.14, s_baad), (32.14, s_task), (34.42, s_paus2), (36.08, s_tre), (37.30, s_bil2), (38.56, s_krom), (39.58, s_boom2), (40.80, s_ned), (42.18, s_op), (43.70, s_pool), (44.66, s_gulv), (46.22, s_like), (49.45, s_abe), (51.12, s_fald)]
OV = [(.36, .22, 'ned'), (1.86, .20, 'side'), (6.50, .18, 'zoom'), (10.42, .20, 'zoom'), (12.28, .22, 'op'), (14.66, .30, 'op'), (20.02, .22, 'op'), (22.68, .24, 'op'), (23.86, .20, 'side'), (26.10, .22, 'ned'), (29.70, .24, 'ned'), (34.42, .46, 'op'), (36.08, .20, 'side'), (40.80, .20, 'zoom'), (42.18, .22, 'side'), (44.66, .22, 'ned'), (46.22, .24, 'op'), (49.45, .22, 'side')]
def zoom(A, B, k): e = k * k * (3 - 2 * k); a, b = flyt_(A, 0, 0, 4 * e, 1 + 1.4 * e), flyt_(B, 0, 0, -4 * (1 - e), 1 + .5 * (1 - e)); m = ss(.35, .75, k); return a * (1 - m) + b * m
def skift(A, B, k, s):
    if s in ('op', 'ned'): return etage(A, B, k, s == 'op')
    if s == 'side':
        e = k * k * (3 - 2 * k); x = int(round(W * e)); return side(np.hstack([A, B])[:, x:x + W], W * 6 * k * (1 - k) / 7)
    return zoom(A, B, k)
def scene(t):
    i = max(j for j, (a, _) in enumerate(SC) if a <= t + 1e-6)
    for a, d, s in OV:
        if abs(t - a) < d / 2: j = [q[0] for q in SC].index(a); k = (t - a) / d + .5; return skift(SC[j - 1][1](t), SC[j][1](t), k, s)
    return SC[i][1](t)
def note_(t):
    a = ss(.02, .22, t) * (1 - ss(3.5, 3.8, t)); q = flade(lambda c: F16.note(c, 1., 'POV: du skal fra en kælder\ntil en fucking penthouse', y=1250, til=99, st=42)); return q * a
def billede(n):
    t = (n % N) / 30 + 1e-4; O = finish(scene(t), n)
    if t < 3.8: O = oven(O, note_(t))
    O = oven(O, _vand()); return ud8(O)[..., ::-1]
@lru(None)
def _vand(): return flade(lambda c: F16.vand(c, 1458, (255, 255, 255), .34, 38, kant=(0, 0, 0)))
if __name__ == '__main__': F16.koer(billede, N)

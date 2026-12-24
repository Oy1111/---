"""9 PERSIENNEN (efter ICEKIID - Jalousi): kun sollys gennem en persienne: striber på væggen, et vindueskarm-billede og persiennen forfra. Når den lukkes, bliver striberne til tremmer. BEKO - Fængselsbrev"""
from f16 import *
import streg
ORD, N, T = laes('r09'); O_ = [w[1] for w in ORD]; SO = (18, 16, 14); LY, SK = np.array((254, 238, 206), f32) / 255, np.array((172, 162, 145), f32) / 255; AM = (222, 134, 12)
A_, B_, C_, D_, E_ = 0., 1.18, 4.12, 5.92, 8.62; IK = O_[14]; PAS = [6.02 + .60 * i for i in range(4)]
TX = Fraser(ORD, [(['MIN', '*BROR*'], B_), (['NÅR DU UDE,', 'VED DU,'], 2.62), (['AT JEG', '*HAR* *DIG*'], C_), (['MEN', '*SOLEN*', "SKINNER *IKK'*"], D_, dict(max=760)), (['DE NÆSTE', '*FIRE*', 'SOMRE'], E_), (['DIN SØSTER ER', 'BLEVET *ÆLDRE*'], T + .3)], y=246, cap=(96, 186), max=880, luft=46, farver=dict(n=SO, k=SO, i=SO), mellem=.26)
for F in TX.F:
    for o in F[0]:
        if o['s'] == 'SOLEN': o['f'] = AM
@lru_cache(None)
def puds(): return 1 + (stoej(1, W, H, .9) * .016 + stoej(2, W, H, 2.4) * .016 + stoej(3, W, H, 7) * .008 + stoej(4, W, H, 90) * .010)[..., None]
@lru_cache(None)
def _net(): y, x = np.mgrid[0:H // 2, 0:W // 2].astype(f32) * 2; return x, y
def op_(m): return cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
def striber(v=13., per=77., aaben=.52, bl=.20, fl=0., sno=0.):
    """persiennens lys på en væg: bløde, skrå striber. aaben = hvor meget lamellerne er drejet op"""
    x, y = _net(); a = np.radians(v); q = (y * np.cos(a) - x * np.sin(a) + fl + 5 * np.sin(x / 310)) / per; f = np.abs((q % 1) - .5) * 2; b = bl * (1 + .6 * x / W); return 1 - ss(aaben - b, aaben + b, f)
def vaeg(m, styrke=1.): L = SK * (.90 - .0 * styrke) * (1 - m) + LY * m; return L * puds()
def sc_vaeg(t):
    k = ss(-.10, .42, t) * (1 - ss(T - .30, T - .02, t)); k = .25 + .75 * k; m = op_(striber(13 + .5 * np.sin(t), 77, .53 * k + .02, .20, 6 * np.sin(1.1 * t))) * (.35 + .65 * k); x, y = _net(); g = op_(ss(-300, 500, x + .25 * y)); return vaeg(m * (.72 + .28 * g))
# ---------- vindueskarmen med brevet ----------
LINJ = ['Kære bror', 'Jeg skriver, når jeg kan.', 'Her er alt det samme.', 'Mor siger hej, og din søster', 'spørger hver dag, hvornår', 'du kommer hjem.']
@lru_cache(None)
def karm(): return cv2.cvtColor(np.zeros((1, 1, 3), np.uint8), cv2.COLOR_BGR2RGB)
def sc_karm(t):
    u = t - B_; z = 1.0 + .62 * ss(.1, 2.7, u); my = 1010; C = lambda c: (c.translate(540, 1000), c.scale(z, z), c.translate(-540 - 6 * u, -my - 20 * (z - 1)))
    def bag(c):
        C(c); c.drawRect(R(-300, -400, 1400, 742), P((232, 222, 200)))
        for i in range(34): y = 742 - 36 * (i + 1); c.drawRect(R(-300, y, 1400, y + 33), Sh(lin_((0, y), (0, y + 33), [(255, 247, 226), (243, 232, 208), (222, 210, 186)], [0, .6, 1]))); c.drawLine(-300, y + 34, 1400, y + 34, P((150, 136, 112), .9, 2.4))
        for x in (218, 1020): c.drawLine(x, -400, x, 742, P((190, 178, 154), .9, 3)); c.drawLine(x + 5, -400, x + 5, 742, P((255, 250, 236), .7, 2))
        c.drawRect(R(-300, 736, 1400, 792), Sh(lin_((0, 736), (0, 792), [(250, 243, 226), (228, 218, 198), (176, 164, 144)], [0, .7, 1]))); c.drawRect(R(-300, 792, 1400, 806), P((112, 100, 84), .8)); c.drawRect(R(-300, 804, 1400, 1246), P((255, 255, 255))); c.drawRect(R(-300, 1246, 1400, 1290), Sh(lin_((0, 1246), (0, 1290), [(252, 244, 224), (206, 194, 170)]))); c.drawRect(R(-300, 1290, 1400, 2600), Sh(lin_((0, 1290), (0, 1700), [(116, 108, 96), (150, 142, 128), (158, 150, 137)], [0, .12, 1])))
    B = flade(bag)[..., :3]
    x, y = _net(); Y = (y - 1000) / z + my + 20 * (z - 1); f = ((Y - 804) % 98) / 98; m = ss(.14, .20, f) * (1 - ss(.62, .70, f)); sp = float(ss(-.05, .3, u)); i = ((Y > 804) & (Y < 1246)).astype(f32); L = op_(m * sp); I = op_(i); lys = np.array((250, 236, 208), f32) / 255 * L + np.array((206, 196, 178), f32) / 255 * (1 - L); B = B * (1 - I) + lys * I
    def brev(c, sk):
        C(c); c.translate(560, 1012); c.rotate(-7)
        if sk: c.drawRect(R(-176 + 30, -176 + 30, 176 + 40, 190 + 26), P((60, 50, 40), .62, sloer=9)); return
        c.save(); c.translate(-196, -18); c.rotate(-13); c.drawRect(R(-150, -96, 150, 104), P((226, 214, 190))); c.drawPath(sti([(-150, -96), (0, 18), (150, -96)], False), P((180, 166, 142), 1, 2.5)); c.drawRect(R(-140, -86, -92, -26), P((196, 40, 44))); c.drawRect(R(-136, -82, -96, -30), P((236, 228, 210), 1, 2)); txt(c, 'DK', -116, -48, 24, (246, 238, 222)); [c.drawArc(R(-124 + 0, -84, -56, -16), 0, 360, False, P((60, 56, 52), .8, 2.4))]; txt(c, 'Min bror', 40, 34, 34, (40, 46, 90), 'caveat-700'); txt(c, 'Celle 14', 44, 66, 30, (40, 46, 90), 'caveat-700'); c.restore()
        c.drawRect(R(-172, -180, 176, 192), Sh(lin_((-172, -180), (176, 192), [(255, 252, 243), (246, 238, 220)]))); [c.drawLine(-160, -124 + 34 * i, 164, -124 + 34 * i, P((150, 172, 204), .55, 1.6)) for i in range(9)]; c.drawLine(-136, -180, -136, 192, P((214, 120, 116), .6, 1.6)); c.drawLine(-172, 4, 176, 4, P((206, 194, 170), .9, 2.4))
        n = int(max(0, u - .08) * 62); r = n
        for i, l in enumerate(LINJ): s = l[:max(0, r)]; r -= len(l); s and txt(c, s, -126, -130 + 34 * i, 26, (34, 42, 96), 'caveat-700', just='v')
        k = np.clip((t - O_[8] + .02) / .5, 0, 1); k > 0 and (streg.skriv(c, 'JEG HAR DIG', 14, 134, 38, k, P((190, 30, 34), 1, 4.6)), k >= 1 and c.drawLine(-108, 148, 134, 144, P((190, 30, 34), 1, 3.6)))
    q = flade(lambda c: brev(c, True)); B = oven(B, q); q = flade(lambda c: brev(c, False)); s = (.70 + .30 * L) * np.where(L > .5, np.array((1., .985, .94), f32), np.array((.97, .97, 1.), f32)); B = B * (1 - q[..., 3:]) + q[..., :3] * s; return B * (1 + (puds() - 1) * .6)
# ---------- persiennen forfra ----------
def sc_persienne(t):
    u = t - C_; l = 1 - float(ss(IK - .06, IK + .20, t)); l = l * (.35 + .65 * float(ss(-.08, .28, u))); per = 48; sx, sy = 560, 1010 - 60 * u; lk = float(ss(IK - .06, IK + .16, t)); z = 1 + .03 * u
    def tegn(c):
        c.translate(540, 960); c.scale(z, z); c.translate(-540, -960); c.drawRect(R(-60, -60, 1140, 2000), P((226, 220, 208))); c.drawRect(R(-60, 40, 960, 2000), P((240, 232, 214)))
        for i in range(41): y = 150 + per * i; f = [(255, 248, 230), (246, 236, 214), (228, 217, 194)] if lk < .5 else [(196, 188, 174), (184, 175, 160), (168, 159, 144)]; f = [tuple((np.array(a) * (1 - lk) + np.array(b) * lk).astype(int)) for a, b in zip([(255, 248, 230), (246, 236, 214), (228, 217, 194)], [(188, 180, 166), (176, 167, 152), (158, 149, 134)])]; c.drawRect(R(-60, y, 944, y + per - 3 * (1 - lk) - 1), Sh(lin_((0, y), (0, y + per), f, [0, .55, 1]))); c.drawLine(-60, y + per - 1.5, 944, y + per - 1.5, P((140, 126, 104), .95, 2.4 + 2 * lk)); 
        for x in (70, 785): c.drawLine(x, 100, x, 2000, P((178, 166, 144), .95, 4)); c.drawLine(x + 5, 100, x + 5, 2000, P((255, 252, 240), .6, 2))
        for d in (0, 14): c.drawLine(890 + d, 140, 890 + d + 10 * np.sin(5 * t) * lk, 1420, P((190, 180, 160), 1, 4))
        c.drawRRect(RR(884, 1410, 912, 1474, 9), P((214, 204, 184))); c.drawRect(R(-60, 86, 950, 152), Sh(lin_((0, 86), (0, 152), [(252, 248, 238), (222, 214, 198), (190, 180, 162)]))); c.drawRect(R(944, 40, 1140, 2000), Sh(lin_((944, 0), (1140, 0), [(158, 148, 132), (214, 207, 194), (240, 235, 224)], [0, .09, .45]))); c.drawRect(R(-60, -60, 1140, 88), Sh(lin_((0, 0), (0, 88), [(206, 200, 188), (236, 231, 220), (178, 168, 152)], [0, .7, 1])))
    B = flade(tegn)[..., :3]; x, y = _net(); d = np.hypot(x - sx, y - sy); g = np.exp(-(d / 250) ** 2) * 1.0 + .35 * np.exp(-(d / 620) ** 2); s = 1 / (1 + np.exp((d - 176) / 7)); f = ((y - 150) % per) / per; lam = .55 + .45 * (f < .82); i = (x < 944).astype(f32) * (y > 150); G = op_(g * i) * l; S = op_(s * lam * i) * l; B = B * (.50 + .52 * (.45 + .55 * l)); B = B * (1 - S * .85) + np.array((1.02, .86, .46), f32) * S * .85 + G * np.array((.30, .20, .05), f32); return B * puds()
# ---------- fire somre: lyset går hen over cellevæggen fire gange ----------
def sc_celle(t):
    x, y = _net(); m = np.zeros_like(x); 
    for a in PAS:
        q = (t - a) / .66
        if -.1 < q < 1.1: cx = -330 + 1650 * q; X = x - cx - .34 * (y - 960); i = ss(-330, -312, X) * (1 - ss(312, 330, X)) * ss(560, 580, y + .16 * (x - cx)) * (1 - ss(1500, 1524, y + .16 * (x - cx))); b = np.abs(((X + 330) % 132) - 66); st = ss(18, 26, b); tv = ss(16, 24, np.abs(y + .16 * (x - cx) - 1030)); m = np.maximum(m, i * st * tv * np.sin(np.pi * np.clip(q, 0, 1)) ** .6)
    O = np.array((150, 142, 128), f32) / 255 * (1 - op_(pust(m, 2.4))) + np.array((255, 232, 182), f32) / 255 * op_(pust(m, 2.4)); O = O * puds(); r = stoej(17, W, H, 1.6)
    def ri(c):
        for i, a in enumerate(PAS):
            k = np.clip((t - a - .20) / .13, 0, 1); X = 372 + 104 * i
            if k > 0: c.drawPath(_streg(X, 1090, 232 * k, i), P((255, 255, 255), 1, 13)); t > a + .34 and txt(c, str(2027 + i), X + 6, 1400, 44, (255, 255, 255), 'caveat-700')
    M = flade(ri)[..., 3]; M = ss(.30, .70, pust(M, 1.2) + r * .10 * (M > .01)); O = O * (1 - M[..., None] * .70); kl = np.clip(np.roll(M, (-3, -3), (0, 1)) - M, 0, 1); return O + kl[..., None] * .22
def _streg(x, y, l, i): r = np.random.default_rng(i); return blod([(x + r.uniform(-5, 5), y), (x + r.uniform(-6, 6), y + l * .5), (x + r.uniform(-5, 9), y + l)], False)
# ---------- højdemålene på dørkarmen ----------
AAR = [(1290, '9 år'), (1216, '10 år'), (1130, '11 år'), (1034, '12 år'), (912, '13 år')]
def sc_maal(t):
    u = t - E_; k = float(ss(-.05, .25, u) * (1 - ss(T - .30, T - .02, t))); k = .25 + .75 * k; m = op_(striber(13 + .5 * np.sin(t), 77, .53 * k + .02, .20, 6 * np.sin(1.1 * t) if t > T - .4 else 6 * np.sin(1.1 * t))) * (.35 + .65 * k); O = vaeg(m * .95); f = float(1 - ss(T - .26, T - .05, t))
    def s(c):
        for i, (y, a) in enumerate(AAR):
            q = np.clip((t - (E_ + .12 + .27 * i if i < 4 else O_[-1] - .02)) / .16, 0, 1)
            if q > 0: ny = i == 4; p = P((255, 255, 255), f, 9 if ny else 6); c.drawPath(blod([(330, y), (330 + 110 * q, y - 3), (330 + 220 * q, y + 1)], False), p); q >= 1 and txt(c, a, 640, y + 16, 78 if ny else 54, (255, 255, 255), 'caveat-700', a=f)
        q = np.clip((t - O_[-1]) / .3, 0, 1); q > 0 and (c.drawLine(360, 1290, 360, 1290 - 350 * q, P((255, 255, 255), f, 7)), q >= 1 and c.drawPath(sti([(342, 964), (360, 934), (378, 964)], False), P((255, 255, 255), f, 7)))
    M = flade(s)[..., 3:]; r = .82 + .18 * np.clip(stoej(23, W, H, 1.1)[..., None], -1, 1); return O * (1 - M * r) + np.array((58, 50, 46), f32) / 255 * M * r
SCN = [(A_, sc_vaeg), (B_, sc_karm), (C_, sc_persienne), (D_, sc_celle), (E_, sc_maal)]
def billede(n):
    t = n / 30; i = max(j for j in range(5) if t >= SCN[j][0] - 1e-6); O = SCN[i][1](t)
    for a in (B_, C_, E_):                            # klippet ligger i lyset: en sky går for solen og væk igen
        u = t - a; O = O * (1 - .34 * np.exp(-(u / .075) ** 2))
    O = O * _tone()
    def top(c):
        for o, k, u in TX.nu(t): st = o['h'] / CAP; F = skrift(st); a = k * (1 - u); z = 1 + .05 * (1 - ud(k)); c.save(); c.translate(o['x'] + o['b'] / 2, o['y'] - o['h'] / 2); c.scale(z, z); c.translate(-o['x'] - o['b'] / 2, -o['y'] + o['h'] / 2); c.drawString(o['s'], o['x'], o['y'], F, P(o.get('f', SO), .96 * a)); c.restore()
        note(c, t, 'POV: du skriver til ham indenfor', 'BEKO – Fængselsbrev', y=1190 if t < B_ else 1500, til=3.6, bund=(52, 46, 40)); vand(c, 1440 if 0 else 1860, (40, 34, 28), .30); slut(c, t, 8.86, 330, 1510, SO, (196, 34, 36), .28, 1., t1=T - .04)
    O = oven(O, flade(top)); return ud8(korn(vig(O, .20, .5, .48, .5), n, .016))[..., ::-1]
@lru_cache(None)
def _tone(): return np.array((1.0, .985, .95), f32)
if __name__ == '__main__': koer(billede, N)

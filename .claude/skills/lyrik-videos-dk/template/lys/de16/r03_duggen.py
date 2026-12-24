"""3 DUGGEN (efter Gillis dug-video): en brusevæg af glas er dugget til. En finger skriver ordene, en hånd tørrer striber fri, og bag glasset står rapperen i sort-hvid. Gilli - Tidligt op"""
from f16 import *
import streg, seddel
ORD, N, T = laes('r03'); V = os.environ.get('FOTO', ROD + '../v') + '/yt_gilli/'; ST = lambda *p: ('r', p)
streg.G['*'] = [ST((0, .16), (.40, .46)), ST((.40, .16), (0, .46)), ST((.20, .08), (.20, .56))]; streg.G['+'] = [ST((0, .5), (.5, .5)), ST((.25, .25), (.25, .75))]
A_, B_, C_, D_ = 0., 3.90, 5.98, 7.80
@lru_cache(None)
def foto(fil, px, py, s, y, x=505, gam=.8):
    """sort-hvidt og koldt: punktet (px, py) i billedet lægges i (x, y) og ganges op med s"""
    I = cv2.cvtColor(cv2.imread(V + fil), cv2.COLOR_BGR2GRAY).astype(f32) / 255; I = cv2.warpAffine(I, np.array([[s, 0, x - px * s], [0, s, y - py * s]], f32), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); lo, hi = np.percentile(I, (2, 99.6)); I = np.clip((I - lo) / (hi - lo), 0, 1) ** gam; I = np.clip(I + .5 * (I - pust(I, 5)), 0, 1); return (I[..., None] * np.array((.93, .97, 1.04), f32) * .92 + np.array((.045, .05, .07), f32)).astype(f32)
@lru_cache(None)
def fliser():
    """væggen bag glasset: mørke fliser, når der ikke er et foto"""
    B = np.full((H, W, 3), (.085, .10, .15), f32); [cv2.rectangle(B, (x + 5, y + 5), (x + 205, y + 205), (.12, .14, .20), -1) for x in range(0, W, 210) for y in range(0, H, 210)]; return pust(B, 5)
@lru_cache(None)
def dug():
    y = np.linspace(0, 1, H, dtype=f32)[:, None, None]; f = np.array((203, 211, 227), f32) / 255 * (1 - y) + np.array((150, 158, 176), f32) / 255 * y; q = stoej(3, W, H, 150) * .022 + stoej(4, W, H, 40) * .010 + stoej(5, W, H, 1.3) * .010; u = np.linspace(-1, 1, W, dtype=f32)[None, :, None]; return f * (1 - .10 * u * u) + q[..., None]
@lru_cache(None)
def ramme():
    def t(c):
        c.drawRect(R(1004, 0, W, H), P((176, 186, 208))); [c.drawLine(1004, y, W, y, P((132, 142, 166), 1, 3)) for y in range(30, H, 87)]; c.drawRect(R(960, 0, 1006, H), Sh(lin_((960, 0), (1006, 0), [(92, 98, 112), (214, 220, 232), (150, 158, 174), (70, 76, 90), (176, 184, 200), (108, 114, 130)], [0, .14, .42, .5, .8, 1]))); c.drawRect(R(0, 1852, 1006, H), Sh(lin_((0, 1852), (0, H), [(104, 110, 126), (208, 214, 228), (150, 158, 176), (120, 128, 146)], [0, .12, .5, 1]))); c.drawLine(0, 1852, 960, 1852, P((70, 76, 90), 1, 4))
    return flade(t)
@lru_cache(None)
def _ujaevn(): return stoej(31, W, H, 2.4) * .10 + stoej(32, W, H, 9) * .05, np.random.default_rng(6).random((H, W)).astype(f32)
def strøg(p, b, k):
    """et fingertræk eller et håndstrøg som sti: k = hvor langt det er nået"""
    q = blod(p, False); m = skia.PathMeasure(q, False); z = skia.Path(); m.getSegment(0, m.getLength() * float(np.clip(k, 0, 1)), z, True); return z, b
def wh(st, bf=False): p = P((255, 255, 255), 1, st); bf and p.setStrokeCap(skia.Paint.kButt_Cap); return p
def baand(y, h, t, t0, d=.32, skraa=0., x1=930):
    """tre fingre, der tørrer en stribe fri"""
    k = ss(t0, t0 + d, t); n = 3; return [strøg([(-60, y + h * ((i + .5) / n - .5) - skraa / 2 + 5 * np.sin(i * 9)), (300, y + h * ((i + .5) / n - .5) - skraa * .2 + 6 * np.sin(i * 5 + 2)), (650, y + h * ((i + .5) / n - .5) + skraa * .2 + 5 * np.sin(i * 3)), (x1 - 26 * ((i * 7) % 3), y + h * ((i + .5) / n - .5) + skraa / 2)], h / n * 1.16, k) for i in range(n)] if k > 0 else []
def hoej(s, b): return b / streg.bredde_af(s, 1.)
# tekst: (ord, midte x, grundlinje, højde, tid, hvor længe skrivningen tager)
O_ = [w[1] for w in ORD]; SKR = {A_: [("LA' MIG VÆRE", 500, 330, 98, O_[0], .95), ("ALEN'", 500, 1010, 200, O_[3], .42), ('FOR MIG SELV', 500, 1130, 78, O_[4], .50), ('LIGE NU', 500, 1240, 78, O_[7], .32)], B_: [('F*CK FALSKE', 500, 330, 112, O_[9], .40), ('MENNESKER', 500, 480, 112, O_[11], .36), ('F*CK PENGE', 500, 1010, 140, O_[12], .42), ('LIGE NU', 500, 1480, 90, O_[14], .24)], C_: [('INGENTING,', 500, 370, 150, O_[16], .56), ("AT FORTÆL'", 500, 1060, 128, O_[17], .40), ('LIGE NU', 500, 1210, 92, O_[19], .26)], D_: [('OM DE FALSKE', 500, 245, 84, O_[21], .46), ('MENNESKER', 500, 362, 84, O_[24], .22), ('JEG HAR', 500, 1370, 80, O_[25], .30), ('GENNEMSKUET', 490, 1505, hoej('GENNEMSKUET', 850), O_[27], .34), ('♥ LIKE', 200, 1680, 56, 8.15, .25), ('+ FØLG', 520, 1680, 56, 8.42, .25), ('SKRIV', 815, 1680, 56, 8.68, .25), ('HVAD DU SYNES', 500, 1780, 46, 8.95, .30)]}
def scene(t): return max(a for a in (A_, B_, C_, D_) if t >= a - 1e-6)
def bagved(s, t):
    z = 1 + .035 * (t - s) / 3
    if s == A_: return flyt(foto('ti5_2.jpg', 470, 222, 2.75, 560), s=z, m=(505, 560))
    if s == B_:
        B = fliser().copy(); q = flade(lambda c: saet(c, _sed(), 500, 1210, 860, -3 + 2 * np.sin(2 * t), .96)); return oven(B, q)
    if s == C_: return flyt(foto('ti5_2.jpg', 476, 318, 3.3, 720), s=z, m=(505, 720))
    return flyt(foto('ti5_3.jpg', 706, 262, 1.42, 830, 500, .72), s=1 + .06 * ss(9.1, T, t), m=(500, 830))
@lru_cache(None)
def _sed(): return seddel.billede(1000)
def masker(s, t):
    """(glas tørret frit, skrift) 0-1"""
    def stryg(c):
        U = []
        if s == A_: U += baand(560, 300, t, .16, .36, -14)
        if s == B_: U += baand(1210, 330, t, O_[13] - .16, .26, 10, 940)
        if s == C_: U += baand(722, 300, t, O_[16] - .02, .30, 12)
        if s == D_ and t > O_[27] - .16: k = ss(O_[27] - .16, O_[27] + .34, t); U.append(strøg([(-80, 575), (960, 540), (900, 720), (20, 770), (60, 930), (900, 890), (920, 1090), (-80, 1120)], 262, k))
        for z, b in U: c.drawPath(z, wh(b))
    def skriv(c):
        for q in SKR[s]:
            k = (t - q[4] + .04) / q[5]
            if k > 0: h = min(q[3], 850 / streg.bredde_af(q[0], 1.)); streg.skriv(c, q[0], q[1] - 14, q[2], h, k, wh(max(9, h * .135)), seed=len(q[0]))
        if s == B_:                                  # smil, der viser sig at være falske: munden vender, og en streg tørrer dem over
            for i, x in enumerate((215, 500, 785)):
                k = np.clip((t - O_[11] + .05 - i * .10) / .22, 0, 1)
                if k <= 0: continue
                y, r = 690, 118; v = 1 - 2 * ss(O_[12] - .12 + i * .04, O_[12] + .06 + i * .04, t); c.drawPath(strøg([(x + r * np.cos(a), y + r * np.sin(a)) for a in np.linspace(-1.6, 4.72, 14)], 0, k)[0], wh(17)); k > .5 and [c.drawLine(x + e * 40, y - 42, x + e * 40, y - 20, wh(17)) for e in (-1, 1)]; k > .7 and c.drawPath(blod([(x - 56, y + 40 - 14 * v), (x, y + 40 + 30 * v), (x + 56, y + 40 - 14 * v)], False), wh(17))
        if s == C_ and t > O_[18] - .05:             # en tom taleboble
            k = ss(O_[18] - .05, O_[18] + .22, t); c.drawPath(strøg([(700, 640), (650, 560), (700, 470), (820, 450), (920, 490), (930, 580), (860, 640), (760, 640), (690, 700)], 0, k)[0], wh(15)); [c.drawCircle(745 + 48 * i, 548, 11, P((255, 255, 255))) for i in range(3) if t > O_[18] + .22 + .12 * i]
        dr = {A_: [(300, 716, 1.2, 150), (842, 720, 1.6, 240)], B_: [(330, 1385, 5.5, 170), (215, 812, 5.0, 120), (786, 812, 5.1, 160)], C_: [(250, 880, 6.7, 210), (700, 876, 7.0, 150)], D_: [(160, 1190, 9.5, 130), (820, 1180, 9.45, 170)]}[s]
        for x, y, a, l in dr:
            u = np.clip((t - a) / 1.5, 0, 1); u > 0 and (c.drawLine(x, y - 8, x + 2 * np.sin(y), y + l * u, wh(7)), c.drawCircle(x, y + l * u, 6.5, P((255, 255, 255))))
    rj, prik = _ujaevn(); g = lambda f: flade(f)[..., 3]; M, S = g(stryg), g(skriv); M = ss(.32, .68, pust(M, 2.4) + rj * 1.1 * (M > .001) * (1 - .5 * M)); S = ss(.34, .66, pust(S, 1.8) + rj * 1.5 * (pust(S, 3) > .02))
    slut_ = {A_: B_, B_: C_, C_: D_, D_: T}[s]; f = ss(slut_ - .19, slut_ - .01, t); return M * ss(f - .25, f + .02, prik * .75 + .25 * (1 - f)) if f > 0 else M, S * (1 - f) ** .7, f
def billede(n):
    t = n / 30; s = scene(t); B = bagved(s, t); M, S, f = masker(s, t); D = dug(); bl = sloer(B, 70, 8); G = D * .86 + bl * (.30 if s != B_ else .12); M3, S3 = M[..., None], S[..., None]
    vaad = ss(0, 1, pust(M, 10))[..., None] * .10; G = G * (1 - vaad); O = G * (1 - M3) + B * M3; O = O * (1 - S3) + (B * .12 + np.array((.055, .062, .085), f32)) * S3
    K = np.maximum(M, S); kl = np.clip(np.roll(K, 3, 0) - K, 0, 1); km = np.clip(np.roll(K, -3, 0) - K, 0, 1); O = O + kl[..., None] * .16 - km[..., None] * .10            # våde kanter: lys under, mørk over
    if s == C_ or s == A_:                           # dråber på den tørrede stribe
        r = np.random.default_rng(3); y0 = 560 if s == A_ else 722
        def dr(c):
            for _ in range(34): x, y, q = r.uniform(20, 920), y0 + r.uniform(-140, 140), r.uniform(2.5, 9) ** 1; c.drawCircle(x, y, q, P((12, 16, 24), .35)); c.drawCircle(x, y + q * .25, q * .75, P((210, 220, 236), .32)); c.drawCircle(x - q * .3, y - q * .35, q * .24, P((255, 255, 255), .9))
        O = oven(O, flade(dr) * M3)
    lys = 1.; u = t - O_[9]; lys -= .62 * (0 <= u < .066); u = t - O_[27]; lys += .10 * np.exp(-max(u, 0) / .1) * (u >= 0); O = O * lys
    O = oven(O, ramme() * np.array((lys, lys, lys, 1), f32)); l = flade(lambda c: (c.drawRRect(RR(74, 26, 930, 62, 14), P((255, 255, 255), 1, sloer=5)), c.drawRRect(RR(80, 32, 924, 56, 10), P((255, 255, 255)))))[..., :3] * lys; O = O + l * .9 + sloer(l, 60, 8) * .75
    def top(c): note(c, t, 'POV: du har gennemskuet dem', 'Gilli – Tidligt op', y=1390, til=3.5, x=500); vand(c, 1585, (40, 46, 60), .26, x=500)
    O = oven(vig(O, .22, .5, .45, .45), flade(top)); return ud8(korn(O, n, .014))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

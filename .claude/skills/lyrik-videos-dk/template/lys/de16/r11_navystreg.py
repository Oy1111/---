"""11 NAVY STREG (efter 'For Livet'): en by skåret i blå og creme streger på sort, ravgule vinduer, og kameraet kastes rundt i den. Først en rigtig ting (kassettebåndet), og hjulet på den bliver til månen. Merro8 - Love Over Money
Alt ligger i en 3D-verden: `plan()` lægger et stykke papir i rummet, og stregerne tegnes fladt på det, så perspektivet passer af sig selv."""
from f16 import *
ORD, N, T = laes('r11'); ORD = [list(w) for w in ORD]
for i, q in ((7, 1.47), (8, 1.76), (9, 1.84), (36, 7.60), (37, 7.94), (38, 8.03)): ORD[i][1] = q     # korte linjer: nøgleordet skal kunne læses (mindst 0,25 s)
O_ = [w[1] for w in ORD]; CR, BL, MB, GU, RD, NA = (236, 230, 208), (62, 96, 160), (34, 54, 96), (234, 170, 54), (214, 54, 44), (6, 9, 17)
S1, S2, S3, S4, S5, S6 = .93, 1.75, 3.40, 5.22, 6.03, 7.92; NI, FEM, MAA, RO_, BR, FA = O_[13], O_[15], O_[23], O_[26], O_[36], O_[40]
TX = Fraser(ORD, [(['DEN HER GÅR', 'UD TIL'], S1), (['HAM PÅ', '*GADEN*'], S2), (["MEN OGS' HAM,", 'DER HAR', '*NI TIL FEM*'], S3), (["DE GØR DET HELT", 'PÅ HVER DERES', '*MÅDE*'], S4, dict(luft=66)), (['OG FINDER', '*RO* I DET'], S5), (['DEN HER GÅR UD', "TIL ALLE MIN'", '*BRØDRE,*'], S6), (['SOM DER SIDDER', '*FÆNGSLET*'], T + .3)], y=236, cap=(92, 178), max=900, luft=40, farver=dict(n=CR, k=CR, i=CR), mellem=.26)
for F in TX.F:
    for o in F[0]:
        if o['s'] in ('GADEN', 'NI', 'TIL', 'FEM', 'BRØDRE,') and o['st'] == 'k': o['f'] = GU
        if o['s'] == 'FÆNGSLET': o['f'] = RD
def rng(*k): return np.random.default_rng(list(k))
def hug(c, a, b, w, f, al=1., m=.4, bue=0.):
    """et snit: tyndt i enderne og bredest ved m"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.hypot(*d) + 1e-9; n = np.array((-d[1], d[0])) / L; q = a + d * m + n * bue; p = skia.Path(); p.moveTo(*a); p.quadTo(*(q + n * w), *b); p.quadTo(*(q - n * w * .2), *a); p.close(); c.drawPath(p, P(f, al))
def ramme(c, x, y, b, h, w, f, r, al=1.):
    o = .10 * min(b, h); [hug(c, (x0 + r.uniform(-1, 0) * o * dx, y0 + r.uniform(-1, 0) * o * dy), (x1 + r.uniform(0, 1) * o * dx, y1 + r.uniform(0, 1) * o * dy), w * r.uniform(.7, 1.5), f, al, r.uniform(.2, .8)) for x0, y0, x1, y1, dx, dy in ((x, y, x + b, y, 1, 0), (x, y + h, x + b, y + h, 1, 0), (x, y, x, y + h, 0, 1), (x + b, y, x + b, y + h, 0, 1))]
class Kam:
    def __init__(s, C, yaw=0., pitch=0., f=1300., rul=0.):
        a, b, g = np.radians((yaw, pitch, rul)); Ry = np.array([[np.cos(a), 0, -np.sin(a)], [0, 1, 0], [np.sin(a), 0, np.cos(a)]]); Rx = np.array([[1, 0, 0], [0, np.cos(b), np.sin(b)], [0, -np.sin(b), np.cos(b)]]); Rz = np.array([[np.cos(g), -np.sin(g), 0], [np.sin(g), np.cos(g), 0], [0, 0, 1]]); s.C, s.R, s.K = np.array(C, float), Rz @ Rx @ Ry, np.array([[f, 0, 540], [0, f, 960], [0, 0, 1.]])
    def p(s, X): q = s.K @ s.R @ (np.array(X, float) - s.C); return q[0] / q[2], q[1] / q[2], q[2]
    def plan(s, c, O, u, v): H_ = s.K @ s.R @ np.stack([np.array(u, float), np.array(v, float), np.array(O, float) - s.C], 1); m = skia.Matrix(); m.setAll(*[float(x) for x in (H_ / H_[2, 2]).ravel()]); c.concat(m)
def natten(t):                                        # sort med blå skyer
    return _nat()
@lru_cache(None)
def _nat(): m = ss(-.6, 2.2, stoej(3, W, H, 190))[..., None]; return np.array(NA, f32) / 255 + m * np.array((.020, .034, .072), f32) + stoej(4, W, H, 2)[..., None] * .006
def kaste(I, dx, dy):
    if abs(dx) > 2: k = int(min(420, abs(dx))) | 1; I = cv2.blur(I, (k, 1))
    if abs(dy) > 2: k = int(min(420, abs(dy))) | 1; I = cv2.blur(I, (1, k))
    return I
def himmel(c, t, mx, my, mr, y1=1200, lys=1., s=0):
    r = rng(5, s)
    for i in range(int(y1 / 30)):
        y0 = -40 + i * 31; x = -60. + r.uniform(0, 80)
        while x < W + 40:
            l = r.uniform(110, 340); q = []
            for k in range(7): X = x + l * k / 6; Y = y0 + 15 * np.sin(X / 165 + i * .62 + .5 * t) + 8 * np.sin(X / 71 - i + t); d = np.hypot(X - mx, Y - my); s_ = np.tanh((y0 - my) / 14); Y += s_ * 1.0 * mr * np.exp(-(d / (mr * 1.7)) ** 2); q.append((X, Y))
            dm = np.hypot(q[3][0] - mx, q[3][1] - my); n = np.exp(-(dm / 420) ** 2); f = CR if r.random() < .15 + .75 * n else BL; al = (.35 + .65 * r.random()) * (.55 + .45 * n) * lys * (1 - .5 * ss(y1 * .6, y1, y0)); w = r.uniform(1.6, 4.6)
            if dm > mr * 1.05: o = [(a, b - w * np.sin(np.pi * k / 6)) for k, (a, b) in enumerate(q)] + [(a, b + w * .5 * np.sin(np.pi * k / 6)) for k, (a, b) in list(enumerate(q))[::-1]]; c.drawPath(sti(o), P(f, float(al)))
            x += l + r.uniform(10, 60)
    maane(c, mx, my, mr)
def maane(c, x, y, r):
    c.drawCircle(x, y, r * 1.9, P(CR, .14, sloer=r * .6)); c.drawCircle(x, y, r, P(CR)); q = rng(8); [hug(c, (x - r * .7 + q.uniform(0, r * .5), y + dy), (x + r * .3 + q.uniform(0, r * .4), y + dy + q.uniform(-4, 4)), r * .035, (190, 184, 160), .8) for dy in np.linspace(-r * .6, r * .7, 6)]
def facade(c, b, h, nx, ny, s, taet=1., lys={}, al=1., fade=None, vb=.46, vh=.60, t=0., w=.022, bund=1.6):
    """en husfacade i meter, øverst til venstre i (0, -h). lys: {(kolonne, række): tegnefunktion eller farve}"""
    c.drawRect(R(0, -h, b, 0), P((7, 10, 18))); r = rng(s); F = fade or (lambda x: 1.)
    for _ in range(int(b * h * .55 * taet)): x, y, l = r.uniform(0, b), -r.uniform(0, h), r.uniform(.4, 2.6); hug(c, (x, y), (min(b, x + l), y + r.uniform(-.01, .01)), r.uniform(.4, 1.3) * w * .7, BL if r.random() < .55 else MB, float(al * F(x) * r.uniform(.25, .8)))
    dx, dy = b / nx, (h - bund - .8) / ny
    for y in (-h + .14, -h + .42, -bund, -.4): [hug(c, (x0, y), (min(b, x0 + dx * r.uniform(1.4, 2.6)), y), 2.2 * w, BL, float(al * F(x0)), .5) for x0 in np.arange(0, b, dx * 1.7)]
    for j in range(ny):
        for i in range(nx):
            x, y, vw, hh = (i + .5) * dx - vb * dx / 2, -h + .8 + (j + .5) * dy - vh * dy / 2, vb * dx, vh * dy; a = float(al * F(x)); L = lys.get((i, j)); c.drawRect(R(x, y, x + vw, y + hh), P((3, 5, 10)))
            if L: c.save(); c.clipRect(R(x, y, x + vw, y + hh)); c.translate(x, y); c.scale(vw, hh); L(c) if callable(L) else c.drawRect(R(0, 0, 1, 1), P(L)); c.drawRect(R(0, 0, .07, 1), P((24, 16, 6), .85)); c.drawRect(R(0, 0, 1, .035), P((24, 16, 6), .85)); c.restore()
            ramme(c, x, y, vw, hh, w * 1.5, BL if not L else (120, 140, 180), r, a)
            if not L: hug(c, (x + vw / 2, y), (x + vw / 2, y + hh), w, MB, a); hug(c, (x, y + hh * .36), (x + vw, y + hh * .36), w, MB, a); [hug(c, (x + vw * r.uniform(.05, .3), y + hh * q), (x + vw * r.uniform(.5, .95), y + hh * (q - .12)), w * .8, BL, a * .45) for q in (.3, .75) if r.random() < .5]
            hug(c, (x - .1 * vw, y + hh + .05), (x + 1.1 * vw, y + hh + .05), 2 * w, BL, a)
# ---------- figurer (enheden er meter, fødderne i 0, 0) ----------
def mand(c, s=1., lys=CR, side=1, haette=True):
    p = P((2, 3, 7)); c.save(); c.scale(s, s)
    for x, d in ((-.13, -.02), (.13, .03)): c.drawPath(blod([(x - .10, -.86), (x - .10 + d, -.42), (x - .09 + d, -.05), (x - .02 + d, -.02), (x + .10 + d, -.03), (x + .08, -.44), (x + .11, -.86)]), p); c.drawOval(R(x - .12 + d, -.09, x + .14 + d, .01), p)
    kr = blod([(-.27, -.78), (-.30, -1.12), (-.31, -1.36), (-.17, -1.50), (0, -1.54), (.17, -1.50), (.31, -1.36), (.30, -1.12), (.27, -.78), (0, -.74)]); c.drawPath(kr, p); c.drawPath(blod([(-.165, -1.50), (-.175, -1.66), (-.11, -1.80), (0, -1.84), (.11, -1.80), (.175, -1.66), (.165, -1.50), (0, -1.44)]), p); f = lys
    for a, b, w in (((.29 * side, -.82), (.31 * side, -1.36), .020), ((.31 * side, -1.34), (.15 * side, -1.52), .024), ((.17 * side, -1.56), (.08 * side, -1.82), .022), ((.20 * side, -.06), (.22 * side, -.80), .016), ((-.29 * side, -.90), (-.30 * side, -1.30), .010)): hug(c, a, b, w, f)
    for a, b in (((-.10, -1.46), (-.06, -1.18)), ((.09, -1.46), (.05, -1.22)), ((-.2, -.96), (.2, -.98)), ((-.02, -.84), (-.03, -.2))): hug(c, a, b, .010, BL)
    c.drawPath(blod([(-.10, -1.52), (-.115, -1.65), (-.06, -1.745), (.06, -1.745), (.115, -1.65), (.10, -1.52), (0, -1.47)]), P((14, 20, 34))); c.restore()
SR = (12, 10, 8)
def rum(c): c.drawRect(R(0, 0, 1, 1), Sh(lin_((0, 0), (0, 1), [(248, 192, 78), (226, 156, 42)])))
def hoved(c, x, y, r, asp=1.): c.drawOval(R(x - r * asp, y - r * 1.15, x + r * asp, y + r * 1.15), P(SR))
def v_kontor(c, t=0.):
    rum(c); p = P(SR); c.drawRect(R(.0, .70, 1, .74), p); c.drawPath(blod([(.18, 1), (.17, .62), (.26, .47), (.38, .44), (.50, .52), (.53, .70), (.54, 1)]), p); hoved(c, .37, .31, .10, 1.05); c.drawRect(R(.32, .38, .42, .47), p); c.drawPath(sti([(.60, .70), (.66, .45), (.93, .45), (.87, .70)]), p); c.drawPath(sti([(.66, .47), (.92, .47), (.87, .67), (.62, .67)]), P((255, 236, 180), .0)); c.drawPath(blod([(.46, .56), (.56, .62 + .012 * np.sin(26 * t)), (.63, .69), (.60, .71), (.50, .68)]), p); c.drawRect(R(.05, .60, .13, .70), p); c.drawArc(R(.11, .62, .16, .67), -90, 180, False, P(SR, 1, .012)); [c.drawLine(.08 + .02 * i, .57, .09 + .02 * i + .01 * np.sin(5 * t + i), .50, P(SR, .5, .008)) for i in range(2)]; c.drawPath(sti([(.35, .46), (.39, .46), (.40, .62), (.37, .66), (.34, .62)]), P(GU, .8))
def v_vaegt(c, t): rum(c); p = P(SR); y = .30 + .10 * abs(np.sin(np.pi * 2.63 * t)); c.drawPath(blod([(.28, 1), (.30, .62), (.38, .52), (.62, .52), (.70, .62), (.72, 1)]), p); hoved(c, .5, .42, .085, 1.); [c.drawPath(blod([(.5 + s * .16, .60), (.5 + s * .27, .52), (.5 + s * .24, y), (.5 + s * .17, y), (.5 + s * .19, .50), (.5 + s * .10, .56)]), p) for s in (-1, 1)]; c.drawRect(R(.06, y - .02, .94, y + .012), p); [c.drawRRect(RR(.5 + s * .34 - .045, y - .12, .5 + s * .34 + .045, y + .11, .02), p) for s in (-1, 1)]
def v_tlf(c, t): rum(c); p = P(SR); n = .015 * np.sin(np.pi * 5.27 * t); c.drawPath(blod([(.22, 1), (.24, .66), (.36, .54), (.64, .54), (.76, .66), (.78, 1)]), p); hoved(c, .5, .38 + n, .11); c.drawArc(R(.36, .22 + n, .64, .52 + n), 180, 180, False, P(SR, 1, .035)); [c.drawRRect(RR(.5 + s * .14 - .035, .33 + n, .5 + s * .14 + .035, .45 + n, .02), p) for s in (-1, 1)]; [txt_(c, '♪', .82, .30 + .1 * i - .05 * ((t * 1.3 + i * .5) % 1), .16) for i in range(2)]
def txt_(c, s, x, y, h): c.drawOval(R(x - .04, y - .025, x + .02, y + .02), P(SR)); c.drawRect(R(x + .008, y - .13, x + .022, y), P(SR)); c.drawLine(x + .015, y - .125, x + .06, y - .09, P(SR, 1, .018))
def v_kok(c, t): rum(c); p = P(SR); c.drawRect(R(0, .80, 1, 1), p); c.drawPath(blod([(.12, .84), (.14, .58), (.24, .48), (.42, .48), (.50, .60), (.50, .84)]), p); hoved(c, .32, .36, .085); c.drawPath(blod([(.23, .30), (.20, .20), (.28, .13), (.38, .14), (.44, .21), (.41, .30)]), p); c.drawPath(blod([(.44, .56), (.58, .60), (.64, .64), (.62, .68), (.46, .66)]), p); q = .5 + .5 * np.sin(2 * np.pi * 1.3 * t); c.drawRect(R(.60, .68, .88, .71), p); c.save(); c.translate(.74, .60 - .22 * q); c.rotate(180 * q); c.drawOval(R(-.09, -.016, .09, .016), p); c.restore()
def v_maler(c, t): rum(c); p = P(SR); c.drawRect(R(.58, .24, .94, .62), P(CR)); c.drawRect(R(.58, .24, .94, .62), P(SR, 1, .025)); c.drawLine(.66, .62, .60, 1, P(SR, 1, .03)); c.drawLine(.86, .62, .92, 1, P(SR, 1, .03)); c.drawPath(blod([(.10, 1), (.12, .62), (.22, .50), (.38, .50), (.46, .64), (.46, 1)]), p); hoved(c, .30, .37, .09); c.drawPath(blod([(.18, .33), (.22, .27), (.36, .25), (.44, .32), (.30, .33)]), p); y = .44 + .08 * np.sin(6 * t); c.drawPath(blod([(.40, .58), (.52, .56), (.62, y), (.60, y - .03), (.50, .50), (.38, .52)]), p); c.drawPath(blod([(.64, .50), (.72, .34), (.80, .48), (.88, .36)], False), P(RD, 1, .03))
def v_sover(c, t): rum(c); p = P(SR); c.drawRect(R(0, .82, 1, 1), p); b = .02 * np.sin(2.2 * t); c.drawPath(blod([(.24, .84), (.36, .66 - b), (.6, .62 - b), (.86, .70), (.96, .84)]), p); hoved(c, .19, .74, .075); [txt(c, 'z', .30 + .1 * i, .56 - .14 * i - .04 * np.sin(2 * t + i), .16 + .04 * i, SR, 'inter-900') for i in range(3)]
@lru_cache(None)
def portraet(fil='demon_0'):
    I = cv2.imread(ROD + 'ud/' + fil + '.jpg'); M = fri(ROD + 'ud/' + fil + '.jpg'); G = pust(I[..., 1].astype(f32) / 255, 1.2); G = G + .5 * (G - pust(G, 14)); h, w = G.shape; G = G + .05 * stoej(2, w, h, 1.2); a, b = ss(.17, .20, G)[..., None], ss(.40, .43, G)[..., None]; C = np.array((14, 13, 12), f32) * (1 - a) + np.array((116, 96, 52), f32) * a; C = C * (1 - b) + np.array((244, 228, 176), f32) * b; return til_skia(np.dstack([C, ss(.35, .7, M) * 255]))
# ---------- scenerne ----------
def kassette(c, t):
    """et rigtigt kassettebånd, lysegråt med gul label. Hjulene drejer, og det venstre bliver til månen"""
    z = ss(.46, .80, t); c.save(); c.translate(540, 1000); c.scale(1 + 1.0 * z, 1 + 1.0 * z); c.translate(-540 + 186 * z, -1000 + 36 * z); a = 1 - ss(.60, .78, t); c.saveLayerAlpha(None, int(255 * a)); b = 14 * abs(np.sin(np.pi * 2.63 * t)) ** 6 * .3; x0, x1, y0, y1 = 106, 974, 700 - b, 1262 - b
    for (p, q) in (((x0 - 30, y0 + 6), (x1 + 40, y0 - 4)), ((x0 - 40, y1), (x1 + 24, y1 + 8)), ((x0, y0 - 40), (x0 + 4, y1 + 34)), ((x1, y0 - 26), (x1 - 4, y1 + 44))): hug(c, p, q, 3.4, BL)
    c.drawRRect(RR(x0, y0, x1, y1, 26), Sh(lin_((x0, y0), (x1, y1), [(206, 203, 198), (176, 173, 170), (154, 151, 150)]))); r = rng(2); [hug(c, (r.uniform(x0, x1 - 90), y), (r.uniform(x0 + 90, x1), y - 40), 1., (120, 118, 118), .28) for y in np.linspace(y0 + 60, y1 - 10, 24)]; c.drawRRect(RR(x0, y0, x1, y1, 26), P((44, 50, 70), 1, 6))
    c.drawPath(sti([(300, y1), (340, y1 - 108), (740, y1 - 108), (780, y1)]), Sh(lin_((0, y1 - 108), (0, y1), [(150, 148, 146), (190, 187, 183)]))); c.drawPath(sti([(300, y1), (340, y1 - 108), (740, y1 - 108), (780, y1)]), P((44, 50, 70), 1, 4)); [c.drawCircle(x, y1 - 36, 13, P((26, 26, 30))) for x in (410, 540, 670)]; [(c.drawCircle(x, y, 15, P((92, 90, 90))), c.drawLine(x - 9, y - 6, x + 9, y + 6, P((34, 34, 38), 1, 4)), c.drawLine(x - 6, y + 9, x + 6, y - 9, P((34, 34, 38), 1, 4))) for x in (x0 + 34, x1 - 34) for y in (y0 + 36, y1 - 36)]
    c.drawRRect(RR(x0 + 66, y0 + 44, x1 - 66, y0 + 418, 18), P((238, 232, 214))); c.drawRect(R(x0 + 66, y0 + 150, x1 - 66, y0 + 372), P(GU)); [c.drawRect(R(x0 + 66, y0 + 382 + 12 * i, x1 - 66, y0 + 388 + 12 * i), P(RD)) for i in range(2)]; [c.drawLine(x0 + 130, y0 + yy, x1 - 100, y0 + yy, P((150, 146, 134), 1, 2)) for yy in (94, 136)]; txt(c, 'A', x0 + 98, y0 + 124, 62, (24, 24, 30), 'inter-900'); txt(c, 'Til brødrene', x0 + 150, y0 + 88, 56, (26, 32, 74), 'permanent-marker-400', just='v'); txt(c, 'Love Over Money', x0 + 150, y0 + 134, 40, (26, 32, 74), 'permanent-marker-400', just='v')
    cy = y0 + 262; c.drawRRect(RR(228, cy - 84, 852, cy + 84, 84), P((40, 36, 36))); c.drawRRect(RR(228, cy - 84, 852, cy + 84, 84), P((90, 70, 30), 1, 5)); c.save(); c.clipRRect(RR(420, cy - 62, 660, cy + 62, 10)); c.drawRect(R(420, cy - 62, 660, cy + 62), P((20, 18, 20))); c.drawCircle(354, cy, 168, P((74, 46, 32))); [c.drawCircle(354, cy, q, P((52, 32, 24), .9, 2)) for q in range(90, 168, 9)]; c.drawCircle(726, cy, 118, P((74, 46, 32))); c.drawPath(sti([(430, cy - 62), (480, cy - 62), (450, cy + 62), (400, cy + 62)]), P((255, 255, 255), .16)); c.restore()
    for x in (354, 726):
        c.drawCircle(x, cy, 66, P(CR)); c.drawCircle(x, cy, 66, P((60, 58, 56), 1, 5)); c.save(); c.translate(x, cy); c.rotate(150 * t); c.drawCircle(0, 0, 40, P((30, 30, 34))); [(c.save(), c.rotate(60 * i), c.drawRect(R(-7, -44, 7, -25), P(CR)), c.restore()) for i in range(6)]; c.restore()
    c.drawPath(sti([(x0 + 20, y0 + 12), (x0 + 320, y0 + 12), (x0 + 90, y1 - 12), (x0 + 20, y1 - 12)]), P((255, 255, 255), .09)); c.restore(); c.restore()
MX, MY_ = 540, 1000
def sc0(c, t):
    k = float(ss(.52, .76, t)); k > 0 and himmel(c, t, 540, 998, 78 + 54 * (1 - float(ss(.66, .88, t))), 2100, k, 1); t < .80 and kassette(c, t)
def sc1(c, t):
    """gaden: husrækker på begge sider, vådt i midten, ham i hætte under lygten"""
    u = t - S1; K = Kam((.0, -1.55, -1 + 1.6 * u), 2 - 3 * u, 0, 1250); p = K.p((0, -3.6, 60)); himmel(c, t, 660, 700, 62, 1050, 1., 1)
    for s in (-1, 1):
        c.save(); K.plan(c, (s * 5.2, 0, 2.6 if s < 0 else 2.6), (0, 0, 1), (0, 1, 0)); fa = lambda x: float(np.clip(1.35 - x / 46, .35, 1)); x = 0.
        for i, (b, h) in enumerate(((9, 13.5), (8, 11), (10, 14.5), (9, 12), (12, 13))): c.save(); c.translate(x, 0); facade(c, b, h, 4, 5, 40 + i + 10 * s, .9, {(1, 3): GU} if (s, i) in ((-1, 1), (1, 2)) else {(2, 2): GU} if (s, i) == (1, 0) else {}, 1, lambda q, x=x: fa(q + x)); c.restore(); x += b
        c.restore()
    c.save(); K.plan(c, (0, 0, 0), (1, 0, 0), (0, 0, 1)); c.drawRect(R(-5.2, 2.4, 5.2, 60), P((5, 8, 15))); r = rng(9)
    for _ in range(230): z = 2.6 + 40 * r.random() ** 1.8; x = r.uniform(-5, 5); n = np.exp(-(x / 1.5) ** 2); hug(c, (x, z), (x + r.uniform(.2, 1.3), z + r.uniform(-.03, .03)), .012 + .02 * r.random() + .02 * n, CR if r.random() < .62 * n else BL, float((.3 + .7 * r.random()) * np.clip(1.2 - z / 40, .2, 1)))
    for s in (-1, 1): [hug(c, (s * 3.4, z), (s * 3.4, z + 2.6), .05, BL, .9) for z in np.arange(2.6, 40, 2.4)]
    c.restore()
    c.save(); K.plan(c, (-1.9, 0, 5.6), (1, 0, 0), (0, 1, 0)); c.drawRect(R(-.045, -5.0, .045, 0), P((3, 4, 8))); hug(c, (.05, 0), (.05, -5), .03, CR); hug(c, (0, -4.95), (1.5, -5.05), .07, BL, 1, .5, -.2); c.drawPath(sti([(1.2, -5.02), (1.8, -5.02), (1.7, -4.8), (1.3, -4.8)]), P(GU)); c.drawPath(sti([(1.3, -4.8), (1.7, -4.8), (3.6, 0), (-.7, 0)]), Sh(lin_((0, -4.8), (0, 0), [(234, 170, 54, .40), (234, 170, 54, .05)]))); c.restore()
    c.save(); K.plan(c, (-.62 + .25 * u, 0, 4.7), (1, 0, 0), (0, 1, 0)); c.drawOval(R(-.6, -.07, .75, .07), P((1, 2, 4), .9)); mand(c, 1., CR, -1); c.restore()
def urskive(c, r, m, t):
    c.drawCircle(0, 0, r * 1.14, P((5, 7, 13))); c.drawCircle(0, 0, r * 1.14, P(BL, 1, r * .05)); c.drawCircle(0, 0, r, Sh(rad_(0, 0, r, [(250, 200, 90), (232, 162, 46)])))
    for i in range(12): a = i * np.pi / 6; hug(c, (r * .80 * np.sin(a), -r * .80 * np.cos(a)), (r * .95 * np.sin(a), -r * .95 * np.cos(a)), r * (.05 if i % 3 else .09), SR)
    for a, l, w in ((m / 60 * 2 * np.pi, .80, .055), (m / 720 * 2 * np.pi, .52, .08)): c.save(); c.rotate(np.degrees(a)); c.drawPath(sti([(-r * w, r * .14), (-r * w * .6, -r * l), (0, -r * l * 1.06), (r * w * .6, -r * l), (r * w, r * .14)]), P(SR)); c.restore()
    c.drawCircle(0, 0, r * .09, P(SR))
def sc2(c, t):
    u = t - S2; e = ss(0, 1.7, u); K = Kam((-1.2 + .5 * e, -5.2 - .5 * e, -4.6 + 1.5 * e), 27 - 7 * e, 0, 1260, -5 + 3 * e); c.save(); K.plan(c, (-7, 1.5, 4), (1, 0, .10), (0, 1, 0)); facade(c, 20, 19, 6, 6, 77, 1.1, {(2, 4): lambda q: v_kontor(q, t), (4, 2): GU, (1, 1): (120, 88, 34)}, 1, None, .60, .66, bund=1.2, w=.026)
    m = 540 + 480 * ss(NI + .02, FEM + .16, t); c.save(); c.translate(11.7, -7.0); c.drawRect(R(-.12, -2.6, .12, -1.3), P((5, 7, 13))); hug(c, (-.12, -2.6), (-.12, -1.3), .05, BL); urskive(c, 1.35, m, t); c.restore(); c.restore()
LYS3 = [((1, 3), v_vaegt, 3.434), ((2, 2), v_tlf, 3.894), ((0, 2), v_kok, 4.182), ((3, 3), v_maler, 4.558), ((1, 4), v_sover, 5.0), ((2, 4), v_kontor, 4.39), ((0, 4), v_tlf, 4.80), ((3, 4), v_kok, 5.04)]
def sc3(c, t):
    u = t - S3; e = ss(-.1, 1.8, u); K = Kam((0, -7.4 + .5 * e, -12.6 + 1.3 * e), 6 - 8 * e, -1, 1200, 2 - 2.5 * e); L = {k: (lambda q, f=f, a=a: (f(q, t), q.drawRect(R(0, 0, 1, 1), P((255, 240, 200), .5 * float(1 - ss(a, a + .12, t)))))) for k, f, a in LYS3 if t > a - .03}; c.save(); K.plan(c, (-8.4, 2.6, 4), (1, 0, 0), (0, 1, 0)); facade(c, 16.8, 20, 4, 6, 31, 1.1, L, 1, None, .56, .74, bund=.8, w=.03)
    c.drawPath(blod([(8.4 + .06 * np.sin(q * 5), -q) for q in np.linspace(0, 20, 12)], False), P(MB, 1, .12)); [c.drawRect(R(8.2, -q, 8.6, -q + .1), P(BL)) for q in range(1, 20, 3)]; c.restore()
def sc4(c, t):
    """havnen: søen går højt, og på RO lægger den sig"""
    u = t - S4; b = float(1 - ss(RO_ - .06, RO_ + .26, t)); hy = 1010; himmel(c, t, 640, 830, 74, 1030, 1., 3); c.drawRect(R(-10, hy, W + 10, H + 10), P((5, 9, 18))); r = rng(6)
    for i in range(46):
        q = i / 45; y = hy + 6 + 900 * q ** 1.7; x = -80 + r.uniform(0, 60)
        while x < W + 40:
            l = r.uniform(60, 190) * (.5 + 1.4 * q); am = (10 + 95 * q) * b + (1.2 + 3 * q); yy = y + am * np.sin(x / (90 + 260 * q) + 3.4 * t + i * .9) - am * .5; n = np.exp(-((x + l / 2 - 640) / (70 + 150 * q)) ** 2); w = (1.2 + 8 * q) * r.uniform(.5, 1.1) * (1 + .6 * b); hug(c, (x, yy), (x + l, yy + am * .35 * np.cos(x / (90 + 260 * q) + 3.4 * t + i * .9)), w, CR if r.random() < .82 * n + .08 * b else BL, float(.35 + .6 * r.random()), .5, -am * .3); x += l * r.uniform(1.0, 1.7)
    c.save(); c.translate(-30 * u, 0); c.drawPath(sti([(-60, 1330), (470, 1316), (486, 1372), (470, 2000), (-60, 2000)]), P((3, 5, 10))); hug(c, (-60, 1330), (480, 1316), 9, CR); [hug(c, (-60, 1384 + 62 * i), (r.uniform(280, 470), 1380 + 62 * i), 4, BL, .8) for i in range(9)]; [hug(c, (x, 1330), (x + 6, 1900), 3, MB) for x in (90, 236, 380)]
    c.save(); c.translate(330, 1322); c.scale(300, 300); p = P((2, 3, 7)); c.drawPath(blod([(-.34, 0), (-.36, -.40), (-.27, -.72), (-.10, -.84), (.08, -.76), (.14, -.50), (.12, -.16), (.40, -.22), (.52, -.12), (.50, .42), (.60, .50), (.40, .52), (.38, -.02), (.0, .06)]), p); c.drawPath(blod([(-.16, -.78), (-.20, -.98), (-.10, -1.14), (.06, -1.14), (.16, -1.0), (.14, -.84), (.0, -.74)]), p); hug(c, (.12, -.86), (.10, -1.14), .035, CR); hug(c, (.14, -.24), (.09, -.80), .035, CR); hug(c, (.14, -.20), (.52, -.14), .035, CR); hug(c, (.51, -.10), (.50, .44), .03, CR); hug(c, (-.34, -.04), (-.30, -.66), .02, BL); hug(c, (-.18, -.5), (.06, -.28), .02, BL); c.restore(); c.restore()
def sc5(c, t):
    """vinduet med ham selv; ordene går ud som bølger, og hos brødrene bliver der lys"""
    u = t - S5; e = ss(0, 1.9, u); K = Kam((-2.5 + 1.1 * e, -4.0 - .9 * e, -2.9 + .9 * e), 25 - 12 * e, 11 - 5 * e, 1150, -5 + 3 * e); im = portraet()
    def ham(q): rum(q); q.save(); q.translate(-.27, -.02); q.scale(1.45 / im.width(), 1.0 * 1.45 / im.width() * .80); q.drawImage(im, 0, 0, SM); q.restore(); q.drawRect(R(0, 0, 1, 1), Sh(lin_((0, .8), (0, 1), [(0, 0, 0, 0.), (10, 6, 2, .5)])))
    L = {(2, 3): ham}; 
    for i, k in enumerate(((3, 3), (3, 4), (4, 3), (1, 4), (4, 4), (1, 3), (5, 3), (2, 4), (5, 4))): a = BR - .30 + .075 * i; L.update({k: GU} if t > a else {})
    c.save(); K.plan(c, (-8.6, 3.6, 4), (1, 0, .05), (0, 1, 0)); facade(c, 18, 20, 6, 6, 52, 1.2, L, 1, None, .62, .76, bund=1., w=.026); cx, cy = 7.5, -9.3
    for i in range(5):
        q = ((t - S5) * .85 - i * .21); 
        if q > 0: rr = 1.5 + 6.5 * q; [c.drawArc(R(cx - rr, cy - rr, cx + rr, cy + rr), a, 46, False, P(CR, float(np.clip(1.1 - q, 0, 1)) * .9, .07)) for a in (-23, 157)]
    c.restore()
def sc6(c, t):
    """fængslet: en mur med tremmevinduer, ét har lys. På FÆNGSLET falder porten"""
    u = t - S6; e = ss(0, 1.3, u); K = Kam((1.6 - .9 * e, -3.1, -4.4 + 1.6 * e), -19 + 9 * e, 5, 1200, 4 - 2 * e); c.save(); K.plan(c, (-9, 2.4, 4), (1, 0, -.04), (0, 1, 0)); r = rng(71); c.drawRect(R(-20, -30, 40, 0), P((7, 10, 18)))
    for j in range(26): [hug(c, (x, -j * .62), (x + 1.36, -j * .62), .018 + .02 * r.random(), BL if r.random() < .5 else MB, float(r.uniform(.3, .9))) for x in np.arange(-2 + .75 * (j % 2), 20, 1.5)]; [hug(c, (x, -j * .62), (x, -j * .62 - .6), .014, MB, .7) for x in np.arange(-2 + .75 * (j % 2), 20, 1.5)]
    for i in range(5):
        for j in range(4):
            x, y = 1.0 + 3.6 * i, -13.2 + 3.6 * j; H0 = (i, j) == (2, 2); c.drawRect(R(x - .16, y - .16, x + 1.96, y + 2.36), P((3, 5, 10))); c.save(); c.clipRect(R(x, y, x + 1.8, y + 2.2)); c.drawRect(R(x, y, x + 1.8, y + 2.2), P((2, 3, 7)))
            if H0: c.translate(x, y); c.scale(1.8, 2.2); rum(c); c.drawRect(R(0, .80, 1, 1), P(SR)); c.drawPath(blod([(.22, .84), (.20, .58), (.32, .44), (.50, .42), (.62, .54), (.64, .66), (.80, .62), (.84, .84)]), P(SR)); hoved(c, .49, .34, .092, 1.); c.drawPath(blod([(.60, .54), (.54, .42), (.56, .34), (.62, .36), (.68, .52)]), P(SR))
            c.restore(); f = (150, 160, 190) if H0 else BL
            for q in range(5): X = x + .18 + .36 * q; c.drawRect(R(X - .04, y, X + .04, y + 2.2), P(SR if H0 else (4, 6, 12))); hug(c, (X + .035, y), (X + .035, y + 2.2), .03, f, 1 if H0 else .8)
            ramme(c, x - .16, y - .16, 2.12, 2.52, .05, f, r)
    c.restore(); a = np.radians(-28 + 22 * np.sin(1.4 * t + .5)); c.drawPath(sti([(980, -20), (980 + 2200 * np.sin(a - .10), 2200 * np.cos(a - .10)), (980 + 2200 * np.sin(a + .10), 2200 * np.cos(a + .10))]), Sh(lin_((980, 0), (980 + 1800 * np.sin(a), 1800 * np.cos(a)), [(236, 230, 208, .20), (236, 230, 208, 0.)])))
    k = float(np.clip((t - FA + .07) / .12, 0, 1)); s = 10 * np.sin(60 * (t - FA)) * np.exp(-9 * max(0, t - FA - .05)) if t > FA + .04 else 0
    if k > 0:
        y1 = -200 + 2200 * k ** 2 + s
        for i in range(6): x = 20 + 208 * i; c.drawRect(R(x - 21, y1 - 2300, x + 21, y1), Sh(lin_((x - 21, 0), (x + 21, 0), [(3, 5, 10), (24, 36, 66), (6, 9, 18)]))); hug(c, (x + 15, y1 - 2200), (x + 15, y1), 6, CR, .75); hug(c, (x - 17, y1 - 2100), (x - 17, y1), 5, BL)
        for y in (y1 - 1240, y1 - 330): c.drawRect(R(-10, y - 24, W + 10, y + 24), P((8, 12, 24))); hug(c, (-10, y - 19), (W + 10, y - 19), 7, CR, .7); hug(c, (-10, y + 20), (W + 10, y + 20), 5, BL)
SM = skia.SamplingOptions(skia.CubicResampler.Mitchell()); SC = [(0, sc0), (S1, sc1), (S2, sc2), (S3, sc3), (S4, sc4), (S5, sc5), (S6, sc6)]
KAST = [(S1, 0, -1, .13), (S2, 1, 0, .13), (S3, -1, 0, .12), (S4, 1, 0, .13), (S5, 0, 1, .13), (S6, 1, 0, .13), (T, 0, 1, .15)]        # tid, retning, halv længde
def kast(t):
    """kameraet kastes: (forskydning i billeder, fart)"""
    for tc, dx, dy, d in KAST:
        for o in (0, -T):
            u = (t - tc - o) / d
            if -1 < u < 1: q = .5 * abs(u + 1) ** 3 if u < 0 else 1 - .5 * abs(1 - u) ** 3; f = 1.5 * (1 - abs(u)) ** 2 * (1 / 30) / d; return dx, dy, (q if u < 0 else q - 1), f
    return 0, 0, 0., 0.
def billede(n):
    t = n / 30; i = max(j for j in range(7) if t >= SC[j][0] - 1e-6); dx, dy, q, f = kast(t); B = 10
    def alt(c): c.translate(-dx * q * W * .9, -dy * q * H * .55); SC[i][1](c, t)
    F = flade(alt); O = oven(natten(t), F); O = kaste(O, dx * f * W * 1.0, dy * f * H * .7); L = pust(np.clip(O - .55, 0, 1), 16); O = O + L * .30
    if t > S5: a = .72 * float(ss(S5 + .1, S5 + .5, t) * (1 - ss(T - .14, T - .02, t))); y = np.arange(H, dtype=f32)[:, None, None]; O = O * (1 - a * ss(1330, 1520, y))
    def top(c):
        for o, k, u in TX.nu(t):
            a = k * (1 - u); st = o['h'] / CAP; S = skrift(st); y = o['y']; z = 1 + .10 * (1 - ud(k)); c.save(); c.translate(o['x'] + o['b'] / 2, y - o['h'] / 2); c.scale(z, z); c.translate(-o['x'] - o['b'] / 2, -y + o['h'] / 2); c.drawString(o['s'], o['x'] + 5, y + 8, S, P((3, 5, 10), .75 * a, 26, sloer=5)); c.drawString(o['s'], o['x'], y, S, P((9, 12, 22), a, 20)); c.drawString(o['s'], o['x'], y, S, P(o.get('f', CR), a)); c.restore()
        note(c, t, 'POV: den her er til dem,\nder ikke kan være med i aften', 'Merro8 – Love Over Money', y=1420, til=3.7, bund=(20, 26, 44)); vand(c, 1870, CR, .30); slut(c, t, S5 + .35, 300, 1590, CR, RD, .30, 1.06, t1=T - .10)
    O = oven(O, flade(top)); return ud8(korn(vig(O, .30, .5, .5, .5), n, .024))[..., ::-1]
if __name__ == '__main__': koer(billede, N)

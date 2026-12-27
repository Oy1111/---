"""STJERNESKUD (Shooter Gang). python3 film.py stills MAPPE t ... | stil MAPPE/ n ... | del FRA TIL ud.mp4
Et nytårsbatteri med 32 skud, ét pr. takt. Alt er mørkt, og hvert skud lyser det op, linjen siger. Røgen fra det ene skud åbner sig ind til det næste."""
import sys, subprocess
from ting import *
from ting import _sk, _pl, _tx, _fo
from fyr import _stjerner, _gnist
from lys import _tf, _rgba
from scipy.interpolate import PchipInterpolator as PC
HER = os.path.dirname(os.path.abspath(__file__)); NB = 1623; T = NB / FPS; TAKT = T / 32; BEAT = [i * T / 128 + .024 for i in range(128)]; ORD = json.load(open(f'{HER}/ord.json')); LI = ORD['linje']
def ot(l, i=0): return ORD['ord'][LI[l] + i][1]
def kf(*N):
    """bløde nøglebilleder: (tid, værdier...) -> f(t)"""
    p = PC([n[0] for n in N], [n[1:] for n in N]); a, b = N[0][0], N[-1][0]; return lambda t: [float(v) for v in p(kl(t, a, b))]
def pf(k, x, y, Z=16.): s = k.F / (Z - k.z); return (k.x + (x - 540) / s, k.y + (k.hor - y) / s, Z)          # skærmpunkt -> sted
def pr(k, r, Z=16.): return r * (Z - k.z) / k.F
class Fx:
    """alle skud på ét sted: gnister bagved og foran, lysene og røgen"""
    def __init__(s): s.P, s.F, s.L, s.S = [], [], [], []
    def bombe(s, t0, pos, R, f, f2=None, st=1., roeg=1., **k):
        s.P.append(skal(t0, pos, R, f, f2, **k)); s.L += [(t0, pos, f, 5. * st, 1.5), (t0, pos, HV, 3.2 * st, 8.)]; r = np.random.default_rng(abs(int(t0 * 97))); s.S += [(t0 + .05, pos[0] + r.normal(0, R * .35), pos[1] + r.normal(0, R * .3), pos[2] + .5, R * r.uniform(.4, .75), .34 * roeg, i, r.uniform(-.25, .5)) for i in range(6)]
    def figur(s, t0, pos, P, R, f, f2=None, st=1., foran=False, **k): (s.F if foran else s.P).append(form(t0, pos, P, R, f, f2, **k)); s.L += [(t0, pos, f, 4.6 * st, 1.3), (t0, pos, HV, 3. * st, 8.)]; s.S += [(t0 + .05, pos[0] + (i - 1.5) * R * .4, pos[1] - .2, pos[2] + .5, R * .5, .22, i, .3) for i in range(4)]
    def komet(s, t0, t1, bane_, f, f2=None, st=1., foran=False, **k): bane = lambda q: bane_(kl(q, t0 + 1e-6, t1 - 1e-6)); (s.F if foran else s.P).append(spor(t0, t1, bane, f, f2, **k)); s.L += [(q, bane(q), f, 1.1 * st, 6.) for q in np.linspace(t0, t1, max(2, int((t1 - t0) / .12)))[:-1]]
    def regn(s, *a, foran=True, **k): (s.F if foran else s.P).append(spring(*a, **k))
    def lys(s, t0, pos, f, st, fald=3.): s.L.append((t0, pos, f, st, fald))
    def faerdig(s): s.P = np.vstack(s.P) if s.P else np.zeros((0, 21), f32); s.F = np.vstack(s.F) if s.F else np.zeros((0, 21), f32); return s
def tegn(t, fx, k, bag='nat', jord='asfalt', ting=None, vaad=.42, L=(), amb=(.010, .012, .020), ringe=(), mellem=None, roeg_op=1., **him):
    l = lysene(fx.L, t); l = np.vstack([l, f32(L).reshape(-1, 6)]) if len(L) else l; B = Billede(k, t, l, amb); B.himmel(bag, **him)
    for t0, X, Y, Z, r, ta, i, dr in fx.S:
        a = t - t0
        if 0 < a < 2.6: B.roeg(X + dr * a, Y - .25 * a, Z, r * (.55 + .75 * ud(a / 1.4)), ta * roeg_op * min(1, a * 5) * (1 - a / 2.6), i, i + dr * a)
    B.roeg_ud(); B.gnister(fx.P)
    if ting: ting(B, dict(kun_spejl=True))
    for q in ringe: B.ring(*q)
    if jord: B.jord(jord, vaad)
    if mellem: mellem(B)
    if ting: ting(B, dict(spejl=False))
    B.gnister(fx.F, spejl=False); return B
def kl_(E, mund=0., lunte=0., foran=.34, top=.85, mf=HV): return dict(mund=[v * .9 * mund for v in mf], top=E * top, **{'for': E * foran + .028}, ven=E * .35, hoj=E * .22, lunte=[lunte * v for v in (1.5, .95, .5)])
def boks(B, m, X, Z, b, n='kasse', halv=2, E=None, mund=0., lunte=0., Y=0., rot=0., op=1., foran=.34, mf=HV, **k):
    E = B.e(X, Y + .4, Z) if E is None else E; P = kasse(n, halv, kl_(E, mund, lunte, foran, mf=mf)); B.ting(P, X, Z, b * P.v, Y=Y, rot=rot, op=op, E=(1, 1, 1), fald=0, **m, **k)
def land(t, t0, h=2.4, d=.16):
    """højden af noget, der falder og lander præcis på t0, med et lille hop"""
    a = t - t0; return h * (1 - ((a + d) / d) ** 2) if -d < a < 0 else 9. if a <= -d else .09 * abs(math.sin(a * 17)) * math.exp(-9 * a)
sinus = lambda k, t0, t1, x0, y0, y1, A=90, n=2.4, ph=0., Z=12., x1=None: (lambda q: (lambda u: pf(k, x0 + ((x1 if x1 is not None else x0) - x0) * u + A * math.sin(2 * math.pi * n * u + ph) * (.35 + .65 * u), y0 + (y1 - y0) * (1 - (1 - u) ** 1.35), Z))((q - t0) / (t1 - t0)))
BOELGE = dict(liv=1.15, spred=.10, g=.22, w=.030, I=1.5)
# ============================================================ 1. gården: kopierne lander, skyder i en bølge og vælter
A_K = kf((0, 0, .84, -2.05, 1190), (2.45, 0, .84, -2.35, 1190), (2.95, 0, 1.15, -3.5, 1130), (3.5, 0, 1.95, -6.3, 1030), (5.3, .0, 1.95, -6.2, 1030), (6.1, 0, 1.4, -4.4, 1230), (7.0, 0, 1.2, -3.6, 1330))
KOPI = [(0., 0., None)] + [(x * 1.16, z * 1.25, (0 if z == 0 else 1)) for z in range(4) for x in (-2, -1, 1, 2, 0) if not (x == 0 and z == 0)]
def kopi_t(x, z, i): return ot(0, 5) + (0 if x < 0 else .05) if i == 0 and abs(x) < 1.5 else ot(0, 6) + .02 * abs(x) + .05 * z / 1.25
def _vm(x): return ot(1, 5) - .36 + (x + 2.4) / 4.8 * .52
FK = ot(2, 2) - .42
@C1
def A_fx():
    fx = Fx(); K = lambda t: (lambda v: Kam(v[0], v[1], v[2], v[3]))(A_K(t)); k0 = K(.5); fx.bombe(-.20, pf(k0, 330, 800), pr(k0, 330), ROED, (1., .20, .07), n=230, k=3.)
    for i, (l, x) in enumerate(((0, 250), (1, 800))): t0 = ot(0, l); kk = K(t0 + .3); fx.komet(t0 - .06, t0 + .74, sinus(kk, t0 - .06, t0 + .74, 540, 1300, 610, 95, 2.6, ph=i * math.pi, Z=7., x1=x), HV if i == 0 else ROED, None, **{**BOELGE, 'w': .020}); fx.lys(t0 - .05, (0, .6, .2), HV, 1.0, 7)
    k1 = K(ot(0, 5) + .3); fx.bombe(ot(0, 5), pf(k1, 280, 700), pr(k1, 200), HV, None, n=130, k=3.2, sd=5); fx.bombe(ot(0, 6), pf(k1, 800, 700), pr(k1, 200), HV, None, n=130, k=3.2, sd=5 - int(ot(0, 6) * 100) + int(ot(0, 5) * 100))
    for x, z, _ in KOPI:
        if z > 2.6: continue
        t0 = _vm(x) + z * .02; f = ROED if (round(x / 1.16) % 2) else HV; h = 5.2 + 1.5 * math.sin(x * 1.3 + z); fx.komet(t0, t0 + .42, lambda q, x=x, z=z, t0=t0, h=h: (x, .3 + h * (1 - (1 - (q - t0) / .42) ** 1.7), z + .2), f, None, liv=.6, spred=.16, w=.022, I=1.5, sd=int(x * 10 + z * 3) % 97, st=.5, hoved=6)
    k2 = K(ot(2, 5)); fx.regn(FK - .02, FK + .05, (0, .3, .6), (0, .8, 0), .8, 7., HV, pr=6000, w=.014, liv=.6, g=6., hale=.05, foran=False); fx.lys(FK, (0, 1.4, .4), HV, 1.3, 5); fx.bombe(FK, pf(k2, 250, 760), pr(k2, 210), HV, None, n=120, k=3); fx.figur(ot(2, 5) - .14, pf(k2, 540, 890), np.vstack([punkter(tommel_(), 300), fyldt(tommel_(), 260) * .96]), pr(k2, 225), ROED, (1., .16, .06), liv=1.35); return fx.faerdig()
def A(t):
    v = A_K(t); k = Kam(*v[:4]); fx = A_fx(); g = [math.exp(-9 * (t - q)) if t > q else 0. for q in (ot(0, 0) - .05, ot(0, 1) - .05)]; lu = .9 * (t < ot(0, 5)) + .5
    fl = .8 + .2 * math.sin(t * 61) * math.sin(t * 37); L = [(-.12, .07, -.24, .60 * fl, .36 * fl, .16 * fl)] if t < 2.9 else []
    def ting(B, m):
        for x, z, i in sorted(KOPI, key=lambda q: -q[1]):
            t0 = -9 if i is None else kopi_t(x, z, i); y = land(t, t0, 1.6, .10) if i is not None else 0.
            if y > 3: continue
            mu = math.exp(-8 * (t - _vm(x))) if t > _vm(x) else 0.; a = t - FK - .035 * z
            if i is not None and a > 0:                                                     # kopierne bliver slynget op og falder. Originalen bliver stående
                r = np.random.default_rng(int(x * 100 + z * 10 + 900)); vx, vy, ro = np.sign(x or r.choice((-1, 1))) * r.uniform(.7, 2.9), r.uniform(4.0, 5.8), r.uniform(2., 5.) * np.sign(x or 1); y = vy * a - 5.6 * a * a; op = 1 - blod((a - 1.15) / .2)
                if op > 0 and y > -3: boks(B, m, x + vx * a, z - .6 * a, 1., Y=y + .23, rot=ro * a, midt=(.5, .53), op=op, foran=.6)
                continue
            if 'spejl' in m: B.fodskygge(x, z + .15, 1.02, .30, .75 * kl(1 - y))
            boks(B, m, x, z, 1., halv=1 if k.z > -4 and i is None else 2, mund=mu * 2.2 + (sum(g) * 2.4 if i is None else 0), lunte=(.9 * fl if t < 2.9 else 0) if i is None else 0, Y=y)
    fo = None
    B = tegn(t, fx, k, ting=ting, L=L)
    if t < 2.9: s = _lunte(); B.gnister(s, spejl=False, t=t % 2.5 + .4)
    return B.ud()
@C1
def _lunte(): return spring(0, 3.2, (-.03, .02, -.165), (.1, 1., -.25), .55, .95, GUL, pr=330, w=.0035, liv=.38, g=3., I=1.5, hale=.03)
# ============================================================ 2. himlen: bølger, stjerneskud og Mercedes-stjernen i gnister
HK = lambda t, a, b: Kam(0, .8, -2.3 + .5 * d_(t, a, b), 1560 - 30 * d_(t, a, b))
@C1
def B_fx():
    fx = Fx(); k = HK(8, 7, 10.3); a, b, s, m = ot(3, 0), ot(3, 1), ot(3, 2), ot(3, 4); fx.komet(a - .08, a + .75, sinus(k, a - .08, a + .75, 250, 1500, 640, 95), ROED, None, **BOELGE); fx.komet(b - .08, b + .70, sinus(k, b - .08, b + .70, 830, 1500, 640, 95, ph=3.1), HV, None, **BOELGE); fx.bombe(b - .02, pf(k, 260, 690), pr(k, 190), ROED, None, n=130, k=3)
    p0, p1 = pf(k, 1120, 640), pf(k, 540, 945); fx.komet(s - .06, m - .12, lambda q: (lambda u: tuple(p0[i] + (p1[i] - p0[i]) * u ** 1.15 + (0, -1.1 * math.sin(math.pi * u), 0)[i] for i in range(3)))((q - s + .06) / (m - .06 - s)), HV, GUL, st=1.6, w=.045, I=2.3, liv=1.0, spred=.28, g=.35, hoved=16)
    fx.figur(m - .14, pf(k, 540, 945), merc_(460), pr(k, 238), HV, (.75, .82, 1.), liv=1.5, k=7., I=2.6, w=.024); fx.bombe(m - .14, (*pf(k, 540, 945)[:2], 17), pr(k, 420), ROED, None, n=90, k=3.4, st=.5, I=.8, kerne=False); return fx.faerdig()
def B(t): k = HK(t, 7, 10.3); return tegn(t, B_fx(), k, ting=lambda B, m: boks(B, m, 0, -.35, .8, mund=1.4 * slag(t, [ot(3, 0) - .08, ot(3, 1) - .08], 8))).ud()
# ============================================================ 3. bilen skifter farve: samme farve som Bailey
@C1
def C_fx(): fx = Fx(); k = Kam(0, 1.05, -3., 1150); a, b = ot(4, 0), ot(4, 3); fx.bombe(a - .1, pf(k, 300, 720), pr(k, 260), HV, None, n=170, k=3.); fx.lys(a - .1, (-1.5, 3, -3), HV, 1.1, 1.2); fx.bombe(b - .05, pf(k, 700, 730), pr(k, 330), CREMEL, (1., .60, .28), n=230, k=3.); fx.lys(b - .05, (1.5, 3, -3), (1., .84, .66), 1.15, .8); return fx.faerdig()
def C(t, s=0):
    k = Kam(.12 * d_(t, 10.3, 12), 1.05, -3.15 + .45 * d_(t, 10.3, 12), 1150); b = ot(4, 3); f = blod((t - b + .10) / .30); y = land(t, b, 3., .18); gl = .55 + .45 * d_(t, 10.3, 10.7)
    def ting(B, m):
        E = B.e(0, 1, 1.5); B.fodskygge(0, 1.7, 2.6, .5, .85) if 'spejl' in m else None; B.ting(bil_(round(f, 1)), 0, 1.5, 2.55, E=E * .50 + .10, fald=.35, rand=.25, glo=gl, **m)
        if y < 3: B.fodskygge(.98, .12, .5, .16, .7 * kl(1 - y / 2)) if 'spejl' in m else None; B.ting(flaske_(), .98, .1, .60, Y=y, E=B.e(1, 1, .1) * .42 + .12, fald=.1, rand=.5, **m)
    return tegn(t, C_fx(), k, ting=ting, L=[(-.95, .55, .8, .30, .27, .2), (.95, .55, .8, .30, .27, .2)], ringe=[(.98, .1, b, 1.7, .16, .16, 2.)]).ud()
# ============================================================ 4. kalenderen: gnister fra vinkelsliberen, og dagene løber mod nytår
@C1
def D_fx(): fx = Fx(); k = Kam(0, .9, -2.4, 1180); g, d = ot(5, 2), ot(5, 5); fx.regn(ot(5, 0) - .2, 14.0, (.78, .90, .42), (-.95, .55, -.35), .22, 3.4, GUL, pr=900, w=.007, liv=.62, g=5.2, I=1.7, hale=.05); [fx.lys(q, (.85, 1.0, .1), (1., .72, .38), 1.1, 9) for q in np.arange(ot(5, 0) - .2, 13.9, .085)]; fx.bombe(g - .02, pf(k, 250, 730), pr(k, 230), HV, None, n=150, k=3); fx.bombe(d + .36, pf(k, 760, 720), pr(k, 300), ROED, None, n=190, k=3); return fx.faerdig()
def D(t):
    d = ot(5, 5); n = 27 + int(kl(math.floor((t - d + .10) / .10), 0, 4)); hop = abs(math.sin(math.pi * kl((t - d + .1) / .1 % 1))) * .02 if n > 27 and t < d + .4 else 0; k = Kam(.05, .9, -2.5 + .35 * d_(t, 12, 13.7), 1180)
    def ting(B, m): B.fodskygge(0, .55, 1.55, .25, .8) if 'spejl' in m else None; B.ting(kalender_(n), 0, .5, 1.55, Y=hop, E=B.e(.2, .6, .3) * .9 + .06, fald=.25, rand=.3, **m)
    return tegn(t, D_fx(), k, ting=ting).ud()
# ============================================================ 5. havnen: spejlbilledet er kopien
HA = kf((13.4, 0, 1.0, -3.4, 1120), (16.0, .1, 1.0, -3.0, 1130), (18.0, 0, 1.25, -3.3, 1090), (20.6, -.1, 1.2, -2.6, 1100))
@C1
def E_fx():
    fx = Fx(); K = lambda t: Kam(*HA(t)); k = K(14.5)
    for l, x, f, ph in ((0, 270, HV, 0), (1, 800, ROED, 3.1)): t0 = ot(6, l); fx.komet(t0 - .08, t0 + .75, sinus(k, t0 - .08, t0 + .75, x, 1080, 610, 90, ph=ph), f, None, **BOELGE)
    k = K(16.4); c, p = ot(6, 5), ot(6, 6); fx.bombe(c - .03, pf(k, 540, 770), pr(k, 175), ROED, None, n=150, k=3.2, sd=7)
    for i, x in enumerate((205, 875, 372, 708)): q = p - .03 + .07 * i; fx.bombe(q, pf(k, x, 770 if i < 2 else 900), pr(k, 140), ROED, None, n=120, k=3.2, sd=7 + int((c - .03) * 100) - int(q * 100), st=.5)
    k = K(18.2); w = ot(7, 5)
    for i in range(11): t0 = w - .42 + i * .055; h = 7.0 + 2.6 * math.sin(i * .62); fx.komet(t0, t0 + .42, lambda q, i=i, t0=t0, h=h: ((i - 5) * 1.0, .05 + h * (1 - (1 - (q - t0) / .42) ** 1.7), 9.), HV if i % 2 else ROED, None, liv=.7, spred=.22, w=.034, I=1.5, sd=i * 7, st=.6, hoved=7)
    k = K(19.4); f_, h_ = ot(8, 2), ot(8, 5); [fx.bombe(f_ - .55 + .1 * i, pf(k, x, 690), pr(k, 250), HV, (.80, .80, .86), n=150, k=2.4, g=3.3, liv=1.9, hale=.75, I=1.2, falm=1.0, st=.6, kerne=False) for i, x in enumerate((230, 850))]; fx.figur(h_ - .14, pf(k, 540, 850), np.vstack([punkter(tommel_(), 300), fyldt(tommel_(), 260) * .96]), pr(k, 215), ROED, (1., .16, .06), liv=1.4); return fx.faerdig()
def E(t): k = Kam(*HA(t)); w = ot(7, 5); return tegn(t, E_fx(), k, 'havn', 'vand', ringe=[(0, 6, w - .25, 5.2, .30, .75, .55), (0, 6, w - .02, 5.2, .24, .75, .6)]).ud()
# ============================================================ 6. stjernen på køleren: stjerneskuddet går gennem sigtet
KH = 1300
@C1
def F_fx():
    fx = Fx(); k = Kam(0, .8, -2.3, KH); a, b, s, m = [ot(9, i) for i in (0, 1, 2, 4)]
    fx.komet(a - .08, a + .75, sinus(k, a - .08, a + .75, 200, 1230, 640, 80), HV, None, **BOELGE); fx.komet(b - .08, b + .72, sinus(k, b - .08, b + .72, 880, 1230, 640, 80, ph=3.1), ROED, None, **BOELGE); p0, p1 = pf(k, 1150, 640), pf(k, -90, 1190); fx.komet(s - .05, s + .62, lambda q: (lambda u: tuple(p0[i] + (p1[i] - p0[i]) * u for i in range(3)))((q - s + .05) / .67), HV, GUL, st=2., w=.05, I=2.4, liv=1.1, spred=.25, g=.3, hoved=18); fx.bombe(m - .04, pf(k, 540, 760), pr(k, 380), HV, ROED, n=260, k=3.4); return fx.faerdig()
@C1
def hjelm_():
    """kølerhjelmen fra det rigtige foto uden stjernen: 1080 x (1920 - KH)"""
    I = cv2.imread(f'{ROD}/foto/stjerne.jpg'); s = cv2.resize(I, (480, 270), interpolation=cv2.INTER_AREA); m = np.zeros((270, 480), np.uint8); cv2.ellipse(m, (238, 160), (62, 76), 0, 0, 360, 1, -1); s = cv2.inpaint(s, m, 9, cv2.INPAINT_TELEA)[92:]; s = cv2.GaussianBlur(cv2.resize(s, (1500, 1920 - KH + 60), interpolation=cv2.INTER_CUBIC), (0, 0), 3)[:, 210:1290]; C = lin(s)[..., ::-1]; return (C.mean(2, keepdims=True) * f32((.9, 1., 1.15)))[-(1920 - KH):]
def glimt(O, x, y, r, a, f=HV):
    """stjerneformet glimt i krom"""
    if a <= 0: return
    yy, xx = np.mgrid[0:H, 0:W].astype(f32); dx, dy = np.abs(xx - x), np.abs(yy - y); q = np.exp(-dx / (r * .55)) * np.exp(-(dy / 2.6) ** 2) + np.exp(-dy / (r * .55)) * np.exp(-(dx / 2.6) ** 2) + .6 * np.exp(-(dx ** 2 + dy ** 2) / (2 * (r * .05) ** 2)); O += (q * a)[..., None] * f32(f)
def F(t):
    k = Kam(0, .8, -2.3 + .25 * d_(t, 20.4, 24), KH); fx = F_fx(); m = ot(9, 4); L = lysene(fx.L, t); B = Billede(k, t, L); B.himmel('havn', sk=1.75)
    for t0, X, Y, Z, r, ta, i, dr in fx.S:
        a = t - t0
        if 0 < a < 2.6: B.roeg(X + dr * a, Y - .25 * a, Z, r * (.55 + .75 * ud(a / 1.4)), ta * min(1, a * 5) * (1 - a / 2.6), i, i + dr * a)
    B.roeg_ud(); B.gnister(fx.P); E = B.e(0, 1, 1); z = 1 + .05 * d_(t, 20.4, 24); R = cv2.GaussianBlur(B.R, (0, 0), 3.); R = cv2.resize(R, (W, H)); y0 = KH; yy = np.arange(H - y0, dtype=f32)[:, None]; xx = np.arange(W, dtype=f32)[None]; kant = y0 + 26 * ((xx - 540) / 540) ** 2; a = np.clip(yy + y0 - kant, 0, 1)[..., None]; my = np.minimum(H - 1, y0 + yy * 1.25 + 60 * ((xx - 540) / 540) ** 2).astype(f32); re = cv2.remap(R, np.repeat(540 + (xx - 540) * .92, H - y0, 0).astype(f32), my, cv2.INTER_LINEAR); re = re.reshape(H - y0, W, 3); fr = (.62 * np.exp(-yy / 260) + .16)[..., None]; B.O[y0:] = B.O[y0:] * (1 - a) + a * (hjelm_() * (E * .55 + .03) + re * fr)
    P = stjerne_(); g = math.exp(-3.2 * (t - m)) if t > m else 0; h_ = 700 * z; q = h_ / P.h; X = 540 - 146 * q + (145 - 146) * q; A = f32([[q, 0, 540 - 146 * q], [0, q, 1660 - (P.h - 26) * q]]); C, al, _ = P.M[0]; wa = lambda I: cv2.warpAffine(I, A, (W, H), flags=cv2.INTER_CUBIC); aa = np.clip(wa(al), 0, 1)[..., None]
    sk = cv2.GaussianBlur(cv2.warpAffine(al, f32([[q, 0, 540 - 146 * q], [0, -q * .35, 1650 + (P.h - 26) * q * .35]]), (W, H)), (0, 0), 6)[..., None]; B.O[:] = B.O * (1 - .5 * sk) + sk * E * .10; B.O[:] = B.O * (1 - aa) + aa * np.maximum(wa(C), 0) * (E * 1.15 + .11 + .5 * g); glimt(B.O, 540, 1660 - (P.h - 34) * q, 420, 2.6 * g); glimt(B.O, 540 + 170 * z, 1300, 240, 1.3 * g); return B.ud()
# ============================================================ 7. glasset: Baileys bliver skænket op
@C1
def G_fx(): fx = Fx(); k = Kam(0, .9, -2.4, 1180); a, b = ot(10, 0), ot(10, 3); fx.bombe(a - .1, pf(k, 260, 740), pr(k, 230), HV, None, n=150, k=3); fx.lys(a - .1, (-1.5, 3, -3), HV, .8, .9); fx.bombe(b - .05, pf(k, 740, 720), pr(k, 330), CREMEL, (1., .6, .28), n=230, k=3); fx.lys(b - .05, (1.5, 3, -3), (1., .84, .66), 1., .8); return fx.faerdig()
def G_(t):
    k = Kam(0, .9, -2.5 + .3 * d_(t, 23.8, 25.7), 1180); b = ot(10, 3); ud_ = blod((t - b + .34) / .22); hl = blod((t - 24.05) / .35); y = land(t, b + .05, 1.2, .2)
    def ting(B, m):
        E = B.e(0, .8, .4) * .42 + .11; P = glas_(); B.fodskygge(-.12, .5, .7, .2, .8) if 'spejl' in m else None
        if hl > .3 and ud_ < .4 and 'spejl' in m:
            x0, y0, _ = B.k.p(-.17, 1.89, .5); x1, y1, _ = B.k.p(-.17, 1.30, .5); w_ = 13 * min(1, (hl - .3) * 3); xx = np.arange(int(x0 - 20), int(x0 + 21)); sh = np.clip(w_ - np.abs(xx - x0), 0, 1); l_ = 1 - .55 * ((xx - x0) / max(w_, 1)) ** 2; ya, yb = int(y0), int(y0 + (y1 - y0) * kl((t - 24.25) / .12)); U = B.O[ya:yb, xx[0]:xx[-1] + 1]; U[:] = U * (1 - sh[None, :, None]) + (sh * l_)[None, :, None] * f32((.88, .62, .38)) * E * 1.3
        B.ting(P, -.10, .5, .92, E=E, fald=.15, rand=.7, **m)
        if hl > 0: B.ting(flaske_(), .20 + (1 - hl) * .7 + ud_ * .9, .48, .52, Y=2.02 + .15 * (1 - hl) + 1.3 * ud_, rot=-1.95 * hl, E=E, fald=0, rand=.8, midt=(.5, .32), **m) if ud_ < 1 else None
        if t > b - .16: B.ting(flaske_(), .72, .25, .60, Y=y, E=E * 1.1, fald=.1, rand=.8, **m)
    return tegn(t, G_fx(), k, 'havn', ting=ting, ringe=[(.72, .25, b + .05, 1.7, .14, .16, 2.)]).ud()
# ============================================================ 8. svejseren: grind, hver dag
@C1
def H_fx(): fx = Fx(); a = ot(11, 0) - .15; fx.regn(a, 27.6, (0, 0, 0), (0, .6, -.5), .75, 3.2, GUL, pr=950, w=.006, liv=.75, g=4.2, I=2.0, hale=.055); return fx.faerdig()
@C1
def _svejs(): return lin(cv2.imread(f'{ROD}/foto/svejs.jpg'))[..., ::-1]
def H_(t):
    z = 2.55 + .22 * d_(t, 25.5, 27.2); k = Kam(0, 0, -2.4, 1330); n = int(t * 30); r = np.random.default_rng(n // 2); s = slag(t, [ot(11, 2), ot(11, 5)], 3.5); fl = .55 + .30 * r.random() + 1.0 * s; I = _svejs(); A = f32([[z, 0, 540 - 632 * z], [0, z, 1330 - 347 * z]]); O = np.maximum(cv2.warpAffine(I, A, (W, H), flags=cv2.INTER_CUBIC), 0); g = O.mean(2, keepdims=True); O = (g * f32((.95, .99, 1.08)) * .82 + O * .18) * (.40 + .75 * fl); y0 = 1330 - 347 * z; O *= np.clip((np.arange(H, dtype=f32)[:, None, None] - y0) / 330, 0, 1) ** 1.5; B = Billede(k, t, np.zeros((0, 6), f32)); B.O[:] = O + .003; fx = H_fx(); A_ = fx.F[(fx.F[:, 0] < t)]
    if len(A_): _gnist_fri(B, A_, t)
    return B.ud()
def _gnist_fri(B, P, t): k = B.k; _gnist(B.O, P[np.abs(P[:, 1]) < 99] + f32([0, 0, 50.] + [0] * 18), t, k.x, k.y + 50, k.z, k.hor, k.F, 540., 1., 1.)
# ============================================================ 9. advarslen på kinesisk, og faremærkerne
@C1
def I_fx(): fx = Fx(); d = ot(12, 8); fx.regn(ot(12, 0) - .3, d, (0, 0, 0), (.6, .8, -.3), .6, 1.7, GUL, pr=520, w=.006, liv=.5, g=4., I=1.8, bane=lambda q: (-1.05 + 2.1 * (q - 27.1) / 1.7, 50.12 - .10 * math.sin(q * 4), 0)); return fx.faerdig()
def I_(t):
    d = ot(12, 8); u = (t - 27.1) / 1.7; k = Kam(0, 50, -2.4, 1500); z = .80 + .05 * u; v = -.05; P = label_(); C, a, _ = P.M[0]; co, si = math.cos(v) * z, math.sin(v) * z; A = f32([[co, -si, 540 - co * 750 + si * 900], [si, co, 1335 - si * 750 - co * 820]]); O = np.maximum(cv2.warpAffine(C, A, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE), 0); x, y, _ = k.p(-1.05 + 2.1 * u, 50.12 - .10 * math.sin(t * 4), 0); xx, yy = gitter(); r2 = (xx - x) ** 2 + (yy - y) ** 2; fl = .85 + .15 * math.sin(t * 57); q = (.055 + 1.9 * fl / (1 + r2 / 260 ** 2) * (1 - d_(t, d - .05, d + .1)))[..., None] * f32((1., .74, .46)); e = math.exp(-1.6 * max(0, t - d)) if t > d - .03 else 0; q += e * .55 * f32((1., .16, .12)); O = O * q; B = Billede(k, t, np.zeros((0, 6), f32)); B.O[:] = O; B.O[:] *= (.62 + .38 * stoej(W, H, 420, 21, 3))[..., None] ** .7; B.gnister(I_fx().F, spejl=False)
    if t > d - .12:
        s = 1 + 1.6 * (1 - d_(t, d - .12, d)) ** 2; P = fare_(); C, a, _ = P.M[0]; z = .78 * s * (1 + .03 * d_(t, d, d + .5)); A = f32([[z, 0, 540 - z * 650], [0, z, 1130 - z * 380]]); aa = cv2.warpAffine(a, A, (W, H), flags=cv2.INTER_AREA); sk = bloed(cv2.warpAffine(aa, f32([[1, 0, 10], [0, 1, 26 * s]]), (W, H)), 16 * s); B.O[:] *= (1 - .8 * sk)[..., None]; B.O[:] = B.O * (1 - aa[..., None]) + cv2.warpAffine(C, A, (W, H), flags=cv2.INTER_AREA) * aa[..., None] * (.62 + .5 * e)
    return B.ud()
# ============================================================ 10. dragten: NASAs eget foto fra månen, med fyrværkeri på den sorte himmel
@C1
def _maane(): I = lin(cv2.imread(f'{ROD}/foto/apollo16.jpg'))[..., ::-1]; g = (I.mean(2) > .012).astype(np.uint8); g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); k, L, S, _ = cv2.connectedComponentsWithStats(g); m = np.isin(L, [i for i in range(1, k) if S[i, 4] > 9000]).astype(f32); m[1000:] = 1; return I, cv2.GaussianBlur(m, (0, 0), 1.2)
@C1
def J_fx(): fx = Fx(); k = Kam(0, .8, -2.3, 1100); fx.bombe(ot(13, 0) - .1, pf(k, 220, 760), pr(k, 210), HV, None, n=150, k=3, roeg=0); fx.bombe(ot(13, 4), pf(k, 900, 720), pr(k, 180), HV, None, n=120, k=3, roeg=0); fx.bombe(ot(13, 7) - .05, pf(k, 520, 790), pr(k, 430), ROED, None, n=280, k=3.2, roeg=0); return fx.faerdig()
def J(t):
    u = d_(t, 29.1, 30.9); z = 1.12 + .16 * blod(u); I, m = _maane(); k = Kam(0, .8, -2.3, 1100); L = lysene(J_fx().L, t); B = Billede(k, t, L); A = f32([[z, 0, 575 - 1207 * z], [0, z, 1190 - 760 * z]]); wa = lambda I, bv: cv2.warpAffine(I, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=bv); a = wa(m, 0.)[..., None]; B.O[:] = f32((.002, .002, .004)) + cv2.resize(B.Q, (W, H)) * .012 + _stjerner()[..., None] * .5; B.gnister(J_fx().P, spejl=False); E = sum((l[3:6] for l in L), np.zeros(3, f32)); C = wa(I, 0); g = C.mean(2, keepdims=True); B.O[:] = B.O * (1 - a) + a * (C * .22 + (g * .7 + C * .3) * E * .22); return B.ud()
# ============================================================ 11. fragt: pakken får raketter på
@C1
def K_fx():
    fx = Fx(); k = Kam(0, .9, -2.5, 1180); a, v, f = ot(14, 0), ot(14, 2), ot(14, 5); fx.bombe(a - .1, pf(k, 240, 720), pr(k, 230), ROED, None, n=160, k=3); fx.bombe(f + .1, pf(k, 700, 700), pr(k, 300), HV, None, n=200, k=3)
    for s in (-1, 1): fx.regn(a, 32.7, (0, 0, 0), (0, -1., 0), .16, 4.2, GUL, pr=950, w=.008, liv=.42, g=1., I=2.2, hale=.05, bane=lambda q, s=s: (s * .83, .86 + _py(q), .42))
    [fx.lys(q, (s * .83, .4, .1), (1., .68, .34), .55, 9) for q in np.arange(a, 32.6, .09) for s in (-1, 1)]; [fx.S.append((q, s * .83, .15, .4, .8, .30, int(q * 7), s * .9)) for q in np.arange(a, 32.5, .16) for s in (-1, 1)]; return fx.faerdig()
def _py(t): v, f = ot(14, 2), ot(14, 5); return .06 * blod((t - v) / .3) * (1 + .4 * math.sin(t * 40)) + (7.5 * max(0, t - f + .10) ** 1.8 if t > f - .10 else 0)
def K(t):
    y = _py(t); k = Kam(0, .9, -2.6 + .3 * d_(t, 30.8, 32.5), 1180 + 60 * d_(t, 32, 32.5)); r = .012 * math.sin(t * 47) * (y > .01)
    def ting(B, m):
        E = B.e(0, .5, .3) * .95 + .07; B.fodskygge(0, .55, 1.4, .3, .8 * kl(1 - y)) if 'spejl' in m else None
        for s in (-1, 1): B.ting(raket_(), s * .83 + .05, .45, .26, Y=y - .62 + .02, E=E * 1.3, fald=.2, rand=.5, **m) if y > .6 else B.ting(raket_(), s * .83 + .05, .45, .26, Y=y + .02, E=E * 1.3, fald=.2, rand=.5, **m)
        B.ting(pakke_(), 0, .4, 1.42, Y=y + .10, rot=r, E=E, fald=.3, rand=.5, **m)
    return tegn(t, K_fx(), k, ting=ting).ud()
# ============================================================ 12. stakken: penge, magt, respekt
@C1
def L_fx():
    fx = Fx(); k = Kam(0, 1., -2.6, 1170); a, s, p, g, r = ot(15, 0), ot(15, 5), ot(16, 3), ot(16, 4), ot(16, 5); fx.bombe(a - .05, pf(k, 260, 700), pr(k, 220), HV, None, n=150, k=3); fx.bombe(s - .05, pf(k, 800, 720), pr(k, 240), ROED, None, n=160, k=3); fx.bombe(p - .03, (0, 1.2, 2.), 1.4, HV, GUL, n=140, k=3.5, w=.008, st=.12, roeg=.4); fx.lys(p - .03, (0, 2.5, -1.5), HV, 1.6, 2); fx.figur(g - .08, pf(k, 540, 1010, .2), punkter(krone_(), 260), .38, HV, (1., .86, .62), liv=1.15, k=8, w=.007, foran=True, st=.02)
    for i in range(7): t0 = r - .16 + .012 * i; fx.komet(t0, t0 + .40, lambda q, i=i, t0=t0: (lambda u: ((i - 3) * 1.55, 1 + 8.8 * (1 - (1 - u) ** 1.7), 14.))((q - t0) / .40), ROED, None, liv=.6, spred=.2, w=.035, I=1.6, sd=i * 5, st=.5)
    return fx.faerdig()
@C1
def _flyv(): r = np.random.default_rng(12); return [(r.uniform(-1, 1), r.uniform(.05, .82), r.uniform(-.7, 1.), r.uniform(-3, 3), int(r.integers(10)), r.uniform(-1, 1), (1000, 1000, 500, 200)[r.integers(4)]) for _ in range(30)]
def L_(t):
    a, s, p = ot(15, 3) - .15, ot(15, 5), ot(16, 3); k = Kam(.0, 1.0, -2.75 + .35 * d_(t, 32.4, 35.4), 1170); n = int(2 + 24 * kl((t - a) / (s + .1 - a))); hop = .03 * math.exp(-9 * ((t - a) % .1)) if a < t < s + .1 else 0
    def ting(B, m):
        E = B.e(0, .5, .3) * .8 + .08; B.fodskygge(0, .6, 1.8, .35, .8) if 'spejl' in m else None; P = stak_(n); B.ting(P, 0, .35, 1.75, Y=hop, E=E, fald=.1, rand=.2, **m)
        if a - .2 < t < s + .1:
            for i in range(3): u = ((t - a) / .1 + i / 3) % 1; B.ting(seddel_(int(t * 14 + i * 3) % 10), .12 * math.sin(i * 9 + t * 20), .35, 1.05, Y=.35 + n * .018 + 1.5 * (1 - u), rot=.5 * math.sin(i * 5 + int(t * 10)) * (1 - u), E=E, fald=0, midt=(.5, .5), **m)
        d = t - p
        if d > 0:
            for vx, vy, vz, ro, i, v0, val in _flyv(): q = (1 - math.exp(-2.2 * d)) / 2.2; Z = .5 + vz * 2.0 * q; B.ting(seddel_((i + int(t * 13)) % 10, val), vx * 5.4 * q, Z, .62, Y=.6 + vy * 5.2 * q - 1.6 * d * d, rot=v0 + ro * d, E=E * 1.15, fald=0, midt=(.5, .5), **m)
    return tegn(t, L_fx(), k, ting=ting).ud()
# ============================================================ 13. hækken: på post med kikkert
@C1
def kikkert_():
    w, h = 460, 230; S, c = _sk(w, h)
    for x in (120, 340):
        c.drawCircle(x, 118, 104, P_(0xFF050506)); c.drawCircle(x, 118, 100, P_(0xFF8A8A90, Style=skia.Paint.kStroke_Style, StrokeWidth=5)); c.drawCircle(x, 118, 80, P_(0xFF101014)); c.drawCircle(x, 118, 74, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x - 14, 98), 92, [0xFFFF4A52, 0xFF8A0C18, 0xFF12060A], [0, .55, 1])))
    c.drawRect(skia.Rect.MakeXYWH(205, 84, 50, 60), P_(0xFF08080A)); return _pl(S)
@C1
def M_fx(): fx = Fx(); k = Kam(0, .9, -2.4, 1180); a, h = ot(17, 0), ot(17, 5); fx.bombe(a - .02, pf(k, 250, 740), pr(k, 230), HV, None, n=160, k=3); fx.bombe(h - .06, pf(k, 620, 780), pr(k, 380), ROED, None, n=270, k=3.); return fx.faerdig()
def M(t):
    h = ot(17, 5); k = Kam(.35 * d_(t, 35.3, 37.4) - .15, .9, -2.5 + .3 * d_(t, 35.3, 37.4), 1180); op = blod((t - h + .18) / .16)
    def ting(B, m):
        E = B.e(0, 1, 1.4); B.ting(haek_(), .3, 1.5, 5.6, Y=-.78, E=E * .95 + .075, fald=.55, rand=0., **m)
        if op > 0 and 'spejl' in m:
            Y = .46 + .40 * op; B.ting(kikkert_(), .12, 1.2, .82, Y=Y, E=(1, 1, 1), fald=0, **m); g = math.exp(-2.2 * max(0, t - h)) * (t > h - .06)
            for dx in (-.20, .20): x, y, _ = k.p(.12 + dx - .03, Y + .24, 1.2); glimt(B.O, x, y, 90 + 160 * g, .5 + 1.6 * g, (1., .35, .28))
        if 'spejl' in m: B.ting(haek_(), .9, 1.1, 6.0, Y=-1.12, E=E * .9 + .085, fald=.55, rand=0., **m)                    # den forreste række er der hele tiden, så hækken går helt ud af billedet
    return tegn(t, M_fx(), k, ting=ting, jord='asfalt').ud()
# ============================================================ 14. panser: blåt blink, og så er alt væk
@C1
def N_fx():
    fx = Fx(); a, w = ot(18, 1), ot(18, 5); r = np.random.default_rng(2); [fx.S.append((w - .04, x + r.normal(0, .2), .3 + r.normal(0, .12), z + r.normal(0, .1), .85, .75, i, r.uniform(-.4, .4))) for i, (x, z) in enumerate([(x, z) for x in (-1.15, 0, 1.15) for z in (.1, .2, 1.3)])]; fx.lys(w - .04, (0, 1.4, 1), HV, 1.3, 7); return fx.faerdig()
@C1
def blink_(): S, c = _sk(400, 60); [c.drawRoundRect(skia.Rect.MakeXYWH(x, 8, 168, 44), 14, 14, P_(0xFFFFFFFF)) for x in (10, 222)]; q = _rgba(S); return Plade(q[..., :3] * 0, q[..., 3], lyser=q[..., :3])
def N(t):
    a, w = ot(18, 0), ot(18, 5); k = Kam(0, .95, -2.7 + .2 * d_(t, 37.2, 38.9), 1170); u = blod((t - a + .1) / (w - a + .1)); Z = 13 - 8.4 * u; X = 1.9 - 1.55 * u; p = t * 2 * math.pi * 1.18; b1, b2 = max(0, math.sin(p)) ** .6, max(0, -math.sin(p)) ** .6; kr = (.35 + .65 * u)
    L = [(X - .4, 1.7, Z - .4, .15 * b1 * kr * 3, .40 * b1 * kr * 3, 2.4 * b1 * kr * 3), (X + .4, 1.7, Z - .4, .15 * b2 * kr * 3, .40 * b2 * kr * 3, 2.4 * b2 * kr * 3), (X, .5, Z - 1., .7 * kr, .66 * kr, .55 * kr)]
    def ting(B, m):
        B.fodskygge(X, Z, 2.4, .5, .8) if 'spejl' in m else None; B.ting(bil_(0., 'POLITI'), X, Z, 2.4, E=B.e(X, 1, Z) * .10 + .02, fald=.3, rand=.5, glo=2.2, **m); bl = blink_(); C, al, ly = bl.M[0]
        for s, b in ((-1, b1), (1, b2)): B.ting(Plade(C[:, :200] if s < 0 else C[:, 200:], al[:, :200] if s < 0 else al[:, 200:], lyser=(ly[:, :200] if s < 0 else ly[:, 200:]) * f32((.25, .7, 4.)) * (.08 + 1.5 * b)), X + s * .30, Z + .02, .55, Y=1.86, E=(0, 0, 0), fald=0, **m)
        if 'spejl' in m:
            for s in (-1, 1): x, y, q = k.p(X + s * .98, .98, Z - .05); glimt(B.O, x, y, 1.1 * q, 1.4 * kr)
        if t < w:
            E = B.e(0, .5, -.5, bag=.8)
            for x, z in ((-1.15, 1.2), (0, 1.2), (1.15, 1.2), (-1.15, 0), (0, 0), (1.15, 0)): B.fodskygge(x, z + .15, 1.02, .3, .7) if 'spejl' in m else None; boks(B, m, x, z, 1., E=E * .55, foran=.5)
    B = tegn(t, N_fx(), k, ting=ting, L=L, vin=.6)
    if t > w - .05:
        for t0, X_, Y, Z_, r, ta, i, dr in N_fx().S: aa = t - t0; B.roeg(X_ + dr * aa, Y + .5 * aa, Z_, r * (.7 + 1.1 * ud(aa / .8)), ta * min(1, aa * 16) * max(0, 1 - aa / 1.1), i, i + dr * aa)
        B.roeg_ud(.5, 3.)
    return B.ud()
# ============================================================ 15. stafetten: gnisten løber fra batteri til batteri
OB = [(-.95, 2.4), (.95, 4.9), (-.95, 7.4), (.95, 9.9), (-.95, 12.4), (.95, 14.9)]
_oz = kf((38.6, 0), (39.0, 1.2), (39.58, 4.9), (40.3, 10.4), (41.0, 15.))
def _gz(t): return _oz(t)[0] + 1.6
def _ot(z): lo, hi = 38., 42.; [((lo := (lo + hi) / 2) if _gz((lo + hi) / 2) < z else (hi := (lo + hi) / 2)) for _ in range(30)]; return lo
_gx = lambda z: .55 * math.sin(z * 1.257 + 1.57 + 3.14)
@C1
def O_fx():
    fx = Fx(); fx.regn(38.6, 41., (0, 0, 0), (0, 1., -.6), .5, 1.6, GUL, pr=1100, w=.009, liv=.45, g=3.5, I=2.2, hale=.04, bane=lambda q: (_gx(_gz(q)), .04, _gz(q)))
    for i, (x, z) in enumerate(OB): t0 = _ot(z - .1); f = ROED if i % 2 else HV; fx.komet(t0, t0 + .5, lambda q, x=x, z=z, t0=t0: (x + (q - t0) * -.6 * np.sign(x), .3 + 7. * (1 - (1 - (q - t0) / .5) ** 1.6), z + .2), f, None, liv=.7, spred=.2, w=.028, I=1.6, sd=i * 7, st=1.); fx.bombe(t0 + .42, (x * 3.2, 5.6, z + 17), 3.2, f, None, n=150, k=3, st=.6)
    return fx.faerdig()
def O(t):
    z = _oz(t)[0]; k = Kam(.25 * _gx(z), .78, z - 2.3, 1130); g = _gz(t); fl = .8 + .2 * math.sin(t * 67)
    def lunte(B):
        q = np.array([k.p(_gx(v), .015, v)[:2] for v in np.linspace(max(g, k.z + .5), g + 9, 90)]); M_ = np.zeros((H, W), np.uint8); cv2.polylines(M_, [np.round(q * 8).astype(np.int32)], False, 255, 5, cv2.LINE_AA, 3); m = (M_.astype(f32) / 255)[..., None]; B.O[:] = B.O * (1 - m) + m * f32((.10, .22, .10)) * (.5 + B.e(0, .1, g) * .5)
        q = np.array([k.p(_gx(v), .012, v)[:2] for v in np.linspace(max(k.z + .6, g - 4), g, 60)]); M_ = np.zeros((H, W), np.uint8); cv2.polylines(M_, [np.round(q * 8).astype(np.int32)], False, 255, 7, cv2.LINE_AA, 3); B.O[:] *= 1 - .6 * (M_.astype(f32) / 255)[..., None]
    def ting(B, m):
        for x, z_ in sorted(OB, key=lambda q: -q[1]):
            if .35 < z_ - k.z < 15: t0 = _ot(z_ - .1); mu = math.exp(-6 * (t - t0)) if t > t0 else 0; B.fodskygge(x, z_ + .15, 1.02, .3, .75) if 'spejl' in m else None; boks(B, m, x, z_, 1., mund=2.4 * mu, foran=.5, halv=1 if z_ - k.z < 2.6 else 2, blur=max(0, 1.3 - (z_ - k.z)) * 14 if z_ - k.z < 1.3 else 0)
    return tegn(t, O_fx(), k, ting=ting, L=[(_gx(g), .10, g, .85 * fl, .5 * fl, .22 * fl)], mellem=lunte).ud()
# ============================================================ 16. bølger, flåden, Navy
Q_K = kf((40.6, 0, 1.0, -3.0, 1150), (41.8, 0, .8, -2.8, 1120), (42.6, 0, 1.1, -3.1, 1130), (44.2, .5, 1.1, -2.5, 1130))
@C1
def P_fx():
    fx = Fx(); k = Kam(*Q_K(41.4)); b, w, f, n = ot(20, 1), ot(20, 2), ot(21, 2), ot(21, 4); fx.bombe(b - .04, (0, .6, 9), 2.6, HV, None, n=170, k=4, st=.9, liv=1.0); fx.lys(b - .04, (0, 4, 5), HV, 2, 2.4); fx.komet(w - .08, w + .6, sinus(k, w - .08, w + .6, 540, 1080, 620, 110, n=2.6), ROED, None, **BOELGE); k = Kam(*Q_K(43)); fx.bombe(f - .06, pf(k, 300, 720, 22), pr(k, 300, 22), HV, None, n=220, k=3); [fx.komet(n - .30 + .03 * i, n + .14 + .03 * i, lambda q, i=i, t0=n - .30 + .03 * i: (lambda u: (-3.6 + i * 1.45, 1.5 + 6.5 * (1 - (1 - u) ** 1.7), 11.))((q - t0) / .44), ROED, None, liv=.6, spred=.2, w=.032, I=1.6, sd=i * 9, st=.5) for i in range(6)]; fx.bombe(n + .02, pf(k, 720, 720, 22), pr(k, 360, 22), ROED, None, n=250, k=3); return fx.faerdig()
def P(t):
    k = Kam(*Q_K(t)); b, f = ot(20, 1), ot(21, 2); u = ud((t - f + .75) / .85)
    def ting(B, m):
        for x, z, br, d, ve in ((6.6, 24, 6.4, .10, True), (-5.4, 19, 6.2, .05, False), (.35, 9.5, 5.6, 0, False)):
            v = ud((t - f + .75 - d) / .85)
            if v > 0: E = B.e(x, 3, z); B.ting(skib_(), x + (11 if not ve else -13) * (1 - v), z, br, Y=-.10 + .05 * math.sin(t * 2.6 + z), rot=.012 * math.sin(t * 2.1 + z), E=E * 1.1 + .075, fald=.2, rand=2.2, vend=ve, **m)
    return tegn(t, P_fx(), k, 'havn', 'vand', ting=ting, ringe=[(0, 9, b - .04, 6.5, .62, .8, .45), (0, 9, b + .16, 6.5, .5, .8, .45), (0, 9, b + .36, 6.5, .4, .8, .45)]).ud()
# ============================================================ 17. "er det mig?" et spørgsmålstegn og en fuser
@C1
def Q_fx(): fx = Fx(); k = HK(45, 44, 45.8); a, m, y = ot(22, 0), ot(22, 4), ot(22, 5); [fx.figur(t0, pf(k, x, yy), punkter('?', 100), pr(k, r), HV, (.8, .85, 1.), liv=1.2, st=.5) for t0, x, yy, r in ((a - .1, 210, 850, 95), (ot(22, 2), 880, 830, 95))]; fx.figur(m - .14, pf(k, 540, 870), punkter('?', 260), pr(k, 200), ROED, (1., .2, .08), liv=1.1); fx.komet(y - .20, y + .16, lambda q: (lambda u: (.75 + .3 * u, .3 + 3.4 * (1 - (1 - u) ** 2), 5.))((q - y + .20) / .36), GUL, None, liv=.5, spred=.2, w=.010, I=1.3, hoved=4, st=.3); fx.regn(y + .16, y + .24, (1.05, 3.7, 5), (0, .2, 0), .8, 1.2, GUL, pr=400, liv=.4, foran=False); [fx.S.append((y + .12 + .02 * i, 1.05, 3.7 + .1 * i, 5, .8, .5, i, .3)) for i in range(4)]; return fx.faerdig()
def Q(t): k = HK(t, 44, 45.8); y = ot(22, 5); return tegn(t, Q_fx(), k, ting=lambda B, m: boks(B, m, 0, -.35, .8, mund=1.2 * slag(t, [y - .2], 8)), L=[(0, .5, -1.4, .10, .09, .09)]).ud()
# ============================================================ 18. date me: matchet på mobilen og hjertet på himlen
@C1
def R_fx(): fx = Fx(); k = Kam(0, .9, -2.4, 1180); d, m = ot(23, 1), ot(23, 5); fx.bombe(d - .05, pf(k, 230, 720), pr(k, 230), HV, None, n=160, k=3); fx.bombe(ot(23, 2) + .1, pf(k, 860, 740), pr(k, 210), HV, None, n=140, k=3); fx.figur(m - .10, pf(k, 540, 1080, .1), punkter(hjerte_(), 330), pr(k, 425, .1), ROED, (1., .12, .08), liv=1.4, st=.02, k=7, w=.009, foran=True, I=2.8); fx.lys(m - .10, (0, 6, 14), ROED, 7, 1.2); fx.bombe(m - .02, pf(k, 540, 720), pr(k, 330), ROED, None, n=170, k=3, st=.5); return fx.faerdig()
def R(t):
    k = Kam(0, .9, -2.55 + .3 * d_(t, 45.7, 47.7), 1180); d, m = ot(23, 1), ot(23, 5); n = (t > d - .05) + (t > m - .05); r = .02 * math.sin(t * 70) * max(math.exp(-7 * (t - d)) if t > d else 0, math.exp(-7 * (t - m)) if t > m else 0)
    def ting(B, q): B.fodskygge(0, .55, 1.05, .15, .8) if 'spejl' in q else None; B.ting(mobil_(n), 0, .5, .98, rot=r, E=B.e(0, 1, .4) * .8 + .05, fald=.1, rand=1.2, glo=1. + .5 * slag(t, [d, m], 5), **q)
    return tegn(t, R_fx(), k, ting=ting, L=[(0, 1., .2, .10, .10, .12)]).ud()
# ============================================================ 19. slah: pistolen er kun gnister på himlen, og den skyder et stjerneskud
@C1
def S_fx(): fx = Fx(); k = HK(48.5, 47.6, 49.4); a, l = ot(24, 2), ot(24, 5); Z = 16; fx.figur(a - .14, pf(k, 420, 830), punkter(pistol_(), 300), pr(k, 185), HV, (.8, .85, 1.), liv=1.35, k=7); p0, p1 = pf(k, 735, 690), pf(k, 1010, 640); fx.regn(l - .20, l - .12, p0, (1, .1, 0), .30, 9., HV, pr=1800, w=.03, liv=.4, g=1., foran=False); fx.komet(l - .20, l + .02, lambda q: tuple(p0[i] + (p1[i] - p0[i]) * (q - l + .2) / .22 for i in range(3)), ROED, None, w=.05, liv=.6, hoved=16); fx.bombe(l + .02, pf(k, 800, 680), pr(k, 380), ROED, None, n=270, k=3.4); fx.bombe(ot(24, 0) - .1, pf(k, 200, 700), pr(k, 170), ROED, None, n=120, k=3, st=.6); return fx.faerdig()
def S(t): k = HK(t, 47.6, 49.4); return tegn(t, S_fx(), k, ting=lambda B, m: boks(B, m, 0, -.35, .8, mund=1.2 * slag(t, [ot(24, 2) - .3], 8))).ud()
# ============================================================ 20. mangler du en? køb en
@C1
def T_fx(): fx = Fx(); k = Kam(0, .95, -3.2, 1160); a, b = ot(25, 0), ot(25, 4); fx.bombe(a - .1, pf(k, 280, 720), pr(k, 220), HV, None, n=150, k=3); fx.lys(a - .1, (0, 3, -3), HV, 2.6, .8); fx.bombe(b - .02, pf(k, 640, 700), pr(k, 360), ROED, None, n=250, k=3); fx.lys(b - .02, (0, 3, -3), HV, 3., .9); return fx.faerdig()
def T_(t):
    k = Kam(0, .95, -3.4 + .35 * d_(t, 49.3, 51.), 1160); b = ot(25, 4); y = land(t, b, 2.6, .17); vv = blod((t - ot(25, 3) + .05) / .15)
    def ting(B, m):
        E = B.e(0, .6, -.2, bag=.6); [((B.fodskygge(x, .15, 1.02, .3, .75) if 'spejl' in m else None), boks(B, m, x, 0, 1., E=E * .8 + .04, foran=.55)) for x in (-1.13, 1.13)]
        if vv < 1: B.ting(udsolgt_(), 0, .05, .92, Y=.05 + 1.6 * vv, rot=-.05 - .8 * vv, op=1 - vv, E=E * .75 + .05, fald=.1, **m)
        if t > b - .3: q = ud((t - b + .3) / .28); B.ting(prisskilt_(), 0, .75, 1.02, Y=.66 * q - .4 * (1 - q) + .05, E=E * .72 + .05, fald=.05, **m)
        if y < 3: B.fodskygge(0, .15, 1.02, .3, .75 * kl(1 - y)) if 'spejl' in m else None; boks(B, m, 0, 0, 1., Y=y, E=E * .8 + .04, foran=.55, halv=1)
    return tegn(t, T_fx(), k, ting=ting, ringe=[(0, .1, b, 1.7, .16, .16, 2.)]).ud()
# ============================================================ 21. blokken får fjerpragt, og de tre sidste kasser: LIKE, FØLG, SKRIV
@C1
def blok_(): I = lin(cv2.imread(f'{ROD}/foto/blok.jpg'))[..., ::-1]; I = I[:, 40:930]; h, w = I.shape[:2]; g = I.mean(2); r = np.random.default_rng(9); m = np.zeros((h, w), f32); C = g[..., None] * .75 + I * .25; mo = (cv2.GaussianBlur(g, (0, 0), 1.2) < .20).astype(f32); [cv2.rectangle(m, (int(x) - 26, int(y) - 22), (int(x) + 26, int(y) + 22), float(r.uniform(.4, 1.3)), -1) for x, y in zip(r.uniform(30, w - 30, 46), r.uniform(20, h - 60, 46))]; return Plade(C * .75, np.ones((h, w), f32), lyser=(m * cv2.GaussianBlur(mo, (0, 0), 1.5))[..., None] * f32((1.25, .92, .52)))
UK = (0, .60, -2.66, 1190); LFS = (ot(26, 0) - .10, ot(26, 0) + .34, ot(26, 3) - .02)
@C1
def U_fx():
    fx = Fx(); k = Kam(*UK); b, h, s = ot(26, 2), ot(26, 5), ot(27, 0); fx.bombe(b - .3, pf(k, 230, 720), pr(k, 200), HV, None, n=140, k=3); tag = pf(k, 540, 748, 11); n = 17
    for i in range(n): v = math.radians(8 + 164 * i / (n - 1)); l = pr(k, 360 if i % 2 else 290, 11); t0 = h - .16 + abs(i - 8) * .012; fx.komet(t0, t0 + .30, lambda q, v=v, l=l, t0=t0: (lambda u: (tag[0] + math.cos(v) * l * u, tag[1] + math.sin(v) * l * u, 11.))(1 - (1 - (q - t0) / .30) ** 2), ROED if i % 2 else HV, None, liv=1.15, spred=.10, g=.25, w=.040, I=1.5, sd=i * 3, st=.5)
    p0, p1 = pf(k, 1130, 600), pf(k, -60, 980); fx.komet(s - .05, s + .60, lambda q: (lambda u: tuple(p0[i] + (p1[i] - p0[i]) * u for i in range(3)))((q - s + .05) / .65), HV, GUL, st=2., w=.05, I=2.4, liv=1.1, spred=.25, g=.3, hoved=18)
    for i, q in enumerate((ot(27, 1), ot(27, 2), ot(27, 3))): x = (-.60, 0, .60)[i]; fx.komet(q - .12, q + .26, lambda c, x=x, q=q: (lambda u: (x * (1 + 1.4 * u), .28 + 5.6 * (1 - (1 - u) ** 1.6), .2 + 7 * u))((c - q + .12) / .38), (ROED, HV, ROED)[i], None, liv=.6, spred=.2, w=.024, I=1.6, st=.8, sd=i); fx.bombe(q + .24, pf(k, (230, 540, 850)[i], 740), pr(k, 250), (ROED, HV, ROED)[i], None, n=180, k=3, st=.8)
    return fx.faerdig()
def U(t):
    k = Kam(UK[0], UK[1], UK[2] + .30 * blod(d_(t, 51, 53.9)), UK[3]); fx = U_fx(); s = [t_ - .12 for t_ in (ot(27, 1), ot(27, 2), ot(27, 3))]
    def ting(B, m):
        E = B.e(0, 6, 10); B.ting(blok_(), 0, 11., 3.55, E=E * .42 + .06, fald=.3, glo=.9, **m)
        for i, (n, x) in enumerate(zip(('like', 'folg', 'skriv'), (-.60, 0, .60))):
            y = land(t, LFS[i], 2.2, .15); mu = math.exp(-7 * (t - s[i])) if t > s[i] else 0
            if y < 3: B.fodskygge(x, .1, .57, .18, .75 * kl(1 - y)) if 'spejl' in m else None; boks(B, m, x, 0, .56, n, 1, Y=y, E=B.e(x, .4, -.4, bag=.8) * .9 + .22, mund=1.6 * mu, foran=.62)
    return tegn(t, fx, k, ting=ting, sk=1.9, fac=.55, vin=.55, L=[(0, 1.6, -2., .34, .32, .30)], ringe=[(x, .0, q, 1.6, .12, .14, 2.) for x, q in zip((-.6, 0, .6), LFS)]).ud()
# ============================================================ rækkefølgen, og røgen imellem
STED = [(6.95, A), (10.33, B), (12.05, C), (13.62, D), (20.42, E), (23.90, F), (25.55, G_), (27.12, H_), (29.12, I_), (30.72, J), (32.42, K), (35.40, L_), (37.33, M), (38.83, N), (40.72, O), (44.10, P), (45.76, Q), (47.68, R), (49.34, S), (50.96, T_), (T - .19, U)]; VB = .34
RYST = [(ot(0, 5), 9), (ot(0, 6), 12), (ot(2, 2), 12), (ot(2, 5), 9), (ot(3, 4), 10), (ot(4, 3), 13), (ot(5, 5) + .36, 9), (ot(6, 6), 9), (ot(8, 5), 9), (ot(9, 4), 10), (ot(10, 3), 12), (ot(11, 5), 9), (ot(12, 8), 18), (ot(13, 7), 8), (ot(14, 5), 13), (ot(15, 5), 8), (ot(16, 3), 9), (ot(16, 4), 9), (ot(16, 5), 13), (ot(17, 5), 10), (ot(18, 5), 13), (ot(20, 1), 16), (ot(21, 4), 11), (ot(23, 5), 9), (ot(24, 5), 14), (ot(25, 4), 15), (ot(26, 5), 10), *[(q, 9) for q in LFS]]
def ryst(t):
    x = y = 0.
    for a, s in RYST:
        d = t - a
        if 0 <= d < .5: q = s * math.exp(-10 * d); x += q * math.sin(d * 71 + a); y += q * math.cos(d * 63 + a * 2)
    return x, y
@C1
def _sluse(): x, y = gitter(W // 2, H // 2); r = np.hypot((x - 270) / 270, (y - 540) / 540); return r * .52 + (stoej(W // 2, H // 2, 210, 31, 5) - .5) * .85, stoej(W // 2, H // 2, 120, 33, 5)
def zoom(O, z, cy=1080):
    if z == 1: return O
    return cv2.warpAffine(O, f32([[z, 0, 540 - 540 * z], [0, z, cy - cy * z]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def billedet(t):
    i = next((j for j, (b, _) in enumerate(STED) if t < b), None)
    if i is None: i = 0; t0 = t - T
    else: t0 = t
    n = len(STED); a_ = STED[i - 1][0] - (T if i == 0 else 0); b_ = STED[i][0]; O = STED[i][1](t0) if t0 >= a_ else None; k = None
    if t0 > b_ - VB / 2: k = (t0 - b_ + VB / 2) / VB; j = (i + 1) % n; A_, B_ = O, STED[j][1](t0 - (T if j == 0 else 0))
    elif t0 < a_ + VB / 2: k = (t0 - a_ + VB / 2) / VB; j = (i - 1) % n; A_, B_ = STED[j][1](t0 + (T if i == 0 else 0)), O
    if k is not None:
        A_ = zoom(A_, 1 + .75 * k ** 1.6); q = .10 * k
        for f in (.5, .25): A_ = .5 * (A_ + zoom(A_, 1 + q * f))
        B_ = zoom(B_, 1 + .22 * (1 - k) ** 2); m, s = _sluse(); u = -.55 + 1.75 * blod(k); a = np.clip((u - m) / .16 + .5, 0, 1); rk = np.exp(-((u - m) / .20) ** 2) * (.35 + .65 * s); a = cv2.resize(a.astype(f32), (W, H))[..., None]; rk = cv2.resize(rk.astype(f32), (W, H))[..., None]; far = np.maximum(cv2.resize(cv2.resize(A_, (6, 10), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_CUBIC), 0); O = A_ * (1 - a) + B_ * a; O = O * (1 - .72 * rk) + rk * (.055 + far * 1.1)
    x, y = ryst(t % T); return cv2.warpAffine(O, f32([[1.012, 0, x - 6.5], [0, 1.012, y - 11.5]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
exec(open(HER + '/tekst.py').read())
_yy = np.arange(H, dtype=f32)[:, None]
def ramme(t):
    t = t % T; I = np.maximum(billedet(t), 0); m = float((I[190:600:9, 60:-60:9] @ f32((.3, .59, .11))).mean()); q = min(1., max(.20, .062 / max(m, .01))); s = np.clip((_yy - 540) / 330, 0, 1); s = s * s * (3 - 2 * s); I = I * (q + (1 - q) * s)[..., None]          # den øverste tredjedel er mørkere, så ordene kan læses
    I = fremkald(I, t, eks=1.35, gloed=.11, graense=.65, korn=.026, vig=.55, tone=((.0, .002, .006), (.004, .0, -.004)))
    if ot(0, 5) - .42 < t < ot(0, 6) + .10: I = marker(I, t)
    I = taeller(I, t); I = skrift(I, LINJER, t, skygge=.85, falm=.07); I = maerkat(I, 'POV: 32 skud, og alle rammer teksten', t, y=1092); return vandmaerke(I)
def billede(n): return (np.clip(ramme(n / FPS), 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else ''
    if m == 'stills': [gem(ramme(float(a)), f'{sys.argv[2]}/s_{float(a):06.2f}.png') for a in sys.argv[3:]]
    elif m == 'stil': [cv2.imwrite(f'{sys.argv[2]}{int(a):04d}.png', cv2.resize(billede(int(a)), (270, 480), interpolation=cv2.INTER_AREA)) for a in sys.argv[3:]]
    elif m == 'del':
        a, b, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(billede(i).tobytes())
        p.stdin.close(); p.wait()

"""ABG (Quando Rondo): ét opslag på en mur om natten. Alt sker med papir. t = sekunder i sangen.
python3 film.py stills mappe t1 t2 ... | ark ud.jpg [a b trin] | del a b navn | klip mappe"""
from motiv import *
from ord import *
import time
V = None
CX = 540
def _lapper(F, N):
    """rester af gamle opslag: revne hjørner med hæfteklammer i"""
    r = np.random.default_rng(4); X, Y = gitter(); lu = F.mean(2, keepdims=True); F = (.30 * F + .70 * lu) * f32((.80, .98, 1.24)); F = F * .42 + .58 * bloed(F, 60); N = N * f32((.62, .62, 1.)); N /= np.linalg.norm(N, axis=2, keepdims=True)          # roligere og koldere træ: papiret skal vinde
    for (x, y, b, h, rot, c, s) in ((-34, 1560, 210, 190, 12, (.24, .24, .23), 1), (1066, 470, 170, 200, -9, (.22, .21, .20), 2), (990, 1780, 300, 240, 8, (.26, .25, .24), 4), (1066, 1240, 150, 140, 17, (.36, .37, .06), 5)):
        a = math.radians(rot); u = (X - x) * math.cos(a) + (Y - y) * math.sin(a); v = -(X - x) * math.sin(a) + (Y - y) * math.cos(a); f1 = np.interp(u, np.linspace(-b, b, 400), flosset(400, s, 26, 2.)); f2 = np.interp(v, np.linspace(-h, h, 400), flosset(400, s + 20, 22, 2.)); m = np.clip(np.minimum(np.minimum(b / 2 + f2 - u, u + b / 2), np.minimum(h / 2 + f1 + .25 * u - v, v + h / 2)) / 1.6, 0, 1).astype(f32)
        sk = np.clip(bloed(cv2.warpAffine(m, f32([[1, 0, 5], [0, 1, 9]]), (W, H)), 5), 0, 1); F *= (1 - .55 * sk * (1 - m))[..., None]; g = .30 + .16 * stoej(W, H, 40, s, 4); kant = np.clip(1 - np.abs(m - .5) * 2, 0, 1); F = F * (1 - m[..., None]) + (f32(c) * g[..., None] * (1 + .5 * kant[..., None])) * m[..., None]; N = N * (1 - .86 * m[..., None]) + f32((0, 0, .86)) * m[..., None]
    for i in range(15):          # gamle hæfteklammer
        x, y, a = r.uniform(30, W - 30), r.uniform(30, H - 30), r.uniform(-.6, .6); p = (int(x - 13 * math.cos(a)), int(y - 13 * math.sin(a))); q = (int(x + 13 * math.cos(a)), int(y + 13 * math.sin(a))); G = np.zeros((H, W), f32) if i == 0 else G; cv2.line(G, p, q, 1., 3, cv2.LINE_AA)
    sk = cv2.warpAffine(G, f32([[1, 0, 2], [0, 1, 4]]), (W, H)); F *= (1 - .6 * bloed(sk, 1.2))[..., None]; return F * (1 - G[..., None]) + f32((.20, .19, .18)) * G[..., None], N
def vaeg():
    global V
    if V is None: V = Vaeg('blue_painted_planks', 1.0, _lapper, dy=.02, moerk=.29, ver='f')
    return V
# ---------------------------------------------------------------- hjælpere
def slaa(t, a, T, x, y, w, h, rot=0., f=1, fra=0., seed=0, til=None, ret=(1., -.35), bl=.8, dur=.42, hj=1., **k):
    """det almindelige liv for et ark: smækkes på ved 'a', blafrer, og flyver væk ved 'til'. Giver (T, P, bag, folder) eller None"""
    s = smaek(t, a, seed=seed) if t < a + .7 else dict(z0=2, rot=0, rx=0, z=lambda U, V: 0 * U)
    if s is None: return None
    v = flyv(t, til, ret, dur, seed) if til else None
    if til and v is None: return None
    zb = blafre(t, bl * d_(t, a, a + .35), seed, hj)
    if v and t > til: return (T, net(w, h, x + v['dx'], y + v['dy'], rot + v['rot'], lambda U, V: zb(U, V) + v['z'](U, V), rx=v['rx'], ry=v['ry'], z0=2 + v['z0'], nx=14, ny=14), k.get('bag') if k.get('bag') is not None else bag_(T), folder(f))
    return (T, net(w, h, x, y, rot + s['rot'], lambda U, V: zb(U, V) + s['z'](U, V), rx=s['rx'], z0=s['z0'] + fra, nx=14, ny=14), None, folder(f))
_B = {}
def bag_(T):
    k = T.shape[:2]
    if k not in _B: _B[k] = ark_tex(k[1], k[0], None, seed=77, farve=tuple(np.float32(HVID) * .92))
    return _B[k]
def strimler(t, x, y, rot, w=FW, h=FH, n=SN, sh=SH, borte=None, zf=None, tex=None, seed=0, ind_tid=None, ret=1.):
    """strimlerne under et opslag med midten i (x, y). borte(i) = hvornår nr. i bliver revet af (None = aldrig)"""
    o = []; sw = w / n; a = math.radians(rot)
    for i in range(n):
        lx = (i + .5) * sw - w / 2; ly = h / 2 + sh / 2 - 1; px = x + lx * math.cos(a) - ly * math.sin(a); py = y + lx * math.sin(a) + ly * math.cos(a); z0 = 2 + (float(np.asarray(zf(np.array([[(i + .5) / n]]), np.array([[1.]]))).ravel()[0]) if zf else 0.); T = tex(i) if tex else strimmel(i); g = borte(i) if borte else None; w_ = vind(t, seed + i * .23); s1 = math.sin(5.2 * t + i * 1.9 + seed); s2 = math.sin(3.1 * t + i * 2.7 + 1)
        zz = lambda U, V, s1=s1, s2=s2, w_=w_: V ** 1.6 * (9 + 20 * w_ * (1 + s1)) + 7 * V * (U - .5) * s2 * 2
        if ind_tid is not None:
            a0 = ind_tid(i)
            if t < a0 - .07: continue
            if t < a0: z0 += 260 * (1 - d_(t, a0 - .07, a0))
        if g is None or t < g: o.append((T, net(sw - .6, sh, px, py, rot, zz, nx=2, ny=6, z0=z0), None, folder(2)))
        else:
            q = (t - g) / .75
            if q > 1: continue
            r = np.random.default_rng(i * 13 + int(seed)); e = q ** 1.35; dx = ret * (520 + 620 * r.random()) * e; dy = -(260 + 420 * r.random()) * math.sin(q * 2.2) + 900 * q * q * r.random(); o.append((T, net(sw - .6, sh, px + dx, py + dy, rot + (240 + 300 * r.random()) * q * r.choice((-1, 1)), lambda U, V, q=q: 46 * np.sin(math.pi * V * 1.2 + 7 * q + i) + zz(U, V), rx=420 * q * r.random(), ry=160 * q, z0=z0 + 420 * math.sin(min(1, q * 1.2) * 1.57), nx=2, ny=8), None, folder(2)))
    return o
def bruns(t): return .5 + .5 * math.sin(t)
@functools.lru_cache(8)
def _glodplet(n=128): y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]; r = np.hypot(x, y); return (np.exp(-(r / .07) ** 2) * 3 + np.exp(-(r / .22) ** 2) * .55 + np.exp(-(r / .5) ** 2) * .12).astype(f32) * np.clip((1 - r) * 4, 0, 1).astype(f32)
def plet(E, x, y, r, f):
    """et lysende punkt i billedet"""
    n = int(r * 2); G = cv2.resize(_glodplet(), (n, n)); x0, y0 = int(x - r), int(y - r); a, b, c, d = max(0, y0), min(H, y0 + n), max(0, x0), min(W, x0 + n)
    if b > a and d > c: E[a:b, c:d] += G[a - y0:b - y0, c - x0:d - x0, None] * f32(f)
TX = lambda m, k: m
# ---------------------------------------------------------------- 1: opslaget og solbrillerne
OX, OY, OR = 540, 958, -1.2
def _stel(cx, cy, b, v): h = b * .72; return sti((cx - b * .52, cy - h * .46), (cx - b * .2, cy - h * .60, cx + b * .3, cy - h * .56, cx + b * .54, cy - h * .46), (cx + b * .54, cy + h * .1, cx + b * .34, cy + h * .54, cx, cy + h * .54), (cx - b * .36, cy + h * .54, cx - b * .54, cy + h * .06, cx - b * .52, cy - h * .46))
BR = (505, 482, 638, 499)          # øjnene på arket
def briller(T, t):
    k1, k2, k3 = d_(t, 89.93, 90.12), d_(t, 90.08, 90.27), d_(t, 90.27, 90.44)
    if k1 <= 0: return T
    x0, y0, x1, y1 = BR; v = math.degrees(math.atan2(y1 - y0, x1 - x0)); b = 118
    def f(c):
        for (x, y), k in (((x0, y0), k1), ((x1, y1), k2)):
            if k <= 0: continue
            c.save(); c.translate(x, y); c.rotate(v); p = _stel(0, 0, b, v); c.save(); c.clipRect(rekt(-b, -b, 2 * b * k, 2 * b)); c.drawPath(p, M_(K0)); c.restore(); c.drawPath(look.delsti(p, min(1, k * 1.3)) if k < .77 else p, M_(K0, streg=9)); c.restore()
        if k3 > 0: c.save(); c.translate((x0 + x1) / 2, (y0 + y1) / 2); c.rotate(v); d = math.hypot(x1 - x0, y1 - y0) / 2; c.drawLine(-d + 40, -22, d - 40, -22, M_(K0, streg=15)); c.drawLine(-d - 52, -26, -d - 52 - 34 * k3, -34, M_(K0, streg=13)); c.drawLine(d + 54, -26, d + 54 + 26 * k3, -32, M_(K0, streg=13)); c.restore()
    T = tusch(T, f)
    if t > 90.40:
        def g(c):
            for i, (x, y) in enumerate(((x0, y0), (x1, y1))): c.save(); c.translate(x, y); c.rotate(v); c.drawPath(sti((-34, -20), (-14, -27), (-28, 14), (-40, 4)), M_(HV, .9)); c.restore()
            c.save(); c.translate(x1, y1); c.rotate(v); tekst(c, 'Ray-Ban', 12, -20, 'inter-900', 17, M_(HV)); c.restore()
        T = tusch(T, g, HVID)
    return T
def s_opslag(s, t):
    loop = t > S0 + SL / 2; tt = t - SL if loop else t; T = opslag(); zb = blafre(tt, .8, 0)
    if loop:
        q = slaa(t, 143.40, T, OX, OY, FW, FH, OR, f=3, bl=0)
        if q is None: return
        k = d_(t, 143.40, 144.0); sm = smaek(t, 143.40); z = lambda U, V: zb(U, V) * k + sm['z'](U, V); s.gruppe(strimler(tt, OX, OY, OR, zf=lambda U, V: zb(U, V) * k, ind_tid=lambda i: 143.60 + i * .56 / 16 - SL)); s.gruppe([(T, net(FW, FH, OX, OY, OR + sm['rot'], z, z0=sm['z0'], rx=sm['rx'], nx=14, ny=14), None, folder(3))]); return
    T = briller(T, t); dt = t - 91.78; th = -10.5 * (1 - math.exp(-5.5 * dt) * math.cos(13 * dt)) if dt > 0 else 0.; a = math.radians(th); px, py = OX + 372, OY - FH / 2 + 20; x = px + (OX - px) * math.cos(a) - (OY - py) * math.sin(a); y = py + (OX - px) * math.sin(a) + (OY - py) * math.cos(a); g = 92.06; q = d_(t, g, g + .34)
    S_ = strimler(tt, x, y, OR + th, zf=zb, borte=(lambda i: g + .003 * i) if t >= g else None)
    if q >= 1: s.gruppe(S_); return
    P = net(FW, FH + 80 * blod(q), mix(x, 540, blod(q)), mix(y, 1065, blod(q)), (OR + th) * (1 - blod(q)), lambda U, V: zb(U, V) * (1 - q) + 40 * math.sin(math.pi * q) * np.sin(math.pi * U), ry=180 * blod(q), z0=2 + 440 * math.sin(math.pi * q), nx=14, ny=14); s.gruppe(S_); s.gruppe([(T, P, grin() if q > .2 else None, folder(3))])
# ---------------------------------------------------------------- 2: guldtænder og sedler
@functools.lru_cache(4)
def seddeltex(v=1000): I = til_np(seddel.billede(v)); I = cv2.resize(I, (560, int(560 * I.shape[0] / I.shape[1])), interpolation=cv2.INTER_AREA); O = np.dstack([lin(I[..., :3] * 255), I[..., 3]]).astype(f32); O[[0, -1]] = 0; O[:, [0, -1]] = 0; return O
@functools.lru_cache(4)
def seddelbag(v=1000): I = til_np(seddel.bagside(v)); I = cv2.resize(I, (560, 238), interpolation=cv2.INTER_AREA); return np.dstack([lin(I[..., :3] * 255), I[..., 3]]).astype(f32)
def s_grin(s, t):
    if t >= 92.40: q = slaa(t, 92.40 - 1, grin(), 540, 1065, FW, 770, 0, f=5, til=96.02, ret=(-1.05, -.25)); s.gruppe([q])
    r = np.random.default_rng(12); D = []
    for i in range(27):
        a = 92.60 + i * .072 + r.uniform(0, .08); v = r.uniform(.75, 1.15); q = (t - a) / v; y0, hz, b, ro, f0 = r.uniform(620, 1500), r.uniform(140, 620), r.uniform(330, 430), r.uniform(-40, 40), r.uniform(0, 6); va = int(r.choice((1000, 1000, 500, 200)))
        if 0 < q < 1: D.append((hz, (seddeltex(va), net(b, b * .425, -330 + 1750 * q, y0 - 230 * math.sin(math.pi * q) + 60 * math.sin(7 * q + f0), ro + 80 * q * math.sin(f0), lambda U, V, q=q, f0=f0, b=b: b * .10 * np.sin(2 * math.pi * U * .9 + 9 * q + f0) + b * .06 * np.sin(math.pi * V + 5 * q), rx=50 * math.sin(6 * q + f0), ry=62 * math.sin(5 * q + 2 * f0), z0=hz, nx=14, ny=5), seddelbag(va), folder(2, .5))))
    for _, d in sorted(D, key=lambda z: z[0]): s.gruppe([d], styrke=.7)
# ---------------------------------------------------------------- 3: spørgsmålet, der glider
def s_hvad(s, t):
    q = max(0, t - 97.47) / .86; k = q ** 1.7; x = 540 + 1500 * k
    if x > 1700: return
    p = slaa(t, 96.15, hvad(), x, 1070 + 30 * k, 720, 800, 1.6 - 13 * math.sin(min(1, q * 1.4) * math.pi) * .8, f=7, seed=2)
    if p: s.gruppe([p])
# ---------------------------------------------------------------- 4: hop, gaden, ild
def ildfelt(w, h):
    def f(): Y, X = np.mgrid[0:h, 0:w].astype(f32); a = np.hypot((X - w * .22) / w, (Y - h * 1.02) / h); b = np.hypot((X - w * .82) / w, (Y - h * .98) / h) + .10; o = np.minimum(a, b); return (o + .16 * (stoej(w, h, 150, 3, 4) - .5) + .05 * (stoej(w, h, 18, 5, 3) - .5)).astype(f32)
    return husk(f'ild-{w}-{h}', f)
def s_hop(s, t):
    if t > 99.64: return
    hop = 0. if t < 98.95 else 120 * abs(math.sin(math.pi * d_(t, 98.95, 99.14))); q = slaa(t, 98.88, jumpman(), 540, 1010 - hop, 600, 686, 2, f=9, seed=3)
    if q: s.gruppe([q])
ILD = 100.27
def s_gade(s, t):
    T = gade(); k = (t - ILD) / .86
    if k > 1.05: return
    if k > 0:
        F = ildfelt(T.shape[1], T.shape[0]); K = 1.22 * max(0, k) ** .8 - .04; d = F - K; T = np.array(T); kul = np.clip(1 - d / .085, 0, 1)[..., None]; T[..., :3] = T[..., :3] * (1 - kul) ** 1.4 + f32((.012, .008, .006)) * kul; T[..., 3] *= np.clip(d / .006, 0, 1)
        gl = np.exp(-((d - .010) / .012) ** 2) * (d > 0); sx, sy = 860 / T.shape[1], 800 / T.shape[0]; E = cv2.warpAffine(gl.astype(f32), f32([[sx, 0, 110], [0, sy, 670]]), (W, H)); e4 = cv2.resize(E, (W // 4, H // 4), interpolation=cv2.INTER_AREA); fl = np.zeros_like(e4); yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(f32); n1 = stoej(W // 4, H, 26, 8, 3)
        for i in range(1, 17): o = int(i * 3.1); sk = int(t * 620 + i * 6) % (H - H // 4); dx = (n1[sk:sk + H // 4] - .5) * (7 + i * 2.6); fl += cv2.remap(e4, xx + dx, yy + o, cv2.INTER_LINEAR) * (1 - i / 17) ** 1.25 * (.45 + 1.1 * n1[(sk * 2) % (H - H // 4):][:H // 4])
        fl = cv2.GaussianBlur(fl, (0, 0), 1.5); fl = cv2.resize(fl, (W, H), interpolation=cv2.INTER_CUBIC); s.glod(np.maximum(0, fl)[..., None] * f32((1.9, .62, .10)) + np.maximum(0, fl - .8)[..., None] * f32((1.2, 1.1, .45)) + E[..., None] * f32((6., 1.9, .25)))
        r = np.random.default_rng(3); G = np.zeros((H, W, 3), f32)
        for i in range(46):
            a = ILD + .1 + r.uniform(0, .8); q = (t - a) / .7; x, y, vx, vy = r.uniform(130, 950), r.uniform(900, 1480), r.uniform(-120, 180), r.uniform(-900, -350)
            if 0 < q < 1: plet(G, x + vx * q + 30 * math.sin(9 * q + i), y + vy * q, 26, f32((1.6, .55, .08)) * (1 - q))
        s.glod(G)
    q = slaa(t, 99.53, T, 540, 1070, 860, 800, -1, f=11, seed=4)
    if q: s.gruppe([q])
# ---------------------------------------------------------------- 5: bilen
def s_bil(s, t):
    x = 1000 * (1 - ud(d_(t, 101.52, 101.98))) if t < 102 else 0.; hj = -(t - 101.5) * 900 if t > 101.5 else 0.; T = bilark(-0. + x, -hj % 360, streger=d_(t, 101.9, 102.1)); q = max(0., t - 102.95) / .62; k = q ** 1.8
    if q > 1.05: return
    p = slaa(t, 101.30, T, 540 - 1500 * k, 1060 + 90 * k, 960, 560, -.8 + 34 * min(1, q * 1.5) ** 1.2, f=13, seed=5, bl=.6)
    if p: s.gruppe([p])
# ---------------------------------------------------------------- 6: bagsædet og 45
def s_bagsaede(s, t):
    if t > 105.9: return
    q = slaa(t, 103.69, bagsaedelys() if t >= 104.31 else bagsaede(), 540, 1060, 860, 740, 1, f=15, seed=6); q and s.gruppe([q])
def s_45(s, t):
    for i, (z, a, x) in enumerate((('4', 105.51, 308), ('5', 105.75, 772))):
        T = tal(z, GUL if i == 0 else HVID, 440, 760, 700, 30 + i); q = slaa(t, a, T, x, 1070, 440, 760, (-2.2, 1.8)[i], f=17 + i, seed=7 + i, bl=.6)
        if q is None: continue
        if t > 106.57:
            k = (t - 106.57) / .20; e = max(0, t - 106.74 - .05 * i); cx = x + (60 if i == 0 else -60) * d_(k, 0, 1); cy = 1040 + 3400 * e * e - 420 * e; P = net(440, 760, x, 1070, 0, nx=17, ny=20); P = kroel(P, min(1, k), cx, cy, 128, seed=i + 2)
            if e > 0: a_ = 7 * e * (1 if i else -1); C, S_ = math.cos(a_), math.sin(a_); u, v = P[..., 0] - cx, P[..., 1] - cy; P[..., 0], P[..., 1] = cx + u * C - v * S_, cy + u * S_ + v * C
            if cy < 2150: s.gruppe([(T, P, bag_(T), folder(4, 2.))])
        else: s.gruppe([q])
# ---------------------------------------------------------------- 7: uret
@functools.lru_cache(2)
def urtex(fals): return ur() if not fals else tusch(tusch(ur(), lambda c: (c.save(), c.translate(q_(360), q_(420)), c.rotate(-13), c.drawPath(rund(-q_(320), -q_(118), q_(640), q_(236), 14), M_(K0)), c.restore()), GUL), lambda c: stempel(c, 'FAKE', q_(360), q_(420), 236 * Q * .92, -13))
def s_ur(s, t):
    q = max(0., t - 109.46) / .42; y = 1070 + 1250 * q ** 2.1
    if y > 2450: return
    p = slaa(t, 107.05, urtex(t >= 108.25), 540 + 40 * q, y, 720, 800, -1.4 + 9 * q, f=19, seed=9); p and s.gruppe([p])
# ---------------------------------------------------------------- 8: kasketten
@functools.lru_cache(2)
def kaskettex(h): return kasket() if not h else huller(kasket(), [(q_(820) * .262, q_(760) * .42)], r=30, seed=5)
def s_kasket(s, t): p = slaa(t, 110.14, kaskettex(t >= 110.98), 540, 1070, 820, 760, 1.2, f=21, seed=10, til=111.48, ret=(1.1, -.2), dur=.36); p and s.gruppe([p])
# ---------------------------------------------------------------- 9: A B G
ABGX = ((199, 112.00, GUL, 6), (540, 112.20, HVID, 5), (881, 112.57, GUL, 6))
def s_abg(s, t):
    nr = 0; RIV = {0: 113.00, 5: 113.12, 9: 113.24, 14: 113.38, 3: 113.52, 16: 113.75, 7: 113.96, 11: 113.98}
    for i, (x, a, f, n) in enumerate(ABGX):
        q = slaa(t, a, tal('ABG'[i], f, 332, 590, 560, 61 + i), x, 980, 332, 590, (-1.5, .8, -1.)[i], f=23 + i, seed=12 + i, bl=.6)
        if q is not None:
            n0 = nr; s.gruppe(strimler(t, x, 980, (-1.5, .8, -1.)[i], 332, 590, n, 190, borte=lambda j, n0=n0: RIV.get(n0 + j), tex=lambda j, n0=n0, f=f: strimmel(n0 + j, farve=f), zf=lambda U, V: 6 * V, seed=i, ind_tid=lambda j, a=a: a)) if t >= a else None; s.gruppe([q])
        nr += n
# ---------------------------------------------------------------- 10: hele væggen
@functools.lru_cache(40)
def lille(i):
    M = [opslag, lambda: tal('A', GUL, 332, 590, 560, 61), grin, lambda: tal('B', HVID, 332, 590, 560, 62), eksamen, lambda: tal('G', GUL, 332, 590, 560, 63), hvad]; T = np.array(M[i % 7]()); h, w = T.shape[:2]; nh = int(w * 196 / 214)
    T = T[:nh] if nh <= h else np.concatenate([T, np.tile(T[-9:-8], (nh - h, 1, 1))]); T = T if i % 7 not in (1, 3, 5, 6) else np.array(husk(f'm-lb-{i % 7}', lambda: ark_tex(428, 392, lambda c: tekst(c, '?' if i % 7 == 6 else 'ABG'[(i % 7) // 2], 214, 356, 'anton', 370, M_(K0)), farve=GUL if i % 7 != 3 else HVID, seed=i))); T = cv2.resize(T, (321, 294), interpolation=cv2.INTER_AREA); T[[0, -1], :, 3] = 0; T[:, [0, -1], 3] = 0; return T
def s_mange(s, t):
    r = np.random.default_rng(8); o = r.permutation(25); D = []
    for k, j in enumerate(o):
        c, ra = j % 5, j // 5; a = 114.30 + 2.30 * (k / 24) ** .80; T = lille((ra * 3 + c * 2) % 7); x, y = 540 + (c - 2) * 214, 746 + ra * 200; g = 117.41 + .045 * c + r.uniform(0, .10); p = slaa(t, a, T, x, y, 212, 194, r.uniform(-5, 5), f=30 + j % 6, seed=j, til=g, ret=(1.2, r.uniform(-.7, .2)), bl=.45, dur=.5)
        if p: D.append((a, p))
    for _, p in sorted(D, key=lambda z: z[0]): s.gruppe([p])
# ---------------------------------------------------------------- 11: bilen uden hjul
def s_uden(s, t):
    k = t - 119.21; T = bilark(0, 0, loft=0. if k < 0 else 26 * math.exp(-0 * k), rul=None if k < 0 else 460 * ud(k / .5) if k < .5 else 460, bund=bilbundgul()); p = slaa(t, 117.95, T, 540, 1050 + (7 * math.exp(-9 * k) * math.sin(40 * k) if k > 0 else 0), 960, 560, 1.2, f=41, seed=20, til=119.68, ret=(-1.1, .1), dur=.36); p and s.gruppe([p])
# ---------------------------------------------------------------- 12: LOST
def marker(T, x, y, b, h, k, f=GUL):
    """neontusch hen over trykt tekst: papiret bliver gult, toneren står sort"""
    if k <= 0: return T
    m = np.zeros(T.shape[:2], f32); cv2.fillPoly(m, [np.int32([(x, y + h * .1), (x + b * k, y - h * .03), (x + b * k + h * .16, y + h * .92), (x + h * .1, y + h * 1.04)])], 1., cv2.LINE_AA); O = np.array(T); O[..., :3] *= 1 - m[..., None] * (1 - f32(f) / f32(HVID)); return O
def s_lost(s, t):
    T = marker(lost(), q_(135), q_(645), q_(490), q_(96), d_(t, 120.60, 120.82)); p = slaa(t, 119.76, T, 540, 1075, 760, 820, -1.1, f=43, seed=21, til=122.30, ret=(1.1, -.3), dur=.36)
    if p is None: return
    s.gruppe([p]); k = d_(t, 121.90, 122.10); k = k + .05 * math.sin(26 * (t - 122.1)) * math.exp(-9 * (t - 122.1)) if t > 122.1 else ud(k)
    if k > .02 and t < 122.30:
        b = 560 * k; x0, y0 = 540 - 380 + 760 * .06 + 400 * .795, 1075 - 410 + 232 + 400 * .455; T = naese(); T = np.ascontiguousarray(T[:, -max(8, int(T.shape[1] * k)):]); s.gruppe([(T, net(b, 40, x0 + b / 2, y0 - 6 * k, -1.6, lambda U, V: 26 + 60 * U ** 1.5, nx=10, ny=3), None, folder(3, .4))])
# ---------------------------------------------------------------- 13: Glock og 17 huller
@functools.lru_cache(20)
def glocktex(n): return glock() if n == 0 else huller(glocktex(n - 1), [(HUL17[n - 1][0] * q_(900), HUL17[n - 1][1] * q_(800))], r=22, seed=60 + n)
SKUD = [124.13 + i * .0545 for i in range(17)]
def s_glock(s, t):
    n = sum(t >= a for a in SKUD); p = slaa(t, 122.42, glocktex(n), 540, 1070, 900, 800, .8, f=45, seed=23, til=125.06, ret=(-1.1, -.1), dur=.32); p and s.gruppe([p])
    if 0 < n and t < SKUD[-1] + .05 and p: k = math.exp(-26 * (t - SKUD[n - 1])); G = np.zeros((H, W, 3), f32); plet(G, 90 + 900 * HUL17[n - 1][0], 670 + 800 * HUL17[n - 1][1], 190, f32((2.4, 1.7, .7)) * k); s.glod(G)
# ---------------------------------------------------------------- 14: 17 strimler rives af
RIV17 = [126.89 + i * .0615 for i in range(17)]
def talark(n): return husk(f'm-tk-{n}', lambda: ark_tex(q_(820), q_(560), lambda c: (tekst(c, str(n), q_(410), q_(505), 'anton', q_(560), M_(K0), sp=.02), klammer(c, 0, ((34, 24, 9), (q_(820) - 36, 26, -7)))), farve=GUL, seed=47))
def s_sytten(s, t):
    n = sum(t >= a for a in RIV17); T = talark(n if n else 21); p = slaa(t, 125.14, T, 540, 945, 820, 560, -1, f=47, seed=25, til=128.42, ret=(1.1, -.3), dur=.4, bl=.5)
    if p is None: return
    s.gruppe(strimler(t, 540, 945, -1, 820, 560, 17, 230, borte=lambda i: RIV17[i], tex=lambda i: strimmel(i, farve=GUL), zf=lambda U, V: 6 * V, seed=4, ind_tid=lambda i: 125.14)) if t >= 125.07 and t < 128.42 else None; s.gruppe([p])
# ---------------------------------------------------------------- 15: blokken og eksamen
@functools.lru_cache(1)
def naaltex(): a = naal(); return np.dstack([lin(a[..., :3] * 255), a[..., 3]]).astype(f32)
def s_kort(s, t):
    p = slaa(t, 128.74, kort(), 540, 1065, 820, 760, 1, f=49, seed=27)
    if t > 130.3 or p is None: return
    s.gruppe([p]); k = t - 129.57
    if k > -.12: N_ = naaltex(); b = 230; h = b * N_.shape[0] / N_.shape[1]; z = 420 * (1 - d_(k, -.12, 0)) ** 1.5 + 60 * abs(math.sin(math.pi * d_(k, 0, .22))) * (k < .22); s.gruppe([(N_, net(b, h, 556, 1100 - h / 2 - z * .35, 0, lambda U, V: 34 * (1 - V), nx=4, ny=4, z0=6 + z), None, folder(2, .01))])
HAT = (490, 118)
def hat(T, k, t):
    """studenterhuen tegnet på med tusch"""
    if k <= 0: return T
    x, y = q_(HAT[0]), q_(HAT[1]); v = -8
    ro = lambda c: (c.translate(x, y), c.rotate(v), c.translate(0, -(1 - ud(k)) * 260))
    A = sti((0, -74), (250, -6), (0, 66), (-250, -6)); B_ = sti((-126, 32), (0, 70), (126, 32), (126, 96), (70, 128, -70, 128, -126, 96))
    T = tusch(T, lambda c: (c.save(), ro(c), c.drawPath(B_, M_(K0)), c.drawPath(A, M_(K0)), c.restore()), GUL); sv = 9 * math.sin(7 * (t - 130.25)) * math.exp(-1.4 * (t - 130.25)); q = skia.Path(); q.moveTo(0, -4); q.quadTo(120, -10, 196, 30); q.quadTo(206 + sv, 70, 200 + 2 * sv, 118)
    return tusch(T, lambda c: (c.save(), ro(c), c.drawPath(B_, M_(K0, streg=8)), c.drawPath(A, M_(K0, streg=9)), c.drawPath(q, M_(K0, streg=7)), c.drawPath(sti((192 + 2 * sv, 114), (208 + 2 * sv, 114), (218 + 3 * sv, 168), (184 + 3 * sv, 168)), M_(K0)), c.drawCircle(0, -4, 9, M_(K0)), c.restore()))
def s_eksamen(s, t): p = slaa(t, 129.86, hat(eksamen(), d_(t, 130.18, 130.30), t), 540, 1070, 820, 780, -1.3, f=51, seed=28, til=131.46, ret=(-1.1, -.2), dur=.36); p and s.gruppe([p])
# ---------------------------------------------------------------- 16: gaven og lyskæden
@functools.lru_cache(1)
def gave():
    """en pistol pakket ind i gavepapir: formen kan kendes, men det er papir, tape og bånd"""
    w, h = 900, 640; S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); p = sti((60, 120), (74, 92), (820, 84), (846, 104), (850, 236), (832, 262), (846, 340, 868, 440, 884, 540), (876, 574), (640, 590), (616, 566), (600, 470, 590, 420, 560, 392), (470, 404, 420, 392, 402, 330), (396, 286), (90, 292), (66, 270)); c.drawPath(p, M_(K0)); a = S_.toarray()[..., 3].astype(f32) / 255; a = cv2.GaussianBlur(a, (0, 0), 7); a = np.clip((a - .42) * 9, 0, 1)
    r = np.random.default_rng(6); dt = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5); hz = 62 * np.sqrt(np.clip(1 - (1 - np.clip(dt / 70, 0, 1)) ** 2, 0, 1)); Y, X = np.mgrid[0:h, 0:w].astype(f32); pk = np.stack([r.uniform(0, w, 60), r.uniform(0, h, 60)], 1); d = np.sort(np.stack([np.hypot(X - x, Y - y) for x, y in pk]), 0); fol = 17 * np.exp(-(d[1] - d[0]) / 9) + 7 * stoej(w, h, 60, 3, 3); hz = cv2.GaussianBlur((hz + fol).astype(f32), (0, 0), 2.); n = np.dstack([-cv2.Sobel(hz, cv2.CV_32F, 1, 0, ksize=3) / 8, -cv2.Sobel(hz, cv2.CV_32F, 0, 1, ksize=3) / 8]); m = np.zeros((h, w), f32)
    S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); c.translate(w / 2, h / 2); c.rotate(-24)
    for j in range(-9, 10):
        for i in range(-6, 7): tekst(c, 'ABG', i * 150 + (j % 2) * 75, j * 74, 'anton', 46, M_(K0))
    m = S_.toarray()[..., 3].astype(f32) / 255; F = np.ones((h, w, 3), f32) * f32(HVID) * (1 - m[..., None]) + f32(SORT) * m[..., None]; S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); c.drawRect(rekt(236, 0, 54, h), M_(K0)); c.save(); c.translate(720, 330); c.rotate(-10); c.drawRect(rekt(-400, -27, 800, 54), M_(K0)); c.restore(); b = S_.toarray()[..., 3].astype(f32) / 255; F = F * (1 - b[..., None]) + f32(GUL) * b[..., None]; F *= (1 - .35 * np.exp(-(d[1] - d[0]) / 5))[..., None]; return F.astype(f32), a.astype(f32), (n * 1.5).astype(f32)
@functools.lru_cache(1)
def sloejfe():
    w, h = 340, 250; S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); L = sti((170, 120), (90, 10, 10, 20, 24, 110), (30, 190, 110, 170, 170, 128)); R = sti((170, 120), (250, 10, 330, 20, 316, 110), (310, 190, 230, 170, 170, 128)); T1 = sti((160, 130), (120, 190, 90, 220, 70, 244), (112, 236), (124, 248), (150, 210, 170, 170, 180, 134)); T2 = sti((180, 130), (220, 190, 250, 220, 270, 244), (228, 236), (216, 248), (190, 210, 170, 170, 160, 134)); [c.drawPath(p, M_(K0)) for p in (T1, T2, L, R)]; c.drawPath(rund(146, 98, 48, 48, 14), M_(K0)); a = S_.toarray()[..., 3].astype(f32) / 255; dt = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5); hz = 24 * np.sqrt(np.clip(dt / 26, 0, 1)); X = np.arange(w)[None] - 170; hz = cv2.GaussianBlur((hz + 5 * np.sin(np.arctan2(np.arange(h)[:, None] - 122., X + .1) * 13) * np.clip(np.abs(X) / 90, 0, 1)).astype(f32), (0, 0), 1.6); n = np.dstack([-cv2.Sobel(hz, cv2.CV_32F, 1, 0, ksize=3) / 8, -cv2.Sobel(hz, cv2.CV_32F, 0, 1, ksize=3) / 8]); S_ = skia.Surface(w, h); c = S_.getCanvas(); c.clear(0); c.drawPath(sti((150, 118), (100, 50, 50, 50, 54, 106), (60, 150, 110, 146, 150, 126)), M_(K0, .75)); c.drawPath(sti((190, 118), (240, 50, 290, 50, 286, 106), (280, 150, 230, 146, 190, 126)), M_(K0, .75)); i = S_.toarray()[..., 3].astype(f32)[..., None] / 255; return (np.ones((h, w, 3), f32) * f32(GUL) * (1 - .6 * i)).astype(f32), a, (n * 1.6).astype(f32)
def paerer():
    """to lyskæder: [(x, y)] for hver pære"""
    o = []
    for x0, y0, x1, y1, hg, n in ((-40, 640, 560, 600, 95, 7), (520, 600, 1120, 655, 105, 7), (-30, 1500, 1110, 1470, 110, 11)):
        for i in range(n): u = (i + .5) / n; o.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + hg * 4 * u * (1 - u)))
    return o
def s_gave(s, t):
    if t < 131.36: return
    y = 1065 + max(0, t - 133.55) ** 2 * 9000
    if t >= 131.43 and y < 2300: k = smaek(t, 131.56); k = k or dict(z0=2, rot=0); F, A, N = gave(); sk = 1.0 * CAM[2] / (CAM[2] - k['z0']); s.relief(F, A, N, 540, y, z=22 + k['z0'], rot=-5 + k['rot'], sk=.98 * sk); F, A, N = sloejfe(); a = math.radians(-5 + k['rot']); lx, ly = (262 - 450) * .98 * sk, (176 - 320) * .98 * sk; s.relief(F, A, N, 540 + lx * math.cos(a) - ly * math.sin(a), y + lx * math.sin(a) + ly * math.cos(a), z=44 + k['z0'], rot=-9, sk=.95 * sk)
    PA = paerer(); S_ = skia.Surface(W, H); c = S_.getCanvas(); c.clear(0)
    for x0, y0, x1, y1, hg in ((-40, 640, 560, 600, 95), (520, 600, 1120, 655, 105), (-30, 1500, 1110, 1470, 110)): q = skia.Path(); q.moveTo(x0, y0); q.quadTo((x0 + x1) / 2, (y0 + y1) / 2 + 2 * hg, x1, y1); c.drawPath(q, M_(K0, streg=5))
    k = d_(t, 131.36, 131.56); dy = -900 * (1 - ud(k)) + max(0, t - 133.6) ** 2 * 9000; m = cv2.warpAffine(S_.toarray()[..., 3].astype(f32) / 255, f32([[1, 0, 0], [0, 1, dy]]), (W, H)); sk = bloed(cv2.warpAffine(m, f32([[1, 0, 7], [0, 1, 13]]), (W, H)), 3.); s.L[:2] *= (1 - .6 * sk)[None, ..., None]; s.L *= (1 - .94 * m)[None, ..., None]; G = np.zeros((H, W, 3), f32); r = np.random.default_rng(5); o = r.permutation(len(PA))
    for i, (x, y) in enumerate(PA):
        x, y = x, y + 17 + dy; doed = 133.02 + .52 * o[i] / len(PA); til_ = t >= 132.10 + .006 * i
        if not -60 < y < H + 60: continue
        cv2.ellipse(s.L[0], (int(x), int(y)), (11, 17), 0, 0, 360, (.10, .095, .02), -1, cv2.LINE_AA); 
        if til_ and t < doed: plet(G, x, y, 120, f32((1.5, 1.28, .30)) * (.85 + .15 * math.sin(20 * t + i * 2)))
        elif til_ and t < doed + .09: plet(G, x, y, 260, f32((3., 2.6, 1.6)) * (1 - (t - doed) / .09))
    s.glod(G)
# ---------------------------------------------------------------- 17: kopi af en kopi
def kopiark(n): return husk(f'm-kopi-{n}', lambda: ark_tex(q_(800), q_(790), lambda c: klammer(c, 0, ((34, 24, 9), (q_(800) - 36, 26, -7))), np.array(blegtoner()) * (1., .62, .42, .28)[n], seed=70 + n, slid=.5 + .8 * n))
def s_bleg(s, t):
    if t > 136.55: return
    T = kopiark(0)
    if t < 134.42:          # aldrig ædru: man ser dobbelt
        o = 26 * math.sin(4.6 * (t - 133.75)) * d_(t, 133.95, 134.05) * (1 - d_(t, 134.3, 134.42)); B0 = np.array(blegtoner()); M1 = cv2.warpAffine(B0, f32([[1, 0, o * 1.6], [0, 1, o * .5]]), B0.shape[::-1]); M2 = cv2.warpAffine(B0, f32([[1, 0, -o * 1.6], [0, 1, -o * .5]]), B0.shape[::-1]); T = ark_tex(q_(800), q_(790), None, np.clip(.55 * M1 + .55 * M2, 0, 1), seed=70) if abs(o) > 1 else T
    for n, a in ((0, 133.76), (1, 134.67), (2, 134.86), (3, 135.05)):
        p = slaa(t, a, T if n == 0 else kopiark(n), 540 + (0, 8, -7, 5)[n], 1040 + (0, 5, 9, 3)[n], 800, 760, (.6, -1.8, 1.7, -.7)[n], f=60 + n, seed=30 + n, bl=.5); p and s.gruppe([p])
@functools.lru_cache(2)
def karakter(): w, h = q_(660), q_(150); return tusch(ark_tex(w, h, lambda c: ([c.drawPath(stjerne((80 + i * 88) * Q, 78 * Q, 40 * Q), M_(K0, streg=5)) for i in range(5)], tekst(c, '1.0', 575 * Q, 112 * Q, 'anton', 100 * Q, M_(K0))), seed=81), lambda c: c.drawPath(stjerne(80 * Q, 78 * Q, 38 * Q), M_(K0)))
def s_karakter(s, t): p = slaa(t, 135.80, karakter(), 540, 1405, 660, 150, 2.4, f=65, seed=36, til=136.36, ret=(1.1, .2), dur=.34); p and s.gruppe([p])
# ---------------------------------------------------------------- 18: sedlen fra mor
MOR = [('You', 137.55, 0), ('know', 137.73, 0), ('you', 137.94, 1), ('were', 138.05, 1), ('born', 138.25, 1), ('to', 138.49, 2), ('be', 138.60, 2), ('hated.', 138.79, 2), ('- Mama', 138.98, 3)]
def s_mor(s, t):
    T = mor(); w, h = T.shape[1], T.shape[0]; st = 126 * Q
    def f(c):
        X = {}
        for o, a, l in MOR:
            z = st * (1.0 if l < 3 else .62); b = tbred(o + ' ', 'caveat-700', z); x = X.get(l, (108 if l < 3 else 400) * Q); X[l] = x + b; k = d_(t, a - .04, a + .16); y = (166 + l * 140 + (8 if l == 3 else 0)) * Q
            if k > 0: c.save(); c.clipRect(rekt(x - 20, y - z, (b + 30) * k, z * 1.6)); c.translate(x, y); c.rotate(-1.6); tekst(c, o, 0, 0, 'caveat-700', z, M_(K0), just='v'); c.restore()
        k = d_(t, 138.98, 139.16)
        if k > 0: x1 = X[2]; c.drawLine(x1 - tbred('hated. ', 'caveat-700', st), 474 * Q, x1 - tbred('hated. ', 'caveat-700', st) + 290 * Q * k, 464 * Q, M_(K0, streg=9))
    T = tusch(T, f, (.02, .03, .12)); p = slaa(t, 136.42, T, 540, 1040, 780, 718, -2., f=67, seed=38, til=139.42, ret=(-1.1, -.2), dur=.34, bl=.7)
    if p: s.gruppe([p])
# ---------------------------------------------------------------- 19: Instagram, og hjertet der fyldes
def s_insta(s, t):
    x, y = 540, 928; g = 143.36; p = slaa(t, 139.50, insta(), x, y, IW, IH, .8, f=69, seed=40, til=g, ret=(1.1, -.3), dur=.34, bl=.5)
    if p is None: return
    fy = d_(t, 142.52, 143.20); fy = round(fy * 12) / 12
    if t < g + .3: s.gruppe(strimler(t, x, y, .8, IW, IH, 3, S3H, tex=lambda i: strimmel3(i, fy if i == 0 else 0.), zf=lambda U, V: 6 * V, seed=6, borte=(lambda i: g - .05 + .04 * i) if t > g - .1 else None, ind_tid=lambda i: 139.62 + .22 * i))
    s.gruppe([p])
# ---------------------------------------------------------------- tidslinjen: (fra, til, lag, scene)
SC = [(S0 - 1, 92.85, 1, s_opslag), (92.40, 96.6, 0, s_grin), (96.0, 98.5, 2, s_hvad), (98.7, 99.7, 0, s_hop), (99.38, 101.3, 1, s_gade), (101.1, 103.7, 0, s_bil), (103.5, 105.95, 0, s_bagsaede), (105.36, 107.7, 3, s_45), (106.9, 110.2, 1, s_ur), (109.98, 111.95, 2, s_kasket), (111.8, 117.0, 0, s_abg), (114.1, 118.2, 1, s_mange), (117.8, 120.1, 2, s_uden), (119.6, 122.8, 1, s_lost), (122.26, 125.5, 2, s_glock), (125.0, 129.0, 1, s_sytten), (128.6, 130.35, 0, s_kort), (129.7, 131.9, 1, s_eksamen), (131.36, 134.1, 0, s_gave), (133.6, 136.55, 1, s_bleg), (135.65, 136.8, 2, s_karakter), (136.28, 139.9, 3, s_mor), (139.35, 143.9, 2, s_insta), (143.25, 146, 1, s_opslag)]
RYST = [(91.78, 9), (92.40, 5), (96.15, 8), (98.88, 7), (99.14, 7), (99.53, 9), (101.30, 7), (103.69, 7), (105.51, 14), (105.75, 14), (107.05, 9), (108.25, 13), (110.14, 6), (110.98, 18), (112.0, 14), (112.2, 14), (112.57, 16), (117.95, 9), (119.21, 11), (119.76, 6), (121.95, 6), (122.42, 10), (125.14, 11), (128.74, 7), (129.57, 9), (129.86, 7), (131.56, 11), (133.76, 7), (134.67, 9), (134.86, 7), (135.05, 7), (135.80, 8), (136.42, 6), (139.50, 9), (143.40, 9)] + [(a, 8) for a in SKUD] + [(a, 5) for a in RIV17]
BE = (S0 - (S0 - 90.0185) % SLAG)
def ryst(t):
    x = y = 0.
    for i, (a, k) in enumerate(RYST):
        d = t - a
        if 0 <= d < .45: q = k * math.exp(-11 * d); x += q * math.sin(61 * d + i * 2.1); y += q * math.cos(53 * d + i)
    return x, y
def lys_(t):
    """lampen, himlen og den flytbare lampe"""
    la = f32((1.18, .80, .46)) * (1 + .018 * math.sin(2 * math.pi * 9 * (t - S0) / SL * 3) + .012 * math.sin(2 * math.pi * 41 * (t - S0) / SL)); hi = f32((.085, .125, .215)); ek, ef, ke = None, (0, 0, 0), None
    g = d_(t, 94.15, 94.20) * (1 - d_(t, 95.96, 96.10)); la = mix(la, f32((.16, 1.22, .42)), g); hi = mix(hi, f32((.05, .15, .11)), g)
    if 97.2 < t < 98.75: q = max(0., t - 97.34) / 1.12; x = -520 + 2250 * q ** 1.25; ek = (x, 1150., 620., 900.); ke = lygter(x, 1120, 250); ef = f32((2.5, 2.6, 2.7)) * min(1, (t - 97.2) / .1); la = la * (1 - .35 * d_(t, 97.25, 97.45) * (1 - d_(t, 98.45, 98.72)))
    if ILD - .02 < t < 101.6: a = d_(t, ILD, ILD + .2) * (1 - d_(t, 100.98, 101.18)); ek = (430 + 200 * math.sin(t * 3), 1420 - 560 * d_(t, ILD, 101.2), 300., 640.); f = .8 + .2 * math.sin(47 * t) * math.sin(31 * t + 1); ef = f32((2.1, .80, .20)) * a * f; la = la * (1 - .30 * a)
    if 101.5 < t < 103.6: a = d_(t, 101.9, 102.05) * (1 - d_(t, 103.05, 103.3)); ek = (-120., 1090., 420., 560.); ef = f32((1.7, 1.75, 1.7)) * a
    if 131.3 < t < 134.0: d = d_(t, 131.38, 131.56) * (1 - d_(t, 133.62, 133.78)); la = la * (1 - .52 * d); a = d_(t, 132.10, 132.16) * (1 - d_(t, 133.02, 133.56)); ek = (540., 700., 420., 760.); ef = f32((1.05, .86, .30)) * a
    if 134.6 < t < 136.4: la = la * (1 + .12 * d_(t, 134.67, 134.75))
    if t > 141.0: q = ud(d_(t, 141.15, 141.72)); a = d_(t, 141.05, 141.4) * (1 - d_(t, 143.0, 143.34)); ek = (540., 1180., 700 + 900 * (1 - q), 900 + 500 * (1 - q)); ke = lygter(540, 1180, 120 + 150 * q, (150 + 210 * q, 120 + 170 * q)); ef = f32((1.9, 1.95, 2.0)) * a * (.35 + .65 * q)
    if a_ := sum(math.exp(-16 * (t - x)) for x in (112.0, 112.2, 112.57) if 0 <= t - x < .4): la = la * (1 + .30 * min(1, a_))
    return la, hi, ek, ef, ke
def billede(t, tekst_=True):
    la, hi, ek, ef, ke = lys_(t); s = Scene(vaeg(), ek)
    for a, b, lag, f in sorted([q for q in SC if q[0] <= t < q[1]], key=lambda q: q[2]): f(s, t)
    L = s.lys(la, hi, ef, ke); p = ((t - BE) % SLAG) / SLAG; z = 1.014 + .007 * math.exp(-5 * p); x, y = ryst(t); u = 2 * math.pi * (t - S0) / SL; x += 3 * math.sin(7 * u); y += 3 * math.sin(11 * u + 1); M = f32([[z, 0, 540 - z * 540 + x], [0, z, 960 - z * 960 + y]]); L = cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    n = (t - S0) % SL; I = fremkald(L, n, eks=1.18, gloed=.09, vig=.85, tone=((.0, .006, .018), (.012, .0, -.012)))
    if tekst_: tekst_paa(I, t); maerkat(I, 'POV: anybody can take one', t - S0, til=4., y=1516, fra=.12)
    return vandmaerke(I, 'MUSICFRAMES')
u8 = lambda I: (np.clip(I, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
if __name__ == '__main__':
    A = sys.argv[1:]
    if A[0] == 'del':
        import subprocess; a, b, d = int(A[1]), int(A[2]), A[3]; P = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', ROD + f'/ud/del{d}.mp4'], stdin=subprocess.PIPE); t0 = time.time()
        for n in range(a, b): P.stdin.write(u8(billede(tid(n))).tobytes())
        P.stdin.close(); assert P.wait() == 0; print('faerdig', d, b - a, round(time.time() - t0, 1), flush=True)
    elif A[0] == 'stills':
        for q in A[2:]: t0 = time.time(); cv2.imwrite(f'{A[1]}/{float(q):07.3f}.jpg', u8(billede(float(q))), [1, 93]); print(q, round(time.time() - t0, 2), flush=True)
    elif A[0] == 'smaa':
        for q in A[2:]: cv2.imwrite(f'{A[1]}/{float(q):07.3f}.jpg', cv2.resize(u8(billede(float(q))), (360, 640), interpolation=cv2.INTER_AREA), [1, 92])

"""BRANCO - INGEN INTRODUKTION (4X4) på lysbordet, bygget efter brugerens reference R11 (Holy Moly). 34,3 s, 80 slag ved 140 BPM.
Idéen: hans egne musikvideoer ligger som film på bordet, og hvert ord har sit dias. Til sidst leder luppen efter sønnen over hele bordet og finder "mig selv" i det første billede = loopet.
    python3 branco.py stil mappe/ 0 40 ...      python3 branco.py del 0 90 ud.mp4       ROD = mappen med yt_branco/ og dias/h/"""
import os, sys, functools, json, numpy as np, cv2, skia
_M = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, _M + '/..'); from lysbord import *
ROD = os.environ.get("ROD", ".") + "/"; START, N = .68, 1029; T = N / 30; Q = T / (80 * 60 / 140); A = lambda q: (q - START) * Q; YT = ROD + 'yt_branco/'; DI = ROD + 'dias/h/'; O = json.load(open(ROD + 'branco_ord.json'))
def ud8(O_): return np.clip(O_ * 255 + .5, 0, 255).astype(np.uint8)
def F(n, x0, y0, x1, y1, **k): return Foto(YT + n + '.jpg', (x0, y0, x1, y1), **k)
def D_(n, boks=None, staa=False, **k): return Foto(DI + n + '.jpg', boks, 440 if staa else 665, 665 if staa else 440, liv=False, **k)
class Oeje(Foto):
    """pupillen vokser, når frygten kommer: billedet trækkes ud fra øjets midte"""
    def __init__(s, fil, midt, rp, ri): super().__init__(fil, None, 665, 440, liv=False); s.m = midt; s.r = (rp, ri)
    @functools.lru_cache(40)
    def bil(s, g):
        h, w = s.arr.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(f32); mx, my = s.m[0] * w, s.m[1] * h; rp, ri = s.r[0] * w, s.r[1] * w; r = np.hypot(x - mx, y - my) + 1e-3; R_ = np.where(r < rp * g, r / g, np.where(r < ri, rp + (r - rp * g) * (ri - rp) / (ri - rp * g), r)); k = R_ / r; I = cv2.remap(s.arr, (mx + (x - mx) * k).astype(f32), (my + (y - my) * k).astype(f32), cv2.INTER_LINEAR); return blik(til_skia(np.dstack([I[..., ::-1] * 255, np.full((h, w), 255., f32)])))
    def tegn(s, c, t, u=0.): g = 1 + .75 * ss(A(11.60), A(12.15), t) - .55 * ss(A(12.5), A(12.95), t); s.bg = s.bil(round(float(g) * 40) / 40); super().tegn(c, t, u)
class Bleg(Foto):
    """billedet brænder ud og bliver hvidt på "glemmer" """
    def tegn(s, c, t, u=0.): super().tegn(c, t, u); a = float(ss(A(24.20), A(24.80), t)); c.drawRRect(RR(-s.b / 2, -s.h / 2, s.b / 2, s.h / 2, 7), P((255, 244, 226), .8 * ss(0, .5, a))); c.drawRRect(RR(-s.b / 2, -s.h / 2, s.b / 2, s.h / 2, 7), G(252, .985 * ss(.25, 1, a)))
# ---------- det, der ligger på bordet ----------
def _raek(y, L, x0=0):
    x, ud = x0, []
    for lav, b in L: q = lav(x + b / 2, y); ud.append(q); x += b + 100
    return ud
St = lambda n, rot, nr, *f: (lambda x, y: Strimmel(x, y, rot, list(f), nr), n * TRIN + 46); Di = lambda rot, foto, staa=False, dy=0, efter=None: (lambda x, y: Dias(x, y + dy, rot, foto, staa, efter), 900)
@functools.lru_cache(1)
def bord():
    s1, suv, s2, ammo = _raek(0, [St(3, .6, 10, F('trend_0', 195, 0, 1176, 620), F('trend_3', 205, 40, 1186, 660, gamma=.74), F('trend_2', 192, 0, 1173, 620, gamma=.8)), Di(-1.6, D_('suv', (60, 130, 660, 600))), St(2, -.8, 13, F('zone_3', 100, 60, 1046, 658, gamma=.58), F('zone_0', 154, 62, 1097, 658)), Di(2.2, D_('ammo', (150, 0, 960, 540)))])
    skak, s3, celle = _raek(1150, [Di(1.8, D_('skak', (180, 90, 780, 487), gamma=1.1)), St(5, -.5, 15, F('b4x4_1', 380, 100, 1200, 618, gamma=.58, farve=1.15), F('b4x4_0', 280, 100, 1100, 618, gamma=.6), F('london_0', 243, 98, 1063, 616, gamma=.72), F('broke_2', 285, 100, 995, 549), F('danza_3', 455, 92, 1260, 601)), Di(-2.4, D_('celle', (40, 0, 760, 476), gamma=.7))], 120)
    haand, glem, oeje, s4, doer = _raek(2300, [Di(-2., D_('haand', (180, 0, 960, 516))), Di(1.4, D_('glem', (0, 260, 590, 1024), True), True), Di(-1., Oeje(DI + 'oeje0.jpg', (.609, .472), .034, .118)), St(2, .7, 20, F('money_3', 170, 98, 990, 616, gamma=.62), F('money_0', 200, 95, 1010, 607)), Di(2.4, D_('doer', (0, 90, 960, 725)))], 40)
    s5, ur, patron, s6 = _raek(3450, [St(4, -.6, 22, F('risiko_0', 140, 95, 975, 622, gamma=.72), F('hundo_1', 110, 92, 955, 626, gamma=.72), F('hundo_0', 230, 92, 1075, 626), F('hundo_3', 285, 92, 1130, 626, gamma=.62)), Di(-1.8, D_('ur', (560, 0, 1000, 665), True, gamma=.72), True), Di(1.6, D_('patron', (240, 40, 720, 643), True, gamma=.8), True), St(1, .9, 26, F('money_2', 225, 92, 1070, 626))], 60)
    alb, bleg, oeje1, mund, gade, baby = _raek(4600, [Di(1.5, D_('album', gamma=.8)), Di(-1.9, Bleg(YT + 'broke_3.jpg', (365, 95, 1172, 627), 665, 440, gamma=.6)), Di(1., D_('oeje1', (90, 0, 960, 573))), Di(-1.4, D_('mund', (180, 70, 960, 586))), Di(2., D_('gade', (0, 0, 820, 540))), Di(-1.2, D_('baby', (100, 60, 860, 563)))])
    B = Bord([s1, suv, s2, ammo, skak, s3, celle, haand, glem, oeje, s4, doer, s5, ur, patron, s6, alb, bleg, oeje1, mund, gade, baby]); B.n = dict(s1=s1, suv=suv, s2=s2, ammo=ammo, skak=skak, s3=s3, celle=celle, haand=haand, glem=glem, oeje=oeje, s4=s4, doer=doer, s5=s5, ur=ur, patron=patron, s6=s6, alb=alb, bleg=bleg, oeje1=oeje1, mund=mund, gade=gade, baby=baby)
    tegn = lambda p, a, b, br=15: (lambda c, t: krids(c, p, float(np.clip((t - A(a)) / (A(b) - A(a)), 0, 1)), br))
    def streger(c, t):                                  # 15 lange år: 15 streger, fem ad gangen
        for i in range(15): g, j = divmod(i, 5); x = -178 + g * 122 + (j * 24 if j < 4 else 0); a = 4.60 + .062 * i; krids(c, streg(x, -128, x + 5, 22, .03) if j < 4 else streg(x - 16, 4, x + 92, -112, .03), float(np.clip((t - A(a)) / .07, 0, 1)), 11)
    B.over = [(celle, streger), (s3, tegn(ring(s3.midt(0) - 28, -84, 92, 112, 2), 7.36, 7.70)), (oeje, tegn(ring(74, -10, 118, 104, 3), 12.88, 13.15)), (glem, tegn(ring(-60, 118, 150, 142, 4), 10.66, 10.98)), (s4, tegn(ring(s4.midt(1) + 32, -94, 86, 104, 8), 13.95, 14.28)), (patron, tegn(ring(0, -70, 104, 142, 5), 17.3, 17.62)), (s5, tegn(ring(s5.midt(0) - 10, -56, 104, 132, 6), 22.34, 22.70)), (mund, tegn(streg(-118, -112, 112, 124, .04), 27.52, 27.66, 19)), (mund, tegn(streg(120, -108, -112, 130, -.04), 27.70, 27.84, 19)), (gade, tegn(ring(-4, 66, 104, 62, 7), 29.72, 30.05))]
    return B
# ---------- hvor luppen er hvornår: (ordets tid, ting, felt, dx, dy, kørslens start) ----------
STOP = [(.68, 's1', 1, -40, 0), (1.57, 'suv', 0, 0, 10), (2.45, 's2', 0, -38, -14), (3.50, 'ammo', 0, 0, 0), (4.62, 'celle', 0, -20, -20), (6.20, 's3', 0, 10, -10, 5.66), (8.05, 'skak', 0, -45, 40), (9.42, 'haand', 0, 40, -20), (10.45, 'glem', 0, -40, 70), (11.62, 'oeje', 0, 62, -6), (13.50, 's4', 1, 40, -20), (14.90, 'doer', 0, 60, -10), (16.18, 's6', 0, 0, -10), (17.20, 'patron', 0, 0, -70), (18.30, 'ur', 0, -56, -10), (19.94, 's5', 2, -14, -62, 19.30), (20.80, 's5', 1, 90, -6), (21.98, 's5', 0, 10, 0), (23.10, 'alb', 0, 80, -10), (24.05, 'bleg', 0, 20, 0), (25.32, 'oeje1', 0, -10, 0), (27.30, 'mund', 0, 0, 6), (28.72, 'gade', 0, 0, 10), (30.40, 'baby', 0, 10, 0)]
SOEG = [(31.30, 'oeje', 0), (31.62, 'haand', 0), (32.60, 's5', 2), (33.24, 's5', 3), (33.98, 's4', 0), (34.40, 's2', 0), (34.86, 's1', 1)]
def _sted(q, i, dx=0, dy=0): g = bord().n[q]; r = np.radians(g.rot); x, y = g.midt(i) + dx, dy; return np.array([g.x + x * np.cos(r) - y * np.sin(r), g.y + x * np.sin(r) + y * np.cos(r)])
def _ind(u): u = np.clip(u, 0, 1); return u * u * u * (u * (6 * u - 15) + 10)
@functools.lru_cache(1)
def _stop(): return [(A(s[5]) if len(s) > 5 else A(s[0]) - .27, A(s[0]) + .09, _sted(*s[1:5])) for s in STOP]
Z0 = .133; UD, IND = (30.92, 31.55), (34.28, 34.98)
def K(t):
    """kamera og lup til tiden t"""
    t = t % T; S = _stop(); L = np.array(S[0][2]); C = L.copy()
    for (a, b, p), (_, _, f) in zip(S[1:], S[:-1]): L = L + (p - f) * _ind((t - a) / (b - a)); C = C + (p - f) * _ind((t - a - .035) / (b - a + .02))
    f = S[-1][2]
    for i, (q, n, j) in enumerate(SOEG): p = _sted(n, j, *((-40, 0) if i == len(SOEG) - 1 else (0, 0))); L = L + (p - f) * _ind((t - A(q) + .34) / .40); f = p
    w = 2 * np.pi * t / T; z = 1 + .010 * np.sin(5 * w); e = ss(A(UD[0]), A(UD[1]), t); g = _ind((t - A(IND[0])) / (T - A(IND[0]))); mv = np.array([2950 + 30 / Z0, 2300 + (LY - 860) / Z0])
    L = L + np.array([7 * np.sin(4 * w), 5 * np.sin(6 * w)]) * (1 - e * (1 - g))
    if e > 0:
        h = _ind((t - A(UD[0])) / (A(UD[1]) - A(UD[0]))) * (1 - g); fra = S[-1][2] if t < A(33) else S[0][2]; z = z * (Z0 / z) ** h; k = (1 / z - 1) / (1 / Z0 - 1); C = fra + (mv - fra) * np.clip(k, 0, 1)
    return (float(C[0]), float(C[1]), float(z)), (float(L[0]), float(L[1]))
def fremme(t):
    """hvor langt vi er i hvert stop (0-1), så billedet under luppen lever"""
    B = bord(); S = _stop(); t = t % T; U = {}
    for i, s in enumerate(STOP): a, b = S[i][0], S[i + 1][1] if i + 1 < len(S) else A(31.5); U[(id(B.n[s[1]]), s[2])] = float(np.clip((t - a) / (b - a), 0, 1)) if not (i == 0 and t > 20) else 0.
    if t < 20: U[(id(B.n['s1']), 1)] = float(np.clip(t / A(1.7), 0, 1))
    B.U = U
# ---------- teksten ----------
R_ = ROED
def ord_(l, a, b, **skift): return [(w['w'].upper().replace('FUCKING', 'F*CKING').replace('FUCK', 'F*CK'), A(w['t']), skift.get('roed') and w['w'].upper().strip(",.?'") in skift['roed'] and R_ or SORT) for w in O[l][a:b]]
def _fraser():
    V = []
    for d in (0, 8): V += [[('s', *ord_(d, 0, 3)), ('k', *ord_(d, 3, 6, roed=("FIRE", "GANG", "FIRE'N") if d == 0 else ()))] if d == 0 else [('k', *ord_(d, 0, 3)), ('s', *ord_(d, 3, 6))], [('k', *ord_(d, 6, 8))], [('s', *ord_(d + 1, 0, 2)), ('k', *ord_(d + 1, 2, 5, roed=("9'ERE",)))], [('s', *ord_(d + 2, 0, 2)), ('k', *ord_(d + 2, 2, 5))], [('s', *ord_(d + 2, 5, 7)), ('k', *ord_(d + 2, 7, 8, roed=('SKUD',)))], [('s', *ord_(d + 3, 0, 3)), ('k', *ord_(d + 3, 3, 7))], [('s', *ord_(d + 4, 0, 3)), ('k', *ord_(d + 4, 3, 6))], [('s', *ord_(d + 5, 0, 2)), ('k', *ord_(d + 5, 2, 3))], [('s', *ord_(d + 5, 3, 6)), ('s', *ord_(d + 5, 6, 9)), ('k', *ord_(d + 5, 9, 10, roed=('GLEMMER',) if d == 0 else ()))], [('s', *ord_(d + 6, 0, 3)), ('k', *ord_(d + 6, 3, 4, roed=('FRYGTEN',) if d else ())), ('s', *ord_(d + 6, 4, 7))], [('s', *ord_(d + 6, 7, 11)), ('k', *ord_(d + 6, 11, 12))], [('s', *ord_(d + 7, 0, 4)), ('k', *ord_(d + 7, 4, 7, roed=() if d == 0 else ("SI'R", 'TIL', 'MIG')))]]
    V += [[('s', *ord_(16, 0, 4)), ('k', *ord_(16, 4, 5))], [('s', *ord_(16, 5, 9)), ('k', *ord_(16, 9, 10, roed=('BØRN',)))], [('s', *ord_(17, 0, 3)), ('s', *ord_(17, 3, 8))], [('s', *ord_(18, 0, 5)), ('s', *ord_(18, 5, 8))], [('s', *ord_(19, 0, 3)), ('s', *ord_(19, 3, 6, roed=('MIG', 'SELV')))]]
    return V
@functools.lru_cache(1)
def fraser(): V = _fraser(); s = [f[0][1][1] for f in V]; return [(linjer(f), a, min(b - .02, max(o[1] for l in f for o in l[1:]) + 1.6)) for f, a, b in zip(V, s, s[1:] + [T + .16])]
# ---------- faste ting ----------
def maerkat(c, y, L, s, a):
    f = skrift('inter-600.ttf', s); b = max(f.measureText(q) for q in L); h = len(L) * s * 1.28 + s * .72; c.drawRRect(RR(LX - b / 2 - s * .7, y, LX + b / 2 + s * .7, y + h, s * .5), G(14, .86 * a)); [c.drawString(q, LX - f.measureText(q) / 2, y + s * 1.24 + i * s * 1.28, f, G(255, a)) for i, q in enumerate(L)]
def hjerte(x, y, r): p = skia.Path(); p.moveTo(x, y + r * .92); p.cubicTo(x - r * 1.5, y - r * .1, x - r * .95, y - r * 1.05, x, y - r * .35); p.cubicTo(x + r * .95, y - r * 1.05, x + r * 1.5, y - r * .1, x, y + r * .92); return p
def slut(c, t):
    ud_ = 1 - ss(A(34.30), A(34.45), t)
    for i, (q, stor, lille) in enumerate(((31.62, 'LIKE', 'hvis den ramte'), (32.02, 'FØLG', 'for mere'), (32.42, 'SKRIV', 'hvad du synes'))):
        a = float(ss(A(q), A(q) + .12, t) * ud_); y = 1356 + i * 116
        if a <= 0: continue
        f, g = skrift('anton.ttf', 98), skrift('inter-600.ttf', 41); x = 214; c.drawString(stor, x + 74, y, f, P(SORT, a)); c.drawString(lille, x + 74 + f.measureText(stor) + 22, y, g, P(SORT, a)); k = A(q) + .52; pop = 1 + .28 * np.exp(-((t - k - .06) / .07) ** 2); fy = t > k; iy = y - 41; c.save(); c.translate(x, iy); c.scale(pop, pop)
        if i == 0: c.drawPath(hjerte(0, 0, 37), P(ROED, a) if fy else P(SORT, a, 6)); fy and c.drawPath(hjerte(0, 0, 37), P(SORT, a, 5))
        elif i == 1: c.drawCircle(0, 0, 35, P(SORT, a) if fy else P(SORT, a, 6)); [c.drawPath(sti(p, False), G(255, a, 8) if fy else P(SORT, a, 6)) for p in ([[(-15, 1), (-4, 12), (16, -11)]] if fy else [[(-14, 0), (14, 0)], [(0, -14), (0, 14)]])]
        else: c.drawPath(sti([(-36, -30), (36, -30), (36, 20), (-6, 20), (-22, 36), (-22, 20), (-36, 20)]), P(SORT, a, 6)); [c.drawCircle(j * 15, -5, 4.6, P(SORT, a)) for j in (-1, 0, 1)]
        c.restore()
    a = float(ss(A(32.75), A(32.9), t) * ud_); a > 0 and c.drawString('og ønsk det næste nummer', 288, 1356 + 2 * 116 + 56, skrift('inter-600.ttf', 34), P(SORT, a))
@functools.lru_cache(4)
def _korn(i): return .0048 * stoej(90 + i, W, H, .75)[..., None]
def billede(n):
    t = (n % N) / 30; fremme(t); B = bord().tegn(K, t); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0)
    for o, a, b in fraser():
        u = t + T if b > T and t < .3 else t                                  # den sidste linje bliver stående hen over loopet
        if a - .1 < u < b + .05: skriv(c, o, u, b)
    if t > A(31.4): slut(c, t)
    a = float(np.clip(min((A(4.55) - t) / .2, 1), 0, 1))
    if t > T - .4: a = float(ss(T - .30, T - .05, t))
    if a > 0: maerkat(c, 1150, ['POV: du finder kassen med', 'Brancos gamle billeder'], 41, a); maerkat(c, 1316, ['Branco', 'Ingen introduktion (4x4)'], 29, a)
    f = skrift('inter-900.ttf', 34); f.setSubpixel(True); x = W / 2 - 104
    for i, b_ in enumerate('RAPFRADK'): c.drawString(b_, x, 1770, f, G(255, .20, 4)); c.drawString(b_, x, 1770, f, G(30, .30)); x += f.measureText(b_) + 5
    q = S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(f32) / 255; O_ = B * (1 - q[..., 3:]) + q[..., :3]; return ud8(O_ + _korn(n % 4))[..., ::-1]
if __name__ == '__main__':
    import subprocess
    if sys.argv[1] == 'stil':
        for q in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}{int(q):04d}.png', cv2.resize(billede(int(q)), (270, 480), interpolation=cv2.INTER_AREA))
    elif sys.argv[1] == 'del':
        a, z, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-threads', '2', f], stdin=subprocess.PIPE)
        for q in range(a, min(z, N)): p.stdin.write(billede(q).tobytes())
        p.stdin.close(); p.wait(); print('faerdig', a, z)

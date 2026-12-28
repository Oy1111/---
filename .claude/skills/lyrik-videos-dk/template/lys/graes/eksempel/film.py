"""PLAENEN: hele filmen er én plaene i Kongens Have set lige oppefra. python3 film.py stil MAPPE/ n1 n2 | del a b ud.mp4 | stor MAPPE/ n"""
import subprocess
from plaen import *
import lys, tekst as TX, scener as SC_
from scener import *
T_ALT = 55.4; N = 1662
# ------------------------------------------------------------------ lyset gaar gennem to doegn
DAG = [(0, 'dag'), (17.6, 'dag'), (20., 'efter'), (28.4, 'efter'), (31.2, 'skumring'), (34.4, 'skumring'), (36.0, 'blaa'), (38.2, 'gylden'), (41.2, 'gylden'), (42.4, 'efter'), (44.6, 'skumring'), (46.6, 'nat'), (50.1, 'nat'), (51.4, 'morgen'), (54.0, 'dag'), (99, 'dag')]
# ------------------------------------------------------------------ scenerne: (start, slut, scene, overgang til den naeste, varighed, retning)
SC = [(0, 4.28, s_kort, 'vind', .46, 0), (4.28, 8.86, s_portraet, 'koer', .42, (1, 0)), (8.86, 15.24, s_kreds, 'sky', .55, 160), (15.24, 18.24, s_druk, 'vind', .46, 180), (18.24, 24.10, s_mor, 'toerke', .72, 0), (24.10, 27.62, s_loeve, 'vand', .60, 0), (27.62, 29.90, s_tror, 'koer', .42, (0, 1)),
      (29.90, 33.98, s_kontakt, 'straks', .75, 0), (33.98, 34.86, s_skred, 'skaer', .14, 0), (34.86, 36.82, s_valg, 'vind', .44, 25), (36.82, 39.08, s_gaaet, 'koer', .40, (1, 0)), (39.08, 41.34, s_staaet1, 'klip', .56, 0), (41.34, 46.06, s_alene, 'vind', .46, 200), (46.06, 48.30, s_gaaet2, 'koer', .40, (-1, 0)), (48.30, 50.28, s_staaet2, 'sky', .52, 20), (50.28, 55.06, s_liste, 'vind', .44, 0)]
@functools.lru_cache(8)
def _akse(v):
    r = math.radians(v); q = (X - CW / 2) * math.cos(r) + (Y - CH / 2) * math.sin(r); l = abs(CW / 2 * math.cos(r)) + abs(CH / 2 * math.sin(r)); return (q / l + 1) / 2
@functools.lru_cache(2)
def _vinkel(): return np.arctan2(-(Y - CH * 1.02), X + 60) / (math.pi / 2)
def flytfelt(a, dx, dy, bund): return None if a is None else cv2.warpAffine(a, f32([[1, 0, dx], [0, 1, dy]]), (CW, CH), borderValue=float(bund))
def skub(F, dx, dy):
    for k in ('tone', 'creme', 'roed', 'ned_a', 'ned_b', 'jord', 'skyg'): setattr(F, k, flytfelt(getattr(F, k), dx, dy, NEUTRAL.get(k, 0.)))
    for g in F.ting: g.x += dx; g.y += dy
    F.lamper = [(x + dx, y + dy, *r) for x, y, *r in F.lamper]; return F
def felt(t):
    """-> (Felt, plaenens forskydning, fart i px/billede til slør)"""
    if t > SC[-1][1]: t -= T_ALT          # loopet: den foerste scene kommer ind, mens den sidste linje bliver sunget faerdig
    i = max([0] + [k for k in range(len(SC)) if SC[k][0] <= t + 1e-6]); a, b, f, *_ = SC[i]; a = a if i else SC[-1][1] - T_ALT; A = f(t); g = SC[i - 1]; u = (t - a) / g[4]; org = SKUB[i]; ov, v = g[3], g[5]
    if u >= 1: return A, org, (0, 0)
    t_ = t if i else T_ALT + t; B = g[2](t_); e = float(blod(u))
    if ov == 'koer':
        D = (v[0] * CW, v[1] * CH); s = (D[0] * e, D[1] * e); A = skub(A, round(D[0] - s[0]), round(D[1] - s[1])); B = skub(B, -round(s[0]), -round(s[1])); F = Felt()
        for k in ('tone', 'creme', 'roed', 'ned_a', 'ned_b', 'jord', 'skyg'):
            p, q, n = getattr(A, k), getattr(B, k), NEUTRAL.get(k, 0.)
            if p is not None or q is not None:
                O = np.full((CH, CW), n, f32); x, y = round(D[0] - s[0]), round(D[1] - s[1]); m = np.zeros((CH, CW), bool); m[max(0, y):CH + min(0, y), max(0, x):CW + min(0, x)] = True; m[:] = m if (x or y) else True
                if p is not None: O[m] = p[m]
                if q is not None: O[~m] = q[~m]
                setattr(F, k, O)
        F.ting = B.ting + A.ting; F.lamper = B.lamper + A.lamper; F.ryst = A.ryst; de = 6 * u * (1 - u) / g[4] / FPS; o0 = SKUB[i - 1] if i else SKUB[-1]; return F, (o0[0] + round(s[0]), o0[1] + round(s[1])), (D[0] * de, D[1] * de)
    if ov == 'straks': A.ting = A.ting + B.ting; A.lamper = B.lamper if u < .1 else []; return A, org, (0, 0)
    if ov == 'skaer': F = bland(B, A, np.full((CH, CW), e, f32)); F.ting = A.ting; F.ryst = A.ryst + B.ryst; return F, org, (0, 0)
    st = stoejfelt(150, 21)
    if ov in ('vind', 'sky'):
        q = _akse(v) + .16 * (st - .5); br = .20 if ov == 'vind' else .34; p = -br + (1 + 2 * br) * u; M = glat((p - q) / br + .5); F = bland(B, A, M); kam_ = np.exp(-((p - q) / (br * .75)) ** 2).astype(f32)
        if ov == 'vind': n = kam_ * (.62 + .5 * np.sin((q - p) * 58 + 5 * st)); k = 'ned_b' if math.cos(math.radians(v)) > 0 else 'ned_a'; F_ = getattr(F, k); setattr(F, k, np.clip(n if F_ is None else np.maximum(F_, n), 0, 1))
        else: F.skyg = np.clip((0 if F.skyg is None else F.skyg) + .72 * np.exp(-((p - q) / (br * 1.1)) ** 4).astype(f32), 0, .92)
    elif ov == 'toerke': d = np.hypot((X - CW / 2) / CW, (Y - CH * .62) / CH) / .75; F = bland(B, A, glat((u * 1.5 - (d * .6 + .4 * st)) / .18))
    elif ov == 'vand':
        q = _vinkel() + .05 * (st - .5); p = -.12 + 1.24 * u; F = bland(B, A, glat((p - q) / .10 + .5))
    elif ov == 'klip':
        k = 4; kol = np.clip((X / (CW / k)).astype(int), 0, k - 1); y = Y / CH; y = np.where(kol % 2 == 0, y, 1 - y); p = u * 1.9 - kol * .28; M = np.clip((p - y) * CH / 14 + .5, 0, 1); F = bland(B, A, M); j = np.exp(-((p - y) / .02) ** 2).astype(f32); F.skyg = np.clip((0 if F.skyg is None else F.skyg) + .5 * j, 0, .9)
    F.ting = B.ting + A.ting; F.lamper = [(*l[:4], l[4] * (1 - e)) for l in B.lamper] + [(*l[:4], l[4] * e) for l in A.lamper]; F.ryst = A.ryst + B.ryst; return F, org, (0, 0)
blod = lambda x: x * x * (3 - 2 * x)
# plaenen er uendelig: hver koersel flytter den en skaerm
SKUB = [(0, 0)]
for i in range(1, len(SC)): g = SC[i - 1]; o = SKUB[-1]; SKUB.append((o[0] + g[5][0] * CW, o[1] + g[5][1] * CH) if g[3] == 'koer' else o)
def kamera(t, F):
    if t > SC[-1][1]: return kamera_(t - T_ALT, F)
    return kamera_(t, F)
def kamera_(t, F):
    i = max([0] + [k for k in range(len(SC)) if SC[k][0] <= t + 1e-6]); a, b = SC[i][:2]; a = a if i else SC[-1][1] - T_ALT; b += .4; u = kl((t - a) / (b - a)); s = 1 if i % 2 else -1; h = math.sin(math.pi * u) ** 1.0
    z = 1.004 + .034 * h + .0065 * puls(t, 7) + (.004 if slagnr(t) % 2 else 0) * puls(t, 5); x, y, r = ryst(t, F.ryst); w = 2 * math.pi / T_ALT
    return (x + 7 * math.sin(w * 7 * t) , y + 6 * math.sin(w * 5 * t + 1) - 3.5 * puls(t, 8), z, r + .42 * s * h)
def billede_L(t):
    F, org, fart = felt(t); org = (org[0] % 1400, org[1] % 2360); rn = udsnit('op', *org)[6]; c = r_ = None
    for tt in ((t, t + T_ALT, t - T_ALT) if (t > 55 or t < .5) else (t,)):
        for b in TX.BLOKKE:
            p, q = b.felt(tt, rn)
            if p is not None: c = p if c is None else np.maximum(c, p)
            if q is not None: r_ = q if r_ is None else np.maximum(r_, q)
    if c is not None:
        h = np.clip(bloed(c, 24) * 2.0, 0, 1); F.tone = (np.full((CH, CW), .25, f32) if F.tone is None else F.tone); F.tone = F.tone * (1 - h) + np.minimum(F.tone, .15) * h; m = 1 - .85 * h
        for k in ('ned_a', 'ned_b'):
            if getattr(F, k) is not None: setattr(F, k, getattr(F, k) * (1 - np.clip(1.6 * h, 0, 1)))
        F.creme = c if F.creme is None else np.maximum(F.creme * m, c)
    if r_ is not None: F.roed = r_ if F.roed is None else np.maximum(F.roed, r_)
    I = plaen(F, sol(t, DAG), t, kamera(t, F), org, traer=.55)
    if abs(fart[0]) + abs(fart[1]) > 12: k = [(1, max(1, int(abs(fart[0]) * .5) | 1)), (max(1, int(abs(fart[1]) * .5) | 1), 1)][abs(fart[1]) > abs(fart[0])]; I = cv2.blur(I, (k[1], k[0]))
    return I
def ramme(t):
    t = t % T_ALT; I = billede_L(t); I = lys.fremkald(I, t, eks=sol(t, DAG)[4], vig=.62, korn=.040, gloed=.07, sort=.014, tone=((.004, .006, .014), (.010, .004, -.014)), maet=.91)
    I = lys.maerkat(I, 'POV: du venter stadig på hende i parken', t, til=4.1, y=1475); return lys.vandmaerke(I)
def billede(n): return (np.clip(ramme((n % N) / FPS), 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
if __name__ == '__main__' and len(sys.argv) > 1:
    m = sys.argv[1]
    if m in ('stil', 'stor'):
        for n in sys.argv[3:]: I = billede(int(n)); cv2.imwrite(f'{sys.argv[2]}{int(n):04d}.png', cv2.resize(I, (270, 480), interpolation=cv2.INTER_AREA) if m == 'stil' else I)
    elif m == 'del':
        a, b, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(billede(i).tobytes())
        p.stdin.close(); p.wait()

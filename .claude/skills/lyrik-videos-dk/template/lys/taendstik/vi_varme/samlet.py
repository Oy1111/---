"""python3 samlet.py stills ud.jpg t1 t2 ... | ark ud.jpg [trin] | bid nr antal mappe | et t ud.png"""
import sys, subprocess, time
from vv import *
from vv import _n
D = 4          # filmen begynder 4 billeder før sin egen nultid, så lyden slipper før s'et i "sammen"
import sc, tekst
KLIP = [(0, 's1'), (2.32, 's2'), (4.40, 's2b'), (4.80, 's3'), (6.70, 's4'), (8.86, 's5'), (10.86, 's6'), (13.32, 's7'), (15.12, 's8'), (16.92, 's9a'), (19.02, 's9b'), (21.04, 's10a'), (22.66, 's10b'), (25.22, 's11'), (28.98, 's12'), (33.02, 's13'), (35.26, 's14'), (41.16, 's15'), (43.16, 's16'), (46.94, 's_ud'), (49.22, 's17')]
SKIFT = {'s4': ('pan', .15, .15), 's5': ('ild', .20, .20), 's6': ('ned', .14, .14), 's7': ('braend', .26, .26), 's8': ('klodeur', .14, .24), 's9a': ('viser', .24, .16), 's9b': ('roeg', .16, .20), 's10a': ('blaes', .12, .12), 's10b': ('lys', .10, .16), 's11': ('roeg', .22, .24), 's12': ('aeske', .24, .20), 's13': ('sluk', .16, .20), 's14': ('stik', .16, .18), 's15': ('op', .16, .16), 's16': ('dyk', .18, .14), 's_ud': ('sluk', .10, .04), 's17': ('dyk2', .30, .24)}
rul = lambda L, dx, dy: cv2.warpAffine(L, F([[1, 0, dx], [0, 1, dy]]), (W, H), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REFLECT)
def skift(n, A, B, k, t):
    X, Y = gitter(); bu = math.sin(math.pi * k)
    if n in ('pan', 'blaes', 'ned', 'op'):
        e = blod(k); L_ = W if n in ('pan', 'blaes') else H; o = int(round(L_ * e)); sg = -1 if n == 'op' else 1; v = max(1, int(.42 * L_ * 6 * k * (1 - k) * .30)); O = np.empty_like(A)
        if n in ('pan', 'blaes'): O[:, :W - o] = A[:, o:]; O[:, W - o:] = B[:, :o]; return cv2.blur(O, (v, 1), borderType=cv2.BORDER_REFLECT)
        if sg > 0: O[:H - o] = A[o:]; O[H - o:] = B[:o]
        else: O[o:] = A[:H - o]; O[:o] = B[H - o:]
        return cv2.blur(O, (1, v), borderType=cv2.BORDER_REFLECT)
    sk = lambda q, z, vx, vy: cv2.remap(q, X * z + F(vx), Y * z + F(vy), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    def ildkant(d, b1, b2, br):          # d = afstand til kanten i px (minus = det nye billede)
        e = np.exp(-(d / br) ** 2) * np.clip(b2 * 1.7 - .05 + .3 * b1, 0, 1.5); return (1 - .5 * np.clip(e, 0, 1))[..., None], e[..., None] * F((3.2, .95, .15)) + (np.clip(e - .55, 0, 1) * 4.2)[..., None] * F((1., .72, .34))
    if n == 'ild': b1, b2 = sk(_n(1), .5, 0, 420 * k), sk(_n(3), .6, 60, 240 + 700 * (1 - k)); d = X - (-420 + (W + 840) * k + (b1 - .5) * 330 + (Y - 960) * .10); m = np.clip(-d / 60 + .5, 0, 1)[..., None]; g, e = ildkant(d, b1, b2, 200); return (A * (1 - m) + B * m) * g + e
    if n == 'lys': b1, b2 = sk(_n(2), .5, 0, 380 * k), sk(_n(3), .6, 60, 240 + 700 * (1 - k)); r = np.hypot(X - 540, (Y - 1240) * .86); d = r - (-260 + 1900 * ud(k)) + (b1 - .5) * 420; m = np.clip(-d / 70 + .5, 0, 1)[..., None]; g, e = ildkant(d, b1, b2, 230); return (A * (1 - m) + B * m) * g + e * (1 - k * .3)
    if n == 'braend':
        n1 = cv2.resize(_n(2), (W, H), interpolation=cv2.INTER_LINEAR); n2 = cv2.resize(_n(3), (W, H)); v = .60 * n1 + .18 * n2 + .32 * np.hypot((X - 540) / 760, (Y - 1010) / 1180); q = k * 1.32 - .10; m = np.clip((q - v) / .012, 0, 1)[..., None]; g = np.exp(-np.abs(v - q - .012) / .016); sv = np.clip((v - q) / .10, 0, 1); return A * (1 - m) * (.08 + .92 * sv ** .7)[..., None] + B * m + (g * (1 - m[..., 0] * .6))[..., None] * F((3.8, 1.1, .16))
    if n == 'klodeur':
        r = mix(1300, 400, ud(k / .42)) if k < .42 else mix(400, 26, blod((k - .42) / .58)); z = 1. if k < .42 else r / 400; y_ = 1140 + 95 * blod(k); q = zoom(A, max(z, .05), 540, 1140, 0, y_ - 1140); m = np.clip((r - np.hypot(X - 540, Y - y_)) / 2 + .5, 0, 1)[..., None]; return zoom(B, 1 + .5 * (1 - ud(k)), 540, 1235, rot=40 * (1 - ud(k))) * (.25 + .75 * k) * (1 - m) + q * m
    if n == 'viser':
        a = (np.arctan2(X - 540, -(Y - 1235)) % 6.2832) / 6.2832; e = k * 1.03 - .015; m = np.clip((e - a) * 300, 0, 1)[..., None]; r = np.hypot(X - 540, Y - 1235); d = np.abs(a - e) * 6.28 * r; g = np.exp(-d / 13) * (r > 20) * (a >= e - .02) * bu ** .3; return A * (1 - m) + B * m + g[..., None] * F((3.2, 1.1, .2))
    if n == 'roeg':
        n1, n2 = sk(_n(1), .40, 0, 60 + 260 * k), sk(_n(2), .55, 300 - 160 * k, 100 + 520 * k); d = .6 * n1 + .4 * n2; m = np.clip((k * 1.6 - .30 - (1 - Y / H) * .25 - (d - .5) * .8) / .35, 0, 1)[..., None]; D = np.clip(bu ** .7 * (.30 + 1.45 * d), 0, .97)[..., None]; q = .5 * (cv2.GaussianBlur(cv2.resize(A, (54, 96), interpolation=cv2.INTER_AREA), (0, 0), 9) + cv2.GaussianBlur(cv2.resize(B, (54, 96), interpolation=cv2.INTER_AREA), (0, 0), 9)); q = cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC); return (A * (1 - m) + B * m) * (1 - D) + D * (F((.045, .055, .062)) + q * 1.5) * (.35 + 1.1 * n2 * n1 + .5 * n2)[..., None]
    if n == 'aeske':
        w_ = 1500; x = W + 40 - (W + 80 + w_) * k; O = np.where((X < x + w_ / 2)[..., None], A, B); T = np.rot90(sc.strygeflade(1920, 1500)).copy() if False else sc.strygeflade(1500, 1920); hj = [(x, -10), (x + w_, -10), (x + w_, H + 10), (x, H + 10)]; sh = np.clip(1 - np.maximum(x - X, X - x - w_) / 90, 0, 1) * ((X < x) | (X > x + w_)); O = O * (1 - .7 * sh)[..., None]; v = (.30 + .75 * np.exp(-((X - x - w_ * .5) / 520) ** 2))[..., None] * F((1, .78, .56)) * 1.5; plade(O, T, hj, v.astype(f32)); return cv2.blur(O, (90, 1))
    if n == 'sluk': a, b = max(0, 1 - 2 * k) ** 1.5, max(0, 2 * k - 1) ** .9; return A * a + B * b
    if n == 'stik':
        y = -900 + (H + 1800) * k; m = np.clip((y + (X - 540) * .30 - Y) / 6 + .5, 0, 1)[..., None]; O = A * (1 - m) + B * m; an = math.atan(.30); P = [(540 - math.cos(an) * 1500, y - math.sin(an) * 1500), (540 + math.cos(an) * 480, y + math.sin(an) * 480)]; stik(O, P, 430, [lampe(300, -200, 900, (1, .75, .5), 1.4, 1500)], hoved=BLAA, seed=4, slor=16); return cv2.blur(O, (1, 60))
    if n == 'dyk': cy = 880; za = 1 + 5.5 * k ** 2.2; m = blod(d_(k, .52, .78)); return zoom(A, za, 540, cy) * (1 - m) * (1 - .8 * d_(k, 0, .4) * np.clip((900 - np.arange(H)) / 300., 0, 1))[:, None, None] + zoom(B, 1.25 - .25 * ud(k), 540, 1100) * m + (bu ** 2.2 * np.exp(-((X - 540) ** 2 + (Y - 1150) ** 2) / 420. ** 2))[..., None] * F((1.6, .55, .10))
    if n == 'dyk2': za = 1 + 6 * k ** 2; m = blod(d_(k, .45, .80)); return zoom(A, za, 556, 1585) * (1 - m) * (1 - k) ** 1.6 + B * m * blod(d_(k, .4, 1.)) + (bu ** 3) * F((.10, .03, .005))
    raise KeyError(n)
def scene(t):
    for i, (t0, n) in enumerate(KLIP):
        s = SKIFT.get(n)
        if s and t0 - s[1] <= t < t0 + s[2]: return skift(s[0], getattr(sc, KLIP[i - 1][1])(t), getattr(sc, n)(t), (t - t0 + s[1]) / (s[1] + s[2]), t)
    i = max(i for i, q in enumerate(KLIP) if q[0] <= t); return getattr(sc, KLIP[i][1])(t)
def billede(t):
    t = float(t) % TOTAL
    L = scene(t); p = 2 * math.pi / TOTAL; ro = 0 if t > 53.9 else 1; h = .010 * hop(t, 1, 6.5); L = zoom(L, 1.006 + h, 540, 1150, 2.2 * math.sin(p * 21 * t) + 1.2 * math.sin(p * 47 * t), 2.0 * math.sin(p * 17 * t + 1) + 1.0 * math.sin(p * 39 * t), .10 * math.sin(p * 13 * t))
    k = mk(t, (2.32, 0.), (2.70, 1.), (4.40, 1.), (4.78, 0.)); al = 1 - d_(t, 53.74, 53.88) if t > 40 else d_(t, .55, .8); termo(L, t, k, al, lys=.85) if al > 0 else None
    I = fremkald(L, t, **sc.KAM); I = tekst.skrift(I, tekst.LIN, t, lys=.95 + .05 * flak(t, 7), skygge=.8, falm=.13)
    vandmaerke(I); maerkat(I, 'POV: to tændstikker i samme æske', t, til=4.05, fra=.35); return np.clip(I, 0, 1)
u8 = lambda I: (np.clip(I, 0, 1) * 255 + .5).astype(np.uint8)
def _f(a): t, w = a; I = u8(billede(t))[..., ::-1]; I = cv2.resize(I, (w, w * 16 // 9), interpolation=cv2.INTER_AREA); cv2.putText(I, f'{t:.2f}', (6, w * 16 // 9 - 8), 0, .5, (90, 255, 90), 1, cv2.LINE_AA); return I
def ark(ud_, T, w=324, n=8):
    from multiprocessing import Pool
    with Pool(4) as p: q = p.map(_f, [(t, w) for t in T], 1)
    n = min(n, len(q)); q += [np.zeros_like(q[0])] * (-len(q) % n); cv2.imwrite(ud_, np.vstack([np.hstack(q[i:i + n]) for i in range(0, len(q), n)]))
if __name__ == '__main__':
    a0 = time.time(); m = sys.argv[1]
    if m == 'stills': ark(sys.argv[2], [float(x) for x in sys.argv[3:]], int(os.environ.get("BR", 432)), int(os.environ.get("KOL", 6)))
    elif m == 'et': cv2.imwrite(sys.argv[3], u8(billede(float(sys.argv[2])))[..., ::-1])
    elif m == 'ark': a, b, d = map(float, sys.argv[3:6]); ark(sys.argv[2], list(np.arange(a, b, d)))
    elif m == 'bid':
        i, n, ma = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; f0, f1 = N * i // n, N * (i + 1) // n; ud_ = f'{ma}/b{i:02d}.mp4'
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', ud_ + '.tmp.mp4'], stdin=subprocess.PIPE)
        for f in range(f0, f1): p.stdin.write(u8(billede((f - D) / FPS)).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.replace(ud_ + '.tmp.mp4', ud_)
    print(m, round(time.time() - a0, 1), 's')

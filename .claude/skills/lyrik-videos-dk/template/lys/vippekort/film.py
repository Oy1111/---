"""fake det. som ét vippekort. python3 film.py stills ud.jpg t1 t2 ... | ark ud.jpg antal | del a b ud.mp4"""
import os, sys, subprocess
from vaeg import *
import scener as Z
SC = [(0., s1), (8.06, s2), (11.86, s3), (15.42, s4), (19.42, s5), (21.72, s6), (25.50, s7), (29.52, s8), (32.25, s9), (34.70, s9b), (35.64, s9c), (36.60, s10), (40.52, s11), (44.50, s12), (47.02, s13)]
NAVN = [f.__name__ for _, f in SC]
def nr(t): return max(i for i, (a, _) in enumerate(SC) if t >= a - 1e-6)
BOLD = [(963, 1482), (623, 1444)]                                                                              # fodbolden i hund_b og kompassets midte, i kortets maal
OV = [(8.06, 'vend', 'y', .44), (11.86, 'kast', (1, -.25), .36), (15.42, 'dyk', BOLD, .34), (19.42, 'slam', 9, .26), (21.72, 'skub', (-1, 0), .32), (25.50, 'skub', (0, -1), .34), (29.52, 'lameller', 0, .46), (34.70, 'slam', -8, .22), (35.64, 'slam', 7, .22), (36.60, 'kast', (-1, -.1), .32), (40.52, 'bid', 0, .44), (44.50, 'vend', 'x', .40)]
def ny(t): L = bord() * 1.; return L
def en(i, t, L=None, **m): return laegkort(ny(t) if L is None else L, SC[i][1](t), **m)
def sloer(L, dx, dy):
    nx, ny_ = int(abs(dx)) | 1, int(abs(dy)) | 1; return cv2.blur(L, (nx, ny_), borderType=cv2.BORDER_REFLECT) if nx > 2 or ny_ > 2 else L
def zoom(B, z, x, y, sl=0., ud_=None):
    """gaa taet paa punktet (x, y), og flyt det hen til ud_"""
    X, Y = ud_ or (x, y); f = lambda q: cv2.warpAffine(B, f32([[q, 0, X - q * x], [0, q, Y - q * y]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); return f(z) if sl < .01 else sum(f(z * (1 + sl * (i / 6 - .5))) for i in range(7)) / 7
def _bid(u):
    """tre bid taget af kortet med taender i kanten. u 0-1. 1 = kortet er vaek"""
    X, Y = gitter(); d = np.full((H, W), 9e3, f32); n = min(3, int(u * 3.999))
    for k in range(n + 1 if u > 0 else 0):
        cy = (700, 1420, 960)[min(k, 2)]; cx = W + 120 - 430 * k; R = (430, 560, 900)[min(k, 2)] if k < 3 else 2400
        a = np.arctan2(Y - cy, X - cx); r = np.hypot(X - cx, Y - cy); d = np.minimum(d, r - R - 22 * np.abs(np.sin(a * (11 if k < 2 else 19))))
    return d
def raa(t):
    i = nr(t)
    for T0, art, p, d in OV:
        u = (t - (T0 - d * .5)) / d
        if not 0 <= u <= 1: continue
        j = max(k for k, (a, _) in enumerate(SC) if a <= T0 + 1e-6); a, b = j - 1, j
        if art == 'vend':
            v = 180 * blod(u); z = 1 - .22 * math.sin(math.pi * u); n = 'ry' if p == 'y' else 'rx'; L = ny(t); return en(a, t, L, z=z, **{n: min(v, 80)}) if v < 90 else en(b, t, L, z=z, **{n: max(v - 180, -80)})        # aldrig helt paa kant, saa bordet ikke staar tomt
        if art == 'kast':
            L = en(b, t, z=.90 + .10 * ud(u), dim=.45 + .55 * blod(u)); e = ind((u + .25) / 1.25); return sloer_kort(L, a, t, p, e)
        if art == 'slam':
            e = u / .55 if u < .55 else 1; L = en(a, t, dim=1 - .35 * min(1, e)); q = 1 - ind(e)
            if u < .55: return en(b, t, L, z=1 + .9 * q, rz=p * q, y=-500 * q * q, skygge=(60 * q + 6, 110 * q + 10, 24 + 70 * q, .7)) if u > .05 else L
            k = math.exp(-9 * (u - .55)) * math.cos(20 * (u - .55)); return en(b, t, L, z=1 - .025 * k, rz=p * .10 * k)
        if art == 'skub':
            e = blod(u); f = 1240 if p[0] else 2200; s = 4 * u * (1 - u); L = en(a, t, x=p[0] * f * e, y=p[1] * f * e); L = en(b, t, L, x=-p[0] * f * (1 - e), y=-p[1] * f * (1 - e)); return sloer(L, 120 * s * p[0], 190 * s * p[1])
        if art == 'dyk':
            (ax, ay), (bx, by) = [(x - 60, y - 106) for x, y in p]
            if u < .5: k = ind(u / .5); return zoom(en(a, t), math.exp(1.53 * k), ax, ay, .10 * k, (mix(ax, bx, k), mix(ay, by, k)))
            k = 1 - ud((u - .5) / .5); return zoom(en(b, t), math.exp(.72 * k), bx, by, .08 * k)
        if art == 'lameller':
            A, B = en(a, t), en(b, t); n = 9; w = W // n; L = np.empty_like(A)
            for k in range(n):
                v = math.pi * blod(kl((u * 1.45 - .45 * k / (n - 1)) )); c = math.cos(v); Q = A if c > 0 else B; c = max(.02, abs(c)); s = Q[:, k * w:(k + 1) * w]; ww = max(2, int(round(w * c))); r = cv2.resize(s, (ww, H), interpolation=cv2.INTER_AREA) * (.35 + .65 * c); o = np.zeros_like(s) + .003; x0 = (w - ww) // 2; o[:, x0:x0 + ww] = r + .10 * (1 - c) * c; L[:, k * w:(k + 1) * w] = o
            return L
        if art == 'bid':
            A, B = en(a, t), en(b, t, dim=.5 + .5 * blod(u)); D = _bid(u); m = np.clip(D + .5, 0, 1)[..., None]; g = (1 - .7 * np.exp(-np.clip(-D, 0, None) / 46) * (D < 0))[..., None]; kant = np.clip(1 - np.abs(D - 5) / 6, 0, 1)[..., None]; return B * g * (1 - m) + (A * (1 - .6 * kant) + kant * f32((.62, .60, .55)) * .6) * m
    if NAVN[i] == 's13': return s13(t)
    return en(i, t)
def sloer_kort(L, a, t, p, e):
    """kortet bliver smidt vaek over det naeste"""
    return en(a, t, L, x=p[0] * 1750 * e, y=p[1] * 1500 * e + 200 * e * e, rz=34 * e * p[0], ry=26 * e, z=1 + .16 * math.sin(math.pi * min(1, e * 1.2)), skygge=(40 * e + 8, 90 * e + 14, 20 + 70 * e, .7))
SLAG = [(1.03, 9), (2.80, 7), (4.55, 9), (9.46, 10), (13.36, 11), (18.60, 13), (19.45, 15), (20.52, 9), (22.54, 9), (24.07, 9), (26.24, 10), (27.92, 12), (30.10, 9), (33.80, 12), (34.72, 14), (35.66, 14), (37.60, 9), (39.45, 13), (40.92, 9), (42.74, 9), (45.09, 11), (48.84, 11), (49.34, 9), (52.14, 7), (52.6, 7), (53.06, 7)]
NOTE = 'POV: du vipper kortet og ser sandheden'
def billede(n, note=True):
    t = n / FPS; B = raa(t); s = sum(a * math.exp(-11 * (t - b)) * math.cos(52 * (t - b)) for b, a in SLAG if 0 <= t - b < .45)
    if abs(s) > .35: B = cv2.warpAffine(B, f32([[1.006, 0, -3.2 + .35 * s], [0, 1.006, -5.8 + s]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    I = fremkald(np.ascontiguousarray(B, f32), t, eks=1.12, gloed=.07, vig=.55, korn=.036)
    if note and t < 4.0: I = maerkat(I, NOTE, t, 3.95, 1600)
    return vandmaerke(I)
if __name__ == '__main__':
    from multiprocessing import Pool
    a = sys.argv[1:]
    if a[0] in ('stills', 'ark'):
        ts = [float(x) for x in a[2:]] if a[0] == 'stills' else [TOT * (i + .5) / int(a[2]) for i in range(int(a[2]))]; b = int(os.environ.get('B', 360 if a[0] == 'stills' else 200))
        def g(t):
            try: I = (np.clip(billede(int(round(t * 30))), 0, 1)[..., ::-1] * 255).astype(np.uint8)
            except Exception as e: import traceback; print(t, traceback.format_exc()[-400:], flush=True); I = np.zeros((H, W, 3), np.uint8)
            os.environ.get('FULD') and cv2.imwrite(f"{os.environ['FULD']}_{t:.2f}.png", I); J = cv2.resize(I, (b, int(b * 16 / 9)), interpolation=cv2.INTER_AREA); cv2.putText(J, f'{t:.2f}', (6, 18), 0, .5, (0, 0, 0), 3, 16); cv2.putText(J, f'{t:.2f}', (6, 18), 0, .5, (80, 255, 255), 1, 16); return J
        with Pool(int(os.environ.get('P', 4))) as p: R = p.map(g, ts, chunksize=1)
        k = int(os.environ.get('K', 6)); R += [np.zeros_like(R[0])] * (-len(R) % k); cv2.imwrite(a[1], np.vstack([np.hstack(R[i:i + k]) for i in range(0, len(R), k)]), [1, 90])
    if a[0] == 'del':
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', a[3]], stdin=subprocess.PIPE)
        for n in range(int(a[1]), int(a[2])): p.stdin.write((np.clip(billede(n), 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait()

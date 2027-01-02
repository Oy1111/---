"""Buongiorno som et trylleshow. python3 film.py stills ud.jpg t1 t2 ... | ark ud.jpg antal | del a b ud.mp4"""
import os, sys, subprocess
from verden import *
import verden as V, sc1, sc2
SC = [(0., sc1.s01), (3.84, sc1.s02), (7.50, sc1.s03), (10.98, sc1.s04), (12.88, sc1.s05), (15.22, sc1.s06), (16.50, sc1.s07), (18.42, sc1.s08), (22.30, sc2.s09), (24.20, sc2.s10), (26.0, sc2.s11), (29.72, sc2.s12), (31.62, sc2.s13), (33.32, sc2.s14), (35.93, sc2.s15), (37.03, sc2.s16), (38.98, sc2.s17), (40.78, sc2.s18), (42.24, sc2.s19), (44.50, sc2.s20), (47.62, sc2.s21), (52.18, sc2.s22), (TOT, None)]
def nr(t): return max(i for i, (a, _) in enumerate(SC) if t >= a - 1e-6)
def scene(i, t): return SC[i][1](t)
def zoom(B, z, x, y, sl=0.):
    """ind mod (x, y); sl = zoomsloer"""
    f = lambda q: cv2.warpAffine(B, f32([[q, 0, x * (1 - q)], [0, q, y * (1 - q)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); return f(z) if sl < .01 else sum(f(z * (1 + sl * (i / 6 - .5))) for i in range(7)) / 7
def skub(B, dx, dy, sl):
    O = cv2.warpAffine(B, f32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REFLECT); n = int(abs(sl)) | 1; return O if n < 3 else cv2.blur(O, (n, 1) if dx or not dy else (1, n))
# ---------------------------------------------------------------- overgangene: (tid, slags, hvor)
OV = [(3.84, 'silke', 0, 1), (7.50, 'pisk', (0, -1)), (12.88, 'stoed', (540, 1250)), (16.50, 'silke', 1, 2), (18.42, 'gul', (742, 1420), (540, 1330)), (22.30, 'pisk', (0, 1)), (24.20, 'silke', 2, 3), (26.0, 'gul', (540, 700), (560, 1330)), (29.72, 'iris', (540, 1415)), (31.62, 'pisk', (-1, 0)), (35.93, 'pisk', (-1, 0)), (37.03, 'stoed', (470, 1330)), (38.98, 'blink',), (40.78, 'pisk', (0, 1)), (42.24, 'stoed', (420, 1400)), (47.62, 'pisk', (1, 0)), (52.18, 'silke', 0, 2)]
def raa(t):
    i = nr(t); B = None
    for o in OV:
        T0, art = o[0], o[1]; u = (t - T0) * FPS                                                               # billeder fra klippet
        if art == 'silke' and -6.01 <= u <= 6.5: B = scene(i, t); fej(B, round(10.3 + u), o[2], o[3]); return B
        if art == 'pisk' and -3.01 <= u < 4:
            k = ind((u + 4) / 4) if u < 0 else 1 - ud((u + 1) / 4.4); d = k * (.55 if u < 0 else .42) * (1 if u < 0 else -1); dx, dy = o[2][0] * W * d, o[2][1] * H * d; return skub(scene(i, t), dx, dy, 190 * k if o[2][0] else 260 * k)
        if art == 'stoed' and -4.01 <= u < 4: return zoom(scene(i, t), 1 + 1.5 * ((u + 5) / 5) ** 2, *o[2], .10 * (u + 5) / 5) if u < 0 else zoom(scene(i, t), 1 + .30 * (1 - ud((u + 1) / 5)), *o[2], .10 * (1 - (u + 1) / 5))
        if art == 'gul' and -6.01 <= u < 7: return zoom(scene(i, t), 1 + 9 * ((u + 7) / 6.5) ** 3, *o[2], .06) if u < 0 and T0 < 20 else scene(i, t) if u < 0 else zoom(scene(i, t), 1 + 3.6 * (1 - ud((u + .6) / 7.6)) ** 1.3, *o[3], .05 * (1 - u / 7))
        if art == 'iris' and 0 <= u < 9:
            A, C = scene(i - 1, t), scene(i, t); r = 30 + 1350 * blod((u + .7) / 9.5); xx, yy = silke._g(W, H); d = np.hypot(xx - o[2][0], yy - o[2][1]); m = np.clip(r - d, 0, 1)[..., None]; g = (1 - .8 * np.exp(-np.clip(d - r, 0, None) / 50))[..., None]; kant = np.clip(1 - np.abs(d - r - 7) / 9, 0, 1)[..., None]; A = A * g * (1 - .5 * (u / 9)); return (A * (1 - m) + C * m) * (1 - kant) + kant * f32((.75, .70, .58)) * (.45 + .55 * np.clip((o[2][0] - xx) / 900 + .5, 0, 1))[..., None]
        if art == 'blink' and -4.01 <= u < 5:
            k = (u + 5) / 5 if u < 0 else 1 - (u + 1) / 6; k = blod(k); B = scene(i, t); xx, yy = silke._g(W, H); h = 1180 * (1 - k); q = 1 - np.clip(((xx - 540) / 900) ** 2, 0, 1); m = np.clip((h * q - np.abs(yy - 1060)) / 16 + .5, 0, 1); laag = (f32((.020, .034, .15)) + f32((.62, .58, .50)) * np.exp(-np.abs(np.abs(yy - 1060) - h * q) / 110)[..., None]) * (.75 + .25 * stoej(W, H, 5, 3))[..., None]; return B * m[..., None] + laag * (1 - m[..., None])
    return scene(i, t)
def finale(B, t):
    """silken, der daekker alt foer BUONGIORNO, og silken, der aabner filmen"""
    if t < .36: fej(B, 9 + round(t * FPS))
    if 44.13 <= t < 45.1: fej(B, round((t - 44.1333) * FPS), 1, 99)
    return B
SLAG = [(1.43, 9), (2.37, 9), (5.12, 11), (6.96, 9), (8.80, 11), (10.67, 10), (11.62, 11), (12.30, 9), (13.97, 9), (14.31, 11), (15.50, 14), (17.57, 12), (19.18, 15), (21.28, 9), (23.08, 9), (23.64, 11), (24.94, 7), (28.20, 15), (29.16, 7), (30.46, 10), (32.33, 9), (34.13, 11), (35.3, 8), (37.37, 9), (37.89, 9), (40.19, 9), (41.53, 12), (43.51, 13), (44.99, 13), (45.47, 10), (48.01, 9), (49.40, 9), (50.78, 9), (52.40, 12)]
def billede(n, note=True):
    t = n / FPS; B = finale(raa(t), t); s = sum(a * math.exp(-11 * (t - b)) * math.cos(52 * (t - b)) for b, a in SLAG if 0 <= t - b < .45)
    if abs(s) > .35: B = cv2.warpAffine(B, f32([[1.006, 0, -3.2 + .35 * s], [0, 1.006, -5.8 + s]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    m = d_(t, 44.9, 45.0) * (1 - d_(t, TOT - .5, TOT)); I = fremkald(np.ascontiguousarray(B, f32), t, eks=mix(1.35, 1.18, m), gloed=.08, vig=mix(.75, .5, m), korn=.032)
    if note and t < 4.0: I = maerkat(I, 'POV: han tryller dig væk fra festen', t, 3.95, 1600)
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

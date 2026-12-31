"""ORANGE PAPIR: hele filmen er eet kamera langs et papirpanorama. python3 film.py stills ud.jpg t1 t2 ... | ark ud.jpg n | del a b ud.mp4"""
from verden import *
from scipy.interpolate import PchipInterpolator
import steder1 as A
try: import steder2 as B
except ImportError: B = None
KAM = [(0, -36, 1.02, 0), (3.50, 34, 1.06, 0), (4.35, 1440, 1.0, 0), (6.95, 1540, 1.05, 0), (7.45, 2960, 1.0, 0), (10.15, 3060, 1.04, 0), (10.95, 4560, 1.0, 0), (14.2, 4670, 1.05, 0), (14.85, 6060, 1.0, 0), (17.15, 6160, 1.05, 0), (17.75, 7460, 1.0, 0), (21.15, 7560, 1.05, 0), (21.85, 8960, 1.0, 0), (24.75, 9050, 1.05, 0), (25.45, 10378, 1.0, 0), (29.40, 10424, 1.04, 0), (29.90, 11960, 1.0, 0), (30.75, 12030, 1.04, 0), (31.02, 13330, 1.0, 0), (31.32, 13520, 1.0, 0), (31.86, 13600, 1.02, 0), (32.45, 14690, 1.0, 0), (33.95, 14770, 1.05, 0), (34.45, 16180, 1.0, 0), (37.05, 16270, 1.05, 0), (37.45, 17640, 1.0, 0), (37.92, 17740, 1.0, 0), (38.32, 18290, 1.0, 0), (40.05, 18420, 1.04, 0), (40.50, 19820, 1.0, 0), (40.98, 19940, 1.0, 0), (41.45, 21110, 1.0, 0), (41.95, 21240, 1.0, 0), (42.90, 22900, 1.0, 0), (43.40, 23200, 1.0, 0), (45.15, 23260, 1.05, 0), (45.50, 24880, 1.0, 0), (47.05, 24960, 1.05, 0), (47.50, 26180, 1.0, 0), (48.00, 26330, 1.0, 0), (49.05, 27180, 1.0, 0), (49.52, 26988, .57, 0), (49.98, 27010, .555, 0), (50.42, 29270, 1.0, 0), (52.45, 29325, 1.04, 0), (TOT, RING - 36, 1.02, 0)]
_k = np.array([(a - TOT, x - RING, z, y) for a, x, z, y in KAM[-4:-1]] + KAM + [(a + TOT, x + RING, z, y) for a, x, z, y in KAM[1:4]]); _f = [PchipInterpolator(_k[:, 0], _k[:, i]) for i in (1, 2, 3)]
STOED = [(2.44, 7), (2.81, 12), (5.38, 10), (6.33, 14), (9.52, 10), (11.67, 8), (16.56, 14), (18.62, 7), (20.12, 14), (23.95, 12), (28.161, 10), (29.772, 20), (30.15, 10), (32.44, 8), (34.56, 6), (35.74, 9), (36.10, 9), (36.60, 11), (37.46, 8), (39.41, 12), (43.47, 16), (43.92, 9), (46.20, 12), (47.90, 8), (51.14, 7)]
def kamera(t):
    cx, z, cy = (float(f(t)) for f in _f); p, n = takt(t); stille = 20.1 < t < 28.1; z *= 1 + (.004 if stille else .011) * math.exp(-8 * p); s = sum(a * math.exp(-11 * (t - b)) * math.cos(52 * (t - b)) for b, a in STOED if 0 <= t - b < .5); return cx, z, cy, s
STED = [(0, 1250, A.butik), (1500, 1150, A.brev), (3000, 1500, A.larm), (4600, 1150, A.by), (6100, 1000, A.varme), (7500, 1500, A.havnebad)] + (B.STED if B else [])
# det orange ark flyver selv fra sted til sted: (fra, til, hvorfra, hvortil, stoerrelse foer og efter, bue)
FLUGT = [(3.62, 4.62, (0, 1130), (1500, 1040), 170, 120, -330), (7.0, 8.0, (1520, 1030), (2700, 1120), 230, 160, -330), (10.05, 11.15, (3000, 1120), (4580, 1330), 200, 170, -420), (14.15, 15.0, (4580, 780), (5890, 1440), 210, 80, -260), (17.05, 17.9, (6330, 1000), (7790, 650), 170, 130, -300), (21.15, 21.95, (7790, 650), (8764, 960), 150, 170, -260), (24.72, 25.55, (9000, 980), (10440, 570), 190, 160, -320), (29.42, 29.95, (10480, 1300), (12000, 1080), 170, 230, -300), (30.72, 31.08, (12000, 1300), (13240, 960), 180, 90, -260), (31.95, 32.45, (13900, 960), (14700, 1240), 90, 190, -340), (33.92, 34.42, (14700, 1000), (16180, 1290), 230, 110, -360), (37.02, 37.45, (16200, 1290), (17690, 800), 150, 170, -330), (45.12, 45.55, (23200, 900), (24630, 1220), 280, 130, -300), (46.98, 47.45, (24630, 1220), (26260, 1180), 130, 190, -320), (49.92, 50.4, (27000, 1200), (29300, 850), 150, 300, -300), (52.42, TOT + .62, (29300, 760), (RING, 1200), 330, 36, -230)]
def scene(T, t, forhaand=True):
    T.slag = takt(t)
    cx, z, cy, s = kamera(t); himmel(T, t, cx, W); T.save(); T.flyt(540, 1000); T.stor(z); T.flyt(-540, -1000 - cy + s)
    wx = None; huse(T, t, cx, 36, 1330, 3, mix_(LYS, (58, 55, 52), nat(t)), 30, (260, 520)); huse(T, t, cx, 60, 1500, 8, mix_(MIDT, (46, 43, 41), nat(t)), 44, (180, 400)); jord(T, t, cx, wx)
    T.save(); T.flyt(540 - cx, 0)
    for x, r, f in STED:
        for o in (0, RING):
            if abs(x + o - cx) < r + 640 / z: T.save(); T.flyt(o, 0) if o else None; f(T, t - (TOT if o else 0), *([] if f is A.butik else [x])); T.restore()
    for a, b, p, q, s0, s1, bu in FLUGT:
        for o in (0, TOT):
            if a <= t + o <= b: T.save(); T.flyt(-RING if o else 0, 0); flugt(T, t + o, a, b, p, q, s0, s1, bu); T.restore()
    T.restore(); T.restore(); return cx
def mix_(a, b, k): return tuple(int(mix(p, q, k)) for p, q in zip(a, b))
def billede(n, note=True):
    t = n / 30; T = Teg(); cx = scene(T, t); k = nat(t); v = abs(float(_f[0](t + .016) - _f[0](t - .016)))          # px pr. billede
    lp = (300 + 120 * math.sin(t * .5) * 0, 330); L = lys(T, lp, mix3((1., .965, .90), (1.0, .93, .86), k), mix3((.20, .20, .215), (.115, .125, .155), k), mix(1.08, .98, k), mix(.40, .66, k))
    if v > 26: L = cv2.blur(L, (int(min(150, (v - 18) * .52)) | 1, 1), borderType=cv2.BORDER_REFLECT)
    I = fremkald(L, t, eks=1.42, gloed=.07, graense=.82, korn=.036, vig=.62, sort=.014, tone=((.006, .004, .010), (.012, .004, -.010)))
    if note and t < 3.9: I = maerkat(I, 'POV: fra Strøget til Orange Scene', t, 3.9, 1600)
    return vandmaerke(I)
def mix3(a, b, k): return tuple(mix(p, q, k) for p, q in zip(a, b))
if __name__ == '__main__':
    from multiprocessing import Pool
    a = sys.argv[1:]
    if a[0] in ('stills', 'ark'):
        ts = [float(x) for x in a[2:]] if a[0] == 'stills' else [TOT * (i + .5) / int(a[2]) for i in range(int(a[2]))]; b = float(os.environ.get('B', 360 if a[0] == 'stills' else 200))
        def g(t): I = (np.clip(billede(int(round(t * 30))), 0, 1)[..., ::-1] * 255).astype(np.uint8); os.environ.get('FULD') and cv2.imwrite(f"{os.environ['FULD']}_{t:.2f}.png", I); J = cv2.resize(I, (int(b), int(b * 16 / 9)), interpolation=cv2.INTER_AREA); cv2.putText(J, f'{t:.2f}', (6, 18), 0, .5, (0, 0, 0), 3, 16); cv2.putText(J, f'{t:.2f}', (6, 18), 0, .5, (0, 255, 255), 1, 16); return J
        with Pool(4) as p: R = p.map(g, ts, chunksize=1)
        k = int(os.environ.get('K', 6)); R += [np.zeros_like(R[0])] * (-len(R) % k); cv2.imwrite(a[1], np.vstack([np.hstack(R[i:i + k]) for i in range(0, len(R), k)]), [1, 90])
    if a[0] == 'del':
        import subprocess
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', a[3]], stdin=subprocess.PIPE)
        for n in range(int(a[1]), int(a[2])): p.stdin.write((np.clip(billede(n), 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait()

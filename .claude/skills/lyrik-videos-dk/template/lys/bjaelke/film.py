"""BJAELKEN. python3 film.py stills ud.jpg t1 t2 ... | ark ud.jpg n | del a b ud.mp4"""
from sc2 import *
import sc1
def nul(T, t): pass
# (sted, hvornaar arket kommer, hvor laenge, fra hvilken side, arkets kant)
STED = [(s_A, -9, 0, '', None), (s_C, 7.16, .26, 'ned', CREME), (s_D, 11.00, .20, 'h', CREME), (s_E, 14.02, .22, 'op', CREME), (s_G, 20.94, .22, 'v', CREME), (s_H, 24.94, .30, 'op', ROED), (s_I, 27.10, .24, 'h', CREME), (s_J, 31.10, .22, 'v', CREME), (s_K, 34.08, .22, 'op', CREME), (s_L, 38.02, .22, 'ned', CREME), (s_M, 42.80, .20, 'h', CREME), (s_N, 46.30, .22, 'op', CREME), (s_O, 49.58, .22, 'v', CREME), (s_P, 52.46, .34, 'saks', CREME), (None, TOT - .52, .22, 'op', CREME)]
def et(T, t, f):
    """et sted: papiret, og ordene, der hoerer til det"""
    if f is None: f = s_A; t = t - TOT
    f(T, t)
    if f is s_A and 1.6 < t < 4.3: d = T.dh; T.dh = 0; b_A(T, t); T.dh = d                               # den lodrette bjaelke staar bag ordene
    TX[f.__name__](T, t)
def steder(T, t):
    i = max(j for j, q in enumerate(STED) if t >= q[1]); f, a, d, typ, kf = STED[i]
    if i == 0 or t >= a + d: et(T, t, f); return
    g = STED[i - 1][0]; k = (t - a) / d
    dus = lambda: T.z.drawColor(skia.Color(0, 0, 0, 205), skia.BlendMode.kSrcOver)
    if typ == 'saks':                                                                                   # arket er klippet over paa midten og falder til hver sin side
        et(T, t, f); dus(); T.dh = 46; e = k ** 1.7
        for s in (-1, 1): T.save(); T.flyt(s * 760 * e, 260 * e); T.drej(s * 24 * e, 540 + s * 300, 1900); m = kasse(-60 if s < 0 else 540, -60, 600, H + 120, 2, 3); T.klip(m, kf, 30, 9); T.maske(m); et(T, t, g); T.restore()
        T.dh = 0; return
    et(T, t, g); dus(); e = 1 - ud(k); dx, dy = {'op': (0, 1), 'ned': (0, -1), 'h': (1, 0), 'v': (-1, 0)}[typ]; T.save(); T.flyt(dx * e * (W + 40), dy * e * (H + 40)); T.drej(3.2 * e * (1 if typ in ('op', 'v') else -1), 540, 960); T.dh = 44; m = kasse(-40, -40, W + 80, H + 80, 9, 7); T.klip(m, kf, 0, 10); T.maske(kasse(-26, -26, W + 52, H + 52, 9, 8)); et(T, t, f); T.dh = 0; T.restore()
MOERK = (22, 40, 55)
def vaek(t, a): return -1100 * blod(d_(t, a, a + .15))                                                    # ordene bliver trukket op af billedet
def fuck(T, t, a, b, c, d, e, foer=(), r=-2., seed=8, land=None):
    """FUCKED OP LIGESOM JEG ER, med bjaelken over det fraekke"""
    if foer: smaat(T, [(o, q) for o, q in zip(('HUN', 'ER'), foer)], 236, t)
    stort(T, 'FUCKED', 560, t, a, 330); stort(T, 'OP', 752, t, b, 196, 196, ROED); smaat(T, [('LIGESOM', c), ('JEG', d), ('ER', e)], 748, t, x=640)
    if land is None or t >= land: censur(T, *CENS['F1'], t, a + .03 if land is None else -9, r, None, seed)
def tx_A(T, t):
    if t > -.34 and t < 1.3: T.save(); fald(T, 540, 1060, t - .40, 12, 120, 340, 40); dejlig(T, t, -.26, 540, 1060, 960); T.restore()
    if t < .3: return
    k = 1 + .17 * math.exp(-8 * (t - 4.369)) * (t > 4.369); smaat(T, [('HUN', .436), ('ER', .716)], 236, t); dejlig(T, t, .926, 540, 440, 900 * k)
    if t < 4.3: T.save(); T.flyt(1100 * blod(d_(t, 4.04, 4.22)), 0); smaat(T, [('LIGESOM', 1.717), ('JEG', 2.177), ('ER', 3.048)], 742, t); T.restore()
    smaat(T, [('LIGESOM', 5.169), ('JEG', 5.619), ('ER', 6.16)], 742, t)
def tx_C(T, t): fuck(T, t, 7.781, 8.341, 8.632, 9.092, 9.973, (7.371, 7.601), -2.5, 4, 7.87)
def tx_D(T, t): fuck(T, t, 11.244, 11.804, 12.084, 12.544, 13.065, (), 2., 6)
def tx_E(T, t):
    k = 1 + .17 * math.exp(-8 * (t - 18.199)) * (t > 18.199); smaat(T, [('HUN', 14.276), ('ER', 14.526)], 236, t); dejlig(T, t, 14.756, 540, 440, 900 * k, ROED, 236)
    T.save(); T.flyt(1100 * blod(d_(t, 17.90, 18.10)), 0); smaat(T, [('LIGESOM', 15.547), ('JEG', 16.027), ('ER', 16.878)], 742, t, h=236); T.restore(); smaat(T, [('LIGESOM', 18.989), ('JEG', 19.47), ('ER', 19.99)], 742, t, h=236)
def tx_G(T, t): fuck(T, t, 21.611, 22.151, 22.452, 22.922, 23.803, (21.201, 21.431), -2., 8)
def tx_H(T, t): fuck(T, t, 25.074, 25.614, 25.914, 26.355, 26.885, (), 2.2, 11)
def tx_I(T, t):
    if t < 29.3: T.save(); T.flyt(0, vaek(t, 29.00)); smaat(T, [('YO', 27.245), ('HUN', 27.465), ('DROPPEDE', 27.615), ('UD', 28.135), ('AF', 28.306)], 236, t); stort(T, 'SKOLEN', 560, t, 28.446, 340, f=ROED); T.restore()
    smaat(T, [('HUN', 29.176), ('HAR', 29.376), ('EN', 29.616)], 236, t); stort(T, "10'ENDE", 530, t, 29.746, 300, f=ROED); stort(T, 'KLASSE', 742, t, 30.196, 210)
def tx_J(T, t):
    if t < 33.1:
        T.save(); T.flyt(0, vaek(t, 32.80)); smaat(T, [('HUN', 31.317), ('ROCKER', 31.537)], 236, t, f=MOERK)
        if t > 31.9: k = 1 + .14 * fj((t - 31.97) * .9, 1.6, 5); T.save(); T.flyt(0, 480); T.stor(1, k); T.flyt(0, -480); stort(T, 'HØJE', 484, t, 32.037, 205, f=MOERK); T.restore(); stort(T, 'HÆLE', 742, t, 32.417, 262, f=ROED)
        T.restore()
    smaat(T, [('OG', 32.947), ('EN', 33.097)], 236, t, f=MOERK); stort(T, 'LOUI', 480, t, 33.257, 250, f=MOERK); stort(T, 'TASKE', 728, t, 33.677, 250, f=ROED)
def tx_K(T, t):
    v = blod(d_(t, 35.92, 36.12))
    if v < 1: T.save(); T.flyt(-1100 * v, 0); smaat(T, [('HUN', 34.338)], 236, t); stort(T, 'BOLLER', 530, t, 34.538, 330); smaat(T, [("IK'", 34.998), ('MED', 35.248), ('NOGEN', 35.458)], 672, t, 118, h=236); T.restore()
    smaat(T, [('JEG', 36.078)], 236, t); stort(T, 'BOLLER', 530, t, 36.258, 330); smaat(T, [('MED', 36.718), ('EN', 36.959)], 716, t, 112, 246, h=236); stort(T, 'MASSE', 720, t, 37.159, 204, 704, ROED, h=238)
def tx_L(T, t):
    if t < 39.85: T.save(); T.flyt(0, vaek(t, 39.60)); smaat(T, [('HUN', 38.219), ('SIGER', 38.409), ('HUN', 38.699)], 236, t); T.restore()
    smaat(T, [('GERNE', 39.76), ('VIL', 39.98), ('VÆRE', 40.18), ('MIN', 40.38)], 236, t); stort(T, 'KÆRESTE', 560, t, 40.58, 320, f=ROED)
def tx_M(T, t):
    if t < 44.7: T.save(); T.flyt(0, vaek(t, 44.42)); smaat(T, [('HUN', 42.981), ('SIGER', 43.191), ('HENDES', 43.661)], 236, t); stort(T, 'EX', 590, t, 44.201, 390); T.restore()
    smaat(T, [('VAR', 44.481), ('EN', 44.761)], 236, t); stort(T, 'NAR', 590, t, 44.901, 390, f=ROED)
def tx_N(T, t): smaat(T, [('OG', 46.472), ('HUN', 46.662), ("IK'", 46.922), ('LÆNGERE', 47.142)], 236, t); smaat(T, [('SNAKKER', 47.522), ('MED', 47.952), ('SIN', 48.163)], 362, t); stort(T, 'FAR', 660, t, 48.413, 320, f=ROED)
def tx_O(T, t): smaat(T, [('NU', 49.783), ('SPREDER', 50.063), ('HUN', 50.523), ('KUN', 50.723)], 236, t, f=MOERK); stort(T, 'BENENE', 560, t, 50.993, 330, f=MOERK); smaat(T, [('FOR', 51.594)], 752, t, 118, 346, MOERK); stort(T, 'MIG', 758, t, 51.824, 210, 660, ROED); censur(T, *CENS['B'], t, 51.03, -2., None, 9)
def tx_P(T, t): smaat(T, [('SE', 52.864), ('OS', 53.184), ('VI', 53.374), ('BARE', 53.574)], 236, t); smaat(T, [('SÅ', 53.774), ('GODT', 53.995), ('ET', 54.325)], 362, t); stort(T, 'PAR', 660, t, 54.485, 320, f=ROED)
TX = dict(s_A=tx_A, s_C=tx_C, s_D=tx_D, s_E=tx_E, s_G=tx_G, s_H=tx_H, s_I=tx_I, s_J=tx_J, s_K=tx_K, s_L=tx_L, s_M=tx_M, s_N=tx_N, s_O=tx_O, s_P=tx_P)
BAR = [(b_A, -9, 7.88), (b_CD, 11.0, 14.24), (b_E, 14.24, 20.95), (b_G, 20.95, 24.98), (b_H, 24.98, 27.24), (b_I, 27.24, 31.34), (b_J, 31.34, 34.10), (b_K, 34.10, 38.02), (b_L, 38.02, 42.98), (b_M, 42.98, 46.50), (b_N, 46.50, 49.78), (b_O, 49.78, 52.50), (b_P, 52.50, TOT - .47), (b_A, TOT - .47, 99)]
SLAG_ = [(.44, 9), (.926, 12), (4.369, 11), (7.781, 11), (8.341, 9), (9.973, 8), (11.244, 12), (11.804, 9), (14.756, 10), (16.03, 7), (18.199, 11), (21.611, 11), (21.90, 8), (23.20, 8), (25.074, 12), (28.446, 15), (30.20, 11), (32.417, 9), (33.257, 13), (36.258, 9), (37.159, 13), (40.58, 11), (41.0, 7), (41.43, 7), (44.201, 9), (44.901, 13), (48.413, 11), (51.05, 9), (51.824, 13), (54.485, 11), (TOT - .1, 8)]
def billede(n, note=True):
    t = n / 30; T = Teg(); T.slag = takt(t); s = sum(a * math.exp(-11 * (t - b)) * math.cos(52 * (t - b)) for b, a in SLAG_ if 0 <= t - b < .5); g = sum(.30 * math.exp(-13 * (t - b)) for b, a in SLAG_ if a >= 11 and 0 <= t - b < .6)
    T.save(); T.flyt(.4 * s, s); steder(T, t)
    for f, a, b in BAR:
        if a <= t < b and not 1.6 < t < 4.3: f(T, t)
    T.restore(); I = fremkald(blitzlys(T, t, g), t, eks=1.42, gloed=.07, graense=.82, korn=.036, vig=.62, sort=.014, maet=.82)
    if note and t < 3.9: I = maerkat(I, 'POV: du har mødt dig selv i pigeudgave', t, 3.9, 1600)
    return vandmaerke(I)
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

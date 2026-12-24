"""de seks prøver i ét klip. python3 samlet.py stills mappe/ n1 n2 ... | del a b navn   (resten: se README)"""
import sti, os, sys, importlib, math
S = sti.ROD + '/'
from lys import *
NAVNE = ['s1', 's2', 's3', 's4', 's5', 's6']; SK = [12 * 60 / 120, 12 * 1657 / 30 / 26 / 4, 16 * 60 / 145, 12 * 60 / 119, 10 * 60 / 96, 8 * 60 / 110]; TOT = sum(SK); N = round(TOT * FPS); FAK = N / FPS / TOT; CUM = np.concatenate([[0], np.cumsum(SK)]) * FAK
_M, _V = {}, {}
def scene(k):
    if k not in _M: _M[k] = importlib.import_module(NAVNE[k]); _V[k] = _M[k].bag(S + 'bolge')
    return _M[k], _V[k]
def raa(k, t): m, V = scene(k); return np.asarray(m.billede(float(np.clip(t, 0, SK[k] - 1e-3)), V), f32)
def sted(n):
    T = (n % N) / FPS; k = int(np.searchsorted(CUM, T + 1e-6, 'right') - 1); return k, (T - CUM[k]) / FAK
X, Y = gitter()
def lodret(I, k):
    """fartsløring op og ned"""
    k = int(k) | 1; return cv2.blur(I, (1, k)) if k > 2 else I
def crt_sluk(I, q):
    """billedet falder sammen til en streg og så en prik, som på et gammelt fjernsyn"""
    O = np.zeros_like(I); a = np.clip(q / .55, 0, 1); b = np.clip((q - .55) / .45, 0, 1); h = max(5, int(H * (1 - a) ** 2.2)); w = max(8, int(W * (1 - b) ** 1.6)); J = cv2.resize(I, (w, h), interpolation=cv2.INTER_AREA); J = np.clip(J * (1 + 2.6 * a) + .75 * a ** 2, 0, 1); y, x = H // 2 - h // 2, W // 2 - w // 2; O[y:y + h, x:x + w] = J; g = cv2.resize(cv2.GaussianBlur(cv2.resize(O, (W // 6, H // 6), interpolation=cv2.INTER_AREA), (0, 0), 7), (W, H)); return np.clip(O + g * (.5 + 1.2 * a) * f32((.8, .92, 1.)), 0, 1) * (1 - .55 * b)
def sne(I, q, n):
    """sne på skærmen: striber rykker sig, og støjen tager over"""
    r = np.random.default_rng(n * 7 + 1); s = np.repeat(np.repeat(np.power(r.random((H // 4, W // 4)).astype(f32), 1.7), 4, 0), 4, 1); y = np.arange(H); ry = (90 * q * np.sin(y / 37. + n) * (r.random(H // 24 + 1)[y // 24] > .55)).astype(int); J = I[y[:, None], (X.astype(int) + ry[:, None]) % W]; m = np.clip(q * 1.25 - .25 * (np.sin(y / 90. + n * 1.7)[:, None] > .4), 0, 1)[..., None]; return J * (1 - m) + (s[..., None] * f32((.80, .86, .92))) * m
def lysind(I, q, x=540., y=760.):
    """lyskasteren rammer linsen"""
    d = np.hypot((X - x) / 540, (Y - y) / 760); g = np.clip(np.exp(-(d / (.15 + 1.9 * q)) ** 2) * (2.6 * q), 0, 1) ** .8; return I + (1 - I) * (g[..., None] * f32((1., .985, .94)))
def billede(n):
    k, t = sted(n); T0, T1 = t, SK[k] - t; e = T1 * FPS / 1. - .0      # billeder tilbage
    I = None
    if k == 0:                                             # 1 mørkekammeret: lyset fra søgelyset klinger af, og til sidst slukkes lampen
        I = raa(0, t); I = lysind(I, .62 * (1 - T0 / .20) ** 1.5) if T0 < .20 else I
        if T1 < .20: I = I * max(.10, (T1 / .20) ** 1.4)
    elif k == 1:                                           # 2 køleskabet: slukkes som et fjernsyn
        I = raa(1, t); I = I * min(1, .25 + T0 / .10) if T0 < .075 else I
        if T1 < .175: I = crt_sluk(I, 1 - T1 / .175)
    elif k == 2:                                           # 3 fjernsynene: sne
        I = raa(2, t)
        if T1 < .17: I = sne(I, 1 - T1 / .17, n)
    elif k == 3:                                           # 4 vandpytten: snen klarer op, og til sidst et rap opad
        I = raa(3, t)
        if T0 < .14: I = sne(I, 1 - T0 / .14, n)
        if T1 < .20: q = 1 - T1 / .20; J = raa(4, 0.); s_ = int(H * .5 * q ** 2.2); A = np.concatenate([I, J], 0)[s_:s_ + H]; I = lodret(A, 210 * q)
    elif k == 4:                                           # 5 sandet: ind nedefra, og til sidst kører en skygge ind over
        if T0 < .20: q = 1 - T0 / .20; J = raa(3, 99.); I = raa(4, t); s_ = H - int(H * .5 * q ** 2.2); A = np.concatenate([J, I], 0)[s_:s_ + H]; I = lodret(A, 210 * q)
        else: I = raa(4, t)
        if T1 < .30: q = 1 - T1 / .30; B = raa(5, 0.); d = (X * .55 + Y) / (W * .55 + H) + .012 * np.sin(X / 90.) + .02 * np.sin(Y / 160. + 1); g = np.clip((q * 1.5 - .12 - d) / .16, 0, 1)[..., None]; sk = np.clip((q * 1.5 + .10 - d) / .20, 0, 1)[..., None]; I = I * (1 - .78 * sk) * (1 - g) + B * g
    else:                                                  # 6 søgelyset: rammer linsen, så klippet kan køre rundt
        I = raa(5, t)
        if T1 < .28: I = lysind(I, (1 - T1 / .28) ** 1.6 * .95)
    return np.clip(I, 0, 1)
def ud8(I): return (np.clip(I, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
if __name__ == '__main__':
    A = sys.argv[1:]
    if A[0] == 'del':
        import subprocess; cv2.setNumThreads(int(os.environ.get('TR', '1'))); a, b, d = int(A[1]), int(A[2]), A[3]; P = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', S + f'ud/del{d}.mp4'], stdin=subprocess.PIPE)
        import time; t0 = time.time()
        for n in range(a, b):
            P.stdin.write(ud8(billede(n)).tobytes())
            if (n - a) % 20 == 0: print(d, n, round(time.time() - t0, 1), flush=True)
        P.stdin.close(); assert P.wait() == 0; print('faerdig', d, b - a, round(time.time() - t0, 1), flush=True)
    elif A[0] == 'stills':
        for n in [int(x) for x in A[2:]]: cv2.imwrite(f'{A[1]}{n:04d}.jpg', cv2.resize(ud8(billede(n)), (432, 768), interpolation=cv2.INTER_AREA), [1, 92])

"""de seks nye prøver (nummer 7-12) i ét klip. LYS_ROD=mappe python3 samlet.py ark ud.jpg [antal] | stills mappe/ n1 n2 ... | proeve (alle billeder i lille, til kontrol) | del a b navn"""
import sti, os, sys, importlib, math, time
S = sti.ROD + '/'; os.makedirs(S + 'ud', exist_ok=True)
from lys import *
NAVNE = ['s7', 's8', 's9', 's10', 's11', 's12']; SK = [14 * .4353, 12 * .5185, 16 * .4687, 5.268, 10 * .5005, 12 * .477]; TOT = sum(SK); N = round(TOT * FPS); FAK = N / FPS / TOT; CUM = np.concatenate([[0], np.cumsum(SK)]) * FAK
_M, _V = {}, {}
def scene(k):
    if k not in _M: _M[k] = importlib.import_module(NAVNE[k]); assert abs(_M[k].SEK - SK[k]) < 1e-6, NAVNE[k]; _V[k] = _M[k].bag(S + 'bolge')
    return _M[k], _V[k]
def raa(k, t): m, V = scene(k); return np.asarray(m.billede(float(np.clip(t, 0, SK[k] - 1e-3)), V), f32)
def hvor(n): T = (n % N) / FPS; k = int(np.searchsorted(CUM, T + 1e-6, 'right') - 1); return k, (T - CUM[k]) / FAK
X, Y = gitter()
def lodret(I, k): k = int(k) | 1; return cv2.blur(I, (1, k)) if k > 2 else I
def vandret(I, k): k = int(k) | 1; return cv2.blur(I, (k, 1)) if k > 2 else I
def lysind(I, q, x=540., y=1200., farve=(1., .985, .94), b=540, h=760):
    """lyset rammer linsen og breder sig fra (x, y)"""
    d = np.hypot((X - x) / b, (Y - y) / h); g = np.clip(np.exp(-(d / (.15 + 1.9 * q)) ** 2) * (2.6 * q), 0, 1) ** .8; return I + (1 - I) * (g[..., None] * f32(farve))
def billede(n):
    k, t = hvor(n); T0, T1 = t, SK[k] - t; I = raa(k, t)
    if k == 0:                                             # 7: blitzen fra den sidste scene klinger af. Til sidst blitzer automaten helt hvidt
        if T0 < .12: I = lysind(I, .50 * (1 - T0 / .12) ** 1.4, 540, 1150)
        if T1 < .10: I = lysind(I, (1 - T1 / .10) ** 1.3 * .9 + .10, 540, 1200)
    elif k == 1:                                           # 8: blitzen bliver til projektorens lys. Til sidst slukkes lampen
        if T0 < .20: I = lysind(I, .85 * (1 - T0 / .20) ** 1.5, 545, 1200, (1., .97, .88))
        if T1 < .12: q = 1 - T1 / .12; g = np.exp(-((X - 545) ** 2 + (Y - 1200) ** 2) / (620 * (1.02 - q)) ** 2)[..., None]; I = I * (1 - q ** .7) + I * g * f32((1., .72, .42)) * q ** .7 * (1 - q ** 3)
    elif k == 2:                                           # 9: lampen over stoffet tændes. Til sidst et rap til siden
        if T0 < .14: I = I * min(1., .12 + (T0 / .14) ** .7)
        if T1 < .17: q = 1 - T1 / .17; J = raa(3, 0.); s_ = int(W * .5 * q ** 2.2); I = vandret(np.concatenate([I, J], 1)[:, s_:s_ + W], 230 * q)
    elif k == 3:                                           # 10: ind fra siden. Til sidst er der for meget strøm på, og lyset brænder ud
        if T0 < .17: q = 1 - T0 / .17; J = raa(2, 99.); s_ = W - int(W * .5 * q ** 2.2); I = vandret(np.concatenate([J, I], 1)[:, s_:s_ + W], 230 * q)
        if T1 < .13: I = lysind(I, (1 - T1 / .13) ** 1.5 * .95, 540, 800, (1., .95, .82), 760, 620)
    elif k == 4:                                           # 11: det hvide lys bliver til papiret. Til sidst rives arket op
        if T0 < .20: I = lysind(I, .9 * (1 - T0 / .20) ** 1.5, 540, 700, (1., .97, .88), 760, 700)
        if T1 < .17: q = 1 - T1 / .17; J = raa(5, 0.); s_ = int(H * .5 * q ** 2.2); I = lodret(np.concatenate([I, J], 0)[s_:s_ + H], 230 * q)
    else:                                                  # 12: brevet kommer op nedefra. Til sidst blitz, så klippet kan køre rundt
        if T0 < .17: q = 1 - T0 / .17; J = raa(4, 99.); s_ = H - int(H * .5 * q ** 2.2); I = lodret(np.concatenate([J, I], 0)[s_:s_ + H], 230 * q)
        if T1 < .16: I = lysind(I, (1 - T1 / .16) ** 1.6 * .55, 540, 1150)
    return np.clip(I, 0, 1)
def ud8(I): return (np.clip(I, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
def lille(a, b=432, h=768): cv2.setNumThreads(1); return cv2.resize(ud8(billede(a)), (b, h), interpolation=cv2.INTER_AREA)
if __name__ == '__main__':
    A = sys.argv[1:]; from multiprocessing import get_context; P_ = int(os.environ.get('PROC', 4))
    if A[0] == 'del':
        import subprocess; cv2.setNumThreads(int(os.environ.get('TR', '1'))); a, b, d = int(A[1]), min(int(A[2]), N), A[3]; P = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', S + f'ud/del{d}.mp4'], stdin=subprocess.PIPE); t0 = time.time()
        for n in range(a, b): P.stdin.write(ud8(billede(n)).tobytes())
        P.stdin.close(); assert P.wait() == 0; print('faerdig', d, b - a, round(time.time() - t0, 1), flush=True)
    else:
        for k in range(6): scene(k)                        # læses én gang, og så deles hukommelsen mellem processerne
        t0 = time.time()
        with get_context('fork').Pool(P_) as p:
            if A[0] == 'stills': ns = [int(x) for x in A[2:]]; [cv2.imwrite(f'{A[1]}{n:04d}.jpg', I, [1, 92]) for n, I in zip(ns, p.map(lille, ns, 1))]
            elif A[0] == 'ark':
                m = int(A[2]) if len(A) > 2 else 48; ns = [int(i * N / m) for i in range(m)] if len(A) < 4 else [int(x) for x in A[3:]]; R = p.map(lille, ns, 1); R = [cv2.putText(cv2.resize(I, (216, 384), interpolation=cv2.INTER_AREA).copy(), f'{n}', (6, 376), 0, .5, (90, 255, 255), 1, cv2.LINE_AA) for n, I in zip(ns, R)]; k = 10; R += [np.zeros_like(R[0])] * (-len(R) % k); cv2.imwrite(A[1], np.vstack([np.hstack(R[i:i + k]) for i in range(0, len(R), k)]), [1, 90])
        print(A[0], N, 'billeder i alt', round(time.time() - t0, 1), 's', [round(c, 3) for c in CUM])

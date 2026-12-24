"""De 12 ideer i bevaegelse (brugeren har faaet klippet 2026-12-24). 24 s, 120 BPM, én takt pr. ide, 12 forskellige overgange, og hver overgang er sangens egen ting.

    python3 klip12.py ark ud.jpg 0.1 0.9 1.7 ...      kontaktark af bestemte tidspunkter (SP = antal pr. raekke)
    python3 klip12.py video ud.mp4 lyd.wav            fire processer ad gangen
    python3 klip12.py bid ud.mp4 i n                  én bid"""
import subprocess
from faelles12 import *
import ideer, overgange as og
FPS, TAKT, N = 30, 2., 12; TID = N * TAKT
U = lambda a: np.clip(a * 255 + .5, 0, 255).astype(np.uint8)
RUDE = (596, 1326, 70, 66)                                                 # det taendte vindue i Ligesom Mig
# overgangen IND i nr. n: (funktion, sekunder foer takten, sekunder efter, ideen foer fryser ved dette tidspunkt)
IND = {2: (og.pisk, .17, .10, 9), 3: (og.mund, .30, .04, 1.86), 4: (og.riv, .20, .10, 9), 5: (lambda a, b, k: og.vindue(a, b, k, RUDE), .24, .06, 9), 6: (og.ark, .20, .13, 9), 7: (og.kasser, .30, .10, 9), 8: (og.rul, .20, .10, 9), 9: (og.maler, .34, .10, 9), 10: (og.braend, .27, .10, 9), 11: (og.aftryk, .30, .10, 9), 12: (og.klud, .27, .13, 9), 1: (og.lodret, .20, .10, 9)}
def ide(n, t): return U(getattr(ideer, 'i%d' % n)(min(max(t, 0.), 1.999)))
def raa(t):
    t = t % TID; n = int(t / TAKT + 1e-6); q = t - n * TAKT; nu, naeste, foer = n + 1, (n + 1) % N + 1, (n - 1) % N + 1; F, d0, d1, fr = IND[naeste]; G, e0, e1, gr = IND[nu]
    if q > TAKT - d0 + 1e-6: return F(ide(nu, min(q, fr)), ide(naeste, 0.), (q - TAKT + d0) / (d0 + d1)), nu, q
    if q < e1 - 1e-6: return G(ide(foer, min(TAKT + q, gr)), ide(nu, q), (q + e0) / (e0 + e1)), nu, q
    return ide(nu, q), nu, q
def pille(c, s, x, y, st, k=1., a=1.):
    b = bredde(s, 'let', st); c.save(); om(c, x, y, 0, k); c.drawPath(rund(x - b / 2 - 28, y - st * .98, b + 56, st * 1.66, st * .5), P('#ffffff', .55 * a)); c.drawPath(rund(x - b / 2 - 25, y - st * .98 + 3, b + 50, st * 1.66 - 6, st * .5), P('#0b0b0c', a)); tekst(c, s, x, y + st * .22, 'let', st, P('#ffffff', a)); c.restore()
def billede(t):
    t = t % TID; u, n, q = raa(t); z = 1 + .010 * puls(t, 6); u = cv2.warpAffine(u, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); u = u.astype(np.float32) / 255
    def f(c):
        a = 1 - fra(t, 3.75, .15) if t < 12 else fra(t, TID - .17, .15)
        if a > 0: pille(c, 'POV: 12 nye idéer til danske sange', 540, 108, 42, 1., a)
        pille(c, 'NR. %d' % n, 540, 1873, 44, 1 + .16 * math.exp(-9 * q) * math.cos(q * 22))
        tekst(c, 'RAPFRADK', 540, 992, 'halvsmal', 40, P('#000000', .20, streg=4), sp=.30); tekst(c, 'RAPFRADK', 540, 992, 'halvsmal', 40, P('#ffffff', .36), sp=.30)
    return tegn(u, f)
if __name__ == '__main__':
    cv2.setNumThreads(int(os.environ.get('TR', 1))); v = sys.argv
    if v[1] == 'ark':
        o = [cv2.resize(U(billede(float(q)))[..., ::-1], (270, 480), interpolation=cv2.INTER_AREA) for q in v[3:]]; k = int(os.environ.get('SP', 7)); o += [np.zeros_like(o[0])] * (-len(o) % k); cv2.imwrite(v[2], np.vstack([np.hstack(o[i:i + k]) for i in range(0, len(o), k)]), [1, 88])
    elif v[1] == 'bid':
        i, n = int(v[3]), int(v[4]); M = int(round(TID * FPS)); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '13', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', v[2]], stdin=subprocess.PIPE)
        for q in range(M * i // n, M * (i + 1) // n): p.stdin.write(np.ascontiguousarray(U(billede(q / FPS))).tobytes())
        p.stdin.close(); sys.exit(p.wait())
    elif v[1] == 'video':
        d = v[2] + '_bidder'; os.makedirs(d, exist_ok=True); n = 24; koe = list(range(n)); k = {}
        while koe or k:
            while koe and len(k) < 4: i = koe.pop(0); k[i] = subprocess.Popen([sys.executable, __file__, 'bid', d + '/%02d.mp4' % i, str(i), str(n)])
            i = next(iter(k)); assert k.pop(i).wait() == 0, i
        open(d + '/l.txt', 'w').write(''.join("file '%02d.mp4'\n" % i for i in range(n))); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', d + '/l.txt', '-i', v[3], '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', str(TID), '-movflags', '+faststart', v[2]], check=True)

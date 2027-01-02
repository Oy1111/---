"""flimmer i udvalgte stykker uden at rendere filmen: python3 blink.py 10.3:12.2 18.3:19.5 ...   (samme maal som vaerktoej/flimmer.py, graensen er .25)"""
import sys, numpy as np, cv2, film
from multiprocessing import Pool
def g(n): I = cv2.resize((np.clip(film.billede(n % 1688), 0, 1) * 255).astype(np.uint8), (54, 96), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; return (I ** 2.2) @ np.float32((.2126, .7152, .0722))
def glimt(x):
    n = []; ret = 0; lo = hi = x[0]
    for i, v in enumerate(x):
        lo, hi = min(lo, v), max(hi, v)
        if ret >= 0 and v < hi - .10 and v < .8: n.append(i); ret = -1; lo = hi = v
        elif ret <= 0 and v > lo + .10 and lo < .8: n.append(i); ret = 1; lo = hi = v
    return n
if __name__ == '__main__':
    with Pool(4) as p:
        for a in sys.argv[1:]:
            q, w = (int(float(x) * 30) for x in a.split(':')); m = np.array(p.map(g, range(q, w), chunksize=4)); F = np.zeros((32, 18, len(m)), int)
            for y in range(32):
                for x in range(18): F[y, x, glimt(m[:, y * 3 + 1, x * 3 + 1])] = 1
            b = [(F[:, :, i:i + 30].sum(2) >= 7).mean() for i in range(max(1, len(m) - 30))]; i = int(np.argmax(b)); print(a, 'stoerst %.3f ved %.2f s' % (b[i], (q + i) / 30), flush=True)

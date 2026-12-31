"""python3 still.py ud.jpg scene:tid scene:tid ... -> kontaktark uden tekst"""
import sys, importlib, time
from vv import *
from multiprocessing import Pool
def f(a):
    import sc; n, t = a.split(':'); t = float(t); L = getattr(sc, n)(t); return cv2.resize((fremkald(L, t, **sc.KAM) * 255).astype(np.uint8)[..., ::-1], (432, 768), interpolation=cv2.INTER_AREA)
if __name__ == '__main__':
    a = time.time(); q = Pool(4).map(f, sys.argv[2:], 1); n = min(6, len(q)); q += [np.zeros_like(q[0])] * (-len(q) % n); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(q[i:i + n]) for i in range(0, len(q), n)])); print(round(time.time() - a, 1), 's')

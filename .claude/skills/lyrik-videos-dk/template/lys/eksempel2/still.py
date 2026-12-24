"""prøvebilleder: LYS_ROD=mappe python3 still.py s7 1.0 1.9 ...  -> mappe/st/s7.png (side om side) og st/s7_1.00.png. Fire processer ad gangen"""
import sti, os, sys, time, importlib
from multiprocessing import get_context
S = sti.ROD; [os.makedirs(S + q, exist_ok=True) for q in ('/bolge', '/st')]
import numpy as np, cv2, lys
T = [float(x) for x in sys.argv[2:] if not x.startswith('-')]; ren = '-ren' in sys.argv
def et(t): t0 = time.time(); I = m.billede(t, V, ren); lys.gem(I, f'{S}/st/{sys.argv[1]}_{t:.2f}.png'); return cv2.resize(I, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), time.time() - t0
if __name__ == '__main__':
    t0 = time.time(); m = importlib.import_module(sys.argv[1]); V = m.bag(S + '/bolge'); t1 = time.time()
    with get_context('fork').Pool(min(int(os.environ.get('PROC', 4)), len(T))) as p: R = p.map(et, T, 1)
    lys.gem(np.hstack([r[0] for r in R]), f'{S}/st/{sys.argv[1]}.png'); print(sys.argv[1], 'klar', round(t1 - t0, 1), 's, pr. billede', round(np.mean([r[1] for r in R]), 2), 's, i alt', round(time.time() - t0, 1))

"""python3 stribe.py ud.jpg: striben med vandmærket gennem hele filmen, før der renderes"""
import sys, numpy as np, cv2
from multiprocessing import Pool
from samlet import billede, u8
def f(t): return cv2.putText(u8(billede(t))[1360:1530, 270:810, ::-1].copy(), f'{t:.1f}', (6, 160), 0, .7, (90, 255, 90), 2)
if __name__ == '__main__':
    with Pool(4) as p: q = p.map(f, [float(t) for t in np.arange(.6, 54.2, .9)], 1)
    q += [q[0] * 0] * (-len(q) % 5); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(q[i:i + 5]) for i in range(0, len(q), 5)]))

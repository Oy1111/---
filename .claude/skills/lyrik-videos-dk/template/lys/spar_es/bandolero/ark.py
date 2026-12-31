"""kontaktark: python3 ark.py ud.jpg kolonner t1 t2 ... (regner på flere kerner)"""
import sys, os, cv2, numpy as np
from multiprocessing import Pool
def g(t):
    import film; cv2.setNumThreads(1)
    try: I = film.ramme(t)
    except Exception as e: import traceback; traceback.print_exc(); return np.zeros((SK, SK * 9 // 16, 3), np.uint8)
    J = (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8); J = cv2.resize(J, (SK * 9 // 16, SK), interpolation=cv2.INTER_AREA); cv2.putText(J, f'{t:.2f}', (4, SK - 6), 0, .5, (0, 255, 255), 1, cv2.LINE_AA); return J
SK = int(os.environ.get('HOJ', 560))
if __name__ == '__main__':
    ud, n = sys.argv[1], int(sys.argv[2]); T = [float(x) for x in sys.argv[3:]]
    with Pool(4) as p: A = p.map(g, T, chunksize=1)
    while len(A) % n: A.append(A[0] * 0)
    cv2.imwrite(ud, np.vstack([np.hstack(A[i:i + n]) for i in range(0, len(A), n)]), [1, 90])

"""de tre faerdige plader af plaenen -> MAPPE/m/{op,a,b}.npy.  python3 pak_ud.py MAPPE
   (pak_ud.py --pak MAPPE laver plader/ ud af nye npy-filer)"""
import sys, os, numpy as np, cv2
H = os.path.join(os.path.dirname(os.path.realpath(__file__)), 'plader'); S = ('op', 'a', 'b')
# lag: (nummer, navn, fil, til 0-1, tilbage). Lyset er blødt og ligger som webp; hvor straaet staar, er ens hen over hele straaet og ligger tabsfrit
LAG = [(i, n, 'webp', lambda v: np.clip(v / .55, 0, 1) ** (1 / 2.2), lambda v: v ** 2.2 * .55) for i, n in enumerate(('hoej', 'lav', 'himmel'))] + [(i, n, 'png', lambda v: v / 160 + .5, lambda v: (v - .5) * 160) for i, n in ((3, 'dx'), (4, 'dy'))] + [(5, 'oppe', 'webp', lambda v: v, lambda v: v), (6, 'tal', 'png', lambda v: v, lambda v: v)]
def pak(m):
    for s in S:
        q = np.load(f'{m}/m/{s}.npy').astype(np.float32)
        for i, n, e, til, _ in LAG:
            b = (np.clip(til(q[..., i]), 0, 1) * 255 + .5).astype(np.uint8)
            if e == 'png': b = b // 2 * 2
            cv2.imwrite(f'{H}/{s}_{n}.{e}', b, [cv2.IMWRITE_WEBP_QUALITY, 88] if e == 'webp' else [cv2.IMWRITE_PNG_COMPRESSION, 9])
def ud(m):
    os.makedirs(f'{m}/m', exist_ok=True)
    for s in S:
        q = None
        for i, n, e, _, fra in LAG:
            b = cv2.imread(f'{H}/{s}_{n}.{e}', 0).astype(np.float32) / 255; q = np.zeros((*b.shape, 8), np.float32) if q is None else q; q[..., i] = fra(b)
        np.save(f'{m}/m/{s}.npy', q.astype(np.float16)); print(s, q.shape)
if __name__ == '__main__': pak(sys.argv[2]) if sys.argv[1] == '--pak' else ud(sys.argv[1])

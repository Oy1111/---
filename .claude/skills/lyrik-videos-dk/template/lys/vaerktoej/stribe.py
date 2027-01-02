"""VANDMÆRKE-STRIBEN og hele filmen på ét ark, FØR renderen: ROD=mappe python3 stribe.py film.py antal_billeder [trin=20]
-> ROD/stribe.jpg (y 1360-1530, hvert 20. billede: rører noget RapFraDK?) og ROD/hele.jpg. Ca. et halvt minut i fire processer."""
import sys, os, importlib.util, numpy as np, cv2, multiprocessing as mp
f, N, T = os.path.abspath(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 20; ROD = os.environ['ROD']; sys.argv = ['x']; sys.path.insert(0, os.path.dirname(f))
def _8(I): return I if I.dtype == np.uint8 else (np.clip(I, 0, 1)[..., ::-1] * 255).astype(np.uint8)     # motorer, der giver kommatal i RGB, kan ogsaa bruges
def en(ns):
    s = importlib.util.spec_from_file_location('film', f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); R = []
    for n in ns: I = _8(m.billede(n)); q = I[1360:1530, 270:810].copy(); cv2.putText(q, str(n), (4, 24), 0, .8, (0, 255, 255), 2); R.append((n, cv2.resize(q, (270, 85), interpolation=3), cv2.resize(I, (160, 284), interpolation=3)))
    return R
if __name__ == '__main__':
    ns = list(range(0, N, T)); k = -(-len(ns) // 4)
    with mp.get_context('fork').Pool(4) as p: R = [x for r in p.map(en, [ns[i:i + k] for i in range(0, len(ns), k)]) for x in r]
    for navn, j, c in (('stribe', 1, 8), ('hele', 2, 18)):
        L = [r[j] for r in R]; L += [L[0] * 0] * (-len(L) % c); cv2.imwrite(f'{ROD}/{navn}.jpg', np.vstack([np.hstack(L[i:i + c]) for i in range(0, len(L), c)])); print(f'{ROD}/{navn}.jpg')

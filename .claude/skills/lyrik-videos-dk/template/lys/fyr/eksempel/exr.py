"""python3 exr.py navn -> $ROD/bl/<navn>.npz med alfa og de seks lys (float16)"""
import OpenEXR, numpy as np, os, sys
ROD = os.environ['ROD']
for n in sys.argv[1:]:
    with OpenEXR.File(f'{ROD}/bl/{n}.exr') as f: C = {k: v.pixels for q in f.parts for k, v in q.channels.items()}
    if '-v' in os.environ.get('V', ''): print({k: v.shape for k, v in C.items()})
    ud = {}
    for g in ('mund', 'top', 'for', 'ven', 'hoj', 'lunte'):
        k = [q for q in C if q.endswith('Combined_' + g) or f'Combined_{g}.' in q]; a = C[k[0]] if len(k) == 1 else np.dstack([C[[q for q in k if q.endswith('.' + c)][0]] for c in 'RGB']); ud[g] = a[..., :3].astype(np.float16)
    k = [q for q in C if q.endswith('Combined') or q.endswith('Combined.A')]; a = C[k[0]]; ud['alfa'] = (a[..., 3] if a.ndim == 3 else a).astype(np.float16); np.savez(f'{ROD}/bl/{n}.npz', **ud); print(n, ud['alfa'].shape, {g: round(float(v.astype('f4').mean()), 4) for g, v in ud.items()})

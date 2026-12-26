"""ROD=arbejdsmappe python3 ordtjek.py   hvor laenge staar hvert ord fremme (under 0,3 s er for kort), hvor langt ned gaar teksten, og passer sidste og foerste billede sammen"""
import os, sys; sys.argv = ['x']; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_)
import film as q, numpy as np
V = sorted((round(l.til + .07 - t0, 2), o, round(t0, 2)) for l in q.LINJER for o, t0 in l.ord); print(len(V), 'ord i billedet. De korteste:', V[:12]); print('nederste grundlinje', max((round(l.y), l.ord[0][0]) for l in q.LINJER))
n = int(round(q.T * q.FPS)); A, B, C = [q.billede(k).astype(np.float32) for k in (n - 1, 0, 1)]; print('sidste til foerste', np.abs(A - B).mean().round(2), '| foerste til andet', np.abs(B - C).mean().round(2))

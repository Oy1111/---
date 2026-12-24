"""hvor længe står hvert ord fremme, før linjen går væk, eller overgangen begynder?"""
import samlet, numpy as np
UD = [.10, .12, .17, .13, .17, .16]; R = []
for k in range(6):
    m, _ = samlet.scene(k)
    for l in m.L_:
        for w, t in l.ord: R.append((min(l.til, m.SEK - UD[k]) - t, samlet.NAVNE[k], w, round(t, 2)))
R.sort(); print(len(R), 'ord. Kortest:'); [print('  %.2f s' % r[0], *r[1:]) for r in R[:12]]

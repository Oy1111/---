"""klipper grisen, aben og Suspekt til. Gemmes i lineært lys som st/k_*.npy (rgba ganget med alfa)"""
import sti, numpy as np, cv2, rapper; from lys import *
S = sti.ROD
def fri(fil, ud, x0, y0, n, px=1100, lys=1.):
    I = cv2.imread(fil); q = rapper.fri(I); q = q[y0:y0 + n, x0:x0 + n]; q = cv2.resize(q, (px, px), interpolation=cv2.INTER_AREA); a = q[..., 3:].astype(f32) / 255; L = lin(q[..., 2::-1]) * lys; np.save(f'{S}/st/k_{ud}.npy', np.dstack([L * a, a]).astype(np.float16)); cv2.imwrite(f'{S}/st/k_{ud}.jpg', ((srgb(L * a) + (1 - a) * .5)[..., ::-1] * 255).astype(np.uint8)); print(ud, I.shape)
fri(S + '/foto/abe0.jpg', 'abe', 0, 0, 1536); fri(S + '/foto/gris20.jpg', 'gris', 0, 0, 2048)

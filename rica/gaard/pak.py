"""gårdens tre panoramaer i små filer: python3 pak.py ind (npy -> webp) | python3 pak.py ud (webp -> npy, det som kode/verden.py læser). Lineært lys gemt logaritmisk i 8 bit"""
import os, sys, cv2, numpy as np
HER = os.path.dirname(os.path.abspath(__file__)); TOP = 30.; K = np.log1p(TOP * 20)
for l in ('dag', 'gylden', 'nat'):
    n, w = os.path.join(HER, 'pano_%s_f.npy' % l), os.path.join(HER, 'pano_%s.webp' % l)
    if sys.argv[1] == 'ind': a = np.load(n)[:, 80:-80]; cv2.imwrite(w, (np.log1p(np.clip(a, 0, TOP) * 20)[..., ::-1] / K * 255 + .5).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 94])
    else: a = np.expm1(cv2.imread(w)[..., ::-1].astype(np.float32) / 255 * K) / 20; np.save(n, np.ascontiguousarray(np.hstack([a[:, -80:], a, a[:, :80]])).astype(np.float32))
    print(l, a.shape, os.path.getsize(w) // 1024, 'kB')

"""Annoncens to fotos: brugerens BMW og Mercedes i en rigtig p-kælder (Poly Haven, CC0). python3 foto.py -> ROD/foto_bmw.png og foto_benz.png (1440 x 1760)"""
import os, sys, cv2, numpy as np
f32 = np.float32; HER = os.path.dirname(os.path.realpath(__file__)); SK = HER + '/../../.claude/skills/lyrik-videos-dk/template'; ROD = os.environ['ROD']
sys.path.insert(0, SK + '/lys'); from pano import udsnit
B, H = 1440, 1760
def lin(I): return (I.astype(f32) / 255) ** 2.2
def slor(I, s): k = max(1, int(s / 4)); q = cv2.resize(I, (I.shape[1] // k, I.shape[0] // k), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q, (0, 0), s / k), (I.shape[1], I.shape[0]), interpolation=cv2.INTER_LINEAR)
# (bredde i foto, x-midte, hjulenes bund, lygter i udklippets egne koordinater 0-1: (x, y, styrke), logo)
BIL = dict(bmw=dict(b=1330, x=722, y=1290, lys=[(.345, .468, 1.), (.052, .475, .6)]), benz=dict(b=1360, x=735, y=1310, lys=[(.525, .50, 1.), (.057, .43, .75)]))
def rum():
    I = lin(udsnit(ROD + '/hent/h/parking_garage.jpg', 180, -6, 74, B, H)); g = (I @ f32((.114, .587, .299)))[..., None]; I = (g * .82 + I * .18) * f32((1.18, 1.0, .86))     # koldt
    y, x = np.mgrid[0:H, 0:B].astype(f32); I = slor(I, 2.2); lampe = np.exp(-(((x - 720) / 620) ** 2 + ((y - 1180) / 420) ** 2)); I = np.minimum(I, .8)
    return I * (.10 + .55 * lampe[..., None]) + np.maximum(I - .45, 0) * .9
def bil(navn):
    q = cv2.imread(SK + f'/ting/maerker/foto/{navn}.webp', -1); K = BIL[{'mercedes': 'benz'}.get(navn, navn)]; a = q[..., 3]; ys, xs = np.where(a > 8); q = q[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; s = K['b'] / q.shape[1]
    return cv2.resize(q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC), K
def byg(navn):
    R = rum(); q, K = bil(navn); h, b = q.shape[:2]; x0, y0 = int(K['x'] - b / 2), int(K['y'] - h); L, A = np.zeros((H, B, 3), f32), np.zeros((H, B), f32)
    ya, yb, xa, xb = max(0, y0), min(H, y0 + h), max(0, x0), min(B, x0 + b); s = q[ya - y0:yb - y0, xa - x0:xb - x0]; L[ya:yb, xa:xb] = lin(s[..., :3]); A[ya:yb, xa:xb] = s[..., 3].astype(f32) / 255
    # skygge og blankt gulv med spejling
    bund = K['y'] - 30; Sp, Sa = np.zeros_like(L), np.zeros_like(A); n = min(H - bund, bund); Sp[bund:bund + n] = L[bund - n:bund][::-1]; Sa[bund:bund + n] = A[bund - n:bund][::-1]; yy = np.arange(H, dtype=f32)[:, None]; fa = np.clip(1 - (yy - bund) / 330, 0, 1) ** 1.6 * (yy >= bund)
    sk = np.clip(slor(cv2.warpAffine(A, f32([[1, 0, 0], [0, .22, bund * .78 + 34]]), (B, H)), 26) * 1.3, 0, 1); R = R * (1 - .86 * sk[..., None]); R = R + slor(Sp * (Sa * fa)[..., None], 5) * .13
    O = R * (1 - A[..., None]) + L * .80 * f32((1.08, 1., .94)) * A[..., None]
    # lygterne er tændt: kerne, glød og lys på gulvet
    y, x = np.mgrid[0:H, 0:B].astype(f32); xen = f32((1.25, 1.06, .92)); G = np.zeros((H, B), f32)
    for lx, ly, st in K['lys']:
        cx, cy = x0 + lx * b, y0 + ly * h; r = np.hypot(x - cx, (y - cy) * 1.25); G += st * (5. * np.exp(-(r / 17) ** 2) + .85 * np.exp(-r / 34) + .13 * np.exp(-r / 150)); G += st * .55 * np.exp(-np.abs(y - cy) / 4.5) * np.exp(-np.abs(x - cx) / 210)
        G += st * .045 * np.exp(-(((x - cx + 60) / 330) ** 2 + ((y - bund - 150) / 95) ** 2))
    O = O + G[..., None] * xen; O = np.maximum(O - .006, 0) * 1.12; O = O / (1 + .22 * O); return np.clip(O, 0, 1)
if __name__ == '__main__':
    for n, f in (('bmw', 'bmw'), ('benz', 'mercedes')): O = byg(f); cv2.imwrite(f'{ROD}/foto_{n}.png', (O ** (1 / 2.2) * 255 + .5).astype(np.uint8))
    a, b = (cv2.imread(f'{ROD}/foto_{n}.png') for n in ('bmw', 'benz')); cv2.imwrite(ROD + '/fotos.jpg', cv2.resize(np.hstack([a, b]), None, fx=.45, fy=.45, interpolation=cv2.INTER_AREA))

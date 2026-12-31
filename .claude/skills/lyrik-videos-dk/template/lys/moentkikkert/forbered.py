"""Himmelmasker, møllevinger og klip som billeder. python3 forbered.py ROD (med foto/, vid/, mv/)"""
import cv2, numpy as np, sys, os
from concurrent.futures import ThreadPoolExecutor as P
R = sys.argv[1]; os.chdir(R); os.makedirs('k', exist_ok=True); os.makedirs('lag', exist_ok=True)
KL = {'fly': ('vid/3573559.mp4', 25, 28.4), 'raad': ('vid/7750611.mp4', 0, 6), 'bjerg': ('vid/2109907.mp4', 20, 26), 'taage': ('vid/2818558.mp4', 2.5, 10), 'nat': ('vid/9431644.mp4', 1, 5), 'sol': ('vid/12976938.mp4', 0, 4), 'kael': ('vid/19217898.mp4', 1, 5), 'ur': ('vid/7033607.mp4', 20, 26), 'skaal': ('vid/8967914.mp4', .6, 7.5),
      'zkse': ('mv/mv2.m4v', 8.04, 9.02), 'zkhest': ('mv/mv2.m4v', 16.48, 17.12), 'zktag': ('mv/mv1.m4v', 24.5, 28.0), 'zkrampe': ('mv/mv1.m4v', 11, 15.8), 'zklift': ('mv/mv1.m4v', 29.28, 29.98), 'zkgul': ('mv/mv2.m4v', 29.6, 29.96)}
def kl(n):
    f, a, b = KL[n]; os.makedirs('k/' + n, exist_ok=True); c = cv2.VideoCapture(f); fps = c.get(5); c.set(1, int(a * fps)); i = 0
    while i < (b - a) * fps:
        o, I = c.read()
        if not o: break
        cv2.imwrite(f'k/{n}/{i:04d}.jpg', I, [1, 95]); i += 1
    open(f'k/{n}/fps', 'w').write(str(fps)); return n, i, I.shape if I is not None else None, fps
def himmel(n, lys=None, fra_top=True, mb=1.4):
    """himlen = alt lyst og jævnt, der hænger sammen med overkanten"""
    I = cv2.imread(f'foto/{n}.jpg'); h, w = I.shape[:2]; J = cv2.resize(I, None, fx=.5, fy=.5, interpolation=3); L = cv2.cvtColor(J, cv2.COLOR_BGR2LAB).astype(np.float32); m = cv2.GaussianBlur(L, (0, 0), 25); r = np.zeros(L.shape[:2], np.float32); hh, ww = r.shape
    ref = cv2.resize(cv2.blur(L[:hh // 5], (201, 61))[-1:], (ww, 1)); t = L[..., 0] > (lys or 120); u, lab = cv2.connectedComponents(t.astype(np.uint8), connectivity=4); top = np.bincount(lab[2][lab[2] > 0]).argmax(); r = (lab == top).astype(np.float32); r = cv2.GaussianBlur(r, (0, 0), mb * .7); cv2.imwrite(f'lag/h_{n}.png', (cv2.resize(r, (w, h), interpolation=1) * 255).astype(np.uint8)); return n, float(r.mean())
if __name__ == '__main__':
    with P(4) as e:
        for r in e.map(kl, KL): print(r)
    for n, l in (('6470641', 150), ('5402027', 118), ('18168023', 120), ('28186125', 100), ('2405648', 165), ('14677240', 160), ('30079891', 150)): print(himmel(n, l))

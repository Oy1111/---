"""Danseren: maskerne bliver til ét åbent omrids (hofte til hofte) pr. billede og et gråt billede til blegning og broderi.
python3 danser.py mappe_med_d ud.npz      (mappe/0001.jpg + 0001_m.png)"""
import sys, os, numpy as np, cv2
from scipy.ndimage import gaussian_filter1d as g1
K, G, C = [], [], []; i = 1
while os.path.exists(f'{sys.argv[1]}/{i:04d}_m.png'):
    I = cv2.imread(f'{sys.argv[1]}/{i:04d}.jpg'); m = cv2.imread(f'{sys.argv[1]}/{i:04d}_m.png', 0); m = cv2.GaussianBlur(m, (0, 0), 3.2); b = (m > 118).astype(np.uint8); b = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(2, (17, 17))); n, L, st, _ = cv2.connectedComponentsWithStats(b); b = (L == 1 + np.argmax(st[1:, 4])).astype(np.uint8); b[-3:] = b[-4]
    q = max(cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(np.float64); bund = q[:, 1] > 715; x0, x1 = q[bund, 0].min(), q[bund, 0].max()
    # begynd i venstre hofte og gå op, rundt om hovedet og ned til højre hofte
    a = np.where(bund & (q[:, 0] < x0 + 2))[0][0]; q = np.roll(q, -a, 0); 
    if q[min(60, len(q) - 1), 1] > 712: q = np.roll(q[::-1], 1, 0)
    e = np.where((q[:, 1] > 715) & (q[:, 0] > x1 - 2))[0]; q = q[:e[0] + 1] if len(e) else q
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]); u = np.linspace(0, s[-1], 700); q = np.column_stack([np.interp(u, s, q[:, 0]), np.interp(u, s, q[:, 1])]); q = np.column_stack([g1(q[:, 0], 4.5, mode='nearest'), g1(q[:, 1], 4.5, mode='nearest')]); K.append(q); C.append((x0 + x1) / 2)
    M = cv2.GaussianBlur(b.astype(np.float32), (0, 0), 1.4); l = cv2.createCLAHE(2.6, (6, 6)).apply(cv2.cvtColor(I, cv2.COLOR_BGR2GRAY)).astype(np.float32) / 255; w = b > 0; lo, hi = np.percentile(l[w], [3, 97]); l = np.clip((l - lo) / (hi - lo), 0, 1); G.append(np.dstack([l, M])); i += 1
C = g1(np.array(C), 14, mode='nearest'); K = np.array(K)
K[..., 0] -= C[:, None]; K[..., 1] -= 720; U = []
for g, c in zip(G, C): M = np.array([[1, 0, 460 - c], [0, 1, 0]], np.float32); U.append((np.clip(cv2.warpAffine(g, M, (920, 720)), 0, 1) * 255).astype(np.uint8))
np.savez_compressed(sys.argv[2], P=K.astype(np.float32), G=np.array(U)); print(K.shape, np.array(U).shape, 'x', K[..., 0].min().round(), K[..., 0].max().round(), 'top', K[..., 1].min(1).round()[::20])

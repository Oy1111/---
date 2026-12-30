"""python3 ark.py ud.jpg kolonner n1 n2 …   (4 processer deler billederne)"""
import sys, subprocess, cv2, numpy as np, os
ud, k = sys.argv[1], int(sys.argv[2]); N = sys.argv[3:]; J = int(os.environ.get('J', '3')); D = 's/'; ps = [subprocess.Popen([sys.executable, 'film.py', 'stil', D] + N[i::J], stderr=subprocess.PIPE) for i in range(J) if N[i::J]]
for p in ps: e = p.communicate()[1].decode(); print('\n'.join(l for l in e.splitlines() if 'ontconfig' not in l)[-1500:]) if p.returncode else None
R = []
for n in N: I = cv2.imread(D + '%04d.jpg' % int(n)); I = cv2.resize(I, (int(os.environ.get('B', '360')), int(int(os.environ.get('B', '360')) * 16 / 9)), interpolation=cv2.INTER_AREA); cv2.putText(I, n, (4, 14), 0, .45, (0, 0, 255), 1); R.append(I)
while len(R) % k: R.append(R[0] * 0)
cv2.imwrite(ud, np.vstack([np.hstack(R[i:i + k]) for i in range(0, len(R), k)]), [1, 90])

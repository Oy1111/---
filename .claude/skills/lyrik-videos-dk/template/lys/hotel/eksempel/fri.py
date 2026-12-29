"""klipper folk og ting fri af deres foto: ROD=arbejdsmappe python3 fri.py fo:p1 fo:telefon kundo:knh8b-SxulA-maxres3   -> ROD/fri/p1.png, telefon.png, k_knh8b-SxulA-maxres3.png. Kør den første alene, for den henter modellen"""
import sys, os, cv2, numpy as np
H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, os.path.abspath(H + '/../../../../stile')); import rapper
S = os.environ['ROD'] + '/'; os.makedirs(S + 'fri', exist_ok=True)
for q in sys.argv[1:]:
    m, n = q.split(':', 1); R = rapper.fri(cv2.imread(S + f'{m}/{n}.jpg'))
    if m == 'fo': a = R[..., 3]; y, x = np.where(a > 40); R = R[y.min():y.max() + 1, x.min():x.max() + 1]        # folk klippes helt ind til kanten; rapperen beholder fotoets størrelse
    cv2.imwrite(S + f"fri/{'' if m == 'fo' else 'k_'}{n}.png", R); print(n, R.shape, flush=True)

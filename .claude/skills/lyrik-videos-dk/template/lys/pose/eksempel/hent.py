"""henter fotoene til filmen (alle CC0) og klipper dem fri: python3 hent.py MAPPE   ->  MAPPE/fo/*.jpg og MAPPE/kl/*_m.png"""
import sys, os, urllib.request
R = sys.argv[1]; [os.makedirs(f'{R}/{d}', exist_ok=True) for d in ('fo', 'kl')]
SNAP = dict(tiv0='LKJINN2P3C', tiv1='A8CFE9WADG', kat='FYVUEHATWU', haj='UKZCDUVYZS', kranie='ZK8O6RDT8X', lighter='UZ8XKPAEQ1', finger2='UYEQFX5VDZ', merc='HWB67VMHDJ')
U = {n: f'https://cdn.stocksnap.io/img-thumbs/960w/{i}.jpg' for n, i in SNAP.items()}; U['g23'] = 'https://inaturalist-open-data.s3.amazonaws.com/photos/347270084/original.jpeg'
for n, u in U.items():
    f = f'{R}/fo/{n}.jpg'
    if not os.path.exists(f): open(f, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()); print('hentet', n)
import cv2                                              # pip install rembg onnxruntime
from rembg import remove, new_session
s = new_session('isnet-general-use')
for n in ('kat', 'haj', 'kranie', 'finger2', 'merc'): cv2.imwrite(f'{R}/kl/{n}_m.png', remove(cv2.imread(f'{R}/fo/{n}.jpg')[..., ::-1], session=s, only_mask=True)); print('klippet', n)

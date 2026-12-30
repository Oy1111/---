"""klipper personer og ting fri af fotoene: python3 klip.py navn fil x0 y0 x1 y1  -> mat/navn.png (BGRA)"""
import sys, cv2, numpy as np
from rembg import remove, new_session
from PIL import Image
S = {}
def klip(navn, fil, x0, y0, x1, y1, model='isnet-general-use', op=1.):
    if model not in S: S[model] = new_session(model)
    I = cv2.imread(fil)[y0:y1, x0:x1]
    if op != 1: I = cv2.resize(I, None, fx=op, fy=op, interpolation=cv2.INTER_CUBIC)
    a = np.array(remove(Image.fromarray(I[..., ::-1]), session=S[model], only_mask=True, post_process_mask=False)); cv2.imwrite(f'mat/{navn}.png', np.dstack([I, a])); print(navn, I.shape, round(float((a > 128).mean()), 2), flush=True)
Y = '../foto/yt/'; R = '../foto/rå/'
J = dict(kenti=(Y + 'kenti_0.jpg', 150, 10, 1280, 720), live=(Y + 'kenti_2.jpg', 180, 60, 960, 720), bil=(R + 'p9582704.jpg', 80, 0, 1520, 1000), bold=(R + 'bold.jpg', 440, 20, 900, 470), rose=(R + 'p37943354.jpg', 280, 560, 1300, 1560), latter=(R + 'latter.jpg', 0, 150, 700, 640), inter=(Y + 'inter_0.jpg', 200, 30, 1080, 690), palme=(R + 'palme.jpg', 0, 0, 960, 1440), wraith=(R + 'p16052837.jpg', 100, 850, 1450, 1900), roser=(R + 'p5331263.jpg', 350, 250, 1500, 2100), fly=(R + 'fly.jpg', 0, 0, 960, 520), uden=(Y + 'udenfor_0.jpg', 130, 0, 1090, 620))
for n in sys.argv[1:] or J: klip(n, *J[n])

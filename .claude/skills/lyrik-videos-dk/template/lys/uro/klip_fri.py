"""klipper rapperen fri i billederne:  python3 klip_fri.py FOTOMAPPE   (isnet fra stile/rapper.py, et par sekunder pr. billede)"""
import sys, os, cv2; H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, os.path.join(H, '../../../stile')); import rapper
UD = dict(p3_0=(0, 686, 0, 1246), winwin_1=(0, None, 0, None), bo_1=(0, None, 0, None), storebror_1=(0, None, 162, 1118))          # udsnit: y0, y1, x0, x1
for n, (a, b, c, d) in UD.items(): cv2.imwrite(f'{sys.argv[1]}/{n}_fri.png', rapper.fri(cv2.imread(f'{sys.argv[1]}/{n}.jpg')[a:b, c:d])); print(n)

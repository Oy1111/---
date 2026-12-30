"""udklippene:  I arbejdsmappen (med foto/): python3 klip.py [navn ...]  ->  fri/*.png. Ét billede ad gangen: modellen (isnet) må ikke hentes af flere på én gang"""
import sys, os, cv2, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), *['..'] * 4, 'stile')); import rapper
os.makedirs('fri', exist_ok=True)
J = dict(toilet=('toilet', (.1, .22, .62, .9), 1), toej=('rum', (0, .6, 1, 1), 1), spritz=('spritz', (0, .1, 1, .9), 1), pizza=('boks2', (0, .3, 1, 1), 1), cola=('cola', (.3, .2, 1, 1), 1), cola2=('cola2', None, 1), jakker=('jakker', (.44, .05, .9, 1), 1), hat=('hat', (.4, 0, 1, 1), 1), tv=('tv', (.15, .3, .85, 1), 1), mini=('mini', None, .6))
def en(n):
    f, c, s = J[n]; I = cv2.imread(f'foto/{f}.jpg')
    if c: h, w = I.shape[:2]; x0, y0, x1, y1 = [int(a * b) for a, b in zip(c, (w, h, w, h))]; I = I[y0:y1, x0:x1]
    if s != 1: I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    A = rapper.fri(I); cv2.imwrite(f'fri/{n}.png', A); print(n, A.shape)
def ben():
    """løberens ben er sorte på mørk baggrund, så isnet kan ikke se dem. GrabCut fra to tegnede omrids (i 900x536)"""
    I = cv2.imread('foto/lob2.jpg'); h, w = I.shape[:2]; G = cv2.resize(I, (900, 536), interpolation=cv2.INTER_AREA)
    def seg(P, Q):
        m = np.full(G.shape[:2], cv2.GC_BGD, np.uint8); cv2.fillPoly(m, [np.int32(P)], cv2.GC_PR_FGD); [cv2.fillPoly(m, [np.int32(q)], cv2.GC_FGD) for q in Q]; cv2.grabCut(G, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK); a = ((m == 1) | (m == 3)).astype(np.uint8) * 255; n, L, St, _ = cv2.connectedComponentsWithStats(a); a = (L == 1 + St[1:, 4].argmax()).astype(np.uint8) * 255
        a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); a = cv2.GaussianBlur(cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 4); return np.clip((a.astype(np.float32) - 95) / 65, 0, 1)
    b1 = seg([(195, 0), (330, 0), (400, 62), (500, 85), (492, 120), (440, 200), (395, 270), (345, 300), (322, 285), (350, 200), (338, 120), (300, 80)], [[(225, 3), (300, 3), (370, 75), (345, 85)], [(390, 90), (430, 90), (420, 170), (360, 260), (345, 280), (360, 180)]])
    b2 = seg([(410, 0), (585, 0), (615, 90), (668, 190), (700, 215), (748, 265), (735, 310), (640, 395), (570, 408), (505, 385), (505, 350), (590, 300), (590, 235), (520, 130), (440, 45)], [[(440, 3), (565, 3), (600, 100), (645, 200), (605, 220), (540, 130)], [(610, 280), (720, 280), (690, 330), (600, 390), (530, 385), (600, 330)]])
    for i, a in enumerate((b1, b2)): cv2.imwrite(f'fri/ben{i + 1}.png', np.dstack([I, (a * 255).astype(np.uint8)]))
if __name__ == '__main__':
    for n in sys.argv[1:] or list(J): en(n)
    if len(sys.argv) < 2: ben()

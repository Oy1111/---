"""python3 sog.py ud.jpg "ord 1" "ord 2" ...  -> kontaktark med de første fotos fra StockSnap (CC0), id under hvert"""
import sys, re, os, time, urllib.request, urllib.parse, numpy as np, cv2, concurrent.futures as cf
D = os.environ['ROD'] + '/sg/t'; os.makedirs(D, exist_ok=True)
g = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) lyric-tool/1.0'}), timeout=40).read()
def en(q):
    try: h = g('https://stocksnap.io/search/' + urllib.parse.quote(q)).decode('utf8', 'ignore')
    except Exception as e: return q, [], repr(e)
    U = re.findall(r'https://cdn\.stocksnap\.io/img-thumbs/280h/[^"]*_([A-Z0-9]{10})\.jpg', h); L = re.findall(r'(https://cdn\.stocksnap\.io/img-thumbs/280h/[^"]*_[A-Z0-9]{10}\.jpg)', h); r = []
    for i, u in list(dict(zip(U, L)).items())[:12]:
        f = f'{D}/{i}.jpg'
        try:
            if not os.path.exists(f): open(f, 'wb').write(g(u)); time.sleep(.15)
            r.append(i)
        except Exception: pass
    return q, r, len(U)
R = []
with cf.ThreadPoolExecutor(3) as ex:
    for q, r, n in ex.map(en, sys.argv[2:]):
        print(q, n, *r); A = np.zeros((172, 12 * 200, 3), np.uint8)
        for k, i in enumerate(r):
            I = cv2.imread(f'{D}/{i}.jpg')
            if I is None: continue
            s = min(196 / I.shape[1], 150 / I.shape[0]); I = cv2.resize(I, None, fx=s, fy=s, interpolation=3); A[:I.shape[0], k * 200:k * 200 + I.shape[1]] = I; cv2.putText(A, i, (k * 200 + 4, 166), 0, .5, (90, 255, 255), 1, 16)
        cv2.putText(A, q, (6, 20), 0, .6, (0, 0, 0), 4, 16); cv2.putText(A, q, (6, 20), 0, .6, (80, 180, 255), 2, 16); R.append(A)
cv2.imwrite(sys.argv[1], np.vstack(R), [1, 88])

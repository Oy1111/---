"""python3 stile/rapper.py "Navn" [mappe] [--link YOUTUBE] [--klip]     finder rigtige billeder af rapperen (brugeren 2026-12-23: "find billeder af rapperen")
Henter pressefotoet (Deezer), alle covers (Deezer og iTunes) og med --link tre billeder fra musikvideoen, finder ansigterne og laver et kontaktark, hvor billederne med ansigt ligger først.
    python3 stile/rapper.py --klip foto.jpg [flere ...]     klipper personen fri af baggrunden -> foto_fri.png (gennemsigtig). Også biler, sko og andre ting
I koden:  sys.path.insert(0, 'stile'); import rapper; rapper.find('Gilli', 'billeder/gilli'); rgba = rapper.fri(cv2.imread('foto.jpg'))
BRUG DEM SÅDAN: som et billede i videoen (plakat, avis, mobil, projektor, klistermærke, halvtone, strik, papirklip). Klip i bevægelse: stile/musikvideo.py. Personens ansigt, krop og handling ændres ikke realistisk, og
personen sættes ikke realistisk ind på et bestemt sted, sammen med andre eller med våben og stoffer. Kilderne står i kilder.txt. Rettighederne er fotografens og pladeselskabets."""
import sys, os, re, json, subprocess, unicodedata, difflib, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); MOD = os.path.join(os.environ.get('XDG_CACHE_HOME', os.path.expanduser('~/.cache')), 'lyrik-videos-dk')
MODEL = {'isnet.onnx': ('https://storage.googleapis.com/ailia-models/dis/isnet-general-use.onnx', 176214888), 'blaze.tflite': ('https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/latest/blaze_face_short_range.tflite', 229746)}
def _curl(u, f=None, *a): r = subprocess.run(['curl', '-s', '-L', '-m', '120', '--retry', '3', *(['-o', f, '-w', '%{http_code}'] if f else []), *a, u], capture_output=True); return r.stdout.decode('utf-8', 'replace')
def model(n):
    f = os.path.join(MOD, n); u, stor = MODEL[n]
    if not os.path.exists(f) or os.path.getsize(f) != stor: os.makedirs(MOD, exist_ok=True); _curl(u, f + '.del'); assert os.path.getsize(f + '.del') == stor, n + ' blev ikke hentet helt'; os.replace(f + '.del', f)
    return f
def _json(u, **k):
    try: return json.loads(_curl(u, None, '-G', *sum([['--data-urlencode', '%s=%s' % q] for q in k.items()], [])))
    except ValueError: return {}
_n = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s.lower().replace('ø', 'o').replace('æ', 'ae').replace('å', 'a')).encode('ascii', 'ignore').decode())
_NET = {}
def ansigter(I):
    """[(x, y, bredde, højde, sikkerhed)] i pixels. Ser på hele billedet og på fem udsnit, så små ansigter også findes"""
    if 'b' not in _NET:
        _NET['b'] = cv2.dnn.readNetFromTFLite(model('blaze.tflite')); A = []
        for g, n in ((16, 2), (8, 6)): A += [((x + .5) / g, (y + .5) / g) for y in range(g) for x in range(g) for _ in range(n)]
        _NET['a'] = np.float32(A)
    h, w = I.shape[:2]; s = max(h, w); F = [(0, 0, w, h)] + [(int(x * w), int(y * h), int(.6 * w), int(.6 * h)) for x, y in ((0, 0), (.4, 0), (0, .4), (.4, .4), (.2, .2))]; R = []
    for x0, y0, b, hh in F:
        u = I[y0:y0 + hh, x0:x0 + b]; m = max(u.shape[:2]); q = np.zeros((m, m, 3), np.uint8); ox, oy = (m - u.shape[1]) // 2, (m - u.shape[0]) // 2; q[oy:oy + u.shape[0], ox:ox + u.shape[1]] = u; q = cv2.resize(q, (128, 128), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32) / 127.5 - 1
        n = _NET['b']; n.setInput(q.transpose(2, 0, 1)[None].copy()); o = n.forward(n.getUnconnectedOutLayersNames()); K, P = (o[0][0], o[1][0]) if o[0].shape[-1] == 16 else (o[1][0], o[0][0]); P = 1 / (1 + np.exp(-np.clip(P[:, 0], -50, 50)))
        for i in np.where(P > .70)[0]: cx, cy = K[i, 0] / 128 + _NET['a'][i, 0], K[i, 1] / 128 + _NET['a'][i, 1]; bw, bh = K[i, 2] / 128, K[i, 3] / 128; R.append([(cx - bw / 2) * m - ox + x0, (cy - bh / 2) * m - oy + y0, bw * m, bh * m, float(P[i])])
    if not R: return []
    k = cv2.dnn.NMSBoxes([[float(v) for v in r[:4]] for r in R], [r[4] for r in R], .70, .3); return sorted([tuple(R[i]) for i in np.array(k).ravel()], key=lambda r: -r[2] * r[3])
def fri(I, kant=1.):
    """personen (eller tingen) klippet fri: BGR ind, BGRA ud i samme størrelse. Ca. 3 sekunder"""
    import onnxruntime as ort
    if 'i' not in _NET: o = ort.SessionOptions(); o.intra_op_num_threads = 4; _NET['i'] = ort.InferenceSession(model('isnet.onnx'), o, providers=['CPUExecutionProvider'])
    h, w = I.shape[:2]; q = cv2.resize(I, (1024, 1024), interpolation=cv2.INTER_AREA if max(h, w) > 1024 else cv2.INTER_CUBIC)[..., ::-1].astype(np.float32) / 255 - .5; a = _NET['i'].run(None, {_NET['i'].get_inputs()[0].name: q.transpose(2, 0, 1)[None]})[0][0, 0]; a = (a - a.min()) / max(1e-6, a.max() - a.min()); a = cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC)
    g = cv2.cvtColor(I, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255; r = max(2, int(max(h, w) / 260)); B = lambda z: cv2.boxFilter(z, -1, (2 * r + 1, 2 * r + 1)); mg, ma = B(g), B(a); A = (B(g * a) - mg * ma) / (B(g * g) - mg * mg + 2e-4); a2 = np.clip(B(A) * g + B(ma - A * mg), 0, 1); a = np.where((a > .03) & (a < .97), a2, a); a = np.clip((a - .08) / .84, 0, 1)   # kanten følger billedets egne kanter
    n, L, S, _ = cv2.connectedComponentsWithStats((a > .4).astype(np.uint8)); st = S[1:, 4].max() if n > 1 else 1; ok = {i for i in range(1, n) if S[i, 4] > .02 * st}; Z = ansigter(I); Z = [z for z in Z if z[2] > .35 * Z[0][2]]
    if Z:                                                                                              # er der et ansigt, så behold personen og smid løse ting som tekst og taleblær væk
        q = [np.bincount(L[max(0, int(z[1])):int(z[1] + z[3]), max(0, int(z[0])):int(z[0] + z[2])].ravel(), minlength=n)[1:] for z in Z]; med = {int(v.argmax()) + 1 for v in q if v.max() > 0}
        if med: ok = med | {i for i in ok if S[i, 4] > .5 * max(S[j, 4] for j in med)}
    m = np.isin(L, list(ok)) if n > 1 else np.ones_like(L, bool); a = a * cv2.dilate(m.astype(np.uint8), np.ones((9, 9), np.uint8))
    for z in Z:                                                                                        # mørke huller ved ansigtet hører til hætten eller håret
        n2, L2, S2, _ = cv2.connectedComponentsWithStats((a < .9).astype(np.uint8)); x0, y0, x1, y1 = z[0] - .5 * z[2], z[1] - .8 * z[3], z[0] + 1.5 * z[2], z[1] + 1.3 * z[3]
        for i in range(1, n2):
            x, y, bb, hh, ar = S2[i]
            if x > 0 and y > 0 and x + bb < w and y + hh < h and x > x0 - .3 * z[2] and x + bb < x1 + .3 * z[2] and y > y0 and y + hh < y1 and ar > 20: a = np.maximum(a, cv2.GaussianBlur(cv2.dilate((L2 == i).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.))
    F = I.astype(np.float32); m = (a > .92).astype(np.float32); s = 3 * kant; D = cv2.GaussianBlur(m, (0, 0), s); C = np.dstack([cv2.GaussianBlur(F[..., i] * m, (0, 0), s) for i in range(3)]) / np.maximum(D, 1e-3)[..., None]; v = ((a < .92) & (D > .02))[..., None]; F = np.where(v, C, F)                                         # baggrundens farve fjernes fra kanten
    return np.dstack([np.clip(F, 0, 255), a * 255]).round().astype(np.uint8)
def _ens(a, b): return np.abs(a - b).mean() < 7
def find(navn, mappe='.', link=None, covers=24):
    os.makedirs(mappe, exist_ok=True); K = []; d = _json('https://api.deezer.com/search/artist', q=navn, limit=12).get('data', []); d = sorted(d, key=lambda x: (-round(difflib.SequenceMatcher(None, _n(x['name']), _n(navn)).ratio(), 1), -x['nb_fan'])); U = []
    if d and difflib.SequenceMatcher(None, _n(d[0]['name']), _n(navn)).ratio() > .7:
        x = d[0]; print('Deezer: %s (%d fans)%s' % (x['name'], x['nb_fan'], '   ANDRE MED SAMME NAVN, så tjek ansigtet: ' + ', '.join('%s %d' % (y['name'], y['nb_fan']) for y in d[1:4] if _n(y['name']) == _n(navn)) if sum(_n(y['name']) == _n(navn) for y in d) > 1 else ''))
        if '/artist//' not in x['picture_xl']: U += [('foto', x['picture_xl'].replace('1000x1000', q), 'pressefoto, Deezer: ' + x['name']) for q in ('1400x1400', '1000x1000')]      # kun kvaliteten 80 findes (24-12). Den lille er reserven; ens billeder bliver til ét
        U += [('cover', a['cover_xl'], 'cover, Deezer: %s - %s' % (x['name'], a['title'])) for a in _json('https://api.deezer.com/artist/%d/albums' % x['id'], limit=50).get('data', []) if a.get('cover_xl')][:covers]
    else: print('Deezer kender ikke', navn)
    I_ = [r for r in _json('https://itunes.apple.com/search', term=navn, country='dk', entity='album', limit=50).get('results', []) if _n(navn) in _n(r.get('artistName', '') + r.get('collectionName', ''))]
    U += [('cover', r['artworkUrl100'].replace('100x100bb', '1500x1500bb'), 'cover, iTunes: %s - %s' % (r['artistName'], r['collectionName'])) for r in I_][:covers]; print('%d adresser' % len(U)); P = [(subprocess.Popen(['curl', '-s', '-L', '-m', '40', '--retry', '2', '-o', '%s/_%d' % (mappe, i), u]), i) for i, (_, u, _) in enumerate(U)]; [p.wait() for p, _ in P]; T = []
    for i, (art, u, om) in enumerate(U):
        f = '%s/_%d' % (mappe, i); I = cv2.imread(f) if os.path.exists(f) else None; (os.path.exists(f) and os.remove(f))
        if I is None or min(I.shape[:2]) < 200: continue
        t = cv2.GaussianBlur(cv2.resize(I, (24, 24), interpolation=cv2.INTER_AREA), (0, 0), 1).astype(np.float32); j = next((j for j, q in enumerate(T) if _ens(t, q)), None)
        if j is None: T.append(t); K.append([art, I, om, u])
        elif I.shape[0] > K[j][1].shape[0] * 1.2 and K[j][0] == art: K[j] = [art, I, om, u]
    if link:
        import tempfile, glob; m = tempfile.mkdtemp(); o = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'link.py'), link, m], capture_output=True, text=True).stdout; F = sorted(glob.glob(m + '/v[123].jpg'))
        if o.startswith('COVER') or '\nCOVER' in o: print('Linket viser kun coveret, ikke en musikvideo'); f = m + '/cover_uden_kant.jpg'; K += [['linkcover', cv2.imread(f), 'coveret fra ' + link, link]] if os.path.exists(f) else []
        else: K += [['video', cv2.imread(f), 'musikvideoen ' + link, link] for f in F]
    R = []
    for art, I, om, u in K: A = ansigter(I); a = A[0] if A else None; R.append((art, I, om, u, len(A), a, 0 if a is None else a[2] / I.shape[1]))
    R.sort(key=lambda r: (r[0] != 'foto', -(r[4] > 0), -r[6])); B = []; tal = {}; L = open(mappe + '/kilder.txt', 'w')
    for art, I, om, u, n, a, stor in R:
        tal[art] = tal.get(art, 0) + 1; f = '%s-%02d.jpg' % (art, tal[art]); cv2.imwrite('%s/%s' % (mappe, f), I, [1, 95]); L.write('%s\t%s\t%s\n' % (f, om, u)); s = '%s  %dx%d  %s' % (f, I.shape[1], I.shape[0], 'ansigt %d px%s' % (a[2], '' if n == 1 else ', %d i alt' % n) if n else 'intet ansigt'); print('  ' + s + '   ' + om[:90]); k = 300 / max(I.shape[:2]); q = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); z = np.full((340, 310, 3), 24, np.uint8); z[5:5 + q.shape[0], 5:5 + q.shape[1]] = q
        if a is not None: cv2.rectangle(z, (int(a[0] * k) + 5, int(a[1] * k) + 5), (int((a[0] + a[2]) * k) + 5, int((a[1] + a[3]) * k) + 5), (80, 230, 90), 2)
        cv2.putText(z, f, (8, 330), cv2.FONT_HERSHEY_SIMPLEX, .55, (235, 235, 235), 1, cv2.LINE_AA); B.append(z)
    L.close()
    if B: n = min(6, len(B)); B += [np.full((340, 310, 3), 24, np.uint8)] * (-len(B) % n); cv2.imwrite(mappe + '/ark.jpg', np.vstack([np.hstack(B[i:i + n]) for i in range(0, len(B), n)]), [1, 88]); print('Kontaktark: %s/ark.jpg   Kilder: %s/kilder.txt' % (mappe, mappe))
    return R
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'): sys.exit(__doc__)
    if a[0] == '--klip':
        for f in a[1:]: o = fri(cv2.imread(f)); y, x = np.where(o[..., 3] > 8); g = os.path.splitext(f)[0] + '_fri.png'; cv2.imwrite(g, o[y.min():y.max() + 1, x.min():x.max() + 1]); print(g, '%dx%d' % (x.max() - x.min() + 1, y.max() - y.min() + 1))
        sys.exit()
    link = a[a.index('--link') + 1] if '--link' in a else None; k = '--klip' in a; p = [x for i, x in enumerate(a) if x != '--klip' and x != '--link' and (i == 0 or a[i - 1] != '--link')]; m = p[1] if len(p) > 1 else 'billeder/' + _n(p[0]); R = find(p[0], m, link)
    if k: [cv2.imwrite('%s/%s-fri.png' % (m, r[0]), fri(r[1])) for r in R[:1]]

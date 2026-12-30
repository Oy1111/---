"""Coveret bliver hele verdenen (brugerens reference 2026-12-30: Molo – Udsigt). Tag tingene ud af coveret, lav coverets bund til en
hel 9:16-flade, og skriv ord og mærker i coverets eget materiale. Læs README.md ved siden af.
  python3 cover.py ting cover.jpg mappe "baad=430,270,560,630" "ski=280,590,320,680" …    # bokse i coverets egne px -> mappe/baad.png …
  python3 cover.py bund cover.jpg mappe [bredde hoejde] ["vaek=x0,y0,x1,y1" …]            # -> mappe/bund.jpg uden ting og tekst
"""
import sys, os, functools, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..'))
f32 = np.float32
def boks(s): n, v = s.split('='); return n, tuple(int(float(q)) for q in v.split(','))
def ting(C, b, luft=.25, kant=1.2):
    """klipper én ting fri med GrabCut. Boksen skal gå HELT tæt om tingen. C er BGR. Giver BGRA og stedet (x, y) i coveret"""
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0; lx, ly = int(w * luft) + 6, int(h * luft) + 6; X0, Y0, X1, Y1 = max(0, x0 - lx), max(0, y0 - ly), min(C.shape[1], x1 + lx), min(C.shape[0], y1 + ly)
    U = C[Y0:Y1, X0:X1]; s = max(1., 420 / max(U.shape[:2])); V = cv2.resize(U, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); m = np.full(V.shape[:2], cv2.GC_BGD, np.uint8)
    cv2.setRNGSeed(1); r = (int((x0 - X0) * s), int((y0 - Y0) * s), int(w * s), int(h * s)); cv2.grabCut(V, m, r, np.zeros((1, 65)), np.zeros((1, 65)), 7, cv2.GC_INIT_WITH_RECT)
    a = ((m == 1) | (m == 3)).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(a)
    if n > 1: a = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)                              # kun det største stykke
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); k, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); a = np.zeros_like(a); cv2.drawContours(a, k, -1, 1, -1)
    a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)).astype(f32), (0, 0), kant * max(1, s * .6)); return np.dstack([V, (a * 255).astype(np.uint8)]), (X0, Y0), s
def ud_af(C, bokse, vok=8):
    """masken over alt, der ikke er bund (1 = hul)"""
    m = np.zeros(C.shape[:2], np.uint8)
    for x0, y0, x1, y1 in bokse: m[max(0, y0 - vok):y1 + vok, max(0, x0 - vok):x1 + vok] = 1
    return m
def _soem(e):
    """den billigste vej ned gennem fejlen e (h, w): True til venstre for snittet"""
    h, w = e.shape; D = e.copy()
    for i in range(1, h): p = np.pad(D[i - 1], 1, constant_values=1e9); D[i] += np.minimum(np.minimum(p[:-2], p[1:-1]), p[2:])
    j = int(D[-1].argmin()); M = np.zeros((h, w), bool)
    for i in range(h - 1, -1, -1):
        M[i, :j] = 1
        if i: a = max(0, j - 1); j = a + int(D[i - 1, a:j + 2].argmin())
    return M
def bund(C, hul, w=1500, h=2600, skala=1.15, bl=230, ov=100, frø=3):
    """coverets bund som en ny, stor flade uden gentagelser (billedtæppe: stykker af coveret syet sammen, hvor de ligner hinanden mest).
    Virker på vand, asfalt, stof, himmel, papir, græs. Er bunden et RUM eller et ansigt, så brug et rigtigt foto af samme sted i coverets farver"""
    C = cv2.resize(C, None, fx=skala, fy=skala, interpolation=cv2.INTER_CUBIC).astype(f32); g = cv2.resize(hul, C.shape[1::-1], interpolation=cv2.INTER_NEAREST).astype(f32)
    l = cv2.GaussianBlur(C * (1 - g[..., None]), (0, 0), 55) / np.maximum(cv2.GaussianBlur(1 - g, (0, 0), 55), 1e-3)[..., None]; K = C - l * .92; mid = (C * (1 - g[..., None])).sum((0, 1)) / (1 - g).sum() * .92     # ens lys overalt, så stykkerne passer
    S = cv2.integral(g)[bl:, bl:] + cv2.integral(g)[:-bl, :-bl] - cv2.integral(g)[bl:, :-bl] - cv2.integral(g)[:-bl, bl:]; Y, X = np.where(S < 1)
    if len(Y) < 50: raise SystemExit('der er for lidt ren bund: gør bl mindre, eller brug et foto')
    r = np.random.default_rng(frø); T = bl - ov; O = np.zeros((h + bl, w + bl, 3), f32); sidst = []
    for y in range(0, h, T):
        for x in range(0, w, T):
            V = r.choice(len(Y), min(320, len(Y)), replace=False); best = None
            for i in V:
                P = K[Y[i]:Y[i] + bl, X[i]:X[i] + bl]; e = 0.
                if x: e += ((P[::3, :ov:3] - O[y:y + bl:3, x:x + ov:3]) ** 2).mean()
                if y: e += ((P[:ov:3, ::3] - O[y:y + ov:3, x:x + bl:3]) ** 2).mean()
                e *= 1 + 6 * sum(abs(Y[i] - a) + abs(X[i] - b) < bl * .8 for a, b in sidst[-26:])          # ikke det samme stykke lige ved siden af
                if best is None or e < best[0]: best = (e, i)
            i = best[1]; P = K[Y[i]:Y[i] + bl, X[i]:X[i] + bl]; sidst.append((Y[i], X[i])); G = O[y:y + bl, x:x + bl]; m = np.zeros((bl, bl), bool)
            if x: m[:, :ov] |= _soem(((P[:, :ov] - G[:, :ov]) ** 2).sum(2))
            if y: m[:ov] |= _soem(((P[:ov] - G[:ov]) ** 2).sum(2).T).T
            q = cv2.GaussianBlur(m.astype(f32), (0, 0), 9)[..., None]; q = q if x or y else q * 0; O[y:y + bl, x:x + bl] = G * q + P * (1 - q)
    return np.clip((O[:h, :w] + mid) * (1 + .055 * _st(w, h, 520, frø, 2))[..., None], 0, 255).astype(np.uint8)          # store, bløde forskelle i lyset, så fladen ikke ser ens ud
@functools.lru_cache(8)
def _st(w, h, s, frø, okt=4):
    r = np.random.default_rng(frø); O = np.zeros((h, w), f32); a = 1.
    for o in range(okt): q = r.standard_normal((max(3, int(h / s) + 3), max(3, int(w / s) + 3))).astype(f32); O += a * cv2.resize(q, (w, h), interpolation=cv2.INTER_CUBIC); a *= .55; s = max(1.5, s / 2)
    return O / O.std()
def skrevet(m, farve=(1., 1., 1.), ru=9., bred=46., frø=1, frem=1., skaer=(.55, .85, .85), lag=.55):
    """gør en maske (0-1: ord, mærke, streg, ring) til coverets materiale: flosset kant, prikker udenfor og et svagt skær omkring. Farver er lineære 0-1.
    frem = hvor langt skriften er nået fra venstre mod højre (0-1). Giver (farve, alfa)"""
    h, w = m.shape; x, y = np.meshgrid(np.arange(w, dtype=f32), np.arange(h, dtype=f32)); u, v = _st(w, h, bred, frø), _st(w, h, bred, frø + 1); a = cv2.remap(m.astype(f32), x + u * ru, y + v * ru, cv2.INTER_LINEAR)
    d = cv2.GaussianBlur(a, (0, 0), 5); n = _st(w, h, 15, frø + 2); a = np.clip((d - .55 + n * .10) / .22, 0, 1); naer = cv2.GaussianBlur(m.astype(f32), (0, 0), 15); pr = np.clip((naer - .22 + _st(w, h, 5, frø + 3) * .15) / .34, 0, 1) * np.clip(naer / .12, 0, 1) * .26
    if frem < 1: q = np.clip((frem * (w + 120) - 60 - x + n * 14) / 46, 0, 1); a, pr, d = a * q, pr * q, d * q
    ly = (.66 + .34 * np.clip(.62 + n * .20 + _st(w, h, 5, frø + 5, 2) * .16 + _st(w, h, 40, frø + 4) * .20, 0, 1))[..., None]; g = np.clip(cv2.GaussianBlur(d, (0, 0), 16) * 1.3, 0, 1) * lag * .5; A = np.maximum(np.maximum(a, pr), g); f = np.array(farve, f32) * ly; s = np.array(farve, f32) * np.array(skaer, f32)
    k = (np.maximum(a, pr) / np.maximum(A, 1e-3))[..., None]; return f * k + s * (1 - k) * .8, A
if __name__ == '__main__':
    C = cv2.imread(sys.argv[2]); D = sys.argv[3]; os.makedirs(D, exist_ok=True); R = sys.argv[4:]
    if sys.argv[1] == 'ting':
        A = []
        for q in R: n, b = boks(q); I, p, s = ting(C, b); cv2.imwrite(f'{D}/{n}.png', I); print(n, I.shape[1::-1], 'px, ligger ved', p, 'forstørret', round(s, 2))
    else:
        t = [int(q) for q in R if q.isdigit()]; b = [boks(q)[1] for q in R if '=' in q]; w, h = (t + [1500, 2600])[:2] if len(t) > 1 else (1500, 2600); B = bund(C, ud_af(C, b), w, h); cv2.imwrite(f'{D}/bund.jpg', B, [1, 94]); print('bund.jpg', B.shape[1::-1])

"""sangteksten på skærmen: én blok ad gangen i øverste tredjedel. Ordet er uskarpt, til det bliver sunget. '|' = ny række, '*' = kæmpe nøgleord, '~' = uden mellemrum foran"""
import json, re, functools, numpy as np, cv2, skia
import os, sys; sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)) + '/../..']
from lys import _tf, _rgba, W, H, f32
TEKST = """folk | *snakker
hør' ikk' på | *nogen
for de falsk' som | *silikone
jeg' en ener | vi ku' bli' | *til to
ska' vi ikk' løbe | *risikoen
du en af | *trillion
selv ligner du et | *stil~ikon
hvis de | *truer dig
bli' i | *troen
det kun dig | der' i mit | *hovede
jeg ser det | *igen
og du | *klar
som en | *plastik~pose
mine | *tanker
det | *banker
og du sidder | *fast
i | *hovedet
jeg klarer mig
jeg har | *dig
det ligemeget hva' | du ska' | *bruge
ingen andre der | *brænder mig
du får mit | *hjerte
til at | *gå
*boom
*boom
*boom
*boom | *boom | *boom
til at | *gå
*boom
*boom
*boom
du får mit | *hjerte
til at gå | sidder | *fast
lig'som | *superlim
jeg ville ønske | at du var | *min
faktisk ønsker jeg | *tusind | *ting
men bare du med så det | *super | *fint
bare du med så det | *super | *fint
*mercedes | *benz
nå vi | *suser ind
og | *hundrede
lig'som jeg | *husker | *hend'
vi holder | *sammen
bare tro | *på det"""
FARVE = f32((.90, .845, .72)); O = json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/ord.json'))
@functools.lru_cache(None)
def _maal(st): f = skia.Font(_tf('anton'), st); f.setSubpixel(True); return f, f.getMetrics().fCapHeight
def _b(s, st): f = _maal(st)[0]; return f.measureText(s)
def blokke():
    B, i = [], 0; ren = lambda s: re.sub(r"[^a-zæøå]", '', s.lower())
    for l in TEKST.split('\n'):
        R = []
        for r in l.split('|'):
            r = r.strip(); k = r.startswith('*'); r = r.lstrip('*'); O_ = []
            for w in r.replace('~', ' ~').split():
                assert ren(w) == ren(O[i][0]).replace('fuck', 'fck'), (w, O[i]); O_.append((w.lstrip('~').upper().replace('#', '*'), O[i][1], w.startswith('~'))); i += 1
            R.append((k, O_))
        B.append(R)
    assert i == len(O), (i, len(O)); U = []
    for n, R in enumerate(B):
        t0 = R[0][1][0][1]; sidst = R[-1][1][-1][1]; nt = B[n + 1][0][1][0][1] if n + 1 < len(B) else 52.76
        if nt - sidst < .50: t1, fa = min(nt - .06, max(nt - .14, sidst + .13)), .08                 # tæt på næste linje: hurtigt væk
        else: t1, fa = min(nt - .24, sidst + 1.5), .15
        ene = lambda q: 0 <= q < len(B) and len(B[q]) == 1 and B[q][0][1][0][0] == 'BOOM'; nr = (0 if not ene(n - 1) else 1 if not ene(n - 2) else 2) if ene(n) else None          # BOOM vokser for hvert slag
        U.append((t0, t1, _saet(R) if nr is None else _saet(R, br=(560, 740, 930)[nr]), fa))
    return U
def _saet(R, top=196, maks=508, br=930, luft=30):
    """rækkerne: (ord, x, grundlinje, størrelse, tid)"""
    st = []
    for k, o in R:
        s = ' '.join(w for w, _, _ in o).replace('- ', '-'); st.append(min(460 if k else 108, int(100 * (br if k else 880) / _b(s, 100))))
    c = [_maal(s)[1] for s in st]; sm = sum(c) + luft * (len(R) - 1)
    aa = [1.36 if i and any('Å' in w for w, _, _ in o) else 1. for i, (k, o) in enumerate(R)]          # bollen over Å skal have plads
    if sum(q * e for q, e in zip(c, aa)) + luft * (len(R) - 1) > maks: kk = [k for k, _ in R]; f = (maks - luft * (len(R) - 1) - sum(q * e for q, e, k in zip(c, aa, kk) if not k)) / sum(q * e for q, e, k in zip(c, aa, kk) if k); st = [int(s * f) if k else s for s, k in zip(st, kk)]; c = [_maal(s)[1] for s in st]; sm = sum(c) + luft * (len(R) - 1)
    aa = [(e - 1) * h for e, h in zip(aa, c)]
    y = top + max(0, (430 - sm - sum(aa)) * .5); U = []
    for (k, o), s, h, e in zip(R, st, c, aa):
        y += h + e; m = _b(' ', s) * .95; b = sum(_b(w, s) for w, _, _ in o) + sum(0 if t else m for _, _, t in o[1:]); x = 540 - b / 2
        for j, (w, t, tæt) in enumerate(o):
            if j and not tæt: x += m
            U.append((w, x, y, s, t)); x += _b(w, s)
        y += luft
    return U
@functools.lru_cache(400)
def _ordet(w, st, sl):
    """ordets maske, sløret sl px (i kvart størrelse, når det er meget)"""
    f, cap = _maal(st); b = int(f.measureText(w)) + 2; m = 96; S = skia.Surface(b + 2 * m, int(cap * 1.32) + 2 * m); c = S.getCanvas(); c.clear(0); c.drawString(w, m, m + cap * 1.12, f, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); A = _rgba(S)[..., 3].copy()
    return (cv2.GaussianBlur(A, (0, 0), sl) if sl > .3 else A), m, m + cap * 1.12
B_ = None
def paa(I, t):
    """lægger teksten på billedet (lineært lys)"""
    global B_
    if B_ is None: B_ = blokke()
    for t0, t1, U, fa in B_:
        if not t0 - .12 <= t < t1 + fa: continue
        ud = np.clip((t - t1) / fa, 0, 1); L = np.zeros((1000, W), f32)
        for w, x, y, st, tid in U:
            k = np.clip((t - tid + .07) / .11, 0, 1)
            if k <= 0: continue
            sl = round(max(24 * (1 - k) ** 1.6, 20 * ud ** 1.4) * (.55 + .45 * min(1, st / 260)) * 2) / 2; A, mx, my = _ordet(w, st, sl); X, Y = x - mx, y - my - 46 * ud ** 1.5; x0, y0 = int(np.floor(X)), int(np.floor(Y)); h, b = A.shape; A = cv2.warpAffine(A, f32([[1, 0, X - x0], [0, 1, Y - y0]]), (b, h)) * (k ** .7 * (1 - ud) ** .8)
            a, c, d, e = max(0, x0), max(0, y0), min(W, x0 + b), min(1000, y0 + h); q = L[c:e, a:d]; np.maximum(q, A[c - y0:e - y0, a - x0:d - x0], out=q)
        s = cv2.resize(cv2.GaussianBlur(cv2.resize(L, (W // 4, 250), interpolation=cv2.INTER_AREA), (0, 0), 9), (W, 1000)); U_ = I[:1000]; U_ *= (1 - .62 * np.clip(s * 1.25, 0, 1))[..., None]; k = L[..., None]; U_ *= 1 - k; U_ += k * FARVE
    return I
if __name__ == '__main__':
    B = blokke(); n = 0
    for (a, b, U, fa), nx in zip(B, B[1:] + [None]):
        for w, x, y, s, t in U:
            if b + fa + .05 - t < .25: print('kort: %s %.2f-%.2f = %.2f' % (w, t, b, b - t)); n += 1
        lo, hi = min(q[1] for q in U), max(q[1] + _b(q[0], q[3]) for q in U); y1 = max(q[2] for q in U)
        if lo < 60 or hi > 1020 or y1 > 720: print('plads', U[0][0], round(lo), round(hi), round(y1))
    print(len(B), 'blokke', n, 'korte ord')

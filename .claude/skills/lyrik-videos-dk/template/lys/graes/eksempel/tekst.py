"""teksten som hvid stribemaling paa plaenen: Anton, ét ord ad gangen, en lille linje og ét stort noegleord"""
from plaen import *
TT = os.path.join(SK, 'template/ting/ttf')
@functools.lru_cache(8)
def tf(n='anton'): return skia.Typeface.MakeFromFile(f'{TT}/{n}.ttf')
@functools.lru_cache(256)
def ft(st, n='anton'): f = skia.Font(tf(n), st); f.setSubpixel(True); return f
KAP = .885
def bred(s, st, sp=.012, n='anton'): f = ft(st, n); return sum(f.measureText(c) for c in s) + sp * st * (len(s) - 1)
def skriv(c, s, x, y, st, p, sp=.012, n='anton', just='m'):
    f = ft(st, n); x -= {'m': .5, 'v': 0, 'h': 1}[just] * bred(s, st, sp, n)
    for ch in s: c.drawString(ch, x, y, f, p); x += f.measureText(ch) + sp * st
# en blok: ord-tider, raekker [(tekst, stoerrelse)], hvornaar den forsvinder. Ordene i raekkerne faar tiderne i raekkefoelge
class Blok:
    """ud_ og fra maa vaere én tid eller én pr. raekke"""
    def __init__(s, raekker, tider, ud_, y=186, luft=26, maks=950, fra=None, roed=()):
        R = len(raekker); L = lambda v: list(v) if isinstance(v, (list, tuple)) else [v] * R
        s.ord = []; i = 0; yy = y; s.roed = set(roed); U = L(ud_); F = L(tider[0] - .30 if fra is None else fra)
        for ri, (r, st) in enumerate(raekker):
            st = min(st, st * maks / bred(r, st)); kr = any(q in 'ÅÉ' for q in r); yy += (max(0, .30 * st - luft + 14) if kr else 0); bund = yy + KAP * st; x = W / 2 - bred(r, st) / 2
            for o in r.split(' '): s.ord.append((o, x, bund, st, tider[i], i, F[ri], U[ri])); x += bred(o + ' ', st) + .012 * st; i += 1
            yy = bund + luft
        s.bund = yy; s.t0 = min(F); s.t1 = max(U)
        assert i == len(tider), (raekker, i, len(tider))
    @functools.cached_property
    def lag(s):
        n = len(s.ord); K = np.full((CH, CW), -1, np.int8); A = np.zeros((CH, CW), f32)
        for o, x, y, st, t0, i, f_, u_ in s.ord:
            q = tegn(lambda c: skriv(c, o, x, y, st, pen(), just='v')); m = cv2.dilate(q, np.ones((9, 9))) > 0; K[m] = i; A = np.maximum(A, q)
        ys = np.nonzero(A.max(1))[0]; return K, A, (max(0, ys[0] - 12), min(CH, ys[-1] + 13))
    def felt(s, t, rn):
        """(creme, roed). rn = straaenes tilfaeldige tal, saa malingen kommer straa for straa"""
        if t < s.t0 or t > s.t1 + .12: return None, None
        K, A, (a, b) = s.lag; n = len(s.ord); tt, tf_, tu = (np.array([w[j] for w in s.ord] + [0], f32) for j in (4, 6, 7)); k = K[a:b]; r = rn[a:b]
        sv = .13 * np.clip((t - tf_[k]) / .25, 0, 1); al = np.clip((t - tt[k] + .055 - r * .065) / .030, 0, 1); al = sv + (1 - sv) * al; al = al * np.clip(1 - (t - tu[k] - r * .06) / .035, 0, 1)
        U = np.zeros((CH, CW), f32); U[a:b] = np.where(K[a:b] >= 0, al, 0) * A[a:b]
        if s.roed:
            ro = np.isin(K, list(s.roed)); return U * ~ro, U * ro
        return U, None
# ---- tiderne: raat fra ctc, slaas op pr. linje
import json
RAA = json.load(open(os.path.join(HER, 'ord.json')))
def T(l, a=0, b=None): L = [q[1] for q in RAA[l]]; return L[a:b]
# linjerne i RAA: 1 aarhus 2 koebenhavn 3 maerke 4 navn 5 faelles 6 forelsket 7 komme 8 fucked 9 ham 10 mor 11 slags 12 jagt 13 tror 14 kontakt 15 skred 17 gaaet 18 staaet 19 alene 20 gaaet mig 21 staaet mig 22 naar 23 kongens
BLOKKE = [
 Blok([('HUN ER FRA', 116), ('ÅRHUS', 330)], T(1), 2.02, fra=-.18),
 Blok([('OG JEG ER FRA', 116), ('KØBENHAVN', 330)], T(2), 4.30),
 Blok([('OG HUN HAVDE', 104), ('LAGT MÆRK\'', 290), ('TIL MIG', 104)], T(3), 5.88),
 Blok([('LANG TID FØR', 210), ('AT JEG HAVDE KENDT', 104), ('HENDES NAVN', 210)], T(4), 8.92, luft=30),
 Blok([('OG VI HAVDE IKKE', 104), ('SÅ MEGET TIL', 104), ('FÆLLES', 300)], T(5), 11.05),
 Blok([('MEN VI BLEV LIDT', 116), ('FORELSKET', 330)], T(6), 13.50),
 Blok([('OG INGEN DE HAVDE', 104), ('SET DEN', 104), ('KOMME', 320)], T(7), (15.16, 15.16, 15.52), fra=13.6),
 Blok([('AT DU VAR SÅ', 116), ('F*CKED OP', 330)], T(8, 0, 6), (16.34, 16.78), fra=(15.20, 15.60)),
 Blok([('AT DET VAR HAM', 116), ('DU TOG HJEM', 270), ('MED', 104)], T(8, 6) + T(9), 18.24, fra=(16.40, 16.86, 16.86)),
 Blok([('MIN MOR', 340)], T(10), 20.62),
 Blok([('HUN HAVDE', 104), ('ADVARET MIG', 240), ('OM DIN SLAGS', 190)], T(11), 24.08),
 Blok([('HUN SAGDE', 104), ('SMUKKE PIGER', 230), ('ER ALTID PÅ JAGT', 200)], T(12), 27.60),
 Blok([('MEN JEG', 130), ('TROR', 360)], T(13), 29.86, fra=27.66),
 Blok([('AT VI STADIGVÆK', 116), ('KU\' HA\' HOLDT', 116), ('KONTAKT', 330)], T(14), 33.38),
 Blok([('MEN DU', 130), ('SKRED!', 370)], T(15, 0, 3), 34.70),
 Blok([('SAMMEN MED HAM', 190), ('FREM FOR MIG', 230)], T(15, 3), 36.86),
 Blok([('JEG SKU\' HA\'', 116), ('GÅET', 290), ('HER MED DIG', 116)], T(17), 39.14),
 Blok([('JEG SKU\' HA\'', 116), ('STÅET', 290), ('HER MED DIG', 116)], T(18), 41.38),
 Blok([('OG JEG HÅBER DU ER', 116), ('ALENE', 340)], T(19, 0, 6), 43.78),
 Blok([('SYND MAN', 130), ('ÆRGER SIG', 300)], T(19, 6), 46.06, fra=43.82),
 Blok([('DU SKU\' HA\'', 116), ('GÅET', 290), ('HER MED MIG', 116)], T(20), 48.36),
 Blok([('DU SKU\' HA\'', 116), ('STÅET', 290), ('HER MED MIG', 116)], T(21), 50.32),
 Blok([('DU NÅR DET', 130), ('HELE', 330)], T(22, 0, 4), 51.86),
 Blok([('MEN DU', 130), ('NÅEDE', 330)], T(22, 4), 53.20, fra=51.90),
 Blok([('IK\' I', 130), ('KONGENS HAVE', 270), ('MED MIG', 170)], T(23), 55.30, fra=53.24),
]
# den gamle linje er vaek, foer den nye bliver sunget
for _i, _b in enumerate(BLOKKE):
    _n = BLOKKE[(_i + 1) % len(BLOKKE)]; _f = min(w[4] for w in _n.ord) + (55.4 if _i == len(BLOKKE) - 1 else 0); _g = _f - .15
    for _j, w in enumerate(_b.ord):
        if w[7] > _g and w[7] < _f + .2: _b.ord[_j] = (*w[:7], max(_g, min(w[7], w[4] + .28)))
    _b.t1 = max(w[7] for w in _b.ord)
def tjek():
    """hvor laenge staar hvert ord frit? skriv dem under .30 s"""
    for b in BLOKKE:
        for w in b.ord:
            if w[7] - w[4] < .30: print('KORT', w[0], round(w[7] - w[4], 2))
    for b in BLOKKE: print(f'{b.t0:6.2f} {b.t1:6.2f} bund {b.bund:4.0f}  ' + ' '.join(w[0] for w in b.ord))

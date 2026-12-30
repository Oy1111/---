"""Teksten til Vis dit hjerte: ren Anton i creme, en lille linje og ét kæmpe nøgleord. Ordene ligger der svagt på forhånd og bliver tændt på ordet. Tiderne er mp3'ens egne sekunder"""
import math, functools, numpy as np, skia, lys as Y
from lys import stak, skrift, CREME, d_, ud, blod, f32
S0 = 12.54739; P = .4133; FPS = 30; N = 1637; BEAT = P
T = lambda s: s - S0
RUB = (.93, .20, .19); GUL = (1., .80, .48)
def bid(til, *rk, y=150, fra=None, luft=24):
    """én blok. rk = (størrelse, [(ord, mp3-tid) ...], valg)"""
    R = []; f0 = T(min(o[1] for r in rk for o in r[1]))
    for r in rk: st, o = r[0], r[1]; k = dict(r[2]) if len(r) > 2 else {}; R.append(dict(ord=[(a, T(b)) for a, b in o], st=st, til=T(til), fra=T(fra) if fra else f0 - .16, venter=.26, ind='slag' if st > 170 else 'ton', **k))
    return stak(y, *R, luft=luft)
r_ = lambda *o: dict(f={q: RUB for q in o})
B = []
B += bid(14.60, (112, [('ELSKER', 13.46), ('DIG', 13.82), ('SÅ', 14.00)]), (330, [('HØJT', 14.18)]), fra=S0 + .28)
B += bid(16.28, (112, [('KAN', 14.52), ('ALDRIG', 14.70), ('ELSKE', 15.04)]), (250, [('NOGEN', 15.38)]), (112, [('IGEN', 15.66)]), fra=14.50)
B += bid(17.80, (112, [('KAN', 16.42), ('MAN', 16.56)]), (300, [('DØ', 16.75)], r_('DØ')), (112, [('AF', 16.93), ('AT', 17.00), ('VÆRE', 17.12), ('FORELSKET', 17.32)]))
B += bid(19.95, (104, [('TROR', 17.90), ('DET', 18.12), ('BEDST', 18.30), ('HVIS', 18.50), ('VI', 18.70)]), (215, [('BARE', 18.92), ('VENNER', 19.12)]), fra=17.88)
B += bid(21.12, (270, [('VERDEN', 20.07)]), (120, [('VED', 20.43), ('MINE', 20.61), ('FØDDER', 20.79)]))
B += bid(23.20, (112, [('HVORFOR', 21.19), ('DU', 21.59), ('IKK\'', 21.81), ('I', 22.07)]), (230, [('MINE', 22.21), ('ARM\'', 22.48)]), (112, [('NU', 22.73)]), fra=21.17)
B += bid(25.25, (112, [('GUD', 23.30), ('VED', 23.49), ('JEG', 23.73), ('VIL\'', 23.87)]), (104, [('TAGE', 24.09), ('DET', 24.31), ('HEL\'', 24.50)]), (270, [('TILBAGE', 24.75)]))
B += bid(26.36, (120, [('HVIS', 25.33), ('JEG', 25.57)]), (290, [('BARE', 25.73), ('KU\'', 25.95)]), fra=25.31)
B += bid(27.76, (112, [('DU', 26.46), ('ELSKER', 26.65), ('MIG', 26.99), ('SÅ', 27.21)]), (330, [('HØJT', 27.39)]), fra=26.42)
B += bid(29.54, (112, [('DU', 27.72), ('SIGER', 27.83), ('DU', 28.03)]), (300, [('DØR', 28.21)], r_('DØR')), (112, [('HVIS', 28.43), ('DU', 28.65), ('IKK\'', 28.86), ('MED', 29.06), ('MIG', 29.21)]), fra=27.66)
B += bid(31.13, (112, [('MEN', 29.61), ('VI', 29.77), ('BEGGE', 29.94), ('ER', 30.14)]), (120, [('SAMMEN', 30.30), ('MED', 30.57)]), (290, [('ANDRE', 30.79)]), fra=29.58)
B += bid(33.18, (112, [('OG', 31.17), ('VI', 31.33), ('ER', 31.44), ('BEG\'', 31.53), ('TO', 31.73)]), (225, [('BEDRE', 31.97)]), (225, [('STEDER', 32.27)]), fra=31.16, luft=20)
B += bid(34.40, (128, [('HR.', 33.31), ('OG', 33.64), ('FRU', 33.79)]), (350, [('HOV', 34.00)], r_('HOV')))
B += bid(36.42, (112, [('FUCK', 34.35), ('SKAL', 34.53), ('MAN', 34.72), ('GØRE', 34.88)]), (112, [('FOR', 35.09), ('VI\'', 35.28), ('BARE', 35.48)]), (235, [('MENNESKER', 35.70)]), fra=34.28)
B += bid(37.83, (112, [('SES', 36.54), ('MED', 36.84), ('DEM', 36.99)]), (112, [('DER', 37.16), ('ER', 37.28)]), (240, [('LIGEGLADE', 37.38)]))
B += bid(39.42, (112, [('OG', 37.86), ('TAG', 37.96)]), (230, [('HJEM', 38.17)], dict(f={'HJEM': GUL})), (112, [('TIL', 38.40), ('DEM', 38.58), ('VI', 38.81), ('ELSKER', 39.02)]), fra=37.85)
B += bid(42.02, (112, [('VIS', 39.44), ('DIT', 39.58)]), (300, [('HJERTE', 39.74)], r_('HJERTE')), (190, [('FREM', 40.62)]), fra=39.43)
B += bid(44.42, (112, [('FØR', 42.22), ('DU', 42.64)]), (250, [('GLEMMER', 43.02)]), (170, [('MIG', 43.98)]))
B += bid(45.80, (112, [('DET\'', 44.48), ('TANKEN', 44.68), ('SOM', 45.13), ('DER', 45.34)]), (290, [('TÆLLER', 45.48)]), fra=44.46)
B += bid(47.08, (128, [('JEG\'', 45.86)]), (340, [('VÆK', 46.12)]), fra=45.84)
B += bid(49.12, (128, [('NÅR', 47.17), ('DU', 47.71)]), (270, [('VÅGNER', 47.87)]), fra=47.12)
B += bid(52.05, (112, [('SÅ', 49.27)]), (260, [('NYD', 49.53), ('MIG', 50.12)]), (128, [('MENS', 50.31), ('DU', 50.66), ('KAN', 50.92)]))
B += bid(55.00, (112, [('VI\'', 52.21)]), (225, [('USTOPPELIGE', 52.64)]), (190, [('SAMMEN', 53.87)]))
B += bid(58.80, (112, [('MEN', 55.14), ('DET', 55.50), ('ER', 55.80), ('EN', 56.00)]), (225, [('SÅRBAR', 56.61)]), (280, [('KAMP', 57.24)], r_('KAMP')), fra=55.05, luft=20)
B += bid(60.44, (112, [('FOR', 59.00), ('DU', 59.26), ('ER', 59.60)]), (340, [('VÆK', 59.80)]))
B += bid(62.40, (128, [('NÅR', 60.50), ('JEG', 60.86)]), (270, [('VÅGNER', 61.08)]), fra=60.48)
B += bid(65.10, (112, [('MEN', 62.50), ('VAR', 62.72), ('DU', 63.34)]), (225, [('NOGENSINDE', 64.01)]), (240, [('HER', 64.50)]), fra=62.45)
def _plads():
    """den gamle blok er helt væk, før den næste kommer, og det sidste ord står mindst 0,3 s, når sangen giver plads til det"""
    G = {}
    for q in B: G.setdefault(q.fra, []).append(q)
    F = sorted(G)
    for a, b in zip(F, F[1:]):
        sidst, naeste = max(o[1] for q in G[a] for o in q.ord), min(o[1] for q in G[b] for o in q.ord); til = min(G[a][0].til, max(b - .05, min(sidst + .36, naeste - .045)))
        for q in G[a]: q.til = til
        for q in G[b]: q.fra = max(q.fra, til + .03)
_plads()
def tekster(I, t): return skrift(I, B, t, skygge=.85, papir=.55, falm=.07)
def note(I, t):
    if t > 4.3: return I
    return Y.maerkat(I, 'POV: hjertet i et ur hedder uroen', t, til=4.1, y=1505, fra=.15)
# ---------------------------------------------------------------- LIKE / FØLG / SKRIV som tre guldskilte på bordet
UD0, UD1 = 52.72, 54.02
@functools.lru_cache(4)
def _rk(i):
    st, a, b = [('LIKE', 'hvis den ramte'), ('FØLG', 'for mere'), ('SKRIV', 'hvad du synes')][i][0], [('LIKE', 'hvis den ramte'), ('FØLG', 'for mere'), ('SKRIV', 'hvad du synes')][i][0], [('LIKE', 'hvis den ramte'), ('FØLG', 'for mere'), ('SKRIV', 'hvad du synes')][i][1]
    f1, f2 = skia.Font(Y._tf('anton'), 122), skia.Font(Y._tf('inter-600'), 48); b1, b2 = f1.measureText(a), f2.measureText(b); w = int(150 + b1 + 30 + b2 + 20); S = skia.Surface(w, 170); c = S.getCanvas(); c.clear(0); col = skia.Color4f(.955, .925, .855, 1).toColor(); p = skia.Paint(AntiAlias=True, Color=col); g = skia.Paint(AntiAlias=True, Color=skia.Color(236, 64, 58)); q = skia.Paint(AntiAlias=True, Color=skia.Color(236, 64, 58), Style=skia.Paint.kStroke_Style, StrokeWidth=9, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join); c.save(); c.translate(62, 86)
    if i == 0:
        from smed import hjerte; c.drawPath(hjerte(92), g)
    elif i == 1: c.drawCircle(0, 0, 42, q); c.drawLine(-19, 0, 19, 0, q); c.drawLine(0, -19, 0, 19, q)
    else: P_ = skia.Path(); P_.addRoundRect(skia.Rect.MakeXYWH(-46, -38, 92, 66), 20, 20); P_.moveTo(-22, 26); P_.lineTo(-30, 50); P_.lineTo(4, 28); c.drawPath(P_, g); [c.drawCircle(x, -5, 6.5, p) for x in (-22, 0, 22)]
    c.restore(); c.drawString(a, 140, 132, f1, p); c.drawString(b, 140 + b1 + 26, 128, f2, skia.Paint(AntiAlias=True, Color=skia.Color4f(.80, .78, .74, 1).toColor())); return Y._rgba(S)
def slutkort(I, t):
    if t < UD0: return I
    ve = 1 - d_(t, UD1, UD1 + .22)
    for i in range(3):
        a = d_(t, UD0 + .16 * i, UD0 + .16 * i + .14) * ve
        if a <= 0: continue
        q = _rk(i); x, y = 128, int(140 + 152 * i + 22 * (1 - ud(a))); U = I[y:y + q.shape[0], x:x + q.shape[1]]; k = q[..., 3:] * a; s = Y.bloed(q[..., 3], 9)[..., None] * a * .7; U[:] = U * (1 - s); U[:] = U * (1 - k) + q[..., :3] / np.maximum(q[..., 3:], 1e-3) * k
    return I

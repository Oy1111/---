"""Bilen i videoens eget materiale (T1) med mærkets ægte logo på gitter, hjelm og hjul: tegnet én gang forfra og fra siden, og lavet i alle materialerne.

    bil.tegn(c, 'trae', 540, 1300, 860, lys=k)                  Mercedes forfra. lys = forlygter og stjerne tændes (0-1), også lys på gulvet
    bil.tegn(c, 'papir', 540, 1300, 960, visning='side', hjul=grader)
    bil.tegn(c, 'krom', 540, 1300, 860, maerke='bmw')           bmw og audi har deres eget gitter. Alle andre navne fra maerker.BIB får logoet midt på
    bil.tegn(c, 'ler', 540, 1500, 900, visning='bus', linje='5C', maal='NØRREBRO')      den gule bybus med skiltet i ruden
    bil.koer_ind(c, 'krom', t, t0, 540, 1300, 860)               glider ind fra højre på 0,25 s og blinker med lygterne på t0
    bil.stjerne(c, 'guld', x, y, 300)                            kun stjernen. Drejende i 3D: maerker.drej(c, 'mercedes-stjerne', x, y, 300, grader, 'krom')
De rigtige biler som foto: udklip.ting(c, 'mercedes' eller 'bmw', x, y, b).
Farven er lak='#17191d'. plade='AB 12 345' er en god plads til et ord fra sangen (7 tegn)."""
from maerker import *
from materialer import _NP
def _logo(navn, x, y, b, farve=None, h=1.6):
    """det ægte logo som dele i bilens egne mål (cm, y opad)"""
    U = []
    for q in dele(navn, b, 0, 0, farve): M = skia.Matrix(); M.setScale(1, -1); M.postTranslate(x - b / 2, y + b * hoejde(navn) / 2); r = skia.Path(); q.sti.transform(M, r); U.append(Del(r, q.farve, h, 'stjerne', 0))
    return U
def _tx(s, x, y, bmaks, hmaks, n, farve, rolle='nummer', h=.4):
    tq = tekststi(s, 0, 0, n, 100); b = tq.getBounds(); k = min(bmaks / b.width(), hmaks / b.height()); M = skia.Matrix(); M.setScale(k, -k); M.postTranslate(x - (b.left() + b.width() / 2) * k, y + (b.top() + b.height() / 2) * k); r = skia.Path(); tq.transform(M, r); return Del(r, farve, h, rolle, 0)
def _hvidt(navn): return '#e9eef2' if max(maerker_lum(navn)) < .42 else None
def maerker_lum(navn): return [lum(z[1] if isinstance(z[1], str) else z[1]['s'][0][1]) for z in BIB[navn]['lag']]
def _sp(*a, **k):
    """form, der er ens i begge sider: tegn højre halvdel, og spejl den"""
    q = sti(*a, **k); M = skia.Matrix(); M.setScale(-1, 1); r = skia.Path(); q.transform(M, r); u = skia.Path(q); u.addPath(r); return u
def _halv(*pkt):
    """lukket omrids ud fra højre halvdel, oppefra og ned langs midten"""
    v = [pkt[0]]; h = []; cur = pkt[0]
    for q in pkt[1:]: h.append((cur, q)); cur = q[-2:]
    p = skia.Path(); p.moveTo(*pkt[0])
    for a, q in h: p.lineTo(*q) if len(q) == 2 else p.cubicTo(*q)
    for a, q in reversed(h): p.lineTo(-a[0], a[1]) if len(q) == 2 else p.cubicTo(-q[2], q[3], -q[0], q[1], -a[0], a[1])
    p.close(); return p
def forfra(lak='#17191d', plade='AB 12 345', kr='#cfd6dc', maerke='mercedes'):
    """cm, midten i x = 0, y opad"""
    m = rgb(lak); lys = np.clip(m * .7 + .17, 0, 1); lys2 = np.clip(m * .6 + .30, 0, 1); G = '#101216'; D = []
    A = lambda q, f, h=6, r='', v=None: D.append(Del(q, f, h, r, v))
    A(_sp((66, 0), (91, 0), (93, 2), (93, 36), (66, 36)), '#0b0b0d', 4, 'dæk'); A(_halv((0, 34), (90, 34), (90, 18), (80, 11), (0, 11)), '#08090b', 3)
    A(_halv((0, 147), (34, 147, 55, 144.5, 63, 139), (71, 128, 78, 115, 84, 104.5), (90, 99, 94.5, 93, 95, 84), (96, 68, 95.5, 46, 93, 31), (90, 22, 82, 17.5, 70, 16.5), (0, 15.5)), lak, 9, 'karosseri', 0)
    A(_sp((81, 110), (84, 117, 92, 119, 101, 118), (107, 116, 108, 109, 105, 104.5), (98, 101, 88, 101, 82, 104)), lak, 5, 'spejl'); A(_sp((87, 105.5), (92, 104, 99, 104, 103, 106), (104, 108, 104, 109, 103, 110), (97, 111, 90, 110, 87, 109)), lys, 3)
    A(_halv((0, 141), (33, 141, 49, 139, 57, 134), (64, 124, 71, 113, 75, 104), (52, 100.5, 26, 99, 0, 99)), '#1f2a33', 5, 'rude', 0); A(sti((-50, 132), (-30, 137.5), (-52, 102), (-68, 104)), '#5d7280', 2, 'glans'); A(sti((-22, 138.5), (-12, 139), (-34, 100.5), (-45, 101.3)), '#46586480'[:7], 2, 'glans')
    A(_sp((3, 102), (28, 103, 44, 104.5, 60, 107), (59, 104.5), (44, 102, 28, 100.4, 3, 100)), '#0c0e11', 1, 'visker')
    A(_halv((0, 98), (28, 98, 50, 99.5, 70, 102.5), (63, 92, 56, 84, 48, 78), (32, 76.5, 16, 76, 0, 76)), lys, 7, 'hjelm', 0); A(_halv((0, 96.5), (14, 96.5, 24, 97, 32, 98), (26, 90, 21, 83, 18, 77.4), (12, 77, 6, 76.8, 0, 76.8)), lys2, 5, 'hjelm', 0)
    A(_halv((0, 40), (30, 40), (40, 37), (44, 24), (38, 19), (0, 19)), G, 4, 'indtag', 0); A(_sp((50, 40), (86, 45), (88, 27), (78, 21), (52, 21)), G, 4, 'indtag', 0); 
    for y in (27, 33): A(_sp((53, y - 1), (86, y + 1.6), (86, y + 3.4), (53, y + .9)), lys2, 1, 'lamel', 0)
    A(_halv((0, 20.5), (40, 20.5), (80, 23.5), (80, 21), (40, 17.6), (0, 17.6)), kr, 2, 'krom', 0)
    if maerke == 'bmw':                                                                                  # de to nyrer og mærket på hjelmen
        A(_sp((2, 77.5), (18, 79, 33, 78, 38, 72.5), (41, 62, 38, 51, 32, 45), (22, 41, 10, 41, 2, 42.5)), kr, 4, 'krom', 0); A(_sp((4.6, 75), (18, 76.4, 31, 75.4, 35.2, 71), (38, 62, 35.4, 52.4, 30.2, 47.2), (21, 43.6, 11, 43.6, 4.6, 45)), G, 3, 'gitter', 0); [A(_sp((x, 45 + max(0, x - 24) * .5), (x + 1.7, 45 + max(0, x - 24) * .5), (x + 1.7, 75.4 - max(0, x - 26) * .5), (x, 75.4 - max(0, x - 26) * .5)), '#8b949c', 1, 'lamel', 0) for x in range(8, 34, 4)]; D += _logo('bmw', 0, 85.6, 12.4)
    elif maerke == 'audi':                                                                               # ét stort gitter med de fire ringe
        A(_halv((0, 77.5), (33, 77.5), (42, 71), (44, 57), (36, 40.5), (0, 40.5)), kr, 4, 'krom', 0); A(_halv((0, 75.4), (32, 75.4), (39.6, 70), (41.4, 57.4), (34.4, 43), (0, 43)), G, 3, 'gitter', 0); [A(sti((-b, y), (b, y), (b, y + 1.7), (-b, y + 1.7)), '#8b949c', 1, 'lamel', 0) for y, b in ((47, 35), (52, 37.4), (57, 40), (62, 40))]; D += _logo('audi', 0, 68.4, 35, '#e9eef2')
    else:
        A(_halv((0, 78), (22, 78, 36, 77, 41, 74), (46, 62), (46, 53, 40, 46, 33, 42.5), (0, 41)), kr, 4, 'krom', 0); A(_halv((0, 75.5), (21, 75.5, 33, 74.6, 38, 72), (43, 62), (43, 54, 38, 48, 32, 45), (0, 43.6)), G, 3, 'gitter', 0)
        for y in (52, 60, 68): b = {52: 40.5, 60: 42, 68: 39.5}[y]; A(sti((-b, y - 1.1), (b, y - 1.1), (b, y + 1.1), (-b, y + 1.1)), '#8b949c', 1, 'lamel', 0)
        if maerke == 'mercedes': A(cirkel(0, 60, 15.8), '#0b0c0e', 1.5, 'gitter', 0); D += _logo('mercedes-stjerne', 0, 60, 31.6, '#eef2f5', 2.4); A(cirkel(0, 87.5, 3.5), '#0b0c0e', .6, 'gitter', 0); D += _logo('mercedes-stjerne', 0, 87.5, 6.4, '#eef2f5', .5)
        else: b = min(34., 24. / hoejde(maerke)); D += _logo(maerke, 0, 60, b, _hvidt(maerke))
    A(_sp((49, 73.5), (60, 79, 77, 82.5, 91, 83.5), (92, 77, 91, 71, 88, 67.5), (76, 63, 60, 61.5, 51, 62.5), (48, 66, 47.6, 70, 49, 73.5)), '#2b333b', 4, 'lygte', 0)
    A(_sp((52, 73.6), (62, 78, 77, 81, 89.5, 81.8), (89.6, 79.6), (77, 78.6, 64, 76, 54.5, 71.6)), '#f4f8fb', 1, 'kørelys', 0)
    q = skia.Path(); [q.addCircle(s * x, 70, 5.1) for s in (-1, 1) for x in (62.5, 77)]; A(q, '#c9d6e0', 4, 'pære')
    A(rund(-27, 27.5, 54, 11.6, 1.6), '#f7f6f2', 1, 'plade', 0); k = rund(-27, 27.5, 54, 11.6, 1.6); k2 = rund(-26, 28.5, 52, 9.6, 1); A(skia.Op(k, k2, skia.PathOp.kDifference_PathOp), '#c21f26', .5, 'pladekant', 0)
    D.append(_tx(plade, 0, 33.3, 44, 7.4, 'halvsmal', '#15151a')); return D
def fra_siden(lak='#17191d', kr='#cfd6dc', maerke='mercedes'):
    """cm, fronten til venstre ved x = 0, y opad. Hjulene tegnes for sig (hjulet()), så de kan køre rundt"""
    m = rgb(lak); lys = np.clip(m * .7 + .17, 0, 1); lys2 = np.clip(m * .6 + .28, 0, 1); D = []; A = lambda q, f, h=6, r='', v=0: D.append(Del(q, f, h, r, v)); hx = HX
    bue_ = lambda x: [(x + 39, 33), (x + 38, 58, x + 21, 72.5, x, 72.5), (x - 21, 72.5, x - 38, 58, x - 39, 33)]
    A(sti((30, 60), (470, 60), (462, 21), (40, 21)), '#08090b', 3)
    for x in hx: A(cirkel(x, 37, 37), '#050608', 2, 'hjulkasse')
    A(sti((10, 24), (4, 30, 1, 40, 1.5, 50), (2, 62, 6, 72, 14, 78), (40, 90, 88, 98, 142, 102.5), (166, 116, 192, 134, 216, 141.5), (238, 147.5, 276, 149, 302, 146), (338, 142, 372, 128, 404, 113), (432, 109, 460, 107, 482, 104.5), (490, 102, 490, 97, 489, 92), (492, 78, 494, 64, 491, 50), (489, 38, 482, 29, 470, 26), (hx[1] + 39, 24), *bue_(hx[1])[0:1], *bue_(hx[1])[1:], (hx[1] - 39, 22), (hx[0] + 39, 20), *bue_(hx[0])[0:1], *bue_(hx[0])[1:], (hx[0] - 39, 24)), lak, 9, 'karosseri')
    A(sti((158, 104.5), (178, 117, 200, 131, 219, 137.5), (240, 142.5, 276, 143.5, 300, 141), (332, 137, 358, 126.5, 380, 115.5), (374, 109), (330, 107, 220, 105, 158, 104.5)), '#1f2a33', 4, 'rude'); A(sti((184, 107), (212, 107.5), (238, 141), (224, 138)), '#5d7280', 2, 'glans'); A(sti((286, 108.5), (300, 109), (318, 138), (308, 139.5)), '#46586a', 2, 'glans')
    A(sti((240, 105), (249, 105.3), (251, 143.4), (244, 143.2)), '#0b0c0e', 1, 'stolpe'); A(sti((328, 107), (332, 107.3), (342, 134), (338, 135)), '#0b0c0e', 1, 'stolpe'); A(sti((156, 103), (220, 103.2, 330, 105.2, 378, 107.2), (378, 109), (330, 107.2, 220, 105.2, 156, 105)), kr, 1.2, 'krom')
    A(sti((20, 79.5), (70, 93, 120, 97.5, 150, 99), (240, 100.5, 380, 101.5, 470, 98), (470, 95.5), (380, 98, 240, 96.5, 150, 95), (110, 93, 60, 87, 24, 77)), lys, 3, 'lys kant'); A(sti((130, 42), (240, 47, 300, 50, 338, 56), (338, 53), (300, 47, 240, 43, 130, 37)), lys, 2, 'lys kant')
    for q in (((148, 102), (143, 82, 143, 52, 150, 27), (152, 27), (145.5, 52, 145.5, 82, 150.4, 102)), ((243, 104), (240, 80, 241, 50, 245, 25), (247, 25), (243.4, 50, 242.6, 80, 245.4, 104)), ((330, 106), (338, 90, 341, 80, 338, 68), (340.4, 68), (343.4, 80, 340.4, 90, 332.4, 106))): A(sti(*q), '#050607', .6, 'fuge')
    for x in (218, 306): A(rund(x, 87, 17, 3.4, 1.6), kr, 1.5, 'greb')
    A(sti((166, 104), (163, 111, 168, 116, 178, 115.5), (182, 112, 182, 107, 180, 104.5)), lak, 4, 'spejl'); A(sti((6, 72), (18, 78.5, 32, 82, 47, 84), (50, 79, 44, 72, 34, 68), (24, 65.5, 12, 65, 4, 66)), '#dfe9f0', 3, 'lygte'); A(sti((456, 100), (472, 99.5, 482, 98, 488.5, 96), (489, 90, 489, 87, 488, 84), (476, 84, 462, 87, 452, 92)), '#b3121c', 3, 'baglygte'); A(sti((3, 44), (26, 42), (30, 34), (8, 31)), '#101216', 2, 'indtag')
    if maerke == 'mercedes': A(sti((22, 80.5), (24, 80.5), (24, 86), (22, 86)), kr, .5, 'krom'); D += _logo('mercedes-stjerne', 23, 91, 12.5, '#eef2f5', 1)
    return D
HX = (86, 380)
def hjulet(kr='#cfd6dc', maerke='mercedes'):
    """hjulet for sig: midten i 0, radius 34 cm"""
    D = []; A = lambda q, f, h=6, r='': D.append(Del(q, f, h, r, 0)); A(cirkel(0, 0, 34), '#0d0d10', 6, 'dæk'); A(cirkel(0, 0, 26), '#30353b', 3, 'fælg'); q = skia.Path()
    for i in range(10): a = math.radians(i * 36 + (6 if i % 2 else -6)); d = math.radians(4.4); u = sti((6 * math.cos(a - d * 3), 6 * math.sin(a - d * 3)), (25 * math.cos(a - d), 25 * math.sin(a - d)), (25 * math.cos(a + d), 25 * math.sin(a + d)), (6 * math.cos(a + d * 3), 6 * math.sin(a + d * 3))); q = skia.Op(q, u, skia.PathOp.kUnion_PathOp) if i else u
    A(q, kr, 2, 'eger'); A(skia.Op(cirkel(0, 0, 26), cirkel(0, 0, 23.4), skia.PathOp.kDifference_PathOp), kr, 1.4, 'fælg'); A(cirkel(0, 0, 7), '#1a1d21', 2, 'nav'); m = 'mercedes-stjerne' if maerke == 'mercedes' else maerke; D += _logo(m, 0, 0, min(11.6, 9.6 / hoejde(m)), '#eef2f5' if maerke == 'mercedes' else _hvidt(m), .8); return D
NEON = {'karosseri': (.15, .75, 1), 'rude': (.15, .75, 1), 'hjelm': (.15, .75, 1), 'stjerne': (1, .95, .80), 'gitter': (.2, .8, 1), 'lygte': (1, .30, .45), 'kørelys': (1, .85, .55), 'pære': (1, .85, .55), 'dæk': (.15, .75, 1), 'fælg': (1, .30, .45), 'eger': (1, .30, .45), 'baglygte': (1, .15, .2), 'spejl': (.15, .75, 1), 'nummer': (1, .95, .8), 'plade': (1, .30, .45), 'indtag': (.15, .75, 1), 'krom': (.15, .75, 1)}
def bus(linje='5C', maal='NØRREBRO', lak='#ffc31f', hjoerne='#35b6e8', plade='AB 12 345'):
    """den gule bybus forfra (cm, y opad) med linje og mål i lystavlen"""
    G = '#101216'; D = []; A = lambda q, f, h=6, r='', v=0: D.append(Del(q, f, h, r, v))
    A(_sp((84, 0), (114, 0), (117, 3), (117, 34), (84, 34)), '#0b0b0d', 4, 'dæk'); A(_halv((0, 34), (112, 34), (112, 14), (0, 14)), '#08090b', 3); A(_halv((0, 309), (92, 309, 118, 306, 125, 292), (129, 240), (129, 44), (128, 30, 122, 22, 110, 22), (0, 22)), lak, 10, 'karosseri')
    A(_sp((129, 168), (129, 44), (128, 30, 122, 22, 110, 22), (66, 22), (84, 40, 98, 66, 104, 100), (108, 128, 116, 152, 129, 168)), hjoerne, 3, 'hjelm'); A(_halv((0, 301), (88, 301, 109, 299, 113, 290), (116, 262), (0, 262)), G, 4, 'indtag'); A(_halv((0, 255), (117, 255), (121, 186), (117, 132), (106, 119), (0, 119)), '#1f2a33', 5, 'rude')
    A(sti((-66, 255), (-34, 255), (-62, 119), (-94, 119)), '#5d7280', 2, 'glans'); A(sti((-20, 255), (-9, 255), (-37, 119), (-48, 119)), '#46586a', 2, 'glans'); A(_sp((3, 121), (40, 122, 70, 126, 90, 133), (89, 136), (68, 129, 40, 125, 3, 124)), '#0c0e11', 1, 'visker')
    A(_sp((62, 92), (82, 99, 100, 101, 114, 101), (117, 90, 116, 80, 112, 72), (96, 68, 78, 68, 64, 70), (60, 78, 60, 86, 62, 92)), '#2b333b', 4, 'lygte'); q = skia.Path(); [q.addCircle(z * x, 84, 7) for z in (-1, 1) for x in (79, 98)]; A(q, '#dfe9f0', 4, 'pære'); A(_sp((64, 94), (84, 101, 100, 103, 113, 103), (113, 100.6), (100, 100.4, 84, 98.6, 64, 91.6)), '#f4f8fb', 1, 'kørelys')
    A(_halv((0, 60), (52, 60), (60, 56), (92, 52), (104, 46), (102, 32), (92, 28), (0, 28)), '#24272c', 4, 'indtag'); A(_sp((120, 286), (138, 291, 151, 288, 152, 278), (152, 226), (150, 218, 138, 218, 137, 226), (136, 266), (124, 268)), '#14161a', 5, 'spejl'); A(rund(-27, 36, 54, 11.6, 1.6), '#f7f6f2', 1, 'plade'); A(skia.Op(rund(-27, 36, 54, 11.6, 1.6), rund(-26, 37, 52, 9.6, 1), skia.PathOp.kDifference_PathOp), '#c21f26', .5, 'pladekant'); D.append(_tx(plade, 0, 41.8, 44, 7.4, 'halvsmal', '#15151a'))
    D.append(_tx(linje, -84, 281.5, 40, 26, 'blok', '#ffffff', 'kørelys', .6)); D.append(_tx(maal, 22, 281.5, 158, 24, 'halvsmal', '#ffb52e', 'kørelys', .6)); D.append(_tx(linje, 0, 88, 60, 26, 'blok', '#15181c', 'nummer', 1.)); return D
def _maal(visning): return dict(forfra=(222, 154, -111, 4), side=(506, 158, -6, 4), hjul=(76, 76, -38, 38), bus=(316, 318, -158, 4))[visning]
@gemt
def billede(mat='papir', visning='forfra', lak='#17191d', plade='AB 12 345', px=1080, k=1., maerke='mercedes', linje='5C', maal='NØRREBRO'):
    d = forfra(lak, plade, maerke=maerke) if visning == 'forfra' else fra_siden(lak, maerke=maerke) if visning == 'side' else bus(linje, maal, *(() if lak == '#17191d' else (lak,)), plade=plade) if visning == 'bus' else hjulet(maerke=maerke); br, ho, x0, bund = _maal(visning); s = px / br; w, h = px, int(ho * s)
    if mat in ('neon', 'blaatryk', 'kridt'): d = [q for q in d if q.rolle not in ('glans', 'visker', 'fuge', 'lys kant', 'pladekant', 'lamel', 'hjulkasse') and (q.rolle or mat != 'neon')]
    if mat == 'neon': d = [Del(q.sti, NEON.get(q.rolle, (.15, .75, 1)), q.h, q.rolle) for q in d]
    if mat == 'linoleum': d = [q for q in d if q.rolle not in ('visker', 'fuge')]
    basis = mat if mat in _NP or mat in ('kridt', 'blaatryk', 'neon') else 'papir'; P_ = lambda dd: flyt(dd, s, -s, -x0 * s, (ho - bund) * s)
    if mat == 'krom': d = [Del(q.sti, '#8b959e' if q.rolle in ('karosseri', 'spejl', 'hjelm') else q.farve, q.h * 1.6, q.rolle) for q in d]
    if basis == mat: return lav(P_(d), mat, w, h, k=k, vaegt=(6. if mat != 'blaatryk' else 5.) * min(1, max(.6, s / 4.6)))
    a = til_np(lav(P_([Del(q.sti, np.clip(rgb(q.farve) + .06, 0, 1) if lum(q.farve) < .12 and mat != 'perler' else q.farve, q.h, q.rolle, q.vinkel) for q in d]), 'papir', w, h, skygge=False)); f = dict(strik=strik, mosaik=lambda q: mosaik(q, 21), perler=lambda q: perler(q, 17, palet=PERLER[:2] + ['#4b5058', '#8a8d92', '#c9242b', '#32414c']), pixel=pixel, halvtone=halvtone)[mat]
    z = f(np.where(a[..., 3:] > .5, a[..., :3], np.float32([.8, .78, .72]))); al = cv2.resize((cv2.resize(a[..., 3], (w // 17, h // 17), interpolation=cv2.INTER_AREA) > .5).astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST) if mat in ('perler', 'pixel') else a[..., 3]; return fra_np(np.dstack([z, al]).astype(np.float32))
def tegn(c, mat, x, y, b, visning='forfra', lys=0., k=1., a=1., hjul=0., sloer=1, gulv=True, spejlvend=False, lak='#17191d', plade='AB 12 345', px=1080, maerke='mercedes', linje='5C', maal='NØRREBRO'):
    """x = midten, y = hvor dækkene står, b = bredde i pixels, sloer = 6 slører hjulene ved fart"""
    br, ho, x0, bund = _maal(visning); s = b / br; im = billede(mat, visning, lak, plade, px, round(k, 2), maerke, linje, maal); c.save(); c.translate(x, y); c.scale(-1 if spejlvend else 1, 1)
    if gulv and mat not in ('neon', 'blaatryk', 'kridt', 'linoleum'): c.save(); c.scale(1, .13); c.drawCircle(0, 0, b * .47, P((0, 0, 0), .62 * a, slor=b * .05)); c.restore()
    if gulv and lys > 0 and visning == 'forfra': c.save(); c.translate(0, b * .06); c.scale(1, .20); c.drawCircle(0, 0, b * .62, rundt((0, 0), b * .62, [(1, .96, .84, .50 * lys), (1, .96, .84, 0)])); c.restore()
    laeg(c, im, 0, -(ho / 2 - bund) * s, b, a=a)
    if visning == 'side':                                                                               # hjul for sig: hjul = grader, sløres når de kører hurtigt
        hj = billede(mat, 'hjul', lak, plade, int(px * .20), round(k, 2), maerke)
        for hx in HX:
            for j in range(int(sloer)): laeg(c, hj, (hx + x0 - br / 2 - x0 * 0) * s, -34 * s, 76 * s, rot=-hjul + j * 36 / sloer, a=a / (j + 1))
    if lys > 0:
        L = [(sx * q, 70) for sx in (-1, 1) for q in (62.5, 77)] if visning == 'forfra' else [(sx * q, 84) for sx in (-1, 1) for q in (79, 98)] if visning == 'bus' else [(20 - 253, 74)]
        for lx, ly in L: X_, Y_ = lx * s, -ly * s; c.drawCircle(X_, Y_, b * .10, P((1, .95, .82), .42 * lys, slor=b * .045, bm=BM.kPlus)); c.drawCircle(X_, Y_, b * .017, P((1, 1, 1), lys, slor=b * .004)); 
        for sx in ((-1, 1) if visning != 'side' else (-1,)): glimt(c, (sx * 70 if visning == 'forfra' else sx * 88 if visning == 'bus' else 20 - 253) * s, -(84 if visning == 'bus' else 70) * s, b * .20 * lys, .95 * lys)
        if visning == 'forfra' and maerke == 'mercedes': c.drawCircle(0, -60 * s, 15 * s, P((1, 1, .95), .28 * lys, slor=8 * s, bm=BM.kPlus)); glimt(c, 8.5 * s, -71 * s, b * .13 * lys, lys, 18)
    c.restore()
def blink(dt):
    """lygterne: to hurtige blink lige på ordet og så tændt"""
    return 0. if dt < 0 else [1., .15, 1., .55, .8][min(4, int(dt / .07))] if dt < .35 else .8
def koer_ind(c, mat, t, t0, x, y, b, visning='forfra', fra=1, hv=.25, **k):
    """glider ind på 0,25 s og er på plads præcis på t0, med sløring og et lille nik i affjedringen"""
    u = del_(t, t0 - hv, t0)
    if u <= 0: return
    q = ud(u); xx = x + fra * (W + b) * .62 * (1 - q); fart = fra * (W + b) * .62 * 3 * (1 - u) ** 2 / hv / 30; n = 1 if u >= 1 or abs(fart) < 8 else 7; nik = sving(t - t0, 7, 3.2, 6) if t > t0 else 0
    for j in range(n): tegn(c, mat, xx + fart * .55 * (j / n - .5), y + nik * .8, b, visning, lys=blink(t - t0), a=1. if n == 1 else 1. / (j + 1), gulv=j == 0, **k)
def stjerne(c, mat, x, y, b, rot=0., sx=1., a=1., px=700): logo(c, 'mercedes-stjerne', x, y, b, mat, rot, a, sx=sx, skygge=None)
if __name__ == '__main__':
    import time, sys; M = ['papir', 'tegneserie', 'trae', 'ler', 'krom', 'filt', 'broderi', 'linoleum', 'neon', 'blaatryk', 'kridt', 'guld', 'strik', 'mosaik', 'perler', 'halvtone', 'voks', 'gele', 'pixel', 'papir']; B = {'neon': '#0b0b12', 'blaatryk': '#1d4e8f', 'kridt': '#2b2f2d', 'linoleum': '#ece2cc', 'halvtone': '#f2efe6', 'tegneserie': '#e6dcc4', 'trae': '#b9a888'}
    S = skia.Surface(2400, 5 * 660); c = S.getCanvas(); a = time.time()
    for i, m in enumerate(M):
        X_, Y_ = (i % 4) * 600, (i // 4) * 660; c.drawRect(rekt(X_, Y_, 600, 660), P(B.get(m, '#c9c1b0'))); tegn(c, m, X_ + 300, Y_ + 385, 500, lys=.9 if m in ('papir', 'neon') and i < 12 else 0, lak='#17191d' if m not in ('gele', 'voks') else '#8f1d2c'); tegn(c, m, X_ + 300, Y_ + 610, 540, 'side', lak='#17191d' if m not in ('gele', 'voks') else '#8f1d2c')
    print('%.1f s' % (time.time() - a)); S.makeImageSnapshot().save(sys.argv[1] if len(sys.argv) > 1 else 'bil.png')

"""Figurerne, som ét kabel kan stramme sig til. Midten er (0,0), y nedad, ca. 800 enheder brede. Alle kommer ind fra venstre (x=-640) og går ud til højre (x=640), så de kan sættes efter hinanden.
python3 figurer.py ark.png  = alle på ét ark"""
import math, numpy as np
from ledning import cr, kantet, jaevn, satin, sting, saml, cirkel, parallel, flyt_p, flyt_t, pi
A = np.array
def bue(x, y, r, a0, a1, n=24, ry=None): a = np.radians(np.linspace(a0, a1, n)); return np.column_stack([x + r * np.cos(a), y + (ry or r) * np.sin(a)])
def paere():
    k = []
    for i in range(7):
        x = -102 + 34 * i; k += [(x - 12, -118), (x, -158), (x + 13, -168), (x + 20, -140), (x + 8, -112), (x + 2, -128)] if i < 6 else []
    return cr([(-640, 760), (-420, 800), (-190, 770), (-60, 690), (-16, 590), (-14, 420), (-15, 250), (-36, 120), (-84, 0), (-122, -92)] + k + [(118, -128), (122, -92), (84, 0), (36, 120), (15, 250), (14, 420), (16, 590), (60, 690), (190, 770), (420, 760), (640, 700)])
def flamme(t=0., s=1.):
    w = lambda i, a: a * (math.sin(5.1 * t + i * 1.7) + .5 * math.sin(9.3 * t + i))
    P = [(-640, 400), (-400, 440), (-190, 400), (-90, 330), (-150 + w(0, 6), 220), (-222 + w(1, 11), 70), (-196 + w(2, 15), -90), (-104 + w(3, 18), -214), (-62 + w(4, 22), -330), (-6 + w(5, 30), -470), (44 + w(5, 26), -330), (128 + w(6, 18), -210), (206 + w(7, 14), -70), (212 + w(8, 11), 90), (146 + w(9, 6), 230), (84, 330), (190, 400), (400, 440), (640, 400)]
    P = [(x, 330 - (330 - y) * s if y < 330 else y) if abs(x) < 300 else (x, y) for x, y in P]; return cr(P)
def flamme_fyld(t=0., s=1., k=.80):
    P = flamme(t, s); m = (np.abs(P[:, 0]) < 260) & (P[:, 1] < 316); Q = P[m]; return A([(x * k, 316 + (y - 316) * k * 1.02) for x, y in Q])
def bugt(d=0.): return cr([(-640, -300 + d), (-430, -130 + d), (-230, 40), (-90, 118), (0, 132), (90, 118), (230, 40), (430, -130 + d), (640, -300 + d)])
def spiral(b=0., f=0.):
    a = np.linspace(-.55 * 2 * pi, 5.55 * 2 * pi, 420); r = np.interp(a, [a[0], a[-1]], [398, 132]); r = r + 17 * b * np.cos(r / 52 - f); S = np.column_stack([r * np.cos(a), r * np.sin(a)]); return jaevn(np.vstack([cr([(-640, 330), (-560, 180), S[0] + (-6, 60)]), S, cr([S[-1] + (22, 14), (150, 60), (330, 128), (640, 180)])]))
def bundlinje(): return cr([(-640, 700), (-420, 660), (-200, 632), (0, 622), (200, 632), (420, 660), (640, 700)])
def ben_du_mig(side):
    """fra splitteren (0,600) op til proppens skaft. side -1 = L, 1 = R"""
    return cr([(0, 575), (side * 10, 520), (side * 60, 430), (side * 180, 390), (side * 262, 420), (side * 258, 470), (side * 226, 430), (side * 214, 330)])
def ben_hjerte(side):
    return cr([(0, 575), (side * 4, 505), (side * 70, 400), (side * 200, 270), (side * 330, 110), (side * 392, -60), (side * 352, -220), (side * 226, -300), (side * 110, -262), (side * 62, -170), (side * 60, -80)])
def gnoegle(x=-290.):
    """g-nøglen: snørklen sidder på den næstnederste nodelinje. x = hvor nøglen står"""
    G = [(18, 268), (78, 222), (-46, 116), (-58, 48), (-6, 0), (62, 20), (92, 92), (48, 172), (-48, 190), (-144, 136), (-170, 28), (-122, -82), (-28, -186), (62, -286), (92, -392), (62, -478), (18, -486), (-22, -418), (-18, -316), (8, -150), (36, 40), (64, 230), (60, 332), (4, 392), (-72, 380), (-92, 318), (-46, 288), (30, 330)]
    G = G[2:]; G = [(-640, 420), (-560, 330)] + [(a + x, b) for a, b in [(-160, 214), (-100, 168)] + G] + [(170 + x, 420), (60, 470), (320, 452), (640, 400)]
    return cr(G)
def knude(k=1.):
    a = np.linspace(0, 2 * pi, 900); x = 310 * np.sin(2 * a + .3) + 105 * np.sin(5 * a + 1.1); y = 270 * np.sin(3 * a) + 80 * np.cos(7 * a + .4); S = np.column_stack([x, y]) * k; S = S[60:-60]; return jaevn(np.vstack([cr([(-640, 120), (-500, 160), S[0] * .98 + (-40, 10), S[0]]), S, cr([S[-1], S[-1] * .98 + (40, 30), (500, 130), (640, 60)])]))
def snublesnor(p=0., x=0.):
    """en stram ledning, som en sko fanger i x og trækker op"""
    return cr([(-640, 250), (-420, 246), (x - 190, 238 - 40 * p), (x - 60, 220 - 190 * p), (x, 214 - 230 * p), (x + 60, 220 - 190 * p), (x + 190, 238 - 40 * p), (420, 246), (640, 250)] if p > .02 else [(-640, 250), (-300, 238), (0, 234), (300, 238), (640, 250)])
def svamp(): return cr([(-640, 470), (-380, 480), (-180, 470), (-112, 400), (-84, 270), (-72, 140), (-90, 88), (-210, 98), (-342, 92), (-392, 20), (-352, -130), (-226, -270), (0, -338), (226, -270), (352, -130), (392, 20), (342, 92), (210, 98), (90, 88), (72, 140), (84, 270), (112, 400), (180, 470), (380, 480), (640, 470)])
def svamp_hat(): return cr([(-206, 82), (-332, 74), (-374, 14), (-336, -122), (-216, -254), (0, -320), (216, -254), (336, -122), (374, 14), (332, 74), (206, 82), (0, 66)], True)
def spejl(nar=0.):
    """håndspejl. nar=1: narrehatten vokser op af rammen"""
    sid = lambda s: [(s * 34, 560), (s * 38, 470), (s * 64, 410), (s * 190, 340), (s * 282, 190), (s * 300, 20), (s * 262, -140)]
    a = sid(-1); b = sid(1)[::-1]; top = [(-170, -250), (0, -290), (170, -250)] if not nar else [(-300, -196), (-404, -170), (-440, -110), (-400, -84), (-384, -130), (-330, -270), (-190, -352), (-110, -300), (-60, -372), (0, -452), (60, -372), (110, -300), (190, -352), (330, -270), (384, -130), (400, -84), (440, -110), (404, -170), (300, -196)]
    return cr([(-640, 700), (-330, 700), (-90, 660)] + a + top + b + [(90, 660), (330, 700), (640, 700)])
def loeve(f=0.):
    a = np.linspace(.52 * pi, 2.46 * pi, 620); k = 15; r = 318 + 66 * np.cos(k * a + f); th = a + .155 * np.sin(k * a + f); S = np.column_stack([r * np.cos(th), r * np.sin(th) * .98]); return jaevn(np.vstack([cr([(-640, 420), (-400, 470), (-190, 440), S[0]]), S, cr([S[-1], (190, 440), (400, 470), (640, 420)])]))
def hus(): return kantet([(-640, 340), (-300, 340), (-300, -10), (-392, -10), (0, -372), (148, -236), (148, -350), (232, -350), (232, -158), (392, -10), (300, -10), (300, 340), (640, 340)], 26)
def doven(): return cr([(-640, 330), (-420, 250), (-260, 330), (-60, 420), (150, 380), (300, 250), (270, 120), (120, 90), (10, 150), (0, 262)])
def basnoegle(): return cr([(-640, 420), (-470, 330), (-360, 140), (-262, 30), (-196, 14), (-168, -44), (-204, -96), (-262, -84), (-286, -10), (-262, -130), (-160, -238), (-10, -272), (124, -210), (176, -60), (136, 110), (20, 260), (-140, 370), (-40, 470), (240, 450), (640, 330)])
def bil(h=0.):
    hj = lambda x: [tuple(q) for q in bue(x, 226 + h * .3, 84, 88, -268, 15)]
    P = [(-640, 330), (-520, 322), (-462, 214), (-456, 90 + h), (-380, 44 + h), (-290, 34 + h), (-206, -110 + h), (-120, -150 + h), (70, -150 + h), (150, -110 + h), (252, 30 + h), (390, 56 + h), (456, 110 + h), (462, 214)]
    return cr(P + [(420, 240), (352, 236)] + hj(258) + [(160, 238), (0, 240), (-150, 238)] + hj(-252) + [(-330, 244), (-352, 300), (-250, 338), (0, 336), (300, 334), (640, 330)])
def noegleoeje(): return cr([(-640, -330), (-420, -272), (-200, -262), (-70, -270), (0, -276), (70, -270), (200, -262), (420, -272), (640, -330)])
def guitar():
    K = [(-330, 0), (-344, -78), (-300, -160), (-206, -186), (-130, -140), (-66, -112), (0, -150), (62, -196), (104, -176), (96, -110), (66, -56), (84, -28), (200, -26), (330, -25), (430, -25), (462, -52), (560, -74), (598, -40), (584, 14), (520, 40), (452, 34), (420, 25), (330, 25), (200, 26), (84, 28), (58, 60), (84, 116), (74, 156), (26, 152), (-34, 112), (-104, 126), (-186, 194), (-290, 180), (-346, 96), (-352, 30)]
    G = flyt_p(cr(K), -78, 48, 1., -38); return jaevn(np.vstack([cr([(-640, 560), (-500, 470), (-400, 330), G[0]]), G, cr([G[-1], (-300, 420), (-60, 520), (300, 470), (640, 520)])]))
def guitar_krop(): K = [(-316, 0), (-326, -74), (-288, -144), (-206, -168), (-134, -124), (-66, -94), (4, -132), (62, -176), (86, -162), (76, -104), (46, -52), (50, 0), (40, 60), (64, 114), (58, 138), (30, 134), (-34, 94), (-108, 108), (-190, 176), (-282, 162), (-328, 90)]; return flyt_p(cr(K, True), -78, 48, 1., -38)
# ---- broderi til figurerne: lister af (tråde) i syrækkefølge
from functools import lru_cache
RUST, ORANGE, GUL, CREME_, VIN, SORT = (.42, .055, .022), (.66, .15, .028), (.80, .40, .06), (.80, .70, .52), (.20, .022, .03), (.018, .016, .02)
@lru_cache(None)
def hat_prikker(): return saml(*[satin(cirkel(x, y, r, ry=r * .82), 70, 5.4, CREME_, 3.2, 60) for x, y, r in ((-206, -60, 50), (-40, -196, 58), (150, -110, 66), (262, 6, 34), (-60, 10, 38), (-296, 26, 24))])
@lru_cache(None)
def hat(): return satin(svamp_hat(), 18, 5.4, RUST)
@lru_cache(None)
def loeve_man(): P = loeve()[90:-90]; return satin([P * .955, cirkel(0, 10, 212, ry=206)], 34, 5.6, lambda x, y: np.where(((np.arctan2(y, x) * 15 / pi) % 2 < 1)[:, None], A(ORANGE), A(RUST)), 3.3, 90)
@lru_cache(None)
def loeve_ansigt():
    oe = [satin(cirkel(s * 86, -44, 34, ry=25), 0, 5., GUL, 3., 40) for s in (-1, 1)]; pu = [satin(cirkel(s * 86, -42, 12, ry=21), 90, 4.6, SORT, 2.9, 50) for s in (-1, 1)]; sn = satin(A([(-58, 34), (-30, 24), (0, 30), (30, 24), (58, 34), (34, 66), (0, 86), (-34, 66)]), 0, 5., VIN, 3.1, 50); T = [sn, *oe, *pu]
    for s in (-1, 1): T += [sting(cr([(0, 86), (0, 108), (s * 38, 136), (s * 86, 122), (s * 108, 96)]), CREME_, 18, 3, 4.4), sting(cr([(s * 40, -86), (s * 86, -104), (s * 140, -78)]), VIN, 22, 3, 6.), sting(cr([(s * 34, 20), (s * 40, -30), (s * 44, -62)]), VIN, 18, 3, 3.6)] + [sting(cr([(s * 92, 70 + 18 * i), (s * 150, 66 + 26 * i), (s * 214, 54 + 40 * i)]), CREME_, 30, 3, 2.6) for i in range(3)]
    return saml(*T)
@lru_cache(None)
def hus_doer(): return saml(satin(A([(-62, 326), (-62, 118), (-40, 84), (0, 70), (40, 84), (62, 118), (62, 326)]), 90, 5.4, RUST, 3.2, 90), satin(cirkel(38, 216, 9), 0, 4.6, GUL, 2.8))
@lru_cache(None)
def hus_vindue(): return saml(*[satin(A([(x, 70), (x + 104, 70), (x + 104, 206), (x, 206)]), 0, 5.4, GUL, 3.2, 60) for x in (-232, 128)], satin(cirkel(0, -130, 56), 45, 5.4, GUL, 3.2, 60))
@lru_cache(None)
def hus_sprosser(): return saml(*[sting(A(q, float), CREME_, 22, 3, 4.8) for x in (-232, 128) for q in ([(x + 52, 70), (x + 52, 206)], [(x, 138), (x + 104, 138)], [(x, 70), (x + 104, 70)], [(x + 104, 70), (x + 104, 206)], [(x + 104, 206), (x, 206)], [(x, 206), (x, 70)])], sting(cirkel(0, -130, 58), CREME_, 22, 3, 4.8), sting(A([(0, -188), (0, -72)], float), CREME_, 22, 3, 4.8), sting(A([(-58, -130), (58, -130)], float), CREME_, 22, 3, 4.8))
def roeg(t):
    """røgen fra skorstenen: en streg af tråd, der krøller op"""
    y = np.linspace(-372, -520, 40); return sting(np.column_stack([192 + (y + 372) * -.22 + 30 * np.sin((y + 372) / 44 + 4 * t) * np.clip((-372 - y) / 90, 0, 1), y]), CREME_, 20, 5, 4.)
@lru_cache(None)
def guitar_satin(): K = guitar_krop(); return satin([K, flyt_p(cirkel(-34, -4, 56), -78, 48, 1., -38)], -38, 5.6, ORANGE, 3.3, 130)
def guitar_strenge(t=0., k=0.):
    U = []
    for i in range(6): x = np.linspace(-232, 440, 90); v = (i - 2.5) * 7.4; U.append(sting(flyt_p(np.column_stack([x, v + k * 5 * np.sin((x + 232) / 672 * pi) * np.sin(70 * t + i * 1.7)]), -78, 48, 1., -38), CREME_, 60, 0, 1.9))
    return saml(*U)
@lru_cache(None)
def guitar_bro(): return satin(flyt_p(A([(-250, -46), (-226, -46), (-226, 46), (-250, 46)]), -78, 48, 1., -38), 52, 5.2, VIN, 3.2, 60)
@lru_cache(None)
def narrehat():
    """tre spidser i hver sin farve inden i hatten af ledning"""
    a = [(-290, -188), (-398, -160), (-424, -118), (-386, -122), (-322, -254), (-190, -334), (-122, -288), (-150, -262), (-236, -236)]; b = [(-140, -264), (-104, -290), (-54, -366), (0, -432), (54, -366), (104, -290), (140, -264), (0, -302)]; return saml(satin(cr(a, True), 40, 5.4, RUST), satin(cr([(-x, y) for x, y in a], True), -40, 5.4, RUST), satin(cr(b, True), 90, 5.4, GUL))
@lru_cache(None)
def bil_ruder(): return saml(*[satin(cr(q, True), 0, 5.4, (.10, .20, .34), 3.2, 80) for q in ([(-262, 20), (-196, -92), (-120, -126), (-46, -128), (-46, 20)], [(-16, 20), (-16, -128), (64, -128), (136, -92), (212, 20)])])
@lru_cache(None)
def noder(): return [(-60, 190), (75, 110), (210, 30), (330, 150), (450, -50)]
ALLE = dict(paere=paere, flamme=flamme, bugt=bugt, spiral=spiral, bundlinje=bundlinje, ben_du_mig=lambda: ben_du_mig(1), ben_hjerte=lambda: ben_hjerte(1), gnoegle=gnoegle, knude=knude, snublesnor=lambda: snublesnor(1), svamp=svamp, spejl=spejl, nar=lambda: spejl(1), loeve=loeve, hus=hus, doven=doven, basnoegle=basnoegle, bil=bil, noegleoeje=noegleoeje, guitar=guitar)
if __name__ == '__main__':
    import sys, cv2
    U = []
    for n, f in ALLE.items():
        I = np.full((420, 330, 3), (92, 58, 34), np.uint8); P = f() * .25 + (165, 210); cv2.polylines(I, [np.round(P * 16).astype(np.int32)], False, (0, 0, 0), 9, cv2.LINE_AA, 4); 
        for a in range(0, len(P) - 1, 12): cv2.polylines(I, [np.round(P[a:a + 14] * 16).astype(np.int32)], False, (40, 26, 16), 8, cv2.LINE_AA, 4); cv2.polylines(I, [np.round(P[a:a + 14] * 16).astype(np.int32)], False, (235, 238, 240), 5, cv2.LINE_AA, 4)
        cv2.putText(I, n, (8, 20), 0, .5, (90, 200, 255), 1, cv2.LINE_AA); U.append(I)
    while len(U) % 7: U.append(U[-1] * 0)
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(U[i:i + 7]) for i in range(0, len(U), 7)]))

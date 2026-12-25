"""Volkan – Bimmer Eller Benza: hele filmen i én tagning. 1656 billeder, 30 i sekundet.
    ROD=arbejdsmappe python3 film.py stil MAPPE/ n1 n2 …      små prøvebilleder        film.py stor MAPPE/ n1 …      film.py del a b ud.mp4"""
import sys, subprocess; from side import *
from lys import fremkald, skrift, stak, vandmaerke, maerkat, CREME, Linje, bredde
N = 1656; A_ = (1., .60, .10); TONE = ((-.010, .0, .022), (.0, .0, .0)); w = O_
# ---------------------------------------------------------------- kameraet: (fremme, varighed, x, y, z, drejning x, drejning y, rul)
KAM = [(0., .1, 299, 474, 4.75, .11, -.05, .030), (4.9, 3.6, 304, 482, 4.95, .05, -.03, .012), (w[12] - .02, .46, 441, 466, 4.7, -.11, -.03, -.022), (w[17] + .2, .7, 441, 470, 4.95, -.07, -.02, -.012), (w[18] + .06, .50, 189, 598, 4.55, .12, .03, .026), (w[22] + .02, .7, 189, 596, 4.85, .05, .0, .0), (w[23] + .12, .46, 310, 516, 2.62, .02, .02, .0), (w[28], .9, 316, 520, 2.72, -.03, .02, .0),
       (w[29] - .02, .46, 431, 610, 4.75, -.11, .04, -.024), (w[34], 1.5, 431, 614, 4.9, -.05, .0, -.008), (w[35] + .06, .46, 191, 456, 4.45, .11, -.04, .024), (w[44] + .1, 1.7, 193, 462, 4.75, .04, .0, .006), (w[45] + .02, .5, 435, 452, 4.75, -.12, -.03, -.026), (w[53] + .1, 1.2, 435, 460, 5.05, -.05, .0, -.006), (w[55] + .08, .5, 189, 610, 4.6, .12, .04, .026), (w[65], 1.4, 189, 618, 4.75, .06, .02, .010),
       (w[75] - .1, 1.5, 189, 622, 5.05, .02, .0, .0), (w[76] + .08, .46, 429, 606, 4.85, -.12, .03, -.026), (w[84], .6, 436, 628, 4.75, -.06, .02, -.012), (w[87] + .1, .5, 440, 632, 4.9, -.03, .0, .0), (w[88] + .08, .46, 189, 454, 4.7, .12, -.04, .026), (w[96], 1.4, 189, 458, 4.95, .04, .0, .006), (w[97] + .06, .46, 352, 430, 4.5, -.10, -.03, -.020), (w[102] + .3, 1.1, 388, 498, 3.7, -.05, .0, -.030),
       (w[105] + .16, .75, 330, 560, 2.55, .02, -.16, -.012), (w[110], 1.2, 326, 562, 2.45, -.03, -.20, .030), (w[111] + .10, .52, 190, 456, 4.55, .12, -.03, .024), (w[120] + .1, 1.4, 190, 462, 4.8, .05, .0, .008), (w[122] + .08, .44, 440, 752, 4.6, -.12, .04, -.024), (w[126] + .1, .7, 440, 730, 4.8, -.06, .02, -.010), (w[129] - .02, .5, 310, 508, 2.75, .02, .03, .0), (37.7, 1.1, 310, 506, 2.95, -.03, .02, .0),
       (w[133] + .3, .6, 310, 516, 2.55, .03, .02, .0), (w[138] + .3, .9, 310, 518, 2.66, -.02, .02, .0), (w[141] + .02, .5, 310, 566, 4.3, .12, -.03, .026), (w[145], 1.7, 310, 566, 4.75, -.07, .02, -.016), (w[146] + .24, .5, 310, 520, 2.45, .02, .02, .0), (w[151] + .3, 1., 310, 522, 2.56, -.03, .02, .0), (w[154] + .02, .5, 310, 566, 4.4, -.12, -.03, -.026), (w[158], 1.7, 310, 566, 4.85, .07, .02, .016),
       (w[159] + .32, .55, 310, 536, 2.26, .02, .02, .0), (w[166], 1.7, 310, 538, 2.36, -.02, .015, .0), (w[167] + .5, .5, 310, 544, 2.42, .02, .0, -.006), (w[170] + .25, .5, 310, 566, 2.40, .03, .0, .0), (54.3, 2.6, 310, 566, 2.46, -.03, .0, .0), (T, .72, 299, 474, 4.75, .11, -.05, .030)]
def blidt(u): return u * u * u * (u * (6 * u - 15) + 10)
def kam(t, ryst=True):
    i = max(j for j in range(len(KAM)) if t >= KAM[j][0] - 1e-6); a, b = np.array(KAM[i][2:]), np.array(KAM[min(i + 1, len(KAM) - 1)][2:]); t1, d = KAM[min(i + 1, len(KAM) - 1)][:2]; d = min(d, t1 - KAM[i][0]); k = blidt(float(np.clip((t - t1 + d) / max(d, 1e-3), 0, 1))) if t1 > KAM[i][0] else 0.; q = a + (b - a) * k
    f = 2 * math.pi * t / T; z = q[2]; h = 4.6 / z; q = q + np.array([h * (1.5 * math.sin(11 * f) + .8 * math.sin(23 * f + 1)), h * (1.3 * math.sin(13 * f + .6) + .7 * math.sin(29 * f)), 0, .010 * math.sin(9 * f), .010 * math.sin(7 * f + 2), .004 * math.sin(12 * f)])       # håndholdt
    s = (t - .20) % .6; q[2] *= 1 + .007 * math.exp(-7 * s); r = sum(x * math.exp(-9 * (t - t0)) * math.sin(70 * (t - t0)) for t0, x in RYST if 0 <= t - t0 < .5); q[1] += ryst * r * 4.5 / z; return q
RYST = [(w[4] + .30, 2.2), (w[22] + .11, 3.), (w[26], 1.8), (w[28], 1.8), (w[53], 2.2), (w[75], 1.6), (w[102], 1.6), (w[136], 2.), (w[138], 2.), (w[149], 2.2), (w[151], 2.2), (w[162], 2.8), (w[164], 2.8), (w[167] + .05, 5.), (w[175], 1.6), (w[177], 1.6)]
# ---------------------------------------------------------------- teksten. *ord* = ravgult og stort, _ord_ = creme og stort, +1 = tager to sungne ord
def tekst():
    F_ = ['HVIS DE IKKE RAMMER|*MILLEN*|I MORGEN', 'PRØVER DE|_IGEN_|UGEN EFTER', 'IMENS DE DELER|*POSER*|I GÅRDEN', 'SIDDER DRENGENE|INDE I|*VESTRE*', 'DRØMMER OM EN|*BIMMER*', 'ELLER|*BENZA*', 'EFTER|*2-15*+1', 'GIDER IKKE|_ÆLDRE_', 'SØRGER FOR ET|*HUS*', 'TIL DEN ENE AF|MINE _FORÆLDRE_', 'FOR DEN ANDEN VAR DER|_ALDRIG_', 'TIL AT|*HJÆLPE*|MIG',
          'DA JEG HAVDE|_BRUG_|FOR HAM', 'JEG HAVDE|_BRUG_|FOR HAM', "HAR IKK' BRUG FOR HAM|TIL AT LEVE|_MIT_ *LIV*", "OG JEG FÅR|*IKK'*|BRUG FOR HAM", "FÅR|*IKK'*|BRUG FOR HAM", 'TIL AT LÆRE AT|*ELSKE*', 'MIT _BARN_|ELLER *VIV*', 'OG SELVOM JEG HAR|MEGET|*MODGANG*', 'LÆNER MIG|_TILBAGE_', '205:*TÆNDER*|GØR MIT HOVED|205:_LAM_', 'VED DU ELSKER|*BILER*', "PRØVER PÅ AT GØR'|DET *SAM'*", 'SÅ JEG KØBER|KUN EN *BIL*', 'FOR AT|*OUTSHINE*|HAM', 'FOR JEG']
    for i in range(4): F_ += ['DRØMMER OM EN|*BIMMER*', 'ELLER|*BENZA*', 'OG VI|_VENTER_'] + (['OG VI|_VENTER_|OH'] if i < 3 else [])
    n = 0; U = []
    for f in F_:
        rk = []; t0 = O_[n]
        for r in f.split('|'):
            o = []; fv = {}; stor = '*' in r or '_' in r; st = 0
            if ':' in r: st, r = r.split(':'); st = int(st)
            for q in r.split():
                e = 1; p = q
                if '+' in p: p, x = p.split('+'); e += int(x)
                g = '*' in p; b = '_' in p; p = p.strip('*_'); o.append((p, O_[n])); n += e
                if g: fv[p] = A_
            rk.append(dict(ord=o, st=st or 330 if stor and len(f.split('|')) < 3 else (st or 290) if stor else 112, til=0, f=fv, ind='slag' if stor else 'ton', fra=t0 - .10, venter=0. if stor else .13))
        U.append((t0, rk))
    assert n == len(O_), (n, len(O_)); L = []
    for i, (t0, rk) in enumerate(U):
        til = min((U[i + 1][0] if i + 1 < len(U) else T - .02) - .16, max(d for r in rk for _, d in r['ord']) + 1.35)
        for r in rk: r['til'] = til
        L += stak(172, *rk, luft=24)
    return L
LIN = tekst()
# ---------------------------------------------------------------- lys foran skærmen: lighteren og røgen spejler sig i glasset
@functools.lru_cache(None)
def _roeg(): return LY.stoej(540, 1500, 260, 8, 5)
def genskin(t):
    k = float(ss(w[106] - .03, w[106] + .05, t) * (1 - ss(w[107] + .34, w[107] + .52, t))); r = float(ss(w[107] + .1, w[110] - .1, t) * (1 - ss(w[111] - .25, w[111] + .15, t)))
    if k <= 0 and r <= 0: return None, None
    q = np.zeros((480, 270, 3), f32); fl = 1.
    if k > 0:
        y, x = np.mgrid[0:480, 0:270].astype(f32); u = t - w[106]; fl = .86 + .10 * math.sin(41 * u) + .07 * math.sin(67 * u + 1); h = 92 * (.55 + .45 * min(1., u / .1 + .3)) * fl; cx, by = 70 + 2.4 * math.sin(19 * u), 398; v = (by - y) / h; br = 15.5 * np.sqrt(np.clip(v, 0, 1)) * np.clip(1 - v, 0, 1) ** .62 * 2.1; d = np.clip(1 - np.abs(x - cx - 2.5 * np.sin(6 * v + 23 * u) * np.clip(v, 0, 1)) / np.maximum(br, .6), 0, 1) * (v > 0) * (v < 1)
        q += cv2.GaussianBlur((d ** .8)[..., None] * f32((1.5, .80, .26)), (0, 0), 2.6) + cv2.GaussianBlur(np.clip(d - .35, 0, 1)[..., None] * f32((1.3, 1.0, .62)), (0, 0), 3.4); q += cv2.GaussianBlur(d, (0, 0), 38)[..., None] * f32((1.2, .50, .13)) * 1.6; blaa = np.exp(-(((x - cx) / 7) ** 2 + ((y - by + 4) / 5) ** 2)); q += blaa[..., None] * f32((.05, .12, .5)); q *= k
    if r > 0: o = (t - w[107]); S = _roeg(); a = S[int(1000 - 210 * o) % 1000:][:480, :270]; b = S[int(900 - 330 * o) % 1000:][:480, 270:540]; s = np.clip(a * 1.25 + b * .7 - .92, 0, 1) ** 1.4; q += cv2.GaussianBlur(s, (0, 0), 2.)[..., None] * f32((.30, .32, .37)) * r
    return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC), ((.27, .74, 1. + 13. * k * fl), (1., .55, .20)) if k > 0 else None
def billede(n):
    t = (n % N) / 30; q = kam(t); p, p2 = kam(max(0., t - 1 / 30), False), kam(t, False); cx, cy, z, tx_, ty_, ro = q; fart = ((p2[0] - p[0]) * z, (p2[1] - p[1]) * z)
    b, h = int(W / z * 1.34) + 24, int(H / z * 1.34) + 24; vx, vy = int(cx - b / 2), int(cy - h / 2); f, a = lag(b, h, lambda c: alt(c, t, cx, cy), vx, vy); P = np.power(np.clip(f, 0, 1), 2.2)
    lk = lysstyrke(t); lam = float(ss(w[109], w[110] + .1, t) * (1 - ss(w[111] - .16, w[111] + .04, t)))
    if lam > 0:                                                             # skærmen svømmer
        y, x = np.mgrid[0:h, 0:b].astype(f32); P = cv2.remap(P.astype(f32), x + lam * 7 * np.sin(y / 21 + 5.2 * t), y + lam * 4 * np.sin(x / 33 - 3.7 * t), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); P = P * (1 - .45 * lam) + cv2.GaussianBlur(np.roll(P, 9, 1), (0, 0), 4.) * .45 * lam
    if lk > 0: P = np.power(P, 1 - .20 * lk) * (1 + 2.6 * lk)
    G, lp = genskin(t); L = film(P, cx, cy, z, tx_, ty_, ro, vx=vx, vy=vy, fart=fart, eks=1.22, aab=6.5 if z > 3.5 else 3.2, fokus=.992, **(dict(lampe=lp[0], farve=lp[1]) if lp else {}))
    if G is not None: L = L + G
    I = fremkald(L, t, eks=1.26, gloed=.12 + .16 * lk, korn=.022, vig=.72, tone=TONE);
    I *= (1 - .42 * np.clip(1 - (LY.gitter(W, H)[1] - 560) / 260, 0, 1) * np.clip(LY.gitter(W, H)[1] / 160 + .4, 0, 1))[..., None]           # roligt bag teksten
    I = skrift(I, LIN, t, falm=.13); I = vandmaerke(I, y=800); I = maerkat(I, 'POV: du venter på din drømmebil', t if t < 10 else t - T, til=4., y=1690, fra=-.25); return np.clip(I * 255 + .5, 0, 255).astype(np.uint8)[..., ::-1]
if __name__ == '__main__':
    if sys.argv[1] in ('stil', 'stor'):
        s = (270, 480) if sys.argv[1] == 'stil' else (540, 960)
        for q in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}{int(q):04d}.png', cv2.resize(billede(int(q)), s, interpolation=cv2.INTER_AREA))
    elif sys.argv[1] == 'del':
        a, b, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], stdin=subprocess.PIPE)
        for q in range(a, b): p.stdin.write(np.ascontiguousarray(billede(q)).tobytes())
        p.stdin.close(); p.wait(); print('faerdig', a, b)

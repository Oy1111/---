"""12 BREVET (Zira - Jovina). Et brev i blåt blæk ved et vindue. "Græde en sø": dråberne falder på slaget, forstørrer ordene og opløser blækket, og på "sø" løber de sammen til en sø, der dækker brevet."""
from faelles2 import *
SEK, START, SANG = 12 * .477, 15.65, 'zira'; BEAT = .477
o = lambda s, t: (s, t - START); BLAEK = (.045, .055, .12); BLAA = (.06, .20, .62); TA = 19.27 - START; SO, DO = 18.66 - START, 20.49 - START
L_ = stak(200, dict(ord=[o('UH,', 16.12), o('FOR', 17.24), o('HUN', 17.44), o('VILLE', 17.82)], st=112, til=TA, fra=.2), dict(ord=[o('GRÆDE', 18.03), o('EN', 18.43), o('SØ', 18.66)], st=260, til=TA, fra=16.9 - START, luft=34, f={'SØ': BLAA}), dict(ord=[o('FOR', 18.95), o('MIG', 19.03)], st=112, til=TA, fra=18.2 - START, luft=40)) \
   + stak(200, dict(ord=[o('JEG', 19.44), o('TROR', 19.70), o('HUN', 20.09), o("KU'", 20.17)], st=118, til=99, fra=TA + .08), dict(ord=[o('DØ', 20.49)], st=236, til=99, ind='slag', luft=36, fra=TA + .3, venter=0, f={'DØ': BLAA}), dict(ord=[o('FOR', 20.65), o('MIG', 20.87)], st=104, til=99, luft=32, fra=TA + .7))
for q in L_: q.farve = BLAEK
POV, TITEL, NR = 'POV: brevet, hun aldrig sendte', 'Zira – Jovina', 12
PAP = Mat('Paper001', 1.1, buk=1.5, farve=(.93, .95, .98)); PAP.farve = np.clip(PAP.farve, 0, 1)
_f = np.exp(-((Y - 1000 - .01 * X) / 9) ** 2) * 1.0; PAP.n = nor(3.2 * np.tanh((Y - 1000 - .01 * X) / 14) + 5 * stoej(W, H, 520, 12, 2)) * .0 + PAP.n; _fo = nor(-26 * np.exp(-np.abs(Y - 1004 - .012 * X) / 26) + 46 * stoej(W, H, 700, 12, 2)); PAP.n[..., :2] += _fo[..., :2]; PAP.n /= np.linalg.norm(PAP.n, axis=2, keepdims=True)
BREV = ('Kære dig', 'jeg ved ikke hvor jeg', 'skal starte. du svarer', 'aldrig når jeg ringer', 'jeg siger jeg er okay', 'men det er jeg ikke', 'kys')
def _brev(c):
    c.rotate(-1.6)
    for i, s in enumerate(BREV): ord_(c, s, 76 + (0 if i else -8), 868 + i * 126 + (0 if i else -10), 108 if i else 128, 'reenie', 0xFFFFFFFF, False, 2.2)
BL = tegn(W, H, _brev, 1)[1]; BL = np.clip(BL * (.74 + .5 * stoej(W, H, 26, 14)) + .55 * np.clip(cv2.GaussianBlur(BL, (0, 0), 3) - .6, 0, 1), 0, 1.25)
NIV = [BL] + [bloed(BL, s) for s in (3.5, 9, 22, 60)]
# dråberne: (tid, x, y, radius). De store falder på slagene
r = np.random.default_rng(21); SLAG = [.0 + i * BEAT for i in range(13)]
D = [(SLAG[1], 372, 1118, 98), (SLAG[2], 806, 978, 74), (SLAG[3], 208, 1398, 84), (SLAG[4], 632, 1268, 108), (18.03 - START, 884, 1420, 96), (18.03 - START + .12, 330, 912, 58), (18.27 - START, 470, 1520, 90), (18.43 - START, 760, 1640, 100), (18.50 - START, 130, 1180, 66), (18.55 - START, 610, 1040, 50)] + [(r.uniform(.3, 2.6), r.uniform(60, 1020), r.uniform(820, 1700), r.uniform(9, 26)) for _ in range(26)]
SOE = [(SO + .02, 520, 1500), (19.03 - START, 300, 1330), (SLAG[8] + .01, 790, 1560), (SLAG[9], 420, 1600), (DO, 560, 1330), (SLAG[11], 250, 1560)]
KANTN = stoej(W, H, 300, 17, 3)
def form(t):
    """vandets højde i pixels, og hvor det er vådt (0-1) med alder"""
    F = np.zeros((H, W), f32); V = np.zeros((H, W), f32)
    for (s, x, y, ra) in D:
        dt = t - s
        if dt < 0: continue
        R = ra * (1 + .22 * math.exp(-9 * dt) * math.cos(30 * dt)) * min(1, .55 + dt * 9); q = 1.55 * R; x0, x1, y0, y1 = max(0, int(x - 3 * R)), min(W, int(x + 3 * R)), max(0, int(y - 3 * R)), min(H, int(y + 3 * R)); xx, yy = X[y0:y1, x0:x1] - x, Y[y0:y1, x0:x1] - y; d2 = (xx * xx + yy * yy * (1 + .06 * math.sin(s * 9))) * (1 + .16 * (KANTN[y0:y1, x0:x1] - .5))
        F[y0:y1, x0:x1] += np.clip(1 - d2 / (q * q), 0, 1) ** 2; V[y0:y1, x0:x1] = np.maximum(V[y0:y1, x0:x1], np.clip(1.25 - np.sqrt(d2) / (R * (1.05 + .5 * min(1, dt))), 0, 1) * min(1, dt * .42))
    k = ud(d_(t, SO - .10, SO + .55)); P = 0
    if k > 0: e = mix(2100, 1040, k) - 34 * d_(t, SO + .5, SEK) + 150 * (KANTN - .5); P = np.clip((Y - e) / 120, 0, 1); F = F + 1.5 * P; V = np.maximum(V, np.clip((Y - e + 60) / 150, 0, 1) * d_(t, SO + .1, SO + 2.2))
    c = .30; g = np.clip((F - c) / (1 - c), 0, 1.6); h = 46 * np.sqrt(np.tanh(g * 1.4) + 1e-6) * (g > 0); return h.astype(f32), np.clip(V, 0, 1), P
def bag(rute): return vand('s12', W, H, SEK, [(s, x, y, 24, 1.5) for s, x, y in SOE] + [(s + .12, x + 8, y + 10, 14, -.6) for s, x, y in SOE], None, fart=.34, brems=.985, trin=5, skala=2, rute=rute)
VIN = np.clip((np.abs(((X * .93 + Y * .36) % 620) - 310) - 24) / 26, 0, 1) * np.clip((np.abs(((Y * .95 - X * .34 + 160) % 900) - 450) - 22) / 26, 0, 1); VIN = bloed(VIN.astype(f32), 12) * np.clip(1.25 - np.hypot((X - 330) / 1100, (Y - 720) / 1500), .25, 1)
SOL = f32((1., .945, .86)); HIM = f32((.42, .52, .68))
LYSP = (np.clip(PAP.n @ f32((-.52, -.42, .744)), 0, 1) / .744 * VIN)[..., None] * SOL * .92 + (np.clip(PAP.n @ f32((.3, -.3, .905)), 0, 1))[..., None] * HIM * .62
def billede(t, V_, ren=False):
    h, våd, P = form(t); i = min(int(round(t * FPS)), len(V_) - 1); hg = cv2.GaussianBlur(h, (0, 0), 1.6); gx, gy = cv2.Sobel(hg, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(hg, cv2.CV_32F, 0, 1, ksize=3) / 8
    bx, by = haeld(V_[i]); m = np.clip((P * 1.5 - .5), 0, 1) if np.ndim(P) else 0.; gx = gx + bx * m * .95; gy = gy + by * m * .95; a = np.clip(h / 7, 0, 1); a = cv2.GaussianBlur(a, (0, 0), .8)
    u, v = X - .5 + np.clip(gx, -1.4, 1.4) * 30 * a, Y - .5 + np.clip(gy, -1.4, 1.4) * 30 * a
    # blækket løber ud, hvor papiret er vådt
    w = våd * 1.0 + .9 * d_(t, DO - .1, SEK + .8) * np.clip(våd, 0, 1); q = np.clip(w * 4, 0, 4 - 1e-3); n = q.astype(np.int32); k = q - n; B = np.zeros((H, W), f32)
    for j in range(5): B += NIV[j] * ((n == j) * (1 - k) + (n == j - 1) * k)
    B = B * (1 + 1.3 * np.clip(w - .3, 0, 1)); T = np.exp(-B[..., None] * f32((3.1, 2.25, .92))); C = PAP.farve * LYSP * T * (1 - .13 * våd[..., None])
    # skygge og brændpunkt uden for dråben
    s1 = cv2.warpAffine(a, f32([[1, 0, 13], [0, 1, 15]]), (W, H)); s2 = bloed(cv2.warpAffine(np.clip(hg / 46, 0, 1), f32([[1, 0, 20], [0, 1, 23]]), (W, H)), 7); C = C * (1 - .42 * bloed(s1, 6) * (1 - a))[..., None] + (np.clip(s2 - .52, 0, 1) * (1 - a) * .5)[..., None] * SOL
    R = cv2.remap(C, u.astype(f32), v.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); nz = 1 / np.sqrt(1 + gx * gx + gy * gy); nx, ny = -gx * nz, -gy * nz
    kau = np.clip((nx * .62 + ny * .72) * 1.5, 0, 1) ** 1.6; R = R * (1 - .50 * np.clip(1 - nz, 0, 1) ** .8 * (1 - kau))[..., None] * f32((.90, .955, 1.)) + (kau * .75)[..., None] * SOL * R * 1.6
    lap = cv2.Laplacian(cv2.GaussianBlur(cv2.resize(np.asarray(V_[i], f32), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 3), cv2.CV_32F, ksize=3) * m; R = R * np.clip(1 - lap * 1.5, .62, 1.9)[..., None] if np.ndim(m) else R
    kas = lambda x, c, b, s: np.clip((b - np.abs(x - c)) / s, 0, 1); gl = kas(nx, -.36, .155, .03) * kas(ny, -.42, .175, .03) * (1 - .92 * kas(nx, -.36, .012, .01)) * (1 - .92 * kas(ny, -.42, .012, .01)); fr = .03 + .75 * np.clip(1 - nz, 0, 1) ** 2.4
    soe = m * np.clip(.055 + 1.8 * (-(nx * .5 + ny * .8)), 0, .7) if np.ndim(m) else 0; R = R + (gl * 1.55 + soe * .55)[..., None] * f32((.93, .98, 1.)) + fr[..., None] * HIM * .42
    R = R * np.exp(-(m * np.clip(P * 1.0, 0, 1) * (.35 + .5 * d_(t, SO, SEK)) * np.clip((Y - 950) / 700, .25, 1.2) * 1.5)[..., None] * f32((1.25, .52, .16))) if np.ndim(m) else R; L = C * (1 - a[..., None]) + R * a[..., None]; z = 1.03 + .035 * blod(t / SEK) + .012 * slag(t, SLAG, 9); L = kam(L, z, 540, 1240)
    I = fremkald(L, t, eks=1.04, gloed=.08, graense=.95, vig=.62, tone=((.0, .006, .022), (.006, .0, -.004)))
    if ren: return I
    I = skrift(I, L_, t, skygge=0, papir=.5); vandmaerke(I); maerkat(I, POV, t, 3.0, y=1640); return nummer(I, NR, TITEL, t)

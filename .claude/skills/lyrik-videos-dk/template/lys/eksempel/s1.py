"""1 MØRKEKAMMERET (Ukendt Kunstner - Jesu Blod). Rødt lys, en bakke med fremkalder set lige oppefra. Billedet af de to kommer frem som negativ og bliver VENDT på "vrangen". På "scenen" tændes forstørrerens hvide lys som et spot."""
import sti, sys; from lys import *; from lys import _rgba, _tf
SEK, START, SANG, BEAT = 6.0, 25.0, 'jesu-blod', .5
R = os.path.dirname(HENT); o = lambda s, t: (s, t - START); VR, SC = 28.05 - START, 29.40 - START
ROED, HVID = f32((1., .055, .022)), f32((1., .93, .82))
L_ = stak(196, dict(ord=[o('ÅH', 25.03), o('GUD,', 25.54), o('JEG', 26.28), o('PRØVER', 26.51)], st=112, til=28.62 - START, fra=0), dict(ord=[o('AT', 26.86), o('VENDE', 27.02), o('MIN', 27.24), o('SJÆL', 27.37), o('PÅ', 27.81)], st=112, til=28.62 - START, fra=1.35), dict(ord=[o('VRANGEN', 28.05)], st=330, til=28.62 - START, ind='vend', fra=2.4, venter=.10)) \
   + stak(212, dict(ord=[o('DE', 29.02), o("SI'R,", 29.26)], st=112, til=9), dict(ord=[o('SCENEN', 29.40)], st=330, til=9, ind='slag', fra=28.75 - START, venter=.10), dict(ord=[o('DEN', 30.04), o('ER', 30.28), o('DIN,', 30.55)], st=150, til=9, fra=29.7 - START))
POV, TITEL, NR = 'POV: du ser dig selv udefra', 'Ukendt Kunstner – Jesu Blod', 1
BX, BY, BW, BH, BR = 540, 1262, 960, 1120, 74          # bakken: midte, bredde, højde, hjørner
def sdf(x, y, cx, cy, w, h, r): qx, qy = np.abs(x - cx) - w / 2 + r, np.abs(y - cy) - h / 2 + r; return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r
X, Y = gitter(); _s = sdf(X, Y, BX, BY, BW, BH, BR)
KANT = 46.
_prof = np.interp(_s, (-KANT - 62, -KANT, -KANT + 12, -14, -4, 6), (0, 46, 60, 60, 52, 0)).astype(f32); _prof = cv2.GaussianBlur(_prof, (0, 0), 3.2)      # tværsnittet: bund, skrå væg, kant
BAKKE = np.clip(-_s + 1, 0, 1); INDRE = np.clip((-_s - KANT + 2) / 3, 0, 1); BUND = np.clip((-_s - KANT - 34) / 12, 0, 1)
def _nor(h, k=1.): h = np.asarray(h, f32); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 8; n = np.stack([-gx * k, -gy * k, np.ones_like(gx)], 2); return n / np.linalg.norm(n, axis=2, keepdims=True)
BORD = Mat('Metal009', 1.15, buk=.7); BORD.farve = np.full_like(BORD.farve, .055) * (.7 + .6 * stoej(W, H, 420, 3)[..., None]); BORD.ru = np.clip(BORD.ru * .7 + .10 - .10 * stoej(W, H, 60, 9), .12, 1)
class M_: pass
BK = M_(); BK.n = _nor(_prof + .5 * stoej(W, H, 5, 21)); BK.farve = np.repeat((.62 - .10 * stoej(W, H, 240, 22) - .16 * np.clip(1 - np.abs(_s + KANT + 40) / 26, 0, 1) * stoej(W, H, 40, 23))[..., None], 3, 2).astype(f32); BK.ru = np.full((H, W), .30, f32) + .12 * stoej(W, H, 30, 24); BK.ao = np.clip(1 - .5 * np.exp(-((_s + KANT + 30) / 26) ** 2), 0, 1).astype(f32)
# fotografiet: papiret med hvid kant
PW, PH, PROT = 700, 860, -3.2
def _foto():
    I = lin(cv2.cvtColor(cv2.imread(R + '/rap/uk/foto-01.jpg'), cv2.COLOR_BGR2GRAY)); I = I[36:1166, 34:1166]; h, w = I.shape; b = PW - 72; hh = PH - 72; k = hh / h; I = cv2.resize(I, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); x = int((I.shape[1] - b) * .5); I = I[:, x:x + b]; P = np.ones((PH, PW), f32) * .93; P[36:36 + hh, 36:36 + b] = np.clip((np.power(I[:hh], 1 / 2.2) - .03) * 1.12, 0, 1) ** 2.0 * .93; m = np.zeros((PH, PW), f32); m[36:36 + hh, 36:36 + b] = 1; return P, m
POS, BIL = _foto(); NEG = np.where(BIL > .5, .93 - np.power(POS / .93, .60) * .90, .93).astype(f32)
_px, _py = np.meshgrid(np.arange(PW, dtype=f32), np.arange(PH, dtype=f32)); FR = np.hypot(_px - PW * .5, _py - PH * .42) / 640 + .10 * (stoej(PW, PH, 90, 31) - .5)
FREM = stoej(PW, PH, 160, 33) * .35
def papir(t):
    """papirets lysstyrke (0-1): blankt -> negativ -> vendt til positiv, med en lys rand der løber ud fra midten"""
    p = d_(t, -.35, 1.25); D = 1 - NEG / .93; N = .93 * (1 - D * np.clip(p * 1.9 - FREM - (1 - D) * .35, 0, 1)); k = d_(t, VR - .02, VR + .34)
    if k <= 0: return N, np.zeros_like(N)
    f = np.clip((k * 1.55 - FR) / .10, 0, 1); rand = np.exp(-((k * 1.55 - FR) / .045) ** 2) * (1 - k) * BIL; return N * (1 - f) + POS * f, rand
def bag(rute):
    D = []; r = np.random.default_rng(2)
    for i in range(-3, 14): s = i * BEAT + .02; v = i % 2; D += [(s, BX + (-1 if v else 1) * 380, BY + k, 34, .20) for k in (-420, -210, 0, 210, 420)]
    D += [(VR, BX - 10, BY - 60, 26, 1.05), (SC, BX + 30, BY + 60, 22, .55)] + [(r.uniform(-1, 6), r.uniform(180, 900), r.uniform(800, 1700), 12, .10) for _ in range(26)]
    return vand('s1', W, H, SEK, D, INDRE, fart=.30, brems=.990, trin=5, skala=2, forvarm=1.5, rute=rute)
def frame(t, V):
    i = min(int(round(t * FPS)), len(V) - 1); hx_, hy_ = haeld(V[i]); hx_ = hx_ * INDRE; hy_ = hy_ * INDRE
    on = d_(t, VR - .015, VR + .02) * math.exp(-max(0, t - VR - .05) * 6.5); sc = blod(d_(t, SC - .02, SC + .06)) * (.86 + .14 * (1 if t > SC + .13 or t < SC + .06 else 0)); rd = (1 - .72 * sc) * (1 + .05 * math.sin(t * 2.3)); sv = math.sin(t * 1.1) * 26
    LA = [Lampe(250 + sv, 820, 620, ROED, 1.55 * rd, 620), Lampe(1000, 1800, 700, ROED, .55 * rd, 700), Lampe(540, 700, 1500, HVID, 1.15 * on, 1500)]; sp = np.clip(1.10 - np.hypot(X - 560, (Y - 1180) * .92) / 470, 0, 1); sp = np.clip(sp * 7, 0, 1) * (.55 + .45 * np.clip(sp * 2, 0, 1)); sp = cv2.GaussianBlur(sp, (0, 0), 7); LS = Lampe(620, 700, 1500, HVID, 1.35 * sc, 1500)
    skb = skygge_af(BAKKE, 26, 44, 30, .85); B = flade(BORD, LA + [LS], rum=(.004, .001, .001), blank=.7, F0=.5, skygge=[skb] * 3 + [sp * skb]); K = flade(BK, LA + [LS], rum=(.010, .002, .001), blank=.55, F0=.04, skygge=[None] * 3 + [sp])
    # papiret nede i væsken: brydning, bløde skygger og lysnet i bølgerne (kaustik)
    P, rand = papir(t); rok = .5 * math.sin(math.pi * t / BEAT * .5); a = math.radians(PROT + rok); ca, sa = math.cos(a), math.sin(a); cx, cy = BX + 4 * math.sin(t * 1.9), BY + 5 * math.cos(t * 1.4); dx, dy = X - cx + hx_ * 62, Y - cy + hy_ * 62; u, v = dx * ca + dy * sa + PW / 2, -dx * sa + dy * ca + PH / 2
    A = np.clip(np.minimum(np.minimum(u, PW - u), np.minimum(v, PH - v)) + .5, 0, 1) * BUND; I = cv2.remap(P, u.astype(f32), v.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); G = cv2.remap(rand.astype(f32), u.astype(f32), v.astype(f32), cv2.INTER_LINEAR); sh = skygge_af(A, 9, 15, 11, .62); K *= (sh + (1 - BUND) * (1 - sh))[..., None]
    lap = cv2.Laplacian(cv2.GaussianBlur(cv2.resize(np.asarray(V[i], f32), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 2.2), cv2.CV_32F, ksize=3); kau = np.clip(1 - lap * 1.1, .6, 1.9)
    Lp = np.zeros((H, W, 3), f32)
    for l, k in ((LA[0], 1), (LA[1], 1), (LA[2], 1), (LS, sp)): r2 = (X - l.x) ** 2 + (Y - l.y) ** 2 + l.z ** 2; Lp += ((l.fald ** 2 / r2) * (l.z / np.sqrt(r2)) * k * l.styrke)[..., None] * l.farve
    PA = I[..., None] * Lp * 1.0 + G[..., None] * f32((1., .78, .6)) * 2.4; K = K * (1 - A[..., None]) + PA * A[..., None]; K *= (1 + (kau - 1) * INDRE)[..., None]
    # væskens overflade: glans fra lamperne
    N = np.stack([-hx_ * 1.0, -hy_ * 1.0, np.ones_like(hx_)], 2); N /= np.linalg.norm(N, axis=2, keepdims=True); S = np.zeros((H, W, 3), f32)
    for l, k in ((LA[0], 1), (LA[2], 1), (LS, .8)):
        if l.styrke <= .01: continue
        L = np.stack([l.x - X, l.y - Y, np.full_like(X, l.z)], 2); L /= np.linalg.norm(L, axis=2, keepdims=True); E = np.stack([540 - X, 960 - Y, np.full_like(X, 2600)], 2); E /= np.linalg.norm(E, axis=2, keepdims=True); h = L + E; h /= np.linalg.norm(h, axis=2, keepdims=True); nh = np.clip((N * h).sum(2), 0, 1); S += (np.minimum(np.exp(-(1 - nh) * 2600) * 9 + np.exp(-(1 - nh) * 420) * .8, 9) * k * l.styrke * .26 * INDRE)[..., None] * l.farve
    K += S; O = B * (1 - BAKKE[..., None]) + K * BAKKE[..., None]; return O, on, sc
def billede(t, V, ren=False):
    O, on, sc = frame(t, V); z = 1.0 + .05 * blod(t / SEK) + .012 * slag(t, [i * BEAT for i in range(13)], 9) + .03 * math.exp(-max(0, t - VR) * 5) * (t >= VR); M = f32([[z, 0, 540 * (1 - z)], [0, z, 1150 * (1 - z)]]); O = cv2.warpAffine(O, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    I = fremkald(O, t, eks=1.0, gloed=.13, graense=.9, korn=.026, vig=.9, tone=((.012, 0, .002), (0, 0, 0)))
    if ren: return I
    roed = f32((1., .70, .62)); q = mix(roed, f32((1, 1, 1)), min(1, on * 1.3 + sc)); I = skrift(I, L_, t, lys=q); vandmaerke(I); maerkat(I, POV, t, 4.); return nummer(I, NR, TITEL, t)

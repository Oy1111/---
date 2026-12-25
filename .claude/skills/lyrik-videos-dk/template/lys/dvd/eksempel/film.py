"""Willev - Undervuderet: "Pauseskærmen". En undervurderet film på en gammel DVD. Afspilleren gør, hvad linjen siger, og DVD-logoet hopper hele vejen, til det rammer hjørnet."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from dvd import *
import dvd; globals().update({k: v for k, v in vars(dvd).items() if k[0] == '_' and k[:2] != '__'})
ORD = [w for l in json.load(open(HER + '/ord.json')) for w in l]; _i = [0]; TB, TF = [], []
def fr(rk, slut_, bag=0, **o):
    """en linje tekst: tager selv de næste ord. bag=1: bagved personen"""
    n = sum(len([w for w in r.split() if '~' not in w]) for r in rk); L = [list(w) for w in ORD[_i[0]:_i[0] + n]]; _i[0] += n
    for j in range(1, n): L[j][1] = max(L[j - 1][1], min(L[j][1], slut_ - .34))                     # det sidste ord skal kunne læses: mindst 0,37 sekund
    k = dict(y=o.pop('y', 300), cap=o.pop('cap', (76, 250)), max=o.pop('max', 950), luft=o.pop('luft', 34)); f = o.pop('f', CREME); fk = o.pop('fk', f); sk = o.pop('sk', .55)
    F = Fraser(L, [(rk, slut_, dict(**k, **o))], farver=dict(n=f, k=fk, i=f), mellem=.24, ud=.08); F.sk = sk if sum(f) > 380 else 0; TF.append(F)
    if bag: G = Fraser(L, [(rk, slut_, dict(**k, **o))], farver=dict(n=f, k=fk, i=f), mellem=.24, ud=.08); G.sk = F.sk; G.F[0][0][:] = [w for w in G.F[0][0] if w['st'] == 'k']; F.F[0][0][:] = [w for w in F.F[0][0] if w['st'] != 'k']; TB.append(G)
    return F
# ---------- alle ord med deres sluttid (sekunder i videoen)
fr(["LAD MIG KOM' IND SOM", '*TOP* *1*'], 1.44, 1, cap=(76, 330), y=262)
fr(['DE *ELSKER*', "OG SNAK' DE"], 2.52, cap=(76, 210)); fr(['*UP* *NEXT*'], 2.93, cap=(76, 230))
fr(['SNAK OM', '*GOAT*'], 4.12, 1, cap=(76, 330), y=236); fr(['DE MÅ'], 4.12, y=1160, cap=(76, 70)); fr(["*FORTSÆT'*"], 4.52, y=1206, cap=(76, 150), max=800)
fr(['*EL* *PASO*'], 5.50, y=262, cap=(76, 300)); fr(['SKIFT SPROG NU'], 5.50, y=600, cap=(76, 70))
fr(['DET', '*HISTORIE*'], 6.60, 1, cap=(76, 250), y=262)
fr(["LÆR AT SNAK' OM", '*DIG* *SELV*'], 8.04, 1, cap=(76, 300), y=250); fr(['FØR DU SNAKKER OM', '*DE* *ANDRE*'], 8.96, cap=(76, 270))
fr(["KA' IK' STYRE", '*DINE* *TANKER*'], 9.94, cap=(76, 230)); fr(['LILLE', '*SHOWCASE*'], 10.56, cap=(76, 240)); fr(['FLYV TIL DE', '*VARMER*'], 11.58, cap=(76, 270))
fr(['RAMMER', '*SOLEN* *NU*'], 12.16, cap=(76, 230)); fr(['VI I', '*BANJA*'], 13.08, cap=(76, 290))
fr(['HENT EN', '*FORSTÆRKER*'], 14.08, cap=(76, 230)); fr(['LYDEN DEN ER LIDT LAV', '*BRORMAND*'], 15.24, 1, cap=(76, 250), y=262)
fr(["IK' NÆRM", '*DIG*'], 16.95, 1, cap=(76, 330), y=236); fr(['DU FORSVINDER I', '*BEATET*'], 18.16, 1, cap=(76, 280), y=250)
fr(['SER KUN', '*STJERNER*'], 19.0, cap=(76, 250)); fr(['*60/40*', 'I GLASSET'], 19.80, cap=(76, 300), y=250); fr(['SYNET', '*FORSTÆRKER*'], 20.66, cap=(76, 230))
fr(['HENT DINE'], 21.28, y=300, cap=(76, 70)); PRADA = ORD[_i[0]][1]; _i[0] += 1; fr(['*UD*'], 21.58, y=640, cap=(76, 230)); fr(['OG INVESTER LIGESOM', '*BAGGER*'], 22.34, cap=(76, 270), y=300)
fr(['RAMMER EN', '*MIL*'], 23.20, cap=(76, 340), y=280); fr(['HELE HOLDET', '*SWAGGER*'], 24.08, 1, cap=(76, 270), y=236); fr(['UD I', '*GÅRDEN*'], 24.86, 1, cap=(76, 300), y=250, f=NAVY, luft=96)
OPEN = ORD[_i[0]][1]; _i[0] += 1; fr(['*BINJADA*'], 25.70, y=300, cap=(76, 230))
fr(["NU VIL'", '*KALD* PÅ MIG'], 27.54, cap=(76, 210), y=270, luft=84); fr(["LIG' *ALT* PÅ MIG"], 28.52, cap=(76, 170), y=300)
fr(['SNAK PROBLEMER', 'FINDER EN', '*VEJ*'], 30.0, cap=(76, 330), y=262); fr(["PRØV KOM' TIL", '*TOP*'], 30.86, cap=(76, 330), y=262, f=NAVY); fr(['OG DE', '*UDEN*'], 31.8, cap=(76, 300), y=262)
fr(["DU SKAL IK' SE", '*MIG*'], 32.96, 1, cap=(76, 330), y=250)
fr(['F¤CK OGSÅ', '*DEM* *ALLE*'], 34.75, cap=(76, 270)); fr(['F¤CK OGSÅ', '*TELEFONOPKALD*'], 35.60, cap=(76, 230))
fr(['TELEFONEN HELE TIDEN', '*TÆNDT*'], 36.80, cap=(76, 300), y=250); fr(['HAR LIDT', '*TRAVLT*'], 37.62, cap=(76, 290), y=250)
fr(["PRØVER AT BLI'", '*KENDT*'], 38.62, cap=(76, 290), y=280); fr(['BROR'], 38.62, y=694, cap=(76, 70)); fr(["DU IK'", '*DEM*'], 39.40, cap=(76, 330), y=250, f=NAVY)
fr(['SNAK OM AT VÆRE', '*UNDERVURDERET*'], 41.34, cap=(76, 230), y=262); fr(['SNAK OM AT VÆRE HAM FRA', '*KVARTERET*'], 43.22, cap=(66, 250), y=280)
fr(["IK' DØM FOLK", "DER IK' ER"], 44.02, y=280, cap=(90, 90)); fr(['*NOMINERET*'], 44.62, 1, y=500, cap=(76, 240))
fr(['*CHAMPAGNE*', 'OP I VEJRET'], 45.32, y=280, cap=(80, 220)); fr(['BARE HÆLD I', '*BÆGERET*'], 46.92, y=280, cap=(76, 240))
fr(['INDE PÅ DEN', '*KLUB*'], 47.98, cap=(76, 330), y=250); fr(['*UNDERVURDERET*'], 48.42, y=250, cap=(76, 230))
fr(['*GIZ*', 'INVITERER'], 49.52, 1, cap=(90, 320), y=236); fr(["IK' VENTER", '*OUTSIDE*'], 50.29, cap=(76, 270), y=280)
fr(['SOM VEJRET ALTID'], 51.10, y=300, cap=(120, 120)); fr(['*OFFSIDE*'], 51.52, y=300, cap=(76, 270)); fr(["SOM BOLDEN IK'", '*OBSERVERET*'], 53.02, y=280, cap=(76, 230))
assert _i[0] == len(ORD), (_i[0], len(ORD))
# ---------- scenerne: f(t = sekunder inde i scenen, v = sekunder i videoen) -> (billede, maske af personen eller None)
tegn_over = {}
def over(navn): return lambda f: tegn_over.__setitem__(navn, f)
def _spot(w, z):
    j = min(max(int(w * 30 + .01), 0), _antal('spot') - 1) + 1; f = f'{HER}/pl/spot/{j:04d}'; I, m = _jpg(f + '.jpg'), _png(f + '_m.png'); s = 1.42 * z; return hoej(I, m, s, .5, H + 6 - I.shape[0] * s)
def s_spot(t, v): I, m = _spot(1.70 + v, 1 + .02 * puls(v) + .02 * v); return grad(I, .0, .80, 1.05), m
def s_scene(t, v): return moerk(grad(kl('scene', t, z=1.04 + .05 * puls(v)), .02, 1.05, 1.15, bevar=.55), .72, 250, 1050), None
@over('s_scene')
def _(c, t, v):
    k = tilbage((v - 2.50) / .16, 1.2) if v > 2.50 else 0
    if k > 0: O = s_ged(0., 2.93)[0]; rude(c, O, 540, 1010, 560 * k, 760 * k); ot(c, 'NÆSTE', 268, 598, 48, GUL) if k > .8 else 0
def s_ged(t, v):
    I, m = _foto('ged'); I, m = hoej(I, m, 2.36 * (1 + .03 * t + .02 * puls(v)), .492, 415); return moerk(grad(I, .22, 1.02, 1.55), .35, 200, 900), m
@over('s_ged')
def _(c, t, v):
    k = ss(4.12, 4.18, v)
    if k > 0: b = 300 + 60 * (1 - ud((v - 4.16) / .15)); c.drawRect(R(540 - 420, 1176, 540 + 420, 1386), P(GUL, .0)); ikon(c, 'play', 540, 1010, 110 * (1 + .25 * (1 - ud((v - 4.16) / .15))), GUL, k)
def s_kaktus(t, v): return moerk(grad(kl('kaktus', t * 1.1, z=1.04 + .03 * puls(v) + .04 * t), .02, .92, 1.15), .55, 200, 1000), None
@over('s_kaktus')
def _(c, t, v):
    if v < 4.72: return
    k = ud((v - 4.72) / .14); i = 0 if v < 4.94 else 1 if v < 5.03 else 2; c.save(); c.translate(-60 * (1 - k), 0); c.drawRect(R(0, 850, 700, 1330), P(NAVY, .80 * k)); menu(c, ['DANSK', 'ENGLISH', 'ESPAÑOL'], i, 100, 1010, 78, k, 118, 'SPROG', 470); c.restore()
def _ned(n, t, x, z, ned):
    """et klip rykket ned, så hovedet er under teksten"""
    j = min(max(int(t * 30 + .01), 0), _antal(n) - 1) + 1; f = f'{HER}/pl/{n}/{j:04d}'; I, m = _jpg(f + '.jpg'), _png(f + '_m.png'); s = 1920 / I.shape[0] * z; b = 540 / s / I.shape[1]; return hoej(I, m, s, min(max(x, b), 1 - b), ned)
def s_cowboy(t, v): I, m = _ned('cowboy', t, .5, 1.02 + .02 * puls(v) + .03 * t, 330); return grad(I, .02, .72, .95), m
def s_spol(t, v): q = ud(t / .60); w = 6.0 - q * 5.6; O = s_cowboy(1., 6.) if w > 5.5 else s_kaktus(w - 4.42, w) if w > 4.42 else s_ged(w - 2.9, w) if w > 2.4 else s_spot(0, max(w, 0)); return spol(O[0], v, 1.), None
@over('s_spol')
def _(c, t, v): osd(c, 'rew', '×8  TILBAGE', 90, 1330, st=60, f=GUL)
def s_spejl(t, v): I, m = _ned('spejl', t, .5, 1.02 + .02 * puls(v), 400); return grad(I, .03, .82, .95), m
def s_folk(t, v): return moerk(grad(kl('folk', t, z=1.03 + .03 * puls(v)), .02, .88, 1.05), .55, 200, 1000), None
def s_fjern(t, v): I = kl('fjern1', t, z=1.02 + .03 * puls(v)) if v < 9.32 else kl('fjern2', t - .35, z=1.06 + .03 * puls(v)); return moerk(grad(I, .04, .78, 1.0), .5, 200, 1000), None
@over('s_fjern')
def _(c, t, v):
    if v > 8.95: forbudt(c, 540, 1120, 170, (v - 8.95) / .14); ot(c, 'HANDLING IKKE MULIG', 540, 1400, 54, just='m') if v > 9.05 else 0
def s_mik(t, v): return grad(kl('mik', t, .5, z=1.03 + .04 * puls(v)), .0, .62, .9), None
def s_vinge(t, v): return moerk(grad(kl('vinge', t, z=1.03 + .02 * puls(v) + .05 * t), .34, .90, 1.25), .45, 200, 1000), None
def s_palme(t, v): k = .55 + .45 * ss(11.80, 12.02, v); return moerk(grad(kl('palme', t, z=1.02 + .02 * puls(v) + .03 * t), .02, .86, 1., bevar=.85, lys=k), .3, 100, 900), None
@over('s_palme')
def _(c, t, v):
    if v < 12.62: lydbjaelke(c, .25 + .75 * ss(11.78, 12.05, v), 1320, 1 - ss(12.5, 12.62, v), 'LYSSTYRKE')
def s_amp(t, v): b = np.exp(-max(v - 13.57, 0) * 6) * (v > 13.57); return moerk(grad(fo('amp2', .62, .52, 1.10 + .10 * ud(t / 1.) + .05 * puls(v), dx=16 * b * np.sin(v * 90), dy=12 * b * np.cos(v * 77), rot=-8 * ud(t / 1.)), .04, .95, 1.1), .62, 200, 1050), None
def s_studie(t, v): I, m = _ned('studie', t, .52, 1.0 + .02 * puls(v), 560); return grad(I, .02, .80, 1.05), m
@over('s_studie')
def _(c, t, v): k = .16 if v < 14.86 else .16 + .84 * ud((v - 14.86) / .2); lydbjaelke(c, k)
@lru_cache(3)
def _mand(j):
    """manden klippet fri af den grønne baggrund og sat i et mørkt studie"""
    q = 1920 / 1080 * 1.02; I = hoej(_jpg(f'{HER}/pl/mand/{min(j, _antal("mand") - 1) + 1:04d}.jpg'), None, q, .5, 500)[0].astype(f32) / 255; g = np.clip((I[..., 1] - np.maximum(I[..., 0], I[..., 2]) - .06) * 5, 0, 1); a = 1 - cv2.GaussianBlur(cv2.erode(1 - g, np.ones((3, 3))) * -1 + 1, (0, 0), 1.2); I[..., 1] = np.minimum(I[..., 1], np.maximum(I[..., 0], I[..., 2])); return grad(I, .0, .80, .85), a
@lru_cache(None)
def _studie():
    v, u = np.mgrid[0:H, 0:W].astype(f32); r = np.hypot((u - 560) / 900, (v - 820) / 1150); return LUT[(np.clip(.44 * np.exp(-(r / .52) ** 2) + .035, 0, 1) * 1023).astype(int)]
ZT = [(15.17, 1.0), (15.33, 1.28), (15.53, 1.62), (16.14, 1.0)]
def s_naerm(t, v):
    z = 1.
    for a, b in ZT: z = b if v >= a else z
    O, m = _mand(int(t * 30)); B = _studie() * (1 - m[..., None]) + O * m[..., None]; z *= 1 + .02 * puls(v); return flyt(B, 0, 0, 0, z, (540, 560)), flyt(m, 0, 0, 0, z, (540, 560), cv2.BORDER_CONSTANT)
@over('s_naerm')
def _(c, t, v):
    z = 1 if v < 15.33 else 2 if v < 15.53 else 4
    if v < 15.94: ot(c, 'ZOOM ×%d' % z, 90, 1390, 60, GUL); q = 1 / (1 + .28 * (z > 1)); c.drawRect(R(130, 640, 950, 1300), P(GUL, .9, 5.)) if fase(v) < .5 else 0
    elif v < 16.95: forbudt(c, 540, 1130, 190, (v - 15.94) / .14); ot(c, 'HANDLING IKKE MULIG', 540, 1430, 54, just='m')
def s_beat(t, v):
    """manden falder fra hinanden i klodser, og klodserne bliver til søjlerne i beatet"""
    G = 54; O, m = _mand(int((v - 15.17) * 30)); B = _studie().copy(); nx, ny = W // G, H // G; cy, cx = np.mgrid[0:ny, 0:nx]; mm = cv2.resize(m, (nx, ny), interpolation=cv2.INTER_AREA); col = cv2.resize(O, (nx, ny), interpolation=cv2.INTER_AREA); r = np.random.default_rng(4); d = r.random((ny, nx)) * .34 + .28 * (1 - cy / ny)
    T0 = 17.31; k0 = ss(17.0, 17.31, v)
    if v < T0: M = mosaik(O, 1 + k0 * 30); mk = mosaik(m, 1 + k0 * 30)[..., None]; return B * (1 - mk) + M * mk, None
    ii = np.argwhere(mm > .45); ii = ii[np.lexsort((-ii[:, 0], ii[:, 1]))]; n = np.zeros(nx, int); S = flade(lambda c: None)
    H_ = np.array([.35 + .65 * abs(np.sin(i * 1.7 + 3 * np.floor(v / BT * 2))) * (0.45 + .55 * puls(v, 3.5)) for i in range(nx)])
    def g(c):
        ko = np.argsort(r.random(len(ii)))
        for j, q in enumerate(ko):
            y, x = ii[q]; t0 = T0 + d[y, x]; k = float(ss(t0, t0 + .34, v)); tx = j % nx; lag = j // nx; yy = 1480 - (lag + 1) * G; syn = 1. if k < 1 or lag < 1 + H_[tx] * 11 else max(0., .10 if lag < 12 else 0.)
            X = x * G * (1 - k) + tx * G * k; Y = y * G * (1 - k) + yy * k - 260 * np.sin(np.pi * k) * r.uniform(.3, 1.); f = col[y, x]; kf = float(ss(.75, 1., k)); f = f * (1 - kf) + kf * np.array(CREME if lag < 6 else GUL if lag < 9 else ROED, f32) / 255
            c.drawRect(R(X + 2, Y + 2, X + G - 2, Y + G - 2), P(tuple(f * 255), syn))
    return oven(B, flade(g)[..., :4]), None
def s_stjerne(t, v): return grad(kl('stjerne', t, z=1.03 + .05 * t + .03 * puls(v)), .10, .62, 1.25), None
@over('s_stjerne')
def _(c, t, v): stjerner(c, 5 * np.clip((v - 18.42) / .42, 0, 1), y=1060, r=62)
def s_glas(t, v): return moerk(grad(kl('glas', t, .52, z=1.03 + .03 * puls(v)), .02, .90, 1.05, bevar=.95), .6, 200, 1000), None
@over('s_glas')
def _(c, t, v):
    k = ud((v - 19.08) / .2); y60, y40 = 1092, 1262
    c.drawLine(120, 1165, 120 + 840 * k, 1165, P(CREME, .95, 6.)); txt(c, '60 %', 540, 1090, 150, NAVY, 'anton', k); txt(c, '40 %', 540, 1318, 120, CREME, 'anton', k)
def s_oeje(t, v): z = 1.02 if v < 20.08 else 1.30 if v < 20.29 else 1.62; return moerk(grad(kl('oeje', t + .35, .56, .55, z=z + .04 * puls(v)), .04, .95, 1.15), .45, 200, 900), None
@over('s_oeje')
def _(c, t, v): z = 1 if v < 20.08 else 2 if v < 20.29 else 4; ot(c, 'ZOOM ×%d' % z, 90, 1390, 60, GUL)
def s_sko(t, v): return moerk(grad(fo('sko', .56, .74, 1.42 - .10 * ud(t / .6) + .02 * puls(v), rot=3 - 5 * t), .02, .92, 1.1), .5, 200, 1100), None
@over('s_sko')
def _(c, t, v):
    k = np.clip((v - PRADA + .03) / .1, 0, 1)
    if k > 0: im = maerker.logobillede('prada', farve='#f6ecd4', px=1400); saet(c, im, 540, 470, 1010 * (1 + .10 * (1 - ud(k))), a=k)
KURS = np.cumsum(np.random.default_rng(12).normal(.16, 1., 70)); KURS = (KURS - KURS.min()) / (KURS.max() - KURS.min()); KURS = KURS * .5 + np.linspace(0, 1, 70) ** 1.5 * .5
def s_boers(t, v): return moerk(grad(kl('boers', t, .5, z=1.05 + .03 * puls(v)), .03, .80, .95), .55, 200, 900), None
@over('s_boers')
def _(c, t, v):
    k = float(np.clip((v - 21.46) / .72, 0.02, 1)); n = max(int(k * 69), 2); p = [(90 + i * 900 / 69, 1360 - 420 * KURS[i]) for i in range(n)]; c.drawPath(sti(p, False), P((6, 9, 20), .8, 22.)); c.drawPath(sti(p, False), P(GUL, 1., 11.)); c.drawCircle(*p[-1], 17, P(GUL)); ot(c, '+%d,%02d %%' % (int(60 * k), int(40 * k)), 90, 1460, 84, GUL, k=16.)
def s_mil(t, v):
    B = np.repeat(np.repeat(LUT[(np.clip(np.linspace(.24, .03, H), 0, 1) * 1023).astype(int)][:, None], W, 1), 1, 1).copy(); T = v - 22.33
    for lag in ('bag', 'foran'): q = flade(lambda c: seddel.regn(c, T * 1.25 + 1.1, 52, 4., 3, lag, bredde_=(260, 760), fart=1.2)); a = q[..., 3:]; g = grad(np.clip(q[..., :3] / np.maximum(a, 1e-3), 0, 1), .05, .9, 1.05, bevar=.9); B = B * (1 - a) + g * a
    return moerk(B, .5, 150, 900), None
@over('s_mil')
def _(c, t, v): n = int(1e6 * ud((v - 22.40) / .5)); txt(c, f'{n:,}'.replace(',', '.') + ' KR.', 540, 1390, 130, n='barlow-condensed-800', p=P((6, 9, 20), .9, 14.)); txt(c, f'{n:,}'.replace(',', '.') + ' KR.', 540, 1390, 130, CREME, 'barlow-condensed-800')
def s_hold(t, v): I, m = _foto('bane'); I, m = hoej(I, m, .96 * (1 + .06 * ud(t / .9) + .03 * puls(v)), .425, 390); O = grad(I, .02, .90, 1.05, bevar=.75); e = (1 - cv2.erode(cv2.GaussianBlur(m, (0, 0), 7), np.ones((9, 9)))) * (m > .02) * (1 - ss(820, 1000, np.arange(H, dtype=f32)))[:, None]; O = O * (1 - .85 * np.clip(e * 1.6, 0, 1)[..., None]); B = sloer(grad(I, .02, .90, 1.05), 9) * .40; return B * (1 - m[..., None]) + O * m[..., None], m
def s_gaard(t, v):
    I = fo('blokke', .5, .52, 1.08 + .10 * t + .02 * puls(v)); y = I.min(2).astype(f32) / 255; m = cv2.GaussianBlur(1 - ss(.80, .92, y), (0, 0), 1.); vv = np.arange(H)[:, None]; m = np.maximum(m * (vv > 560), (vv > 1050) * 1.); return grad(I, .05, .97, 1.35), m.astype(f32)
def s_open(t, v):
    f = v - OPEN + .034; k = 0.10 if f < 0 else 1. if f > .16 else (.9 if f < .05 else .35 if f < .09 else .95); h, w = 1601, 2400; I = _foto('open')[0]; M = _M(w, h, .497, .52, (1080 / 2300) / max(W / w, H / h) * (1.0 + .03 * puls(v)), 0, 60); O = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT_101).astype(f32) / 255; y = O.max(2) * .75 + O.mean(2) * .25
    vv = np.arange(H, dtype=f32)[:, None]; y = y * (1 - ss(260, 520, np.abs(vv - 1020))); q = np.clip((y - .30) / .7, 0, 1) ** 1.6 * k; r = O[..., 0] / (O[..., 2] + .05); m = (ss(.7, 1.15, r) * (1 - ss(200, 330, np.abs(vv - 1020))))[..., None]; kold = LUT[(np.clip(q + .02, 0, 1) * 1023).astype(int)]; g = q[..., None]; varm = np.clip(np.array(ROED, f32) / 255 * g * 1.35 + np.clip(g - .55, 0, 1) * 1.5 * np.array([.4, .7, .6], f32), 0, 1); B = kold * (1 - m) + np.maximum(varm, kold * .25) * m; return np.clip(B + sloer(B, 40, 8) * .55 * k, 0, 1), None
def s_pause(t, v): B = _studie() * .42; return B.copy(), None
@over('s_pause')
def _(c, t, v): osd(c, 'pause', 'PAUSESKÆRM', 90, 1400, .85, st=54)
def s_mobil1(t, v): return moerk(grad(kl('mobil1', t, .5, z=1.03 + .03 * puls(v)), .02, .80, 1.05), .6, 200, 1000), None
def s_mobil2(t, v): return moerk(grad(kl('mobil2', t, z=1.03 + .03 * puls(v)), .02, .75, 1.), .6, 200, 900), None
@lru_cache(None)
def _lille(n): return cv2.resize({'folk': lambda: s_folk(.3, 8.2), 'boers': lambda: s_boers(.3, 21.5), 'mik': lambda: s_mik(.3, 10.1), 'glas': lambda: s_glas(.3, 19.2), 'oeje': lambda: s_oeje(.6, 20.0), 'palme': lambda: s_palme(.5, 12.1), 'scene': lambda: s_scene(.3, 1.8), 'ged': lambda: s_ged(.5, 3.5), 'cowboy': lambda: s_cowboy(.4, 6.), 'kaktus': lambda: s_kaktus(.4, 4.8), 'spejl': lambda: s_spejl(.5, 7.6), 'spot': lambda: s_spot(0, .5), 'vinge': lambda: s_vinge(.4, 11.), 'hold': lambda: s_hold(.4, 23.6), 'stjerne': lambda: s_stjerne(.4, 18.5), 'amp': lambda: s_amp(.5, 13.5), 'klub': lambda: s_klub(.2, 47.2), 'studie': lambda: s_studie(.4, 14.5), 'hammer': lambda: s_hammer(.2, 43.3), 'kamera': lambda: s_kamera(.3, 37.9), 'nat': lambda: s_nat(.4, 50.), 'pokal': lambda: s_pokal(.3, 44.4)}[n]()[0], (540, 960), interpolation=cv2.INTER_AREA)
STAK = [(27.56, 'folk', 330, 930, -7), (27.70, 'boers', 740, 1010, 6), (27.84, 'kamera', 420, 1170, 4), (27.98, 'glas', 700, 860, -4), (28.14, 'oeje', 540, 1050, -2)]
@over('s_mobil2')
def _(c, t, v):
    for a, n, x, y, r in STAK:
        k = (v - a + .034) / .12
        if k > 0: rude(c, _lille(n), x, y - 500 * (1 - ud(k)), 430, 540, r * min(k, 1), min(1, k * 3))
def s_vej(t, v): return moerk(grad(kl('vej', t, z=1.04 + .10 * t + .02 * puls(v)), .03, .50, 1.1, bevar=.8), .45, 200, 1000), None
def s_klatre(t, v): return grad(fo('klatre', .515, .52, 1.62 - .34 * ud(t / .95) + .02 * puls(v), rot=0), .02, .92, 1.0, bevar=.9), None
def s_kryds(t, v): return moerk(grad(kl('kryds', t * 1.2, z=1.03 + .02 * puls(v) + .03 * t), .04, .86, 1.15, bevar=.6), .72, 300, 1000), None
def s_haette(t, v):
    I, m = _foto('haette'); I, m = hoej(I, m, 1.46 * (1 + .03 * t + .02 * puls(v)), .56, 240); O = grad(I, .03, .80, 1.05, bevar=.0); B = O * .45; k = ss(32.05, 32.18, v); G = mosaik(O, 1 + int(48 * k)); mk = mosaik(m, 1 + int(48 * k)); A = mk if k > 0 else m; B = B * (1 - A[..., None]) + G * A[..., None]; return B, A
def _dem(i, t, v): return [lambda: s_folk(.1 + t, v), lambda: s_kamera(.1 + t, v), lambda: s_scene(.1 + t, 1.9), lambda: s_hold(.2 + t, v)][i]()[0]
DEM = [33.62, 33.88, 34.16, 34.38]
def s_dem(t, v):
    i = sum(v >= a for a in DEM) - 1; k = (v - DEM[i]) / .13; O = moerk(_dem(i, v - DEM[i], v), .4, 200, 900); return (skub(moerk(_dem(i - 1, .2, v), .4, 200, 900), O, k) if k < 1 and i > 0 else O), None
@over('s_dem')
def _(c, t, v): osd(c, 'naeste', 'NÆSTE', 90, 1390, st=60, f=GUL)
def s_afvis(t, v): return moerk(grad(kl('mobil3', t, z=1.04 + .03 * puls(v)), .05, .98, 1.5), .35, 200, 900), None
@over('s_afvis')
def _(c, t, v):
    k = ud(t / .12); tr = np.exp(-((v - 35.07) / .06) ** 2); r = 118 * (1 - .14 * tr); c.save(); c.translate(540, 1240 + 200 * (1 - k)); c.drawCircle(0, 12, r, P((0, 0, 0), .5, sloer=18)); c.drawCircle(0, 0, r, P(ROED)); v > 35.07 and c.drawCircle(0, 0, r + 220 * (v - 35.07), P(ROED, max(0, 1 - (v - 35.07) / .4), 10.)); c.drawArc(R(-74, -34, 74, 74), 205, 130, False, P(CREME, 1., 30.)); [(c.save(), c.translate(u * 60, 8), c.rotate(u * 16), c.drawRRect(RR(-24, -14, 24, 30, 9), P(CREME)), c.restore()) for u in (-1, 1)]; c.restore()
def s_seng(t, v): w = t if v < 36.80 else 1.2 + (v - 36.80) * 1.4; I, m = _ned('seng', w, .5, 1.03 + .02 * puls(v), 330); k = .50 + .50 * ss(36.36, 36.42, v); O = grad(I, .03, .84, 1.1, lys=k); O = moerk(O, .55, 250, 800); return (spol(O, v, .6) if 36.80 <= v < 37.05 else O), None
@over('s_seng')
def _(c, t, v):
    if v >= 36.80: osd(c, 'ff', '×8', 90, 1400, st=62, f=GUL)
def s_kamera(t, v): b = sum(np.exp(-(v - a) / .07) * (v >= a) for a in (38.09,)); return np.clip(moerk(grad(kl('kamera', t, z=1.03 + .03 * puls(v)), .02, .75, 1.0, bevar=.5), .5, 200, 1000) + .55 * b * np.array([1, .97, .9], f32), 0, 1), None
@over('s_kamera')
def _(c, t, v):
    if v < 37.6: return
    if fase(v) < .5: c.drawCircle(120, 1376, 26, P(ROED))
    ot(c, 'REC', 166, 1396, 60)
def s_alene(t, v): return grad(kl('alene', t, .44, .30, z=1.42 - .30 * ud(t / .7) + .02 * puls(v)), .04, .97, 1.2), None
GIT = ['folk', 'ged', 'mik', 'kaktus', 'studie', 'palme', 'stjerne', 'glas', 'oeje', 'cowboy', 'hold', 'vinge']
def s_gitter(t, v): B = _studie() * .5; return B.copy(), None
@over('s_gitter')
def _(c, t, v):
    ot(c, 'KAPITELVALG', 100, 250, 60, CREME); m = min(int(t / (BT / 4)) , 5); rute = [0, 1, 4, 5, 8, 7]; m = rute[m]
    for i, n in enumerate(GIT): x, y = 210 + (i % 3) * 330, 480 + (i // 3) * 310; rude(c, _lille(n), x, y, 290, 250, ramme=10 if i == m else 0, f=GUL, skygge=.5); ot(c, '%02d' % (i + 1), x - 134, y + 112, 40, GUL if i == m else CREME)
@lru_cache(None)
def _cover():
    """DVD-æsken: filmens egen forside"""
    B, m = s_spot(0, .55); def_ = til_skia(ud8(B)); person = til_skia(np.dstack([B * m[..., None], m]) * 255., True)
    def g(c):
        c.drawRRect(RR(0, 0, 780, 1080, 26), P((10, 11, 14))); c.save(); c.clipRect(R(34, 22, 764, 1058)); c.drawImageRect(def_, R(0, 0, 1080, 1920), R(34, -60, 764, 1238), MIP); txt(c, 'UNDERVURDERET', 399, 300, 168, CREME, 'anton', p=None) if 0 else None
        st = 700 / bred('UNDERVURDERET', 100) * 100; txt(c, 'UNDERVURDERET', 399, 330, st, CREME); c.drawImageRect(person, R(0, 0, 1080, 1920), R(34, -60, 764, 1238), MIP); txt(c, 'WILLEV', 399, 96, 62, CREME, 'barlow-condensed-800', sp=16); txt(c, 'FILMEN INGEN HAR LEJET', 399, 1000, 38, CREME, 'barlow-condensed-600', .9, sp=4); im = _dvd(2); saet(c, im, 690, 1010, 100, a=.9); c.restore()
        c.drawRect(R(0, 0, 30, 1080), P((26, 28, 34))); c.drawRect(R(30, 0, 34, 1080), P((70, 74, 86))); q = skia.Paint(AntiAlias=True, Shader=lin_((120, 0), (700, 700), [(255, 255, 255, 0), (255, 255, 255, .20), (255, 255, 255, .02), (255, 255, 255, .13), (255, 255, 255, 0)], [0, .32, .36, .60, .66])); c.drawRect(R(34, 0, 780, 1080), q)
    return flade(g, 780, 1080)
def _maerkat(c, x, y, r, rot, a1, a2, f=GUL):
    p = [(x + (r if i % 2 else r * .88) * np.cos(i * np.pi / 18), y + (r if i % 2 else r * .88) * np.sin(i * np.pi / 18)) for i in range(36)]; c.drawPath(sti([(u + 6, w + 14) for u, w in p]), P((0, 0, 0), .5, sloer=12)); c.drawPath(sti(p), P(f)); c.save(); c.translate(x, y); c.rotate(rot); txt(c, a1, 0, 0 - r * .42, r * .32, (20, 20, 24), 'barlow-condensed-800'); txt(c, a2, 0, r * .46, r * .80, (20, 20, 24)); c.restore()
def _aeske(O, x, y, s, rx, ry, rz, foer=None):
    """æsken i perspektiv med skygge"""
    C = _cover(); w, h = 780, 1080; a, b, g = np.radians([rx, ry, rz]); X = np.array([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], float) * s; Rm = np.array([[np.cos(g), -np.sin(g), 0], [np.sin(g), np.cos(g), 0], [0, 0, 1]]) @ np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]]) @ np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]); X = X @ Rm.T; p = X[:, :2] * (2600 / (2600 + X[:, 2:])) + (x, y)
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), p.astype(f32)); q = cv2.warpPerspective(C, M, (W, H), flags=cv2.INTER_AREA); sk = sloer(flyt(q[..., 3], 20, 60, 0, 1.03, (x, y), cv2.BORDER_CONSTANT), 34, 8)[..., None]; return oven(O * (1 - .75 * sk), q)
def s_cover(t, v):
    B = grad(fo('dvdhylde', .5, .5, 1.25 + .05 * t), .02, .85, 1.1) * .42; k = ud(t / .30); s = .90 * (1.45 - .45 * k) + .02 * puls(v); d = np.exp(-max(v - 40.59, 0) * 7) * (v > 40.59); return _aeske(moerk(B, .5), 540, 1075 + 26 * d, s * (1 - .03 * d), 6, -26 + 40 * ud(t / 1.4) + 4 * np.sin(v * 2), -4), None
@over('s_cover')
def _(c, t, v):
    k = (v - 40.59 + .034) / .12
    if k > 0: z = 1 + .8 * (1 - ud(k)); _maerkat(c, 860, 1200, 158 * z, -12, 'TILBUD', '10,-')
    if v > 40.9: stjerner(c, float(np.clip((v - 41.0) / .12, 0, 1)), 540, 968, 38)
def s_kvarter(t, v): return moerk(grad(fo('gyde', .47, .55, 1.10 + .09 * t + .02 * puls(v)), .0, .62, .85, bevar=.95), .5, 200, 1000), None
@over('s_kvarter')
def _(c, t, v):
    s = int(np.interp(v, [41.33, 42.35], [887, 900])) if v < 42.35 else 900; ikon(c, 'play', 300, 1300, 44, GUL if s >= 900 else CREME); ot(c, '00:%02d:%02d' % (s // 60, s % 60), 370, 1332, 96, k=20., f= GUL if s >= 900 else CREME)
def s_hammer(t, v): b = np.exp(-max(v - 43.44, 0) * 8) * (v > 43.42); return moerk(grad(fo('hammer', .60, .52, 1.12 + .16 * b + .02 * puls(v), dy=30 * b * np.sin(v * 80), rot=-7 * (1 - ss(43.30, 43.44, v))), .02, .62, .95), .45, 200, 1000), None
@over('s_hammer')
def _(c, t, v): v > 43.24 and forbudt(c, 540, 1180, 250, (v - 43.24) / .14)
def s_pokal(t, v): I, m = fo('pokal', .520, .88, 2.95 - .3 * ud(t / .6) + .04 * puls(v), dy=365 + 160 * (1 - ud(t / .25)), maske=True, fast=False); O = grad(I, .02, 1.0, 1.1, bevar=1.); B = _studie() * 1.; return B * (1 - m[..., None]) + O * m[..., None], m
def s_prop(t, v): return moerk(grad(kl('prop', t + .36, .5, .80, z=1.36 + .03 * puls(v), dy=0), .02, .85, 1.05, bevar=.75), .6, 200, 950), None
def s_skaenk(t, v): return moerk(grad(kl('skaenk', t, .5, .42, z=1.03 + .02 * puls(v)), .02, .92, 1.1, bevar=.8), .55, 200, 950), None
def s_klub(t, v): n = 'klub2' if v < 47.54 else 'klub'; return moerk(grad(fo(n, .56 if n == 'klub2' else .5, .5, 1.04 + .08 * puls(v, 6) + .05 * t), .0, .66, .85, bevar=.35), .5, 200, 950), None
@over('s_klub')
def _(c, t, v): v > 47.96 and stjerner(c, 1 + 4 * np.clip((v - 47.98) / .3, 0, 1), y=700, r=66)
def s_dj(t, v): I, m = _foto('dj'); I, m = hoej(I, m, 1.22 * (1 + .04 * t + .03 * puls(v)), .66, 400); y = I.max(2).astype(f32) / 255; O = grad(np.repeat(y[..., None], 3, 2), .06, .95, 1.1, bevar=0); return moerk(O, .45, 250, 1000), m
def s_nat(t, v): return moerk(grad(kl('nat', t * 1.8, .45, z=1.03 + .02 * puls(v) + .03 * t), .02, .80, .95, bevar=.85), .55, 200, 950), None
def s_lyn(t, v):
    a = np.exp(-max(v - 50.51, 0) / .22) * (v > 50.49); b = np.exp(-max(v - 50.93, 0) / .30) * (v > 50.91); I = fo('lyn2', .60, .5, 1.05) if v < 50.91 else fo('lyn', .52, .5, 1.05); return moerk(grad(I, .06, .62, 1.0, lys=.16 + 1.0 * max(a, b)), .35, 200, 900), None
def s_bold(t, v): return moerk(grad(kl('bold', min(t, .16) + .06, .5, z=1.05 + .10 * ud(t / .3)), .03, .80, 1.), .55, 200, 950), None
@over('s_bold')
def _(c, t, v):
    k = ud((v - 51.17) / .1)
    if v < 51.14: return
    c.drawPath(sti([(560, 1120), (580, 1120), (1000, 1920), (930, 1920)]), P(ROED, .85 * k)); c.drawPath(sti([(470, 1120), (486, 1120), (700, 1920), (640, 1920)]), P(GUL, .85 * k)); osd(c, 'pause', 'VAR-TJEK', 90, 1390, k, st=60)
    c.save(); c.translate(820, 1060); c.rotate(-18 + 10 * np.sin(v * 22)); c.drawRect(R(-7, -190, 7, 180), P(CREME, k)); q = [(7, -190), (90, -200 + 10 * np.sin(v * 25)), (210, -180), (210, -40), (90, -54 + 10 * np.sin(v * 25)), (7, -40)]; c.drawPath(blod(q), P(ROED, k)); c.restore()
def s_tric(t, v): return moerk(grad(kl('tric', t, z=1.02 + .02 * puls(v)), .04, .84, 1.05), .6, 200, 950), None
@over('s_tric')
def _(c, t, v):
    r = np.random.default_rng(int((v - 51.5) / (BT / 2)) + 5); x, y = r.uniform(300, 780), r.uniform(900, 1260); b = 120
    if v < 52.34:
        for sx in (-1, 1):
            for sy in (-1, 1): c.drawPath(sti([(x + sx * b, y + sy * (b - 60)), (x + sx * b, y + sy * b), (x + sx * (b - 60), y + sy * b)], False), P(GUL, 1., 9.))
        ot(c, 'SØGER BOLDEN …', 90, 1400, 64, GUL, k=12.)
    else: ot(c, 'BOLD: IKKE FUNDET', 540, 1400, 84, GUL, just='m', k=16.)
T_END = 52.965
def s_slut(t, v): I, m = _spot(1.70 + v - N / 30, 1 + .02 * puls(v)); O = grad(I, .0, .80, 1.05); k = 1 - ss(54.40, 54.63, v); return O * (1 - .45 * k), None
@over('s_slut')
def _(c, t, v):
    k = 1 - ss(54.46, 54.62, v); i = 0 if v < 53.38 else 1 if v < 53.80 else 2
    L = [('LIKE', 'hvis den ramte'), ('FØLG', 'for mere'), ('SKRIV', 'hvad du synes')]
    for j, (a, b) in enumerate(L):
        y = 800 + j * 185; q = j == i
        if q: c.drawRect(R(96, y - 134, 1000, y + 36), P(GUL, k))
        else: pass
        f = NAVY if q else CREME
        if not q: txt(c, a, 262, y, 150, just='v', p=P((6, 9, 20), .8 * k, 12.))
        x, yy = 180, y - 56
        if j == 0: hjerte(c, x, yy, 38, P(ROED if not q else NAVY, k))
        elif j == 1: c.drawCircle(x, yy, 42, P(f, k, 9.)); c.drawLine(x - 20, yy, x + 20, yy, P(f, k, 9.)); c.drawLine(x, yy - 20, x, yy + 20, P(f, k, 9.))
        else: c.drawRRect(RR(x - 44, yy - 38, x + 44, yy + 24, 16), P(f, k, 9.)); c.drawPath(sti([(x - 16, yy + 24), (x - 20, yy + 48), (x + 8, yy + 24)], False), P(f, k, 9.)); [c.drawCircle(x + o, yy - 7, 5.5, P(f, k)) for o in (-20, 0, 20)]
        txt(c, a, 262, y, 150, f, a=k, just='v'); txt(c, b, 262 + bred(a, 150) + 26, y - 6, 48, f, 'inter-600', .95 * k, 'v')
# ---------- klippelisten: start, scene, overgang ind (navn, længde)
S = [(0., s_spot, None), (1.42, s_scene, ('zoom', .16)), (2.93, s_ged, ('rude', .20)), (4.42, s_kaktus, None), (5.50, s_cowboy, ('blokke', .20)), (6.62, s_spol, None), (7.22, s_spejl, None), (8.02, s_folk, ('skub', .16)), (8.84, s_fjern, None), (9.93, s_mik, ('sluk', .0)), (10.55, s_vinge, ('lodret', .18)), (11.57, s_palme, None), (13.06, s_amp, ('blokke', .18)), (14.07, s_studie, None),
     (15.17, s_naerm, ('mosaik', .20)), (17.00, s_beat, None), (18.15, s_stjerne, ('zoom', .18)), (18.99, s_glas, None), (19.79, s_oeje, ('iris', .22)), (20.65, s_sko, None), (21.42, s_boers, ('skub', .16)), (22.33, s_mil, None), (23.19, s_hold, ('spol', .16)), (24.06, s_gaard, None), (24.84, s_open, ('sluk', .0)), (25.62, s_pause, ('mosaik', .20)), (26.58, s_mobil1, None), (27.52, s_mobil2, ('skub', .16)), (28.50, s_vej, ('zoom', .18)), (29.96, s_klatre, None),
     (30.84, s_kryds, ('lodret', .18)), (31.80, s_haette, None), (33.62, s_dem, None), (34.73, s_afvis, None), (35.57, s_seng, ('blokke', .18)), (37.60, s_kamera, None), (38.60, s_alene, ('iris', .20)), (39.32, s_gitter, ('gitter', .14)), (39.86, s_cover, None), (41.33, s_kvarter, None), (43.20, s_hammer, ('skub', .16)), (43.99, s_pokal, None), (44.62, s_prop, None), (45.48, s_skaenk, None),
     (46.92, s_klub, ('blokke', .20)), (48.40, s_dj, None), (49.52, s_nat, ('iris', .20)), (50.27, s_lyn, None), (51.10, s_bold, None), (51.50, s_tric, ('skub', .14)), (T_END, s_slut, ('mosaik', .20))]
S = [(round(a * 30) / 30, f, o) for a, f, o in S]
def lag(i, v):
    """scene i med det, der er tegnet ovenpå"""
    a, f, _ = S[i]; O, m = f(v - a, v); return O, m, tegn_over.get(f.__name__)
def hel(i, v):
    O, m, g = lag(i, v); return oven(O, flade(lambda c: g(c, v - S[i][0], v))) if g else O
def billede(n):
    v = n / 30; i = max(j for j, q in enumerate(S) if q[0] <= v + 1e-6); a, f, o = S[i]; O, m, g = lag(i, v); t = v - a
    if o and o[1] and t < o[1]:                                                                        # overgangen ind i scenen
        k = (t + 1 / 30) / (o[1] + 1 / 30); A = hel(i - 1, a - 1 / 30); m = None; n_ = o[0]
        if n_ == 'skub': O = skub(A, O, k)
        elif n_ == 'lodret': O = np.transpose(skub(cv2.resize(np.transpose(A, (1, 0, 2)), (W, H)), cv2.resize(np.transpose(O, (1, 0, 2)), (W, H)), k), (1, 0, 2)); O = cv2.resize(O, (W, H))
        elif n_ == 'blokke': O = blokke(A, O, k * 1.1 - .05, i)
        elif n_ == 'mosaik': g_ = 90 * (1 - abs(2 * k - 1)) + 1; O = mosaik(A if k < .5 else O, g_)
        elif n_ == 'zoom': q = 1 + 1.6 * k * k; A = flyt(A, 0, 0, 0, q, (540, 850)); O = A if k < .55 else flyt(O, 0, 0, 0, 1 + .5 * (1 - k), (540, 850))
        elif n_ == 'spol': O = spol(A if k < .5 else O, v, 1.3)
        elif n_ == 'iris': r = 1250 * k ** 1.5; vv, uu = np.mgrid[0:H, 0:W].astype(f32); q = ss(r + 6, r - 6, np.hypot(uu - 540, vv - 900))[..., None] if 0 else (1 - ss(r - 8, r + 8, np.hypot(uu - 540, vv - 900)))[..., None]; O = A * (1 - q) + O * q
        elif n_ == 'gitter': q = 1 - (1 - 290 / 1080) * ud(k); X = flade(lambda c: rude(c, A, 540 + (210 - 540) * ud(k), 960 + (480 - 960) * ud(k), 1080 * q, 1920 * q if k < .5 else 250 + (1920 * q - 250) * (1 - k) * 2, ramme=8, f=GUL)); O = oven(O * k, X); g = None if k < .8 else g
        elif n_ == 'rude': kk = ud(k); X = flade(lambda c: rude(c, O, 540, 1010 + (960 - 1010) * kk, 560 + 520 * kk, 760 + 1160 * kk, ramme=8 * (1 - k))); O = oven(A, X)
    if f is s_haette and v > 33.10: O = sluk(O, (v - 33.10) / .42); m = None
    # teksten bagved personen, så personen, så resten
    q = flade(lambda c: [F.tegn(c, v, foer=lambda c, o_, st, nn, a_, y: F.sk and c.drawString(o_['s'], o_['x'] + 0, y + 6, skrift(st, nn), P((4, 7, 18), a_ * F.sk, sloer=16)), pop=.10) for F in TB])
    if q[..., 3].any(): U = O; O = oven(O, q); O = O if m is None else O * (1 - m[..., None]) + U * m[..., None]
    def oeverst(c):
        logo(c, v); g and g(c, t, v)
        [F.tegn(c, v, foer=lambda c, o_, st, nn, a_, y: F.sk and c.drawString(o_['s'], o_['x'], y + 6, skrift(st, nn), P((4, 7, 18), a_ * F.sk, sloer=16)), pop=.10) for F in TF]
        if 26.42 < v < 27.12: under(c, '(næsten!)', 1318, ss(26.42, 26.48, v) * (1 - ss(27.02, 27.12, v)))
        if v > 53.78:                                                                                 # den ramte!
            w = v - 53.79; [c.drawPath(stjernesti(130 + (90 + (760 if q % 2 else 520) * ud(w / .6)) * np.cos(b), 70 + (60 + (760 if q % 2 else 520) * ud(w / .6)) * np.sin(b), (64 if q % 2 else 40) * max(0, 1 - w / .8)), P(GUL)) for q, b in enumerate(np.linspace(-.1, 1.7, 13))] if w < .8 else 0
        note(c, v, 'POV: du venter på, at den\nrammer hjørnet', y=1230, til=3.55); vand(c, a=.30, kant=(9, 15, 34))
    q = flade(oeverst); O = oven(O, q); O = vig(O, .22); O = korn(O, n, .015); return ud8(O)[..., ::-1]
if __name__ == '__main__': koer(billede, N)

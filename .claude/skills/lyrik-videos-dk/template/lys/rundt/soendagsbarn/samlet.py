"""tidslinjen til "En omgang til": hver scene er en rund ting på samme sted, og skiftene ruller, vender, zoomer og hælder den ene over i den næste.
python3 samlet.py stills mappe t1 t2 ... | ark ud.jpg fra til antal | bid fra til mappe"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), ".."))
import sti, math, functools, numpy as np, cv2
from lys import *; from motor import *; import scener as S
BEAT = .5; TOTAL = 56.; N = 1680
SC = {'spejl': (S.spejl_bund, S.spejl_ting), 'ur': (S.ur_bund, S.ur_ting), 'par': (S.par_bund, S.par_ting), 'linse': (S.linse_bund, S.linse_ting), 'hat': (S.hat_bund, S.hat_ting), 'vaegt': (S.vaegt_bund, S.vaegt_ting), 'glas': (S.glas_bund, S.fyld_ting), 'ti': (S.ti_bund, S.ti_ting), 'nike': (S.nike_bund, S.nike_ting), 'abe': (S.nat_bund, S.abe_ting), 'kugle': (S.nat_bund, S.kugle_ting), 'lomme': (S.nat_bund, S.lomme_ting), 'faelg': (S.faelg_bund, S.faelg_ting), 'vaekke': (S.lagen_bund, S.vaekke_ting), 'skaal': (S.dug_bund, S.skaal_ting), 'prop': (S.dug_bund, S.prop_ting), 'moppe': (S.marmor_bund, S.moppe_ting), 'moet': (S.marmor_bund, S.moet_ting), 'plade': (S.plade_bund, S.plade_ting), 'buket': (S.buket_bund, S.buket_ting), 'nu': (S.nu_bund, S.nu_ting), 'flaske': (S.flaske_bund, S.flaske_ting), 'rose': (S.flaske_bund, S.rose_ting), 'doer': (S.doer_bund, S.doer_ting), 'pande': (S.pande_bund, S.pande_ting), 'brik': (S.brik_bund, S.brik_ting), 'robot': (S.robot_bund, S.robot_ting), 'jac': (S.jac_bund, S.jac_ting), 'gris': (S.gris_bund, S.gris_ting), 'ring': (S.ring_bund, S.ring_ting), 'treo': (S.treo_bund, S.treo_ting), 'slut': (S.slut_bund, S.slut_ting), 'gris2': (S.gris_bund, functools.partial(S.gris_ting, t0=52.13, hat=True)), 'ring2': (S.ring_bund, functools.partial(S.ring_ting, t0=53.59)), 'fin': (S.fin_bund, S.fin_ting)}
# (scene, starter, skiftets navn, skiftets længde). Skiftet slutter på starttiden + en rest, så tingen er der på ordet
PLAN = [('spejl', 0., None, 0), ('ur', 1.03, 'blink', .30), ('par', 3.03, 'moent', .28), ('linse', 4.40, 'kamera', 0), ('hat', 5.915, 'fald', 0), ('vaegt', 7.90, 'skub_h', .32), ('glas', 9.84, 'hul', .28), ('ti', 11.03, 'krymp10', .22), ('nike', 14.76, 'fald', 0), ('abe', 16.93, 'port', .26), ('kugle', 18.02, 'oeje', .26), ('lomme', 18.70, 'fald', 0), ('faelg', 20.02, 'skub_v', .30), ('vaekke', 21.78, 'laag', .36), ('skaal', 24.58, 'duge', .22), ('prop', 24.88, 'fald', 0), ('moppe', 26.22, 'tor', .30), ('moet', 27.41, 'fald', 0), ('plade', 27.92, 'moent2', .26), ('buket', 29.04, 'sol', .26), ('nu', 29.92, 'viser', .28), ('flaske', 30.88, 'skrump', .24), ('rose', 31.36, 'prop', .12), ('doer', 32.76, 'afloeb', .62), ('pande', 34.80, 'doer', .30), ('brik', 38.02, 'skub_o', .30), ('robot', 39.95, 'sug', .34), ('jac', 41.86, 'ringe', .28), ('gris', 44.10, 'hvirvel', .30), ('ring', 45.56, 'plet', .28), ('treo', 46.95, 'stiger', .26), ('slut', 47.92, 'koer', .34), ('gris2', 52.10, 'iris', .30), ('ring2', 53.56, 'snude', .30), ('fin', 54.92, 'ringe2', .26), ('spejl_', 55.86, 'skum', .30)]
def scene(n, t, **k):
    if n == 'spejl_': n = 'spejl'; t = t - TOTAL
    if n == 'fin': L = S.treo_bund(t); return S.treo_ting(L, t, tider=(55.02, 55.15, 55.28, 55.41), brus=ind(d_(t, 55.44, 55.80)) if t > 55.44 else 0., **k)
    b, g = SC[n]; L = np.asarray(b(t), f32); L = L if L.flags.writeable else L.copy(); return g(L, t, **k)
def gulv_(n, t): b = SC[n][0]; L = np.asarray(b(t), f32); return L if L.flags.writeable else L.copy()
def bland(A, B, m): m = m[..., None]; return A * (1 - m) + B * m
def afst(x=CX, y=CY): X, Y = gitter(); return np.hypot(X - x, Y - y)
def zoom(A, z, x=CX, y=CY, rot=0.): M = cv2.getRotationMatrix2D((x, y), rot, z); return cv2.warpAffine(A, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def disk(A, r=R0 * .998, px=1100):
    """klipper den runde ting ud af et færdigt billede, så den kan vende sig"""
    M = f32([[440 / r, 0, 550 - CX * 440 / r], [0, 440 / r, 550 - CY * 440 / r]]); T = cv2.warpAffine(A, M, (px, px), flags=cv2.INTER_LINEAR); y, x = np.mgrid[0:px, 0:px].astype(f32); a = np.clip((440 - np.hypot(x - 550, y - 550)) / 1.5 + .5, 0, 1)[..., None]; return np.dstack([T * a, a]).astype(f32)
def kant(L, m, dx, dy, s=.55, sl=26):
    """skyggen fra det nye lags kant ned på det gamle"""
    q = cv2.resize(m, (W // 4, H // 4), interpolation=cv2.INTER_AREA); q = cv2.GaussianBlur(cv2.warpAffine(q, f32([[1, 0, dx / 4], [0, 1, dy / 4]]), (W // 4, H // 4)), (0, 0), sl / 4); L *= (1 - s * cv2.resize(q, (W, H)))[..., None]; return L
def skift(navn, a, b, t, t0, sek):
    """q går fra 0 til 1 hen over skiftet, som ligger om t0"""
    q = d_(t, t0 - sek * .62, t0 + sek * .38)
    if navn == 'blink':          # solen i spejlet blænder kameraet, og den er uret, når øjet har vænnet sig
        if t < t0: return scene(a, t)
        L = scene(b, t); e = math.exp(-15 * (t - t0)); L = L * (1 + 3 * e) + f32((3.4, 3.0, 2.2)) * e; return L
    if navn in ('moent', 'moent2'):          # tingen vender sig som en mønt, og gulvet skifter i en ring ud fra den
        e = blod(q); r = R0 * 1.0 + 1250 * ind(q) ** .9; A, B = gulv_(a, t), gulv_(b, t)
        if navn == 'moent': S_ = scene('par', max(t, 3.03)); del S_
        m = np.clip((r - afst()) / 40, 0, 1); L = bland(A, B, m); c = math.cos(math.pi * e); T = disk(scene(a if c > 0 else b, t if c > 0 else max(t, t0))); ax = 0 if navn == 'moent' else 55; T = T * f32((.55 + .45 * abs(c),) * 3 + (1,)) + 0; return saet(L, T, CX, CY - 120 * math.sin(math.pi * q), R0 * (1 + .22 * math.sin(math.pi * q)), sx=max(.03, abs(c)), akse=ax, z=.1, loeft=.7 * math.sin(math.pi * q), skygge=.7)
    if navn in ('skub_h', 'skub_v', 'skub_o'):          # verden glider til siden, og den nye ting ruller ind
        e = blod(q); lod = navn == 'skub_o'; ret = -1 if navn == 'skub_v' else 1; n = H if lod else W; k = int(round(n * e)); v = (6 * q * (1 - q)) * n / (sek * 30) * .55
        if k <= 0: return scene(a, t)
        if k >= n: return scene(b, t)
        A = scene(a, t, **({'rul': 150 * e * ret} if a in ('vaegt', 'faelg') else {})); B = scene(b, t, **({'rul': -190 * (1 - e) * ret} if b in ('vaegt', 'faelg') else {})); L = np.empty_like(A)
        if lod: L[:n - k] = A[k:]; L[n - k:] = B[:k]; L[max(0, n - k - 34):n - k] *= np.linspace(1, .55, min(34, n - k))[:, None, None]
        elif ret > 0: L[:, k:] = A[:, :n - k]; L[:, :k] = B[:, n - k:]; w = min(40, n - k); L[:, k:k + w] *= np.linspace(.50, 1, w)[None, :, None]
        else: L[:, :n - k] = A[:, k:]; L[:, n - k:] = B[:, :k]; w = min(22, n - k); L[:, n - k - w:n - k] *= np.linspace(1, .6, w)[None, :, None]
        v = int(v) | 1; return cv2.blur(L, (1, v) if lod else (v, 1)) if v > 3 else L
    if navn == 'hul':          # kameraet dykker gennem hullet i vægtskiven
        e = ind(q); z = math.exp(math.log(17.) * e); A = zoom(scene(a, t), z); r = .112 * R0 * z; B = zoom(scene(b, t), mix(.40, 1., ud(q))); m = np.clip((r - afst()) / 3 + .5, 0, 1); B = B * (1 - .7 * np.clip((afst() - r * .55) / (r * .45), 0, 1)[..., None] * (1 - q)); return bland(A, B, m)
    if navn == 'krymp10':          # glasset bliver det første af ti
        e = blod(q); L = S.ti_bund(t); v = math.radians(-90 + S._dr(t)); return S.glas_ting(L, t, x=mix(CX, CX + 322 * math.cos(v), e), y=mix(CY, CY + 322 * math.sin(v), e), r=mix(R0, 104, e), vaesk=1., skum=.98)
    if navn == 'port':          # hjulet af sko snurrer, midten bliver til et koøje, og lyset går
        e = blod(q); A = scene(a, t) * (1 - .93 * e); B = scene(b, t); r = mix(170, R0, e); z = r / R0; Bz = zoom(B, z) if z < .995 else B; r2 = r + 900 * d_(q, .78, 1.); m = np.clip((r2 - afst()) / 2 + .5, 0, 1); return bland(A * (1 - q) + gulv_(b, t) * q, Bz, m)
    if navn == 'oeje':          # ind i abens øje, hvor diskokuglen spejler sig
        e = ind(q); z = math.exp(math.log(34.) * e); A = zoom(scene(a, t), z, 546, 1142); r = 12.5 * z; B = scene(b, t); zb = mix(.12, 1., e); m = np.clip((r - afst(546 + (CX - 546) * e, 1142 + (CY - 1142) * e)) / (3 + 40 * e) + .5, 0, 1) * min(1, 2.4 * q); return bland(A, zoom(B, zb), m)
    if navn == 'laag':          # øjenlågene lukker, og han vågner
        lk = d_(t, t0 - .16, t0 - .05); aab = ud(d_(t, t0 + .01, t0 + .32)); L = scene(a, t) if t < t0 - .02 else scene(b, max(t, t0)); k = (1 - lk) if t < t0 - .02 else aab; L = bloed(L, 1 + 15 * (1 - k)) if k < .98 else L; X, Y = gitter(); u = (X - 540) / 760; h = 1500 * k ** 1.2; bu = np.clip(1 - u * u, 0, 1); m = np.clip((h * bu - np.abs(Y - 1000 + 40 * u * u)) / (34 + 60 * (1 - k)), 0, 1); m = 1 if k > .985 else m[..., None]; return L * m + f32((.045, .010, .006)) * (1 - m)
    if navn == 'duge':          # to glas trækker hver sin halvdel af dugen ind og mødes i skålen
        e = ind(q) * .5 + q * .5; A, B = scene(a, t), scene(b, t); X, _ = gitter(); h = 544 * e; m = ((X < h) | (X > W - h)).astype(f32); A = kant(A, m, 0, 14); L = bland(A, B, cv2.GaussianBlur(m, (0, 0), .7)); return cv2.blur(L, (31, 1)) if .1 < q < .9 else L
    if navn == 'tor':          # moppen kører ind og tørrer det gamle væk
        e = ud(q); x = mix(-520, CX, e); A = scene(a, t); B = gulv_(b, t); X, Y = gitter(); n = 60 * np.sin(Y / 90 + t * 20) + 26 * np.sin(Y / 31 - t * 9); m = np.clip((x + 40 + n * (1 - q) + 900 * q ** 3 - X) / 26, 0, 1); L = bland(kant(A, m, 10, 12, .4), B, m); return S.moppe_ting(L, t, x=x, rul=-300 * (1 - e), fart=(110 * (1 - q), 0))
    if navn == 'sol':          # buketten skyder op af pladens midte i en stråleformet blænde
        e = ind(q); X, Y = gitter(); d = afst(); an = np.arctan2(Y - CY, X - CX); r = 60 + 1700 * e * (1 + .30 * np.sin(an * 12 + t * 6)); m = np.clip((r - d) / 6, 0, 1); A = scene(a, t); B = gulv_(b, t); L = bland(A, B, m); L += (np.exp(-np.abs(r - d) / 26) * .8 * (1 - q))[..., None] * f32((1., .78, .25)); return S.buket_ting(L, max(t, 29.0))
    if navn == 'viser':          # en urviser fejer hele billedet rundt
        e = blod(q); A, B = scene(a, t), scene(b, t); X, Y = gitter(); an = np.mod(np.arctan2(X - CX, -(Y - CY)), 2 * np.pi) / (2 * np.pi); d = afst(); m = np.clip((e * 1.02 - an) * 2 * np.pi * d / 3, 0, 1); s = np.clip(1 - np.abs(an - e) * 2 * np.pi * d / 60, 0, 1) * (an > e); L = bland(A * (1 - .5 * s[..., None]), B, m); v = 2 * math.pi * e; u = (X - CX) * math.sin(v) - (Y - CY) * math.cos(v); w = np.abs((X - CX) * math.cos(v) + (Y - CY) * math.sin(v)); h = np.clip((9 - w) / 1.5, 0, 1) * (u > 0) * (q < 1); return bland(L, np.full_like(L, .012), h)
    if navn == 'skrump':          # uret skrumper til proppen i flasken
        e = blod(q); A = scene(a, t); B = scene(b, t); z = mix(1., .285, e); r = mix(1300, .285 * R0, ud(q)); m = np.clip((r - afst()) / 2 + .5, 0, 1) * (1 - d_(q, .86, 1.)); A = zoom(A, z); return bland(kant(B, m, 26 * (1 - e) + 8, 26 * (1 - e) + 8, .5), A, m)
    if navn == 'prop':          # proppen flyver lige i kameraet
        A = scene(a, t); B = scene(b, t); return bland(A, B, np.full((H, W), blod(q), f32))
    if navn == 'afloeb':          # glasset løber over, til alt er lyserødt, og løber så ud mod midten
        if q < .55: A = scene(a, t); k = ind(q / .55); r = mix(.92 * R0, 1500, k); return vaeske(A, t, r, S.PINK, .5, skum=.10 * (1 - k), kau=.9, uro=2 + 10 * k, seed=2)
        k = blod((q - .55) / .45); B = scene(b, t); r = 1500 * (1 - k); return vaeske(B, t, r, S.PINK, .5, skum=.06, kau=.9, uro=12, seed=2) if r > 6 else B
    if navn == 'doer':          # billedet er døren, og den går op
        e = ind(q) * .4 + blod(q) * .6; A, B = scene(a, t), scene(b, t); v = e * math.pi * .52; c, s = math.cos(v), math.sin(v); f = 1500.; P0 = f32([[0, 0], [W, 0], [W, H], [0, H]]); pz = f / (f - W * s * .62) if f - W * s * .62 > 100 else 15; P1 = f32([[0, 0], [W * c * pz, H / 2 - H / 2 * pz], [W * c * pz, H / 2 + H / 2 * pz], [0, H]]); M = cv2.getPerspectiveTransform(P0, P1); A = cv2.warpPerspective(A * (1 - .55 * e), M, (W, H), flags=cv2.INTER_LINEAR); m = cv2.warpPerspective(np.ones((H, W), f32), M, (W, H)); B = B * (.25 + .75 * e); return bland(kant(B, m, 60, 10, .7, 60), A, m)
    if navn == 'sug':          # robotstøvsugeren suger det gamle billede ind under sig
        e = ind(q); A = scene(a, t); L = gulv_(b, t); X, Y = gitter(); d = afst(); R_ = 1500 * (1 - e) + 1; an = 2.6 * e * np.exp(-d / 700); g = 1 / max(.02, 1 - .93 * e); co, si = np.cos(an), np.sin(an); dx, dy = (X - CX) * g, (Y - CY) * g; A = cv2.remap(A, (CX + dx * co - dy * si - .5).astype(f32), (CY + dx * si + dy * co - .5).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); bo = 40 * np.sin(6 * np.arctan2(Y - CY, X - CX) + 9 * e); m = np.clip((R_ + bo * e - d) / 5, 0, 1); L = bland(kant(L, m, 16, 16, .5), A, m); return S.robot_ting(L, t, r=R0 * .97 * ud(kl(q * 2.2)) + 1)
    if navn in ('ringe', 'ringe2'):          # en ring i vandet bryder billedet og efterlader det nye
        e = ind(q) * .5 + q * .5; X, Y = gitter(); d = afst(); r = 1450 * e; w = np.exp(-((d - r) / 70) ** 2); br = 90 * w * np.sin((d - r) / 26); nx, ny = (X - CX) / np.maximum(d, 1), (Y - CY) / np.maximum(d, 1); A, B = scene(a, t), scene(b, t); L = bland(A, B, np.clip((r - d) / 8 + .5, 0, 1)); L = cv2.remap(L, (X - .5 + nx * br).astype(f32), (Y - .5 + ny * br).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); return L * (1 + .9 * w * np.cos((d - r) / 26))[..., None]
    if navn == 'hvirvel':          # vandet løber ud i en hvirvel, og nogen kigger op ad hullet
        A, B = scene(a, t), scene(b, t); X, Y = gitter(); d = afst(); g = blod(q); an = 7 * e_(q) * np.clip(1 - d / (.93 * R0 * 1.1), 0, 1) ** 1.2; co, si = np.cos(an), np.sin(an); dx, dy = X - CX, Y - CY; Z = cv2.remap(A, (CX + dx * co - dy * si - .5).astype(f32), (CY + dx * si + dy * co - .5).astype(f32), cv2.INTER_LINEAR); r = R0 * 1.10 * g; m = np.clip((r - d) / 10, 0, 1); L = bland(Z, B, m); return bland(L, B, np.clip((g * 1.15 - .15) * 1400 / 1400 * np.ones_like(d) * (d > R0 * 1.02), 0, 1))
    if navn == 'plet':          # koøjets guldkant falder ud og bliver til ringen
        c = math.cos(math.pi * blod(q) * .5); B = gulv_(b, t); m = np.clip((420 + 1100 * ind(q) - afst()) / 60, 0, 1); L = bland(gulv_(a, t), B, m); T = disk(scene(a, t)); return saet(L, T, CX, CY, R0 * (1 - .08 * q), sx=max(.03, c), akse=-25, z=.1, loeft=.5 * math.sin(math.pi * q), skygge=.6) if q < .97 else L
    if navn == 'stiger':          # vandet stiger op gennem billedet
        A, B = scene(a, t), scene(b, t); X, Y = gitter(); y = mix(H + 90, -120, blod(q)) + 26 * np.sin(X / 120 + t * 14) + 12 * np.sin(X / 47 - t * 19); m = np.clip((Y - y) / 3 + .5, 0, 1); k = np.exp(-np.abs(Y - y) / 12); L = bland(A, B, m); return L + (k * .55)[..., None] * f32((.75, .95, 1.))
    if navn == 'koer':          # robotten kører op gennem billedet og efterlader et rent gulv
        e = q; y = mix(H + 700, -760, e); A, B = scene(a, t), scene(b, t); _, Y = gitter(); X, _ = gitter(); m = np.clip((Y - y - 90 * np.sin(X / 380) ** 2) / 14, 0, 1); L = bland(kant(A, m, 0, 0, .4), B, m); return saet(L, rgba('robot', 1.15, 1.45, 0), 540, y, 660, rot=0, z=.24, fart=(0, 90)) if y > -720 else L
    if navn == 'iris':          # kapslerne trilles væk, og et kighul åbner sig
        e = ud(q); A, B = scene(a, t), scene(b, t); r = 1300 * e ** 2; m = np.clip((r - afst()) / 3 + .5, 0, 1); g = np.exp(-((afst() - r) / 14) ** 2) * (q < 1); return bland(kant(A, m, 12, 14, .6), B, m) + (g * .5)[..., None] * f32((1., .72, .25))
    if navn == 'snude':          # helt ind i trynens ene næsebor
        e = ind(q); z = math.exp(math.log(38.) * e); x, y = 557, 1290; A = zoom(scene(a, t), z, x, y); r = 24 * z; B = scene(b, t); zb = mix(.3, 1., ud(q)); d = afst(x + (CX - x) * e, y + (CY - y) * e); m = np.clip((r - d) / (6 + 60 * e) + .5, 0, 1) * min(1, 2 * q); return bland(A * (1 - .5 * e), zoom(B, zb), m)
    if navn == 'skum':          # skummet falder sammen, og spejlet ligger der igen
        A, B = scene(a, t), scene(b, t); X, Y = gitter(); an = np.arctan2(Y - CY, X - CX); K = skumflade(t * 5, 2, 1.); r = 1500 * ind(q) ** .8; m = np.clip((r + 50 * np.sin(5 * an + t * 9) + 28 * np.sin(11 * an - t * 7) + 120 * (K - .5) - afst()) / 20, 0, 1); return bland(A, B, m)
    raise KeyError(navn)
def e_(q): return q * q
def lineaert(t):
    i = max(j for j, p in enumerate(PLAN) if t >= p[1] - (p[3] * .62 if p[2] else 0) - 1e-6)
    n, t0, sk, sek = PLAN[i]
    if sk and sek and t < t0 + sek * .38 - 1e-6: return skift(sk, PLAN[i - 1][0], n, t, t0, sek)
    return scene(n, t)
# ---------------------------------------------------------------- teksten: lille linje, så ét kæmpe ord. Creme på mørkt, dyb blå på lyst
NAVY = (.050, .085, .235); GULD = (1., .770, .20); KAST = (9, 10, 4.5, .34)
def T(til, *rk, y=205, m=True, f=None, luft=24, vis=0.): return stak(y, *[dict(ord=[tuple(o) for o in r[1]], st=r[0], til=til, farve=CREME if m else NAVY, f=f, ind='slag' if r[0] > 200 else 'ton', venter=.0 if j == 0 or r[0] > 200 else .0) for j, r in enumerate(rk)], luft=luft), m, vis
TEKST = [
    T(1.00, (118, [('LIDERLIG’', .04)]), (300, [('KVINDER', .47)]), y=215),
    T(1.98, (300, [('SOLEN', 1.05)]), (118, [('SKINNER', 1.41)]), y=190, f={'SOLEN': GULD}),
    T(2.98, (118, [('DON', 2.06)]), (290, [('DOMINGOS', 2.31)]), y=180, f={'DOMINGOS': GULD}),
    T(3.90, (118, [('FLER’', 3.08)]), (290, [('BOHEMER', 3.33)]), y=205, m=False),
    T(4.80, (200, [('POSERER', 3.95)]), (112, [('NED', 4.35), ('AF', 4.47)]), (230, [('STRANDEN', 4.56)]), y=150, m=False, luft=20),
    T(5.92, (92, [('SÅ', 4.84), ('DE', 4.99), ('NEMMER’', 5.11), ('KA’', 5.35)]), (330, [('SE', 5.53), ('MIG', 5.75)]), y=205, m=False),
    T(6.70, (300, [('STRÅHAT', 6.03)]), (112, [('OG', 6.37), ('BAR', 6.49)]), y=190, m=False),
    T(7.02, (300, [('DOLK', 6.75)]), y=250, m=False),
    T(7.86, (300, [('SØNDAGS', 7.11)]), (190, [('PROBLEMER', 7.45)]), y=185, m=False),
    T(9.28, (100, [('JEG', 7.98), ('BRUGER', 8.11), ('IKK’', 8.29)]), (280, [('KRÆFTER', 8.47)]), (100, [('PÅ', 8.80), ('AT', 8.93), ('BLI’', 9.04)]), y=170),
    T(9.80, (330, [('JEG', 9.34), ('ER', 9.54)]), y=250, f={'ER': GULD}),
    T(11.05, (112, [('OG', 9.88), ('FAR', 10.04), ('SKA’', 10.29), ('HA’', 10.47)]), (250, [('LIDT', 10.60), ('MER’', 10.81)]), y=195, f={'MER’': GULD}),
    T(12.95, (330, [('TI', 11.11)]), (128, [('AF', 11.35), ('HVER,', 11.46), ('TAK', 11.90)]), y=180, f={'TI': GULD}),
    T(14.68, (112, [('TI', 13.09), ('AF', 13.35), ('HVER', 13.45)]), (330, [('SLAGS', 13.80)]), y=190, f={'SLAGS': GULD}),
    T(16.88, (112, [('GI’', 14.79), ('MIG', 14.93), ('TI', 15.07)]), (200, [('NIKE', 15.29), ('AIR', 15.58), ('MAX', 15.83)]), y=205, luft=34),
    T(17.96, (300, [('FESTABER', 17.00)]), y=235, f={'FESTABER': GULD}),
    T(18.76, (112, [('UDE', 18.09), ('HELE', 18.32)]), (320, [('NATTEN', 18.57)]), y=190),
    T(19.98, (108, [('NÅR', 18.81), ('DE', 18.93)]), (230, [('GAMLE', 19.09)]), (230, [('BAILER', 19.42)]), y=150, luft=30),
    T(21.70, (92, [('MERE', 20.09)]), (225, [('HVIDVIN', 20.31)]), (86, [('PÅ', 20.82), ('MIN', 20.96)]), (225, [('ESCALADE', 21.18)]), y=112, f={'HVIDVIN': GULD}, luft=22),
    T(22.78, (270, [('VÅGNER', 21.83)]), (112, [('OP', 22.13), ('DAGEN', 22.35), ('EFTER', 22.59)]), y=205, m=False),
    T(24.52, (108, [('MED', 22.79), ('MIN', 22.93), ('SEXEDE', 23.13)]), (320, [('DAME', 23.63)]), y=195, m=False),
    T(26.08, (300, [('SKÅL', 24.71)]), (108, [('I', 24.97), ('POUILLY', 25.05), ('FUMÉ', 25.29)]), y=195, m=False),
    T(27.84, (225, [('PROLETAR', 26.30)]), (104, [('JEG', 26.58), ('VASKER', 26.80)]), (185, [('GULV', 27.11), ('I', 27.33), ('MOËT', 27.43)]), y=135, luft=26),
    T(28.94, (175, [('MOUSSERENDE', 27.97)]), (250, [('MUSIKER', 28.54)]), y=210, luft=34),
    T(29.86, (108, [('EN', 28.97), ('STRÅLENDE', 29.09)]), (280, [('BOUQUET', 29.48)]), y=200, m=False),
    T(30.80, (112, [('VI', 29.97), ('LEVER', 30.12), ('LIGE', 30.40)]), (360, [('NU', 30.62)]), y=180, m=False),
    T(32.30, (112, [('LA’', 30.81), ('OS', 30.94), ('ÅBNE', 31.12)]), (270, [('ROSÉ’EN', 31.33)]), y=200, luft=60),
    T(33.98, (112, [('FOR', 32.81), ('ALLE', 33.11)]), (225, [('FORTJENER', 33.32)]), y=215, m=False),
    T(34.70, (225, [('MORGENSEX', 34.05)]), y=275, m=False),
    T(36.24, (112, [('OG', 34.90)]), (225, [('PANDEKAGER', 35.06)]), y=225, f={'PANDEKAGER': GULD}),
    T(37.98, (118, [('SÅ', 36.34), ('HVA’', 36.55)]), (250, [('TROR', 36.80), ('DU,', 37.12)]), (118, [('JEG', 37.36), ('LAVER', 37.61)]), y=165),
    T(39.86, (112, [('HVIS', 38.08), ('DU', 38.36)]), (225, [('OVERNATTER', 38.71)]), (190, [('HER?', 39.61)]), y=165, m=False),
    T(41.80, (112, [('RODER', 40.06), ('RUNDT', 40.48), ('MED', 40.80)]), (250, [('STUEPIGE', 40.98)]), y=205, m=False),
    T(44.02, (165, [('PI-', 41.88), ('PISSER', 42.13), ('I', 42.67)]), (235, [('JACUZZI’EN', 42.81)]), y=195, luft=30),
    T(45.50, (112, [('KIGGER', 44.15), ('PÅ', 44.59), ('DEN', 44.82)]), (340, [('SO', 45.07)]), y=180),
    T(46.52, (112, [('FOR', 45.61), ('MIN', 45.85)]), (330, [('KONE', 46.12)]), y=185, m=False),
    T(46.88, (112, [('GI’R', 46.58), ('MIG', 46.85)]), y=215, m=False),
    T(47.86, (112, [('GI’R', 46.58), ('MIG', 46.85)]), (225, [('HOVEDPINE', 47.03)]), y=215, vis=46.94),
    T(49.80, (112, [('RODER', 48.06), ('RUNDT', 48.48), ('MED', 48.82)]), (250, [('STUEPIGE', 48.98)]), y=205, m=False),
    T(52.04, (165, [('PI-', 49.87), ('PISSER', 50.14), ('I', 50.67)]), (235, [('JACUZZI’EN', 50.85)]), y=195, luft=30, m=False),
    T(53.50, (112, [('KIGGER', 52.15), ('PÅ', 52.60), ('DEN', 52.82)]), (340, [('SO', 53.07)]), y=180),
    T(54.54, (112, [('FOR', 53.61), ('MIN', 53.86)]), (330, [('KONE', 54.12)]), y=185, m=False),
    T(54.88, (112, [('GI’R', 54.59), ('MIG', 54.84)]), y=215, m=False),
    T(55.62, (112, [('GI’R', 54.59), ('MIG', 54.84)]), (225, [('HOVEDPINE', 55.04)]), y=215, vis=54.94)]
def billede(t):
    L = np.maximum(lineaert(t), 0); I = fremkald(L, t, eks=1.02, gloed=.055, graense=1.1, korn=.026, vig=.70, sort=.010, tone=((-.004, .002, .016), (.012, .004, -.012)), maet=.88)
    for ln, m, vis in TEKST:
        if t > ln[0].til + .12 or t < max(vis, ln[0].fra - .05): continue
        I = skrift(I, ln, t, skygge=.55 if m else 0., papir=.5, falm=.10, kast=KAST if m else (7, 8, 5, .16))
    I = maerkat(I, 'POV: du er født på en søndag', t, 4., y=1528); return vandmaerke(I)
def gemt(I, f, q=93): cv2.imwrite(f, (np.clip(I, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, q])
if __name__ == '__main__':
    a = sys.argv; cv2.setNumThreads(1)
    if a[1] == 'stills':
        for v in a[3:]: gemt(billede(float(v)), f'{a[2]}/s_{float(v):07.3f}.jpg')
    if a[1] == 'bid':
        for i in range(int(a[2]), int(a[3])):
            f = f'{a[4]}/{i:05d}.jpg'
            if not os.path.exists(f): gemt(billede(i / 30.), f + '.tmp.jpg', 97); os.replace(f + '.tmp.jpg', f)

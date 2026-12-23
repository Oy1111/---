"""Danske Banks hæveautomat med ægte logo, levende skærm, kort der ryger ind, og danske sedler der kommer ud.

    automat.haev(c, 540, 1000, 960, t - t0, beloeb=1000)          hele turen: kort ind, pinkode, beløb, sedlerne ud (ca. 2,4 s)
    automat.haev(c, 540, 1000, 960, t - t0, trin=[(0, 'kort'), (.4, 'pin'), (.9, 'beloeb'), (1.2, 'vent'), (1.5, 'penge')])   egne tider på ordene
    automat.tegn(c, 540, 1000, 960, 'afvist')                    ét billede: velkommen, pin, beloeb, vent, penge, afvist, saldo
    mat='papir', 'ler', 'traе', 'neon' ...                        samme automat i videoens materiale (alle fra materialer.py)
Bredden b er automatens bredde. Højden er 1,56 gange bredden."""
from maerker import *
from maerker import _flad
from materialer import _NP
import seddel, udklip
AW, AH = 1000, 1560; SKRM = (150, 330, 700, 440); KORT_ = (770, 912); SEDDEL_ = (500, 1392)
_T = lambda s, x, y, n, st, just='m': tekststi(s, x, y, n, st, just)
def dele_(logo_='danske-bank', bund='#002346', kasse='#d5dadd'):
    """alle faste dele i 1000 x 1560, y nedad"""
    U = []; A = lambda q, f, h=6, r='': U.append(Del(q, f, h, r)); K = rgb(kasse); moerk = np.clip(K * .72, 0, 1)
    A(rund(0, 0, AW, AH, 46), kasse, 12, 'kasse'); A(rund(26, 26, 948, 214, 30), bund, 8, 'skilt'); h = hoejde(logo_); b = min(640., 120 / h); U.extend(dele(logo_, b, 500 - b / 2, 133 - b * h / 2, '#ffffff'))
    A(rund(96, 274, 808, 552, 30), '#15181c', 8, 'ramme')
    for i in range(4):
        for x in (104, 860): A(rund(x, 372 + i * 96, 36, 54, 8), '#aeb5ba', 5, 'knap')
    A(rund(60, 858, 880, 420, 28), moerk, 6, 'bord'); A(rund(96, 884, 250, 60, 10), '#1b1e22', 4, 'kvittering'); A(_T('KVITTERING', 221, 976, 'let', 22), '#1b1e22', 1, 'tekst')
    A(rund(640, 880, 264, 66, 14), '#1a5d3a', 5, 'kortlys'); A(rund(656, 896, 232, 34, 8), '#08090a', 3, 'kortspalte'); A(_T('KORT', 772, 976, 'let', 22), '#1b1e22', 1, 'tekst')
    N = ['1', '2', '3', 'STOP', '4', '5', '6', 'SLET', '7', '8', '9', '', '', '0', '', 'OK']; F = {'STOP': '#c3272b', 'SLET': '#e0a51a', 'OK': '#1f9a4c'}; A(rund(286, 992, 428, 270, 18), '#23272c', 4, 'tastebund')
    for i, n in enumerate(N): x, y = 302 + (i % 4) * 100, 1006 + (i // 4) * 62; A(rund(x, y, 90, 53, 9), F.get(n, '#c9ced2'), 5, 'tast'); (A(_T(n, x + 45, y + (40 if len(n) == 1 else 34), 'let', 36 if len(n) == 1 else 21), '#ffffff' if n in ('STOP', 'OK') else '#15171a', 1, 'tekst') if n else None)
    A(rund(150, 1308, 700, 200, 26), moerk, 6, 'pengebord'); A(rund(214, 1352, 572, 84, 16), '#15181c', 5, 'pengeramme'); A(rund(232, 1374, 536, 36, 8), '#050607', 2, 'pengespalte'); A(_T('SEDLER', 500, 1484, 'let', 26), '#1b1e22', 1, 'tekst'); return U
def _aegte(D, w, h, s=1.):
    """plader af plast og stål: hver del får lys kant foroven, skygge under sig og en blød overgang"""
    def g(c):
        for d in D:
            r = d.sti.getBounds(); f = rgb(d.farve)
            if d.h >= 2: c.save(); c.translate(0, d.h * .8); c.drawPath(d.sti, P('#000000', .34, slor=d.h * .9)); c.restore()
            ned = d.rolle in ('ramme', 'kortspalte', 'pengespalte', 'kvittering', 'tastebund', 'pengeramme'); a, b = (f * .72, np.clip(f * 1.25 + .02, 0, 1)) if ned else (np.clip(f * 1.10 + .03, 0, 1), f * .86); c.drawPath(d.sti, forloeb((0, r.top()), (0, r.bottom()), [a, b]) if d.h >= 2 else P(f))
            if d.h >= 4: c.save(); c.clipPath(d.sti, True); p = P('#ffffff', .0, streg=5); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, r.top()), skia.Point(0, r.bottom())], [far('#ffffff', .55 if not ned else .05).toColor(), far('#ffffff', .05).toColor(), far('#000000', .35).toColor()])); c.drawPath(d.sti, p); c.restore()
            if d.rolle in ('kasse', 'bord', 'pengebord'): c.save(); c.clipPath(d.sti, True); R = R_(int(r.width())); [c.drawLine(r.left(), y, r.right(), y, P('#ffffff' if i % 2 else '#000000', R.uniform(.01, .05), streg=1.2)) for i, y in enumerate(np.arange(r.top(), r.bottom(), 3.))]; c.restore()
    return flade(w, h, g, s)
@gemt
def billede(mat=None, logo_='danske-bank', bund='#002346', kasse='#d5dadd', s=1.):
    D = dele_(logo_, bund, kasse)
    if mat in (None, 'aegte'): return _aegte(D, AW, AH, s)
    if mat in _NP or mat in ('neon', 'kridt', 'blaatryk'): return lav(flyt(D, 1., 1., 30, 30), mat, AW + 60, AH + 60, vaegt=6)
    a = til_np(lav(flyt(D, 1., 1., 30, 30), 'papir', AW + 60, AH + 60)); K = a[..., 3] > .4; r = np.where(K[..., None], a[..., :3], a[..., :3][K].mean(0)); o = dict(strik=lambda q: strik(q, 13, 10), mosaik=lambda q: mosaik(q, 15), perler=lambda q: perler(q, 14), pixel=lambda q: pixel(q, 9), halvtone=halvtone)[mat](r); return fra_np(np.dstack([o, a[..., 3]]).astype(np.float32))
_tk = lambda v: format(int(v), ',d').replace(',', '.')
def skaerm(c, w, h, trin='velkommen', dt=9., beloeb=1000, cifre=4, saldo=42.5, banknavn='danske-bank'):
    """skærmens indhold i w x h. dt = sekunder siden trinnet begyndte"""
    c.drawRect(rekt(0, 0, w, h), forloeb((0, 0), (0, h), ['#0a4678', '#04233f'])); c.drawRect(rekt(0, 0, w, 64), P('#ffffff')); b = 210; c.save(); c.translate(24, 32 - b * hoejde(banknavn) / 2); c.scale(b / 1000., b / 1000.); _flad(c, banknavn); c.restore(); tekst(c, 'Hæveautomat', w - 24, 41, 'let', 23, P('#5b6b7a'), just='h'); H_ = P('#ffffff'); L = P('#bcd8ee'); m = w / 2
    if trin in ('velkommen', 'kort'): tekst(c, 'Velkommen', m, 168, 'sans', 62, H_); tekst(c, 'Sæt dit kort i automaten', m, 222, 'let', 31, L); k = blod((dt * 1.3) % 1); c.save(); c.translate(m - 76, 262 + 70 * k); c.drawPath(rund(0, 0, 152, 96, 11), P('#7fc4ff')); c.drawRect(rekt(0, 16, 152, 20), P('#0a2f57')); c.restore(); c.drawRect(rekt(m - 110, 386, 220, 10), H_)
    elif trin == 'pin':
        tekst(c, 'Tast din pinkode', m, 166, 'sans', 48, H_)
        for i in range(4): x = m + (i - 1.5) * 104; c.drawPath(rund(x - 42, 212, 84, 92, 14), P('#ffffff', .14)); c.drawPath(rund(x - 42, 212, 84, 92, 14), P('#ffffff', .8, streg=3)); (c.drawCircle(x, 258, 17, H_) if i < cifre else None)
        tekst(c, 'Dæk for tasterne', m, 372, 'let', 27, L)
    elif trin == 'beloeb':
        tekst(c, 'Vælg beløb', m, 116, 'let', 32, H_); V = [200, 300, 500, 1000, 1500, 2000, 'Andet beløb', 'Vis saldo']; V = V if beloeb in V else V[:5] + [beloeb] + V[6:]
        for i, v in enumerate([V[0], V[3], V[1], V[4], V[2], V[5], V[6], V[7]]): x, y = 24 + (i % 2) * (w / 2 - 8), 138 + (i // 2) * 74; valgt = v == beloeb and dt > .12; c.drawPath(rund(x, y, w / 2 - 40, 62, 10), P('#ffd23c' if valgt else '#ffffff', 1 if valgt else .15)); tekst(c, _tk(v) + ' kr.' if not isinstance(v, str) else v, x + w / 4 - 20, y + 43, 'let', 33, P('#0a2f57' if valgt else '#ffffff'))
    elif trin == 'vent':
        tekst(c, 'Vent venligst', m, 170, 'sans', 50, H_); tekst(c, 'Vi tæller dine penge', m, 220, 'let', 30, L)
        for i in range(12): v = i / 12. * 2 * math.pi; q = (dt * 1.6 - i / 12.) % 1; c.drawCircle(m + 52 * math.sin(v), 312 - 52 * math.cos(v), 9, P('#ffffff', 1 - .85 * q))
    elif trin == 'penge': s_ = fjeder(dt / .4, .10); tekst(c, 'Tag dine penge', m, 158, 'let', 38, L); c.save(); c.translate(m, 268); c.scale(max(.01, s_), max(.01, s_)); tekst(c, _tk(beloeb) + ' kr.', 0, 0, 'sans', pas(_tk(beloeb) + ' kr.', 'sans', w - 60, 96), P('#ffd23c')); c.restore(); y = 330 + 14 * abs(math.sin(dt * 7)); c.drawPath(sti((m - 40, y), (m + 40, y), (m, y + 46)), H_)
    elif trin == 'afvist': r = 9 * math.exp(-dt * 6) * math.sin(dt * 60); c.save(); c.translate(r, 0); c.drawPath(rund(30, 96, w - 60, 232, 20), P('#c8242c')); tekst(c, 'AFVIST', m, 198, 'sans', 92, H_); tekst(c, 'Der er ikke penge nok på kontoen', m, 264, 'let', 32, H_); c.restore(); tekst(c, 'Tag dit kort', m, 392, 'let', 32, L)
    elif trin == 'saldo': tekst(c, 'Saldo', m, 166, 'let', 38, L); s_ = udklip.__dict__.get('_kr', None); q = ('%s' % format(saldo, ',.2f')).replace(',', 'x').replace('.', ',').replace('x', '.') + ' kr.'; tekst(c, q, m, 270, 'sans', pas(q, 'sans', w - 70, 92), P('#ff8d80' if saldo < 0 else '#ffffff')); tekst(c, 'Lønkonto', m, 336, 'let', 30, L)
    c.save(); p = P('#ffffff'); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [far('#ffffff', .16).toColor(), far('#ffffff', .02).toColor(), far('#ffffff', 0).toColor()], [0, .42, .43])); c.drawRect(rekt(0, 0, w, h), p); c.restore()
def tegn(c, x, y, b, trin='velkommen', dt=9., mat=None, kort_k=0., sedler=0, ud_=1., vaerdi=1000, aaben=0., tast=None, bank='danske-bank', a=1., rot=0., skygge=(14, 26, 26, .5), **k):
    """automaten med midten i (x, y). kort_k: 0 = intet kort, 0,5 = halvt inde, 1 = slugt. sedler = hvor mange, ud_ = hvor langt den sidste er ude"""
    im = billede(mat, k.pop('logo_', 'danske-bank'), k.pop('bund', '#002346'), k.pop('kasse', '#d5dadd'), 1. if b < 900 or mat else 1.25); kant = 30 if mat not in (None, 'aegte') else 0; c.save(); c.translate(x, y); c.rotate(rot); c.scale(b / AW, b / AW); c.translate(-AW / 2, -AH / 2)
    if skygge: c.drawPath(rund(skygge[0], skygge[1], AW, AH, 46), P('#000000', skygge[3] * a, slor=skygge[2]))
    c.drawImageRect(im, rekt(-kant, -kant, AW + 2 * kant, AH + 2 * kant), LIN); X, Y, w, h = SKRM; c.save(); c.clipPath(rund(X, Y, w, h, 12), True); c.translate(X, Y); skaerm(c, w, h, trin, dt, **k); c.restore(); c.drawPath(rund(X, Y, w, h, 12), P('#6fc2ff', .30, slor=26, streg=18, bm=BM.kPlus))
    ak = kort_k > 0 or trin in ('velkommen', 'kort'); g = .5 + .5 * math.sin(dt * 9) if trin in ('velkommen', 'kort') else 1. if ak else .25; c.drawPath(rund(640, 880, 264, 66, 14), P('#3dff8c', .30 + .70 * g, streg=6)); c.drawPath(rund(640, 880, 264, 66, 14), P('#3dff8c', .75 * g, streg=14, slor=12, bm=BM.kPlus))
    if tast is not None: i = {'1': 0, '2': 1, '3': 2, 'STOP': 3, '4': 4, '5': 5, '6': 6, 'SLET': 7, '7': 8, '8': 9, '9': 10, '0': 13, 'OK': 15}.get(str(tast)); (c.drawPath(rund(302 + (i % 4) * 100, 1006 + (i // 4) * 62, 90, 53, 9), P('#000000', .34)) if i is not None else None)
    if 0 < kort_k < 1:                                                                                  # kortet ryger ind i spalten nedefra
        kh = 330; c.save(); c.clipRect(rekt(560, 914, 440, 700), doAntiAlias=True); yy = 914 + kh / 2 - kh * kort_k; q = 212.; c.drawRect(rekt(KORT_[0] - q / 2 + 8, 914, q, max(0, yy + kh / 2 - 914 + 12)), P('#000000', .40, slor=12)); c.translate(KORT_[0], yy); c.rotate(90); c.drawImageRect(udklip.kortbillede(bank), rekt(-kh / 2, -q / 2, kh, q), LIN); c.restore()
    if aaben or sedler: o = max(aaben, 1. if sedler else 0.); c.drawRect(rekt(236, 1378, 528, 28), P('#ffd9a0', .34 * o, bm=BM.kPlus)); c.drawPath(rund(214, 1352, 572, 84, 16), P('#3dff8c', .7 * o, streg=5)); c.drawPath(rund(214, 1352, 572, 84, 16), P('#3dff8c', .5 * o, streg=16, slor=14, bm=BM.kPlus))
    c.restore()
    if sedler:                                                                                           # sedlerne tegnes på skærmens eget lærred, så de kan bøje frit
        s = b / AW; c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y); sy = y + (1392 - AH / 2) * s; c.clipRect(rekt(x - 3000, sy, 6000, 4000), doAntiAlias=True)
        for i in range(sedler): u = ud_ if i == sedler - 1 else 1.; r = R_(77 + i); bb = 500 * s; hh = bb * 460 / 1082.; seddel.en(c, x + r.uniform(-9, 9) * s, sy + hh * (u * (.66 + .05 * r.uniform(-1, 1)) - .5) * .92, bb, vaerdi if not isinstance(vaerdi, (list, tuple)) else vaerdi[i % len(vaerdi)], rx=-26 - 5 * r.uniform(0, 1), ry=r.uniform(-3, 3), rz=r.uniform(-2.5, 2.5), boej=.035 + .02 * r.uniform(0, 1), skygge=(5 * s, 9 * s, 9 * s, .40))
        c.restore()
TRIN = [(0., 'kort'), (.45, 'pin'), (.95, 'beloeb'), (1.30, 'vent'), (1.65, 'penge')]
def haev(c, x, y, b, dt, beloeb=1000, trin=None, sedler=None, vaerdi=1000, pr=.11, **k):
    """hele turen på tid. trin = [(sekund, navn)]; sæt tiderne, så trinene rammer ordene. pr = sekunder mellem sedlerne"""
    T_ = trin or TRIN; i = max([j for j, q in enumerate(T_) if dt >= q[0]] or [0]); t0, navn = T_[i]; u = dt - t0; n = sedler or max(1, min(8, int(beloeb // vaerdi) if not isinstance(vaerdi, (list, tuple)) else 5)); kk = 0.; tk = next((q[0] for q in T_ if q[1] == 'kort'), None); naeste = T_[i + 1][0] if i + 1 < len(T_) else t0 + .5
    if tk is not None and dt < tk + .5: kk = kl(.02 + .98 * blod((dt - tk) / .38))
    if navn == 'afvist': kk = 1 - .55 * ud(u / .35)
    sn = navn if navn != 'kort' else 'kort'; cif = min(4, int(u / max(.05, (naeste - t0) * .8) * 4) + 1) if navn == 'pin' else 4; tast = '3917'[min(3, cif - 1)] if navn == 'pin' and (u * 9) % 1 < .6 else None; m = 0; ud1 = 1.
    if navn == 'penge': m = min(n, 1 + int(u / pr)); ud1 = ud((u - (m - 1) * pr) / .16) if m < n or u < n * pr + .16 else 1.
    tegn(c, x, y, b, sn, u, kort_k=kk if kk < .985 else 0., sedler=m, ud_=ud1, vaerdi=vaerdi, aaben=ud(u / .1) if navn == 'penge' else 0., tast=tast, cifre=cif, beloeb=beloeb, **k)

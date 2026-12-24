"""Piñataer og papirflag (fra videoen "Rica").

Enhver tegning, ethvert logo, ikon, billede eller ord bliver en piñata med tusindvis af crepestrimler. Den svinger i en snor, bliver slået med en pind og
går i stykker på slaget, så konfetti, slik eller danske sedler vælter ud. Ordene er skåret i farvede papirflag, og bogstaverne falder ud, når de bliver sunget.

    import pinata                                                        # template/ting skal ligge i sys.path
    F = pinata.lav_logo('whatsapp')                                      # eller lav_tegning(w, h, f), lav_billede(rgba), lav_ord('RICA'), pinata.lama() ...
    pinata.haeng(c, F, 540, 900, t, slag=(1.0, 1.6), brud=2.25, slik='penge')     # pinden slår på 1,0 og 1,6, og den springer på 2,25
    pinata.raekke(c, (('Mami', .5), ('rica', 1.0)), 150, t)              # et flag pr. ord
    pinata.klip(c, 'rapper_fri.png', 'NAVN', 540, 330, t, 1.2)           # rapperen som papirklip på sit eget flag

c er et skia-lærred i 1080 x 1920, t er sekunder, og hvert billede kan tegnes alene. lys = DAG, GYLDEN eller NAT.
Har videoen en numpy-motor i lineært lys, så brug klasserne direkte: Haeng(F, x, y).tegn(I, t, lys) · Raekke(ord, y).tegn(I, t, lys) · pind(I, t, t0, x, y) · knald(I, t, t0, x, y).

Færdige piñataer: edderkop naal doer mobil whatsapp bil fly papegoeje kuffert hus skoert spoerg tommel oejne chili solen salsaglas lama aesel oe(bid) lam flaske sans(0-4) haand hjerte plus boble.
Eksempel: python3 eksempel/pinata_proeve.py ark.jpg"""
from .dele import *
from . import dele as _d, fest as _f
lav_tegning = form                                                               # (bredde, højde, f(c), D=tykkelse, pude=hvor rund) - kald .knus(18, 5) bagefter, hvis den skal kunne gå i stykker
lav_ord = _d.ordform                                                             # ('RICA', '#ff2f8e', px=430): én farve pr. bogstav er lettest at læse


@functools.lru_cache(None)
def lav_logo(navn, b=600, D=110, stykker=18):
    """et ægte logo fra maerker.py som piñata"""
    import maerker; h = int(b * maerker.hoejde(navn) / 1000) if maerker.hoejde(navn) > 10 else int(b * maerker.hoejde(navn)); return form(b + 16, h + 16, lambda c: logo(c, navn, b / 2 + 8, h / 2 + 8, b, skygge=None), D=D).knus(stykker, 5)


def lav_billede(rgba, b=640, D=110, stykker=18, **k):
    """et udklip (h, w, 4 i 0-255, RGBA med gennemsigtig baggrund) som piñata"""
    a = np.asarray(rgba); a = cv2.resize(a, (b, int(b * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_AREA).astype(f32) / 255; return Form(np.pad(a, ((8, 8), (8, 8), (0, 0))), D=D, **k).knus(stykker, 5)


def haeng(c, F, x, y, t, sk=1., slag=(), brud=None, slik='blandet', lys=DAG, om=(0., 0.), kraft=1., th=0., spin=0., vug=.035, snor=1500., pinden=True, konfetti=420, antal=16, seed=5):
    """hele nummeret: piñataen i snoren, pinden på hvert slag (skiftevis fra højre og venstre), og på brud springer den. slik = 'blandet', 'penge', 'chupa', 'mm', 'bjoern' eller None. om = hvor pinden rammer, målt fra midten"""
    T = list(slag) + ([brud] if brud is not None else []); side = lambda i: 1 if i % 2 == 0 else -1; hx, hy = x + om[0] * sk, y + om[1] * sk
    H_ = Haeng(F, x, y, sk, L=snor, slag=[(z, -side(i), om[0], om[1]) for i, z in enumerate(slag)], th=th, spin=spin, vug=vug, brud=brud, om=om, kraft=kraft, seed=seed)
    def g(I):
        H_.tegn(I, t, lys)
        if brud is not None: knald(I, t, brud, hx, hy, konfetti, kraft, seed, slik or 'blandet', antal if slik else 0, lys=lys)
        if pinden:
            for i, z in enumerate(T): slagglimt(I, t, z, hx, hy); pind(I, t, z, hx, hy, side(i), lys=lys)
    paa(c, g)


@functools.lru_cache(64)
def _raekke(ord_, y, farver, k): return Raekke(list(ord_), y, farver, **dict(k))
def raekke(c, ord_, y, t, farver=('pink', 'lilla', 'blaa', 'groen', 'roed'), lys=DAG, vind=1., sving=0., braend=None, **k):
    """en snor med papirflag, ord_ = ((ord, tid), ...). Rækken fylder selv bredden (bred=990), og fs er den største skrift"""
    R = _raekke(tuple(map(tuple, ord_)), y, tuple(farver), tuple(sorted(k.items()))); paa(c, lambda I: R.tegn(I, t, lys, vind=vind, sving=sving, braend=braend))


def klip(c, fil, navn, x, y, t, t0, farver=('#1348dc', '#9cc4ff', '#4a86f5'), udsnit=(.1, 0., .8), graenser=None, gamma=None, lys=DAG, sk=1., rul=0.):
    """rapperen som papirklip på et stort flag, der bliver skåret frem fra t0. Personen er aldrig selv en piñata, og pinden rammer aldrig flaget"""
    F = _d.portraet(fil, navn, tuple(farver), tuple(udsnit), graenser, gamma); paa(c, lambda I: (snoren(I, -60, y, W + 60, y, 24, 5.), F.vis(I, x, y + 18, t, (t0, t0 + .08, t0 + .16, t0 + .30), lys, sk=sk, rul=rul)))

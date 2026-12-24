"""Piñata-pakken på ét ark: python3 pinata_proeve.py ark.jpg"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np, cv2, skia, pinata as p


def billede(f, t, bund='#7fb7e6'):
    S = skia.Surface(p.W, p.H); c = S.getCanvas(); q = skia.Paint(); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, p.H)], [skia.Color(*[int(bund[i:i + 2], 16) for i in (1, 3, 5)]), skia.Color(236, 206, 170)])); c.drawRect(skia.Rect.MakeWH(p.W, p.H), q); f(c, t); return S.toarray()[..., 2::-1]


def slaget(c, t):                                                              # et logo bliver slået to gange og går i stykker
    p.haeng(c, p.lav_logo('whatsapp', 620), 540, 950, t, slag=(.5, 1.1), brud=1.7, slik='penge'); p.raekke(c, (('hun', .1), ('skriver', .3)), 150, t)
def ordene(c, t):                                                              # ét bogstav pr. slag
    [p.haeng(c, p.lav_ord(b, f, 430), x, 900, t, .8, brud=.4 + i * .3, konfetti=160, antal=5, pinden=False, slik='mm', vug=.05) for i, (b, f, x) in enumerate((('R', '#ff2f8e', 165), ('I', '#ffc91f', 372), ('C', '#27c24c', 592), ('A', '#10b8c9', 868)))]
def dyrene(c, t):
    p.haeng(c, p.lama(), 330, 900, t, .72, slag=(.6,), pinden=False, lys=p.GYLDEN); p.haeng(c, p.aesel(), 780, 1000, t, .66, slag=(.9,), pinden=False, lys=p.GYLDEN); p.raekke(c, (('mig', .2), ('og', .4), ('dig', .6)), 1330, t, ('orange', 'tyrk', 'groen'), p.GYLDEN)
def ilden(c, t):
    p.haeng(c, p.chili(), 540, 950, t, slag=(.4,), lys=p.NAT); p.raekke(c, (('mand', .1), ('er', .2), ('varm', .4)), 170, t, ('groen', 'blaa', 'orange'), p.NAT, braend=p.kl((t - 1.) / .8))


if __name__ == '__main__':
    V = [(slaget, .45), (slaget, .55), (slaget, 1.12), (slaget, 1.72), (slaget, 1.95), (slaget, 2.4), (ordene, .35), (ordene, .8), (ordene, 1.5), (dyrene, .5), (dyrene, 1.2), (ilden, .6), (ilden, 1.4), (ilden, 1.7)]
    B = [cv2.resize(billede(f, t, '#3a3f78' if f is ilden else '#f0a878' if f is dyrene else '#7fb7e6'), (270, 480), interpolation=cv2.INTER_AREA) for f, t in V]; cv2.imwrite(sys.argv[1], np.vstack([np.hstack(B[:7]), np.hstack(B[7:])])[..., ::-1], [1, 90])

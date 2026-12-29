import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
import base,cv2,numpy as np,skaerme,skia,seddel
for navn,saldo in (('a',12.50),('b',1000000.)):
    s=skia.Surface(393*3,852*3); c=s.getCanvas(); c.scale(3,3); skaerme.danskebank(c,393,852,saldo=saldo,t=9.,poster=(('Netto',-84.95),('Shell',-400.),('Flaskepant',12.),('Lidl',-61.5)) if navn=='a' else (('Løn',1000000.),('Rolex',-98500.),('Privatjet',-450000.),('Yacht',-399000.))); a=s.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]; cv2.imwrite(f'pl/bank_{navn}.png',a)
for v in (1000,500): cv2.imwrite(f'pl/sed{v}.png',seddel.billede(v).toarray(colorType=skia.kBGRA_8888_ColorType)); print(cv2.imread(f'pl/sed{v}.png',-1).shape)

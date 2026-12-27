"""python3 ordtjek.py   de ord, der er tændt i kortest tid, før blokken er væk. Under 0,2 s: saml hele linjen i ét billede (tekst.py)"""
import film
R = sorted((round(d.til - t, 2), w, round(t, 2)) for d in film.LINJER for w, t in d.ord); print(len(R), 'ord'); [print('%.2f s  %s (%.2f)' % r) for r in R[:15]]

"""teksten: en lille linje og ét stort nøgleord. Hver række tager sine ord i rækkefølge fra ordtiderne (voc.json, sangens tid)"""
from vv import *
V = json.load(open(os.path.join(UD, 'voc.json'))); G = OR; K = dict(venter=.10)
# (linje, første ord, slut, [(ord, størrelse, ekstra)])
B_ = [
 (0, 0, 2.60, [("NÅR VI LÆG' OS I", 112, {}), ("SENG", 300, {}), ("ER DET LANGT FRA EN LUR", 96, dict(f={'LUR': G}))]),
 (1, 0, 4.52, [("DET' KOGENDE HERIND'", 112, {}), ("JA, DET' VARM", 172, dict(f={'VARM': G})), ("TEMPERATUR", 172, {})]),
 (2, 0, 6.66, [("DEN MÅDE HUN BEVÆG' SIG", 100, {}), ("DET FREMMER", 112, {}), ("NATUREN", 270, {})]),
 (3, 0, 8.84, [("KUN KIGGER MIG I", 112, {}), ("ØJNENE", 280, {}), ("SI'R: ”SVÆRGER DU SVOR?”", 92, {})]),
 (4, 0, 10.86, [("”SVÆRG, AT DU' KED", 112, {}), ("AT DE TING, SOM DU", 112, {}), ("GJORDE”", 270, {})]),
 (5, 0, 12.75, [("JEG SVÆRGER, MIN PIGE, YO", 92, {}), ("JEG GI' DIG MIT ORD", 128, dict(f={'ORD': G}))]),
 (6, 0, 15.10, [("JEG VIL GI' DIG DET HELE", 96, {}), ("HEL' VERDEN", 212, {}), ("OG MER'", 128, {})]),
 (7, 0, 16.88, [("ALT DER IKK' HAR", 112, {}), ("TID", 330, {}), ("HVA' DU TROR", 112, {})]),
 (8, 0, 18.04, [("FOR DU' MIN", 112, {}), ("BABY", 320, {})]),
 (8, 4, 20.96, [("IKK' STRESS, IKK' TÆNK", 100, {}), ("BAR' SMIL", 250, dict(f={'SMIL': G})), ("DET VÆK", 128, {})]),
 (9, 0, 22.67, [("LA' OS LIG, LA' MIG", 112, {}), ("KYS'", 330, dict(f={"KYS'": G})), ("DIG LIDT", 112, {})]),
 (9, 8, 25.20, [("LA' MIG TRYL' DIN", 112, {}), ("BIKINI", 300, {}), ("VÆK", 150, {})]),
 (10, 0, 28.94, [("HUN SI'R: JEG SKA' HOLD MIG", 88, {}), ("VÆK, LANGT VÆK", 162, {}), ("OG IKK' KOM' TÆT", 128, {})]),
 (11, 0, 30.27, [("HUN SI'R: ”HVORFOR", 112, {}), ("SIG' DET?", 230, {})]),
 (11, 5, 32.98, [("NÅR DU SI'R DET SAM'", 112, {}), ("HVA' SKA' JEG", 112, {}), ("BRUG' DET TIL?”", 168, {})]),
 (12, 0, 35.20, [("IKK' SEND MIG EN", 128, {})]),
 (13, 0, 39.60, [("HUN SI'R, DET' DÉT SAM'", 96, {}), ("JEG LOVER HENDE", 112, {}), ("HVER EVIG ENESTE", 136, dict(f={})), ("GANG", 250, {})]),
 (14, 0, 43.10, [("MEN NÅR VI ENDELIG ER", 104, {}), ("SAMMEN", 280, dict(f={'SAMMEN': G}))]),
 (15, 0, 46.86, [("HUN KIG' PÅ MIG", 112, {}), ("HUN HOLD OM MIG", 150, {}), ("SOM OM AT DET'", 104, {}), ("SIDSTE GANG", 184, {})]),
 (16, 0, 53.06, [("FOR DU VED GODT, AT", 112, {}), ("VI' VARM'", 236, dict(f={"VARM'": G})), ("VI' VARM' ", 236, dict(f={"VARM'": G})),]),
 (16, 9, 53.98, [("NÅR VI'", 190, {})]),
]
def byg():
    U = []; STORE = 200; sidst = 0.
    for li, w0, til, rk in B_:
        i = w0; R = []
        for s, st, ek in rk:
            o = [(w, V[li][i + j][1] - S0) for j, w in enumerate(s.split())]; i += len(o); R.append(dict(ord=o, st=st, til=til, ind='slag' if st >= STORE else 'ton', **{**K, **ek}))
        f0 = R[0]['ord'][0][1]; fra = max(f0 - .20, min(sidst + .14, f0 - .03)); sidst = til
        for r in R: r['fra'] = max(fra, r['ord'][0][1] - .9)
        U += stak(190, *R, luft=24)
    return U
LIN = byg()
ORDENE = [(o, t, q.til) for q in LIN for o, t in q.ord]
if __name__ == '__main__':
    n = {li: 0 for li in range(17)}
    for li, w0, til, rk in B_: n[li] = w0 + sum(len(s.split()) for s, *_ in rk); print(f'{til:6.2f}', ' / '.join(s for s, *_ in rk))
    for li in range(17): print('linje', li, 'ord brugt', n[li], 'af', len(V[li])) if n[li] != len(V[li]) else None
    for o, t, til in ORDENE:
        if til - t < .32: print('kort:', o, round(t, 2), round(til - t, 2))

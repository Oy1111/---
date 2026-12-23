"""Tekstsider: (øverste y, tone, ud-tid, ud-type, rækker). Et ord = (linje, nr) i words.L ; 'H' = versalhøjde i px ved 1080x1920.
   tone: cream = lyse ord (mørk bund), ink = mørke ord (lys bund). K-ord har egen 3D-tone."""
from words import L
def r(H,*w,**k): return dict(H=H,w=w,**k)
P=[
 dict(y=150,tone='cream',out=2.12,rows=[r(100,(0,0)),r(205,(0,1))]),
 dict(y=128,tone='cream',out=3.20,rows=[r(100,(0,2)),r(235,(0,3))]),
 dict(y=650,tone='cream',out=5.70,rows=[r(150,(1,0),(1,1),(1,2)),r(88,(1,3),(1,4),(1,5),(1,6),(1,7),(1,8))]),
 dict(y=170,tone='ink',out=6.86,rows=[r(285,(1,9))]),
 dict(y=165,tone='ink',out=9.20,rows=[r(150,(2,0),(2,1),(2,2)),r(270,(2,3)),r(125,(2,4),(2,5),(2,6))]),
 dict(y=120,tone='cream',out=11.40,rows=[r(92,(3,0),(3,1)),r(205,(3,2)),r(165,(3,3),(3,4),(3,5))],kt='light',split=True),
 dict(y=92,tone='ink',out=12.80,rows=[r(88,(3,6),(3,7),(3,8)),r(235,(3,9))],split=True),
 dict(y=215,tone='ink',out=14.32,rows=[r(135,(4,0),(4,1),(4,2))],skip=[(4,3)]),
 dict(y=215,tone='ink',out=15.80,rows=[r(135,(4,4),(4,5),(4,6))],skip=[(4,7)]),
 dict(y=120,tone='cream',out=17.16,rows=[r(165,(5,0),(5,1)),r(180,(5,2)),r(92,(5,3),(5,4))]),
 dict(y=130,tone='cream',out=17.84,rows=[r(195,(5,5),(5,6)),r(195,(5,7),(5,8))]),
 dict(y=96,tone='ink',out=18.74,rows=[r(285,(5,9))],kt='dark'),
 dict(y=88,tone='ink',out=20.26,rows=[r(94,(6,0),(6,1),(6,2)),r(240,(6,3))]),
 dict(y=88,tone='ink',out=21.80,rows=[r(94,(6,4),(6,5),(6,6)),r(240,(6,7))],kt='gold'),
 dict(y=110,tone='cream',out=23.13,rows=[r(165,(7,0),(7,1)),r(180,(7,2)),r(92,(7,3),(7,4))],sk='w',dyb=1.3),
 dict(y=110,tone='cream',out=24.23,how='cut',rows=[r(165,(7,5),(7,6),(7,7)),r(230,(7,8),(7,9))],kt='light',sk='w',split=True,dyb=1.3),
 dict(y=120,tone='cream',out=25.02,rows=[r(245,(8,0)),r(245,(8,1))],kt='gold'),
 dict(y=105,tone='cream',out=26.13,rows=[r(94,(8,2),(8,3)),r(245,(8,4)),r(94,(8,5))],kt='light'),
 dict(y=100,tone='cream',out=27.08,rows=[r(125,(9,0),(9,1),(9,2)),r(235,(9,3))],kt='light'),
 dict(y=110,tone='cream',out=27.96,rows=[r(150,(9,4),(9,5)),r(175,(9,6))]),
 dict(y=100,tone='cream',out=29.16,rows=[r(150,(9,7),(9,8),(9,9)),r(230,(9,10))],kt='light'),
 dict(y=110,tone='cream',out=30.15,rows=[r(88,(10,0),(10,1)),r(225,(10,2)),r(100,(10,3))],kt='light'),
 dict(y=112,tone='cream',out=31.03,rows=[r(142,(10,4),(10,5),(10,6)),r(225,(10,7))],kt='light'),
 dict(y=135,tone='cream',out=32.11,rows=[r(92,(10,8),(10,9)),r(180,(10,10),(10,11))]),
 dict(y=135,tone='cream',out=32.86,rows=[r(94,(11,0),(11,1)),r(200,(11,2))]),
 dict(y=110,tone='cream',out=33.98,rows=[r(140,(11,3),(11,4),(11,5)),r(205,(11,6),(11,7)),r(88,(11,8))],kt='light'),
 dict(y=120,tone='cream',out=34.90,rows=[r(150,(11,9),(11,10)),r(190,(11,11),(11,12))]),
 dict(y=115,tone='cream',out=36.20,rows=[r(180,(12,0)),r(255,(12,1))],kt='light'),
 dict(y=110,tone='cream',out=37.55,rows=[r(160,(13,0),(13,1),(13,2)),r(88,(13,3),(13,4),(13,5)),r(245,(13,6))],kt='light'),
 dict(y=140,tone='cream',out=38.24,rows=[r(150,(13,7),(13,8)),r(170,(13,9))]),
 dict(y=78,tone='cream',out=39.03,rows=[r(84,(13,10)),r(225,(13,11)),r(225,(13,12))],kt='light'),
 dict(y=110,tone='cream',out=40.53,rows=[r(88,(14,0),(14,1),(14,2)),r(165,(14,3)),r(165,(14,4),(14,5),(14,6))]),
 dict(y=100,tone='cream',out=42.42,rows=[r(235,(14,7)),r(88,(14,8),(14,9)),r(165,(14,10),(14,11))],kt='light'),
 dict(y=150,tone='cream',out=43.80,rows=[r(290,(15,0))],kt='light'),
 dict(y=135,tone='cream',out=44.46,rows=[r(170,(15,1),(15,2),(15,3)),r(100,(15,4))]),
 dict(y=1240,tone='cream',out=45.10,rows=[r(270,(15,5))],kt='light'),
 dict(y=120,tone='cream',out=45.82,rows=[r(92,(16,0),(16,1),(16,2)),r(200,(16,3))]),
 dict(y=100,tone='cream',out=46.60,rows=[r(215,(16,4),(16,5)),r(215,(16,6),(16,7),(16,8))],kt='light'),
 dict(y=100,tone='cream',out=47.92,rows=[r(150,(16,9),(16,10),(16,11)),r(180,(16,12)),r(180,(16,13),(16,14))]),
 dict(y=330,tone='ink',out=49.92,rows=[r(138,(17,0),(17,1),(17,2)),r(215,(17,3))],kt='dark',split=True,sk='w'),
 dict(y=62,tone='ink',out=54.52,rows=[r(112,(18,0),(18,1),(18,2)),r(100,(18,3),(18,4),(18,5))],skip=[(18,6),(18,7),(18,8)]),
]
def check():
    seen=set()
    for p in P:
        for q in p['rows']:
            for w in q['w']: assert w not in seen,w; seen.add(w)
        for w in p.get('skip',[])+p.get('late',[]): assert w not in seen,w; seen.add(w)
    al={(i,j) for i,l in enumerate(L) for j in range(len(l))}; print('mangler',sorted(al-seen)); last=-1
    for a,b in zip(P[:-1],P[1:]):
        t0=min(L[i][j][1] for i,j in b['rows'][0]['w']); 
        if a['out']>t0-.03: print('overlap',a['out'],t0)
if __name__=='__main__': check()

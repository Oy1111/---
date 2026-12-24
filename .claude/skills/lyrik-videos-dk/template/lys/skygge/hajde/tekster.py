"""alle linjer: hvad der staar paa muren, hvornaar og hvor stort. (linje, raekker, slut). En raekke = (ordnumre, stoerrelse, ord i farven)"""
import json,os
from stier import HA,TING,MOTOR
from mur import *
D_=json.load(open(HA+'/lyd/ordtider.json'));LI={l['k']:l for l in D_['linjer']};SLAG=D_['slag'];UD_=D_['laengde']
for k_,i_,dt in(('snak',9,-.05),('vejen',7,-.05)): LI[k_]['ord'][i_][1]+=dt
def O(k,i=0): return LI[k]['ord'][i][1]
def stak2(y,rk,til,**kw):
    U=[]
    for ord_,st,acc in rk:
        f={o:ACC for o,_ in ord_ if o in acc};q=Linje(ord_,0,st,til,f=f,max=kw.get('max',930),x=kw.get('x',540),farve=(0,0,0));q.hoej=min(1.6,kw.get('maal',300)/q.st) if acc and q.st<kw.get('maal',300) else 1.;q.falm=.12;å=any(c in 'ÅÉ' for o,_ in ord_ for c in o);y+=(26 if U else 0)+(.275*q.st*q.hoej if å else 0)+KAP*q.st*q.hoej;q.y=y;U.append(q)
    for q in U: q.fra=max(q.ord[0][1]-.25,U[0].ord[0][1]-.06)
    return U
B={}
def blok(k,y,rk,til=None,rens=None,**kw):
    r=[];
    for ids,st,acc in rk:
        if isinstance(ids,list): r.append((ids,st,list(acc)));continue
        r.append(([((rens or {}).get(i,LI[k]['ord'][i][0].upper()),O(k,i)) for i in ids],st,[x.upper() for x in acc]))
    B.setdefault(k,[]).append(dict(rk=r,til=til,y=y,kw=kw))
Y=165
blok('haand',Y,[((0,1),170,()),((2,),390,('HÅND',))],rens={2:'HÅND'},til=.86)
blok('haand',Y,[((3,4),130,()),((5,6),236,('VÆK',)),((7,8),236,('VÆK',))],rens={6:'VÆK'})
blok('jay',Y,[((0,1),300,('JAY','SEAN'))],rens={1:'SEAN'},til=3.05)
blok('jay',Y,[((2,3),150,()),((4,5),290,('RIDE',)),((6,7),290,('RIDE',))])
blok('nej',Y,[((0,),300,('KÆRLIGHED',))],rens={0:'KÆRLIGHED'},til=5.36)
blok('nej',Y,[((1,2,3),160,()),((4,5),290,('NEJ',)),((6,7),290,('NEJ',))],rens={5:'TIL'})
blok('fly',Y,[((0,1),170,()),((2,),390,('FLYET',))],til=7.88,rens={2:'FLYET'})
blok('fly',Y,[((3,),150,()),((4,),300,('HAJDE',)),((5,),300,('HAJDE',))],til=9.93,rens={4:'HAJDE'})
blok('fly',Y,[([('(HAJDE)',10.06)],330,('(HAJDE)',))],til=10.74)
blok('faar',Y,[((0,1),250,())],til=11.74,rens={0:'BABY,',1:'MAMA,'})
blok('faar',Y,[((2,3,4),165,()),((5,),370,('FÅR',))],til=13.12)
blok('ovn',Y,[((0,1),260,('BLOD',))],til=14.10,rens={1:'BLOD'})
blok('ovn',Y,[((2,3),190,()),((4,),350,('OVNEN',)),([('(HAJDE)',14.90)],150,())],til=15.50)
blok('sov',Y,[((0,1),300,('SOV',))],til=16.34,rens={1:'SOV'})
blok('sov',Y,[((2,3,4),180,()),((5,6),280,('MORGEN',))],til=17.86)
blok('vels',Y,[((0,1,2),190,()),((3,),300,('VELSIGNELSE',))],rens={0:'BABY,'})
blok('ven',Y,[((0,1),180,()),((2,3),270,('BEDSTE','VEN'))],rens={3:'VEN'},til=23.80)
blok('ven',Y,[((4,5),200,()),((6,),290,('SMILENDE',))])
blok('loyal',Y,[((0,1,2),170,()),((3,),380,('LOYAL',))],rens={3:'LOYAL'},til=26.02)
blok('loyal',Y,[((4,5),230,()),((6,7),230,())])
blok('tierne',Y,[((0,1),220,('PROBLEMER',)),((2,3),260,())],rens={3:'HAVDE'},til=28.27)
blok('tierne',Y,[((4,5,6,7,8),150,()),((9,),340,("10'ERNE",))],til=30.12)
blok('hen',Y,[((0,1,2,3),190,('HEN?',)),((4,5),230,()),((6,),300,('BEGRÆNSNINGER',))],maal=240)
blok('ring',Y,[((0,1,2,3),175,()),((4,),300,('RINGEFINGER',))],rens={4:'RINGEFINGER'},til=33.12)
blok('ring',Y,[((5,6,7),175,()),((8,),300,('LANGEFINGER',))],til=34.90)
blok('snak',Y,[((0,1,2),220,('SNAK',)),((3,4,5,6),190,()),((7,8,9),230,('RART',))],rens={2:'MIG,'},maal=230)
blok('vejen',Y,[((0,1,2,3),190,()),((4,5),290,('VEJEN',)),((6,7),200,())])
blok('piger',Y,[((0,1),220,()),((2,3,4),220,())],rens={1:'BABY,'},til=39.47)
blok('piger',Y,[((5,6),230,('PIGER',)),((7,8),260,())])
blok('kvinde',Y,[((0,1),200,()),((2,),250,('NOGENSINDE',))],til=41.80,maal=230)
blok('kvinde',Y,[((3,4),150,()),((5,),268,('KVINDE',)),((6,7),172,())],til=43.24,maal=230)
blok('fejl',Y,[((0,1,2),230,('LOYAL',))],til=44.14)
blok('fejl',Y,[((3,4,5),180,()),((6,7),290,('FEJL',))],til=45.86)
blok('dron',Y,[((0,1,2),220,())],rens={2:'LIVET,'},til=46.52)
blok('dron',Y,[((3,4),190,()),((5,),300,('DRONNING',)),((6,7),190,())],til=48.15)
ROW=list(LI)
def linjer(k):
    """faerdige Linje-ting for en sanglinje; hver blok er vaek 0,1 s foer den naeste"""
    n=ROW.index(k);naeste=O(ROW[n+1]) if n+1<len(ROW) else UD_;U=[]
    for i,b in enumerate(B.get(k,[])):
        til=b['til'] if b['til'] is not None else (B[k][i+1]['rk'][0][0][0][1]-.20 if i+1<len(B[k]) else min(naeste-.22,LI[k]['slut']+.25));sidst=max(o[1] for r in b['rk'] for o in r[0]);nk=B[k][i+1]['rk'][0][0][0][1] if i+1<len(B[k]) else naeste;fa=.12
        if til<sidst+.24: til=min(sidst+.24,nk-.075);fa=.07
        u=stak2(b['y'],b['rk'],til,**b['kw']);U+=u
        for q in u: q.falm=fa
    return U
if __name__=='__main__':
    for k in ROW:
        for q in linjer(k): print('%-7s y%4d st%4.0f x%.2f b%4.0f  til %6.2f %.2f  %s'%(k,q.y,q.st,q.hoej,q.b,q.til,q.falm,' '.join('%s@%.2f'%(o,t) for o,t in q.ord)))

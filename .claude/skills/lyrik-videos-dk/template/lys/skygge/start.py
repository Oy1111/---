"""START: én scene med skygger på en solbeskinnet væg. Kopiér den, og byg videre.
  python3 ../hent.py mappe/hent tex:white_stucco
  LYS_ROD=mappe python3 start.py ud.png 1.2          flere tider giver ét billede pr. tid: start.py ud.png .2 .6 1.2"""
from tingene import *
ORD=[('TAG',.20),('MIN',.40),('HÅND',.62)]                                      # ordtiderne fra sangen
GRIB=p((5,10,14,9),(0,12,16,10),(-6,15,18,11),(-13,18,20,12),(52,18,0,10,12))      # pege-, lang-, ring- og lillefinger: (spredt, knoled, midterled, yderled) i grader. Til sidst tommelen
def scene(t):
    S,A=vaeg('white_stucco',1.6);S,A=S.copy(),A.copy()                          # S = det, solen giver. A = det, himlen giver inde i skyggen
    V=vindue_()*palme(t,((-70,300,980,20,46,1),(1140,1760,900,-150,-30,4)),16)       # hvor solen når frem: vinduet gange palmens blade
    # F,a=kontakt(0);paa_mur(S,A,V,F,a,540,1300,15.)                                # en rigtig ting på muren: den får solen og kaster selv skygge (se oversigt.jpg)
    ham=nogle(t,[(0.,han(GRIB,-300,1220,470,0,0,90,True)),(.60,han(GRIB,322,1170,470,0,0,81,True))])   # (stilling, x, y, længde, rx, ry, rz, spejlet)
    hende=nogle(t,[(0.,hun(GRIB,1380,1000,470,0,0,-100)),(.60,hun(GRIB,790,1104,470,0,0,-94))])
    L=lyset(S,A,V*skygge([ham,hende]),MORGEN)                                       # MORGEN, DAG, VARM, GYLDEN, SOLNED eller NAT
    return tekst(L,stak(165,dict(ord=ORD[:2],st=170,til=9.,max=930),dict(ord=ORD[2:],st=390,til=9.,max=930,luft=62,f={'HÅND':ACC})),t)      # Å fylder opad, så giv linjen mere luft
if __name__=='__main__':
    for i,q in enumerate(sys.argv[2:] or ['1.2']):
        t=float(q);I=fremkald(scene(t),t,vig=.45,korn=.034,gloed=.055);maerkat(I,'POV: han rækker hånden frem',t,til=4.);vandmaerke(I);f=sys.argv[1] if i==0 else sys.argv[1].replace('.png','-%d.png'%i);gem(I,f);print(f)

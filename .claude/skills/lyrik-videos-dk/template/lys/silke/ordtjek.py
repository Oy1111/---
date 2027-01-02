"""hvert ord i sangen skal staa i billedet paa sin tid: optager alle ord_-kald fra scenerne og sammenligner med ordtiderne"""
import re, sys
T="""JEG .286 VED .486 GODT .77 HVAD .99 DU 1.21 TROEDE 1.43 DE 2.09 TANKER 2.37 I 2.87 DIT 3.05 HOVED 3.27 JEG 3.97 VED 4.19 DU 4.46 IK' 4.73 ER 4.90 DUM 5.12 BURDE 5.53 AT 5.74 HA' 5.85 MERE 6.06 END 6.31 ORD 6.58 I 6.79 MUNDEN 6.96 BRUGT 7.62 I 7.95 NAT 8.13 PÅ 8.36 AT 8.64 GLO 8.80 DET 9.48 BARE 9.75 SVÆRT 10.14 AT 10.50 TRO 10.67 SNUP 11.08 DIN 11.38 JAK' 11.62 LAV 11.84 EN 12.10 HOUDINI 12.30 DET 12.92 KUNNE 13.16 BLIVE 13.41 S 13.97 T 14.31 EN 15.31 HOUDINI 15.50 LA' 16.63 DEM 16.83 TRO 17.05 DU 17.35 BILLIG 17.57 DET 18.50 DU 18.74 VIL 18.95 UDNYT 19.18 HAR 19.65 JEG 19.90 ALTID 20.10 KU' 20.54 MÆRK 20.82 VAR 21.04 RIMELIGT 21.28 JA 22.40 DE 22.62 VIL 22.84 SNAK 23.08 OM 23.44 MIG 23.64 JEG 24.32 UD 24.55 AT 24.78 PARAGLIDE 24.94 DET 26.0 ER 26.1 SVÆRT 26.24 AT 26.6 SE 26.73 PÅ 27.0 EN 27.3 DER 27.46 BRUGER 27.66 LIVET 28.2 SOM 28.6 EN 28.93 LEG 29.16 DET 29.9 BLEVET 30.20 SENT 30.46 YEAH 30.95 DU 31.8 BLEVET 32.03 TRÆT 32.33 YEAH 32.83 HOP 33.49 BAG 33.69 PÅ 33.95 CYKLEN 34.13 JEG 34.69 KAN 34.85 VIS' 35.05 HVOR 35.30 DU 35.57 SKAL 35.73 SOVE 36.03 YEAH 36.53 DIT 37.15 BLIK 37.37 HAR 37.63 HOLDT 37.89 MIG 38.13 HEN 38.35 DERFOR 39.05 JEG 39.37 ER 39.57 BLEVET 39.71 SÅ 39.99 LÆNGE 40.19 DU 40.85 MANGLER 41.11 M 41.53 N 41.53 T 41.53 PÅ 41.77 LOMMEN 41.99 MEN 42.25 VI 42.47 TO 42.70 MANGLER 42.97 INGENTING 43.51 BUON 44.99 GIORNO 45.47 BUONGIORNO 52.40""".split()
L=[(a,float(b)) for a,b in zip(T[::2],T[1::2])]; K=open('sc1.py').read()+open('sc2.py').read()
F=[(a,float(b)) for a,b in re.findall(r"""\(['"]([A-ZÆØÅ']+)['"], (\d*\.\d+|\d+)\)""",K)]
for a,r in re.findall(r"""ord_\(B, ['"]([A-ZÆØÅ']+)['"],([^;\n]*?\bt, \d*\.\d+)""",K): F.append((a,float(r.split('t, ')[-1])))
F=[(a,b) for a,b in F]; fejl=0; brugt=set()
for a,b in L:
    q=[i for i,(x,y) in enumerate(F) if x==a and abs(y-b)<=.06 and i not in brugt]
    if not q: fejl+=1; print('MANGLER',a,b,[y for x,y in F if x==a])
    else: brugt.add(q[0])
print('ord i sangen:',len(L),'fundet:',len(L)-fejl,'| ekstra i koden:',[F[i] for i in range(len(F)) if i not in brugt])

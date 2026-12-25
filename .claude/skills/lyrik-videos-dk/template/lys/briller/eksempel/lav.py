"""sangens udsnit som loop + ordtiderne i klippet: python3 lav.py hel.wav loop.wav"""
import json,sys,os,numpy as np,soundfile as sf
S0,N=24.585,1656; T=N/30; y,sr=sf.read(sys.argv[1]); a=int(round(S0*sr)); n=int(round(T*sr)); u=y[a:a+n].copy(); k=int(.035*sr); r=np.linspace(0,1,k)[:,None]; u[-k:]=u[-k:]*np.cos(r*np.pi/2)+y[a-k:a]*np.sin(r*np.pi/2); sf.write(sys.argv[2],u,sr)
R='''Følelsen .10 er .80 der .98 næsten 1.30 Kald 3.12 det 3.40 en 3.54 letning 3.76 Man 4.34 er 4.52 pilot 4.64 ska 5.16 nok 5.34 sørge 5.52 for 5.76 besætning 5.92 Ska 7.47 nok 7.63 sørge 7.89 for 8.19 vi 8.29 højt 8.51 op 8.82
Ka 9.00 ikk 9.13 engang 9.22 åbn 9.41 min 9.55 øjn 9.83 op 9.98 der 10.17 så 10.35 meget 10.57 røg 10.80 herinde 11.02 Hun 12.41 begynder 12.51 at 12.89 hive 12.97 sin 13.13 trøje 13.31 op 13.60 begynder 13.80 at 14.13 tage 14.21 sit 14.35 tøj 14.53 af 14.66
Jeg 14.90 siger 14.99 fuck 15.08 det 15.23 lad 15.42 os 15.50 bare 15.57 gøre 15.71 det 15.89 herinde 16.05 Alting 16.63 kun 16.97 ros 17.24 Altid 17.72 ur 18.24 på 18.46 kald 18.84 det 19.12 en 19.20 hypnose 19.40 Mad 20.04 ting 20.30 psykose 20.52
Chocolate 21.28 mushrooms 21.80 lastbil 22.46 futtog 22.98 Alting 23.74 spind 24.18 nu 24.50 Tyfon 24.88 gatling 25.46 glycon 26.00 Rapting 26.67 gyros 27.20 Hun 27.83 vil 27.95 gern 28.09 ha 28.23 matching 28.49 sutsko 28.95 Fat 29.69 det 29.97 nu 30.19 bro 30.33
Vi 30.63 stable 30.83 kun 31.33 flous 31.53 Skys 31.95 det 32.31 stand 32.55 at 32.89 vi 32.97 bruge 33.15 nogle 33.37 Flytilstand 33.85 de 34.55 ka 34.69 ikk 34.81 ringe 34.99 til 35.23 min 35.36 Dryp 35.58 dryp 35.86 splash 36.14 ingen 36.58 vandpyt 36.82 gummistøvle 37.34
De 37.94 ska 38.04 ikk 38.18 tale 38.34 til 38.56 mig 38.66 hvis 38.88 de 38.98 ikk 39.08 tale 39.24 til 39.46 mig 39.56 uden 39.78 at 39.90 vrøvl 40.04 Hun 40.38 vil 40.50 dans 40.70 med 40.96 mig 41.06 jeg 41.28 forsvandt 41.40 fra 41.82 hende 41.98 uden 42.18 at 42.32 prøve 42.44
Jeg 42.78 var 42.90 bash 43.06 på 43.34 de 43.50 cali 43.64 packs 43.96 øjn 44.28 rosenrøde 44.54 Du 45.10 ved 45.22 jamz 45.44 altid 45.80 med 46.05 det 46.17 gang 46.36 maler 46.65 byen 46.90 rød 47.22 Trykker 47.53 sedel 47.83 som 48.13 et 48.28 tastatur 48.43 har 49.03 computer 49.17 med 49.62
Suser 49.88 stadig 50.23 nye 50.59 fælge 50.81 og 51.08 putter 51.17 nye 51.47 hjul 51.67 på 51.86 slæden 51.98 Hundred 52.36 packs 52.69 man 52.98 har 53.09 flere 53.25 pakker 53.55 end 53.80 under 53.89 juletræet 54.13'''
q=R.split(); O=[[q[i],float(q[i+1])] for i in range(0,len(q),2)]
for a,b in zip(O,O[1:]): assert b[1]>a[1],(a,b)
json.dump(O,open(os.path.dirname(os.path.abspath(__file__))+'/ord.json','w'),ensure_ascii=False); print(len(O),len(u)/sr)

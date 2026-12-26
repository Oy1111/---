"""sangens udsnit som loop og ordtiderne: python3 lav.py sang.wav -> loop.wav og ord.json (tider fra klippets start)
23 takter ved 100 slag i minuttet = 55,2 s = 1656 billeder: hele vers 1 og omkvaedet. 1 slag = 18 billeder"""
import json,sys,os,numpy as np,soundfile as sf
S0,NB=9.63,1656; T=NB/30; HER=os.path.dirname(os.path.abspath(__file__))
O="""Hun 10.26 ka 10.42 godt 10.52 lide 10.74 fangeleg 10.88 ligesom 11.42 Tom 11.72 og 11.94 Jerry 12.10
Vil 12.72 ha 12.82 hendes 12.94 opmærksomhed 13.14 men 13.72 prøver 13.88 ik 14.22 ihærdigt 14.38
Gir 15.12 hende 15.22 ik 15.40 for 15.52 mange 15.68 komplimenter 15.94 det 16.56 hun 16.70 vant 16.88 til 17.18
Jeg 17.80 vil 17.94 nødig 18.10 gi 18.40 hende 18.54 alt 18.72 for 18.84 meget 18.98 ansigt 19.41
For 20.62 hun 20.82 har 20.96 nok 21.16 af 21.49 det 21.57
Hendes 21.83 x 22.07 fyr 22.21 har 22.33 2 22.55 telefoner 22.81 der 23.37 opladte 23.61
Så 24.31 hun 24.41 har 24.55 set 24.73 lidt 24.99 af 25.17 hvert 25.29
Jeg 25.69 vil 25.79 bare 25.93 gerne 26.07 ha 26.21 hendes 26.33 ben 26.55 op 26.83 i 26.95 vejret 27.05
Og 27.30 få 27.43 hende 27.53 til 27.69 at 27.89 miste 27.99 vejret 28.31
Få 29.67 hende 29.79 til 29.95 at 30.09 tænke 30.17 på 30.37 nogle 30.45 andre 30.71 ting 30.93
Hun 31.38 har 31.48 brug 31.58 for 31.78 en 31.90 der 32.04 ka 32.16 forandre 32.36 hende 32.86
Rapper 33.16 med 33.44 et 33.58 dranker 33.68 gen 34.14
Og 34.60 med 34.72 fis 34.90 i 35.22 kasketten 35.30
Alt 36.12 for 36.28 mange 36.44 falske 36.70 jeg 37.08 ku 37.18 vise 37.44 hende 37.68 en 37.84 ægte 38.02
Og 38.84 jeg 38.97 tror 39.10 at 39.33 hun 39.42 er 39.57 villig 39.73 til 40.03 at 40.21 åbne 40.35 op 40.71
Hendes 41.03 øjne 41.27 siger 41.51 at 41.71 jeg 41.79 ska 41.89 gå 42.15 amok 42.31
Hun 42.61 plejer 42.77 ik 43.03 ku 43.13 tåle 43.40 folk 43.73
Og 44.30 det 44.40 ligner 44.52 at 44.81 de 45.00 andre 45.14 de 45.36 ska 45.45 fjerne 45.71 sig 46.00
For 46.59 det 46.71 ligner 46.87 at 47.21 hun 47.31 nyder 47.45 at 47.73 jeg 47.90 er 48.10 her 48.30
For 51.34 det 51.52 ligner 51.70 at 52.00 hun 52.11 nyder 52.30 at 52.60 jeg 52.73 er 52.98 her 53.45
Ja 56.02 det 56.19 ligner 56.43 at 56.80 hun 56.94 nyder 57.20 at 57.55 jeg 57.72 er 57.98 her 58.30
For 60.80 det 61.10 ligner 61.40 at 61.70 hun 61.85 nyder 62.10 at 62.60 jeg 62.85 er 63.22 her 63.72"""
y,sr=sf.read(sys.argv[1]); a=int(round(S0*sr)); n=int(round(T*sr)); u=y[a:a+n].copy(); k=int(.035*sr); r=np.linspace(0,1,k)[:,None]
u[-k:]=u[-k:]*np.cos(r*np.pi/2)+y[a-k:a]*np.sin(r*np.pi/2); sf.write(HER+'/loop.wav',u,sr)
U,L=[],[0]
for l in O.split('\n'): q=l.split(); U+=[[q[i],round(float(q[i+1])-S0,3)] for i in range(0,len(q),2)]; L.append(len(U))
for p,q in zip(U,U[1:]): assert q[1]>p[1],(p,q)
json.dump({'ord':U,'linje':L,'T':T},open(HER+'/ord.json','w'),ensure_ascii=False); print(len(U),'ord',T,'s',NB,'billeder',len(L)-1,'linjer')
e=lambda s,d=.4:round(20*np.log10(np.sqrt((s[:int(d*sr)]**2).mean())+1e-9),1); print('styrke start',e(u),'slut',e(u[-int(.4*sr):]),'| i sangen efter slut',e(y[a+n:]))

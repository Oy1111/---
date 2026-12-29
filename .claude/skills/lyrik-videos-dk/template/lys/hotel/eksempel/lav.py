"""sangens udsnit som loop og ordtiderne: python3 lav.py -> loop.wav, ord.json. 28 takter ved 118,96 slag = 56,5 s: anden halvdel af omkvaed 1, hele vers 2, broen og de foerste fire takter af omkvaed 3. Den ene ekstra takt foer omkvaed 3 er klippet ud"""
import json, numpy as np, soundfile as sf
S0,SP,SKIP,T=57.40,106.13,2.0056,56.5
O="""Outside 57.88 street 59.62 lights 60.27
Hotel 61.75 kom 63.27 og 63.53 se 63.73 mig 64.30
Shen 65.72 Mao 66.31 fuck 67.29 et 67.62 penthouse 67.78
I 69.40 burd' 69.58 allesammen 70.00
Tage 71.33 noget 71.60 ansvar 72.00
Direkte 73.09 ud 74.03 ad 74.52 motorvejen 74.88
Overgearet 75.99 borderline 76.91
Vi 77.92 stod 78.31 ude 78.81 i 79.25 solen 79.39
Selvom 79.93 det 80.44 var 80.72 hårdt 80.96 arbejde 81.28
Du 81.71 faldt 81.93 som 82.43 en 82.77 meteor 82.94
Landede 83.97 hernede 84.47 på 85.21 jorden 85.48
Ramt' 86.00 mig 86.48 med 86.74 blinde 86.94 ord 87.66
Jeg 88.04 fik 88.24 så 88.51 meget 88.76 indenbords 89.13
Uforsvarlig 90.59
Tendenser 92.26 jeg 93.28 har 93.51 dem 93.80
Vi' 94.52 så 94.81 farlige 95.54
Sidste 96.06 timer 96.55 var 97.10 så 97.30 poppin' 97.54
Telefonen 98.58 larmede 99.59
Ka' 100.11 ikk' 100.33 mærk' 100.59 min 100.87 sjæl 101.05 og 101.44 arme 101.78
Du 102.60 vil 102.88 gerne 103.15 ha' 103.50 mig 103.72 men 104.14 jeg 104.41 ta'r 104.63 den 104.89 hele 105.12 vejen 105.66
Outside 108.30 street 110.08 lights 110.70
Hotel 112.21 kom 113.71 og 113.97 se 114.16 mig 114.74"""
y,sr=sf.read('../mix44.wav'); v,_=sf.read('voc.wav'); ix=lambda a:int(round(a*sr)); k=ix(.012); r=np.linspace(0,1,2*k)[:,None]
A=y[ix(S0):ix(SP)+k].copy(); n=ix(T); B=y[ix(SP+SKIP)-k:ix(SP+SKIP)-k+n]; A[-2*k:]=A[-2*k:]*np.cos(r*np.pi/2)+B[:2*k]*np.sin(r*np.pi/2); u=np.r_[A,B[2*k:]][:n]
q=ix(.42); f=np.linspace(1,0,q)[:,None]**1.3; a=ix(SP)-ix(S0); u[a:a+q]+=v[ix(SP):ix(SP)+q]*f*np.clip(np.arange(q)/k,0,1)[:,None]*.9      # halen af "vejen"
k=ix(.035); r=np.linspace(0,1,k)[:,None]; u[-k:]=u[-k:]*np.cos(r*np.pi/2)+y[ix(S0)-k:ix(S0)]*np.sin(r*np.pi/2)
print('top',abs(u).max()); u/=max(1,abs(u).max()/.99); sf.write('loop.wav',u,sr)
U,L=[],[]
for l in O.split('\n'):
    p=l.split(); L.append(len(U)); U+=[[p[i],round(float(p[i+1])-S0-(SKIP if float(p[i+1])>SP else 0),3)] for i in range(0,len(p),2)]
for a,b in zip(U,U[1:]): assert b[1]>a[1],(a,b)
bar=2.01753; b0=57.725-S0; json.dump(dict(ord=U,linje=L+[len(U)],T=T,slag=[round(b0+i*bar/4,3) for i in range(112)]),open('ord.json','w'),ensure_ascii=False)
for i,l in enumerate(L): print(i,' '.join('%s %.2f'%tuple(w) for w in U[l:(L+[len(U)])[i+1]]))

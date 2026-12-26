"""sangens udsnit som loop og ordtiderne: python3 lav.py hel.wav -> loop.wav og ord.json (tider fra klippets start)
32 takter à 1,66667 s (144 slag i minuttet) = 53,333 s. Anden halvdel af omkvædet og hele vers 1. Omkvædet kommer selv igen præcis dér"""
import json, sys, os, numpy as np, soundfile as sf
S0, T = 27.700, 32 * 5 / 3; HER = os.path.dirname(os.path.abspath(__file__))
O = """Alle 27.81 jeg 28.15 er 28.25 sammen 28.51 med 28.93 de' 29.25 hele 29.54 vejen 29.78|Jeg 31.05 har 31.30 det 31.45 så 31.70 godt 31.87 du 32.07 ska' 32.23 ikk' 32.53 tænk' 32.69 på 32.89 mig 33.13
Ah, 33.34 ah-ah, 34.02 ved 35.05 godt, 35.39 hvad 35.59 de' 36.05 efter 36.33|De 37.25 ka' 37.45 li' 37.71 os, 38.01 for 38.11 livsstilen 38.27 er 38.99 så 39.11 ekstra 39.53
Jeg 40.21 ka' 40.39 vis' 40.61 dig, 40.83 hvor'n 40.99 man 41.25 lever, 41.45 alle, 41.95 jeg' 42.09 med, 42.31 de 42.55 har 42.76 det 42.94 godt 43.12
Jeg 43.32 plejed' 43.48 ikk' 44.06 at 44.22 ha' 44.36 noget, 44.52 men 44.77 jeg 44.98 fik 45.15 det, 45.35 jeg 45.63 ga' 45.79 aldrig 46.13 op 46.53
Lig'meget, 46.87 hvor 47.25 vi 47.47 går, 47.71 er 48.21 der 48.29 altid 48.55 meget 48.94 snak 49.36 om 49.66 os 49.86|Men 50.38 de 50.60 vil 50.80 altid 51.10 snak', 51.56 når 52.29 man 52.45 har 52.75 det 52.91 godt 53.11
Designer 53.35 sidder 53.91 på 54.31 mig, 54.53 som 54.77 det' 54.95 skræddersyet 55.17|Alt, 57.01 jeg 57.33 gør, 57.69 gør 58.09 det 58.29 for 58.51 min 58.69 egen 59.00 by 59.35
Vi 59.75 har 59.95 gjort 60.17 alting, 60.77 så 61.43 det' 61.61 aldrig 61.94 nyt 62.30|Jeg 63.14 har 63.45 altid 63.64 været 63.94 mig 64.14 selv, 64.32 jeg 64.81 har 65.08 aldrig 65.28 snydt 65.51
Nej, 66.23 nej, 66.47 nej, 66.69 nej, 66.87 okay 67.57|Mine 68.92 nætter 69.36 kører 69.74 i 70.10 ring 70.20
Jeg 71.42 har 71.55 damer, 71.81 jeg 72.27 har 72.42 venner, 72.67 ka' 73.09 ikk' 73.29 klage 73.47
Jeg 74.81 har 75.01 ting, 75.17 som 75.43 jeg 75.63 skal 75.77 nå, 76.07 jeg 76.29 har 76.47 en 76.69 plan 76.85|Den 78.10 her 78.32 livsstil 78.56 var 79.14 alt, 79.27 hvad 79.48 jeg 79.80 vil' 79.98 ha' 80.20"""
y, sr = sf.read(sys.argv[1]); a = int(round(S0 * sr)); n = int(round(T * sr)); u = y[a:a + n].copy(); k = int(.035 * sr); r = np.linspace(0, 1, k)[:, None]
u[-k:] = u[-k:] * np.cos(r * np.pi / 2) + y[a - k:a] * np.sin(r * np.pi / 2); sf.write(HER + '/loop.wav', u, sr)
U, L = [], [0]
for l in O.replace('\n', '|').split('|'): q = l.split(); U += [[q[i], round(float(q[i + 1]) - S0, 3)] for i in range(0, len(q), 2)]; L.append(len(U))
for p, q in zip(U, U[1:]): assert q[1] > p[1], (p, q)
json.dump({'ord': U, 'linje': L, 'T': T}, open(HER + '/ord.json', 'w'), ensure_ascii=False); print(len(U), 'ord', T * 30, 'billeder')
b = int(round((S0 + T) * sr)); q = 3 * sr; A, B = y[a:a + q].mean(1), y[b:b + q].mean(1); best = max((float(np.corrcoef(A[400:-400], B[400 + d:len(B) - 400 + d])[0, 1]), d) for d in range(-300, 301, 4)); print('samme sted 32 takter senere: korrelation %.2f ved %.1f ms' % (best[0], best[1] / sr * 1000))

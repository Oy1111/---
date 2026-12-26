"""sangens udsnit som loop og ordtiderne: python3 lav.py hel.wav -> loop.wav og ord.json (tider fra klippets start)
24 takter ved 102 slag i minuttet = 56,47 s: anden halvdel af vers 1, "Siden vi var små", "Hvem vil ikk'", "Forstår du" og omkvædet"""
import json, sys, os, numpy as np, soundfile as sf
S0, NB = 21.750, 1694; T = NB / 30; HER = os.path.dirname(os.path.abspath(__file__))
O = """Frisk 21.87 klippet 22.32 dejlig 22.87 brun 23.49
Müsteri 24.32 tripper 24.85 på 25.26 telefon 25.47
Tjen 26.52 dine 26.92 skejs 27.17 glem 27.77 skol' 28.22
Frem 28.97 med 29.20 smilet 29.42 og 29.82 ikk' 29.98 stol 30.11 på 30.45 nogen 30.73
Hold 31.31 dig 31.53 til 31.70 side 31.88 for 32.15 det' 32.34 nu 32.53 det 32.73 begynder 32.92
Hold 33.70 dig 33.92 tilbage 34.09 og 34.71 slip 34.82 for 35.07 din' 35.22 synder 35.44
Vågn 36.32 op 36.72 og 37.13 be' 37.24 dine 37.49 bønner 37.83
Fortiden 38.39 er 38.87 grim 39.00 fremtiden 39.56 er 40.07 kønner' 40.19
Siden 41.16 vi 41.54 var 41.69 små 41.85 siden 42.38 vi 42.75 var 42.89 små 43.04
Har 43.41 vi 43.55 drømt 43.68 om 44.15 boksen 44.31 ja 45.19 ja 45.49
Siden 45.90 vi 46.27 var 46.42 små 46.58 siden 47.08 vi 47.43 var 47.58 små 47.75
Men 48.08 blev 48.23 hurtig 48.45 voksen 49.02 ja 49.92 ja 50.23
Hvem 50.62 vil 50.93 ikk' 51.16 være 51.34 rig 51.61 fortæl 51.95 mig 52.32
Hvem 52.50 vil 52.69 ikk' 52.93 løbe 53.13 fra 53.36 politi 53.66 fortæl 54.20 mig 54.55
Så 54.85 de 55.16 mødtes 55.41 klokken 55.97 ni 56.49
Masken 57.19 på 57.77 de 58.20 rykker 58.41 ti 58.83 ja 59.26 ja 59.51
Forstår 59.94 du 60.33 hva' 60.44 jeg 60.61 siger 60.78
De 61.18 små 61.32 fra 61.56 kvarteret 61.69 de 62.35 vifter 62.52 med 62.93 9'er 63.11 ja 63.45 ja 63.72
Forstår 64.69 du 65.06 hva' 65.17 jeg 65.33 siger 65.49
De 65.88 små 66.02 fra 66.27 kvarteret 66.40 de 67.05 vifter 67.22 med 67.64 9'er 67.79 ja 68.12 ja 68.40
Na 70.00 na 70.18 na 70.47 na 70.60 na 70.75 na 71.00 na 71.18
Vi 71.62 venter 71.87 på 72.31 solskin 72.50
Na 73.94 na 74.24 na 74.57 na 74.87 na 75.17 na 75.45 na 75.87
Så 76.30 vi 76.57 ka' 76.76 gå 76.94 hårdt 77.28 ind 77.92"""
y, sr = sf.read(sys.argv[1]); a = int(round(S0 * sr)); n = int(round(T * sr)); u = y[a:a + n].copy(); k = int(.035 * sr); r = np.linspace(0, 1, k)[:, None]
u[-k:] = u[-k:] * np.cos(r * np.pi / 2) + y[a - k:a] * np.sin(r * np.pi / 2); sf.write(HER + '/loop.wav', u, sr)
U, L = [], [0]
for l in O.split('\n'): q = l.split(); U += [[q[i], round(float(q[i + 1]) - S0, 3)] for i in range(0, len(q), 2)]; L.append(len(U))
for p, q in zip(U, U[1:]): assert q[1] > p[1], (p, q)
json.dump({'ord': U, 'linje': L, 'T': T}, open(HER + '/ord.json', 'w'), ensure_ascii=False); print(len(U), 'ord', T, 's', NB, 'billeder')
b = int(round((S0 + 24 * 240 / 102) * sr)); q = 2 * sr
for f in sys.argv[2:] or [sys.argv[1]]:
    y, sr = sf.read(f); A, B = y[a:a + q].mean(1), y[b:b + q].mean(1); best = max((float(np.corrcoef(A[2000:-2000], B[2000 + d:len(B) - 2000 + d])[0, 1]), d) for d in range(-900, 901, 5)); print(f, 'samme sted 24 takter senere: korrelation %.2f ved %.1f ms' % (best[0], best[1] / sr * 1000))

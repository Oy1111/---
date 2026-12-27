"""sangens udsnit som loop og ordtiderne: python3 lav.py hel.wav -> loop.wav og ord.json (tider fra klippets start)
32 takter ved 142 slag i minuttet = 54,085 s: første omkvæd og hele vers 2. Omkvædet kommer selv igen præcis dér, så sangen looper af sig selv.
1623 billeder er 54,1 s, så lyden bliver strakt 0,03 % (15 ms i alt), og så passer billede og lyd helt sammen."""
import json, sys, os, numpy as np, soundfile as sf
S0, P, NB = 40.660, 32 * 240 / 142, 1623; T = NB / 30; K = T / P; HER = os.path.dirname(os.path.abspath(__file__))
O = """Wavy, 41.16 wavy, 41.96 nu 42.78 de 42.96 alle 43.16 copy, 43.37 paste, 43.69 ah 44.12
For 44.49 vi 44.61 startede 44.75 en 45.03 ny 45.15 wave, 45.39 ah 45.85
Set 46.19 dem 46.31 falde, 46.49 set 46.77 dem 46.93 hate, 47.09 ah 47.50
Wavy, 47.89 wavy, 48.75 stjerneskud, 49.51 det 50.12 Mercedes 50.26
Samme 51.30 farve 51.56 ligsom 51.78 Bailey 52.16
Ude 53.00 og 53.17 grind, 53.30 og 53.56 det 53.64 daily 53.75
Wavy, 54.62 wavy, 55.46 nu 56.30 de 56.47 alle 56.69 copy, 56.91 paste, 57.23 ah 57.67
For 58.03 vi 58.15 startede 58.29 en 58.55 ny 58.69 wave, 58.91 ah 59.39
Set 59.71 dem 59.87 falde, 60.03 set 60.29 dem 60.45 hate, 60.61 ah 61.02
Wavy, 61.41 wavy, 62.27 stjerneskud, 63.03 det 63.66 Mercedes 63.77
Samme 64.82 farve 65.08 ligsom 65.32 Bailey 65.68
Ude 66.52 og 66.70 grind, 66.82 og 67.08 det 67.16 daily 67.26
Så 67.94 svært 68.08 at 68.30 forstå, 68.40 så 68.84 let 69.00 at 69.16 bli' 69.26 dræbt 69.42
Ingen 69.94 tvivl, 70.17 du 70.50 kan 70.63 ende 70.79 i 70.97 en 71.03 dragt 71.13
Sender 71.57 dem 71.81 videre, 71.97 lig'som 72.39 det 72.65 fragt 72.79
Videre 73.25 på 73.51 farten, 73.67 tæller 74.09 en 74.38 stak 74.51
På 74.79 grund 74.91 af 75.11 penge, 75.25 magt, 75.43 respekt 75.65
Ud 76.23 på 76.35 post 76.51 bag 76.77 en 76.93 hæk 77.08
Når 78.10 panser 78.28 kommer, 78.62 så 78.86 det 79.00 væk 79.20
Hurtig 79.58 videre 79.84 som 80.04 en 80.16 stafet 80.24
Skubber 81.60 bølger, 82.00 wavy 82.56
Ude 83.39 på 83.51 flåden 83.64 lig'som 83.91 Navy 84.23
De 84.87 spørg 85.01 om 85.23 det 85.33 mig, 85.49 maybe 85.95
Den 86.53 Don 86.77 Dada, 87.05 hun 87.29 vil 87.46 date 87.65 me 87.89
Træk 88.43 en 88.63 slah, 88.77 det 89.01 min 89.15 løsning 89.35
Mangler 90.15 du 90.43 en? 90.61 Køb 91.02 en 91.32
Ude 91.80 på 91.94 blokken 92.10 jeg 92.44 en 92.58 høvding 92.72
Stjerneskud, 93.10 keep 93.62 on 93.82 searchin' 94.00"""
y, sr = sf.read(sys.argv[1]); a = int(S0 * sr); n = int(round(P * sr)); u = y[a:a + n].copy()
k = int(.11 * sr); r = np.linspace(0, 1, k)[:, None]; u[:k] = y[a + n:a + n + k] * np.cos(r * np.pi / 2) ** 2 + u[:k] * np.sin(r * np.pi / 2) ** 2        # de første 0,11 s er fra omkvædet 32 takter senere: samme beat, men uden halen af "jetski", og sømmen er sangens egen
m = int(round(T * sr)); x = np.arange(m) * n / m; i = np.floor(x).astype(int); w = np.vstack([u[-1:], u, u[:3]]); f = (x - i)[:, None]; p0, p1, p2, p3 = w[i], w[i + 1], w[i + 2], w[i + 3]                    # kubisk omsampling i ring
v = p1 + .5 * f * (p2 - p0 + f * (2 * p0 - 5 * p1 + 4 * p2 - p3 + f * (3 * (p1 - p2) + p3 - p0))); sf.write(HER + '/loop.wav', np.clip(v, -1, 1), sr)
U, L = [], [0]
for l in O.split('\n'): q = l.split(); U += [[q[i], round((float(q[i + 1]) - S0) * K, 3)] for i in range(0, len(q), 2)]; L.append(len(U))
for p, q in zip(U, U[1:]): assert q[1] > p[1], (p, q)
json.dump({'ord': U, 'linje': L, 'T': T}, open(HER + '/ord.json', 'w'), ensure_ascii=False); print(len(U), 'ord', len(L) - 1, 'linjer', T, 's', NB, 'billeder')

"""sangens udsnit som loop og ordtiderne: python3 lav.py hel.wav al_v0.json al_v1.json -> loop.wav og ord.json (tider fra klippets start)"""
import json, sys, os, numpy as np, soundfile as sf
S0, N = 14.59, 1656; T = N / 30; HER = os.path.dirname(os.path.abspath(__file__))          # 92 slag a 0,600 s = 23 takter = 55,2 s. Ettaler ved S0 + 2,0 + 2,4 k
y, sr = sf.read(sys.argv[1]); a = int(round(S0 * sr)); n = int(round(T * sr)); u = y[a:a + n].copy(); k = int(.035 * sr); r = np.linspace(0, 1, k)[:, None]; u[-k:] = u[-k:] * np.cos(r * np.pi / 2) + y[a - k:a] * np.sin(r * np.pi / 2); sf.write(HER + '/loop.wav', u, sr)
A = sum((json.load(open(f)) for f in sys.argv[2:4]), [])
FIX = {(0, 0): 15.10, (2, 0): 23.79, (2, 1): 24.15, (2, 2): 24.28, (2, 3): 24.38, (2, 4): 24.76, (2, 5): 25.00, (2, 6): 25.80, (2, 7): 26.08, (2, 8): 26.36, (5, 0): 32.82, (5, 1): 32.90, (5, 2): 32.98, (5, 3): 33.16, (5, 4): 33.40, (5, 5): 33.50, (5, 6): 33.86, (5, 7): 34.00, (5, 8): 34.30, (5, 9): 34.44, (5, 10): 34.62,
       (8, 8): 41.68, (9, 0): 42.50, (9, 1): 42.80, (9, 2): 43.00, (9, 3): 43.20, (9, 4): 43.42, (9, 5): 43.86, (12, 11): 52.20, (13, 0): 52.59, (13, 1): 52.86, (13, 2): 53.04, (13, 3): 53.17, (13, 4): 53.50, (13, 5): 53.78, (13, 6): 54.30}
O = [[w[0], round(FIX.get((i, j), w[1]) - S0, 3)] for i, l in enumerate(A) for j, w in enumerate(l) if FIX.get((i, j), w[1]) - S0 < T - .05]
for p, q in zip(O, O[1:]): assert q[1] > p[1], (p, q)
json.dump(O, open(HER + '/ord.json', 'w'), ensure_ascii=False); print(len(O), 'ord'); print(' '.join(f'{i}:{w}@{t:.2f}' for i, (w, t) in enumerate(O)))

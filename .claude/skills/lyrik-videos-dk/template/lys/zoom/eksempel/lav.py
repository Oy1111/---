"""sangens udsnit som loop og ordtiderne: python3 lav.py hel.wav al_v0.json al_v1.json -> loop.wav og ord.json (tider fra klippets start)
136 slag a 0,41096 s = 34 takter = 55,89 s. Vers 1, broen og det første omkvæd, ingen linje klippet"""
import json, sys, os, numpy as np, soundfile as sf
S0, SLAG = 6.55, .410959; N = round(136 * SLAG * 30); T = 136 * SLAG; HER = os.path.dirname(os.path.abspath(__file__))
y, sr = sf.read(sys.argv[1]); a = int(round(S0 * sr)); n = int(round(T * sr)); u = y[a:a + n].copy(); k = int(.035 * sr); r = np.linspace(0, 1, k)[:, None]
u[-k:] = u[-k:] * np.cos(r * np.pi / 2) + y[a - k:a] * np.sin(r * np.pi / 2); sf.write(HER + '/loop.wav', u, sr)
A = sum((json.load(open(f)) for f in sys.argv[2:4]), []); O = [[w[0], round(w[1] - S0, 3)] for l in A for w in l if w[1] - S0 < T - .05]; L = np.cumsum([0] + [len(l) for l in A]).tolist()
for p, q in zip(O, O[1:]): assert q[1] > p[1], (p, q)
json.dump({'ord': O, 'linje': L, 'T': T}, open(HER + '/ord.json', 'w'), ensure_ascii=False); print(len(O), 'ord', N, 'billeder', T); print(' '.join(f'{i}:{w}@{t:.2f}' for i, (w, t) in enumerate(O)))

"""Lyden: 14 takter + 4 takter klippet sammen, hvor ingen synger, og et loop uden hak. python3 lyd.py sang.wav ud.wav
Sangen ligger præcis på 77,5 BPM (bassen gentager sig efter to takter med lighed 0,87 ved 0,0 ms), så der skal ikke finjusteres."""
import sys, numpy as np, soundfile as sf
x, sr = sf.read(sys.argv[1]); x = x[:, :2]; TAKT = 60 / 77.5 * 4; S0, HOP, N = 37.16 - 8 * TAKT, 2 * TAKT, 1672 / 30.; n = lambda s: int(round(s * sr)); K1 = 56.29
f, g = n(.06), n(.045); u, v = np.linspace(0, 1, f)[:, None], np.linspace(0, 1, g)[:, None]; A = x[n(S0):n(K1) + f].copy(); B = x[n(K1 + HOP):n(S0 + 20 * TAKT)]
A[-f:] = A[-f:] * np.cos(u * np.pi / 2) + B[:f] * np.sin(u * np.pi / 2); Y = np.vstack([A, B[f:]]); Y[-g:] = Y[-g:] * np.cos(v * np.pi / 2) + x[n(S0) - g:n(S0)] * np.sin(v * np.pi / 2)
L, M = len(Y), n(N); t = np.linspace(0, L, M, endpoint=False); Y = np.column_stack([np.interp(t, np.arange(L), Y[:, c]) for c in (0, 1)])
print('længde før %.4f s, efter %.4f s' % (L / sr, len(Y) / sr)); sf.write(sys.argv[2], Y / max(1., np.abs(Y).max() * 1.01), sr)

"""vokalens rigtige lydstyrke i filmens tid, 120 pr. sekund -> env.npy (loopet går op)"""
import numpy as np, soundfile as sf
a, sr = sf.read('../lyd/vokal.wav'); a = a.mean(1) if a.ndim > 1 else a; S0 = 31.72894736842105; N = 1642; D = N / 30; n = N * 4; e = np.zeros(n); b = int(.012 * sr)
for i in range(n): t = i / 120; s = S0 + (t if t < D - 4 * (60 / 114) else t - D); j = int(s * sr); e[i] = np.sqrt(np.mean(a[max(0, j - b):j + b] ** 2))
e /= np.percentile(e, 97); e = np.clip(e, 0, 1.3); k = np.hanning(7); k /= k.sum(); e = np.convolve(np.r_[e[-8:], e, e[:8]], k, 'same')[8:-8]; np.save('env.npy', e.astype(np.float32)); print(n, e.mean(), (e < .05).mean())

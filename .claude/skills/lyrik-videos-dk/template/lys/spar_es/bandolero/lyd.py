"""lyden: sang 49,5-102,3 + 104,7-107,1 = 55,2 s = 92 slag. Bløde sømme på 60 ms ved hoppet og ved loopet"""
import soundfile as sf, numpy as np, sys
ROD = sys.argv[1]; x, sr = sf.read(ROD + '/lyd/sang.wav'); x = x if x.ndim == 2 else np.stack([x, x], 1); s = lambda t: int(round(t * sr)); f = s(.06); k = np.sqrt(np.linspace(0, 1, f))[:, None]
N = s(55.2); y = np.zeros((N, 2)); n1 = s(102.3) - s(49.5); y[:n1] = x[s(49.5):s(49.5) + n1]; n2 = N - n1; y[n1:] = x[s(104.7):s(104.7) + n2]
y[n1 - f:n1] = x[s(102.3) - f:s(102.3)] * k[::-1] + x[s(104.7) - f:s(104.7)] * k           # hoppet
y[N - f:] = x[s(104.7) + n2 - f:s(104.7) + n2] * k[::-1] + x[s(49.5) - f:s(49.5)] * k       # loopet: ind i lyden lige før start
sf.write(ROD + '/ud/lyd.wav', y, sr, subtype='PCM_16'); print(sr, len(y) / sr, 'top', np.abs(y).max()); d = lambda a, b: np.abs(a - b).max(); print('spring ved loopet', d(y[-1], y[0]), 'typisk', np.percentile(np.abs(np.diff(y[:, 0])), 99.9))

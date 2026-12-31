"""Udsnit + loop: takt 4-23 og broen (takt 52-55) af ZK - Udsigt. Samlingerne ligger 0,2 s inde i takten, hvor stemmen holder pause. python3 lyd.py fuld.wav ud.wav"""
import soundfile as sf, numpy as np, sys
from scipy.signal import resample
x, sr = sf.read(sys.argv[1]); P = 2.37625; D = lambda k: .07 + k * P; s = lambda t: int(round(t * sr)); f = s(.05); FR = 1711
a, b, c, d = D(4), D(24), D(52), D(56); o = .22; n1, n2 = s(b - a), s(d - c); N = n1 + n2; A = x[s(a):s(a) + N + 2 * sr]; B = x[s(c):s(c) + n2 + 2 * sr]
y = np.zeros((N, x.shape[1])); u = s(o); k = np.sqrt(np.linspace(0, 1, f))[:, None]
y[u:n1 + u] = A[u:n1 + u]; y[n1 + u:] = B[u:n2]; y[:u] = B[n2:n2 + u]
y[n1 + u - f:n1 + u] = A[n1 + u - f:n1 + u] * k[::-1] + B[u - f:u] * k; y[u - f:u] = B[n2 + u - f:n2 + u] * k[::-1] + A[u - f:u] * k
M = s(FR / 30); y = resample(y, M); y *= min(1, .985 / np.abs(y).max()); sf.write(sys.argv[2], y, sr, subtype='PCM_16'); print('sek', len(y) / sr, 'strakt', M / N, 'spring', np.abs(y[-1] - y[0]).max(), 'normalt', np.percentile(np.abs(np.diff(y[:, 0])), 99))

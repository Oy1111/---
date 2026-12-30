"""loopet: 30 hele takter klippes ud af sangen, og de sidste 35 ms glider over i lyden lige før udsnittet.   I arbejdsmappen med fuld.wav (44,1 kHz): python3 lyd.py  ->  loop.wav og skarv.wav (4 s før og efter skarven)"""
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
x, sr = sf.read('fuld.wav'); assert sr == 44100
A, L = 104.60, 120 * 60 / 132.; N = 1636 / 30.; n = round(N * sr); r = L / N
src = lambda t: np.stack([np.interp(t * sr, np.arange(len(x)), x[:, c]) for c in range(2)], 1)      # 0,022 %: uhørligt
t = A + np.arange(n) / sr * r; y = src(t)
def seam(ms, off=0):
    m = int(ms / 1000 * sr); k = np.linspace(0, 1, m)[:, None]; z = y.copy(); pre = src(A - (m - np.arange(m)) / sr * r); a, b = np.cos(k * np.pi / 2), np.sin(k * np.pi / 2); z[-m:] = z[-m:] * a + pre * b; return z
z = seam(35); sf.write('loop.wav', z, sr, subtype='PCM_16')
# hvor stort er springet i forhold til musikken selv?
zz = np.vstack([z, z]); d = np.abs(np.diff(zz, axis=0)).max(1); print('spring i skarven', d[n - 2:n + 2].max(), 'normalt 99,9 %', np.quantile(d, .999))
e = lambda q: 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9)
for a in np.arange(-.5, .5, .1): i = int(n + a * sr); print('%.1f %.1f dB' % (a, e(zz[i:i + int(.1 * sr)])), end=' | ')
sf.write('skarv.wav', zz[n - 4 * sr:n + 4 * sr], sr)

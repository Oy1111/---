import numpy as np, soundfile as sf
T0, N = 12.965, 1657; x, sr = sf.read('../lyd/fuld.wav'); a = int(round(T0 * sr)); n = int(round(N / 30 * sr)); y = x[a:a + n].copy(); k = int(.035 * sr)
w = np.linspace(0, 1, k)[:, None]; y[-k:] = y[-k:] * np.cos(w * np.pi / 2) + x[a - k:a] * np.sin(w * np.pi / 2)          # slutningen glider over i lyden lige foer starten
p = np.abs(y).max(); print('top', p); y = y / max(1, p / .97); sf.write('lyd.wav', y, sr, subtype='PCM_16'); print(n / sr, y.shape)
z = np.r_[y[-int(.01 * sr):], y[:int(.01 * sr)]]; print('spring i soemmen', np.abs(np.diff(z, axis=0)).max(), 'ellers', np.abs(np.diff(y, axis=0)).max())

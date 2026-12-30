"""loopet:  python3 lyd.py sang.wav klip.wav
33 takter ved 145,17 slag i minuttet: hele vers 1 og hele omkvædet (12,55 -> 65,45 s) og så takten lige før verset (10,9 -> 12,55 s). Derfor er springet i loopet sangens egen fortsættelse"""
import sys, soundfile as sf, numpy as np
y, sr = sf.read(sys.argv[1]); P = .4133; FA = .14839091; n = lambda t: int(round(t * sr)); S0 = FA + 30 * P; SL = FA + 158 * P; N = round(33 * 4 * P * 30); D = N / 30
a = y[n(S0):n(SL)]; r = n(D) - len(a); b = y[n(S0) - r:n(S0)]; f = n(.030); k = np.linspace(0, 1, f)[:, None]; u = np.vstack([a, b])
u[len(a) - f:len(a)] = a[-f:] * np.cos(k * np.pi / 2) + y[n(S0) - r - f:n(S0) - r] * np.sin(k * np.pi / 2); sf.write(sys.argv[2], u, sr, subtype='PCM_16'); print('S0', S0, 'billeder', N, 'sekunder', D, 'spring', abs(u[-1] - u[0]))

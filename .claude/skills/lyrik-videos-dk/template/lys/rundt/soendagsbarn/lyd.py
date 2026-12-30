"""klippets lyd: 112 slag (56,0 s ved 120 BPM), og slutningen glider ind i lyden lige før starten, så loopet ikke kan høres
python3 lyd.py sang.wav loop.wav [start] [sekunder]"""
import sys, numpy as np, soundfile as sf
y, sr = sf.read(sys.argv[1]); s0 = float(sys.argv[3]) if len(sys.argv) > 3 else 96.42; n = float(sys.argv[4]) if len(sys.argv) > 4 else 56.0
a = int(round(s0 * sr)); k = y[a:a + int(round(n * sr))].copy(); f = int(.07 * sr); w = np.linspace(0, np.pi / 2, f)[:, None]; k[-f:] = k[-f:] * np.cos(w) + y[a - f:a] * np.sin(w); sf.write(sys.argv[2], k, sr, subtype='PCM_24'); print(len(k) / sr, 's')

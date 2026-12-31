"""loop-lyden: 16,54 s ind i sangen, 26 takter, med 60 ms overtoning i samlingen. python3 lyd.py sang.mp3 ud.wav"""
import sys, subprocess, numpy as np, wave
S0, N, SR = 16.54 - 4 / 30, 1628, 44100; L = round(N / 30 * SR); X = int(.030 * SR)
y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-map', '0:a:0', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2); a = round(S0 * SR)
m = y[a:a + L].copy(); w = np.linspace(0, 1, 2 * X)[:, None]; gA, gB = np.cos(w * np.pi / 2), np.sin(w * np.pi / 2); m[L - X:] = m[L - X:] * gA[:X] + y[a - X:a] * gB[:X]; m[:X] = y[a + L:a + L + X] * gA[X:] + m[:X] * gB[X:]; top = np.abs(m).max(); m *= min(1, .985 / top)
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print('lyd', L / SR, 's, top', round(float(top), 2))

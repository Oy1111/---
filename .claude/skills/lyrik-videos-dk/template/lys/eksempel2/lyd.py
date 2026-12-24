"""klipper de seks udsnit ud af sangene, giver dem samme styrke og sætter dem sammen på slaget. Skriver lyd/samlet.wav (kører rundt uden spring)"""
import sti, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d
D = sti.ROD + '/lyd/'; K = [('branco', .48, 14 * .4353, 0), ('gertrud', 26.69, 12 * .5185, .10), ('lamin', 20.14, 16 * .4687, 0), ('node', 6.83, 5.268, .15), ('will', 30.14, 10 * .5005, 0), ('zira', 15.65, 12 * .477, 0)]   # sidste tal: toner ud, så næste ord ikke bliver hørt
SR = 48000; TOT = sum(k[2] for k in K); N = round(TOT * 30); F = N / 30 / TOT; fa = .006; NT = int(round(N / 30 * SR)); ud = np.zeros((NT, 2)); cum = 0.; L = []
def lufs(x, navn='d.wav'):
    sf.write(D + navn, x, SR, subtype='FLOAT'); r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', D + navn, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
for m, st, sek, ton in K:
    x, sr = sf.read(f'{D}{m}.wav', dtype='float64'); assert sr == SR; n0, n1 = int(round((st - fa) * SR)), int(round((st + sek + fa) * SR)); q = x[n0:n1]; M = int(round((sek * F + 2 * fa) * SR)); q = np.stack([np.interp(np.linspace(0, len(q) - 1, M), np.arange(len(q)), q[:, c]) for c in (0, 1)], 1); l, p = lufs(q); L.append((m, l, p)); q *= 10 ** ((-12.6 - l) / 20); nf = int(2 * fa * SR); w = np.sin(np.linspace(0, np.pi / 2, nf)) ** 2; q[:nf] *= w[:, None]; q[-nf:] *= w[::-1, None]
    if ton: n = int(ton * SR); q[-n:] *= (np.cos(np.linspace(0, np.pi / 2, n)) ** 2)[:, None]
    np.add.at(ud, np.arange(int(round(cum * F * SR)) - int(fa * SR), int(round(cum * F * SR)) - int(fa * SR) + M) % NT, q); cum += sek
LIM = 10 ** (-2.0 / 20); p = SR // 2; z = np.concatenate([ud[-p:], ud, ud[:p]]); top = np.abs(resample_poly(z, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1); g = np.minimum(1, LIM / np.maximum(np.maximum(top, np.roll(top, 1)), 1e-9)); k = int(.008 * SR) | 1; g = minimum_filter1d(g, k); h = np.hanning(k); h /= h.sum(); g = np.convolve(g, h, 'same'); y = (z * g[:, None])[p:-p]; sf.write(D + 'samlet.wav', y, SR, subtype='PCM_16')
print(L); print(N, 'billeder', round(NT / SR, 4), 's  faktor', round(F, 6), ' LUFS/top', lufs(y), ' mest dæmpet %.1f dB' % (20 * np.log10(g.min())), ' spring ved loop %.4f' % np.abs(y[0] - y[-1]).max())

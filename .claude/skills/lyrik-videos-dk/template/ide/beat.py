"""Eget beat til fremvisninger, naar der ingen sang er: 120 BPM, 12 takter = 24 s, f-mol, soemloest loop (alt foldes rundt om enden). python3 beat.py ud.wav"""
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR, B = 44100, .5; TAKTER = 12; N = int(TAKTER * 4 * B * SR); S16 = B / 4; r = np.random.default_rng(12); lag = {}
T = lambda d: np.arange(int(d * SR)) / SR
def paa(navn, s, t, g=1.):
    o = lag.setdefault(navn, np.zeros(N)); i = (int(round(t * SR)) + np.arange(len(s))) % N; np.add.at(o, i, s * g)          # rundt om enden, saa loopet er rent
def filt(x, f, slags='low', o=2): return sosfilt(butter(o, np.array(f) / (SR / 2), slags, output='sos'), x)
def tromme(): t = T(.42); return np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(47 + 130 * np.exp(-t * 34)) / SR) * np.exp(-t * 7.5)) + filt(r.normal(0, 1, len(t)), 3000, 'high') * np.exp(-t * 400) * .25
def klap():
    t = T(.30); x = filt(r.normal(0, 1, len(t)), (900, 7500), 'band'); e = sum(np.exp(-np.maximum(t - q, 0) * 190) * (t >= q) for q in (0, .011, .022)) * .6 + np.exp(-np.maximum(t - .026, 0) * 17) * (t >= .026); return x * e * .9 + np.sin(2 * np.pi * 196 * t) * np.exp(-t * 24) * .32
def hat(d=.05, k=95.): t = T(d); return filt(r.normal(0, 1, len(t)), 7800, 'high', 4) * np.exp(-t * k)
def bas(f0, f1, d): t = T(d); f = f1 + (f0 - f1) * np.exp(-t * 20); x = np.sin(2 * np.pi * np.cumsum(f) / SR); return np.tanh(1.9 * x + .35 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.minimum(1, t * 220) * np.minimum(1, (d - t) * 45) * np.exp(-t * 1.5)
def pluk(f, d=.9): t = T(d); m = np.sin(2 * np.pi * f * 2.0 * t) * 1.9 * np.exp(-t * 11); return np.sin(2 * np.pi * f * t + m) * np.exp(-t * 6.2) * np.minimum(1, t * 500)
def flade(fs, d):
    t = T(d); x = sum(sum(2 * ((f * dt * t + q) % 1) - 1 for dt, q in ((1., .1), (1.0045, .6), (.9957, .3))) for f in fs); return filt(x, 1250, 'low', 3) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .09) / len(fs)
m = lambda n: 440 * 2 ** ((n - 69) / 12)
AKK = [([53, 60, 63, 68], 29), ([49, 56, 60, 65], 25), ([51, 56, 60, 63], 32), ([51, 58, 63, 67], 27)]         # Fm7, Dbmaj7, Ab, Eb
MEL = [(0, 3), (3, 2), (6, 1), (8, 3), (11, 2), (14, 0)]
for k in range(TAKTER):
    t0 = k * 4 * B; (akk, rod), sidst = AKK[k % 4], k % 4 == 3
    paa('flade', flade([m(q) for q in akk], 4 * B), t0, .27)
    for s in (0, 6, 10) + ((15,) if sidst else ()): paa('tromme', tromme(), t0 + s * S16, 1. if s in (0, 10) else .8)
    for s, d in ((0, .62), (6, .42), (10, .60)): paa('bas', bas(m(rod + 24 if s == 6 else rod + 12), m(rod + 12), d), t0 + s * S16, .62)
    for s in (4, 12): paa('klap', klap(), t0 + s * S16, .62)
    for s in range(0, 16, 2 if k < 4 else 1): paa('hat', hat(), t0 + (s + (.16 if s % 2 else 0)) * S16, (.22 if s % 4 == 2 else .13) * (1 if s % 2 == 0 else .55))
    if sidst: [paa('hat', hat(.03, 150), t0 + (14 + q / 3) * S16, .10 + .03 * q) for q in range(6)]
    paa('hat', hat(.24, 15), t0 + 14 * S16, .10)
    for s, i in MEL: paa('pluk', pluk(m(akk[i] + 12)), t0 + s * S16, .32); k >= 8 and paa('pluk', pluk(m(akk[i] + 24), .5), t0 + s * S16, .09)
    k >= 4 and [paa('pluk', pluk(m(akk[i] + 24), .5), t0 + s * S16, .10) for s, i in ((5, 1), (13, 2))]
duk = np.ones(N); t = T(.26)
for k in range(TAKTER):
    for s in (0, 6, 10): i = (int((k * 4 * B + s * S16) * SR) + np.arange(len(t))) % N; duk[i] = np.minimum(duk[i], .35 + .65 * (t / .26) ** 1.4)
def rum(x, d, seed): t = T(d); ir = np.random.default_rng(seed).normal(0, 1, len(t)) * np.exp(-t * 5.2 / d); ir = filt(filt(ir, 5200), 260, 'high'); ir /= np.sqrt((ir ** 2).sum()); return np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(ir, N), N)
ekko = sum(np.roll(lag['pluk'], int(3 * S16 * SR * q)) * .36 ** q for q in (1, 2, 3)); ud = []
for side in (0, 1):
    p = lag['pluk'] + np.roll(ekko, int(side * .011 * SR)); x = lag['tromme'] * .92 + lag['bas'] * duk * .78 + lag['klap'] + rum(lag['klap'], .9, 3 + side) * .10 + lag['hat'] + (lag['flade'] + p + rum(p + lag['flade'] * .6, 1.7, 7 + side) * .30) * duk ** .7; ud.append(x)
x = np.stack(ud, 1); x -= x.mean(0); x = np.tanh(x * .95); x *= .74 / np.abs(x).max(); sf.write(sys.argv[1], x, SR, subtype='PCM_16'); print('sekunder', len(x) / SR, 'rms dB', round(20 * np.log10(np.sqrt((x ** 2).mean())), 1))

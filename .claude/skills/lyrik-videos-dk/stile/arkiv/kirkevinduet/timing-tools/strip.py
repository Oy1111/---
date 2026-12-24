#!/usr/bin/env python3
"""Lyd-strimler til manuel ordtidskontrol (20 ms pr. tegn).

H = hvæs (>4 kHz: s, t, k, sj-lyde) · V = stemme (200–3000 Hz: vokaler) · W = nuværende ordtider.
Konsonant-starter ses som spring i H, vokaler som klumper i V. Ret ordtiden til hvor ordets første lyd starter.

brug: python3 strip.py vocals.wav words.json START SLUT [--seg 2.0]
words.json: [[ord, tid], ...] eller [[ord, tid, linje], ...] (samme tidsakse som vocals.wav)
"""
import argparse, json
import librosa, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("vocals"); ap.add_argument("words"); ap.add_argument("a0", type=float); ap.add_argument("a1", type=float)
ap.add_argument("--seg", type=float, default=2.0)
a = ap.parse_args()
y, sr = librosa.load(a.vocals, sr=22050, mono=True)
hop = 441  # 20 ms
S = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop))
f = librosa.fft_frequencies(sr=sr, n_fft=1024)
hi = S[f > 4000].sum(0); mid = S[(f > 200) & (f < 3000)].sum(0)
hi /= np.percentile(hi, 99); mid /= np.percentile(mid, 99)
W = json.load(open(a.words))
ramp = " .:-=+*#%@"
x = a.a0
while x < a.a1:
    n = int(a.seg * 50); i0 = int(x * 50)
    h = "".join(ramp[min(9, int(hi[i] * 10))] for i in range(i0, min(i0 + n, len(hi))))
    m = "".join(ramp[min(9, int(mid[i] * 10))] for i in range(i0, min(i0 + n, len(mid))))
    lab = [" "] * (n + 20)
    for w in W:
        t = w[1]
        if x <= t < x + a.seg:
            p = int(round((t - x) * 50))
            for k, ch in enumerate("|" + w[0]):
                if p + k < len(lab): lab[p + k] = ch
    tick = "".join("|" if k % 50 == 0 else ("'" if k % 5 == 0 else " ") for k in range(n))
    print(f"{x:6.2f} H {h}\n       V {m}\n       W {''.join(lab).rstrip()}\n       s {tick}\n")
    x += a.seg

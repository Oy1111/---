#!/usr/bin/env python3
"""Ordtids-arbejdsbord: spektrogram-strimler af vokalsporet med beat-grid, onsets,
Whisper-scan-tekst og (valgfrit) dine ordtider ovenpå – til hurtig manuel timing.

Brug, når align.py fejler (autotune/rap). Fremgangsmåde, der virkede (Timberlands):
 1) vokal isoleret (spleeter/sherpa) → vocals16.wav; scan.py → scan.json (0,8 s-vinduer, 0,1 s step)
 2) python3 spekt.py vocals16.wav START SLUT --bpm 120 --db 19.99 --scan scan.json -o ark
 3) læs strimlerne: et ords onset ≈ en onset-top (rød streg) tæt på STARTEN af det sidste
    scan-vindue, hvis tekst begynder med ordet; rap ligger ofte på 1/4- eller 1/8-grid.
 4) skriv words_manual.txt ("ord tid | ord tid", * = nøgleord), kør igen med --words for at se dem
    ovenpå, ret, og kør verify.py på nøgleordene.
Kræver kun numpy, scipy og Pillow. 16-bit mono/stereo WAV.
"""
import argparse, json, re
import numpy as np
from scipy.io import wavfile
from scipy.signal import stft, find_peaks
from PIL import Image, ImageDraw, ImageFont
import glob

ap = argparse.ArgumentParser()
ap.add_argument("wav"); ap.add_argument("start", type=float); ap.add_argument("end", type=float)
ap.add_argument("--bpm", type=float, default=0); ap.add_argument("--db", type=float, default=0, help="et downbeat (lydtid)")
ap.add_argument("--scan"); ap.add_argument("--words", help="words_manual.txt")
ap.add_argument("--row", type=float, default=4.0, help="sekunder pr. strimmel")
ap.add_argument("--pps", type=int, default=300, help="pixels pr. sekund")
ap.add_argument("-o", "--out", default="ark")
a = ap.parse_args()
_ttf = (glob.glob("/usr/share/fonts/**/DejaVuSans.ttf", recursive=True) + glob.glob("/usr/share/fonts/**/*.ttf", recursive=True))
FONT = ImageFont.truetype(_ttf[0], 11) if _ttf else ImageFont.load_default()  # æøå kræver en TTF

sr, x = wavfile.read(a.wav)
x = x.astype(np.float32)
if x.ndim > 1: x = x.mean(1)
x /= (np.abs(x).max() + 1e-9)
hop = sr // a.pps
f, t, Z = stft(x, sr, nperseg=1024, noverlap=1024 - hop)
S = np.abs(Z)
# log-frekvens 60 Hz–8 kHz, 160 rækker
edges = np.geomspace(60, min(8000, sr / 2 - 1), 161)
M = np.stack([S[(f >= lo) & (f < hi)].mean(0) if ((f >= lo) & (f < hi)).any() else np.zeros(S.shape[1]) for lo, hi in zip(edges[:-1], edges[1:])])
M = 20 * np.log10(M + 1e-6); M = np.clip((M - (M.max() - 70)) / 70, 0, 1)
flux = np.maximum(0, np.diff(M, axis=1, prepend=M[:, :1])).sum(0)
flux /= flux.max() + 1e-9
peaks, _ = find_peaks(flux, height=0.18, distance=int(0.07 * a.pps))

scan = json.load(open(a.scan, encoding="utf8")) if a.scan else []
words = []
if a.words:
    for raw in open(a.words, encoding="utf8"):
        raw = raw.strip()
        if raw and not raw.startswith("#"):
            for p in raw.split("|"):
                w, tt = p.strip().rsplit(" ", 1); words.append((w, float(tt.rstrip("?"))))

def X(sec, r0):
    return int((sec - r0) * a.pps)

n = 0
r0 = a.start
while r0 < a.end:
    r1 = min(a.end, r0 + a.row)
    W, H = int(a.row * a.pps), 160 * 2 + 60 + 120
    im = Image.new("RGB", (W, H), (12, 12, 16)); d = ImageDraw.Draw(im)
    i0, i1 = int((r0 - t[0]) * a.pps), int((r1 - t[0]) * a.pps)
    seg = M[::-1, max(0, i0):i1]
    rgb = np.stack([seg * 255, seg ** 1.6 * 200, seg ** 3 * 120], -1).astype(np.uint8)
    im.paste(Image.fromarray(rgb).resize((seg.shape[1], 320)), (0, 60))
    fl = flux[max(0, i0):i1]
    for k in range(1, len(fl)):
        d.line([(k - 1, 440 - fl[k - 1] * 50), (k, 440 - fl[k] * 50)], fill=(120, 200, 255))
    for p in peaks:
        tt = t[p]
        if r0 <= tt < r1: d.line([(X(tt, r0), 60), (X(tt, r0), 440)], fill=(255, 60, 60), width=1)
    if a.bpm:
        beat = 60 / a.bpm
        k = np.ceil((r0 - a.db) / (beat / 2))
        while a.db + k * beat / 2 < r1:
            tt = a.db + k * beat / 2; xx = X(tt, r0)
            down = abs(((tt - a.db) / (4 * beat)) - round((tt - a.db) / (4 * beat))) < 1e-3
            onb = abs(((tt - a.db) / beat) - round((tt - a.db) / beat)) < 1e-3
            d.line([(xx, 56), (xx, 64 if not onb else 380)], fill=(255, 210, 90) if down else (110, 110, 140), width=3 if down else 1)
            k += 1
    for s in range(int(r0), int(r1) + 1):
        for q in range(10):
            tt = s + q / 10
            if r0 <= tt < r1: d.line([(X(tt, r0), 0), (X(tt, r0), 8 if q else 18)], fill=(200, 200, 200))
        if r0 <= s < r1: d.text((X(s, r0) + 3, 8), f"{s}", fill=(255, 255, 255), font=FONT)
    last = None
    for sx, txt in scan:
        if r0 <= sx < r1 and txt != last:
            d.text((X(sx, r0) + 2, 24 + (int(round(sx * 10)) % 3) * 11), txt[:18], fill=(170, 230, 170), font=FONT); last = txt
    for w, tt in words:
        if r0 <= tt < r1:
            xx = X(tt, r0); key = w.startswith("*")
            d.line([(xx, 380), (xx, 470)], fill=(255, 140, 40) if key else (240, 240, 240), width=2)
            d.text((xx + 3, 452 if key else 462), w, fill=(255, 170, 70) if key else (240, 240, 240), font=FONT)
    im.save(f"{a.out}_{n:02d}_{r0:06.2f}.png"); n += 1
    r0 = r1
print(n, "strimler ->", a.out + "_*.png")

#!/usr/bin/env python3
"""SFX på landinger og hændelser (lyrik-videos-dk §1.5), syntetiseret med numpy og mixet lavt under vokalen.

brug: python3 post/sfx.py public/kaerlighed.wav timing-tools/words_final.txt out/kaerlighed_sfx.wav [--gain-db -17]
Skriver også out/sfx_only.wav til kontrol.
"""
import argparse, re
import numpy as np, soundfile as sf

OFF = 7.13
OUTRO = 49.05
ap = argparse.ArgumentParser()
ap.add_argument("song"); ap.add_argument("words"); ap.add_argument("out")
ap.add_argument("--gain-db", type=float, default=-17.0)
a = ap.parse_args()

song, sr = sf.read(a.song, dtype="float32")
if song.ndim == 1: song = np.stack([song, song], 1)
N = len(song)
rng = np.random.default_rng(7)

# ---- ordtider (videotid) ----
W = []  # (ord, tid, key, linje)
li = 0
for raw in open(a.words, encoding="utf8"):
    raw = raw.rstrip("\n")
    if not raw.strip() or raw.startswith("#"): continue
    raw = re.sub(r"^\{\w+\}", "", raw)
    for part in raw.split("|"):
        part = part.strip()
        if part == "/": continue
        w, t = part.rsplit(" ", 1)
        key = w.startswith("*"); w = w.lstrip("*_")
        W.append((re.sub(r"[^a-zæøå0-9-]", "", w.lower()), float(t) - OFF, key, li))
    li += 1
def wt(line, word, n=0):
    hits = [t for w, t, k, l in W if l == line and w == word]
    return hits[n]

# ---- lyd-byggeklodser ----
def env(n, att, dec):
    t = np.arange(n) / sr
    return np.minimum(1, t / max(att, 1e-4)) * np.exp(-t / dec)
def tink(f0=1800, dur=1.2, amp=1.0):
    n = int(dur * sr); t = np.arange(n) / sr
    parts = [(1, 1, 0.9), (2.76, 0.5, 0.5), (5.40, 0.3, 0.3), (8.93, 0.15, 0.18)]
    x = sum(g * np.sin(2 * np.pi * f0 * r * t + rng.random() * 6) * np.exp(-t / (d * dur)) for r, g, d in parts)
    return amp * x * np.minimum(1, t / 0.002)
def noise(dur): return rng.standard_normal(int(dur * sr)).astype(np.float32)
def hp(x, k=0.95):  # simpelt højpas
    y = np.empty_like(x); p = 0.0; px = 0.0
    for i in range(len(x)): p = k * (p + x[i] - px); px = x[i]; y[i] = p
    return y
def lp(x, k=0.1):
    y = np.empty_like(x); p = 0.0
    for i in range(len(x)): p += k * (x[i] - p); y[i] = p
    return y
def shatter(dur=0.7, amp=1.0):
    n = int(dur * sr); x = np.zeros(n, np.float32)
    burst = hp(noise(0.12)) * env(int(0.12 * sr), 0.001, 0.03)
    x[: len(burst)] += 0.8 * burst
    for _ in range(14):  # skår der klirrer
        o = int(rng.random() * min(0.45, dur * 0.6) * sr); k = tink(2200 + rng.random() * 3500, 0.25, 0.35)
        m = max(0, min(len(k), n - o)); x[o : o + m] += k[:m]
    return amp * x
def crack(amp=1.0):
    n = int(0.9 * sr); x = np.zeros(n, np.float32)
    for i in range(9):  # revnen løber udad: klik-kæde
        o = int((i * 0.055 + rng.random() * 0.02) * sr); c = hp(noise(0.03), 0.98) * env(int(0.03 * sr), 0.0005, 0.006)
        x[o : o + len(c)] += c * (1 - i * 0.07)
    lo = lp(noise(0.5), 0.02) * env(int(0.5 * sr), 0.002, 0.12) * 3
    x[: len(lo)] += lo
    return amp * x
def whoosh(dur=0.45, amp=1.0, rise=True):
    n = int(dur * sr); t = np.arange(n) / sr
    x = noise(dur); y = np.empty_like(x); p = 0.0
    for i in range(n):  # sweep i lavpas
        u = t[i] / dur; k = 0.02 + 0.25 * (u if rise else 1 - u); p += k * (x[i] - p); y[i] = p
    return amp * y * np.sin(np.pi * t / dur) ** 2 * 2.2
def thud(amp=1.0):
    n = int(0.5 * sr); t = np.arange(n) / sr
    f = 75 * np.exp(-t * 6) + 42
    x = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t / 0.13)
    c = hp(noise(0.01)) * env(int(0.01 * sr), 0.0005, 0.003)
    x[: len(c)] += 0.4 * c
    return amp * x
def chime(f0=880, dur=2.2, amp=1.0):
    c = tink(f0 * 2.0, dur * 0.8, amp)
    return tink(f0, dur, amp) + 0.6 * tink(f0 * 1.5, dur, amp) + 0.4 * np.pad(c, (0, int(dur * sr) - len(c)))
def pop(amp=1.0):
    n = int(0.09 * sr); t = np.arange(n) / sr
    f = 900 * np.exp(-t * 30) + 300
    return amp * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t / 0.025)

# ---- hændelser [tid, lyd, pan] ----
EV = []
def add(t, x, pan=0.0): EV.append((t, x, pan))
tDrama = wt(0, "drama"); tSpeed = wt(0, "speed"); tB = wt(1, "brødre"); tSpist = wt(3, "spist")
k = [wt(4, "kærlighed"), wt(5, "kærlighed"), wt(6, "kærlighed"), wt(7, "kærlighed")]
add(tDrama, tink(2400, 0.6, 0.5), 0.3)                      # sirene-glas tænder
add(tSpeed - 0.12, whoosh(0.42, 0.9), -0.2)                 # whip-pan
add(tB + 0.08, shatter(0.7, 0.8), -0.25)                    # brødre falder ud af ruden
add(tB + 0.3, shatter(0.5, 0.5), 0.25)
add(wt(2, "magasin"), pop(0.6), 0.2)                        # bladet slår op
add(tSpist - 0.1, whoosh(0.5, 1.0), 0.0)                    # dyk ind i gabet
add(tSpist + 0.32, thud(0.9), 0.0)                          # sort dip lander
for i, x in enumerate(k[:3]): add(x, tink(1500 - i * 60, 0.9, 0.35), (-0.3, 0.3, 0)[i])  # hjertet flimrer, tænder ikke
add(k[3], crack(1.0), 0.0)                                  # hjertet revner
add(wt(9, "instagram"), pop(0.5), -0.3); add(wt(9, "instagram") + 0.11, pop(0.45), 0.3); add(wt(9, "instagram") + 0.22, pop(0.4), 0.0)
add(wt(10, "ramme") - 0.18, whoosh(0.22, 0.6), 0.3); add(wt(10, "ramme"), thud(0.7), 0.1)  # pilen rammer
add(wt(11, "sedler"), tink(3200, 0.25, 0.25), 0.2)
for j, n in enumerate([wt(12, "na-na-na"), wt(12, "na-na-na") + 0.12, wt(12, "na-na-na") + 0.24, wt(12, "nin"), wt(12, "na"), wt(12, "na", 1)]):
    add(n, tink(1200 * 2 ** (j / 12 * 2), 0.5, 0.22), (j - 2.5) / 4)        # roseterne tænder én ad gangen
add(wt(13, "sagt"), shatter(0.3, 0.35), 0.0)
add(wt(15, "plejede"), crack(0.5), 0.0)
add(wt(17, "9-9"), thud(0.6), -0.2)
add(wt(18, "familie"), chime(660, 2.0, 0.35), 0.0)
add(wt(19, "kesi"), chime(988, 1.6, 0.3), -0.3); add(wt(19, "kesi", 1), chime(1318, 1.6, 0.3), 0.3)
add(OUTRO - 0.05, chime(523, 3.2, 0.5), 0.0); add(OUTRO + 0.1, whoosh(1.4, 0.5, rise=False), 0.0)  # daggry + pullback

S = np.zeros((N, 2), np.float32)
for t, x, pan in EV:
    o = int(t * sr)
    if o < 0 or o >= N: continue
    m = min(len(x), N - o)
    S[o : o + m, 0] += x[:m] * np.sqrt((1 - pan) / 2)
    S[o : o + m, 1] += x[:m] * np.sqrt((1 + pan) / 2)
S /= max(1e-6, np.abs(S).max())
S *= 10 ** (a.gain_db / 20)
mix = song + S
pk = np.abs(mix).max()
if pk > 0.99: mix *= 0.99 / pk
sf.write(a.out, mix, sr, subtype="PCM_16")
sf.write(a.out.replace(".wav", "") + "_only.wav", S, sr, subtype="PCM_16")
print(f"{len(EV)} hændelser, sfx-peak {a.gain_db} dB, mix-peak {20*np.log10(pk):.1f} dB")

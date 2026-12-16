# SFX-eksempel fra Drama (ZK feat. Sivas): ret tiderne til din sang. Brug: python3 sfx_eksempel.py ud.wav
"""SFX-spor til Drama (55 s, 48 kHz stereo). Kun syntetiske lyde, ingen samples."""
import sys, wave
import numpy as np

SR = 48000
DUR = 55.0
N = int(SR * DUR)
L = np.zeros(N)
R = np.zeros(N)
rng = np.random.default_rng(7)


def at(t):
    return int(t * SR)


def add(sig, t, pan=0.0, g=1.0):
    i = at(t)
    if i >= N:
        return
    sig = sig[: N - i] * g
    L[i : i + len(sig)] += sig * np.sqrt(0.5 * (1 - pan))
    R[i : i + len(sig)] += sig * np.sqrt(0.5 * (1 + pan))


def onepole(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x)
    s = 0.0
    for i, v in enumerate(x):
        s = (1 - a) * v + a * s
        y[i] = s
    return y


def lp(x, fc):
    return onepole(onepole(x, fc), fc)


def hp(x, fc):
    return x - lp(x, fc)


def env(n, a, d, curve=2.0):
    t = np.arange(n) / SR
    e = np.minimum(t / max(a, 1e-4), 1.0)
    rel = np.clip((t - a) / max(d, 1e-4), 0, 1)
    return e * (1 - rel) ** curve


def whoosh(dur=0.55, f0=500, f1=3500, g=0.5):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    # sweep via to bånd: blend lav/høj lavpas efter tid
    k = np.linspace(0, 1, n)
    lo = lp(x, f0)
    hi = lp(x, f1) - lp(x, f0 * 0.6)
    y = lo * (1 - k) + hi * k
    e = np.sin(np.pi * np.clip(k, 0, 1)) ** 1.6
    return y * e * g * 3


def thud(g=0.8, f=52):
    n = int(0.55 * SR)
    t = np.arange(n) / SR
    fr = f * (1 + 1.6 * np.exp(-t * 30))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    y = np.sin(ph) * np.exp(-t * 7)
    click = lp(rng.standard_normal(n), 2500) * np.exp(-t * 120) * 0.6
    return (y + click) * g


def riser(dur, g=0.35):
    n = int(dur * SR)
    k = np.linspace(0, 1, n)
    x = rng.standard_normal(n)
    y = hp(lp(x, 6000), 400) * k ** 2.4
    ph = 2 * np.pi * np.cumsum(180 + 900 * k ** 2) / SR
    y += np.sin(ph) * 0.25 * k ** 3
    return y * g


def pop(g=0.4):
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(700 * np.exp(-t * 35) + 180) / SR
    return np.sin(ph) * np.exp(-t * 45) * g


def siren(dur, g=0.12):
    # to-tonet udrykningssirene langt væk (dæmpet, lavpas)
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = np.where((t * 1.1) % 1 < 0.5, 440.0, 585.0)
    f = lp(f, 30)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sign(np.sin(ph)) * 0.5 + np.sin(ph)
    y = lp(y, 1400)
    e = np.minimum(t / 0.6, 1) * np.minimum((dur - t) / 0.5, 1)
    return y * e * g


def whistle(g=0.18):
    # "pift" i to toner
    parts = []
    for d, a, b in [(0.22, 1500, 2700), (0.38, 2100, 1350)]:
        n = int(d * SR)
        k = np.linspace(0, 1, n)
        f = a + (b - a) * k ** 0.8 + 25 * np.sin(2 * np.pi * 7 * k * d)
        ph = 2 * np.pi * np.cumsum(f) / SR
        y = np.sin(ph) * np.sin(np.pi * k) ** 0.6
        y += lp(rng.standard_normal(n), 3000) * 0.05
        parts.append(y)
        parts.append(np.zeros(int(0.05 * SR)))
    return np.concatenate(parts) * g


def engine(dur, g=0.22):
    n = int(dur * SR)
    k = np.linspace(0, 1, n)
    f = 70 + 170 * (1 - np.exp(-k * 3)) + 8 * np.sin(2 * np.pi * 9 * k * dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = 2 * ((ph / (2 * np.pi)) % 1) - 1
    y = lp(y, 900) + 0.3 * lp(rng.standard_normal(n), 400)
    e = np.minimum(k / 0.15, 1) * np.minimum((1 - k) / 0.3, 1)
    return y * e * g


def flutter(dur, rate=22, g=0.07):
    n = int(dur * SR)
    y = np.zeros(n)
    t = 0.0
    while t < dur - 0.02:
        m = int(0.012 * SR)
        i = int(t * SR)
        b = hp(lp(rng.standard_normal(m), 5000), 1200) * np.exp(-np.arange(m) / SR * 300)
        y[i : i + m] += b * rng.uniform(0.4, 1)
        t += rng.exponential(1 / rate)
    return y * g


def crackle(dur, rate=45, g=0.09):
    n = int(dur * SR)
    y = np.zeros(n)
    for _ in range(int(dur * rate)):
        i = rng.integers(0, n - 200)
        m = rng.integers(20, 160)
        y[i : i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / m * 4) * rng.uniform(0.3, 1)
    y = hp(y, 1500)
    k = np.linspace(0, 1, n)
    return y * np.minimum(k / 0.1, 1) * np.minimum((1 - k) / 0.4, 1) * g


# ---- kamerabevægelser og klip ----
for t, d, pan in [(3.1, 0.9, -0.3), (14.45, 0.45, 0.2), (23.6, 0.35, -0.4), (27.5, 0.4, 0.5),
                  (30.05, 0.45, 0.5), (32.22, 0.38, -0.5), (36.4, 0.8, 0.0), (40.9, 0.4, 0.3),
                  (44.85, 0.5, -0.2), (48.6, 0.35, 0.0)]:
    add(whoosh(d), t, pan, 0.5)

# ---- slag på nøgleord ----
for t, g in [(1.93, 0.6), (5.5, 0.5), (7.903, 0.65), (11.679, 0.4), (15.452, 0.35), (15.993, 0.35),
             (17.056, 0.35), (29.0, 0.55), (29.505, 0.5), (31.689, 0.35), (35.198, 0.5), (38.586, 0.45),
             (43.8, 0.6), (48.86, 0.9), (49.3, 0.6), (53.6, 0.75)]:
    add(thud(g), t - 0.005)

# ---- scener ----
add(engine(1.9), 6.35, 0.25)                    # sky -> Lamborghini, motoren vrider
add(flutter(2.6), 10.4, -0.2)                   # sedler der blafrer
add(crackle(2.4), 12.2, 0.1)                    # sedlerne brænder
add(siren(2.7), 27.8, -0.35)                    # politi rykker ind
add(siren(1.6, 0.06), 30.4, 0.4)
add(whistle(), 31.66, 0.45)                     # de små pifter
add(riser(3.4, 0.3), 45.45)                     # solopgang
for t in (50.82, 51.25, 51.75, 52.24, 52.78):   # hver dag: tidsforløb-tik + outro-ikoner
    add(pop(0.35), t, 0.0)

mix = np.stack([L, R], 1)
peak = np.max(np.abs(mix))
if peak > 0.98:
    mix *= 0.98 / peak
pcm = (mix * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("ok", sys.argv[1], "peak", float(peak))

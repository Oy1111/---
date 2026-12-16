"""SFX-spor til Gilli - Baiana (55 s, 48 kHz stereo). Kun syntetiske lyde, ingen samples.
Brug: python3 baiana_sfx.py ud.wav baiana-tekst.js"""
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



import json
_s = open(sys.argv[2], encoding="utf-8").read()
LY = json.loads(_s[_s.index("["): _s.rindex("]") + 1])
WT = lambda li, wi: LY[li]["w"][wi][1]
BEAT = 60 / 112.648
B0 = 0.21
GRID = BEAT / 2
BT = lambda k: B0 + k * BEAT


def swish(d=0.2, g=0.3):
    """penselstrøg: kort båndpas-sus + børstehår-knitren"""
    y = whoosh(d, 900, 5200, 1.0)
    y[: len(y)] += flutter(d, 90, 0.5)[: len(y)]
    return y * g


def ping(f=1760, g=0.15):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 1.5 * t)) * np.exp(-t * 12)
    return y * g


def click(g=0.3):
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    y = hp(rng.standard_normal(n), 2500) * np.exp(-t * 260)
    y += np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 180) * 0.5
    return y * g


def bell(dur=0.7, g=0.12):
    n = int(dur * SR)
    t = np.arange(n) / SR
    trem = (np.sin(2 * np.pi * 24 * t) > 0).astype(float)
    trem = lp(trem, 300)
    y = (np.sin(2 * np.pi * 2250 * t) + 0.7 * np.sin(2 * np.pi * 2930 * t)) * trem
    return y * np.minimum(t / 0.01, 1) * np.minimum((dur - t) / 0.1, 1) * g


# ---- intro: lærredet males frem (et strøg pr. halve beat) ----
for j in range(17):
    add(swish(0.22, 0.22), 0.05 + j * GRID - 0.02, (-0.5, 0.5)[j % 2])
add(riser(1.7, 0.32), 7.56)
for t in (8.47, 8.74, 8.87, 9.0, 9.13):          # mørke strøg dækker maleriet
    add(swish(0.18, 0.42), t - 0.02, 0.0)

# ---- drop: Gilli springer ind ----
add(thud(0.95), 9.26)
add(whoosh(0.5, 300, 2500, 0.5), 9.2)
add(thud(0.35, 40), WT(2, 4))                    # "stille": alt fryser
add(whoosh(0.3, 600, 4000, 0.35), WT(2, 8) - 0.1)

# ---- fotoskift: lille klistermærke-pop ----
POSE = [11.15, 13.42, 15.45, 17.58, 19.72, 21.95, 24.0, 28.15, 30.22, 32.46, 34.6, 36.72, 38.78, 41.03]
for i, t in enumerate(POSE):
    add(pop(0.22), t, (-0.3, 0.3)[i % 2])
    add(swish(0.16, 0.16), t - 0.03, (0.3, -0.3)[i % 2])

# ---- motiver ----
for i in range(4):                               # hviske-bobler
    add(pop(0.16), WT(3, 3) - 0.05 + i * 0.12, (-0.6, 0.6, -0.6, 0.6)[i])
add(swish(0.18, 0.25), WT(3, 8), 0.0)            # rødt kryds
add(whoosh(0.45, 300, 2500, 0.35), WT(4, 0) - 0.1)   # hænder op
add(thud(0.3, 45), WT(6, 5))                     # backup-flokken
add(thud(0.35, 45), WT(6, 8))
add(click(0.35), WT(7, 4))                       # finger trykker
for i in range(3):
    add(ping(1760 + 220 * i, 0.12), WT(7, 9) + i * 0.1, 0.4)
add(whoosh(0.25, 500, 3000, 0.3), WT(8, 8) - 0.06, -0.3)   # selen trækkes
add(click(0.55), WT(8, 9))                       # klik
add(click(0.4), WT(8, 9) + 0.04)
add(crackle(0.35, 120, 0.12), WT(9, 3) - 0.03)   # neon tænder
add(thud(0.3, 70), WT(9, 5) + 0.02, -0.4)        # sandaler lander
add(thud(0.3, 70), WT(9, 5) + 0.10, 0.4)
add(thud(0.4, 60), WT(9, 8))                     # kasketten lander

# ---- omkvæd ----
add(riser(0.7, 0.3), 25.86)
add(thud(0.9), 26.56)
add(whoosh(0.6, 400, 4500, 0.45), 26.5)          # fjerkronen folder sig ud
add(thud(0.5), WT(11, 6))
add(flutter(1.6, 26, 0.08), WT(11, 6))           # sedler blafrer
add(whoosh(0.8, 300, 2000, 0.3), WT(12, 1) - 0.1)    # solen står op
add(whoosh(0.6, 2000, 400, 0.25), WT(12, 4) - 0.05)  # og går ned
for li in (13, 17):                              # hate-bobler splatter
    p0 = {13: 32.46, 17: 41.03}[li]
    for i in range(10):
        add(pop(0.13), p0 + 0.12 + i * GRID * 0.72 + 0.4, (-0.5, 0.5)[i % 2])
add(thud(0.5), 34.64)
t0, t1 = WT(14, 0) - 0.05, LY[14]["t1"] + 0.1
for n in range(1, 12):                           # kalenderblade flyver af
    add(swish(0.1, 0.12), t0 + n * (t1 - t0) / 12, -0.4)
add(flutter(1.9, 22, 0.07), 36.8)                # seddelregn
add(bell(0.7, 0.1), WT(16, 2) - 0.05)            # vækkeuret
add(thud(0.45), WT(17, 8))

# ---- maleriet males tilbage, break, outro ----
for j in range(9):
    add(swish(0.2, 0.3), 42.99 + j * GRID * 0.5 - 0.02, (-0.5, 0.5)[j % 2])
add(thud(0.5), 44.26)
for t in (BT(95), BT(96), BT(97), BT(98)):
    add(pop(0.35), t)
add(thud(0.7), BT(100))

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

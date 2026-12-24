"""SFX-spor til Ukendt Kunstner - Begyndelsen (55 s, 48 kHz stereo). Kun syntetiske lyde, ingen samples.
Brug: python3 beg_sfx.py ud.wav begyndelsen-tekst.js"""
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
LT = lambda li: LY[li]["t0"]
LE = lambda li: LY[li]["t1"]
BEAT = 60 / 87.459
B0 = 0.5292
BT = lambda k: B0 + k * BEAT
DROP = BT(6)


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




def chalk(dur=0.3, g=0.2):
    """kridt mod tavle: skrabende båndpas-støj med ujævn amplitude"""
    n = int(dur * SR)
    x = hp(lp(rng.standard_normal(n), 5200), 1400)
    gate = lp((rng.random(n) < 0.004).astype(float) * 40 + 0.35, 35)
    k = np.linspace(0, 1, n)
    return x * np.clip(gate, 0, 1.5) * np.sin(np.pi * k) ** 0.5 * g


def growl(dur=0.9, f=85, g=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    am = 0.6 + 0.4 * np.sin(2 * np.pi * 28 * t)
    ph = 2 * np.pi * np.cumsum(f * (1 + 0.15 * np.sin(2 * np.pi * 3 * t))) / SR
    y = (2 * ((ph / (2 * np.pi)) % 1) - 1) * 0.5 + lp(rng.standard_normal(n), 700) * 0.8
    y = lp(y, 1100) * am
    e = np.minimum(t / 0.06, 1) * np.clip((dur - t) / (dur * 0.6), 0, 1)
    return y * e * g


def beep(f=660, d=0.16, g=0.14):
    n = int(d * SR)
    t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * f * t)) * lp(np.ones(n), 400) * np.minimum((d - t) / 0.02, 1) * g * 0.5


def shutter(g=0.3):
    a = click(1.0)
    gap = np.zeros(int(0.055 * SR))
    b = click(0.8)
    n = int(0.03 * SR)
    mid = hp(rng.standard_normal(n), 3000) * np.exp(-np.arange(n) / SR * 120) * 0.5
    return np.concatenate([a, mid, gap, b]) * g


def clank(f=420, g=0.12):
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 2.76 * t) + 0.3 * np.sin(2 * np.pi * f * 5.4 * t)) * np.exp(-t * 22)
    y += hp(rng.standard_normal(n), 2000) * np.exp(-t * 200) * 0.5
    return y * g


def hiss(dur=0.7, g=0.12):
    n = int(dur * SR)
    k = np.linspace(0, 1, n)
    return hp(rng.standard_normal(n), 3500) * np.sin(np.pi * k) ** 0.8 * g


def rumble(dur=1.2, g=0.4):
    n = int(dur * SR)
    k = np.linspace(0, 1, n)
    return lp(rng.standard_normal(n), 120) * 6 * np.sin(np.pi * k) ** 0.7 * g


def squeak(dur=0.56, g=0.08):
    n = int(dur * SR)
    k = np.linspace(0, 1, n)
    f = 300 + 1500 * k ** 1.5 + 40 * np.sin(2 * np.pi * 18 * k * dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.minimum(k / 0.1, 1) * g


def jingle(g=0.12):
    y = np.zeros(int(0.7 * SR))
    for i, f in enumerate((2600, 3150, 2850, 3400, 2950)):
        s = ping(f, 1.0)[: len(y) - int(i * 0.06 * SR)]
        y[int(i * 0.06 * SR): int(i * 0.06 * SR) + len(s)] += s
    return y * g


SS = [DROP] + [LT(i) - 0.06 for i in range(1, len(LY))]

# ---- intro: mørkekammer (væske, fremkaldelse), titel på beatet, riser ind i væggen ----
add(lp(rng.standard_normal(int(4.6 * SR)), 300) * 0.6 * np.minimum(np.arange(int(4.6 * SR)) / SR / 1.0, 1), 0.0, 0, 0.5)
for i in range(6):
    add(pop(0.09), 0.4 + i * 0.7 + rng.uniform(0, 0.3), rng.uniform(-0.6, 0.6))   # dryp
add(chalk(0.35, 0.18), BT(0) - 0.02)
t1, dt = BT(1), (BT(5) - BT(1)) / 11
for i in range(11):
    add(click(0.18), t1 + i * dt, (-0.4, 0.4)[i % 2])
add(swish(0.25, 0.25), BT(5))
add(riser(0.75, 0.32), 3.9)
add(thud(0.95), DROP)
add(whoosh(0.5, 300, 2500, 0.5), DROP - 0.08)

# ---- kridt + pop ved hver ny scene ----
for i, t in enumerate(SS[1:], 1):
    add(pop(0.16), t, (-0.3, 0.3)[i % 2])
    add(chalk(0.3, 0.16), t + 0.02, (0.3, -0.3)[i % 2])

# ---- motiver ----
add(chalk(0.6, 0.12), DROP + 0.05, -0.5)                 # lianer tegnes
add(growl(1.0, 80, 0.55), WT(0, 8) - 0.02)               # panteren brøler
add(thud(0.4, 55), WT(0, 8))
for i in range(4):
    add(pop(0.13), WT(1, 2) + i * 0.12, (-0.6, -0.3, 0.3, 0.6)[i])   # tvivl-bobler
add(squeak(0.56, 0.07), WT(1, 9))                        # ballonen pustes op
add(click(0.9), WT(1, 9) + 0.56)
add(whoosh(0.25, 2000, 6000, 0.5), WT(1, 9) + 0.56)      # POP
add(growl(0.8, 110, 0.45), WT(2, 11) - 0.1)              # ulven
add(thud(0.6, 48), WT(2, 11))
add(rumble(1.3, 0.5), WT(3, 9))                          # kirke og skole synker
for i in range(8):
    add(pop(0.08), WT(3, 9) + 0.2 + i * 0.13, rng.uniform(-0.5, 0.5))
add(chalk(0.8, 0.18), WT(4, 1))                          # tavlen
add(chalk(0.95, 0.24), WT(4, 6) - 0.05)                  # krusedullen
add(thud(0.3, 70), WT(4, 8))
add(jingle(0.14), WT(5, 10) - 0.02)                      # narrehuen
add(thud(0.35, 60), WT(5, 10))
for i, w in enumerate((3, 4, 5)):
    add(beep(660, 0.16, 0.13), WT(6, w))                 # startlys
add(beep(1320, 0.4, 0.14), WT(6, 10) - 0.03)
add(whoosh(0.45, 600, 5000, 0.45), WT(6, 10))            # rotterne løber
add(flutter(0.6, 40, 0.07), WT(6, 10))
for i in range(3):
    add(pop(0.12), WT(7, 5) + i * 0.1, (-0.6, 0.5, 0.7)[i])   # krydsede fingre
add(whoosh(0.5, 300, 1800, 0.25), WT(7, 12) - 0.05)      # lys om far
add(pop(0.2), WT(8, 2))                                  # flaget
add(jingle(0.1), WT(8, 9) - 0.03)                        # kronen
add(thud(0.45, 55), WT(8, 9))
for i in range(10):
    add(click(0.12), WT(9, 8) + i * 0.1, 0.3)            # nålen skubbes
add(crackle(0.5, 160, 0.14), WT(9, 9) + 0.2)             # glasset revner
add(hiss(0.8, 0.1), WT(10, 2) - 0.05)                    # damp
add(whoosh(0.3, 2500, 400, 0.45), WT(10, 8) - 0.2)       # stenen falder
add(thud(1.0, 42), WT(10, 8) + 0.15)
add(rumble(0.6, 0.4), WT(10, 8) + 0.15)
t3, tE = WT(11, 3) - 0.06, LE(11) + 0.1
for i in range(14):
    add(clank(380 + 30 * (i % 5), 0.08), t3 + i * (tE - t3) / 14, rng.uniform(-0.4, 0.4))
add(pop(0.25), WT(11, 5))                                # nåle
add(pop(0.25), WT(11, 7))
add(crackle(0.4, 140, 0.13), WT(12, 1) - 0.03)           # neon
add(swish(0.3, 0.25), LT(12) + 0.05)                     # pladeomslaget
add(whoosh(0.45, 500, 2500, 0.3), WT(12, 3) - 0.05)      # pladen glider ud
add(thud(0.5, 65), WT(12, 4))                            # stemplet
add(whoosh(0.4, 300, 3000, 0.3), WT(12, 5) - 0.05)       # pladen spinder op
for w, p in ((3, -0.6), (7, 0.6), (9, -0.4)):
    add(hiss(0.35, 0.08), WT(13, w) - 0.05, p)           # hvisken
for i in range(5):
    add(pop(0.12), LT(14) - 0.06 + i * 0.07, (-0.5, 0, 0.5, -0.25, 0.25)[i])   # ansigterne
for i in range(5):
    add(ping(1400 + 140 * i, 0.06), (WT(14, 10), WT(14, 11), WT(14, 12), WT(14, 12) + 0.12, WT(14, 12) + 0.24)[i])
for i in range(5):
    add(swish(0.22, 0.22), LT(15) - 0.04 + i * 0.2, (-0.5, 0.5, -0.5, 0.5, 0)[i])   # bladene flyver ind
add(whoosh(0.35, 400, 4000, 0.35), WT(15, 2) - 0.05)     # farverne kommer
add(thud(0.5, 55), LT(16))
for t in (LT(16), LT(16) + 0.25, WT(16, 2), WT(16, 3), WT(16, 4), WT(16, 4) + 0.3, LE(16) + 0.2, LE(16) + 0.45):
    add(shutter(0.28), t, rng.uniform(-0.6, 0.6))
TITLE = BT(77)
for t in (LT(17) + 0.1, LT(17) + 0.35, LT(17) + 0.6, LT(17) + 0.8, WT(17, 1), WT(17, 2), WT(17, 3), WT(17, 4), WT(17, 4) + 0.2, WT(17, 4) + 0.45, TITLE, TITLE + 0.4, TITLE + 0.9, TITLE + 1.3):
    add(shutter(0.26), t, rng.uniform(-0.7, 0.7))
add(whoosh(0.4, 400, 2500, 0.3), LT(17) - 0.06)          # fotoet kommer tilbage

# ---- outro ----
for t in (BT(72), BT(73), BT(74), BT(75)):
    add(pop(0.3), t)
add(thud(0.7), TITLE)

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

"""SFX-spor til Jakob Theander - Sommer (55 s, 48 kHz stereo). Kun syntetiske lyde, ingen samples.
Brug: python3 som_sfx.py ud.wav sommer-tekst.js"""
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
BEAT = 60 / 105.001
B0 = 0.4425
BT = lambda k: B0 + k * BEAT
TITLE = BT(89)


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


def plink(f=1100, g=0.12):
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(f * (0.55 + 0.45 * np.exp(-t * 40))) / SR
    return np.sin(ph) * np.exp(-t * 26) * g


def splash(g=0.5):
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    y = lp(rng.standard_normal(n), 3200) * np.exp(-t * 4.5) * np.minimum(t / 0.01, 1) * 1.6
    y += hp(rng.standard_normal(n), 2500) * np.exp(-t * 7) * 0.5
    y[: int(0.5 * SR)] += thud(0.6, 70)[: int(0.5 * SR)]
    for _ in range(14):
        i = rng.integers(int(0.15 * SR), n - int(0.2 * SR))
        s = plink(rng.uniform(700, 1700), rng.uniform(0.15, 0.4))
        y[i : i + len(s)] += s
    return y * g


def boing(g=0.16, f0=180, f1=520, d=0.35):
    n = int(d * SR)
    k = np.linspace(0, 1, n)
    f = f0 + (f1 - f0) * k ** 0.6 + 30 * np.sin(2 * np.pi * 24 * k * d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-k * 3) * np.minimum(k / 0.03, 1) * g


def rip(d=0.42, g=0.3):
    n = int(d * SR)
    k = np.linspace(0, 1, n)
    x = hp(lp(rng.standard_normal(n), 6000), 900)
    gate = (rng.random(n) < 0.02).astype(float)
    gate = lp(gate * 30 + 0.25, 60)
    return x * np.clip(gate, 0, 1.4) * (1 - k) ** 0.6 * np.minimum(k / 0.02, 1) * g


def sizzle(d=2.0, g=0.06):
    return (hiss(d, 1.0) * 0.6 + crackle(d, 120, 1.0)) * g


def slap(g=0.35):
    """papir-sticker der klaskes på"""
    y = click(1.0)
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    b = lp(rng.standard_normal(n), 1800) * np.exp(-t * 40)
    out = np.zeros(n)
    out[: len(y)] += y * 0.6
    return (out + b) * g


SS = [0.0] + [LT(i) - 0.06 for i in range(1, len(LY))]
HV = [BT(90), BT(91), BT(92), BT(93)]

# ---- intro: solen står op (ringe popper), titlen klaskes på beatet ----
add(swish(0.5, 0.18), 0.05, -0.3)
for i, k in enumerate((0, 0.5, 1, 1.5)):
    add(pop(0.22), BT(k), (-0.2, 0.2)[i % 2])
add(slap(0.3), BT(0) - 0.02)
t1, dt = BT(1), (BT(5) - BT(1)) / 6
for i in range(6):
    add(slap(0.22), t1 + i * dt, (-0.4, 0.4)[i % 2])
    add(pop(0.1), t1 + i * dt + 0.01)
add(swish(0.3, 0.22), BT(4))
add(whoosh(0.35, 600, 4000, 0.25), 4.3)

# ---- papir-pop + sus ved hver ny scene ----
for i, t in enumerate(SS[1:], 1):
    add(pop(0.17), t, (-0.3, 0.3)[i % 2])
    add(swish(0.22, 0.16), t + 0.01, (0.3, -0.3)[i % 2])

# ---- motiver ----
for w, p in ((0, -0.5), (2, 0), (4, 0.5)):
    add(boing(0.12, 220, 600, 0.25), WT(0, w) - 0.04, p)          # vennerne popper op
add(riser(0.6, 0.22), WT(0, 6) - 0.1)                             # de letter
add(whoosh(0.7, 400, 3500, 0.35), WT(0, 6))
add(thud(0.5, 60), WT(1, 1))                                      # solen
add(jingle(0.1), WT(1, 1) + 0.02)
add(flutter(1.6, 30, 0.05), LT(2), 0)                             # flagranken
for d, p in ((0, -0.4), (0.07, 0.4)):
    add(swish(0.18, 0.2), WT(2, 4) + d, p)                        # sedler op af lommerne
add(flutter(0.8, 60, 0.08), WT(2, 6) + 0.05)
add(jingle(0.08), WT(2, 6) + 0.1)
add(engine(LE(3) - LT(3) + 0.4, 0.16), LT(3) - 0.06)              # bilen
add(whoosh(0.5, 300, 2500, 0.32), WT(3, 9) - 0.05, 0.6)           # skiltet suser forbi
add(thud(0.35, 62), WT(3, 9))
t0c, t1c = LT(4) - 0.06, WT(4, 8) - 0.12
for i in range(13):
    add(chalk(0.09, 0.12), t0c + i * (t1c - t0c) / 13, rng.uniform(-0.4, 0.4))   # tusch-krydser
add(slap(0.4), WT(4, 8) - 0.06)
add(ping(1760, 0.1), WT(4, 8))
add(sizzle(LE(5) - WT(5, 2) + 0.6, 0.07), WT(5, 2) - 0.04, -0.4)  # grillen syder
add(thud(0.25, 80), WT(5, 3) - 0.04, 0.4)                         # højtaleren
add(jingle(0.12), WT(5, 5))                                       # lyskæden tændes
for k in range(6):
    add(plink(500 + 70 * k, 0.12), WT(6, 2) + k * BEAT / 2, (-0.4, 0, 0.4)[k % 3])   # is-kugler
add(boing(0.2, 140, 380, 0.5), WT(6, 6) - 0.03)                   # tykke
add(click(0.9), WT(7, 4) - 0.01)                                  # knaldbonbon
add(thud(0.3, 90), WT(7, 4))
add(crackle(1.2, 80, 0.12), WT(7, 4) + 0.05)
add(boing(0.18, 260, 760, 0.4), WT(7, 8) - 0.06)                  # Zeppy-hop
add(whoosh(0.4, 800, 5000, 0.3), WT(7, 8))
add(swish(0.25, 0.2), LT(8))                                      # solbriller
add(ping(2093, 0.1), WT(8, 3) - 0.04)                             # guldstjernen
for i in range(6):
    tb = BT(np.ceil((LT(8) - B0) / BEAT) + i)
    if tb < LE(8) + 0.3:
        add(shutter(0.2), tb, rng.uniform(-0.6, 0.6))             # blitz
for i in range(10):
    add(plink(rng.uniform(800, 1500), 0.09), WT(8, 8) + i * 0.09, rng.uniform(-0.5, 0.5))   # dryp
add(lp(rng.standard_normal(int(2.3 * SR)), 500) * 0.25 * np.sin(np.linspace(0, np.pi, int(2.3 * SR))), LT(9) - 0.06, 0, 0.5)  # havnevand
add(ping(2600, 0.08), WT(9, 6))                                   # yuppie-briller
for i in range(9):
    add(pop(0.12), WT(10, 0) + i * 0.045, (i - 4) / 6)            # pomfritter
for i in range(6):
    add(slap(0.12), WT(10, 1) + i * 0.06, 0.5)                    # burger-lag
for i in range(int((LE(10) - LT(10)) / 0.09)):
    add(click(0.05), LT(10) + i * 0.09, -0.6)                     # uret drøner
add(slap(0.35), WT(10, 5) - 0.06, 0.4)                            # ANKER-mærkat
add(whoosh(2.0, 300, 2000, 0.22), LT(11) - 0.06)                  # vinden
add(jingle(0.12), WT(11, 7) - 0.04)                               # hatten
add(rip(0.45, 0.32), WT(12, 1))                                   # FORÅR rives af
add(whoosh(0.6, 500, 3000, 0.3), WT(12, 1) + 0.05, -0.5)
add(thud(0.55, 58), WT(12, 4))
add(thud(0.9, 48), WT(13, 0))                                     # omkvæd 1
add(whoosh(0.4, 300, 3000, 0.35), WT(13, 0) - 0.12)
add(swish(0.25, 0.2), WT(13, 0) - 0.02)                           # solens briller
for k in range(int((LE(13) - LT(13)) / BEAT) + 1):
    add(thud(0.12, 110), LT(13) + k * BEAT, 0.6)                  # strandbold
tR, tS = WT(14, 1), WT(14, 4)
tt = tR
while tt < tS:
    add(click(0.14), tt, 0.1)                                     # hjulet klikker
    u = (tt - tR) / (tS - tR)
    tt += 0.03 + 0.12 * u ** 2
add(ping(1568, 0.12), tS)
add(thud(0.3, 70), tS)
add(plink(600, 0.05), LT(15) + 0.2)
add(pop(0.3), WT(15, 3) - 0.06, 0.5)                              # tommel op
add(thud(0.4, 75), WT(15, 7) - 0.04, -0.5)                        # LUKKET-stempel
add(slap(0.3), WT(15, 7) - 0.04, -0.5)
add(engine(LE(16) - LT(16) + 0.6, 0.16), LT(16) - 0.06)
add(whoosh(0.5, 300, 2500, 0.3), WT(16, 6) - 0.2, 0.6)
add(riser(LT(17) - LE(16), 0.38), LE(16))                         # ind i solen
add(thud(0.95, 46), LT(17) - 0.06)                                # omkvæd 2
for i in range(6):
    add(click(0.12), LT(17) - 0.04 + i * 0.1, -0.3)               # løb på badebroen
add(whoosh(0.6, 400, 3000, 0.3), WT(17, 1))
add(splash(0.55), WT(17, 3))                                      # plask
add(whoosh(0.7, 400, 2500, 0.3), WT(18, 1) - 0.05)                # vinden tager tulipanen
add(swish(0.3, 0.2), WT(18, 1) + 0.1, 0.5)
add(riser(0.4, 0.2), WT(18, 4) - 0.35)
add(thud(0.5, 62), WT(18, 4))                                     # solsikken
add(pop(0.3), WT(19, 3) - 0.06, 0.5)                              # tommel op
add(pop(0.25), WT(19, 7) - 0.06, -0.4)                            # tankeboble
add(swish(0.2, 0.18), WT(19, 7) + 0.1, -0.4)
add(boing(0.16, 200, 620, 0.4), WT(20, 6) - 0.04)                 # banden hopper
add(thud(0.45, 60), WT(20, 6))

# ---- titel + outro ----
add(thud(0.7, 55), TITLE)
add(slap(0.4), TITLE)
for t in HV:
    add(pop(0.3), t)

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

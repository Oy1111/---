"""Loop-lyd til TikTok: klip [START, SLUT] af sangen og bag et crossfade ind i begge ender,
så lyden glider sømløst, når videoen starter forfra.
Brug: python loop_audio.py sang.mp3 START SLUT ud.wav [--x 0.25] [--beats beats.json]
- Med --beats (liste af slag-tider i sangtid) rettes SLUT, så længden er et helt antal takter (4 slag)
  med samme fase som START → loopet lander på slaget. Den nye længde udskrives: brug den som TOTAL.
- Med --bars N --barlen SEK regnes START baglæns fra SLUT (START = SLUT - N*takt). Brug det, når SLUT er låst af
  næste vokal (og START af et producer-tag): vælg SLUT = næste vokal - X - lidt luft. Scriptet advarer, hvis der er vokal i crossfadet.
- Halen (de sidste X s) blandes med sangen lige FØR START (fader ind); hovedet (de første X s) blandes
  med sangen lige EFTER SLUT (fader ud). Equal-power-kurver, ingen klik.
"""
import sys, json, argparse, subprocess, tempfile
import numpy as np, soundfile as sf
ap = argparse.ArgumentParser(); ap.add_argument('song'); ap.add_argument('start', type=float); ap.add_argument('end', type=float); ap.add_argument('out')
ap.add_argument('--x', type=float, default=.25); ap.add_argument('--beats'); ap.add_argument('--bar', type=int, default=4)
ap.add_argument('--bars', type=int); ap.add_argument('--barlen', type=float)
a = ap.parse_args()
tmp = tempfile.mktemp(suffix='.wav'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', a.song, '-ac', '2', '-ar', '48000', tmp], check=True)
y, sr = sf.read(tmp, dtype='float32')
S, E = a.start, a.end
if a.bars and a.barlen:
    S = E - a.bars * a.barlen; print(f'START regnet baglæns: {S:.3f} ({a.bars} takter à {a.barlen:.4f} s)')
if a.beats:
    b = np.array(json.load(open(a.beats))); per = np.median(np.diff(b))
    i0 = np.argmin(abs(b - S)); j = np.argmin(abs(b - E))  # gennemsnitligt slag INDEN FOR afsnittet (beat-trackere støjer lokalt)
    if j - i0 > 8: per = (b[j] - b[i0]) / (j - i0)
    n = round((E - S) / per / a.bar) * a.bar; E = S + n * per
    print(f'slag {per:.4f} s · {n} slag ({n // a.bar} takter) · SLUT rettet til {E:.3f}')
X = int(a.x * sr); s0, e0 = int(S * sr), int(E * sr)
mono = y.mean(1) if y.ndim > 1 else y
rms = lambda a0, a1: float(np.sqrt((mono[max(0, a0):a1] ** 2).mean() + 1e-12))
body = rms(s0 + sr, e0 - sr)
for nm, a0, a1 in (('før START', s0 - X, s0), ('efter SLUT', e0, e0 + X)):
    if rms(a0, a1) > .45 * body: print(f'ADVARSEL: kraftig lyd {nm} (crossfade-zonen) – vokal? flyt SLUT/START eller gør --x mindre')
main = y[s0:e0].copy(); L = len(main)
pre = y[max(0, s0 - X):s0]; post = y[e0:e0 + X]
w = np.linspace(0, 1, 2 * X)[:, None]           # 0 ved -X, 1 ved +X (loop-punktet midt i)
gA, gB = np.cos(w * np.pi / 2), np.sin(w * np.pi / 2)  # A = slut-siden, B = start-siden
# halen (u i [-X,0)): A = selve klippet, B = sangen før START
if len(pre) == X: main[L - X:] = main[L - X:] * gA[:X] + pre * gB[:X]
# hovedet (u i [0,X)): A = sangen efter SLUT, B = selve klippet
if len(post) == X: main[:X] = post * gA[X:] + main[:X] * gB[X:]
sf.write(a.out, main, sr)
print(f'{a.out}: {L / sr:.3f} s')

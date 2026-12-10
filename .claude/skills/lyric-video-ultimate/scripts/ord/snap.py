"""Snap ordtider til vokal-onsets + find hook-gentagelsens forskydning.

Brug:
  python snap.py words_raw.json vokal.wav words_snap.json [--off 13.0] [--tol 0.12]
      words_raw.json = [[ord, tid, linje], …] (tider i sangens tid); --off = vokalfilens starttid i sangen
  python snap.py --repeat vokal.wav A0 A1 LO HI [--off 13.0]
      finder den forskydning (LO..HI s), hvor RMS-kurven for [A0,A1] gentager sig bedst (hook 1 → hook 2).
      Er korrelationen >0,9, så lås hook 2's ordtider til hook 1 + forskydning (giver identisk sync).
"""
import sys, json, argparse, numpy as np, librosa

ap = argparse.ArgumentParser()
ap.add_argument("args", nargs="+")
ap.add_argument("--off", type=float, default=0.0)
ap.add_argument("--tol", type=float, default=0.12)
ap.add_argument("--repeat", action="store_true")
a = ap.parse_args()
hop = 128

if a.repeat:
    voc, A0, A1, LO, HI = a.args[0], *map(float, a.args[1:5])
    y, sr = librosa.load(voc, sr=22050)
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0]
    tt = np.arange(len(rms)) * hop / sr + a.off
    seg = lambda s, e: rms[slice(*np.searchsorted(tt, [s, e]))]
    A = seg(A0, A1); best = (-1, 0)
    for o in np.arange(LO, HI, 0.005):
        B = seg(A0 + o, A1 + o); n = min(len(A), len(B))
        c = np.corrcoef(A[:n], B[:n])[0, 1]
        if c > best[0]: best = (c, o)
    print(f"forskydning {best[1]:.3f} s  (korrelation {best[0]:.3f})")
    sys.exit()

raw, voc, outp = a.args[:3]
y, sr = librosa.load(voc, sr=22050)
env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
ons = librosa.onset.onset_detect(onset_envelope=env, sr=sr, hop_length=hop, backtrack=True, units="time", delta=0.05) + a.off
W = json.load(open(raw, encoding="utf8"))
out = []
for w, t, li in W:
    k = ons[np.argmin(abs(ons - t))]
    out.append([w, round(float(k) if abs(k - t) <= a.tol else t, 3), li])
for i in range(1, len(out)):  # monotont, min. 60 ms mellem ord
    if out[i][1] < out[i - 1][1] + 0.06: out[i][1] = round(out[i - 1][1] + 0.06, 3)
json.dump(out, open(outp, "w", encoding="utf8"), ensure_ascii=False)
for o, r in zip(out, W): print(f"{o[1]:7.3f} ({r[1]:6.2f}) L{o[2]:<2} {o[0]}")

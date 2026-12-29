"""Teksten: ord og tider i filmtid (sekunder). Hver blok er rækker af (ord, tid), skriftstørrelse og hvornår den er væk."""
O = (.96, .47, .16)          # accentfarven: den orange jeanstråd
def r(st, *o, f=None, luft=26, x=540): return dict(x=x, st=st, ord=[(o[i], o[i + 1]) for i in range(0, len(o), 2)], f=f, luft=luft)
# (rækker, væk, toppen y)
B = [
 ([r(112, 'I', .57, 'LIKE', .85, 'HOW', 1.10, 'SHE', 1.33), r(360, 'GLOW,', 1.51)], 2.16, 150),
 ([r(268, 'LIGHT', 2.28), r(268, 'BULB', 2.66)], 3.38, 140),
 ([r(112, 'ATTRACTED', 3.70, 'TO', 4.23, 'HER', 4.40), r(360, 'FLAME', 4.58, f=O)], 5.00, 150),
 ([r(112, "'CAUSE", 5.00, 'IT', 5.30, "DON'T", 5.43), r(280, 'BURN', 5.80, 'OUT', 6.26)], 6.72, 160),
 ([r(112, 'PRETTY,', 6.90, 'PRETTY', 7.36), r(360, 'RINGS,', 7.70)], 8.38, 150),
 ([r(268, 'WHITE', 8.50), r(268, 'GOLD', 8.90, f=O)], 9.62, 140),
 ([r(112, "THERE'S", 9.80, 'SOMETHING', 10.03), r(112, 'IN', 10.50, 'THE', 10.70, luft=20), r(330, 'BASS', 10.82)], 11.25, 120),
 ([r(112, 'AND', 11.29, 'IT', 11.44, 'SOUNDS', 11.58), r(340, 'LIKE', 12.02)], 12.44, 150),
 ([r(230, 'YOU', 12.46), r(96, 'AND', 13.10, luft=22), r(230, 'ME', 13.35, luft=22)], 14.22, 120),
 ([r(112, "DON'T", 14.33, 'IT', 14.60, 'SOUND', 14.78, 'LIKE', 15.20), r(300, 'DESTINY?', 15.60, f=O)], 17.20, 160),
 ([r(112, "IT'S", 17.50, 'A', 17.70, 'SUPER', 17.90), r(290, 'SYMPHONY,', 18.60)], 20.35, 160),
 ([r(230, 'YEAH,', 20.50, 'BUT', 21.25)], 21.95, 190),
 ([r(112, 'SHE', 22.20, 'GOT', 22.45, 'ME', 22.65), r(340, 'LIKE,', 22.82)], 23.66, 150),
 ([r(112, 'SHE', 23.78, 'GOT', 23.97, 'ME', 24.18), r(340, 'LIKE', 24.37)], 25.18, 150),
 ([r(330, "TRIPPIN'", 25.38)], 25.92, 170),
 ([r(104, 'BUT', 25.97, 'I', 26.15, 'NEVER', 26.37, 'TOOK', 26.66, 'NO', 27.07), r(330, 'SHROOM', 27.42, f=O)], 28.50, 155),
 ([r(112, 'RECOGNIZE', 28.65), r(300, 'MYSELF,', 29.27)], 29.78, 155),
 ([r(112, "I'M", 29.88, 'A', 30.09, 'DAMN', 30.22), r(360, 'FOOL', 30.55, f=O)], 31.72, 150),
 ([r(128, 'I', 31.95, 'LOST', 32.10, 'MY', 32.36, 'LOVE', 32.56, f={'LOVE': O}), r(92, 'TO', 32.86, 'THE', 33.12, luft=22), r(300, 'PARTY', 33.34)], 34.95, 130),
 ([r(200, 'MUSIC', 35.18), r(104, 'ALL', 35.68, 'OVER', 35.90, 'HER', 36.18, luft=24), r(250, 'BODY', 36.40, f=O, luft=24)], 37.72, 104),
 ([r(112, 'IF', 37.95, 'I', 38.13, 'HAD', 38.20, 'SOME', 38.48), r(340, 'PRIDE,', 38.70, f=O)], 39.17, 150),
 ([r(112, 'I', 39.27, 'WOULD', 39.40, 'GO', 39.60), r(360, 'HOME', 39.85)], 40.68, 150),
 ([r(112, 'BUT', 40.83, 'I', 41.06, 'CANNOT', 41.23), r(330, 'RELAX', 41.62)], 42.15, 155),
 ([r(112, 'ON', 42.25, 'MY', 42.38, 'DAMN', 42.65), r(360, 'OWN', 43.00)], 43.94, 150),
 ([r(260, 'BASS', 44.08), r(260, 'NOTE,', 44.48)], 44.89, 140),
 ([r(112, 'TRYNA', 44.90, 'TAKE', 45.27, 'HER', 45.50), r(360, 'HOME', 45.68)], 47.02, 150),
 ([r(260, 'KEY', 47.15), r(260, 'CHANGE,', 47.56)], 47.97, 140),
 ([r(112, 'TRYNA', 47.98, 'ROCK', 48.39, 'HER', 48.61), r(360, 'SOUL', 48.80, f=O)], 50.30, 150),
 ([r(128, 'I', 50.47, 'LOST', 50.65, 'MY', 50.93, 'LOVE', 51.12, f={'LOVE': O}), r(92, 'TO', 51.50, 'THE', 51.70, luft=22), r(300, 'PARTY', 51.95)], 52.42, 130),
 ([r(140, 'LIKE', 52.62, x=390), r(140, 'FOLLOW', 53.00, luft=20, x=390), r(140, 'COMMENT', 53.32, luft=20, x=390)], 53.75, 130),
 ([r(200, 'MUSIC', 53.80), r(104, 'ALL', 54.27, 'OVER', 54.46, 'HER', 54.74, luft=24), r(250, 'BODY', 54.95, f=O, luft=24)], 55.98, 104),
]
NOTE = 'POV: you gave her the left earbud'
def linjer(stak, creme):
    U = []
    for rk, til, y in B:
        fra = rk[0]['ord'][0][1] - .12; U.append((fra, til, stak(y, *[dict(ord=q['ord'], st=q['st'], til=til - .10, fra=max(q['ord'][0][1] - .20, fra), venter=0., luft=q['luft'], x=q['x'], **(dict(f=q['f'] if isinstance(q['f'], dict) else {o: q['f'] for o, _ in q['ord']}) if q['f'] else {})) for q in rk])))
    return U

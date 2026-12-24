# NorthSideBenji - Left Hollywood · "Den levende seddel"

- Musik: NorthSideBenji – "Left Hollywood" (prod. RoidBeatz; brugerens mp3). Klip 0:10,508–1:07,880 = 21 takter à 2,732 s (57,37 s), looper. Producer-tagget før verset og "See, I'll use you…" efter er skåret fra.
- Rapperens portræt (graveret og stiliseret, aldrig med våben/stoffer): pressefoto fra kunstnerens Viberate-side (og:image) → `refs/viberate.jpg` → `char/benji/cutout.png` → `assets/portrait_tone.png` (tonebillede, som graveres live) og `assets/portrait.png` (`tools/engrave.py`).
- Sedlen er en fantasi-seddel (THE NORTHSIDE RESERVE), ingen kopi af rigtige pengesedler. ROBERT BORDEN og FRANCS er tekst på opdigtede sedler uden portrætter. HENNY står kun som tekst (intet logo).
- Fonte: Cinzel, Cinzel Decorative, Pinyon Script, TikTok Sans (SIL Open Font License, via @fontsource).

Byg:
```
python3 ../skills/lyric-video-ultimate/scripts/loop_audio.py timing/song.mp3 0 67.88 clip.wav --x 0.18 --bars 21 --barlen 2.7319
node render.mjs video index.html raw.mp4 --fps 30 --audio clip.wav --workers 4
./postfx.sh raw.mp4 "NorthSideBenji - Left Hollywood.mp4"
```
Timing: `timing/gen.py` (markup.txt + overrides → `timing.js`, videotid = sangtid − 10,508). Ordtider: faster-whisper multi-offset-median (`timing/words_median.json`).

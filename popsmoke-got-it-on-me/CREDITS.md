# Pop Smoke - Got It On Me · "Rosevinduet"

- Musik: Pop Smoke – "Got It On Me" (brugerens mp3). Klippet går fra 20,025 til 73,95 s. Det er 20 takter à 2,69625 s (53,925 s): hook 1 og hele vers 1. Hook 2 starter lige efter slutningen med samme lyd som starten, så loopet lyder som sangen selv.
- Pop Smoke er tegnet som en stiliseret mindefigur i blyindfattet glas: bedende hænder, lukkede øjne, en stjernekrone. Der er ikke brugt fotos, og figuren er ikke lavet for at ligne ham.
  - Coverets hvide rose på sort, den violette palet og "Shoot for the Stars, Aim for the Moon" (stjerne og måne øverst i vinduerne) er hentet fra YouTube-thumbnailen (`refs/thumb.jpg`). Coveret er ikke kopieret.
- Våben- og stof-ord vises som symboler:
  - "shoot" og "automatic" → en basketball, der skydes mod en kurv.
  - "two fours" → to trøjer med nr. 24.
  - "pole" → en ridder med en vimpel.
  - "hidin'" → en figur bag et skjold.
  - "WOO" → lysringe.
  - "09" → en lystavle.
- Bandeord er censureret i teksten (n\*gga, n\*ggas).
- Fonte: Uncial Antiqua, Grenze Gotisch, UnifrakturMaguntia, IM Fell English, TikTok Sans (SIL Open Font License, via @fontsource).

Byg:
```
python3 ../skills/lyric-video-ultimate/scripts/loop_audio.py timing/song.mp3 0 73.95 clip.wav --x 0.16 --bars 20 --barlen 2.69625
node render.mjs video index.html raw.mp4 --fps 30 --audio clip.wav --workers 4
./postfx.sh raw.mp4 "Pop Smoke - Got It On Me.mp4"
python3 ../skills/lyric-video-ultimate/scripts/loop_check.py index.html
```
Timing:
- `timing/gen.py` laver `timing.js` ud fra markup.txt og overrides. Videotid = sangtid − 20,025.
- Ordtiderne kommer fra faster-whisper med flere offsets, og hvert ords tid er medianen af en klynge (`timing/fw_median.py`).

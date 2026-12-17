# King Von - Don't Want to Be Me · "Natkridt"

- Musik: King Von – "Don't Want to Be Me" (brugerens mp3). Klip 31,658–86,74 s = 28 takter à 1,9672 s (55,08 s), looper: hook 2 + hele verset til "bad news, huh?".
- King Von er tegnet som respektfuld gadekunst i kridt bagfra i coverets pose (armene oppe, guld trøje KING VON 64), aldrig med våben eller stoffer. Coverets palet og motiv (kridtkastet, resultattavlen) er hentet fra YouTube-thumbnailen (`refs/yt_thumb.jpg`), coveret kopieres ikke 1:1.
- Våben-/stof-ord vises som symboler: gunshots og boom → hvide lysblink, crack → en rigtig revne i asfalten, trap → en mørk dør med ordet TRAP. "killers, rapers and robbers" er kun anonyme skygger (rapers står kun som lille tekst). Bandeord er censureret i teksten (n*gga, sh*t).
- Fonte: Luckiest Guy, Gochi Hand, Caveat Brush, TikTok Sans (SIL Open Font License, via @fontsource).
- Avisen "THE SOUTHSIDE DAILY" er opdigtet.

Byg:
```
python3 ../skills/lyric-video-ultimate/scripts/loop_audio.py timing/song.mp3 0 86.74 clip.wav --x 0.16 --bars 28 --barlen 1.9672
node render.mjs video index.html raw.mp4 --fps 30 --audio clip.wav --workers 4
./postfx.sh raw.mp4 "King Von - Don't Want to Be Me.mp4"
python3 ../skills/lyric-video-ultimate/scripts/loop_check.py index.html
```
Timing: `timing/gen.py` (markup.txt + overrides → `timing.js`, videotid = sangtid − 31,658). Ordtider: faster-whisper multi-offset, klynge-median (`timing/fw_median.py`).

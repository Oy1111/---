# Dave & Tems - Raindance · "Det gyldne regnmaleri"

- Musik: Dave & Tems – "Raindance" (brugerens mp3; klip 0:17,0–1:12,8 = 33 takter, looper).
- Albumcover "The Boy Who Played the Harp" (sangens eget cover; logo og tekst fjernet) bruges som verden i første og sidste scene.
- Fotos af Dave (malet/stiliseret): Wikimedia Commons, CC BY-SA – fotograf og præcis licens står på filsiderne:
  - https://commons.wikimedia.org/wiki/File:Dave_Brussels_-_ING_arena_06022026.jpg (refs/web/dave_brussels.jpg → assets/dave_close.png)
  - https://commons.wikimedia.org/wiki/File:Santan_Dave_(cropped).jpg (refs/web/c_Santan_Dave.jpg → assets/dave_walk.png)
- Fonte: Cormorant Garamond, Anton, TikTok Sans (SIL Open Font License, via @fontsource).

Byg: `node render.mjs video index.html raw.mp4 --fps 30 --audio clip.wav --workers 4 && ./postfx.sh raw.mp4 "Dave & Tems - Raindance.mp4"`
(clip.wav: `python3 ../skills/lyric-video-ultimate/scripts/loop_audio.py timing/song.mp3 17.0 72.8 clip.wav --beats timing/beats_raw.json` – loop-lyd med crossfade bagt ind)
Timing: `timing/gen.py` → `timing.js` (videotid = sangtid − 17,0).

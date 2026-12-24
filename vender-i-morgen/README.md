# Dangho, Doller – Vender i Morgen (Vaskekælderen)

55,23 s = 1657 billeder ved 30 fps, 1080×1920, sømløst loop. Udsnit af sangen: 1:20–2:15 (hele den tekst, brugeren sendte). Opskrift: §AL i `.claude/skills/lyrik-videos-dk/references/scene-opskrifter.md`.

**Idé:** alt sker i en vaskekælder om natten. Tromlen er verden, displayet tæller ned til i morgen, og når tromlen vender, bliver det morgen.

## Sådan bygges den

Kør fra `kode/`. Alt tungt havner i arbejdsmappen (`VASK`, ellers `kode/arbejde/`) og ligger ikke i repoet.

1. `./opsaet.sh`: skrifter, jordklode-billeder og alle færdige plader (`plader/`: maskinen, tromlen, rummet, elevatoren) lægges på plads på få sekunder. **Så er punkt 2-5 ikke nødvendige** (prøvet forfra 2026-12-24). Skal der bygges nye ting i Blender: `./opsaet.sh blender`, der også henter teksturerne.
2. `python3 sy.py barn,tung,ny,h0,h1,h2,h3,h4,h5`: trøjerne sys og hænges op (stofsimulering).
3. `python3 tumlesim.py`, derefter `python3 tumle.py tom 0 24 1 10 560` og `python3 tumle.py toej 0 112 1 7 560`: tromlen og tøjet i den.
4. `./koe.sh`, `./koe2.sh`: alle opstillinger, én fil pr. lysgruppe.
5. `python3 doer.py A 0 12 1 5 .75` og `python3 doer.py B 0 23 1 4 .75`: elevatordørene og holdet, der går ind. Figurerne kommer fra `template/traesnit/fig/fabrik.py`, som bruger `langt-vaek/figurer/lib.py`. Kroppene (glb-filer) laves med `langt-vaek/figurer/mk.py`; sæt `FIGURGLB` til mappen med dem.
6. `python3 samlet.py ark ark.png 0 55.2 .5`: kontaktark. `python3 klip.py kl 0 29`: nabobilleder ved hvert klip.
7. `./render.sh`: fire dele på én gang (ca. 7 minutter på 4 kerner).
8. `./saml.sh film.mp4`: samler delene uden lyd (ca. 80 MB). `python3 kontrol.py film.mp4` leder efter sorte, hvide og frosne billeder.
9. Læg lyden på med `.claude/skills/lyric-video-ultimate/scripts/loop/loopmux.py`, så loopet ikke klikker, og kontrollér med `looptjek.py`.

Python-pakker: `bpy`, `numpy`, `numba`, `opencv-python-headless`, `skia-python`.

## Lyd

`lyd/ordtider.json` har starttiden for hvert ord (sekunder i videoen). De er lavet med to uafhængige alignments af vokalsporet. Sangen selv ligger ikke i repoet.

Brugerens mp3 har ødelagte pakker på 10–60 ms, som høres som høje knæk (i videoen ved 6,76, 22,01, 34,82 og 37,11 s). Rækkefølgen er:

1. Afkod mp3'en som float: `ffmpeg -i sang.mp3 -c:a pcm_f32le full_f.wav`. En almindelig 16-bit wav klipper fejlene, så de er sværere at finde.
2. `python3 lyd/reparer.py`: reparerer stederne og skriver `full_r.wav`.
3. `python3 lyd/loop.py`: klipper udsnittet, lægger sømmen på et taktslag og holder sand top under −1 dB. Skriver `loop.wav` (−10,5 LUFS, som den forrige video).

## Kilder

Se `assets/KREDITERING.md`.

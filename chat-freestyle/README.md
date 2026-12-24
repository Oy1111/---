# Sondergaard – Chat Freestyle (Andedammen)

54,63 s = 1639 billeder ved 30 fps, 1080×1920, sømløst loop på 33 takter (145 BPM). Udsnit af sangen: 0:12–1:07, dvs. omkvæd 1, hele verset og omkvæd 2. Udeladt: den talte intro ("Vent har Anton lavet det her … 28 … Yeah") og den sidste gentagelse af omkvædet. Opskrift: §AO i `.claude/skills/lyrik-videos-dk/references/scene-opskrifter.md`.

**Idé:** et *stream* er en strøm, og en and siger *rap*. Derfor er chatten badeænder i en å om natten, streameren er anden med headset, og alt, han rapper om, males med lys over vandet i lang lukketid. "På **anden** dag" passer af sig selv, og AND lyser op inde i "alle de **AND**re" og "m**AND**en".

Skoven er et ægte 360°-foto. Badeanden er udklip af en rigtig badeand fra 96 vinkler. Resten er tegnet lys. Ingen AI-billeder, og videoen bygges ikke i et 3D-program (Blender bruges kun til ande-udklippene).

## Sådan bygges den

1. `./opsaet.sh`: henter skoven og anden (Poly Haven, CC0), pakker de 96 færdige ande-udklip ud (`and/faerdig/`) og laver skovens tekstur. Én gang, ca. et minut. Skal anden laves om i Blender: `./opsaet.sh blender` (35 minutter).
2. `kode/ark.sh NAVN`: hele filmen som 8 kontaktark, et billede hvert kvarte sekund (ca. 1½ minut).
3. `python3 kode/film.py stil ud.jpg 1.2,3.4,5.6 4`: enkelte billeder i halv størrelse, her i 4 kolonner.
4. `kode/render.sh`: 12 bidder i en kø, fire ad gangen (ca. 11 minutter på 4 kerner). `kode/render.sh 3 4` renderer kun de to bidder om.
5. Mens den kører: `python3 kig.py ud.jpg 216 10 13.7-13.83:2 15.3-15.6:2` fra `kode/` lægger billeder fra de færdige bidder op på ét ark, så hver overgang kan ses billede for billede.
6. `kode/saml.sh film.mp4`, derefter `python3 kode/kontrol.py film.mp4`.
7. Lyd og loop: `loopmux.py`, `looptjek.py`, `lydtjek.py` og `blink.py` i `.claude/skills/lyric-video-ultimate/scripts/loop/`.

Python-pakker: `numpy`, `numba`, `scipy`, `opencv-python-headless`, `skia-python`, `OpenEXR`, `soundfile` og `bpy` (kun til udklippene).

| Fil | Indhold |
|---|---|
| `film.py` | rækkefølgen: tabellen `OV` (scene, overgang, start, slut), note og vandmærke |
| `tekster.py` | al tekst: tabellen `TX` (fra, til, rækker med y og højde, ordtider) |
| `scA.py`, `scB.py`, `scC.py` | omkvæd 1, verset, omkvæd 2 og slutkortet |
| `fx.py` | kamera, døgnets gang, flokke, plask, gnister, 15 overgange |
| `lys.py` | motoren: lysstreger, ænder, spejling i vandet, skær, filmkorn |
| `verden.py` | skoven og vandet: 360°-foto, krusninger der går op i loopet, lys fra lamperne på træerne |
| `teg.py`, `skilte.py` | alle lystegninger og fysiske skilte |
| `geo.json` | omrids af Danmark (Natural Earth) |

## Lyd

`lyd/ordtider.json` har starttiden for hvert ord (sekunder i videoen). `lyd/ord.py` laver den, og `lyd/loop.py` klipper udsnittet, så breaket og droppet lige før omkvædet ligger i sømmen. Sangen selv ligger ikke i repoet: læg den som `lyd/sang.mp3`.

## Kilder

Se `assets/KREDITERING.md`.

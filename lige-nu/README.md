# Ukendt Kunstner – Lige nu (Løvblæseren)

55,17 s = 1655 billeder ved 30 fps, 1080×1920, sømløst loop på 20 takter (87 BPM). Udsnit af sangen: omkvædets første fire takter (2:02) og vers 1 fra "Så vi bestiller bare en Uber" til "Så jeg flyver højt som Peter Pan gør". Udeladt: versets fire første linjer, omkvædets øvrige gentagelser og hele vers 2. Opskrift: §AP i `.claude/skills/lyrik-videos-dk/references/scene-opskrifter.md`.

**Idé:** *blæst* betyder både skæv og vind. En løvblæser blæser efterårsbladene væk, og under dem ligger alt det, de rapper om. Kameraet kigger lige ned mod jorden hele vejen, og kun jorden skifter: fortov, plæne, vej, rist, fodboldbane, brosten, rød løber, strand, skolegård og park.

Blade og belægning er ægte fotos. Tingene er scannede eller modellerede ting, fotograferet én gang lige oppefra i Blender (færdige udklip i `ting/`). Selve filmen er 2D: alle blade er fysik i numba, ordene er malet på jorden, og intet kører i et 3D-program. Ingen AI-billeder.

## Sådan bygges den

1. `./opsaet.sh` henter bladfotos (ambientCG) og jordfotos (Poly Haven) og laver `kode/blade.npz`. Under et minut på en hurtig forbindelse. Det ligger ikke i repoet, fordi det fylder ca. 300 MB.
2. `python3 kode/film.py ark ud.jpg 0 13.8 .3 12`: kontaktark (fra, til, trin, kolonner). Kør fire dele samtidig, så er hele filmen klar på ca. et halvt minut.
3. `python3 kode/film.py stil ud.jpg 1.2 3.4 5.6`: enkelte billeder. `python3 kode/film.py bil mappe 1.2 3.4`: i fuld størrelse.
4. `kode/render.sh`: 12 bidder i en kø, fire ad gangen (ca. 5,5 minut på 4 kerner). `kode/render.sh 3 4` renderer kun de to bidder om. `kode/lap.sh 463-522` renderer kun de billeder om, og `lapper.py` (se punkt 7) sætter dem ind.
5. `python3 kig.py ud.jpg 216 10 13.7-13.9:1` fra `kode/`: billeder fra de færdige bidder på ét ark, så hver overgang kan ses billede for billede.
6. `kode/saml.sh film.mp4`, derefter `python3 kode/kontrol.py film.mp4`.
7. Lyd og loop: `lapper.py`, `loopmux.py`, `looptjek.py`, `lydtjek.py` og `blink.py` i `.claude/skills/lyric-video-ultimate/scripts/loop/`.

Tingene laves om med `kode/blender/alle.sh` (kræver `bpy` og `python3 kode/hent.py ting`; ca. 20 minutter), men de færdige udklip ligger allerede i `ting/`. Prøvet forfra i lille størrelse 2026-12-23: alle 63 udklip bliver lavet. Skyggerne og handsken bruger kroppene fra `langt-vaek/figurer/mk.py`.

Python-pakker: `numpy`, `numba`, `opencv-python-headless`, `skia-python`, `soundfile` og `scipy`.

| Fil | Indhold |
|---|---|
| `film.py` | kører filmen: stills, ark, billeder og bidder |
| `overgang.py` | tabellen `SK_` med de 20 skift, noten og vandmærket |
| `scA.py`, `scB.py`, `scC.py` | de 20 scener (S1–S4, S6–S21; nummer 5 udgik) |
| `scene.py` | grundscenen `Sc` og løvblæseren `Mund`, der sigter på ordene i takt |
| `motor.py` | blad-motoren: tusindvis af blade med vind, stød, hvirvler, tumlen, skygge og bevægelsessløring |
| `grund.py` | jorden, kameraet, ordene (`Ord`: maling, kridt, spray, tryk, gravet i sand), grus |
| `hjaelp.py` | ting, papir, røg, mærkater, sløring, ord og figurer lavet af blade, popcorn |

## Lyd

`lyd/ordtider.json` har starttiden for hvert af de 188 ord. `lyd/ord.py` laver den, og `lyd/loop.py` klipper udsnittet. Loopet er sangens egen overgang fra "Peter Pan gør" til omkvædet, så sømmen er helt naturlig. Sangen selv ligger ikke i repoet: læg den som `lyd/sang.mp3`.

## Kilder

Se `assets/KREDITERING.md`.

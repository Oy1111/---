# Benny Jamz – Kold Sport (Alt er kort)

55,23 s = 1657 billeder ved 30 fps, 1080×1920, sømløst loop på 26 takter (113 BPM). Udsnit af sangen: 0:08–1:03. Opskrift: §AN i `.claude/skills/lyrik-videos-dk/references/scene-opskrifter.md`.

**Idé:** kold sport er ishockey, ishockey er samlekort, og derfor er alt i sangen et *kort*, der smækkes ned i isen på slaget. Benny er "1/1"-kortet i cracked ice-folie. De andre er grå, almindelige kort uden ansigt. Til sidst suges alle kort ned i pakken, den lukker sig, og videoen starter forfra. Ingen 3D-program og ingen AI-billeder.

## Sådan bygges den

Kør fra `kode/`. Alt tungt havner i arbejdsmappen (`KS`, ellers `kode/arbejde/`) og ligger ikke i repoet.

1. `./opsaet.sh`: henter covers, is-teksturer og udklipsmodellen, og klipper rapperen fri.
2. `./ark.sh NAVN 0 6 .3`: kontaktark over et stykke af filmen (fra, til, trin i sekunder), i `st/NAVN.jpg`.
3. `./render.sh`: 12 bidder i en kø, fire ad gangen (ca. 12 minutter på 4 kerner). `./render.sh 3 4` renderer kun de to bidder om.
4. `./saml.sh film.mp4`: samler bidderne uden lyd. `python3 kontrol.py film.mp4` leder efter sorte, hvide og frosne billeder, og `scripts/loop/blink.py` i `lyric-video-ultimate` finder korte blink.
5. Skal noget rettes bagefter, så render kun det stykke: `./lap.sh pakke 44 138` (fra, til i billeder). Saml bagefter bidder og lapper med `scripts/loop/lapper.py`, fx `lapper.py film.mp4 11600k del00.mp4@0:0-44 pakke.mp4@44 del01.mp4@138 …`.
6. Læg lyden på med `.claude/skills/lyric-video-ultimate/scripts/loop/loopmux.py`, og kontrollér med `looptjek.py`.

Python-pakker: `numpy`, `numba`, `opencv-python-headless`, `skia-python`, `onnxruntime`.

| Fil | Indhold |
|---|---|
| `film.py` | rækkefølgen: tabellen `OV` (scene, overgang, start, slut), note og vandmærke |
| `txt.py` | al tekst: tabellen `TX` (fra, til, rækker med y og højde) |
| `scA.py`, `scB.py`, `scC.py` | scenerne 0–8, 9–16 og 17–24 |
| `fl.py` | kamera, kort der falder på slaget, 13 overgange |
| `art1.py`, `art2.py` | alle kortene, tegnet i skia |
| `kort.py` | kort-motoren: papir, folie, bøjning, rive, splintre, skygge, tekst |
| `ism.py`, `ting.py`, `sted.py` | sort is, lys, teksturer, kameramatematik |
| `geo.json` | omrids af Danmark og Tyskland (Natural Earth) |

## Lyd

`lyd/ordtider.json` har starttiden for hvert ord (sekunder i videoen). `lyd/loop.py` klipper udsnittet, lægger sømmen lige før "Nej" og holder toppen under −1 dB. Sangen selv ligger ikke i repoet.

## Kilder

Se `assets/KREDITERING.md`.

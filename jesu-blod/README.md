# Ukendt Kunstner – Jesu Blod (Den røde tråd)

56,00 s = 1680 billeder ved 30 fps, 1080×1920, sømløst loop på 28 takter (120 BPM). Udsnit af sangen: vers 1 fra "Hvis harddisken brænder sammen" til "for min verden er på hovedet" (1:07,5–2:03,5), ét stykke uden klip. Udeladt: det første omkvæd, "De si'r hver dag er en fest dag…", "Jeg prøver at rette op på kursen… saltmine" og alt efter "på hovedet". Opskrift: §AQ i `.claude/skills/lyrik-videos-dk/references/scene-opskrifter.md`.

55 s ville være 27½ takt, så lilletrommen kom skævt i loopet. Derfor 56.

**Idé:** coveret er blevet levende. Hele filmen er tegnet i coverets mørkeblå og hvide streg, og den eneste farve er vinen. Den er den røde tråd: den løber fra scene til scene, fylder manden, flaskerne, planten og bogstaverne, og på "for min verden er på hovedet" vender hele værelset sig, så filmen kan begynde forfra.

Alt er 2D i skia og numpy. Ingen 3D og ingen AI-billeder.

## Sådan bygges den

Alt, der skal bruges, ligger i mappen. `./opsaet.sh` er kun til den, der vil skære delene ud af coveret igen.

1. `python3 kode/film.py ark ud.jpg 0 14 .4 12`: kontaktark (fra, til, trin, kolonner). Kør fire dele samtidig, så er hele filmen klar på under et halvt minut.
2. `python3 kode/film.py stil ud.jpg 1.2 3.4 5.6`: enkelte billeder. `BR=720 K_=3` foran giver store billeder i tre kolonner.
3. `kode/render.sh`: 12 bidder i en kø, fire ad gangen (ca. 2,5 minut på 4 kerner). `kode/render.sh 3 4` renderer kun de to bidder om.
4. `cd kode; python3 kig.py ../ud.jpg 170 14 6.0-6.6:2`: billeder fra de færdige bidder, så hver overgang kan ses billede for billede.
5. `kode/saml.sh film.mp4`, derefter `python3 kode/kontrol.py ud/film.mp4`.
6. Lyd og loop: `loopmux.py`, `looptjek.py`, `lydtjek.py` og `blink.py` i `.claude/skills/lyric-video-ultimate/scripts/loop/`.

Python-pakker: `numpy`, `opencv-python-headless` og `skia-python`. Til lyden også `scipy` og `soundfile`.

| Fil | Indhold |
|---|---|
| `film.py` | tabellen `SK` med de 25 scener; stills, ark og bidder |
| `linje.py` | stregen: farvekoden, blæk-kanten, penselstrøg, skrift der fyldes med vin, og tekstsiderne `SIDER` |
| `ting.py` | flaske, glas, prop, proptrækker-præsten, rose, pille, flamme, dråber, stråle, taleboble, stearinlys, manden, glorie, lampe, gardin, hånd |
| `sA.py`, `sB.py`, `sC.py` | scenerne i rækkefølge |
| `overgang.py` | de 22 overgange, noten og vandmærket |
| `dele.py`, `dele_former.py` | skærer rum, krop, arm, hoved og plante ud af coveret |
| `ark_ting.py`, `proeve.py` | alle ting på ét ark, og hurtige prøvebilleder |

**Farvekoden:** alt tegnes med rene farver, hvor rød kanal er hvid streg, grøn kanal er vin, og sort er mørkeblå. Først til sidst laver `blaek()` det om til coverets farver, giver stregen en ujævn trykkant og lægger papirkorn på. Derfor passer det udklippede cover og det nytegnede sammen, og en scene kan vendes til negativ med ét tal.

## Lyd

`lyd/ordtider.json` har starttiden for hvert ord. `lyd/ordtid.py` laver den, og `lyd/loop.py` klipper udsnittet. Sangen selv ligger ikke i repoet: læg den som `lyd/sang.mp3`, og kør `loop.py` fra `lyd/`.

## Kilder

Se `assets/KREDITERING.md`.

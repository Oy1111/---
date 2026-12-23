# D1ma – Moonlight (Knoglefolket), coverversionen

54,47 s = 1634 billeder ved 30 fps, 1080×1920, sømløst loop på 27 takter (119 BPM). Samme udsnit, lyd og ordtider som [Karaokemånen](../moonlight/README.md), men billederne er bygget ud fra sangens cover. Opskrift: §AS i `.claude/skills/lyrik-videos-dk/references/scene-opskrifter.md`.

**Idé:** coveret er blevet levende. Coverets knoglemand og en hun med coverets krøllede hår er kærester i måneskin, og de spiller hver linje bogstaveligt. Coverets to halvmåner om titlen er parenteser: de åbner sig om hvert ord, præcis når det synges, og lukker til en måne, når der er stille.

Alt er tegnet i 2D med hvid blyant på sort papir: streger, der følger formen, lys fra månen og blød dis som på coveret. Ingen 3D-verden, ingen fotos af mennesker og ingen AI-billeder.

## Sådan bygges den

1. `./opsaet.sh`: henter coveret til forsiden af "Måneposten". Få sekunder.
2. `python3 kode/film.py stil ud.jpg 0.7 26.9 47.3`: enkelte billeder. `python3 kode/film.py ark ud.jpg 0 9.4 .4 8`: kontaktark (fra, til, trin, kolonner).
3. `kode/stills.sh navn 300 4 1.5 2.4 4.0 …`: mange billeder på fire processer. `kode/overg.sh`: alle 31 overgange i seks billeder hver (`st/ov_*.jpg`).
4. `kode/render.sh`: 12 bidder i en kø, fire ad gangen. `kode/render.sh 3 4` renderer kun de to bidder om.
5. `cd kode; python3 kig.py ../ud.jpg 170 14 13.7-13.9:1`: billeder fra de færdige bidder.
6. `kode/saml.sh film.mp4`, derefter `python3 kode/kontrol.py ud/film.mp4`.
7. Lyd og loop: `loopmux.py`, `looptjek.py`, `lydtjek.py` og `blink.py` i `.claude/skills/lyric-video-ultimate/scripts/loop/`.

Python-pakker: `numpy`, `opencv-python-headless`, `pillow` og `numba`. Til lyden også `scipy` og `soundfile`.

| Fil | Indhold |
|---|---|
| `blyant.py` | tegnemotoren: knogler, kæder, kugler, former, kraniet, månen, skravering, lyskegler, dis, kamera og færdige lag |
| `figur.py` | skelettet med led: arme og ben finder selv ud af albue og knæ, hænder, hår, hjerte, øjne |
| `ting.py` | stjerner, bakke, gravsten, træer, kister |
| `tekst.py` | siderne med tekst, halvmånerne og tjekket af, hvor længe hvert ord kan ses (`synlig`) |
| `sA.py` … `sD.py` | de 32 scener, en funktion pr. scene |
| `overgang.py` | de 31 overgange, noten og vandmærket |
| `film.py` | kører filmen: stills, ark og bidder |
| `maanekort.py` | laver `dele/maane.png` ud fra NASA's månekort |

## Lyd

`lyd/ordtider.json` har starttiden for hvert ord. `lyd/ordtid.py` laver den, og `lyd/loop.py` klipper udsnittet. Sangen selv ligger ikke i repoet: læg den som `lyd/sang.mp3`. Der er ét støjudbrud på 30 ms ved 27,26 s, som også er i den originale sang.

## Kilder

Se `assets/KREDITERING.md`.

# D1ma – Moonlight (Karaokemånen)

54,47 s = 1634 billeder ved 30 fps, 1080×1920, sømløst loop på 27 takter (119 BPM). Udsnit af sangen: fra "Vi danser kun i moonlight" til "Natten, det' vores tid". Udeladt: versets første fire linjer, omkvædets anden halvdel, "Jeg ændre måden…", vers 2 og gentagelserne. Opskrift: §AR i `.claude/skills/lyrik-videos-dk/references/scene-opskrifter.md`.

**Idé:** en karaokevideo fra 90'erne, hvor månen er den hoppende bold. Den lander på hvert ord, præcis når det synges, og ordet bliver farvet. Billederne er rigtige gamle farvefilm, klippet, så de viser det, der bliver sagt.

Lodtrækningen gav en skærm (karaoke). Alt er 2D: filmstykker, NASA's månekort lagt på en kugle, to billeder fra rumstationen og tegnede ting (nøglehul, avis, lomme, urskive). Ingen AI-billeder.

## Sådan bygges den

1. `./opsaet.sh`: henter de 36 filmstykker (kun de sekunder, der bruges), månen, rumstationen og coveret. Ca. 2 minutter. Det ligger ikke i repoet, fordi det fylder ca. 600 MB.
2. `python3 kode/film.py ark ud.jpg 0 14 .4 12`: kontaktark (fra, til, trin, kolonner). `python3 kode/film.py stil ud.jpg 1.2 3.4 5.6`: enkelte billeder.
3. `kode/render.sh`: 12 bidder i en kø, fire ad gangen. `kode/render.sh 3 4` renderer kun de to bidder om.
4. `cd kode; python3 kig.py ../ud.jpg 170 14 13.7-13.9:1`: billeder fra de færdige bidder, så hver overgang kan ses billede for billede.
5. `kode/saml.sh film.mp4`, derefter `python3 kode/kontrol.py ud/film.mp4`.
6. Lyd og loop: `loopmux.py`, `looptjek.py`, `lydtjek.py` og `blink.py` i `.claude/skills/lyric-video-ultimate/scripts/loop/`.

Python-pakker: `numpy`, `opencv-python-headless` og `pillow`. Til lyden også `scipy` og `soundfile`.

| Fil | Indhold |
|---|---|
| `film.py` | kører filmen: stills, ark og bidder; støv, ridser, korn og vignet |
| `skud.py` | de 35 skud: film, tekst og ting pr. skud |
| `bold.py` | månens bane gennem hele videoen: den lander på hvert ord og spinder som en rigtig måne |
| `overgang.py` | de 34 overgange, noten og vandmærket |
| `grund.py` | filmstykker (`klip`), farver (`duo`, `hd`, `blaa`), månen (`maane`), ord der farves fra venstre (`Ord`) |
| `hent.py` | hvilke film og hvilke sekunder, og hentningen |

## Lyd

`lyd/ordtider.json` har starttiden for hvert ord. `lyd/ordtid.py` laver den, og `lyd/loop.py` klipper udsnittet. Sangen selv ligger ikke i repoet: læg den som `lyd/sang.mp3`. Der er ét støjudbrud på 30 ms ved 27,26 s, som også er i den originale sang.

## Kilder

Se `assets/KREDITERING.md`.

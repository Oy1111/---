# D1ma, Vc Barre – Come my Way (Magneten)

55,13 s = 1654 billeder ved 30 fps, 1080×1920, sømløst loop på 125 slag (136 BPM). Udsnit af sangen: 0:09,25–0:56,44 (hele Vc Barres vers, D1mas vers og omkvædet) og bagefter introen 0:01,29–0:09,25, så sangen selv går fra intro til vers, når klippet starter forfra.

**Idé:** "Come my way" er en magnet. Alt kommer hans vej: pengene, blikkene og politiet. En rød magnet kører hen over et sort bord med 170.000 jernspåner, og spånerne samler sig til det, teksten siger. *Ena dan älskad, andra dan hatad* er magnetens to poler, der trækker og skubber. Ting af metal ligger ovenpå og flyver hen til magneten. Rød er den eneste farve. Scenerne står linje for linje i skillets `references/scene-opskrifter.md` §AY.

Magneten er den eneste ting fra Blender (36 små billeder). Alt andet er rigtige fotos og lys regnet i Python. Ingen AI-billeder.

## Sådan bygges den

1. `./opsaet.sh`: henter gummimåtten fra ambientCG, Vc Barres pressefoto og tre covers, og klipper dem fri. Billeder af rigtige mennesker og sangen ligger ikke i repoet.
2. Læg sangen som `lyd/sang.mp3`, og kør `cd lyd && python3 loop.py`. Den laver `loop.wav`. Ordtiderne ligger klar i `lyd/ordtider.json`.
3. `LYS_ROD=$PWD python3 kode/samlet.py stills prove 1.2 9.9 21.8`: tre billeder i fuld størrelse i mappen `prove/`.
4. `./render.sh`: 24 bidder, fire ad gangen (ca. 2 s pr. billede pr. kerne, ca. 15 minutter på 4 kerner). `./render.sh 7 8` renderer kun de to om. Bid *i* er billede `1654*i/24` til `1654*(i+1)/24`.
5. `python3 kig.py ark.jpg 9 200 --fra 12 --til 14 --trin .1`: billeder fra de færdige bidder. **Se hvert skift igennem her, også midt i det.** `python3 enkelt.py` leder efter enkelte billeder, der ikke hører til. `python3 taet.py` regner hvert 24. billede om for sig selv (`taet.py 8` tager flere) og sammenligner med bidderne (sådan blev det fundet, at BOOM og POW var brændt hvide i den første udgave).
6. `./saml.sh "D1ma, Vc Barre - Come my Way (Magneten).mp4"`: samler, lægger lyden på og koder. Derefter `python3 ../rica/kode/kontrol.py film.mp4`.

`kode/` er en genvej ind i skillet (`template/lys/magnet/come_my_way/`), så koden kun findes ét sted.

| Fil | Indhold |
|---|---|
| `../.claude/skills/lyrik-videos-dk/template/lys/magnet/` | motoren: spåner, bord, magnet, ting i metal, tidslinje. Se dens `README.md` og `start.py` |
| `kode/sc_a.py`–`sc_e.py` | scenerne i rækkefølge: Barres vers, fordobling og køreskole, D1mas vers, omkvædet, slutkortet |
| `kode/tekst.py` | hver linje, hvor stort hvert ord er, og hvordan det skubber spånerne væk. `python3 tekst.py` viser, hvor længe hvert ord står |
| `kode/samlet.py` | hele filmen: `del`, `stills`, `tabel` |
| `lyd/` | `ordtider.json` har starttiden for hvert ord. `ordtid.py` skriver den, og `loop.py` klipper udsnittet |

Python-pakker: `numpy`, `numba`, `scipy`, `opencv-python-headless`, `skia-python`, `soundfile`, og `rembg` til `opsaet.sh`.

## Kilder

- Gummimåtten: ambientCG `Rubber004` (CC0).
- Håndjern, kromkranie, stopskilt, stilet, redningskrans, galakse og æsel: fotos fra Open Images (CC BY 2.0). Fotograferne står i skillets `template/lys/magnet/foto/KREDITERING.md`.
- Hesten: Eadweard Muybridge, "The Horse in Motion"-serierne fra 1880'erne (fri). Kortet: Natural Earth (fri).
- Vc Barres foto er hans pressefoto. D1mas silhuet er fra coveret "Tom Indeni", vedhængene er fra Vc Barres cover "Kejsar", og sangens eget cover er med som en ting. Rettighederne er fotografernes og pladeselskabernes.
- Mercedes, AMG, Hennessy, Rolex og Nike er de ægte mærker og tilhører firmaerne.
- Skrift: Anton (OFL).

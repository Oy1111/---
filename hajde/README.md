# Benny Jamz, Gilli, Kesi – Hajde (Skyggehånden)

54,67 s = 1640 billeder ved 30 fps, 1080×1920, sømløst loop på 23 takter (101 BPM). Udsnit af sangen: omkvædet og hele første vers (0:18,4–1:06,1) og bagefter de tre takter lige før omkvædet (0:11,5–0:18,4), så sangen kører videre af sig selv, når klippet starter forfra.

**Idé:** "Tag min hånd". Hele videoen er skyggerne af to hænder på en solbeskinnet væg. Lyset viser, hvor vi er: vinduet derhjemme, flyet, kirken, øen. Hænderne spiller hver linje, og skyggerne kan røre ved rigtige ting: en telefon, et Rolex, en stikkontakt, en kalender, en ring. Farven er coverets lyserøde solnedgang, og den er den eneste. Scenerne står linje for linje i skillets `references/scene-opskrifter.md` §AW.

Hænderne er en rigtig 3D-hånd med 15 led, men kun dens omrids bliver brugt, som skygge. Kronen er den eneste ting fra Blender (ét stillbillede). Ingen AI-billeder.

## Sådan bygges den

1. `./opsaet.sh`: henter væggene og himlen fra Poly Haven, tre billeder fra musikvideoen og to covers. Billeder af rigtige mennesker og sangen ligger ikke i repoet.
2. Læg sangen som `lyd/hajde.mp3`. `cd lyd && ffmpeg -i hajde.mp3 full.wav`, skil stemmen fra med `sep.py` til `vokal.wav`, og kør `python3 loop.py`. Den laver `loop.wav`. (Stemmesporet bruges til, at det sidste "mig" kan klinge ud i klippet.)
3. `cd kode && N=4 python3 samlet.py ark prove 1.0 9.0 21.8 47.8`: billeder på et ark i `st/`. `python3 samlet.py stills MAPPE 12.6` giver ét i fuld størrelse.
4. `./render.sh`: 24 bidder, fire ad gangen (0,4–0,7 s pr. billede pr. kerne, ca. 4½ minut på 4 kerner). `./render.sh 7 8` renderer kun de to om. Bid *i* er billede `1640*i/24` til `1640*(i+1)/24`.
5. `cd kode && python3 kig.py NAVN 17.6 18.2 .034`: billeder fra de færdige bidder. **Se hvert skift igennem her.**
6. `./saml.sh film.mp4`: samler, lægger lyden på og koder. Derefter `python3 ../rica/kode/kontrol.py film.mp4`.

`kode/` er en genvej ind i skillet (`template/lys/skygge/hajde/`), så koden kun findes ét sted. Skal den køre på en anden projektmappe: `HAJDE=/sti/til/mappe python3 samlet.py …`.

| Fil | Indhold |
|---|---|
| `../.claude/skills/lyrik-videos-dk/template/lys/skygge/` | motoren: hænder, hoveder, væg, sollys, skygger, tekst. Se dens `README.md` |
| `kode/tekster.py` | hver linje: hvilke ord på hvilken række, hvor stort, og hvornår den går |
| `kode/sc1.py`–`sc6.py` | de 21 scener i rækkefølge |
| `kode/samlet.py` | tidslinjen, de 20 overgange (de sker alle i selve lyset), noten og vandmærket |
| `lyd/` | `ordtider.json` har starttiden for hvert ord. `ordtid.py` skriver den, og `loop.py` klipper udsnittet |

Python-pakker: `numpy`, `numba`, `scipy`, `opencv-python-headless`, `skia-python`, `soundfile`.

## Kilder

- Vægge og himmel: Poly Haven (CC0).
- Hænder og hoveder: egne figurer fra `3d-lyric-stil/figurer/` (MakeHuman, CC0).
- Skrifter: Anton og Caveat (OFL).
- De tre billeder af rapperne er fra den officielle musikvideo. Rettighederne er fotografens og pladeselskabets. Coveret til "Ride It" tilhører Jay Seans pladeselskab, og coveret til "Hajde" er deres eget.
- Mærkerne er de ægte og tilhører firmaerne (Spotify, Apple, Turkish Airlines, Rolex, IKEA).

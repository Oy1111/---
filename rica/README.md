# Gilli, Kesi, Sivas – Rica (Piñataen)

55,00 s = 1650 billeder ved 30 fps, 1080×1920, sømløst loop på 22 takter (96 BPM). Udsnit af sangen: Gillis vers og de første to takter af "Åh mami" (0:19,8–0:44,6), omkvædet (0:59,6–1:09,5) og Kesis vers (1:19,5–1:39,8). Klippene ligger på samme sted i takten, så trommerne går lige igennem. Resten af sangen, også Sivas' vers, er ikke med.

**Idé:** alt, sangen nævner, er en piñata af crepepapir, der hænger i en snor i en malet gård og bliver slået i stykker i takt med trommen. Ordene er skåret i farvede papirflag, og bogstaverne falder ud, præcis når de bliver sunget. Filmen begynder inde i piñataen, hvor ordene slår huller i pappet, og den ender med at køre ind i hullet i et hjerte. Det er loopet. Dag i vers 1, solnedgang i omkvædet, aften i vers 2. Scenerne står linje for linje i skillets `references/scene-opskrifter.md` §AU.

Billedet er 2D i numpy og skia: hver piñata er op til 8.000 papirstrimler, der bliver tegnet én ad gangen. Kun gårdspladsen er bygget i Blender, og den er ét panorama i tre slags lys. Ingen AI-billeder.

## Sådan bygges den

1. `./opsaet.sh`: pakker gårdspladsen ud og henter pressefotos af de tre. Billeder af rigtige mennesker og sangen ligger ikke i repoet.
2. Læg sangen som `lyd/sang.mp3`. `cd lyd && ffmpeg -i sang.mp3 full.wav`, skil stemmen fra med `sep.py` til `vokal.wav`, og kør `python3 loop.py`. Den laver `loop.wav`. (Stemmesporet bruges kun til at fjerne et "Åh" de sidste 0,28 sekunder.)
3. `SK=.5 python3 kode/en.py ud.png 12.3`: ét billede i halv størrelse. `python3 kode/ark.py ud.jpg 1.2,3.4,5.6`: flere på et ark.
4. `python3 kode/klip.py liste`: alle overgange. `python3 kode/klip.py ud.jpg 1 8`: fire billeder hen over hvert klip. `python3 kode/ordtjek.py`: de ord, der står frit i under 0,32 s.
5. `./render.sh`: 24 bidder, fire ad gangen (0,7–1,1 s pr. billede pr. kerne, ca. 7 minutter på 4 kerner). `./render.sh 3 4` renderer kun de to bidder om. Bid *i* er billede `1650*i/24` til `1650*(i+1)/24`. Ligger en scene i to bidder, skal begge laves om.
6. `python3 kode/kig.py ud.jpg 14 150 17.8-18.2:1 24.8-25.1:1`: billeder fra de færdige bidder. **Se hvert klip igennem her.**
7. `python3 kode/sort.py 0 1 2 3 4 5 6 7`: finder rent sorte hjørner i de færdige bidder.
8. `./saml.sh film.mp4`: samler, lægger lyden på og koder. Derefter `python3 kode/kontrol.py film.mp4` og værktøjerne i `.claude/skills/lyric-video-ultimate/scripts/loop/`.

| Fil | Indhold |
|---|---|
| `kode/frynse.py` | piñata-motoren: `Form` laver en krop med crepestrimler af enhver tegning, `tegn` drejer, svinger, slår og sprænger den |
| `kode/flag.py` | papirflagene: `Flag`, `Raekke`. Å og andre bogstaver med noget ovenpå bliver lidt lavere, så bollen kan være der |
| `kode/fest.py` | snoren og pendulet (`Haeng`), pinden, konfettien, slikket med de ægte mærker, sedler og mønter |
| `kode/dele.py` | alle piñataerne og rapperne som papirklip (`Portraet`) |
| `kode/verden.py` | gårdspladsen, kameraet, lyset fra dag til aften og konfettien på jorden |
| `kode/overgang.py` | de 10 slags overgange |
| `kode/scA.py`–`scC.py` | de 27 scener i rækkefølge |
| `kode/film.py`, `render.py` | tidslinjen, noten, vandmærket, og en bid ad gangen |
| `gaard/gaard.py` | bygger gårdspladsen i Blender (`bpy`): `python3 gaard.py dag 5120 26 pano_dag.npy`, 12-16 minutter pr. lys. Teksturer, planter og himmel hentes fra Poly Haven. `kode/himmel.py` gør daghimlen klarere. `pak.py` pakker panoramaerne ind og ud |
| `lyd/` | `ordtider.json` har starttiden for hvert ord. `ordtid.py` skriver den, og `loop.py` klipper udsnittet |

Motoren ligger også som færdig pakke i skillet: `template/ting/pinata/`.

Python-pakker: `numpy`, `numba`, `scipy`, `opencv-python-headless`, `skia-python`, `soundfile`, og til gårdspladsen `bpy`.

## Kilder

- Teksturer, planter, møbler og himmel: Poly Haven (CC0).
- Figurer: Fluent Emoji (Microsoft, MIT), Noto Emoji (Google, Apache 2.0), flagene fra Twemoji (CC BY 4.0) og æslet "Piñata" af Delapouite, game-icons.net (CC BY 3.0). De er tegnet om til crepepapir.
- Skrifter: Big Shoulders Stencil, Titan One, Inter, Permanent Marker (OFL).
- Fotos af Gilli, Kesi og Sivas er de officielle pressefotos fra Deezer. Rettighederne er fotografernes og pladeselskabernes.
- Mærkerne er de ægte og tilhører firmaerne (WhatsApp, Google Maps, Facebook, Tango, Mercedes-Benz, SAS, Netto, Santa Maria, Moët & Chandon, Haribo, KitKat, Chupa Chups, M&M's). Balthazars logo kunne ikke findes, så navnet er skrevet med pærer. Pengesedlerne er brugerens egne fotos.

# Ukendt Kunstner – Mand over bord (Bordet sejler)

56,73 s = 1702 billeder ved 30 fps, 1080×1920, sømløst loop på 26 takter (110 BPM). Udsnit af sangen: første omkvæd fra "Jeg prøver' stik' i de hoes" til "Ja" (1:14,2–1:27,3) og derefter sangen fra tredje omkvæd til "Men jeg' ikke en matros" (1:40,4–2:24,0). Klippet imellem er samme beat seks takter senere, så det ikke kan høres. Udeladt: første vers, resten af det første omkvæd, "Stein Bagger" og slutningen. Opskrift: §AT i `.claude/skills/lyrik-videos-dk/references/scene-opskrifter.md`.

55 s ville være 25,2 takter, så trommerne kom skævt i loopet. Derfor 26 takter.

**Idé:** *bord* er både skibssiden og et bord, og *det sejler* er både havet, kaos og at være fuld. Et værtshusbord er et skib på havet om natten, set lige oppefra. Lampen svinger, bordet gynger i takt, og alt det, de rapper om, glider hen over pladen. Ordene er skåret i træet på forhånd og bliver fyldt med øl, vin, gin, juice eller sne, når de bliver sunget. På "Mand over bord" ryger han ud over kanten.

Billedet er 2D i numpy og skia. Tingene er bygget i Blender (eller hentet fra Poly Haven), fotograferet én gang lige oppefra i seks slags lys og ligger færdige i skillets `template/ting/oppefra/`. Ingen AI-billeder.

## Sådan bygges den

1. `./opsaet.sh`: henter de syv teksturer (ca. 120 MB) og billederne af kunstnerne. Billeder af rigtige mennesker, coveret og sangen ligger ikke i repoet.
2. Læg sangen som `lyd/sang.mp3`, og kør `cd lyd && python3 loop.py`. Den laver `lyd/loop.wav`.
3. `SK=.5 python3 kode/en.py ud.png 12.3`: ét billede i halv størrelse. `python3 kode/ark.py ud.jpg 1.2,3.4,5.6`: flere på et ark.
4. `python3 kode/klip.py liste`: alle overgange, og en advarsel, når samme type kommer to gange i træk. `python3 kode/klip.py ud.jpg 1 8`: fire billeder hen over hvert klip.
5. `./render.sh`: 24 bidder, fire ad gangen (0,8–2,3 s pr. billede pr. kerne, ca. 11 minutter på 4 kerner). `./render.sh 3 4` renderer kun de to bidder om. Bid *i* er billede `1702*i/24` til `1702*(i+1)/24`.
6. `python3 kode/kig.py ud.jpg 12 190 17.37-17.73:1 18.4-18.9:1`: billeder fra de færdige bidder. **Se hvert klip igennem her**, det finder det, som stills ikke viser.
7. `python3 kode/sort.py 0 1 2 3 4 5 6 7`: finder rent sorte hjørner i de færdige bidder.
8. `./saml.sh film.mp4`: samler, lægger lyden på og koder. Derefter `python3 kode/kontrol.py film.mp4` og værktøjerne i `.claude/skills/lyric-video-ultimate/scripts/loop/`.

| Fil | Indhold |
|---|---|
| `kode/motor.py` | træ, skåret skrift (`Skrift`, `FYLD`), ting med rigtigt lys (`Ting`, `ting`, `papir`), lampen, kameraet, skygger, farvetone |
| `kode/hav.py` | bølger (FFT), der går op i filmens længde, med måne, lampeglimt og skum |
| `kode/grund.py` | papirmanden, hånden, sedler, mønter, papir med håndskrift (`Blaek`), skumskrift (`Skum`), flamme, gnister, røg, væske (`Pyt`), sne, bordet på havet (`vid`) |
| `kode/overgang.py` | de 14 overgange |
| `kode/scA.py`–`scD.py` | de 29 scener i rækkefølge |
| `kode/film.py`, `render.py` | tidslinjen, noten, vandmærket, og en bid ad gangen |
| `kode/mand.py` | giver et frit udklip en hvid saksekant |
| `st/` | fotostudiet i Blender (`bpy`): `studio.py` er lys og kamera, `ting1.py`–`ting3.py` er tingene, `koe.sh` fotograferer dem i kø, `pak.py` pakker dem til skillet, `hent.py` henter modeller og teksturer |
| `lyd/` | `ordtider.json` har starttiden for hvert ord. `ordtid.py` skriver den, og `loop.py` klipper udsnittet |

Python-pakker: `numpy`, `numba`, `scipy`, `opencv-python-headless`, `skia-python`, `soundfile`, og til fotostudiet `bpy`.

## Kilder

- Teksturer og modeller: Poly Haven (CC0). Hænderne: MakeHuman (CC0).
- Fotoet af duoen (Deezer), coveret og billedet af Hans Philip (coveret til "Tiden Læger Alle Sår") er officielle billeder. Rettighederne er fotografens og pladeselskabets.
- Mærkerne er de ægte og tilhører firmaerne (Mercedes-Benz, Tuborg, Jack Daniel's, Coca-Cola, Tanqueray, Capri-Sun, Nike). Pengesedlerne er brugerens egne fotos.

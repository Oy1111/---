# Kridt-motor (fortovskridt på våd asfalt om natten, én verden + kamera-rejse)

Lavet til *King Von – Don't Want to Be Me* ("Natkridt"). Genbrug MOTOREN, men opfind altid en ny stil ovenpå: den kan også bruges til tavle-kridt, kridt på mur, kridt på en skoletavle, sand/sne-tegninger eller maling på vej, med en anden palet, typografi og verden.

## Pipeline pr. frame (main.js `renderWorld`)
1. **Asfalt** (engine.js `buildAsphalt`): procedural flise (1024², 512 verdens-px) med sten, bindemiddel og porer i 3 mip-niveauer: højdekort `HT`, farve `ASPH`, glimt `GLINT`. `drawAsphalt` krydstoner mip-niveauerne efter zoom.
2. **Detaljer** (world.js `drawGroundDetails`): lappede felter, oliepletter, revner, rendesten, kantsten, fortovsfliser, forhave, gul midterlinje, kloakdæksler, riste. Alt undgår stationerne via `KEEP`-zoner.
3. **Kridt-intention** (`cctx`): stationerne tegner i LOKALE koordinater (x højre, y ned ad skærmen) med farve = kridtfarve og alpha = tryk. Brug chalk.js: `cline` (håndrystet streg i 3 lag), `ccirc`, `crect`, `cfill` (børne-zigzag-skravering klippet til en form), `csmear` (gnedet flade), `cbubble` (boble-bogstaver: skraveret fyld + kridtkontur, afsløres venstre→højre), `chand` (håndskrift), figurerne `kid` (pose, ansigt, krone, dreads, trøje-nummer), `adult` (knold, briller, kasket, nederdel, jakke, arme), `house` (med kælder), `block` (etager gror nedefra, vinduer tændes), `doodle`/`doodles` (andre børns kridt rundt om hver station).
4. **Kridt-pass** (engine.js `chalkPassOn`): pr. pixel dækning = (stenhøjde − (1 − tryk)·.92 + .06)·blødhed × pulver-støj. Kridtet sætter sig på stenenes toppe og ikke i porerne, ligesom rigtigt kridt.
5. Pytter (mørkt spejl + regnringe), **rigtige ting** (props.js: mønt med flip/løft, bold, kridtstykke der knækker, rygsæk, avis, gadeskilt med parallax) og et kridtstykke ved hver streg, der tegnes lige nu (`TIPS` → `chalkTip`).
6. **Lys** (halv opløsning, multiply): navy omgivelse `P.amb` + lampekegler (`lampPool`, 'lighter'). Skygger tegnes i omgivelsesfarven (`personShadow`, `barShadows`), og blink (`flash`) er korte hvide kegler.
7. **Vådt skær** (spec, 'lighter') + stenglimt maskeret af lampekeglerne.
8. **Over jorden**: lygtepæle i perspektiv ud fra midten, regn der stråler ud fra midten + nedslag, kridtstøv i luften, POV-ting (sko). Alle tidsafhængige effekter har perioder, der går op i TOTAL (loop).
9. Vignet → outro → tekst → note → vandmærke.

## Verden og kamera (world.js)
- Ruten er et afrundet rektangel om én karré (`BW`, `BH`, `RC`, `CURB`), kørt med uret. Kameraets rotation følger retningen og når 2π ved slutningen, så loopet er sømløst.
- `CAMK = [[t, s, z, ox, oy], …]` med monoton kubisk interpolation (s går aldrig baglæns) + let håndholdt uro med perioder, der går op i TOTAL.
- Stationer: `station({ s, r, R, keep, chalk, props, light, spec, above })` i stations.js. `visit(st, tAnkomst, tAfgang, z, Ys)` sætter to kamera-nøgler (stationen ved skærm-y Ys, glider lidt frem).
- **Plads:** en tegning fylder ca. ±330 × ±450 lokalt. Læg stationerne i **to baner** (r ≈ −100 og −780) skiftevis, så banens afstand ≥ tegningens højde, ellers overlapper de.
- **Loop-fælde:** alt, der kan ses fra åbningsbilledet, skal være i samme tilstand ved 0 og TOTAL. En sen station, der tegnes over tid (prog), og som ligger tæt på start-punktet, ses i slutbilledet men ikke i startbilledet. Flyt den væk, og tjek med `scripts/loop_check.py`.
- Et tredimensionelt skilt (`streetSign`) skal stå ≤ ~270 px fra billedets midte for at kunne ses; skilte ved kantstenen ryger ud af billedet.

## Typografi (text.js)
Småord i Gochi Hand (barnehåndskrift, hvidt kridt). Nøgleord er Luckiest Guy som boble-bogstaver med skraveret fyld og pop. Al tekst køres gennem det samme kridt-pass med en skærm-forankret asfalt (`TXT_CAM`), får en mørk, våd halo og tørres af (smøres ned) på vej ud. `chunkWin()` sørger for, at tekstbidder aldrig står oven i hinanden.

## Kør
```
node ../../scripts/render.mjs stills index.html stills 0 3 7 10 --scale 0.5
python3 ../../scripts/loop_check.py index.html
node ../../scripts/render.mjs video index.html raw.mp4 --fps 30 --audio klip.wav --workers 4   # ~10 fps på 4 kerner
./postfx.sh raw.mp4 ud.mp4
```
`stations.js` og `timing.js` her er eksemplet fra King Von-videoen: skriv dine egne stationer.

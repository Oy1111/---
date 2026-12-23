# Glas-motor (blyindfattet farveglas med baglys, én uendelig verden + kamera-rejse)

Lavet til *Pop Smoke – Got It On Me* ("Rosevinduet"). Genbrug MOTOREN, men opfind altid en ny stil ovenpå. Den kan også lave:
- Tiffany-lamper;
- moderne glaskunst (dalle de verre);
- akvarium- eller isglas;
- neon i glasblokke;
- mosaik (sæt LEAD ≈ 0 og fuger i stedet for bly);
- kirkevinduer om dagen i stedet for om natten.

Skift palet, figurer, typografi og verden, så stilen bliver ny.

## Ideen: tegn FLADT, pass'et gør det til glas
Scenerne tegner kun flade farveformer. Ét pixel-pass gør dem til glas:
- bly langs alle formkanter og Voronoi-snit;
- en farvetone pr. glasstykke og tekstur (streger, pletter, bobler);
- baglys, frost og grisaille-maling.

Derfor ligner alle scener det samme håndværk, uanset hvem der tegner dem.

## Lag (alle tegnes med kamera-transform; `painter(cam, ox, oy, tt)` giver `L.d / L.f / L.g / L.k`)
| lærred | indhold |
|---|---|
| `dC` (design) | Flade glasfarver. alpha ≥ 128 = glas; alpha < 128 = sten (procedural kvadersten). |
| `fC` (flag) | R = nocut (stykket snittes ikke, fx ansigter og bogstaver), G = tekst, B = tekstens lysniveau. |
| `gC` (grisaille) | Mørk maling (ansigtstræk, folder, diaper-mønstre). Lægges på efter pass'et, maskeret af `dC`'s alpha. `G()` sletter grisaille under nyt glas. |
| `kC` (styring, 1/4 opl.) | R = baglys, G = tændt/afsløret (lit), B = frost. Tegnes med `K(cam, fn, mode, a)`. Modes: `light` / `frost` / `lit` = 'lighter', `unlit` / `dark` = 'multiply'. |

## Glas-pass pr. pixel (glass.js `glassPass`)
1. **Sten** hvor designets alpha < 128 (kvadersten 128×64, verdens-forankret).
2. **Bly:**
   - langs designkanter (nabo-forskel > 54 i radius `LEAD·z`);
   - langs Voronoi-snit i wrappede koordinater (`CS = 96`, frø-tabel `NI × NJ`, `SEAM`).
   - Tekst-pixels springes over: bogstaver får deres egen blykant.
3. **Glas:**
   - farvetone pr. celle;
   - teksturfliser T1–T4 (256 px): streger, pletter, bobler.
4. **Lys:**
   - baglys × lit-tærskel (G mod h1), så stykker tændes ét ad gangen;
   - frost (B mod h2, ICE-farve);
   - overeksponering → hvid.
5. **Efter pass'et:**
   - tekst-pixels kopieres til `tC`;
   - grisaille;
   - bevægelses-uskarphed (`smear`, langs kameraets skærm-hastighed, halv frame lukker, ≤ 12 kopier);
   - skarp tekst ovenpå igen;
   - `bloom` (1/8 og 1/24 opl.);
   - støv, vignet, outro, note, vandmærke (`measureWM`).

## Verden og loop: periodisk i rum OG tid (world.js)
- Verden gentager sig hver `PERIOD` verdensenheder i y. Kameraet stiger præcis én `PERIOD` over `TOTAL`.
- Kopi n af verdenen tegnes ved `y − n·PERIOD` med tiden `t − n·TOTAL` (`drawArchitecture`, `drawPanels` med n = −1..1). Derfor er **loopet automatisk**: sidste frame ser præcis den næste kopi af første frame.
- Hændelser i slutningen (fx bolden der flyver ind i rosen) skrives som hændelser med NEGATIV tid i den næste kopi (`tt = −TOTAL + 49.92`).
- Frø-tabellen og teksturerne wrapper også i `PERIOD`. `SEAM` placerer frø-tabellens søm et sted, hvor kameraet aldrig er.
- `stoneMask(cam)` skal være ÉN samlet sti for alle kopier, fordi destination-in pr. kopi sletter de andre kopier.
- **Kamera:** `CAMK = [[t, x, y, z], …]`, monoton PCHIP (intet overshoot), forlænget periodisk:
  - nøgle i + N = (t + TOTAL, y − PERIOD);
  - `camAt(t)` for t uden for [0, TOTAL) giver den næste/forrige kopi med y forskudt.
  - Det er vigtigt for motion blur ved t ≈ 0. Ellers bliver hastigheden én PERIOD, og frame 0 får spøgelses-kopier.
- **Layout:**
  - To lancetter (`LX = ±490`, bredde `LWID`) med medaljoner i to baner (`SLOT(k)`).
  - Et rosevindue (`drawRose`) for enden af hver periode.
  - Stjerne- og måne-buehoveder.
- `vis(t, k, z, dx, dy)` laver en kamera-nøgle, der ser på medaljon k. Pisk-pans mellem banerne virker, fordi motion blur + skarp tekst holder dem læselige.

## Byggesten
- **Stier** (world.js): `circ`, `ell`, `rect`, `rrectP`, `poly`, `starP`, `archP`, `quatreP`, `heartP`, `lozP`, `petalP`.
- **Tegning:**
  - `G(L, sti, farve, nocut)` = et glasstykke;
  - `GS` = glasstreg;
  - `LEADL` = ekstra bly;
  - `STONE` = stenværk;
  - `GR(L, fn)` = grisaille;
  - `inClip`.
- `medallion(L, form, x, y, R, felt, ring, fn)`: ydre ring, guldbånd med perler, ring af juvelsegmenter og et indre felt med diaper-grisaille. `fn` tegner motivet.
- `lancetGround` = koboltbaggrund med rubin-gitter og guldknuder.
- **Figurer** (figures.js):
  - `popFigure` (stiliseret, bedende, lukkede øjne, nimbus/krone);
  - `hand` (open/cup/fist), `prayHands`;
  - `hooded` (rim-lys), `raven`, `eye`, `wing`.
  - Alle er glasfigurer: flade farver + grisaille.
- **Scener** (scenes.js): `addPanel({k, t0, t1, draw})`.
  - Ord-hændelser styres med `K(...)` (tænd / sluk / frost) og med tid fra `wt(linje, ord)`.
  - `revealWave` = lys-bølge, der tænder stykkerne ét ad gangen.
  - `GT` = glas-tekst i verden.

## Typografi (text.js)
- **Glasbogstaver:** Teksten tegnes i skærmrum ind i `dC`/`fC`, så den får bly, glastekstur og baglys som resten.
  - Ord: Uncial Antiqua i creme.
  - Nøgleord: større og farvet efter `KEYCOL`.
  - Småord: IM Fell English italic i rav.
- **Lys:** Et ord står svagt (lys .48), før det synges, og tændes på sin ordtid. Nøgleord får et blink og et pop.
- **Grenze Gotisch / UnifrakturMaguntia** i versaler er ulæselige som glasbogstaver. Brug dem kun til titler og inskriptioner.
- `chunkWin()` sørger for, at tekstbidder aldrig overlapper.
- Baglyset bag tekstblokken dæmpes (multiply), så bogstaverne står frem.

## Kør
```
node ../../scripts/render.mjs stills index.html stills 0 10 30 50 --scale 0.5
python3 ../../scripts/loop_check.py index.html
node ../../scripts/render.mjs video index.html raw.mp4 --fps 30 --audio klip.wav --workers 4   # ~7 fps på 4 kerner (1618 frames ≈ 3,5 min)
./postfx.sh raw.mp4 ud.mp4
```
`scenes.js`, `panels.js` og `timing.js` her er eksemplet fra Pop Smoke-videoen. Skriv dine egne scener, men behold glass.js, engine.js og main.js.

## Fælder
- Frost-farven og lyset i rosens centrum blæste ud i hvidt → mørkere ICE, lavere centerlys.
- Ansigter og bogstaver blev hakket i stykker af Voronoi-snittet → nocut-flag (R i `fC`).
- Mørke klatter i teksten → spring bly-detektion over på tekst-pixels.
- Små motiver i store medaljoner ses ikke i bevægelse. Gør motivet stort (≥ 60 % af feltet), og giv det guld-kanter eller rim-lys.

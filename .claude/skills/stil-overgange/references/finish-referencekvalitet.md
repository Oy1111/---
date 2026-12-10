# Referencekvalitet: finish-laget (målt 2026-12-10)

Brugerens dom over stil-kit II: "det ser lort ud". Figurerne var flade og havde ingen papirfold. Der var ingen stop-motion, ingen grain og ingen shakes på beatsene. Alt herunder er målt i fuld opløsning på N24/N21/N27/N06/N08/N11 og ligger som kode i `template/fin.js`. Brug det på ALLE stile. En video uden finish-laget er ikke færdig.

## 1. Pipeline pr. frame (rækkefølgen betyder noget)
1. **Papir/baggrund:** `FIN.paper()` er fotograferet papir: 4 oktaver lavfrekvent mottling, fibre og faste prikker. Mørk karton: `{dark:true}`.
2. **Skud-lag** på offscreen-canvas (W×H×SC). Objekter animeres på **2'ere**: `lt = FIN.step(lt)` (15 fps).
3. **Kamera:** `FIN.bob()` + base-zoom 1,018 (så bob aldrig viser kanten) + langsom drift (zoom +4 % og pan 14 px pr. skud, på 2'ere).
4. **Overgang:** push med `FIN.smear()` (glat lodret motion blur via klemt lag) eller match-zoom.
5. **Tekst** følger kameraet, men pushes IKKE. Ny linje slammer ind, gamle linjer går grå, blurrer og glider op.
6. **Grain HVER frame** (`FIN.grain`, a1=source-over 0,06–0,08 løfter sort til ~#171717, a2=overlay 0,2–0,27) → `FIN.dust` (prik/hår 1–3 frames) → **vignet med multiply** (`FIN.vig`).

## 2. Målte tal
| Ting | Reference | Kode |
|---|---|---|
| Papir midt / top / side / hjørne | (231,223,208) / 75 % / 90 % / 55 % | `paper({col:'#efe8da'})` + `vig()` (elliptisk, ry 1,48) |
| Sort | (23,23,23), aldrig #000 | INK #0e0e0e + grain-løft |
| Grøn ild, sort bund | (10,16,13) | `#030805` + radial grøn |
| Mørk karton N27 | (16,17,20) næsten flad | `paper({dark:true,col:'#0f1013'})` |
| Papirklip-skygge | lys grå, +7 x, +4 y, næsten skarp | `cut()` rgba(60,52,44,.42) blur 3,5 |
| Skygge på mørk karton | sort, +6 x, +9 y, blød | rgba(0,0,0,.78) blur 9 |
| Stop-motion | objekter flytter sig hver 2. frame, bilen trækker ind med +13, +13, +12 … +1 px | `FIN.step()` + ease-out |
| Beat-bob | 2–4 px spring pr. ottendedel (0,4 s), punch på nøgleord | `FIN.bob(t, BEAT/2, nøgletider)` |
| Push-overgang | 5–6 frames + overshoot og settle | `PK=[0,.2,.5,.78,.94,1.035,1.05,1,.985,1]`, smear = 0,45 × hastighed |
| Ord-slam | frame 0: 1,26× + grå ghost-smear nedad (4 kopier, 14 px), frame 1: 1,13×, frame 2: 1,05× | `paintWord()` key |
| Gamle linjer | grå → blur → op 70 px → væk på 0,2 s; nøglelinjen bliver stående | `EXIT=.2`, `row.keep` |

## 3. Finish-scan af alle 29 referencer (`tools/finish_scan.py`, 144×256)
grain = 10. percentil af frame-diff · moving = andel frames med reel bevægelse · twos = andel hold-frames i bevægelige stræk (stop-motion).

| Video | Stil | grain | moving | twos | lum |
|---|---|---|---|---|---|
| N01/N03/N16/N21/N24/N29 | piktogram | 0,16–0,56 | 0,68–0,77 | 0,14–0,24 | 100–165 |
| N19/N22 | piktogram (mere korn) | 1,0 | 0,61–0,66 | 0,12–0,18 | 126–143 |
| N27 | mørkt papirklip | 0,27 | 0,68 | 0,12 | 47 |
| N06 | filt-collage | 0,09 | 0,69 | **0,30** | 157 |
| N04 | månegade | 0,08 | 0,71 | 0,27 | 65 |
| N09 | graffiti | 0,13 | 0,71 | 0,23 | 104 |
| N26 | nat-streg (stop-motion) | 0,10 | 0,39 | 0,17 | 52 |
| N13/N23 | nat-streg (glat) | 0,45–0,62 | 0,68–0,71 | 0,02–0,03 | 52–59 |
| N25 | natkørsel | **1,39** | 0,46 | 0,04 | 49 |
| N11/N14 | 404-nat | 0,42/**1,46** | 0,49–0,65 | 0,06–0,08 | 37–46 |
| N08 | grøn ild | **1,69** | 0,39 | 0,08 | 67 |
| N15/N28 | neon-avatar | 1,05 | 0,61 | 0,02 | 90 |
| N12/N18 | 2,5D nat | 0,44/0,84 | 0,76–0,79 | 0,03–0,05 | 48–66 |
| N20 | krypteret chat | 0,45 | 0,65 | 0,02 | 25 |
| N02/N10 | VHS / projektor | 0,39–0,43 | 0,71 | 0,06–0,11 | 37–78 |

**Regler ud fra scannet:**
- **Papir, filt, graffiti og månegade = stop-motion** (twos 0,17–0,30): objekter på 2'ere. **3D/2,5D, neon, chat, 404 og natkørsel = glat** (twos ≤ 0,08): alt på 1'ere.
- **Der skal ske noget i ~70 % af alle frames.** Min første piktogram lå på 45 % og føltes død. Kamera-drift + bob + små objekt-bevægelser skal hele tiden være i gang.
- **Tung grain** (≥ 1,0) i ild, natkørsel, 404 (N14), neon og de mørke piktogrammer. Let grain i filt og månegade.

## 4. Figur-proportioner (målt med gitter på N24, front-mand, 697 px høj)
Hoved 51×70, forskudt +12 (kigger til højre). Hals 20 bred. Skuldre 215 brede med runde "puffede" hjørner. Talje 155. Jakken slutter ved −292. Ben 2×~62 med 19 px mellemrum, let tilspidsede. Små trapez-sko. Armene er SEPARATE brikker med papir-mellemrum til kroppen fra albuen og ned, og hånden er en spids. Kraven er en hvid trapez (90→70 bred, 36 høj) med den sorte hals ned i midten. Kasketten er en kuppel på 68 bred med en mørkere bånd-kant og en skygge mod højre, lysere rød. Sekundære figurer: `sx:.82`, halftone-stipple (middel 150, klump 3), ben spredt 0,2 rad og arme ud.
Trenchcoat-mand (N21): ansigtet en tone lysere end frakken (#1c1c1c mod #0e0e0e), mørkere hår-felt, lys sømlinje på frakken, hat med bånd. Skyggen er 2 lag tør-pensel (`FIN.brush`) mod højre.

## 5. Stil-opskrifter (kode i `template/stile-pro.html`)
- **Mørkt papirklip (N27):** sort karton, alle brikker med `FIN.tex()`-filt (lys grå papir 212, blågrå filt (104,117,138) kornet ±12, mørkgrå filt 70, rød filt). Tekst: Anton i lys grå papir-tekstur, centreret, hver bogstav-brik let roteret ±1,5°, sort blød skygge og pop på 2'ere. Vinduer tænder ét ad gangen, skår springer ud fra en ring med stjerne og rødt hjerte (pulserer på beatet).
- **Filt-collage (N06):** ALT har filt-tekstur (himmel (132,190,234)). Solen er koncentriske filt-ringe, skyerne hvide papir-puffer med blå skygge. Vejen står i perspektiv med striber, der kører mod kameraet på 2'ere. A-søjler i navy filt, camo-ærmer og papir-hænder på rattet. Tekst = **sticker**: sort Anton med 13 % hvid kontur + blå-sort skygge, småord italic.
- **404-nat (N11/N14):** gradient-nat (#1b1e4e → #2a2c62 → #0f1029), måne med glød og lyskegle (lighter), by med varme vinduer, sløret vinduesbånd bag gelænderet. Hætte-figur bagfra med **rim-light** (skygge-glød + indvendig streg forskudt). Regn på 1'ere og bokeh. Tekst i **marmor-mønster** (Anton) + italic i rød-pink (#ff5b6e). Fade-ind på 1'ere, ikke stop-motion.
- **Grøn ild (N08):** silhuet → vandrette strimler forskudt med sinus (flakker) → løftede flammetunger → `destination-out` scrollende støj → `source-in` lodret strakt grøn støj-tekstur (spejlet til 2800 px, så den kan scrolle sømløst) → rim (silhuet minus forskudt silhuet) → blur-glød med lighter. Gnister orange/grøn. Spejling i gulvet. Tekst hvid med grøn glød (shadowBlur 40 + 14).
- **Match-zoom (sol → måne):** de sidste 7 frames zoomer til ×9 ind i solen med blur. Næste skud starter ×9 inde i månen og zoomer ud på 9 frames. Blitz C→D: hvid/mint flash 3 frames ud og 6 frames ind.

## 6. Tjekliste før levering (side om side med referencen i fuld opløsning)
1. Læg et still ved siden af referencens frame, beskåret ens: proportioner, skygge-side, papirfarve, sort-niveau.
2. `finish_scan.py` på min video: grain ≥ referencens, moving ≈ 0,65–0,75, twos som stilens familie.
3. Strimmel på 30 fps omkring hvert nøgleord og hver overgang: slam (3 frames), exit (6 frames), push (10 frames).
4. Kør `-crf 25 -preset slow` til levering (crf 18 med grain fylder 140 MB på 23 s).

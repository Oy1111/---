# Cyanotypi-motor (solkopier på et bord i eftermiddagssol: én verden + kamera-rejse)

Lavet til *Ukendt Kunstner – Uden Dig* ("Solkopien"). Genbrug MOTOREN, men opfind altid en ny stil ovenpå. Den kan også lave:
- fotogrammer (Man Ray / Anna Atkins);
- blueprints / arkitekttegninger;
- sølvgelatine i mørkekammer (skift palet til sepia/sort og "skyl" til fremkalder);
- solbleget papir, herbarier og presseblomster;
- risograf, hvor hver farve er en "eksponering".

Skift palet, motiver, typografi og verden, så stilen bliver ny.

## Ideen: arkene tegnes som MASKER, pass'et fremkalder dem
Hver station er et ark akvarelpapir med en pensel-strøget lysfølsom belægning. På arket ligger rigtige ting i farver (et stopur, en fjer, et spejl, en diskette).

Scenerne tegner kun:
- *hvad der blokerer lyset* (hvidt i printet);
- *hvor langt kemien er nået* (eksponering → skyl → vådt).

Ét pixel-pass laver det om til cyanotypi:
- belægningen går fra gulgrøn til grå-blå under eksponeringen;
- skyllet giver hvide silhuetter på preussisk blå;
- vådt papir glinser i solen.

På den måde fremkaldes hvert print præcis på sit nøgleord, og alle stationer har samme håndværk.

## Lag
| lærred | opl. | indhold |
|---|---|---|
| `pC` | 1 | papirets farve; alpha = ark. |
| `mC` | 1 | R = blokering (hvidt i printet), G = belægning, B = 128 for tekst i skærmrum. Basen er uigennemsigtig sort. `block()` bruger 'lighten'; `unblock()` bruger 'darken' med rgb(0,255,255). |
| `objC` | 1 | rigtige ting i farver ovenpå (`obj()` tegner også deres skygge). |
| `shC` | ½ | skygge-multiplikator: hvert ark og hver ting tegner sin slørede skygge; `shK` dæmper skyggen for glas/fjer. |
| `xC` | ¼ | R = eksponering, G = skyl, B = vådt. `stateFill` / `stateSweep` bruger 'lighten' (kun opad). `bleach` / `bleachSweep` bruger 'darken' på R (blegning → printet forsvinder). |
| `kC` | ¼ | lys (128 = 1,0): dæmpet rum + solstreif gennem vinduet (4 ruder med sprosser) + `flare()`. |

`xF`, `kF` og `sF` er de opskalerede versioner, som pass'et læser.

## Pass pr. pixel (cyan.js `cyanPass`)
1. Den inverse kameratransform giver verdenskoordinater:
   - træ-flise 1024 med planker;
   - papirkorn og pensel-flise 512;
   - glans-flise 256.
   Alle støjperioder går op i fliserne, så alt wrapper.
2. `ee = (LATENT + (1 − LATENT)·eksp)·(1 − blok)`.
3. Før skyl: `lerp(belægning·tk, expo, ee·1.15)`.
4. Efter skyl: `lerp(papir, prøjsisk, pow(ee, 1.25)·…)`.
5. Resultatet blandes med skyllet (`wash`).
6. Til sidst: ting ovenpå, × skygge × lys, plus vådt spejlskær `SHEEN·wet·max(0, L − .7)·90`.
7. `getImageData` er IKKE præmultipliceret: divider ikke med alpha.

## Verden, kamera og loop
- `PERIOD = 16384` (16 × træ-flisen). Kopi n tegnes ved `y + n·PERIOD` med tiden `tt = t − n·TOTAL`, så loopet er automatisk.
  - Åbningsportrættet står ved y = 0.
  - Kameraet ender ved `PERIOD − 140`, altså i præcis samme billede.
- `Y(t)` er en fartprofil med `SLOW`-zoner, så kameraet dvæler ved lange stationer. Den normaliseres, så `Y(TOTAL) = PERIOD − 140`.
- `SY(tk) = Y(tk) + 80` placerer en station der, hvor kameraet er på nøgleordets tid. `addSt(navn, tk, x, a, R, draw, z, r, dy)` lægger både station og kamera-nøgle ind (x·.55, z, r). `buildCam` laver periodisk PCHIP.
- Stationerne skifter side (x ≈ ±190). Rekvisitter (`deco()`: flasker A/B, pensel, glaskrukke, klemmer, blyant, tekop) ligger på den tomme side.

## Tekst
- Hvert ikke-småord er en klippet papirstrimmel med belægning i skærmrum, der går gennem de samme lag:
  - latent (e = .62) før ordet synges;
  - på ordet fejer eksponeringen fra venstre mod højre (.18 s), og skyllet kommer .22 s senere;
  - bogstaverne er blokering (hvide);
  - nøgleord står i Fraunces 900 italic + `flare()`.
- Småord står i Instrument Serif italic gulgrøn efter pass'et.
- `chunkStart` / `chunkEnd`: den næste bid lander først, når den forrige er helt væk.
- Outroen (outro.js) er et solkopi-kort i skærmrum under vandmærket. Det fremkaldes linje for linje:
  1. kunstner;
  2. titel (Permanent Marker);
  3. ♥ LIKE / ✓ FØLG / 💬 SKRIV;
  4. "og ønsk det næste nummer".

## Kunstneren
- `redTone(img, …)` laver et tonebillede (R = tone) til `blockImg` (positiv print: lyse partier bliver hvide).
- Udklippet (`character.py`, alpha) giver silhuet-prints (`silhouetteImg`). I spejlet bruges et spejlvendt klip (`mirrorPrint`).
- Er der intet foto, tegnes en neutral pladsholder (main.js).
- Åbningsportrættet har et svagt "printing-out"-billede fra start (`stateFill` .34 → .56). Det giver en stærkere første frame, og loopet holder, fordi tilstanden er konstant for tt < 0.

## Genbrugelige prints (photo.js) og ting (props.js)
- **Prints:** mælkebøtte, græs, sål, fælde, roset, stopur, globus (ortografisk projektion af kontinent-polygoner), rute, fuglebur, skakbrikker + bræt, laurbærkrans, kvindeprofil med blonder, fingeraftryk, bykort, kompasrose, spejl, vinger af fjer, fletning, sol med smil, minde-rammer, brev med håndskrift + overstregning, ringe, diskette.
- **Ting:** stopur, frø, kæde, papirfly, skakbrik, blad, kompas, sløjfe, spejl, solbriller, fjer, fyldepen, guldring, rosenblad, diskette, flaske, pensel, krukke, klemme, blyant, tekop.

## Kør
`node render.mjs stills index.html stills/x 4.6 10.6 --scale 0.5` · `node render.mjs video index.html raw.mp4 --fps 30 --audio clip.wav --workers 4` · `./postfx.sh raw.mp4 "Kunstner - Titel.mp4"` (varm halation over ~0,78, papirkorn).

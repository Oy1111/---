# Stof-motor (voksprint / tekstiltryk: hvert stykke stof er en scene, og næste stof kastes ind over det)

Lavet til *Ndotz – Embrace It (edit v2)* ("Voksprintet": afrikansk wax print / Ankara).
Genbrug MOTOREN, men opfind altid en ny stil ovenpå. Den kan også lave:
- batik, kanga og kitenge;
- japansk yukata eller furoshiki;
- paisley-bandana og skotsk tern;
- silketørklæder og hawaii-skjorter;
- ethvert trykt stof med et repeat og et helte-motiv.

Skift palet, repeats, motiver og typografi, så stilen bliver ny.

## Ideen: tegn FLADT i to lag, lad stof-passet lave tekstil af det
Scenerne tegner kun i STOFKOORDINATER i to lag:
- farve-laget `D` (dye);
- kontur-laget `K` (det mørke "key"-tryk).

Ét pixel-pass (`clothPass` i pass.js) laver det om til trykt stof:
- et højdefelt (vind-bølger i stofkoordinater + buler på nøgleord + kastekantens søm) giver folder og lys;
- farvelaget er forskudt (+3, +2) i forhold til konturen (trykfejl);
- crackle i voksen ligger mest i de lyse felter;
- vævning, korn og voksglans kommer ovenpå.

## Lag og tegne-API (dye.js)
| funktion | gør |
|---|---|
| `setCloth(i, cam)` | vælger stof 0 (nuværende) eller 1 (det der kastes ind) og sætter kameraet |
| `dye(p, col, a)` | fylder en sti i farvelaget og VISKER konturer under den ud (ellers skinner baggrundens streger igennem) |
| `keyS / keyF` | kontur-streg / kontur-fyld |
| `motif(p, col, w)` | fyld + kontur |
| `waxDye(p, col, k, cx, cy, R)` | formen står som hvid voks (reserve), og farven flyder ud fra (cx, cy) med k = 0…1. Brug `dyeK(t, ordtid)` som k |
| `tf(x, y, a, s, fn)` | transform-blok for begge lag |
| `repeat(cam, dx, dy, fn)` | gentagelses-mønster over det synlige område |
| `bump(x, y, r, a)` / `hit(t, ordtid, x, y)` | stoffet buler lokalt på ordet |

Pas på: timing.js har allerede en global `at(linje, ord)`. Transform-hjælperen hedder derfor `tf`, og ord-opslag hedder `T(linje, ord)`.

## Kamera og stof-kast (main.js)
- `camPath([[t, u, v, s, a], …], t, ph)` glider mellem stationer (pans inde i samme stof) og lægger periodisk vind-drift på. Første og sidste station i scene 0 skal være ens, så loopet holder.
- `CUTS` er de linjer, der klippes efter. Find dem med `scripts/klip_plan.mjs timing.js`, som viser pauserne mellem nøgleord og foreslår vinduer.
- `buildTosses()` lægger hvert stof-kast i pausen. `DIRS` giver kastets retning, og kanten bølger, har en rullet søm og kaster skygge.
- `TRANSITIONS` gives til `scripts/overgang_check.mjs`.

## Mønstre og motiver (motifs.js, scenes.js)
- **Mønstre (repeats):**
  - `patRecords`, `patLeafFans`, `patBands`, `patBubbles` og `patWaves`;
  - `patSuits`, `patScallop`, `patSpeckle` og `patStripes`;
  - `patHearts`, `patZig`, `patTiles` og `border`.
- **Helte-motiver** (alle med voks→farve på nøgleordet):
  - beklædning og spil: hat, gyngehest, spillekort, stempel, læber, engel/djævel-mønt;
  - tid og øjne: vækkeur, øje, store blade, krone, ædelsten;
  - værdier: timeglas, vægt, taske, mønt med vinger;
  - ild og trafik: flammer, ovn, bil, radiobil;
  - musik og kærlighed: shekere, telefon, omfavnelse;
  - liv og hverdag: stork med bylt, fodspor, slik, flaske, glas, tekande, fugl.
- Scene 0 er et portræt-stof: et posteriseret foto (4 farver) i en takket medaljon med et banner. Banneret trykkes om til titlen i outroen, og alt farvet vaskes tilbage til voks før loopet (`WASH`).

## Tekst (text.js) og outro (outro.js)
- **Ord før de synges:** et stiplet hvidt kridt-omrids (skrædderkridt).
- **På ordet:** trykfarven fylder bogstavet nedefra (1,12 → 1,0) med kakao-kontur og et forskudt under-tryk.
- **Nøgleord:** scenens accent + crackle-mønster.
- **Småord:** Caveat-kridt.
- **Outro:** et kraft-hang-tag hænger i en snor fra banneret og svinger ind (dæmpet pendul). Det viser NDOTZ / titel / LIKE · FØLG · SKRIV / ønsk, og svinger ud igen før loopet.

## Ydelse
Ca. 16 frames/s med 4 workers ved 1080×1920 (1628 frames på ~95 s).
Stof-passet er ét gennemløb pr. pixel med højdefelt-gitter på 8 px.

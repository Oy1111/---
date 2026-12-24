# Blik-motor (litograferet bliklegetøj: fast kabinet + udskiftelige paneler)

Lavet til *Ndotz – Embrace It* ("Blik-jackpotten": en enarmet tyveknægt i trykt blik).
Genbrug MOTOREN, men opfind altid en ny stil ovenpå. Den kan også lave:
- blikdåser og kiks-æsker;
- jukebokse og flipperspil;
- emaljeskilte og tankstationer;
- optrækslegetøj og robotter;
- bliktog, legetøjskøkkener og spilleautomater i 50'er-stil.

Skift palet, kabinet, motiver og typografi, så stilen bliver ny.

## Ideen: tegn FLADT, lad pass'et lave blik af det
Scenerne tegner kun i flade lag:
- lak-farve;
- materiale;
- højde (præg).

Ét pixel-pass (`tinPass` i tin.js) laver det om til trykt blik:
- normaler fra højdekortet giver pude-prægede kanter;
- softbox-refleksen kommer oppe fra venstre og er spejlagtig på lak og stål;
- halvtone-raster ligger i lakken;
- slid ved kanterne viser stålet (kant × ridse-tekstur);
- emissive pærer gløder (og bloom tager dem bagefter).

Alle ting får derfor samme håndværk, uanset hvor hurtigt de er tegnet.

## Lag (engine.js)
| lærred | opl. | indhold |
|---|---|---|
| `colC` | 1 | lak-farve (RGBA); alfa = der er noget. |
| `matC` | 1 | R = metal (0 lak … 1 stål/krom), G = glans, B = emissiv (pærer, flammer, lygter). |
| `hC` | ½ | højde 0…1 (præg). `tin()` tegner fladen og en sløret indre kant-stribe = pude-præg; `emb()` præger tekst. |
| `shC` | ½ | skygge-multiplikator (hvid basis); `sh:` i tin() kaster en blød skygge. |

## API (tin.js)
- `tin(L, sti, { col, h, bev, dep, metal, gloss, emis, sh, alpha })`: en præget blikform.
- `ink(L, farve, fn, { … })`: trykt farve oven på blikket (ingen præg).
- `tinText(L, tekst, font, farve, { align, sp, sh, dh })`: præget tekst.
- `rivet()` og `bulb(L, x, y, r, on, farve)`.
- `sub(L, x, y, vinkel, skala)`: transform-kæde. `{ ...L, s, sx, sy, fx }` sætter skala, flip og hængsel. `fx` spejlvender, så tekst i et spejlvendt objekt skal have `fx: false`.
- Stier: `circ`, `ell`, `rect`, `rrectP`, `poly`, `heartP`, `starP` (og `crescentP` i panels.js).
- `tinPass(x0, y0, x1, y1, warp, keep)`:
  - `warp = { yc, R, oy, blur }` giver tromle-krumning + lodret bevægelsessløring (hjulet i ruden);
  - `keep` springer gennemsigtige pixels over, så et lag kan ligge oven på et andet pass (outro-pladen oven på hjulet).

## Kabinet + hjul (cabinet.js, main.js)
Kabinettet er fast i skærmrum: krone med skilt, marquee med pære-kæde, rude med kromkant og et håndtag.

Hjulet er 12 paneler (`PANELS[i](L, tt)`), hver 2 takter / 2 linjer:
- panel n tegnes ved `WIN.yc + n·PH − pos`;
- `idx = n mod 12` og `tt = t − floor(n/12)·TOTAL`;
- panel 12 er derfor panel 0 igen, med lokal tid < 0 (= sidste takter). **Loopet er automatisk.**

Spinnet (`buildSpins`) ligger i PAUSEN mellem parrets sidste nøgleord og næste pars første nøgleord:
- `ende = førsteNøgleord − .14`;
- `varighed = clamp(ende − (sidsteNøgleord + .3), .32, .5)`.

Tjek med `scripts/overgang_check.mjs index.html`. Hvis et nøgleord alligevel lander i spinnet, så læg hændelsen PÅ GLASSET i skærmrum (`glassDecals` i main.js: LIKE-sticker og læbestiftkys), så den overlever spinnet.

## Tekst (text.js)
Ordene er blikplader i marqueen:
- normale ord: cremeplader med rød Alfa Slab;
- nøgleord: gule plader med rød Rye og nitter;
- små ord: trykt Lobster direkte på navy.

Pladerne viser stålryggen, før ordet synges, og vipper om på et hængsel forneden på ordet. Nøgleord blinker pærerne (`HIT`).

## Outro (outro.js)
1. Krone-skiltet og plakatens bånd vipper til titlen.
2. En udbetalingsplade vipper op fra rudens bund med kunstner + titel, LIKE/FØLG/SKRIV og "og ønsk det næste nummer".

I outroen ryddes kabinet-lagene i ruden (`clearRect`), og pladen tegnes med `tinPass(…, keep = true)` oven på hjulet.

## Fælder
- `const` i en tidligere indlæst fil må ikke bruge en konstant fra en senere fil på topniveau. Det giver ReferenceError, og ALT efter fejlen i filen forsvinder (fx `THEME`).
- To globale `const` med samme navn i forskellige filer giver "Identifier … has already been declared" (fx `OUT` i tin.js og outro.js).
- Halvtone-portræt: læg en creme-silhuet (masken som alfa) under prikkerne, ellers skinner baggrunden igennem ansigtet, og det bliver grumset.
- Kabinettets uigennemsigtige rude-felt skal ryddes, før noget i skærmrum tegnes oven på hjulet med `keep`.

## Filer
- **Motoren** (genbrug): `engine.js`, `tex.js`, `tin.js`, `cabinet.js`, `text.js`, `outro.js` og `main.js`.
- **Eksempler fra Embrace It** (skriv nye til hver sang): `panels.js` (12 paneler + bagtæpper) og `toys.js` (hest, cowboyhat, spillekort).
- **Portrættet:** `refs/nd_halftone.png` (prikker), `nd_mask.png` (silhuet) og `nd_tone.png`. Lav dem med `scripts/character.py` / `engrave.py --tone`, og kør derefter `scripts/halftone.py TONE UD --mask MASKE`. Fotoet kommer ikke med i skabelonen.
- **Timing:** `timing.js` kommer fra `gen.py` (LINES, CHUNKS, BARS, `at()`, `lineStart()`).
- **Render:** `render.mjs`. Hele videoen (1628 frames) tog ca. 7,5 min med 4 workers.

# Remotion-oliemaleri (impasto) – startkit

Brugt første gang i *Benny Jamz, Noah Carter – Outside* (STIL: Oliemaleriet). Genbrug **motoren**, men opfind altid en ny stil ovenpå (se `stil-register.md`).

## Hvordan det virker
- `src/paint/engine.ts` → `renderPainted(canvas, frame, { base, top?, paint?, detail? })`
  1. `base(ctx)` tegner scenen GLAT (gradienter, former, figurer) i et halv-opløsnings-canvas.
  2. Motoren maler den over med bladformede penselstrøg (store: sp 13, l 24–50, b 8–15; små detaljestrøg langs kanter), der tager farven fra basen og lægger sig langs strukturen (structure-tensor-flow på et 135×240-gitter).
  3. 5 forberegnede strøg-sæt skifter hver 3. frame → "kogende" malet animation. Tofarvet børste-highlight, emboss-relief (impasto) og lærreds-vævning ovenpå.
  4. `top(ctx)` tegnes SKARPT ovenpå (regn, glød, gnister, stjerneglimt) – brug det til ting, der skal læses eller glimte.
  - `paint` (0–1) og `detail` (>1 = flere små strøg = skarpere kanter, fx ansigter/tekst i verden) sættes pr. scene.
- `src/paint/g3.ts` → `Proj` (mini-3D med nærplans-klipning) til 2,5D-gader og bygninger: `pj.pt([x,y,z])`, `pj.poly(ctx, pts)`, `pj.sc(p)`.
- `src/paint/kit.ts` → palet `P`, `fillGrad`, `glow` (lighter), `clouds`, `rain`, `flakes`, `figure` (puffer-figur forfra/bagfra med rim light), `breath`, `wetReflect`, `vignette`.
- `src/scenes/index.ts` → `SCENES` (tidsrækkefølge) + `makeFrame(t, fx)`: penselstrøgs-wipe (0,42 s) ind i næste scene, med vådt malingsbånd (`band`-farve) og retning (`dir`). `inT: "flash"` giver hvidt lysskift i stedet; `inT: "cut"` hårdt klip.
- `src/components/paintTex.ts` → `swash()` (tykt penselstrøg som PNG) og `paintFill()` (malings-fyld til bogstaver) – nøgleord som tyk maling på et strøg.
- `src/components/Outro.tsx` → kunstner + titel øverst, LIKE/FØLG/SKRIV med SVG-ikoner (ingen emoji: headless Chrome mangler emoji-font) på et mørkt penselstrøg.
- `stills.mjs` → `node stills.mjs ud-mappe 1.0 2.5 …` (env `COMP`, `SCALE`=0.5) – én bundle, mange stills.

## Ydelse
~0,8 s/frame i fuld opløsning pr. tråd; `npx remotion render <Comp> out/master.mp4 --concurrency 4 --jpeg-quality 92 --crf 15` på 4 kerner ≈ 1.800 frames på ~15 min. Canvas-tegningen er deterministisk pr. frame (ingen tilstand mellem frames), så parallel render er sikker.

## Fælder
- `mixc()`/`hex()` skal kunne læse `#abc` og `rgb()` – ellers NaN i `addColorStop`.
- Nærplans-klipning i `Proj.poly` er nødvendig, ellers folder jord-polygoner bag kameraet ud over skærmen.
- Kamera-basis: `r = norm(cross([0,1,0], fw)); u = cross(fw, r)` – ellers spejlvendt verden.
- Tekst i verden (skilte, bannere) læses bedst med `detail` ≥ 1,4 eller tegnet i `top`.

## Tekst og timing
- `timing/words_v2.txt`: én linje pr. sunget linje, `ord tid | ord tid …` i SANGENS tid, `*` foran nøgleord. `timing/gen.py` (sæt `OFF` = sangens tid ved videoens start) snapper til vokal-onsets (±0,06 s) og skriver `src/data/timing.ts` (`LINES`, `BEATS`, `wt(linje, ord)`).
- `timing/ver.py`: lyt et ord efter med Whisper i et kort vindue.
- `src/components/Lyrics.tsx`: auto-chunking pr. linje, små ord (Anton creme / Playfair italic cadmium), nøgleord som tyk maling (`KEYTONE` = farvetone pr. ord – skal skrives om pr. sang).

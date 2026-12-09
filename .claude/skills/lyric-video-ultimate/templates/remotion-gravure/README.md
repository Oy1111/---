# remotion-gravure (fra Gilli, Kimbo – Bagmand)

Canvas-motor i Remotion (1080×1920, 30 fps), tegnet imperativt i `useLayoutEffect` (`src/Video.tsx`).

## Filer
- `engine/engrave.ts` – kobberstik pr. pixel. Tone-lageret S koder R = tone, G = skraveringsvinkel, B = mønster<<6 | lag<<4 | parameter
  (mønster 0 linjer, 1 bølge-guilloche, 2 ringe om `F.center(i, x, y)`, 3 prikker). Krydsskravering under tone 0,4. Linjerne er forankret i verden pr. lag (invers matrix), så de følger kameraet.
- `engine/frame.ts` – `renderNote` (én scene → én buffer) og `renderFrame` (vælger scene, laver overgang, kalder post).
  `BASE` skalerer scenens verden (vignet 52..1028 × 640..1708) op til fuld skærm; `moveAt()` = 2,5D-kamerabevægelse pr. scene.
  Tilstande: `back` (modlys: vandmærke i M + spejlet bagside), `uv` (violet + fluorescerende Fl-lag), `preO`/`postNote`-kroge.
- `engine/beat.ts` – beat-kamera (zoom-puls pr. beat, ryst pr. downbeat, punch på nøgleord). Kræver `BEATS`, `DOWNBEATS`, `LINES` i `data/timing.ts`.
- `engine/trans.ts` – `transition(ctx, kind, A, B, p, opt)`: cube, card, tilt, zoom, whip, roll, stamp, flip, split, iris. Virker med alle canvas-stile.
- `engine/lib.ts` – tegnehjælp: `view()` (parallakse), `lg/rg` tone-gradienter, `poly/stroke`, `shade/light`, `foil/foilGlow` (guld), `stamp`, `bundle`, `figure`, `carSide`, `engrText`, `particles`.
- `engine/note.ts` – seddel-dekoration (kun outro, `deco: true`) + sangtekst ord for ord med papir-knockout.
- `scenes/index.ts` – PLAN-tabel: `[scene, overgang ind, kamerabevægelse, opt]`.

## Regler
- Fyld baggrunde til (−500, −400, 2080, …) og grunde til y≈2300, så ryst/zoom/3D aldrig viser kanten.
- Store mørke flader tegnes i S (tone), ikke i O, ellers dækker de teksten.
- Ydelse: ~0,6 s pr. still i halv skala; overgangsframes renderer to scener. `--concurrency` ≤ antal kerner.

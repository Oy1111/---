# remotion-25d – motor til malede 2,5D-SVG-scener (fra "Skomagerens Nat", Timberlands)

Ikke en stil – en motor. Byg en NY stil ovenpå (nye motiver, palet og nøgleordsbehandling).

- `src/lib.ts` – clamp/lerp/lin/smooth/easeOut/easeIn/backOut, `rng(seed)`, `pulseAt(t,t0,rate)` (blink/flash efter et slag).
- `src/world/fx.tsx`
  - `camKeys(t, [[t,x,y,zoom,rot?],…], hand)` – keyframe-kamera med log-zoom og håndholdt drift; sæt `c.sx/c.sy` til rystelse på slag.
  - `<Par c={cam} p={0.4..1.3}>` – parallakse-lag (p<1 fjern, p>1 forgrund; giv fjerne lag `filter="url(#b3)"` for dybdeskarphed).
  - `GlobalDefs` – blur-filtre `b1…b40`, `glow`, `shadow`, tekstur-mønstre `tBench/tFloor/tPanel/tPlaster/tBrick/tCobble/tCard/tHide/tSuede` (læg png'er i `public/tex/`), gradienter `gLampPool/gGlow/gCool/gAO/gCone/gEmber`.
  - `LightCone`, `Dust` (støv i lyset), `Snow`, `Smoke`, `Sparks`, `DustBurst` (stomp/landing).
- `tools/tex.py`, `tools/tex2.py` – genererer tekstur-png'er (læder/ruskind/pap, træ med årer og knaster) med numpy+Pillow.
- `stills.mjs` – `node stills.mjs ud 6.6 10.3 …` (én bundle, mange stills; `SCALE=0.3` til kontaktark, `COMP=Lab` til testbord).
- `postfx.sh` – blød bloom + varm halation, let rgbashift, grade, flimmer, korn, vignet (`-crf 20 -maxrate 14M`).
- `src/Video.example.tsx` – sådan blev det sat sammen: `SCENES=[[start,slut,navn,Komp]]`, én aktiv scene pr. frame i én `<svg>`, `FX` + HTML-tekst ovenpå.

Mønster pr. scene: `const keys: CK[] = [[tStart,…],[at(linje,"ord"),…]]` → `camKeys` → sæt-komponent med tilstand (dør 0..1, låg 0..1, osv.) drevet af ordtider fra `at()` (kaster, hvis ordet mangler).
Hold motivet i y≈600–1700: toppen (≈190–520) er til teksten.

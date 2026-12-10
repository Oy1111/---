# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor, vælg det stærkeste udsnit (fx omkvæd + første vers) og nævn, hvad der blev udeladt.
- Beder ofte om at kombinere skills (`/remotion:remotion-create` + lyric-video-cinematic + lyric-video-ultimate): byg i Remotion, i cinematic 2,5D-håndværk, med en ny ultimate-stil.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12: Chrome!, Skomager - Timberlands · Skomagerens Nat (Remotion, malet 2,5D-SVG, 13 scener, 55 s = omkvæd + vers 1). Projekt: `timberlands/` i repo `---`.

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- **Autotune/rap-vokal:** isolér vokalen (spleeter via sherpa-onnx) → scan.json → `scripts/ord/spekt.py` (spektrogram-strimler med beat-grid, scan-tekst og dine ordtider ovenpå) → skriv `words_manual.txt` i hånden → `scripts/ord/manual2ts.py` → `timing.ts` med `at(linje, ord)`. Regel: onset ≈ starten af det SIDSTE scan-vindue, hvis tekst begynder med ordet, justeret til nærmeste onset/1/8-grid.
- **2,5D-motor:** `templates/remotion-25d/` (keyframe-kamera med log-zoom + håndholdt drift, parallakse-lag, lyskegle, støv, sne, røg, gnister, tekstur-mønstre, film-look). Ét gennemgående "helte-objekt" (støvlen), der får nye egenskaber pr. linje (dryp → vinger → øjne/smil → overrasket), binder 13 scener sammen.
- Nøgleord som "brændemærke" i en læderlap (glød der køler af + røg) passer til håndværks-universer; samme brænding genbrugt på titlen i outroen.
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
- DP-alignment (align.py) og automatisk "fuzzy" ordmatch fejler på autotune-vokal (sekunders drift) → tim manuelt med spekt.py.
- Personer/ben i forgrunden dækker skilte bag dem: ton benene ud opad (mask med gradient), og hold vigtige skilte over hovedhøjde.
- Flere ens rekvisitter (to hamre) i samme billede forvirrer – fjern sættets standard-rekvisit, når scenen animerer sin egen.
- SVG-vinkler: rotate(+) drejer med uret; en vinge der peger mod venstre (−x) skal have POSITIV vinkel for at løftes. Tjek "åben/løftet" i en still.
- Remotion-render af 1650 frames med mange blur-filtre: ca. 15–20 min på 4 kerner (`--concurrency=4`); start den i baggrunden og lav §8 imens.

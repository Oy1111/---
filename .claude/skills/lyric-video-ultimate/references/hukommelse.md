# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor videoen bliver længere, og tilbyd en præcis-længde-version.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12-10: D1ma - Offline · Natsejlads (Remotion/SVG, én tagning rundt om en sejlbåd i måneskin, 55 s præcis). Projekt: `d1ma-offline/` i repoet.

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.
- **Én verden i Remotion/SVG:** `templates/remotion-enverden/` (kamera med log-zoom, `lockTo` til objekter der bevæger sig, smear + dybdeskarphed med skarpt fokus-lag ovenpå, indlejret `<svg>` som vindue ind til et andet rum). Én stor SVG-verden (~6000 enheder) holder til zoom 0,55–18 uden at falde fra hinanden.
- **Fortælling i en telefon:** låseskærm med notifikationer, der tikker ind på ordene, signal-bjælker der falder, "Ingen forbindelse", batteri 1 % → skærmen dør på det afbrudte ord. Brugeren kan læse historien uden teksten.
- **Ordtider med manuelle ankre** (`scripts/ord/ankre.py` + `probe.py`), når DP-alignment fejler; hold stil/nøgleord/italic pr. linje i samme liste og generér både `timing.ts` og en navngivet hændelsestabel (`TL.offline`).
- Render i bidder (`lyrik-videos-dk/template/remotion-fin/render-chunks.sh`, ~420 frames, frisk browser pr. bid) og film-look i ffmpeg bagefter (bloom, halation, korn, løftet sort).

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
- `align.py` satte "Yeh" 25 s for sent, fordi gentaget fyld ("Hvad er det?") dominerede scanningen → manuelle ankre.
- Hvidt blink på "offline/slukket" over lyse flader gav et gråt, udvasket billede → brug et mørke-dyk.
- Et nærbillede (zoom 12) af noget på en båd, der krænger, gled ind under teksten → lås kameraet til båden.
- Lyse materialer i måneskin (sejl, skrog) gjorde hele billedet gråt, når de fyldte billedet → midt-grå/blå.
- Regex til ord-opslag skal tillade tankestreg (`jeg–`), ellers KeyError.

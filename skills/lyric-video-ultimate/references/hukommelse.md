# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor videoen bliver længere, og tilbyd en præcis-længde-version. Holdes længden præcis, lægges outroen OVER de sidste linjer (sig det ved levering).
- **Ny stil HVER gang** (gentaget 2026-12-09): ingen edit må ligne en tidligere; læs `stil-register.md` og vælg medie + ramme, der aldrig er brugt.
- **Rapperen som karakter:** søg `"<navn> rapper"` (så det er præcis ham), hent 3–6 fotos, og gør ham til en figur i stilens medie (fx graveret portræt, projektor, sticker).
- **Brands i teksten:** nævner teksten et mærke ("kommer ind i Mercedes"), vil brugeren se mærkets logo i scenen, gjort "fancy" i stilens medie (graveret, folie, neon …). Se SKILL.md §9 for grænserne.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12-09: Benny Jamz, Gilli - Chicagenhagen · Graveret Seddel (Remotion + canvas-motor, 55 s, hook → vers 1 → hook). Projekt: `chicagenhagen/` (repo-rod).

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.
- **Canvas-motor i Remotion** (`templates/canvas-motor/`): ét `renderAt(ctx, t)` bruges både af `dev.html` (Playwright-stills på sekunder) og af en Remotion-komposition (canvas tegnet i `useLayoutEffect`). Hurtig iteration + rigtig Remotion-render med lyd.
- **Graveret portræt af et foto:** `scripts/engrave.py` (bølgende linjer + krydsskravering + prikker) → PNG med alpha, der kan farves om i canvas. Virker til alle "tryk"-stile (sedler, frimærker, aktier, avis-stik).
- **Tekst-glød bag captions** (blød radial papirfarve, alpha ~0,9 i midten) gør teksten læselig over travle baggrunde uden en hård boks.
- **Skjult lag = wow:** samme objekt vist to gange med et nyt "lys" (UV-lampe, modlys, varmekamera) giver hook 3 en ny oplevelse uden nye scener.
- Hook gentaget: genbrug hook-markup og hændelser ved at forskyde tiden (`tl = t - forskel`), men vis den i et nyt lys/udsnit.

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
- Octen-billedsøgning gav 403 igen (2026-12-09): gå direkte til YouTube-thumbnails (`i.ytimg.com/vi/<id>/maxresdefault.jpg`) og tidligere projekters assets.
- Remotion-render: brug `--browser-executable=/opt/pw-browsers/chromium_headless_shell --gl=swangle`, og sæt `--timeout=600000`, når init bygger store canvas (standard 30 s timer ud i hver fane). `continueRender` først EFTER første tegnede billede.
- Whisper-scan af ~55 s med 2 processer tager ~25 min – start den først, og byg stil/karakterer imens.
- En "tegnet person" af få primitiver ligner en klump: byg den af skraverede flader (ben, sko, krop, arme, hænder, hætte) med lys fra én side.
- Stempler/overlays må ikke dække titlen i outroen; læg dem på kanten af banderolen/objektet.
- Kamera-udsnit, der lægger en stor overskrift fra scenen bag tekstzonen (y≈200–560), gør teksten ulæselig: flyt kameraet, så overskriften er uden for zonen, eller dæmp den.
- Lange streger (flænger, ruter) uden clip/fade kan løbe ind i senere scener på samme flade – fade dem ud ved næste station.

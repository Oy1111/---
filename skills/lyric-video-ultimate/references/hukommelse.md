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
- 2026-12: Lamin - Enzym · AIRBRUSH-TRØJEN (Remotion/SVG, 90'er-airbrush på sort bomuld, 20 scener, 56,3 s; ønsket var 55 s, men sidste linje + outro kræver 56,3). Projekt: `lamin-enzym/` i repoet.

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.
- **Airbrush-skyer:** `scripts/skyer.py` (shaded puffs). Ét sæt PNG'er + `Cloud`-komponent med bund-midte-placering giver hurtigt dybe sky-landskaber.
- **Bogstavelige objekter i SVG** (pengesedler, nøgle, hånd, øje, ishjerte, flamme, sidespejl, Fyn-kort fra lon/lat med Catmull-Rom-kyst) bygget som små komponenter med egen gradient + rim light holder stilen ens på tværs af 20 scener.
- **Outro-greb der virker:** sidste billede er et tryk på ryggen af en trøje (titel + kunstner står i trykket), kameraet trækker ud, LIKE/FØLG/SKRIV under.
- Byg 3 scener ad gangen og se et kontaktark efter hvert hold: hurtigere end én ad gangen og fanger stadig fejlene.
- Remotion-render af 56 s med tunge SVG-filtre: ~6 min med `--concurrency=4`; ffmpeg-film-look (`postfx.sh`: bloom + halation + korn + vignet) ~4 min. Farv halationen efter stilens palet (pink til airbrush, varm orange til nat-realisme).

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
- Autotunede hooks transskriberes dårligt: sæt tiderne fra beat-grid + stemme-onsets (vokal-stem via Spleeter) og verificér med dekodning af [t−0,03, t+0,7] (hører den forrige ord, er tiden for tidlig).
- Uklare ord i teksten ("[?]") gættes ud fra lyden og NÆVNES i leveringen (Enzym: "stablet").
- SVG-fælder (filter i scale, camT-centrum, boble-fontens "5", hænder): se `scene-haandvaerk.md`.

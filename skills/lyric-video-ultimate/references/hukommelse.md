# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- **2,5D/3D + vilde overgange altid:** dybdelag i 3D-rum, kamera der drejer, forgrunds-ting der roterer i 3D, og mange forskellige overgange – især at dykke IND i et objekt (tasken) til næste scene (rettelse på Larry - 16 v2). Kode: `templates/dybde-3d/`.
- **FULDSKÆRM altid:** scenen skal fylde hele billedet som i R8 – aldrig en lille boks/ramme/vindue med scenen i (rettelse på Larry - 16).
- Vil have kunstneren som karakter: søg "<navn> rapper <titel>/<producer>" og brug det rigtige foto (her: Larry fra Viberate, feat. Gilli på "Filur").
- Vil gerne have brands med (Mercedes, Cartier …): vis tingen bogstaveligt + navnet som tekst; logoer tegnes ikke.
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor videoen bliver længere, og tilbyd en præcis-længde-version.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: Larry - 16 (v2) · Seddel-gravure i 3D-lag med 6 overgangstyper (portal/flip/curl/strips/stamp/dolly). Composition `LarryV2`.
- 2026-12: Larry - 16 · Seddel-gravure (Remotion, kobberstik-filter, 23 scener, 55 s, fuldskærm). Projekt: `larry-16/`.
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.

## Det virker (genbrug)
- **CSS-3D i Remotion** (perspektiv + preserve-3d + translateZ-lag) giver ægte dybde uden WebGL og renderer hurtigt (~0,5 s/frame). Gravure-filteret virker pr. lag (unikke filter-id'er pr. lag!).
- **Gravure-filter** (`templates/gravure/Engrave.tsx` + `screens.py`): tegn alt i gråtoner (gradienter = skygger) → SVG-filter laver bølgede kobberstik-linjer + krydsskravering i én blækfarve. Virker også på et udklippet pressefoto (rembg → gråtone + CLAHE → `<image>` i den filtrerede gruppe).
- **Kunstnerfoto via WebSearch → kunstnerens Viberate-side → `og:image`** (curl af én side) virkede, da octen gav 403 og billedsøgning-scraping blev blokeret.
- **Vokal-energistrip** når Whisper hallucinerer ("Hvad er det?", "Danske tekster af …") i hurtig rap: spleeter-vokal (sherpa-onnx `OfflineSourceSeparation`, `sherpa-onnx-spleeter-2stems-fp16`) → én tekstlinje pr. sekund med ` .:-=+*#%@` for RMS → pauser ses tydeligt; placér linjerne efter takt (1 linje ≈ 4 beats) + 3,5 s-vinduer (det vindue der STARTER med linjens første ord).
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver). På et foto: inpaint logoet væk (cv2.inpaint) før brug.
- Rigtig person + stof-linje ("Kokain … Carties"): vis IKKE kunstneren i den scene – vis genstanden alene (brillerne i et smykkeskrin).
- Scene i et lille vindue/en ramme = afvist af brugeren. Altid fuldskærm.
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
